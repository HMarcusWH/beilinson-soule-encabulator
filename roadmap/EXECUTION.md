# Closure plan and current proof obligations

27 December 2026 · [Exact target](../target.md) · [Research log](../research-log.md) · [Source checks](CLOSURE.md#checking-both-bounds-on-the-same-input)

The target is $K_n^{(q)}(F)_{\mathbb Q}=0$ for every field $F$, positive weight $q$ and $n\ge2q$. A single explicit nonzero class with a proof of nonvanishing would instead refute it. The elliptic test concerns only one family in $(q,n)=(2,4)$.

## 1. Fix the witness before searching

For a putative failure fix the characteristic, least failing weight, a failing $n$ and least transcendence degree for this pair. Pass to $F=k(C)$ as in [FIRST-ORBIT §4](FIRST-ORBIT.md#4-a-universal-test). Record the pointed curve, group lift, stabilized primitive, orbit cycle and the affine type of each surviving chamber. The [additive comparison](ADDITIVE-FLAGS.md) shows that the universal problem now asks for finite rational solutions of two sets of rows, with ranks $n+2$ and $n+1$.

| Part | Test for completion | Present result |
|---|---|---|
| Detection | A solution kills this primitive modulo constants | [Proof for review](ADDITIVE-FLAGS.md#2-why-a-boundary-still-detects-the-primitive) under lower-weight vanishing, automatic at a first failure |
| Necessity | A genuine ordinary filling projects to the prescribed rows | [Two-row proof](ADDITIVE-FLAGS.md#4-the-matrix) |
| Elliptic comparison | Preserve the same primitive through the change of rank and of complex | [Ordinary transfer](PUNCTURE-TRANSFER.md) and [additive transfer](ACTIVE-CUBES.md) |
| Elliptic upper bound | Uniformly bounded support, or $o(\log\log p)$ on infinitely many good primes for the fixed additive target | **Open**. The bound proved is $O_z(q_v^4)$ |
| Universal upper bound | Give a finite solution for every first-failure input or beat the corresponding cofinal bound | **Open** in general |

## 2. Attack the elliptic upper bound

1. **Fix one comparison.** Use a fixed set of punctures, absolute tree cycle, auxiliary heights and number field before reducing. Direct cross-cancellation between the two block sizes fails by vertex types. In actual additive flags the identical blocks combine exactly. The new target $b$ represents $a_5 z$ in the full additive complex. A solution for $b$ suffices. For a test in both directions use the original two-row target from $z$.
2. **Generate columns.** In each horizontal four-face take loops in the graph at $O$ modulo the face stabilizer. Apply the transfer with an edge at $O$. Each such loop satisfies all rank-six rows. Record the signed rank-five terms at all eight horizontal faces, with module labels. Also allow unrestricted indecomposable rank-six chambers with both sets of rows. The larger matrix can find solutions missed by loops alone.
3. **Check the equations together.** For a finite proposed list, compare flags by simultaneous isomorphism, retain every outside row and solve over $\mathbb Q$. Check a candidate by multiplying the columns back into the full rows. Repeat with one sign changed and a required column removed in controlled examples. The [replay](ACTIVE-CUBES.md#5-replay) implements these controls for a unit box. A gap on a finite submatrix rules out only that list.
4. **Prove termination.** Seek a rule replacing each unsolved horizontal boundary by whole columns with strictly decreasing total complexity. Include the terms on other faces before measuring. Alternatively bound the number of columns in the resulting expression on infinitely many reductions by the target order in §1. A fixed bound on loop length alone leaves the number of loops uncontrolled.
5. **Lift.** Apply [the two-row small-solution estimate](ACTIVE-CUBES.md#4-counting-only-the-two-sets-of-rows) to the same $b$ and same cost. A rational solution in characteristic zero eliminates the elliptic primitive. Recheck the inversion projection and the comparison to [the one-point obstruction](FIRST-ORBIT.md#5-what-the-elliptic-prisms-must-carry). Do not infer a quantitative bound on ordinary rank-six fillings from this test.

### Direct alternative to the bound

[Matrix loops](MATRIX-LOOPS.md) turn the characteristic-zero problem for the chosen curve over $\overline{\mathbb Q}$ into the edge equation (8). This route can bypass the finite-field cost comparison. The following steps use the entire edge cycle.

1. Use [short vertex frames](UNIFORM-GENERATION.md) to obtain the absolute commutator bound 42, with single trace order at most 11 on the collected square target. Lift horizontal boundary cancellations to products of noncommuting pairs. Keep the induced edge cycle, dropping directions excluded by [the commutator trace](MATRIX-LOOPS.md#7-a-restriction-on-the-pairs-that-can-matter).
2. Group by global pair and compute the full fixed subtrees. Test the map to single labels including centralizer translations and inversions. [The elliptic calculation](MATRIX-BOX.md) solves mixed families with two and three active directions, including shared rows.
3. For larger sets [the nerve of the translates](TRANSLATED-BOXES.md) reduces the square equations to an inversion eigenspace. Generic elliptic data in the same family now work for arbitrarily many simple zeros. [All inputs through pole order four](FOUR-PATTERNS.md) in this elliptic family now give zero primitive image, including at multiple branch zeros. [At most two distinct marks](FOUR-PATTERNS.md#7-repeated-marks) allow arbitrary multiplicities. Seek a reduction from larger exceptional supports or control their translation groups directly.
4. For arbitrary pairs [fill first with labels attached](LOW-COMMUTATORS.md#1-filling-pairs-and-keeping-the-residual). For the resulting square chain $q$, solve $Dq=\partial Dp_3$ and subtract $\partial p_3$. The [low commutator theorem](LOW-COMMUTATORS.md) proves this through commutator pole order three. It uses whole cubes, including adjacent cubes that can be essential even on a finite grid. At order four the [two-fibre proof](QUARTIC-FIBRES.md) covers the nonconstant diagonal product and all cycles with the three traces in $k[x]$. The [quartic lattice proof](QUARTIC-LATTICES.md) solves the remaining semisimple case, including its mixtures at order four. The [mixed argument](MIXED-QUARTICS.md) now treats every elliptic cycle through commutator order four, with the odd projection. For larger orders use [the pair reflection formula](HIGH-TRACES.md). It gives a new pair filling with the same boundary. Only incompatible comparisons with single trace order at most $2D_{\max}-4$ can survive in the cube equation. A required decrease is still missing on the commutator orders.
5. For different fixed sets seek square fillings satisfying the single-label equations simultaneously. In the [integral presentation](MATRIX-LOOPS.md#6-a-presentation-using-only-integral-tuples-up-to-simultaneous-conjugation) this requires common admissibility of the matched entries. It suffices to do this after subtracting the specified diagonal images. **Open** for general cycles.

## 3. Cover all fields independently

The [cut of a chamber flag](FLAG-CUT.md) now gives a third way to test each primitive. Here is the direct construction to seek.

1. Choose $P$ and fix the height bound using only the padded cycle. Compute $T_1 X$ in rank $n+3$ by retaining the initial edge in the graph at $P$.
2. At each horizontal type set $0,2,\ldots,n+1$ take vertical circuits with actual determinant valuations in the fixed strip. Retain the simultaneous orbit of every face. The alternative columns are differences of two consecutive triangles with a common long edge, without the strip bound.
3. Match the rows missing type $n+1$ while cancelling **every** other row. A finite solution suffices directly. The formula from a chamber filling proves necessity only. Seeking such solutions for all inputs remains open.

For each universal input the free-module matrix retains only indecomposable chambers. At positive genus start by [enumerating all $(n+1)(2g-1)$ incidences](FLAG-INCIDENCE.md) per prescribed lower row. At the split elliptic vertex of that calculation a solution must leave the vertex to cancel type-zero panels. A sufficient construction would group columns into relative cycles on the indecomposable rank-$(n+2)$ panels and express the target as a sum of their rank-$(n+1)$ outputs. Keep the lower affine modules even when the input is free. Either construct this sum directly or use [the cofinal sequence](COFINAL-FILLINGS.md#5-selecting-a-single-sequence-without-exceptional-primes) with the two-row cost. For the latter, first fix a spread of the boundary, then select specializations escaping all the small-solution exceptional polynomials. Prove an upper bound $o(\log M)$ on those same specializations, where $M$ is the complexity parameter there.

As a second route, for an additive evaluation on a simple abelian variety, [one curve and one dilation equation](PRIMITIVE-LAWS.md#5-one-curve-and-one-equation-per-class) suffice per law. [The finite witness](ADDITIVE-FLAGS.md#5-all-weights-and-the-dilation-equation) links this to the two-row problem in degree zero under lower-weight vanishing. Using this link alone requires a separate treatment of lower weights and strictly negative degrees. The all-degree matrix test includes them directly. Neither argument uses a rank-two comparison at higher weights.

## 4. Audit before claiming closure

Apply the [four Zeta source checks](CLOSURE.md#checking-both-bounds-on-the-same-input). Pin the dependency versions. Compare upper and lower bounds on the identical target and coefficient field. Select any cofinal witness after fixing the threshold. Trace each upper estimate backwards to exclude the desired vanishing from its assumptions. Verify rational restriction, constants, both characteristics, weight one and every $n\ge2q$. Keep the KRS input of the elliptic comparison separate from the universal criterion. The repository checks verify finite computations and their integrity. They cannot certify the two open existence assertions of §1.
