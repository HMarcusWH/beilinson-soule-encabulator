# Simultaneous integral grades for residual pairs

26 December 2026 · Research proof for review · [Distinct simple pencils](SPLIT-GRADES.md) · [Integral grades](BALANCED.md#1-integral-grades)

Let $E/\overline{\mathbb Q}$ have origin $0$, put $V=E(\overline{\mathbb Q})\otimes_{\mathbb Z}\mathbb Q$, and write $P(t)$ for the fibre of a base-point-free cubic pencil containing a given point $t$. Call a pencil cyclic if its degree-three map to $\mathbb P^1$ is geometrically Galois. A triple fibre is a divisor $3[x]$.

## 1. Statement

Take finitely many **noncyclic** cubic pencils $P_i$ with ordinary sums $m_i$. Allow triple fibres, repeated pencils and repeated sums. Let $g:W\to\mathbb Q^d$ be a grading on a finite-dimensional rational subspace of $V$ containing the images of the $m_i$, with $g(m_i)$ integral. Fix $T\in\mathbb Z^d$.

One can choose a common fresh point $t$ outside any finite set, with all fibres
$$
                  P_i(t)=[t]+[y_i]+[z_i]
$$
reduced, and extend the given grading with $g(t)=T$ and **integral** grades for both entries of every residual pair. Put $S_i=g(m_i)-T$. Coordinatewise one can ensure
$$
     \left|g(y_i)-S_i/2\right|,\quad
     \left|g(z_i)-S_i/2\right|\ \le\ 3/2 .                         \tag{1}
$$
In particular the bound nine suffices. For each pencil whose residual quadratic character occurs only once, one can instead prescribe the two grades arbitrarily subject to their sum being $S_i$. Distinct images of the $m_i$ in $V$ suffice for these arbitrary prescriptions.

The image of $t$ is independent of $W$. If $E$ has an origin-preserving automorphism $\zeta$ of order three, we may simultaneously require $t,\zeta t$ independent modulo $W$ and freely prescribe the grade of $\zeta t$. Section 5 gives the corresponding rule for cyclic pencils. As in [SPLIT-GRADES §1](SPLIT-GRADES.md#1-simultaneous-prescription), these statements are about extending grades on finite data.

## 2. Equal characters force equal sums modulo torsion

Fix a pencil $f:E\to\mathbb P^1$ and put $L=f^*\mathcal O(1)$, written additively. Let $R$ be its ramification divisor and $F$ the sum of the $r$ points in triple fibres, counted once each. We have $R\sim 2L$ by $df$. There are $6-2r$ simple ramification points, with distinct branch values forming a reduced divisor $D$. Let $A$ be the reduced divisor of the single points in these fibres. Thus
$$
                       f^*D=2R-4F+A .
$$

Over the generic point of $E$, ordering the two other points of its fibre defines the residual quadratic character. It is the restriction of the sign character of the three sheets, because one sheet has been distinguished. The sign branches exactly at $D$, since a three-cycle at a triple fibre is even. If $D$ were empty, the sign would be trivial by the square-class calculation on $\mathbb P^1$ in [SPLIT-GRADES §2](SPLIT-GRADES.md#2-distinguishing-the-quadratic-covers). The transitive monodromy would then be cyclic of order three. Hence $r\le2$ here, and the geometric monodromy is $S_3$.

Choose $u$ outside the branch values and $d_0$ with divisor $D-(6-2r)[u]$ on $\mathbb P^1$. As in that same calculation the residual cover adjoins a square root of $d_0\circ f$. Its divisor is
$$
 \operatorname{div}(d_0\circ f)=A-2C,\qquad
 C=(3-r)f^*[u]-R+2F\sim(1-r)L+2F .
$$
In particular the character is nontrivial. The odd valuations recover $A$, hence $r$. The square class then recovers the divisor class of $C$, since changing a representative by a square changes $C$ by a principal divisor. For elliptic sum $s$ we get
$$
              \deg C=3-r,\qquad 3s(C)=(3-r)m ,
$$
using $3x=m$ at each triple fibre. Thus two equal characters have $(3-r)(m_i-m_j)=0$. Their required sums $S_i,S_j$ coincide.

## 3. Integral choices for a repeated character

Group the pencils by equality of their geometric residual characters. For one group use a single smooth projective double cover $H\to E$ with map denoted by $t$ and involution $\iota$. Choose identifications over $E$ of all the residual covers in the group with this one. This orders the residual points as morphisms $y_i,z_i:H\to E$ exchanged by $\iota$. The three maps $t,y_i,z_i$ each have degree two. Indeed the cover parametrizes a complete ordering of a generic cubic fibre and the $S_3$ action permutes the three projections. By the branch divisor $A$ and Riemann–Hurwitz, $H$ has genus $4-r$.

Take maps $H\to E$ modulo constants, with pointwise group law, and rationalize. The degree function, zero on constants, is quadratic there with polarization
$$
             B(a,b)=\deg(a+b)-\deg a-\deg b .
$$
For clarity, embed in $\mathbb C$ and take a nonzero invariant holomorphic differential on $E$. Pullback is additive on maps and its kernel consists of constants. The squared norm of the pullback, using the integral of $i\omega\wedge\bar\omega$ normalized by that on $E$, is the degree by change of variables. This proves positivity and bilinearity. The pairing $B$ is integral on actual maps.

Write $v_i=(y_i-z_i)/2=y_i+t/2$ modulo constants, using $t+y_i+z_i=m_i$. Since $\deg(t+y_i)=2$, we have $B(t,y_i)=-2$, and $B(t,t)=B(y_i,y_i)=4$. Consequently
$$
              B(v_i,v_j)=B(y_i,y_j)-1,\qquad B(v_i,v_i)=3.           \tag{2}
$$
The generated group $\Lambda=\sum_i\mathbb Z v_i$ thus has integral pairing. Its rank is at most six. Indeed the anti-invariant differentials on $H$ have complex dimension $g(H)-1\le3$, since invariant forms descend to $E$ (at a branch point use the local parameter map $z\mapsto z^2$). All the $v_i$ are anti-invariant. The Gram matrix has the same rank over the rationals and reals by integrality, and its rational kernel gives precisely the rational relations by positivity.

**Parity.** There is $w\in\Lambda$ with all $B(w,v_i)$ odd. For the Gram matrix $G$ of the displayed generators, solve $Gc=\operatorname{diag}(G)$ over $\mathbb F_2$. Indeed for $x$ in its kernel,
$$
            x^\mathsf{T}\operatorname{diag}(G)=x^\mathsf{T}Gx=0 .
$$
By symmetry the right-hand side of the system therefore belongs to its image. One could take a sum of at most six generators by choosing independent columns, giving $|B(w,v_i)|\le18$ by Cauchy–Schwarz. For the sharper bound, take $w$ minimizing $B(w,w)$ in this solution's coset modulo $2\Lambda$. A minimum exists by nonnegative integrality. Comparing with $w\pm2v_i$ gives
$$
                          |B(w,v_i)|\le3 .                         \tag{3}
$$

In each coordinate the required sum is common to the group by §2. Assign to $y_i-z_i$ the value zero for an even sum and $B(w,v_i)$ for an odd sum. This respects every rational relation of the difference maps modulo constants, by bilinearity. A linear combination of these anti-invariant maps that is constant is torsion after clearing denominators, since applying $\iota$ negates it. Hence all such relations hold after specialization in $V$. For a singleton group the difference map is nonconstant by (2), so any desired difference can be used. To justify the assignments on points we must still rule out new rational relations.

## 4. One specialization for all pencils

Take a number field $K$ defining the data, the chosen identifications, points spanning $W$, and $\zeta$ if present. Let $\pi:E\to\mathbb P^1$ be the quotient by negation. Use the same three kinds of covers of $\mathbb P^1$ as in [SPLIT-GRADES §3](SPLIT-GRADES.md#3-specializing-the-covers), taking **one** $H$ per distinct character. They are $E$, the individual $H$, and the normalizations of pairwise fibre products of different $H$ over $E$, all mapped via $\pi$. They have degrees $2,4,8$ and geometrically irreducible sources, since two distinct nontrivial quadratic characters give a biquadratic compositum. Restrict to a common open with finite étale maps and reduced cubic fibres, avoiding the prescribed finite exclusions.

By [Serre, *Topics in Galois Theory*, Proposition 3.3.5](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf#page=39) and [Theorem 3.4.1](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf#page=40), infinitely many rational base values over $K$ have irreducible fibres on this entire finite list. As in the cited specialization argument, use primitive elements over the base and remove a finite union of thin sets. These values have unbounded height by Northcott's theorem.

**Within a character.** On each $H$ choose a rational basis from the difference maps $f_i=y_i-z_i$ modulo constants. For points $P$ of $H$ over the chosen base values, let $h_H(P)$ be a height for a divisor of degree one, for example the height on $\mathbb P^1$ pulled back and divided by four. Use the canonical height on $E$ for the symmetric divisor $[0]$. For every basis map $f$ and every pairwise sum of basis maps,
$$
            \frac{\widehat h_E(f(P))}{h_H(P)}
                    \longrightarrow \deg f
              \quad\text{as } h_H(P)\to\infty .                   \tag{4}
$$
This is the constant-family case of [Silverman, *Canonical Heights on Abelian Varieties*, Theorem 9.3, p. 59](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=59). The generic height here is the degree of $f^*[0]$, since multiplication by $n$ on the constant elliptic curve multiplies that degree by $n^2$. Equivalently, the point height differs by a bounded amount from a height for $f^*[0]$, and heights on a curve divided by a degree-one height tend to the respective degrees.

Polarize (4) using the same convention as in §3. The normalized specialized Gram matrix converges to the positive definite basis matrix for $B$. Thus for all sufficiently large base heights the specialized basis points are rationally independent in $V$. This holds simultaneously on all covers and either sheet. Together with the constant-map observation in §3, the specialized differences have precisely the rational relations of the difference maps modulo constants.

**Between characters.** Choose either $t$ over the base value. It has degree two over $K$ with conjugate $-t$. Over $K(t)$ the specialized characters are nontrivial and pairwise distinct by the irreducible degree-four and degree-eight fibres in the tower. Their finite compositum has Galois group acting on each group of specialized differences by the corresponding sign. It fixes $W,t$ and $\zeta t$ when present. Averaging a proposed relation with each sign isolates just the part in that character, so the spans for different groups are independent modulo these fixed vectors.

Finally take the height large enough that $t$ is nontorsion, which follows from the unbounded quotient height and bounded degree. Conjugation over $K$ negates $t$ and $\zeta t$ and fixes $W$. Every nonzero integral combination of $1,\zeta$ is a nonzero endomorphism with finite kernel, since $\zeta$ has minimal polynomial $X^2+X+1$. Thus $t,\zeta t$ are independent modulo $W$. Without $\zeta$ the same conclusion for $t$ alone is immediate.

We can now prescribe $g(t)$, the optional $g(\zeta t)$ and the difference grades from §3 together. Recover both entries by half the sum plus or minus half the difference. Their grades are integral by parity, and (3) proves (1).

## 5. Cyclic pencils

For a cyclic pencil a generator of the deck group has a fixed point by ramification. After translating that point to the origin the generator is an automorphism of order three. Fix one such origin-preserving $\zeta$ and choose the generator with that linear part, replacing it by its inverse if necessary. Indeed over $\mathbb C$ the two possibilities act on the universal covering line by the two primitive cube roots. The other points in the fibre have the form
$$
          y_i=\zeta t+\alpha_i,\qquad z_i=\zeta^2t+\beta_i,
          \qquad \alpha_i+\beta_i=m_i .
$$
Here the constants come from the generator and its square. Enlarge the finite old span to contain these constants and extend its grading rationally before the choice in §4. Avoid the finitely many ramification points.

For **one** cyclic pencil one can prescribe arbitrary integral entry grades adding to $g(m_i)-T$, simultaneously with §1, if the grade of $\zeta t$ is still free. Set it to the desired first grade minus $g(\alpha_i)$. This auxiliary grade need not be integral. For several cyclic pencils and fixed constant grades the exact compatibility condition on desired first grades $Y_i$ is that $Y_i-g(\alpha_i)$ be a single common vector, equal to the grade of $\zeta t$ if that was prescribed. The second grades are then forced by the sums since $\zeta^2=-1-\zeta$. No uniform independent prescription for several cyclic pencils is asserted.
