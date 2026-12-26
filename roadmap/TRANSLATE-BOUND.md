# Products of translates and a single-prime rank test

26 December 2026 · Research proof for review · [All-weight test](CLOSURE.md#3-a-rank-test-that-reaches-every-weight) · [Field conventions](../target.md) · [Independent copies](SWAP.md)

All $K$-groups here have rational coefficients. Write $H^i_q(F)=K_{2q-i}^{(q)}(F)$ for the Adams weight $q$ part over a field. Products are the ordinary products in algebraic $K$-theory. We do not assume any polylogarithmic presentation.

**Results.**

- Every element in a positive even $K$-degree over a field is nilpotent. For a finite list in $H^1_m(R(t))$, $m\ge3$, there is a uniform length above which all products of translates vanish after subtracting specified base classes. The length can depend on the input. No bound on the number of translates is needed.
- The **linear** rank problem can be restricted to one countable algebraically closed field $U$ per characteristic, a single rational prime $t=0$ and inputs from simple abelian varieties. It suffices to treat the case where every pair of coefficient values already has zero product. The required linear dependence in this case is open.

## 1. The restricted test

Fix $U=\overline{k_0(u_1,u_2,\ldots)}$ with $k_0=\mathbb Q$ or $\mathbb F_p$. Use the following data.

1. Let $A$ be a positive-dimensional simple abelian variety over $U$.
2. Take $q\ge2$ and $\xi\in K_{2q}(A)$. For every field $L/U$ require the evaluation
   $$
              f_L:A(L)\longrightarrow H^0_q(L),\qquad P\longmapsto P^*\xi
   $$
   to take values in the indicated weight and be a group homomorphism. Call this an additive law. We require no weight projection over a scheme.
3. Require $f_L(P)f_L(Q)=0$ for every $L,P,Q$, including independent generic points. We call this the square-zero condition.

For $P\in A(U)$ put $c(P)=[t]\cdot f_U(P)$ in $H^1_{q+1}(U(t))$, where $[t]$ is the unit class of the variable. Consider the following proposed upper bound.
$$
 \dim_{\mathbb Q}
 \frac{H^1_{q+1}(U)+\langle c(P): P\in A(U)\rangle}
      {H^1_{q+1}(U)}
 <\infty .                                                         \tag{1}
$$

**Theorem.** Rational Beilinson–Soulé vanishing for fields in the given characteristic is equivalent to (1) for every such $A,q,\xi$. In fact a single nonzero law forces arbitrarily many independent inputs at this one prime. Equivalently, for each law it suffices to exhibit any one dependence modulo the base among a nonempty finite list of $c(P_i)$ with the $P_i$ jointly generic over a field of definition as in §6.

The test restricts the allowed inputs and changes the base from [the rational function fields of the translate test](CLOSURE.md#3-a-rank-test-that-reaches-every-weight). It does not assert that a representative of every class over the original fields has this special form.

## 2. Local and curve facts

Rational $K$-theory injects under field extensions and commutes with filtered unions of fields by [the transfer, localization and continuity arguments](SWAP.md#1-two-facts-about-the-coefficients). In particular we may check ordinary $K$-equalities over algebraic closures. A weight equation can be checked there by naturality. In transcendence degree zero the positive even $K$-groups vanish. All the $H^i_q$ for $i\le0$, $q>0$ vanish there too. In characteristic zero use [Déglise, §5.1](https://arxiv.org/pdf/2408.06233#page=40) and [Corollary 5.1.13](https://arxiv.org/pdf/2408.06233#page=47) for the number-field weights. In finite characteristic use [Quillen's calculation, Weibel IV.1.13](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=10). In all characteristics weight one in nonpositive degree vanishes by [Mazza–Voevodsky–Weibel, Theorem 4.1](https://www.claymath.org/wp-content/uploads/2022/03/Motivic-Cohomology.pdf#page=40).

For a finitely generated field $F/k_0$ of transcendence degree $d>0$, choose a transcendence basis and take the algebraic closure $k$ of the field generated over $k_0$ by the first $d-1$ elements inside an algebraic closure of $F$. The compositum $kF$ is a one-variable function field over $k$. It has a smooth projective integral model $C/k$ by [Stacks, Theorem 53.2.6](https://stacks.math.columbia.edu/tag/0BXX), using that $k$ is perfect. The extension $F\to k(C)$ is injective on rational $K$-groups regardless of separability.

For $z\in K_n(k(C))$, $n>0$, write $\partial_P$ for the residue at $P\in C(k)$, with $\partial_P[v]=1$ for a uniformizer $v$. All closed points are of this form. We use
$$
 K_n(C)\longrightarrow K_n(k(C))
 \xrightarrow{\oplus_P\partial_P}\bigoplus_P K_{n-1}(k),             \tag{2}
$$
exact in the middle, by [Weibel V.6.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=47) on the regular curve and passage to the limit over dense opens. At $P$ write
$$
 z=z_0+[v]\cdot\partial_P z,\qquad
 s_v(z)=\partial_P([v]\cdot z)=z_0(P),                            \tag{3}
$$
where $z_0$ is in the image of the local ring and elements of $K_*(k)$ are lifted by constants. Indeed the boundary is a module map over the local ring with the displayed order of factors, and $[v]^2=0$ rationally by graded commutativity. Surjectivity in the next degree gives local injectivity. See [Weibel V.6.7 and Lemma 6.7.3](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=43). The direct summands in (3) are Adams stable, with the unit of weight one. Thus $\partial_P$ lowers weight by one and $s_v$ preserves it, without any weight-decomposition assertion on a local ring. The same calculation works at a rational point of the line over any field.

## 3. Evaluation on the Jacobian and a product bound

Let $C/k$ be as above, choose $O\in C(k)$, and take any $\beta\in K_n(C)$. Let $J$ be the Jacobian and $\mathcal P$ the degree-zero universal line bundle on $C\times J$ normalized at $O$. See [Milne, Jacobian Varieties, Theorems 1.1–1.2 and Lemma 1.3](https://www.jmilne.org/math/xnotes/JVs.pdf#page=3). With $p_C,p_J$ the two projections put
$$
      \xi_\beta=(p_J)_*
       \big(p_C^*\beta\cdot([\mathcal P]-1)\big)\in K_n(J).
$$
For each extension $L/k$ its evaluation at $a\in J(L)$ is
$$
      f_L(a)=(C_L\to\operatorname{Spec}L)_*
                   \big(\beta_L\cdot([\mathcal P_a]-1)\big).
$$
This follows by [Weibel V, Base change Theorem 3.7.2](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=24). The projection is proper and flat. One may first extend the field, then pull back at a rational point of the smooth base. The latter is a regular immersion, with the square Tor-independent by flatness. Field extensions of arbitrary size can also be handled by continuity. In particular these assertions apply after finite or inseparable base change.

On the regular curve $C_L$, rank and determinant identify $K_0(C_L)$ with $\mathbb Z\oplus\operatorname{Pic}(C_L)$ by [Weibel II.8.2.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.II.pdf#page=76). Thus $a\mapsto[\mathcal P_a]-1$ is additive. At a difference of rational points it gives $[\mathcal O_P]-[\mathcal O_Q]$, with $\mathcal O_P$ denoting a skyscraper sheaf. By [the projection formula, Weibel V.3.12](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=29),
$$
               f_L([P-Q])=\beta_L(P)-\beta_L(Q).                  \tag{4}
$$
In particular this realizes an additive evaluation on all extensions. If the generic restriction of $\beta$ has weight $q$, so do these evaluations. Indeed an $L$-point of the curve over $k$ lands at a closed point of $C$ or at its generic point. Use (3) at the closed points. After extending $L$ to its algebraic closure, degree-zero divisors are sums of differences of rational points. Use (4) and rational restriction injectivity to descend the weight equations. No compatibility of an Adams projector with proper pushforward is assumed.

**Product bound.** Let $A$ be any abelian variety of dimension $g$ over a field. Let $\xi\in K_n(A)$ have additive evaluations on every extension, with $n$ even. For all extensions $L$ and all $a_1,\dots,a_{g+1}\in A(L)$,
$$
                       \prod_{i=1}^{g+1}f_L(a_i)=0.               \tag{5}
$$
It suffices to work over an algebraically closed extension by rational restriction injectivity. Evaluation of any global $K$-class $\gamma$ on $A_L$ factors linearly through $CH_0(A_L)_{\mathbb Q}$. In fact it pairs $\gamma$ with the skyscraper class in $K_0$ and pushes to the field. A principal divisor on an integral curve maps to zero by taking the normalization, using the rank and determinant calculation there and pushing forward. This verifies invariance under the generators of rational equivalence.

By the [Pontryagin filtration bound, Moonen, Lemma 10.6(2)](https://swc-math.github.io/aws/2024/2024MoonenNotes.pdf#page=48), the product of $g+1$ degree-zero zero-cycles for the group law is zero with rational coefficients. Apply it to $[a_i]-[0]$ and evaluate $\gamma=\xi^{g+1}$. Putting $N=g+1$, this gives
$$
 0=\sum_{S\subseteq\{1,\ldots,N\}}(-1)^{N-|S|}
       \left(\sum_{i\in S} f_L(a_i)\right)^N
   =N!\prod_i f_L(a_i).
$$
The last equality uses even $K$-degree. Inclusion and exclusion keeps precisely the monomials using every variable. This proves (5).

## 4. Nilpotence for fields and products of translates

**Field lemma.** For any field $F$, every $z\in K_n(F)$ with positive even $n$ is multiplicatively nilpotent. This statement concerns individual elements over rational coefficients, with no claimed uniform exponent.

By continuity work with finitely generated fields and induct on transcendence degree, with the initial case in §2. The induction hypothesis extends to all fields of smaller finite transcendence degree by continuity. Pass to $k(C)$ as in §2 and retain the letter $z$. In (3), $[v]\cdot\partial_P z$ has square zero. For $b\ge1$ expansion gives
$$
                  \partial_P(z^b)=b\,s_v(z)^{b-1}\partial_P z .
$$
The support of $\partial z$ is finite. At each point of this support the specialization lies in $K_n(k)$ and is nilpotent by induction. Taking $b$ large enough at these finitely many places gives zero residues everywhere. Hence $z^b$ lifts to $\beta\in K_{nb}(C)$ by (2). With $\eta$ the generic point, (4) gives
$$
             z^b=\beta(O)_{k(C)}+f_{k(C)}([\eta-O]).
$$
The first summand is nilpotent by induction and the second by (5) with repeated inputs. They commute, so their sum is nilpotent. This proves the lemma.

**Uniformity for a fixed finite family.** Let $R$ be any field, $m\ge3$, and take finitely many $\alpha_i\in H^1_m(R(t))$. There exist $b_i\in H^1_m(R)$ and one $N$ such that every product of $N$ terms
$$
                     \alpha_i(t+a)-b_i
$$
vanishes over $R(u)(t)$ for arbitrary $a\in R(u)$, with repetitions and independent choices of $i,a$ in each factor. In particular the bound is independent of the number of powers $u^j$ used for translations.

If $R$ is finite the residue groups vanish by the finite-field calculation and the assertion follows from affine-line localization. Otherwise choose a rational point $t=c$ avoiding all finite residue supports, and put $b_i=s_{t-c}(\alpha_i)$. Pass to $\bar R(t)$. Over $\bar R$ there are just finitely many nonzero finite residues $v_{ir}$ at $t=r$, and none at $c$ since each class was regular there by (3). Each residue belongs to $K_{2m-2}(\bar R)$ and has weight $m-1$. By [affine-line localization](VANISHING.md#1-one-sufficient-identity-in-each-weight),
$$
                 \alpha_i-b_i=\sum_r
                    \left[\frac{t-r}{c-r}\right]\cdot v_{ir}.    \tag{6}
$$
Indeed the finite residues match, and specialization at $c$ kills both sides. Compatibility at $c$ follows by restricting the local lift at that rational point. This argument computes the residues after extension and needs no separability of the original closed points.

Choose exponents $e_{ir}$ with $v_{ir}^{e_{ir}}=0$ by the field lemma. All translates in (6) lie in the same ideal generated by the $v_{ir}$. Take $N=1+\sum_{i,r}(e_{ir}-1)$. Every expanded product contains a repeated even factor at least its exponent times. Rational restriction injectivity gives the assertion over $R(u)(t)$.

Thus products of sufficiently many translated differences give zero in the actual target ring. Equivalently the high exterior powers of their span have zero **cup-product image**, since the translated differences have odd $K$-degree. This says nothing by itself about the kernel of that product map or the dimension of the span.

## 5. From a first failure to a square-zero law

Suppose the conjecture fails. By continuity choose a finitely generated field $F/k_0$ of least transcendence degree $d$ carrying a nonzero
$$
                  x\in H^{-s}_q(F),\qquad s\ge0,\quad q>0 .
$$
Minimize over **all** weights and nonpositive degrees at once. Section 2 gives $d>0$ and $q\ge2$. Form $k(C)$ as there. Every residue of the restricted $x$ lies in $H^{-s-1}_{q-1}(k)=0$ by (3), minimality and continuity. This also covers $s=0$. Hence $x$ has a global lift $\beta$ by (2). Its value at $O$ is zero by (3) and minimality since $H^{-s}_q(k)=0$.

By §3, $\xi_\beta$ gives an additive law in degree $-s$ and weight $q$ with
$$
                     f_{k(C)}([\eta-O])=x\ne0 .
$$
Increase the base to $k'=k(z_1,\ldots,z_s)$ with fresh variables. Multiply the global class on $J_{k'}$ successively on the left by the pullbacks of $[z_i]$. Its evaluations are additive in degree zero and weight $q+s$, and the displayed value remains nonzero over $k(C)(z_1,\ldots,z_s)$. Indeed successive residues at $z_s=0,\ldots,z_1=0$ recover $x$, by (3) for the corresponding lines. For $s=0$ make no change.

An additive law nonzero somewhere is nonzero at the generic point. If it were zero there, let $P\in A(L)$ be any point over any extension of the base. In $L(A)$ both the generic point $Q$ and $P+Q$ are generic over the original base. The difference of their evaluations is the restriction of $f_L(P)$, hence $f_L(P)=0$ by injectivity. This argument also shows that a nonzero law stays nonzero after any extension of the base, since the new generic point maps to the old one.

Write $h=q+s$. For the resulting law on the Jacobian take the largest $r$ for which a product of $r$ values is nonzero over some extension. By (5), $1\le r\le\dim J$. We may take the $r$ points jointly generic. Indeed replace each given $P_i$ by the difference of the evaluations at $P_i+Q_i$ and $Q_i$, with the $Q_i$ independent generic points over the field of the $P_i$. Expanding the product of those differences uses only jointly generic tuples. If the generic product vanished, rational restriction injectivity would contradict the choice of the $P_i$.

Extend the base by the first $r-1$ generic points and multiply the global class by the pullback of the product of their evaluations. We get a law of weight $rh$ and degree zero, still nonzero by evaluating at the last point. The product at **any two** points now contains $2r\ge r+1$ values of the original law, so it vanishes by maximality. This includes $r=1$, when the multiplier is the empty product. The weight change is why the argument uses an all-weight test.

All base fields constructed so far have finite transcendence degree over $k_0$. Embed the last one in $U$ and extend scalars. By [Poincaré reducibility, Milne, Abelian Varieties, §12](https://www.jmilne.org/math/xnotes/AVs.pdf#page=20), there is an isogeny from a product of simple varieties onto the resulting Jacobian. Pull back the law. It stays nonzero by dominance at the generic point and rational restriction injectivity. Restrict to the factors with the other coordinates zero. At least one restriction is nonzero since additivity expresses every value as a sum of the factor values. This yields exactly the data of §1, including square-zero products on every extension. All field-restriction steps use injectivity even if the isogeny has an inseparable part.

## 6. Exact linear rank and the missing bound

For data of §1, descend $A$, its group structure and $\xi$ to a subfield $k'\subset U$ of finite transcendence degree over $k_0$, writing $A',\xi'$ there. One can take $k'$ algebraically closed inside $U$. The equations and maps need only finitely many coefficients. For the class, vector bundles on the projective variety, morphisms between them and finite diagrams of exact sequences descend after enlarging the field of definition, by finite local trivializations and gluing. Exactness descends by faithful flatness. This gives descent on $K$-groups by the filtered-colimit argument for the $Q$-construction, since representatives and their homotopies use finite diagrams. We do not need descent of the universal pointwise conditions.

If the law is nonzero, its value at the generic point of $A$ is nonzero by §5. Thus the restriction of $\xi'$ to $k'(A')$ is nonzero. For any $n\ge1$ choose points $P_i\in A(U)$ jointly generic over $k'$, by embedding $k'((A')^n)$, the function field of the product, into $U$ over $k'$. Such embeddings exist by the infinite remaining transcendence degree and algebraic closedness.

For any nonzero integer vector $(a_i)$ the map
$$
        (A')^n\longrightarrow A',\qquad (P_i)\longmapsto\sum_i a_iP_i
$$
is dominant. Even in characteristic $p$, multiplication by any nonzero integer is surjective by [Milne, Abelian Varieties, §8](https://www.jmilne.org/math/xnotes/AVs.pdf#page=13). Hence the sum point is generic over $k'$. Its evaluation is the image of the nonzero class over $k'(A')$ by a field embedding. Additivity gives
$$
                          \sum_i a_i f_U(P_i)\ne0.
$$
This proves rational independence by clearing denominators. Each $c(P_i)$ has finite residue only at $t=0$, where its residue is precisely $f_U(P_i)$. Thus the relative rank of the $n$ inputs is **exactly $n$** for every $n$. This contradicts (1). Conversely full vanishing kills all coefficient values, proving the equivalence in §1.

**Remaining problem.** A finite witness for dependence of one jointly generic list per law would suffice, using genuine boundaries and base classes as in [the linear certificate](CLOSURE.md#3-a-rank-test-that-reaches-every-weight). The bound on products in §4 does not provide that witness. Already the case (1) allows every two coefficient values to have zero product. The exterior-product calculation cannot distinguish an arbitrarily large linear span with zero multiplication from the zero space. No linear upper bound in this last case has been established here.

## 7. A tensor bound with identical witnesses on both sides

There is a way to ask for a rank drop directly on the zero products. Keep the two factors in their original order throughout. The following tensor calculation in rational vector spaces is unconditional. Its chain realization uses the cubical comparison of [TRANSLATE-CHAINS §1](TRANSLATE-CHAINS.md#1-conventions-and-descent), with compatibility of the product if one wants to infer an ambient cubical filling from the zero product in $K$-theory.

Use two lists $P_1,\ldots,P_n$ and $Q_1,\ldots,Q_n$ in $A(U)$, jointly generic over the same field of definition. Write $a_i=f_U(P_i)$ and $b_j=f_U(Q_j)$. Under the nonzero-law hypothesis §6 gives
$$
 \dim\langle a_i\otimes b_j:1\le i,j\le n\rangle=n^2,\qquad
 \dim\langle a_i b_j:1\le i,j\le n\rangle=0 .
$$
Indeed the two linear maps from $\mathbb Q^n$ on the two lists are injective, so their tensor product is injective. Multiplication kills the entire image by hypothesis. This gives a precise reason the product bound cannot be substituted into the linear test.

Here is a version that uses **one** generic boundary in all sizes. Choose cycles $V,W$ in chain degree $2q$ representing the two generic evaluations over $k'(A')$, as in §6. Use their pullbacks by the two projections to $k'(A'\times A')$. The product class there vanishes under the product comparison. Indeed the corresponding $K$-product maps to zero under the embedding in $U$, hence is zero by restriction injectivity. Choose one finite chain $D$ with $dD=V\times W$ over that function field. If using only the additive comparison, take this last identity as an additional hypothesis.

Over $U$ put $P=C_q(U)\otimes C_q(U)$ inside $C_{2q}(U)$ by **ordered concatenation**, the single cut at weight $q$ of [§2](TRANSLATE-CHAINS.md#2-cuts-and-their-intersections). Write $D_{ij}$ for the images of the same $D$ under the field embeddings corresponding to $(P_i,Q_j)$. These give relative cycles. In
$$
 L=\frac{H_{4q+1}\big(C_{2q}(U)/P\big)}
         {\operatorname{im} H_{4q+1}\big(C_{2q}(U)\big)}
$$
their rank is exactly $n^2$ for a nonzero law and zero for a zero law. In fact the connecting homomorphism embeds $L$ into $H_{4q}(P)$ and takes $[D_{ij}]$ to $a_i\otimes b_j$ in its Künneth summand of bidegree $(2q,2q)$. This proves both assertions and also independence from the filling chosen.

Thus a strict upper bound below $n^2$ for any one such square of inputs per law suffices. A chain witness consists of a nonzero rational array $(r_{ij})$ such that
$$
                 \sum r_{ij}D_{ij}=Z+B,\qquad dZ=0,\quad B\in P.
$$
This criterion is exact. A relative boundary can be absorbed into the closed ambient term. Conversely the identity supplies a relation in $L$. Equivalently a nonzero combination of the products must bound **inside the one-cut subcomplex**. One must allow the cut position to vary with the two chain degrees but retain its weight $q$. An ambient filling alone is already available for every product and supplies no upper bound in this quotient. We have no proof of the required strict inequality.
