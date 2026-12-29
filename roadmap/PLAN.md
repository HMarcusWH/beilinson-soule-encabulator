# A plan to prove weight-two Beilinson–Soulé

25 December 2026 · Research repository at [c376e84](https://github.com/HMarcusWH/beilinson-soule-encabulator/tree/c376e84) · [Encabulator 2 at d82dd20](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/d82dd20609d5e47e27e48c5f14e6cf6b3fd72994) (MCP 0.5.0) · [Roadmap](README.md) · [Campaign 22–26 plan](../campaign22/PLAN.md) · [Main research document](../final-report.md) · [Handover](../HANDOVER.md)

**Goal.** Prove the Beilinson–Soulé vanishing conjecture. This plan targets its first open case: rational coefficients, weight 2, degree 0, characteristic 0, that is $K_4^{(2)}(F)_{\mathbb Q}=0$ for every field $F$ of characteristic zero. The smallest open instance is a single elliptic curve: $K_4^{(2)}(\mathbb Q(E))_{\mathbb Q}=0$ for $E/\mathbb Q$ (OB-1).

**Be clear about the odds.** The conjecture has been open since the 1980s. Every known case comes from the homology of arithmetic groups (Borel for number fields, Harder for curves over finite fields) or from localization. No plan can promise a proof. This plan is built so that:

- each stage yields either a theorem or a precisely stated obstruction;
- each route has an early test on a statement already known to be true, so a route that cannot work is dropped early;
- the Encabulator certifies every finite claim, and the reasoning that no finite computation replaces is assigned explicitly.

**Quartics on cubic pencils, 29 December 2026.** [The cyclic calculation](CYCLIC-QUARTICS.md) proves quartic generation on the single order-three quotient with arbitrary point orders. [Moving complete triples](PENCIL-MOVING.md) avoids any proper closed set of normalized centres on any elliptic curve. Both are research proofs in the rational odd quotient. The cyclic filling cost is bounded by a computable function of input length. The moving cost is linear. The general mixed and all-weight problems remain open.

**Cubic circuits, 28 December 2026.** [Two-face loops](CUBIC-CIRCUITS.md) fill by triangles modulo lower lists. A projective representative on complete triples gives an [arbitrary-point cyclic-pencil theorem](CYCLIC-FRAMES.md) under the comparison arguments. A [genus calculation](CYCLIC-FRAMES.md#7-multiplication-on-cyclic-and-other-pencils) excludes scalar multiplication on a general noncyclic pencil. Neither unrestricted target is closed.

**BS107–114, 28 December 2026.** [Degree descent](DEGREE-DESCENT.md) treats arbitrary elliptic inputs down to cubic cross-ratios. [Translation and families](CUBIC-ROWS.md) remove the lower image under the project comparisons. [RE2 covers all 208 directions](CUBIC-ROWS.md#5-a-rational-family-and-a-complete-finite-calculation) in one cubic test with a rational variation column. [Short support](SHORT-SUPPORT.md) gives a field-independent filling bound for $2m\le n$ and in degree four up to five words. Both unrestricted targets remain open.

**BS99–106, 28 December 2026.** [Signed lists on a quadratic twist](TWISTED-LISTS.md) express the elliptic problem over a rational base. The remaining group inputs can be taken to have full adjoint trace field. [Binary fillings and the null-line argument](SPLIT-FILLINGS.md) treat every proper joint closure on twisted lifts. [Linear changes in arbitrary rank](LINEAR-LAYERS.md) remove whole antichains when the retained labels descend. On a two-sided cut [the fields may differ](TWO-FIELDS.md). The unbounded support condition is open.

**Frame residues, 28 December 2026.** [The rank-six transgression](FRAME-RESIDUES.md#4-the-comparison-and-both-directions-of-the-test) has exactly the evaluation and total-deletion quotient as its target, in rank $n+2$ generally. [A single pencil](FIBRE-RESIDUES.md) suffices for the unrestricted equation, with at most one mixed column per row. In the elliptic pole-five test one can use four complete horizontal fibres. A common multiplier gives triangular transfers on every separated terminal basis. It cancels all faces of each terminal deletion, including special inputs. Adapting the bases bounds the outputs per incoming generator by $m(m+3)/2$ for every elliptic size $m\ge5$ in any characteristic. At size five this reduces thirty to twenty, possibly using more generators. [Signed paths](RESIDUE-RETURNS.md) give simultaneous finite fillings for a family with shared exterior terms. Evaluations with only two entries above order $m-1$ cannot by themselves fill nonzero full-rank order-$m$ sums on an elliptic curve. **Open.** Generation for arbitrary primitive sources, elliptic vanishing and the full conjecture.

**Auxiliary flags on all faces, 28 December 2026.** [The simultaneous cone construction](FLAG-OVERLAPS.md#2-one-choice-on-every-transported-intersection) cancels every interior face. With constant first columns all missing projections are units. On a cycle [each proper support](FLAG-OVERLAPS.md#4-which-terminal-sums-vanish) of the terminal prefixes fills separately. Full support retains coefficient one. [Compatible covectors](FLAG-OVERLAPS.md#6-a-sufficient-condition-with-varying-covectors) give a sufficient condition for that last term. **Open.** Produce a filling for every prescribed primitive. The elliptic case and full vanishing remain open.

**Exterior corrections and changes of tree, 28 December 2026.** [Repeated lifts](EXTERIOR-EXCHANGE.md#1-what-repeated-lifts-can-recover) recover every difference at the common determinant. The [stable determinant map](EXTERIOR-EXCHANGE.md#2-a-stable-determinant-map) and the [three column changes](EXTERIOR-EXCHANGE.md#4-a-tree-exchange-in-three-column-changes) separate the full flag calculation from one local cut. The [short apex identity](EXTERIOR-EXCHANGE.md#6-prescribing-one-output-and-keeping-every-side-face) expresses the remaining class by differences on shared faces. **Open.** Recover a combination with nonzero coefficient sum for each primitive by an identity on the actual chains.

**A single determinant for a whole source, 28 December 2026.** [Simultaneous interpolation](COMMON-SOURCE.md#2-simultaneous-construction-and-pole-bound) moves every finite source to one fresh determinant in the unrestricted function model. The [recovery lemma](COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant) determines the chain at that determinant from the exterior kernel and forces its last deletion to vanish. Proving that the projected recovered tails cover every prescribed primitive remains open.

**Source factorization, 28 December 2026.** [The local generator theorem](SOURCE-FACTORIZATION.md#2-local-generators-and-an-exterior-quotient) identifies the quotient by lift changes and augmented-list relations with an exterior power. [Matching cofactor data](SOURCE-FACTORIZATION.md#4-a-source-formula-with-matching-cofactors) give $R=CA+HB$ on the whole indicated source. The [two stable boundary tests](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) impose the primitive and weight conditions. **Open.** Factorization on arbitrary prescribed inputs, equivalently the [dual inclusion (9)](SOURCE-FACTORIZATION.md#6-which-separating-functionals-can-survive).

**Representative transfers, 28 December 2026.** [The two panel equations](FLAG-TRANSFERS.md#4-the-two-equations-and-their-separate-solutions) characterize simultaneous flag lifting after the intermediate deletions have been eliminated. [Translated gluing](TRANSLATED-GLUING.md) proves generation for families with private exterior determinants and separated central rows, including loops with incompatible representatives. [RE2](TRANSLATED-GLUING.md#5-a-four-cube-with-incompatible-representatives) fills 600 exterior rows and cancels all 60 shared rows. Existence for every prescribed primitive remains open.

**Terminal flags, 28 December 2026.** [The flag equations](TERMINAL-FLAGS.md) detect the full five-column quotient on general inputs and test any finite candidate family simultaneously. [RE2](TERMINAL-FLAGS.md#4-a-filling-across-three-different-determinants) recovers a constructed 9,000-flag filling across three determinants with 600 exterior flags cancelled. **Open.** Existence of a sufficient family for every prescribed sum, elliptic vanishing and the full conjecture.

**Grid and array comparison, 28 December 2026.** [The contribution of the order-six kernel](TERMINAL-GRIDS.md) to the five-column quotient is generated by the twenty-grid basis sums alone. They induce the thirty-term differential with a minus sign. [RE2 compares all 900 rows](TERMINAL-GRIDS.md#6-exact-comparison) in one example. **Open.** Membership for every prescribed sum in the simultaneous image of $D_6$, the elliptic case and full vanishing.

**Elliptic grid equations, 28 December 2026.** [The order-six kernel](GRID-BLOCKS.md) has explicit generators on general grids, including ties. [Order-five moves](TWO-TOPS.md) leave at most two highest minors per quadruple. The [one-label test](FIVE-SYMBOLS.md) reduces the remaining obstruction to a signed sum of five-column bases and their duals. [RE2](GRID-BLOCKS.md#6-exact-checks) verifies 27 independent cancellations on 280 overlapping columns. **Open.** Simultaneous generation of the required order-five sums, elliptic vanishing and the full conjecture.

**Elliptic orders five and six, 27 December 2026.** [Strict descent](STRICT-GRIDS.md) and [the iteration argument](ITERATED-GRIDS.md) bring prescribed characteristic-zero elliptic targets down to order $n+1$. In signed degree four [the residual test](FIVE-SIX-GRIDS.md) can use height-five targets and height-six moves, retaining all exterior rows of both orders. [RE2 reconstructs](FIVE-SIX-GRIDS.md#3-twenty-grids-with-simultaneous-exterior-cancellation) a 20-grid filling of 1,680 full-field rows, cancelling all 360 order-six rows. **Open.** Generation for arbitrary prepared targets, elliptic vanishing and the full conjecture.

**Determinant generation, 27 December 2026.** [The rectangular construction](DETERMINANT-LINKS.md) fills every prescribed simultaneous cycle on all rows incident to any preassigned finite set of determinants. It includes exterior rows there. The exact [RE2 replay](DETERMINANT-LINKS.md#5-exact-example-at-the-first-remaining-order) cancels 636 extra rows on two selected determinants but leaves 2,688 elsewhere. Independently, [height descent](ELLIPTIC-HEIGHT.md) and [complementary cones](DUAL-CONES.md) reduce the global elliptic test to full-field rows of height at least five with no constant vector on either side. **Open.** One finite filling satisfying all surviving rows, the elliptic case and full field vanishing.

**Two terminating repairs, 27 December 2026.** [The cone construction](PAIRED-STARS.md#1-a-cone-specific-to-each-tuple) works with different two-dimensional spaces of minor functions on different rows. [Polynomial descent](PAIRED-STARS.md#4-sufficiency-over-a-polynomial-subring) works for arbitrary degrees in one parameter, even if only the collected target uses it. Both work across weights. In characteristic zero [joint repair](PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation) allows different polynomial parameters on different rows and mixtures of the two families. RE2 checks a nonzero odd cycle crossing two product pencils, with 32 target rows and 128 exterior rows. The unrestricted repair remains open.

**Stable flag duality, 27 December 2026.** [The tensor flag comparison](STAR-DUALITY.md) reduces all weights to one mixed boundary equation, removing the separate vector homology test. On odd elliptic pure inputs [the Gale-even component always fills](STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling). The remaining equation uses only rank-three six-tuples with specified signs. Matching one opposite pair of minors eliminates a row. RE2 checks 1,800 target and 360 exterior rows. The remaining sign and the general conjecture are open.

**Star kernel and elliptic repair, 27 December 2026.** [Complementary minors](STAR-KERNEL.md) identify the rank-two star kernel modulo projections with relative group homology. [Odd elliptic vector cycles fill](STAR-KERNEL.md#3-odd-elliptic-vector-cycles-always-fill) in degree four. This leaves [one simultaneous equation on quadruples](STAR-KERNEL.md#4-which-relative-generators-can-enter-the-repair). [Finite descent](STAR-KERNEL.md#5-a-terminating-descent-with-determinant-labels) solves it for compatible determinant labels across changing bases. RE2 checks a 450-row repair with 90 exterior rows and a [448-row example with incompatible frames](STAR-KERNEL.md#8-overlapping-lists-and-the-obstruction-before-forgetting-labels). Arbitrary elliptic inputs and full vanishing remain open.

**A rank-two test in every genus, 27 December 2026.** [Two markings](RANK-TWO.md) reduce universal primitive detection to signed lists of functions and two-by-two minors. [Shared rank-two configurations](RANK-TWO.md#5-shared-rank-two-configurations-in-any-genus) admit an explicit solution. [Six moves are optimal](RANK-TWO.md#7-a-sharp-minimum-outside-the-shared-family) on a 150-row elliptic target outside that family. The two checked fillings cancel 15 and 1,590 exterior rows. The general equation remains open.

**Shared elliptic faces, 27 December 2026.** [The torus comparison](TORUS-CYCLES.md) removes the wedge test for primitive detection in all genera. [Simultaneous generation](SHARED-FACES.md) holds when the collected deletion uses the shared faces of a general list of functions. The original columns need no common representatives. Seven determinants give a six-dimensional joint kernel on 105 faces. Unrestricted existence remains open.

**A common elliptic determinant, 27 December 2026.** [The simplex construction](COLUMN-POOL.md) fills all terminal cycles on arbitrarily many jointly general columns at one high determinant. It allows complete overlap. The seven-column calculation has 105 middle coordinates and a six-dimensional kernel. Unrestricted primitive generation is open.

**Elliptic terminal complex, 27 December 2026.** [The outgoing differential](TERMINAL-DIFFERENTIAL.md) kills all generally prepared group inputs. [Exactness on one general incoming support](TERMINAL-DIFFERENTIAL.md#6-exactness-on-every-general-incoming-support) extends to certain overlapping unions. Two checked rank-five supports give a 55-column test of rank 53. Generation for arbitrary primitive cycles remains open.

**A small pole window, 27 December 2026.** [The group-boundary argument](POLE-WINDOW.md) reduces the universal test in positive genus to degree-$mg$ targets and residual moves through $(m+1)g$. Preparatory poles can be larger. At elliptic rank five only five-point deletions and the thirty-row relations are needed in the residual test. Generating every prescribed sum remains open.

**Comparing pole reductions, 27 December 2026.** [The signed comparison](COMPARING-LIFTS.md) removes poles above $(m+1)g$ from fillings of low targets by general balanced moves. In genus one the residual families are degree-$m$ deletions and [order-$m+1$ relations](COMPARING-LIFTS.md#4-genus-one-and-the-last-order). Existence of such fillings is open.

**Single-degree targets, 27 December 2026.** [Simultaneous descent](SIMULTANEOUS-DESCENT.md) reduces every coloured group target to determinants with exactly $mg$ zeros for positive genus $g$ and rank $m$. In genus one at rank five a [thirty-row family](SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher) requires and admits pole order six. Filling arbitrary resulting group sums is open.

**Projective determinant descent, 27 December 2026.** [The line comparison](PROJECTIVE-SYMBOLS.md) permits independent column scalings in the all-weight test. [A terminating reduction](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations) removes every rank-deficient row. Full-rank arrays in a common pencil also admit descent. The unrestricted full-rank equations remain open.

**Determinant symbols, 27 December 2026.** [Two moves on functions](DETERMINANT-SYMBOLS.md) detect the rank obstruction in every weight. [Bounded equivariant chains](BOUNDED-BAR.md) bound the pole orders of targets and certificates by genus and rank. Deletion reduces to cycles and exterior powers at each determinant. The simultaneous evaluation step remains open.

**Trace-fibre fillings, 27 December 2026.** [The signed box proof](TRACE-FIBRES.md) fills one- and two-value trace boxes at every pole order, including repeated zeros and mixtures under the shared-edge condition. This settles the unipotent family with distinct residual roots. Every exterior row cancels. A bounded example requires multiple hyperbolic labels in one pair. Arbitrary bounded targets and all-weight vanishing remain open.

**Bounded rank-two relations, 27 December 2026.** [The two-sided pole test](BOUNDED-RELATIONS.md) covers every pointed positive-genus curve over $\overline{\mathbb Q}$. Vanishing of a given primitive is equivalent to a certificate with commutator orders at most $32g+18$, including the diagonal allowance. At genus one the cube bound is 50. Existence for all inputs remains open.

**Independent line twists, 27 December 2026.** [The universal two-row test](PICARD-FLAGS.md) remains equivalent after identifying lower flags up to degree-zero twists, chosen separately at each match. Upper rows can also be identified. This allows arbitrary auxiliary lines. A five-centre calculation still leaves exterior equations. Universal solvability is open.

**Uniform elliptic generation, 27 December 2026.** [The short frame construction](UNIFORM-GENERATION.md) represents every class of $H_1(\mathcal K)$ using commutator pole orders at most 42. Single trace orders are at most 16 and at most 11 on the collected square target. Filling these representatives above order four remains open.

**Large single traces, 27 December 2026.** [The pair reflection formula](HIGH-TRACES.md) gives square fillings whenever every matched single trace has pole order at least the sum of the two commutator orders minus three. For unrestricted inputs with maximum commutator order $d$, the remaining single labels have order at most $2d-4$. This leaves a cube equation, with no known general solution.

**Mixed quartics, 27 December 2026.** [The shared-edge proof](MIXED-QUARTICS.md) fills the odd projection of every elliptic edge cycle with commutator pole orders at most four, including arbitrary mixtures and unbounded single trace degrees. This kills its primitive image under the rank-two comparison. Generation by such representatives and universal filling remain open.

**Flag incidences, 27 December 2026.** [Counting the two evaluations](FLAG-INCIDENCE.md) gives exactly $(n+1)(2g-1)$ marked incidences per lower row of the free upper test for $g\ge1$. There is one per step on elliptic curves. At a split elliptic vertex a link construction leaves only type-zero equations. The Encabulator checks the full exterior residual. Cancellation at other vertices remains open.

**Quartic lattices, 27 December 2026.** [The signed nerve calculation](QUARTIC-LATTICES.md) supplies square fillings for the single-parameter quartic case. Together with [two elliptic fibres](QUARTIC-FIBRES.md) this kills the primitive image for mixtures of the two semisimple reductions at commutator pole order exactly four. Arbitrary mixtures with other pairs and the universal filling theorem remain open.

**Two elliptic fibres, 27 December 2026.** The [edge homotopy](QUARTIC-FIBRES.md) handles commutator pole order four when all three traces descend to the elliptic $x$-line, including the case with two nonconstant diagonal entries. It fills the odd part using at most 80 squares per retained edge. Other trace fields and the universal filling problem remain open.

**Low commutators, 27 December 2026.** [The edge equation](LOW-COMMUTATORS.md) holds for arbitrary pairs with commutator pole order at most three on positive-genus curves over $\overline{\mathbb Q}$. The proof permits shared labels and unbounded individual trace poles. A reduction to these pairs is open.

**One flag at two places, 27 December 2026.** The [flag construction](FLAG-CUT.md) gives an equivalent all-weight test with one horizontal type set. Degree four admits a rank-nine triangle target or rank-seven graph cycles in a prescribed range. The existence of simultaneous fillings remains open.

**Four directions, 26 December 2026.** In the [elliptic unipotent family](FOUR-PATTERNS.md) with pole order at most four the primitive image vanishes, including for repeated marks and multiple branch zeros. The proof uses the actual centralizer and elliptic inversion. General pairs and all-weight coverage remain open.

**Translated boxes, 26 December 2026.** The [unipotent reduction](TRANSLATED-BOXES.md) now allows arbitrarily many directions under a condition on box intersections. It covers generic elliptic data in that family. An abstract four-direction pattern misses two dimensions. Its translation subgroup is excluded for elliptic data with simple branch zeros. General vanishing remains open.

**Matrix loops, 26 December 2026.** For curve fields over $\overline{\mathbb Q}$ the weight-two obstruction in degree zero has an [edge presentation](MATRIX-LOOPS.md) using noncommuting pairs modulo diagonal classes. [One elliptic family](MATRIX-BOX.md) admits a terminating square reduction on its entire fixed set. Generation by such families remains open.

**Additive flags, 26 December 2026.** The [universal test](ADDITIVE-FLAGS.md) needs only indecomposable chamber columns and two sets of rows in consecutive ranks. On the elliptic input [graph cycles](ACTIVE-CUBES.md) give an additive rank-six bound of $O_z(q_v^4)$ for a fixed representative. The ordinary rank-six cost and the [required upper estimates](EXECUTION.md) remain open.

**Puncture transfer, 26 December 2026.** A [bounded chain map](PUNCTURE-TRANSFER.md) takes a product of buildings to one building. For each projected elliptic input a finite comparison fixes $m$ punctures. Its stabilized orbit in rank $4m+1$ bounds over geometric reductions at cost $O_z(q_v^4)$. This uses [absolute tree cycles](PUNCTURE-TRANSFER.md#4-an-absolute-bound-on-the-trees) and the rank-two comparison. The bound is still polynomial. A uniform bound, or $o(\log\log p)$ along a subsequence, remains open.

**Two fixed types, 26 December 2026.** The [rank-48 test](ANCHOR-PAIRS.md) needs just 100 pairs of type patterns. Two separate primitives match seven of the sixteen face positions. After further repetition the remaining equation uses only rectangles and is independent of those choices. The [simulation](anchor_pairs.py) checks simultaneous orbits in a finite model. The geometric rectangle equation is open.

**Double boundaries, 26 December 2026.** [Forgetting flags](DOUBLE-BOUNDARIES.md) preserves the required second homology after eightfold repetition. The elliptic test becomes membership in a matrix of at most sixteen terms per column in rank 48. In higher degrees one can restrict both filling indices to at least three. The [finite replay](double_boundaries.py) checks the chains. Membership for general geometric inputs remains open.

**Two punctures, 26 December 2026.** The [product calculation](TWO-PUNCTURES.md) puts the elliptic test on triangle pairs. One equation uses tetrahedra times triangle cycles. In every weight the middle component of a comparison gives an equivalent filling test with both degrees at least two. The [finite example](two_punctures.py) shows why the two separate boundary identities alone do not supply a filling. The geometric equations remain open.

**Moving the line, 26 December 2026.** A [single twist](GENERIC-LINE.md) removes every stabilized flag through the stable elliptic source vertex. In rank six a general suspension leaves exactly five distinct simple panels per flag in the bundle quotient. Varying the general insertion direction alone cannot eliminate them. The [replay](panel_orbits.py) tests two apartments with split bottom bundles. Filling the residual cycle remains open.

**Exterior powers, 26 December 2026.** The [projectors](EXTERIOR-MAPS.md) test every group cycle without a primitive witness. The [lattice intervals](LATTICE-INTERVALS.md) give explicit chain maps and bounded-width replacement below top dimension. On a pointed double cover over $\overline{\mathbb Q}$ ramified at the puncture, the degree-four test uses just the two signs. In the elliptic case [one stable vertex](OPPOSITE-PANELS.md) cancels the prescribed part of the stabilized chain at sharp local cost. The other panels remain.

**Fixed boundaries.** The [projective-line relation](FOUR-MARKS.md) removes both the four-mark and three-mark obstructions. For each fixed finite set $T$, restricting every cube to at most two marks in $T$ induces an isomorphism on fourth homology. The proof transports one torus relation and varies a single parameter to recover the constant units. The [four-column replay](four_marks.py) checks the finite example. There is no assertion of vanishing of the restricted homology.

**Moving marks, 26 December 2026.** The [semilocal calculation](MOVE-MARKS.md) reduces a four-cycle to at most one mark per cube in any prescribed finite set. With the rank-two comparison the [Jacobian construction](MOVE-MARKS.md#6-moving-all-marks-at-once-through-the-jacobian) avoids the whole set at a cost bounded independently of it. The comparison chain has the difference of two cycles as boundary. Vanishing would require a filling of one cycle. The [chamber graph](DISCRIMINANT.md) tests the other elliptic approach. A forest contributes zero, and a nonzero edge requires infinite-dimensional orbit span under each indicated additive subgroup.

**Generation in weight two.** The [interpolation identity](GENERATION.md#5-the-interpolation-identity-with-the-curve-term-retained) keeps the curve correction and yields generation over arbitrary fields by transfers of classes from curves and simply connected varieties with ample canonical bundle. The higher-weight extension assumes the stated lower-weight vanishings. The source groups remain to be treated.

**Exact matrix size, 26 December 2026.** A first failure of weight $q$ in $K$-degree $n\ge 2q$ must have [a nonzero top cycle in size $n+1$](FIRST-ORBIT.md). Derived base change along rank removes constants and excludes all smaller sizes. Its stabilization in size $n+2$ would have [large fillings](COFINAL-FILLINGS.md) on every specialization of an explicit sequence. Finding $o(\log M)$ support along a subsequence for each primitive input is equivalent to full vanishing. This upper estimate is open.

**Geometric restrictions.** In dimension at least two a first failure in transcendence degree can be carried to [a simply connected model with ample canonical bundle](DIAGONAL.md#7-synchronizing-the-fibres-in-characteristic-zero) in the same dimension. The proof compares several Albanese fibres, matching their contributions by convolution in characteristic zero. In positive characteristic a [single Frobenius correspondence](DIAGONAL.md#4-an-explicit-correspondence-when-the-weight-is-at-least-the-dimension) suffices to test each surface in every weight. Weight two through motivic degree one holds on [all powers of one genus-two curve](ABELIAN-TYPE.md) over $\overline{\mathbb F}_p$. The wider abelian-type assertion depends on the preprint input specified there.

**Elliptic restrictions.** The odd prism map factors through [simultaneous top cycles](FIRST-ORBIT.md#5-what-the-elliptic-prisms-must-carry), killing contributions from virtually isotropic-subspace-preserving groups. [Private points and shared faces](PRIVATE-POINTS.md) give further sufficient cases of the simple-list test. The general odd primitive image and mixed-sign cancellations remain open.

**New reductions, 26 December 2026.** The [one-point calculation](ONE-POINT.md) descends the entire Gram matrix and leaves a relation among degree-three classes with two different lattice completions. The primitive image of the associated conjugation prisms is open. In the cubical approach [cyclic pencils](CYCLIC-EXTENSION.md) can be removed modulo full boundaries under the comparison assumptions. The [derivative period](DERIVATIVE-LIFTS.md) vanishes on actual switch errors, allowing a terminating reduction to lists of distinct points. This leaves generation by the reduced rectangles and simultaneous filling.

In characteristic $p$, [partial Frobenius](FROBENIUS-PRODUCTS.md) gives all weights on products of two curves over $\overline{\mathbb F}_p$ and weight two for arbitrarily many factors with Jacobians split into elliptic curves up to isogeny. It does not cover arbitrary finite extensions. In each characteristic the [dilation criterion](PRIMITIVE-LAWS.md) gives an injective operator $\sigma-2$ with cokernel of dimension zero or countably infinite. The universal finite dimension bound is unproved.

**Cyclic cubic pencil, 26 December 2026.** [All torsion orders](HESSIAN.md) now give quartic generation on the pencil coming from an automorphism of order three. The bound depends on a common multiple of the orders.

**Finite interpolation and rank, 26 December 2026.** [Symmetric rectangles](FINITE-LIFT.md) realize the whole mixed tensor. A finite unrestricted filling now always exists after correction. The intermediate lists use one varying derivative and a common torsion point. [Five-torsion](TORSION-REDUCTION.md) gives another support case for quartic generation. The [rank question](TRANSLATE-BOUND.md) reduces to additive evaluations on simple abelian varieties at a single prime. [Geometric products](TRANSLATE-CHAINS.md) reduce the cubical rows needed at a first failure. The linear bound remains open.

**Complete triples, 26 December 2026.** [Direct finite descent](FIBRE-ENERGY.md) now applies before choosing a closed lift. The bound is on one grading with [integral extensions](RESIDUAL-GRADES.md). There are also new [rank](LOW-SWITCHES.md), [companion](FINITE-COMPANIONS.md) and [cap](CAP-RELATIONS.md) reductions. The low-energy and all-weight questions remain open.

**Finite support, 26 December 2026.** [Companion triangles](COMPANIONS.md) remove the marked error on any finite list of pair classes. The simultaneous construction over all pairs is locally finite. The [high-switch argument](HIGH-SWITCHES.md) gives a finite reduction for all four exceptional patterns above the stated threshold, with a [134-term solve](evidence/peak-switch/solve.json). Neither result gives finite global cancellation.

**Nonuniform markings, 26 December 2026.** [One-row triangles](MARKED-PAIRS.md) generate changes of lift. The [exact sequence](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) separates marked cancellation from quartic generation. A [height descent](BALANCED.md) removes regular terms at the highest level, with two bounded linear conditions left. Arbitrary support remains open.

**Marking test, 26 December 2026.** [The two centred sums](QUARTIC-SWITCH.md#7-why-uniform-markings-cannot-work) recover every odd switch output. Uniform pair weights at each triple cannot represent a nonzero input.

**Quartic generation, 26 December 2026.** [The support theorem](QUARTIC-FOUR.md) covers complete triples on translates of $E[3]$ or $E[4]$, with at most six quartic relations per curve. The draft [lower image calculation](LOW-IMAGE.md) identifies $K/R$ with the absolute group conditional on comparisons. For general support the [marked compatibility](QUINTIC.md) is open. The [pair argument](PAIR-LINK.md) removes finitely many prescribed classes from a lift satisfying the marked-pair equations.

**Across pencils, 26 December 2026.** The [odd switch complex](SWITCHES.md) is exact at the incidence space modulo translations. Every relative class [lifts in that quotient](LOWER-LIFT.md). [Detection](COINVARIANTS.md), [affine variation](FAMILY-QUOTIENT.md) and [volume](VOLUME.md) conditionally transfer the zero-deletion case to absolute cycles. Spanning the remaining four-fibre input by [quartic](QUARTIC-SWITCH.md) or other boundaries is open.

**Pencil fillings, 26 December 2026.** The [557-term filling](PENCILS.md) solves the corrected 324-term input and includes all auxiliary rows. The [cyclic proof](CYCLIC.md) and [variation proof](VARIATION.md) for defect at most two require review of their comparisons. [Descent](DESCENT.md) reduces defect four to three. A [common reflection](SINGLETON.md) treats lifts of three-plus-one sums under the stated hypotheses. General defect three and the all-weight bound remain open.

**Progress, 26 December 2026.** [Unrestricted (G3) through degree two](DEGREE-TWO.md) now has a written proof over every field. [Local closure](LOCAL.md) extends to all abelian groups except $C_3$. [Split cubics](CUBIC.md) and [selected mixed cubics](MIXED.md) descend. [Two-pair removal](TWO-PAIRS.md) leaves a [one-pair problem](ONE-PAIR.md) at prime level two. The [reflection law](TRANSLATION.md) closes the purely inseparable one-pair case. The [full target](VANISHING.md) has a second equivalent formulation via an [alternating dimension bound](HORNER.md). The bound is open.

**Replay and proof plan, 26 December 2026.** [The corrected replay](SUMS.md#5-from-the-certificate-to-the-full-cycle) checks the full odd cycle and preserves the certified gap. The [new plan](CLOSURE.md) separates the elliptic calculation from a rank inequality on disjoint translates for all weights.

**Elliptic update, 26 December 2026.** The [rank-two tree presentation](TREES.md) reduces the question to simple four-cycles. The [defect calculation](DEFECT.md) and [eight-sum theorem](SUMS.md) supply explicit fillings for a restricted family. The [odd symplectic calculation](PARITY.md) identifies an infinite-dimensional kernel. Both universal tests remain open.

**Rank-six update, 26 December 2026.** The [slope bound](HN.md) and [support reduction](SPLIT-LOCUS.md) reduce the size estimate to simple chambers. [Arithmetic bounds](FILLINGS.md) and the [product example](SQUARE.md) show why the sign and primitive hypothesis matter. The [frame complex](FRAMES.md) gives a second test on a [symplectic transgression](SYMPLECTIC.md). The uniform estimate for the target classes is open.

**Quadratic update, 26 December 2026.** [The fixed formula](CUBE.md) corrects individual faces up to their specified moment and [matched quartics](EXTENDED.md) reduce to cubics. The [source](CIRCLE.md) and [inverse transfer](TRANSGRESSION.md) still need the vanishing and generation arguments. The [elliptic calculation](ORBIT.md) narrows the possible first rank to five. [Independent copies](SWAP.md) reduce all fields to one quadratic extension in each characteristic, leaving all weights to be proved. The new arguments are for review.

**Further progress, 26 December 2026.** [Six terms](SIX.md) and [exact correction](CORRECTION.md) connect the one-pair step to configuration homology. It closes over all finite fields. The [relative comparison](RELATIVE.md) and [support argument](PURITY3.md) confine possible residues in characteristic zero through degree three, with a specific [cyclic cubic qualification](CUBICPRIME.md).

**Progress, 25 December 2026.** Rung S (KRS Remark 10.10) is proved for residue characteristic 0, computer-aided, with 98 Encabulator certificates: [specialization/README.md](specialization/README.md). Rung W2: the weight-2 encoder closes every list with gap 0, degree by degree. **At t-degree ≤ 2, (G2) now has a proof by four parametric families of five-term relations, over any field of characteristic ≠ 2, so gate G-W2 passes.** The proof is not refereed. It is checked exactly in characteristic 0 and exhaustively over F₃, F₅ and F₇: [W2.md](W2.md#degree-two-a-proof-by-five-term-relations). The Track C deduction is checked and holds. The same argument also applies to $K_2$, where rank-3 classes exist, so rank alone does not force vanishing. Two lemmas reduce the rank-3 case to an explicit non-product piece of Wendt's $\mathrm{GL}_3$ spectral sequence: [trackC.md](trackC.md). **Weight 3 at t-degree ≤ 2** ([W3.md](W3.md)):
- One family $E$ of 22-term relations closes the kernel exhaustively over F₃ and F₅.
- For any field, the problem reduces to a split part and a local problem at each irreducible quadratic $P$. The local problem depends only on the torus $k_P^\times/k^\times$ as an abstract group, and it closes in the cases reported there, subject to the $\mathbb Z/3$ counterexample in [W3 §7.4](W3.md#74-what-remains-for-l).
- So, if two remaining steps hold, t-degree 2 cannot see $K_4^{(2)}(k_P)$, and the open case must be decided by the degree reduction from t-degree ≥ 3.

Weight 2, degree 0 is not the whole conjecture. [§9](#9-beyond-weight-two-degree-zero) says what a success here would and would not give for the rest.

**Where the plan's work is.** Every row's numbers are reproduced by the commands at the end of its write-up.

| Track or rung | Write-up | Scripts | Stored evidence | Quick check |
|---|---|---|---|---|
| S: specialization at $t=0$ | [specialization/README.md](specialization/README.md) | `specialization/strata.py`, `analyze.py`, `rigour.py`, `certify.py`, `completeness.py` | `specialization/certificates/`, `strata.json`, `rigour.json` | `rigour.py` exits nonzero on a failed stratum |
| W2: weight 2 | [W2.md](W2.md) | [`weight2.py`](weight2.py) (lists), [`w2deg2.py`](w2deg2.py) (t-degree ≤ 2 over $\mathbb F_p$), [`w2deg2_identities.py`](w2deg2_identities.py) (the four families, symbolically), [`weight2_evidence.py`](weight2_evidence.py) (registry) | registry entries `w2-*` | `tests/test_plan.py` |
| W3: weight 3 at t-degree ≤ 2, and first t-degree 3 data | [W3.md](W3.md) | [`w3family.py`](w3family.py) (family $E$, symbolically), [`w3deg2.py`](w3deg2.py) (over $\mathbb F_p$), [`w3local.py`](w3local.py) (the local problem $Z(A)$), [`w3torus.py`](w3torus.py) (the torus model with the whole of $J$), [`w3ring.py`](w3ring.py) (the edge model and invariant form of $Z(A)$), [`w3z.py`](w3z.py) (the proof of (L) for ℤ), [`w3tables.py`](w3tables.py) (all tables), [`w3deg2_q.py`](w3deg2_q.py) (a first, inconclusive test over $\mathbb Q$) | registry entries `w3-deg2-F3`, `w3-deg2-F5`, `w3-deg3-F3-level2`; [`evidence/w3-tables.json`](evidence/w3-tables.json) | `tests/test_plan.py` |
| Split quadratics and the failure at one centre | [Proof](SPLIT.md) · [Obstruction](SPLIT-OBSTRUCTION.md) | [Equation (41)](w3_split.py) · [Four labels](w3_obstruction.py) | [Corrected §6.2](W3.md#62-evidence-for-s_t) | [Tests](../tests/test_plan.py) |
| W3 local closure for $\mathbb Z\times C_2$ | [L-Z-C2.md](L-Z-C2.md) | [`w3_z_c2.py`](w3_z_c2.py) | registry entries `local-z-c2-w*` | [tests](../tests/test_plan.py) |
| Local induction and finite bases | [Local theorem](DEGREE-TWO.md) · [Second unit proof](UNIT.md) | [Reducer](w3_unit.py) · [Finite groups](w3_finite.py) · [Alternation](w3_wedge.py) | local-c4, local-c6, w3-deg2-F2 | [tests](../tests/test_plan.py) |
| Higher degree | [Cubics](CUBIC.md) · [Mixed fibres](MIXED.md) | [Cubic](w3_cubic.py) · [Quartic](w3_quartic.py) | Recomputed | [tests](../tests/test_plan.py) |
| Cyclic cubic pencil | [Fourier argument](HESSIAN.md) | [Finite groups](elliptic_hessian.py) | Exact replay | [tests](../tests/test_plan.py) |
| Finite lifts | [Tensor](FINITE-LIFT.md) · [Five-torsion](TORSION-REDUCTION.md) | [Loop](elliptic_lift.py) · [Quartics](elliptic_torsion.py) | Exact replay | [tests](../tests/test_plan.py) |
| Single prime | [Rank](TRANSLATE-BOUND.md) · [Geometric products](TRANSLATE-CHAINS.md) | [Cycles](translate_chains.py) | Exact replay | [tests](../tests/test_plan.py) |
| Complete triples | [Proof](FIBRE-ENERGY.md) · [Residual grades](RESIDUAL-GRADES.md) | [Energy](elliptic_energy.py) · [Rank](elliptic_rank.py) · [Caps](elliptic_caps.py) | [Finite labels](FINITE-COMPANIONS.md) | [tests](../tests/test_plan.py) |
| High switches | [Proof](HIGH-SWITCHES.md) · [Large axis](PRISM-DESCENT.md) | [Orbit](elliptic_peak.py) · [Cones](elliptic_cones.py) · [Prisms](elliptic_prism.py) | [Certificate](evidence/peak-switch/solve.json) | [tests](../tests/test_plan.py) |
| Nonuniform markings | [Companions](MARKED-PAIRS.md) · [Height](BALANCED.md) | [Triangles](elliptic_marked.py) · [Ties](elliptic_balance.py) | [Certificate](evidence/marked-pairs/gap.json) | [tests](../tests/test_plan.py) |
| Four-fibre quotient | [Three- and four-torsion](QUARTIC-FOUR.md) | [Three](elliptic_three.py) · [Four](elliptic_quartic.py) | [Certificate](evidence/quartic-four/gap.json) · [Lifts](evidence/quartic-four/lifts.json) | [Tests](../tests/test_plan.py) |
| All weights | [Criterion](HORNER.md) | [Coordinate change](horner.py) | Recomputed identities | [tests](../tests/test_plan.py) |
| C: rank over $k[E\setminus O]$ | [trackC.md](trackC.md) | — | — | — |

The registry is [`evidence/registry.json`](evidence/registry.json). `tests/audit_evidence.py` rechecks its certificates with the engine's checkers. The scripts need SymPy and python-flint, at the versions pinned in `.github/workflows/research.yml`.

## 1. What I checked on 25 December 2026

| Source | What it gives this plan | How I read it |
|---|---|---|
| Kupers, Rudenko, Sierra, [*The Goncharov Lie coalgebra of a field*](https://arxiv.org/abs/2606.23863), v1, 22 June 2026, 129 pp. (KRS) | Three equivalent forms of the target (§2). Def. 7.20 (p. 80) gives the presentation of $B_3$. Prop. 10.5(v) (p. 102), Thm 10.9 (pp. 103–104), Remark 10.10 (p. 104), Cor. 10.11–10.14 (pp. 104–105) and Prop. 10.15 (p. 105). | §10 and Def. 7.20 read in the PDF. Unrefereed preprint. |
| KRS Remark 10.10 | The specialization-at-zero map is open. The authors "strongly believe" it exists, call the check "possibly computer-aided", and **intend to treat it in future work**. | Read in full. A duplication risk for Track S (§5). |
| KRS Example 10.8 | $K_4^{(2)}$ vanishing is closed under purely transcendental extension, by localization and Soulé's weight decomposition. | Read. **The repository's Theorem A is this standard argument.** Its novelty claim should be withdrawn (§6, step 0.3). |
| D. Rudenko, [*The Strong Suslin Reciprocity Law*](https://arxiv.org/abs/1511.00520) (Compositio 2021) | Thm 1.2 gives homotopy invariance and localization for $H^{n-1}$ of polylogarithmic complexes, $n\ge3$. The proof filters by degree (Lemmas 3.3–3.4) and uses co-residue maps in the derived category. | §§1–4 read. **Its input is Suslin's K-theoretic theorem** (§4.2, Cor. 4.2): "the proofs use the connection with higher algebraic K-theory". |
| V. Bolbachan, [arXiv 2404.06271](https://arxiv.org/abs/2404.06271) | Goncharov's conjecture in degree $m-1$, weight $m$, in characteristic 0, via cubical higher Chow cycles and reduction to algebraically closed fields. | Abstract and introduction, through a summary. Nothing in degree $m-2$, which is where our $H^1(\Gamma_3)$ sits. |
| K. Knudson, [*On the K-theory of elliptic curves*](https://arxiv.org/abs/math/9809173) (1999) | Thm 1.1: for $A=k[E\setminus O]$ over an infinite field $k$, the image of $H_\bullet(\mathrm{GL}_2(A))$ in $H_\bullet(\mathrm{GL}_2(k(E)))$ equals the image of $H_\bullet(\mathrm{GL}_2(k))$. | §§1–3 read. The consequence for us is in §3, Track C, checked in [trackC.md](trackC.md). |
| M. Wendt, [*Homology of GL₃ of function rings of elliptic curves*](https://arxiv.org/abs/1501.02613) (2015) | Builds the $\mathrm{GL}_3(k[C])$ equivariant spectral sequence on the building through Atiyah's classification of bundles. "At present, there is no explicit K-theoretic consequence." | Read in full for the Track C check. The finite-field follow-up [arXiv 1609.08278](https://arxiv.org/abs/1609.08278) has not been read. |
| Galatius, Kupers, Randal-Williams, [*E∞-cells and general linear groups of infinite fields*](https://arxiv.org/abs/2005.05620) | A vanishing line of slope 2 for $E_\infty$-homology. The Goncharov coalgebra sits on that line, and $K_4^{(2)}$ sits one step above it. | Abstract only. |
| F. Déglise, [*Generic motives and motivic cohomology of fields*](https://arxiv.org/abs/2408.06233) | Background. Infinite-rank phenomena, and a question parallel to Beilinson–Soulé. | Abstract only. |
| Literature search | No claimed proof of weight-2 Beilinson–Soulé. Goncharov–Levin's elliptic weight-2 complex predicts the same vanishing for $E$ but does not prove it. | Web search, December 2026. |

**Why the problem resists the usual tools.**

- No realization sees $K_4^{(2)}$: the regulator target is zero (Lemma R and X6 in the [report](../final-report.md#7b-stacked-engine-campaign-round-7-proofsp5-stack)).
- Finite coefficients do not see it either (X1): $H^0(F,\mathbb Z(2))$ is uniquely divisible.
- The proofs for number fields and for curves over finite fields compute the homology of arithmetic groups. For a curve over a number field no such structure is available. Track C below is an attempt to supply a substitute.

## 2. Three equivalent forms of the target

For every field $F$ of characteristic zero, with $M=\ker(\mathbb Q[\mathbb P^1(F)]\to\mathbb Q)$ and $A(F)=H^1(\Gamma_3(F))$:

| Form | Statement equivalent to weight-2, degree-0 Beilinson–Soulé | Source | What the repository has |
|---|---|---|---|
| **Configurations** | $D(F)=\ker(P_5\to P_4)/dP_6\cong H_2(\mathrm{PGL}_2(F);\Lambda^2M)=0$, with $P_j$ the coinvariant configurations of $j$ points on $\mathbb P^1(F)$ | KRS Prop. 10.5(v); [Campaign 6](../campaign6/Comparison.md) | Campaigns 4–21: classifications up to five exceptional classes and parts of six |
| **Homotopy invariance** | $A(F)\to A(F(t))$ is an isomorphism for every $F$. On rational bases this is (G3): $\ker J=V_0+\mathcal R$ | KRS Thm 10.9, Cor. 10.13; [plan §3](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test) | Campaign 22, Phase 2, the Lean proof of Step 2, and the evidence registry |
| **Products** | The product $K_4^{(2)}(F)\otimes F^\times\to K_5^{(3)}(F)$ is injective for every $F$; equivalently $K_5^{(3)}(F)\to A(F)$ is an isomorphism | KRS Thm 10.6, Cor. 10.14, Prop. 10.15 | Nothing |

KRS Thm 10.9 also shows why the formal route is all-or-nothing over a fixed base. Over $F=\mathbb Q(y)$,

$$
A(\mathbb Q(y)(x))/A(\mathbb Q(y))\;\cong\;\bigoplus_{p} K_4^{(2)}\big(\mathbb Q(y)[x]/p\big),
$$

and every function field of a curve over a number field occurs on the right. So (G3) for $n=1$ is Beilinson–Soulé for all such curves at once. One curve can be isolated only with purity and a moving lemma ([roadmap, Phase 2](README.md#phase-2--the-first-open-prime-milestone-m1)).

## 3. Three routes, and why each one needs a new idea

**Track A, formal (main line).** Prove (G3) by a Milnor-style induction on degree in $t$, as Rudenko did one degree higher.

- Rudenko's proof of $H^{n-1}$ homotopy invariance imports Suslin's theorem for the anatomy of $B_2(k(t))$.
- The weight-3, degree-1 analogue would need the anatomy of $B_3(k(t))$ over $B_3(k)$, and by KRS that is equivalent to the target.
- So a formal proof must find its own reason, from the 22-term relation, that the graded pieces vanish.

The cheapest test of whether such a reason exists is a statement already known to be true:

> **Formal weight 2 (W2).** For every field $k$, an element of $B_2(k(t))$ whose image under $\delta$ lies in $\Lambda^2k^\times_{\mathbb Q}$ comes from $B_2(k)$. Equivalently, $\ker J_2=V_0+\mathcal R_2$, with $J_2[f]=D_tf\wedge D_t(1-f)$ and $\mathcal R_2$ the five-term relations. The proof may use only the five-term relation and the degree filtration, and no K-theory.

W2 is true: it is exactness at $B_2(k(t))$ in Rudenko's Cor. 4.2, which rests on Suslin's theorem. So every finite search for it must eventually succeed. As far as I found, no elementary proof is in the literature. A proof would be the first new theorem of this plan, and it supplies the template that weight 3 needs. If no formal proof of W2 can be found, a formal proof of (G3) is very unlikely, and Track A's uniform part stops.

**Track C, arithmetic (new).** Let $k$ be a number field, $E/k$ an elliptic curve with $O\in E(k)$, $A=k[E\setminus O]$ and $F=k(E)$. The deduction below was checked on 25 December 2026 and holds: see [trackC.md](trackC.md).

1. **$K_4^{(2)}(A)_{\mathbb Q}\cong K_4^{(2)}(F)_{\mathbb Q}$.** This follows from localization on the Dedekind domain $A$, because the weight-1 groups $K_4^{(1)}$ and $K_3^{(1)}$ of fields vanish. It holds over any base field.
2. **$K_4(A)_{\mathbb Q}\to K_4(F)_{\mathbb Q}$ is injective,** because $K_4$ of a number field is torsion (Knudson §3).
3. **$r_2K_4(A)_{\mathbb Q}=0$.** Knudson's Thm 1.1 sends $r_2K_4(A)_{\mathbb Q}$ into the image of $r_2K_4(k)_{\mathbb Q}\subseteq K_4(k)_{\mathbb Q}=0$. This is Knudson's Prop. 3.2 argument, run with $n=4$.

So **a nonzero class in $K_4^{(2)}(k(E))_{\mathbb Q}$ would have rank at least 3 over $A$.** That is, it comes from $H_4(\mathrm{GL}_m(A),\mathbb Q)$ with $3\le m\le$ the stability bound. Over $F$ the same class has rank 2 in Rognes' sense, since it sits in column 2 of the rank spectral sequence (KRS §10.4). Comparing Rognes' spectrum-level filtration with Knudson's homology-level $r_m$ is part of step 5.1.

**Caveat found in the check.** The same argument with $n=2$ is Knudson's own Prop. 3.2: $r_2K_2(A)_{\mathbb Q}=0$. Yet $K_2(E)_{\mathbb Q}\subseteq K_2(A)_{\mathbb Q}$ is nonzero for some curves. So weight-2 classes of rank 3 exist in degree 2, and "rank at least 3" cannot force vanishing on its own. What separates degree 4 from degree 2 is:
- Borel's vanishing $K_{2i}(k)_{\mathbb Q}=0$, applied to the cell stabilizers (Lemma 1 of [trackC.md](trackC.md));
- the product structure with the centre (Lemma 2 there).

Any method for Track C must reproduce the rank-3 classes of $K_2(A)$.

The groups $\mathrm{GL}_m(A)$ act on Bruhat–Tits buildings at $O$. Vertex stabilizers are automorphism groups of vector bundles on $E$, which Atiyah classifies. Their Levi factors are $\mathrm{GL}$ of number fields, where Borel's theorem supplies the arithmetic input that Track A lacks. The difficulties are real:

- the buildings are not locally finite;
- the quotients have pieces indexed by points of moduli spaces of bundles, which are infinite over a number field. In rank 2 these are the points of $(E/\pm1)(k)\cong\mathbb P^1(k)$ (Wendt §1);
- the unstable rational homology of $\mathrm{GL}_m$ of a number field is only partly known;
- weights are not visible in group homology.

Still, this is the only route found in this review that brings Borel's theorem to bear on the target.

**Track B, configurations.** It is kept as an independent check and source of test cases, with the 105 incidence patterns of [Campaign 21](../campaign21/SixFields.md). It is not a main line: a case-by-case classification cannot reach unbounded support.

**Track S, specialization (side line).** KRS Remark 10.10, also called OB-10. It is finite, likely true and useful whatever happens elsewhere. If the map exists, it splits $A(F)\to A(F(t))$, so the new part of $A(F(t))$ becomes an explicit kernel instead of a quotient.

## 4. What Encabulator 2 can and cannot do here

Measured in this session:

- `encabulator-linear` built from source in 15 s.
- On the registered degree-5 elliptic matrices it reproduced gap 1 (1 inherited, 0 new) in 0.12 s. Its checker replayed the certificate in 0.04 s, and the certificate digest equals the one in [the registry](evidence/registry.json).
- `tests/audit_evidence.py` rechecked all 24 stored certificates with the engine's standard-library checkers.

| Capability | Tool | Limits | Use in this plan |
|---|---|---|---|
| Exact rank, kernel, solution, gap with inherited and new parts, Smith form, LLL | `encabulator-linear`, `linear_*` | Dense elimination modulo primes, with CRT and rational reconstruction. 963 columns took about 3.5 min; a union of about 4,000 symbols did not finish. MCP calls take at most 40,000 entries | Every finite claim in Tracks A and S, with a certificate replayed by `verification/check_linear.py` |
| Modular rank over $\mathbb F_p$, $p<2^{63}$ | `linear_rank` with a modulus | For $n-\operatorname{rank}J-\operatorname{rank}S$ with exact $JS=0$, a modular gap of zero is conclusive. Differences of ranks with exterior rows need separate checks | Gap-0 certificates on lists too large for exact elimination |
| Minimum supports with exhaustion certificates; exact linear programs up to 1,024 columns | `linear_support`, `linear_program` | Exhaustion grows combinatorially | Smallest relation combinations, which suggest moves |
| Factorization, gcd, resultants, and $Ax=b$ over $\mathbb Q(\text{params})$ with exceptional strata | `polynomial_*`, `parametric_solve` | 12 variables; a 24×24 parametric system. Irreducibility is sometimes `unchecked` | **The one place the engine certifies something uniform:** an identity over $\mathbb Q(a,b,c)$ together with its strata. Moves, Track S strata, and the Campaign 23 quadratic family |
| Gröbner bases and ideal membership | `domain_call` (`ideal`) | Small systems | Parameter identities and stratum conditions |
| Portable proofs; Lean kernel lane | proof-v1 policy 2 (linear rules, at most 1,024 variables); Lean kernel `--trust=0` | The kernel lane is pinned to Lean 4.33.0-rc2. The repository's Mathlib project uses 4.35.0 | Formal certificates for finite linear facts. The uniform Lean statements in §6 use Mathlib directly |
| Patterns in families | `discover_quotient`, `discover_recurrence` | Only for a fixed linear model | Proposals only, for example graded dimensions across a family |
| Homology of small finite complexes; integral homology | `domain_call` homology, `lattice_homology` | 24 generators; 12×12 | Track C checks on truncated equivariant spectral sequences |
| Research-side builders | [`build.py`](build.py), [`curves.py`](curves.py), [`backward.py`](backward.py), [`mine.py`](mine.py), [evidence registry](evidence/registry.json) | The weight-2 encoder is [`weight2.py`](weight2.py) (rung W2) | Symbol lists, relation search, curve data, move mining |

**The rule.** The engine checks finite statements and parametric identities. It never proves a statement about all symbols, all primes or all fields. A long run of gap-0 results is not evidence of a proof. Mathematics turns certified moves into a uniform argument; the engine checks every piece of that argument that can be finitely stated.

## 5. The ladder

Work climbs from statements known to be true to open ones. Each rung is a test of the method on the next.

| Rung | Statement | Truth | Track | What success yields |
|---|---|---|---|---|
| S | KRS Remark 10.10: specialization at zero kills (39)–(41) | Proved in residue characteristic zero | S | A theorem KRS ask for; splits $A(F)\to A(F(t))$ |
| W2 | Formal weight-2 homotopy invariance (§3) | **Known**; formal proof new as far as found | A | The template, and likely a new elementary proof of Suslin's homotopy invariance |
| W3-split | (G3) at split primes, starting with the quadratic family of [Campaign 23](../campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule) | Known, given purity | A | A library of named, symbolic, degree-decreasing moves |
| W3-g0 | (G3) at a nonsplit genus-0 prime: $x^2-y$, and a pointless conic | Known, given purity | A | The first nonsplit uniform rule |
| C-rank | $K_4^{(2)}(A)_{\mathbb Q}\cap r_3K_4(A)_{\mathbb Q}=0$ for one $E/\mathbb Q$ | Open | C | OB-1 for that curve if ranks above 3 are also handled; a new theorem in any case |
| W3-g1 | M1: (G3) at one genus-one prime $p_E$ | Open; equivalent to OB-1 given purity and a moving lemma | A | **OB-1 for $E$**, the first new case of the conjecture |
| G3 | (G3) for every $R_n$ and every prime | Open; equivalent to the target | A | Weight-2, degree-0 Beilinson–Soulé in characteristic 0 |

## 6. Work packages

Sizes: S is one session, M a few sessions, L several weeks of sessions, XL open-ended.

### Phase 0 · Foundations (S, now)

0.1. Record KRS Prop. 10.5(v), Thm 10.6, Ex. 10.8, Thm 10.9, Rem. 10.10 and Cor. 10.11–10.14 in `claims.json`, with page numbers, as dependencies of the (G3) reduction. Add purity, and the converse moving lemma of M1, as open dependencies.

0.2. Pin the engine. Add a setup step that builds `encabulator-linear` at a fixed engine commit, so `roadmap/encabulator.py` finds it through `ENCABULATOR_LINEAR`. CI already checks out a fixed engine commit for the evidence audit. Use one commit for both.

0.3. Correct the record. Theorem A is the localization argument in KRS Ex. 10.8. Mark its novelty claim as withdrawn in the report and in `claims.json`, and keep the proof as a reproduced result.

0.4. **Your decision.** Contact KRS before starting Track S, since they plan to address Remark 10.10 themselves. Consider asking Knudson or Wendt about Track C. See [§8](#8-what-i-need-from-you).

### Phase 1 · Track S: the specialization map (M–L, starts now)

**Status (25 December 2026): done for residue characteristic 0.** All 217 boundary strata specialize to 0, one or two three-term relations, or the 22-term relation itself. See [specialization/README.md](specialization/README.md).

**Statement.** For $F$ of characteristic 0, define $s_0[f]=[f(0)]$ if $f(0)\ne0,\infty$, and $0$ otherwise. Show that $s_0$ sends (39), (40) and (41) over $F(t)$ to $\mathcal R(F)$.

1. **Strata.** Write $a=\alpha t^{i}(1+\dots)$, $b=\beta t^{j}(1+\dots)$ and $c=\gamma t^{k}(1+\dots)$. Each of the 22 arguments of $R_3(a,b,c)$ then has a valuation and a leading coefficient given by $(i,j,k)$ and polynomial conditions on $(\alpha,\beta,\gamma)$, such as $\gamma\alpha-\alpha+1=0$. Enumerate all strata: valuations in $\{<0,0,>0\}$, plus each cancellation among the six cyclic expressions $ca-a+1$, $ab-b+1$ and $bc-c+1$ and their products. Treat (40) at $f(0)=1$ separately, because of the $[1]$ term.
2. **Each stratum gives one parametric identity.** The specialized sum is a combination of symbols in $\alpha,\beta,\gamma$ over the stratum's variety. Find a combination of (39)–(41) instances over $F$ that equals it: a backward search as in [`backward.py`](backward.py), then `linear_solve` on specializations, then `parametric_solve` to make it symbolic. The sub-strata where a pivot vanishes need their own identity.
3. **Certificates.** `ideal` membership for each stratum condition, `polynomial_*` for every identity, and one evidence-registry entry per stratum.
4. **Write-up.** A case table with an identity per stratum. A Lean statement covers the combinatorial core: every stratum is listed and every listed identity expands to zero.

*Exit.* Either a complete proof, or a stratum where no relation combination exists among all instances up to a stated height. Such a stratum is a concrete question for KRS.

### Phase 2 · Track A, rung W2: formal weight-2 homotopy invariance (L, the methodology gate)

**Status (25 December 2026): degree 2 done; gate G-W2 passed.** The encoder is [`weight2.py`](weight2.py). Gaps are 0 on every list and close degree by degree. Theorem W2₂ proves (G2) for every symbol of t-degree ≤ 2 with four parametric families:
- pencil tetrahedra;
- a split reduction;
- a mixed relation that gives Rudenko's cocycle relation;
- the degree-1 cone.

It is checked exactly in characteristic 0 and exhaustively over F₃, F₅ and F₇, with engine certificates for F₃ and F₅ in the registry. See [W2.md](W2.md#degree-two-a-proof-by-five-term-relations). Next: t-degree 3, and weight 3 on the same pencils over F_p.

1. **Encoder.** Extend [`build.py`](build.py) with weight 2: $J_2[f]=D_tf\wedge D_t(1-f)$ on nonconstant symbols, with five-term columns. Reuse the Campaign 22 alphabets, the control and elliptic arms, and [`curves.py`](curves.py). Certify gap 0 on every list: W2 is true, so a gap that survives enlargement is an encoder bug.
2. **Graded problem.** For a top prime $P$ of degree $d$, compute $\ker(\mathrm{gr}_dJ_2)$ against the image of five-term relations at degree $\le d$, allowing new arguments that cancel temporarily. Use Rudenko's description, $\mathrm{gr}_dB_2(k(t))$ as an extension of $\Lambda^2D_d$ by $\bigoplus_P B_P$ with $B_P=\ker(D_{<d}\to k_P^\times)$ (his Lemma 4.3), as a target, but prove it with five-term relations only.
3. **Moves.** For each generator of the graded kernel:
   - find a minimum-support relation combination that lowers the degree (`linear_support`);
   - mine recurring shapes ([`mine.py`](mine.py));
   - make each shape a parametric identity over $\mathbb Q(\text{params})$ with its strata (`parametric_solve`).
   Each move records its input pattern, output pattern and the change in the measure.
4. **Proof.** Write a well-founded rewriting argument: the moves lower the measure and cover the graded kernel. Formalize its linear core in Lean with Mathlib.

*Gate G-W2.* If after Phase 2 the graded kernel at degree 2 can be covered only by moves whose number grows with the alphabet, with no parametric family, stop Track A's uniform work. Keep Track S. Move effort to Track C.

*Result (25 December 2026): passed.* Four parametric families cover all of t-degree ≤ 2 ([W2.md](W2.md#gate-g-w2-passed)).

### Phase 3 · Track A, rungs W3-split and W3-g0 (L, only after G-W2 passes)

**Status on 26 December 2026.** [Unrestricted degree two](DEGREE-TWO.md) is proved. The corresponding restriction to family $E$ alone remains open in characteristic different from two.

- **Local theorem.** First use [free-rank induction](LOCAL.md) with trivial torsion. Then use [finite Fourier analysis](FINITE.md), the five-column identity for a $C_3$ slice, and induction again. The only group exception is $C_3$ itself. The formal field problem over $\mathbb F_2$ closes directly.
- **Corrections.** [Conjecture 7.4](W3.md#74-what-remains-for-l) fails in free rank two. The [fixed-centre split method](SPLIT-OBSTRUCTION.md) also fails. The valid proofs avoid both assumptions.
- **Bounded correction.** Use the [cube identity](CUBE.md) in place of enumeration. For [moment cycles](CIRCLE.md) try the additional [quartic identities](EXTENDED.md). These give relations under a matching hypothesis only.
- **Arithmetic test.** Under the cited comparisons, [quadratic support](PURITY3.md) settles the sole nonsplit prime $t^2-y$ over $\mathbb Q(y)$ for degree at most three. For $t^2-(y^3+17)$ compute the [endomorphism](CORRECTION.md#5-the-endomorphism-at-a-quadratic-point). Separate vanishing on the cubic image from generation of the full residue group. For [cyclic cubics](CUBICPRIME.md) the ambiguity outside the input remains.
- **Cubic tests over F₃.** At level two the kernel closes within degree three. With irreducible cubics the auxiliary degree-four test gives a modular gap of zero, pending exact verification.

1. **Cubic descent.** Use the [triangle of moves](CUBIC.md) and [mixed cases](MIXED.md). After [removing two pairs](TWO-PAIRS.md), prove the [configuration map](SIX.md) zero uniformly or find more relations. The [criterion](CORRECTION.md) is now exact. The case of exponent two follows from [reflection](TRANSLATION.md). Treat irreducible cubic fibres separately. In [degree four](CUBIC.md#6-a-quartic-relation-and-its-remaining-terms) keep all three leading terms.
2. **Genus-zero nonsplit prime.** Over $\mathbb Q(y)(x)$ with $p=x^2-y$:
   - compute $\ker(\mathrm{gr}_dJ)$ against the relations, degree by degree;
   - contract with $\mathrm{ord}_p$ to get the weight-2 equation $\sum n_f\,\mathrm{ord}_p(f)\,f\wedge(1-f)=0$;
   - resolve it with the W2 machinery;
   - lift the resolution back to weight 3.
   This is the "graded problem at $p$" of [roadmap Phase 2](README.md#phase-2--the-first-open-prime-milestone-m1), item 3, done first where the answer is known.
3. **Scale.** Lists will pass 10,000 symbols. Use modular gap certificates, and file the sparse-elimination request in [§7](#7-engine-requests).

*Exit.* A uniform rule at genus-zero primes with a coverage proof. Otherwise, the first degree where coverage fails, with its search domain.

### Phase 4 · Track A, rung W3-g1: one genus-one prime (XL)

**26 December 2026.** The [exact elliptic test](CUBE.md#3-exact-elliptic-exercise) exercises known boundaries. The [transfer calculation](TRANSGRESSION.md) gives a lift with unrestricted symbol degrees. Prove a one-pair cubic expansion for these lifts and a reduction for every moment-zero combination. Neither requirement follows from the test.

Use $E:x^2=y^3+17$ (rank 2) as the test bed, and add a rank-0 curve and a CM curve as held-out cases.

- Apply the Phase 3 rule.
- Where it fails, test the data's hypothesis: every closed direction at $p_E$ can be completed by 22-term instances whose auxiliary primes have genus 0. This is what happened in all 18 and 46 Phase 2 completions.
- The obstruction seen so far, a $1+abc$ factor of genus 1 to 3, becomes a target: find parameter families where $1+abc$ splits or has genus 0 by construction. Use [`prescribed.py`](prescribed.py), extended with conic letters.

*Exit.* Either a uniform rule at $p_E$, which gives M1 and with purity and the moving lemma gives OB-1 for $E$, or a smallest obstruction. The obstruction is meaningful only with an invariant that vanishes on all relations and base symbols ([plan §25](../campaign22/PLAN.md#25--challenge-the-induction-and-keep-a-second-route-alive)).

### Phase 5 · Track C: rank analysis over $k[E\setminus O]$ (L–XL, starts in parallel at low intensity)

**26 December 2026.** The [earlier stabilizer and product arguments](trackC.md) give the calibration. The [new draft](ORBIT.md) treats the entire filtration below orbit degree four. It uses homotopy $K$-theory of the cellular diagram, a cut calculation and a product argument. Schlichting's special linear stability and the determinant extension give rank five as an upper bound.

1. Audit the diagram and filtration, especially the maps on faces and the products lifting the $(3,1)$ term. The [cut check](orbit_cuts.py) tests the two incidence matrices with finite determinant groups.
2. Prove equality of the two rank-five orbit images in [equation (3)](ORBIT.md#5-the-precise-rank-for-the-elliptic-case). The anti-invariant part suffices for the displayed elliptic test.
3. Equivalently, for each stabilized weight-two orbit cycle prove a [bound on filling support](FINITE-ORBIT.md) on infinitely many reductions. A bound for the particular input suffices. Existence of separate fillings at all good places is already accounted for.
4. **Quantitative test.** By [the new bounds](FILLINGS.md) it suffices to use $o(\log\log p)$ [simple chambers](SPLIT-LOCUS.md) along a sequence. The current upper estimate is polynomial in the residue field size. The [apartment test](rank_six.py) checks a constructed family.
5. **Independent obstruction.** Use [the odd part of the symplectic transgression](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters). The [Pontryagin square](SQUARE.md) rules out unrestricted vanishing and the stronger claim of degree-three acyclicity at matrix size eight.

*Exit.* Vanishing of the specified stable primitive image. No statement about all top cycles of the rank-five orbit space is required.

**Phase 5 additions, 26 December 2026.** Work in the [simple cubical complex](TREES.md) or on [graph periods](PERIODS.md). In the former, use [the new five-chains](PENCILS.md) and test [the remaining complete-fibre relations](SWITCHES.md#4-the-remaining-group) in defect three. Use [the recovery formula](QUARTIC-SWITCH.md#7-why-uniform-markings-cannot-work) to retain the necessary correlations. Beyond [the support theorem](QUARTIC-FOUR.md), start with [the marked lift](QUINTIC.md#5-a-criterion-for-generation-by-the-quartic-boundaries). Prove simultaneous cancellation or supply other boundaries. [Moving the lift](PAIR-LINK.md#7-eliminating-a-finite-list-of-pair-classes) off any fixed list can introduce new pairs. Retain the full lower correction. The current [upper estimate](TREE-BOUNDS.md) is polynomial in the residue field size. In the latter, use the [faithful order-six projection](PARITY.md#6-the-order-six-symmetry-on-the-example) on the example and determine the image of its remaining periods. Neither test assumes the quadratic correction map is onto.

**Phase 5, simultaneous cancellation, 26 December 2026.** Resolve the [companion differences](MARKED-PAIRS.md#6-the-resulting-test) for actual errors. Then normalize [volume](PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift) and seek further descent on [the exceptional terms](BALANCED.md#6-the-surviving-cases), allowing more changes of lift. The [six directions](FRESH-LABELS.md) control every other face under the stated separation bound. The [defect-five graph](FIFTH-DEFECT.md) gives another source of relations. These results leave Phase 5 open.

**Phase 5, quartics on cubic pencils, 29 December 2026.** Review [the graded calculation](CYCLIC-QUARTICS.md#3-low-degrees-in-arbitrary-rank) and [finite lifting](CYCLIC-QUARTICS.md#5-returning-to-finite-chains), including specialization from the module presentations. For the general elliptic case [the moving theorem](PENCIL-MOVING.md) allows a common nonempty open of centres. Seek a finite simultaneous filling there. Repeated avoidance of larger finite lists would still leave this phase open.

**Phase 5, cubic circuits, 28 December 2026.** Review the [complete-triple map](CUBIC-CIRCUITS.md#5-the-map-on-complete-triples) and the [finite-support argument](CYCLIC-FRAMES.md#4-finitely-many-taylor-coefficients-suffice). The remaining simultaneous problem includes mixtures of different pencils. The cyclic theorem does not apply just because the curve admits a cyclic quotient. Any new transport must account for [loss of concurrency](CYCLIC-FRAMES.md#7-multiplication-on-cyclic-and-other-pencils).

**Phase 5, BS107–114, 28 December 2026.** The [cubic kernel map](CUBIC-ROWS.md#4-a-single-kernel-still-to-test) is onto under the comparison arguments. Prove it is zero, keeping all three points of each fibre. Extend the parameter variation that removes the last direction of [the 20-point test](CUBIC-ROWS.md#5-a-rational-family-and-a-complete-finite-calculation). In [the bar search](SHORT-SUPPORT.md#4-checking-the-actual-boundary), extend the elimination to the weight-selected target and control support for arbitrary $m$. No phase closure is claimed.

**Phase 5, BS99–106, 28 December 2026.** Use [the trace field reduction](TWISTED-LISTS.md#6-a-finite-trace-test-for-the-remaining-elliptic-inputs) on group inputs. Try [independent rational fields](TWO-FIELDS.md) on the two sides of each cut. Prove generation for cycles with dense joint transports. [Proper joint closures](SPLIT-FILLINGS.md#5-removing-the-null-line-case) suffice on twisted lifts. In parallel control rank jumps in [linear changes](LINEAR-LAYERS.md#4-an-irreducible-family-and-two-failures-of-linear-inference). A complete linear kernel can consist of singular matrices. No phase closure is claimed.

**Phase 5, BS68–BS75, 28 December 2026.** [Compute total residues](FRAME-RESIDUES.md#2-projection-of-the-link-including-stabilizers) with both primitive witnesses. Use [four-fibre rows](FIBRE-RESIDUES.md#2-at-the-minimal-order) and the [smaller incoming generators](FIBRE-RESIDUES.md#3-twenty-outputs-suffice-for-an-incoming-generator-family) in the elliptic test. In the [triangular equation](FIBRE-RESIDUES.md#triangular-transfers-including-special-inputs) solve $T=Da+\Pi b$ and $Fb=0$ jointly. After each [signed elimination](RESIDUE-RETURNS.md#1-what-a-signed-return-certifies), retain the projected source in the surviving components. Prove a finite enlargement covering these directions for each finite source, or prove that every global separating functional vanishes on them. Two-high evaluations alone are insufficient. The universal statement remains open.

**Phase 5, terminal flags, 28 December 2026.** Reduce [the full recursion](FLAG-OVERLAPS.md#3-making-all-omitted-projections-units) to [full support](FLAG-OVERLAPS.md#4-which-terminal-sums-vanish). Seek cycles meeting the local covector conditions, allowing different decompositions of a source kernel basis. Retain the source homologies, exterior labels and both witness equations. [Check the coefficient and recover the original rows](FLAG-OVERLAPS.md#7-the-primitive-coefficient-and-the-remaining-assertion) before accepting a filling.

**Phase 5, exterior-square comparison, 28 December 2026.** Use [the signed side sum](EXTERIOR-EXCHANGE.md#6-prescribing-one-output-and-keeping-every-side-face) to construct [identity (7)](EXTERIOR-EXCHANGE.md#7-the-comparison-still-needed) or recover another independent combination. At most [eleven prefix choices](EXTERIOR-EXCHANGE.md#at-most-eleven-direct-terms-in-one-flag-assignment) can use original wedge lines throughout. Keep every prefix and every incidence on shared faces.

**Phase 5, common determinant, 28 December 2026.** Use the [exterior inclusion](COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant) with both auxiliary boundaries. The [six-facet verification](COMMON-SOURCE.md#4-an-elliptic-boundary-with-six-original-determinants) checks the recovery on a boundary. Universal coverage is open.

**Phase 5, source factorization, 28 December 2026.** Use [equation (7)](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) for all three boundary blocks. Prove that the residual on their kernel lies in the sum of the determinant contributions. A sufficient construction would assign matching signed cofactor sums around each face. An alternative is to prove (9) for every reciprocity functional. Keep the two auxiliary boundary witnesses explicit. Removing one can leave an empty test.

**Phase 5, representative transfers, 28 December 2026.** Extend [translated gluing](TRANSLATED-GLUING.md#1-statement-and-terminating-construction) past the separation hypotheses. In [the two equations](FLAG-TRANSFERS.md#4-the-two-equations-and-their-separate-solutions), start with zero last deletion and solve the first in the kernel of the last. The [moving lemma](FLAG-TRANSFERS.md#8-moving-the-error-past-every-finite-set-of-pencils) rules out detecting a global failure with finitely many pencils on either side. The [finite obstruction](FLAG-TRANSFERS.md#6-a-finite-failure-of-separate-solves) rules out checking the two ranks independently on a fixed pool.

**Phase 5, terminal flags, 28 December 2026.** Use [equation (3)](TERMINAL-FLAGS.md#3-five-insertions-compute-the-incoming-map) with the full union of target and candidate flags. The flag test removes the unknown deficient correction on good inputs. A general proof still needs to produce a finite family of incoming columns that passes this test on each prescribed sum.

**Phase 5, the remaining image, 28 December 2026.** [The comparison](TERMINAL-GRIDS.md) removes the corrected ties and both smaller strict families from the five-column quotient. For the prescribed $T$ prove $T=\sum c_i D_6(f_i,V_i)$ modulo deficient arrays and deletion cycles on all reached determinants together. Equation (7) there gives the corresponding twenty-grid sums. The sufficient step still needs the actual simultaneous coefficients.

**Phase 5, elliptic generation, 28 December 2026.** Use [the block decomposition](GRID-BLOCKS.md) on the height-six source. Return every generator through the triangular inverse before forming its height-five image. Compare the projected images with [equation (1)](FIVE-SYMBOLS.md) across all labels. A sufficient alternative is to produce an actual simultaneous evaluation preimage after deleting from the signed five-column sum in [equation (3)](FIVE-SYMBOLS.md#3-what-the-thirty-terms-measure). The deletion-cycle hypothesis of the torus comparison cannot be dropped.

**Phase 5, strict elliptic descent, 27 December 2026.** Use [the orthogonal data](STRICT-GRIDS.md#1-the-extension-spaces) and [the iteration theorem](ITERATED-GRIDS.md) on the unprojected prescribed input. Order six is the last strict step in degree four. For [the residual test](FIVE-SIX-GRIDS.md#2-preparation-and-equivalence) compute the kernel on order-six rows and its image at order five. Prove generation for the prepared cycles, allowing tied leading determinants.

**Phase 5, prescribed determinants, 27 December 2026.** [The sharper simultaneous projection](DUAL-CONES.md#1-the-new-test) removes height through four and cones on either side. Apply [rectangular generation](DETERMINANT-LINKS.md) to the unprojected cycle and track every exterior row after projection. A pivot of order five cannot have nine strictly lower replacements. Find a terminating procedure allowing ties or temporary increases, or prove cancellation across the resulting exterior rows.

**Phase 5, paired stars, 27 December 2026.** [Use the exterior description](PAIRED-STARS.md#2-three-pairs-and-cancellation-across-pencils) to decompose the remaining elliptic cycle. Use the [joint projection](PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation) on every column. Solve for the full-field rows without a constant vector, including the exterior rows.

**Phase 5, stable duality, 27 December 2026.** [All-weight detection](STAR-DUALITY.md#5-removing-the-vector-homology-test-in-all-weights) now requires just the repair. For the [odd elliptic equation](STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling) keep the part changing sign under both curve inversion and complementary minors. Seek generation by mixed columns symmetric under complementary triples. A nonzero middle kernel alone does not disprove generation on prescribed targets.

**Phase 5, star kernel, 27 December 2026.** [The third marking](STAR-KERNEL.md#2-a-third-marking-and-two-different-obstructions) puts the repair target in both images. In elliptic degree four use the odd projection, then solve (9) with the restricted relative boundary. The vector filling search terminates after this repair. In all degrees seek [overlapping lists with bounding trace](STAR-KERNEL.md#8-overlapping-lists-and-the-obstruction-before-forgetting-labels). Keeping all group labels recovers the original group class. [Bounded output rows alone](STAR-KERNEL.md#6-why-projection-to-bounded-rows-cannot-certify-repair) give no obstruction when the incoming moves are unrestricted.

**Phase 5, two markings, 27 December 2026.** [The rank-two equation](RANK-TWO.md#3-equivalence-for-the-prescribed-inputs) is necessary on stabilized boundaries and sufficient modulo constants under lower-weight vanishing. Both directions use the same target. A general simplex boundary requires exactly $m+1$ moves on its marked target. The remaining task is to change an arbitrary two-mark output by an element of the kernel of the star map into a vector boundary.

**Phase 5, shared faces, 27 December 2026.** [The closed chain test](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations) requires one function chain with prescribed evaluation and zero boundary. A diagonal action handles arbitrary deletion cycles including mixed wedges. [Pairwise flags and simplex coning](SHARED-FACES.md#3-solving-both-equations) solve this test across arbitrary finite general lists of elliptic functions when the collected faces have the specified restrictions. A simultaneous realization of general inputs is missing.

**Phase 5, common elliptic determinant, 27 December 2026.** [Two sets of outgoing tests](COLUMN-POOL.md#3-from-outgoing-equations-to-a-simplex-boundary) force a simplex cycle. Coning it gives an explicit filling. This result allows arbitrary finite pool size but requires a common choice of representatives and separation of the indicated determinant labels.

**Phase 5, elliptic terminal complex, 27 December 2026.** [Link cancellation](TERMINAL-DIFFERENTIAL.md#4-every-prepared-group-input-is-a-cycle) proves the cycle condition without a bounding chain. [The overlap replay](TERMINAL-DIFFERENTIAL.md#two-supports-sharing-five-generators) uses both incoming vectors. The unresolved step is exactness on the prescribed primitive classes.

**Phase 5, small pole window, 27 December 2026.** [Maximal minors](POLE-WINDOW.md#3-all-but-one-maximal-minor-vary-freely) and [one larger pole](POLE-WINDOW.md#2-one-high-function-with-a-large-gap) handle ordinary links of a genuine stabilized boundary. This gives necessity of the small equation if the stable class is zero. It does not construct that boundary.

**Phase 5, comparing pole reductions, 27 December 2026.** [Two choices of lifts](COMPARING-LIFTS.md#1-a-common-comparison-for-two-lifts) give the same reduced class on a dense open. General evaluations whose orders differ by at most one and general deletions respect this comparison. The restriction on relations still matters.

**Phase 5, single-degree targets, 27 December 2026.** [The projection lemma](SIMULTANEOUS-DESCENT.md#2-forgetting-one-column-of-a-group-simplex) handles the constraints on group simplices. One deletion then permits recursive descent of all its faces. Only the target is concentrated in degree $mg$. All exterior rows still count in a filling.

**Phase 5, projective determinant descent, 27 December 2026.** [The split locus](PROJECTIVE-SYMBOLS.md#2-why-passage-to-lines-still-detects-the-primitive) controls the change to projective generators. Keep all full-rank output rows. At genus one and rank five the residual determinants have at least five affine zeros. The restricted examples include removal tests for every move.

**Phase 5, determinant symbols, 27 December 2026.** Use [equation (3)](DETERMINANT-SYMBOLS.md#5-eliminating-the-deletion-columns) on the all-weight inputs. Match the deletion and mixed exterior equations together, retaining every new determinant from the evaluation columns. The pole bound does not bound the number of functions.

**Phase 5, trace-fibre fillings, 27 December 2026.** [The displacement bound](TRACE-FIBRES.md#2-a-displacement-bound-before-squaring) forces equality on every triangle in the nerve. One edge then determines the triangle. [Explicit pairs](TRACE-FIBRES.md#4-realizing-every-cube-by-a-pair) realize the whole filling with commutator order twice the single trace order. Apply this reduction before testing unrestricted supports.

**Phase 5, bounded rank-two relations, 27 December 2026.** [Lift the graph four-chain](BOUNDED-RELATIONS.md#3-both-implications) if a primitive vanishes. It suffices to search at fixed pole orders on both sides. The number of terms is still unbounded.

**Phase 5, independent line twists, 27 December 2026.** [Generic detection survives the twist quotient](PICARD-FLAGS.md#1-why-the-generic-map-still-detects-classes). In every weight try varying the auxiliary line while retaining the other incidences of each upper chamber. The new freedom alone gives no filling bound.

**Phase 5, uniform elliptic generation, 27 December 2026.** [Lift one graph edge at a time](UNIFORM-GENERATION.md#3-lift-edges-before-adding-them). The absolute bound applies before the diagonal quotient. The remaining task is to annihilate these bounded classes in that quotient.

**Phase 5, large single traces, 27 December 2026.** [Simultaneous reflection](HIGH-TRACES.md#2-a-simultaneous-contraction) eliminates compatible matches in every commutator order. Solve the remaining cube equation on the incompatible comparisons. No decrease of the commutator bound is known in general.

**Phase 5, mixed quartics, 27 December 2026.** [The endpoint argument](MIXED-QUARTICS.md#4-a-shared-edge-has-a-unique-surviving-end) completes the elliptic pole-order-four test for the primitive image. Seek a reduction of arbitrary edge representatives modulo diagonal images. The all-weight test remains open.

**Phase 5, flag incidences, 27 December 2026.** [The count](FLAG-INCIDENCE.md#3-telescoping-and-termination) enumerates every column at a given lower row. The [elliptic link calculation](FLAG-INCIDENCE.md#5-moving-the-whole-residual-to-type-zero) forces a change of vertex. A general terminating upper cancellation is open.

**Phase 5, quartic lattices, 27 December 2026.** The [lattice lifting argument](QUARTIC-LATTICES.md#3-which-additional-cubes-really-lift) handles the semisimple quartic parameter. Check shared rows with non-even unipotent reductions before combining them. Phase 5 remains open.

**Phase 5, two elliptic fibres, 27 December 2026.** The [comparison lemma](QUARTIC-FIBRES.md#3-shared-symbols-force-descent-of-the-comparison) keeps the entire square correction compatible across shared edges. Treat the remaining quartic and unipotent pairs together with these ones. Phase 5 remains open.

**Phase 5, low commutators, 27 December 2026.** [Cubic descent](LOW-COMMUTATORS.md#2-descent-to-one-cubic-function) handles every retained pair of commutator pole order at most three. The first new case at order four permits two nonconstant diagonal entries. The unrestricted edge equation and Phase 5 remain open.

**Phase 5, one flag at two places, 27 December 2026.** The [single-line test](FLAG-CUT.md#4-a-single-line-and-graph-cycles) allows diamond columns. Seek a finite combination cancelling every other horizontal face. The same test applies to all degrees of a first failure. Phase 5 remains open.

**Phase 5, four directions, 26 December 2026.** The [four-direction proof](FOUR-PATTERNS.md) treats the exceptional translations as well, including repeated marks and multiple branch zeros. Next seek simultaneous reduction of general pairs, or a proof for larger supports. The general upper bound remains open.

**Phase 5, translated boxes, 26 December 2026.** For the [unipotent family](TRANSLATED-BOXES.md), prove a transfer covering prescribed exceptional inputs or handle their actual translation groups. The unrestricted combinatorial extension fails. General matrix pairs and all-weight coverage remain open.

**Phase 5, matrix loops, 26 December 2026.** [The integral tuples](MATRIX-LOOPS.md#6-a-presentation-using-only-integral-tuples-up-to-simultaneous-conjugation) need a simultaneous matching argument modulo diagonal classes. The [elliptic family](MATRIX-BOX.md) closes its own edge cycles. Arbitrary curves and higher weights remain open.

**Phase 5, additive flags, 26 December 2026.** The [two sets of rows](ADDITIVE-FLAGS.md#4-the-matrix) apply to all weights. [Graph cycles](ACTIVE-CUBES.md#3-the-ranks-and-the-remaining-coefficients) solve the first rows on a family of elliptic columns. The [closure plan](EXECUTION.md) requires simultaneous coverage on the second rows and a general argument in all weights. Phase 5 remains open.

**Phase 5, transfer, 26 December 2026.** Improve [the new polynomial bound](PUNCTURE-TRANSFER.md#6-the-upper-bound-and-its-limit) by exploiting the two block maps or directly compress the resulting one-place chain. Keep the same stabilized boundary for the cofinal test.

**Phase 5, fixed types, 26 December 2026.** Compute the [paired remainder](ANCHOR-PAIRS.md#3-matching-seven-face-positions) first. Use the actual simultaneous actions on the two spaces of refinements. The [finite diagonal model](anchor_pairs.py) retains these joint labels, but the geometric case is open.

**Phase 5, double boundaries, 26 December 2026.** Seek membership of the repeated input in [the rank-48 matrix](DOUBLE-BOUNDARIES.md). Keep all signed triangle pairs. The exact finite comparison tests an abstract product and two formal summands. A geometric construction is still needed.

**Phase 5, two punctures, 26 December 2026.** Determine the image of the [signed first boundary](TWO-PUNCTURES.md#4-one-equation-for-the-elliptic-case) on triangle cycles under the flag stabilizers. The [abstract example](TWO-PUNCTURES.md#6-why-separate-exactness-and-the-sign-do-not-suffice) prevents a deduction from the two individual primitives. Use the actual geometric quotient.

**Phase 5, elliptic completions, 26 December 2026.** Use [the determinant test](GENERIC-LINE.md#3-all-completions-of-a-panel-at-the-stable-centre) at each new panel. Include the untouched source panels in the same equation. Varying only the generic insertion fails by [the first exit](GENERIC-LINE.md#6-consequences-for-cancellation).

**Phase 5, exterior powers and apartments, 26 December 2026.** The [elliptic exterior square](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers) gives $+3$ on the projected orbit. Use [the stable-centre lift](OPPOSITE-PANELS.md#4-a-minimum-local-lift), compare all opposite panels and seek cancellation across centres. Recheck [the full flags](stable_flags.py) before comparing their images in the quotient. A solution must retain every new panel.

**Phase 5, moving and cancellation, 26 December 2026.** Test the odd realized cycles of [the chamber graph](DISCRIMINANT.md) after removing bridges. For simple cubes start with [disjoint representatives](MOVE-MARKS.md#6-moving-all-marks-at-once-through-the-jacobian) of bounded size. A change of representative must still be converted to a filling with fixed boundary. The [fixed-boundary theorem](FOUR-MARKS.md#7-consequence-for-the-complex-and-finite-replay) allows at most two old marks per filling cube for cycles already in this subcomplex. Determine whether one suffices.

**Phase 5, orbit projection, 26 December 2026.** Apply [the top map](FIRST-ORBIT.md#6-excluding-isotropic-stabilizers-in-the-edge-groups) to each edge class before taking the odd part. Address the primitive image on the remaining kernel. In the marked route test mixed-sign families beyond [the common-face cases](PRIVATE-POINTS.md#4-two-lists-on-exactly-the-same-four-points). For all weights compare both support bounds on [the same specialization](COFINAL-FILLINGS.md#5-selecting-a-single-sequence-without-exceptional-primes).

**Phase 5, single-point changes, 26 December 2026.** Kill the odd images in [the prism formula](ONE-POINT.md#1-the-two-completions). In the marked approach, [simple lists](DERIVATIVE-LIFTS.md) suffice for the first test. [Cyclic transfer](CYCLIC-EXTENSION.md) uses full five-boundaries. The quartic test below remains stronger. For the all-weight problem [the dilation criterion](PRIMITIVE-LAWS.md) still requires a general inverse even with [the product cases](FROBENIUS-PRODUCTS.md). Phase 5 remains open.

**Phase 5, cyclic cubic pencil, 26 December 2026.** [Torsion on this pencil](HESSIAN.md) is covered even at the prime three. The [finite difference identity](HESSIAN.md#7-a-finite-difference-identity-for-points-of-infinite-order) on nontorsion inputs requires cancellation in the quotient. Independently the [tensor test](TRANSLATE-BOUND.md#7-a-tensor-bound-with-identical-witnesses-on-both-sides) requires rank below $n^2$ modulo one ordered cut and ambient cycles.

**Phase 5, finite lifts, 26 December 2026.** The [five-torsion classification](TORSION-REDUCTION.md) handles another part of the zero level. On arbitrary supports the [finite interpolation step](FINITE-LIFT.md) reduces to sums of differences of two derivatives on lists with positions $0,0,x,y,w$ and common $w$. Find degree-two replacements modulo rectangles and solve the closed-lift problem, or fill the same inputs by full boundaries. Independently test linear dependence in [the all-weight reduction](TRANSLATE-BOUND.md), retaining the unsplit supports of [§7](TRANSLATE-CHAINS.md#7-allowing-arbitrary-interleavings).

**Phase 5, complete triples, 26 December 2026.** [Finite descent](FIBRE-ENERGY.md) reaches a sublevel containing all torsion configurations. Prove generation there or use further full boundaries. For [closed lifts](LOW-SWITCHES.md), promotion to rank three introduces new points. No common decreasing measure is known. [Cap triangles](CAP-RELATIONS.md) reduce each local diagram. [The finite marked test](FINITE-COMPANIONS.md) needs both the tensor modulo rectangles and degree-two interpolation. Phase 5 remains open.

**Phase 5, finite support, 26 December 2026.** Seek finite replacement of [the locally finite solutions](COMPANIONS.md#4-all-equations-with-locally-finite-sums). The [large-axis proof](PRISM-DESCENT.md) handles two high patterns. The [other two](HIGH-SWITCHES.md) use [prescribed entries](SPLIT-GRADES.md), [four directions](FOUR-DIRECTIONS.md) and a change of lift. The bounded remainder and the [cap differences](EXTRA-BOUNDARIES.md) need further work. Phase 5 remains open.

**Phase 5 replay, 26 December 2026.** The odd calculation now rejects optimized execution and verifies generated output. The [corrected chain](SUMS.md#5-from-the-certificate-to-the-full-cycle) now has a [verified filling](PENCILS.md#5-reproduction) using the [reduced shapes](CLOSURE.md#which-defect-three-columns-to-try). Review [specialization](VARIATION.md#3-affine-variation) and the [remaining defect-three inputs](DESCENT.md).

### Phase 6 · Assemble and audit (Campaign 26)

**Scope, 26 December 2026.** For the full field target, the [disjoint-translate test](CLOSURE.md#3-a-rank-test-that-reaches-every-weight) needs an upper bound covering all closed inputs, prime fields and weights. Neither a fixed-window solve nor the weight-two route provides it.

As in the [plan, Campaign 26](../campaign22/PLAN.md#26--close-the-implication-and-audit-the-result).

- Return through $D(F)$ to literal six-chains.
- Replay independently.
- Formalize the linear and induction lemmas.
- Seek an expert reading of KRS §10, of the Track C deductions, and of purity.

## 7. Engine requests

These extend [issue 48](https://github.com/HMarcusWH/Riemann-Encabulator-2/issues/48). They should be filed when the phase that needs them starts.

| Request | Why | Phase |
|---|---|---|
| Sparse elimination modulo $p$ (structured Gaussian elimination, then dense) with a checkable rank certificate at $10^4$–$10^5$ columns | Graded kernels at genus 0 and 1 outgrow dense elimination | 3–4 |
| Relation membership over $\mathbb Q(\text{params})$ beyond 24×24: is a parametric symbol combination in the span of instances, and on which strata? | Track S strata and parametric moves | 1–3 |
| Lean export of parametric identities: polynomial identities and stratum conditions as Mathlib goals | Uniform statements need formal checks, not only finite replay | 1–2 |
| A weight-2 symbol domain beside the weight-3 builder (research side) | Rung W2 | 2 |
| Equivariant homology helpers for finite graphs of groups and truncated building quotients | Track C bookkeeping | 5 |

## 8. What I need from you

- **Contacts.** Whether to write to Kupers, Rudenko and Sierra about Remark 10.10 before Track S starts, and to Knudson or Wendt about Track C. I can draft the messages. Sending them is your call.
- **Priority.** The initial S and W2 checks are complete in their stated scopes. Start the cubic and rank-two tests alongside the translation test in [the full plan](VANISHING.md).
- **Corrections to the record** in step 0.3, which change a novelty claim in the report.

## 9. Beyond weight two, degree zero

The [quadratic reduction](SWAP.md) is another equivalent target for the full conjecture. One minus eigenspace per characteristic in every positive weight suffices. Its vanishing is open.

The [all-weight plan](VANISHING.md) uses actual motivic $H^1$ over rational bases. A uniform translation identity would force vanishing in degree zero by localization. Repeated residues then recover all negative degrees. This route does not require an unproved higher polylogarithmic comparison. The translation identity itself remains open.

The formal G3 work targets weight two in degree zero, initially in characteristic zero. At higher weights or in characteristic $p$, verify each comparison separately or work directly with higher Chow cycles. In particular, Conjecture A.b of KRS concerns positive cohomological degrees and does not by itself state vanishing in degree zero.

## 10. References

- A. Kupers, D. Rudenko, I. Sierra, [The Goncharov Lie coalgebra of a field](https://arxiv.org/abs/2606.23863), arXiv 2606.23863 (2026).
- D. Rudenko, [The Strong Suslin Reciprocity Law](https://arxiv.org/abs/1511.00520), Compositio Math. 157 (2021).
- V. Bolbachan, [On Goncharov's conjecture in next to Milnor degree](https://arxiv.org/abs/2404.06271), arXiv 2404.06271.
- K. Knudson, [On the K-theory of elliptic curves](https://arxiv.org/abs/math/9809173), arXiv math/9809173.
- M. Wendt, [Homology of GL₃ of function rings of elliptic curves](https://arxiv.org/abs/1501.02613), arXiv 1501.02613.
- S. Galatius, A. Kupers, O. Randal-Williams, [E∞-cells and general linear groups of infinite fields](https://arxiv.org/abs/2005.05620), arXiv 2005.05620.
- F. Déglise, [Generic motives and motivic cohomology of fields](https://arxiv.org/abs/2408.06233), arXiv 2408.06233.
