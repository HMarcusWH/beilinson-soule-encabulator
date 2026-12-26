# Primitive classes and one dilation test

26 December 2026 · Research proof for review · [Products and rank](TRANSLATE-BOUND.md) · [Independent copies](SWAP.md)

Work in one characteristic with rational coefficients. Fix the prime field $k_0$ and take
$$
 k=\overline{k_0(c,u_1,u_2,\ldots)},\qquad F=k(t),\qquad U=\overline F,
$$
where the displayed variables are algebraically independent. Choose **any** extension of $t\mapsto ct$ to a $k$-automorphism $\sigma$ of $U$. Write $H^i_q(L)=K_{2q-i}^{(q)}(L)$ and $M_q(L)=H^0_q(L)$.

## 1. Statement

For each $q\ge2$ put $M=M_q(U)$, $N=H^{-1}_{q-1}(k)$ and let $T$ act by $\sigma$. There is a possibly noncanonical splitting over $\Lambda=\mathbb Q[T,T^{-1}]$
$$
 M=\big(M_q(k)\oplus[t]N\big)\oplus \Lambda^{(I)}.                 \tag{1}
$$
The first summand is precisely the set of vectors with finite-dimensional orbit span. On this summand $(T-1)^2=0$. The free rank $|I|$ is zero if $M_q$ vanishes on all fields of the chosen characteristic and countably infinite otherwise.

In particular $\sigma-2$ is always injective. For a fixed $q$ the following are equivalent.

1. $M_q(L)=0$ for every field $L$ of the chosen characteristic.
2. $\sigma-2$ is surjective on $M$.
3. Its cokernel has finite rational dimension.

