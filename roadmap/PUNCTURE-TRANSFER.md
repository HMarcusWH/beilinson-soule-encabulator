# Sending several punctures to one with bounded cost

26 December 2026 · Research proof for review · [Tree estimate](TREE-BOUNDS.md) · [One-place estimates](FILLINGS.md) · [Replay](puncture_transfer.py)

Use rational chains. For a smooth connected projective curve $C$ over an algebraically closed field let $Y_r$ denote the quotient of the reduced building at $O$ by $\mathrm{GL}_r(k[C-O])$. Write $Y_{r,S}$ for the ordinary quotient of the product of the reduced buildings at the $m$ points of $S\ni O$ by
$$
 \Gamma_{r,S}=\{g\in\mathrm{GL}_r(k[C-S]):\det(g)\in k^\times\}.
$$
The groups preserve vertex types in every factor. We keep the product cell structure, with its product orientations. There is also a map of orbit chains from the quotient by $\mathrm{SL}_r(k[C-S])$.

**Chain theorem.** On any fixed range of vertex slopes there is a chain map
$$
             Y_{r,S}\longrightarrow Y_{1+(r-1)m}                  \tag{1}
$$
on the corresponding subcomplex, with uniformly bounded support per cell in every fixed degree. On the axis with standard vertices outside $O$ it is ordinary stabilization with a fixed choice of lattice on the added block. This holds in every characteristic. Sections 1–3 give the construction, including the faces that combine steps of a flag.

**Quantitative application.** Let $E/\overline{\mathbb Q}$ be elliptic. Take the orbit cycle $z$ in rank five of any group input after the two projections of [EXTERIOR-MAPS §3](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers), or of a lift of a pure weight-two primitive. There is a fixed $m\ge5$, a number field of definition and a fixed rank
$$
                       N=4m+1
$$
such that for all sufficiently good places $v$ the **ordinary stabilization of this same cycle** in $Y_N$ over the algebraic closure of the residue field bounds at cost
$$
                  b_N(z_v)=O_z(q_v^4),                             \tag{2}
