# From the degree filtration to the cubic equation

28 December 2026 · BS111 · Research argument for review · [Degree descent](DEGREE-DESCENT.md) · [Family comparison](FAMILY-QUOTIENT.md)

Use the notation of degree descent. The claim here depends on the projective comparison including KRS, and on the target calculations of [FAMILY-QUOTIENT §§3–6](FAMILY-QUOTIENT.md#3-homology-of-the-target). Both need mathematical review. We give the source comparison for projective lists explicitly because the previous family statement is about cubical chains.

**Claim under these comparisons.** The image of the degree-at-most-two cycles in $K_4^{(2)}(k(X))_{\mathbb Q}$ vanishes. For the full elliptic group it suffices to test a specific kernel on four low lines and a high line in a single stable projective bundle. The equation for that kernel is given in §4.

## 1. Translation and families for projective lists

Use the three pairs of rings $(A,B)=(k,F),(L,H),(O,V)$ and translation groups $\Delta=T,\Gamma,\Gamma$ of [FAMILY-QUOTIENT §1](FAMILY-QUOTIENT.md#1-the-parameter-tower-and-the-local-cycle). Here $L$ is the field of the parameter elliptic curve in the tower of multiplication maps, $H=L(X)$, $O$ is the ring at compatible lifts of a parameter value, and $V$ is the vertical ring with residue $F$. For fields take the projective simplex. For a local ring take lists of unimodular lines pairwise distinct on reduction. Take ordinary projective coinvariants, grade by list length minus one, first discarding the one-skeleton and then quotienting by the corresponding base-ring lists. Write $C(B,A)$ for the resulting complex. These inclusions on lists modulo frames are injective. Three ordered points fix coordinates over the ring, and even the signs of stabilizers are detected by the remaining coordinates.

There is a natural map of complexes in the derived category with translation action
$$
 C(B,A)\longrightarrow R,\qquad
 R=\operatorname{cofib}\big(
   C_*(BP(B))\amalg^h_{C_*(BP(A))} K(A)_{\mathbb Q}
       \longrightarrow K(B)_{\mathbb Q}\big),
$$
where $P(B)=B^\times\rtimes C_2$ with inversion and the classifying chains are rational. This is the target **before** the vertex cofiber of [FAMILY-QUOTIENT (1)](FAMILY-QUOTIENT.md#2-a-comparison-retaining-the-translation-action).

Here is the construction.

1. The full simplex is augmented acyclic, by coning any finite cycle at a new residue direction. Take derived frame coinvariants under $\mathrm{PGL}_2(B)$. For the pair relative to the one-skeleton the augmentation from derived to ordinary coinvariants is a quasi-isomorphism. The stabilizers on the retained lists are finite, since three points determine the projectivity even over these rings.
2. In the one-skeleton use the single edge on the coordinate axes and its endpoints with their monomial action. The map on derived coinvariants from this interval for $P(B)$ to the full one-skeleton for the projective group is a quasi-isomorphism. On edges the setwise stabilizers with orientation agree. At a vertex the map is from the torus to the upper triangular group. The additive kernel has positive homology killed after taking torus homology since scalar 2 acts by $2^j$ on row $j>0$. This also works over the local rings here. Augmenting the interval therefore identifies the one-skeleton contribution with the stated monomial classifying chains.
3. The relative complex is consequently represented by the cone from monomial to projective group chains. Use conjugation on traceless matrices to map the latter into $K$-theory, restricting to the same representation on the monomial group. Form the cofiber of the map from the base-ring diagram. This gives exactly $R$ by taking the two cofibers in either order. The interval, augmentations, frame maps and representation are natural under the ring maps, translations and inversion. One may use the functorial bars and cofibers of the cited comparison throughout.
4. Every retained nonconstant list has finite translation stabilizer, detected on the generic fibre by the finite permutation group on its entries and the finite stabilizer of a nonconstant cross-ratio. For the latter, translations must permute a finite nonempty fibre. Over the local pair a generically constant normalized list comes from the base because $L\cap V=O$ and its required differences are units. Hence the ordinary $\Delta$-coinvariants compute the derived ones, by the induced-module calculation on the signed orbits. Specialization may send a whole list to zero in the relative quotient.

This yields a map on fourth homology of ordinary translation coinvariants to $H_4(R_{h\Delta})$. On the two field bases use the projected edge of [FAMILY-QUOTIENT §5](FAMILY-QUOTIENT.md#5-the-projected-edge). Its proof works verbatim on the target $R$ by using (2) there and omitting the extra vertex quotient in degree one. In more detail, the bounds in [§4](FAMILY-QUOTIENT.md#4-positive-translation-homology) give exponents at most zero for the positive translation degrees on rows below four, also on the local pair. A polynomial in odd multiplication pullback, equal to one at eigenvalue $n$, moves total degree four to filtration zero. Apply one quarter of weight-two projection there. The possible incoming differentials have exponents at most zero, whereas multiplication pullback on the field target modulo constants has eigenvalue $n$. Thus this value is well-defined. Use the same polynomial at all three bases. This only uses multiplication on the target, so preservation of particular good-reduction lifts by a chosen inverse translation is unnecessary.

Over $k$ call the resulting map $\rho_P$, with values in $M=K_4^{(2)}(F)_{\mathbb Q}$. It kills the even part by inversion. On absolute projective cycles projected to the quotient it recovers the original class. Indeed the projective group maps onto absolute fourth list homology by the cone of step 2 since $H_3(P(F))=0$. On that group the adjoint calculation of [FAMILY-QUOTIENT §3](FAMILY-QUOTIENT.md#3-homology-of-the-target) gives exactly the factor four before division, and the constants contribute zero. In particular projecting to the odd translation quotient loses no absolute class.

**Variation rule.** Suppose a family on the parameter elliptic curve gives one generic cycle in this quotient with good local lifts as cycles at every point of an open set. Then $\rho_P$ of its evaluations is affine on that set, meaning a constant plus an additive map on elliptic points. Indeed the proof of [FAMILY-QUOTIENT §6](FAMILY-QUOTIENT.md#6-specialization-and-descent-from-the-tower) uses precisely the natural maps to the three targets just constructed. Its finite-level weight-two representative lifts globally by unramifiedness on the parameter curve. The local filtration-zero representatives specialize to its evaluations, since parameter constants specialize through $K_4(k)_{\mathbb Q}=0$. Evaluation of the global lift is affine by the projection formula on divisor classes. Its additive part kills the finite kernel at the chosen tower level and descends. No section of the ordinary translation quotient is being assumed.

## 2. Low lines

Normalize a stable rank-two bundle $B_0$ of degree one to determinant $\mathcal O_X(0)$ by twisting. Such a normalized stable bundle is unique. Riemann–Roch supplies a nowhere-vanishing section by stability. Its extension by the determinant is nonsplit, and the extension space is one-dimensional. Conversely a nonsplit extension is stable, since any positive-degree subline would split it. For each degree-zero line $L$ there is exactly one subline of that class. Indeed $H^1(B_0\otimes L^{-1})=0$ by duality and stability, so Riemann–Roch gives one section and stability ensures saturation.

Index these lines by $u\in X(k)=\operatorname{Pic}^0(X)$. They vary algebraically in $u$ by the Poincaré line bundle and cohomology and base change, since the two cohomology dimensions above are constant. The contact of distinct $u,v$ is the single point of class $\det B_0\otimes L_u^{-1}\otimes L_v^{-1}$ in degree one. Thus three distinct low lines never meet at one fibre. Every quadruple has degree two.

In the odd translation quotient **each quadruple of degree two is zero**. Its cross-ratio is the map of a complete degree-two system, so its fibres have common elliptic sum $s$. It is fixed by $p\mapsto s-p$. Equality of ordered cross-ratios means equality of ordered lists up to projectivity. This reflection acts by minus one in the quotient. Constant lists disappear already in the relative complex. The same reflection works over the parameter field and vertical ring for our low lines. The sum is defined over the parameter field and extends by properness. The projectivity identifying triples is over the ring since reductions are distinct as generic directions on the special curve. Equality of the fourth point follows from the fraction field.

Thus an ordered list of five distinct low lines, projected to the odd part, is a cycle in that quotient. Write its value as
$$
                       f(u_1,\ldots,u_5)\in M.
$$
Vary any one entry on $X$ away from the other four. The algebraic family gives good lifts at all these parameters, using a frame at the generic point of the special curve. The reflection calculation makes each face zero in the local quotient. The variation rule gives separate affinity. The function is alternating and odd under simultaneous negation, since inversion preserves the normalized stable bundle and inverts the five line classes. It is invariant under every simultaneous shift. Indeed pullback by translation by $t$ changes the determinant by the degree-zero class $-t$, fixes degree-zero classes and is corrected by twisting by any $v$ with $2v=t$. Uniqueness of the normalized bundle then translates all five parameters by $v$.

## 3. Vanishing on degree two

Separate affinity off the diagonals extends $f$ uniquely to a multilinear function on five copies of
$$
                 U=\mathbb Q\oplus (X(k)\otimes\mathbb Q)
$$
by sending $u$ to $(1,\bar u)$. Here is one justification. For a tensor of five vectors choose finite expressions by such generators with disjoint supports in different slots. This is possible avoiding any finite set, since $[u]=2[u+a]-[u+2a]$ in $U$ for suitable $a$, with brackets denoting the displayed generators. Replacing one expression by another avoiding all four other supports preserves the value by affinity. To compare two sets of choices pass through a third with supports avoiding both sets. This also proves multilinearity, by choosing common supports for the unchanged slots. Alternation and the symmetry identities extend by uniqueness.

Terms with at least two copies of the constant basis vector vanish by alternation. Terms with one such copy vanish by oddness, since negating the four other vectors preserves them. For the remaining term apply shift invariance to one constant basis vector and four vectors with first coordinate zero. The shift adds $(0,\bar v)$ to the former and fixes the latter. Subtraction kills the entire five-linear term. Hence $f=0$.

By [degree descent §5](DEGREE-DESCENT.md#5-descent-cost-and-the-remaining-equation), the only other nonconstant degree-two possibility consists of four constants and a degree-two map. The whole list is fixed by the reflection of this map and has zero odd projection. Consequently every actual cycle of degree at most two has zero value, by §1. This gives existence of a filling in the full projective complex under the stated comparisons. It gives no degree bound for that filling.

## 4. A single kernel still to test

Use the ordinary translation quotient of §1 followed by odd projection. Let $U_4$ be the rational space on ordered four-tuples of distinct low lines with a chosen height-$3/2$ line $y$ in $B_0$, alternating in the lows. Send a generator to its projected five-list, with $y$ last. Let $J$ take the four signed cubic rows of [degree descent §5](DEGREE-DESCENT.md#5-descent-cost-and-the-remaining-equation), dropping the ones with a common zero. Collect ordered cross-ratios with the list signs, translations and odd projection. All lower faces vanish in this quotient. The rule therefore gives a map
$$
                 \ker J\longrightarrow M,\qquad
                 c\longmapsto\rho_P([c]).
$$
It is onto. Start from any absolute cycle, perform degree descent, and project. The lower five-lists have zero value individually by §§2–3. The cubic terms are of the stated form after twisting, and their signed rows cancel. Conversely every element in the displayed image belongs to $M$ by construction.

**Open.** Show this map is zero. A sufficient condition is generation of the projected cycles by six-boundaries and the low lists of §3. Matching just the two-point parts $D_i$ of the fibre divisors does not check $J$. Their third points, the order and all shared rows matter. Neither the finite box ranks nor the small-support bar theorem addresses this unrestricted kernel.
