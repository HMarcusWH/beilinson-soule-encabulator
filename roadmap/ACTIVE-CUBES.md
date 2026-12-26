# Elliptic fillings by additive flags in rank six

26 December 2026 · Research proof for review · [Additive test](ADDITIVE-FLAGS.md) · [Puncture transfer](PUNCTURE-TRANSFER.md) · [Replay](active_cubes.py)

Use the elliptic setup of [PUNCTURE-TRANSFER §5](PUNCTURE-TRANSFER.md#5-using-the-same-primitive-on-both-sides). In particular $E/\overline{\mathbb Q}$ has a point $O$, $u$ is a weight-two primitive in degree four and $z$ is its rank-five orbit cycle. The comparison uses [KRS, Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102). Use rational chains throughout.

**Result.** There is a fixed four-cycle $b$ of actual additive flags through rank five with the following properties.

- In the full additive complex $\mathcal D$, $b$ is homologous to $a_5 z$. In particular if $b$ bounds, then $u=0$.
- At every sufficiently good place $v$ of a fixed number field, $b_v$ bounds through rank six at cost $O_z(q_v^4)$, where $q_v$ is the residue field size. We count indecomposable five-dimensional diagrams in the geometric fibre.
- For the two sets of rows in §4 the same upper bound holds. If $b$ does not bound through rank six, their minimum support is at least $c_b\log\log p$ for all sufficiently large residue characteristics $p$.

The comparison from $a_5 z$ to $b$ may have higher rank. This is a sufficient test on a new representative of the same class in $\mathcal D$. It does not bound the cost in the **ordinary** rank-six building.

## 1. Comparing the block maps

Use the notation $I,J_l,P,Z$ of [the fixed comparison](PUNCTURE-TRANSFER.md#5-using-the-same-primitive-on-both-sides), with $m\ge5$ punctures. In the ordinary transfer to rank $N=4m+1$ each small simplex from a $d$-cube under $J_l$ has $d$ successive type increments of $l$, with $l=1$ or $2$. Indeed an edge in a tree gives a single block of that dimension, including at $O$. For $1\le d\le5$ the remaining cyclic gap is $N-ld>2$. Thus the two supports are disjoint by vertex types, even forgetting orientations. One cannot cancel a term from the first family with a term from the second in this basis.

Instead keep the transferred lattice tuples **before** reduction modulo homotheties and add them in [the complex of actual diagrams](ADDITIVE-FLAGS.md#1-adding-actual-lattice-diagrams). Call this map $\Phi_{r,S}$, with the height parameter $H$ common to the ranks used. It is a chain map on the slope cut by [the same face isomorphisms](PUNCTURE-TRANSFER.md#2-restriction-to-faces), now using the decreasing order in every small simplex. In positive degrees
$$
          \Phi_{5,S} I=a_5,\qquad
          \Phi_{5,S} J_l=l\Phi_{2,S}.                              \tag{1}
$$
In the second identity choose the quotient splittings and fibre coordinates as identical copies on the $l$ repeated blocks. For each active edge away from $O$ there is one moving height, on $l$ slots simultaneously. The conditions on the core and those slots are a direct sum of $l$ identical conditions. At an inactive point of index one the repeated core has index $l$, with $l$ fixed low slots. All other unused slots and the padding lines are constant diagrams. They disappear in positive normalized degree. The triangulations and signs for the moving coordinates coincide. The first identity follows by the same removal of constant lines. In particular $2J_1-\frac12 J_2$ becomes a single copy after transfer.

## 2. Making every cube use the specified point

Work on the product of the $m$ trees modulo the special linear group over the ring off $S$, first over the algebraically closed constants and later over a finite residue field. Put $O$ first in the product orientation. Write $c_{0,j}$ for the part of a $j$-chain with a vertex at $O$. The other part uses an edge there.

There is a projection $\pi$ onto the cellular chains of the ordinary $(m-1)$-cube. On $c_{0,j}$ keep the types at all the other vertices and the other edge directions. On the part using an edge at $O$ put zero. The endpoints of that edge have the same projection, so this is a chain map. Fix a type-zero vertex at $O$ and one oriented edge from type zero to type one in each other factor. Their product gives a section $\alpha$.

Each orbit with a vertex at $O$ has a representative with the prescribed product face outside $O$. Indeed the special linear group projects densely onto the other factors' local special linear groups by [simultaneous approximation](TREE-BOUNDS.md#12-harmonic-cochains) using poles at $O$. This argument works over either field. The local groups are transitive on each type of vertex and on the oriented edges. Choose a path in the tree at $O$ from the fixed vertex to the resulting vertex, times that prescribed product face. The resulting linear operator $h$ on the vertex part satisfies
$$
                     \partial_O h=1-\alpha\pi.                     \tag{2}
$$
Here $\partial_O$ takes just the two faces at $O$. The other faces of $h$ still use an edge there. The choices of paths need not commute with the other faces.

For the absolute four-cycle $Z$ choose $V$ with $\partial V=\pi Z$ in the contractible cube. Then
$$
 W=h Z_{0,4}+\alpha V,\qquad Z'=Z-\partial W
$$
give a homologous cycle using an edge at $O$ in every term. Replace $P$ by $P'=P+(2J_1-\tfrac12J_2)W$, so
$$
              \partial P'=Iz-(2J_1-\tfrac12J_2)Z'.                \tag{3}
$$
All choices so far are fixed in characteristic zero and spread out after a finite extension and exclusion of finitely many places.

At a good place take an absolute five-chain $U$ filling $Z'_v$ in a fixed height cut as in [PUNCTURE-TRANSFER §4](PUNCTURE-TRANSFER.md#4-an-absolute-bound-on-the-trees). Now $\partial\pi U=\pi Z'_v=0$. Thus
$$
                   U'=U-\alpha\pi U-\partial h U_{0,5}             \tag{4}
$$
still fills $Z'_v$ and uses an edge at $O$ in every term. The signs in (2)–(4) use the vertical edge first.

**Uniform height for the paths.** Fix one corner of each prescribed face outside $O$ and measure the geometric height $2\deg L-\deg D$ of a maximizing subline there. The endpoints of all the required paths have bounded heights, by the cut on $U$ and the fixed section. Take a threshold exceeding those bounds and $2m+2$. Among paths in the quotient by the stabilizer of the prescribed face choose one of shortest length with the requisite endpoints. It may be lifted successively to the tree by adjusting each edge by that stabilizer. The final lift need only represent the desired orbit.

If its largest height exceeds the threshold, take a vertex of that height. Both incident path edges decrease height by one when viewed from that vertex, since the high maximizing line is unique and persists along an edge. Write $D=L\oplus M$ at the chosen corner as in the height-cut proof. The determinant-one shears by
$$
             H^0\big(LM^{-1}(-\textstyle\sum_{x\in S-\{O\}}x)\big)
$$
fix the entire prescribed face, since they are the identity on those fibres. They realize arbitrary values at $O$ by vanishing of $H^1(LM^{-1}(-\sum_{x\in S}x))$ on the elliptic curve. They are therefore transitive on the descending edges, which correspond to lines transverse to $L$. The two edges are a backtrack in the quotient, contradicting minimality. At any other corner the height differs by at most $m$. This proves the required uniform bound.

The number of horizontal cells in a path need not be estimated. In the enlarged fixed cut there are still $O_z(q_v^4)$ four-cube orbits by the [absolute row count](PUNCTURE-TRANSFER.md#4-an-absolute-bound-on-the-trees). Select independent boundary columns among the five-cubes of (4), solving again over $\mathbb Q$. This keeps the boundary and the condition at $O$ while giving at most $O_z(q_v^4)$ terms. Denote the resulting chain by $U''_v$.

## 3. The ranks and the remaining coefficients

Take $H$ large enough for (3), all its good reductions and the fixed cut of §2. This is possible by [the slope estimates](PUNCTURE-TRANSFER.md#6-the-upper-bound-and-its-limit). Put
$$
                        b=\Phi_{2,S}Z' .
$$
By (1) and (3), $\partial\Phi_{5,S}P'=a_5 z-b$. A $d$-cube using $O$ has only $d-1$ moving auxiliary lines. After discarding the inactive lines each term has rank at most $d+1$, even before splitting the remaining diagram. Hence $b$ lies in $\mathcal D_{\le5}$. Make its finitely many decompositions over a number field extension and spread them out. Geometric indecomposability persists after shrinking by constructibility, as in §4. In the geometric residue field
$$
                   \partial\Phi_{2,S}U''_v=b_v .
$$
The filling lies in $\mathcal D_{\le6}$. Each cube uses at most $120(2H)^4$ staircase simplices. Each has at most one summand of rank at least five, the minimum contributing to normalized degree five. This proves the claimed upper bound.

There is an alternative description of the variable columns. For each fixed four-dimensional face outside $O$ up to type and orbit, take the graph of the tree at $O$ modulo its stabilizer. The part of $U''_v$ over this face is a finite **graph cycle**. Indeed its two endpoint terms are exactly its contribution to $\partial_O U''_v$, which vanishes because $Z'_v$ uses $O$ throughout. This argument also applies to $Z'$ itself over faces of dimension three. The identification with the graph uses transitivity as in §2. The remaining differential is minus the signed sum of the maps on graphs from dropping one of the other edges, with the change of representative made on the whole graph. Different choices differ by the target stabilizer. In particular any one graph cycle over a four-face yields a combination of rank-six columns whose first rows vanish because its remaining boundary comes from cubes using $O$ in dimension four and hence has rank at most five.

More precisely the relative chain complex modulo the section $\alpha$ has only these graph cycles left after taking the differential in the $O$ direction. The graph at each prescribed face is connected and its vertex homology is removed by the section. Filtering by horizontal dimension leaves just the row of graph cycles, with the differential just described. This also follows directly from (2)–(4) for a cycle and a proposed filling in any positive degree. Thus a constructive way to improve the bound is to solve one system of horizontal equations among graph cycles. The equations for **different** four-faces must allow cancellations on their common three-faces.

## 4. Counting only the two sets of rows

For a cycle $b$ through rank five use the matrix of [ADDITIVE-FLAGS §4](ADDITIVE-FLAGS.md#4-the-matrix), now allowing **all** affine projective modules in rank six as well. Choose the type order separately using the degree of the bundle modulo its rank, with normalization $-r<\deg B\le0$. For a free affine module this is the determinant-valuation convention. The second target is the projection of $b$ to indecomposable reduced chambers of rank five, retaining the module and orientation. The first target is zero.

**Equivalence.** The two equations have a finite solution exactly when $b$ bounds in $\mathcal D_{\le6}$. If there is a filling, project it to the rank-six quotient $\mathcal G_6$. This gives a relative cycle. By [ADDITIVE-FLAGS (3)](ADDITIVE-FLAGS.md#3-the-last-two-ranks) reduce it to chamber chains, then lift by the normalized section. Its class in $\mathcal G_6$ is unchanged. The connecting homomorphism to $H_4(\mathcal D_{\le5})$ therefore gives $[b]$. Projecting this equality by (4) of that reference gives exactly the second equation. The first equation holds by the cycle condition. The reduction uses at most one chamber per original term. Conversely take the normalized lift of a solution. Its boundary is through rank five and agrees with $b$ on the injective projection (4) there. Their difference bounds through rank five. This proves the equivalence and transfers the upper bound of §3 to the number of columns.

**Spreading small solutions.** Indecomposable chambers of rank $r$ on any affine module have width at most $(r-1)\max(1,2g-1)$ at every vertex, by [the gap and fibre shear argument](LATTICE-INTERVALS.md#3-a-replacement-in-bounded-width) starting the periodic flag at that vertex. Thus in rank six on $E$ the width bound is five. The normalized degrees are bounded as well. One may use the [fixed charts](COFINAL-FILLINGS.md#2-a-fixed-collection-of-charts) without a restriction on the determinant. For free columns impose the determinant restriction there with the degree convention above.

Here are details on the extra tests that these charts require.

- Indecomposability of a diagram is constructible. Its complement asks for a compatible idempotent on the bundles with rank strictly between zero and the total rank. On a finite stratification the Hom spaces are given by vector bundles by cohomology and base change. Compatibility and idempotence are polynomial, and the rank condition can be read on one fibre. Take the image by constructibility.
- For each panel one can prescribe the ranks and step dimensions of its indecomposable summands, with repetitions allowed. Ask for the simultaneous direct-sum isomorphism and the preceding tests on each summand. All summands have bounded slopes because they are direct summands at every vertex. There are finitely many degree and step possibilities. To compare the second rows, normalize the retained summand vertex by vertex, keep the permutation sign and compare bundles with the resulting flags. This also tests the affine module, without a prior enumeration of its possible determinants.
- All these conditions involve a bounded number of objects at a time. They therefore give fixed finite charts with fixed constructible relations over a localization of the base. For any proposed partition of the signed rows with the target, require isomorphism to the first occurrence in each block. Extra coincidences just merge balanced blocks. Solve the rational coefficient equations for the partition independently of the geometric fibre.

With $s$ columns each resulting system has $O_b(s+1)$ variables and equations of bounded degrees and coefficient heights after replacing inequations by inverse variables. If there is no solution in characteristic zero, the [one-system arithmetic estimate](COFINAL-FILLINGS.md#4-the-exceptional-set), with no transcendental parameters, gives for **each** system a nonzero integer of logarithmic height at most $\exp(C_b(s+1))$ divisible by every residue characteristic where that system has a solution. This is uniform in the partition. There is no need to multiply the integers to bound the size of one prime. Thus $\log p\le\exp(C_b(s+1))$ whenever such a filling exists. This proves the lower estimate. A fixed characteristic-zero solution, on the other hand, spreads with bounded cost at all sufficiently good places.

In particular an $o(\log\log p)$ upper estimate on these same two sets of rows along infinitely many residue characteristics implies $u=0$ by [additive detection](ADDITIVE-FLAGS.md#2-why-a-boundary-still-detects-the-primitive). The polynomial estimate in §3 is insufficient. We have not deduced that $u=0$ forces an arbitrary choice of $b$ to bound through rank six.

The same small-solution argument applies to the free-module two-row test of [ADDITIVE-FLAGS §4](ADDITIVE-FLAGS.md#4-the-matrix) in each fixed degree and genus over the [model of COFINAL-FILLINGS §1](COFINAL-FILLINGS.md#1-the-model-and-finite-fibres). Impose the free affine determinant in the column charts. A stable primitive input that spreads with its comparison to the stabilized orbit gives solvability on the finite geometric fibres by ordinary filling there. In fact one only needs the original orbit cycle to spread, by the finite-fibre argument in that reference. The same partition count $\exp(O(s\log(s+2)))$ and one-system estimate apply. Thus the [density and cofinal alternatives](COFINAL-FILLINGS.md#4-the-exceptional-set) hold with support measured on indecomposable columns alone. This extension uses the free-module input of the universal test. It makes no rank-two comparison in other weights.

## 5. Replay

Run from the root

    python3 -IB roadmap/active_cubes.py --engine ../Riemann-Encabulator-2

The [script](active_cubes.py) checks (2)–(4) on a four-edge circuit times a six-cube, including the cancellation on a shared face, a nonzero section term and a wrong sign. It obtains 84 active boundary terms and 12 active filling terms. It tests the disjoint type sets at ranks 21, 25 and 29. The cyclic double-step rule has 636 omission and line-position cases in ranks 4 through 12, including the orientation across the wrap. A decomposable chamber contributes zero to the lower rows.

On a unit five-cube the 120 signed simplices give 240 exterior and 240 cancelled interior facets. Encabulator B9 checks that the exterior cycle space has dimension one and is covered, then detects a missing simplex. B10 reassembles the 480 interior incidences and rejects a reversed sign. These checks cover combinatorial identities. The height bound and primitive comparison use the arguments above.
