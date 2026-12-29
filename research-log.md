# Research log (chronological, including errors)

1. **Install.** Ran the full installer: 121/121 self-tests. The MCP server attached to this session
   is the repo's base build (native and Lean backends off). The full install's Lean 4.35.0 binary
   was used directly.
2. **First reply (error).** Called Q(t) "unproven". This is corrected in P0 / C-CORR-1.
3. **Literature.** Fetched Kahn, Déglise and Levine; extracted text with pdftotext; quoted the key
   statements in literature.md. Kahn's 1996 Bass ⇒ BS preprint was not read.
4. **Theorem A**, from the observation that weight-2 residues have weight 1.
5. **Theorem H** (curve reduction), then the Lean skeleton. The first compile failed because core
   Lean has no `Nat.iterate`; fixed by defining a local iterate. Lean then printed only the axioms
   `propext` and `Quot.sound`.
6. **Countermodels** in Lean (`trivialModel`, `fakeModel`).
7. **Engine exclusion queries** E1–E4. E3 initially returned BUSY and was resubmitted unchanged.
8. **Dévissage engine.** The first run truncated the degree window: CURVE steps read degree p−2 one
   level down, so FG3 stayed "open" even under full assumptions. The explanation function also
   recursed into δ ≤ 0. Both are fixed: window widened by 2·DMAX, and base cases are checked at any
   degree. The rerun results are the ones recorded.
9. **Exclusion principles** X1–X5. Route C notes.
10. **Claim registry and audit.** 41 claims; listing which "unconditional" claims rest on unverified
    citations (I-GY, I-HI, I-DEC, I-CAN, I-TR).
11. **P2 draft error.** It contained a false sentence claiming Lean had caught an indexing error in
    an earlier draft. That did not happen; the sentence was replaced with the actual history (item 8).
12. **Round 7 (stacked engine campaign).** Ran S0–S2b with discover_quotient, feeding each verdict back as the next layer; derived Lemma R and X6; recognized S2 forced verdicts as circular; stack reached a fixed point (OB-8).
13. **Round 8 (campaign 2).**
    - Replayed S0–S2b with identical hashes.
    - Built the typed operator library and the quotient families Q0–Q5, and ran the exhaustive word
      search, the strategy grid (6 modes × 5 policies), the word-sum identities, the Campaign A–F
      controls and the adaptive exclusion loop.
    - New results: Prop SA, Prop K (with the Mordell–Weil control), Prop F, X7, X8, D1/D2, A-CORR and
      C-B1. The fixed point is unchanged; OB-9 and OB-10 were added.
    - Discrepancies found and handled:
      - knowledge written from a short-word run is rejected on reuse; only long-word quotient-auto
        knowledge is admitted;
      - the `research` policy refuses observables;
      - a loop status was relabelled from REFUTED to CIRCULAR, because "weight separation" is circular
        as a hypothesis, not refuted;
      - two word-sum weight vectors were wrong in the first draft (the Frobenius middle words were
        double-counted, and a comment on the res∘cor word order was wrong). They were caught before
        any run was recorded as final.

## Campaign 3 (2026-12-20)

