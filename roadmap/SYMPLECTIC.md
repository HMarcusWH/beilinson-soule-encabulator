# The symplectic spectral sequence in degree four

26 December 2026 · Research argument for review

Write $k=\overline{\mathbb Q}$ and $A=k[E-O]$ as in [the orbit calculation](ORBIT.md). All groups are discrete and all homology is rational. Write $S_m(R)=\mathrm{Sp}_m(R)$, with $m$ the **matrix size**, even, and let $V=R^m$ have the standard alternating form $\omega$. Use $R=A$ or $k$.

**Claim.** For $m=8,10$, classes of $H_4(S_m(A))$ which lift to the homotopy quotient of the projective configuration complex have primitive image in $K_4(k(E))$ coming from $H_4(S_{m-2}(A))$. The argument uses the low-degree connectivity input in §1. The proof does not apply the local-ring stability theorem to the coordinate ring. In particular it does not assert surjectivity of the lift at size eight.

## 1. Input and spectral sequence

Use the simplicial complex $X_m(R)$ on primitive vectors modulo individual rescaling by $k^\times$. A simplex is a tuple extending to a basis of $V$ whose skew Gram matrix has entries in $k$ and whose every even principal submatrix is invertible. This condition includes nonzero pairings between distinct vertices. Use alternating simplicial chains. The **connectivity input** used below is vanishing of reduced rational homology through the following degrees.

| Ring | $m=4$ | $m=6$ | $m=8,10$ |
|---|---|---|---|
| $A$ | 0 | 1 | 2 |
| $k$ | — | — | — |

The [frame calculation](FRAMES.md) supplies these bounds and degree three at size ten. The claim about classes admitting a lift needs only degree one for $m=8,10$. Degree two gives the description of the obstruction in §5.

For the action of $S_m=S_m(R)$ the isotropy spectral sequence is
$$
 E^1_{p,q}(m,R)=\bigoplus_{[\sigma_p]}
 H_q(\mathrm{Stab}_{S_m}(\sigma_p),\mathbb Q_{\mathrm{or}})
 \Longrightarrow H_{p+q}((X_m(R))_{hS_m}),
 \qquad d^r:(p,q)\mapsto(p-r,q+r-1).
$$
It is the double complex of the group resolution with the simplicial chains of $X_m$. The abutment maps to group homology isomorphically in the indicated range and surjectively one degree higher by the other filtration. In the first filtration $F_0$ maps to the image of vertex stabilizer homology. We take homology of the pointwise stabilizer of projective vertices first, then signed coinvariants under the finite group of realizable permutations.

Each ordered **vector** tuple is classified up to $S_m$ by its Gram matrix. For even length its span splits off as a nonsingular symplectic space with a constant Gram basis. For odd length, split off the first even part. The final vector projects to a primitive vector in the complement and can be completed there to a hyperbolic plane. All nonsingular symplectic complements are standard. Indeed they have trivial determinant by the top exterior power of the form, hence are free by the classification of projectives over the Dedekind domain, and one splits planes inductively. Conversely each allowed constant Gram matrix is realized already over $k$ by this construction. For projective vertices one quotients by individual constant rescalings. Permutation groups of tuples are also unchanged from $k$.

## 2. The first three columns

Put $T=k^\times$ and $U=H_1(T)$. The stabilizer of the line of $e_1$ is a parabolic with Levi $T\times S_{m-2}$ and a Heisenberg radical with additive quotient $R^{m-2}$ and central kernel $R$. These statements follow by writing the matrices for $Re_1\oplus R^{m-2}\oplus Rf_1$ with $\omega(e_1,f_1)=1$. Scaling by $2$ in $T$ acts by $2$ on the quotient and $4$ on the centre. Thus its eigenvalues on each associated graded piece of positive radical homology are powers of $2$ strictly greater than one, by the central-extension spectral sequence and exterior powers for additive groups. This central Levi element acts as the identity on Levi homology with those coefficients by the inner-action lemma. Those terms vanish. Consequently
$$
 E^1_{0,q}=\bigoplus_j\bigwedge^j U\otimes H_{q-j}(S_{m-2}).
