# Variation of elliptic cycles of defect at most two

26 December 2026 · Research draft for review · [Simple cubes](TREES.md) · [Defect](DEFECT.md) · [Normal form](SUMS.md)

**Claim subject to the comparisons below.** For $X/k$ elliptic, $k=\overline{\mathbb Q}$, the image of
$$
 H_4(\mathcal C^{\le 2})\longrightarrow H_4(\mathcal C)
$$
is zero. This argument depends on the cubical comparison of [TREES §4](TREES.md#4-the-split-calculation) and its identification with actual weight-two $K$-theory, including [KRS Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102). It gives no bound on the defect of a filling. The family comparison and specialization in §§2–3 require independent review. Higher-defect inputs and unrestricted elliptic vanishing remain open.

## 1. A family of cycles

Write $B=X(k)$ and $M=K_4^{(2)}(k(X))_{\mathbb Q}$. The involution $[-1]$ acts on $M$ by $-1$. The transfer to $X/\{\pm1\}=\mathbb P^1$ vanishes because the corresponding group of the rational function field over $k$ is zero. Pulling back gives $1+[-1]^*=0$ as in [SYMPLECTIC §7](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters).

For an abelian group $D$ write $R_D=\mathbb Q[D^4]$. For $\epsilon\in\{0,1\}^3$ let $\pi_\epsilon$ be the group map taking $p=(s,a_1,a_2,a_3)$ to
$(a_i-\epsilon_i s)_{1\le i\le3}$. Use the same symbol on group algebras. Put
$$
 J_D=\bigcap_\epsilon\ker\pi_\epsilon\subset R_D .
$$
For $p\in B^4$ call $p$ regular if the six points $a_i,s-a_i$ are distinct. Map the basis element $[p]$ to the summand at $s$ of [SUMS (1)](SUMS.md#1-the-remaining-linear-map) by
$$
 ([a_1]-[s-a_1])\wedge([a_2]-[s-a_2])\wedge([a_3]-[s-a_3]).
$$
The sum over $s$ of the result for $h\in J_B$ vanishes by expanding into eight choices, negating output coordinates where needed. Conversely, antisymmetrizing each wedge in a relation as a three-tensor with its $s$ attached gives an element of $J_B$ supported on regular tuples. Indeed the ordinary projection has sum zero, and reflecting each chosen coordinate changes the sign. Its wedge image recovers the original times $2^3\cdot3!$.

For a regular tuple use the first-slot lift of [SUMS §1](SUMS.md#1-the-remaining-linear-map). In detail take the four terms $C(a,b;x,y)$ where $a$ and $b$ independently choose the first and second pair members respectively, with a minus for each reflected choice, and $(x,y)=(a_3,s-a_3)$. For a combination in $J_B$ the resulting chain $c$ satisfies $Bc=0$ in [DEFECT (4)](DEFECT.md#3-quadruple-normal-form), writing $B$ there for the leading differential. Add the defect-one correction $h_*Rc$ coning at a fresh point. This gives a linear map $\gamma$ on combinations in $J_B$ supported on regular tuples, with values in $M$. The cone choice does not affect the class. By [DEFECT §5](DEFECT.md#5-fixed-sum-cycles-bound-in-defect-three) and the preceding lifting statement, it suffices to kill this map.

## 2. A comparison for families over a local ring

Let $O$ be the local ring of a $k$-point of a smooth parameter curve $T$, $L=k(T)$, and $V$ the local ring of the generic point of the special fibre of $X_O$. Thus $V$ is a DVR with fraction field $L(X)$ and residue field $k(X)$. Write $G=\mathrm{PGL}_2(V)$ and $P=V^\times\rtimes C_2$ for the projective monomial subgroup. Write $G_0,P_0$ for the corresponding groups over $O$.

Form a complex $Y$ in families using [TREES §1](TREES.md#1-the-chains-and-signs) with the following restrictions.

- **Vertices.** A vertex is a rank-two bundle on $X_O$ with a projective frame over $V$, modulo line twist and isomorphism respecting the frame. Equivalently give a generic projective frame taking the vertical lattice up to homothety to the standard one. The group $G$ changes the frame.
- **Marks.** Use ordered sections disjoint within each cube, with line subbundles on the sections. Reversals and deletions use the same signs as over fields. Elementary modifications commute on disjoint sections and commute with both fibre restrictions.
- **Faces.** Retain only cubes each of whose faces, including itself, is either split over $O$ as a direct sum of flagged line bundles or geometrically simple on both fibres. Write $Z$ for the split subcomplex. Over $L,k$ use rational marks. The field versions use the frame at the generic point of the corresponding fibre, with group $\mathrm{PGL}_2(b(X))$ over $b=L,k$. The two fibre restrictions give equivariant chain maps. No contractibility of $Y$ is assumed.

**Relative comparison.** There is a natural map
$$
 H_4(C_*(Y,Z)_G)\ \longrightarrow\
 H_4(G)\big/(\operatorname{im}H_4(P)+\operatorname{im}H_4(G_0))                 \tag{1}
$$
compatible with the two fibre restrictions, all coefficients rational. Over $k$ it agrees with the map to [TREES (6)](TREES.md#4-the-split-calculation) obtained by inclusion in the full cubical model.

**Stabilizers.** In the stabilizer of a cell let $H$ consist of bundle automorphisms preserving the flags modulo $O^\times$. The quotient by $H$ is locally finite. Indeed a determinant-one representative cannot reverse edges on the generic curve and preserves the actual lattices there. It preserves the vertical lattice too. Thus it and its inverse are integral at every height-one point, so they extend over the normal surface by local trivializations and the intersection property of normal domains. Preservation of the flags extends by separatedness. Normality of $H$ follows by change of frame, twisting and reversal. Thus the kernel of the determinant square-class map on the stabilizer lies in $H$. The remaining quotient has exponent two and is abelian. On a simple cell $H$ is trivial, so the relative stabilizer spectral sequence gives
$H_*(C_*(Y,Z)_G)=H_*^G(Y,Z)$.

**Apartment over the local ring.** Let $A$ be the $P$-invariant subcomplex of $Z$ consisting of cubes with an actual splitting $D=L_1\oplus L_2$ into flagged line bundles on $X_O$, framed on the two coordinate axes over $V$ in either order. Each flag is the restriction of one of these summands to its section. We require this splitting over $X_O$ itself. Reversal twists the summand transverse to the specified flag down by that section, preserving the condition. Both fibre maps preserve the apartment. Indeed the projections onto the two summands restrict to complementary idempotents, and the frame over $V$ gives the same two axes after extension to $L(X)$ or reduction to $k(X)$.

Each split cube admits such a frame after acting by $G$, since each summand is free over $V$ at the vertical generic point. Two compatible splittings of the same split cube are conjugate by $H$. For distinct generic flagged summands the endomorphism algebra is triangular. Indeed nonzero maps in both directions on the generic curve would give isomorphic line bundles with matching flags. The diagonal entries lie in $O$ and the allowed off-diagonal entries form an $O$-module. A rank-one projection in this algebra has diagonal $(1,0)$ or $(0,1)$, and is conjugate to the diagonal projection by an integral shear. The only other case is an unmarked vertex with generically equal summands. Such lines are isomorphic over $X_O$, because their ratio has a divisor supported on the special fibre, which is principal. Now use that a direct summand of $O^2$ is free. These arguments apply also to splittings transported by reversals since compatibility means splitting all corner lattices.

Consequently $P$ accounts for the identifications in $A$, and its cell stabilizer maps onto the same locally finite quotient as in $G$. Off the exceptional vertex orbit the intersection with $H$ is the constant diagonal $O^\times$. Its inclusion in $H$ induces a rational homology isomorphism because the additive shear module has degree-$j$ homology its $j$th rational exterior power, on which a central diagonal ratio $2$ acts by $2^j$. The argument in [TREES §4](TREES.md#4-the-split-calculation) applies, including the orientation character.

There is one exceptional orbit, represented by the trivial bundle with its standard frame. Its stabilizers at the origin are $P_0,G_0$. Indeed a stabilizing twist $N$ would give $N^{\oplus 2}\simeq\mathcal O^{\oplus 2}$. On the generic curve $N$ has degree zero and a nonzero section, so it is trivial there. The same vertical divisor argument trivializes it on $X_O$. The resulting matrix is over $O$, since $\Gamma(X_O,\mathcal O)=O$. It follows by relative cellular filtration that the square of equivariant chain complexes
$$
 \begin{array}{ccc}
 C_*(BP_0)&\longrightarrow&C_*^P(A)\\
 \downarrow&&\downarrow\\
 C_*(BG_0)&\longrightarrow&C_*^G(Z)
 \end{array}
$$
is a homotopy pushout of rational chain complexes. This uses only that the two relative complexes have isomorphic stabilizer spectral sequences from page one. The same proof works over $L$ and $k$.

**Passage to group homology.** Augmenting the apartment to a point thus maps $C_*^G(Z)$ to the homotopy pushout $D$ of the three classifying-space complexes $BP\leftarrow BP_0\to BG_0$. This commutes with the maps to $C_*(BG)$ given by forgetting cells. More precisely use the homotopy pushout of the upper and left terms of the square as a common source, mapping by quasi-isomorphism to $C_*^G(Z)$ and by augmentation to $D$. Taking mapping cones therefore maps the relative equivariant complex into the cone of $D\to C_*(BG)$, naturally for the two fibre maps.

Inversion kills odd homology of $P,P_0$ and $H_2(P_0)\to H_2(P)$ is injective by exterior powers. Hence $H_3(D)=H_3(G_0)$ and $H_4(D)$ is generated by the two group images. The map $H_3(G_0)\to H_3(G)$ is injective. For a finite witnessing bar boundary over $V$ evaluate all its matrices at a common constant point of $X(k)$ avoiding poles, zeros of determinants and bad scalar factors on the special fibre. Entries in $V$ are regular on an open containing the special generic point, so evaluation there gives matrices over $O$. The same evaluation argument over either field uses the dense set of constant $k$-points. This proves (1) by the cone sequence. Over $k$ the split apartment is acyclic, and inclusion of the restricted pair into the full pair followed by [TREES §§3–4](TREES.md#3-remove-the-nonsplit-nonscalar-cells) uses exactly the same augmentations. This proves agreement.

## 3. Affine variation

For $h\in J_D$ vary the labels by group maps $D\to B$ depending on a parameter in $T=X$, followed by any common shift $q\in B^4$ also depending on that parameter. Assume the finitely many labels and shifts are given by morphisms and all the resulting tuples are regular on a nonempty open. The image is in $J_B$ since common shifts correspond to multiplication by a group-ring unit. The identities also hold over $L$ for the varying sections, since equality of morphisms can be checked on the dense set of $k$-points.

**Lemma.** On the entire regular locus just specified, $\gamma$ of the resulting chain is the restriction of a constant plus an additive map $X(k)\to M$.

At any such parameter point build the lifted chain of §1 over $O$. The pairs in an individual term $C(a,b;x,y)$ are disjoint and $a+b\ne x+y$ in the group. In the notation of [DEFECT §3](DEFECT.md#3-quadruple-normal-form) take $\mathcal O(a)\oplus\mathcal O(b)$ with the indicated section. All necessary faces lie in the restricted complex.

- **Deletions.** Faces retaining at least three marks are simple. With two marks the extension argument still gives simplicity when their sum differs from $a+b$, since the map to the quotient vanishing at them is zero. Equality occurs only for the two roots, which give a split flagged bundle. A single mark away from the roots gives a mixed flag in the two distinct summands and is simple. A single root or no marks gives a splitting.
- **Modifications.** Modification at a root splits by the lifted summand. Modification at a nonroot $x$ gives the defect-one extension with label $t=a+b-x$. None of its remaining marks equals $t$. This extension is stable. Its further modifications split, since the degree-zero line of the extension calculation is nontrivial on both fibres. The same applies to the defect-one cone chosen with a fresh point avoiding all such labels and marks. Subsequent faces of a splitting stay split.

These statements hold over $O$ by the explicit summands or by vanishing of the extension group on the special fibre and cohomology and base change. The triple identification [DEFECT (3)](DEFECT.md#2-defects-one-and-two) is valid over $O$ by reversing the two indicated marks along the other summand. For the common marked root $a$ and remaining marks $u,v$, the new normalized quotient is $\mathcal O(a+b)^{-1}(2a+u+v)$ as in that calculation. The second root is $u+v-b$ in the group law. Equality of the line bundles with these divisor classes holds over $O$ because it holds generically and the special fibre is principal. The old distinguished line gives the lift at the common root. In relative degree two the extension functional is the evaluation at that root up to a unit, since its annihilator is rank one and it is nonzero on the special fibre. In degree one the nonsplit extension is likewise unique up to units. Thus the face cancellations for $Bc=0$ in §1 hold over $O$.

For the lower correction, $R(c)$ is an ordinary simplex cycle in the defect-one coordinates already on the generic fibre. Indeed apply $d^2=0$ over the geometric generic fibre and use uniqueness of the defect-one label with two marks from [DEFECT §2](DEFECT.md#2-defects-one-and-two). Identical labels there lift identically over $O$ by separatedness of the elliptic curve and the degree-one extension calculation. One can choose a fresh constant point for each local calculation. For two distinct choices avoiding all labels and marks, the two corrections differ over the generic field by the boundary of the iterated cone, up to sign. This cone is allowed because its two new marks are distinct from each other, from all old marks and from each defect-one label.

### 3.1. The generic class and the local lift

All $K$-groups in this argument are rational. Put $F=k(X)$ and $C=T_F$. Its function field is $L(X)$. Write $t_0$ for the chosen regular parameter point and $\pi$ for a uniformizer of $O$. The local ring of $C$ at the induced $F$-point is $V$, with the same uniformizer.

On a field fibre with base $b=L$ or $k$, the quotient in (1) maps to
$$
 K_4^{(2)}(b(X))\big/\operatorname{im}K_4^{(2)}(b).
$$
Here and below the field version of (1) uses $b(X)$ for the framing field and $b$ for the constant subgroup. We give details of compatibility with stabilization.

- **Lifting.** For $S=V$ or a field the map $H_4(\mathrm{SL}_2(S))\to H_4(\mathrm{PGL}_2(S))$ is onto. The central kernel is finite and the determinant quotient $S^\times/S^{\times 2}$ is locally finite. The rational homology of the projective group is thus the coinvariants of the homology of the special linear group.
- **Stabilization.** Include $\mathrm{SL}_2(S)$ in $\mathrm{GL}_2(S)$ and take the natural representation map $\Sigma^\infty_+ B\mathrm{GL}_2(S)\to K(S)$ on rational $\pi_4$. This is compatible with every change of rings here. As in [ORBIT §1](ORBIT.md#1-the-cellular-diagram), it gives stabilization followed by projection to the primitive part. Direct sum is addition in the target infinite loop space. The map to the spectrum therefore kills Pontryagin products of positive-degree classes and is the identity on the stable rational homotopy summand. The multiplicative products used in localization below come from tensor product in $K$-theory.
- **Comparison over a field.** Inverse transpose on $\mathrm{SL}_2$ is conjugation by the standard symplectic matrix. Hence a lift gives a duality-positive class in general linear homology. By [TRANSGRESSION §3](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two), projection to projective homology induces an isomorphism from the duality-positive quotient by the diagonal image to the projective quotient by the diagonal image. The comparison there with $K_4^{(2)}$ on these lifts is precisely the weight-two component of stabilization. It is independent of the lift. The monomial subgroup contributes just the diagonal image by finite averaging. Constant classes go through $K_4^{(2)}(b)$ by the same comparison over $b$ and naturality.

Apply the field map to the generic cycle. This defines **one** class modulo the image from $L$, independent of the chosen regular parameter point by the cone argument above. Choose a representative $\alpha\in K_4^{(2)}(L(X))$.

Separately, apply (1) over $O$ at the chosen point. Lift its output to $H_4(G)$, lift further through $\mathrm{SL}_2(V)$ and stabilize to obtain a **local** class $\beta\in K_4(V)$. Write $\beta_\eta,\beta_0$ for its restrictions to $L(X),F$ respectively, and $\operatorname{pr}_2$ for the weight-two projection over a field. By functoriality of (1) and the preceding comparison,
$$
 \operatorname{pr}_2\beta_\eta-\alpha\in\operatorname{im}K_4^{(2)}(L),
 \qquad
 \operatorname{pr}_2\beta_0=\gamma(t_0).
$$
The second equality uses $K_4(k)=0$ by [SWAP §1](SWAP.md#1-two-facts-about-the-coefficients). Here $\gamma(t_0)$ denotes the class of the specialized combination.

### 3.2. Residues at every closed point and a global lift

We check the weight shift for a smooth geometrically integral curve over a characteristic-zero field. The localization calculation in [KRS Example 10.8, p. 103](https://arxiv.org/pdf/2606.23863#page=103) concerns the affine line. We use its citation of Soulé's vanishing $K_3^{(1)}(E)=0$ for fields $E$. The following argument handles the residues on $C$.

First let $A$ be a discrete valuation ring with fraction field $H$, uniformizer $v$ and a coefficient field $E\subset A$ mapping isomorphically to the residue field, as at a rational point. Localization gives
$$
 K_n(H)=\operatorname{im}K_n(A)\ \oplus\ [v]\cdot K_{n-1}(E),
 \qquad \partial([v]\cdot z)=z
$$
for $n\ge1$, with $z$ pulled up through the coefficient field. Indeed $\partial[v]=1$ and the localization sequence is a module sequence over $K_*(A)$. The same surjection in degree $n+1$ gives injectivity of $K_n(A)\to K_n(H)$. See [Weibel V, Theorem 6.7](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=42).

Both summands are stable under Adams operations by naturality and multiplicativity, with $\psi^j([v]\cdot z)=j[v]\cdot\psi^j(z)$. Thus the residue of an element of weight $r$ has weight $r-1$. This requires no eigenspace decomposition over the local ring. Consequently $\lambda_v(w)=\partial([v]\cdot w)$ preserves weights on fields. For $w$ extending over $A$ it gives restriction to the residue field by [Weibel V, Lemma 6.7.3](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=43).

Now take any closed point $y$ of $C$ with residue field $E$. The finite extension $E/F$ is separable. On $C_E$ choose the $E$-rational point $y'$ over $y$ given by multiplication $E\otimes_F E\to E$. The map of local rings is flat and unramified with residue map the identity of $E$. A uniformizer stays a uniformizer. The localization boundary commutes with this pullback. Indeed flat base change on finite-length modules takes the simple residue module to the same residue field with length one, inducing the identity under dévissage. Hence the residue at $y$ is the residue at $y'$ after restriction of the input. The latter preserves the required weight shift by the coefficient-field calculation.

In particular $\partial_y\alpha\in K_3^{(1)}(E)=0$ at every closed point, including the excluded parameter values. By [Weibel V, localization sequence 6.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=47), passing to the filtered colimit of the groups over complements of finite sets of points on the regular curve gives the exact sequence
$$
 K_4(C)\longrightarrow K_4(L(X))
 \xrightarrow{\oplus_y\partial_y}\bigoplus_y K_3(\kappa(y)).
$$
Thus $\alpha$ has a **global** lift $\widetilde\alpha\in K_4(C)$. We make no weight assumption on this lift.

### 3.3. Evaluation and the group law

For the local map $O\to V$ the same uniformizer cuts out the two closed fibres and the residue map is $k\to F$. Flat pullback in localization and compatibility with products give
$$
 \lambda_\pi^V\circ\operatorname{res}_{L}^{L(X)}
   =\operatorname{res}_{k}^{F}\circ\lambda_\pi^O
   \quad\text{on }K_4(L).
$$
This is zero because $K_4(k)=0$. Both local rings have coefficient fields. Using the weight compatibility just proved and applying restriction to the local and global lifts separately gives
$$
 \gamma(t_0)
 =\operatorname{pr}_2\beta_0
 =\lambda_\pi^V(\operatorname{pr}_2\beta_\eta)
 =\lambda_\pi^V(\alpha)
 =\widetilde\alpha|_{t_0}.
$$
In particular all regular parameter values are evaluations of a single global class.

For an $F$-point $P$ of $C$ and the structure morphism $f$, evaluation of this class is $f_*(\widetilde\alpha\cdot[\mathcal O_P])$ by the [projection formula, Weibel V §3.12](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=29). The class $[\mathcal O_P]$ corresponds to $(0,\mathcal O_C(P))$ under the rank and determinant description of $K_0(C)$ in [Weibel II, Proposition 8.2.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.II.pdf#page=76). Thus evaluation depends linearly on the divisor class. On the elliptic parameter curve $P\mapsto[P]-[0]$ in the degree-zero divisor class group is additive. Restricting to $T(k)$ and projecting to weight two proves the lemma.

## 4. Polynomial consequences

Take $D=\mathbb Z^r\oplus U$ for a finite subgroup $U\subset B$. Put $h\in J_D$. Send the free generators to variables $u=(u_1,\ldots,u_r)\in B^r$ and use the given embedding of $U$. Translate every tuple by $q\in B^4$. On the open set where each individual tuple of the support stays regular write the output as $\Gamma_h(q,u)$. The excluded set is a finite union of equations $\sum m_i y_i=b$ in the variables $y=(q,u)$ with at least one nonzero integer coefficient. In particular there is always a nonempty open, since all four shifts are free. We use simultaneous regularity only **within** tuples. Coincidences across distinct tuples are harmless.

By §3 every one-coordinate restriction on this open extends to an affine function, meaning a constant plus an additive map on $B$. The same holds for any diagonal line varying two coordinates by the same increment. It follows that $\Gamma_h$ extends uniquely to a separately affine polynomial on all variables and its multilinear coefficients are alternating in their arguments.

Here are details. Affine maps to a rational vector space are linear on the augmented vectors $(1,x)\in\mathbb Q\oplus (B\otimes\mathbb Q)$. A cofinite set of $x$ spans these vectors since differences of points in it give all of $B$. Induct on the number of variables. For all but finitely many last coordinates the remaining fibre is again a complement of finitely many proper equations, so the extension there is known by induction. Every rational linear dependence between finitely many augmented last coordinates gives the corresponding relation of the extended functions. This holds first on the common open of those fibres by affine dependence in the last variable, then everywhere by the uniqueness in the induction. This gives existence and uniqueness on the full product. Values on every good tuple are retained, since a last coordinate discarded because its entire fibre was excluded has no prescribed value. For alternation, restrict two coordinates to $(a+x,b+x)$ and choose the other coordinates generically and $a,b$ so the line misses the exclusions except at finitely many points. Its quadratic term vanishes by evaluating along integer multiples of each nontorsion $x$, since the restriction agrees with an affine function there. The term is independent of $a,b$. Uniqueness in the other variables and polarization prove alternation for each multilinear coefficient. Torsion arguments vanish in every additive argument.

Write $\alpha_h(u)=\Gamma_h(0,u)$ using this extension, even when some tuples at zero shift are singular. These assignments are rational-linear in $h$ by uniqueness on common opens. Substituting integer linear combinations in $u$ commutes with the extension. For each fixed substitution value the free shift $q$ still guarantees a common open in the shift coordinates, and uniqueness there gives the identity at every $q$. Likewise
$$
 \Gamma_{[p]h}(q,u)=\Gamma_h(q+p(u),u)
$$
for $p\in D^4$, by separate uniqueness first in $q$ at each fixed $u$. Here $[p]$ denotes the translation unit and $p(u)$ the substituted shift. Let $I$ be the augmentation ideal of $R_D$. Five successive differences in the four shift variables vanish, so
$$
 \alpha(I^5 J_D)=0 .                                                   \tag{2}
$$

Any torsion translation acts trivially on $J_D/I^5 J_D$, since it has finite order and its difference from the identity is nilpotent. Average $h$ over $U^4$. Its average is the uniform lift of the projection of $h$ to the group algebra of the free abelian part. A uniform lift sends a basis vector to the average of all its torsion lifts. It takes $J_{\mathbb Z^r}$ to $J_D$ since each $\pi_\epsilon$ maps $U^4$ onto $U^3$. Hence we may work with the functions $\alpha$ of uniform lifts of $h\in J_{\mathbb Z^r}$. These still satisfy (2) over that Laurent polynomial ring, and
$$
 \alpha_h(-u)=-\alpha_h(u)                                             \tag{3}
$$
by inversion of the entire elliptic configuration, since the torsion average is stable under inversion and $[-1]$ acts by minus one on $M$. The identity follows first with $q$ replaced by $-q$ on the regular locus, then at $q=0$ by extension.

## 5. The remaining moments vanish

Use the group algebra $R=\mathbb Q[(\mathbb Z^r)^4]$ with augmentation ideal $I$ and $J=J_{\mathbb Z^r}$. There is an integer $N$ with $J\cap I^N\subset I^5J$ by [Artin–Rees, Stacks Lemma 10.51.2](https://stacks.math.columbia.edu/tag/00IN), since $R$ is a Noetherian Laurent polynomial ring. Modulo $I^N$ use the truncated logarithms of the basis units as coordinates. Then $R/I^N$ is the truncated symmetric algebra of $\mathbb Q^4\otimes\mathbb Q^r$. Power substitution by an integer $m$ on the free group acts by $m^j$ on degree $j$. The maps $\pi_\epsilon$ become symmetric-algebra projections with linear kernel
$$
 \mathbb Q(1,\epsilon_1,\epsilon_2,\epsilon_3)\otimes\mathbb Q^r .
$$
For $\epsilon=000,100,010,001$ the four indicated vectors form a basis of $\mathbb Q^4$. In that basis the kernel ideals in the truncated symmetric algebra are generated by four disjoint blocks of variables. Each monomial must use at least one variable from each block. Thus the image of $J$ has no degrees below four.

To test a coefficient of $\alpha_h$ involving exactly $n$ variables, send the remaining variables to zero and relabel to work with $r=n$. This operation on the free group preserves the kernel, and the uniform torsion lift is unchanged on the torsion factor. The coefficient is alternating in these $n$ arguments, so antisymmetrizing $h$ over their permutations with the normalized projector leaves the coefficient unchanged. For even $n$ it vanishes by (3). For odd $n$ only the homogeneous degree $n$ part of the truncated logarithmic polynomial can affect it. Indeed (2) and Artin–Rees make the coefficient a linear function of that polynomial, and dilation by $2$ multiplies the coefficient by $2^n$. Polynomial interpolation in this dilation projects onto each degree inside the image of $J$. Likewise dilation by $2$ on each separate free generator projects onto multidegree $(1,\ldots,1)$, since the desired coefficient is linear in each variable.

There is no such component for $n<4$. For $n>4$ the multidegree $(1,\ldots,1)$ component of the symmetric algebra is $(\mathbb Q^4)^{\otimes n}$. Its antisymmetrization lies in $\bigwedge^n\mathbb Q^4=0$. This exhausts the possibilities. Consequently $\alpha_h=0$ for every $h$, including the original torsion case.

For any finite relation in [SUMS (1)](SUMS.md#1-the-remaining-linear-map) take the finitely generated subgroup of $B$ containing its labels and sums. Represent the relation by the antisymmetrization in §1. Every tuple in its support is regular at the actual substitution and zero shift. Thus the extension $\alpha$ there equals the actual class $\gamma$. Its vanishing proves the claim of this note, subject to the comparisons used above.

**Limit.** Neither this argument nor a solution of a single finite matrix shows that every class in the full complex is represented by a cycle of defect at most two. The argument uses the linear dependence of the labels under the elliptic group law and the lift of all required face identifications over the local ring.
