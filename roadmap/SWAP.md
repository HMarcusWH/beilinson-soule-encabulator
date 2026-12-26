# One quadratic extension in each characteristic

26 December 2026 · [Full target](../target.md) · [Localization and negative degrees](VANISHING.md#1-one-sufficient-identity-in-each-weight) · [The cubic endomorphism](CORRECTION.md#5-the-endomorphism-at-a-quadratic-point)

Write $M_q(F)=K_{2q}^{(q)}(F)_{\mathbb Q}$, $q>0$. This note uses actual field $K$-groups. Only §4 uses the symbol comparisons.

**Reduction.** In each characteristic choose the single separable quadratic extension $K/k$ below with involution $\sigma$. For each $q$ we have
$$
 M_q(K)^-=0\qquad\Longleftrightarrow\qquad
 M_q(F)=0\ \text{for all fields of that characteristic}.
 \tag{1}
$$
In characteristic zero one may simply take $\mathbb C/\mathbb R$ and $B=t^2+1$. The fields in the other characteristics are countable. The reduction still requires every characteristic and every weight for the full conjecture. The left side is open in general.

## 1. Two facts about the coefficients

Let $c$ be the algebraic closure of the prime field.

- **Constants.** $K_{2q}(c)_{\mathbb Q}=0$ by [Quillen, Weibel IV.1.13](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=10) and [Borel, IV.1.18](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=12), applied over finite and number fields respectively, and [continuity, IV.6, p. 56 of the chapter](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=56).
- **Restriction.** Rational $K$-theory injects under any extension of fields. For a finite extension the composite with [transfer, Weibel V.3.3.2](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=21) is multiplication by the degree. For one indeterminate use [affine-line localization, V.6.7.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=43). A transcendence basis and continuity give the assertion. Restriction commutes with the Adams operations.

## 2. Independent copies

Let $L_1,L_2\subset K$ contain $c$ and suppose $L_1\otimes_c L_2\to K$ is injective. The images of $K_{2q}(L_i)_{\mathbb Q}$ in $K_{2q}(K)_{\mathbb Q}$ have zero intersection.

Indeed an equality between two classes already holds over the fraction field of the tensor product by §1. Spread the second class to a finitely generated $c$-subalgebra $R\subset L_2$. By continuity, enlarging $R$ if necessary, the equality holds over $(L_1\otimes_c R)[1/f]$ for a nonzero $f$. Write $f=\sum a_j\otimes b_j$ with the $a_j$ linearly independent over $c$ and at least one $b_j$ nonzero. There is a $c$-point of $\operatorname{Spec}R$ where that $b_j$ does not vanish, by the Nullstellensatz. Evaluation then sends $f$ to a nonzero element of $L_1$. It fixes the first class and sends the second through $K_{2q}(c)_{\mathbb Q}=0$. This proves the intersection assertion. There is no need to specialize an arbitrary class of the fraction field at a preassigned place.

## 3. Construction and proof of (1)

It suffices by continuity to consider $F$ finitely generated over its prime field. Restrict to $L=Fc$ inside an algebraic closure of $F$. This is injective and $L$ is finitely generated over $c$.

**Characteristic zero.** Embed $L$ into $\mathbb C$ over $c=\overline{\mathbb Q}$. Send a transcendence basis to $r_j+i s_j$ for jointly algebraically independent real $r_j,s_j$ and extend over the remaining algebraic extension. The two lists $r_j+i s_j$ and $r_j-i s_j$ are jointly algebraically independent over $c$ by invertible linear change. The image $L_1$ and its complex conjugate $L_2$ therefore have injective tensor map. Indeed the tensor product is a domain, and after inverting all nonzero polynomials in the two lists it is finite over the resulting rational function field, hence a field. Here and below, the domain assertion for tensor products of extension fields over $c$ follows by passing to finitely generated subalgebras. For two nonzero tensors one can specialize the second factor at a common $c$-point keeping both nonzero, by the argument in §2 and irreducibility. The same proof works in the algebraic closure inside $\mathbb C$ of $c(r_1,s_1,r_2,s_2,\ldots)$ with the restricted conjugation. This gives a countable alternative.

**Characteristic $p>0$.** Let $\Omega$ be an algebraic closure of $c(t_1,t_2,\ldots)$ and put
$$
 K=\operatorname{Frac}(\Omega\otimes_c\Omega),\qquad
 \sigma(u\otimes v)=v\otimes u,\qquad k=K^\sigma.
$$
The tensor product is a domain as above. Swapping the two copies is nontrivial. If $\theta=t_1\otimes1$, then $\theta-\sigma\theta\ne0$ and every $u\in K$ has the form $a+b\theta$ with $b=(u-\sigma u)/(\theta-\sigma\theta)$ and $a=u-b\theta$ fixed. This is separable quadratic even for $p=2$. Embed $L$ in $\Omega$ by a transcendence basis and algebraic extension. The two copies have injective tensor map by construction.

In either case let $\iota$ be the embedding of $F$ into the first copy. For each such choice the map
$$
 M_q(F)\longrightarrow M_q(K)^-,\qquad
 x\longmapsto\iota_*x-\sigma_*\iota_*x
$$
is injective by §2 and restriction injectivity. Conjugation need only preserve $c$ as a set. No compatibility among choices for different $F$ is required. This proves (1), the reverse implication being immediate. By [the linear residue lift](VANISHING.md#1-one-sufficient-identity-in-each-weight), vanishing in degree zero for all weights also gives all negative degrees. This proves the reduction for the entire rational field conjecture.

## 4. What must be proved at the chosen quadratic

For any of these extensions let $B$ be the minimal polynomial of $\theta$ (take $i$ over $\mathbb R$). The family
$$
 \operatorname{Tr}_{K(t)/k(t)}\big(x\cdot[t-\theta]\big),
 \qquad x\in M_q(K)^-,
$$
has exactly the prescribed finite residue $x$ at $B$ and zero at all other finite points, by [the transfer calculation](TRANSGRESSION.md#1-the-transfer-class). This part uses genuine localization in weight $q+1$ and holds also in positive characteristic. Thus showing that every member comes from $k$ is another equivalent test.

In characteristic zero and weight two use the [configuration](../campaign6/Comparison.md) and [relative](RELATIVE.md) comparisons for the endomorphism $\mathcal E_B$. For $B=t^2+1$ over $\mathbb R$ the **conjunction**
$$
 \mathcal E_B=0\quad\text{and}\quad \mathcal E_B\text{ is onto}
$$
is equivalent to weight-two degree-zero vanishing over **every** characteristic-zero field. Indeed a zero endomorphism is onto exactly when its space is zero. Apply (1). Neither the elliptic example alone nor the correction of every configuration cycle proves this conjunction. General $q$ in (1) requires no proposed higher symbol complex.
