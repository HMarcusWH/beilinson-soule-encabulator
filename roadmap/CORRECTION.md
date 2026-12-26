# Which one-pair classes are closed?

26 December 2026 · [Six-term cocycle](SIX.md) · [One-pair moments](ONE-PAIR.md#3-a-sufficient-condition-for-closedness-to-eliminate-these-triangles) · [Degree two](DEGREE-TWO.md)

Let $B$ be an irreducible quadratic over $k$, with residue field $K$ and $A=K^\times/k^\times$ written additively. Let $U$ be the rational weight-three symbol space modulo the unrestricted relations and symbols of degree at most two. Define $H_B\subset U$ as the image of $J$-closed combinations of the following symbols.

- Cubics whose only nonsplit factor among the three fibres is $B$.
- Arbitrary symbols of degree at most two.

The [degree-two theorem](DEGREE-TWO.md) shows that the image of such a closed combination vanishes in $U$ exactly when the combination reduces to constants modulo the unrestricted relations. Indeed an equality to degree at most two modulo relations leaves a closed remainder there.

**Theorem.** For separable $K/k$, the map of [the six-term calculation](SIX.md) has image exactly $H_B$. In particular
$$
 D(K)^-\twoheadrightarrow H_B
$$
is a surjection. Vanishing of this particular map is equivalent to descent on the indicated closed combinations. No injectivity of the map is asserted. For purely inseparable $K/k$ we already have $H_B=0$ by [the translation law](TRANSLATION.md).

The main point is a converse to the use of the odd moments. On any combination of oriented one-pair cubics their vanishing is precisely the condition that degree-two and degree-one symbols can correct $J$.

## 1. The local tensor

As in [the one-pair calculation](ONE-PAIR.md#1-two-triples-of-equal-sum), an oriented cubic $f$ has zero fibre $B$ and a rational point $z$, pole triple $P$, and one triple $O$. The labels satisfy $\Sigma P=\Sigma O$. Set
$$
 V=\mathbb Q[A],\qquad v_X=\sum_{a\in X}e_a,\qquad
 \Delta=v_O-v_P,\qquad W=v_P-e_z.
$$
Write $\epsilon(e_a)=1$ on $V$. Include the original infinity point in each divisor by giving it the coefficient that makes the total degree zero. This change is injective, with inverse on its image deleting infinity. In the full divisor space $\mathbb Q e_B\oplus V$,
$$
 Df=e_B-W,\qquad D(1-f)=\Delta,\qquad
 J[f]=((e_B-W)\wedge\Delta)\otimes(e_B-W).
$$
Here $\epsilon(W)=2$ and $\epsilon(\Delta)=0$.

All components involving $B$ are encoded by
$$
 L[f]=\Delta\otimes W\in V\otimes V.
$$
Indeed the $e_B\wedge V\otimes V$ component is $-L[f]$ after suppressing $e_B$. The other two components with $B$ are $\Delta\wedge W$ in the slot with last factor $e_B$, and $\Delta$ in the slot with $e_B$ in both wedge and last factor. They are recovered by exterior multiplication and by $\tfrac12(1\otimes\epsilon)$, respectively.

For distinct split pairs $X,Y$ of equal group sum, scale their forms to agree at $B$. The quadratic $(X-Y)/X$ has the analogous tensor
$$
 (v_Y-v_X)\otimes v_X. \tag{1}
$$
Indeed the difference is a nonzero multiple of $B$ and the two pairs are disjoint, since a common point with equal sums would make them equal. Let $L_2$ be the span of (1). Equal pairs may be included with zero tensor.

## 2. Determine the annihilator of the quadratic columns

A linear functional on $V\otimes V$ is an array $h(b,a)$, evaluated on $e_b\otimes e_a$. Suppose it kills (1). Put
$$
 \psi_a(t)=h(a+t,a)-h(a,a).
$$
Then $\psi_a$ is odd, by $X=(a,a)$ and $Y=(a+t,a-t)$. For $X=(a,d)$ and $Y=(a+t,d-t)$ with $l=d-a$, the condition is
$$
 (\psi_a-\psi_d)(t)+(\psi_a-\psi_d)(l-t)=(\psi_a-\psi_d)(l).
$$
Consequently $(\psi_a-\psi_d)(t+l)-(\psi_a-\psi_d)(t)$ is constant in $t$.

We show that $\psi_a-\psi_0$ is additive for every $a$. On the space of functions $A\to\mathbb Q$ modulo constants let $T_h$ translate the argument by $h$, $D_h=T_h-1$, and $g(a)$ be the class of $\psi_a-\psi_0$. The preceding calculation gives
$$
 D_{a-d}(g(a)-g(d))=0,\qquad T_a g(a)=g(a).
$$
Expanding the first identity using the second gives $D_{-d}g(a)=D_a g(d)$. Apply $T_d$ and use commutation to obtain
$$
 D_dg(a)=-D_ag(d).
$$
Thus $D_bD_dg(a)$ is symmetric in $b,d$ and skew in $d,a$. The two ways of expressing the transposition of $a,b$ by these transpositions give opposite signs. Hence $D_bD_dg(a)=0$.

For $f=\psi_a-\psi_0$ this says $D_bD_d f(t)$ is constant in $t$. Substituting $-t-b-d$ for $t$ negates the expression by oddness, so the constant is zero. Evaluating at $t=0$ proves additivity since $f(0)=0$.

It follows that
$$
 h(b,a)=h(a,a)+\psi_0(b-a)+\lambda_a(b-a)
$$
with each $\lambda_a:A\to\mathbb Q$ additive. The first and last terms pair trivially with $\Delta\otimes W$ for every oriented cubic, since $P,O$ have the same size and group sum. The remaining term gives precisely
$$
 M_\psi(f)=[P:O]_\psi+[O:z]_\psi+[z:P]_\psi,\qquad
 [X:Y]_\psi=\sum_{a\in X,b\in Y}\psi(b-a), \tag{2}
$$
where $\psi=\psi_0$. Conversely every odd $\psi:A\to\mathbb Q$ gives a functional $h(b,a)=\psi(b-a)$ killing (1), since simultaneous reflection about the common pair sum preserves both pairs and reverses differences.

By separation of vector subspaces, for any finite combination $v$ of oriented cubics,
$$
 L(v)\in L_2\quad\Longleftrightarrow\quad
 M_\psi(v)=0\ \text{for every odd }\psi:A\to\mathbb Q. \tag{3}
$$
This is algebraic duality, including for infinite $A$. Membership in the span means a finite linear combination of columns.

## 3. Complete the correction

When (3) holds, subtract a combination of the indicated quadratics to remove $L(v)$. By §1 all components of $J$ involving $B$ are now zero. What remains is a tensor on rational points in
$$
 \ker\big(\Lambda^2 V^0\otimes V^0\longrightarrow\Lambda^3 V^0\big),
 \qquad V^0=\ker(\epsilon:V\to\mathbb Q).
$$
Indeed full divisors have degree zero, and every $J$-column has zero total exterior product. The degree-zero divisor space with $B$ is the direct sum of $V^0$ and the span of $e_B-2e_\infty$, so a tensor supported only on rational labels belongs to the displayed space.

Degree-one symbols span this kernel. On a finite support enlarged to include infinity put $x_i=e_i-e_\infty$ for the other labels. The Möbius functions on triples $i,j,\infty$ supply $x_i\wedge x_j\otimes x_i$ and $x_i\wedge x_j\otimes x_j$ up to sign. On each triple of distinct finite indices $i,j,k$, the three all-distinct basis tensors with cyclic order have the same total exterior product, so their kernel is spanned by two differences. Functions with those three points as zeros, poles and ones supply those differences modulo the already handled repeated-index terms, by expanding
$$
 ((x_i-x_j)\wedge(x_k-x_j))\otimes(x_i-x_j)
$$
and its cyclic permutations. Subtract degree-one symbols to obtain a closed combination. These corrections preserve the class in $U$.

Conversely, if adding symbols of degree at most two corrects $J$, terms involving two or more irreducible quadratics disappear by [Step A](DEGREE-TWO.md#2-remove-multiple-irreducible-vertices), whose tests require two such primes and receive nothing from the given cubics. The remaining quadratics involving $B$ are combinations of the two orientations in (1) modulo inversion and the three-term relation. Thus $L(v)\in L_2$. This also follows by applying the [moment functional on $J$](ONE-PAIR.md#3-a-sufficient-condition-for-closedness-to-eliminate-these-triangles).

**Fixed formula, 26 December 2026.** The [eight-label identity](CUBE.md) replaces the following search. It bounds the number of quadratic columns by 216 per oriented cubic and leaves the exact universal moment on every input.

For an effective field with the labels given, the positive direction of (3) admits a terminating search. Restrict to the subgroup generated by the finitely many labels of the input, including the $z$ labels. The same proof of (3) works there, since odd functions on a subgroup extend by zero. Enumerate group words of increasing length and solve the finite rational systems for (1) on the resulting sets. On an input satisfying (3) a finite witness occurs, after which the degree-one correction above is explicit.

## 4. Image of the configuration map

Assume $K/k$ separable. Write $T:P_5(K)\to U$ for the [five-point construction](SIX.md#1-five-points). It kills $dP_6(K)$ and is odd under conjugation. Put
$$
 I=T(\ker(d:P_5(K)\to P_4(K)))\subseteq U,
$$
which is the image of $D(K)^-$.

**First, $I\subseteq H_B$.** For any odd scalar $\psi$, define on quadruples
$$
 C_\psi(\infty,0,1,x)=\psi(\arg x)-\psi(\arg(1-x))
 +\psi(\arg(1-x)-\arg x).
$$
Extend by projective normalization and set it to zero on repetitions. It is alternating, since replacing $x$ by $1-x$ or $1/x$ changes the sign, and these substitutions generate the signed cross-ratio action. It vanishes on quadruples on a circle. Moreover $d^*C_\psi$ vanishes on any five points with four on a circle. To see this, normalize the circle to $\mathbb P^1(k)$ and the fifth point to $\theta$ by a further affine change over $k$ if it lies outside the circle. On $(a,b,c,\theta)$ with the first three labels rational, its value is
$$
 \psi(b-a)+\psi(c-b)+\psi(a-c)
$$
in the group labels of [the primitive calculation](SIX.md#5-recover-the-odd-function-from-a-primitive). Indeed the normalized cross ratio is $(\theta-b)(c-a)/((\theta-a)(c-b))$ in field coordinates, with the usual conventions at infinity. Its direction is $b-a$ in labels, and that of its complement is $c-a$. This expression is already an alternating edge boundary.

On any genuine five-point generator the expansion in [that calculation](SIX.md#5-recover-the-odd-function-from-a-primitive) gives $d^*C_\psi$ equal to (2) for the corresponding oriented cubic. Thus for any configuration cycle, choose oriented cubic representatives term by term for its image under $T$, using zero for degenerate terms. Every moment on their sum vanishes since $C_\psi$ is a cochain on coinvariants. By §§2–3 they admit the required correction. This proves the inclusion.

**Conversely, $H_B\subseteq I$.** Compose $T$ with the quotient $U\to U/I$. Its induced map on $D(K)^-$ is zero by definition. The proof in [§5 of the six-term calculation](SIX.md#5-recover-the-odd-function-from-a-primitive) applies verbatim with coefficients in $U/I$. It gives an odd function with values in $U/I$ expressing the image of every oriented cubic by (2).

Now take a closed input defining a class in $H_B$. By even inversion put any nonsplit pole pair into the zero fibre. Cubics with only the one-fibre nonsplit reduce to degree at most two by [the mixed cubic reduction](MIXED.md#1-split-zero-and-pole-fibres-suffice), retaining their lower terms in the input. The remaining oriented cubics therefore admit a correction, so (3) holds. Their summed moment also vanishes for an odd function with values in $U/I$, by composing with every scalar linear functional. Thus their class in $U/I$ is zero, proving the reverse inclusion. ∎

## 5. The endomorphism at a quadratic point

This consequence assumes the [configuration comparison](../campaign6/Comparison.md#3-identifying-the-coefficient-module), the [relative comparison](RELATIVE.md) and [equivariance of localization](PURITY3.md#1-comparison-and-action). Work in characteristic zero and write $K_4(E)$ here for $K_4^{(2)}(E)_{\mathbb Q}$ only.

Put $R=\ker J/(V_0+\mathcal R)$. The map $R\to U$ is injective by the degree-two theorem. Thus we can regard $H_B$ as a subspace of $R$. In fact $H_B$ is supported only at $B$. To see this even when auxiliary quadratics use other centres, project a closed representative to its oriented cubic terms in §4. Replace its corrections by those of §3, which use only $B$ and rational points. The resulting closed combination has the same image in $U$, hence in $R$. Apply [quadratic residue support](PURITY3.md). Consequently the $B$-residue is injective on $H_B$.

The configuration comparison is equivariant for the automorphism of $K/k$, since it acts on points, on the coefficient module and on the filtered construction by applying the automorphism to each entry. Restriction identifies $K_4(k)$ with the invariant part of $K_4(K)$ by [transfer](CUBICPRIME.md#3-descend-an-off-support-residue). Projection by $(1-\mathrm{conj})/2$ identifies the quotient by that image with the minus part. We now have a specified endomorphism
$$
 \mathcal E_B:\quad
 K_4(K)^-\ \simeq\ D(K)^-
 \ \xrightarrow{T}\ H_B
 \ \xrightarrow{\partial_B}\ K_4(K)/\operatorname{im}K_4(k)
 \ \simeq\ K_4(K)^- .
$$
Its image is exactly the part of the relative residue group realized by the stated cubic inputs. The map into the formal quotient comes from §§1–4, including a terminating procedure to supply the missing lower terms. Evaluating the last residue on an arbitrary formal cycle still uses the comparison. No algorithm for that last map is assumed.

**Equivalence at prime level two.** For a fixed $k$ of characteristic zero, unrestricted (G3) on all inputs of degree at most three whose fibre factors have degree at most two is equivalent to $\mathcal E_B=0$ for every quadratic point $B$. Indeed [separation](PURITY3.md#2-separate-classes) decomposes every such closed class into the $H_B$, with disjoint residue supports. Conversely, every element of each $H_B$ has a representative of that form. Surjectivity in §4 and injectivity of the residue on $H_B$ give the equivalence.

**What remains.** Proving that $\mathcal E_B=0$ would close this cubic case. To infer vanishing of the *whole* minus part by that route would also require surjectivity of $\mathcal E_B$, or a separate generation theorem. Neither follows from §4. For $k=\mathbb Q(y)$ and $B=t^2-(y^3+17)$ both issues remain.

**Correction, 26 December 2026.** The previous claim that solving both questions for all quadratic extensions still leaves other residue fields in this weight and characteristic was too weak. By [independent copies](SWAP.md), just $t^2+1$ over $\mathbb R$ suffices for every characteristic-zero field in weight two and degree zero. Other weights and characteristics still require proof. See also the [moment presentation](CIRCLE.md) and [inverse transfer](TRANSGRESSION.md).
