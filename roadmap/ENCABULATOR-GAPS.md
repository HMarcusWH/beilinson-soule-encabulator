# What Encabulator 2 cannot do for Beilinson–Soulé

21 December 2026 · Feature brief for the Encabulator 2 builder · Measured against [Encabulator 2 at 1c4ec7b](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/1c4ec7b720e4936a06e8395b42f477731c5dedce) (MCP 0.4.0, 121 tools) · Research context: [the map](README.md)

**Purpose.** The research program should hand every finite computation to the Encabulator and keep the agent's context for mathematics. Today it cannot. The engine certifies only the last 24×24 block of each problem, after SymPy and FLINT have built and reduced the system outside it. This brief lists every gap found while running the program, ranks them and gives an acceptance test for each. A builder can work through it top to bottom.

**The workload in one paragraph.** Each experiment builds a sparse integer matrix from polynomial factorizations. Columns are formal symbols $[f]$, where $f$ and $1-f$ factor over a fixed alphabet of polynomials in $\mathbb Q[x_1,\dots,x_n,t]$. Rows are coordinates of $\bigwedge^2\otimes$ of the multiplicative group. A second matrix lists known relations among symbols: inversion, the three-term relation and Goncharov's 22-term relation. The question is always a relative kernel: which closed combinations are not spanned by relations and base symbols. The answer is a dimension and, for each claim, a certificate. The definitions are in [Campaign 22 PLAN §3](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test) and the reference code is [pilot.py](../campaign22/pilot/pilot.py).

## 1. Size of the problems

| Problem | Rows × columns | Nonzeros | Largest entry | Relation columns |
|---|---|---:|---:|---:|
| Campaign 22 frozen sets ([verify.py](../verify.py)) | up to 177 columns | — | small | — |
| Control prime $x^2-y$, degree 4 ([nonsplit.py](nonsplit.py)) | 339 × 150 | 4,002 | 8 | 106 |
| Elliptic prime $x^2-(y^3-y)$, degree 4 | 377 × 156 | 2,766 | 8 | 100 |
| Curve-adapted alphabet, degree 5 | 201 columns | — | — | — |
| Phase 2 backward search, $n=2$ bases (estimate) | $10^3$–$10^5$ × $10^3$–$10^4$ | sparse, under 5% | under 100 | thousands |

The matrices are small for FLINT: every run above finishes in seconds to minutes. They are far beyond the Encabulator's exact solvers.

## 2. Current limits that block the work

| Component | Limit | Effect on this program |
|---|---|---|
| `core_linear`, `core_rank_check`, `core_witness_check` | At most 24×24. Checked 128-bit rationals | Needs an outside Schur reduction first. Overflowed (`ARITHMETIC_CAPACITY_EXCEEDED`, stage EliminationProduct) on reduced degree-5 blocks |
| `exact_matrix` (fallback route) | At most 24×24. Unbounded Python rationals | Exact, but returns no native rank certificate |
| `lattice_smith`, `lattice_hermite`, `lattice_homology`, `lattice_module` | At most 12×12 and 10,000 elementary transformations | Parity and torsion checks need hundreds of columns |
| `domain_call` homology | At most 24 generators per group | The relative kernel has 100–200 generators already |
| `domain_call` tensors | 6 axes, extent 24, 4,096 entries | Too small for $\bigwedge^2\otimes$ coordinates on a 20-letter alphabet |
| `domain_call` ideal | 8 variables, 16 generators, 256 terms, total degree 64, work up to $10^6$ | Fine for single identities, too small for parameter elimination over 22 arguments |
| `domain_call` factor | Bounded Kronecker search | No multivariate factorization over $\mathbb Q$ |
| `multivariate_*` | Evaluation in 1–4 variables. Arithmetic and roots modulo $m$ | No factorization, gcd, resultant or discriminant |
| `domain_call` linear program | Dimension 24 | Minimum-support searches need hundreds of columns |
| Lattice reduction | Not available | No LLL or short-vector search for small integer combinations |
| `compose_analysis` | Eight analytic rules (energy, moments, Weil) | Cannot record an algebraic dependency chain |
| `lean_replay`, `lean_export` | Named shipped groups and supported `proof-v1` rules. No user Lean source. Mathlib in a separate environment | Linear certificates cannot become Lean proofs through the server |
| `discover_*`, `native_*` | Fixed linear models (recurrences, quotients, transfer) | No mining of relation decompositions |
| MCP transport | Requests up to 256 KiB, results up to 512 KiB, two workers, 25 s default timeout (45 s screened, 180 s Lean, 420 s studies). `BUSY` is not queued or retried | Large inputs must be inlined every call, and every result lands in the agent's context |

