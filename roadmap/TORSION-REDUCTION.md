# Quartic generation on translates of five-torsion

26 December 2026 · Research proof for review · [Earlier torsion calculation](QUARTIC-FOUR.md) · [Direct descent](FIBRE-ENERGY.md) · [Exact classification and lifts](elliptic_torsion.py)

Let $E/\overline{\mathbb Q}$ be an elliptic curve. Use the alternating rational spaces of complete fibres, with translation coinvariants and odd inversion, and
$$
 K=\ker(\partial:A_3\to A_2)\cap\ker(\mathcal T^2-9),\qquad
 R_5=\operatorname{im}\delta\theta
$$
as in [the quartic test](QUARTIC-FOUR.md). Here $\mathcal T$ sums the 27 simultaneous replacements on an ordered triple, counting slots with multiplicity. A quartic contributes the triple deletion of its five signed four-lists.

**Theorem.** Suppose $b\in K$ and all nine entries of each triple of $b$ lie in a translate of $E[5]$. Then $b\in R_5$. At most 48 quartics suffice. More generally, if each triple is supported on a translate of **one** of $E[3], E[4], E[5]$, allowing a different translate and group on each triple, at most 54 quartics suffice.

The three kinds of support separate. A pair of disjoint rows has at least two distinct points, while cosets for different groups here meet in at most one point. Both deletion and the simultaneous replacements therefore separate by group. The result for the first two groups is [QUARTIC-FOUR §§1–5](QUARTIC-FOUR.md#1-separating-the-two-kinds-of-support). The calculation below treats the third. It does not cover every triple in $E[60]$ or arbitrarily high torsion orders.

## 1. Supported quartets and coordinates

Translate all entries into $E[5]$. Further translation by $-2m$, for $m$ the common sum, makes the sum zero since $3\cdot2\equiv1\bmod 5$. No nontrivial translation between such representatives remains. Use inversion with sign $-1$ and the ordinary permutation signs. As in [the earlier cone argument](QUARTIC-FOUR.md#1-separating-the-two-kinds-of-support), $\partial b=0$ implies $b$ is a linear combination of deletions of four distinct supported fibres. Indeed two rows determine the pencil, and averaging over any stabilizer gives a literal cycle on the supported fibres in that pencil. Cone it at one supported fibre, with a repeated row interpreted as zero.

To classify these quartets, fix a primitive fifth root $z$ and $\epsilon=z+z^4$. Put
$$
 F=u^5+1,\qquad B=\epsilon^5u^5+(-1-\epsilon)^5,\qquad b'=B/F.
$$
Use the Tate normal form
$$
 y^2+(1+b')xy+b'y=x^3+b'x^2 .
$$
Its discriminant is $-{b'}^5({b'}^2+11b'-1)$ and its $c_4$ is $(1+6b'+{b'}^2)^2-24b'(1+b')$. Thus the $j$ map is a nonconstant rational map of $b'$ with poles at all singular parameters and infinity. Indeed $c_4$ is coprime to the discriminant and $j=c_4^3/\Delta$. Also $B^2+11BF-F^2=-125u^5$. Hence every finite $j$ occurs for finite $u$ with $uFB\ne0$, since the map of $u$ to $b'$ is nonconstant and $u=\infty$ maps to a singular parameter. The [Weierstrass formulas and classification, Silverman III.1.4 and III.1.7](https://www.math.ens.psl.eu/~benoist/refs/Silverman.pdf#page=68) give coverage of every geometric isomorphism class.

Use coordinates $X=F^2x,Y=F^3y$. The two basis sections are $(0,0)$ and the polynomial point computed in the function **lines** by clearing denominators in [Morton, Theorem 2.1, p. 7](https://arxiv.org/pdf/1612.06268#page=7). Label their linear combinations $iP+jQ$ by $5i+j$, with $0\le i,j<5$.

The replay checks the equation, $3P=-2P$, $3Q=-2Q$ and all 25 distinct generic sections by polynomial identities over $\mathbb Q(z)$. Each division in a slope or coordinate calculation is checked by multiplying back. All 24 nonzero sections have polynomial affine coordinates. Their group identities extend to every smooth parameter by the regularity of the group operations and separatedness. None specializes to the identity since each is affine. A collision would specialize their nonzero difference to the identity, so the basis is valid throughout.

Sum-zero rows are exactly the line sections of $|3[0]|$ supported on this group. The script constructs all 117 with multiplicities, including tangents, vertical lines and the line at infinity. The slope formulas are polynomial in these scaled coordinates. Chords or tangents have a constant nonzero coefficient of $Y$, and the other lines have an explicit unit coefficient. Thus no line vanishes on specialization. Three disjoint rows are fibres in one pencil exactly when their line determinant is zero.

## 2. Simultaneous classification by exact polynomial arithmetic

After forgetting order and identifying inverse triples, there are 45,852 formal disjoint triples. At this step **keep** even triples that would vanish by a sign. A simultaneous replacement preserves concurrence in both directions by [the switch extension](QUARTIC-SWITCH.md#4-extending-a-switch-by-a-fresh-fourth-mark), and inversion does too. Therefore it suffices to test one determinant per switch orbit. The script specializes the [40 universal representatives](QUARTIC-SWITCH.md#5-an-explicit-projection-on-triples) by their six integral label forms, centering each resulting array by $-2m$. In particular these are images of actual words in the switches. It checks that the blocks partition all formal triples. There are 3,536 blocks. Every representative determinant is a nonzero polynomial of degree at most 20.

A norm test alone could combine incompatible choices of the fifth root of unity. The following computation keeps the choice consistent. Replace $u$ by $t+7z$, using an indeterminate $t$. Write $f(t,z)$ for a substituted determinant, $L(t,z)$ for the substituted excluded polynomial $uFB$, and put
$$
 A=\prod_{i=2,3,4}f(t,z^i),\qquad h=fA,\qquad c=\operatorname{Norm}(L).
$$
Here $h,c\in\mathbb Q[t]$. Take the four coordinates $A_i$ of $A$ in the basis $1,z,z^2,z^3$. For **each** block the script checks
$$
 \gcd(h,A_0,A_1,A_2,A_3)=1,\qquad
                       AL=0\bmod\gcd(c,h).
$$
It also checks that $c$ is squarefree of degree 44.

At each root of $h$ exactly one of the four conjugate determinants vanishes. Otherwise all conjugates of $A$ would vanish, forcing all its coordinates to vanish by invertibility of the matrix of the four embeddings. At any common root of $c,h$ the nonzero conjugate of $A$ must therefore be paired with a zero of $L$. This proves that removing **all** factors of $c$ from $h$ discards only excluded parameters. Conversely every excluded determinant root is discarded.

For each remaining monic irreducible factor $p$ of $h$ over $\mathbb Q$, take an index $i$ with $A_i\ne0\bmod p$. Compute
$$
                   Z=(zA)_i/A_i\quad\bmod p.
$$
This recovers the unique root label since under specialization multiplication by $z$ on the one nonzero coordinate in the embedding basis multiplies it by that root. The script also checks $\Phi_5(Z)=f(t,Z)=0\bmod p$ directly. Group determinant blocks by the pair $(p,Z)$. Every smooth specialization admitting a supported triple is covered. For a fixed pair the determinant vanishing list is exact, since a further vanishing would yield the same minimal polynomial and the same value of $Z$ modulo it. Each pair is realized over the algebraic closure, allowing the four choices of primitive fifth root.

There are 3,022 such pairs. These count algebraic parameter cases and can repeat a curve. For each pair restore the inverse triples and group the triples through any common two rows. A pair determines a pencil uniquely. The script checks disjointness and reconstructs the exact triple list from the resulting maximal supported sets.

| Number of supported fibres in a pencil | Occurrences across the parameter cases | Contribution |
|---:|---:|---|
| 3 | 88,532 | No quartet |
| 4 | 480 | Every quartet deletion is zero in the signed quotient |
| 9 | 10 | At most one such pencil per case |

No other size at least three occurs. All ten nine-row sets form exactly the orbit of the following set $T$ under changes of basis in $\operatorname{GL}_2(\mathbb F_5)$.
$$
\begin{gathered}
 (0,0,0),\quad (1,10,19),\quad (2,8,20),\quad (3,5,22),\quad (4,11,15),\\
 (6,7,17),\quad (9,12,14),\quad (13,23,24),\quad (16,18,21).
\end{gathered}
$$
This uses only a relabelling of five-torsion. No extension of a basis change to an automorphism of the curve is required.

## 3. Two explicit sums generate all the required lifts

Let $D$ consist of the signed triple deletions of the 126 four-subsets of $T$, and $P=\mathcal T^2-9$ on their triple coordinates. Compute $P$ using all 27 slot choices at each step and all resulting rows, including those outside the nine-fibre pencil. The ranks are 28 for $D$ and 16 for $PD$. So the required dimension in the nine-row case is
$$
                 \dim(\operatorname{im}D\cap\ker P)=12.
$$
This computes the actual kernel. The supported triple coordinates embed in the full signed space by the unique centering of §1, and every switched triple is geometric when its starting triple is.

The two sums **SEEDS** in the [replay](elliptic_torsion.py) have three and six terms respectively. Each term specifies a signed coefficient, four row indices in $T$ numbered from zero in the displayed order, and one mark per row. Apply each of the 48 linear maps preserving $T$ to these labelled sums, retaining the row order. Every resulting quartet belongs to the actual pencil. The script tests admissibility on each marking, then uses [quartic completion](QUINTIC.md#2-completing-a-marked-list-of-four-fibres).

In detail, for marks $r_i$ let $X_i$ be the remaining pairs of sums $p_i=-r_i$ and put $M=-\sum r_i$. The original four-list occurs positively, with the other four lists signed $(-1)^i$ using indices starting at zero. At $m_i=M+r_i$, the three old pairs other than $X_i$ are completed by the points $m_i-p_j$. The last row is the fibre through $r_i$ in that pencil. Each side gives one triple on deleting the last row, and three triples still using the last row.

For every one of the latter triples record **both** other completed rows in order and the actual point $r_i$ before normalization. Translate all these data together by $-2m_i$ and use the simultaneous inversion and row signs. This key determines the triple since those two rows determine the pencil and the point determines its fibre. Each sum has zero coefficient on every such key. This proves cancellation even if the last fibre has points outside five-torsion. Reversing this implication is unnecessary. The replay rejects removal of a term from the first sum.

Collect the remaining triple coefficients. Successively retain independent columns, first from the three-term sum and then from the six-term sum. The two stages give eight and four additional columns respectively. For the resulting matrix $S$ the replay gives
$$
        PS=0,\qquad \operatorname{rank}S=12,\qquad
                  \operatorname{rank}[D\mid S]=28 .
$$
Thus the columns span the required intersection. They are actual quartic boundaries after cancellation, giving the bound $8\cdot3+4\cdot6=48$. This proves the theorem.

## 4. Replay and scope

With the [engine configured](../HANDOVER.md), run

    .venv/bin/python -B roadmap/elliptic_torsion.py --classify --engine

The classification uses exact characteristic-zero arithmetic. The engine independently checks all four ranks in §3. Omit the engine flag for local FLINT ranks. The default quick run skips the polynomial classification and replays the nine-row calculation, including the negative control.

The [complete-triple energy bound](FIBRE-ENERGY.md#6-termination-and-scope) assigns zero to every torsion configuration. This calculation handles a specified part of that zero level. It gives no reduction from unbounded torsion order or from arbitrary bounded scalar grades to these three support types. The [comparisons to absolute classes](CLOSURE.md#2-what-would-close-the-elliptic-case) are separate.
