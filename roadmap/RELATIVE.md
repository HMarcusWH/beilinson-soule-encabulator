# Relative formal cycles over a general base

26 December 2026 · [Campaign 22](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test) · [Residue support](PURITY3.md) · [Cubic points](CUBICPRIME.md)

## 1. Statement

Let $k$ be a field and $L=k(t)$. Use rational coefficients throughout. In [Campaign 22 notation](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test) let $V_0$ be the base symbols and $\mathcal R$ the span of [KRS, Definition 7.20, (39)–(41)](https://arxiv.org/pdf/2606.23863#page=80). Write $A(E)=H^1(\Gamma_3(E))$, with differential $d_3[f]=\{f\}_2\otimes f$ and $d_2\{f\}_2=(1-f)\wedge f$. The symbol at $1$ in weight two is zero.

**Proposition, subject to the cited presentations and exact sequences.** Including full cycles into the kernel of the finite-divisor map $J$ induces an isomorphism
$$
 A(L)/\operatorname{im}A(k)\ \xrightarrow{\ \sim\ }\ \ker J/(V_0+\mathcal R).
$$
There is no degree bound. In particular there is no assumption that $d_2$ is injective. The map is well-defined because $J$ is the negative of the projection of $(d_2\otimes 1)d_3$ after quotienting units by constants in every slot.

Two weight-two facts suffice.

- By [Rudenko, Corollary 4.2, p. 18](https://arxiv.org/pdf/1511.00520#page=18), the base $B_2(k)$ injects into $B_2(L)$ and is the full inverse image of $\bigwedge^2 k^\times_{\mathbb Q}$ under $d_2$.
- Restriction on $\ker d_2$ is injective under finite field extensions. Indeed this kernel is naturally $K_3^{(2)}$ by [KRS, Proposition 10.5(iii), p. 102](https://arxiv.org/pdf/2606.23863#page=102), and restriction followed by transfer is multiplication by the extension degree ([Weibel V, 3.3.2, p. 21](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=21)). The identification comes from the rank filtration and is natural under field embeddings, as in [the edge map discussion](PURITY3.md#1-comparison-and-action).

## 2. Specialization in weight two

At each monic irreducible $P$, reduction of arguments defines a map $s_P:B_2(L)\to B_2(k_P)$ using zero for the three exceptional projective values $0,1,\infty$. Here $k_P=k[t]/(P)$. We give the check because a specialization of the weight-three quotient is unnecessary.

Apply the rule to [the five-term relation, equation (2)](https://arxiv.org/pdf/1511.00520#page=3)
$$
 \{x\}_2-\{y\}_2+\{y/x\}_2
 -\{(1-x^{-1})/(1-y^{-1})\}_2+\{(1-x)/(1-y)\}_2 .
$$
For two ordinary reduced values use the same relation, or cancellation if they agree. If $y$ reduces to an ordinary value $b$ and $x$ reduces to $0,1,\infty$, respectively, the last three terms sum to
$$
 \{1/(1-b)\}_2,\quad \{b\}_2,\quad -\{1/(1-1/b)\}_2 .
$$
Each equals $\{b\}_2$ by the two sign symmetries. Swapping the arguments negates the relation. Distinct exceptional reductions give only exceptional values. For equal exceptional reductions at $0$, the middle two ratios reduce to the same projective value, while the last ratio reduces to $1$. At $1$ the last two ratios have the same reduction, while $y/x$ reduces to $1$. At infinity the ratio of the two $1-x^{-1}$ type terms reduces to $1$, while the other two ratios have reciprocal reductions. This exhausts the cases, including unequal orders of vanishing. The sign symmetries are preserved directly. On constants $s_P$ is restriction.

## 3. Remove every nonconstant last factor

Let $v=\sum c_f[f]$ have $Jv=0$. Put $C=k^\times_{\mathbb Q}$ and $M=L^\times_{\mathbb Q}$. The [mixed-tensor argument, Step 2](../campaign22/PLAN.md#proof-of-the-reduction-for-review) uses only tame symbols, injectivity on constant units and total wedging. It works over the present base. Thus $(d_2\otimes1)d_3v$ lies in $\bigwedge^2 C\otimes C$.

For each finite prime $P$, contract $d_3v$ with its valuation in the last slot. The result
$$
 b_P=\sum_f c_f\,\operatorname{ord}_P(f)\{f\}_2
$$
has $d_2 b_P=0$, so $b_P$ comes from $\ker d_2$ over $k$ by §1. Every term with nonzero coefficient specializes to zero at $P$ because its argument has a zero or a pole. Thus $s_P b_P=0$, which implies $b_P=0$ by restriction injectivity on that kernel.

Since the valuations give coordinates on $M/C$, it follows that $d_3v\in B_2(L)\otimes C$. Contracting with rational functionals on $C$ now gives elements of $B_2(L)$ whose $d_2$ lies in $\bigwedge^2 C$. By §1 again,
$$
 d_3v\in B_2(k)\otimes C.
$$
Apply $s_t$ to the first factor and the homomorphism $f\mapsto (t^{-\operatorname{ord}_t f}f)(0)$ to the second. Both fix constants. Terms with a zero or pole at zero give zero because of the first factor. All other terms give $d_3[f(0)]$. Thus $d_3v=d_3v_0$ in $L$, where $v_0$ is obtained by evaluating just the unit terms at zero. This also works over a finite base. Consequently $v-v_0$ is a full cycle.

This proves surjectivity. Injectivity follows since $B_2(k)\otimes C\to B_2(L)\otimes M$ is injective, so any constant remainder of a full cycle after subtracting relations is itself a full base cycle. Naturality under changing the base field and Möbius substitutions follows from the forward description using inclusion of cycles.

## 4. What the comparison gives

Put $K(E)=K_4^{(2)}(E)_{\mathbb Q}$. By [KRS, Theorem 10.9(i), pp. 103–104](https://arxiv.org/pdf/2606.23863#page=103), the formal quotient is therefore
$$
 \bigoplus_P K(k_P)/\operatorname{im}K(k).
$$
These are quotients. A lift to $K_5^{(3)}(L)_{\mathbb Q}$ of a chosen full class can change by products from $K(L)\otimes M$ by [Theorem 10.6](https://arxiv.org/pdf/2606.23863#page=102). Here $K(L)=K(k)$ and the product boundary at $P$ is a base restriction times a valuation, as in the localization diagram proving Theorem 10.9. Changing the full class by a base class contributes zero. This explains why the induced relative residues are unambiguous.

**Unbounded witnesses for known bases.** Over a finite field, a number field or a field of transcendence degree one over a finite field, all finite extensions have $K=0$ by [KRS, Example 10.8 and Corollary 10.11(ii)](https://arxiv.org/pdf/2606.23863#page=103). For the finite base itself use [Quillen's computation as recalled on p. 105](https://arxiv.org/pdf/2606.23863#page=105). Thus unrestricted (G3) holds over these bases in every degree, subject to these comparisons. This conclusion by comparison gives no bound on the intermediary arguments. The [degree-two algorithm](DEGREE-TWO.md) and [one-pair computations](ONE-PAIR.md) impose specific restrictions on the derivation.

Over $\mathbb Q(y)$, for example, finite extensions include function fields of curves of positive genus in characteristic zero. The same vanishing argument is unavailable there. The proposition alone does not establish (G3) over every rational base.
