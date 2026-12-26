# A presentation of the source of the quadratic map

26 December 2026 · [Configuration complex](SIX.md) · [Bounded correction](CUBE.md) · [Transfer](TRANSGRESSION.md)

Fix any separable quadratic $K/k$, write $A=K^\times/k^\times$ additively and use the alternating projective coinvariants $P_j$ of [SIX §1](SIX.md). Let $Z\subset P_5^-$ be spanned by the minus projections of tuples with four points on a circle. Put $[a]=(e_a-e_{-a})/2$ in $W=\mathbb Q[A]^{\rm odd}$. Use the linear map
$$
 m:P_4^-\longrightarrow W,\qquad
 (\infty,0,1,x)\longmapsto [a]-[b]+[b-a],
 \qquad a=\arg x,\quad b=\arg(1-x).
$$
Here and below tuples on the minus side denote their minus projections. This is the cochain in [CORRECTION §4](CORRECTION.md#4-image-of-the-configuration-map). That calculation gives alternation, compatibility with conjugation and $mdZ=0$.

## 1. Two exact statements

We have
$$
 \ker m=dZ,\qquad
 D(K)^-\ \simeq\
 \frac{\ker(md:P_5^-/Z\longrightarrow W)}
 {\operatorname{im}(P_6^-\xrightarrow{d}P_5^-/Z)}. \tag{1}
$$
In particular a list with total moment zero is sufficient as input for the source. It need not already have literal boundary zero. All relations still come from six points after deleting the specified degenerate terms.

**Proof.** Any rational functional $C$ on $P_4^-$ annihilating $dZ$ extends by zero on the plus part. It is alternating, anti-invariant and has $d^*C=0$ on any five points with four on a circle. These are exactly the hypotheses used in the [primitive calculation](SIX.md#5-recover-the-odd-function-from-a-primitive) starting with $S(a,b,c)=C(a,b,c,\theta)$. That proof produces an odd $\psi$ on $A$ with $C(\infty,0,1,x)=\psi(a)-\psi(b)+\psi(b-a)$. Thus $C$ factors through $m$. Algebraic functionals separate points of $P_4^-/dZ$, proving the first equality.

Projection of cycles defines the second map. If $mdv=0$, then $dv=dz$ for some $z\in Z$ by the first equality. Hence $v-z$ is a cycle, proving surjectivity. If a cycle goes to zero it differs from a six-point boundary by an element of $Z$ that is itself a cycle. Every functional on $D(K)^-$ admits a representative vanishing on $Z$ by [SIX §7](SIX.md#7-a-limitation-of-the-circle-condition). Thus this cycle represents zero, proving injectivity. This argument uses no comparison with motivic groups. ∎

On an effectively enumerable field with equality and the quadratic arithmetic given, the lift $v-z$ can be found by increasing finite rational systems for $dz=dv$. Equality in projective alternating coinvariants of distinct tuples is decided by normalizing the first three points for each permutation. Include sign-reversing stabilizers. The proof of (1) guarantees termination on moment-zero inputs. To make the actual symbol combination closed one can instead use [the bounded formula](CUBE.md), which does not require $z$.

## 2. A distinction visible over the elliptic field

A stronger simplification would require every quadruple moment to be a sum of five-point moments. This fails even on the test field. On $P_4$ take
$$
 \partial(\infty,0,1,x)=(1-x)\wedge x\in\Lambda^2(K^\times\otimes\mathbb Q).
$$
It is alternating by substitution of $1-x,1/x$. It kills $dP_5$ by the five-term identity. For example in the [normalized five terms](SIX.md#5-recover-the-odd-function-from-a-primitive) expand the complements of the last three arguments as $(u-v)/u,(u-v)/(u(1-v)),(u-v)/(1-v)$, respectively. All wedges cancel. Thus $\partial$ on $P_4^-$ factors through $m$ by (1) and the induced map on $\operatorname{im}m$ annihilates $mdP_5^-$.

In $K=\mathbb Q(y,\theta)$ with $\theta^2=y^3+17$, use $x=\theta$. The minus projection gives
$$
 \frac12\left(\frac{1-\theta}{1+\theta}\right)\wedge\theta.
$$
This is nonzero. Use valuations at points over $\theta=1$ and $\theta=0$. The first factor has positive order at the first and zero order at the second, and the second factor has the opposite pattern. The determinant of the valuations detects the wedge. Thus $mdP_5^-\subsetneq\operatorname{im}m$. This detects a cokernel in the adjacent degree. It gives no nonzero class of $D(K)^-$.

## 3. The two tasks in this presentation

The [six-term map](SIX.md) kills $Z$ and $dP_6^-$, hence acts on (1). Its image there is precisely $H_B$ by [the correction theorem](CORRECTION.md#4-image-of-the-configuration-map). In characteristic zero under the stated comparisons the two required assertions have different tests.

- **Zero.** Every moment-zero input maps to zero modulo unrestricted relations and symbols of degree at most two.
- **Onto.** Every [inverse transfer class](TRANSGRESSION.md#1-the-transfer-class) admits such a one-pair representative after correction.

One can also bypass both assertions by proving exactness in the middle of $P_6^-\to P_5^-/Z\to W$ itself. Neither the six-term identity nor the computable correction supplies that exactness.