## 3. Gaps, in build order

Priorities: **P0** blocks offloading anything substantial. **P1** is needed for the next research phase. **P2** is a quality or scale gain. **P3** is for later scope.

### G1 · Handles, jobs and summary-first results (P0)

**Need.** Token cost comes from what enters the agent's context, not from compute. Today every matrix is sent inline, and up to 512 KiB of result returns inline.

**Feature.**
- Content-addressed handles: upload a matrix, polynomial list or spec once, and reference it by SHA-256 in later calls.
- Asynchronous jobs with a server-side queue (no `BUSY` failures), status and cancel. Timeouts of up to an hour for exact algebra.
- Results that are summary-first: verdict, dimensions, certificate hash and a few lines of evidence. The full certificate goes to a handle or a file path.
- A documented, stable Python API with the same operations in-process. The repo's [Engine](../campaign6/engine.py) already imports native routines directly.

**Acceptance.** Repeat the 115 native requests of `verify.py --enumerate` through handles. Each response stays under 2 KiB, and the full certificates replay offline.

### G2 · Large sparse exact linear algebra with certificates (P0)

**Need.** Rank, kernel basis and span membership for sparse integer matrices up to $10^5$ rows and $10^4$ columns, with many target vectors per call.

**Today.** FLINT `fmpz_mat` outside the engine. The Encabulator certifies only a reduced 24×24 block, so the reduction is trusted.

**Feature.**
- Operations: `rank`, `kernel`, `solve` (membership) and `separate` (non-membership), for one matrix and a batch of targets.
- Multi-modular elimination with rational reconstruction. Big integers throughout, so no 128-bit overflow.
- Certificates that are cheap to check independently of the elimination:
  - membership: $x$ with $Ax=b$, verified exactly in $O(\mathrm{nnz})$;
  - non-membership: $y$ with $y^{\mathsf T}A=0$ and $y^{\mathsf T}b\neq0$;
  - rank at least $r$: row and column indices of an $r\times r$ minor with nonzero determinant modulo a stated prime;
  - rank at most $r$: $n-r$ kernel vectors with $AZ=0$ and an independent minor of $Z$.
- A fallback path that emits the same certificate format, so "native" versus "portable" stops mattering.

