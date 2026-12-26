# The lower image accounts for the translation terms

26 December 2026 · Research proof for review · [Coinvariants](COINVARIANTS.md) · [Volume](VOLUME.md) · [Lower lifts](LOWER-LIFT.md) · [Remaining test](CLOSURE.md#2-what-would-close-the-elliptic-case)

Let $X/k$ be elliptic with $k=\overline{\mathbb Q}$, $T=X(k)$, $V=T\otimes\mathbb Q$, $F=k(X)$. Write $D_2=\mathcal C^{\le2}$ for the [cubical defect subcomplex](DEFECT.md#1-defect-and-a-distinguished-orientation). All groups use rational coefficients. Superscripts $+,-$ refer to inversion on $X$. Subscripts $T,hT$ mean ordinary and derived translation coinvariants.

**Claim subject to the comparisons.** The natural map
$$
 H_4(\mathcal C)\longrightarrow
 H_4(\mathcal C_T)^- /\operatorname{im} H_4((D_2)_T)^-                 \tag{1}
$$
is onto using [TREES §4](TREES.md#4-the-split-calculation) and [COINVARIANTS](COINVARIANTS.md). It is injective using also [VOLUME](VOLUME.md), including the [family comparison](FAMILY-QUOTIENT.md). Thus by [SWITCHES §4](SWITCHES.md#4-the-remaining-group), [lower lifting](LOWER-LIFT.md) and [descent](DESCENT.md#1-every-four-cycle-reduces-to-defect-at-most-three), the quotient $K/R$ of the remaining test is precisely the absolute group. Its vanishing remains open.

## 1. Two terms to cover

By [COINVARIANTS (5)–(6)](COINVARIANTS.md#5-the-edge-and-the-extra-vertex-term), the absolute group embeds in $H_4(\mathcal C_T)^-$ and lies in the image of $H_4(\mathcal C_{hT})^-$. The latter maps injectively here. The two successive quotients are

- $H_1(T,H_3(\mathcal C))^-$ inside derived coinvariants,
- a subspace of $\bigwedge^3 V$ from the simple vertex in passing to ordinary coinvariants.

We show that the lower image covers the vertex term, then cover the first term by **derived** lower classes.

**The vertex.** The chain map with signed stable-corner count in [VOLUME §1](VOLUME.md#1-a-chain-map-and-its-volume) lands in the exterior simplex $\bigwedge^p\mathbb Q[T]$ with differential $-\partial$, ordinary alternating deletion with a minus sign. It is the identity on the vertex term in degree zero. The augmented simplex is acyclic, and its positive degrees are induced from finite translation stabilizers. Thus its ordinary quotient in degree-four homology identifies with $\bigwedge^3 V$ by the vertex connecting map. Naturality identifies the vertex map for $\mathcal C$ with the one given by volume up to a nonzero scalar. Indeed the ordinary bar-to-simplex map on three increments $a,b,c$ uses the four vertices $0,a,a+b,a+b+c$ up to an overall sign. The alternating sum over the increments has volume $\pm 6 a\wedge b\wedge c$.

Volume on the lower image spans $\bigwedge^3 V$. For three independent points take their subgroup $D\simeq\mathbb Z^3$. Complete $\mathbb Q[D^3]$ at the augmentation ideal. Use the logarithms of the nine basis units as a three-by-three matrix of variables, rows for the three coordinates and columns for the generators of $D$. Its determinant is killed by each completed projection $(a,b,c)\mapsto(\epsilon a-c,\delta b-c)$ of [VOLUME §2](VOLUME.md#2-quadruples-in-the-quotient), since the third row becomes a linear combination of the first two. By [flatness of completion, Stacks 00MB](https://stacks.math.columbia.edu/tag/00MB), the intersection of these four kernels is the completed ideal $J_D$. Indeed each projection is a quotient map taking the augmentation ideal onto the target augmentation ideal. Choose an element of $J_D$ agreeing with the determinant through degree three. Its alternating third moment is nonzero by expansion of the exponentials, and all lower moments vanish. A common shift of the triples preserves membership and the third moment. Choose it in $D^3$ to avoid the finitely many coincidences of signed labels. By [VOLUME (1)](VOLUME.md#3-evaluating-the-remaining-moment) this realizes a nonzero multiple of the desired wedge.

**Derived classes.** It remains to prove
$$
 H_1(T,H_3(D_2))^-\longrightarrow H_1(T,H_3(\mathcal C))^-
 \quad\text{is onto}.                                               \tag{2}
$$
Indeed in the [bar spectral sequence](COINVARIANTS.md#1-the-action-on-derived-coinvariants) there is no outgoing differential from $(1,3)$. In the target no incoming differential survives to this position by the lower vanishings. Surjectivity thus passes to the associated graded and gives lifts in filtration at most one. These give ordinary lower classes on applying bar augmentation. Subtract first a lower class of the right volume and then such a derived lower class. The remainder is absolute by the filtration. This proves surjectivity in (1) once (2) is established.

## 2. A divisor test for (2)

Use the group ring $R_0=\mathbb Q[T]$, its augmentation ideal $I$, and $P=I^2$. The divisor map identifies $P$ with $F^\times_{\mathbb Q}/k^\times_{\mathbb Q}$ by [COINVARIANTS §4](COINVARIANTS.md#4-bounds-for-the-third-row). Put
$$
 W=\ker\left(
 \bigwedge^2 F^\times_{\mathbb Q}/\bigwedge^2 k^\times_{\mathbb Q}
 \longrightarrow K_2(F)_{\mathbb Q}\right).
$$
The divisor map embeds $W$ in $\bigwedge^2P$. Indeed the kernel before imposing the symbol equation is $k^\times_{\mathbb Q}\otimes P$. On this kernel the tame symbols are the inclusion into $k^\times_{\mathbb Q}\otimes R_0$ up to sign, by [Weibel III.6.5](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=244). By [COINVARIANTS (3)](COINVARIANTS.md#2-homology-through-degree-four),
$$
 H_1(T,H_3(\mathcal C))^-\hookrightarrow H_1(T,W)^- .                  \tag{3}
$$
Indeed the kernel of $H_3(\mathcal C)\to W$ has trivial translations and odd inversion by [evaluation](COINVARIANTS.md#3-pullback-on-the-field-terms). Its first translation homology is even.

We describe the map to $W$ on cycles all of whose subfaces are simple or split. Give a split two-face with marks $x,y$ the value $[x]\wedge[y]$ if both flags select the same summand, and its negative otherwise. This is independent of the splitting by conjugacy of compatible splittings in [TREES §4](TREES.md#4-the-split-calculation). It respects reversals. It kills split three-boundaries because the two faces at a position retain the same choices at the other marks. Apply it to the split boundary of a lifted cycle.

This computes the divisor image of the connecting map, up to a fixed overall sign. To verify this, take the pair with the nonsimple subcomplex in TREES and use the quasi-isomorphism from the split subcomplex on derived frame coinvariants. Augmenting the group resolution maps to ordinary orbit chains. For a cycle with all subfaces simple or split use the restricted pair of [VARIATION §2](VARIATION.md#2-a-comparison-for-families-over-a-local-ring). The relative augmentation there is an isomorphism on homology by simple stabilizers. Naturality of the pair boundary then gives exactly the rule above. In degree two the split equivariant homology is generated by the projective diagonal as in COINVARIANTS. On the diagonal apartment a diagonal element of ratio $f$ translates the relative lattice coordinate by $\operatorname{div}f$ up to a common sign. For two such elements the bar torus maps to the grid formed by edge paths for the two translations. Indeed choose paths along the coordinate axes and add their positions to map the subdivided square, equivariantly on opposite sides. The apartment is contractible, so this computes the class of the torus. Parallel steps contribute zero and the remaining oriented squares sum to $\operatorname{div}f\wedge\operatorname{div}g$. This verifies the identification.

## 3. Lower triples

Write $s_a=[a]-[-a]$, $c_a=[a]+[-a]$, $O=R_0^-$, $E=I^+$. In tensor and exterior powers use diagonal translation, denoted by $[t]\cdot$. Define
$$
 \begin{aligned}
 \delta([a]\wedge[b]\wedge[c])&=\sum_{\rm cyc}[a]\otimes s_{b-c},\\
 B&=\ker(\delta:\bigwedge^3 R_0\to R_0\otimes O),\qquad
 \Omega=\sum_t [t]\cdot\bigwedge^3 O.
 \end{aligned}
$$
Translation acts on the first factor only in the target of $\delta$. There is an equivariant map $B/\Omega\to H_3(D_2)$ whose composite with the divisor map of §2 is $2\partial$ up to overall sign.

Indeed lift a triple to $D(a,b,c)=T(a,b;a,b,c)$, alternating by [DEFECT (3)](DEFECT.md#2-defects-one-and-two). Its boundary by [LOWER-LIFT §3.2](LOWER-LIFT.md#32-two-marked-roots) is
$$
                 \sum_{\rm cyc} F(b+c-a;b,c).
$$
Take ordinary deletion on these two-mark lists, keeping each label $t$ separately. Identifying a remaining point $x$ and label $t$ with $[x]\otimes[t-x]$ gives $\delta$ up to sign. Thus on $B$ we may add an $F$ correction by coning at a fresh point for each label. This gives a linear equivariant map on homology since choices differ by ordinary simplex boundaries. The subspace $\Omega$ is killed. Indeed the four signed choices in [VOLUME §2](VOLUME.md#2-quadruples-in-the-quotient) give a four-chain with two-root output $s_a\wedge s_b\wedge s_c$ and no one-root output already before translation. If the signed pairs meet or have a fixed point this wedge is zero. In the regular case subtract the full four-boundary and the difference is an $F$ three-cycle, which bounds by coning. Translation gives the assertion.

For the split-face calculation choose the added point different from the label. The old $F$ lists also avoid their labels. All subfaces of the representatives are then simple or split by the [face calculation](VARIATION.md#3-affine-variation). Concretely on $D(a,b,c)$ the modifications at $a,b$ split with the remaining flags on the same summand. Deleting $c$ splits with the two coordinate flags on opposite summands. These give
$$
 [b]\wedge[c]-[a]\wedge[c]+[a]\wedge[b].
$$
Every modification in the correcting $F$ three-chain splits with both remaining flags on the same summand. Its contribution is its ordinary deletion, the same $\partial$ of the input, since the $F$ correction cancels the displayed lower differential. This proves the factor two.

Put $J=\partial B\subset W$. To prove (2) it now suffices to show
$$
 H_1(T,W/J)^-=0,\qquad
 \big((B\cap\bigwedge^3 I)/\Omega\big)_T^-=0.                       \tag{4}
$$
Indeed $\ker\partial=\bigwedge^3 I$ in the triple space. The second assertion gives surjectivity onto $H_1(T,J)^-$ from $H_1(T,B/\Omega)^-$. The first gives surjectivity onwards to $H_1(T,W)^-$. The resulting map factors through (3).

## 4. The quotient of bivectors

The subspace $J$ contains $J_0=\sum_t [t]\cdot\bigwedge^2 E$. Indeed $[0]\wedge e\wedge f$ for $e,f\in E$ has $\delta=0$, since the antisymmetric difference of two inversion-even factors vanishes, and deletion gives $e\wedge f$. We show $\bigwedge^2 P/J_0$ has trivial translation action and odd inversion. This suffices for the first part of (4), since $W/J$ is a subquotient and first translation homology tensors a trivial module with the odd space $V$.

The space $E$ is spanned by products of two $s$ factors since $c_a-2[0]=s_{a/2}^2$. Also $P=E\oplus EO$, where $EO$ is spanned by products of three $s$ factors. Indeed the even part of $I$ lies in $I^2$ and the odd part of $I^2$ is the product of the even and odd parts of $I$.

Before alternation divide $P\otimes P$ by the span of diagonal translates of $E\otimes E$. This span contains $s_r e\otimes s_r f$ for all $e,f\in E$, by expanding the sum of translates by $r,-r$ and removing $c_r e\otimes c_r f$. Since
$$
                s_u+s_v=s_{(u+v)/2}\,c_{(u-v)/2}                       \tag{5}
$$
with compatible halves, polarization shows $s_u e\otimes s_v f$ is antisymmetric in $u,v$ in the quotient. In (5) choose $d$ with $2d=u-v$ and take $v+d,d$ as the two halves. Multiplication by $c_d$ preserves $E$. Write $e=s_w s_z$. The result is also symmetric in $u,w$. The two transpositions satisfy the braid relation with opposite signs, so the class vanishes. Thus $EO\otimes EO$ vanishes as well.

Only odd mixed terms remain. They are killed by the difference of the two diagonal translations by $r,-r$, since this is half the action of $s_r\otimes c_r+c_r\otimes s_r$ and takes mixed terms to the two killed types. Every translation is a double, so translations act trivially. This passes to the alternating quotient and proves the assertion.

## 5. The odd kernel of triples

Put $L=B\cap\bigwedge^3 I$. Its odd part is
$$
 L^-=\bigwedge^3 O\ \oplus\
 \ker\left(\bigwedge^2 E\otimes O
           \xrightarrow{d} E\otimes O\right),\qquad
 d(e\wedge f\otimes a)=f\otimes ea-e\otimes fa .
$$
Indeed $\delta$ uses the antisymmetric product of one factor with the inversion of the other. It vanishes on three odd factors and on three even factors. On $e\wedge f\wedge a$ with $e,f$ even and $a$ odd it agrees with $d$ up to sign and factor two. In particular $\bigwedge^3 E\subset L$.

Use the Koszul complex $\bigwedge^j E\otimes O$ on the space of multipliers $E$ in the even ring $R_0^+$, with coefficients in the odd module $O$. Its differential removes each factor in turn with alternating sign and multiplies that factor into the coefficient. We explain why the second part of (4) follows from the following claim about its second homology.

**Koszul claim.** The second homology is spanned by the classes
$$
 m(r;a,b,c)=\sum_{\rm cyc}(s_r a)\wedge(s_r b)\otimes(c_r c),
 \qquad r\in T,\quad a,b,c\in O.                                    \tag{6}
$$

First, $\bigwedge^3 O$ already lies in $\Omega$. The mixed part of the sum of the two diagonal translates of $a\wedge b\wedge c$ by $r,-r$ is a nonzero constant times (6). Hence these cycles are killed modulo $\Omega$.

Second, every Koszul boundary is killed modulo $\Omega$ and translation differences **inside** $L$. It suffices to use coefficient $s_u$ on $e\wedge f\wedge g$ in degree three, where $e,f,g\in E$. Represent exterior triples as alternating tensors and write $X^v,Y^v,Z^v$ for the three coordinate units. The boundary is multiplication of $e\wedge f\wedge g$ by
$$
 s_X(u)+s_Y(u)+s_Z(u),\qquad s_X(u)=X^u-X^{-u}.
$$
Modulo the relation $X^dY^dZ^d=1$ for $2d=u$, this multiplier equals $s_X(d)s_Y(d)s_Z(d)$ by expansion. The latter product gives an element of $\bigwedge^3 O$. More precisely the difference of multipliers is $(X^dY^dZ^d-1)$ times a symmetric Laurent polynomial in $X^d,Y^d,Z^d$. This follows by ordinary division in three independent Laurent variables before substitution, averaging the quotient over permutations. Multiplication by any symmetric polynomial preserves $L$. Indeed a tensor for $L$ is alternating, zero after setting any coordinate to one by the augmentation condition, and zero after setting any two coordinates to mutual inverses by $\delta$. For the last condition the substitution on an alternating tensor is exactly $\delta$ up to a nonzero scalar and ordering. These properties persist under the multiplication. Thus the difference is a translation difference in $L$, as required.

## 6. Reduction of Koszul homology to first coefficients

Use the augmentation expansion to identify
$$
 O/EO=V,\qquad E/E^2=\operatorname{Sym}^2 V .
$$
Here $E^2$ denotes products in the even ring. In these coordinates the image of $s_r$ is $2\bar r$ and taking the quadratic term of a product of two odd factors multiplies their linear terms. Put $U=\operatorname{Sym}^2 V$, $D=E^2$ and use a bar on an even or odd element for the corresponding projection.

**Lemma.** Reducing the coefficient in $O$ modulo $EO$ gives an injection on the second Koszul homology, into
$$
 \ker\left(\bigwedge^2 E\otimes V\longrightarrow E\otimes\operatorname{Sym}^3 V\right),
 \qquad e\wedge f\otimes v\longmapsto
 f\otimes\bar e v-e\otimes\bar f v .                                \tag{7}
$$
This map on homology is defined since boundaries have coefficients in $EO$. A cycle maps into the kernel by taking the cubic part of its differential.

**Completion.** It suffices to prove the assertions over finitely generated subgroups $T_0\subset T$ and take filtered unions. All tensor products, kernels and homologies here commute with those unions. Temporarily use the same letters for the objects over $T_0$. No division by two in $T_0$ is needed here. The inclusion $I^2\subset ER_0$ follows directly by expanding products into even and odd factors. Two odd factors have even product of augmentation zero. The even ring is Noetherian and the group ring is finite over it. For example take a finite set of group generators and use their $c$ and $s$ elements to generate the group ring. The even algebra is generated by those $c$ elements and products of two of those $s$ elements. The odd part is generated over it by the $s$ elements.

Complete the even ring at $E$. Flatness by [Stacks 00MB](https://stacks.math.columbia.edu/tag/00MB) permits tensoring the Koszul complex with this completion, without any completion of the exterior powers as vector spaces. Its homology does not change, since multiplication by each element of $E$ is null-homotopic by exterior multiplication by that generator. On the finite group-ring module the resulting completion is the augmentation completion, since $I^2\subset ER_0\subset I$. Finite torsion in $T_0$ disappears there, as its basis units become one by the finite-order equation. In logarithmic coordinates for the free generators we obtain the formal power series on $V$ graded by polynomial degree, with inversion acting by sign in odd degrees. Thus the completed ring and module are the even and odd series respectively. This also proves the two augmentation identifications above by reduction modulo the maximal ideal and its square.

Choose a vector-space splitting $E=U\oplus D$. The lifts of a monomial basis of $U$ generate the completed maximal ideal, since their quadratic parts form a basis. By an invertible linear change over the completed ring, identity on reduction to scalars, these finitely many multipliers can be made the quadratic monomials themselves. Indeed write each lift as a combination of the monomials with coefficient matrix identity modulo the maximal ideal. Each remaining multiplier in a basis of $D$ has order at least four. Subtract a combination of the quadratic generators with coefficients of order at least two to make it zero. These triangular operations define an invertible change even on the free module with infinitely many generators, since each basis change uses only finitely many entries. They preserve reduction of the odd coefficients to their linear part.

The new complex is the tensor product of the exterior algebra on $D$ with zero differential and the Koszul complex on all quadratic monomials with odd series coefficients. For the latter, in homological degrees zero, one and two, homology occurs only at **coefficient degree one**. The next paragraph proves this assertion. The linear part therefore detects the second homology of the original complex, proving the lemma.

### 6.1. A calculation with matchings

For the quadratic monomials fix an odd total degree $m$, counting two per exterior factor and the ordinary degree of the coefficient. In a multidegree with all exponents one, the complex is the augmented simplicial chain complex on matchings of $m$ symbols. A vertex is an unordered pair. A simplex is a list of disjoint pairs, with the permutation sign. Unused symbols form the coefficient. Homological degree $j$ counts pairs, so the simplicial degree is $j-1$. Repeated symbols give coinvariants under permutations of their distinguishable copies. Indeed orbits of matchings are exactly the monomial lists, and repeated pairs in such a list give a sign-reversing stabilizer. Averaging over the finite group preserves homology. Formal series cause no further issue since the finite-generator complex is a product over multidegrees.

For $j=0$ the augmentation is onto for $m\ge3$. For $j=1$ the graph is connected for $m\ge5$, since two intersecting pairs admit a common disjoint pair. For $j=2$ we show that the first rational homology vanishes for $m\ge7$.

At $m=7$ take an edge cocycle, a skew function on adjacent vertices with zero sum around triangles. Subtract a vertex coboundary so that edges incident to the vertex $67$ have value zero. All edges on the first five symbols now have value zero by triangles with $67$. For $a$ among the first five, the values from $6a$ to pairs on the other four depend only on the partition of those four into two pairs, again by triangles. The same holds for $7a$. Regard each of these functions on three partitions modulo constants.

For $a\ne b$, triangles with $6a,7b$ and any pair among the three remaining symbols identify the two functions modulo constants by the transposition $(a,b)$. Indeed differences of values from $6a$ and $7b$ to that pair are fixed by their common edge, and the three possible pairs realize all partitions. Transport around $6a,7b,6c,7d,6a$ for distinct $a,b,c,d$. The product of transpositions fixes $a$ and cycles $b,c,d$, hence acts transitively on the three partitions. A function invariant modulo constants under this finite cycle is constant. This works at every mixed vertex. Adjust the potentials at those vertices so that all edges to the first five symbols vanish. Each edge between two mixed vertices is now zero by a triangle with a pair on the first five. This proves the assertion.

Induct from seven by adjoining a symbol. For each pair using that symbol attach a cone on the matching complex on the other $m-2$ symbols. No simplex uses two of the new vertices, and the base of each cone is connected. These attachments cannot create first homology. This completes the proof of concentration. We will also use the resulting descriptions in coefficient degree one.

## 7. Spanning the first coefficients

For a fixed splitting $E=D\oplus U$, the three direct summands of the kernel in (7) are
$$
 \begin{aligned}
 &\bigwedge^2 D\otimes V,\\
 &D\otimes\ker(U\otimes V\longrightarrow\operatorname{Sym}^3 V),\\
 &\ker(\bigwedge^2 U\otimes V\longrightarrow U\otimes\operatorname{Sym}^3 V).
 \end{aligned}
$$
Indeed the output from a mixed pair has first factor in $D$, and that from two quadratic generators has first factor in $U$. We span these successively, modulo the preceding ones, by the images of (6). Discarding a factor of two, these images are
$$
                   \sum_{\rm cyc} s_r a\wedge s_r b\otimes\bar c .      \tag{8}
$$

**Two factors in $D$.** Take $a,b\in EO$. Only the first term of (8) survives. To span $\bigwedge^2 D$ recall that $D$ is spanned by products of four $s$ factors. Modulo the claimed span, $s_u a\wedge s_v b$ is antisymmetric in $u,v$ by (5), since $c_d$ preserves $EO$. Writing $a=s_w s_y s_z$ gives symmetry in $u,w$. The braid argument of §4 proves vanishing.

**One factor in $D$.** Take $a\in EO$ and $b,c\in O$. Modulo the previous summand the images are, up to a common nonzero factor,
$$
 s_r a\otimes L(\bar r;\bar b,\bar c),\qquad
 L(x;y,z)=(xy)\otimes z-(xz)\otimes y .
$$
The $L$ span the indicated kernel since imposing their relations symmetrizes all three factors. Again (5) allows polarization. Explicitly replacing $s_r$ by $s_u+s_v$ in both places amounts to using $r=v+d$ and multiplying $a$ by $c_d$, with a scalar of two on the linear factor since $\overline{s_u+s_v}=2\overline{s_{v+d}}$. Thus $s_u a\otimes L(\bar v;y,z)$ is antisymmetric in $u,v$ modulo the span. As before symmetry with a factor in $a$ gives zero by the braid relation.

**Two quadratic factors.** It remains to span the cycles in the five-symbol case of §6.1. We can polarize the two occurrences of $\bar r$ in
$$
            \sum_{\rm cyc} (\bar r\bar a)\wedge(\bar r\bar b)\otimes\bar c .
$$
With five distinct symbols the resulting cycles are the ten hexagons of the matching graph, one for each choice of two distinguished symbols $x,y$. For the other three symbols in cyclic order $a,b,c$ use the six oriented edges
$$
              \sum_{\rm cyc}\big((xa)\wedge(yb)+(ya)\wedge(xb)\big).
$$
Here $(xa)$ denotes the pair, and the coefficient is the unused symbol. The graph has ten vertices and fifteen edges and is connected, so the cycle space has dimension six.

Give the oriented edge basis its ordinary Euclidean inner product. The Gram matrix of the ten cycles has diagonal six. Two choices sharing one symbol have inner product $\pm2$ and disjoint choices have inner product zero. Indeed for $12,13$ the common edges pair $23$ with $14$ or $15$ and the signs agree up to a common choice. For $12,34$ the common edges pair $13$ with $24$ and $14$ with $23$ with opposite relative signs. Relabeling covers all possibilities. Each cycle has six other choices meeting it in one symbol. Hence the Gram matrix has trace $60$ and the trace of its square is $10(36+6\cdot4)=600$. Cauchy–Schwarz gives rank at least $60^2/600=6$, proving spanning. Identifying copies gives spanning for every multidegree by the finite averaging argument of §6.1.

This proves the Koszul claim by (7), finishes (4) and hence gives (2). The map (1) is therefore surjective. No vanishing of the remaining quotient follows from this argument.