$$
An edge is the pair of lines $e_1,f_1$, with pointwise stabilizer the very same Levi. The swap inverts $T$ and fixes the complement. Signed coinvariants give exactly the odd $j$ summands. Its two face maps differ by that inversion. Thus $d^1$ from column one is injective with image all odd $j$ summands of column zero. In particular
$$
 E^2_{1,q}=0,\qquad
 E^2_{0,q}=\bigoplus_{j\ {\rm even}}\bigwedge^j U\otimes H_{q-j}(S_{m-2}).
 \tag{1}
$$

There is one triangle orbit. Normalize its three cyclic pairings to one, possible because $k$ is algebraically closed. Every permutation can be realized. The pointwise projective stabilizer is the product of the central $\{\pm I\}$ and the stabilizer of the three vectors, since the only individual scalings preserving the Gram matrix are the simultaneous signs. The latter is the stabilizer of a primitive radical vector in $S_{m-2}$, an extension of $S_{m-4}$ by a Heisenberg group. Its Levi inclusion induces a homology isomorphism through degree one for $m=6$ and through degree two for $m\ge8$ by the calculation below. Every permutation can be realized on the containing standard four-space while fixing the orthogonal complement. Thus the permutation action on this homology is trivial, and signed coinvariants give
$$
 E^1_{2,q}=0 \quad (q=0,1,\ m\ge6\ \text{or}\ q=2,\ m\ge8).
 \tag{2}
$$
This avoids assuming that an odd permutation acts trivially on the radical itself.

**Heisenberg check.** Write $W=R^{m-4}$. The central-extension spectral sequence of the radical $N$ has second page $\bigwedge^a_{\mathbb Q}W\otimes\bigwedge^b_{\mathbb Q}R$ with $d^2$ given by contraction using the commutator $2\omega$ and wedging the resulting central entry. In the bidegrees needed this follows by lifting two commuting entries of the quotient and taking their commutator, then multiplying by central cycles. In particular $\bigwedge^2 W\to R$ is surjective, and so is $\bigwedge^2 W\otimes R\to\bigwedge^2 R$. Therefore $H_1(N)=W$, which has zero Levi homology by the central element $-I$. This suffices at $m=6$. Assume now $m\ge8$. In $H_2(N)$ the $(1,1)$ piece is killed on taking Levi homology by the central element $-I$. The only other possible piece is $\ker(\bigwedge^2 W\to R)$.

A direct calculation shows that this kernel has zero coinvariants. Wedges between separate hyperbolic planes are killed by sign on one plane, and wedges on the same coordinate line are killed by scaling by $2$ on that line and $1/2$ on its mate. Write $D_i(a,b)=ae_i\wedge bf_i$. Shearing the $f_i$-line by $r e_i$ on a wedge of two vectors in that line yields
$$
 D_i(ra,b)-D_i(rb,a)=0
$$
in kernel coinvariants. Taking $r=1$ gives symmetry of the differences. Taking $b=1$ then gives $D_i(ra,1)-D_i(r,a)=0$. Hence each $D_i(a,b)$ may be replaced by $D_i(ab,1)$ in any kernel sum. Finally $D_i(c,1)-D_j(c,1)$ is killed by interchanging the planes. The remaining sum is zero by the kernel condition. This proves the required coinvariant vanishing. In the Levi spectral sequence all positive radical terms contributing to total degree at most two are now zero, and the Levi section protects the bottom row.

In particular the edge gives
$$
 H_1(S_2(A))\twoheadrightarrow H_1(S_4(A)),\qquad
 H_1(S_{m-2}(A))\xrightarrow{\sim}H_1(S_m(A))\quad (m=6,8,10).
 \tag{3}
$$
For $m=4$ connectedness alone gives surjectivity from vertex homology, and (1) removes the torus. For $m\ge6$ (2) also excludes the only possible further incoming differential. The maps are the usual block inclusions.

## 3. The fourth column and its transgression

Fix $m=8$ or $10$ and put $a=m-6$. Use the block action
$$
 S_a(A)\times S_6(k)\to S_m(A),\qquad X_6(k)\hookrightarrow X_m(A).
$$
Crossing with group cycles in the first factor gives a morphism of spectral sequences
$$
 H_1(S_a(A))\otimes E^r_{p,q}(6,k)\longrightarrow E^r_{p,q+1}(m,A)
 \tag{4}
