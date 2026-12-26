# Changing one lattice at a time in the elliptic symplectic calculation

26 December 2026 · Research proof for review · [Frames](FRAMES.md) · [Interpolation](PARITY.md) · [Primitive projection](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters)

Use $k=\overline{\mathbb Q}$, an elliptic curve $E/k$ with origin $O$, $A=k[E-O]$, $F=k(E)$ and rational homology of discrete groups. Write $G_m=\mathrm{Sp}_m(A)$, with $m$ the **matrix size**. Project primitives to weight two over $F$.

**Result.** Matrix size six suffices in the symplectic approach if we allow one extra point at a time. Each connecting cylinder uses two embeddings into $G_6$, conjugate by a matrix integral outside one extra affine point. One can omit any prescribed finite set of points. The resulting map onto $K_4^{(2)}(F)_{\mathbb Q}$ factors through a kernel in degree **three**, given in (2). The map still needs to be killed.

## 1. The two completions

Write $H$ for a standard hyperbolic plane. For an affine point $p$ with ideal $I$, put
$$
 N_m=H^{m/2-1}\perp(Ae\oplus I f),\qquad \omega(e,f)=1 .
$$
Take the final plane in its rational span. For a lattice $N$, write $N^\sharp$ for its pairing dual. Put
$$
 K_m(p)=\ker\big(\operatorname{Aut}(N_m,\omega)
       \longrightarrow\operatorname{Aut}(N_m^\sharp/N_m)\big).
$$
The discriminant module is $(I^{-1}/A)e\oplus(A/I)f$. A self-dual lattice between $N_m$ and $N_m^\sharp$ amounts to a line in this two-dimensional $k$-space. Indeed localization at $p$ gives the perfect alternating discriminant pairing with values in $I^{-1}/A$. Use the two coordinate lines. They give $Ae\oplus Af$ and $I^{-1}e\oplus If$ in the last plane.

Both completions are standard. A symplectic projective module with perfect form is free here by its trivial determinant and the Dedekind classification, and one splits off hyperbolic planes. Choose symplectic identifications with the standard lattice, acting only on that last plane. This gives
$$
 j_0,j_1:K_m(p)\longrightarrow G_m,\qquad
 j_1=\operatorname{Ad}(g_p)j_0
 \quad\text{over }F .                                             \tag{1}
$$
The matrix $g_p$ is integral at every affine point other than $p$. Use compatible choices as the size increases by adding planes in front. Any ordered pair of distinct lines works. Indeed the action of the isometries of the final plane on the discriminant contains both elementary subgroups by upper shears with entries in $I^{-1}$ and lower shears with entries in $I$. They realize every scalar on reduction in local coordinates. Thus the action contains $\mathrm{SL}_2(k)$, transitive on ordered pairs of different lines.

Let $D$ be the set of all affine points outside an arbitrary finite exclusion. On group homology set
$$
 W_p=\ker\big(H_3(K_6(p))\longrightarrow H_3(K_8(p))\big),\qquad
 W=\ker\left(\bigoplus_{p\in D} W_p
       \xrightarrow{\ \sum(j_{1*}-j_{0*})\ } H_3(G_6)\right).       \tag{2}
$$
There is a surjection
$$
                      W\longrightarrow K_4^{(2)}(F)_{\mathbb Q}. \tag{3}
$$
Represent a finite input by three-cycles $z_p$ and choose a four-chain $v$ over $G_6$ with $dv=\sum(j_1-j_0)z_p$. Over $F$ subtract the conjugation prisms of the $z_p$ from $v$ and project the resulting cycle to primitives. The prism is the ordinary bar homotopy $P_p$ of (1), with $dP_p+P_pd=j_1-j_0$. Concretely, the conjugating matrix gives a natural transformation between the two one-object functors. Subdivide the product of a simplex with the oriented interval at each successively changing vertex, with product orientation giving the stated homotopy.

