# Beilinson–Soulé vanishing

**Open problem** · Rational coefficients · Characteristic zero · Weight two, degree zero

[Degree two over all fields](roadmap/DEGREE-TWO.md) · [Local closure](roadmap/LOCAL.md) · [Rank-one algorithm](roadmap/L-Z-C2.md) · [Split quadratics](roadmap/SPLIT.md) · [Split cubics](roadmap/CUBIC.md) · [Single-centre obstruction](roadmap/SPLIT-OBSTRUCTION.md) · [Plan for the full conjecture](roadmap/VANISHING.md) · [**Plan to prove weight two**](roadmap/PLAN.md) · [**Handover: status and next steps**](HANDOVER.md) · [Research plan](campaign22/PLAN.md) · [Encabulator runs](ENCABULATOR.md) · [All campaigns](CAMPAIGNS.md) · [**Main research document**](final-report.md) · [Roadmap](roadmap/README.md) · [Status paper](paper/weight-two.pdf)

Can every closed configuration of points in this problem be filled by finitely many larger configurations over the **same field**?

This repository studies that question with explicit algebraic identities, exact computation and selected Lean proofs. Under the [field comparison](campaign6/Comparison.md), a positive answer for every characteristic-zero field would establish

$$
H^0(F,\mathbb Q(2))\cong K_4^{(2)}(F)_{\mathbb Q}=0.
$$

The [full Beilinson–Soulé conjecture](target.md) covers more degrees, weights and fields. **Universal correction and the full conjecture remain open.**

## Local closure for $\mathbb Z\times\mathbb Z/2$

