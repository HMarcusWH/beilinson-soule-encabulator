# A proof plan for rational Beilinson–Soulé over fields

26 December 2026 · [Target](../target.md) · [Elliptic calculation](SUMS.md#5-from-the-certificate-to-the-full-cycle) · [All-weight localization](VANISHING.md#1-one-sufficient-identity-in-each-weight)

**Open.** We seek $H^i_M(F,\mathbb Q(q))=0$ for every field $F$, $q>0$ and $i\le0$. Work on two problems in parallel. The [corrected elliptic cycle now bounds](PENCILS.md). In §2 the open elliptic problem is generation on four distinct fibres, subject to comparisons. In §3 the missing rank upper bound concerns all weights. These are research drafts for review.

## 1. Fill the corrected elliptic cycle

Use the [signed complex](TREES.md#1-the-chains-and-signs) for $E/\overline{\mathbb Q}$ and its [defect filtration](DEFECT.md#1-defect-and-a-distinguished-orientation). This route relies on the rank-two comparison in [KRS, Proposition 10.5(v), p. 102](https://arxiv.org/pdf/2606.23863#page=102) and the additional arguments in [TREES](TREES.md). Audit the passage to the simple relative complex, the signs of changes of corner and the treatment of stabilizers before using it as a statement about $K$-theory.

**Completed, 26 December 2026.** The [signed lift](PENCILS.md#3-two-exact-solves-and-a-lift) uses five $2+2+1$ pencils with evaluation and lower corrections. The 557 terms give exactly $z=c+h_0R(c)$ of [SUMS §5](SUMS.md#5-from-the-certificate-to-the-full-cycle). [Reproduction](PENCILS.md#5-reproduction) includes all auxiliary rows and a second implementation. The old gap is relative to the original columns.

### Which defect-three columns to try

Write $\mathcal C_r=\mathcal C^{\le r}$ in this paragraph only. To decide which defect-two classes die in defect three, compute the image of
$$
 H_5(\mathcal C_3/\mathcal C_2)\xrightarrow{\delta} H_4(\mathcal C_2).
$$
A representative $y$ for a source class must cancel its defect-three faces. The remaining boundary gives $\delta[y]$. The following reduction concerns this relative calculation only.

**Reduction in the draft model.** Orient a five-cube along a minimizing line, as in [DEFECT (1)–(2)](DEFECT.md#1-defect-and-a-distinguished-orientation). In defect three write its extension data as a degree-three bundle $A$ and a projective functional $\phi$ on $H^0(A)$. For the image of $\delta$ it suffices to use the following five-mark lists.

- If $\phi$ is evaluation at $t$, retain lists containing $t$.
- Otherwise $\ker\phi$ is a base-point-free pencil of degree three. Retain lists whose multiplicities across its fibres are $3+1+1$ or $2+2+1$.

**Argument.** At fixed $(A,\phi)$, all six- and five-mark lists of distinct marks are simple because there are more than three marks. Their defect is three by (2). In these aligned presentations modification lowers the defect, so the differential modulo $\mathcal C_2$ is negative alternating deletion, with the resulting four-mark identifications imposed. In the evaluation case prepend $t$ to a list missing it. The resulting six-boundary replaces the original list by lists containing $t$. This works for any choice of minimizing line in an ambiguous presentation.

In the other case Riemann–Roch gives $h^0(A)=3$ and $h^0(A(-x))=2$. A base point of $\ker\phi$ would make $\phi$ evaluation. Each fibre of the resulting map to $\mathbb P^1$ therefore contains at most three distinct points, even at ramification. The minimizing line at five marks is unique. Indeed another line of defect at most three would force $h=1$ in the proof of (2), and a lift of $A(-x)$ forces $\phi$ to vanish on $H^0(A(-x))$. At four marks a second line of defect at most three would require either the same evaluation case or $h=2$ with both points $x,y$ of the divisor distinct marks. In the latter case the lift of $A(-x-y)$ forces $H^0(A(-x-y))\subset\ker\phi$. Its nonzero section vanishes at both marks, so they lie in one fibre.

Consequently a four-mark list in four different fibres has defect three and a unique minimizing line. It cannot cancel against another parameter or an evaluation row. Its aligned presentation has only the alternating signs on marks. For each fixed nonevaluation parameter let $a$ be its five-chain in the ordinary simplex on the points. If the total relative chain is closed, $b=\partial a$ is supported on at most three fibres per list and $\partial b=0$.

Filter these ordinary simplex chains by the number of occupied fibres, grading by **number of marks**. In the quotient at $r$ fibres, group terms by the particular $r$ fibres. Ordering those fibres identifies each summand with the tensor product of their nonempty simplex complexes, with deletion of a last point in a fibre set to zero. Each factor has homology only in mark degree one by coning. Over $\mathbb Q$ the tensor product has homology only in degree $r$. For $r\le3$ there is no degree-four homology. Descending in $r$ thus gives $b=\partial a'$ with $a'$ using at most three fibres per list. All of these operations use finite chains. The ordinary cycle $a-a'$ is removed by a six-mark cone at a fresh point, hence by a relative boundary. The only other shape is $3+2$. Coning it at a point in a third fibre replaces it by the two shapes listed above. This proves the reduction.

The [explicit columns](PENCILS.md#2-a-column-with-no-remaining-defect-three-faces) now give some of this connecting image. Surjectivity of the entire connecting map with a bound of three on filling defect is a stronger question than vanishing in the full group.

## 2. What would close the elliptic case

| Scope | Current result | What to verify |
|---|---|---|
| One relation | [Exact chain](evidence/pencil-solve/full/chain.json) and two solves. | Replay the raw faces including all 184 lower terms. |
| Finite intervals | [All sums](PENCILS.md#4-all-sums-on-finite-intervals) through radius eight on a progression of infinite order. | Exact ranks on the full and outside rows. |
| Infinite cyclic support | [Triangle proof](CYCLIC.md) conditional on the comparison. | Check the translation action and the transform after signed alternation. |
| All inputs of defect at most two | [Variation argument](VARIATION.md) including arbitrary finite support and torsion. | Audit the local-ring comparison, stabilization, specialization and moment argument. |
| Defect four | [One five-cube per affected cell](DESCENT.md#1-every-four-cycle-reduces-to-defect-at-most-three) reduces to defect three. | Retain lower terms throughout. |
| Defect three | The [odd switch graph](SWITCHES.md) closes when the deletion on complete fibres vanishes. [All relative classes lift in this quotient](LOWER-LIFT.md). | Determine the image of higher boundaries on the remaining four-fibre inputs. |
| Quartic generation | [Three- and four-torsion](QUARTIC-FOUR.md) and [five-torsion](TORSION-REDUCTION.md) supports for all geometric elliptic curves. [Marked exactness](QUINTIC.md) and [local fillings](PAIR-LINK.md) for arbitrary supports. | Make the choices compatible over all five pairs. |
| Translation | [Detection](COINVARIANTS.md) and [volume](VOLUME.md) give the conditional passage to absolute classes. [Lower image](LOW-IMAGE.md) gives the reverse inclusion. | Audit [affine variation over the tower](FAMILY-QUOTIENT.md), in particular the equivariance of the comparisons and the specialization of the projected class. |

**Precise remaining test.** Use the [notation of SWITCHES §4](SWITCHES.md#4-the-remaining-group). Work in the odd translation quotient. Let
$$
 K=\{b\in A_3:\partial b=0,\quad (\mathcal T^2-9)b=0\}.
$$
Here $\mathcal T$ is the [sum of 27 replacements](QUARTIC-SWITCH.md#5-an-explicit-projection-on-triples), with multiplicities. Equivalently $K$ is the image of $H_4((D_3)_T)^-$ on the complete-fibre triples by [lower lifting](LOWER-LIFT.md).

Let $R\subset K$ consist of $b$ obtained from $dY$ for five-chains $Y$ in the full odd translation quotient with $dY$ in defect at most three. Then
$$
 K/R\simeq H_4(\mathcal C_T)^- /
          \operatorname{im}\big(H_4((D_2)_T)^-\big).
$$
Indeed [descent](DESCENT.md#1-every-four-cycle-reduces-to-defect-at-most-three) works term by term in this quotient. Two lifts of the same $b$ differ modulo five-boundaries by a cycle in defect at most two, by [SWITCHES (5)](SWITCHES.md#4-the-remaining-group). Conversely equality on the right gives a full boundary after subtracting such a low cycle, which gives exactly $R$ on the left.

Subject to the comparisons, absolute classes inject into this quotient by [VOLUME](VOLUME.md). The [lower image calculation](LOW-IMAGE.md) gives surjectivity by accounting for the translation terms. Thus $K=R$ is equivalent to elliptic vanishing in this approach. Write $R_5\subseteq R$ for the image of the [five-term quartic boundaries](QUARTIC-SWITCH.md#3-signs-and-the-projected-boundary). Proving $K=R_5$ suffices. No equality $R_5=R$ is assumed.

**Quartic progress.** [The support theorem](QUARTIC-FOUR.md) gives $b\in R_5$ whenever each triple is contained in a translate of $E[3]$ or $E[4]$. The proof retains all three correction terms and can use auxiliary fibres outside that support. For arbitrary support there are two precise tests.

- **With the total retained.** [Every input lifts](QUINTIC.md#5-a-criterion-for-generation-by-the-quartic-boundaries) to marked lists. Make the triple deletions cancel with the residual pairs and total retained. This is necessary and sufficient for quartic generation. Each compatible component gives one coefficient.
- **With distinguished pairs.** Start from [the projection formula](QUARTIC-SWITCH.md#5-an-explicit-projection-on-triples). Find a switch lift with zero [marked-pair obstruction](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair). The [recovery identity](QUARTIC-SWITCH.md#7-why-uniform-markings-cannot-work) rules out forcing uniform weights at each triple for nonzero input. Each [individual link](PAIR-LINK.md) then fills. One can [eliminate any fixed finite list of pair classes](PAIR-LINK.md#7-eliminating-a-finite-list-of-pair-classes), possibly introducing new ones. A global filling requires consistent coefficients across all five links of a quartic, allowing changes of switch lift. Neither existence of the initial marked-pair cancellation for every input nor this consistency has been proved.

**Simultaneous cancellation.** The [exact sequence](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) separates the two obstructions in $K/R_5$.

1. For the first one, [one-row triangles](MARKED-PAIRS.md) give all changes of switch lift. Convert the error to stars, then prove it belongs to the span of companion differences in the signed marked-pair space. Conversion alone does not give membership.
2. Given a closed marked lift, work modulo $N=\ker\delta\cap\ker\rho$. [Volume](PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift) obstructs quartic generation for some fixed lifts even of zero. It can always be cancelled by $N$. The [height argument](BALANCED.md) works simultaneously across pencils and leaves [two bounds at the maximum](BALANCED.md#6-the-surviving-cases). It uses [six independent directions](FRESH-LABELS.md) to remove isolated pairs. Vanishing for the remaining classes modulo $N$ is open.

For the larger space $R$, the [defect-five replacement](FIFTH-DEFECT.md#4-which-extra-relations-this-tests) reduces the extra generators modulo defect four to representatives of signed graph components. Termination at lower defect has not been shown.

**At arbitrary order.** Under the comparison hypotheses, [cyclic transfer](CYCLIC-EXTENSION.md) removes the whole invariant part for an origin-preserving order-three automorphism. This gives membership in $R$ and leaves the complementary part open. Independently the [one-point argument](ONE-POINT.md) gives a surjection from explicit relations among third homology groups onto the absolute target. What has to vanish there is the odd primitive image of a sum of conjugation prisms with its common filling.

**Unbounded torsion orders on one pencil.** [Cyclic cubic fibres](HESSIAN.md) give $b\in R_5$ for any torsion input in $K$ on the pencil of a fixed order-three automorphism. This includes the prime three. The Fourier vectors come from finite groups depending on the input. [Finite differences](HESSIAN.md#7-a-finite-difference-identity-for-points-of-infinite-order) also give actual fillings on nontorsion inputs after multiplying by an explicit operator. Cancelling it in the quotient remains open.

**Finite lift after rectangle corrections.** [The mixed tensor quotient is zero](FINITE-LIFT.md). The remaining first-test inputs are finite sums of differences at the distinguished double point, on lists with positions $0,0,x,y,w$ and common $w$. They have cubic interpolants in one linear system. Degree-two replacement is required for this test. [Five-torsion](TORSION-REDUCTION.md) extends the direct support theorem to translates of $E[5]$.

**After the double point.** [The period calculation](DERIVATIVE-LIFTS.md) gives a terminating elimination of all repeated entries in actual first-test inputs. It also shows why the individual derivatives cannot be treated separately. The resulting simple cycles must still be generated by reduced rectangles for this approach to work.

**Direct approach to the remainder.** For any finite $b\in K$, the [complete-triple reduction](FIBRE-ENERGY.md) gives $b=\delta\theta w+b_0$ with finite $w$ and $W<2\cdot10^{11}$ in a chosen scalar grading extended by [residual prescription](RESIDUAL-GRADES.md). This needs neither marked test. It suffices to show these remaining $b_0$ belong to $R$ under the same comparisons. The bound does not give a finite set of generators. Torsion has zero energy.

Independently [closed lifts](LOW-SWITCHES.md) can be moved to rank three modulo any fixed finite-dimensional span. New labels may have low energy. The [first marked test](FINITE-COMPANIONS.md) has a description by finite labelled lists. The raw mixed tensor can be nonzero on rectangle corrections and [its quotient vanishes](FINITE-LIFT.md). The [cap calculation](CAP-RELATIONS.md) reduces a diagram of 24 formal edges to seven generators by triangle relations. The remaining generators in overlapping diagrams require further relations.

**New finite reductions.** [The moving theorem](COMPANIONS.md) makes $\rho h$ vanish on any prescribed finite list of pair classes. Continuing over all classes gives simultaneous solutions by **locally finite** sums. Each equation uses finitely many coefficients. To settle either test one needs to replace such a solution by a finite one. [The quotient in §5](COMPANIONS.md#5-the-remaining-support-condition) measures exactly the difference. A separate [reflection argument](COMPANIONS.md#6-a-second-finite-reduction-by-reflection) restricts the labels of each star.

For a **finite** lift with $\rho h=0$, [all four exceptional patterns](HIGH-SWITCHES.md) now reduce at every sufficiently large maximum height. This uses [large-axis elimination](PRISM-DESCENT.md), two [geometric](SPLIT-GRADES.md) [constructions](FOUR-DIRECTIONS.md) and an [exact change of lift](evidence/peak-switch/solve.json). The bound on the remainder does not control torsion or make the set of geometric labels finite. In the larger $R$, [at most three additional vectors](EXTRA-BOUNDARIES.md) per four-cell orbit suffice beyond quartics through defect four.

The earlier sufficient test in the absolute complex, that every relative image be a sum of $3+1$ classes, still works by [SINGLETON](SINGLETON.md). Finite transfer and continuity give descent from algebraic constants to number fields if the elliptic result is established.

**Alternative exits for the same target.** Prove $o(\log\log p)$ support along a sequence for each fixed primitive input in the [rank-six simple-chamber test](SPLIT-LOCUS.md#4-in-fact-only-simple-chambers-need-to-be-counted), or kill the [odd transgression image after primitive projection](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters). The [graph kernel](PARITY.md#8-an-infinite-dimensional-kernel-on-the-faithful-part) leaves its quotient undetermined. Keep the [product example](SQUARE.md) as a negative control. Count slots, rank-two five-cubes and rank-six chambers separately.

**Limit of this route.** Even success for all elliptic curves over number fields would leave other fields and higher weights. For the characteristic-zero weight-two route via [independent copies](SWAP.md#4-what-must-be-proved-at-the-chosen-quadratic), show both vanishing of the corrected map and generation of every inverse transfer at $t^2+1$ over $\mathbb R$, with the comparisons audited. A one-pair calculation on the test elliptic curve supplies neither general assertion.

**Auxiliary flags on all faces, 28 December 2026.** [The simultaneous cone construction](FLAG-OVERLAPS.md#2-one-choice-on-every-transported-intersection) cancels every interior face. With constant first columns all missing projections are units. On a cycle [each proper support](FLAG-OVERLAPS.md#4-which-terminal-sums-vanish) of the terminal prefixes fills separately. Full support retains coefficient one. [Compatible covectors](FLAG-OVERLAPS.md#6-a-sufficient-condition-with-varying-covectors) give a sufficient condition for that last term. **Open.** Produce a filling for every prescribed primitive. The elliptic case and full vanishing remain open.

**Exterior corrections and changes of tree, 28 December 2026.** [Repeated lifts](EXTERIOR-EXCHANGE.md#1-what-repeated-lifts-can-recover) recover every difference at the common determinant. The [stable determinant map](EXTERIOR-EXCHANGE.md#2-a-stable-determinant-map) and the [three column changes](EXTERIOR-EXCHANGE.md#4-a-tree-exchange-in-three-column-changes) separate the full flag calculation from one local cut. The [short apex identity](EXTERIOR-EXCHANGE.md#6-prescribing-one-output-and-keeping-every-side-face) expresses the remaining class by differences on shared faces. **Open.** Recover a combination with nonzero coefficient sum for each primitive by an identity on the actual chains.

**A single determinant for a whole source, 28 December 2026.** [Simultaneous interpolation](COMMON-SOURCE.md#2-simultaneous-construction-and-pole-bound) moves every finite source to one fresh determinant in the unrestricted function model. The [recovery lemma](COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant) determines the chain at that determinant from the exterior kernel and forces its last deletion to vanish. Proving that the projected recovered tails cover every prescribed primitive remains open.

**Source factorization, 28 December 2026.** [The local generator theorem](SOURCE-FACTORIZATION.md#2-local-generators-and-an-exterior-quotient) identifies the quotient by lift changes and augmented-list relations with an exterior power. [Matching cofactor data](SOURCE-FACTORIZATION.md#4-a-source-formula-with-matching-cofactors) give $R=CA+HB$ on the whole indicated source. The [two stable boundary tests](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) impose the primitive and weight conditions. **Open.** Factorization on arbitrary prescribed inputs, equivalently the [dual inclusion (9)](SOURCE-FACTORIZATION.md#6-which-separating-functionals-can-survive).

## 3. A rank test that reaches every weight

**Disjoint translates.** Use the actual rational groups $H^i_m(L)=K_{2m-i}^{(m)}(L)_{\mathbb Q}$. Fix $m\ge3$, $R=k_0(x_1,\ldots,x_d)$ with $k_0=\mathbb Q$ or any $\mathbb F_p$, and a finite-dimensional subspace $V\subset H^1_m(R(t))$. Use an independent variable $u$ and $n\ge1$ embeddings
$$
 \iota_j:R(t)\longrightarrow R(u)(t),\qquad t\longmapsto t+u^j,
 \qquad 1\le j\le n.
$$
Write $\overline V$ for the image modulo $H^1_m(R)$. Then
$$
 \dim_{\mathbb Q}
 \frac{H^1_m(R(u))+\sum_j \iota_j V}{H^1_m(R(u))}
     = n\,\dim_{\mathbb Q}\overline V. \tag{1}
$$

**Proof.** Use [affine-line localization, Weibel V.6.7.1, p. 43](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=43) in [Adams weights, KRS Example 10.8, p. 103](https://arxiv.org/pdf/2606.23863#page=103), as in [VANISHING (1)](VANISHING.md#1-one-sufficient-identity-in-each-weight). The quotient by the base injects by its finite residues, which take values in $H^0_{m-1}(\kappa(P))$ for monic irreducibles $P\in R[t]$.

A prime $P$ remains prime over $R(u)$ by pure transcendence. Extension followed by the change of variable carries it to $P(t+u^j)$, with residue field identified with $\kappa(P)(u)$. Under this identification the residue is the restriction of the old one. Indeed flat extension of scalars gives an exact functor on the localization sequences. On a module supported at $P$ of length one it gives the residue field at the new prime, still of length one. Dévissage and naturality of the connecting maps give the assertion. This argument also treats inseparable primes. The restriction on residue groups is injective by the same localization sequence in the variable $u$.

For $i\ne j$ even two different original primes cannot yield a common translated prime. A common root would give a difference of two elements algebraic over $R$ equal to $u^i-u^j$, which is transcendental in every characteristic. Thus a sum of the $n$ copies which belongs to the new base has zero residues in each copy separately. Each original summand belongs to the old base. Conversely base classes remain base classes. This gives a direct sum of $n$ copies of $\overline V$ and proves (1).

### A finite certificate

Choose a chain model computing the actual groups, with compatible base and variable-change maps. For example, in the [higher Chow approach](VANISHING.md#3-a-parallel-experiment-that-reaches-every-weight) audit the cubical comparison, degeneracies and flat pullbacks first. Let $C$ be a finite list of closed degree-$(2m-1)$ chains of codimension $m$ over $R(t)$ representing a spanning list for $V$. Put $T_n=[\iota_1 C,\ldots,\iota_n C]$. Make $A$ out of any finite collection of verified boundaries from degree $2m$ over $R(u)(t)$ and closed base chains over $R(u)$. Use **all** rows in common coordinates modulo only verified chain identifications. Compute
$$
 r_n=\operatorname{rank}_{\mathbb Q}[A\mid T_n]-\operatorname{rank}_{\mathbb Q} A .
$$
Passing to homology modulo the base can only decrease this dimension. By (1),
$$
 r_n\ \ge\ n\dim_{\mathbb Q}\overline V.
$$
Thus **$r_n<n$ suffices** to show that every input class is from $R$. For one input this asks for just one dependence
$$
 \sum_{j=1}^n a_j\iota_j c=dY+b,\qquad
 (a_j)\ne0,\qquad db=0,\quad b\text{ over }R(u).
$$
For several inputs a single dependence could involve only classes already known to be constant. Use the rank test or run the single-input test separately. For a rank upper bound one can also supply at most $n-1$ extra columns $L$ and solve $T_n=AX+LY$ exactly. Independently recompute the geometry and substitute each column before accepting it.

### Why the universal test would finish the conjecture

Suppose such finite witnesses exist for every $C$, every $d\ge0$, every prime field and every $m\ge3$, with $n,A$ allowed to depend on the input. Then $H^1_m(R(t))$ comes from $R$. Surjectivity of the genuine localization map forces $H^0_{m-1}(\kappa(P))=0$ at every finite prime. The formal residue quotients of [KRS Theorem 10.9](https://arxiv.org/pdf/2606.23863#page=103) would lose information here.

Every finitely generated field over its perfect prime field has a separating transcendence basis and one further algebraic generator by [Stacks, Lemma 10.45.2](https://stacks.math.columbia.edu/tag/05DU) and [Stacks, Lemma 10.42.3](https://stacks.math.columbia.edu/tag/030I). This realizes it as such a $\kappa(P)$, allowing $P$ linear. Pass to arbitrary fields by continuity. Weight one follows from $\mathbb Z(1)\simeq\mathbb G_m[-1]$. Iterating the linear residue at zero in fresh variables gives
$$
 H^0_{q+s}(F(t_1,\ldots,t_s))\twoheadrightarrow H^{-s}_q(F),\qquad q,s\ge1 .
$$
This gives every negative degree. See [VANISHING §1](VANISHING.md#1-one-sufficient-identity-in-each-weight) for these steps. Conversely full vanishing makes every such class a base class. Take $n=1$, choose base representatives and a finite boundary witness for each difference. Then $r_1=0$. Thus the universal rank test is equivalent to the target, assuming the chosen model computes the indicated groups. Equation (1) gives a **lower** bound. The required upper bound is open.

### Checking both bounds on the same input

The following source comparisons use the four requested Zeta revisions. They concern proof dependencies only. No analytic result enters the algebraic arguments.

| Source at the inspected revision | Use here |
|---|---|
| [Main, Tensor.lean](https://github.com/HMarcusWH/zeta-23-lean/blob/978c13eba5d90393bda7071be921db06e11614d3/research/S5Transfer/S5Transfer/Tensor.lean) | The two inequalities must apply to the same witness. In (1) compare the same $n$, same translates, same coefficient field and same quotient. |
| [Graph staging](https://github.com/HMarcusWH/zeta-23-lean/blob/ed9a1aa2fbc0d63db7fe4c3339d6e4eec18b479f/.github/workflows/stage-proof-guide-graph.yml) | Pin the graph to its source. A graph of dependencies supplies no missing implication. Here the generator maps and the geometric comparisons are separate from rank computations. |
| [Verified guide, cofinal energy](https://github.com/HMarcusWH/zeta-23-lean/blob/0d5bb71ea73ee3fabb6401595ac84f80ef2e431f/Zeta23/RHReference/CofinalEnergyClosure.lean) | Choose the witness after the threshold is known. A cofinal upper bound could suffice against an eventual lower bound. A different point grading at each step of elliptic descent does not supply a common decreasing function. |
| [Local transfer, Closed.lean](https://github.com/HMarcusWH/zeta-23-lean/blob/534d3f2a856d9407905dcf7c4a39c5dd2f61c539/research/S5Transfer/S5Transfer/Closed.lean) | The final S5 estimates use the preceding RH implication. Here a bound derived by assuming vanishing of the residue group would likewise be circular. |

**Two applications.** The [single-prime rank test](TRANSLATE-BOUND.md) gives a different equivalent family of witnesses. It suffices to find one dependence on jointly generic evaluations for each square-zero additive law. The product bound is unconditional but does not bound linear rank. The [tensor calculation](TRANSLATE-BOUND.md#7-a-tensor-bound-with-identical-witnesses-on-both-sides) tests $n^2$ instances of one generic filling. Its rank is measured modulo closed chains and a single ordered cut. In the [geometric calculation](TRANSLATE-CHAINS.md#6-geometric-replay-in-weights-three-and-four) the same two translates are used throughout. The rank increase is zero on the implemented families, including inseparable cases. The wrong-degree control has rank two. The [factor reduction](TRANSLATE-CHAINS.md#7-allowing-arbitrary-interleavings) explains why retaining only products would miss a first failure.

### Changing representatives while keeping the target fixed

**Fixed boundaries.** The [projective-line relation](FOUR-MARKS.md) removes both the four-mark and three-mark obstructions. For each fixed finite set $T$, restricting every cube to at most two marks in $T$ induces an isomorphism on fourth homology. The proof transports one torus relation and varies a single parameter to recover the constant units. The [four-column replay](four_marks.py) checks the finite example. There is no assertion of vanishing of the restricted homology.

[Uniform moving](MOVE-MARKS.md#6-moving-all-marks-at-once-through-the-jacobian) uses one generic bar identity. It provides arbitrarily many representatives with pairwise disjoint sets of marks and bounded comparisons to the original. Summing the comparisons still leaves the sum of those representatives. To prove vanishing one needs a dependence among their homology classes with nonzero sum of coefficients. In the symplectic approach, test the [odd part of the realized graph cycles](DISCRIMINANT.md), keeping distinct parallel edges.

The [generation theorem](GENERATION.md) expresses all weight-two classes in nonpositive degree as sums of transfers, with only curves and simply connected varieties needed as sources. For higher weights see the lifting hypothesis there.

### A common specialization for every filling pattern

[Derived base change](FIRST-ORBIT.md) now gives an equivalent all-weight test in ordinary building homology without a conjectural comparison of chain models. For a single stabilized primitive, [one sequence of parameter values](COFINAL-FILLINGS.md#5-selecting-a-single-sequence-without-exceptional-primes) avoids every obstruction polynomial below the threshold simultaneously. Nonvanishing gives an eventual lower bound $c\log M$. A subsequence with $o(\log M)$ would suffice. Existence of finite fillings alone gives no such estimate.

Independently, after the curve case a first failure can be taken on a [simply connected model of the same dimension](DIAGONAL.md). Over algebraic closures of finite fields, [abelian-type motives](ABELIAN-TYPE.md) give additional cases with separate hypotheses. For elliptic curves, first project [the edge groups to top cycles](FIRST-ORBIT.md#5-what-the-elliptic-prisms-must-carry) or use [the shared-face test](PRIVATE-POINTS.md). Both leave general inputs open.

### One dilation per characteristic

Take $k=\overline{k_0(c,u_1,u_2,\ldots)}$, $U=\overline{k(t)}$ and a lift $\sigma$ of $t\mapsto ct$ fixing $k$. By [the dichotomy](PRIMITIVE-LAWS.md), $\sigma-2$ on $H^0_q(U)$ is injective, and even finite cokernel dimension in each weight would prove the conjecture. The [single-curve values](PRIMITIVE-LAWS.md#5-one-curve-and-one-equation-per-class) suffice as right sides across weights. The missing step is existence of solutions. In characteristic $p$ [products of curves](FROBENIUS-PRODUCTS.md) give vanishing in specific cases. Injection under restriction cannot carry this to arbitrary finite covers.

### Exterior powers on the same input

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

For degree four on the elliptic curve, the exterior square gives $+3$ times the ordinary inclusion after projection. The proposed opposite sign would give vanishing. Treat it as open. For other weights one may count simplices on [the projected chain](EXTERIOR-MAPS.md#2-a-test-on-all-inputs) itself at its larger rank. Do not compare minima for different ranks without a proved transport.

## 4. Work order and rejection tests

| Order | Deliverable | Acceptance test |
|---|---|---|
| 1 | Kill the bounded complete-triple remainder of §2 by quartics or other full boundaries. The marked route also needs finite replacement. Extend the [chain encoder](translate_chains.py) beyond product families. | Replay every signed boundary from the defining data. Check admissibility at all faces, multiplicities and $d^2=0$. Reject a deliberately dropped row. |
| 2 | [Replayed](TRANSLATE-CHAINS.md#6-geometric-replay-in-weights-three-and-four) for product inputs with $m=3,4$ and $n=2$. Extend to unsplit residual supports. Include single-prime transfer inputs from [VANISHING §3.1](VANISHING.md#31-supply-inputs-with-known-geometry). | Produce a nonzero translate dependence. Report which inputs were constructed from known boundaries. Do not feed an unknown residue filling into the search. |
| 3 | [Replayed](TRANSLATE-CHAINS.md#6-geometric-replay-in-weights-three-and-four) a wrong-degree control, the Milnor symbol $\{t,x_1\}\in H^2_2(R(t))$ for $d\ge1$. Include characteristics two and three. | Each prime $t+u^j$ detects just one copy with nonzero residue $\pm[x_1]$. Any reported $r_n<n$ here invalidates the encoder. |
| 4 | Seek a parameterized relation for a single arbitrary closed chain. Allow a finite sum of simpler closed chains on the right, and additional independent variables. | Prove a well-founded decrease for every remainder, simultaneously over all rational base dimensions. Keep the distinguished variable $t$ out of every enlarged base. By induction the simpler chains are base classes. Then (1) applies. Explicitly record vertical faces and failures of proper intersection in the [prism attempt](VANISHING.md#33-where-a-proof-could-enter). |
| 5 | Audit coverage of all degrees, fields, characteristics and weights. | Prove the construction on arbitrary closed combinations or prove a generating theorem for the family used. A finite search failure concerns only its chosen columns. |

Use [Encabulator 2](../ENCABULATOR.md) for exact matrix solves and certificate replay. Keep the two chain models separate. No map from the elliptic slot matrices to the general higher Chow matrices has been established. The missing mathematical step is a universal way to obtain the dependence in §3, or an independent proof of an equivalent bound such as [HORNER (6)](HORNER.md#8-a-bound-of-at-most-one-by-alternating-the-coordinates).
