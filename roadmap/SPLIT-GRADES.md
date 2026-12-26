# Prescribing both entries of several residual pairs

26 December 2026 · Research proof for review · [Integral grades](BALANCED.md#1-integral-grades) · [Other fresh labels](FRESH-LABELS.md)

Let $E/\overline{\mathbb Q}$ have origin $0$ and write $V=E(\overline{\mathbb Q})\otimes_{\mathbb Z}\mathbb Q$. For a base-point-free cubic pencil $P$ let $P(t)$ denote the full fibre containing $t$, and $m(P)$ its ordinary elliptic sum. A triple fibre means $3[x]$ for a point $x$.

## 1. Simultaneous prescription

Let $P_1,\ldots,P_n$ be a finite list with **pairwise distinct ordinary sums** $m_i=m(P_i)$ and no triple fibres. Fix a finite-dimensional rational subspace $B\subset V$ containing the images of the $m_i$. There are infinitely many choices of a common point $t$ with all fibres
$$
                  P_i(t)=[t]+[y_i]+[z_i]
$$
reduced and with
$$
                  t,\quad y_1-z_1,\quad\ldots,\quad y_n-z_n
                  \quad\text{independent in } V/B.                 \tag{1}
$$
Either ordering works in each pair. The sums $m_i$ may have equal images in $V$, or equal grades. One can impose arbitrary finite exclusions on $t$.

Thus a grading $g:B\to\mathbb Q^r$ can be extended with any prescribed grades $T,Y_i,Z_i$ on $t,y_i,z_i$ satisfying
$$
                   Y_i+Z_i=g(m_i)-T.
$$
Indeed prescribe $T$ and the differences $Y_i-Z_i$ on the independent classes in (1), then use $y_i+z_i=m_i-t$. In particular integral assignments are allowed. The old span can contain any finite list of previously used points. The conclusion concerns **extending** a grading on this span. It makes no assertion for a grading fixed in advance on all of $V$.

## 2. Distinguishing the quadratic covers

Work first over $k=\overline{\mathbb Q}$. Write $f:E\to\mathbb P^1$ for one of the pencils and $L=f^*\mathcal O(1)$. The ramification divisor $R$ has degree six and $\mathcal O(R)\simeq L^2$ by the divisor of the differential $df$. All ramification is simple. Its images are distinct since two double points cannot occur in a cubic fibre. Write $D$ for these six branch values, and $A$ for the six single points in their fibres, so
$$
                        f^*D=2R+A .
$$

Over the generic $t$ of $E$, ordering the other two points of $P(t)$ gives a quadratic cover. We compute its square class. Over the generic point of $\mathbb P^1$, ordering the three points up to even permutation gives the sign character of the three sheets. This character branches exactly at $D$. Indeed at each branch value local inertia exchanges the two sheets at the double point and fixes the third, by the local parameter map of degree two. Away from these values the covering is étale. Over $k(\mathbb P^1)$ the square class with this branch set is unique. The quotient of two representatives has even divisor, hence is a square since every degree-zero divisor on $\mathbb P^1$ is principal and constants in $k$ are squares.

Choose a point $u$ outside $D$ and a function $d$ with divisor $D-6[u]$. The sign cover therefore adjoins $\sqrt d$. On passing to $k(E)$ one sheet is distinguished, and the same sign records the ordering of the other two. Thus the residual cover adjoins a square root of $d\circ f$, with
$$
 \operatorname{div}(d\circ f)=A-2C,\qquad
 C=3f^*[u]-R,\qquad \mathcal O(C)\simeq L.                     \tag{2}
$$
The six odd valuations give a nontrivial character. Moreover the square class determines $A$ by parity and then the class of $C$ by (2). In detail, equality of two square classes implies $A_i=A_j$ since both are reduced. The divisor of the quotient of representatives is then $2(C_j-C_i)$, so a square root of the quotient has divisor $C_j-C_i$. This would give $L_i\simeq L_j$, equivalent in degree three to $m_i=m_j$.

Consequently the quadratic characters for our list are nontrivial and pairwise distinct. In particular any **two** residual covers have a geometrically irreducible fibre product over the open of unramified fibres, of degree four over $E$. This conclusion needs no independence of all the characters as a family over $\mathbb F_2$.

## 3. Specializing the covers

Choose a number field $K$ defining the curve, pencils and points representing a spanning list for $B$. Use the degree-two map $\pi:E\to\mathbb P^1$ given by the quotient by negation. Consider the following finite list of maps to $\mathbb P^1$.

- $\pi$ itself.
- Each residual cover followed by $\pi$.
- Each product of two distinct residual covers over $E$, followed by $\pi$.

Use normalizations of the curves and restrict to an open where all these maps are finite étale, the fibres of all pencils at both points over the base are reduced, and the covers are the literal choices of the other points. The degrees are $2,4,8$ respectively, with geometrically irreducible sources by §2.

Only finitely many torsion points of $E$ have degree at most four over $K$. Indeed choose two good primes of different residue characteristics. Over extensions of degree at most four the residue fields at either prime have bounded size. By [Silverman, *The Arithmetic of Elliptic Curves*, VII, Proposition 3.1](https://www.math.ens.psl.eu/~benoist/refs/Silverman.pdf#page=208), reduction injects the prime-to-residue-characteristic torsion at each prime. The two bounds together bound the entire order.

Exclude this finite set for $t$ and each $y_i-z_i$. These exclusions remove only finitely many base points. For a difference, the map to $E$ on the residual cover is nonconstant. At a point above a single point of a ramified fibre the two other points coincide, so their difference specializes to zero. At the generic point they are distinct. Here the two residual points extend to maps on the smooth complete cover by properness, and their sum as a divisor specializes to $P_i(t)-[t]$. We can also remove the images of any prescribed finite list of forbidden $t$.

By [Serre, *Topics in Galois Theory*, Proposition 3.3.5](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf#page=39) and [Theorem 3.4.1](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf#page=40), infinitely many $K$-rational base values give irreducible fibres for **all** the maps. Indeed on a smaller open each cover is given by the minimal polynomial of a primitive element, by clearing denominators and keeping its powers a basis. For each polynomial the bad specializations lie in a thin set. Their finite union, even with any further finite exclusions, cannot cover $\mathbb P^1(K)$.

Choose a point $t$ over such a value. Then $[K(t):K]=2$, with conjugate $-t$. The two choices in each residual pair are conjugate over $K(t)$, and each two pairs together have an orbit of size four over $K(t)$. This follows from the degrees of the irreducible fibres in the tower over the degree-two point. In particular $t$ and each difference $y_i-z_i$ have degree at most four over $K$ and are nontorsion by the exclusions.

In the finite Galois group of the compositum of the residual quadratic extensions over $K(t)$, the vectors $y_i-z_i$ have distinct nontrivial sign characters $\chi_i$. The group fixes $B$ and $t$. Given a rational relation modulo $B$ in (1), apply the average of the group elements weighted by $\chi_i$. This leaves just the coefficient times $y_i-z_i$ in $V$, forcing that coefficient to vanish. Finally $t$ is independent modulo $B$ since it is nontorsion and conjugate over $K$ to its negative, whereas $B$ is fixed pointwise. This proves (1).

For explicit input one may enumerate base values in $K$, checking degrees, reduced fibres and the finite exclusions. A common multiple of the reduction group orders over residue extensions of degrees one to four at the two primes annihilates all possible bounded-degree torsion. Testing that multiple on the selected points and differences suffices. Existence proves termination given the finite algebraic data and old coordinates.

## 4. Varying the pencil through two fixed pairs

Let $U,V'$ be disjoint effective divisors of degree two with distinct elliptic sums $p,q$. For a varying point $m$ the two rows
$$
                    U+[m-p],\qquad V'+[m-q]
$$
are linearly equivalent and disjoint outside finitely many $m$. Hence they determine a base-point-free cubic pencil there. **Only finitely many** of these pencils have a triple fibre.

Indeed a triple fibre $3[z]$ requires $3z=m$. Translate by $-z$ and use a short Weierstrass plane cubic in $|3[0]|$. The two rows now come from the lines through the translated pairs, using the tangent for a double point. The triple fibre at $0$ comes from the line at infinity. Its presence in the pencil implies that the two lines are parallel, so their slopes as points of $\mathbb P^1$ agree.

For a pair $U=[a]+[b]$ its slope is a rational function of $z$, given in affine coordinates by the chord slope at $a-z,b-z$ or by the tangent slope at $a-z$ if $a=b$. Off the support of $U$ its value is infinite precisely when $2z=p$. Indeed a vertical chord joins two opposite points. A vertical tangent occurs at a nonzero point of order two. In the tangent case this also follows from $(3x^2+A)/(2y)$ on $y^2=x^3+Ax+B_0$, whose numerator is nonzero at a zero of $y$ by smoothness.

There are four solutions of $2z=p$. For a reduced pair none is in its support, and for a double pair just one is. At most two more lie in the support of $V'$. Choose a remaining solution. The slope for $U$ is infinite there and that for $V'$ is finite since $p\ne q$. The rational maps therefore differ, and can agree at only finitely many $z$. Adding back the finite supports and taking images under tripling proves the claim, including double pairs.

**Scope.** Section 4 permits finitely many such exclusions at once when choosing an auxiliary parameter. Section 1 applies to the resulting finite list when its sums are pairwise distinct. It does not assert independent prescriptions for repeated sums or pencils with triple fibres. The choices alone do not supply a marked lift or a simultaneous cancellation.
