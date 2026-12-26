# Three 22-term relations reduce a split cubic

[Quadratic step](SPLIT.md) · [Weight three](W3.md) · [Checker](w3_cubic.py)

**Theorem.** Let $k$ be a field. In the rational weight-three presentation of [KRS, Definition 7.20, (39)–(41)](https://arxiv.org/pdf/2606.23863#page=80), every split cubic $f\in k(t)$ reduces to constants and split symbols of degree at most two by at most three instances of (41) and even inversion. The [quadratic step](SPLIT.md) then reduces the result to degree at most one. Split means that all points over $0,\infty,1$ are rational. Count points with their multiplicities. The argument includes characteristics two and three.

This proves the split reduction in degree three for the unrestricted presentation. It does not cover nonsplit cubics or arbitrary degrees.

## 1. One move

Select a zero $z$, a pole $y$ and a one-point $u$ of $f$. Name the other two poles $p,q$. The three poles need not be distinct. Set $x$ equal to the Möbius coordinate taking $z,p,u$ to $0,\infty,1$, respectively. In this coordinate a linear form vanishing at infinity is represented by a nonzero constant. Put
$$
 U=1+(e-1)x,\qquad M=mx+n,
$$
where $U$ vanishes at $q$ and $M$ at $y$. This determines $U$ because $q\ne0$ and determines $M$ up to nonzero scale. Both forms are nonzero at $0,1$. In particular $e=U(1)\ne0$.

Write
$$
 f=\frac{exB}{UM},\qquad
 N=\frac{B-M}{x-1},\qquad C=(1-e)M+eN,\qquad H=N-M,\qquad L=M+exN.
$$
The numerator of $f$ in lowest terms has degree three as $p=\infty$ is a pole. Thus $B$ has degree two and is coprime to $UM$. Since $B(1)=M(1)$, $N$ is a polynomial of degree one. The linear forms $N,M$ are independent. If proportional, $M$ would be nonconstant and divide $B$. In particular $C,H$ are nonzero. We have
$$
 f-1=\frac{(x-1)L}{UM}.
$$
Hence $L$ has degree two and splits. Its roots are precisely the two one-points left after removing the chosen occurrence of $u$.

Use $R_3(x,N/M,e)$. Its three auxiliary expressions are $U,B/M,C/M$, so the relation is admissible. Define
$$
 g=\frac{BM}{CxN},\qquad 1-g=\frac{HL}{CxN}.
$$
The two distinguished signed terms of the relation are $-[1/f]$ and $-[g]$. Let $Q$ denote the signed sum of all the other terms, including the final constant correction. By even inversion,
$$
 [f]+[g]=Q. \tag{1}
$$

**All the other terms split and have degree at most two.** Here is the full substitution. Each entry $(A,D,E)$ denotes the argument $A/D$ and records $E=D-A$, so zeros, poles and one-points can all be checked. The three columns are the three cyclic blocks. The signs multiply the symbols.

| Sign | First | Second | Third |
|---|---|---|---|
| $+$ | $(U,1,(1-e)x)$ | $(B,M,(1-x)N)$ | $(C,M,-eH)$ |
| $+$ | $(U,ex,x-1)$ | $(B,xN,H)$ | $(C,eN,(e-1)M)$ |
| $+$ | $(C,UN,(e-1)B)$ | $(UM,eB,(x-1)C)$ | $(B,Cx,HU)$ |
| $-$ | $(U,e,(1-e)(x-1))$ | $(B,Mx,(1-x)H)$ | $(C,N,(1-e)H)$ |
| $+$ | $(-Cx,MU,L)$ | $(-UN,B,L)$ | $(-Be,C,L)$ |
| $-$ | $(C,UNe,(e-1)L)$ | **$(UM,Bex,(x-1)L)$** | **$(BM,CxN,HL)$** |
| $+$ | $(x,1,1-x)$ | $(N,M,-H)$ | $(e,1,1-e)$ |

Append the argument $(-xNe,M,L)$ with sign $+$, and $-3[1]$. Outside the two bold entries all numerator and denominator degrees are at most two. Every nonzero factor displayed splits over $k$. Cancelling common factors cannot introduce new roots, and the point at infinity is rational. When $D-A=0$ the argument is $1$, which is retained.

**Repeated zero.** If the chosen zero is repeated, $B(0)=0$ and the factor $x$ cancels in $g$. Equation (1) now reduces $[f]$ in one step. The same applies to a repeated pole by inversion. Below we only need the zeros to be simple.

## 2. The geometry of the move

Let $z,a,b$ be the distinct zeros. In the chosen coordinate we also write $a,b$ for their values. The four points $z,a,b,y$ are distinct. There is a Möbius involution $I_z$ exchanging $z$ with $y$ and $a$ with $b$. In the chosen coordinate it is
$$
 I_z(x)=\frac{ab(mx+n)}{(m(a+b)+n)x-mab}.
$$
The determinant is $-abM(a)M(b)\ne0$. Direct substitution gives the two exchanges, including $m=0$. These exchanges determine the transformation uniquely.

Write $B=\lambda(x-a)(x-b)$, where $\lambda=(m+n)/((1-a)(1-b))$. Then
$$
 (x-1)H=B-xM,\qquad H=(\lambda-m)x-\lambda ab.
$$
The projective root of $H$ is $I_z(1)$, also when $\lambda=m$, in which case both are infinity.

Consequently $g$ in (1), denoted by $g_z$, has the following data.

- Its zeros are $a,b,y$.
- Its one-points are the two residual one-points of $f$, together with $I_z(u)$.
- It has a pole at $z$.

Indeed, homogenize the numerator $BM$, the denominator $CxN$ and the difference $HL$ to degree three. The roots of $BM$ are $a,b,y$. No root of $L$ belongs to the four-point set, and neither does $I_z(u)$, since $I_z$ permutes it. Thus the numerator and difference have no common root, proving that there is no cancellation and the degree is three. The one-points may coincide with each other. The poles split because $CxN$ is a product of linear forms. This proof includes a repeated pole of $f$ at infinity, a pole of $g_z$ at infinity, and all repeated one-points. It uses no division by a field characteristic.

These data specify a unique map. Indeed, writing $g_z=A/D$ in homogeneous degree three, the roots of $A$ and $D-A$ specify those two forms up to scale. The condition $D(z)=0$ fixes the relative scale, since neither form vanishes at $z$.

## 3. A triangle of moves

Use (1) first with $z$, then independently with $a$, keeping $y$ and the chosen occurrence of $u$ fixed. We obtain $g_z,g_a$ and sums $Q_z,Q_a$. Apply the move to $g_z$, choosing the zero $a$, the pole $z$, and the one-point $I_z(u)$. Its other zeros are $b,y$. This third move replaces $a$ by $z$ in the zero fibre and introduces the pole $a$. It replaces $I_z(u)$ by $J I_z(u)$, where $J$ exchanges $a,z$ and $b,y$.

On the set $\{z,a,b,y\}$ the composition $JI_z$ exchanges $a,y$ and $z,b$. Hence $JI_z=I_a$ as Möbius transformations, since they agree at three distinct points. This is the Klein four group of double transpositions. The third output has exactly the defining data of $g_a$, so it equals $g_a$ by uniqueness. Calling the third sum $Q_{za}$ gives
$$
 [f]+[g_z]=Q_z,\qquad [f]+[g_a]=Q_a,\qquad [g_z]+[g_a]=Q_{za}.
$$
Therefore
$$
 \boxed{[f]=\tfrac12(Q_z+Q_a-Q_{za}).}
$$
The division by two is on rational coefficients, even in characteristic two. The proof works with arbitrary choices of the two remaining pole occurrences at every move. It also works when the last distinguished one-point occurs several times.

For a finite split input this reduces one cubic at a time. Use [the quadratic formula](SPLIT.md) on the resulting split quadratics. If the original input has $J=0$ in the notation of [Campaign 22](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test), the reduced input does too. The degree-one lemma there finishes the reduction modulo constants.

## 4. Replay

From the repository root run

~~~sh
.venv/bin/python -B roadmap/w3_cubic.py
~~~

The checker verifies the table against the general Campaign 22 encoder, checks the factorizations, and tests the cubic construction on split maps in small characteristics. It enumerates normalized maps with the two extra poles ordered, keeping all multiplicities. For fields of orders $2,3,5,7,8,9$ the counts are $0,1,16,119,252,478$. Over $\mathbb F_2$ only $x^3$ could have the prescribed zero and pole fibres, and its one-fibre does not split. Over $\mathbb F_8$ and $\mathbb F_9$ the checker verifies the triangle of moves in 87 and 204 cases respectively. Add `--full` for orders $11,13$, with counts $1357,3116$. The proof for all fields is the argument above.

## 5. Compositions in higher degrees

**Corollary.** Suppose a split map factors over $k$ as $f=F\circ h$ with $\deg F=2$ and $h$ nonconstant. One application of the quadratic identity reduces $[f]$ to constants and split symbols of degree $\deg h$. Consequently the reduction to degree one applies to any split composition of quadratic outer maps with an innermost map of degree at most three.

Indeed, write $T=F^{-1}(\{0,1,\infty\})$ as a set of geometric points. The map $h$ is surjective over an algebraic closure, and $h^{-1}(T)$ consists of rational points by hypothesis. Thus every point of $T$ is rational. The [quadratic identity](SPLIT.md) has the following extra property. For every nonconstant argument $r$ on its right side,
$$
 r^{-1}(\{0,1,\infty\})\subseteq T.
$$
To check it, use the table in §1 with $M=1$, $N=d$ constant, and $e$ constant, in the normalized quadratic coordinate $x$. The nonconstant factors of numerators, denominators and differences are among $x,x-1,U,B,L$, where $F=exB/U$ and $F-1=(x-1)L/U$. The point at infinity is also a pole of $F$. This proves the inclusion, including repeated fibres and constant factors.

Substituting $h$ in the identity preserves nonvanishing because $h$ is nonconstant. Each $r\circ h$ therefore splits and has degree $\deg h$ since $r$ is Möbius. If $h$ itself has a quadratic outer factor $G$, the new outer factor is $r\circ G$, still quadratic. Iteration terminates, and the last step uses §3 or the quadratic formula. This includes inseparable maps. No decomposition is asserted for an arbitrary split quartic.

## 6. A quartic relation and its remaining terms

**Partial result.** A split quartic has a move with two other arguments of degree at most four. All the remaining arguments have degree at most three. A single quadratic polynomial contains every possible new nonsplit factor in the three fibres of every argument. This is not yet a degree descent.

Take one point in each fibre to $0,\infty,1$ in the coordinate $x$ and write $f=xP/Q$ in lowest terms. Then $\deg P=3$, $\deg Q\le3$, $Q(0)\ne0$ and $P(1)=Q(1)\ne0$. Factor
$$
 P=KB,\qquad Q=MA
$$
with $K$ linear, $B$ quadratic, $\deg M\le1$ and $\deg A\le2$. This is possible by splitting the three residual poles into one and two occurrences, using a constant for a factor at infinity. Rescale $K,B$ reciprocally to have $K(1)=A(1)$ and hence $B(1)=M(1)$. Put
$$
 N=\frac{B-M}{x-1},\quad S=\frac{xK-A}{x-1},\quad
 C=MS+KN-KM,\quad L=MS+xKN.
$$
Then $N$ has degree one. The polynomial $S$ has degree at most one and $S(0)=A(0)\ne0$. In particular it may be constant but cannot vanish identically. Direct expansion gives
$$
 (x-1)C=P-Q,\qquad (x-1)L=xP-Q.
$$
The second equality makes $L$ split of degree three. If $C=0$ then $P=Q$, contradicting the degree of $f$. Thus $C$ is nonzero of degree at most two, possibly constant. In particular $C$ is independent of the chosen factorizations of $P,Q$. Its finite roots record residual intersections with the map $x$.

Now use $R_3(x,N/M,K/S)$, whose auxiliary expressions are $A/S,B/M,C/(MS)$. All six required quantities are nonzero. Put $H=N-M$ and $I=K-S$. With the convention $(\text{numerator},\text{denominator},\text{difference})$ of §1 the substitution is

| Sign | First | Second | Third |
|---|---|---|---|
| $+$ | $(A,S,-xI)$ | $(B,M,(1-x)N)$ | $(C,MS,-KH)$ |
| $+$ | $(A,Kx,(x-1)S)$ | $(B,xN,H)$ | $(C,NK,MI)$ |
| $+$ | $(C,AN,IB)$ | $(AM,BK,(x-1)C)$ | $(BS,Cx,HA)$ |
| $-$ | $(A,K,(1-x)I)$ | $(B,Mx,(1-x)H)$ | $(C,NS,-IH)$ |
| $+$ | $(-Cx,MA,L)$ | $(-AN,SB,L)$ | $(-BK,C,L)$ |
| $-$ | **$(CS,ANK,IL)$** | **$(AM,BKx,(x-1)L)$** | **$(BMS,CxN,HL)$** |
| $+$ | $(x,1,1-x)$ | $(N,M,-H)$ | $(K,S,-I)$ |

Append $(-xNK,MS,L)$ with sign $+$, and $-3[1]$. Thus modulo even inversion and (41),
$$
 [f]+\left[\frac{BMS}{CxN}\right]+\left[\frac{ANK}{CS}\right]
 =\text{signed sum of all nonbold terms, including the final terms}.
$$
The degree bounds follow before cancelling any factors and therefore include all special cases. In particular a bold argument can have lower degree. Outside $C$, every nonzero factor displayed splits. Even if $C$ splits, one still needs to eliminate the two additional possible quartics. If $C$ is irreducible, one also has to handle the terms containing it before using the split cubic theorem. The triangle of §3 does not by itself give those cancellations.

Check all entries, including signs, differences and degree bounds with [.venv/bin/python -B roadmap/w3_quartic.py](w3_quartic.py). See also the [extension to some nonsplit fibres](MIXED.md).
