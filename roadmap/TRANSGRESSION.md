# A matrix transgression for the inverse quadratic residue

[Closed one-pair classes](CORRECTION.md#5-the-endomorphism-at-a-quadratic-point) · [Relative comparison](RELATIVE.md) · [Configuration homology](../campaign6/Comparison.md)

Let $k$ have characteristic zero, $B$ be an irreducible quadratic with root $\theta$, $K=k(\theta)$, $L=k(t)$ and $M=K(t)$. All chains and groups are rational. Put $D(K)=\ker(P_5\to P_4)/dP_6$ as in the [six-term calculation](SIX.md). A superscript $-$ on $D(K)$ or $K_i^{(j)}(K)$ means the minus eigenspace of the field involution. We use a separate letter $\vee$ for matrix duality.

**Result, subject to the stated KRS comparisons.** There is a family of explicit degree-five bar cycles of $\mathrm{GL}_4(L)$ whose relative edge classes span the entire summand at $B$. Each cycle uses constant matrices from $\mathrm{GL}_2(K)$ by restriction of scalars and a single inserted matrix, multiplication by $t-\theta$. Its rank-three edge is computed by one linear boundary problem at rank four. In a resolution by lists of summands, only the faces picking the rank-three part of a $1+3$ split enter the answer.

The symbolic conversion in §5 uses the normalization of all three differentials in KRS Corollary 10.1. Without that normalization it gives representatives up to a single nonzero rational factor, which suffices for the image question. This gives a specific comparison problem for $T$. It does **not** show that these edges have one-pair cubic representatives. No assumption on the vanishing or dimension of $D(K)$ enters.

## 1. The transfer class

Write $p_E:K_5^{(3)}(E)\to H^1(\Gamma_3(E))$ for the [KRS edge, Theorem 10.6, p. 102](https://arxiv.org/pdf/2606.23863#page=102). For $x\in K_4^{(2)}(K)^-$ set
$$
 \mathcal L_B(x)=
 p_L\operatorname{Tr}_{M/L}\big(x\cdot[t-\theta]\big)
 \pmod{H^1(\Gamma_3(k))}.                                      \tag{1}
$$
In this formula $[t-\theta]$ is a $K_1$ class. The product has weight three. Transfer preserves this weight here since restriction is injective rationally and restriction after transfer is the sum of the two conjugates, which commute with Adams operations.

The localization boundary of the product is $x$ at $t=\theta$ and zero at all other finite points over $K$, by linearity over $K_*(K)$ and the divisor of $t-\theta$. For the finite map $k[t]\to K[t]$ the point $t=\theta$ lies over $B$ with identical residue field. Transfer commutes with the localization boundaries, with transfer on residue fields ([Weibel V, (6.6.3)–(6.6.4), p. 42](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=42)). Thus by the [KRS localization diagram, pp. 103–104](https://arxiv.org/pdf/2606.23863#page=103), (1) has only possible finite residue $x\bmod K_4^{(2)}(k)$ at $B$. There is no factor two. Rational restriction identifies $K_4^{(2)}(k)$ with the invariant part over $K$, by [transfer](CUBICPRIME.md#3-descend-an-off-support-residue). Consequently (1) is an isomorphism onto the entire relative summand at $B$.

## 2. A filtered chain model

Here are details of the model used below. They specify the chain operations in the transgression. Use the filtered group-completion augmentation and derived indecomposables of [KRS §§9.2–9.3, pp. 95–96](https://arxiv.org/pdf/2606.23863#page=95). Write $X=\coprod_{n>0}B\mathrm{GL}_n(E)$ for a field $E$, with its direct-sum action. Realize $X$ by the nerve of the skeletal groupoid of positive-dimensional vector spaces. Use the Barratt–Eccles operad, whose arity-$m$ space is the nerve of the translation groupoid of $\Sigma_m$. Its free nonunital algebra functor is
$$
 F(Y)=\coprod_{m\ge1} E\Sigma_m\times_{\Sigma_m}Y^m.
$$
This is the nerve of nonempty lists, with permutations and entrywise isomorphisms as morphisms when $Y$ is a groupoid nerve. Flattening lists is monad multiplication. Block direct sum with the indicated permutations is the action $FX\to X$.

For resolution degree $q\ge0$ use the rational simplicial vector space on $F^qX$. Its internal direction is the nerve direction. Filter by total rank of the leaves. The horizontal faces for $q\ge1$ are

- $d_0$, the sum of the outer children. On a nerve simplex follow each child along the permutations in the simplex and sum the resulting child simplices.
- $d_i$ for $0<i<q$, flattening the two consecutive list levels.
- $d_q$, the direct sum action on the innermost lists.

Degeneracies insert unary levels. Normalize in both directions and totalize with differential $d=\sum_i(-1)^i d_i+(-1)^q d_{\rm nerve}$, omitting the horizontal differential at $q=0$. Denote the result by $C(E)$ and its associated graded terms by $Q_n(E)$. Only $d_0$ can lower rank. Write $d_{=}$ for the differential preserving rank.

**Why this computes the filtration.** Resolve $X$ by the simplicial free algebras $F^{q+1}X$. After forgetting the action the monad unit supplies the extra degeneracy contracting the augmentation. On a free term adjoining the unit means including the nullary operation, giving the free unital algebra on the same generators. The faces and degeneracies extend by fixing the unit. Rationalize and apply rank filtration as in KRS. In each simplicial degree the result is still free on the filtered rational linearization of $F^qX$: rational linearization preserves products as tensor products of simplicial vector spaces, and rank filtration sends a rank-$r$ generator to a generator present from filtration $r$ on. Tensoring these generators adds their ranks. The augmentation sends each simplex generator to $1$.

Derived indecomposables of the augmentation ideal take such a free object to its generators. Explicitly shift each generator $v$ by $v-\epsilon(v)1$ to identify the augmentation with the zero-on-generators one. This substitution and its inverse preserve the filtration. In the linear quotient a word of generators has one term for each marked child, all other entries replaced by their augmentations. Barratt–Eccles operations with one surviving entry give the unique unary operation. This gives exactly $d_0$ when the outer multiplication is applied, including the tracking of each child under permutations. The other faces map generators to generators. The calculation uses free objects throughout. The filtered generators are direct sums of rank shifts of cofibrant simplicial vector spaces. Realization computes the derived functor since indecomposables are a left adjoint and the underlying simplicial resolution is split after forgetting. Equivalently use the monadic bar construction for derived indecomposables ([Galatius–Kupers–Randal-Williams, §8.3.5, pp. 67–68](https://arxiv.org/pdf/1805.07184#page=67)). Normalized total chains compute this realization.

In particular
$$
 H_j(Q_n(E))=E^1_{n,j}(E),\qquad H_j(C(E))=K_j(E)_{\mathbb Q}\quad(j>0).
$$
A bar cycle on $\mathrm{GL}_n(E)$ is included in horizontal degree zero. Its abutment class $s_n$ is induced by the adjoint $\Sigma^\infty_+ B\mathrm{GL}_n(E)\to K(E)$ of group completion, taking rational homology of spectra. Indeed the inclusion of generators is the universal linearization $v\mapsto v-\epsilon(v)1$, which after forgetting filtration is the group-completion map under the bar-spectrum description of KRS §9.3. On positive homology the subtracted constant has no effect. To check this identification, test the unfiltered derived indecomposables against a connective rational spectrum $N$. The mapping space is that of augmented algebra maps to the square-zero extension $\mathbb Q\oplus N$. By the monoid-algebra adjunction these are maps of commutative space monoids from $X$ with the unit adjoined into the fibre over $1$ of this extension. That fibre is the additive infinite loop space of $N$, since multiplication sends $(1,u),(1,v)$ to $(1,u+v)$. Thus the universal map is precisely group completion followed by rationalization. Restricting to resolution degree zero evaluates it on the generators.

## 3. Lift the configuration cycle in rank two

The rank-two associated graded is the cone
$$
 C_*(B((E^\times)^2\rtimes\Sigma_2))\ \xrightarrow{\ \oplus\ }\ C_*(B\mathrm{GL}_2(E)).
$$
Indeed in positive horizontal degree the only nondegenerate rank-two lists are a single binary sum in degree one. The sign of the sum map is immaterial in this cone. Write $T_2$ for the diagonal torus. By finite averaging one may use the image of $H_*(T_2)$ in place of that of the monomial subgroup. Duality acts by inversion on $T_2$, hence by minus one on its third homology. Taking the $+1$ eigenspace for duality gives
$$
 H_4(\mathrm{GL}_2(E))^{\vee=+1}/\operatorname{im}H_4(T_2)
 \ \xrightarrow{\ \sim\ }\ E^1_{2,4}(E)^{\vee=+1}
 \ \simeq\ K_4^{(2)}(E).                                       \tag{2}
$$
The second map uses [KRS Proposition 10.5(v), p. 102](https://arxiv.org/pdf/2606.23863#page=102). More explicitly the rank-two piece in this eigenspace survives unchanged and rank one accounts for the Milnor part by [Lemma 10.4, p. 101](https://arxiv.org/pdf/2606.23863#page=101). Thus on an actual bar cycle $z$ fixed in homology by duality the composite (2) is the weight-two component of $s_2[z]$.

To compare the left side with configurations, $(\mathrm{pr},\det)$ gives the rational homology splitting of [KRS Lemma 6.1, p. 68](https://arxiv.org/pdf/2606.23863#page=68). On $\mathrm{PGL}_2$ duality is inner and on determinant it is inversion. Its positive part in degree four is therefore
$$
 H_4(\mathrm{PGL}_2)\ \oplus\
 H_2(\mathrm{PGL}_2)\otimes H_2(E^\times)\ \oplus\ H_4(E^\times).
$$
The monomial subgroup surjects on $H_2(\mathrm{GL}_2)$ by the cone above and $E^1_{2,2}=0$ ([KRS, Figure 1, p. 5](https://arxiv.org/pdf/2606.23863#page=5)). Thus the diagonal subgroup surjects on $H_2(\mathrm{PGL}_2)$. The diagonal map of the torus to projective ratio and determinant is $(a,b)\mapsto(a/b,ab)$, a rational homology isomorphism as its matrix has determinant two. Künneth now shows that quotienting by the image of $H_4(T_2)$ removes the last two summands and the projective diagonal image in the first. The result is $D(E)$ by [the projective simplex spectral sequence](../campaign6/Comparison.md#4-a-second-calculation-and-number-fields).

In particular, given $c\in D(K)^-$, choose a group bar cycle $z$ over $\mathrm{GL}_2(K)$ mapping to $c$. The projection to configurations uses the orbit of any point of the projective line on homogeneous bar chains, followed by alternating projection. Indeed $(g_0,\ldots,g_j)\mapsto(g_0p,\ldots,g_jp)$, with repetitions zero, is an augmentation-preserving equivariant chain map to the simplex complex. It computes the bottom-row edge by comparison from the free bar resolution to this exact augmented complex. Any two such comparisons are equivariantly chain homotopic by projectivity in the source. One may average $z$ under duality and take half its difference with its field conjugate. These operations preserve $c$. The existence of a lift gives a terminating linear search on an effectively enumerable field. Solve for a bar cycle and a six-point chain witnessing equality after projection. This uses the quotient calculation just proved.

Write $x$ for the image of $[z]$ under (2). The identifications here are natural for field automorphisms. This specifies an isomorphism $D(K)^-\to K_4^{(2)}(K)^-$. The spanning conclusion below needs no assertion that its normalization agrees with another choice of configuration comparison.

## 4. A single rank-four filling and its rank-three face

In the basis $1,\theta$ write $r$ for restriction of scalars on matrices, and $m=r((t-\theta)I_2)\in\mathrm{GL}_4(L)$. For monic $B=t^2-bt+c$, each of the two diagonal blocks of $m$ is
$$
 \begin{pmatrix} t & c\\ -1 & t-b \end{pmatrix}.
$$
The matrix $m$ commutes with every $r(g)$ for $g\in\mathrm{GL}_2(K)$. Replace each inhomogeneous bar term $[g_1|\cdots|g_4]$ of $z$ by the shuffle
$$
 \sum_{i=0}^4(-1)^{4-i}
 [r(g_1)|\cdots|r(g_i)|m|r(g_{i+1})|\cdots|r(g_4)].
$$
This gives a cycle $Z$ in degree five, rank four, horizontal degree zero of $C(L)$. It is the pushforward of the cross product with the loop $[t-\theta]$ under the homomorphism
$$
 \mathrm{GL}_2(K)\times M^\times\longrightarrow\mathrm{GL}_4(L),
 \qquad (g,u)\longmapsto r(ug).
$$

On abutments its class is $\operatorname{Tr}_{M/L}(s_2[z]\cdot[t-\theta])$. Indeed the displayed homomorphism is extension of scalars, tensor with a line, then restriction of scalars. Under adjunction the map from the suspension spectrum of the product is therefore the smash of the two classifying maps followed by the $K$-theory product and transfer. This is the tensor-product construction of the product ([Weibel IV, Theorem 4.6 and Corollary 4.6.1, p. 40](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=40), [KRS §9.5.1, p. 98](https://arxiv.org/pdf/2606.23863#page=98)). Transfer is induced by restriction of scalars on the underlying vector spaces. By [duality and weights, KRS Lemma 9.5, p. 99](https://arxiv.org/pdf/2606.23863#page=99), $s_2[z]$ differs from $x$ only by a Milnor class of weight four. Its transferred product with the line has weight five and is invisible to the rank-three edge by KRS Lemma 10.4.

Now solve
$$
 d_{=}W=Z,\qquad W\in Q_4(L)_6.
$$
A solution exists because $E^1_{4,5}=0$. Use the underlying rank grading to lift $W$ to chains of exact rank four. Then $Z-dW$ is a cycle in filtration at most three. Its rank-three projection is the following chain in $Q_3(L)_5$:
$$
 \boxed{\quad -\operatorname{pr}_3 d_0 W.\quad}                  \tag{3}
$$
Here $d_0$ is zero on horizontal degree zero. Only outer splits of ranks one and three contribute, and only the rank-three child is retained. The projection is well-defined on normalized chains. An outer unary degeneracy gives no rank drop and an inner unary degeneracy stays degenerate. The class of (3) is independent of the filling because $E^1_{4,6}=0$ as well. Indeed the difference of two fillings is a graded boundary, and the rank-drop-one part of $d^2=0$ makes its projected face a graded boundary. Both vanishings follow from [KRS, Figure 1 and discussion, p. 5](https://arxiv.org/pdf/2606.23863#page=5). For effectively enumerable fields with effective equality, increasing finite linear systems find $W$, retaining all faces. No radius or runtime estimate follows.

Under $E^1_{3,5}=G_3(L)\simeq B_3(L)$ the homology class of (3) is the rank-three edge of $[Z]$, by construction of the spectral sequence ([KRS, Definition 9.2, p. 95](https://arxiv.org/pdf/2606.23863#page=95) and [Theorem 7.26, p. 84](https://arxiv.org/pdf/2606.23863#page=84)). Its relative class is (1). Thus the relative classes of these explicit faces, as $z$ varies, fill the entire summand at $B$.

## 5. Calibrating one universal symbol

There is a way to turn (3) into a terminating search for actual symbols, with **no degree bound**. This also gives a procedure in the opposite direction for a class already known to be supported at $B$. Both procedures work over an effectively enumerable characteristic-zero field with effective equality.

For a cycle in $Q_n$ write $\delta$ for the component of its total differential dropping rank by one. It represents $d^1$. Work first over $E=\mathbb Q(s)$ with $s$ transcendental. Find cycles $a\in Q_2(E)_3$ and $b\in Q_3(E)_5$ satisfying, in homology,
$$
 \delta a=-[s]\wedge[1-s],\qquad
 \delta b=[s]\star a .                                  \tag{4}
$$
In the first equation use the shuffle of the two loops in $Q_1(E)=C_*(BE^\times)$. In the second use the left scaling action of [KRS §§9.5.1–2, pp. 98–99](https://arxiv.org/pdf/2606.23863#page=98). At the chain level take the cross product with the loop $[s]$ on the left and apply scalar multiplication to every leaf along the nerve arrows. In resolution degree $q$ move the loop past the resolution degree with sign $(-1)^q$ before the nerve shuffle. This action respects every face, since a block sum of scalar maps is the same scalar map on the sum.

**Existence and normalization.** Use the coordinates in which [KRS Corollary 10.1(i)–(iii), pp. 100–101](https://arxiv.org/pdf/2606.23863#page=100) holds as displayed, with rank one identified by the exterior product of bar loops. The first equation then holds for $\mathrm{Li}_2^{\mathcal G}(s)$. It characterizes this class because $\ker d_2=0$ over $\mathbb Q(s)$ by the [weight-two input of Campaign 22](../campaign22/PLAN.md#proof-of-the-reduction-for-review).

There is a scalar issue in the second equation. [KRS §9.5.2, p. 99](https://arxiv.org/pdf/2606.23863#page=99) shows that in rank two a degree-one scaling class acts on the determinant factor, with a factor $2$ in the raw determinant coordinate. The discussion there and in §10.2 gives compatibility of the splittings up to a nonzero scalar. One cannot read off the coefficient of (4) from that $2$ alone. The conclusion we need from the splitting is that $[u]\star a$ corresponds to $\mu\,\mathrm{Li}_2^{\mathcal G}(s)\otimes [u]$ for a common $\mu\ne0$ independent of $u$. This uses the projective summand tensored with determinant homology and permits an overall rescaling of that summand.

Determine $\mu$ in the displayed Corollary 10.1 coordinates by taking $u=2$ first. The left degree-one action anticommutes with $d^1$ by the chain sign above. In rank one it is exterior multiplication. Hence
$$
 d^1([2]\star a)=-[2]\star d^1a
   =[s]\wedge[1-s]\wedge[2].
$$
The wedge is nonzero by the valuations at $s,1-s$ and the non-torsion constant $2$. By part (ii) the same output is $-\mu$ times that wedge, so $\mu=-1$. Now put $u=s$. Part (iii) shows that $[s]\star a$ is exactly $d^1\mathrm{Li}_3^{\mathcal G}(s)$ in these coordinates. Any two solutions for $b$ differ in homology by an element of $H^1(\Gamma_3(\mathbb Q(s)))$, which comes from $\mathbb Q$ by [KRS Corollary 10.11(ii) and Example 10.12, p. 104](https://arxiv.org/pdf/2606.23863#page=104).

Thus $b$ represents $[s]_3$ modulo constants **conditional on the simultaneous normalization above**. If one uses only the proportionality statements, the same argument gives $b=\lambda [s]_3$ modulo constants for some $\lambda\in\mathbb Q^\times$. We do not independently identify the absolute scale of the KRS symbol comparison with the raw determinant convention. In particular no equality of two differently normalized endomorphisms is asserted.

All equations here are linear in finite chains. To impose equality in homology add an unknown bounding chain. Enumerate increasing finite sets of simplices for every unknown and keep every row in their boundaries. The existence just proved guarantees termination. For each nonconstant $f\in L$ substitute $s\mapsto f$ in $b$, giving a cycle $b(f)$ in $Q_3(L)$. This is an embedding of fields, so no matrix becomes singular. By naturality $b(f)$ represents $\lambda [f]_3$ modulo base symbols with the same $\lambda$ for every $f$, equal to $1$ under the stated normalization.

**From matrices to symbols.** With $Y$ the cycle (3), solve
$$
 Y=\sum_i c_i b(f_i)+Y_k+d_{=}U,\quad
 Y_k\in Q_3(k)_5,\quad d_{=}Y_k=0,\qquad U\in Q_3(L)_6.           \tag{5}
$$
We use $Y_k$ also for its image over $L$. Enumerate nonconstant rational functions $f_i$ together with the simplices in the other unknowns. This search terminates since the classical symbols span $B_3(L)$ by KRS Theorem 7.26. The sum $\sum_i c_i[f_i]$ is $J$-closed since its multiple by $\lambda$ differs from the edge class by relations and base symbols. It represents $\lambda^{-1}\mathcal L_B(x)$ in the [relative formal quotient](RELATIVE.md).

**From symbols to configurations.** Given a $J$-closed sum known to have relative support at $B$, use its nonconstant terms on the right of (5). Now solve simultaneously for the bar cycle $z$ with the two symmetries of §3, its rank-four filling $W$, and $Y_k,U$. The left side is computed linearly from $W$. By (1)–(3) a solution exists. Project $z$ to five-point configurations as in §3. The resulting class represents $\lambda$ times the given residue via (2) and the identification with the minus part. This gives a finite representative without deciding whether it bounds. In particular this procedure applies to corrected outputs of $T$.

## 6. The remaining comparison

For surjectivity of the [endomorphism at the quadratic point](CORRECTION.md#5-the-endomorphism-at-a-quadratic-point), it suffices to show that for every $z$ as above the class of (3) in $B_3(L)$ is congruent to a combination of the indicated one-pair cubics modulo symbols of degree at most two. The edge is closed, so the lower terms in such an equality automatically supply a correction. The converse follows from (1) and the image characterization in the correction theorem.

In (5) the allowed $f_i$ would be the indicated cubics at $B$ and arbitrary nonconstant functions of degree at most two. This restriction is independent of the common scalar in §5. Rank four bounds matrix sizes. Nothing in the vanishing line forces the entries of $W$ or the arguments in an expansion of (3) into trilogarithms to have bounded degree in $t$. The searches in §5 do not supply that restriction, practical running times or a proof of surjectivity of the given $T$.
