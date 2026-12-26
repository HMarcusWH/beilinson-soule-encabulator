# From the size-eight transgression to loops in rank-two graphs

26 December 2026 · Research proof for review · [Join generators](JOINS.md) · [Elliptic target](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters)

Use $A=k[E-O]$, $k=\overline{\mathbb Q}$, $G=\mathrm{Sp}_8(A)$ and $C=H_3(X_8(A),\mathbb Q)_G$. Use the three pairs $S=S_3$ and their join $L$ from [JOINS §§2–3](JOINS.md#2-a-generating-family), including transversality. Write $f$ for the Gram Pfaffian of the six vectors. Let $\mathcal T$ be the rank-two lattice tree at $O$ and put $\Gamma(f)=\ker(\mathrm{SL}_2(A)\to\mathrm{SL}_2(A/f))$.

**Result.** With choices of bases there is a surjection
$$
 \bigoplus_{S} H_1(\Gamma(f)\backslash\mathcal T,\mathbb Q)
 \longrightarrow C. \tag{1}
$$
The divisors of $f$ on the affine curve can be required to be nonempty and reduced, to avoid any given finite set of points and to be disjoint from their images under elliptic inversion. A further family of loops coming from polynomial data maps to zero. The graph source may be much bigger than the transgression.

## 1. Removing the last pairing list

Let $H$ fix all six vectors. The map $\delta(-,L):H\to C$ of [JOINS §4](JOINS.md#4-a-period-in-coinvariants) is a homomorphism. It suffices to show that **every** last difference $([x]-[y])*L$ has class in its image, even for different constant pairing lists against $S$.

For a fixed $x\in X(S)$ choose $w$ with freely variable constant pairings against $S,x$. This is possible since $S,x$ is unimodular. Take a linear lift of the seven constants and add the $k$-span of a finite generating set of the kernel of the pairing map. The parameter space evaluates onto the ambient eight-space at every closed point. Require $S,w$ unimodular and $w$ a vertex in $X(S)$. For each of the eight transverse triangles $T$ of $L$, require $T,x,w$ to be a simplex in $X_8$.

At any point the two types of independence failure have codimension two and four respectively. Their incidence projections from a curve have proper closures. Each required new even Pfaffian involving $w$ has an odd good complementary list, hence gives a proper linear exclusion on the pairing list by expansion along $w$. Thus the allowed parameters contain a nonempty open subset. Their projection onto the **first six** constants contains a nonempty open subset of $k^6$, by constructibility and dominance.

Do this separately for $x,y$ and choose a common list in the intersection of those opens. The resulting $w_x,w_y$ have equal lists. The differences from $x$ to $w_x$ and from $y$ to $w_y$, joined with $L$, bound by the two edge joins. The middle difference equals a period since a symplectic automorphism fixing $S$ sends $w_x$ to $w_y$ by [the hyperplane argument](JOINS.md#4-a-period-in-coinvariants). This proves the assertion. It requires no simultaneous unimodularity of $S,x,y$.

## 2. The congruence group

Let $M=A^8$, $U=\langle S\rangle$, $W=U^\perp$. Both are primitive summands individually, and they are orthogonal complements over the fraction field $F$. The pairing map to $U^\vee$ is onto, so $W$ has trivial determinant and is free of rank two. Choose a basis. For a lattice $B$ in a nondegenerate symplectic space let $B^\sharp$ be its pairing dual. Orthogonal projection embeds
$$
 U\oplus W\subset M\subset U^\sharp\oplus W^\sharp.
$$
The two projections of $M$ are onto the respective duals by primitivity and perfection. In the discriminant quotients the image is the graph of an isomorphism $U^\sharp/U\cong W^\sharp/W$. For example, a vector of $M$ whose first projection lies in $U$ differs from it by an element of $M\cap W_F=W$. Moreover $M$ is the full inverse image of this graph.

Write $h$ for the pairing of the two basis vectors of $W$. The two discriminant modules have zeroth Fitting ideals $(f^2)$ and $(h^2)$ by their Gram presentations. Equality implies $(h)=(f)$ by valuations. In this basis $W^\sharp=h^{-1}W$. An isometry fixing $U$ acts on $W$ by a determinant-one matrix, and conversely such a matrix extends by the identity precisely when it acts trivially on $W^\sharp/W$. Thus $H\simeq\Gamma(f)$ even where $U\oplus W$ fails to equal $M$.

Every vertex stabilizer of $\Gamma(f)$ consists of unipotents. Its elements have trace in $A$, also integral at $O$ since a determinant-one matrix fixing a lattice class preserves the lattice. Thus the trace is constant, and a zero of $f$ forces that constant to be two. With determinant one this proves unipotence. The extension to $M$ remains unipotent. By [JOINS §5](JOINS.md#5-all-unipotent-periods-vanish-for-the-generators-of-3) every such element has zero period.

The action on the tree preserves types. The stabilizer spectral sequence gives the exact sequence
$$
 \bigoplus_{[v]} H_1(\Gamma(f)_v)
 \longrightarrow H_1(\Gamma(f))
 \longrightarrow H_1(\Gamma(f)\backslash\mathcal T)\longrightarrow0.
$$
Indeed the tree is contractible with only two cellular columns. The preceding vanishing therefore descends the periods to loops in the quotient graph. Together with §1 and [JOINS §§2–3](JOINS.md#2-a-generating-family) this proves (1).

## 3. A family of zero periods

Suppose, after a simultaneous symplectic change of basis over $A$, that $S$ and $g\in H$ have entries in a common polynomial subring $R=k[t]\subset A$, for $t$ nonconstant. Then $\delta(g,L)=0$. This hypothesis concerns **all matrix entries**, including the embedding of the six vectors. It cannot be checked on the Pfaffian alone.

Indeed $t:E\to\mathbb P^1$ is finite with unique pole $O$, so every finite fibre is nonempty. The transverse simplices are therefore unimodular already over $R$ by the minors test, and their pairings are constant. They define $L$ over $R$. By [frame acyclicity](FRAMES.md) take its filling there. It suffices to prove
$$
 H_3(X_8(R))_{\mathrm{Sp}_8(R)}=0. \tag{2}
$$

For $k$ itself the complex $X_8(k)$ is acyclic through degree three by a common generic cone on the finitely many simplices of a cycle. For $R$ it is acyclic through degree two. Write $B_D=(X_8(D))_{h\mathrm{Sp}_8(D)}$ for $D=k,R$. In the isotropy spectral sequence, constants induce isomorphisms on the first page in total degree at most three. In detail the orbit sets agree by [SYMPLECTIC §1](SYMPLECTIC.md#1-input-and-spectral-sequence). In columns zero and one the homology is given by the torus and $\mathrm{Sp}_6$ with the indicated edge signs, and in column two degrees zero and one vanish by [SYMPLECTIC §2](SYMPLECTIC.md#2-the-first-three-columns). Column three only needs the orbit row. Use [Wendt, Theorem 1.1](https://arxiv.org/pdf/1011.5110#page=1) for the homology of $\mathrm{Sp}_6$ and $\mathrm{Sp}_8$ over $k[t]$. Evaluation at zero splits the comparison of spectral sequences, so the complementary spectral sequence has zero terms in this range from the first page on. Thus $H_3(B_R)\to H_3(\mathrm{Sp}_8(R))$ is an isomorphism by comparison with $k$. The map in degree four is onto since $B_k$ already maps onto $H_4(\mathrm{Sp}_8(k))$.

The homotopy quotient sequence
$$
 H_4(B_R)\to H_4(\mathrm{Sp}_8(R))\to
 H_3(X_8(R))_{\mathrm{Sp}_8(R)}\to H_3(B_R)\to H_3(\mathrm{Sp}_8(R))
$$
now proves (2). Naturality carries the zero class to $C$.

## 4. What the sign test requires

Include the inversion translates of the choices in (1), choosing bases compatibly or just mapping each loop to the odd projection of its period. Thus $C^-$ is spanned by odd differences of the remaining periods. Neither oddness nor the disjointness of two levels identifies the corresponding loops. The [map to primitive weight two](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters) is defined on $(\operatorname{im}\tau_8)^-$, a subspace of $C^-$. It is enough to kill its values on combinations of periods belonging to that subspace. We have no proof that every individual period belongs to the subspace, or that those values vanish.
