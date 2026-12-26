# Detecting elliptic classes after quotienting by translations

26 December 2026 · Research proof for review · [Cubical comparison](TREES.md#4-the-split-calculation) · [Cross-pencil problem](CLOSURE.md#2-what-would-close-the-elliptic-case)

Let $E/k$ be elliptic, $k=\overline{\mathbb Q}$, $F=k(E)$ and $T=E(k)$, acting on the [signed cubical complex](TREES.md#1-the-chains-and-signs) $\mathcal C$ by translating the labels, that is, inverse pullback. All groups use rational coefficients. Write $\mathcal C_T$ for the **ordinary** chain coinvariants. A minus sign denotes the odd part for inversion of $E$.

**Claim subject to the comparisons below.** The projection
$$
 H_4(\mathcal C)\longrightarrow H_4(\mathcal C_T)^-                     \tag{1}
$$
is injective. For any odd integer $n>1$ its image is exactly the $n$-eigenspace of pullback by multiplication by $n$. There is a canonical projection back to this summand. In particular a genuine cycle may be tested in the full complex modulo simultaneous translation. This does not assert injectivity for a defect quotient, or that every odd cycle modulo translations lifts.

## 1. The action on derived coinvariants

Use $U=T_{\rm tors}$, $V=T/U=T\otimes\mathbb Q$. Since $U$ is locally finite, taking $U$-coinvariants is exact by finite averaging and filtered union. Thus $H_i(T,N)=H_i(V,N_U)$ for a $T$-module $N$. Use the bar resolution of $V$ after this first step for any complex, writing the resulting total complex as $\mathcal C_{hT}$. The filtration by bar degree gives
$$
 E^2_{i,j}=H_i(T,H_j(\mathcal C))\Longrightarrow H_{i+j}(\mathcal C_{hT}),
 \qquad d_r\colon(i,j)\longmapsto(i-r,j+r-1).                         \tag{2}
$$

Write $P_n$ for pullback by $[n]$. A translation by $t$ before pullback becomes translation by **any** $b$ with $nb=t$ afterwards. Thus on $U$-coinvariants the action is semilinear for $v\mapsto v/n$ on $V$. Apply this map to every bar entry. In particular a trivial $T$-module with scalar action $n^a$ on coefficients contributes scalar $n^{a-i}$ in homological degree $i$, since $H_i(V,\mathbb Q)=\bigwedge^i V$. The exterior description follows by taking the union over finitely generated free subgroups.

**Pullback on cubes.** Use the product of trees $X$, the split subcomplex $Z$, the nonsimple subcomplex $Z'$ and $G=\mathrm{PGL}_2(F)$ of [TREES §§1–3](TREES.md#1-the-chains-and-signs). The finite étale map $[n]$ repeats a lattice at all preimages of its place using the isomorphisms of completed local rings. This gives a map of face posets sending a cube to the product with repeated factors, equivariant for the field inclusion on $G$. On barycentric subdivisions this is a simplicial map. A single varying edge runs diagonally across its $n^2$ copies. A splitting pulls back to a splitting and a nonscalar flagged endomorphism remains nonscalar, so both subcomplexes are preserved.

Subdivision computes the same ordinary relative coinvariants, for $G$ alone and with the additional translations. Indeed filter the subdivided chains by dimension of the original carrier cube. In each orbit the relative chains of its subdivision modulo the subdivided boundary are taken modulo the stabilizer, whose action there factors through the finite symmetry group of the cube. Averaging gives just the oriented cell in its own degree, with the original incidence maps. Equivalently the oriented subdivision map gives a quasi-isomorphism, also on the subcomplex of vertices. This justifies computing (2) and the ordinary quotient on subdivisions.

The comparison from derived to ordinary $G$-coinvariants for $(X,Z')$ remains an isomorphism on homology as in [TREES (2)](TREES.md#2-determinants-and-stabilizers). The same holds after subdivision by the carrier filtration. These maps, the inclusion $Z\subset Z'$ and the long exact sequence of the pair commute with pullback. On the split comparison [TREES (5)](TREES.md#4-the-split-calculation) the standard apartment maps to itself in this construction and the constant vertex is fixed. Thus on group homology the maps used below come from the field inclusion, fixing constants.

## 2. Homology through degree four

Set $W=F^\times\otimes\mathbb Q$, $B=k^\times\otimes\mathbb Q$ and $A=\bigwedge^2 W/\bigwedge^2 B$. We use
$$
 \begin{aligned}
 H_0(\mathcal C)=H_1(\mathcal C)=H_2(\mathcal C)&=0,\\
 0\longrightarrow K_3^{(2)}(F)/\operatorname{im}K_3^{(2)}(k)
 \longrightarrow H_3(\mathcal C)&\longrightarrow
 \ker(A\to K_2(F))\longrightarrow 0,\\
 H_4(\mathcal C)&\simeq K_4^{(2)}(F).
 \end{aligned}                                                       \tag{3}
$$
The last comparison is [TREES §4](TREES.md#4-the-split-calculation), using [KRS Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102). Here are details for the lower degrees.

For $L=F,k$ put $W_L=L^\times\otimes\mathbb Q$. Rationally $H_1(\mathrm{PGL}_2(L))=0$ by the determinant square-class quotient and perfectness of $\mathrm{SL}_2(L)$, which follows by commuting elementary matrices with diagonal matrices. We have naturally
$$
 H_2(\mathrm{PGL}_2(L))\simeq K_2(L),\qquad
 H_3(\mathrm{PGL}_2(L))\simeq K_3^{(2)}(L).
$$
To check the identifications, use the [rank-two cone](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two) with source the monomial group and target $\mathrm{GL}_2(L)$. By [KRS Lemma 6.1](https://arxiv.org/pdf/2606.23863#page=68) the target homology splits by projectivization and determinant. In degree three its duality-positive part is exactly projective homology. The monomial group has zero duality-positive third homology by inversion on its diagonal. In degree two the monomial homology is
$\bigwedge^2 W_L\oplus\bigwedge^2 W_L$
in ratio and determinant coordinates. The mixed part disappears by averaging the interchange of factors. The map to the target is the projective torus map on the first part and identity on the second. It is onto since $E^1_{2,2}=0$ in [KRS Figure 1](https://arxiv.org/pdf/2606.23863#page=5).

The cone boundary from $E^1_{2,3}$ therefore lands in the ratio part. The differential $d^1$ to $E^1_{1,2}$ composes it with the sum of the two projections to the original diagonal entries by [the rank filtration](TRANSGRESSION.md#2-a-filtered-chain-model). This last map on the ratio part is multiplication by $1/2$ up to sign, since the two entries there are half the ratio and its negative in additive coordinates. Thus the image of $d^1$ is the kernel of the projective torus map, and its kernel is the projective third homology. Here $E^1_{2,3}=B_2(L)$ is duality-positive. In fact the negative part of $H_3(\mathrm{GL}_2(L))$ is generated by the determinant summand and products of projective second homology with determinant classes. Both come from the diagonal by the degree-two surjectivity and the ratio and determinant splitting. The negative part of monomial second homology is zero. The differential and the resulting identifications are [KRS Lemma 10.4](https://arxiv.org/pdf/2606.23863#page=101) and [Proposition 10.5(ii)–(iii)](https://arxiv.org/pdf/2606.23863#page=102). In particular the torus map is the exterior quotient by Steinberg relations.

In the split calculation the projective normalizer has zero odd homology and second homology $\bigwedge^2 W_L$. The inclusion of the constant exterior square is injective. Also $K_2(k)=K_4(k)=0$ by [the number-field calculation and continuity](SWAP.md#1-two-facts-about-the-coefficients). Thus the split subcomplex has equivariant second homology $A$, mapping onto $K_2(F)$, and equivariant third homology coming from the constant projective group. Its equivariant first homology is zero and in degree zero the map to $X$ is an isomorphism. The pair sequence gives (3).

## 3. Pullback on the field terms

For any $j$ the image of $K_j(E)$ in $K_j(F)$ modulo constants has trivial translation action and $P_n$ acts by $n$. Indeed base change a class to $E_F$ and evaluate at an $F$-point $p$. This is the pushforward of its product with $[\mathcal O_p]$ by [Weibel V.3.12](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=29). The latter point class has rank zero and determinant $\mathcal O(p)$ by [Weibel II.8.2.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.II.pdf#page=76). Thus evaluation minus evaluation at the origin is additive in $p$. Apply this at the generic point $\eta$, its translates by constant points and $n\eta$. This also gives sign $-1$ for inversion.

By [localization](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=47), $K_3(F)$ comes from $E$ since $K_2(k)=0$. So does $K_4^{(2)}(F)$ since its residues lie in $K_3^{(1)}(k)=0$. See [the weight shift](VARIATION.md#32-residues-at-every-closed-point-and-a-global-lift) and [KRS Example 10.8](https://arxiv.org/pdf/2606.23863#page=103). Projecting the constant terms to weight two is legitimate by naturality. This gives the stated actions on the left term of (3) and on $H_4(\mathcal C)$, where there are no constants.

Write $R=\mathbb Q[T]$ with basis $[x]$. Localization in degree two gives
$$
 0\to J\to K_2(F)\to R\otimes B\to L\to0,
$$
where $J$ is the image from $E$ and $L$ is the image in $K_1(E)$ of the point terms. On $R$ use $P_n[x]=\sum_{ny=x}[y]$ by étale pullback. On $J$ the action is scalar $n$ with trivial translations. By the projection formula $L$ is generated by products of $[\mathcal O_x]$ with constant units. Thus it is a quotient of $\operatorname{Pic}(E)_{\mathbb Q}\otimes B$. The degree-zero subspace and the degree quotient have trivial translations and scalars $n,n^2$ respectively. This follows by summing the preimages of a point in the elliptic group law.

## 4. Bounds for the third row

Say a space has exponents in a finite set $S$ if it has a finite invariant filtration with factors on which $P_n$ acts by scalars $n^s$ for $s\in S$. This property passes to subquotients and extensions. We claim that for $i\ge1$
$$
 H_i(T,H_3(\mathcal C))\quad\text{has exponents in}\quad
 \{-i-1,-i,1-i\}.                                                  \tag{4}
$$
Since $R\otimes B$ has no higher translation homology, §3 shows that $H_{i+1}(T,K_2(F))$ has exponents in $\{-i-1,-i\}$. Indeed its two pieces are subquotients of $H_{i+1}(T,J)$ and $H_{i+2}(T,L)$. By (3) and the exact sequence of the surjection $A\to K_2(F)$, it remains to bound $H_i(T,A)$.

The divisor map identifies $W/B$ with $I^2$ in $R$, where $I$ is the augmentation ideal. Indeed a rational divisor is principal modulo torsion exactly when its degree and elliptic sum in $V$ vanish. These are the coordinates of $M=R/I^2=\mathbb Q\oplus V$ via $[x]\mapsto(1,\bar x)$, with inverse on $V$ induced by $x\mapsto[x]-[0]$. Translation by $t$ acts by $(a,v)\mapsto(a,v+a\bar t)$ and $P_n$ by $(a,v)\mapsto(n^2a,nv)$. Thus $A$ has two factors $B\otimes I^2$ and $\bigwedge^2(I^2)$.

The sequence $0\to I^2\to R\to M\to0$ and its exterior-square resolution give, for $i>0$,
$$
 H_i(T,I^2)=H_{i+1}(T,M),\qquad
 H_i(T,\bigwedge^2(I^2))=H_{i+2}(T,\operatorname{Sym}^2 M).
$$
Indeed the second resolution is
$$
 0\to\bigwedge^2(I^2)\to\bigwedge^2 R\to R\otimes M
 \to\operatorname{Sym}^2 M\to0,
$$
exact by splitting as vector spaces. A diagonal translation module $R\otimes N$ is free by untwisting $[t]\otimes z\mapsto[t]\otimes(-t)z$, and $\bigwedge^2 R$ is a direct summand of such a module. All maps commute with the stated simultaneous pullbacks.

**Removing the largest scalar.** For $j>0$ the projections of $H_j(T,M)$ and $H_j(T,\operatorname{Sym}^2 M)$ to homology of their one-dimensional top quotients are zero. For $M$ use the extension of $\mathbb Q$ by $V$. For $\operatorname{Sym}^2 M$ first quotient by $\operatorname{Sym}^2 V$, giving the same extension with the shift doubled. The connecting homomorphism
$$
 \bigwedge^j V\longrightarrow V\otimes\bigwedge^{j-1}V
$$
is the signed sum of extracting each entry, with factor one or two respectively. This follows by lifting the alternating bar cycle using the generator of the top quotient. The inner faces cancel by commutativity and the action term leaves the translation shift. Wedging back gives $j$ or $2j$ times the identity up to sign, proving injectivity.

Consequently $H_{i+1}(T,M)$ has exponent $-i$ and $H_{i+2}(T,\operatorname{Sym}^2 M)$ has exponents in $\{1-i,-i\}$ from coefficient scalars $n^3,n^2$. The left term of (3) contributes exponent $1-i$ in degree $i$. This proves (4).

## 5. The edge and the extra vertex term

In (2) the only possible incoming differential to $(0,4)$ is from $(2,3)$. By (4) its source has strictly negative exponents and the target has scalar $n$. It is zero. No differential can touch $(1,3)$ by the lower vanishings. Hence
$$
 0\to H_4(\mathcal C)\to H_4(\mathcal C_{hT})
 \to H_1(T,H_3(\mathcal C))\to0.                                  \tag{5}
$$
The first arrow is induced by inclusion at bar degree zero.

There is one simple vertex up to twists by [TREES §5](TREES.md#5-a-single-bundle-in-genus-one). Pullback preserves it for odd $n$. Indeed the pullback of a stable bundle is semistable here, since a unique destabilizing subline would descend under the étale Galois cover by uniqueness, contradicting stability below. The degree stays odd. In positive degrees every translation stabilizer is finite, since it permutes a nonempty finite set of points faithfully. Thus for $\mathcal C/\mathcal C_0$ the derived and ordinary coinvariants agree on homology by averaging on each induced orientation module. The sequence with the vertex subcomplex gives
$$
 \bigwedge^4 V\to H_4(\mathcal C_{hT})\to H_4(\mathcal C_T)
 \to\bigwedge^3 V.                                                  \tag{6}
$$
Indeed the ordinary quotient by the vertex changes no homology in degree four. These arrows are compatible with pullback by the subdivision construction of §1 applied also to the vertex pair.

The left term in (6) is even. The right term is odd of exponent $-3$. Therefore (5) injects on the odd part into ordinary coinvariant homology, proving (1). The composite on absolute classes is ordinary chain projection by the bar augmentation. The quotient by the absolute image has exponents in $\{-3,-2,-1,0\}$. A polynomial with just those roots $n^s$, taken to sufficiently high multiplicities, annihilates this quotient by its finite filtration. Rescaling the polynomial to value one at $n$ gives the canonical projector onto (1). Equivalently take the primary decomposition for $P_n$ and keep the $n$-summand. This works also in infinite dimension. The projectors agree for all allowed $n$ since the pullbacks commute and each projector fixes the same image.

The primary summands for $n^{-2},n^{-1},1$ map isomorphically as a direct sum onto $H_1(T,H_3(\mathcal C))^-$ via (5). First project away the possible $n^{-3}$ contribution of (6) to define this edge on all of $H_4(\mathcal C_T)^-$. The separate vertex term is why a bare identification of ordinary and derived coinvariants in degree four would need extra justification.