Indeed $\sigma-2$ is invertible on the first summand of (1). On a free generator the cokernel is one copy of $\mathbb Q$ by evaluation of Laurent polynomials at $2$. Any fixed nonzero rational number other than $1$ works in place of $2$. Ranging over $q\ge2$ gives the full rational field conjecture. Weight one is known, and any nonzero negative-degree class gives a nonzero degree-zero class in higher weight by multiplying by fresh units and recovering by residues, as in [TRANSLATE-BOUND §5](TRANSLATE-BOUND.md#5-from-a-first-failure-to-a-square-zero-law).

Sections 4–5 narrow the required right sides of the equation $(\sigma-2)y=x$ to a single value from a curve for each admissible global primitive class. **Solvability on these inputs remains open.**

## 2. Finite Galois supports

Restriction on rational field $K$-groups is injective and commutes with filtered unions by [SWAP §1](SWAP.md#1-two-facts-about-the-coefficients). It is an isomorphism for purely inseparable algebraic extensions. For the latter assertion reduce to a finite such extension $B/A$. The composite of transfer and then restriction on $K_n(B)$ is induced by tensoring with the bimodule $B\otimes_A B$. This finite local algebra has residue field $B$ via multiplication and length $[B:A]$. Filtering it by a composition series, each quotient is the ordinary $B$-bimodule. Additivity gives multiplication by $[B:A]$. The isomorphism by restriction respects weights by naturality. Similarly for finite Galois extensions the tensor algebra is a product indexed by the Galois group, so restriction after transfer is the sum of conjugates. Thus rational invariants descend, also in each weight by restriction injectivity.

Let $E$ run through the finite Galois subextensions of $U/F$, including $F$. Every element of $M$ comes from some $M_q(E)$. In positive characteristic first remove purely inseparable extensions as above, then take a Galois closure. Let $e_E$ average over $\operatorname{Aut}(U/E)$, computed for each vector in any finite Galois extension of $F$ containing $E$ and supporting that vector. By descent it projects onto $M_q(E)$. In a common finite Galois extension the averaging subgroups are normal, so
$$
                        e_D e_E=e_{D\cap E}.
$$
Put
$$
 V_E=M_q(E)\cap\bigcap_{D\subsetneq E}\ker e_D,
$$
where $D$ also runs over Galois subextensions over $F$. Then
$$
                M=\bigoplus_E V_E,\qquad \sigma V_E=V_{\sigma E}.       \tag{2}
$$
Indeed on $M_q(E)$ the finite product of $1-e_D$ over proper Galois subextensions projects to $V_E$ and the difference from the identity has image in the sum of the smaller spaces $M_q(D)$. This proves spanning by induction. On $V_E$ the operator $e_D$ acts as the identity if $E\subseteq D$ and as zero otherwise, by the intersection formula. In a finite relation apply the projection indexed by a minimal participating field. This proves independence. Conjugation of the averaging groups gives equivariance, also for every automorphism of $U$ preserving $F$ setwise.

Each infinite orbit of fields in (2) gives a free module, with a rational basis of one $V_E$ as Laurent module basis. The finite orbits require more care.

## 3. Periodic covers and the rank dichotomy

Suppose $\sigma^m E=E$ for some $m>0$. On the smooth projective curve with function field $E$ the restriction gives an infinite order automorphism, since on $t$ it acts by multiplication by $c^m$. A positive power fixes every point above $0$ and $\infty$. This forces genus zero. Indeed on a curve $X$ of genus $g\ge1$ the stabilizer of a point $P$ has only finitely many automorphisms. Use the embedding by a sufficiently large multiple of $P$. The projective linear stabilizer of the embedded curve and point is of finite type and its tangent space injects into $H^0(X,T_X(-P))=0$ by degree $1-2g$. For injectivity, an infinitesimal linear map acting trivially on the curve would have every line of the embedded curve as an eigenline, forcing a scalar by irreducibility and nondegeneracy. All automorphisms fixing $P$ extend in this embedding, proving finiteness.

On the projective line a nonidentity automorphism fixes at most two points. Hence each of the two fibers has a single point. Taking a coordinate $r$ with zero and pole at these points and rescaling gives
$$
             E=k(r),\qquad t=r^d,\qquad d=[E:F].
$$
Here $d$ is prime to the characteristic in positive characteristic by separability. In fact $\sigma E=E$ and $\sigma r=a r$ for some $a\in k^\times$ with $a^d=c$.

By [affine-line localization](VANISHING.md#1-one-sufficient-identity-in-each-weight) with the [local residue splitting](TRANSLATE-BOUND.md#2-local-and-curve-facts),
$$
      M_q(E)=M_q(k)\oplus[r]N\oplus
                    \bigoplus_{b\in k^\times}[r-b]N .
$$
The first two terms are $B=M_q(k)\oplus[t]N$ since $[t]=d[r]$. On $B$ we have $(T-1)^2=0$. Modulo $B$ the summands for $b\ne0$ are permuted via $b\mapsto b/a$, with no finite orbit. Indeed $\sigma[r-b]=[a]+[r-b/a]$. Thus $M_q(E)/B$ is free over $\Lambda$. For $E=F$ the quotient splits off by freeness. For $E\ne F$ the space $V_E$ embeds as a submodule in this quotient since $B\subseteq M_q(F)$, so it too is free over the principal ideal domain $\Lambda$. This proves (1), including its locally finite part since no nonzero vector in a free summand has finite-dimensional orbit span.

We verify that no finite positive free rank can occur. First, $M=M_q(k)$ implies $M=0$. To see this, every vector is supported on the algebraic closure inside $U$ of a field generated by finitely many variables of the displayed transcendence basis over $k_0$. Under the equality it is also supported on the algebraic closure of the field generated by **all but one** of the variables, whichever one we omit, by permuting the basis. Drop a variable in the finite support by intersecting these two supports over the algebraic closure of the remaining finite list. These fields are linearly disjoint over this algebraically closed common base by independence of the other variables, as in [SWAP §3](SWAP.md#3-construction-and-proof-of-1). The specialization argument of [SWAP §2](SWAP.md#2-independent-copies) works verbatim over that base, giving descent to it in place of vanishing. Weight descends by restriction injectivity. Repeat to reach the algebraic closure of $k_0$, where positive even groups vanish. Every finitely generated field of this characteristic embeds in $U$, so $M=0$ implies vanishing over all fields by continuity and injectivity.

Now assume $M\ne0$. If $N\ne0$, already $M_q(F)/B$ has infinite free rank since $k^\times/\langle c\rangle$ is infinite. Otherwise $M_q(F)=M_q(k)$ and some $V_E\ne0$ for $E\ne F$. The finite separable cover corresponding to $E$ has a nonempty finite branch set by [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B). Change the coordinate on the base to put the branch set $S$ in the affine line. This operation and translations of $S$ are realized by $k$-automorphisms of $F$ extended to $U$, preserving nonvanishing of the corresponding $V_E$ by (2).

Choose $b_i\in k$ for $i\ge1$ algebraically independent over $k_0(c,S)$. Realize copies with branch sets $S+b_i$. The sets
$$
                         c^j(S+b_i)\qquad (i\ge1,\ j\in\mathbb Z)
$$
are pairwise disjoint, since each equality between points from distinct sets would give a nontrivial linear relation on one or two of the $b_i$ over $k_0(c,S)$. The action of $\sigma$ on branch sets is dilation by $c$ or its inverse according to coordinate convention. We obtain infinitely many distinct infinite orbits with nonzero summands in (2). Finally $M$ is countable by countability of $U$ and the finite diagram description of $K$-classes. This completes the proof of §1.

## 4. Global primitive classes

Let $A/k$ be a positive-dimensional simple abelian variety. Take $\xi\in K_{2q}^{(q)}(A)$, $q\ge2$. For the addition $m$ and the two projections $p_1,p_2$ from $A\times A$, impose the two identities
$$
     m^*\xi=p_1^*\xi+p_2^*\xi,\qquad
                  p_1^*\xi\cdot p_2^*\xi=0.                       \tag{3}
$$
These are **scheme** equalities in $K_{2q}^{(q)}(A\times A)$ and $K_{4q}^{(2q)}(A\times A)$ respectively. Write $f_L(P)=P^*\xi$ for $L/k$.

**Claim.** Failure of rational field vanishing in this characteristic is equivalent to existence of data (3) whose generic value is nonzero. We allow the weight to change. One direction is immediate. For the other we use two cases.

First suppose all strictly negative degrees vanish for fields of this characteristic. On a smooth projective integral $X/k$ the generic restriction
$$
                   K_{2h}^{(h)}(X)\longrightarrow M_h(k(X))
$$
is then injective for every $h>0$. Indeed use the rational Adams decomposition and coniveau spectral sequence in [Geisser, §3.1, pp. 115–116](https://www2.rikkyo.ac.jp/web/geisser/Tate_KtheoryJournal.pdf#page=7). At positive codimension $s$ the terms with total $K$-degree $2h$ have summands
$$
                   K_{2h}^{(h-s)}(\kappa(x))=H^{-2s}_{h-s}(\kappa(x)).
$$
These vanish by hypothesis for positive weight and by [the field weight range, Weibel IV, proof of Theorem 5.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=51) for nonpositive weight. Thus the positive coniveau filtration vanishes, proving injectivity. Now [TRANSLATE-BOUND §5](TRANSLATE-BOUND.md#5-from-a-first-failure-to-a-square-zero-law) gives a generically nonzero law on a simple $A$ over our $k$, which is isomorphic to the countable field used there. Project its representative to Adams weight $q$ by the rational decomposition. All evaluations are preserved since pullbacks respect weights and the values were already of weight $q$. The two equations hold at the generic point of $A\times A$. Apply injectivity for $h=q,2q$ to obtain (3).

Next suppose there is a strictly negative failure. Choose $0\ne x\in H^{-s}_h(L)$, $s\ge1$, minimizing transcendence degree among **strictly negative** failures in all positive weights over finitely generated fields. As in [TRANSLATE-BOUND §§2–3](TRANSLATE-BOUND.md#2-local-and-curve-facts), we get a smooth projective curve $C$ over an algebraically closed field $k'$ of one lower transcendence degree, a point $O$, and a class $\beta\in K_{2h+s}(C)$ restricting generically to the image of $x$ and evaluating to zero at $O$. Indeed the residues have degree $-s-1$ and the evaluation has degree $-s$, so this use of minimality stays within strictly negative degrees. Write $J$ for the Jacobian and $\mathcal P$ for the universal line bundle on $C\times J$ normalized at $O$.

Use the modified class
$$
   \zeta=(p_J)_*\big(p_C^*\beta\cdot\log[\mathcal P]\big)
                              \ \in K_{2h+s}(J).                    \tag{4}
$$
Here the logarithm is the usual finite series in $[\mathcal P]-1$. Indeed on the smooth projective products in use, multiplication by a line bundle minus one lowers the support dimension filtration on $G_0=K_0$. On a structure sheaf of an integral subvariety the difference vanishes over a dense open by generic triviality and hence comes from lower-dimensional support by localization. These structure sheaves generate by dévissage. Thus the operator, and hence the element, is nilpotent.

On $C\times J\times J$ pullback by addition on the last two factors takes the normalized line bundle to the tensor product of its two pullbacks from $C\times J$. This follows from the normalized Picard functor. The logarithm changes this tensor product to a sum. By flat base change in (4), $\zeta$ is therefore primitive as a scheme class. On a fiber over any field-valued point of $J$, $([\mathcal P_a]-1)^2=0$ by rank and determinant on the smooth curve, so evaluation agrees with the unmodified formula of [TRANSLATE-BOUND §3](TRANSLATE-BOUND.md#3-evaluation-on-the-jacobian-and-a-product-bound). Consequently every evaluation has weight $h$ and the evaluation at $[\eta-O]$, with $\eta$ the generic point of $C$, is the nonzero image of $x$. Projecting to weight $h$ preserves both primitivity and these evaluations.

After extension to $k'(z_1,\ldots,z_s)$ multiply successively by the pullbacks of the fresh unit classes $[z_i]$. The resulting primitive class has degree $2(h+s)$ in $K$-theory and weight $h+s$. Its indicated evaluation stays nonzero by successive residues. The external square now vanishes **globally**, since it contains the same odd base factor $[z_1]$ twice. As in [TRANSLATE-BOUND §5](TRANSLATE-BOUND.md#5-from-a-first-failure-to-a-square-zero-law), a nonzero additive evaluation is nonzero generically. Extend the new base to $k$, pull back by an isogeny from a product of simple varieties and restrict to a factor with nonzero evaluation. Dominance preserves generic nonvanishing by restriction injectivity, and additivity ensures such a factor exists. Both equations are preserved by pullback along group homomorphisms. This proves the claim.

**An unconditional case in positive characteristic.** If $A$ and the weight-$q$ class both descend to $\mathbb F_r$, a primitive class as above is zero. Indeed for the base change $\pi$ of the $r$-power Frobenius endomorphism, $\pi^*\xi=r^q\xi$ by [Geisser, Proposition 3.1](https://www2.rikkyo.ac.jp/web/geisser/Tate_KtheoryJournal.pdf#page=7) on the model. Primitivity gives $(\pi-[r^q])^*\xi=0$. Since $\dim A=g>0$, the degrees of $\pi$ and $[r^q]$ are $r^g$ and $r^{2qg}$, respectively, the former by smoothness and the latter by [Milne, Abelian Varieties, §8](https://www.jmilne.org/math/xnotes/AVs.pdf#page=13). Thus their difference is a nonzero endomorphism and hence an isogeny by simplicity. Pullback by an isogeny is injective on primitive classes rationally, by composing with an isogeny back giving scalar multiplication. This proves the assertion without the square-zero condition. Descent of the variety alone would not justify the Frobenius equality on the class.

## 5. One curve and one equation per class

For any additive evaluation on a simple $A/k$ with nonzero generic value, and every extension $L/k$, the induced map
$$
     (A(L)/A(k))\otimes\mathbb Q
             \ \longrightarrow\ M_q(L)/M_q(k)                       \tag{5}
$$
is injective. To prove this let $P\in A(L)$ be nonconstant with $f_L(P)$ in the base. Its image has positive-dimensional integral closure $Z$ in $A$, and restriction injectivity implies that the evaluation at the generic point of $Z$ is that same base value. The closed irreducible images of $(Z\times Z)^n$ under sums of $n$ differences are nested and stabilize by dimension, since the maps are proper and equality at one step implies equality thereafter. Their stable reduced image is a positive-dimensional connected closed subgroup, hence all of $A$ by simplicity. At a generic tuple all component evaluations are equal, so the value of the sum of differences is zero. This contradicts dominance and generic nonvanishing by restriction injectivity. Clearing denominators proves (5).

For data (3) choose any integral curve in $A$, for instance by taking hyperplane sections and an irreducible component. Let $C$ be its normalization and $h:C\to\mathbb P^1$ a finite separable map, obtained from a separating transcendence basis over the perfect field $k$. Take a coordinate making $\infty$ unbranched in the Galois closure and write $S\subset k$ for its finite branch set. Choose $b\in k$ transcendental over $k_0(c,S)$. Identify $t=h+b$ and embed the Galois closure $E$ over $F$ into $U$. Let $P$ denote the resulting generic curve point in $A(E)$ and set
$$
                               x=f_E(P)\in M.
$$
Then the following are equivalent.

- The evaluation law vanishes on all extensions of $k$.
- There exists $y\in M$ with $(\sigma-2)y=x$.

The forward implication uses $y=0$. Otherwise the law has nonzero generic value as in [TRANSLATE-BOUND §5](TRANSLATE-BOUND.md#5-from-a-first-failure-to-a-square-zero-law). By (5), $x$ is nonconstant. But $e_F x$ is constant. Indeed the sum of all Galois conjugates of $P$ belongs to $A(F)=A(k)$, since by properness a rational map from the line extends over $\mathbb P^1$, and [abelian varieties have no rational curves, Bhatt, Corollary 1.3.15](https://www.math.ias.edu/~bhatt/teaching/mat731f17/lectures.pdf#page=11). Apply additivity and divide by the group order.

Hence in (2) some component of $x$ in $V_D$ for $F\subsetneq D\subseteq E$ is nonzero. Its branch set is a nonempty subset of $S+b$. By the disjointness argument in §3, $\sigma^jD$ cannot lie in $E$ for any $j\ne0$. All other components of $x$ along this infinite orbit vanish. Thus projection to the free module of this orbit gives a single nonzero constant Laurent coefficient. It cannot be divisible by $T-2$, by evaluation at $2$. This proves the equivalence.

In fact the independent choices $b_i$ of §3 give infinitely many linearly independent images in $M/(\sigma-2)M$ if the law is nonzero. The nonconstant components lie on disjoint families of orbits. Each right side is defined over an extension of $F$ of degree at most $\deg h$, since the original point already comes from the curve field. Thus even a finite rank bound on the cokernel images for these shifts of a **fixed** cover per class would suffice. The decomposition proves the lower bound in the event of failure. It gives no such upper bound.
