# Finite-field fillings with a fixed set of marks

26 December 2026 · Research proof for review · [Rank-two presentation](TREES.md) · [Rank-six estimates](FILLINGS.md)

**Claim.** Fix a four-cycle $z$ in the [simple cubical presentation](TREES.md) of an elliptic curve over $\overline{\mathbb Q}$. After increasing its number field of definition there is a fixed finite set $S$ of rational marks such that for every sufficiently good reduction the geometric cycle $z_v$ bounds a rational combination of at most
$$
 O_z(q_v^4)
$$
simple five-cubes, using only marks in the reduction of $S$. Here $q_v$ is the size of the residue field in that fixed number field. This counts **rank-two cubes**. A comparison on homology gives no bound of this size on rank-six chains.

**New comparison.** [Puncture transfer](PUNCTURE-TRANSFER.md) proves the same polynomial order for a one-place filling of the projected elliptic orbit at a larger fixed rank. Its chain construction starts from an absolute tree filling and controls nonsimple rows as well.

## 1. A finite constant field lemma

Let $E/\mathbb F_q$ have a nonempty set $S$ of $m$ distinct rational points. Use $R=\mathcal O(E-S)$, $F=\mathbb F_q(E)$, $\Gamma=\mathrm{SL}_2(R)$ and $X=\prod_{x\in S}\mathcal T_x$ for the product of its $m$ lattice trees of valency $q+1$. The action preserves types and factors. We show
$$
 H^j(\Gamma\backslash X,\mathbb R)=0\qquad (0<j<m).
 \tag{1}
$$
In this formula the quotient has the ordinary cellular cochains of cube orbits. We give details, since vanishing in the limit over all sets of places would not by itself control the marks.

### 1.1 Bounded representatives

