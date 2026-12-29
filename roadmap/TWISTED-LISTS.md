# BS99–101 · The quadratic twist and arbitrary lists

28 December 2026 · Research proof for review · Rational homology of discrete groups

Let $k=\overline{\mathbb Q}$, $K=k(t)$ and $E=K(s)$ with $s^2=D(t)$ nonsquare. Write $\sigma(s)=-s$. A squarefree cubic includes the elliptic problem. Use the four-dimensional **$K$-space**
$$
 V=\left\{X=aI+s\begin{pmatrix}b&c\\d&-b\end{pmatrix}\right\},
 \qquad Q(X)=\det X=a^2-D(b^2+cd).
$$
Allow **all** projective $K$-points with $Q\ne0$. Let $D_j(V)$ be the rational space on ordered lists of $j+1$ such points with the following relations.

- A permutation contributes its sign. A repetition gives zero.
- For a linear similitude $h$ with multiplier $\mu$, identify $h z$ with $\epsilon(h)z$, where $\epsilon(h)=\det_K(h)/\mu^2\in\{1,-1\}$. This is independent of the scalar representative.
- Kill lists whose representatives fail to span the four-space. There is no condition on the smaller sublists.

Use alternating deletion. The relations are compatible with deletion. A nonspanning face of a spanning list contributes zero.

**Result.** With the same external rank-two comparison used in [TRANSGRESSION §3](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two),
$$
 \ker(D_4(V)\to D_3(V))/\operatorname{im}(D_5(V)\to D_4(V))
 \simeq K_4^{(2)}(E)_{\mathbb Q}. \tag{1}
$$
This gives a four-, five- and six-point problem entirely over $K$. Replacing $D$ by a square changes the problem. The proof below also explains why degenerate spans can be discarded. A reflection argument alone misses the tangent planes.

## 1. The group behind the twist

Write $G(L)=\mathrm{PGL}_2(L)$, $T(L)$ its diagonal torus, $B(L)$ its upper triangular group and $X^\#$ the adjugate. The full projective similitude group on $V$ is
$$
 L=G(E)\rtimes\langle \sigma\rangle,\qquad
 g:X\mapsto g X(\sigma g)^\#,\qquad \sigma:X\mapsto X^\#.
$$
Indeed $V$ is given by $\sigma X=X^\#$. Changing the lift of $g$ changes the result by a $K$-scalar. Its multiplier is the norm of $\det g$. Over $E$ the null quadric is the rank-one quadric, with rulings given by image and kernel. Its ruling-preserving automorphisms act by a pair of projective linear maps on these lines. A projectivity fixing the quadric pointwise is trivial, as seen on the matrix units and their rank-one sum. The adjugate exchanges the rulings. Descent interchanges the two factors and applies $\sigma$, hence the ruling-preserving pairs over $K$ are $(g,\sigma g)$. The sign is positive on these pairs and negative on the exchange.

The group is transitive on vertices. Every $c\in K^\times$ is a norm. For completeness solve $u^2-Dv^2=cw^2$ with polynomials of degree at most $m$. After clearing fixed denominators there are at most $2m+C$ homogeneous equations in $3m+3$ variables with $C$ independent of $m$. Over $k$ a nonzero solution exists for $m$ large by the projective dimension theorem. Nonsquareness forces $w\ne0$. Hence rescale $X$ over $E$ so $X\sigma X=1$. The semilinear involution $v\mapsto X\sigma v$ has a basis of fixed vectors over $E$, since the fixed vectors $v+X\sigma v$ and $(v-X\sigma v)/s$ span after extending scalars. A matrix $g$ of such a basis gives $X=g(\sigma g)^{-1}$. On passing back to $V$ the two representatives differ by a $K$-scalar. For an upper triangular $X$ one may choose the first basis vector on the preserved line, so $B(E)$ acts transitively on upper triangular vertices.

## 2. First keep every nonspanning list

Let $C$ be the alternating chains on all vertices, and $P=(C\otimes\epsilon)_L$ their ordinary signed coinvariants. The augmented $C$ is exact by coning. We compute $H_4(P)$ before passing to $D(V)$.

Move one point of a projective line containing two vertices to $I$. The line then has plane $KI+KsM$ with $M$ traceless over $K$ and $M^2=mI$. All transports between lists containing at least two distinct points on this line preserve its span.

