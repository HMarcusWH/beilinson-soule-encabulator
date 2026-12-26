# Residue support through degree three

26 December 2026 · [Formal comparison](RELATIVE.md) · [Degree two](DEGREE-TWO.md) · [Translation](TRANSLATION.md)

**Theorem, conditional on the comparisons in §1.** Let $k$ have characteristic zero and $L=k(t)$. Take a finite rational combination $v$ with $Jv=0$ of maps of degree at most three. Assume all closed points in the zero, pole and one fibres of the nonconstant maps have degree at most two. Let $S$ be the set of quadratic points in these fibres. The motivic residues of the relative class of $v$ vanish outside $S$.

## 1. Comparison and action

Write $A(E)=H^1(\Gamma_3(E))$, $K(E)=K_4^{(2)}(E)_{\mathbb Q}$. Use $V,V_0,\mathcal R,J$ from [Campaign 22, §3](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test). The comparisons give
$$
 \ker J/(V_0+\mathcal R)
 \ \simeq\ A(L)/A(k)
 \ \xrightarrow[\sim]{\partial}\ \bigoplus_{P}K(k_P)/\operatorname{im}K(k),
 \qquad k_P=k[t]/(P).
$$
Here $P$ runs over finite closed points. The first isomorphism is the inverse of [inclusion of cycles](RELATIVE.md). That inclusion is natural for changes of constants and Möbius substitutions. Restoring infinity identifies the quotient of units by constants with degree-zero divisors. No equivariant choice of evaluation is required.

