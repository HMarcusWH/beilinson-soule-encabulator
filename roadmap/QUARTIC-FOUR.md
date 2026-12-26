# Quartic generation on translates of three- and four-torsion

26 December 2026 · Research proof for review · [Reduction](SWITCHES.md#4-the-remaining-group) · [Quartic identity](QUARTIC-SWITCH.md#3-signs-and-the-projected-boundary) · [Five pairs](QUINTIC.md#2-completing-a-marked-list-of-four-fibres)

Use rational coefficients and an elliptic curve $E/\overline{\mathbb Q}$. Work on alternating lists of distinct complete fibres of a base-point-free cubic pencil, modulo simultaneous translation and odd under inversion. Use $A_r,\partial,\mathcal T$ as in [the remaining test](CLOSURE.md#2-what-would-close-the-elliptic-case). Put
$$
 K=\ker(\partial:A_3\to A_2)\cap\ker(\mathcal T^2-9).
$$
Let $R_5\subset K$ be spanned by the ordinary triple deletions of the five-term quartic relations. This is the space $R_{\rm quartic}$ of [QUINTIC §5](QUINTIC.md#5-a-criterion-for-generation-by-the-quartic-boundaries).

**Theorem.** Suppose $b\in K$. For each triple in its support suppose that all nine entries, with multiplicities, lie in a translate of $E[3]$ or in a translate of $E[4]$. The translate and choice of subgroup may vary by triple. Then $b\in R_5$. At most six quartic relations with rational coefficients suffice for any one curve.

This hypothesis concerns the complete triples **after** collecting the signed deletions. A restriction on the chosen marks alone would not ensure it. The theorem is about the projected relation space. Its use for absolute classes requires the [comparisons](CLOSURE.md#2-what-would-close-the-elliptic-case). Nothing here moves an arbitrary input onto these supports.

## 1. Separating the two kinds of support

Write $H$ for one of the two subgroups. Any two disjoint rows determine their pencil and have at least two distinct points between them. Cosets of the two different subgroups intersect in at most one point. Thus deletion cannot mix the two types. The same holds for the 27 replacements. In coordinates translated into $H$, with common sum $m$ and chosen entries $r_i$, they send
$$
                  r_i\longmapsto r_i+m-\sum_j r_j .
$$
They preserve the subgroup and count every slot, including equal slots. We may therefore handle the two components of $b$ separately.

For either component, $\partial b=0$ implies $b$ is a sum of deletions of **supported** four-lists. Indeed decompose by orbits of (pencil, coset). A pair determines both. At a representative, translations preserving the pencil preserve its line bundle and hence belong to $E[3]$. Including translated inversions still gives a finite stabilizer. Average with the sign character to represent the cycle by a literal cycle there. Prepend any supported fibre of that pencil, treating lists with a repetition as zero. The ordinary cone identity gives the claim, even with fewer than four available fibres, when the cycle must be zero.

## 2. Three-torsion

Translate into $H=E[3]$. Keep all common sums, since further translations in $H$ preserve that sum. Take the larger formal spaces of disjoint rows of length three in $(\mathbb Z/3)^2$ of equal sum, dropping the condition that the sections span a pencil. The actual lists of two or more rows embed in these spaces. Indeed the rows determine the pencil, and a translation between two supported representatives must belong to $H$.

Replacements preserve disjointness even in these formal triple spaces. The three shifted entries stay distinct. If a new entry $m-r_j-r_k$ of row $i$ equals a retained entry of row $j$, the last entry in row $j$ must equal $r_k$, a contradiction. Sort points within each row, and sort rows with the sign of their permutation. Take the least representative over translations and inversion with the extra minus sign for inversion. Kill any class with both signs.

The [enumeration](elliptic_three.py) takes every multiset of three points, every disjoint triple and quartet of rows at each common sum, and all 27 slot choices on triples. There are 68 odd triple coordinates and 24 odd quartet coordinates. With $D$ the formal deletion from quartets,
$$
                     \operatorname{rank}D=20
     =\operatorname{rank}\big((\mathcal T^2-9)D\big).
$$
The second map has the same kernel as $D$. By §1 the actual $b$ is in the image of $D$, so this component vanishes. No assertion about a formal triple with no quartet lift is required.

## 3. Classifying all four-torsion quartets

For $H=E[4]$ translate into $H$, then by the common sum $m$. Now $m+3m=0$. No nonzero translation between such representatives is possible. Only inversion and row permutations contribute signs.

Use the [Legendre form and geometric classification, Silverman III.1.4 and III.1.7](https://www.math.ens.psl.eu/~benoist/refs/Silverman.pdf#page=68). Put
$$
 y^2=x(x-1)(x-\lambda),\qquad
 a=\frac{2t}{1+t^2},\qquad b_0=\frac{1-t^2}{1+t^2},
 \qquad \lambda=a^2,\qquad t(t^4-1)\ne0.
$$
This covers every smooth Legendre parameter. Choose $a^2=\lambda$, $b_0^2=1-\lambda$ and take $t=a/(1+b_0)$. For $\iota^2=-1$ set
$$
              P=(a,\iota a(a-1)),\qquad Q=(1+b_0,b_0(1+b_0)).
$$
The tangent formula gives $2P=(0,0)$ and $2Q=(1,0)$. Thus $P,Q$ form a basis, also at every permitted specialization. Label $iP+jQ$ by $4i+j$ with $0\le i,j<4$.

Sum-zero rows are exactly the line sections of $|3[0]|$ supported on $H$. The [generator](elliptic_quartic.py) constructs all 51 by chords, tangents, verticals and the line at infinity. The group labels distinguish coincidences and inverse points throughout specialization. Clearing denominators and dividing out the common polynomial factor gives primitive line coordinates in $\mathbb Q(\iota)[t]$. The script checks by norms that the denominators have no roots off the excluded divisor. Primitive coordinates have no simultaneous zero.

Three disjoint rows belong to one pencil exactly when their line determinant is zero. For four disjoint rows use the two triples through the first pair. Write their determinants as $r+\iota s,v+\iota w$. Any common zero must annihilate
$$
             r^2+s^2,\qquad v^2+w^2,\qquad rw-sv .
$$
The last condition matters. Norms alone can use opposite choices of $\iota$ in the two tests. With $A=4t^2,\ B=(1+t^2)^2$ the invariant is $j=N/D_0$ where
$$
            N=256(A^2-AB+B^2)^3,\qquad D_0=(AB(B-A))^2.
$$
Compute the determinants of all 4,064 disjoint triples. For each of the 7,816 disjoint quartets take the indicated gcd. Repeatedly divide out gcds with the excluded polynomial and with
$$
                        N(N-1728D_0)(625N-237276D_0).
$$
In every case the remainder is a nonzero constant. The loop count is checked against separate direct enumeration of disjoint quartets. Thus outside three values of $j$ there is no quartet, so §1 gives zero. This argument uses polynomial arithmetic in characteristic zero throughout.

For each remaining geometric isomorphism class it suffices to use one model. The script checks each irreducible polynomial below, the invariant and the indicated square root of $-1$. At the real specialization both parts of a determinant must vanish separately. For the other two, substitute the indicated value before reducing modulo the polynomial.

| $j$ | Polynomial of $t$ | $\iota$ | Maximal supported sets of at least three fibres | Quartets |
|---|---|---|---|---:|
| $0$ | $t^4-2t^3+2t^2+2t+1$ | $(t^2-t)/(t+1)$ | 102 of size three, one of size six | 15 |
| $237276/625$ | $t^2-2t+2$ | $t-1$ | 67 of size three, seven of size four | 7 |
| $1728$ | $t^2+2t-1$ | either | 72 of size three, four of size four | 4 |

The sets are formed by collecting every concurrent triple through each pair. The script checks that their triple subsets give exactly the determinant list and their rows are disjoint.

## 4. Keeping all auxiliary fibres

On these models form the exact test matrix $J$ by stacking ordinary deletion and $\mathcal T^2-9$ on the odd triple basis of §3. Every nonzero pair coordinate is retained. The script also checks that all switched triples occur in the geometric list.

Take a supported quartet $q$ of sum zero. Choose a point $r_i$ on each row, leaving a pair $X_i$ of sum $p_i=-r_i$. Set $M=\sum_{i=1}^4p_i$. Require $M\ne p_i$ for each $i$. Then [the completion lemma](QUINTIC.md#2-completing-a-marked-list-of-four-fibres) constructs a fifth pair $X_5$ of sum $p_5=M$. Use the sign that gives the original quartet coefficient $+1$. The column is
$$
           \partial\sum_{i=1}^5(-1)^{i-1}H_i,\qquad
           H_i=\big(X_j+[M-p_i-p_j]\big)_{j\ne i}.
$$
Here $H_5=q$. For $i\le4$ the first three rows of $H_i$ are the switched triple of sum $m_i=M-p_i$, and its last row is $X_5+[r_i]$. To test support of the last row, translate the switched triple by $m_i$ and look in its pencil for a supported fibre through $r_i+m_i$. When present, remove one copy of this point and translate back. The script checks all four lists with this recovered $X_5$.

Otherwise both points of $X_5$ lie outside $H$, since their sum is in $H$. For each of the four side lists the deletion of the last row gives a supported triple. The other three deletions all enter a second matrix. Keep the two supported rows in order and the point $r_i$, with the last row understood to be the fibre through $r_i$. This is sufficient information. The two rows determine the pencil and the point determines that fibre including multiplicities. Apply the same translation and inversion to all three data, taking the permutation sign on the two rows. Cancellation on these keys implies cancellation of the actual triples. No converse is needed.

## 5. Ranks and short lifts

Write $A$ for the matrix of supported entries and $B$ for the matrix of all outside entries of the same columns. The span attainable with the outside entries cancelled is $A\ker B$, of dimension $\operatorname{rank}\binom AB-\operatorname{rank} B$. The internal columns in this table are those for which the fifth pair itself lies in $H$.

| $j$ | Size of $J$ | Rank of $J$ | $\dim\ker J$ | Admissible markings | Internal columns / rank | Outside rows | Stacked rank / outside rank |
|---|---:|---:|---:|---:|---:|---:|---:|
| $0$ | $230\times66$ | 64 | 2 | 453 | 0 / 0 | 1,098 | 150 / 148 |
| $237276/625$ | $177\times52$ | 50 | 2 | 214 | 10 / 1 | 677 | 82 / 80 |
| $1728$ | $172\times48$ | 48 | 0 | 156 | 0 / 0 | 656 | 74 / 74 |

Thus confining this construction to internal columns fails on the first two curves. Allowing auxiliary fibres fills both directions on each curve. For each model compute a rational nullspace basis of $B$ with integral entries. In order of increasing support keep vectors with independent images under $A$ until they span $\ker J$. The [lift file](evidence/quartic-four/lifts.json) records each term as its coefficient, its quartet of sorted rows and its four chosen points. For $j=0$ the two lifts have three terms each. For $j=237276/625$ the lengths are one and three. Solving in these bases gives the stated bound of six per curve.

Taking direct sums **only for certification**, the [test matrix](evidence/quartic-four/J.json) has size $579\times166$. The [four lifted columns](evidence/quartic-four/S.json) satisfy $JS=0$. The [Encabulator certificate](evidence/quartic-four/gap.json) gives ranks 162 and 4, with gap zero. The geometric replay reconstructs the columns from the listed markings, checks every outside coefficient is zero and compares all supported coordinates with $S$. This proves the theorem.

## 6. Reproduction

From the repository root with [Encabulator 2](../ENCABULATOR.md) installed alongside this checkout, run

    .venv/bin/python -B roadmap/elliptic_three.py --engine
    .venv/bin/python -B roadmap/elliptic_quartic.py --engine
    dest=$(mktemp -d)/quartic-four
    .venv/bin/python -B roadmap/elliptic_quartic.py --generate "$dest"
    diff -r roadmap/evidence/quartic-four "$dest"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/{gap,J,S}.json
    .venv/bin/python -B tests/test_plan.py

The default runs omit the external engine and use FLINT ranks. The [tests](../tests/test_plan.py) remove a term from the first lift and reverse the sign of the one-term lift. These fail respectively on an uncancelled outside triple and a wrong supported coefficient. The standalone linear checker certifies the matrix identities. Geometry and support coverage use §§1–4 and the reconstruction.
