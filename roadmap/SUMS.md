# Eight sums suffice and nine expose a new relation

26 December 2026 · Research proof for review · [Cubical model](TREES.md) · [Defect calculation](DEFECT.md) · [Exact check](elliptic_sums.py)

Use the [normal form and signs](DEFECT.md#3-quadruple-normal-form) on an elliptic curve over $\overline{\mathbb Q}$. The restriction to defect at most two is on the **input**. The output may have defect three.

**Theorem.** A rational four-cycle of defect at most two bounds if the sums $s=x+y$ occurring in its quadruple normal form $C(a,b;x,y)$ take at most eight values with pairwise nontorsion differences. The proof gives a terminating construction. In a cyclic subgroup of infinite order the first relation missed by these fixed-sum fillings has nine sums, and it can be chosen odd for elliptic inversion. This is a limitation of the specified fillings. The [pencil construction](PENCILS.md) now fills this relation explicitly.

## 1. The remaining linear map

Write $V=\mathbb Q[E(k)]$ for the free vector space on the points, and
$$
 U_s=\operatorname{span}\{[a]-[s-a]:a\in E(k)\}.
$$
After quotienting $H_4(\mathcal C^{\le2})$ by the families explicitly filled in [DEFECT §5](DEFECT.md#5-fixed-sum-cycles-bound-in-defect-three), the result is naturally
$$
 \ker\left(\bigoplus_s\bigwedge^3 U_s
       \xrightarrow{\ \sum\ }\bigwedge^3 V\right). \tag{1}
$$

Indeed equation (6) there resolves each first pair into orbit differences for $j_s:a\mapsto s-a$. Its second pair is already a difference by the sign convention. All three orbits must be distinct and of size two. For each unordered triple of such orbits there are three coordinates in cyclic order. Each sends its coefficient to the **same** exterior product of the three differences. This follows by expanding the three terms of (7) on ordered triples of points. At each $s$ the wedge products for distinct triples form a basis, since the nonzero orbit differences with one chosen orientation are independent. The kernel within that $s$ is precisely the sum of the zero-sum planes, each filled by (8) and its rotations. Every element of (1) lifts by putting each wedge coefficient in any one of its three slots. Its total boundary in (7) is zero, and the defect-one correction is given in [DEFECT §3](DEFECT.md#3-quadruple-normal-form). This also proves naturality under inversion without requiring a preferred ordering of the orbits.

## 2. Separating at most eight sums

For a finite relation $\sum_s w_s=0$ in (1), take the finitely generated group $B$ of all labels and sums involved. Embed the exterior cube by antisymmetrization into $\mathbb Q[B^3]$. A reflection $a\mapsto s-a$ in just one coordinate acts by minus one on $w_s$. Hence inversion in that coordinate alone gives minus translation by $-s$. Inverting every subset $I$ of the three coordinates in the relation gives eight equations
$$
 \sum_s \left(\prod_{i\in I} X_i^{-s}\right) w_s=0
 \quad (I\subseteq\{1,2,3\}).
 \tag{2}
$$
Here $X_i^b$ denotes translation by $b$ in coordinate $i$.

Split $B$ into its finite torsion subgroup and a free part. Over $\mathbb C$ decompose the group ring of the three torsion factors into its character components by finite Fourier inversion. Each component is a Laurent polynomial ring. The matrix of (2) has full column rank in every component when the number $m$ of sums is at most eight and their free projections are distinct. To see this, choose a homomorphism $\ell$ on the free part to $\mathbb Z$ taking distinct values on those projections, avoiding finitely many proper hyperplanes. Specialize the free monomials $X_i^b$ to $z^{2^{i-1}\ell(b)}$. Select the rows indexed by binary integers $0,\ldots,m-1$. Each entry is a nonzero constant times $z^{-j\ell(s)}$ in row $j$. The determinant has a unique largest exponent by strict rearrangement of two strictly ordered lists. This also covers one sum by the constant row. Thus the original minor is nonzero and the Laurent domain has no kernel. Fourier inversion gives $w_s=0$ for every $s$.

**Reduction.** First use the finite simplex cones of [DEFECT §3](DEFECT.md#3-quadruple-normal-form). Sort the remaining quadruples by sum and orbit triple. The preceding argument forces the three cyclic parameters in each block to sum to zero. Subtract the two basic differences of [DEFECT §5](DEFECT.md#5-fixed-sum-cycles-bound-in-defect-three) with the resulting rational coefficients, dividing by two for the indicated normalization. Cone any remaining defect-one cycle at a fresh point. Each operation uses finite lists. The determinant argument justifies the separation and need not be run to apply the reduction to an input for which the block sums vanish.

## 3. Complete description on an infinite cyclic subgroup

Use multiples of a nontorsion point as integer labels. Represent a relation by
$$
 F(T;X)=\sum_s T^s w_s(X_1,X_2,X_3),\qquad P=X_1X_2X_3 .
$$
The $w_s$ are alternating in the variables and replacing $X_i$ by $X_i^{-1}$ sends $w_s$ to $-X_i^{-s}w_s$. Conversely these conditions put $w_s$ in $\bigwedge^3 U_s$ by decomposing each coordinate into its two reflection eigenspaces and then alternating. Equation (2) forces divisibility by
$$
 D(T;X)=P^2 T^{-4}\prod_{I\subseteq\{1,2,3\}}
       \left(T-\prod_{i\in I} X_i^{-1}\right).
 \tag{3}
$$
In fact the eight roots are distinct in the fraction field of the Laurent coefficient ring. The product is monic before the unit factor, so clearing negative powers of $T$ and applying monic division gives divisibility in the Laurent ring itself.

The factor $D$ is symmetric in $X_1,X_2,X_3$. Inverting $X_i$ permutes the roots after multiplication by $X_i$ and gives exactly $D(T/X_i;X)$ including the unit factor. Therefore $F/D$ has the same alternation and individual reflection rules as $F$. Conversely multiplication by $D$ takes **any** such polynomial to a relation, since the empty subset gives the root $1$. Thus the remaining cyclic relations are generated by multiplying (3) by one monomial $T^s$ times one alternating product of three orbit differences at $s$.

For an explicit odd relation take
$$
 F=D(T;X)\det\left(X_i^j-X_i^{-j}\right)_{1\le i,j\le3}. \tag{4}
$$
The determinant is nonzero by its distinct monomials. Each of the nine coefficients in degrees $-4,\ldots,4$ of $D$ is nonzero because within one degree all monomials have the same sign. Every point label in (4) lies in $[-5,5]$, since in (3) each variable occurs in four of the eight root monomials. Simultaneous inversion of $T$ and the three $X_i$ fixes $D$ and negates the determinant, so (4) is odd. This is a nonzero element of (1). Lifting by §1 and taking the half-difference with the inverse gives an odd cubical cycle.

## 4. Encabulator replay

The [checker](elliptic_sums.py) generates the three independent columns for each triple before imposing (7). It directly checks the signed boundaries in (3)–(4) of [DEFECT](DEFECT.md) and the difference in (8), including the lower terms. For $J$ keep just the defect-two equations after imposing (6), since every remaining defect-one cycle contracts. For $S$ take two columns per triple with coordinates $(2,0,-2)$ and $(-2,2,0)$. They are the known differences of five-cubes. The gap below is $\dim\ker J-\operatorname{rank} S$.

| Point labels | Allowed sums | Columns | Rank of $J$ | Rank of $S$ | Gap |
|---|---|---:|---:|---:|---:|
| Cyclic order 6 | all | 9 | 3 | 6 | 0 |
| Cyclic order 7 | all | 21 | 7 | 14 | 0 |
| Cyclic order 8 | all | 60 | 18 | 40 | 2 |
| Cyclic order 9 | all | 108 | 29 | 72 | 7 |
| Integers $[-5,5]$ | $[-3,3]$ | 138 | 46 | 92 | 0 |
| Integers $[-5,5]$ | $[-4,4]$ | 144 | 47 | 96 | 1 |
| Same, odd projection | $[-4,4]$ | 87 | 28 | 58 | 1 |

For the last row, take each pair of exchanged blocks only once, subtracting its actual inverse on the rows. A block at sum zero is already odd. This gives the [registered certificate](evidence/odd-sums/gap.json). Rebuild and replay with

    .venv/bin/python -B roadmap/elliptic_sums.py --engine
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py roadmap/evidence/odd-sums/{gap,J,S}.json

The rank test confirms that (4) spans the one remaining direction in this window. It tests linear identities after the geometric identifications in the proof. Other five-cubes are absent from $S$, so a nonzero gap gives no nonvanishing assertion in motivic cohomology.

## 5. From the certificate to the full cycle

**Replay correction, 26 December 2026.** In [PR #9](https://github.com/HMarcusWH/beilinson-soule-encabulator/pull/9) Python optimization removed the call that ran the odd calculation. It also disabled the checks on the graph, signed faces, polynomial and ranks. A successful optimized command could leave the requested directory absent or old files untouched. Discard such run reports. The registered files reproduce byte for byte with assertions enabled and pass the separate certificate checker. The table in §4 is unchanged.

The script now refuses optimization. It executes the odd run outside an assertion, checks its gap before writing and replays the generated certificate against both generated matrices before placing the files in a new directory. For a fresh native run from the repository root use

~~~sh
set -eu
dest="$(mktemp -d)/odd-sums"
.venv/bin/python -B roadmap/elliptic_sums.py --engine --generate "$dest"
diff -r roadmap/evidence/odd-sums "$dest"
python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/gap.json "$dest"/J.json "$dest"/S.json
.venv/bin/python -B tests/test_plan.py
~~~

**Exact slot cost.** In either nine-sum system let $B_0$ sum the three slots in each block. Let $W_0$ keep one exterior column per block, with inversion already applied in the odd system. By §1, $J=W_0 B_0$ and $\ker B_0=\operatorname{im}S$. The two columns per block span its zero-sum plane. The computed ranks give $\dim\ker W_0=1$ in each case. Thus any representative of a nonzero class modulo these columns has block totals proportional, with nonzero scalar, to those of (4). It needs at least one slot per nonzero total. Placing the totals in the first slots realizes equality.

| Coordinates | Blocks | Nonzero totals | Minimum occupied slots |
|---|---:|---:|---:|
| Full | 48 | 35 | 35 of 144 |
| Odd | 29 | 20 | 20 of 87 |

[The regression](../tests/test_plan.py) checks the factorization, ranks, support and every single-sum deletion in the full system. All nine deletions give zero gap. In the archived ordering the odd vector is three times the registered representative. The registered separating functional evaluates to three on this vector. Slots count coordinates of a representative. Neither column of the table bounds the number of five-cubes in a filling.

**The actual input to a filling search.** Expand the full first-slot vector as a chain $c$ of the $C$ generators in [DEFECT §3](DEFECT.md#3-quadruple-normal-form), ordering the root pair and the last pair separately with their signs. It has 140 terms. Its $T$ part vanishes under the differential, but $R(c)$ has **280 nonzero** $F$ rows. Thus $dY=c$ is impossible. The $F$ part is itself closed. Prepend the mark $0$ to its lists, treating a repeated mark as zero. For ordinary deletion this is exterior multiplication by $[0]$ and $\partial h+h\partial=1$, including lists already containing $0$. The $F$ differential is $-\partial$, so
$$
 z=c+hR(c),\qquad d(hR(c))=-R(c),\qquad dz=0.
$$
This choice commutes with inversion and adds 184 terms. The function `nine_sum_cycle()` in [the checker](elliptic_sums.py) returns both parts in sorted coordinates and checks oddness and cancellation. This verifies the cycle within the stated chain model. The [full solve](PENCILS.md#3-two-exact-solves-and-a-lift) exhibits $Y$ with $dY=z$ and checks every coefficient. The gap in §4 concerns the smaller library alone.