For the second isomorphism take a lift of a full cycle class in $A(L)$ to $K_5^{(3)}(L)_{\mathbb Q}$. Use its localization boundary modulo base restrictions by [KRS, Theorem 10.6, p. 102](https://arxiv.org/pdf/2606.23863#page=102) and [Example 10.8 and Theorem 10.9(i), pp. 103–104](https://arxiv.org/pdf/2606.23863#page=103). The product ambiguity disappears in these quotients, as explained in [the relative computation](RELATIVE.md#4-what-the-comparison-gives).

We spell out the equivariance needed here. A Möbius map $g$ can move infinity, so one cannot simply treat it as an automorphism of $k[t]$.

- **Edge map.** Extension of scalars along a field embedding acts entrywise on the general linear groups and preserves direct sum and rank. It therefore acts through the filtered construction and its edge maps ([KRS, Definition 9.2 and §§9.2–9.3, pp. 95–96](https://arxiv.org/pdf/2606.23863#page=95)). On the symbol side it applies the embedding to each argument, by the correlator formula in [Theorem 7.26, p. 84](https://arxiv.org/pdf/2606.23863#page=84). See also [the commutative diagram on p. 105](https://arxiv.org/pdf/2606.23863#page=105).
- **Local boundary.** For a nonrational $P$, both $P$ and $g^{-1}P$ are finite. The $P$-component is the boundary for the local ring at $P$. Indeed localizing the codimension filtration at $P$ keeps the generic point and just this closed point. Use [Weibel V, (6.6), p. 41](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=41) and [Proposition 9.2 and Remark 9.2.2, pp. 65–66](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=65). Pullback identifies the two local rings, hence their localization sequences. Thus $\partial_{g^{-1}P}(g^*\xi)=\bar g^*(\partial_P\xi)$, where $\bar g^*$ is the induced residue-field isomorphism on $K$. All rational targets, including the one at infinity, are zero.

## 2. Separate classes

Apply [the three-pair move](MIXED.md#3-remove-three-nonsplit-fibres-from-a-closed-combination), [two-pair descent](TWO-PAIRS.md) and [the split zero and pole rule](MIXED.md#1-split-zero-and-pole-fibres-suffice). Retain the lower terms. No new quadratic point is needed. In particular for fixed $B,L'$ in the two-pair calculation, its free-pole substitution uses the same table with the pole pair split. Only $B,L'$ can be nonsplit factors. The [finite merge argument](TWO-PAIRS.md#appendix-recovering-a-finite-witness-by-merging-labels) uses these same identities.

Every remaining cubic has just one quadratic point. [Step A](DEGREE-TWO.md#2-remove-multiple-irreducible-vertices) still removes degree-two symbols with multiple quadratic points, since every tensor coordinate it tests involves two distinct quadratic points. Write the result as $v_0+\sum_{B\in S}v_B$, with $v_0$ split of degree at most two and $v_B$ collecting the terms involving $B$.

Every coordinate of $Jv_B$ involving $B$ vanishes by closedness. Thus $Jv_B$ uses only rational points and lies in the kernel of total wedging. On their finite support together with infinity the [degree-one lemma](../campaign22/PLAN.md#a-solved-base-case-and-a-canonical-target-for-split-maps) supplies a sum $\ell_B$ of degree-one symbols with $J\ell_B=Jv_B$. Put $w_B=v_B-\ell_B$. The remainder $v_0+\sum_B\ell_B$ is closed of degree at most two, hence zero in the relative quotient by [degree-two descent](DEGREE-TWO.md).

## 3. Infinite orbit

Fix $B$. Each cubic in $w_B$ has the [one-pair form](ONE-PAIR.md#1-two-triples-of-equal-sum) after inversion if needed. Let $g$ range over the Möbius substitutions induced by multiplication on linear forms evaluated at $B$, parametrized by $k_B^\times/k^\times$. By [translation invariance](TRANSLATION.md), $g^*w_B-w_B$ is congruent to a combination of degree at most two. This difference is $J$-closed, and the relations preserve $J$. Degree-two descent therefore makes its relative class zero.

This subgroup is infinite since it is in bijection with $\mathbb P^1(k)$. It fixes the two geometric points of $B$ individually, by evaluation at the two conjugate roots. Any other geometric point has trivial stabilizer since a Möbius map fixing three points is the identity. Its orbit is infinite, so the closed point beneath it also has infinite orbit. Equivariance and finite support now force $\partial_P[w_B]=0$ for every $P\ne B$. Summing proves the theorem.

**Consequence.** If every $k_B$ for $B\in S$ is purely transcendental over a number field, [KRS, Example 10.8](https://arxiv.org/pdf/2606.23863#page=103) gives $K(k_B)=0$. Then $v\in V_0+\mathcal R$. For instance over $\mathbb Q(y)$ the sole quadratic $B=t^2-y$ gives $k_B=\mathbb Q(\sqrt y)$, a rational function field. For $B=t^2-(y^3+17)$ the possible residue lies in the group of the elliptic function field. Its vanishing remains open.

## 4. A rational splitting field as a first test

**Corollary for cubic primes.** Let $k$ be purely transcendental over $\mathbb Q$. Allow cubic points as well and let $S$ now include them. Suppose a single finite extension $k'/k$, itself purely transcendental over $\mathbb Q$, contains a root of each cubic in $S$. The same support conclusion holds.

Indeed change constants from $k$ to $k'$. The full cycle obtained over $k$ still represents the relative class of the new input, since only base symbols were subtracted. By §1 the edge isomorphisms commute with this extension. All cubic fibres now factor into points of degree at most two. The theorem over $k'$ confines the residues to points over $S$.

The map $k[t]\to k'[t]$ is finite étale. On the closed-point term of the localization sequence, flat pullback sends the $P$-summand to the components of
$$
 k_P\otimes_k k'=\prod_{Q\mid P} k'_Q
$$
by extension of scalars on each factor, since the base-changed fibre is reduced. Here $K(k)=K(k')=0$, so no quotient remains. Thus for $P\notin S$ the residue restricts to zero on every such factor. Each restriction is injective rationally since the composite with transfer multiplies by $[k'_Q:k_P]$ ([Weibel V, 3.3.2, p. 21](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=21)). This proves the corollary.

For $k=\mathbb Q(y)$ and sole nonrational point $C=t^3-y$, take $k'=\mathbb Q(u)$ with $u^3=y$. Then $k_C\simeq\mathbb Q(u)$, so its possible residue also vanishes. Again $v\in V_0+\mathcal R$. This support argument supplies no bound on the degrees needed in a formal witness.

[Descent by involutions](CUBICPRIME.md) removes the rational splitting field hypothesis for any collection of non-Galois cubic points. It also bounds the residual ambiguity for cyclic cubics.
