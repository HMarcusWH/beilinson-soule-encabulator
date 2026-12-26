# A map for Beilinson–Soulé with Encabulator 2

> **Status (December 2026).** The conjecture is **not** proved. Weight-two Beilinson–Soulé is equivalent to Goncharov's weight-three homotopy-invariance conjecture ([KRS Cor. 10.13](https://arxiv.org/pdf/2606.23863#page=105)), and to (G3) below. What is new on this branch: a Lean-checked Step 2, the first 22-term relations at a genus-one prime, and two independent tests. All are written up in [`paper/weight-two.pdf`](../paper/weight-two.pdf).

**To pick up the work,** read [the handover](../HANDOVER.md) first.

**Update, 26 December 2026.** The [complete local theorem](DEGREE-TWO.md) proves (L) except on $C_3$ and unrestricted (G3) through degree two over every field. [Split cubics](CUBIC.md) and [some nonsplit cases](MIXED.md) descend. For the full target see the [vanishing plan](VANISHING.md) and [alternating higher Chow criterion](HORNER.md#8-a-bound-of-at-most-one-by-alternating-the-coordinates). Its upper bound remains open.

**Next:** [the plan to prove weight two](PLAN.md) (25 December 2026) orders the work from here, with Encabulator roles and decision gates. Its results so far:
- [Track S](specialization/README.md): KRS Remark 10.10 proved for residue characteristic 0, computer-aided.
- [Rung W2](W2.md#degree-two-a-proof-by-five-term-relations): formal weight-2 homotopy invariance proved at t-degree ≤ 2; gate G-W2 passed.
- [Track C](trackC.md): the rank deduction checked, with a caveat from $K_2$.
- [Rung W3](W3.md): weight 3 at t-degree ≤ 2 closed over F₃ and F₅ by one family of 22-term relations. See §6.1 for the hypotheses on the chosen centre and §7.4 for open cases and negative controls. First data at t-degree 3.
- [Where the plan's work is](PLAN.md): a table of write-ups, scripts, evidence and checks, below the plan's progress note.

21 December 2026 · [Research baseline 488efb0](https://github.com/HMarcusWH/beilinson-soule-encabulator/tree/488efb0462aadce75ea2630cf14946a4929adb47) · [Encabulator 2 at 1c4ec7b](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/1c4ec7b720e4936a06e8395b42f477731c5dedce) (MCP 0.4.0, full install) · [Current plan](../campaign22/PLAN.md)

**Bottom line.** Beilinson–Soulé remains open, and no finite computation will settle it. Encabulator 2 checks exact finite claims. A proof needs a **uniform** theorem: (G3) from the [plan](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test) for every rational base and every prime. The engine's job is to make every finite step checkable, find reusable moves and reject bad ideas cheaply. This page reviews the current route, records what was checked on 21 December, and lays out the order of work, the tool for each step and the exit criterion.

Three findings change the plan.

1. **The imported theorem is real and unconditional, but it is a preprint.** [KRS](https://arxiv.org/abs/2606.23863) (v1, 22 June 2026, 129 pp.) presents $B_3(F)_{\mathbb Q}$ by (39)–(41) in Definition 7.20 and proves Theorem 10.9(i) for every field. The pilot's encoding of (41) matches term by term, and all three relation families are closed for indeterminate parameters. See [§1](#1-what-was-checked).
2. **Split inputs cannot produce evidence about the conjecture.** In Theorem 10.9(i) the summand of a prime $p$ is $K_4^{(2)}(R[t]/p)/K_4^{(2)}(R)$. For a linear prime the residue field is $R$, so the summand is zero. Assuming one purity property, every split input is therefore decomposable. Campaigns 22–23 are calibration, and a persistent split failure would refute KRS, that purity property or the encoding. See [§2](#2-where-the-difficulty-is).
3. **The first genuinely open prime is the old obstruction OB-1, and bounded forward search cannot reach it.** Over $\mathbb Q(y)$ the prime $x^2-(y^3-y)$ has residue field $\mathbb Q(E)$, and $K_4^{(2)}(\mathbb Q(E))_{\mathbb Q}\cong K_4^{(2)}(E)_{\mathbb Q}$ is the [report's OB-1](../final-report.md#7-remaining-open-obligations). In four alphabet designs and two encoders, **no 22-term instance touches a genus-one prime**. A genus-zero control prime gets 15–29. See [§3](#3-the-non-split-pilot).

**Elliptic update, 26 December 2026.** See [TREES.md](TREES.md) for the rank-two comparison, [DEFECT.md](DEFECT.md) and [SUMS.md](SUMS.md) for the new restricted fillings, and [PARITY.md](PARITY.md) for the odd graph calculation. Uniform primitive fillings and elliptic vanishing are still open.

**Rank-six update, 26 December 2026.** Read [FILLINGS.md](FILLINGS.md) for the quantitative results and [SQUARE.md](SQUARE.md) for an unbounded family outside the primitive target. See [SYMPLECTIC.md](SYMPLECTIC.md) for the alternate odd projection.

**Quadratic update, 26 December 2026.** See the [fixed correction](CUBE.md), [moment presentation](CIRCLE.md), [matched quartics](EXTENDED.md) and [inverse transfer](TRANSGRESSION.md). The [elliptic rank reduction](ORBIT.md) leaves a [uniform filling problem](FINITE-ORBIT.md). The [full field reduction](SWAP.md) leaves a minus eigenspace to kill in every characteristic and weight.

**Support update, 26 December 2026.** The general purity property below remains open. Under [the relative comparison](RELATIVE.md) and KRS, it holds in characteristic zero through function degree three with only linear and quadratic factors by [torus invariance](PURITY3.md). [Involution descent](CUBICPRIME.md) allows non-Galois cubic points as well and bounds the ambiguity from cyclic cubics. The [six-term map](SIX.md) reaches precisely the [corrected classes](CORRECTION.md) at a single quadratic centre.

## 1. What was checked

| Check | Result | Reproduce |
|---|---|---|
| Archive and Campaign 22 replay | PASS. 339 manifest entries, both certificates, minimum support, parity and 115 native requests | `.venv/bin/python -B verify.py --enumerate` |
| Encabulator 2 full installation | 121 tools listed, 121 self-tests passed, Lean 4.35.0 ready | `python3 -I companions/mcp/install.py --full` in RE2 |
| Encabulator 2 MCP 0.5.0 full installation (22 December 2026) | 134 tools listed, 134 self-tests passed, Lean 4.37.1 ready, `encabulator-linear` installed | the same command |
| KRS statements used by the plan | Def. 7.20 is exactly (39)–(41). Thm 10.9(i) and Cor. 10.13 are stated for all fields. Ex. 10.8 gives $K_4^{(2)}(R_n)=0$. Remark 10.10 says the specialisation map is **not** established, and the plan's Step 3 correctly avoids it | Read §7.3.1 and §10.4–10.5 of the PDF |
| Pilot encoding of (41) | Matches KRS term by term, including $[-abc]$ and $-3[1]$ | [`rel22` in pilot.py](../campaign22/pilot/pilot.py) |
| Relations closed generically | (39), (40) and (41) lie in $\ker\Theta$ over $\mathbb Q(a,b,c)$. Two controls fail as required: $[a]+[1/a]$ and a single flipped sign | [`check_relations.py`](check_relations.py) |
| Step 2 with rational content | The rank on rows whose three slots all move with $x$ equals the rank on all rows touching $x$, with rational primes 2, 3 and 5 present | [`encoder2.py`](encoder2.py) |
| MCP protocol | `core_linear`, `core_witness_check`, `lattice_smith`, `domain_call` (homology) and `exact_matrix` behave as documented over stdio | [`mcp_client.py`](mcp_client.py) with [calls.example.json](calls.example.json) |

**Step 1 can be sourced from KRS alone.** Prop. 10.5(iii) gives $K_3^{(2)}(F)\cong H^1(\Gamma_2(F))=\ker(B_2\to\bigwedge^2)$. The localisation argument of Ex. 10.8, with $K_2^{(1)}=0$, gives $K_3^{(2)}(R_n)=K_3^{(2)}(\mathbb Q)=0$. This removes one citation (Rudenko, Cor. 4.2) from the audit list. Cor. 10.7 also makes $H^1(\Gamma_3(L))\cong K_5^{(3)}(L)$ for $L=R_n(t)$.

## 2. Where the difficulty is

```mermaid
flowchart TD
  BS["Beilinson–Soulé, weight 2, degree 0, char 0: K4^(2)(F)_Q = 0"]
  FG["Every finitely generated E: K4^(2)(E)_Q = 0"]
  SURJ["A(R_n) → A(R_n(t)) onto, every n"]
  G3["(G3): ker J = V0 + R, every n"]
  SPLIT["Split part: all fibres R-rational"]
  NONSPLIT["Non-split primes p: residue K4^(2)(R_n[t]/p)"]
  OB1["First open case: n = 1, p = x² − (y³ − y), K4^(2)(Q(E)) = OB-1"]
  BS -- "colimit" --> FG
  FG -- "KRS Thm 10.9(i), Ex. 10.8, primitive element" --> SURJ
  SURJ -- "plan §3, Steps 1–3 (reviewed, correct)" --> G3
  G3 --> SPLIT
  G3 --> NONSPLIT
  SPLIT -- "expected true: K4^(2)(R_n) = 0, given purity" --> CAL["Calibration only"]
  NONSPLIT --> OB1
```

I reviewed the plan's Steps 1–3 line by line and found no gap. Step 2 (mixed terms cannot hide a condition) holds by the tame-symbol and exterior-product argument given there. It was also confirmed numerically with rational content (§1).

**Why split inputs are calibration.** Theorem 10.9(i) identifies $A(L)/A(R)$ with $\bigoplus_p K_4^{(2)}(R[t]/p)/K_4^{(2)}(R)$, a sum over all nonzero primes of $R[t]$. A linear prime has residue field $R$, so its summand is zero. Suppose the residue of a closed combination is supported on the primes in its divisors. This is the purity property for classes defined over the $S$-integers. It is open for general formal symbols. See [the partial proof](PURITY3.md) for the degree bound. Then every split input lies in $V_0+\mathcal R$, and finite searches can only show how. *Action:* add purity to the claim registry as an explicit dependency, and treat any split failure that survives enlargement as an alarm about KRS, purity or the encoder.

**Why the first open prime is OB-1.** For $n=1$ and $p=x^2-(y^3-y)$, the residue field is the function field of $E:x^2=y^3-y$ over $\mathbb Q$. Localisation on $E$ with $K_4^{(1)}=K_3^{(1)}=0$ on fields gives $K_4^{(2)}(\mathbb Q(E))\cong K_4^{(2)}(E)$. That is the smallest instance of OB-1 from Campaign 1. The two routes meet here. The formal route turns OB-1 into a linear-identity problem whose finite instances the Encabulator can certify. Genus-zero primes are controls: $x^2-y$ has residue field $\mathbb Q(\sqrt y)$, which is rational, and a pointless conic becomes rational after a quadratic constant extension, so transfer applies.

## 3. The non-split pilot

Work over $\mathbb Q(y)(x)$. Every letter is linear in $x$ or free of $x$, except one prime $p$ of degree two in $x$. Ranks are exact. The *p-part* projects the closed space, or a relation family, onto the symbols whose divisor contains $p$. A gap is *inherited* if it comes from the $p$-free sublist and *new* if it needs $p$.

| Arm | Degree bound | Symbols | Symbols touching $p$ | Closed dims needing $p$ | p-part rank: kernel / 3-term / all relations | 22-term instances touching $p$ | Gap (inherited / new) |
|---|---:|---:|---:|---:|---|---:|---|
| Control $x^2-y$ | 3 | 138 | 42 | 22 | 22 / 14 / 22 | 15 | 0 |
| Control $x^2-y$ | 4 | 150 | 48 | 27 | 27 / 16 / 27 | 29 | 0 |
| Elliptic $x^2-(y^3-y)$ | 3 | 138 | 9 | 3 | 3 / 3 / 3 | 0 | 0 |
| Elliptic $x^2-(y^3-y)$ | 4 | 156 | 12 | 4 | 4 / 4 / 4 | 0 | 1 (1 / 0) |
| Elliptic $x^2-(y^3-y)$ | 5 | 165 | 18 | 6 | 6 / 6 / 6 | 0 | 1 (1 / 0) |
| Curve-adapted letters | 4 | 189 | 18 | 6 | 6 / 6 / 6 | 0 | 1 (1 / 0) |
| Curve-adapted letters | 5 | 201 | 24 | 8 | 8 / 8 / 8 | 0 | 1 (1 / 0) |
| Mordell–Weil secants, $x^2-(y^3+17)$, encoder 2 | 3 | 138 | 15 | 5 | 5 / 5 / 5 | 0 | 0 |
| Control $x^2-y$, encoder 2 | 3 | 189 | 45 | 24 | 24 / 15 / 24 | 18 | 2 (2 / 0) |
| **Mordell–Weil alphabet + conics, backward search** (Phase 2), 6 points | — | 405 | 135 | 57 | 57 / 45 / 57 | **18** | **0** |
| same, 8 points | — | 963 | 315 | 137 | 137 / 105 / 137 | **48** | **0** |

**What this establishes.** Every closed direction touching the elliptic prime is a single three-term orbit $[f]+[1-f]+[1-1/f]$. Encabulator 2 certifies this: 3/3 natively at degree 3, and 6/6 at degree 5 through the registered `exact_matrix` fallback after the reduced block exceeded native capacity ([`certify_nonsplit.py`](certify_nonsplit.py)). The full unreduced matrices are certified directly by `encabulator-linear` ([`re2_ranks.py`](re2_ranks.py)), and every gap in the table has a stored certificate (§7, [evidence](evidence/registry.json)). The control prime carries genuine 22-term content, all of it spanned in the list. **These lists contain no information about $K_4^{(2)}(\mathbb Q(E))$.** That's a property of the lists, not a verdict on the group. The secant arm uses lines through rational points of a curve of positive rank, which split $u^2-f(y)$ completely. For example $(y+5)^2-(y^3+17)=-(y-4)(y+1)(y+2)$. That richer local structure still produced no 22-term instance at $p$ under forward enumeration.

**Phase 2 result: backward search.** [`backward.py`](backward.py) fixes $a$ and two cyclic arguments $U, V$ from the list and solves exactly for $b$ and $c$ with no degree cap. [`mordell_weil.py`](mordell_weil.py) runs it on a curve of rank 2. Every rank comes from Encabulator 2's `encabulator-linear`: exact over $\mathbb Q$ at every size, with a certificate that an independent checker replays, and FLINT replays every rank again. The earlier 128-bit core refused the two $J$ matrices (405 and 963 columns) and fell back to modular ranks; both are now exact. $JS=0$ is checked exactly.

| Run | Symbol list | Instances found (outside the forward search) | Instances touching $p$ | Gap |
|---|---|---:|---:|---|
| Control $x^2-y$, degree 3 | degree-bounded | 51 (21) | 28 | 0 |
| Elliptic $x^2-(y^3-y)$, degree 3 | degree-bounded | 47 (27) | 0 | 0 |
| Curve-adapted letters, degree 3 | degree-bounded | 46 (24) | 0 | 0 |
| Elliptic, encoder 2, degree 3 | degree-bounded | 99 (63) | 0 | 3 (3 / 0) |
| Secants $x^2-(y^3+17)$, encoder 2, degree 3 | degree-bounded | 10 (9) | 0 | 0 |
| $x^2-(y^3+17)$, 6 points, 12 secants | secant symbols $\ell\ell'/(D^2p)$ and their $x$-free quotients | 0 | 0 | 0 |
| same, plus the 12 conics that complete near-instances | enlarged by the 18 instances | 18 | **18** | **0** |
| 8 points, 16 secants, plus 30 conics | enlarged by the 46 instances | 46 | **46** | **0** |

1. **Degree-bounded lists are exhausted.** With no degree cap on $b$ and $c$, the backward search finds about twice as many instances as the forward search on every arm. At both genus-one primes it still finds none touching $p$.
2. **One obstruction.** On the Mordell–Weil alphabet, $a$ is a secant symbol $t=\ell\ell'/(D^2p)$, with $\ell$ and $\ell'$ a secant line and its mirror. The search finds 1,440 near-instances, in which $a, b, c, U, V, W$ are all symbols. Each fails in the same seven arguments ($-abc$ and $-WA/U$, $W/(UBC)$ for each rotation), and always for one reason: $1+abc$ has a single irreducible factor of degree 2 in $x$, a new non-split prime ([`check_one_plus_abc.py`](check_one_plus_abc.py): 1,440 of 1,440). Its genus is 2 in 752 cases, 1 in 544, 3 in 96 and 0 in 48.
3. **Conics are free.** For a conic $C$, $K_4^{(2)}(\mathbb Q(C))_{\mathbb Q}=0$ is already known (Quillen's computation for Severi–Brauer curves, Borel, and localization). Admitting the 12 genus-0 primes as letters completes 18 instances, all touching $p$. These are the first 22-term instances at a genus-one prime in this program.
4. **They are needed and they suffice.** On the enlarged list, 57 closed directions need $p$. Three-term relations span 45 of them, and the 22-term relations span the remaining 12. The gap is 0. With 8 points the numbers are 137 directions, 105 spanned by three-term relations and 32 more by 22-term relations, again with gap 0 (963 symbols; the exact ranks take about 3.5 minutes).

What this does not show by itself: the list was built from the instances, so a gap of 0 there could not have come out otherwise. Two further tests do not use them.

5. **Independent symbols** ([`closure_test.py`](closure_test.py)). Two products $A,C$ of letters satisfy $A\equiv\mu C \pmod p$ exactly when their normal forms in $\mathbb Q[E]$ are proportional. Then $B=\gamma A-\alpha C$ is divisible by $p$, and $\gamma A/B$ is a symbol when $B/p$ factors. Bucketing normal forms finds every such pair among products of at most $k$ letters, without reference to any relation. With 6 points and $k=4$ this gives 372 symbols, 138 of them new. On their own, their closed directions are only the three-term orbits (62 of 62). The union with the instance list has 474 symbols and 82 directions needing $p$: three-term relations span 68, all relations span 82, and four further 22-term instances appear across the two lists. The gap is 0.
6. **Prescribing $1+abc$** ([`prescribed.py`](prescribed.py)). Choose a symbol $t$ and set $c=-t/(ab)$, so $1+abc=1-t$ factors by construction. Over the original alphabet with no conics, the only solutions in which $c$ and $V$ are symbols are degenerate: $c=1-1/a$, so that $1+abc=U$ and $W=0$ (720 of 720 with 6 points, for $k=3$ and $k=4$). With 8 points, 1,344 solutions are degenerate. In the other 4, $c$ and $V$ are symbols but $W$ needs a new prime of degree 2 in $x$, of genus 1 or 2: the same obstruction, one step later. **Within these pools the conic letters cannot be dropped.** The genus-zero completions are the only non-degenerate 22-term instances at $p$ found so far.

**Design rule.** For a 22-term instance to touch $p$, some $U=1+a(c-1)$ must be divisible by $p$ while all 22 arguments still factor over the alphabet. Forward enumeration almost never meets both conditions at a genus-one prime. Use the plan's *backward* search instead. Prescribe an argument $p\cdot s/s'$ with $s,s'$ $S$-units, solve for the parameters, and keep instances whose other arguments factor. Run it on the Mordell–Weil alphabet with encoder 2.

## 4. The map

Phases run in order, but Phase 1 can run alongside Phase 2. Each phase lists the Encabulator role and an exit criterion.

### Phase 0 · Lock the reduction

1. **Import audit.** Record exact statements and page numbers for KRS Def. 7.20, Prop. 10.5(iii, v), Ex. 10.8, Thm 10.9(i) and Cor. 10.13 in `claims.json`, as dependencies of the §3 reduction. Add **purity** as an open dependency. Seek an expert reading of KRS §10. It is a preprint.
2. **Encoder 2.** Extend [`encoder2.py`](encoder2.py) to homogeneous divisors with the point at infinity and degree weights. Check that the full and relative kernels agree with encoder 1 on all six Campaign 22 lists, including constants 2 and 3, repeated roots, $[1]$ and zero denominators.
3. **Formalize Steps 2–3** in Lean with Mathlib. *Step 2 is done:* [`lean/BeilinsonSoule/MixedTerms.lean`](../lean/BeilinsonSoule/MixedTerms.lean) proves it in coordinates over any abelian group (`mixed_terms`) and derives the wedge observation from two named tame-symbol facts (`wedgeObservation_of_tame`). `lake build` passes against Mathlib `v4.35.0`, and `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound`. They are pure linear algebra over $\mathbb Q$ plus an evaluation argument. MCP's Lean tools only compile generated recurrences and named groups, so use the installed Lean 4.35.0 compiler with a separate Mathlib project.
4. **Optional: the specialisation map of KRS Remark 10.10.** KRS leave open whether $\mathrm{Li}_3(f(t))\mapsto\mathrm{Li}_3(f(0))$ (or $0$) respects the 22-term relation, and call the check possibly computer-aided. It is a finite case analysis over valuations and leading coefficients of $a,b,c$ at $t=0$. Each stratum yields a parametric combination to certify in $B_3(F)$ with the pilot's relation machinery. The plan's Step 3 does not need it, but it would split $H^1(\Gamma_3(F))\to H^1(\Gamma_3(F(t)))$ and give a second check on the reduction.

*Encabulator:* `core_linear`, `core_rank_check` and `core_witness_check` on reduced blocks through [campaign6/engine.py](../campaign6/engine.py). Use `lattice_smith` and `lattice_homology` for integrality. Use the `ideal` domain (`verifyIdealMembership`) to certify parameter identities.

*Exit:* every imported statement is quoted with a page number, two encoders agree, and the Lean files cover Steps 2–3 with only Mathlib axioms.

### Phase 1 · Split calibration and a library of moves (Campaign 23, re-scoped)

**Update, 26 December 2026.** The [quadratic step](SPLIT.md) is proved by a single unrestricted relation. The [single-centre shortcut](SPLIT-OBSTRUCTION.md) fails. Continue with split cubics. The original search plan follows.

The quadratic family $f=(1-a)(1-b)t/((t-a)(t-b))$ is expected to be decomposable. The goal is the **derivation**, because its moves are what Phase 2 reuses. Proceed as in the [plan](../campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule). Compute $N_P(f)$, search backwards and solve $B_SHv=b$. Then make it symbolic over $\mathbb Q(a,b)$ and list the exceptional strata.

*Encabulator:* minimum-support certificates as in [search.py](../campaign22/search.py). Use `lattice_smith` for parity and content. The homology domain gives gap bases on reduced complexes of at most 24 generators: `constructRationalHomologyBasis`, `verifyRationalHomologyBasis`, and `classifyRationalCycle` ("boundary" means decomposable). Use `multivariate_residue` and `multivariate_roots` to prescreen strata modulo primes, and recompute over $\mathbb Q$.

*Exit:* a symbolic derivation with its strata, plus a list of named moves. Each move comes with input pattern, output pattern and the change in map height.

### Phase 2 · The first open prime (milestone M1)

**M1.** Prove (G3) for every closed combination over $\mathbb Q(y)(x)$ whose only non-split prime is $p_E$, for one elliptic curve $E/\mathbb Q$. Given KRS and purity, $K_4^{(2)}(E)_{\mathbb Q}=0$ implies M1, so a counterexample to M1 is a nonzero class in $K_4^{(2)}(E)_{\mathbb Q}$. The converse also needs a moving lemma: every class of $K_4^{(2)}(\mathbb Q(E))$ is a residue of a combination whose only non-split prime is $p_E$.

1. **Test bed.** Use a curve of positive rank, such as $x^2=y^3+17$, with secant and tangent letters through its rational points, under encoder 2. Keep $x^2-y$ and a pointless conic as controls in every run.
2. **Backward 22-term search at $p$.** *Done for $x^2=y^3+17$; see §3, points 1–6.* §3 has the results: 18 instances at $p_E$ for $E: x^2=y^3+17$, completed by 12 conic letters, with gap 0. The only obstruction is the factor of $1+abc$ (§3, point 2). Next: prescribe $1+abc$ directly, and test closed directions not built from the instances.
3. **Graded problem at $p$.** Contract with $\operatorname{ord}_p$ to get $\sum n_f\operatorname{ord}_p(f)\,f\wedge(1-f)=0$. Produce the five-term witness in $B_2(L)$, which exists by Step 1. Assemble witnesses across primes into one linear system that allows six-boundary changes ([plan, Campaign 24](../campaign22/PLAN.md#24--eliminate-arbitrary-closed-points-over-the-original-field)). Then compute the induction target $\ker(\mathrm{gr}_d J)$ against the image of relations, degree by degree.
4. **Decision.** A rule that is uniform in the curve data proves M1 for that $E$. A new gap that survives every enlargement is a candidate counterexample to Beilinson–Soulé. It needs an invariant that vanishes on all relations and base symbols before anyone may call it more than a cutoff artifact.

*Encabulator:* certify each finite statement on the unreduced matrix with `encabulator-linear`, as in [`build.py`](build.py) and [`re2_ranks.py`](re2_ranks.py), and register the certificate in [the evidence registry](evidence/registry.json). Use `lattice_homology` for torsion in synchronized systems. If a graded dimension really follows a fixed linear transition across a family, `discover_recurrence` and `native_observable` can propose and check the law. A sequence of ranks alone proves nothing.

*Exit:* a symbolic, degree-decreasing rule at $p_E$, or a precisely stated smallest obstruction with its search domain.

### Phase 3 · The uniform induction

Prove the graded equality $\ker(V_d/V_{d-1}\to I_d/I_{d-1})=\operatorname{image}(\mathcal R\cap V_d)$ for every $R_n$ and every prime, with a well-founded decrease after temporary terms cancel. This is a Milnor-type theorem for the formal weight-three complex. No computation replaces it. *Encabulator:* replay each proposed rule on held-out families, measure the decrease before and after each move, and certify the linear lemmas. *Exit:* a written proof, Lean coverage of its linear core, and independent replay of every example.

### Phase 4 · Close and audit (Campaign 26)

Assemble (G3), then the surjectivity, KRS 10.9 and finite-generation steps. Return through $D(F)$ to literal six-chains. Run independent replays, mutation tests and an expert audit of KRS and of purity. **Scope:** this route settles weight 2, degree 0, characteristic 0. Degrees $p<0$ and weights above 2 need higher-weight analogues (KRS Conjecture A). Characteristic $p$ is OB-5.

## 5. Which tool for which question

| Question | Tool | Limits observed | When it fails |
|---|---|---|---|
| Exact rank, kernel, solutions, gap and Smith form at any pilot size | `encabulator-linear` and the `linear_*` MCP tools, through [`encabulator.py`](encabulator.py) | Arbitrary-precision rationals. Every pilot matrix in under 0.2 s, the 963-column Phase 2 matrix in minutes. Each result carries a certificate replayed by an independent checker, and again by `verification/check_linear.py` | Raise `--budget`. The 128-bit [re2 tool](re2/src/main.rs) is superseded |
| Symbol lists, $J$ and $S$ as files | [`build.py`](build.py) (G4) | The research code's own encoders; every factorization certified by `polynomial_factor` | — |
| Curves: points, torsion, group law, secant letters, functions with a divisor | [`curves.py`](curves.py) (G7) | Exact. Integral points up to a stated bound | Generation of $E(\mathbb Q)$ needs descent; not attempted |
| Small checks through MCP | `core_linear`, `core_rank_check`, `core_witness_check` | At most 24×24 | Use the `linear_*` tools or `encabulator-linear` for anything larger |
| Independent replay | FLINT `fmpz_mat` and SymPy | Not Encabulator | — |
| Integral structure, parity, torsion | `lattice_smith`, `lattice_hermite`, `lattice_homology`, `lattice_module` | At most 12×12 and 10,000 transformations | Clear denominators. Choose rows unimodularly when an integral image claim is needed |
| Gap basis of a truncated complex | `domain_call` homology: construct, verify and classify | At most 24 generators per group | Reduce first. Torsion is lost over $\mathbb Q$ |
| Tensor contractions ($\operatorname{ord}_p$, Step 2) on small supports | `domain_call` tensors | 6 axes, extent 24, 4,096 entries | Fine for supports up to about 16 points |
| Factorization, gcd, resultants, parameter identities and strata | `polynomial_factor`, `polynomial_gcd`, `polynomial_resultant`, `parametric_solve` | Up to 12 variables. python-flint or SymPy proposes; `verification/check_polynomial.py` checks with Python integers only | Irreducibility without a cheap certificate is reported as `unchecked` |
| Patterns in families | `discover_quotient`, `discover_recurrence`, `native_*` | Only for a fixed linear model | Treat outputs as proposals |
| Proof bookkeeping | `claims.json` and `tests/audit_claims.py` (historical); [the evidence registry](evidence/registry.json) and `tests/audit_evidence.py` for certified gaps | The audit recomputes every digest and replays every certificate | — |
| Formal proofs | Lean 4.37.1 compiler from the full install, with Mathlib | MCP Lean tools take no user Lean source | Keep imported statements visible as hypotheses |

**Gaps.** [ENCABULATOR-GAPS.md](ENCABULATOR-GAPS.md) lists what the engine cannot yet do for this program, as a ranked feature brief.

**Operational notes.** The server runs at most two workers. Send one request at a time. A `BUSY` reply is not retried for you. Requests are capped at 256 KiB and results at 512 KiB. Treat a capacity or timeout error as *no verdict*.

## 6. Risks

| Risk | Consequence | Mitigation |
|---|---|---|
| A KRS §10 statement is wrong | The (G3) route collapses. The six-class route (Campaigns 14–21) is unaffected | Expert audit. Persistent split failures are the computational alarm |
| Purity fails for formal symbols | Split calibration loses its guarantee. (G3) itself is unaffected | State it as a dependency and look for a proof via $K_5^{(3)}$ of $S$-integers |
| Forward lists never touch the open group | Experiments stay uninformative | Backward search with Mordell–Weil alphabets (§3) |
| Arithmetic capacity | No verdict on growing blocks | FLINT elimination, `exact_matrix` fallback, independent replay |
| Many passing tests mistaken for a proof | Overclaiming | Only Phase 3 can close the problem. A finite run establishes a finite statement |

## 7. Reproduce

From the repository root with the [standard setup](../ENCABULATOR.md#run-now) (Python 3.12, SymPy 1.14.0, python-flint 0.9.0):

~~~sh
.venv/bin/python -B roadmap/check_relations.py
.venv/bin/python -B roadmap/nonsplit.py 3 4
.venv/bin/python -B roadmap/nonsplit.py 3 4 --secant
.venv/bin/python -B roadmap/encoder2.py 3
~~~

With a full Encabulator 2 installation next to this repository:

~~~sh
deps=$(mktemp -d)
../Riemann-Encabulator-2/.mcp-local/venv/bin/python -m pip install --target "$deps" python-flint==0.9.0
PYTHONPATH="$deps" ../Riemann-Encabulator-2/.mcp-local/venv/bin/python -B roadmap/certify_nonsplit.py 3
python3 -I roadmap/mcp_client.py roadmap/calls.example.json
~~~

Phase 2, backward search (exact ranks from `encabulator-linear`, found through `ENCABULATOR_LINEAR`, `PATH` or the full installation next to this repository; a minute per run at degree 3). `--manifest FILE` records the search space and digests of the result:

~~~sh
for arm in 0 1 2 3; do .venv/bin/python -B roadmap/backward.py $arm 3; done
.venv/bin/python -B roadmap/backward.py 1 3 --manifest /tmp/elliptic-d3.json   # equals evidence/search/backward-arm1-d3.json
.venv/bin/python -B roadmap/backward.py 3 3 --encoder2
.venv/bin/python -B roadmap/mordell_weil.py 3
.venv/bin/python -B roadmap/closure_test.py 3 4
.venv/bin/python -B roadmap/prescribed.py 3 3
.venv/bin/python -B roadmap/check_one_plus_abc.py 3
~~~

Matrices, certificates and the evidence audit (issue 48: G4, G6, G7, G10, G15):

~~~sh
.venv/bin/python -B roadmap/build.py pilot wide4 --out /tmp/wide4 --certify --factorizations
.venv/bin/python -B roadmap/build.py arm 1 5 --out /tmp/elliptic-d5
encabulator-linear gap /tmp/elliptic-d5/J.json /tmp/elliptic-d5/S.json --old-columns /tmp/elliptic-d5/old.json
.venv/bin/python -B roadmap/re2_ranks.py --smith 4
python3 -IB roadmap/curves.py check
python3 -IB tests/audit_evidence.py
python3 -IB tests/test_evidence.py
.venv/bin/python -B roadmap/mine.py --reload
.venv/bin/python -B roadmap/evidence.py        # regenerates roadmap/evidence; compare before committing
~~~

`build.py` writes the research code's own $J$ and $S$; for every arm it reproduces the engine fixtures in `qa/integration/beilinson-soule` byte for byte. `tests/audit_evidence.py` recomputes each digest in [the registry](evidence/registry.json) and replays each certificate; `tests/test_evidence.py` changes certificates, inputs and factorizations and checks that the audit fails. [`evidence/search`](evidence/search) holds the search manifests of the control arm (51 instances, 28 at $p$), the elliptic arm (none at $p$ in its search space) and the Mordell–Weil run (18 instances, all at $p$). Each records the search space, its counts and digests of the symbols and instances; a rerun reproduces it byte for byte. `mine.py` proposes recurring pairs of relations from the pilot's decompositions as rewrite candidates and admits each only with a gap certificate ([mined.json](mined.json)).

Lean (Step 2) and the paper:

~~~sh
cd lean && lake exe cache get && lake build && cd ..
cd paper && pdflatex weight-two.tex && cd ..
~~~

Degree 5 in `nonsplit.py` takes several minutes. The curve-adapted arm is the slowest. The degree-5 certification exercises the `exact_matrix` fallback. These scripts read the Campaign 22 encoder and write nothing.
