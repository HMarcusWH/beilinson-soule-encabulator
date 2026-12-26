# A rank-two cubical presentation over a curve

26 December 2026 · Research proof for review · [Rank-two comparison](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two) · [One-place approach](ORBIT.md)

Let $C$ be a smooth connected projective curve over $k=\overline{\mathbb Q}$, $F=k(C)$. All homology and chain groups here use rational coefficients. We use the rank-two comparison of [KRS, Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102) as in [TRANSGRESSION §3](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two).

**Theorem.** There is a natural isomorphism
$$
 K_4^{(2)}(F)_{\mathbb Q}\simeq
 \ker(\mathcal C_4\to\mathcal C_3)\big/
 \operatorname{im}(\mathcal C_5\to\mathcal C_4).
 \tag{1}
$$
Here $\mathcal C_p$ uses only **simple rank-two bundles with flags at $p$ distinct points**, allowing the points to vary. Simple means that the endomorphisms preserving the flags are scalars. In particular every class coming from $H_4(\mathrm{GL}_2(\mathcal O(C-S)))$ with $|S|\le3$ has zero weight-two image in the function field. In the elliptic case a single stable bundle supplies every generator. The exactness of (1) at degree four is open.

## 1. The chains and signs

Choose a rank-two bundle $D$, an ordered list of distinct points $x_i$, and lines $l_i\subset D|_{x_i}$. Keep only simple data. Take isomorphism classes modulo tensoring by a line bundle and impose the following signs.

- Permuting the marks gives the sign of the permutation.
- Reversing mark $i$ gives minus one. Replace $D$ by $D_i=\ker(D\to D|_{x_i}/l_i)$ and $l_i$ by the kernel of $D_i|_{x_i}\to D|_{x_i}$. Other lines transport canonically.

Two reversals at $i$ tensor by $\mathcal O_C(-x_i)$. A generator identified with its negative is zero. With $f_i$ forgetting the mark and $m_i$ reversing then forgetting it, use
$$
 \partial=\sum_{i=1}^p(-1)^{i-1}(m_i-f_i).
$$
Discard nonsimple faces. For an automorphism of the curve use pullback, retaining the order on the pulled-back list.

For each $x$ let $T_x$ be the tree of homothety classes of full lattices in $F_x^2$ for the completed local field. Write $X=\prod'_x T_x$ for the cubical complex with the standard lattice away from finitely many places. Each finite subproduct is contractible, so the augmented cellular chain complex is exact. Use the group $G=\mathrm{PGL}_2(F)$. Matrices change the standard vertex at only finitely many places.

A choice of initial corner of a cube gives a bundle with a generic frame by gluing the lattices at its vertices to the standard generic vector space. Concretely, one may bound the lattices between two opposite twists of the trivial bundle and specify them in the resulting finite torsion quotient. Edge directions are precisely the specified lines. Changing the lattice representatives amounts to tensoring by a divisor, and changing generic frame is the matrix action. Preserving both endpoints of an edge is equivalent, for an automorphism of the initial bundle, to preserving its line. Thus the flagged endomorphism algebra is the algebra of rational matrices preserving the actual lattices at all corners. This description is unchanged by rescaling or reversal.

Write $Z$ for the split subcomplex, where the flagged bundle is a direct sum of two flagged lines, and $Z'$ for the nonsimple subcomplex. Both conditions persist under passage to faces. We take ordinary **oriented cellular coinvariants**, so inversions act with their orientation sign. Then $\mathcal C_* = C_*(X,Z')_G$.

For a group $J$ acting on a cellular complex $W$ write $H_*^J(W)$ for the homology of the cellular chains with derived coinvariants, computed by tensoring with a free group resolution. Use the same convention for pairs. Filtering by cellular dimension gives the stabilizer spectral sequence with the orientation character of each cell, by the induced-module description of its translates. These first-quadrant calculations require no finiteness of the set of places. In particular $H_*^G(X)=H_*(G)$.

## 2. Determinants and stabilizers

Put $U=\mathrm{PSL}_2(F)\subset G$. Its quotient $F^\times/F^{\times2}$ is locally finite. Rational coinvariants for a locally finite group are exact, by filtered union and finite averaging. Thus one may first compute $U$-equivariant homology and then take these coinvariants. The action of $U$ has no inversions, since determinant one preserves the parity of the local lattice type at each place.

For any cube $\sigma$, its stabilizer in $U$ is precisely
$$
 H_\sigma=\operatorname{Aut}(D;(l_i))/k^\times.