**Acceptance.** Reproduce the ranks of the six Campaign 22 sets and of every arm of `nonsplit.py` at degrees 3–5 (table in [the map, §3](README.md#3-the-non-split-pilot)) with certificates. A $10^4\times10^4$ matrix with $10^5$ nonzeros finishes in under a minute.

### G3 · Relative homology of a sparse three-term complex (P0)

**Need.** The research quantity is $H=\ker(J)\,/\,(\text{relations}+\text{base})$, called the gap. A nonzero gap needs an **obstruction certificate**: a functional $\varphi$ on symbols that vanishes on every relation and base column and is nonzero on some closed combination $z$ with $Jz=0$.

**Today.** The homology domain accepts at most 24 generators. The gap is computed with FLINT ranks.

**Feature.** Given handles for $J$, the relation matrix and the base columns, return:
- the dimension of the gap;
- a basis of representatives;
- an obstruction functional for each basis element;
- the split into inherited and new parts relative to a column subset, as in `nonsplit.py`.

Also add `classify(z)`: a boundary with witness, or a non-boundary with obstruction.

**Acceptance.** Gap 1 (inherited 1, new 0) for the elliptic arm at degrees 4 and 5. Gap 0 for every control arm. Gap 2 for the control arm under encoder 2.

### G4 · A polylogarithm symbol domain (P0 for token savings)

**Need.** Building the matrices is most of the code the agent writes and reads. It should be one call from a compact spec.

**Feature.** A domain whose inputs are an alphabet (irreducible polynomials in $\mathbb Q[x_1,\dots,x_n,t]$ plus rational primes) and a degree bound. Operations:
1. **Symbol enumeration.** Find every $f$ with $f$ and $1-f$ both $S$-units up to the bound, closed under $f\mapsto1/f$ and $f\mapsto1-f$, with canonical keys.
2. **Coproduct maps.** Build $\Theta[f]=(f\wedge(1-f))\otimes f$ and the restricted map $J$ (rows where all slots move with $t$) as sparse matrices, with the weight-two analogue $\delta: B_2\to\bigwedge^2$ as well.
3. **Relations.** Generate inversion, three-term and 22-term instances (KRS Definition 7.20, relations (39)–(41)) whose arguments all factor over the alphabet. Check $\Theta(\text{relation})=0$ for each.
4. **Divisor maps.** Compute $\operatorname{ord}_p$ for each symbol and prime, tame symbols and residues, and the projection to symbols touching a chosen prime.
5. **Output.** Handles to all matrices plus a summary of counts.

**Acceptance.** Reproduce the symbol and relation counts of [pilot.py](../campaign22/pilot/pilot.py) for all six Campaign 22 sets, and of [nonsplit.py](nonsplit.py) and [encoder2.py](encoder2.py) for every arm. Also pass [check_relations.py](check_relations.py): the three families are closed generically, and both negative controls are caught.

### G5 · Multivariate polynomial algebra over ℚ (P0)

**Need.** G4 rests on factoring polynomials in 2–6 variables over $\mathbb Q$ and over $\mathbb Q(y)$, including integer content.

**Today.** FLINT `fmpz_mpoly` and SymPy. The factor domain is a bounded Kronecker search, and `multivariate_*` evaluates or works modulo $m$.

**Feature.** Factorization with content and primitive part, gcd, squarefree decomposition, resultant and discriminant. The certificate is the exact product. An irreducibility check is optional, for example by Hensel lifting or Newton polytope.

**Acceptance.** Factor every argument produced by encoder 2. For example $(y+5)^2-(y^3+17)=-(y-4)(y+1)(y+2)$, and the content of $2(y+5)$ splits off.

### G6 · S-unit and backward relation search (P1)

**Need.** This is the bottleneck of the next phase. Forward enumeration never produced a 22-term instance at a genus-one prime, in four alphabet designs and two encoders. A genus-zero control prime gets 15–29.

**Feature.**
- `sunit_pairs(alphabet, bound)`: all solutions of $u+v=1$ in $S$-units up to the bound.
- `backward_22(alphabet, prime, bound)`: prescribe one argument divisible by the prime, solve for the parameters $a,b,c$, and keep instances whose other 21 arguments factor over the alphabet, possibly enlarged by a small number of new primes. Rank results by the new primes introduced.
- If a search is exhausted, report "none up to bound" together with the bound.

**Acceptance.** On $x^2-y$ at degree 3, recover the 15 known instances. On $x^2-(y^3+17)$ with the secant alphabet, return instances or an exhaustive "none".

### G7 · Algebraic and elliptic curves (P1)

**Need.** Alphabets for Phase 2 come from rational points on a curve of positive rank.

**Feature.**
- Point search by height and the group law on Weierstrass curves.
- Verification of supplied Mordell–Weil generators.
- Lines through pairs of points, tangents, and functions with a prescribed divisor (Miller's algorithm).
- Basic arithmetic in the function field $\mathbb Q(E)$.

**Acceptance.** On $x^2=y^3+17$, list the integral points up to a stated height. Produce secant letters that factor as expected.

### G8 · Parametric linear algebra (P1)

**Need.** Phase 1 needs a symbolic split-fibre rule over $\mathbb Q(a,b)$. The specialisation check of KRS Remark 10.10 needs a case split over valuation strata.

**Feature.** Fraction-free elimination over $\mathbb Q[\text{parameters}]$. It returns:
- the generic solution;
- every pivot polynomial (the exceptional strata);
- an identity certificate, checkable by the existing `verifyIdealMembership`.

**Acceptance.** Solve the quadratic family $f=(1-a)(1-b)t/((t-a)(t-b))$ symbolically once a decomposition exists, and list its strata.

### G9 · Minimum-support decompositions (P1)

**Need.** Short decompositions become reusable moves. The repo's [search.py](../campaign22/search.py) finds minimum-support certificates.

**Today.** The linear program domain stops at 24 dimensions. There is no lattice reduction.

**Feature.**
- Exact integer and linear programming at hundreds of columns, with duality certificates.
- LLL for small integer combinations.

**Acceptance.** Reproduce Campaign 22 minimum supports $[54,56,78,86]$ with optimality certificates.

### G10 · A claim graph (P1)

**Need.** The proof is a dependency chain with imported theorems: KRS statements, the purity property and Steps 1–3. `compose_analysis` knows only eight analytic rules.

**Feature.** A generic claim registry. Each node has a statement and a status: proved, cited, conditional, open or refuted. Edges record dependencies, and evidence links point to certificate hashes. The audit reports what each claim rests on and rejects cycles.

**Acceptance.** Ingest [claims.json](../claims.json) and reproduce the output of [tests/audit_claims.py](../tests/audit_claims.py), including lines such as `E-LAB rests on unverified citations: I-CUBE, I-LOC`.

### G11 · A Lean bridge for linear certificates (P1)

**Need.** Phase 0 asks for Lean proofs of the plan's Steps 2–3, and every finite certificate should be exportable.

**Feature.**
- Export a G2 membership or obstruction certificate as a Lean theorem over $\mathbb Q$ that checks the vector identity.
- `lean_check(source)` against the pinned Mathlib environment, with the same axiom policy as `lean_replay`.

**Acceptance.** A Lean proof that the degree-3 elliptic targets are single three-term relations, checked with `--trust=0`.

### G12 · Integral structure at scale (P2)

Smith normal form and elementary divisors for matrices with hundreds of columns, with certificates. The parity result of Campaign 22 (index $2\mathbb Z$) and integral image claims need it. Accept when the Campaign 22 parity is reproduced.

### G13 · Other fields (P3)

Linear algebra and factorization over $\mathbb F_q$, for the characteristic-$p$ obstruction OB-5. Also arithmetic over number fields and function fields of curves, so that $B_3$ of a residue field can be computed directly.

### G14 · Higher weight (P3)

Extend G4 to weight 4 and above: Goncharov's complexes, $\delta$ maps and whatever relations are known. Beilinson–Soulé beyond weight 2 needs it. Explicit generating relations are not known in general, so the domain should take relations as input.

### G15 · Mining decompositions (P2)

Given many certified decompositions, propose recurring sub-combinations as candidate rewrite rules, with their input and output patterns. This is a proposal tool, like `discover_*`, and every proposal must be certified by G2.

## 4. What stays with the mathematician

No feature here proves Beilinson–Soulé. These tasks remain outside any tool:

- The uniform induction of Phase 3, for all fields and all primes. Finite certificates settle finite statements.
- The purity property, and checking the KRS preprint against the literature.
- Choosing reductions, alphabets and searches, and deciding whether a gap is a cutoff artifact or a real obstruction.
- Novelty review and the final audit.

With G1–G5 in place, the agent writes a spec, reads a summary line and keeps the certificate hash. Nearly all code and matrix output would leave the context.

## 5. Acceptance suite

The scripts in this repository already define the expected answers. Run them with the [standard setup](../ENCABULATOR.md#run-now).

| Script | Expected result |
|---|---|
| `verify.py --enumerate` | PASS: 339 manifest entries, minimum support $[54,56,78,86]$, parity $2\mathbb Z$, six tests |
| `roadmap/check_relations.py` | (39)–(41) closed, both controls detected |
| `roadmap/nonsplit.py 3 4 5` | Rows of the table in [the map, §3](README.md#3-the-non-split-pilot) |
| `roadmap/encoder2.py 3` | Step 2 rank equality (82 = 82 and 45 = 45). Control gap 2 inherited. Secant gap 0 |
| `roadmap/certify_nonsplit.py 3` | 3/3 targets, each one three-term relation |
| `tests/audit_claims.py` | `audit ok: 77 claims, acyclic` |
