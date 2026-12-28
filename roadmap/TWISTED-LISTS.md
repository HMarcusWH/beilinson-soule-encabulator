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