- **If $m\ne0$**, take $T_M(E)=(E[M])^\times/E^\times$. The stabilizer of the line is $N_M=T_M(E)\rtimes\langle w,\sigma\rangle$, with $w$ a $K$-rational projective involution conjugating $M$ to $-M$. In a cyclic basis one uses the two opposite signs. An element of $T_M(E)$ sends $I$ into the line. Conversely any vertex on it is reached by that torus. After the same norm rescaling the element $x\in E[M]$ satisfies $x\sigma x=1$. Take $u=b+x\sigma b$ invertible in $E[M]$ so $u=x\sigma u$. Such a $u$ exists by descent of the vector space, since the nonunits form a proper closed subset and $K$ is infinite. An element fixing $I$ then acts by $K$-conjugation or exchange. Preserving the traceless direction requires conjugating $M$ to $\pm M$. In particular $w$ acts by inversion on the torus. The negative element $w\sigma$ fixes the line pointwise.
- **If $m=0$**, use $M=e_{12}$ after conjugation. The stabilizer is $N_U=(E,+)\rtimes K^\times$ extended by $\sigma$. Translation by $u$ adds $u-\sigma u$ in the $M$ coordinate, and $K^\times$ scales that coordinate. The stabilizer description follows again by first fixing $I$. Scaling by $-1$ followed by exchange fixes the whole line with negative sign.
- **Off a line**, pointwise stabilizers are finite. Over an algebraic closure, after fixing $I$, conjugation preserving two independent further projective matrices scales their representatives by signs, by determinants. The exact simultaneous centralizer is scalar. Indeed the centralizer of any nonscalar two-by-two matrix consists of linear polynomials in it. The matrices are independent modulo $I$. Permuting the points and adjoining the exchange only adds finite indices.

Take one representative of each orbit of these lines, its stabilizer $N$ and the alternating simplex $C_\ell$ on its vertices. Form the mapping cone
$$
 \bigoplus_{\ell}(C_\ell\otimes\epsilon)_{hN}\longrightarrow
                   (C\otimes\epsilon)_{hL}. \tag{2}
$$
Here $h$ means use a group resolution before taking coinvariants. Compute the cone vertically at each list degree. The induced-module formula gives the homology of setwise stabilizers with both the list sign and $\epsilon$. The vertex stabilizer in $L$ is $G(K)\times\langle\sigma\rangle$. Its signed homology is zero since the central exchange acts negatively. The same holds in each line stabilizer at $I$, by the descriptions above. For longer collinear lists the source and target stabilizers agree because the line is unique. All other stabilizers have zero positive rational homology. Ordinary signed coinvariants on the source vanish by the pointwise negative elements. Thus only the bottom row survives, equal to $P$. The first-quadrant filtration converges in each degree.

The signed homology of $N_U$ is zero. In the extension by $(E,+)$, scaling by 2 acts by $2^j$ on degree $j$ of this abelian group, killing all positive rows by the central action on the quotient. The remaining exchange has negative sign. For a torus, $H_3(N_M;\epsilon)=0$ because $w$ acts by inversion and has positive sign. Since the simplices in (2) resolve the trivial module, this proves
$$
 H_4(P)=\operatorname{coker}\left(\bigoplus_M H_4(N_M;\epsilon)
                   \longrightarrow H_4(G(E))^{-}\right), \tag{3}
$$
where minus refers to $\sigma$ and rational coinvariants are identified with the corresponding eigenspace by averaging.

## 3. Identifying the quotient