$$
where $q_v$ is the residue field size. We count five-simplices. The implicit constant and the field may use the chosen lift and a finite comparison. This result uses [KRS Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102) through the rank-two comparison. It gives no estimate of this size in rank six. The [cofinal test](LATTICE-INTERVALS.md#4-cofinal-estimates-in-arbitrary-stable-size) works also in rank $N$. The gap to the required sublogarithmic estimate remains.

## 1. The auxiliary lines

Order the places with $O$ first. At each place normalize actual lattices by determinant valuation in $[0,r-1]$ in the given generic frame. These indices are the negatives of the local degree contributions. Orient each simplex by increasing index. Its lattices are nested in decreasing order with the smallest containing the uniformizer multiple of the largest. Indeed this holds first for a periodic chain, and normalization selects one period starting at index zero.

Each product vertex glues a rank-$r$ bundle $D$ with a frame off $S$. We require all slopes at all vertices of the cells used to lie in $[-B,B]$. At every $x\ne O$ in $S$ reserve $r-1$ auxiliary lines numbered $1,\ldots,r-1$. At an isolated local vertex of index $i$ use
$$
  \mathcal O(x-HO)\quad (j\le i),\qquad
  \mathcal O(HO)\quad (j>i)                                      \tag{3}
$$
for the line in slot $j$, with an integer $H>B+2g+m+2$, where $g$ is the genus. The sum with $D$ now has trivial determinant off $O$, so is free there by the Dedekind classification. A simultaneous trivialization off $O$ gives lattices in the target. Any two such trivializations differ by a single element of the target group, since the only units off one point are constants.

For a positive-dimensional simplex at $x$ use the indices
$$
                i_0<i_1<\cdots<i_a .
$$
Start with the bundle $D$ given by the first vertex in **each** factor. At $O$ keep the whole decreasing chain of its specified lattices. Put $W_x=D_{i_0,x}/D_{i_a,x}$, a quotient of the fibre at $x$. Its filtration by $D_{i_j,x}/D_{i_a,x}$ has successive quotients of dimensions $i_j-i_{j-1}$. Choose a splitting into blocks $W_{x,j}$ in that order. Later blocks span the successive subspaces. Slots through $i_0$ and after $i_a$ are fixed as in (3). The intervening slots use $\mathcal O(x)\otimes W_x$ away from $O$.

Couple the blocks to $D$ by taking the kernel of the simultaneous conditions
$$
           v\bmod D_{i_a,x}=w_x|_x \qquad(x\ne O,\ a>0).          \tag{4}
$$
Here $v$ is the core vector, $w_x$ is the auxiliary vector and we identify the one-dimensional fibre $\mathcal O(x)|_x$ with $k$. Each condition is a quotient onto a skyscraper of length $i_a-i_0$. Off $O$ the determinant of the kernel is trivial. Indeed at $x$ its divisor coefficient is $-i_0+i_0+(i_a-i_0)-(i_a-i_0)=0$. This computation includes the fixed slots through $i_0$. The kernel is locally free by torsion-freeness.

Use one integral height per block in
$$
             -H\le h_1\le\cdots\le h_a\le H.                      \tag{5}
$$
At $O$ take the indicated core lattice and on block $j$ the lattice of $\mathcal O(x+h_jO)\otimes W_{x,j}$. Thus decreasing a height by one shrinks that block by a uniformizer. These choices give a tuple of actual lattices for the one common module off $O$. Its orbit is independent of every chosen splitting. A change of basis preserving the filtration adds later components to earlier basis vectors. Since later heights are at least as large, the lattice is unchanged. The fibre identification in (4) can be changed by rescaling that auxiliary block system by a constant. These arguments apply to the entire tuple and commute with the action of $\Gamma_{r,S}$.

## 2. Restriction to faces

The parameter simplex (5) has ordered vertices with the first $j$ heights low and the others high, for $0\le j\le a$. They correspond to $i_j$. We check each codimension-one restriction on **all lattices of the face at once**.

- **Interior deletion.** Deleting $i_j$, $0<j<a$, imposes $h_j=h_{j+1}$. The merged block has exactly that lattice. Equation (4) already uses the whole quotient and is unchanged.
- **Delete the last vertex.** Here $h_a=H$. Let $D_{\max}$ be the original core with its largest lattice at $O$. Lift the last component of the quotient map at $x$ to a morphism $D_{\max}\to\mathcal O(x+HO)\otimes W_{x,a}$. The evaluation is onto by $H^1(D_{\max}^\vee(HO))=0$, by duality and the slope bound. Subtract this morphism from the last auxiliary component. It now has zero value at $x$, so contributes the free high slot block $\mathcal O(HO)\otimes W_{x,a}$. The other conditions are untouched. This same shear works for every smaller core lattice at $O$.
- **Delete the first vertex.** Here $h_1=-H$. Lift the inclusion of the first block in the quotient to a fibre map into $D|_x$. Realize it by a map
  $$
           \mathcal O(x-HO)\otimes W_{x,1}\longrightarrow D_{\min}
  $$
  zero at all the other active points away from $O$. Here $D_{\min}$ uses the smallest core lattice at $O$ and the original largest lattices elsewhere. For the evaluation at $x$ the required vanishing is
  $$
          H^1(D_{\min}(HO-2x-\textstyle\sum_{y\ne x,O}y))=0 ,
  $$
  with the sum over the other active points. This follows by the same slope bound since $D_{\min}$ is a vertex bundle. Subtract this map of the first auxiliary component from the core vector. The core now lies in the lattice of index $i_1$ at $x$ and its remaining quotient condition is precisely (4) with that smaller starting lattice. The first auxiliary block is free at the low height. The shear preserves all the conditions at other points and all the lattices at $O$ on this face.
- **Faces at $O$.** Only the list of core lattices changes. No condition away from $O$ uses the choice of starting lattice there.

In particular when $a=1$ the two endpoint rules give exactly (3). The same proof applies to partial flags skipping arbitrary indices. It is enough that each face agrees up to a common isomorphism for all its lattices. No compatible choice of lifts for the different faces is needed after passing to ordinary orbits.

## 3. Subdivision and cost

Give the $O$ factor of dimension $b$ the same ordered-simplex coordinates with just one interval from high to low. Its vertices are the specified core lattices. Subdivide every other factor using (5) at all integral heights. Inside unit boxes use monotone staircase simplices, one coordinate decreasing by one at each step from the upper corner to the lower. Retain the simplices in the ordered regions. Equal-coordinate walls are unions of faces, since inside any unit box the simplices order the fractional parts. Restriction to a wall gives exactly the staircase triangulation with those coordinates identified. This includes the product with the $O$ factor. Orient by the product order of the coordinates counting steps **down** from the high endpoint. The corners in §2 give the original simplex orientation by the unit triangular determinant. The sign of a maximal small simplex is the sign of its step permutation.

On a small simplex the lattice tuple is nested and its final lattice contains the uniformizer multiple of its first. This holds in the core by the original simplex at $O$, and in every added block by the unit-box condition. Use the resulting oriented simplex of the reduced building, sending repetitions to zero. This last operation is the simplicial chain map on the local triangulation, including when homothetic endpoints coincide. The face checks of §2 and cancellation of the interior facets prove the chain identity. In dimension $d=b+\sum a_x$ the number of small simplices is
$$
                  \frac{d!}{b!\prod a_x!}(2H)^{\sum a_x} .        \tag{6}
$$
This follows by volume in the step coordinates. In particular it is at most $d!(2H)^d$. This proves (1).

On the standard axis all slots are high, giving padding by $\mathcal O(HO)$. Padding by $\mathcal O$ gives the same map up to a bounded prism, by varying the common height in unit steps and using the product triangulation. We use the determinant-valuation normalization also on the axis. For a fixed orbit representative computed with any other convention one can instead include a fixed chain comparison from the free bar resolution, as in [ORBIT §5](ORBIT.md#5-the-precise-rank-for-the-elliptic-case).

## 4. An absolute bound on the trees

Work over a finite field $\mathbb F_q$ of odd order with an elliptic curve and $m\ge5$ rational places. Use the product of $m$ trees modulo the **special** linear group of size two over the ring off $S$, with the type and lattice conventions of §1. We need the absolute orbit chains, including the split and other nonsimple cells.

**Height cut.** Use the geometric height $h=\max_L(2\deg L-\deg D)$ over saturated sublines. A positive maximum is unique, so descends. For a fixed integer $J>2m+2$ restrict to cubes with all vertex heights at most $J$. Every finite four-cycle in this subcomplex bounds there.

Indeed it bounds in the full quotient by [TREE-BOUNDS §1](TREE-BOUNDS.md#1-a-finite-constant-field-lemma). At a vertex of height $h>J$ every incident cube has the same maximizing generic line throughout. Its weight changes by one in each direction and remains positive. Thus each cube meeting this high range has a unique highest corner. At the high vertex an incident edge decreases height exactly when the selected line is transverse to the maximizing line. This description uses a downward elementary modification as local representative of each neighbor, which may then be renormalized without changing the height.

Write $D=L\oplus M$ with $\deg L-\deg M=h$, split over the finite field by duality. The stabilizer contains determinant-one shears by $H^0(LM^{-1})$. These realize arbitrary values on the $m$ fibres by $h>m$. They are transitive on simultaneous transverse choices in any subset of the directions. Accordingly the relative chains on adding a height level $h>J$ are a direct sum over the high vertex orbits of the shifted **augmented simplex** on $S$. A descending $j$-cube gives its $j$ directions, and its faces through the top give ordinary deletion with a common sign when oriented away from the top. Faces opposite the top have strictly smaller height. The action preserves each factor and the two types there, so has no inversions. The relative chains are acyclic. Starting at the largest height in a finite filling, subtract boundaries to remove each higher level. This proves the assertion.

**Row count.** There are $O_{J,m}(q^4)$ four-cube orbits in this height cut, uniformly in the finite field and elliptic curve. To see this, fix the indices of an initial corner and four active points, using index zero on each active factor. There are finitely many choices depending only on $m$. The underlying rank-two bundle has fixed determinant. A tuple of four flags on it determines the cube. An isomorphism of such tuples gives a generic matrix regular and invertible off $S$, with determinant of valuation zero at each marked or unmarked point, thus constant. Passing from this equivalence to special linear equivalence costs at most two orbits, by scalar multiplication and the square classes of $\mathbb F_q^\times$.

Use [Atiyah's classification and the descent argument in FILLINGS §2](FILLINGS.md#2-count-the-available-panel-equations). With fixed determinant there are boundedly many geometrically indecomposable bundles. Each has at most $(q+1)^4$ flag tuples. The geometrically decomposable bundles have a bounded list of degree pairs and $O_{J,m}(q)$ possible isomorphism classes. In fact for a rational pair of lines the first determines the second. For a pair exchanged by Frobenius use the norm to fix the determinant. This has fibres of size $O(q)$, by the trace surjectivity and Hasse estimate in the cited argument. Rational forms of a fixed geometric bundle are unique by Lang applied to the connected unit group. One may realize the splitting with Frobenius permuting the actual lines as there.

For each decomposable bundle use the torus of the two line scalings modulo scalars. Its rational action has a group of order $q-1$ or $q+1$, using respectively the split scalings or $\mathbb F_{q^2}^\times/\mathbb F_q^\times$. Each nonidentity element has at most two fixed lines on each fibre by distinct eigenvalues. By orbit counting there are at most
$$
                      (q+1)^4/(q-1)+16
$$
flag orbits per such bundle, before the possible factor two for determinant. The estimate follows. Keeping just independent boundary columns in the height-cut filling therefore gives an absolute filling by $O_{J,m}(q^4)$ five-cubes.

## 5. Using the same primitive on both sides

Return to $E/k$ with $k=\overline{\mathbb Q}$, $A=k[E-O]$ and $F=k(E)$. We give the comparison in characteristic zero **before** choosing places of reduction.

By [EXTERIOR-MAPS §3](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers) use a rank-five group lift $x$ of the pure primitive $u\in K_4^{(2)}(A)$ with the indicated top orbit cycle $z$. We may take $x$ in $H_4(\mathrm{SL}_5(A))$. Here is the determinant detail.

In every finite size $a$ the map $\mathrm{SL}_a(A)\times k^\times\to\mathrm{GL}_a(A)$ multiplying by a scalar is onto with finite kernel. Under this rational homology equivalence, the determinant is the $a$th power on the second factor. The map $(1\otimes\det_*)\Delta x$ equals $x\otimes1$. Indeed the corresponding identity holds after stabilization by primitivity and zero determinant image in degree four. For the latter, the determinant of a primitive is primitive and the rational exterior algebra of $k^\times$ has primitives only in degree one. In all terms with positive second degree the first degree is at most three, where rank-five general linear stabilization is injective by [ORBIT §5](ORBIT.md#5-the-precise-rank-for-the-elliptic-case). The identity at rank five follows. Projecting the first factor to the special linear homology in the displayed product decomposition then shows by Künneth that $x$ has no positive scalar factor. We identify it with its special linear lift.

By the [rank-two comparison](TREES.md#4-the-split-calculation), relying on [KRS Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102), choose $w\in H_4(\mathrm{SL}_2(F))$ with stable primitive weight-two projection the generic image of $u$. Indeed the special linear group surjects in rational homology onto the projective group by finite central kernel and the locally finite determinant quotient. On the size-two special linear group matrix duality is inner. Hence its primitive projection has only even weights, with weight four zero by the [Milnor calculation on a double cover](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers). Its stable image has no decomposable terms involving degree one: the same diagonal-determinant identity holds, now with the determinant an isomorphism on stable $H_1$ over the field. In the free graded commutative stable homology algebra, the component with degree one on the right detects all such terms by exterior contraction. Thus the remaining decomposables are products of two degree-two primitives.

Let $j_l$ put $l$ identical blocks into size five and pad with identities, for $l=1,2$. On primitives these maps act stably by $l$, and on products of two primitives by $l^2$. Consequently
$$
                x_F=2(j_1)_*w-\tfrac12(j_2)_*w
                         \quad\text{in }H_4(\mathrm{SL}_5(F)).     \tag{7}
$$
In detail the two sides agree after general linear stabilization. The special linear stabilization out of size five is an isomorphism over the infinite field by [Schlichting, Theorem 3.12](https://arxiv.org/pdf/1502.05424#page=16) with stable rank one. Also the stable special linear group injects in general linear homology. For this last assertion take the map from the product of the stable special linear group and $F^\times$ into the stable general linear group using a disjoint first line. Compare extension spectral sequences over $F^\times$. The kernel map is the shift by one, inducing an isomorphism on homology: on each finite stage the two placements are conjugate by a determinant-one signed permutation using the spare line. Thus the product map induces an isomorphism as well. This justifies (7) without requiring an unstable determinant action to be trivial.

Choose finite bar representatives and a finite bar comparison for (7). Enlarge $S$ to contain $O$, every pole needed in these data and enough further points to have $m\ge5$. Now (7) holds over $k[E-S]$ with these chains. Let $Z$ be the absolute orbit four-cycle of $w$ in the product of the $m$ trees modulo the special linear group. Each $j_l$ induces a product cellular map to $Y_{5,S}$ by repeating the normalized lattice $l$ times and adjoining standard lines to size five. On an edge the index increases from zero to $l$ and the endpoints are adjacent in that building. Write $J_l$ for this map. Let $I$ denote the standard axis inclusion on orbit chains. Then there is a fixed finite five-chain $P$ in $Y_{5,S}$ with
$$
                        \partial P=Iz-2J_1Z+\tfrac12 J_2Z.        \tag{8}
$$
Indeed the lattice maps are equivariant. Their composites with the comparison from the free bar resolution to building chains compute the corresponding group maps by contractibility. Using (7) gives (8) in ordinary orbit chains. In particular $Z$ here is an **absolute** cycle, with no passage to simple cells.

## 6. The upper bound and its limit

Descend all the data of (8) to a number field and spread out the finite list of cells, generic frames and simultaneous orbit identifications. As in [TREE-BOUNDS §2](TREE-BOUNDS.md#2-passing-from-one-characteristic-zero-input-to-the-lemma), the chains specialize away from finitely many places, with the same boundary equalities. Select $J$ as in §4 containing the vertex heights of $Z$ uniformly, increasing the exclusion if needed. Uniformity follows by global generation after a fixed twist of the finitely many bundles and duals.

At each such place take the absolute five-cube filling $U_v$ of $Z_v$ from §4, working over the finite residue field. In the geometric product quotient the chain
$$
                        P_v+2J_1 U_v-\tfrac12 J_2 U_v              \tag{9}
$$
has boundary $Iz_v$. All its vertex slopes are bounded uniformly. For $P_v$ use the same fixed-twist argument. For $J_l U_v$ the core is a sum of $l$ copies of the tree vertex bundle and trivial lines. The rank-two determinant degree is in $[-m,0]$, so the bound on height gives the required slope bounds, including the semistable case. These are geometric height bounds, so extending the constants causes no problem.

Apply (1) with $r=5$ and fixed $H$ to (9). The axis prism in §3 gives the usual stabilization of $z_v$ with a bounded additional cost. Each five-cell costs at most $120(2H)^5$ simplices by (6). This proves (2). In particular the variable part of the filling uses only images of two specific families of rank-two cubes.

This argument preserves the original primitive. A bound on the number of five-cubes of $U_v$ along a subsequence immediately gives an upper bound of a constant times one plus that number for this one-place filling. If the bound is $o(\log\log p)$ as the residue characteristic $p$ grows, [the lower estimate at this very rank](LATTICE-INTERVALS.md#4-cofinal-estimates-in-arbitrary-stable-size) gives a characteristic-zero filling, and [detection](FIRST-ORBIT.md#2-a-detection-lemma-for-actions) gives $u=0$. One may equally use a small one-place chain obtained **after** cancellations in (9) and the transfer. The polynomial bound alone does not meet the threshold.

There is no claim of an inverse with bounded cost to destabilize to $Y_6$, nor of a bound on all higher-weight inputs by rank-two cubes. In particular the comparison at (7) is specific to weight two in degree four here.

## 7. Replay

Run from the repository root

    python3 -IB roadmap/puncture_transfer.py --engine ../Riemann-Encabulator-2

The [replay](puncture_transfer.py) checks (6) and computes the oriented boundary in integral barycentric coordinates, independently subdividing every original face. The first dimension in each tuple belongs to $O$.

| Dimensions | Steps per added coordinate | Small simplices | Surviving facets |
|---|---:|---:|---:|
| $(1,2,1)$ | 2 | 96 | 144 |
| $(1,2,2)$ | 2 | 480 | 768 |
| $(0,1,1,1,1,1)$ | 2 | 3,840 | 3,840 |
| $(2,3)$ | 4 | 640 | 1,152 |

On the first shape Encabulator B9 checks that the image supported on the boundary covers its one-dimensional cycle space and that deleting one simplex loses coverage. B10 checks the joint cancellation on every interior facet and rejects a sign reversal. A two-step quotient over $\mathbb F_3$ checks the two endpoint shears at the fibre and changes of splitting. The small lengths here test the subdivision rule independently of the size needed for the global bundle lifts. The comparison with group homology and the asymptotic estimate use the proofs above.
