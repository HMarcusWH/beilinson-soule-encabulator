# What Encabulator 2 cannot do for Beilinson–Soulé

21 December 2026 · Feature brief for the Encabulator 2 builder · Measured against [Encabulator 2 at 1c4ec7b](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/1c4ec7b720e4936a06e8395b42f477731c5dedce) (MCP 0.4.0, Rust 2.0.0-alpha.6) · Research context: [the map](README.md)

**Purpose.** The research program should hand every finite computation to the Encabulator and keep the agent's context for mathematics. This brief says what already works, what works but cannot be reached through the MCP server, and what is missing. Gaps are ranked and each has an acceptance test.

**Correction to the first draft.** The first draft treated the MCP server's 24×24 cap as the engine's limit. It is not. The Rust core certifies the exact rank of every pilot matrix (up to 515 × 165) directly, in under 0.1 s. The degree-5 overflow seen earlier came from reducing the problem in SymPy before calling the engine, not from the problem itself. See [§1](#1-what-already-works-at-full-size).

**The workload in one paragraph.** Each experiment builds a sparse integer matrix from polynomial factorizations. Columns are formal symbols $[f]$, where $f$ and $1-f$ factor over a fixed alphabet of polynomials in $\mathbb Q[x_1,\dots,x_n,t]$. Rows are coordinates of $\bigwedge^2\otimes$ of the multiplicative group. A second matrix $S$ lists known relations (inversion, the three-term relation and Goncharov's 22-term relation) and base symbols. Every column of $S$ lies in $\ker J$. The research quantity is the **gap** $\dim\ker J-\operatorname{rank}S$, and a nonzero gap needs an obstruction certificate. The definitions are in [Campaign 22 PLAN §3](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test) and the reference code is [pilot.py](../campaign22/pilot/pilot.py).

## 1. What already works at full size

| Routine | Package | Measured here | Limit found |
|---|---|---|---|
| `elimination::rank_with_certificate` | Core `riemann-encabulator-2` | Exact rank with a verified certificate (invertible minor plus dependency coefficients) for every pilot matrix at degrees 4 and 5, up to 515 × 165, each in under 0.1 s. Equal to FLINT | Checked 128-bit rationals. Refused with `Capacity(EliminationProduct)` on random full-rank sparse matrices of 400 columns with entries up to 8. Dense workspace of rows × columns integers |
| `SolutionModule` | `riemann-encabulator-2-integer-lattice` | Rank modulo $2^{61}-1$ equal to FLINT on every pilot matrix. Random full-rank tests: 400 columns in 1.6 s, 1,000 in 40 s, 2,000 in 240 s (FLINT: 0.0–2.8 s) | At most 4,096 columns (256 MiB workspace). Soundness of the basis is checked. Completeness rests on the construction |
| `solve::solve_into`, `check_inconsistency_witness`, `nullspace_basis_into`, `check_kernel_basis` | Core | Same API family and arithmetic as the rank routine. Not yet run on pilot data | As above |
| Proof rules `rationalLinearSystem`, `kernelBasis`, `affineFeasibility`, `linearInconsistency` | `encabulator-proof-verifier` | Portable certificates for exactly our claims. Not yet run on pilot data | Frames up to 1 MiB in batch mode, plus policy budgets |
| Lean adapter for `linearInconsistency` | Proof runtime, through `lean_export` | Turns an obstruction certificate into a Lean consumer. Not yet run on pilot data | Supported rules only |
| Reduction routes: Schur and canonical-response checks, `block_decomposition` (commutant), polynomial lumping, Dixon lifting with rational reconstruction | Core and the discovery strategy engine | Not needed at pilot size | Order 12–24. Built for operator families and vector fields |

Reproduce the first two rows with [re2_ranks.py](re2_ranks.py) and the [re2 tool](re2/src/main.rs).

**How to use it on this program.**
1. **Send the raw sparse integer matrix to the Rust core.** The [Campaign 6 engine](../campaign6/engine.py) eliminates in SymPy until 24 columns remain, to fit the MCP tool. The remaining block is dense with large entries, and that block is what overflowed at degree 5.
2. **Use a modular gap as a bound.** Ranks modulo a prime never exceed rational ranks. So, once $JS=0$ is checked exactly, $\text{gap}_{\mathbb Q}\le\text{gap}_p$. A modular gap of 0 proves the rational gap is 0, provided the modular pivot rows are checked independently. A nonzero modular gap still needs a rational obstruction.
3. **Keep the MCP tools for small checks.** Use FLINT only as an independent replay.

## 2. Size of the problems

| Problem | Rows × columns | Nonzeros | Largest entry | Relation columns |
|---|---|---:|---:|---:|
| Campaign 22 frozen sets ([verify.py](../verify.py)) | up to 177 columns | — | small | — |
| Control prime $x^2-y$, degree 4 ([nonsplit.py](nonsplit.py)) | 339 × 150 | 4,002 | 8 | 106 |
| Elliptic prime $x^2-(y^3-y)$, degree 4 | 377 × 156 | 2,766 | 8 | 100 |
| Elliptic prime, degree 5 | 515 × 165 | — | — | — |
| Curve-adapted alphabet, degree 5 | 201 columns | — | — | — |
| Phase 2 backward search, $n=2$ bases (estimate) | $10^3$–$10^5$ × $10^3$–$10^4$ | sparse, under 5% | under 100 | thousands |

The pilot is within reach of the core today. The estimated Phase 2 sizes are not (§4, G3).

## 3. Where each route stops

| Capability | Through MCP | Through the Rust packages |
|---|---|---|
| Exact rank, solve, kernel | `core_linear` and `core_rank_check` at most 24×24. `exact_matrix` at most 24×24 with no native certificate | No fixed cap. The 128-bit arithmetic refuses generic full-rank problems at about 400 columns |
| Linear algebra modulo $m$ | `lattice_module`: at most 12 rows and 12 columns | `SolutionModule`: at most 4,096 columns, any `u128` modulus. About 100 times slower than FLINT |
| Smith, Hermite, homology | At most 12×12 and 10,000 elementary transformations | `construct_smith_log`. Not measured at pilot size |
| Homology of a complex | `domain_call` homology: at most 24 generators per group | — |
| Tensor contractions | `domain_call` tensors: 6 axes, extent 24, 4,096 entries | — |
| Polynomial ideals | `domain_call` ideal: 8 variables, 16 generators, 256 terms, total degree 64, work up to $10^6$ | — |
| Factorization | `domain_call` factor: bounded Kronecker search | Univariate only. No multivariate factorization over $\mathbb Q$ |
| Multivariate polynomials | Evaluation in 1–4 variables. Arithmetic and roots modulo $m$ | Evaluation and prime-power residues |
| Linear programming | Dimension 24 | — |
| Lattice reduction | None | None |
| Claim bookkeeping | `compose_analysis`: eight analytic rules | `verify_conditional` checks sequents with explicit hypotheses |
| Lean | Named shipped groups. `lean_export` for supported rules, including `linearInconsistency`. No user source | Separate Mathlib environment |
| Pattern discovery | `discover_*` and `native_*`: fixed linear models, `native_observable` up to dimension 128 | Same |
| Transport | Requests up to 256 KiB, results up to 512 KiB, two workers, 25 s default timeout. `BUSY` is not queued | Caller's process |

## 4. Gaps, in build order

Priorities: **P0** blocks offloading. **P1** is needed for the next research phase. **P2** is a quality or scale gain. **P3** is later scope.

### G1 · Reach the Rust routines without writing Rust (P0)

**Today.** The agent writes and builds a Rust program against the packages, as in [re2/src/main.rs](re2/src/main.rs), and sends dense text through a pipe. The MCP tools that expose the same routines are capped at 24 or 12.

**Feature.**
- MCP tools, or a documented command-line tool, for `rank_with_certificate`, `solve_into`, `nullspace_basis_into` and `SolutionModule`, taking sparse input (coordinate lists).
- Content-addressed handles: upload a matrix once and reference it by SHA-256.
- Asynchronous jobs with a server-side queue (no `BUSY` failures) and timeouts of up to an hour.
- Summary-first results: verdict, ranks, certificate hash. The full certificate goes to a file.

**Acceptance.** Reproduce every rank printed by `re2_ranks.py 4 5` with one call per matrix, each response under 2 KiB.

### G2 · A relative-kernel call with certificates (P0)

**Need.** The gap, a basis of representatives, and an obstruction functional for each: $\varphi$ with $\varphi S=0$ and $\varphi z\neq0$ for some $z\in\ker J$.

**Feature.** Compose existing routines. Take a kernel basis of $J$, test each basis vector for membership in the span of $S$, and return either a solution or an inconsistency witness. Report the inherited and new parts relative to a column subset, as `nonsplit.py` does. Emit proof-v1 packets (`kernelBasis`, `linearInconsistency`) and, for obstructions, the Lean consumer.

**Acceptance.**
- Gap 1 (inherited 1, new 0) for the elliptic arm at degrees 4 and 5. Gap 0 for every control arm. Gap 2 for the control arm under encoder 2.
- The obstruction packet passes `encabulator-proof-verifier`, and its Lean consumer checks.

### G3 · Past the 128-bit ceiling (P1)

**Need.** Phase 2 matrices of $10^3$–$10^4$ columns with generic structure.

**Feature.**
- Exact rank and solve that survive coefficient growth: big integers, or multi-modular elimination with rational reconstruction. Dixon lifting already exists in the strategy engine at order 24, so lift it.
- Sparse storage and elimination.
- `SolutionModule` output of its pivot rows, so modular ranks become checkable certificates (§1, rule 2). Closing its speed gap with FLINT is a secondary goal.

**Acceptance.** Certified exact rank of a random 2,000 × 2,000 sparse matrix with entries up to 8 in under a minute.

### G4 · A polylogarithm symbol domain (P0 for token savings)

**Need.** Building the matrices is most of the code the agent writes and reads. It should be one call from a compact spec.

**Feature.** A domain whose inputs are an alphabet (irreducible polynomials in $\mathbb Q[x_1,\dots,x_n,t]$ plus rational primes) and a degree bound. Operations:
1. **Symbol enumeration.** Find every $f$ with $f$ and $1-f$ both $S$-units up to the bound, closed under $f\mapsto1/f$ and $f\mapsto1-f$, with canonical keys.
2. **Coproduct maps.** Build $\Theta[f]=(f\wedge(1-f))\otimes f$, the restricted map $J$, and the weight-two map $\delta: B_2\to\bigwedge^2$, as sparse matrices.
3. **Relations.** Generate the inversion, three-term and 22-term instances (KRS Definition 7.20, relations (39)–(41)) whose arguments all factor over the alphabet. Check $\Theta(\text{relation})=0$ for each.
4. **Divisor maps.** Compute $\operatorname{ord}_p$, tame symbols and residues, and project to the symbols touching a chosen prime.
5. **Output.** Handles to all matrices plus a summary of counts, ready for G2.

**Acceptance.**
- Reproduce the symbol and relation counts of [pilot.py](../campaign22/pilot/pilot.py) for all six Campaign 22 sets, and of [nonsplit.py](nonsplit.py) and [encoder2.py](encoder2.py) for every arm.
- Pass [check_relations.py](check_relations.py).

### G5 · Multivariate polynomial algebra over ℚ (P0)

**Need.** G4 rests on factoring polynomials in 2–6 variables over $\mathbb Q$ and over $\mathbb Q(y)$, including integer content. Today this uses FLINT and SymPy.

**Feature.** Factorization with content and primitive part, gcd, squarefree decomposition, resultant and discriminant. The certificate is the exact product. An irreducibility check is optional.

**Acceptance.** Factor every argument produced by encoder 2. For example $(y+5)^2-(y^3+17)=-(y-4)(y+1)(y+2)$, and the content of $2(y+5)$ splits off.

### G6 · S-unit and backward relation search (P1)

**Need.** This is the research bottleneck. Forward enumeration never produced a 22-term instance at a genus-one prime, in four alphabet designs and two encoders. A genus-zero control prime gets 15–29.

**Feature.**
- `sunit_pairs(alphabet, bound)`: all solutions of $u+v=1$ in $S$-units up to the bound.
- `backward_22(alphabet, prime, bound)`: prescribe one argument divisible by the prime, solve for $a,b,c$, and keep instances whose other 21 arguments factor, allowing a few new primes. Report "none up to bound" when a search is exhausted.

**Acceptance.** Recover the 15 instances on $x^2-y$ at degree 3. On $x^2-(y^3+17)$ with the secant alphabet, return instances or an exhaustive "none".

### G7 · Algebraic and elliptic curves (P1)

**Feature.**
- Point search by height and the group law on Weierstrass curves.
- Verification of supplied Mordell–Weil generators.
- Secants, tangents and functions with a prescribed divisor (Miller's algorithm).
- Arithmetic in $\mathbb Q(E)$.

**Acceptance.** On $x^2=y^3+17$, list the integral points up to a stated height. Produce secant letters that factor as expected.

### G8 · Parametric linear algebra (P1)

**Feature.** Fraction-free elimination over $\mathbb Q[\text{parameters}]$. It returns the generic solution, every pivot polynomial (the exceptional strata), and an identity certificate checkable by `verifyIdealMembership`. Phase 1 needs it for a symbolic split-fibre rule, and the check of KRS Remark 10.10 needs it for valuation strata.

**Acceptance.** Solve the quadratic family $f=(1-a)(1-b)t/((t-a)(t-b))$ symbolically once a decomposition exists, and list its strata.

### G9 · Minimum-support decompositions (P1)

**Need.** Short decompositions become reusable moves. The linear program domain stops at 24 dimensions, and there is no lattice reduction.

**Feature.** Exact integer and linear programming at hundreds of columns with duality certificates, and LLL.

**Acceptance.** Reproduce Campaign 22 minimum supports $[54,56,78,86]$ with optimality certificates.

### G10 · A claim graph (P1)

**Need.** The proof is a dependency chain with imported theorems: KRS statements, the purity property and Steps 1–3. `compose_analysis` knows eight analytic rules. `verify_conditional` handles one sequent at a time.

**Feature.** A claim registry. Each node has a statement and a status: proved, cited, conditional, open or refuted. Edges record dependencies, and evidence links point to certificate hashes. The audit reports what each claim rests on and rejects cycles.

**Acceptance.** Ingest [claims.json](../claims.json) and reproduce [tests/audit_claims.py](../tests/audit_claims.py), including lines such as `E-LAB rests on unverified citations: I-CUBE, I-LOC`.

### G11 · Lean for every linear certificate (P2)

Extend Lean export from `linearInconsistency` to `kernelBasis` and rank certificates at pilot size. Add `lean_check(source)` against the pinned Mathlib environment with the `lean_replay` axiom policy. Accept when the degree-3 elliptic targets are proved to be single three-term relations, checked with `--trust=0`.

### G12 · Integral structure at scale (P2)

Measure `construct_smith_log` on the pilot matrices and expose it beyond 12×12. Accept when the Campaign 22 parity result (index $2\mathbb Z$) is reproduced.

### G13 · Other fields (P3)

Linear algebra and factorization over $\mathbb F_q$, for the characteristic-$p$ obstruction OB-5. Arithmetic over number fields and function fields of curves, so that $B_3$ of a residue field can be computed directly.

### G14 · Higher weight (P3)

Extend G4 to weight 4 and above. Explicit generating relations are not known in general, so the domain should accept relations as input.

### G15 · Mining decompositions (P2)

Propose recurring sub-combinations of certified decompositions as candidate rewrite rules. Proposals only, each certified through G2.

## 5. What stays with the mathematician

No feature here proves Beilinson–Soulé. These tasks remain outside any tool:

- The uniform induction of Phase 3, for all fields and all primes.
- The purity property, and checking the KRS preprint against the literature.
- Choosing reductions, alphabets and searches, and deciding whether a gap is a cutoff artifact or a real obstruction.
- Novelty review and the final audit.

## 6. Acceptance suite

Run from the repository root with the [standard setup](../ENCABULATOR.md#run-now). The rank tool also needs Rust 1.85.1 and Encabulator 2 checked out next to this repository.

| Command | Expected result |
|---|---|
| `verify.py --enumerate` | PASS: 339 manifest entries, minimum support $[54,56,78,86]$, parity $2\mathbb Z$, six tests |
| `roadmap/check_relations.py` | (39)–(41) closed, both controls detected |
| `roadmap/nonsplit.py 3 4 5` | Rows of the table in [the map, §3](README.md#3-the-non-split-pilot) |
| `roadmap/encoder2.py 3` | Step 2 rank equality (82 = 82 and 45 = 45). Control gap 2 inherited. Secant gap 0 |
| `roadmap/certify_nonsplit.py 3` | 3/3 targets, each one three-term relation |
| `cargo build --release --offline --manifest-path roadmap/re2/Cargo.toml`, then `roadmap/re2_ranks.py 4 5` | Exact and modular Encabulator ranks equal FLINT on every line. Elliptic degree 5: $J$ rank 60 of 165, $S$ rank 104, gap 1 |
| `tests/audit_claims.py` | `audit ok: 77 claims, acyclic` |