Use [Kupers–Rudenko–Sierra, Lemma 6.1 and Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102), an unrefereed input, as in [the project's rank-two argument](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two). In particular $H_4(G(E))/\operatorname{im}H_4(T(E))$ identifies naturally with $K_4^{(2)}(E)_{\mathbb Q}$. The split torus occurs in (3) by taking $M$ diagonal. All its negative degree-four classes survive the normalizer average because inversion acts positively in degree four. Every nonsplit torus in (3) splits over a finite extension and is then conjugate to the diagonal torus. Its image in the K-group is therefore zero by restriction and rational transfer. This identifies (3) with the negative K-eigenspace.

The positive eigenspace is zero. Restriction followed in the other order by transfer gives $1+\sigma$ on $K_4(E)$, and transfer preserves the rational weights here by finite étale transfer, or apply the weight projector after restriction. Indeed the positive part is in the image of restriction and restriction respects Adams operations. Over $K$ weight two in degree four is zero by the number-field calculation, continuity and [one-variable localization, KRS p. 103](https://arxiv.org/pdf/2606.23863#page=103). This proves the claimed identification for $P$.

## 4. The tangent planes

A nondegenerate proper span is fixed pointwise by a reflection of negative sign in its orthogonal complement. A degenerate two-space was handled in §2. A degenerate three-space is the orthogonal of a unique null line. Such a line is described by its image $u\in\mathbb P^1(E)$ and kernel $\sigma u$, so they form one orbit. Use $e_{12}$ as representative. Its orthogonal is the upper triangular plane, with stabilizer $N_B=B(E)\rtimes\langle\sigma\rangle$.

The nonspanning subcomplex of $P$ is exactly the signed upper triangular simplex for $N_B$ modulo its collinear lists. Indeed any three independent upper triangular points determine the plane and all its transports, and the shorter lists disappear in $P$. Within this plane every nonnilpotent line through $I$ is conjugate by $B(K)$ to the diagonal line, by the distinct diagonal entries of $M$. The nilpotent line still has its negative pointwise stabilizer. The diagonal line now has stabilizer $T(E)\rtimes\langle\sigma\rangle$, since the swap is outside the triangular group.

Repeat (2) in this plane. The vertex row vanishes as before, now with $B(K)$ in place of $G(K)$. On collinear lists of length at least two the stabilizer comparison is exact, including in degree zero. Hence the source injects on ordinary coinvariants and the cone has precisely the desired quotient as bottom row. On total homology the diagonal inclusion into $N_B$ is an isomorphism by scaling the additive kernel by 2, and the nilpotent contribution is zero. Thus this quotient is acyclic. Removing the nonspanning subcomplex gives (1).

## 5. Working over the algebraic closure

Here are details justifying the use of scalar extension for [the splitting argument](SPLIT-FILLINGS.md). Let $F=\overline E$. Use the full signed simplex $P_F$ of projective invertible matrices over $F$ for $(G(F)\times G(F))\rtimes\langle\tau\rangle$, where $\tau$ is inversion. Then $H_4(P_F)=H_4(G(F))/\operatorname{im}H_4(T(F))$.

Indeed the line calculation of §2 now has the diagonal stabilizer $(T(F)\times T(F))\rtimes\langle(w,w),\tau\rangle$ and the unipotent stabilizer $((F,+)^2\rtimes F^\times)\rtimes\langle\tau\rangle$. The same pointwise signs and scaling argument apply. In degree four the negative exchange summand for the whole group is
$$
 H_4(G(F))\ \oplus\ \bigwedge^2 H_2(G(F)),
$$
by Künneth and perfectness. The torus normalizer removes the entire second summand because $H_2(T(F))\to H_2(G(F))$ is onto, as in [TRANSGRESSION §3](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two). It removes exactly the torus image on the first. All assertions use rational homology.

The natural map $P\to P_F$ is injective **on fourth homology**. To see the normalization, project the Künneth expression by first minus second projection to $H_4(G(F))$ modulo the torus. The map from $G(E)$ is $g\mapsto(g,\sigma g)$, so on the negative part this gives twice restriction, injective by transfer on finite data. Naturality follows from the maps from group homology onto list homology in (2), or just the equivariant orbit maps based at $I$. One must lift a cycle of $D(V)$ to $P$ before applying this map. The lift exists by §4, since its error on nonspanning faces is a cycle in the acyclic kernel. This is a homological descent argument. It does not assert that a particular list of auxiliary points over $F$ is defined over $K$.

## 6. A finite trace test for the remaining elliptic inputs

There is a way to restrict the unsolved part to **actual bar cycles with dense joint image**, even though an arbitrary list pairing need not have this form. In this section assume $E$ has genus one over $k$. Take any finite group bar cycle $z$ in $G(E)$ and let $\Gamma$ be generated by its letters. Define
$$
 t(g)=\operatorname{tr}(\mathrm{Ad}\,g)
       =\operatorname{tr}(g)^2/\det(g)-1,\qquad
 M=k(t(g):g\in\Gamma).
$$
The second formula is independent of the lift. The adjoint action is on traceless matrices, obtained by removing the scalar line from the conjugation action on all matrices.

**Reduction.** For vanishing on all elliptic curves it suffices to fill the twisted orbit cycles from bar inputs with $\Gamma$ Zariski dense in $\mathrm{PGL}_2$ and $M=E$. For such inputs the pair $(g,\sigma g)$ is Zariski dense in the product for every quadratic presentation of the field. For a dense $\Gamma$ the field $M$ is generated by traces of words of length **at most 17** in the given generators and inverses. This bounds the word length for the field test only.

To see sufficiency, by §3 all classes are represented by group cycles. The orbit map sends the homogeneous list of partial products $g_i$ to the lines of $g_i(\sigma g_i)^\#$, starting at $I$. If $\Gamma$ is not dense, the connected part of its algebraic closure over $\overline E$ is solvable. Indeed a proper Lie subalgebra of $\mathfrak{sl}_2$ has dimension at most two and is solvable. A connected solvable subgroup fixes a line by triangularization. After finite-index transfer the representation is therefore triangular over $\overline E$. Its fourth homology maps into the torus image by the additive-kernel calculation of §2. Rational restriction is injective on the K-value.

Now assume density. The lift of $\mathrm{PGL}_2$ acting on traceless matrices is the split $\mathrm{SO}_3$ for the determinant form. Indeed conjugation preserves the form, the kernel on the projective group is trivial, and the action on the projective null conic recovers the projective line action. Conversely a special isometry is determined by this action. A projectivity fixing the conic pointwise is trivial and the only scalar in the special orthogonal group is identity.

The adjoint representation is absolutely irreducible since its invariant subspaces are Lie ideals. The span of the adjoint matrices is the full matrix algebra, by the simple-module decomposition of the semisimple quotient of a finite dimensional algebra over an algebraically closed field, followed by scalar descent of dimension. Build a basis starting with identity and adjoining words in order of length. Once the span stops growing it is stable under every generator. Thus nine words $B_i$ of length at most eight suffice. The trace matrix $\operatorname{tr}(B_i B_j)$ is invertible by the nondegenerate matrix trace pairing. To express $B_i\mathrm{Ad}(h)$ in this basis for each generator $h$, pair against all $B_j$. Only words of length at most $8+1+8$ occur. Multiplying recursively and taking traces now recovers every $t(g)$ over the stated short-word field. This proves the bound.

The $M$-span of the $B_i$ is a nine-dimensional algebra that becomes the full matrix algebra over $E$. It already splits over $M$. Indeed $M$ is $k$ or a one-variable function field, hence $C_1$ by [Tsen's theorem](https://stacks.math.columbia.edu/tag/03RD). Matrix determinant on this span is a homogeneous cubic over $M$ by the trace identities in characteristic zero. It has a nonzero zero. If the resulting singular matrix has rank two take its adjugate, which belongs to the algebra by Cayley–Hamilton. This produces a rank-one matrix. The left ideal it generates has dimension three by extension of scalars. Left multiplication identifies the algebra with endomorphisms of that ideal, since it does after extension. This realizes the adjoint matrices in one basis over $M$, up to conjugacy over $E$.

The invariant symmetric form is unique up to scalar by absolute irreducibility. Its defining linear equations now give a nondegenerate form over $M$. It is isotropic by the same $C_1$ argument, hence similar to the split ternary form by splitting a hyperbolic plane. The group is therefore conjugate into $\mathrm{SO}_3(M)$. Over $\overline E$ rescale the conjugating similitude and adjust its sign to make it a special isometry. By the conic identification this is conjugation by a projective two-by-two matrix. Thus $z$ descends, up to conjugation over $\overline E$, to a bar cycle over $M$. Since conjugation acts trivially on homology and rational extension on the K-group is injective, vanishing there implies vanishing of the original class.

If $M$ is nonconstant, $E/M$ is finite. The smooth projective curve of $M$ has genus at most one by [the curve and function field correspondence](https://stacks.math.columbia.edu/tag/0BXX) and [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B). Genus zero gives a rational field, which is covered by §3, as are constants. In genus one the descended group has full adjoint trace field by construction. The curve can change here. This is a reduction for the family of elliptic curves.

Finally a proper closed subgroup of the product with both projections dense would have connected component projecting onto both simple adjoint groups. The projections of that component are the full groups since they have finite index in connected groups. The kernels in the opposite factors are normal, hence trivial unless the subgroup is the product. In the proper case the component is the graph of an algebraic automorphism. The normalizer of the graph is itself, by triviality of the center. Every algebraic automorphism preserves adjoint traces by its differential. This would give $t(g)=\sigma t(g)$ for all $g$, contradicting $M=E$. Passing to finite index cannot destroy density in the connected product.

**Control.** Let $U(a)$ be an upper unitriangular matrix with entry $a$, and $L$ lower unitriangular with entry one. The groups generated by $U(x),L$ and by $U(x),U(y),L$ on $y^2=x^3+17$ are both dense, since the powers of the opposite nontrivial unipotents are dense in their two root groups. All displayed generators have adjoint trace three. But direct multiplication gives $t(U(a)L)-t(U(a)L^{-1})=8a$. The first trace field is $k(x)$, the second is $E$. Conjugating the first group by $\operatorname{diag}(y,1)$ does not change its trace field even though the displayed entries can now involve $y$. This control distinguishes the field tests. It supplies no nonzero class. The dense full-field case remains open.
