# The elliptic obstruction in ordinary building homology

26 December 2026 · [Arithmetic background](trackC.md) · [Quadratic endomorphism](CORRECTION.md#5-the-endomorphism-at-a-quadratic-point) · [Inverse via transfer](TRANSGRESSION.md)

**Research argument for review.** Let $E$ be an elliptic curve over a number field with rational origin $O$. Extend constants to $k=\overline{\mathbb Q}$ and write $A=k[E-\{O\}]$, $F=k(E)$. For $n\ge4$ let $G_n=\mathrm{GL}_n(A)$ act on the affine building $X_n$ of $\mathrm{GL}_n(F_O)$ at the origin. Write $Y_n=G_n\backslash X_n$. All homology and $K$-groups below are rational.

**Theorem.** For every $n\ge4$ the stabilization followed by projection to the primitive weight-two group
$$
 H_4(G_n)\longrightarrow K_4^{(2)}(F)
$$
factors through the **image** of $H_4(G_n)\to H_4(Y_n)$. Equivalently a group cycle with zero class in the ordinary orbit space has zero weight-two image. In particular ranks at most four give zero, since $\dim X_4=3$. The proof uses the cellular diagram of §1, including its map to the field, and a product argument in §4 to control lower filtration terms in every rank.

**Scope.** This does not assert surjectivity onto orbit homology or that the map out of the image is zero for $n\ge5$. Nor does it bound the ranks of classes over the punctured curve by their ranks over its field. These distinctions matter even for $E:\theta^2=y^3+17$.

## 1. The cellular diagram

All spectra below are rationalized. We use homotopy $K$-theory $KH$, only its functoriality, Morita invariance, invariance under nilpotent ideals, and agreement with $K$ for fields. See Weibel, [IV.12.3.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=369) and [IV.12.5](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=371). For a small linear category one can apply $K$ to its additive idempotent completion with split exact structure, then form $KH$ by the usual polynomial simplex construction. Equivalences and functors represented by matrices then act in the usual way.

Put $G=G_n$. The contractible affine building $X=X_n$ of $\mathrm{GL}_n(F_O)$ has a type-preserving action of $G$, since $A^\times=k^\times$. Use the type order on each cell. Write $\mathcal G_p$ for the action groupoid on $p$-simplices, so arrows $\sigma\to\tau$ are the elements $g\in G$ carrying $\sigma$ to $\tau$. The realization of $B\mathcal G_\bullet$ is the homotopy quotient of $X$ and hence equivalent to $BG$.

Define a $k$-linear category $\mathcal A_p$ with the same objects whose space of maps from $\sigma$ to $\tau$ is the **linear span in $\operatorname{Mat}_n(F)$** of the arrows above. Composition is multiplication of matrices. Face maps give linear functors by restriction, with each arrow retaining the same matrix. There is a diagram of semisimplicial spectra
$$
 \Sigma^\infty_+ B\mathcal G_\bullet\longrightarrow
 KH(\mathcal A_\bullet)\longrightarrow K(F),
 \tag{1}
$$
with constant right side. The first map includes objects and isomorphisms into $K$, then maps to $KH$. The second sends every object to $F^n$ and every arrow to its matrix, using $KH(F)\simeq K(F)$. In particular the realized composite followed by the augmentation of the constant diagram is the standard representation map. Passing to spectra is important here. The rational homotopy of the left side in positive degrees is group homology, while the right side gives the primitive projection. Indeed addition of representations is direct sum, and the canonical stable map from the infinite loop space to its spectrum is the identity on rational homotopy and kills positive-degree Pontryagin products.

For each orbit the corresponding component of $\mathcal A_p$ is equivalent to the one-object linear category of the algebra $\Lambda_\sigma$ of endomorphisms of the corresponding bundle with its lattice chain at $O$. To see this, a vertex is a bundle trivialized off $O$, with its lattice defined up to simultaneous twist at $O$. The additional lattices of a simplex are a flag in the fibre there. A matrix stabilizing the homothety classes preserves the actual lattices by the determinant condition. Endomorphisms are matrices regular away from $O$ preserving the lattices at $O$. This is a finite-dimensional algebra, as it is a subalgebra of endomorphisms on the projective curve. Its units are the stabilizer and span it, since subtraction of a suitable scalar makes any element invertible. This proves the assertion. These descriptions also follow directly by gluing the lattices at $O$ to the trivial bundle on $E-\{O\}$.

The algebra modulo its radical is of the form
$$
 \Lambda_\sigma/\mathrm{rad}\,\Lambda_\sigma
       \simeq \prod_i\operatorname{Mat}_{m_i}(k).
$$
Here $m_i$ are multiplicities of isomorphism classes in the indecomposable splitting of the flagged bundle. This is Krull–Schmidt in an idempotent complete category with finite-dimensional endomorphisms over an algebraically closed field. Thus $KH(\mathcal A_p)$ is a sum of copies of $K(k)$ indexed by orbits and their simple factors. Infinite direct sums here mean filtered unions over finite selections of components.


In the skeletal spectral sequence for the middle term, the row of degree $q$ is the cellular chain complex with coefficients
$$
 D(\sigma)\otimes K_q(k)_{\mathbb Q},\qquad
 D(\sigma)=K_0(\Lambda_\sigma)_{\mathbb Q}.
$$
Here chains are direct sums over orbits of cells with maps induced by passage to faces. Indeed $KH(\Lambda_\sigma)$ is a sum of copies of $K(k)$ and the external product with $D(\sigma)$ gives the asserted isomorphism by nil-invariance and Morita invariance. This description is natural even if a face map does not preserve radicals. The space $D(\sigma)$ is freely generated by the indecomposable types of the flagged bundle. An idempotent acts as the class of its image summand and passage to a face forgets flag structure or changes lattice, splitting summands further if needed.

Split $D$ into the constant summand generated by $[1]$ and a complementary system $D'$ using generic rank divided by $n$. Thus $D'$ also identifies with the quotient by $[1]$. Write $H_i(D)$ for the homology of orbit chains with these coefficients.

## 2. Decompositions of a lattice chain

For each cell take ordered decompositions of its flagged bundle into $b$ nonzero summands, up to isomorphism, equivalently up to the cell stabilizer. Denote the free rational coefficient system on these by $P_b$. Face maps transport decompositions. We use a sequence
$$
 R_4\to R_3\to R_2\to D'\to0. \tag{2}
$$
Here $R_2$ is the alternating quotient of $P_2$, with generator $[U,V]$ mapping to $[U]$ modulo $[1]$. The system $R_3$ is the symmetric quotient of $P_3$, mapped by
$$
 [U,V,W]\longmapsto[U,V\oplus W]+[V,U\oplus W]+[W,U\oplus V].
$$
For an ordered decomposition into four summands $U_1,\ldots,U_4$, let $b_{ij}$ denote its triple obtained by merging summands $i,j$. Send the two-dimensional space of formal differences of the three expressions
$$
 b_{12}+b_{34},\qquad b_{13}+b_{24},\qquad b_{14}+b_{23}
$$
to the corresponding differences in $R_3$. Thus $R_4$ is $P_4$ tensored with that two-dimensional permutation subrepresentation of $S_4$ and then taken modulo simultaneous permutation.

We need exactness at $D'$ and $R_2$ only. For a fixed cell, a decomposition up to automorphism amounts to a partition of the multiset of indecomposable occurrences into ordered parts. This follows by matching isomorphic summands and summing the isomorphisms. First distinguish all occurrences. Write a cut as $[I]$, with $[I^c]=-[I]$. The triple relations give $[I\cup J]=[I]+[J]$ for disjoint parts with nonempty complement. Thus singleton cuts generate with only their total sum zero, as is verified by mapping to the free space on the occurrences modulo the total vector. This includes one and two occurrences. Taking rational coinvariants by permutations of identical occurrences preserves exactness. The three pairings of four parts have the same image in $R_2$, since complementary merged cuts cancel and the four singleton cuts occur once each. Hence (2) is a complex. No exactness in higher resolution degrees is needed.

The chain complex for $P_b$ is a sum over ordered decompositions
$$
 A^n=U_1\oplus\cdots\oplus U_b
$$
up to $G$. For each choice take the subcomplex of $X$ of lattice chains split by this decomposition, modulo $\prod_i\mathrm{Aut}_A(U_i)$. Indeed specifying a decomposition of a flagged bundle is precisely specifying such a decomposition off $O$ whose idempotents also preserve the lattice chain. This description accounts for the orbits of the choices as well as of the cells.

The split subcomplex is the product of the buildings for the individual summands and $\mathbb R^{b-1}$, with the latter recording relative lattice scales. One can see this in the norm description of the affine building. A split norm is the minimum of the norms of the components, defined up to simultaneous translation. On each component choose a representative modulo translation by fixing its determinant norm. The remaining translations are the $b-1$ relative scales. In each apartment adapted to the splitting these are the usual block coordinates on the real apartment. Such apartments cover the split subcomplex by taking adapted bases for each constituent lattice chain. These descriptions glue, since restricting the norm recovers each component. The product group acts trivially on relative scales because determinants are constant units. For cellular homology one can use the weak topology on products of cells. On every product of compact cells the block coordinates give a finite polyhedral subdivision, and conversely each compact simplex in adapted apartments projects into finitely many cells. The contraction of relative scales is continuous in this model, and the same cellwise description applies after quotienting. In particular $H_0(P_b)$ is freely indexed by ordered positive ranks and determinant classes in $B=\operatorname{Pic}(A)$ totaling $(n,0)$ by the classification of projectives over Dedekind domains. Merging adds both labels.

We also need $H_1(P_b)=0$ for $b=1,2$. Every projective summand of rank $r$ is a sum of $r$ copies of some invertible module, by the classification of projectives over Dedekind domains and divisibility of $\operatorname{Pic}(A)\simeq E(k)$. Thus each building quotient here is that for $\mathrm{GL}_r(A)$, after a choice of generic frame. For $r=1$ it is a point. For $r=2$ the quotient tree is contractible by Takahashi's fundamental domain for a punctured elliptic curve, as recalled in [Knudson, Theorem 4.1](https://arxiv.org/pdf/math/9809173#page=6).

For $r\ge3$ use the edge surjection from $H_1(\mathrm{GL}_r(A))$ to the first homology of the orbit space, killing stabilizer classes. A Dedekind domain has stable range at most two. By [Vaserstein stability, Weibel III, Remark 1.2.5 and Lemma 1.3.2](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.III.pdf#page=3), $\mathrm{GL}_r(A)/\mathrm E_r(A)\simeq K_1(A)$ for $r\ge3$, and elementary matrices are commutators. We do not assume $SK_1(A)=0$. This $K_1$ is generated by scalar automorphisms of invertible modules. Indeed its image in $K_1(F)$ consists of determinants in $k^\times$. By localization its remaining generators come from $K_1(k)$ at closed points, all rational. For a point $x$ and scalar $u$, the resolution of its skyscraper sheaf by $A$ and the point ideal $I_x$ gives the difference of the scalar automorphisms on $A$ and on $I_x$ by additivity. Equivalently, the exact functor from finite-dimensional $k$-spaces sending $V$ to $V\otimes_k k(x)$ is resolved by the two exact functors $V\mapsto V\otimes_k A$ and $V\mapsto V\otimes_k I_x$. Use the identification of $G_1(A)$ with $K_1(A)$ by regularity. Any such line is a direct summand of $A^r$ and the automorphism acting scalarly there and trivially on the complement fixes a split lattice. Thus the edge surjection is zero, proving the assertion. This argument also kills the constant summand in $H_1(D)$.

## 3. Vanishing of the first row homology

**Claim.** $H_1(D)=0$ for every $n\ge4$.

We have $H_1(R_2)=0$ since $R_2$ is a rational permutation summand of $P_2$. It remains to show exactness at the middle of
$$
 H_0(R_4)\longrightarrow H_0(R_3)\longrightarrow H_0(R_2).
$$
Indeed, lift a $D'$ one-cycle to $R_2$. Its boundary lifts to an $R_3$ zero-chain by (2). Given the asserted exactness, subtract an $R_4$ image from this zero-chain to make it an $R_3$ boundary. Correct the original lift by the image of the corresponding $R_3$ one-chain. It is now an $R_2$ cycle and bounds. Together with $H_1(P_1)=0$ this proves the claim.

We prove the required exactness by algebraic duality. Put $N=(n,0)$. A functional on $H_0(R_3)$ reads as $f(x,y)$ on the first two labels of a triple $x,y,N-x-y$ of positive ranks. It is symmetric in all three slots. Killing the four-part differences gives
$$
 f(x,y)+f(x+y,z)=f(x,y+z)+f(y,z)
 \quad\text{if }\operatorname{rk}(x+y+z)<n.
$$
This compares the pairings of $x,y,z,N-x-y-z$. We shall write $f(x,y)=g(x)+g(y)-g(x+y)$ with $g(N-x)=-g(x)$, exactly a functional pulled back from the cuts.

For the construction temporarily forget the complement condition. Use subscripts for ranks, with $a,b,c\in B$ the determinant labels. Subtract an ordinary coboundary with $g_1=0$ and $g_2(a)=-f_{11}(a,0)$ to normalize $f_{11}(a,0)=0$. This preserves symmetry in the first two slots and associativity. The equation for three rank-one inputs, with last determinant zero, gives
$$
 f_{21}(b,a)=f_{11}(a,b)+f_{21}(a+b,0).
$$
Substitution with the last determinant arbitrary proves the usual two-cocycle identity for $f_{11}$ on $B$. By symmetry this cocycle is a coboundary of a function $h$ on $B$. Indeed the abelian extension by $\mathbb Q$ splits by tensoring it with $\mathbb Q$ and retracting onto the embedded kernel. Subtract the coboundary with $g_1=g_2=h$ to kill $f_{11}$.

Suppose all pairs of total rank below $r$ have been killed, with $3\le r<n$. Then $f(x+y,z)=f(x,y+z)$ for triples of total rank $r$. For fixed total label $s$ this makes the value independent of the decomposition. Refine either part of rank at least two to reach a cut of rank one. Any two rank-one cuts $x,z$ are related through the triple $x,s-x-z,z$. Subtract the coboundary supported in rank $r$ whose $g_r$ is the negative of that common value. Induction constructs $g$.

Return to the original symmetric triple function. Swapping the second and third slots gives $g(y)+g(N-y)=g(z)+g(N-z)$ whenever the ranks of $y,z$ sum to less than $n$. The quantity is constant since all rank-one labels are connected in this way, as is every label of rank at most $n-2$, and the remaining labels are complements of rank-one labels. Subtract the constant times $\operatorname{rk}(x)/n$ from $g(x)$. This preserves its coboundary and gives the required complement condition. This finishes the proof of the claim.

## 4. The only possible contribution to weight two

Filter the realization in the middle of (1) by the dimension of cells. Its spectral sequence has
$$
 E^2_{p,q}=H_p(D)\otimes K_q(k)
$$
and differential of bidegree $(-r,r-1)$ on page $r$. It is first quadrant because the levelwise spectra are sums of copies of $K(k)$. Over $\overline{\mathbb Q}$ the groups $K_2(k)$ and $K_4(k)$ vanish rationally by the number-field calculation and continuity, as in [Track C](trackC.md). Thus among terms of total degree four with $p<4$ only $(3,1)$ could contribute, by §3.

Every class in $E^2_{3,0}$ lifts to degree three of the realization. No differential enters, and the two possible targets are zero by $H_1(D)=0$ and $K_2(k)=0$. These lifts, multiplied by $K_1(k)$, span the surviving quotient of $E^2_{3,1}$. In detail, tensoring with a finite-dimensional $k$-space acts on the additive completions in (1) and commutes with the face functors. It gives the filtered module action of $K(k)$ on the realization, compatible with the map to $K(F)$. This is the external product at each polynomial simplex, followed by realization. On the second page the product from $(3,0)$ with $K_1(k)$ is the ordinary tensor map by the description of $D$. Possible incoming differentials at $(3,1)$ can only take a quotient of that span. There is no lower piece of total degree four left.

In $K_4(F)$ all these products have weights at least three, since $K_1(k)$ has weight one and $K_3(F)$ has only weights two and three by [KRS, Proposition 10.5(iii) and the Milnor splitting, pp. 101–102](https://arxiv.org/pdf/2606.23863#page=101). Thus projection to weight two kills filtration three of the middle realization.

The edge in total degree four on the left of (1) is precisely the map to ordinary orbit homology. Indeed row zero has one copy of $\mathbb Q$ per cell orbit, and no differential enters its $(4,0)$ position after page one. Its map to the middle row zero sends each generator to the object class $[1]$. A class with zero orbit image lies in filtration at most three, which the first arrow preserves. The preceding paragraph therefore proves the theorem.

## 5. The precise rank for the elliptic case

Write $A_0$ for the affine coordinate ring over the original number field and $F_0$ for its field of fractions. The map $K_4^{(2)}(A_0)\to K_4^{(2)}(F)$ is injective by the [weight-two localization isomorphism](trackC.md), finite transfer and continuity. This gives the same rank-four exclusion over the number field.

**Upper bound.** For $R=A_0$ or $A$ the stabilization
$$
 H_4(\mathrm{GL}_{n-1}(R))\to H_4(\mathrm{GL}_n(R))
$$
is onto for $n\ge6$ and an isomorphism for $n\ge7$. Here is the precise use of [Schlichting, Theorems 1.4 and 3.12, pp. 2–3 and 15–16](https://pure.mpg.de/pubman/item/item_3118262_1/component/file_3118264/Schlichting_Euler%2Bclass_oa_2017.pdf#page=3). These are commutative rings with many units since they contain $\mathbb Q$. Their stable rank is at most two by the dimension bound on p. 2. Thus in degrees $q$ the relative homology of the two **special** linear groups is zero for $q\le n-2$. Apply the relative homology spectral sequence of the split determinant extensions with common quotient $R^\times$. Equivalently filter the mapping cone between their Borel constructions over $BR^\times$ by base skeleta. The second page has terms
$$
 H_p\big(R^\times\,;\,H_q(\mathrm{SL}_n(R),\mathrm{SL}_{n-1}(R))\big).
$$
The determinant sections are compatible by putting the unit first. All terms with $p+q\le n-2$ vanish. The relative long exact sequence gives the asserted bounds. No triviality of the unit action is required.

Consequently any nonzero class of $K_4^{(2)}(F_0)$ would have **exactly rank five** on the affine curve in [Knudson's filtration](trackC.md). We can express the unresolved group by an explicit orbit map. Put
$$
 H=H_4(\mathrm{GL}_5(A_0)),\quad
 s:H\to H_4(\mathrm{GL}_6(A_0))\cong H_4(\mathrm{GL}(A_0)),\quad
 P=K_4^{(2)}(A_0)
$$
where $P$ is embedded as primitives via rational Hurewicz. Use extension of constants and the orbit map for
$$
 \pi:H\to H_4(Y_5)=\ker\big(C_4(Y_5)\xrightarrow{d} C_3(Y_5)\big).
$$
The equality holds because the building has dimension four. We obtain
$$
 K_4^{(2)}(F_0)\ \simeq\ P\
 \simeq\ \pi(s^{-1}P)/\pi(\ker s). \tag{3}
$$
Indeed send $x\in P$ to the orbit image of any lift under $s$, modulo the displayed ambiguity. This is well-defined and onto. If that coset is zero, subtract an element of $\ker s$ to make the orbit image zero. Sections 1–4 and restriction injectivity then give $x=0$.

**A test without lift ambiguity.** The rank-six orbit map embeds $P$ directly into $H_4(Y_6)$ by the theorem and stability. Thus for a rank-five lift of a class of $P$, its stabilized orbit cycle bounds by five-cells in $Y_6$ if and only if the class vanishes. The orbit chain can be computed without a fundamental domain. Pick a vertex $v$ and send a homogeneous bar generator $(g_0,\ldots,g_j)$ to a simplex with vertices $g_0v,\ldots,g_jv$ by recursively taking the geodesic cone from the first vertex over the simplex on the rest. The affine building is uniquely geodesic with continuous interpolation. On each finite input simplex the construction stays in a finite subcomplex. At each coning step, for every cell already used take an apartment containing that cell and the cone vertex. Bounded parts in each such apartment meet only finitely many of its cells. This also gives continuity in the weak realization topology. This construction is equivariant and respects faces. Passing to the quotient gives the orbit map by contractibility of the building. One may use singular chains throughout or pass to cellular homology.

For $F_0=\mathbb Q(y,\theta)$ with $\theta^2=y^3+17$, the fixed field $\mathbb Q(y)$ has zero $K_4^{(2)}$ by [KRS, Example 10.8](https://arxiv.org/pdf/2606.23863#page=103), so the entire group is minus under $\theta\mapsto-\theta$. The involution fixes $O$. Its action on the building commutes with the maps, and one may use the standard invariant vertex above. In particular **only the anti-invariant part** of (3) is needed. A proof that the two orbit images in (3) agree would prove both assertions about the quadratic endomorphism here. We have no such proof. Neither the number of cell orbits nor the supports of all possible cycles have been bounded.

## 6. Finite checks for the cut calculation

The [checker](orbit_cuts.py) constructs the last two matrices of the label calculation in §3, using a cyclic determinant group of order three. It checks the zero composite and the dimension of the kernel modulo the image. The optional engine run verifies the ranks with [Encabulator 2](../ENCABULATOR.md).

    .venv/bin/python -B roadmap/orbit_cuts.py --engine

| Rank | Cuts | Triples | Pairing differences up to sign | Cut map rank | Difference map rank | Gap |
|---|---|---|---|---|---|---|
| 4 | 4 | 6 | 2 | 4 | 2 | 0 |
| 5 | 6 | 12 | 9 | 6 | 6 | 0 |
| 6 | 7 | 19 | 27 | 7 | 12 | 0 |

These are checks of the signs, multiplicities and linear algebra in §3. They do not measure either image in (3).

**Good reduction.** The [bounded support criterion](FINITE-ORBIT.md) gives a further equivalent test for each stabilized orbit cycle. Every reduction over an algebraic closure of a finite field bounds. For vanishing in characteristic zero the missing step is a bound on the number of chambers in a filling, allowed to depend on the input cycle, on an infinite set of places. See [quantitative bounds](FILLINGS.md), [the square obstruction](SQUARE.md) and [the alternate transgression](SYMPLECTIC.md).