- SA-2 correction (user's swap counterexample), classify_word, SA*, Lean BSLinear.lean (axiom-free); Encabulator discover/check records.
- Relation generator: controls close with justified minimal sets; OB-1 fixed point, closing sets need CIRCULAR injectivity.
- Cycle engine (Singular): conventions fixed (tau = t/(t-1)); bugs fixed on the way: empty faces (dim -1) flagged inadmissible, integer division in point generators, double library loading.
- K2 lab: blind 0/13; lambda-guided 7/8 B and 3/5 C with verified certificates; stage-2 escalation did not resolve (3,3), (6,7), (2/3,5); symbolic Totaro formulas.
- E lab: bare-parameter families inadmissible (face s=u=infinity); fractional-linear parametrisation admissible; single-coordinate parameters degenerate; E32 30+15 cycles, dd=0, ker D4 = 0.
- Prop K and novelty audit (campaign3/literature-audit.md).

## Plan rungs S and W2 (2026-12-25)

- [roadmap/PLAN.md](roadmap/PLAN.md) written: three tracks, a ladder of rungs, Encabulator roles, gates.
- **Rung S (KRS Remark 10.10), done for residue characteristic 0.**
  - Method: computed the tropical variety of the 22-term relation's parameter space (gfan 0.6.2: 23 rays, 84 two-dimensional cones, 73 maximal cones), then refined it into 217 strata by the zero sets of the 22 arguments.
  - Result: every stratum specializes to 0 (146), one T3 (54), two T3 (16), or R3 itself (1), modulo inversion.
  - Checks: G1–G3 in SymPy; 98 identities certified by `encabulator-linear solve` and replayed by `check_linear.py`; a box check of completeness independent of gfan's traversal.
  - Bugs found and fixed on the way: the first completeness run dropped monomial generators of initial ideals, so ideals with no torus points looked nonempty (502 of 729 points claimed). The fixed run gives 57 of 729.
  - See [roadmap/specialization/README.md](roadmap/specialization/README.md).
- **Rung W2 started.**
  - Results: the weight-2 encoder (`roadmap/weight2.py`) gives gap 0 on every Campaign 22 list and non-split arm tried, and closes degree by degree. Four entries were added to the evidence registry (`w2-*`).
  - Degree 1 reduces to a simplicial cone.
  - Bug caught by the full-symbol check: the first five-term formula had the last two arguments inverted.
  - See [roadmap/W2.md](roadmap/W2.md).
- **Track C, step 5.1 checked.**
  - The rank deduction holds: a class in $K_4^{(2)}(k(E))_{\mathbb Q}$ has rank at least 3 over $k[E\setminus O]$. The localization step holds over any base field.
  - Calibration: the same argument with $n=2$ is Knudson's Prop. 3.2, and $K_2(A)$ has weight-2 classes of rank 3. So rank alone cannot force vanishing.
  - Two lemmas (sketches): cell stabilizers contribute nothing to $K_{2i}$ for every rank, and central products vanish in $K_4$.
  - Bug caught in the first draft: killing the unipotent radicals of the stabilizers with torus elements fails, because $\mathrm{Aut}(E_L(2,0))$ has a central unipotent part. Lemma 1 goes through the parabolic over $F$ instead.
  - See [roadmap/trackC.md](roadmap/trackC.md).
- **Rung W2 at t-degree 2: proved; gate G-W2 passed.**
  - Theorem W2₂: over any field of characteristic ≠ 2, (G2) holds on symbols of t-degree ≤ 2, using four parametric families of five-term relations whose arguments have t-degree ≤ 2.
  - Key picture: a symbol of t-degree 2 is a triangle on a line of the plane of quadratic forms, and J2 is a boundary map.
  - Key step: one mixed relation gives Rudenko's cocycle relation for the non-split part. Rudenko had said he could not derive his generators from the five-term relation without K-theory; this does it at t-degree ≤ 2.
  - Checks: exact identities and Bloch–Wigner in characteristic 0, including three degenerate strata; exhaustive gap 0 over F₃, F₅, F₇; engine certificates for F₃ and F₅ in the registry.
  - Bugs caught on the way: random test points collided (u = z1) and produced a division by zero, so test points are now drawn distinct.
  - See [roadmap/W2.md](roadmap/W2.md#degree-two-a-proof-by-five-term-relations).
- **Weight 3 at t-degree ≤ 2 (Phase 3 started).**
  - Over F₃ and F₅, the 22-term relations with all arguments of t-degree ≤ 2 close ker J, exhaustively. Over F₅ that is 267,417 instances.
  - One family suffices: E(a,u,w) = R(a, b, u + w/b) with b = g(t) Möbius. It has 22 arguments of degree ≤ 2 and one quadratic. Certificates: w3-deg2-F3, w3-deg2-F5.
  - Step A, proved: triangles with two irreducible vertices drop out of any kernel element.
  - What remains at each irreducible P is a problem on the torus A = k_P^×/k^× alone. Its obstruction Z(A) is 0 for:
    - Z/4 to Z/12, Z/2×Z/2, Z/2×Z/4 and Z/3×Z/3;
    - windows of Z (boundary gaps vanish once relations may reach 4 steps further);
    - Z×Z/2 and Z².
  - Consequence, if Z(A) = 0 for all A and the split part closes: t-degree 2 cannot see K₄⁽²⁾(k_P), so the open case is decided by the degree reduction (Gen₂).
  - A direct test over Q on truncated sets was inconclusive (gap 91 from truncation). That motivated the local model.
  - See [roadmap/W3.md](roadmap/W3.md).
- **Weight 3: the split part and t-degree 3.**
  - **Full-J torus model** ([w3torus.py](roadmap/w3torus.py)). All 22 arguments of every instance of E centred at P give J = 0, so the split and degree-1 arguments are confirmed too.
  - **The split part reduces to that model** over Hilbertian fields: use one irreducible point with torsion Z/2 on each line. With the local closure (L), weight 3 at t-degree ≤ 2 for such fields becomes two statements about abelian groups.
  - **Withdrawn on 26 December 2026.** See the [corrected table](roadmap/W3.md#62-evidence-for-s_t). The original report follows. On Z (window 3, relations to 9) and on Z/2×Z (windows 1 and 2, relations to 5), the relations centred at P reach every split triangle.
    - Smaller relation windows leave a remainder on the single line L_e.
    - On Z/4, Z/6 and Z/8 a remainder survives: 1, 3 and 7 dimensions.
  - **Over F₃, F₅ and F₇** the split part closes using only all-split instances of E.
  - **t-degree 3 over F₃.**
    - Level 2 (primes of degree ≤ 2) closes within degree 3.
    - All symbols give gap 32 with relations of degree ≤ 3, and gap 0 with relations of degree ≤ 4 (928,023 instances, 53 minutes).
  - **The identity ℓaℓbℓc = P·ℓ(a+b+c) + R mod P = t² − D** shows the additive structure enters at t-degree 3, so the local model there is not a functor of the torus.
  - See [roadmap/W3.md §6](roadmap/W3.md#6-first-tests-of-the-split-part-and-of-t-degree-3).
- **Weight 3: reproducibility pass.**
  - Every table of [roadmap/W3.md](roadmap/W3.md) is now recomputed by one script, [w3tables.py](roadmap/w3tables.py), into [evidence/w3-tables.json](roadmap/evidence/w3-tables.json). Its quick rows run in CI through `tests/test_plan.py`.
  - The random-projection rank now uses python-flint only, matching the pinned dependencies. It reproduces every earlier number.
  - The checks that lived in scratch scripts are now subcommands: `w3deg2.py stepA` and `--constant`, and `w3torus.py splitcentre`.
  - **One correction.** The earlier "which constant" figures (gap 60 for a = 1, 10 for a = −1 over F₅) came from a scratch search over a different subfamily. Within E over F₅, a = 2 or a = 3 alone gives gap 0, and a = −1 alone gives gap 20.
  - The split-centre model is recorded as a negative result: gaps 12, 31, 60 on Z/4, Z/6, Z/8.
- **Weight 3: the local problem (L), proved for ℤ.**
  - **Edge model.** Modulo three-term relations, the P-local symbols are free on edges (X, Y). The kernel is ker ∂ with ∂(X, Y) = (1_Y − 1_X) ⊗ 1_X.
  - **Invariant form.** Equivalently, the kernel is the space of functions f(u, v, c) on A³ that are invariant under u ↦ c − u and v ↦ c − v and have zero u- and c-marginals, that is (I_u I_c)^G. It is a module over Q[A³]^G and functorial in A.
  - **Checks of the models.** [w3ring.py](roadmap/w3ring.py) checks that the three models agree on eleven finite groups.
  - **(L) fails for Z/3.** There dim K = 1 and no instance is valid. This is harmless, because A_P always contains θ of order 2.
  - **Theorem: (L) holds for A = ℤ.**
    - K(ℤ) = Δ̃·Λ is free of rank one.
    - Each basis element Δ̃·b(α, β)·dᵐ has a single edge of top type.
    - Three families of instances, F(r, k), G(k) and J(s, j), have single top edges of every other type.
    - The identity 2Δ̃ = −[ε(−1,1,0,1) + ε(−1,2,0,0) + ε(0,3,2,−1)] covers the last type.
    - A top-type induction finishes the proof.
    - [w3z.py](roadmap/w3z.py) checks the lemmas up to radius 60. It also reduces a kernel basis computed independently on |t| ≤ 11 (dimension 1,430) to instances of E.
  - **Open.** (L) for ℤ×ℤ/2 (five Fourier pieces, each of rank one) and ℤ/2×ℤ^r (needs the structure conjecture K = Σ Λ·Δ(a, b), checked on eleven finite groups). The split statement (S_T) is not proved.
  - See [roadmap/W3.md §7](roadmap/W3.md#7-the-local-problem-in-closed-form-and-a-proof-of-l-for-mathbb-z).
- **Handover (25 December 2026).**
  - [HANDOVER.md](HANDOVER.md) records:
    - the status and what is established, with checks;
    - the open problems in order, each with a first step;
    - the decisions reserved for the owner;
    - setup and every check;
    - a map of the repository and the lessons that cost time.
  - [AGENTS.md](AGENTS.md) (imported by CLAUDE.md) sets the conventions for coding agents.
  - [tests/test_links.py](tests/test_links.py) now checks in CI every relative link and heading anchor in the Markdown files.
  - `w3z.py` gains the search tools that found Lemmas C and D, `tops` and `lp`.
  - The Fourier decomposition of $K(\mathbb Z\times\mathbb Z/2)$ in W3.md §7.4 is flagged as not yet checked by a script.

## Local closure for $\mathbb Z\times\mathbb Z/2$ (26 December 2026)

- **Proved.** Every finitely supported rational cycle in the local edge model for $\mathbb Z\times\mathbb Z/2$ is a linear combination of local parts of valid instances of $E$. See [L-Z-C2.md](roadmap/L-Z-C2.md).
- **Method.** The [reducer](roadmap/w3_z_c2.py) orders edges first by span, then by point widths, interval and bits. At the two largest separations the boundary gives the equalities needed to remove the leading edges. Explicit identities handle the smallest spans. This avoids reliance on the Fourier proposal recorded on 25 December.
- **Scope correction.** The split step allows a choice of centre, whereas (L) applies at a prescribed centre. The torsion can then be larger. For instance, $1+i$ has order four modulo $\mathbb Q^\times$ in $\mathbb Q(i)^\times$. See [W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j).
- **Checks.** Through width 60 the comparison against the repository model checked 14,048 instances, counting repeats. On $[0,10]\times\mathbb Z/2$ there are 1,662 edges. The reducer reconstructed all 1,241 independently computed kernel basis vectors using 1,259 distinct valid instances. Encabulator found gap zero and the independent checker replayed its certificate.
- **Reproduction.** Run the first two commands in the [repository environment](HANDOVER.md#5-set-up-and-check-everything). The last command also requires a full Encabulator installation at the indicated path.

~~~sh
.venv/bin/python -B roadmap/w3_z_c2.py check 60 --repo .
.venv/bin/python -B roadmap/w3_z_c2.py window 10 --repo .
.venv/bin/python -B roadmap/w3_z_c2.py window 10 --repo . --engine ../Riemann-Encabulator-2
~~~

**Open at this stage.** Higher free rank, other local torsion, (S$_T$) and the higher degree reductions. The split question is updated below. The [full plan](roadmap/VANISHING.md) places the weight-two work in the wider vanishing problem.
- **Stored evidence.** Six new `local-z-c2-w*` entries in [the registry](roadmap/evidence/registry.json) record the actual edge and instance lists, exact matrices and gap certificates. [Tests](tests/test_plan.py) reconstruct the matrices from the original symbolic model. The pilot generator now preserves entries owned by other producers. The earlier evidence and claims are unchanged.
- **Plan.** [VANISHING.md](roadmap/VANISHING.md) reduces the rational field target to a translation problem in genuine motivic degree one at every weight at least three. This is an open problem. A proposed split search first normalizes one label to zero and works with at most three free directions.

### 26 December 2026 · Correcting the split calculation and proving (S)

- **Error.** Lifting the rank-one local witnesses left split terms that disagreed with the old window results. The old `split_reach` silently erased exterior coordinates on lines with sums outside the relation window. Even at fixed labels this changes the span. That invalidates the earlier inference about $L_e$ and wider windows.
- **Correction.** [The revised script](roadmap/w3torus.py) includes every exterior term, eliminates three-term sums and works exactly over the rationals. All eleven `w3torus.py split` rows were rerun. [The data](roadmap/evidence/w3-tables.json) retain the finite cyclic entries and update the eight window entries, including timings. [W3 §6.2](roadmap/W3.md#62-evidence-for-s_t) keeps the old and new results side by side. At radii one and three on $C_2\times\mathbb Z$ the corrected gap is five. The tests independently construct a full matrix for a smaller window. Modular rank differences elsewhere are now explicitly identified as evidence.
- **Fixed-centre method ruled out.** The [functional on four labels](roadmap/SPLIT-OBSTRUCTION.md) detects a split triangle while killing all fixed-centre instances. It includes a witness over $\mathbb Q$ with $P=t^2-2$. This ends the proposed one-centre search even in rank one.
- **Split part proved.** The same witness reduces by the distribution identity. Keeping the last two parameters constant in the general relation gives [one substitution for every split quadratic](roadmap/SPLIT.md), including repeated fibres. This proves (S) over every field with unrestricted KRS relations. The stronger generation statement with $E$ alone remains open. [The full plan](roadmap/VANISHING.md) now prioritizes general (L), cubic descent and an independent route for all weights.

~~~sh
.venv/bin/python -B roadmap/w3_obstruction.py
.venv/bin/python -B roadmap/w3_split.py
.venv/bin/python -B roadmap/w3torus.py split 2,0 1 3
~~~

### 26 December 2026 · Local classification, degree descent and the full target

- **Correction.** [Conjecture 7.4](roadmap/W3.md#74-what-remains-for-l) fails in free rank two. The [fourth moment](roadmap/LOCAL-RANK-TWO.md#6-why-the-product-generators-do-not-suffice) of one valid relation is 48, whereas every proposed generator gives zero. The earlier finite tests stand.
- **Local proof.** [Span descent](roadmap/RANK.md), [the six-column rectangle](roadmap/SKEW.md), [the alternating witness](roadmap/WEDGE.md) and [the unit argument](roadmap/LOCAL.md) give the free-rank induction. An [independent unit proof](roadmap/UNIT.md) supports the direct reducer. [Fourier analysis](roadmap/FINITE.md) supplies every finite base except $C_3$. A [five-column identity](roadmap/DEGREE-TWO.md#1-complete-local-theorem) handles slices in $\mathbb Z\oplus C_3$. This proves (L) for every abelian group except $C_3$ itself.
- **Degree two.** [Unrestricted (G3) through degree two](roadmap/DEGREE-TWO.md) follows for every field. Added three [registry](roadmap/evidence/registry.json) entries, local-c4, local-c6 and w3-deg2-F2. The last covers the exceptional field by an independent complete rank calculation. No existing certificate changed.
- **Higher degrees.** The [cubic triangle](roadmap/CUBIC.md) lowers split cubics in every characteristic. See also [the mixed calculations](roadmap/MIXED.md). The [quartic table](roadmap/CUBIC.md#6-a-quartic-relation-and-its-remaining-terms) retains all three possible quartic terms.
- **All weights.** [The higher Chow argument](roadmap/HORNER.md) isolates the unknown group on the sign component of a smooth open. The dimension bound and [translation problem](roadmap/VANISHING.md) remain open. No general vanishing is claimed.

### 26 December 2026 · A reduction for mixed cubic fibres

- **Sign check.** The second distinguished term of [the mixed identity](roadmap/MIXED.md#31-move-the-rational-one-point-arbitrarily) has coefficient $+1$. An attempted sign-reversing loop failed. The correct equality identifies orientation classes, and closedness removes three-pair terms. [The encoder check](roadmap/w3_quartic.py) includes the sign.
- **Two pairs.** The [symmetric cocycle](roadmap/TWO-PAIRS.md) and a finite comparison of merge orders remove two-pair cubics in closed inputs at prime level two. The [finite test](roadmap/w3_pairs.py) checks the relations against the boundary.
- **One pair.** The [remaining triangle problem](roadmap/ONE-PAIR.md) uses the torus group and the geometry of the pencil. The [finite tests](roadmap/w3_one.py) have zero gap for the five stated fields. The universal implication remains open. [Translation and reflection](roadmap/TRANSLATION.md) give individual descent when the pair is purely inseparable.

### 26 December 2026 · Correcting cubic symbols and confining residues

- **Configurations.** The [six-term computation](roadmap/SIX.md) gives an alternating cocycle and explicit finite-field primitives. Normalizing a cocycle to vanish on four concyclic points alone imposes no restriction on the minus dual. The [correction proof](roadmap/CORRECTION.md) identifies its exact image using the annihilator of the lower-degree tensors. Run `python3 -IB roadmap/w3_six.py` for the exchange and moment signs.
- **Comparison.** [Relative formal cycles](roadmap/RELATIVE.md) use weight-two specialization and transfer even when the weight-two differential has a kernel. At a bad evaluation point discard the nonunit symbols in the base correction.
- **Support.** In characteristic zero and degree at most three, [torus orbits](roadmap/PURITY3.md) and [involutions](roadmap/CUBICPRIME.md) bound possible residues, conditional on the cited comparisons. The sole nonsplit primes $t^2-y$ and $t^3-y$ over $\mathbb Q(y)$ each give zero in that range. The elliptic example, full generation, general purity and the [all-weight bound](roadmap/HORNER.md) remain open.

### 26 December 2026 · Quadratic maps and the elliptic obstruction

- Added the [twelve-column identity](roadmap/CUBE.md) and registered the [new solve](roadmap/evidence/w3-cube/solve.json). The registry now also replays the target vector. No earlier certificate was replaced. The fixed correction uses at most 216 quadratic occurrences per oriented cubic.
- Verified 28 elliptic boundaries and detected 156 omissions of nonzero-moment faces. The [quartic calculation](roadmap/EXTENDED.md) handles a matched family, including a rational example. These tests do not establish that arbitrary cycles bound.
- Wrote the [presentation modulo concyclic tuples](roadmap/CIRCLE.md) and the [inverse by transfer](roadmap/TRANSGRESSION.md). The proposed chain model requires review of edge identifications and scale. The full transfer image has no proved one-pair cubic bound.
- The [orbit argument](roadmap/ORBIT.md) and Schlichting's stability range isolate rank five on the punctured elliptic curve. The [finite-characteristic fillings](roadmap/FINITE-ORBIT.md) still need a uniform support bound. The cut test only checks the incidence calculation.
- Corrected [the scope of quadratic tests](roadmap/CORRECTION.md#5-the-endomorphism-at-a-quadratic-point). The [independent copies argument](roadmap/SWAP.md) reduces all fields to one quadratic test per characteristic in each weight. The tests, the elliptic case and the full conjecture remain open.

Reproduce from the repository root with the engine installed.

    .venv/bin/python -B roadmap/w3_cube.py
    .venv/bin/python -B roadmap/w3_extended.py
    .venv/bin/python -B roadmap/w3_elliptic.py --full
    .venv/bin/python -B roadmap/orbit_cuts.py --engine

### 26 December 2026 · Rank-six support and an obstruction from products

- Proved a [uniform slope bound](roadmap/HN.md) in the draft and reduced the support problem to [simple chambers](roadmap/SPLIT-LOCUS.md). The remaining count is unbounded on unrestricted inputs.
- Gave [arithmetic size estimates](roadmap/FILLINGS.md) and added the rank-six apartment matrix, parity column and [new certificate](roadmap/evidence/rank-six/gap.json). Replaying regenerates both inputs. No earlier evidence changed. The 1,800 by 720 matrix has rank 719. The constructed boundary has minimum 719 and all three tested single-panel errors are detected.
- The [explicit square](roadmap/SQUARE.md) shows that the primitive hypothesis cannot be dropped. The [frame calculation](roadmap/FRAMES.md) gives acyclicity through degree two at size eight. The stronger degree-three statement would fail by the [symplectic calculation](roadmap/SYMPLECTIC.md). The image of the odd transgression in primitive weight two remains open, as do the requested uniform bound and the conjecture.

Reproduce the finite result and independently replay its certificate.

    .venv/bin/python -B roadmap/rank_six.py --engine
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py roadmap/evidence/rank-six/{gap,J,S}.json

### 26 December 2026 · Odd periods and explicit elliptic fillings

- Reduced the frame coinvariants to [graph loops](roadmap/PERIODS.md) and constructed [independent loops of zero period](roadmap/PARITY.md) after the faithful order-six projection. The odd primitive map is open.
- Derived a [rank-two cubical presentation](roadmap/TREES.md) and a [fixed-mark filling bound](roadmap/TREE-BOUNDS.md). The bound depends on the residue field size.
- Found [explicit five-cube fillings](roadmap/DEFECT.md) and a [separation argument](roadmap/SUMS.md) up to eight sums with pairwise nontorsion differences, for inputs of defect at most two. The tested odd nine-sum window has gap one modulo the specified fillings. Added the odd-sums matrices and certificate and left earlier evidence untouched. The elliptic case and full conjecture are open.

    .venv/bin/python -B roadmap/elliptic_sums.py --engine
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py roadmap/evidence/odd-sums/{gap,J,S}.json

### 26 December 2026 · Odd replay correction and the full field plan

- Reproduced the [PR #9](https://github.com/HMarcusWH/beilinson-soule-encabulator/pull/9) bug with Python optimization. The command returned success without running the odd calculation or generating files. The graph and algebra checks were disabled too. The one-pair calculation lost its dictionary updates, the rank-six script skipped corrupted panels and the test runner could skip subprocesses. Discard reports from these optimized paths.
- Required assertions on these paths, separated execution from assertions and checked fresh odd output with a second replay. [Tests](tests/test_plan.py) cover optimization, incomplete output, disagreeing replay and reuse of an existing destination. The [native replay](roadmap/SUMS.md#5-from-the-certificate-to-the-full-cycle) matched all three archived files byte for byte. No evidence changed.
- Verified the slot minima and the full signed cycle, including the cone correction. The [plan](roadmap/CLOSURE.md) gives a draft reduction of the defect-three search and a disjoint-translate criterion for all weights. The geometric filling, the universal rank upper bound and the conjecture remain open.
- [The first CI run](https://github.com/HMarcusWH/beilinson-soule-encabulator/actions/runs/51889825219) completed the full registry audit and timed out during the mutation suite. Keep the full audit in CI. Use identical copies of just the two affected fixtures for the mutation suite's positive and negative controls. Check the registry format explicitly even under optimization.

    .venv/bin/python -B tests/test_plan.py
    .venv/bin/python -B roadmap/elliptic_sums.py --engine --generate "$(mktemp -d)/odd-sums"
    python3 -IB tests/audit_evidence.py --engine ../Riemann-Encabulator-2 --python-only --require-recheck
    python3 -IB tests/test_evidence.py ../Riemann-Encabulator-2
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py roadmap/evidence/odd-sums/{gap,J,S}.json

## 26 December 2026 · A complete filling of the corrected elliptic cycle

- The [reduced pencil construction](roadmap/PENCILS.md) gives a rational five-chain of 557 listed terms. The Encabulator chose five of 38 pencils on the projected system. A second solve on all 1,796 rows returned the same lifted coefficients, with exactly 324 nonzero boundary terms. Registered both new solves and the chain. The earlier odd-sums gap refers to its original columns and remains unchanged.
- The [separate replay](roadmap/replay_pencils.py) rebuilds the input by Vandermonde factorization and derives every signed face. Added missing-face and changed-sign controls. The all-sums interval test fills all 120 directions at radius eight, using exact ranks on the union of rows and on the outside rows.
- [Cyclic support](roadmap/CYCLIC.md) uses the triangle formula, checked on free labels in every order. [Variation](roadmap/VARIATION.md) addresses the image of all defect-at-most-two inputs by specialization. These arguments depend on the indicated comparisons. Neither gives a uniform filling size.
- [Defect four reduces to three](roadmap/DESCENT.md). The [connecting calculation](roadmap/SINGLETON.md) gives a common reflection for lifts of arbitrary three-plus-one sums subject to the comparisons. Cancellation across pencils, the general elliptic case and [full vanishing](roadmap/CLOSURE.md) remain open.

    .venv/bin/python -B roadmap/elliptic_fill.py --windows
    .venv/bin/python -B roadmap/elliptic_fill.py --generate "$(mktemp -d)/pencil-solve"
    python3 -IB roadmap/replay_pencils.py
    .venv/bin/python -B roadmap/elliptic_triangle.py
    .venv/bin/python -B tests/test_plan.py
    python3 -IB tests/audit_evidence.py --engine ../Riemann-Encabulator-2 --python-only --require-recheck

## 26 December 2026 · Switching cubic pencils

- The [signed graph](roadmap/SWITCHES.md) now records both the marked three-cell and the complete fibre triple. Ignoring either end changes the problem. On the formal graph the even calculation leaves 36 directions. The odd ranks are 174 and 906 in 1,080 coordinates. The [registered gap](roadmap/evidence/pencil-switch/gap.json) uses the 906 selected columns. The reconstruction checks all 1,620 projected square columns, the projector on fibre triples and both stored inputs. The older evidence is unchanged.
- [Every odd relative cycle lifts modulo translation](roadmap/LOWER-LIFT.md). The one-root equations and the pair-difference condition both follow from closedness. The proof of the centered wedge identity uses division by two in the group. The tests include small odd groups, the signed volume on a free basis and rejection of an incomplete square.
- The [detection](roadmap/COINVARIANTS.md), [family](roadmap/FAMILY-QUOTIENT.md) and [volume](roadmap/VOLUME.md) arguments are research drafts. The vanishing claim for absolute classes with zero complete-fibre deletion depends on these comparisons.
- The [quartic relation](roadmap/QUARTIC-SWITCH.md) supplies full boundaries on the remaining four-fibre symbols. A direct cone of a switch leaves three additional terms. The [quotient by higher boundaries](roadmap/CLOSURE.md#2-what-would-close-the-elliptic-case) and the all-weight upper bound remain open.

    dest=$(mktemp -d)/pencil-switch
    .venv/bin/python -B roadmap/elliptic_switch.py --both --generate "$dest"
    diff -r roadmap/evidence/pencil-switch "$dest"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/{gap,J,S}.json
    .venv/bin/python -B tests/test_plan.py

## 26 December 2026 · Quartic generation on complete torsion triples

- **Scope.** The [support theorem](roadmap/QUARTIC-FOUR.md) treats each complete triple contained in a translate of three- or four-torsion. On three-torsion both formal ranks are 20. The four-torsion calculation uses exact polynomial determinants. Norms alone admitted spurious common roots from opposite choices of the imaginary unit. Testing the mixed minor as well leaves just $j=0,237276/625,1728$ for supported quartets.
- **Failed restriction.** Keeping only the admissible supported quartets with supported fifth pair gives ranks 0 and 1 where two are needed on each of the first two curves. Keep all auxiliary rows and take combinations cancelling them. The [four lifted columns](roadmap/evidence/quartic-four/lifts.json) use ten signed terms in total. The [registered gap](roadmap/evidence/quartic-four/gap.json) is zero in 166 coordinates. Existing certificates are unchanged. The replay rejects a missing term and a reversed sign.
- **Unrestricted inputs.** [The plane construction](roadmap/QUINTIC.md) identifies the five pencils and proves exactness for marked lists retaining the total. [Each distinguished pair](roadmap/PAIR-LINK.md) admits odd link fillings for a lift closed on the marked-pair rows. Finitely many prescribed classes can be eliminated, with new classes allowed. Global compatibility and general quartic generation remain open.
- **Comparisons.** Subject to the comparisons the [lower image calculation](roadmap/LOW-IMAGE.md) covers the extra translation terms. Thus the quotient by all higher boundaries is exactly the absolute group. Equating that image of boundaries with the quartic span would need a further argument. Neither general elliptic vanishing nor the [all-weight upper bound](roadmap/CLOSURE.md#3-a-rank-test-that-reaches-every-weight) follows from the supported calculation.

    .venv/bin/python -B roadmap/elliptic_three.py --engine
    dest=$(mktemp -d)/quartic-four
    .venv/bin/python -B roadmap/elliptic_quartic.py --generate "$dest"
    diff -r roadmap/evidence/quartic-four "$dest"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/{gap,J,S}.json
    .venv/bin/python -B tests/test_plan.py

## 26 December 2026 · Uniform pair weights fail

The attempt to force marked-pair cancellation by choosing uniform pair weights independently at each complete triple leaves only zero switch output in the odd quotient. [The reconstruction formula](roadmap/QUARTIC-SWITCH.md#7-why-uniform-markings-cannot-work) separates the two eigenvalues. On the formal graph the ranks of the two output parts are 15 and 24. The stacked centred sums have rank 496 on 540 oriented switch coordinates with reversal signs. The check uses integer matrix identities and independent rational ranks. It leaves the global lift problem open.

    .venv/bin/python -B roadmap/elliptic_moments.py --engine

## 26 December 2026 · Simultaneous cancellation with nonuniform markings

- **First obstruction.** [The change of lift](roadmap/MARKED-PAIRS.md) is generated by triangles changing one row. The new registered certificate gives ranks 39 and 501 in 540 coordinates. The conversion of the error to stars has a linear bound. The required companion decomposition is open.
- **Failed stronger assertion.** [A fixed closed lift need not glue](roadmap/PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift). The exterior volume already detects classes among lifts of zero. It can be removed within that same kernel.
- **Reduction.** [The simultaneous descent](roadmap/BALANCED.md) handles ties by two cones and isolated exceptions by [six directions](roadmap/FRESH-LABELS.md). The mixed numerical test has ranks 15 and 105 on 120 edges. Deleting a triangle entry must fail. All other terms of each quartic remain in the calculation. The surviving cases include torsion. [One mark replacement](roadmap/FIFTH-DEFECT.md) gives another reduction for higher boundaries. Neither elliptic nor full field vanishing is concluded.

    dest=$(mktemp -d)/marked-pairs
    .venv/bin/python -B roadmap/elliptic_marked.py --generate "$dest"
    diff -r roadmap/evidence/marked-pairs "$dest"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/{gap,J,S}.json
    .venv/bin/python -B roadmap/elliptic_balance.py --engine
    .venv/bin/python -B tests/test_plan.py

## 26 December 2026 · Companion moves and exceptional switches

- **Finite lists.** [The companion construction](roadmap/COMPANIONS.md) removes $\rho h$ on every prescribed finite list of pair classes while preserving previously cleared classes. Iterating gives locally finite quartic coefficients. The exact quotient at infinity records the missing finite-support step. A separate reflection argument reduces stars to labels minimal in both frames. A single star need not vanish.
- **Large height.** [Commuting the short steps](roadmap/PRISM-DESCENT.md) handles two high patterns. The [other two](roadmap/HIGH-SWITCHES.md) use the [four-direction lemma](roadmap/FOUR-DIRECTIONS.md), [prescribed entries](roadmap/SPLIT-GRADES.md) and a 134-term zero-output correction. Checking both ends of all formal switches raised the provisional coefficient bound from nine to ten. The new certificate records all 1,095 equations. The routines reject dropped terms and a wrong leading vector.
- **Scope.** The finite reduction assumes a finite closed lift. Its bounded remainder includes torsion. [Three cap differences](roadmap/EXTRA-BOUNDARIES.md) per four-cell orbit cover the extra defect-four possibilities. Neither the elliptic case nor the all-weight bound is settled.

    dest=$(mktemp -d)/peak-switch
    .venv/bin/python -B roadmap/elliptic_peak.py --generate "$dest"
    diff -r roadmap/evidence/peak-switch "$dest"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/{solve,matrix,target}.json
    .venv/bin/python -B roadmap/elliptic_cones.py
    .venv/bin/python -B roadmap/elliptic_prism.py
    .venv/bin/python -B tests/test_plan.py

## 26 December 2026 · Direct descent on complete triples

- **Finite proof.** [Energy of nine entries](roadmap/FIBRE-ENERGY.md) replaces the marked-lift hypothesis with the two original kernel equations. The 594 boxes cover all integral grades. Eight have no regular vertices. Each other box has a tree of strict reductions. [Residual grades](roadmap/RESIDUAL-GRADES.md) account for repeated characters and cyclic compatibility.
- **Correction during the derivation.** Cancelling auxiliary replacements at the two old pencils alone leaves their opposite ends. The 240 extreme-preserving columns have rank 39. At fixed extremes the four-point identity makes the remaining incidences a sum of triangles, after which the slot cones cancel both ends. The bound $2\cdot10^{11}$ allows for all auxiliary labels in this step.
- **Independent reductions.** [Rank three](roadmap/LOW-SWITCHES.md) can be forced over any finite span for closed lifts. [The finite companion test](roadmap/FINITE-COMPANIONS.md) has a mixed tensor modulo symmetric rectangles. A rectangle loop has nonzero raw tensor. [Cap triangles](roadmap/CAP-RELATIONS.md) have rank 17 on 24 edge symbols.
- **Scope.** The bounded scalar energy includes all torsion. The moving argument introduces new labels. No simultaneous termination, general elliptic generation or all-weight upper bound is claimed. No evidence files or registered claims changed.

    .venv/bin/python -B roadmap/elliptic_energy.py --engine
    .venv/bin/python -B roadmap/elliptic_rank.py
    python3 -IB roadmap/elliptic_caps.py
    .venv/bin/python -B tests/test_plan.py

## 26 December 2026 · Finite lifts, cyclic torsion and the linear rank test

- **Four source checks.** [The comparison table](roadmap/CLOSURE.md#checking-both-bounds-on-the-same-input) records the Zeta revisions and the direction of their implications. The upper and lower bounds must concern the same quotient and witnesses.
- **Marked case.** [The full multiplicative calculation](roadmap/FINITE-LIFT.md) cancels every mixed tensor using finite symmetric rectangles. Keeping the evaluation points free introduces an extra term which telescopes around the loop. The comparison matrix has ranks 17 and 18 before and after the formal sigma rows. Every four-list interpolates. A five-list can fail at one derivative. The face deleting the duplicate in the six-list identity requires an actual interpolant.
- **Torsion.** [The five-torsion proof](roadmap/TORSION-REDUCTION.md) classifies 3,022 algebraic parameter cases and supplies 12 independent lifts for the nine-row model. [The cyclic cubic pencil](roadmap/HESSIAN.md) admits a finite Fourier proof at every torsion order. The diagonal quotient handles the ambiguity at three. The same matrices annihilate an explicit family of finite differences for points of infinite order.
- **All weights.** [One-prime inputs](roadmap/TRANSLATE-BOUND.md) suffice for a linear rank criterion. Nonzero square-zero laws would have tensor rank $n^2$ on the tested square, even though all internal products vanish. [Geometric cuts](roadmap/TRANSLATE-CHAINS.md) reduce a first failure to unsplit supports subject to comparison. The implemented product families have zero relative rank increase in weights three and four in characteristics zero, two and three.
- **Scope.** The first marked test still needs degree-two replacements, the closed lift needs a simultaneous filling, and the general rank inequality is open. No stored evidence or claim registry entries were changed.

    .venv/bin/python -B roadmap/elliptic_lift.py --engine
    .venv/bin/python -B roadmap/elliptic_torsion.py --classify --engine
    .venv/bin/python -B roadmap/translate_chains.py --engine
    .venv/bin/python -B roadmap/elliptic_hessian.py
    .venv/bin/python -B tests/test_plan.py

## 26 December 2026 · Single-point changes, simple lists and dilation

**New reductions, 26 December 2026.** The [one-point calculation](roadmap/ONE-POINT.md) descends the entire Gram matrix and leaves a relation among degree-three classes with two different lattice completions. The primitive image of the associated conjugation prisms is open. In the cubical approach [cyclic pencils](roadmap/CYCLIC-EXTENSION.md) can be removed modulo full boundaries under the comparison assumptions. The [derivative period](roadmap/DERIVATIVE-LIFTS.md) vanishes on actual switch errors, allowing a terminating reduction to lists of distinct points. This leaves generation by the reduced rectangles and simultaneous filling.

In characteristic $p$, [partial Frobenius](roadmap/FROBENIUS-PRODUCTS.md) gives all weights on products of two curves over $\overline{\mathbb F}_p$ and weight two for arbitrarily many factors with Jacobians split into elliptic curves up to isogeny. It does not cover arbitrary finite extensions. In each characteristic the [dilation criterion](roadmap/PRIMITIVE-LAWS.md) gives an injective operator $\sigma-2$ with cokernel of dimension zero or countably infinite. The universal finite dimension bound is unproved.

## 26 December 2026 · First failure, cofinal specializations and projective models

**Exact matrix size, 26 December 2026.** A first failure of weight $q$ in $K$-degree $n\ge 2q$ must have [a nonzero top cycle in size $n+1$](roadmap/FIRST-ORBIT.md). Derived base change along rank removes constants and excludes all smaller sizes. Its stabilization in size $n+2$ would have [large fillings](roadmap/COFINAL-FILLINGS.md) on every specialization of an explicit sequence. Finding $o(\log M)$ support along a subsequence for each primitive input is equivalent to full vanishing. This upper estimate is open.

**Geometric restrictions.** In dimension at least two a first failure in transcendence degree can be carried to [a simply connected model with ample canonical bundle](roadmap/DIAGONAL.md#7-synchronizing-the-fibres-in-characteristic-zero) in the same dimension. The proof compares several Albanese fibres, matching their contributions by convolution in characteristic zero. In positive characteristic a [single Frobenius correspondence](roadmap/DIAGONAL.md#4-an-explicit-correspondence-when-the-weight-is-at-least-the-dimension) suffices to test each surface in every weight. Weight two through motivic degree one holds on [all powers of one genus-two curve](roadmap/ABELIAN-TYPE.md) over $\overline{\mathbb F}_p$. The wider abelian-type assertion depends on the preprint input specified there.

**Elliptic restrictions.** The odd prism map factors through [simultaneous top cycles](roadmap/FIRST-ORBIT.md#5-what-the-elliptic-prisms-must-carry), killing contributions from virtually isotropic-subspace-preserving groups. [Private points and shared faces](roadmap/PRIVATE-POINTS.md) give further sufficient cases of the simple-list test. The general odd primitive image and mixed-sign cancellations remain open.

These are written arguments for review. The stored finite evidence and claim registry are unchanged. The four Zeta source comparisons enter through [the choice of a common witness](roadmap/CLOSURE.md#checking-both-bounds-on-the-same-input). No analytic estimate is imported.

## 26 December 2026 · Uniform moving, chamber graphs and generation

**Fixed boundaries.** The [projective-line relation](roadmap/FOUR-MARKS.md) removes both the four-mark and three-mark obstructions. For each fixed finite set $T$, restricting every cube to at most two marks in $T$ induces an isomorphism on fourth homology. The proof transports one torus relation and varies a single parameter to recover the constant units. The [four-column replay](roadmap/four_marks.py) checks the finite example. There is no assertion of vanishing of the restricted homology.

**Moving marks, 26 December 2026.** The [semilocal calculation](roadmap/MOVE-MARKS.md) reduces a four-cycle to at most one mark per cube in any prescribed finite set. With the rank-two comparison the [Jacobian construction](roadmap/MOVE-MARKS.md#6-moving-all-marks-at-once-through-the-jacobian) avoids the whole set at a cost bounded independently of it. The comparison chain has the difference of two cycles as boundary. Vanishing would require a filling of one cycle. The [chamber graph](roadmap/DISCRIMINANT.md) tests the other elliptic approach. A forest contributes zero, and a nonzero edge requires infinite-dimensional orbit span under each indicated additive subgroup.

**Generation in weight two.** The [interpolation identity](roadmap/GENERATION.md#5-the-interpolation-identity-with-the-curve-term-retained) keeps the curve correction and yields generation over arbitrary fields by transfers of classes from curves and simply connected varieties with ample canonical bundle. The higher-weight extension assumes the stated lower-weight vanishings. The source groups remain to be treated.

The [fixed-boundary calculation](roadmap/MOVE-MARKS.md#7-preserving-a-fixed-boundary-in-degree-five) distinguishes the two remaining vertical terms for a five-chain. These are written arguments for review. The claim registry and stored evidence are unchanged.

Reproduce the projective-line calculation with the exact engine. The four signed columns have a single relation. Reversing any one coefficient fails the boundary test.

    .venv/bin/python -B roadmap/four_marks.py --engine

## 28 December 2026 · BS68–BS75, total residues and signed cancellation

**Frame residues, 28 December 2026.** [The rank-six transgression](roadmap/FRAME-RESIDUES.md#4-the-comparison-and-both-directions-of-the-test) has exactly the evaluation and total-deletion quotient as its target, in rank $n+2$ generally. [A single pencil](roadmap/FIBRE-RESIDUES.md) suffices for the unrestricted equation, with at most one mixed column per row. In the elliptic pole-five test one can use four complete horizontal fibres. A common multiplier gives triangular transfers on every separated terminal basis. It cancels all faces of each terminal deletion, including special inputs. Adapting the bases bounds the outputs per incoming generator by $m(m+3)/2$ for every elliptic size $m\ge5$ in any characteristic. At size five this reduces thirty to twenty, possibly using more generators. [Signed paths](roadmap/RESIDUE-RETURNS.md) give simultaneous finite fillings for a family with shared exterior terms. Evaluations with only two entries above order $m-1$ cannot by themselves fill nonzero full-rank order-$m$ sums on an elliptic curve. **Open.** Generation for arbitrary primitive sources, elliptic vanishing and the full conjecture.

**Checks.** [Two overlapping source boundaries](roadmap/FRAME-RESIDUES.md#6-exact-checks) give a two-dimensional kernel and a simultaneous factorization. [Eight failed pivots](roadmap/FIBRE-RESIDUES.md#4-exact-elliptic-calculation) in the order-six replay have actual common factors. Of the 100 proposed transfers, 92 are admissible. A special deletion cancels on 180 triangular words. An independent multiplier on one face leaves 240 unmatched terms. In the full subdivision 720 adapted terms and 516 homotopy terms cancel 3,705 exterior rows. The lift calculation includes 21 positive tests and a failed size-six search on $y^2+y=x^3+1$ over the two-element field. [The odd loop](roadmap/RESIDUE-RETURNS.md#4-replay-and-remaining-claim) covers five directions with all six exterior coordinates cancelled. Reversing the closing sign leaves one missing. The proposed one-neighbour vertex condition also needs [every ordered edge](roadmap/FRAME-RESIDUES.md#5-a-local-sufficient-test) for that construction. The calculations do not supply a nonzero stable primitive. No archived evidence or claim registry changed.

    python3 -IB roadmap/residue_source.py --engine ../Riemann-Encabulator-2 --full
    python3 -IB roadmap/fibre_residues.py --engine ../Riemann-Encabulator-2 --full
    python3 -IB roadmap/residue_returns.py --engine ../Riemann-Encabulator-2 --full

## 26 December 2026 · Exterior maps, bounded width and opposite panels

**Auxiliary flags on all faces, 28 December 2026.** [The simultaneous cone construction](roadmap/FLAG-OVERLAPS.md#2-one-choice-on-every-transported-intersection) cancels every interior face. With constant first columns all missing projections are units. On a cycle [each proper support](roadmap/FLAG-OVERLAPS.md#4-which-terminal-sums-vanish) of the terminal prefixes fills separately. Full support retains coefficient one. [Compatible covectors](roadmap/FLAG-OVERLAPS.md#6-a-sufficient-condition-with-varying-covectors) give a sufficient condition for that last term. **Open.** Produce a filling for every prescribed primitive. The elliptic case and full vanishing remain open.

**Checks.** [The elliptic calculation](roadmap/FLAG-OVERLAPS.md#5-exact-elliptic-filling-and-a-change-of-endpoint) recovers a function chain for each of the three operations on a six-facet boundary. Changing the auxiliary frames leaves genuine terminal terms. A [nonbounding torus](roadmap/FLAG-OVERLAPS.md#a-nonbounding-example-with-no-invariant-finite-set-of-free-lines) has different covectors on its two sides and fails the primitive test. [Integral compression](roadmap/FLAG-OVERLAPS.md#7-the-primitive-coefficient-and-the-remaining-assertion) confirms the remaining coefficient in the two-witness calculation. The formal replay covers only the integer complexes. No archived evidence or claim status changed.

**Exterior corrections and changes of tree, 28 December 2026.** [Repeated lifts](roadmap/EXTERIOR-EXCHANGE.md#1-what-repeated-lifts-can-recover) recover every difference at the common determinant. The [stable determinant map](roadmap/EXTERIOR-EXCHANGE.md#2-a-stable-determinant-map) and the [three column changes](roadmap/EXTERIOR-EXCHANGE.md#4-a-tree-exchange-in-three-column-changes) separate the full flag calculation from one local cut. The [short apex identity](roadmap/EXTERIOR-EXCHANGE.md#6-prescribing-one-output-and-keeping-every-side-face) expresses the remaining class by differences on shared faces. **Open.** Recover a combination with nonzero coefficient sum for each primitive by an identity on the actual chains.
**Checks.** In the [three-copy replay](roadmap/EXTERIOR-EXCHANGE.md#three-copies-of-the-six-facet-boundary), omitting any one original cofactor leaves two of three directions. The [tree replay](roadmap/EXTERIOR-EXCHANGE.md#5-exact-rank-five-checks) checks the fixed-triple obstruction and the replacement on each exchange. The alternating calculation retains only local data. No stored evidence changed.

**A single determinant for a whole source, 28 December 2026.** [Simultaneous interpolation](roadmap/COMMON-SOURCE.md#2-simultaneous-construction-and-pole-bound) moves every finite source to one fresh determinant in the unrestricted function model. The [recovery lemma](roadmap/COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant) determines the chain at that determinant from the exterior kernel and forces its last deletion to vanish. Proving that the projected recovered tails cover every prescribed primitive remains open.

**Checks.** In [the elliptic replay](roadmap/COMMON-SOURCE.md#4-an-elliptic-boundary-with-six-original-determinants) the six original determinants move to one of order 1353. The 36 independent transfers have exterior rank 35. The repaired chain has 330 pointed terms. The full native homotopy request exceeded its work budget. Restricting to the proved exterior kernel gives one column and preserves the test. The native solver verifies the reduced system and the rational calculation checks every original row. This example represents a boundary.

**Source factorization, 28 December 2026.** [The local generator theorem](roadmap/SOURCE-FACTORIZATION.md#2-local-generators-and-an-exterior-quotient) identifies the quotient by lift changes and augmented-list relations with an exterior power. [Matching cofactor data](roadmap/SOURCE-FACTORIZATION.md#4-a-source-formula-with-matching-cofactors) give $R=CA+HB$ on the whole indicated source. The [two stable boundary tests](roadmap/SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) impose the primitive and weight conditions. **Open.** Factorization on arbitrary prescribed inputs, equivalently the [dual inclusion (9)](roadmap/SOURCE-FACTORIZATION.md#6-which-separating-functionals-can-survive).

**Checks and exclusions.** [Run the source replays](roadmap/SOURCE-FACTORIZATION.md#7-exact-replays). The six-facet test passes with the shared transfer and fails without it even though the two individual ranks agree. Omitting one auxiliary witness instead makes the tested source kernel zero. The RE2 development homotopy checker and its separate Python replay distinguish both transfer pools. On the nonbounding torus source we checked all 120 columns and reconstructed 720 function words. Its doubling defect is 1,680, so it does not supply a nonzero primitive. The finite computations give no universal existence statement.

**Representative transfers, 28 December 2026.** [The two panel equations](roadmap/FLAG-TRANSFERS.md#4-the-two-equations-and-their-separate-solutions) characterize simultaneous flag lifting after the intermediate deletions have been eliminated. [Translated gluing](roadmap/TRANSLATED-GLUING.md) proves generation for families with private exterior determinants and separated central rows, including loops with incompatible representatives. [RE2](roadmap/TRANSLATED-GLUING.md#5-a-four-cube-with-incompatible-representatives) fills 600 exterior rows and cancels all 60 shared rows. Existence for every prescribed primitive remains open.

**Moving the two residuals.** The [elliptic window argument](roadmap/FLAG-TRANSFERS.md#7-both-partial-solutions-inside-the-elliptic-window) gives separate solutions through order six. Either residual can avoid finitely many specified pencils. With unrestricted poles, [the all-weight version](roadmap/FLAG-TRANSFERS.md#9-arbitrary-curves-and-weights-with-unrestricted-poles) avoids all pencils below any chosen cutoff. Neither quantifier implies a joint solution.

**Failure of separate tests.** [A Plücker completion](roadmap/FLAG-TRANSFERS.md#6-a-finite-failure-of-separate-solves) gives a pool with first and last equations separately soluble and insoluble together. One shared transfer repairs it. [The cube test](roadmap/TRANSLATED-GLUING.md#5-a-four-cube-with-incompatible-representatives) uses rational point ratios, checks the lower labels by good reduction and solves for all coefficient signs. Run both replays from the project root.

~~~sh
python3 -IB roadmap/flag_transfers.py --engine ../Riemann-Encabulator-2
python3 -IB roadmap/translated_gluing.py --full --engine ../Riemann-Encabulator-2
~~~

**Terminal flags, 28 December 2026.** [The flag equations](roadmap/TERMINAL-FLAGS.md) detect the full five-column quotient on general inputs and test any finite candidate family simultaneously. [RE2](roadmap/TERMINAL-FLAGS.md#4-a-filling-across-three-different-determinants) recovers a constructed 9,000-flag filling across three determinants with 600 exterior flags cancelled. **Open.** Existence of a sufficient family for every prescribed sum, elliptic vanishing and the full conjecture.

The chain homotopy uses one equivariant unit line for each proper span in the finite problem. It turns matching flags into a deficient correction without choosing compatible column representatives globally. The replay compares direct child flags and the five insertions on each parent flag. No archived evidence changed.

Clarified the [lengths $(1,1)$ argument](roadmap/GRID-BLOCKS.md#4-all-blocks-with-several-highest-labels). Two pairs general separately can be correlated, so directly combining one lift from each need not give a general pair. One fresh intermediate pair gives two valid basis differences and leaves the theorem unchanged.

**Grid and array comparison, 28 December 2026.** [The contribution of the order-six kernel](roadmap/TERMINAL-GRIDS.md) to the five-column quotient is generated by the twenty-grid basis sums alone. They induce the thirty-term differential with a minus sign. [RE2 compares all 900 rows](roadmap/TERMINAL-GRIDS.md#6-exact-comparison) in one example. **Open.** Membership for every prescribed sum in the simultaneous image of $D_6$, the elliptic case and full vanishing.

The corrected ties disappear in the quotient by deficient arrays and deletion cycles. Some of them still have nonzero one-label images. The [local computation and proof](roadmap/TERMINAL-GRIDS.md#2-why-all-corrected-ties-give-zero-in-this-quotient) use every term of the triangular inverse. No archived evidence changed.

**Elliptic grid equations, 28 December 2026.** [The order-six kernel](roadmap/GRID-BLOCKS.md) has explicit generators on general grids, including ties. [Order-five moves](roadmap/TWO-TOPS.md) leave at most two highest minors per quadruple. The [one-label test](roadmap/FIVE-SYMBOLS.md) reduces the remaining obstruction to a signed sum of five-column bases and their duals. [RE2](roadmap/GRID-BLOCKS.md#6-exact-checks) verifies 27 independent cancellations on 280 overlapping columns. **Open.** Simultaneous generation of the required order-five sums, elliptic vanishing and the full conjecture.

The first two-grid combination for a six-label block left 160 order-six rows. The triangular inverse cancels every one of the 2,076 order-six rows reached after correction. The full-field output has 1,448 order-five rows. See [the table and replay command](roadmap/GRID-BLOCKS.md#6-exact-checks). No archived evidence changed.

**Elliptic orders five and six, 27 December 2026.** [Strict descent](roadmap/STRICT-GRIDS.md) and [the iteration argument](roadmap/ITERATED-GRIDS.md) bring prescribed characteristic-zero elliptic targets down to order $n+1$. In signed degree four [the residual test](roadmap/FIVE-SIX-GRIDS.md) can use height-five targets and height-six moves, retaining all exterior rows of both orders. [RE2 reconstructs](roadmap/FIVE-SIX-GRIDS.md#3-twenty-grids-with-simultaneous-exterior-cancellation) a 20-grid filling of 1,680 full-field rows, cancelling all 360 order-six rows. **Open.** Generation for arbitrary prepared targets, elliptic vanishing and the full conjecture.

**Determinant generation, 27 December 2026.** [The rectangular construction](roadmap/DETERMINANT-LINKS.md) fills every prescribed simultaneous cycle on all rows incident to any preassigned finite set of determinants. It includes exterior rows there. The exact [RE2 replay](roadmap/DETERMINANT-LINKS.md#5-exact-example-at-the-first-remaining-order) cancels 636 extra rows on two selected determinants but leaves 2,688 elsewhere. Independently, [height descent](roadmap/ELLIPTIC-HEIGHT.md) and [complementary cones](roadmap/DUAL-CONES.md) reduce the global elliptic test to full-field rows of height at least five with no constant vector on either side. **Open.** One finite filling satisfying all surviving rows, the elliptic case and full field vanishing.

**Two terminating repairs, 27 December 2026.** [The cone construction](roadmap/PAIRED-STARS.md#1-a-cone-specific-to-each-tuple) works with different two-dimensional spaces of minor functions on different rows. [Polynomial descent](roadmap/PAIRED-STARS.md#4-sufficiency-over-a-polynomial-subring) works for arbitrary degrees in one parameter, even if only the collected target uses it. Both work across weights. In characteristic zero [joint repair](roadmap/PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation) allows different polynomial parameters on different rows and mixtures of the two families. RE2 checks a nonzero odd cycle crossing two product pencils, with 32 target rows and 128 exterior rows. The unrestricted repair remains open.

**Stable flag duality, 27 December 2026.** [The tensor flag comparison](roadmap/STAR-DUALITY.md) reduces all weights to one mixed boundary equation, removing the separate vector homology test. On odd elliptic pure inputs [the Gale-even component always fills](roadmap/STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling). The remaining equation uses only rank-three six-tuples with specified signs. Matching one opposite pair of minors eliminates a row. RE2 checks 1,800 target and 360 exterior rows. The remaining sign and the general conjecture are open.

**Star kernel and elliptic repair, 27 December 2026.** [Complementary minors](roadmap/STAR-KERNEL.md) identify the rank-two star kernel modulo projections with relative group homology. [Odd elliptic vector cycles fill](roadmap/STAR-KERNEL.md#3-odd-elliptic-vector-cycles-always-fill) in degree four. This leaves [one simultaneous equation on quadruples](roadmap/STAR-KERNEL.md#4-which-relative-generators-can-enter-the-repair). [Finite descent](roadmap/STAR-KERNEL.md#5-a-terminating-descent-with-determinant-labels) solves it for compatible determinant labels across changing bases. RE2 checks a 450-row repair with 90 exterior rows and a [448-row example with incompatible frames](roadmap/STAR-KERNEL.md#8-overlapping-lists-and-the-obstruction-before-forgetting-labels). Arbitrary elliptic inputs and full vanishing remain open.

**A rank-two test in every genus, 27 December 2026.** [Two markings](roadmap/RANK-TWO.md) reduce universal primitive detection to signed lists of functions and two-by-two minors. [Shared rank-two configurations](roadmap/RANK-TWO.md#5-shared-rank-two-configurations-in-any-genus) admit an explicit solution. [Six moves are optimal](roadmap/RANK-TWO.md#7-a-sharp-minimum-outside-the-shared-family) on a 150-row elliptic target outside that family. The two checked fillings cancel 15 and 1,590 exterior rows. The general equation remains open.

**Shared elliptic faces, 27 December 2026.** [The torus comparison](roadmap/TORUS-CYCLES.md) removes the wedge test for primitive detection in all genera. [Simultaneous generation](roadmap/SHARED-FACES.md) holds when the collected deletion uses the shared faces of a general list of functions. The original columns need no common representatives. Seven determinants give a six-dimensional joint kernel on 105 faces. Unrestricted existence remains open.

**A common elliptic determinant, 27 December 2026.** [The simplex construction](roadmap/COLUMN-POOL.md) fills all terminal cycles on arbitrarily many jointly general columns at one high determinant. It allows complete overlap. The seven-column calculation has 105 middle coordinates and a six-dimensional kernel. Unrestricted primitive generation is open.

**Elliptic terminal complex, 27 December 2026.** [The outgoing differential](roadmap/TERMINAL-DIFFERENTIAL.md) kills all generally prepared group inputs. [Exactness on one general incoming support](roadmap/TERMINAL-DIFFERENTIAL.md#6-exactness-on-every-general-incoming-support) extends to certain overlapping unions. Two checked rank-five supports give a 55-column test of rank 53. Generation for arbitrary primitive cycles remains open.

**A small pole window, 27 December 2026.** [The group-boundary argument](roadmap/POLE-WINDOW.md) reduces the universal test in positive genus to degree-$mg$ targets and residual moves through $(m+1)g$. Preparatory poles can be larger. At elliptic rank five only five-point deletions and the thirty-row relations are needed in the residual test. Generating every prescribed sum remains open.

**Comparing pole reductions, 27 December 2026.** [The signed comparison](roadmap/COMPARING-LIFTS.md) removes poles above $(m+1)g$ from fillings of low targets by general balanced moves. In genus one the residual families are degree-$m$ deletions and [order-$m+1$ relations](roadmap/COMPARING-LIFTS.md#4-genus-one-and-the-last-order). Existence of such fillings is open.

**Single-degree targets, 27 December 2026.** [Simultaneous descent](roadmap/SIMULTANEOUS-DESCENT.md) reduces every coloured group target to determinants with exactly $mg$ zeros for positive genus $g$ and rank $m$. In genus one at rank five a [thirty-row family](roadmap/SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher) requires and admits pole order six. Filling arbitrary resulting group sums is open.

**Projective determinant descent, 27 December 2026.** [The line comparison](roadmap/PROJECTIVE-SYMBOLS.md) permits independent column scalings in the all-weight test. [A terminating reduction](roadmap/PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations) removes every rank-deficient row. Full-rank arrays in a common pencil also admit descent. The unrestricted full-rank equations remain open.

**Determinant symbols, 27 December 2026.** [Two moves on functions](roadmap/DETERMINANT-SYMBOLS.md) detect the rank obstruction in every weight. [Bounded equivariant chains](roadmap/BOUNDED-BAR.md) bound the pole orders of targets and certificates by genus and rank. Deletion reduces to cycles and exterior powers at each determinant. The simultaneous evaluation step remains open.

**Trace-fibre fillings, 27 December 2026.** [The signed box proof](roadmap/TRACE-FIBRES.md) fills one- and two-value trace boxes at every pole order, including repeated zeros and mixtures under the shared-edge condition. This settles the unipotent family with distinct residual roots. Every exterior row cancels. A bounded example requires multiple hyperbolic labels in one pair. Arbitrary bounded targets and all-weight vanishing remain open.

**Bounded rank-two relations, 27 December 2026.** [The two-sided pole test](roadmap/BOUNDED-RELATIONS.md) covers every pointed positive-genus curve over $\overline{\mathbb Q}$. Vanishing of a given primitive is equivalent to a certificate with commutator orders at most $32g+18$, including the diagonal allowance. At genus one the cube bound is 50. Existence for all inputs remains open.

**Independent line twists, 27 December 2026.** [The universal two-row test](roadmap/PICARD-FLAGS.md) remains equivalent after identifying lower flags up to degree-zero twists, chosen separately at each match. Upper rows can also be identified. This allows arbitrary auxiliary lines. A five-centre calculation still leaves exterior equations. Universal solvability is open.

**Uniform elliptic generation, 27 December 2026.** [The short frame construction](roadmap/UNIFORM-GENERATION.md) represents every class of $H_1(\mathcal K)$ using commutator pole orders at most 42. Single trace orders are at most 16 and at most 11 on the collected square target. Filling these representatives above order four remains open.

**Large single traces, 27 December 2026.** [The pair reflection formula](roadmap/HIGH-TRACES.md) gives square fillings whenever every matched single trace has pole order at least the sum of the two commutator orders minus three. For unrestricted inputs with maximum commutator order $d$, the remaining single labels have order at most $2d-4$. This leaves a cube equation, with no known general solution.

**Mixed quartics, 27 December 2026.** [The shared-edge proof](roadmap/MIXED-QUARTICS.md) fills the odd projection of every elliptic edge cycle with commutator pole orders at most four, including arbitrary mixtures and unbounded single trace degrees. This kills its primitive image under the rank-two comparison. Generation by such representatives and universal filling remain open.

**Flag incidences, 27 December 2026.** [Counting the two evaluations](roadmap/FLAG-INCIDENCE.md) gives exactly $(n+1)(2g-1)$ marked incidences per lower row of the free upper test for $g\ge1$. There is one per step on elliptic curves. At a split elliptic vertex a link construction leaves only type-zero equations. The Encabulator checks the full exterior residual. Cancellation at other vertices remains open.

**Quartic lattices, 27 December 2026.** [The signed nerve calculation](roadmap/QUARTIC-LATTICES.md) supplies square fillings for the single-parameter quartic case. Together with [two elliptic fibres](roadmap/QUARTIC-FIBRES.md) this kills the primitive image for mixtures of the two semisimple reductions at commutator pole order exactly four. Arbitrary mixtures with other pairs and the universal filling theorem remain open.

**Two elliptic fibres, 27 December 2026.** The [edge homotopy](roadmap/QUARTIC-FIBRES.md) handles commutator pole order four when all three traces descend to the elliptic $x$-line, including the case with two nonconstant diagonal entries. It fills the odd part using at most 80 squares per retained edge. Other trace fields and the universal filling problem remain open.

**Low commutators, 27 December 2026.** [The edge equation](roadmap/LOW-COMMUTATORS.md) holds for arbitrary pairs with commutator pole order at most three on positive-genus curves over $\overline{\mathbb Q}$. The proof permits shared labels and unbounded individual trace poles. A reduction to these pairs is open.

**One flag at two places, 27 December 2026.** The [flag construction](roadmap/FLAG-CUT.md) gives an equivalent all-weight test with one horizontal type set. Degree four admits a rank-nine triangle target or rank-seven graph cycles in a prescribed range. The existence of simultaneous fillings remains open.

**Four directions, 26 December 2026.** In the [elliptic unipotent family](roadmap/FOUR-PATTERNS.md) with pole order at most four the primitive image vanishes, including for repeated marks and multiple branch zeros. The proof uses the actual centralizer and elliptic inversion. General pairs and all-weight coverage remain open.

The [full enumeration](roadmap/FOUR-PATTERNS.md#2-a-finite-enumeration-of-every-remaining-intersection-pattern) left nine exceptions among 2,088 patterns. Two flexes exclude three patterns. Elliptic inversion and the two-pair calculation handle three more. The [local equations](roadmap/FOUR-PATTERNS.md#6-four-linear-conditions-and-their-elimination) force a singular cubic in the final three. An intermediate draft assigned the slope of the original line to its reflection. The reflected slope is $-h$, so both constant rows require $+ch$. The replay now verifies the reflected slope and the next three coefficients directly. The elimination gives the same final exclusion. The first repeated-mark trial missed the inclusive endpoint for some Hermite bases and counted 284 sets. The [corrected enumeration](roadmap/FOUR-PATTERNS.md#7-repeated-marks) gives 387, all with zero gap. The quick check now includes an explicit zero count for patterns reserved for the full check. The earlier branch restriction can be dropped because the centralizer ratio is represented by an integral matrix away from the marks and the origin. No stored evidence changed.

**Translated boxes, 26 December 2026.** The [unipotent reduction](roadmap/TRANSLATED-BOXES.md) now allows arbitrarily many directions under a condition on box intersections. It covers generic elliptic data in that family. An abstract four-direction pattern misses two dimensions. Its translation subgroup is excluded for elliptic data with simple branch zeros. General vanishing remains open.

The first attempt to extend the finite coverage check in [MATRIX-BOX](roadmap/MATRIX-BOX.md) failed on translations congruent modulo three. The [replay](roadmap/translated_boxes.py) retains the failure, computes both missing directions and checks [the partition formula](roadmap/TRANSLATED-BOXES.md#4-why-the-unrestricted-finite-argument-stops-at-three). The sufficient result uses the nerve of translates and specialization at a split fibre. The elliptic exclusion of the failed subgroup uses an eigenvalue ratio and the four resulting three-torsion points. No stored evidence changed.

**Matrix loops, 26 December 2026.** For curve fields over $\overline{\mathbb Q}$ the weight-two obstruction in degree zero has an [edge presentation](roadmap/MATRIX-LOOPS.md) using noncommuting pairs modulo diagonal classes. [One elliptic family](roadmap/MATRIX-BOX.md) admits a terminating square reduction on its entire fixed set. Generation by such families remains open.

The first local model used only the first edge at each zero. The next lattice still has a second invariant line. We replaced that model by the full length-two paths before using any rank claims. Allowing all translation subgroups removes the initial parameter exclusions. The [replay](roadmap/matrix_loops.py) checks five patterns in two directions and 131 in three, and verifies the actual signed rows by jets in a worked example. It uses Encabulator B4, B9 and B10 with missing-basis and wrong-sign controls. No archived evidence changed.

**Additive flags, 26 December 2026.** The [universal test](roadmap/ADDITIVE-FLAGS.md) needs only indecomposable chamber columns and two sets of rows in consecutive ranks. On the elliptic input [graph cycles](roadmap/ACTIVE-CUBES.md) give an additive rank-six bound of $O_z(q_v^4)$ for a fixed representative. The ordinary rank-six cost and the [required upper estimates](roadmap/EXECUTION.md) remain open.

The two block sizes have disjoint ordinary type sets. We therefore checked the generic primitive comparison again after imposing direct sums. The [replay](roadmap/active_cubes.py) checks the retraction, cyclic step rule, B9 relative image and B10 joint cancellation with failure controls. No archived evidence changed.

**Puncture transfer, 26 December 2026.** A [bounded chain map](roadmap/PUNCTURE-TRANSFER.md) takes a product of buildings to one building. For each projected elliptic input a finite comparison fixes $m$ punctures. Its stabilized orbit in rank $4m+1$ bounds over geometric reductions at cost $O_z(q_v^4)$. This uses [absolute tree cycles](roadmap/PUNCTURE-TRANSFER.md#4-an-absolute-bound-on-the-trees) and the rank-two comparison. The bound is still polynomial. A uniform bound, or $o(\log\log p)$ along a subsequence, remains open.

The [subdivision replay](roadmap/puncture_transfer.py) checks every face on four shapes, the local shear identities, missing-column and wrong-sign controls. The new estimate uses a larger fixed rank. No quantitative return to rank six is assumed. The CI job replays the finite checks. No archived evidence changed.

**Two fixed types, 26 December 2026.** The [rank-48 test](roadmap/ANCHOR-PAIRS.md) needs just 100 pairs of type patterns. Two separate primitives match seven of the sixteen face positions. After further repetition the remaining equation uses only rectangles and is independent of those choices. The [simulation](roadmap/anchor_pairs.py) checks simultaneous orbits in a finite model. The geometric rectangle equation is open.

The diagonal involution in the finite example keeps two different joint completions for each pair of single labels. The gap insertion test covers every allowed triangle type. No stored evidence changed.

**Double boundaries, 26 December 2026.** [Forgetting flags](roadmap/DOUBLE-BOUNDARIES.md) preserves the required second homology after eightfold repetition. The elliptic test becomes membership in a matrix of at most sixteen terms per column in rank 48. In higher degrees one can restrict both filling indices to at least three. The [finite replay](roadmap/double_boundaries.py) checks the chains. Membership for general geometric inputs remains open.

The new check distinguishes total fillings from double boundaries when column homology varies. In the formal example the extra relation removes one of the two missing directions. It retains a nonboundary. No stored evidence changed.

**Two punctures, 26 December 2026.** The [product calculation](roadmap/TWO-PUNCTURES.md) puts the elliptic test on triangle pairs. One equation uses tetrahedra times triangle cycles. In every weight the middle component of a comparison gives an equivalent filling test with both degrees at least two. The [finite example](roadmap/two_punctures.py) shows why the two separate boundary identities alone do not supply a filling. The geometric equations remain open.

In the finite direct sum B9 reports gap one and B10 checks the interior cancellations. Dropping the triangle cycle condition gives a false gap zero. The example is an abstract double complex. No stored evidence changed.

**Moving the line, 26 December 2026.** A [single twist](roadmap/GENERIC-LINE.md) removes every stabilized flag through the stable elliptic source vertex. In rank six a general suspension leaves exactly five distinct simple panels per flag in the bundle quotient. Varying the general insertion direction alone cannot eliminate them. The [replay](roadmap/panel_orbits.py) tests two apartments with split bottom bundles. Filling the residual cycle remains open.

The new check works after bundle identifications. It uses the actual evaluation flags for seven sections in characteristic 101. B9 and B10 reject a deleted exterior panel. No stored evidence changed.

**Exterior powers, 26 December 2026.** The [projectors](roadmap/EXTERIOR-MAPS.md) test every group cycle without a primitive witness. The [lattice intervals](roadmap/LATTICE-INTERVALS.md) give explicit chain maps and bounded-width replacement below top dimension. On a pointed double cover over $\overline{\mathbb Q}$ ramified at the puncture, the degree-four test uses just the two signs. In the elliptic case [one stable vertex](roadmap/OPPOSITE-PANELS.md) cancels the prescribed part of the stabilized chain at sharp local cost. The other panels remain.

The exterior square has multiplier $+3$ on the projected elliptic orbit. A second argument would be needed for $-3$. The [chain replay](roadmap/exterior_maps.py) caught an orientation error in the first test implementation. When homothetic endpoints coincide in the reduced building one must also order the other faces with their induced permutation signs. The corrected test includes that case. No archived evidence changed.

Pinned the CI checkers at [1aa6066](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/1aa60664a9dd99078fa2f1bb538bee7e8dc2e2ff). The [stable flag replay](roadmap/stable_flags.py) uses B9 and B10 to check coverage and joint cancellation on the full formal flags before orbit identifications. It also checks the failure of the inside-only lift in the two-apartment dictionary. The universal filling, its cofinal upper bound and the field conjecture remain open.

## 28 December 2026 · BS99–106, signed fillings and linear layers

**Context.** This continues the research notes after BS68–75. The proofs used from the intervening work are included where needed. The [twisted list comparison](roadmap/TWISTED-LISTS.md) treats the tangent planes separately. A reflection in the orthogonal complement does not dispose of a degenerate hyperplane.

**Evidence.** [RE2 on the binary tensor complex](roadmap/SPLIT-FILLINGS.md#3-exact-exterior-row-test) finds 72 of 73 required directions with the initial columns and all 73 after adjacent swaps, cancelling 268 exterior rows. [The matrix checks](roadmap/LINEAR-LAYERS.md#4-an-irreducible-family-and-two-failures-of-linear-inference) include a kernel jump and a fully covered space of singular solutions. An initial count of 140 incident squares missed a factor of two. There are 280, from 70 comparable label pairs and four settings of the unused bits. The replay builds each one.

~~~sh
python3 -IB roadmap/split_fillings.py --engine /path/to/RE2 --witness
python3 -IB roadmap/linear_layers.py --full --engine /path/to/RE2
~~~

**Trace descent.** [The finite word test](roadmap/TWISTED-LISTS.md#6-a-finite-trace-test-for-the-remaining-elliptic-inputs) uses the adjoint algebra and reduces to a possibly different elliptic curve. Generator traces alone miss the difference between the two controls.

**Open.** General generation is missing for the twist and for the unbounded family in the all-weight criterion. The finite computations do not decide those statements. No claim registry or stored evidence was changed.

**Two retained fields.** [The rectangle identity and constant-intersection proof](roadmap/TWO-FIELDS.md) allow the two halves of a cut to use different rational fields. The first hand calculation of the test trace counted one start instead of all $r/5$ indices of the first colour. Sparse multiplication caught the error. The corrected formula and checks through rank 50 are in [the replay](roadmap/TWO-FIELDS.md#5-what-the-finite-checks-do).

~~~sh
python3 -IB roadmap/two_fields.py --engine /path/to/RE2
~~~

**Null lines.** [The relative simplex comparison](roadmap/SPLIT-FILLINGS.md#5-removing-the-null-line-case) reduces triangular transports to the two binary planes even when the orthogonal projection of §1 is unavailable. This leaves dense joint closure for paired lifts over the twisted field. No claim is made for all subgroups after arbitrary extension of the transport matrices.

## 28 December 2026 · BS107–114, elliptic descent and short support

**BS107–111.** The [degree argument](roadmap/DEGREE-DESCENT.md) treats arbitrary dense inputs on passing to the projective simplex. Freezing one contact unit in the first degree-four box left one direction missing. With exchanges the ranks are 215 of 215. A generic extra line in the four-halves case could return another degree-four term. Prescribing one old pair contact breaks that return. The [lower-image proof](roadmap/CUBIC-ROWS.md) uses the target of the family comparison before its extra vertex cofiber.

**Cubic replay.** [The 20-point calculation](roadmap/CUBIC-ROWS.md#5-a-rational-family-and-a-complete-finite-calculation) reaches 207 of 208 required directions using projectivities and six-boundaries. An exploratory sign table initially interchanged the signs of the last two anharmonic transforms. The corrected replay derives permutations on a nonconstant ratio and checks every sign. The last direction passes by varying a six-term cycle over a rational parameter. All 23 exterior coordinates are retained. The generic family test runs in CI.

~~~sh
.venv/bin/python -B roadmap/cubic_window.py --full --engine /path/to/RE2
~~~

**BS112–114.** A repeated-vertex-only proof fails on the boundary of five equal infinite-order letters. The [short support search](roadmap/SHORT-SUPPORT.md) works by explicit elimination instead. The full RE2 run checks 56 eliminations at 53,004 retained states. Initial experiments that used only free simplification could revisit unresolved relators. The finite partition closure avoids that recursion.

~~~sh
python3 -IB roadmap/degree_descent.py --full --engine /path/to/RE2
python3 -IB roadmap/support_search.py --full --engine /path/to/RE2
~~~

**Open.** Vanishing of the cubic kernel map and a support bound for arbitrary projected cycles. No change to stored evidence or claim registry.

## 28 December 2026 · Cubic circuits and arbitrary cyclic points

In [the projective switch graph](roadmap/CUBIC-CIRCUITS.md), RE2 gives incidence rank 39 on 540 edges and triangle rank 501. The specialization argument uses the entire finite transformation group. The comparison of four-face lists uses an extra cone for zero shifts.

A failed general step was to cone a complete triple at a fresh mark and discard all mixed terms using pair cancellation. In [equation (2)](roadmap/CUBIC-CIRCUITS.md#4-comparing-the-four-face-lists) each mixed term still uses the **omitted** mark to choose its last fibre. A common retained pair does not make these terms equal.

For [the cyclic pencil](roadmap/CYCLIC-FRAMES.md), the first attempt to divide by a common finite difference would need injectivity modulo the relations. Instead localize the individual transfer products. All 240 product tests pass. [A control on three fibres](roadmap/CYCLIC-FRAMES.md#7-multiplication-on-cyclic-and-other-pencils) gives determinant $-41664$ after doubling. The genus argument bounds how many unramified fibres can survive in a common output pencil. The surviving Taylor coefficients give a polynomial on changes of the free generators. Variation restricts it to sums of minors, and the slot phases kill its alternating coefficients. This is a research proof for the projected value under the comparison assumptions. The elliptic problem for general pencils and the all-weight support problem remain open.

~~~sh
python3 -IB roadmap/cubic_circuits.py --engine /path/to/RE2
python3 -IB roadmap/cyclic_frames.py --engine /path/to/RE2
~~~

## 29 December 2026 · Quartic generation on cyclic pencils and moving on arbitrary elliptic curves

[The cyclic proof](roadmap/CYCLIC-QUARTICS.md) strengthens the earlier zero-value and finite-difference arguments. It gives finite rational quartic boundaries even for points of infinite order. The [full replay](roadmap/CYCLIC-QUARTICS.md#4-finite-verification) checks 834 nonzero pairs of highest weights through degree 19. The two ranks sum to the dimension separately in every pair. A regularity bound on a larger transfer module and restoration of multiplicities handle degree 21 and above. The calculation does not bound the order of the Taylor coefficients in the group-algebra proof.

[The moving proof](roadmap/PENCIL-MOVING.md) uses a common point along each switch path. Mark changes at internal vertices allow the two retained choices to differ. Two exceptional pairs constrain a family of centres only through a finite set of differences. This avoids every prescribed proper closed locus at once, with a choice depending on the locus. It does not construct one filling by iterating the moves.

~~~sh
python3 -IB roadmap/pencil_moving.py
python3 -IB roadmap/cyclic_quartics.py --full --engine /path/to/RE2
~~~

RE2 verifies the transfer systems. The separate modular computation gives rank lower bounds. The geometric, regularity and interpolation arguments require mathematical review.

**29 December 2026 · Uniformity refinement.** [The revised local argument](roadmap/CYCLIC-QUARTICS.md#5-returning-to-finite-chains) matches moments only through degree 19. At each exceptional character all higher homogeneous terms of the remainder belong to the graded transfer module. Krull intersection suffices. This bypasses the unspecified Artin–Rees order in the earlier argument. A [finite list of module presentations](roadmap/CYCLIC-QUARTICS.md#6-a-uniform-bound-by-input-length) now gives a terminating algorithm for a cyclic filling bound in terms of input length alone. No numerical evaluation of that search is claimed. [The general moving cost](roadmap/PENCIL-MOVING.md#4-a-linear-cost-for-moving) is linear in input length. It counts only the quartics used to avoid an exceptional locus. The commands above also check the count arithmetic and integrality of the label matrices.
