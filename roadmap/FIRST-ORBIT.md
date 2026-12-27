# The first possible failure in every weight has an exact matrix size

26 December 2026 · Research proof for review · [Elliptic calculation](ORBIT.md) · [One-point prisms](ONE-POINT.md) · [Support test](COFINAL-FILLINGS.md)

Use rational coefficients. Fix an algebraically closed field $k$, a smooth connected projective pointed curve $(C,O)/k$, $A=k[C-O]$ and $F=k(C)$. Set $q\ge2$ and $n\ge 2q$. For §§1–3 assume the following lower-weight hypothesis over **both** $k$ and $F$.

$$
 K_a^{(j)}=0 \qquad(0<j<q,\ a\ge2j).                         \tag{L}
$$

This holds unconditionally for $q=2$. We detect the part over $F$ **modulo constants**. At a first failure in transcendence degree the constants vanish. At a first failure in weight we have (L).

**Result.** In degree $n$, matrices over $A$ of size at most $n$ give zero in the primitive weight-$q$ quotient modulo constants. Size $n+1$ suffices for every class. At size $n+2$ the ordinary orbit cycle of a stabilized primitive detects its class modulo constants without lift ambiguity. The test in §4 is equivalent to the [full conjecture](../target.md).

## 1. Removing constants at the spectrum level

Write $R=K(k)_{\mathbb Q}$ and $M=K(F)_{\mathbb Q}$, connective rational ring spectra. Use the canonical zeroth Postnikov augmentation $R\to H\mathbb Q$ (rank) and set
$$
 D=M\otimes_R^{\mathbf L} H\mathbb Q .
$$

**Lemma.** The kernel of $K_n^{(q)}(F)\to\pi_n D$ is precisely the image of $K_n^{(q)}(k)$.