Give each cube orbit mass $1/|\Gamma_\sigma|$ where $\Gamma_\sigma$ fixes a lift. Stabilizers are finite by the bundle description of [TREES §1](TREES.md#1-the-chains-and-signs), since all entries of a vertex stabilizer preserve an actual lattice at each place. The quotient has finite mass and every ordinary cohomology class has a bounded representative.

Here is the geometry behind both assertions. Use standard lattices off $S$. At a vertex choose the determinants at $S$ to have exponents zero or one, so only finitely many determinant divisors occur. Passing from isomorphism of these bundles to $\Gamma$-equivalence costs at most $q-1$ choices, since the isomorphism matrix has constant determinant and preserves the off-$S$ lattices. Define height by the maximum of $2\deg L-\deg D$ over rational saturated lines in the bundle $D$. It changes by at most one along each edge by saturating after an elementary modification. For any fixed upper bound on height there are only finitely many vertex orbits. Indeed a sufficiently large fixed twist has a nonzero section by Riemann–Roch. Saturating it and untwisting gives a line of bounded below degree, bounded above by the height condition. In the resulting finite degree ranges there are finitely many line bundles over the finite field and finitely many extension classes for each pair.

A positive height $h$ determines a unique line, since for two distinct lines the sum of their degrees is at most $\deg D$. In high cubes this is the same generic line at all corners. In fact its weight changes by one in each direction and remains positive throughout any cube whose initial height exceeds $m$. There are finitely many orbits of such generic lines. Each can be followed down to a fixed positive height by modifying transversely at any place in $S$ while its weight remains positive. Thus each is represented among the maximizing lines at vertices of a fixed height.

Fix one such generic line and write $\ell$ for its saturation off $S$. The off-$S$ module splits as $\ell\oplus n$ for an invertible module $n$, by projectivity. Trivialize both generic lines. Split vertices are parametrized by $\mathbb Z^S$ giving the differences of their local lattice exponents. Choose signs and an origin so that the weight is a constant plus the sum of those coordinates. For an arbitrary lattice the same coordinates are obtained from its intersection with the line and its image in the quotient. Restrict to cubes all of whose corners have height at least $H>m+2$ with this maximizing line. The following gives precisely the corresponding cubical half-space modulo translations.

- Each vertex splits by vanishing of $H^1(LM^{-1})$, where $L$ is the high line and $M$ the quotient. Each cube can also be made split by a single shear. At its initial vertex the transverse flags prescribe values for a section of $LM^{-1}$ at at most $m$ points. Evaluation is onto since the remaining degree is positive. Both choices of splitting off $S$ differ by a determinant-one shear over $R$.
- The stabilizer of the generic line acts on the coordinates by translations from $\Lambda=2\,\operatorname{div}_S R^\times$, up to the overall choice of sign. Indeed it scales $\ell,n$ on associated gradeds by a unit and its inverse. Each translation lifts by the split diagonal. Thus two split cells with the same coordinate cell modulo these translations agree in the quotient. Forgetting a direction agrees with taking the corresponding grid face.
- The lattice $\Lambda$ has finite index in the integer vectors of sum zero since the degree-zero divisor class group over the finite field is finite. Each height therefore has a bounded number of orbits. A vertex at height $h>0$ has at least $q^h$ stabilizing shears by Riemann–Roch. Summing masses over vertices converges. For each fixed dimension the mass of incident cells is bounded by a fixed multiple of the vertex mass by orbit-stabilizer and local finiteness.

Outside a finite collection of cells we have therefore described disjoint ends. Each is the cubical subcomplex of a half-space with vertices above the height threshold, modulo $\Lambda$. It has the cohomology of the torus of translations. To see this on the cover, increasing any one coordinate preserves the subcomplex, as can be checked by the coordinatewise floor of a point. Every compact subset can be contracted by moving to a common coordinatewise upper bound along straight segments. Thus the cover is acyclic and the free translation action computes lattice cohomology. The constant coordinate one-cochains represent the coordinate homomorphisms on $\Lambda$ and span its real dual. Their cup products are bounded and span all degrees by the exterior algebra description for a free abelian group. On each end change the restriction of any cocycle to such a bounded representative by a coboundary. Extend the correcting cochain by zero outside those end cells. Only finitely many remaining cell orbits are involved. This proves both assertions.

### 1.2 Harmonic cochains

Complete the finite cochains for the squared norm given by sum of squares with the masses above. Write $d_i$ for the part of the cubical differential inserting direction $i$ with the usual sign. The adjoint $d_i^*$ is the signed sum over the actual incident edges of the lifted tree at that vertex. Indeed a coface orbit through a chosen lift of a face contributes with multiplicity $|\Gamma_{\text{face}}|/|\Gamma_{\text{coface}}|$ for each such incidence. The two endpoints have different types. These operators are bounded by Cauchy–Schwarz and the uniform valencies. Operations on different tree coordinates commute before the cubical signs. In particular
$$
 dd^*+d^*d=\sum_i(d_i d_i^*+d_i^*d_i).
$$
All these identities may be checked on the invariant lifted functions on cubes of the product.

A harmonic cochain is therefore killed separately by each $d_i,d_i^*$. Split by the subset of edge coordinates. For a fixed $i$ the map on these subsets sending one without $i$ to its union with $i$ is injective, so each component separately has these zero differentials. Fix a component of degree $0<j<m$. A missing direction $i$ makes the component independent of that vertex by $d_i=0$ and connectedness of the tree.

The projection of $\Gamma$ to the product of the other local $\mathrm{SL}_2$ groups is dense. Indeed $R$ approximates arbitrary Laurent series simultaneously to any prescribed finite precision at those places by allowing sufficiently large poles at $i$. Use the exact sequence imposing the local jets with vanishing $H^1$ after that twist, allowing the prescribed pole orders at the other places. Apply this to upper and lower elementary matrices, which generate the special linear group over a field. Invariance of a function on discrete cells passes to the closure since stabilizers of cells are open. Consequently the component takes the same value on all incident edges of any occupied factor when oriented from type zero to type one. For example, the vertex stabilizer acts on its neighbors through a transitive $\mathrm{SL}_2(\mathbb F_q)$ action in an adapted basis. The equation $d_i^*=0$ now used with **an occupied index** is a signed sum of $q+1$ identical terms and forces the component to vanish.

A bounded cocycle belongs to the Hilbert space by finite mass. In the closed kernel of $d$, the orthogonal complement of the closure of the previous image is precisely the harmonic subspace. Thus every such cocycle is a norm limit of coboundaries. Evaluation on a finite cellular cycle is continuous because each involved cell has positive mass. Every pairing is zero, proving (1) by ordinary linear duality. In particular every rational cycle of degree $0<j<m$ bounds over $\mathbb Q$, by extension of scalars. The proof does not identify reduced square-integrable cohomology with ordinary cohomology without the bounded representative argument.

## 2. Passing from one characteristic-zero input to the lemma

By [TREES §§2–4](TREES.md#2-determinants-and-stabilizers), a four-cycle $z$ in the simple quotient is homologous there to the cellular projection of a finite group cycle in $\mathrm{SL}_2(k(E))$, with $k=\overline{\mathbb Q}$. Indeed the central kernel of the map onto $\mathrm{PSL}_2$ is finite and the subsequent determinant quotient is locally finite. Thus the rational homology surjects onto that of $\mathrm{PGL}_2$. Include the finite five-chain witnessing the comparison to $z$ in the data.

Choose $S$ containing the poles of all matrix entries in the bar cycle and their inverses, and enlarge it to have at least five elements. The cellular projection can be made inside the corresponding finite product of trees. On homogeneous bar generators choose a vertex for the initial image, then successively choose finite cellular fillings of the images of their boundaries. Work equivariantly on free generators, as in [FINITE-ORBIT](FINITE-ORBIT.md). The acyclic product guarantees existence and comparison from a free resolution gives the desired projection. Include the marks of the five-chain in $S$, enlarging it again if needed. Enlarging the product by standard vertices leaves all earlier chains intact.

All these data are finite. Over a sufficiently large number field the points of $S$ are rational. Outside finitely many places the group identities, the incidences of actual lattices and the signed identities of their orbit images persist. For actual lattices one only needs finite jets after bounding their exponents, and for the orbit identifications use [TREES §6](TREES.md#6-finite-reductions). The chosen cellular chain before discarding nonsimple cells therefore specializes to an **absolute** four-cycle in the quotient of the finite product by $\mathrm{SL}_2(\mathcal O(E_v-S_v))$ over the finite residue field. Apply (1), then map its filling to the geometric simple quotient and add the comparison chain. This gives a filling of $z_v$ with every mark in $S_v$.

## 3. Count only the equations

The simple four-cubes obtained from rational cells with marks in $S_v$ have at most
$$
 4\binom{|S|}{4}(q_v+1)^4
$$
geometric orbit classes for residue characteristic different from two. In fact each has an odd stable corner by [TREES §5](TREES.md#5-a-single-bundle-in-genus-one). Choosing a subset of the four marks to reverse is defined over the residue field, so the resulting flagged bundle is rational. Over the algebraic closure normalize to the unique stable bundle of determinant $\mathcal O(O)$, defined over the residue field by its nonsplit extension. Under Frobenius the normalized tuple of flags agrees with the original up to twisting by one of the four geometric two-torsion lines. For each of these four choices, the isomorphism after twisting is unique projectively. On every marked fibre this gives a projective transformation $g$ and an equation $\operatorname{Fr}_{q_v}(\ell)=g\ell$ for a projective line coordinate. The homogeneous polynomial obtained by cross multiplication is nonzero of degree $q_v+1$, giving at most $q_v+1$ possibilities. For a fixed set of marks use one ordering and orient at that stable corner. The tuple then specifies the original geometric cell up to sign.

Thin the columns of the projected filling plus comparison chain to a linearly independent subset spanning the prescribed boundary. This only uses rows from the counted four-cubes. Thus the stated estimate follows. For an odd input one can apply $(1-\iota)/2$ to the filling at a cost of at most a factor two, including inverse marks in $S$ at the start.

By [TREES §6](TREES.md#6-finite-reductions), a bound $o(\log\log p)$ on the number of simple five-cubes along an infinite sequence would give the characteristic-zero conclusion. The polynomial estimate above does not achieve this. The corresponding rank-six criterion is equivalent for a fixed primitive class by [ORBIT §5](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) and [FINITE-ORBIT](FINITE-ORBIT.md), without a quantitative transfer between the two sizes.