**Proved on 26 December 2026.** In the [local edge model](roadmap/W3.md#71-the-edge-model), every finite rational cycle for $A=\mathbb Z\times\mathbb Z/2$ is a rational linear combination of local parts of valid instances of the 22-term relation $E$. The [proof of (L)](roadmap/L-Z-C2.md) uses the boundary to identify which coefficients can occur at maximum edge span. The [algorithm](roadmap/w3_z_c2.py) removes them in a fixed order and returns a witness that reconstructs the input.

**General case, 26 December 2026.** The new research proof gives (L) for **every abelian group except $C_3$**. It combines [finite groups](roadmap/FINITE.md), [induction on free rank](roadmap/LOCAL.md) and [a separate argument for $C_3$ in an infinite group](roadmap/DEGREE-TWO.md). The rank-one algorithm above also controls the width of the witness.

## Split quadratics and cubics over any field

**Proved on 26 December 2026.** Every quadratic map whose zero, pole and one fibres split over the field reduces to constants and degree-one symbols. This includes repeated points. The [proof of (S)](roadmap/SPLIT.md) uses one unrestricted 22-term relation and even inversion.

The [split cubic proof](roadmap/CUBIC.md) uses at most three unrestricted 22-term relations and even inversion to reach split symbols of degree at most two and constants. It includes repeated fibres and all characteristics.

For a closed input of degree at most three whose fibre factors all have degree at most two, the [three-pair](roadmap/MIXED.md) and [two-pair](roadmap/TWO-PAIRS.md) reductions leave at most one irreducible pair per cubic. The [six-term identity](roadmap/SIX.md) solves the [one-pair problem](roadmap/ONE-PAIR.md) over all finite fields and number fields. The [correction theorem](roadmap/CORRECTION.md) identifies exactly which classes the construction reaches. A [reflection identity](roadmap/TRANSLATION.md) settles purely inseparable quadratic pairs. General one-pair descent and irreducible cubic fibres remain open.

The [single-centre proposal (S$_T$)](roadmap/SPLIT-OBSTRUCTION.md) is **false** on $\mathbb Z$ and $\mathbb Z^r\times\mathbb Z/2$ for every $r\ge1$. It restricts the allowed relations to three-term relations and the family $E$ at one centre. Whether the translates of $E$ in Conjecture W3₂ suffice remains open. The local proof above is unaffected.

## Consequences and limits

- **Weight three.** The [degree-two proof](roadmap/DEGREE-TWO.md) gives unrestricted (G3) over **every field** $k$ for inputs whose **individual maps** in $k(t)$ have degree at most two. All intermediate arguments stay within that bound. The proof uses [Step A](roadmap/W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic), local closure and (S), with a [direct check over $\mathbb F_2$](roadmap/evidence/w3-deg2-F2/gap.json). It remains open how to obtain such representatives from a bound on residue support.
- **From symbols to residues.** The [relative comparison](roadmap/RELATIVE.md) removes the injectivity assumption on the weight-two differential. In characteristic zero, for maps of degree at most three with no cyclic cubic prime, [residues](roadmap/PURITY3.md) are confined to the input fibres, including [non-Galois cubics](roadmap/CUBICPRIME.md). This uses the cited comparisons. Vanishing at the remaining primes is open.
- **Quadratic maps.** The [fixed correction](roadmap/CUBE.md) needs at most 216 quadratic columns per oriented cubic. The [source presentation](roadmap/CIRCLE.md) and [inverse transfer](roadmap/TRANSGRESSION.md) separate vanishing from surjectivity. Both remain open for the elliptic example.
- **Elliptic fillings.** The [corrected nine-sum cycle](roadmap/SUMS.md#5-from-the-certificate-to-the-full-cycle) bounds. The [557-term chain](roadmap/evidence/pencil-solve/full/chain.json) reproduces all 324 terms. The [pencil construction](roadmap/PENCILS.md) also fills every defect-at-most-two input with normal labels in a translate of $[-8,8]$ in an infinite cyclic subgroup.
- **Quartic generation.** The [five-term relation](roadmap/QUARTIC-FOUR.md) suffices when each complete triple lies in a translate of $E[3]$ or $E[4]$. The [certificate](roadmap/evidence/quartic-four/gap.json) and [geometric lifts](roadmap/evidence/quartic-four/lifts.json) include two cases requiring auxiliary fibres in the calculation. For general support, [compatible markings](roadmap/QUINTIC.md) remain open.
- **Simultaneous cancellation.** [One-row changes](roadmap/MARKED-PAIRS.md) generate the freedom in a switch lift. A [volume obstruction](roadmap/PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift) rules out filling every fixed lift and can itself be removed by changing the lift. The [height reduction](roadmap/BALANCED.md) cancels regular terms across arbitrary pencils. The exceptional cases remain open.
- **Arbitrary points on the cyclic pencil.** [Transfer](roadmap/CYCLIC-EXTENSION.md) removes this pencil from mixed inputs modulo full boundaries, conditional on the comparison maps. [Repeated entries](roadmap/DERIVATIVE-LIFTS.md) can be removed from the first marked test on all curves.
- **Star kernel and elliptic repair, 27 December 2026.** [Complementary minors](roadmap/STAR-KERNEL.md) identify the rank-two star kernel modulo projections with relative group homology. [Odd elliptic vector cycles fill](roadmap/STAR-KERNEL.md#3-odd-elliptic-vector-cycles-always-fill) in degree four. This leaves [one simultaneous equation on quadruples](roadmap/STAR-KERNEL.md#4-which-relative-generators-can-enter-the-repair). [Finite descent](roadmap/STAR-KERNEL.md#5-a-terminating-descent-with-determinant-labels) solves it for compatible determinant labels across changing bases. RE2 checks a 450-row repair with 90 exterior rows and a [448-row example with incompatible frames](roadmap/STAR-KERNEL.md#8-overlapping-lists-and-the-obstruction-before-forgetting-labels). Arbitrary elliptic inputs and full vanishing remain open.
- **A rank-two test in every genus, 27 December 2026.** [Two markings](roadmap/RANK-TWO.md) reduce universal primitive detection to signed lists of functions and two-by-two minors. [Shared rank-two configurations](roadmap/RANK-TWO.md#5-shared-rank-two-configurations-in-any-genus) admit an explicit solution. [Six moves are optimal](roadmap/RANK-TWO.md#7-a-sharp-minimum-outside-the-shared-family) on a 150-row elliptic target outside that family. The two checked fillings cancel 15 and 1,590 exterior rows. The general equation remains open.
- **Shared elliptic faces, 27 December 2026.** [The torus comparison](roadmap/TORUS-CYCLES.md) removes the wedge test for primitive detection in all genera. [Simultaneous generation](roadmap/SHARED-FACES.md) holds when the collected deletion uses the shared faces of a general list of functions. The original columns need no common representatives. Seven determinants give a six-dimensional joint kernel on 105 faces. Unrestricted existence remains open.
- **A common elliptic determinant, 27 December 2026.** [The simplex construction](roadmap/COLUMN-POOL.md) fills all terminal cycles on arbitrarily many jointly general columns at one high determinant. It allows complete overlap. The seven-column calculation has 105 middle coordinates and a six-dimensional kernel. Unrestricted primitive generation is open.
- **Elliptic terminal complex, 27 December 2026.** [The outgoing differential](roadmap/TERMINAL-DIFFERENTIAL.md) kills all generally prepared group inputs. [Exactness on one general incoming support](roadmap/TERMINAL-DIFFERENTIAL.md#6-exactness-on-every-general-incoming-support) extends to certain overlapping unions. Two checked rank-five supports give a 55-column test of rank 53. Generation for arbitrary primitive cycles remains open.
- **A small pole window, 27 December 2026.** [The group-boundary argument](roadmap/POLE-WINDOW.md) reduces the universal test in positive genus to degree-$mg$ targets and residual moves through $(m+1)g$. Preparatory poles can be larger. At elliptic rank five only five-point deletions and the thirty-row relations are needed in the residual test. Generating every prescribed sum remains open.
- **Comparing pole reductions, 27 December 2026.** [The signed comparison](roadmap/COMPARING-LIFTS.md) removes poles above $(m+1)g$ from fillings of low targets by general balanced moves. In genus one the residual families are degree-$m$ deletions and [order-$m+1$ relations](roadmap/COMPARING-LIFTS.md#4-genus-one-and-the-last-order). Existence of such fillings is open.
- **Single-degree targets, 27 December 2026.** [Simultaneous descent](roadmap/SIMULTANEOUS-DESCENT.md) reduces every coloured group target to determinants with exactly $mg$ zeros for positive genus $g$ and rank $m$. In genus one at rank five a [thirty-row family](roadmap/SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher) requires and admits pole order six. Filling arbitrary resulting group sums is open.
- **Projective determinant descent, 27 December 2026.** [The line comparison](roadmap/PROJECTIVE-SYMBOLS.md) permits independent column scalings in the all-weight test. [A terminating reduction](roadmap/PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations) removes every rank-deficient row. Full-rank arrays in a common pencil also admit descent. The unrestricted full-rank equations remain open.
- **Determinant symbols, 27 December 2026.** [Two moves on functions](roadmap/DETERMINANT-SYMBOLS.md) detect the rank obstruction in every weight. [Bounded equivariant chains](roadmap/BOUNDED-BAR.md) bound the pole orders of targets and certificates by genus and rank. Deletion reduces to cycles and exterior powers at each determinant. The simultaneous evaluation step remains open.
- **Trace-fibre fillings, 27 December 2026.** [The signed box proof](roadmap/TRACE-FIBRES.md) fills one- and two-value trace boxes at every pole order, including repeated zeros and mixtures under the shared-edge condition. This settles the unipotent family with distinct residual roots. Every exterior row cancels. A bounded example requires multiple hyperbolic labels in one pair. Arbitrary bounded targets and all-weight vanishing remain open.
- **Bounded rank-two relations, 27 December 2026.** [The two-sided pole test](roadmap/BOUNDED-RELATIONS.md) covers every pointed positive-genus curve over $\overline{\mathbb Q}$. Vanishing of a given primitive is equivalent to a certificate with commutator orders at most $32g+18$, including the diagonal allowance. At genus one the cube bound is 50. Existence for all inputs remains open.
- **Independent line twists, 27 December 2026.** [The universal two-row test](roadmap/PICARD-FLAGS.md) remains equivalent after identifying lower flags up to degree-zero twists, chosen separately at each match. Upper rows can also be identified. This allows arbitrary auxiliary lines. A five-centre calculation still leaves exterior equations. Universal solvability is open.
- **Uniform elliptic generation, 27 December 2026.** [The short frame construction](roadmap/UNIFORM-GENERATION.md) represents every class of $H_1(\mathcal K)$ using commutator pole orders at most 42. Single trace orders are at most 16 and at most 11 on the collected square target. Filling these representatives above order four remains open.
- **Large single traces, 27 December 2026.** [The pair reflection formula](roadmap/HIGH-TRACES.md) gives square fillings whenever every matched single trace has pole order at least the sum of the two commutator orders minus three. For unrestricted inputs with maximum commutator order $d$, the remaining single labels have order at most $2d-4$. This leaves a cube equation, with no known general solution.
- **Mixed quartics, 27 December 2026.** [The shared-edge proof](roadmap/MIXED-QUARTICS.md) fills the odd projection of every elliptic edge cycle with commutator pole orders at most four, including arbitrary mixtures and unbounded single trace degrees. This kills its primitive image under the rank-two comparison. Generation by such representatives and universal filling remain open.
- **Flag incidences, 27 December 2026.** [Counting the two evaluations](roadmap/FLAG-INCIDENCE.md) gives exactly $(n+1)(2g-1)$ marked incidences per lower row of the free upper test for $g\ge1$. There is one per step on elliptic curves. At a split elliptic vertex a link construction leaves only type-zero equations. The Encabulator checks the full exterior residual. Cancellation at other vertices remains open.
- **Quartic lattices, 27 December 2026.** [The signed nerve calculation](roadmap/QUARTIC-LATTICES.md) supplies square fillings for the single-parameter quartic case. Together with [two elliptic fibres](roadmap/QUARTIC-FIBRES.md) this kills the primitive image for mixtures of the two semisimple reductions at commutator pole order exactly four. Arbitrary mixtures with other pairs and the universal filling theorem remain open.
- **Two elliptic fibres, 27 December 2026.** The [edge homotopy](roadmap/QUARTIC-FIBRES.md) handles commutator pole order four when all three traces descend to the elliptic $x$-line, including the case with two nonconstant diagonal entries. It fills the odd part using at most 80 squares per retained edge. Other trace fields and the universal filling problem remain open.
- **Low commutators, 27 December 2026.** [The edge equation](roadmap/LOW-COMMUTATORS.md) holds for arbitrary pairs with commutator pole order at most three on positive-genus curves over $\overline{\mathbb Q}$. The proof permits shared labels and unbounded individual trace poles. A reduction to these pairs is open.
- **One flag at two places, 27 December 2026.** The [flag construction](roadmap/FLAG-CUT.md) gives an equivalent all-weight test with one horizontal type set. Degree four admits a rank-nine triangle target or rank-seven graph cycles in a prescribed range. The existence of simultaneous fillings remains open.
- **Four directions, 26 December 2026.** In the [elliptic unipotent family](roadmap/FOUR-PATTERNS.md) with pole order at most four the primitive image vanishes, including for repeated marks and multiple branch zeros. The proof uses the actual centralizer and elliptic inversion. General pairs and all-weight coverage remain open.
- **Translated boxes, 26 December 2026.** The [unipotent reduction](roadmap/TRANSLATED-BOXES.md) now allows arbitrarily many directions under a condition on box intersections. It covers generic elliptic data in that family. An abstract four-direction pattern misses two dimensions. Its translation subgroup is excluded for elliptic data with simple branch zeros. General vanishing remains open.
- **Matrix loops, 26 December 2026.** For curve fields over $\overline{\mathbb Q}$ the weight-two obstruction in degree zero has an [edge presentation](roadmap/MATRIX-LOOPS.md) using noncommuting pairs modulo diagonal classes. [One elliptic family](roadmap/MATRIX-BOX.md) admits a terminating square reduction on its entire fixed set. Generation by such families remains open.
- **Additive flags, 26 December 2026.** The [universal test](roadmap/ADDITIVE-FLAGS.md) needs only indecomposable chamber columns and two sets of rows in consecutive ranks. On the elliptic input [graph cycles](roadmap/ACTIVE-CUBES.md) give an additive rank-six bound of $O_z(q_v^4)$ for a fixed representative. The ordinary rank-six cost and the [required upper estimates](roadmap/EXECUTION.md) remain open.
- **Puncture transfer, 26 December 2026.** A [bounded chain map](roadmap/PUNCTURE-TRANSFER.md) takes a product of buildings to one building. For each projected elliptic input a finite comparison fixes $m$ punctures. Its stabilized orbit in rank $4m+1$ bounds over geometric reductions at cost $O_z(q_v^4)$. This uses [absolute tree cycles](roadmap/PUNCTURE-TRANSFER.md#4-an-absolute-bound-on-the-trees) and the rank-two comparison. The bound is still polynomial. A uniform bound, or $o(\log\log p)$ along a subsequence, remains open.
- **Two fixed types, 26 December 2026.** The [rank-48 test](roadmap/ANCHOR-PAIRS.md) needs just 100 pairs of type patterns. Two separate primitives match seven of the sixteen face positions. After further repetition the remaining equation uses only rectangles and is independent of those choices. The [simulation](roadmap/anchor_pairs.py) checks simultaneous orbits in a finite model. The geometric rectangle equation is open.
- **Double boundaries, 26 December 2026.** [Forgetting flags](roadmap/DOUBLE-BOUNDARIES.md) preserves the required second homology after eightfold repetition. The elliptic test becomes membership in a matrix of at most sixteen terms per column in rank 48. In higher degrees one can restrict both filling indices to at least three. The [finite replay](roadmap/double_boundaries.py) checks the chains. Membership for general geometric inputs remains open.
- **Two punctures, 26 December 2026.** The [product calculation](roadmap/TWO-PUNCTURES.md) puts the elliptic test on triangle pairs. One equation uses tetrahedra times triangle cycles. In every weight the middle component of a comparison gives an equivalent filling test with both degrees at least two. The [finite example](roadmap/two_punctures.py) shows why the two separate boundary identities alone do not supply a filling. The geometric equations remain open.
- **Moving the line, 26 December 2026.** A [single twist](roadmap/GENERIC-LINE.md) removes every stabilized flag through the stable elliptic source vertex. In rank six a general suspension leaves exactly five distinct simple panels per flag in the bundle quotient. Varying the general insertion direction alone cannot eliminate them. The [replay](roadmap/panel_orbits.py) tests two apartments with split bottom bundles. Filling the residual cycle remains open.
- **Exterior powers, 26 December 2026.** The [projectors](roadmap/EXTERIOR-MAPS.md) test every group cycle without a primitive witness. The [lattice intervals](roadmap/LATTICE-INTERVALS.md) give explicit chain maps and bounded-width replacement below top dimension. On a pointed double cover over $\overline{\mathbb Q}$ ramified at the puncture, the degree-four test uses just the two signs. In the elliptic case [one stable vertex](roadmap/OPPOSITE-PANELS.md) cancels the prescribed part of the stabilized chain at sharp local cost. The other panels remain.
- **Moving and filling.** The [two-mark restriction](roadmap/FOUR-MARKS.md) preserves fourth homology for every prescribed finite set. Under the rank-two comparison, [a uniform move](roadmap/MOVE-MARKS.md) avoids any finite set of marks on a curve. This leaves the problem of filling the moved cycle. The [chamber graph](roadmap/DISCRIMINANT.md) eliminates forests in the symplectic approach.
- **Weight-two generation.** [Transfers from curves and simply connected varieties](roadmap/GENERATION.md) span all classes in nonpositive degrees over arbitrary fields.
- **First failure in any weight.** In $K$-degree $n$, [size $n+1$ is necessary and sufficient](roadmap/FIRST-ORBIT.md) for a nonzero primitive modulo constants at a first failing weight. A [cofinal filling bound](roadmap/COFINAL-FILLINGS.md) at size $n+2$ would prove full vanishing. The bound is open.
- **Geometric reduction.** Beyond curves it suffices to test [simply connected models with ample canonical bundle](roadmap/DIAGONAL.md). In finite characteristic [powers of a genus-two curve](roadmap/ABELIAN-TYPE.md) satisfy weight-two vanishing through degree one. Broader results there depend on a preprint.
- **Elliptic cycles.** Only [nonzero top cycles on the edges](roadmap/FIRST-ORBIT.md#5-what-the-elliptic-prisms-must-carry) can contribute to the odd primitive image. The [first marked test](roadmap/PRIVATE-POINTS.md) holds for additional families with shared faces.
- **Symplectic method.** [One-point changes](roadmap/ONE-POINT.md) reduce the elliptic target to a map on relations in third homology at matrix size six. Its odd primitive image is open.
- **Products in characteristic $p$.** [Frobenius](roadmap/FROBENIUS-PRODUCTS.md) gives all weights on products of two curves over $\overline{\mathbb F}_p$ and weight two on products of any number with Jacobians split up to isogeny into elliptic curves.
- **All fields.** In each weight and characteristic, a [fixed dilation minus two](roadmap/PRIMITIVE-LAWS.md) is injective. Finite cokernel dimension would suffice for vanishing. Surjectivity remains open.
- **Arbitrary torsion on the cyclic pencil.** [The Fourier argument](roadmap/HESSIAN.md) gives quartic generation when all triples come from the orbit pencil of one order-three automorphism. It includes three-primary torsion. For nontorsion points a [finite difference](roadmap/HESSIAN.md#7-a-finite-difference-identity-for-points-of-infinite-order) of the input bounds. General cubic pencils remain open.
- **Finite marked lifts.** [Symmetric rectangles](roadmap/FINITE-LIFT.md) realize the whole mixed tensor. A finite unrestricted filling now always exists after correction. The intermediate lists use one varying derivative and a common torsion point. [Five-torsion](roadmap/TORSION-REDUCTION.md) gives another support case for quartic generation.
- **All weights.** The [rank question](roadmap/TRANSLATE-BOUND.md) reduces to additive evaluations on simple abelian varieties at a single prime. [Geometric products](roadmap/TRANSLATE-CHAINS.md) reduce the cubical rows needed at a first failure. The linear bound remains open.
- **Direct elliptic reduction.** [Complete triples](roadmap/FIBRE-ENERGY.md) now admit finite descent modulo quartics for any one integral point grading, without a closed marked lift. [Residual pairs](roadmap/RESIDUAL-GRADES.md) can be graded simultaneously. The bounded remainder still includes all torsion. [Other reductions](roadmap/CLOSURE.md) leave elliptic generation and the all-weight bound open.
- **Finite support.** [Companion triangles](roadmap/COMPANIONS.md) clear the marked error on any prescribed finite list of pair classes. All equations admit locally finite solutions. For finite closed lifts, the [height theorem](roadmap/HIGH-SWITCHES.md) now treats all four exceptional patterns above a fixed bound. Finite global cancellation and the bounded remainder are open.
- **Elliptic scope.** [Cyclic support](roadmap/CYCLIC.md) and [variation](roadmap/VARIATION.md) give draft arguments for larger defect-two families, subject to the geometric comparisons. [Descent](roadmap/DESCENT.md) removes defect four. A [common reflection](roadmap/SINGLETON.md) treats lifts of three-plus-one sums under the stated hypotheses. The [cross-pencil calculation](roadmap/SWITCHES.md) now treats all odd cancellations with zero deletion on complete fibres modulo translation. The [four-fibre problem](roadmap/CLOSURE.md#2-what-would-close-the-elliptic-case) remains open.
- **Odd symplectic obstruction.** [Join generators](roadmap/JOINS.md) reduce the question to [periods of graph loops](roadmap/PERIODS.md). On the test curve the [order-six symmetry](roadmap/PARITY.md) singles out two characters. The period map kills an infinite-dimensional part of this source. The remaining primitive image is open.
- **Rank-six fillings.** The [new estimates](roadmap/FILLINGS.md) give a fixed slope range and an upper bound depending on the residue field size. An [explicit Pontryagin square](roadmap/SQUARE.md) rules out a constant bound on all stabilizations. The relevant primitive classes remain open. The [symplectic calculation](roadmap/SYMPLECTIC.md) isolates the odd part of a transgression in matrix size eight.
- **Elliptic curves.** The [orbit argument](roadmap/ORBIT.md) would force a nonzero obstruction to have exactly rank five on a punctured elliptic curve over a number field. The [uniform bound on fillings](roadmap/FINITE-ORBIT.md) is missing. These are research arguments for review.
- **One quadratic per characteristic.** [Independent copies](roadmap/SWAP.md) reduce the full field conjecture to minus eigenspaces for one extension per characteristic in every positive weight. In characteristic zero the extension can be $\mathbb C/\mathbb R$.
- **Proof plan.** The [next steps](roadmap/CLOSURE.md) separate the remaining elliptic question from an all-weight rank test on disjoint translates.
- **All weights.** The [higher Chow criterion](roadmap/HORNER.md) reduces rational Beilinson–Soulé over all fields to a dimension bound on alternating classes of smooth affine opens over the prime fields. The bound is open.

These are unrefereed research proofs. See [the report, §25](final-report.md#25-the-december-2026-plan-tracks-s-c-and-rungs-w2-and-w3) for the hypotheses and remaining steps.

## The Campaign 22 experiment

Start with nine polynomial factors and form a list of rational functions. Their tensor equations have 49 independent solutions. The formal identities confined to that list explain only 48. A change of sign in one variable suggests adding a single factor, $xy+1$.

| Campaign 22 · degree at most four | Symbols | Kernel dimension | Rank of known identities | Missing directions |
|---|---:|---:|---:|---:|
| Original nine factors | 102 | 49 | 48 | **1** |
| With $xy+1$ | 156 | 81 | 81 | **0** |

[One certificate](campaign22/pilot/README.md) recovers the original 26-symbol target using 34 relations. All 54 added symbol coordinates cancel. A [second search](campaign22/README.md#why-four-is-minimal-for-detection) proves that four columns are necessary and sufficient to detect the missing direction **within this list**.

The example explains why a fixed search can fail even when a finite identity exists. The open question in arbitrary degree is how to choose extra symbols and prove that the process always terminates.

## Verify it locally

The local reduction runs with the Python standard library. To compare it with the original edge model, follow the [environment setup](HANDOVER.md#5-set-up-and-check-everything) and run these commands from the repository root.

~~~sh
.venv/bin/python -B roadmap/w3_z_c2.py check 60 --repo .
.venv/bin/python -B roadmap/w3_z_c2.py window 10 --repo .
~~~

The second command independently computes the boundary kernel on $[0,10]\times\mathbb Z/2$ and reduces all 1,241 basis vectors. The [proof](roadmap/L-Z-C2.md) covers arbitrary finite support.

For the [finite groups](roadmap/FINITE.md), [alternating witness](roadmap/WEDGE.md), split identities, [single-centre obstruction](roadmap/w3_obstruction.py) and exceptional field $\mathbb F_2$, run

~~~sh
.venv/bin/python -B roadmap/w3_finite.py
.venv/bin/python -B roadmap/w3_unit.py
.venv/bin/python -B roadmap/w3_wedge.py
.venv/bin/python -B roadmap/w3_split.py
.venv/bin/python -B roadmap/w3_cubic.py
.venv/bin/python -B roadmap/w3_obstruction.py
.venv/bin/python -B roadmap/w3deg2.py field 2
~~~

### Campaign 22 pilot

From the repository root with Python 3.12, run

~~~sh
python3 -m venv .venv
.venv/bin/python -m pip install sympy==1.14.0
.venv/bin/python -B verify.py
~~~

This checks the archived manifests, rebuilds both critical matrices, verifies the two certificates and rejects a deliberately damaged solution. It needs no native installation. [Full enumeration and fresh Encabulator generation](ENCABULATOR.md#run-now) are separate options.

## Where the proof stands

| Question | Current answer | Evidence |
|---|---|---|
| What exactly must vanish? | A projective homology group measures the obstruction to a finite correction. | [Triangle reduction](campaign5/Reduction.md) · [Comparison](campaign6/Comparison.md) |
| How far does the direct approach go? | The arguments cover up to five exceptional classes and several cases at six, under stated field inputs. General six-class configurations remain open. | [Reduction](campaign16/Reduction.md) · [Five classes](campaign17/FiveExceptions.md) · [Six classes](campaign21/README.md) |
| Can we avoid counting classes one at a time? | The new route uses formal trilogarithm identities over rational function fields. The proposed reduction and degree-one argument are ready for review. | [Mathematical plan](campaign22/PLAN.md) · [Next experiments](ENCABULATOR.md#execution-queue) |
| What has the [December 2026 plan](roadmap/PLAN.md) added? | The plan proves KRS Remark 10.10 in residue characteristic zero and treats formal weight two at t-degree ≤ 2 in characteristic other than two. Track C gives rank ≥ 3 for a nonzero class in $K_4^{(2)}(\mathbb Q(E))_{\mathbb Q}$. Rank alone cannot finish the argument. | [Specialization](roadmap/specialization/README.md) · [W2](roadmap/W2.md#degree-two-a-proof-by-five-term-relations) · [Track C](roadmap/trackC.md) |
| What is proved at weight 3, t-degree ≤ 2? | The new research proof gives unrestricted (G3) through this degree over every field. The single family $E$ suffices over F₃ and F₅. Conjecture W3₂ asks for this stronger conclusion in characteristic other than two. It remains open. | [Field proof](roadmap/DEGREE-TWO.md) · [Earlier finite computations](roadmap/W3.md) · [Split proof](roadmap/SPLIT.md) |
| What does the linear route still need? | Given KRS, the weight-2 case is equivalent to one generation statement (G3). Step 2 of its reduction is now machine-checked in Lean with Mathlib. At a genus-one prime, the local degree-two calculation still leaves the problem of obtaining representatives of that degree. | [Main research document §24](final-report.md#24-roadmap-and-phase-2--the-first-open-prime-branch-claudedetermined-bardeen-nrol2a) · [Roadmap](roadmap/README.md) · [Paper](paper/weight-two.pdf) |

## For reviewers

- **Check the mathematics** in the [mixed-tensor argument](campaign22/PLAN.md#3-a-proposed-exact-matrix-test) and the [field assumptions](campaign13/Endpoints.md#4-field-input-and-audit-boundary).
- **Check a computation** with the [independent SymPy verifier](campaign22/pilot/check_lift.py) or inspect the [Encabulator 2](https://github.com/HMarcusWH/Riemann-Encabulator-2) [search certificates](campaign22/search.json).
- **Trace the history** through the [campaign index](CAMPAIGNS.md), including corrected claims, formalization scope and reproduction commands. [Review guidance](CONTRIBUTING.md) explains how to report a gap or supply a witness.
- **Continue the research** from the [handover](HANDOVER.md). It lists what is proved, what is open and the next steps. Coding agents should also read [AGENTS.md](AGENTS.md).

The next proof targets are in the [plan's ladder](roadmap/PLAN.md#5-the-ladder) and [W3.md §8](roadmap/W3.md#8-next-steps).

- **Review.** Check [local closure](roadmap/LOCAL.md) in arbitrary rank and the [lift from local edges to full field relations](roadmap/DEGREE-TWO.md).
- **Degree reduction.** Treat the remaining nonsplit cubics and the [remaining quartic terms](roadmap/CUBIC.md), then seek a reduction for arbitrary representatives.
- **Full conjecture.** Prove the [alternating dimension bound](roadmap/HORNER.md) or construct the translation homotopy in the [full plan](roadmap/VANISHING.md).