Changing the filling adds a class from $H_4(G_6)$, whose primitive projection vanishes by [SYMPLECTIC §6](SYMPLECTIC.md#6-the-obstruction-in-size-eight-is-genuine). Changing a representative by $db_p$ allows changing $v$ by $(j_1-j_0)b_p$, giving only a boundary by the homotopy identity. This construction works on the larger kernel obtained by omitting the restrictions $W_p$. We prove surjectivity on the indicated subgroup.

## 2. Descend the entire Gram matrix

Use [PARITY §§1–5](PARITY.md#1-prepare-the-eight-columns) with $t$ the Weierstrass horizontal coordinate and $R=k[t]$. Start with its generators of
$$
                 C=H_3(X_8(A))_{G_8}.
$$
Use the actual eight columns $S,x,y$ after the first three moves, before passing to graph periods. Their determinant $d$ has simple zeros in distinct $t$-fibres, off branch fibres and away from every fibre meeting the six-column Pfaffian $f_S=0$. Every seven columns are unimodular. The first seven have Gram matrix over $R$.

Move $y$ once more. Prescribe arbitrary constant pairings $c$ of the new column $z$ against $S,y$. As in [PARITY §2](PARITY.md#2-interpolation-while-moving-one-vertex), the pairing $q'=\omega(z,x)$ is free modulo $d$. Interpolate its required values at the zeros of $d$ by a polynomial in $t$, and allow the addition of
$$
              \prod_{d(a)=0}(t-t(a))\,h(t)
$$
with $h$ an arbitrary polynomial of sufficiently large bounded degree. This gives an affine space of choices. The new determinant is
$$
             d'=\pm f_S q' + \ell(c_S)\in R ,
$$
where $\ell$ is linear over $R$ in the pairings against $S$.

We may make $d'$ nonconstant, with simple zeros, avoiding the branch fibres, the fibres meeting $d f_S=0$ and all prescribed excluded points. In fact at a zero of $d$ the two old hyperplanes agree, and pairing against $S,y$ allows $z$ outside this hyperplane as in [PARITY §2](PARITY.md#2-interpolation-while-moving-one-vertex). This gives $d'\ne0$ on the whole fibre. At a zero of $f_S$, the full determinant functional on the pairings against $S,x$ is nonzero by unimodularity. Its last coefficient is zero, so the first six constants suffice. Elsewhere away from the interpolation fibres the last entry varies freely, including arbitrary first jets on the $t$-line. Avoiding multiple roots there uses two linear conditions at a varying point of a curve. Require a nonzero high coefficient as well.

Each transversal triple from $S$ with $y,z$ must be a simplex. For its even Pfaffians the conditions are proper linear exclusions on $c$ by expansion at $z$. Off the interpolation fibres the new column varies over the full space at every point, and failure of independence with four old columns has codimension four. At zeros of $d$, $d'\ne0$ puts $z$ outside the old hyperplane. At the other point of such a fibre, the seven pairings against $S,y$ still vary freely, so membership in a fixed four-space is a proper exclusion. The finitely many requirements and the complements of the incidence closures intersect in a nonempty open. Joining the edge from $y$ to $z$ with the other three differences preserves the homology class. All four-column transversals involving $z$ have perfect constant Gram matrix, so they are automatically unimodular.

This proves descent of the **whole Gram matrix**. It does not imply descent of a configuration of vectors up to $G_8$.

## 3. Change one discriminant line at a time

Let $B_R$ be the abstract free rank-eight lattice on the columns with this last Gram matrix. At each root of $d'$ on the $t$-line the discriminant is a two-dimensional residue space. For example, split off three perfect planes locally. Such planes exist since a Pfaffian of valuation one forces residual rank six, by splitting all available planes first. The last plane has pairing of valuation one. Away from the roots the form is perfect.

Put $B=B_R\otimes_R A$. The actual columns give a self-dual overlattice of $B$ in its rational span. Choose another by extending a self-dual overlattice over $R$, using one line at each root. The choices over $A$ are independent at the individual points over the roots, by the direct sum decomposition of $B^\sharp/B$. Connect the two lattices by changing one line at a time. At each step all transversal quadruples remain simplices since their Gram matrices are perfect. Identifications of the self-dual lattices with $A^8$ are unique up to $G_8$. The join in the lattice coming from $R$ gives zero in $C$ by [PERIODS §3](PERIODS.md#3-a-family-of-zero-periods).

For two consecutive lattices their intersection $N$ has precisely the discriminant at the changed point $p$. It is isometric to $N_8$ in §1. Indeed, relative to the first self-dual lattice it is the inverse image of a hyperplane modulo $p$. A constant symplectic change of basis moves this to the coordinate hyperplane. The two completions can then be moved to the standard ordered pair by §1.

Use the complex $Z_m(p)$ of lines on vectors of $N_m$ with the usual good Gram condition, requiring fibrewise independence everywhere off $p$ and independence **after quotienting by the radical** at $p$. Rescale by constant units. This complex maps to both completed frame complexes. At $p$ the kernels of reduction into either completion lie in the radical, as seen in the last plane. All transversal quadruples in the common lattice satisfy this stronger condition by perfection of their Gram matrices. Hence
$$
 \bigoplus_{p\in D} H_3(Z_8(p))\xrightarrow{\ \sum(j_1-j_0)\ } C
                 \quad\text{is onto}.                            \tag{4}
$$
Here $j_i$ also denotes the corresponding map of complexes. This assertion concerns changes of the image in coinvariants. No homology invariance under changing the line has been assumed.

## 4. Degree three of the two homotopy quotients

Use the double complexes
$$
 \mathcal B=C_*((X_8(A))_{hG_8}),\qquad
 \mathcal B_p=C_*((Z_8(p))_{hK_8(p)}),
$$
with the ordinary, unaugmented simplicial chains and group resolution as in [SYMPLECTIC §1](SYMPLECTIC.md#1-input-and-spectral-sequence). A vertex in the first standard plane gives maps
$$
 H_3(G_6)\xrightarrow{\ \sim\ }H_3(\mathcal B),\qquad
 H_3(K_6(p))\twoheadrightarrow H_3(\mathcal B_p).               \tag{5}
$$
The arrows commute with each $j_i$. Here are details, in particular for the lattice with discriminant.

**Orbits.** For $Z_m(p)$ a tuple is classified by its Gram matrix up to the individual rescalings. Perfect planes split off. For an odd tuple, the last vector after orthogonal projection pairs onto $A$ by the independence condition, also at $p$, so it splits off with a mate. Every remaining lattice is of the form $N_r$, using the hyperplane argument of §3 in a completion. An isometry matching vector tuples may be corrected on this remaining summand to act trivially on the discriminant by §1. The induced discriminant action preserves the alternating pairing, so the two elementary subgroups suffice. The maximum length is $m-2$, and the tuples and allowed permutations are exactly those for a standard $(m-2)$-space over $k$.

**Connectedness for $m=4,6$.** For two vertices choose a further vector independent with each off $p$, with the same requirement in the nonsingular quotient at $p$. Use a finite-dimensional space of module generators. At a varying point off $p$ failure has codimension $m-1$, and at the single point $p$ the quotient has dimension at least two. For each of the two resulting independent pairs the pairing map onto $A^2$ is surjective by the fibre tests. A vector pairing to one with each connects that pair by two good edges.

**First columns.** For these sizes and eight, use the orbit spectral sequence. The first two columns give [SYMPLECTIC (1)](SYMPLECTIC.md#2-the-first-three-columns) with $K_{m-2}(p)$ in the complement. Indeed the vertex Levi is $k^\times\times K_{m-2}(p)$. Its Heisenberg radical has additive quotient $N_{m-2}$ and centre parameter $A$, from the standard shear formulas on the split plane and its orthogonal complement. All the shears act trivially on the discriminant since their changes on dual vectors are integral in the lattice. Scaling by two on the chosen line kills positive radical homology in the Levi calculation. The edge has just this Levi as pointwise stabilizer, and the swap inverts the first factor. Write $U=H_1(k^\times)$. The surviving vertex terms after this differential are
$$
           \bigoplus_{j\ {\rm even}}\bigwedge^j U
                   \otimes H_{a-j}(K_{m-2}(p))\qquad(q=a)
$$
and column one is zero. Connectedness and the edge surjection to group homology in degree one now give
$$
 H_1(K_2(p))\twoheadrightarrow H_1(K_4(p))
                   \twoheadrightarrow H_1(K_6(p)).
$$
The same statements for the perfect lattices are in [SYMPLECTIC §2](SYMPLECTIC.md#2-the-first-three-columns).

**Size eight.** A triangle has the same signed calculation through stabilizer degree one as in the perfect case. Its pointwise stabilizer up to the simultaneous central sign fixes a radical vector after the first plane splits. The new Heisenberg group has abelianization $N_4$ since the remaining lattice contains a perfect plane, hence commutators span the centre. The negative identity on $N_4$ need not act trivially on the discriminant. To check the required vanishing of coinvariants directly, the negative identity on the standard plane kills that plane. For any vector $w$ in the last summand a shear fixing the first basis vector of the standard plane changes its mate by $w$ up to an entry in the standard plane. This is the integral symplectic transformation sending $b$ to $b+w$ and $x$ in the last summand to $x+\omega(w,x)a$ when $\omega(a,b)=1$. It fixes the discriminant. Hence the remaining coinvariants vanish too. Permutations act through the split standard four-space and trivially on complement homology. Thus the signed triangle term in bidegree $(2,1)$ is zero.

The constant six-space maps into both frame complexes, inducing isomorphisms on the first-page orbit row through column four. Indeed all these tuples have length at most five. Thus it surjects on the surviving $(3,0)$ piece. Explicitly, after the first differential the only possible tests are a differential to column one, which is zero, and one to $(0,2)$. In the constant source the latter target is $\bigwedge^2 U$ since $H_2(\mathrm{Sp}_4(k))=0$ by [SYMPLECTIC §3](SYMPLECTIC.md#3-the-fourth-column-and-its-transgression). The triangle term above gives no earlier quotient, and the inclusion into the target vertex term is injective. This proves the claimed surjection. The constant frame complex has zero reduced homology through degree three by a generic cone. Thus its degree-three homotopy quotient homology is $H_3(\mathrm{Sp}_6(k))$, already generated by $\mathrm{Sp}_4(k)$ fixing the first plane by [Schlichting, Theorem 1.1](https://arxiv.org/pdf/2205.08021#page=1). In particular all these lifts are vertex images.

It remains to consider the vertex term $\bigwedge^2 U\otimes H_1(K_6(p))$. Lift the second factor from $K_2(p)$ and use the cross product with the constant six-space on the other planes. The first factor maps through degree two of the constant homotopy quotient, zero since $H_2(\mathrm{Sp}_6(k))=0$. Hence these vertex classes vanish. The same argument applies to the perfect case. This proves both surjections in (5).

For injectivity in the perfect case the only possible incoming differentials beyond the edge are from $(2,2),(3,1),(4,0)$. The first is zero and the second has image only in the mixed vertex summand by [SYMPLECTIC §§2–3](SYMPLECTIC.md#2-the-first-three-columns). Any incoming differential from $(4,0)$ is from constants by [SYMPLECTIC §4](SYMPLECTIC.md#4-passage-to-the-primitive-image). On the constant side the vertex $H_3(\mathrm{Sp}_6(k))$ injects after augmentation to $H_3(\mathrm{Sp}_8(k))$ by the same field stability theorem, and the mixed term already dies by the product argument. This proves (5).

## 5. Lifting the actual primitive class

Write $a:\mathcal B\to C_*(G_8)$ for augmentation of the simplicial direction, and $a_p$ for the analogous map at $p$. Use the cone convention
$$
          d(x,b)=(dx+ab,-db).
$$
By [frame acyclicity](FRAMES.md), $H_4(\operatorname{Cone}(a))=C$. Indeed taking simplicial homology first in this augmented double complex leaves no terms below shifted simplicial degree four, and degree four gives exactly the coinvariants of the reduced third homology. A simplicial three-cycle in group degree zero represents the corresponding cone class in the second coordinate.

Take $x$ a four-cycle over $G_8$ representing any desired primitive image, possible by [SYMPLECTIC §6](SYMPLECTIC.md#6-the-obstruction-in-size-eight-is-genuine). Write $\Delta=j_1-j_0$ on all compatible complexes. By (4), choose finitely many simplicial three-cycles $L_p$ in group degree zero of $\mathcal B_p$ so that $(x,0)$ and $(0,\sum\Delta L_p)$ are homologous in the cone. Hence there exists $b\in\mathcal B_4$ with
$$
           db=\sum\Delta L_p,\qquad ab\sim x .
$$
Crucially $a_p L_p=0$ on chains. Use (5) to choose group cycles $z_p$ over $K_6(p)$ and chains $u_p$ in $\mathcal B_p$ such that
$$
                 L_p=i_p z_p+du_p,
$$
where $i_p$ is the vertex map. Thus the stabilization of $z_p$ bounds $-a_p u_p$ in $K_8(p)$, so $[z_p]\in W_p$. The chain $b'=b-\sum\Delta u_p$ has boundary $i\sum\Delta z_p$ with $i$ the perfect vertex map. Injectivity in (5) gives a four-chain $v$ over $G_6$ with $dv=\sum\Delta z_p$. This proves membership in (2), allowing cancellations between different points.

The cycle $b'-iv$ has zero primitive image after augmentation by [SYMPLECTIC §4](SYMPLECTIC.md#4-passage-to-the-primitive-image) and size-six vanishing. Over $F$ the prism identity gives
$$
        \Delta a_p u_p=dP_p a_p u_p-P_p\operatorname{stab}(z_p).
$$
The conjugating matrices act on the last plane, so the last prism is the stabilization of the size-six prism. It follows that $x$ and $v-\sum P_p z_p$ have the same primitive image. This proves (3). No acyclicity estimate for $Z_8(p)$ was needed.

## 6. Scope and an obstruction to stronger claims

Projection in (3) is essential. On the example in [SYMPLECTIC §§6–7](SYMPLECTIC.md#6-the-obstruction-in-size-eight-is-genuine) one can instead start with a class having nonzero degree $(2,2)$ detector. For this variant one needs vanishing of the detector on the augmentation of $H_4(\mathcal B)$. In the proof of [SYMPLECTIC §§3–4](SYMPLECTIC.md#3-the-fourth-column-and-its-transgression) the discarded terms are constants, products with a positive-degree constant factor, and size-six images. The first two have zero detector because $K_2(k)_{\mathbb Q}=0$ and the detector projects each degree-two component to primitives, killing products of degree-one classes. The size-six images have zero detector by the dimension argument there. Thus the same proof produces inputs of (2) with nonzero detector. In particular full injectivity of $H_3(K_6(p))\to H_3(K_8(p))$ outside a finite set cannot be the answer on this example.

Choose the exclusions invariant under inversion and omit the fixed points. Transport the choices of §1 on each pair of points by inversion. All maps then commute with inversion. The target in (3) is odd by [the quadratic transfer](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters). Hence only $W^-$ is needed. It remains to kill the primitive images of the cycles
$$
                        v-\sum_{p\in D}P_p z_p
$$
for that subspace. The vertex filler alone need not be a cycle, so size-six vanishing over $A$ does not give this conclusion.