$$
commuting with differentials up to a common sign. Indeed take the group shuffle with a fixed one-cycle, leaving the simplicial degree alone. Boundaries in that factor give filtered chain homotopies.

At $(p,q)=(3,0)$ the map (4) is surjective on page one. Quadruple orbits are constant, and a quadruple spans a nonsingular four-space. Its pointwise projective stabilizer is a finite sign group times $S_{m-4}(A)$. Permutations can be realized inside the four-space and act trivially on complement homology. Thus precisely the same signed orbits survive as in column three over $k$, with the homology map on each given by $H_1(S_a(A))\to H_1(S_{m-4}(A))$, surjective by (3). By (2) the source and target have zero outgoing $d^1$, and (1) excludes outgoing $d^2$. Hence (4) remains onto at this position through page three, regardless of possible incoming differentials.

We need the following target of $d^3$ in the source spectral sequence.
$$
 E^3_{0,2}(6,k)=\bigwedge^2 U.
$$
Indeed use (1) and (2) and $H_2(S_4(k))=0$. For the last fact [Schlichting, Theorem 1.1, p. 1](https://arxiv.org/pdf/2205.08021#page=1) applies to the **field** $k$ and gives $H_2(S_2(k))\simeq H_2(S_4(k))$. Suslin's formula recalled in [Hutchinson–Tao, p. 1](https://researchrepository.ucd.ie/bitstreams/0e8f7fa8-c09d-4a9a-b918-5f4364bb6117/download#page=1) identifies $H_2(\mathrm{SL}_2(k),\mathbb Z)$ with Milnor $K_2(k)$ since $k$ is algebraically closed. This vanishes rationally by Matsumoto, the number-field calculation and continuity.

At $(p,q)=(0,2)$ the map (4) on page three is consequently
$$
 H_1(S_a(A))\otimes \bigwedge^2 U
 \ \longrightarrow
 E^3_{0,3}(m,A)= H_3(S_{m-2}(A))\oplus
 \left(\bigwedge^2 U\otimes H_1(S_{m-2}(A))\right).
$$
It is the stabilization into the second summand by the vertex Levi description. There is no $d^2$ quotient by (2). Its kernel is exactly the kernel of $H_1(S_a(A))\to H_1(S_{m-4}(A))$ tensored with $\bigwedge^2 U$, by (3).

Now pass in (4) to a vector-space complement $V'$ of that kernel on $H_1(S_a(A))$. This retains surjectivity at $(3,0)$ through page three and makes the map at $(0,2)$ injective. For any surviving class in $E^3_{3,1}(m,A)$ lift to $V'\otimes E^3_{3,0}(6,k)$. Since its image has zero $d^3$, injectivity forces the lift to have zero $d^3$. Such a lift lies in $V'\otimes E^\infty_{3,0}(6,k)$ since no later differential can leave or enter that position. It is represented by products of actual degree-one group classes and classes of degree three of the source homotopy quotient. After projection to group homology the latter are ordinary group classes. Their block images thus account for the whole surviving $(3,1)$ piece.

## 4. Passage to the primitive image

Column four in total degree four comes entirely from $k$. The inclusion of constants induces an isomorphism on row zero on page one by the orbit calculation. It has a retraction by evaluation at a $k$-point of the affine curve. Evaluation preserves the defining tuples because an extending basis stays invertible and the Gram matrix is constant. The same row therefore agrees on all later pages, since there are no incoming differentials after $d^1$ and the retraction detects whether an outgoing differential vanishes on a constant class. Thus the surviving $(4,0)$ classes lift from the constant homotopy quotient.

Subtracting these constant lifts, then the products of §3, leaves filtration zero by (1) and (2). After projection to group homology the constant lifts have zero image in $K_4(k(E))$ since $K_4(k)=0$. The products have zero primitive image because the orthogonal block sum becomes a direct sum of general linear representations. Finally filtration zero comes from $T\times S_{m-2}(A)$. Mixed positive-degree products again have zero primitive image. Pure torus terms are constant. The only possible remaining contribution comes from $H_4(S_{m-2}(A))$, as claimed.


## 5. The remaining transgression

Assume $\widetilde H_i(X_m(A))=0$ for $i\le2$. The other filtration of the homotopy quotient gives the natural exact segment
$$
 H_4((X_m(A))_{hS_m})\longrightarrow H_4(S_m(A))
 \xrightarrow{\tau_m} H_3(X_m(A))_{S_m(A)}.
$$
Indeed the only possible outgoing differential from $(4,0)$ is $d^4$ to $(0,3)$, and that target has no earlier incoming differential. Thus §4 identifies a specific quotient controlling new primitive images. If $\rho_m$ denotes the map to $K_4^{(2)}(k(E))$ and $I_{m-2}=\operatorname{im}\rho_{m-2}$, there is a surjection
$$
 \operatorname{im}\tau_m \longrightarrow
 \operatorname{im}\rho_m/I_{m-2},
 \qquad \tau_m(z)\longmapsto\rho_m(z)\bmod I_{m-2}.
$$
Every block product of positive-degree classes has zero image on the right, so the surjection factors through the quotient by their transgressions. This includes the products of two degree-two symplectic classes. Thus one sufficient test at $m=8$ asks whether $\operatorname{im}\tau_8$ is spanned by the transgressions of such products and the stabilized size-six classes. No claim of that spanning property or of vanishing of the entire obstruction is made here. The size-ten case follows below.

## 6. The obstruction in size eight is genuine

Use the [frame acyclicity theorem](FRAMES.md). It gives all inputs in §1 and also degree three at size ten. Thus $\tau_{10}=0$ and $I_{10}=I_8$ by §4 and stabilization.

**Size six.** We have $I_6=0$. On the affine building of $\mathrm{GL}_6$ take dual lattices with respect to the symplectic pairing. This is a simplicial isometric involution commuting with $S_6(A)$ and fixing the standard vertex. Its fixed set is contractible by geodesic contraction, or by the convex fixed-set description in the building. A point in it lies in an invariant simplex, on which the involution negates the vertex types in $\mathbb Z/6$. There are at most four type orbits, so the fixed set has dimension at most three after barycentric subdivision. In the cellular chain model the fixed subcomplex is acyclic also with the weak topology. Each finite subcomplex contracts to the standard vertex within a finite union of apartments restricted to bounded regions, choosing for each of its finitely many simplices an apartment containing that simplex and the standard vertex. The unique geodesics agree on overlaps and remain fixed. The orbit map from $H_4(S_6(A))$ therefore factors through the fourth homology of a quotient of dimension at most three. Apply [ORBIT §4](ORBIT.md#4-the-only-possible-contribution-to-weight-two). The same reasoning kills the degree $(2,2)$ detector of [SQUARE §1](SQUARE.md#1-degree-two-is-detected-by-the-orbit-space) on this subgroup.

**Size ten.** Every primitive $x\in K_4^{(2)}(A)_{\mathbb Q}$ lifts to $H_4(\mathrm{GL}_5(A))$ by [stability](ORBIT.md#5-the-precise-rank-for-the-elliptic-case). Send that lift to $S_{10}(A)$ by the hyperbolic representation $g\mapsto g\oplus g^{-{\mathsf t}}$, using the standard pairing of a space and its dual. After forgetting the form and restricting to $k(E)$ the primitive component is $x+x^\vee=2x$. Indeed the duality involution acts by $(-1)^j$ in weight $j$ by [KRS, Lemma 9.5, p. 99](https://arxiv.org/pdf/2606.23863#page=99). The usual weight-two localization isomorphism applies to $A$. Thus
$$
 K_4^{(2)}(k(E))_{\mathbb Q}=I_{10}=I_8,\qquad I_6=0.
$$
This criterion also detects possible classes over smaller number fields by restriction. Every class over $k$ descends to some number field of definition, not necessarily to the particular field originally chosen.

**Why demanding $\tau_8=0$ would fail.** For the example curve apply the same hyperbolic map to a rank-five lift of the [Pontryagin square](SQUARE.md#3-the-square-survives-although-its-primitive-part-vanishes). In stable group homology the map is the sum with the dual, in the sense of the direct-sum operation applied after the diagonal. It acts multiplicatively for the Pontryagin product. On the degree-two primitive it gives twice its generic image since $K_2$ of the field has weight two. Thus the detector $B_{10}$ on this class is $8x\otimes x\ne0$, now writing $x$ for the degree-two symbol.

The subtraction in §4 preserves the detector on passing from size ten to size eight. Constant degree-four classes have zero detector by $K_2(k)_{\mathbb Q}=0$. A direct-sum product of degrees one and three does too, since its $(2,2)$ diagonal has a decomposable factor in every summand. In filtration zero the torus factors are constant, so a product with a positive torus degree is killed as well, including degree two against degree two. Hence some class at size eight has nonzero detector. By the same reasoning all classes from the size-eight homotopy quotient have zero detector, since at size six the detector vanishes. Exactness in §5 proves
$$
 \operatorname{im}\tau_8\ne0
 \quad\text{and in particular}\quad
 H_3(X_8(A))_{S_8(A)}\ne0
$$
for the test curve. This rules out raising the acyclicity bound indiscriminately by one degree.

**Open step.** The induced map $\operatorname{im}\tau_8\to I_8$ of §5 still has to vanish. The square above proves that the entire transgression cannot be removed. It does not show that a class of this transgression has nonzero primitive image.

## 7. A split quotient and the sign that matters

There is a stronger version of the product calculation. Let
$$
 U_0=\operatorname{im}\big(K_2(A)_{\mathbb Q}\to K_2(k(E))_{\mathbb Q}\big).
$$
The detector on $S_8$ descends to a split surjection
$$
 \operatorname{im}\tau_8\twoheadrightarrow
 (U_0\otimes U_0)^{\mathfrak S_2}\simeq\operatorname{Sym}^2 U_0.
$$
It descends by §6 and has values in the indicated symmetric tensors by naturality of primitive projection and graded cocommutativity. To see it is onto, every $u\in U_0$ lifts to $H_2(S_4(A))$ after primitive projection. Indeed apply [the stability argument](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) in degree two to lift a primitive preimage first to $H_2(\mathrm{GL}_3(A))$. Hyperbolic doubling gives $2u$ from $S_6(A)$. By [frame acyclicity](FRAMES.md), $H_2$ of the size-six homotopy quotient surjects onto $H_2(S_6(A))$. Equations (1) and (2) give $E^2_{1,1}=E^2_{2,0}=0$, so only vertex images remain. The vertex Levi contributes $H_2(S_4(A))$ after primitive projection since mixed products are decomposable and the torus is constant.

Choose a linear lift of $U_0$ to $H_2(S_4(A))$. Under block sum to $S_8(A)$ the product of lifts of $u,v$ has detector $u\otimes v+v\otimes u$ by the diagonal. Its primitive image is zero. On symmetric tensors the linear product map followed by $\tau_8$ and divided by two is a section with zero image in $I_8$.

Now let $\iota$ be the involution $[-1]$ of the elliptic curve, distinct from matrix duality. It fixes $O$ and acts on all the maps here. Both $U_0$ and $I_8$ are odd for $\iota$. Indeed in Weierstrass coordinates $A$ is finite free of rank two over $k[t]$, the ring of the affine quotient. Transfer sends $K_j(A)$ to $K_j(k[t])=K_j(k)=0$ rationally for $j=2,4$. After generic restriction, pulling transfer back is $1+\iota$ by the quadratic field decomposition. This uses homotopy invariance for the regular ground field and restriction of scalars for a finite flat map. Thus the assertion holds for all generic images in these degrees.

Choose the degree-two lift equivariantly by averaging. Then the split summand constructed above is **even**. In particular the unbounded square does not decide the remaining map
$$
 \boxed{(\operatorname{im}\tau_8)^-\twoheadrightarrow
 K_4^{(2)}(k(E))_{\mathbb Q}.}
$$
Vanishing of this map would suffice. Proving its domain zero is a stronger sufficient test. There is no proof of either assertion here.

**Further reduction, 26 December 2026.** The [join argument](JOINS.md) and [period calculation](PERIODS.md) give graph generators of the ambient coinvariants. The [interpolation argument](PARITY.md) isolates the sign on each level separately and exhibits part of the kernel on the example. The boxed map is still open.