Use $\psi^2$ simultaneously on $R$ and $M$. We need compatibility with derived tensor products. The multiplicative construction of [Elmanto–Morrow, Appendix B, Construction B.15 and Remark B.16](https://arxiv.org/pdf/2309.08463#page=85) supplies the natural ring spectrum operation after rationalization, agreeing with the classical one. Work over the regular base $k$ on the smooth opens of $C$ and take the filtered colimit to the field. Rank is preserved, so the operation acts on the entire two-sided bar construction, including its augmentation. For the finite Adams decomposition of positive field groups into positive weights see [Weibel IV, §5](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=51).

Filter the rational bar construction by simplicial degree $p$. Splitting off the unit in every internal slot removes the degeneracies. Its homological first page is
$$
 E^1_{p,l}=
 \bigoplus_{\substack{a+\sum b_i=l\\a\ge0,\ b_i>0}}
 K_a(F)\otimes_{\mathbb Q} K_{b_1}(k)\otimes_{\mathbb Q}\cdots
           \otimes_{\mathbb Q}K_{b_p}(k)
 \quad\Longrightarrow\quad\pi_{p+l}D .
$$
Here $l\ge p$, so only finitely many filtration pieces affect a given degree, and convergence is strong. The edge map from length zero is the map in the lemma. The endomorphism acts with eigenvalue $2^w$ on a tensor of total weight $w$.

There is no outgoing differential at $(0,n)$. An incoming differential on page $p\ge1$ has source a subquotient of $E^1_{p,n+1-p}$. If at least two slots have positive degree and the weight is $q$, each positive slot has weight $j$ strictly between zero and $q$. Its degree is at most $2j-1$ by (L). There are at least $p$ positive slots. Summing gives
$$
 n+1-p\le 2q-p ,
$$
a contradiction. The sole remaining possibility is $p=1$, $a=0$, $b_1=n$. Its first differential is restriction on weight $q$ up to sign, since the rank augmentation kills positive degrees. This proves the lemma, including possible higher differentials. No decomposition of $\pi_nD$ is required.

## 2. A detection lemma for actions

Suppose a discrete group $\Gamma$ acts on a contractible cell complex $Z$ with an equivariant triangulation, subdivided to avoid inversions. Let $\rho:\Gamma\to\mathrm{GL}_s(F)$ be a representation. Require the matrices of each simplex stabilizer to span a finite-dimensional $k$-algebra. Then
$$
 H_n(\Gamma)\longrightarrow K_n(F)\longrightarrow
        K_n^{(q)}(F)/\operatorname{im}K_n^{(q)}(k)
$$
factors through the **image** in $H_n(\Gamma\backslash Z)$. The first arrow is the stable primitive projection of the representation.

Use the [cellular diagram](ORBIT.md#1-the-cellular-diagram) with the action groupoid on simplices in each degree and the linear category of spans of their arrow matrices under $\rho$. Composition comes from matrix multiplication. Take additive idempotent completions and homotopy $K$-theory $KH$ as there. The arrow to $KH(F)=M$ is $R$-linear by tensoring with finite-dimensional $k$-spaces, also on the polynomial simplices defining $KH$. Apply $-\otimes_R^{\mathbf L}H\mathbb Q$ to the middle and right of the diagram, composing on the left with the natural map to base change.

On each orbit the linear category is equivalent to the category with one object given by the stabilizer algebra. Its radical is nilpotent, and over $k$ its semisimple quotient is a finite product of matrix algebras over $k$. Nil-invariance and Morita equivalence identify the middle term before base change with a sum of copies of $R$ **as modules**. Indeed the quotient and Morita functors commute with tensor by $k$-spaces. Take filtered unions for infinite sets of orbits. After base change only homotopy in degree zero remains.

Consequently the map from the rational suspension spectrum of the groupoid factors naturally through its zeroth Postnikov section, the free rational spectrum in degree zero on the simplex orbits. This uses functorial truncation of the diagram, with no compatible choices of Morita equivalences or maps on radicals. Realizing gives ordinary orbit homology in the middle. On the left one obtains group homology by contractibility. The composite to $D$ is induced by $\rho$ followed by $M\to D$, by the representation description in [ORBIT §1](ORBIT.md#1-the-cellular-diagram). If the orbit image is zero, the entire image in $\pi_n D$ is zero. Its weight-$q$ component from $K_n(F)$ also maps to zero by polynomial interpolation in $\psi^2$ on the source and equivariance of $M\to D$. Apply §1.

## 3. Sharp size and stabilization

Let $G_s=\mathrm{GL}_s(A)$ and $X_s$ be the reduced affine building at $O$, with $Y_s=G_s\backslash X_s$. Denote the orbit map by $e_s$. Stabilizers preserve actual lattices since the determinant is constant. They span finite-dimensional algebras by gluing bundles on $C$ as in [ORBIT §1](ORBIT.md#1-the-cellular-diagram). The dimension $s-1$ and §2 kill the stated projection for $s\le n$.

The [stability argument with the determinant extension](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) works in degree $n$. The ring has stable rank at most two and has many units. In positive characteristic take arbitrarily large finite linearly independent sets of constants over the prime field. Thus
$$
 H_n(G_{n+1})\twoheadrightarrow H_n(G_{n+2})
               \xrightarrow{\sim}H_n(\mathrm{GL}(A)).
$$
The primitive Hurewicz map identifies rational $K_n(A)$ with the primitives of the last group. By localization
$$
 K_n^{(q)}(A)\xrightarrow{\sim} K_n^{(q)}(F).
$$
Indeed the bounding support groups are sums over closed affine points of $K_a^{(q-1)}(k)$ for $a=n,n-1$, zero by (L). This uses the codimension-one Adams shift, equivalently localization of rational motivic cohomology on a smooth curve. The same calculation gives the degree-four case in [track C](trackC.md).

Let $P$ denote the corresponding primitive weight-$q$ subspace at size $n+2$. Constants in it have zero orbit by stability over $k$ and the standard fixed vertex. By §2 and localization we obtain an injection
$$
 P/\operatorname{im}K_n^{(q)}(k)\hookrightarrow H_n(Y_{n+2}).
$$
Every class in $P$ lifts at size $n+1$ and a nonconstant one has nonzero orbit already there. The orbit in that size is a **top cycle**. At size $n+2$ a boundary is a sum of chamber boundaries. The two orbit maps commute with stabilization using the block sum with a line, normalizing the determinant norm in the first block, as in [the split apartment description](ORBIT.md#2-decompositions-of-a-lattice-chain).

## 4. A universal test

For each prime field take all algebraically closed $k$ of finite transcendence degree over it, all pointed curves as above and all $n\ge 2q\ge4$. For each $x\in H_n(G_{n+1})$ stabilizing to a primitive in $K_n^{(q)}(A)$ require

$$
 \boxed{\quad e_{n+2}(\operatorname{stab}x)=0.\quad}              \tag{T}
$$

**Theorem.** This test is equivalent to rational Beilinson–Soulé vanishing for all fields. The test itself does not assume (L).

Full vanishing implies (L) and $P=0$, hence (T). Conversely, suppose vanishing fails. Take the least failing weight in the characteristic in question, then a failing degree $n\ge2q$, then least transcendence degree of a failure for that pair. By continuity we can work over a finitely generated field. Weight one and transcendence degree zero are excluded by [the field calculations](TRANSLATE-BOUND.md#2-local-and-curve-facts). Pass to $F=k(C)$ as there by extending the first variables of a transcendence basis to their algebraic closure, leaving one variable. Restriction is injective. The constants now have zero weight-$q$ group in degree $n$ by minimality, and (L) holds by choice of weight. Thus §3 gives a violation of (T). This proves the equivalence.

The [determinant-symbol test](DETERMINANT-SYMBOLS.md) instead asks for compression into the preceding rank by two explicit moves, with bounds on their functions.

The [cofinal support test](COFINAL-FILLINGS.md) quantifies the size of this violation after specialization. The [two-puncture calculation](TWO-PUNCTURES.md#5-all-weights-and-all-fields) gives an equivalent test with both partial degrees at least two. Neither the dimension bound nor the injection proves (T).

## 5. What the elliptic prisms must carry

For a nonempty finite set $S$ of punctures replace $A$ by $A_S=k[C-S]$. For matrices of constant determinant use the product of the reduced buildings at $S$. A stabilizer preserves actual lattices at all punctures, so the same gluing argument applies. The dimension is $|S|(s-1)$. For unrestricted determinant add real coordinates indexed by $S$ summing to zero, with translation by the valuations of the determinant. Their sum is zero by the product formula. Stabilizers now have zero determinant valuations everywhere and the dimension is $|S|s-1$. For symplectic matrices of size $2a$ take the fixed sets of lattice duality in the reduced buildings. These are contractible of dimension at most $a$ per puncture by the [type argument](SYMPLECTIC.md#6-the-obstruction-in-size-eight-is-genuine). In each case §2 applies.

Specialize to the [one-point construction](ONE-POINT.md#1-the-two-completions) with $k=\overline{\mathbb Q}$, $C=E$, $q=2$, $n=4$. Here write $G=\mathrm{Sp}_6(A)$ and $X$ for the duality fixed set at $O$ in size six. On $K_6(p)$ use the action through $j_0$. Write
$$
 t_p:H_3(K_6(p))\longrightarrow H_3(K_6(p)\backslash X).
$$
The target is literally the space of finite cellular top cycles after subdivision. Put $Y=G\backslash X$. There are two maps $f_0,f_1:K_6(p)\backslash X\to Y$, induced by the identity and $g_p$ respectively, with $j_1=\operatorname{Ad}(g_p)j_0$.

**Proposition.** The surjection from $W$ in [ONE-POINT (3)](ONE-POINT.md#1-the-two-completions) factors through its image under $\bigoplus t_p$ in
$$
 \ker\left(\bigoplus_p H_3(K_6(p)\backslash X)
                  \xrightarrow{\sum(f_{1*}-f_{0*})} H_3(Y)\right).
$$
In particular all inputs with $t_p[z_p]=0$ for every $p$ die, even when their common vertex filling has to use size six.

**Proof.** Fix finite support and put $S=\{O\}\cup\operatorname{supp}(z)$. Form the space with vertex $BG$ and one cylinder $BK_6(p)\times[0,1]$ per point attached by $Bj_0,Bj_1$. Its map to $B\Gamma$ for $\Gamma=\mathrm{Sp}_6(A_S)$ uses the natural transformation $g_p$ on each cylinder. Up to the choice of interval orientation the class in degree four with vertex part $v$ and cylinder parts $-z_p\times[0,1]$ maps to the bar cycle $v-\sum P_p z_p$ with the prism convention of [ONE-POINT](ONE-POINT.md). Equivalently use the mapping cone convention $d(v,z)=(dv-\sum(j_1-j_0)z,-dz)$.

Replace each classifying space by the homotopy quotient of $X$ using the specified actions. This gives an equivalent diagram, with endpoint maps on $X$ the identity and $g_p$. Projecting to ordinary orbits gives a space with vertex $Y$ and cylinders on $K_6(p)\backslash X$. Its fourth homology injects into the sum of the third homologies of the cylinder bases by the exact sequence relative to $Y$, since $\dim Y\le3$. The image of our class there is exactly $(t_p[z_p])_p$ up to common sign.

To compare with §2 use the product of the fixed buildings at $S$. On the vertex, keep the $O$ coordinate and use the standard vertices elsewhere. On the cylinder keep the $O$ coordinate, use the standard vertices away from $O,p$, and at $p$ follow the geodesic from the standard vertex to its translate by $g_p^{-1}$. Both endpoints and hence the whole path are fixed by $j_0 K_6(p)$. Applying $g_p$ at the second endpoint recovers the vertex map there, since $g_p$ is integral at the other affine points. This defines the map to the product orbit space. On homotopy quotients the endpoint identification uses precisely the arrow $g_p$ of the action groupoid, giving the original conjugation homotopy after forgetting the building. Thus the orbit projection in §2 factors on these classes through the ordinary cylinder space. Apply §2, using $K_4^{(2)}(k)=0$. This proves the proposition.

For example, the image of $H_3(K_4(p))$ has zero $t_p$ by using the equivariant fixed building in size four and adjoining the standard plane, which gives a factorization through a quotient of dimension at most two. This works independently at all the points, with no simultaneous smaller-size hypothesis on $v$. More generally any sum coming from subgroups acting equivariantly on contractible subcomplexes of dimension at most two in $X$ has the same conclusion.

The proposition respects inversion with transported choices on paired points. It still leaves the odd primitive image of **nonzero** simultaneous top cycles open. The product detector in [ONE-POINT §6](ONE-POINT.md#6-scope-and-an-obstruction-to-stronger-claims) warns against presuming that the entire stabilization kernel is zero.

## 6. Excluding isotropic stabilizers in the edge groups

**Proposition.** The top map $t_p$ kills $H_3(J)$ for every subgroup $J\subset K_6(p)$ virtually preserving a nonzero totally isotropic $F$-subspace. This includes a virtually invariant degenerate subspace, by taking its radical. Thus in §5 the projections can first be taken modulo sums of all these images.

By transfer assume $J$ preserves such a subspace $U$ of dimension $d$. Use $j_0$ and choose a Witt decomposition $U\oplus V\oplus U^\vee$ over $F$. The action on $U$ has constant determinant because it preserves the full projective lattice $A^6\cap U$ and hence its determinant line. Write $L(g)$ for the diagonal blocks of the upper block triangular action. In a symplectic basis for this decomposition take the standard vertex $v$ and a uniformizer $\pi$ at $O$. Put
$$
      a_m=\operatorname{diag}(\pi^{-m}I_d,I_{6-2d},\pi^m I_d).
$$
For each $g\in J$, $a_m^{-1}g a_m$ tends to $L(g)$ in the local matrix topology. The vertex stabilizer is open. Thus on the **finite** set of group elements occurring as vertices of chosen homogeneous bar representatives of a cycle, one large $m$ gives
$$
                      g a_m v=a_m L(g)v .
$$

Compute the orbit map by geodesic coning as in [ORBIT §5](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) with base vertex $a_m v$. Every simplex used lies in the same translate by $a_m$ of the split building for these blocks, with dual norms on $U,U^\vee$, self-dual norm on $V$ and fixed determinant norm on $U$. This set is convex. Two such norms admit a common adapted apartment by simultaneous splitting in each building, choosing dual bases on the outer blocks. Equivalently first take geodesics in the convex split product for three general linear groups, then impose duality by fixed points and the determinant constraint by the affine scale coordinate. Its dimension is at most
$$
                        (d-1)+(3-d)=2.
$$
For $V=0$ omit the middle factor.

To see the top homology conclusion even if this slice is not a subcomplex, each finite cone meets only finitely many cells by the apartment argument in ORBIT. On each cell the split and duality conditions and determinant constraint cut out polyhedra of dimension at most two, by the block coordinates and fixed-set description. The projected chain therefore misses some interior point of every open three-cell. Its local degree at each such point is zero, so every top cellular coefficient vanishes. This proves the proposition. No uniform choice of $m$ over the whole subgroup was used.

## 7. The adjacent positive motivic degree

In fact §§1–3 hold also for $n=2q-1$ under (L), still modulo constants. On the incoming line of §1 with $p\ge2$, if $a>0$ the count of positive slots is $p+1$ and still gives a contradiction. Thus the whole weight-$q$ source there has $a=0$. Project its first differential onto the summand with positive first degree. Only the first multiplication contributes, giving restriction from $k$ to $F$ on the first internal factor tensored with identities. This is injective by [field restriction](SWAP.md#1-two-facts-about-the-coefficients), so nothing survives to page two there. For $p=1$ the same count excludes $a>0$ and the image is again constants. In localization $n-1=2(q-1)$ still suffices.

In particular the degree-three weight-two quotient for any such curve is detected in size five and needs size four for a nonzero class modulo constants. This is a detection statement in degree one of motivic cohomology. The universal vanishing test concerns only nonpositive degrees.
