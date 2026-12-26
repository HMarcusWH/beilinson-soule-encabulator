# A five-chain for the corrected elliptic cycle

26 December 2026 · Research proof for review · [Input](SUMS.md#5-from-the-certificate-to-the-full-cycle) · [Five-chain](evidence/pencil-solve/full/chain.json) · [Full solve](evidence/pencil-solve/full/solve.json)

**Result.** In the [rational cubical complex](TREES.md#1-the-chains-and-signs) of any elliptic curve over $\overline{\mathbb Q}$, send the integer labels to multiples of any nontorsion point. The corrected nine-sum cycle $z=c+h_0R(c)$ bounds in defect at most three. The chain $Y$ below has **557 listed terms** and $dY=z$ on all rows, including the 184 lower terms. This count gives an upper bound. The same method fills every defect-at-most-two input whose normal quadruple labels lie in a translate of $[-8,8]$ in such a subgroup, with all sums allowed.

The first assertion is an explicit chain identity. It needs no comparison with $K$-theory. The [cyclic argument](CYCLIC.md) and [variation argument](VARIATION.md) address larger families by different methods. General four-cycles can have higher defect.

## 1. Signed faces

Use [DEFECT (1)–(4)](DEFECT.md#1-defect-and-a-distinguished-orientation). Write $\partial$ for alternating deletion, $d$ for modification minus deletion with the same alternating signs, and $h_v$ for prepending $v$ with repetitions zero. All marks within a list are distinct. A lower-case integer in a point position denotes its multiple of the chosen point. Specify a degree-$i$ bundle by the group sum of a divisor of degree $i$. Use the following generators.

- **$F(t;S)$ and $T(a,b;S)$.** These have degrees one and two in the aligned presentation. The $F$ differential is $-\partial$. The $T$ differential is $-\partial$ plus the modifications $F(a+b-x;S\setminus x)$ at marks $x$ outside the two roots, with the deletion signs. Root modifications split. The root pair is unordered and can be double. See [DEFECT §2](DEFECT.md#2-defects-one-and-two).
- **$Q(t,p;t,U)$.** Use the degree-three extension evaluated at $t$, with quotient $P_p(t)$, where $P_p$ is the degree-two bundle of sum $p$. Take the section $(s_t,g)$ of $\mathcal O(t)\oplus P_p$, with $g(t)\ne0$. Such $g$ exists by Riemann–Roch. The quotient cannot split off by degrees. The line $P_p$ lifts, giving the asserted evaluation. Write $J(t,p;U)$ for the deletion at $t$.
- **$P(X,Y,w;S)$.** Take two disjoint triples of distinct points $X,Y$ with common sum $m$ and $w$ outside both. Their divisors give sections of the same degree-three bundle $A$. Their span is a pencil without base points. Use the nonsplit extension whose Serre-dual functional has exactly this kernel. Take two marks from each triple and one at $w$.
- **$R(X,Y,w;S)$.** Take the fibre divisor of this pencil at $w$ and remove one occurrence of $w$. Use its remaining unordered pair as the roots of $T$, with marks in $X\cup Y$. This label records even a ramified fibre without choosing or computing its roots. Their sum is $m-w$, and neither lies in the two given fibres. Here $R$ as a cube label is distinct from the lower differential $R(c)$.

Every listed five-cube is simple by [DEFECT §1](DEFECT.md#1-defect-and-a-distinguished-orientation). For the two degree-three types, five marks force defect exactly three. The following checks justify all row identifications used in the solve.

**Evaluation faces.** A modification of $Q$ at $t$ splits. At $x\in U$ it gives the pair $(t,p-x)$ by restriction of the functional. For a deletion at $x\in U$, put $V=U\setminus x$ and reorient along $P_p$. Reverse the three marks of $V$ and retain $t$. The new distinguished line is $P_p(-V)$ and its normalized quotient is $P_p^{-1}(t+V)$. The old line meets it at $t$ and lifts the quotient twisted down by $t$. Thus one root is $t$ and the other is $\sum V-p$. The three reversals negate this face, so both resulting $T$ terms enter with the **same** modification sign.

On $J$ the same operation reverses four marks. The normalized quotient now has degree three, and the old line lifts it twisted down by $t$. In particular
$$
 J(t,p;U)=J(t,\textstyle\sum U-p;U).
$$
If $\sum U=2p$ and a pair in $U$ sums to $p$, the two pairs in $U$ both sum to $p$. The extra equality $J(t,p;U)=J(p-t,p;U)$ is [DEFECT §5](DEFECT.md#5-fixed-sum-cycles-bound-in-defect-three), with the tautological case $2t=p$ allowed. All these reorientations preserve simplicity.

**Pencil modifications.** The functional restricts nontrivially to $H^0(A(-v))$ at every $v$, by absence of a base point. The restricted kernel gives exactly the fibre through $v$ with one occurrence removed. At a point of $X$ or $Y$ this leaves the two other members of that triple. At $w$ it gives $R$. Deletions other than at $w$ retain their original presentation.

**The $2+2$ deletion.** Write $U=X\setminus x$, $V=Y\setminus y$, $p=m-x$, $q=m-y$, $t=m-x-y$. Then $t\notin U\cup V$ since $t+y=p$ and $t+x=q$, and the triples are disjoint. The deletion of $w$ equals $J(t,p;U,V)$ with positive change-of-corner sign.

Indeed $\mathcal O(x)=A(-U)$ and $\mathcal O(y)=A(-V)$ lift since their sections are in the kernel. A nonsaturated lift would give a degree-two subline mapping to $A$ and hence force evaluation, impossible here. The two lifted lines meet the original distinguished line precisely on $U$ and $V$ respectively. Reverse the two marks in $V$ to orient along $\mathcal O(x)$. The new line is $\mathcal O(x-V)$ and $\mathcal O(y)$ survives. After normalization the determinant is $A(V-2x)$ of sum $p+t$. The surviving line has degree two and sum $y+q-x=p$. Its nonzero map into the quotient therefore lifts the quotient twisted down by $t$, which characterizes evaluation at $t$. This proves the claimed equality, also when the two pair sums are equal.

## 2. A column with no remaining defect-three faces

Use oriented lists, extended by multilinearity. For the deletion of $x$ from $X$ and $y$ from $Y$ let $\epsilon_{xy}$ be the product of the two alternating signs. Suppress the fixed pencil parameters. Form
$$
 N=P(w\wedge\partial X\wedge\partial Y)
 -\sum_{x,y}\epsilon_{xy} Q(t,p;t,U,V)
 +R(X\wedge\partial Y).
$$

- In the first term all deletions except that of $w$ cancel by $\partial^2=0$. Deleting $w$ gives the negative signed sum of the $J$ faces above. The $Q$ terms cancel this sum.
- Modifying at $w$ gives $R(\partial X\wedge\partial Y)$. It cancels the leading part of the last boundary. The lower $F$ faces of $R$ remain in the calculation.
- Thus $dN$ is a cycle of defect at most two. Apply [quadruple normalization](DEFECT.md#3-quadruple-normal-form) separately at each root pair to its $T$ part. For the first sorted root $a$, add the five-chain $h_a$ of that part to $N$. The new leading boundary is $1-\partial h_a=h_a\partial$ on each list. This leaves only quadruples $C$ and the $F$ correction. Denote the resulting five-chain by $L(X,Y,w)$.

This construction uses just the $2+2+1$ pencil shape and evaluations with the distinguished mark, from [the reduced family](CLOSURE.md#which-defect-three-columns-to-try). The $T,R,F$ terms do the lower-degree work. It does not require the classification of every possible identification between pencils. Equalities in these coordinates imply equality in the geometric complex even if the latter has further identifications.

## 3. Two exact solves and a lift

Use the [block totals](SUMS.md#1-the-remaining-linear-map). In the code each quadruple $C(a,b;x,y)$ contributes with its sign to the oriented triple of pairs
$$
 (a,s-a),\ (b,s-b),\ (x,y),\qquad s=x+y.
$$
Sort within pairs and then among pairs, using the sign at each step. This computes **four times** the sum of the three slots since each slot has four signed choices of roots. Keep every orbit, also outside the input.

Take the 38 unordered pairs of disjoint equal-sum triples in $[-4,4]$, and $w=5$. The [projected solve](evidence/pencil-solve/solve.json) on 128 rows for the totals of $z$ selects the following columns $dL$.

| $X$ | $Y$ | Coefficient |
|---|---|---:|
| $(-3,-2,2)$ | $(-4,0,1)$ | $-2$ |
| $(-3,-2,3)$ | $(-4,0,2)$ | $1$ |
| $(-3,-1,0)$ | $(-4,-2,2)$ | $-2$ |
| $(-3,-1,1)$ | $(-4,-2,3)$ | $1$ |
| $(-2,-1,3)$ | $(-3,1,2)$ | $-1$ |

Let $Y_0$ be this weighted sum of the five-chains. Every block of $z-dY_0$ now has slot vector $(u,v,r)$ with $u+v+r=0$. Use the two fixed-sum differences $(2,0,-2)$ and $(-2,2,0)$ with coefficients $-r/2$ and $v/2$. Add the corresponding five-chains from [DEFECT (8)](DEFECT.md#5-fixed-sum-cycles-bound-in-defect-three) to obtain $Y_1$. The last remainder $f=z-dY_1$ is an $F$ cycle. Set $Y=Y_1-h_0 f$ since $d=-\partial$ there.

The [archive](evidence/pencil-solve/full/chain.json) lists type, parameters, sorted marks and rational coefficient. The counts for $P,Q,R,T,F$ are respectively $45,115,15,162,220$. A second Encabulator solve uses these 557 individual generators as columns with free coefficients. It returns the same coefficients on the [unprojected matrix](evidence/pencil-solve/full/matrix.json). Its 3,751 nonzero entries arise by merging signed faces within columns and omitting nonsimple faces.

| Four-face type | Rows | Nonzero target rows |
|---|---:|---:|
| $P$ | 90 | 0 |
| $J$ | 80 | 0 |
| $R$ | 60 | 0 |
| $T$ | 804 | 140 |
| $F$ | 762 | 184 |
| Total | 1,796 | 324 |

Hence the [old gap one](evidence/odd-sums/gap.json) disappears on allowing these additional fillings. The archived gap for the original columns remains correct. The chain need not itself be odd. Its odd projection also fills $z$.

## 4. All sums on finite intervals

Let $W$ contain the exterior columns of [SUMS (1)](SUMS.md#1-the-remaining-linear-map) on all triples of orbits entirely in $[-n,n]$, allowing every sum. If a normal cycle has all its quadruple labels there, the reflection equations [DEFECT (6)](DEFECT.md#4-scalar-equations-and-a-family-of-odd-cycles) force the other members of its occupied orbits to be there too.

Use all disjoint equal-sum triple pairs in $[1-n,n-1]$ with $w=n$. Write $A$ for the matrix of totals from the resulting $dL$ and $A_{\rm out}$ for just the rows outside the block list of $W$. Every column maps to zero under the exterior map on the union of all labels. Thus the image of $A$ supported in the window lies in $\ker W$ and has dimension $\operatorname{rank} A-\operatorname{rank} A_{\rm out}$. Exact rational ranks give equality with $\dim\ker W$ in each row below.

| $n$ | Blocks | Rank $W$ | Pencils | Rank outside | Rank $A$ | Directions filled |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 50 | 47 | 38 | 21 | 24 | 3 |
| 6 | 120 | 104 | 190 | 89 | 105 | 16 |
| 7 | 245 | 195 | 630 | 259 | 309 | 50 |
| 8 | 448 | 328 | 1,643 | 605 | 725 | 120 |

Solve with the target extended by zeros and repeat §3. Every step terminates. Translation of the entire configuration on the elliptic curve carries the construction to translates of each interval. The table gives no assertion about the same radius rule beyond these cases.

## 5. Reproduction

The [builder](elliptic_fill.py) checks the two solves against the raw data. The [independent replay](replay_pencils.py) uses a Vandermonde factorization of the determinant, chooses the opposite pair when forming the $J$ labels, and recomputes all signed faces without importing the builder. [Tests](../tests/test_plan.py) include a sign change for each of the five types and an omitted face.

~~~sh
.venv/bin/python -B roadmap/elliptic_fill.py --windows
python3 -IB roadmap/replay_pencils.py
.venv/bin/python -B tests/test_plan.py
~~~

For fresh native solves with [Encabulator 2](../ENCABULATOR.md) installed alongside this repository, run in Bash

~~~sh
set -eu
dest="$(mktemp -d)/pencil-solve"
.venv/bin/python -B roadmap/elliptic_fill.py --generate "$dest"
diff -r roadmap/evidence/pencil-solve "$dest"
python3 -IB roadmap/replay_pencils.py "$dest/full"
for dir in "$dest" "$dest/full"; do
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dir"/{solve,matrix,target}.json
done
~~~
