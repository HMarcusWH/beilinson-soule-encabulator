# Cubic moves with quadratic fibres

[Split cubic calculation](CUBIC.md) · [Local closure](LOCAL.md)

Use the unrestricted formal weight-three relations over $k$ with rational coefficients. Write $[f]\equiv[g]$ for equality modulo these relations and symbols of degree at most two. A quadratic factor below means a degree-two polynomial or homogeneous binary form. Splitting is over $k$ unless specified otherwise.

## 1. Split zero and pole fibres suffice

**Proposition.** Suppose $f$ has degree three, all its zeros and poles are rational, and it has a rational one-point. Then $[f]\equiv0$. The only possible nonsplit factor in any degree-two output is the residual pair of one-points of $f$. This includes repeated points and inseparable factors.

**Proof.** In [the cubic move](CUBIC.md#1-one-move), choose a rational one-point $u$. In the coordinate taking a zero, a pole and $u$ to $0,\infty,1$ the remaining one-points are the roots of $L$. Do not assume $L$ splits. The displayed table there has all numerator and denominator degrees at most two outside the two distinguished terms, and every possible nonsplit factor in any of their three fibres is $L$. The same holds for the second distinguished argument $g$ if its degree drops. A repeated zero gives exactly this drop.

Otherwise the zeros are distinct. The [involution](CUBIC.md#2-the-geometry-of-the-move) exchanges two pairs of rational points and replaces $u$ by another rational one-point. Its construction and the no-cancellation argument use only that neither root of $L$ lies in the four-point set. The new zeros and poles split. In the [triangle of moves](CUBIC.md#3-a-triangle-of-moves), choose the newly introduced one-point in the third move. The two remaining one-points are again the original residual pair. All three sums have the asserted support after returning to the original variable. The same triangle identity divides their signed sum by two and gives $[f]\equiv0$. ∎

**Consequence.** In a finite closed combination supported on degree at most two and these cubics, the cubic step produces a degree-at-most-two closed remainder. Here closed means $J=0$ in [W3](W3.md). One may now apply the degree-two results under their stated hypotheses. The proposition concerns the orientation with both zero and pole fibres split. Permuting a zero with a one-point does not preserve that hypothesis.

## 2. A move across a conjugate zero pair

Suppose the poles are rational, and the zeros and ones each contain a rational point $z,u$. Write $A$ for the residual zero pair, $L$ for the residual one pair. This time $A$ need not split. Assume neither $z$ nor a chosen pole $y$ is in $A$, which is automatic if $A$ is irreducible.

The same move gives $[f]+[g]\equiv0$. The zeros of $g$ are $A$ and $y$, and its poles split and include $z$. Its one-points are $L$ and the rational point $I_z(u)$ from the cubic move. To see the rationality, write $A$ as the roots $a,b$ over an algebraic closure, allowing multiplicity. The formula for $I_z$ only uses $ab$ and $a+b$ in the chosen coordinate. Its determinant $-abM(a)M(b)$ is still nonzero. The argument proving the three fibres of $g$ is unchanged. The only possible nonsplit factors below degree three are $A,L$. Exchanging $z$ with $a$ to complete the triangle would require $a\in k$, so this step alone gives no such reduction when $A$ is irreducible.

## 3. Remove three nonsplit fibres from a closed combination

**Proposition.** Suppose a finite $J$-closed combination has degree at most three and all prime factors in the three fibres have degree at most two. It reduces, using the unrestricted relations, to a closed combination of degree at most two and cubic arguments with at most two irreducible pairs. No new irreducible quadratic is needed. This is a statement about *closed combinations*. It does not assert degree descent for an individual cubic with three nonsplit fibres.

Write $\simeq$ for equality modulo relations, degree at most two, and cubic arguments with a split fibre and with a rational point in each remaining fibre. Every cubic in the hypothesis has a rational point in each fibre, counting infinity. We work first with a cubic $f$ for which each fibre consists of a rational point and an irreducible pair.

### 3.1 Move the rational one-point arbitrarily

Take the distinguished zero, pole and one-point to $0,\infty,1$ in a coordinate $x$. Then
$$
 f=\frac{xB}{A},\qquad A(1)=B(1)=1,\qquad
 L=\frac{xB-A}{x-1},\qquad T=L-B=\frac{B-A}{x-1}.
$$
Here $A,B,L$ are distinct irreducible quadratics and $T$ is a nonzero polynomial of degree at most one.

Choose **any** linear form $M$ with $M(1)=1$. Its projective root can be any rational point different from $1$. For infinity take $M=1$. Put
$$
 N=\frac{B-M}{x-1},\qquad S=\frac{xM-A}{x-1}.
$$
The polynomial $N$ has degree one, while $S$ has degree at most one with $S(0)=A(0)\ne0$. Then $B=M+(x-1)N$, $A=S+x(M-S)$, $T=N+S-M$ and $L=S+xN$.

Use the [quartic table](CUBIC.md#6-a-quartic-relation-and-its-remaining-terms) with $K=M$. The algebra of that table only uses the two expressions for $A,B$ just given. Its $C$ and $L$ become $MT$ and $ML$ in the present notation. Thus the auxiliary expressions for $R_3(x,N/M,M/S)$ are $A/S,B/M,T/S$, and all six required quantities are nonzero.

The possible terms of degree three are as follows, using even inversion on some arguments.

| Sign | Argument | Denominator minus numerator |
|---|---|---|
| $-$ | $f=xB/A$ | $-(x-1)L$ |
| $+$ | $d=-BS/(AN)$ | $ML$ |
| $+$ | $a=MT/(AN)$ | $(M-S)B$ |
| $+$ | $b'=BS/(MTx)$ | $(N-M)A$ |
| $-$ | $g=BS/(TxN)$ | $(N-M)L$ |
| $-$ | $h=AN/(TS)$ | $(S-M)L$ |

All other terms have degree at most two after cancelling common factors in the quartic table. Every nonzero factor displayed or used in the other terms splits except for $A,B,L$. Each of the last four rows has a split numerator or denominator. Their other fibres have only the displayed factors, including possible rational points at infinity. **The second row has positive sign**, since it is the inversion of the fifth-row middle argument $-AN/(SB)$ in that table. Consequently
$$
 [f]\simeq[d].
$$
The new cubic $d$ has the same three residual pairs with the same roles. Its distinguished one-point is the root of $M$. Indeed $AN$ and $BS$ cannot share a factor since $A,B$ are distinct irreducible quadratics and the linear forms $N,S$ cannot share a root by $L=S+xN$. Its denominator has degree three, so the argument is a genuine cubic.

### 3.2 Uniqueness for a fixed triple

Fix homogeneous representatives $F_1,F_2,F_3$ of the three irreducible quadratic divisors in the original coordinate. Consider the vector space of triples of binary linear forms satisfying
$$
 U_1F_1+U_2F_2+U_3F_3=0.
$$
Projection to any one $U_i$ is an isomorphism onto the space of binary linear forms. Indeed the other two spaces of linear multiples of $F_j,F_k$ have dimension two each and meet only in zero by coprimality. Together they are the full four-dimensional space of binary cubics.

The three $F_i$ are linearly independent. Otherwise multiplying a nonzero scalar dependence by all binary linear forms would fill this two-dimensional solution space. Every solution would then have a common linear factor. But the signed numerator, negative denominator and difference for the given cubic supply a solution without one.

For a fixed orientation, the rational one-point determines the cubic up to inversion. It specifies the linear factor of the one-fibre up to scale, so the isomorphism determines all three signed forms up to common scale. Hence §3.1 identifies all symbols with a given one-fibre pair, regardless of the distinguished one-point. Choose any one genuine cubic on the triple as reference. The three symbols obtained by using its three orientations represent the three classes and sum to zero modulo constants by the three-term relation.

### 3.3 Use closedness

Let $v_i$ denote the divisor basis vector for $F_i$. Project $J$ onto the three coordinates
$$
 T_i=v_j\wedge v_k\otimes v_i,\qquad (i,j,k)\text{ cyclic}.
$$
Only symbols involving all three distinct quadratic primes can contribute. A symbol of degree at most two could do so only if those three quadratic forms were linearly dependent, which §3.2 excludes. A cubic must use all three as its residual pairs. Rational labels make no contribution to these coordinates.

With the one-fibre indexed by $i$, take zeros at $j$ and poles at $k$. The projected tensor is the all-distinct part of
$$
 (v_j-v_k)\wedge(v_i-v_k)\otimes(v_j-v_k),
$$
namely $T_k-T_j$. Thus the three orientation columns have just one dependence, their sum. Closedness forces the summed coefficients of the three orientations on this triple to be equal. Replace each symbol by the appropriate reference orientation using §3.1. The reference terms now disappear by the three-term relation modulo constants.

Perform this for the finitely many triples present. None of the auxiliary symbols introduces another triple. Retain all smaller terms of the relations, so the result remains closed. This proves the proposition. ∎

**Scope.** The positive sign on $[d]$ gives equality of the orientation classes when changing parameters. A sequence of these changes does not change sign. Continue with [two nonsplit pairs](TWO-PAIRS.md) and the [one-pair problem](ONE-PAIR.md).

## 4. Replay

Use the following commands at the repository root.

    .venv/bin/python -B roadmap/w3_cubic.py --full
    .venv/bin/python -B roadmap/w3_quartic.py

The [cubic checker](w3_cubic.py) includes the case of split zeros and poles with a nonsplit one-pair. It evaluates the three moves in the quadratic extension and checks rationality of the new distinguished labels. The [symbolic checker](w3_quartic.py) checks the general table, its specialization in §3 and the signs against the Campaign 22 encoder.