$$
Indeed determinant one forces every actual lattice to be preserved, and any bundle automorphism has determinant in $k^\times$, which has a square root in $k$. The quotient of the setwise $G$-stabilizer by $H_\sigma$ is locally finite, including any inversions. In particular the simple cells have rationally acyclic stabilizers in positive degrees. Hence
$$
 H_*^G(X,Z')\simeq H_*(\mathcal C_*).
 \tag{2}
$$

## 3. Remove the nonsplit nonscalar cells

We prove $H_*^U(Z',Z)=0$. A nonsplit nonsimple flagged bundle has a finite-dimensional local endomorphism algebra with residue $k$, by Krull–Schmidt. Its nonzero radical consists of nilpotents. Over the generic field these nilpotents all annihilate and map into a common line. Indeed take the last nonzero image in the radical-power filtration of $F^2$. It must be a line annihilated by the radical, and each nonzero nilpotent has rank one and coincident image and kernel. Saturate the line in $D$, obtaining a subbundle $L$ with quotient $M$. Put
$$
 B=\sum_{l_i\ne L|_{x_i}}x_i,\qquad N=LM^{-1}(-B).
$$
The radical is $H^0(N)$, since maps $M\to L$ must vanish at transverse flags. Conversely these maps give square-zero endomorphisms. Also $H^1(N)\ne0$. Otherwise $H^1(LM^{-1})=0$ would split the extension, and the evaluation of $H^0(LM^{-1})$ at $B$ would be onto. A shear of the complement could then fit all transverse flags, splitting the flagged object. Thus
$$
 0\le \deg N\le 2g(C)-2.
 \tag{3}
$$
This integer is intrinsic. Reversing an aligned mark replaces $M$ by $M(-x_i)$ and adds $x_i$ to $B$. Reversing a transverse mark replaces $L$ by $L(-x_i)$ and subtracts $x_i$ from $B$. Neither changes $N$. A surviving nonsplit face retains the same generic nilpotent line, since it retains the endomorphisms, and its degree in (3) stays fixed or increases by one.

Consider any fixed stabilizer-homology row $q\ge0$ of the relative spectral sequence. Its differential is cellular incidence with maps on stabilizer homology, discarding split faces. For a finite cycle choose a fresh point $x$ outside all its mark sets. Prepend the edge with initial corner the old bundle and line $L|_x$, oriented towards the modification. This is well-defined on $U$-orbits, independently of the choices of old corner and lifts, since the generic line is canonical. It leaves the stabilizer in $U$ unchanged and the new cube is still nonsplit nonsimple. Use the identity on the coefficient group.

Old faces commute with this operation. For a surviving nonsplit face this follows from retention of the generic line. If an old face splits, the nilpotent retained there has generic image one of its splitting lines. To see this, in a split object with distinct flagged summands at most one off-diagonal Hom can be nonzero, since maps in both directions would be isomorphisms by composition on the underlying lines. Nilpotents are then strictly triangular. With isomorphic summands choose a basis putting the nilpotent in Jordan form. In both cases the retained line is a summand for some splitting, so adding its flag leaves the face split. These statements also give commutation for the coefficient maps, which are induced by actual subgroup inclusions.

The new first face difference is the modified chain minus the original. Thus the cycle is homologous in its row to the chain obtained by modification at $x$, dropping any split outputs. Each surviving term has $N$ replaced by $N(x)$, since $M$ becomes $M(-x)$ and the new mark is forgotten. This gives another cycle by the boundary identity. Repeat with fresh points. By (3) at most $2g(C)-1$ such steps suffice when $g(C)\ge1$, and in genus zero there are no terms. All rows are acyclic. Passing to the determinant coinvariants gives
$$
 H_*^G(Z)\simeq H_*^G(Z').
 \tag{4}
$$

## 4. The split calculation

Let $A$ be the restricted product of the standard diagonal apartments, and $P=F^\times\rtimes\{1,w\}$ the normalizer of the projective diagonal, with $w$ acting by inversion. Every split cube belongs to a translate of $A$ by choosing a generic basis of its summands. Two cubes in $A$ identified by $G$ are identified by $P$. Indeed a compatible unordered splitting is a pair of generic lines splitting every lattice in the cube. All such splittings of the same cube are conjugate by $H_\sigma$ by Krull–Schmidt, matching isomorphic summands and summing the isomorphisms. This applies also to the splitting transported by a cube reversal. Thus $P_\sigma\to G_\sigma/H_\sigma$ is onto for $\sigma\subset A$.

Except at unmarked vertices $D=L\oplus L$, the two flagged line summands are distinct up to isomorphism. A mark distinguishes even isomorphic underlying lines by specifying one of the two, and there is no exchange preserving that flag. Here $P_\sigma\cap H_\sigma=k^\times$ is the constant projective diagonal. The group $H_\sigma$ is this torus extended by at most one additive off-diagonal space, by the Hom argument in §3. The torus inclusion induces an isomorphism on rational homology. Indeed scaling the additive space by $2$ acts by $2^j$ on its $j$th rational homology, the $j$th exterior power over $\mathbb Q$. This central torus element acts as identity on torus homology with those coefficients by the inner-action lemma. Hence all terms of positive additive degree vanish in the extension spectral sequence. Passing to the common locally finite quotient and including the orientation character proves the stabilizer comparison also for the setwise stabilizers.

There is just one exceptional vertex orbit, represented by the trivial bundle $\mathcal O_C^2$ at the origin of $A$. Its stabilizers in $G$ and $P$ are $G_0=\mathrm{PGL}_2(k)$ and $P_0=k^\times\rtimes\{1,w\}$. Indeed a projective stabilizer would identify the trivial bundle with a line twist of itself, which forces the twisting line trivial by Krull–Schmidt. Rescaling then gives a constant matrix.

Compare the equivariant pairs comprising $A$ and the exceptional $P$-orbit, and $Z$ and the exceptional $G$-orbit. Their relative stabilizer spectral sequences agree from page one by the comparison just proved. The corresponding relative chain map is a quasi-isomorphism. Equivalently, on rational chains the square consisting of the two exceptional-orbit inclusions is a homotopy pushout, as the map on their cones is a quasi-isomorphism. Since $A$ is acyclic this gives the exact sequence
$$
 \cdots\to H_j(P_0)\to H_j(P)\oplus H_j(G_0)
 \to H_j^G(Z)\to H_{j-1}(P_0)\to\cdots.
 \tag{5}
$$
The maps from the two group terms through $H_j^G(Z)$ to $H_j(G)$ are induced by the group inclusions.

For $P$ and $P_0$ homology in odd degree vanishes by inversion, and in even degree is the corresponding exterior power of the rationalized multiplicative group. The inclusion $H_2(P_0)\to H_2(P)$ is injective. Thus $H_3^G(Z)\cong H_3(G_0)$ and its image in $H_3(G)$ is injective. For the latter assertion, if a finite constant cycle bounds, specialize the finitely many projective matrices of a witnessing bar chain at a common regular point with invertible values. One can avoid all poles and zeros of determinants and the scalar factors in the finitely many matrix equalities. This gives a bounding chain over $k$.

Also $H_4^G(Z)$ is generated by the images of $H_4(P)$ and $H_4(G_0)$. For clarity, write $T(F)$ for the projective diagonal. The identification in [TRANSGRESSION §3](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two) is
$$
 H_4(\mathrm{PGL}_2(F))/\operatorname{im}H_4(T(F))
 \simeq K_4^{(2)}(F)_{\mathbb Q}.
 \tag{6}
$$
It uses [KRS, Lemma 6.1 and Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=68). The determinant splitting removes the mixed determinant terms via the diagonal, and matrix duality is inner on the projective group. In particular for a general linear bar cycle its projective image in (6) computes its stable weight-two component. Since $K_4(k)_{\mathbb Q}=0$ by the number-field calculation and continuity, (6) over $k$ shows that $H_4(G_0)$ is toral. Thus the image of $H_4^G(Z)$ in $H_4(G)$ is exactly the image of $H_4(T(F))$.

The exact sequence of $(X,Z')$, together with (2), (4) and the injection in degree three, proves (1).

**Three punctures.** For $R=\mathcal O(C-S)$ the group $\mathrm{GL}_2(R)$ preserves the product of the trees at $S$ with the standard vertices elsewhere. This subcomplex is acyclic of dimension $|S|$. The map to ordinary relative cellular coinvariants factors through its ordinary cellular coinvariants by the augmentation of a group resolution. For $|S|\le3$ it is therefore zero in degree four. Equations (1) and (6) give the asserted vanishing. This also applies if a class is a sum of such images for different sets $S$. We have no proof of generation by these images.

## 5. A single bundle in genus one

Let $C=E$ be an elliptic curve over $k$, with origin $O$. Every simple cube has a corner whose bundle is stable of odd degree. Here are details.

For an unstable bundle $D$ write $a=\max_L(2\deg L-\deg D)>0$ over saturated lines. The maximizing line is unique and every other line has weight at most $-a$, by the determinant of their sum map. The bundle splits because the higher-degree line has no extensions by the lower in the order $0\to L\to D\to M\to0$, by Serre duality. There must be a transverse flag, since otherwise the flagged bundle splits too. Reverse a transverse mark. Tracking the saturation of each generic line, its weight increases by one at an aligned mark and drops by one at a transverse mark. Thus the new maximum is at most $a-1$. Repeat until semistable.

In odd degree semistability gives stability. In even degree there is a line of half the degree. Twist to degree two, so Riemann–Roch supplies two independent sections. Their determinant vanishes at some point or identically, giving a nonzero combination vanishing at a point. Its saturation has degree exactly one by semistability. Untwist and use this line. A nonsplit extension of two lines of that same degree must be a self-extension by Serre duality, with a unique line of maximal degree. In a split sum of nonisomorphic lines of the same degree exactly the two summands maximize. In either case simplicity forces a mark transverse to every maximizing line. Reversing it gives stability since all other lines had weight at most $-2$.

In the last case $D=L\oplus L$ the flags, identified in a common projective line, have at least three distinct directions by simplicity. Choose three such marks $x,y,z$. Reverse the first two, using their distinct directions as coordinate axes. The resulting bundle is $L(-x)\oplus L(-y)$, whose summands are distinct on an elliptic curve. The flag at $z$ is mixed and reversing it gives stability.

Twist the stable corner by a line to achieve determinant $\mathcal O_E(O)$ using divisibility of $\operatorname{Pic}^0(E)$. There is just one such stable bundle $V$ up to isomorphism. Indeed it has one section by Riemann–Roch and stability, the section is nowhere zero by stability, and the extension of $\mathcal O_E(O)$ by $\mathcal O_E$ is nonsplit and unique up to scaling since $h^1(\mathcal O_E(-O))=1$. Conversely this nonsplit extension is stable, since any line of degree at least one would map isomorphically to its quotient.

Thus a generating list for $\mathcal C_p$ consists of ordered marks $x_i$ with arbitrary lines in $\mathbb P(V|_{x_i})$. These data are always simple since a stable bundle has scalar endomorphisms. All identifications come from permutations, choosing another stable corner with its reversal signs and renormalizing, and the ambiguity of twisting by $\operatorname{Pic}^0(E)[2]$. In particular the choices of normalized presentations of one cube are finite. A face that remains simple can be put back into this presentation by the preceding procedure. The involution $[-1]$ preserves the isomorphism class of $V$ and acts on flags via the unique projective identification. The weight-two group is odd as in [SYMPLECTIC §7](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters). Hence only the odd subcomplex is needed in (1).

The [pair description](PAIRS.md) gives all stable-corner transitions and the incidence signs. The [defect filtration](DEFECT.md) gives explicit five-cube fillings for some of the resulting four-cycles.

## 6. Finite reductions

For a fixed rational four-cycle $z$ in this presentation take good reductions of the curve and finite data over a number field, increasing that field as needed. Over $\overline{\mathbb F}_p$ the same chain description computes zero in degree four. Indeed the split and radical arguments work there, with positive additive homology now zero by local finiteness. The group $G_0$ is also locally finite. The quotient (6) vanishes by the rational field comparison and vanishing of rational $K_4$ for the global function fields in the filtered union. The latter follows from [Harder–Soulé as in FINITE-ORBIT §1](FINITE-ORBIT.md#1-existence-of-the-finite-characteristic-fillings) and localization, since positive $K$-groups of finite fields vanish rationally.

For clarity, one can bound the parameter spaces without using the elliptic normal form. Normalize $\deg D$ to zero or one by twisting. Given a saturated line $L$ with quotient $M$, let $B$ be the divisor of transverse marks. Simplicity implies $H^0(LM^{-1}(-B))=0$, since such sections give square-zero flagged endomorphisms. Riemann–Roch then yields
$$
 2\deg L-\deg D\le g-1+|B|\le g+4
$$
for at most five marks. This bounds all slopes uniformly. After a fixed twist by a sufficiently large multiple of a chosen section, all bundles are generated with vanishing $H^1$ by Serre duality as in [HN §3](HN.md#3-one-finite-type-atlas). They therefore admit fixed Quot schemes with the marks and lines added. The same applies to the bounded line twists in face comparisons, whose degrees are fixed by the two bundle degrees. One can use effective divisors of bounded degree after adding a fixed multiple of the section to parameterize those twists.

Face comparisons are constructible by elementary modifications, discrete changes of orientation, and the [flagged isomorphism test](FINITE-ORBIT.md#2-bounded-chains-specialize-in-both-directions). Simplicity and the existence of an orientation-reversing self-identification are also constructible. In particular the prescribed $z$ reduces to a cycle at all but finitely many places. A bounded filling pattern records faces killed by nonsimplicity or reversed orientation, and the other face equalities with signs. Extra signed identifications never spoil a rational boundary equation. Therefore the [bounded support proof](FINITE-ORBIT.md#2-bounded-chains-specialize-in-both-directions) and [arithmetic estimates](FILLINGS.md#3-arithmetic-lower-bounds-if-the-cycle-does-not-bound) apply verbatim with these tests. If the class in (1) is nonzero, its least number of simple five-cubes in a filling after reduction is at least $c_z\log\log p$ for all sufficiently large $p$. Conversely a finite characteristic-zero filling specializes with bounded support. Achieving $o(\log\log p)$ along a sequence is still open.

For elliptic curves the [fixed-mark bound](TREE-BOUNDS.md) gives another proof of existence for reductions of a given input and an upper bound of $O_z(q_v^4)$ simple five-cubes.
