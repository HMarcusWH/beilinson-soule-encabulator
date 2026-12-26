# Moving a closed lift to full rank over any finite span

26 December 2026 · Research proof for review · [Height reduction](HIGH-SWITCHES.md) · [Graph filling](PRISM-DESCENT.md) · [Rank replay](elliptic_rank.py)

Let $V=E(\overline{\mathbb Q})\otimes_{\mathbb Z}\mathbb Q$. Fix **any** finite-dimensional subspace $B$ of $V$. In this note lower-case sum and parameter letters in linear calculations denote the images in $V/B$. All geometric constructions use actual points and divisors. Use the signed rational switch space modulo translation with odd inversion. For a switch with three pair sums $p_i$ and completion parameters $m,n$ define its rank to be
$$
          \dim\langle p_2-p_1,p_3-p_1,m-n\rangle .
$$
Equivalently take the rank of the three slots $p_i-2m/3$, since $m+n=\sum p_i$. It is independent of the end and all signed identifications.

**Theorem.** For every finite $h$ with $\rho h=0$ there is a finite decomposition
$$
       h=\theta w+k+h',\qquad k\in\ker\rho\cap\ker\delta,
       \qquad \rho h'=0,
$$
where every term of $h'$ has rank three. This includes torsion input and allows $B$ to contain the entire input. No grading on the auxiliary labels has to be chosen in advance. This moves the remaining question to full rank. It does not show that the full-rank part vanishes.

## 1. Which terms keep the old rank

Whenever a new point is free outside finitely many exclusions, take its image independent of the full current finite span, including $B$. Such points exist by [infinite rank](PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift). Independence for constrained choices below uses the cited geometric lemmas. Independence statements are relative to the data before each new choice.

Normalize $m=0$ by translation for the calculation. Set $s=\sum p_i=n$. Extend by a fresh fourth mark $t$ using [quartic completion](BALANCED.md#2-all-ten-switches-in-a-quartic). The five sums are $p_1,p_2,p_3,-t,s-t$, with pentad parameter $s-t$. For each index $i$ write $j,k$ for the other two. The other nine ranks are as follows.

| Retained old pairs | New pair sum or sums | Rank |
|---|---|---|
| $j,k$ | $-t$ | $1+\dim\langle p_j,p_k\rangle$ |
| $j,k$ | $s-t$ | $1+\dim\langle p_j-2s/3,p_k-2s/3\rangle$ |
| $i$ | $-t,s-t$ | $1+\dim\langle s,p_j-p_k\rangle$ |

Indeed the first two use the retained pencil, and the last uses the difference of the two new sums, the difference of the omitted sums and one fresh difference. In particular rank zero is removed one term at a time, and no rank decreases. Call the three kinds of ties A, B and C respectively. A and B are interchanged by changing ends.

At rank one a C tie requires $s=0$ and $p_j=p_k$. At rank two a C tie means that $s,p_j-p_k$ are dependent. We handle C first at each rank. The necessary blocks use literal representatives as in [HIGH-SWITCHES §5](HIGH-SWITCHES.md#5-removing-pattern-ii-at-the-maximum). Whenever an occurrence is recovered uniquely from the term and its indicated marked rows, pass to a representative and average with signs over its finite stabilizer. This recovers literal row equations since no other terms meet the indicated rows. Stabilizers fixing a divisor or unordered pair of divisors are finite by their finite nonempty supports. All statements about rank and equality in $V/B$ are invariant under the relevant identifications.

## 2. C ties with nonzero axes

Distinguish pair $i$ and center it as in [BALANCED §5](BALANCED.md#5-removing-an-isolated-exceptional-pair). Write $C=(s-3p_i)/2$, $\alpha=(p_j-p_k)/2$, $\beta=(m-n)/2$. The old span is $\langle C,\alpha,\beta\rangle$.

At rank one with a C tie we have $\alpha=\beta=0$ and $C\ne0$. At rank two first consider a C tie with $\alpha,\beta,\alpha+\beta,\alpha-\beta$ all nonzero. Here $\alpha,\beta$ span a line and $C$ is independent of it. Translate to the inversion by [six directions](FRESH-LABELS.md#4-translating-a-link-square-to-its-inversion). The five intermediate means are independent over the old span, since the first five direction images are independent and the means are successive partial sums plus $C$.

Each whole prism has sums $0,X\pm\alpha,Y\pm\beta$ and parameter $X+Y$, with $X,Y$ consecutive means in even and odd order. They are independent modulo $\langle\alpha,\beta\rangle$, including at either end. The opposite squares telescope to twice the input up to sign. Each other term has rank of the span of $X,Y$ and one of $\alpha,\beta,\alpha+\beta,\alpha-\beta$. Indeed the triple containing zero and one from each side uses the two included sums and the difference of the omitted ones, giving the extra vector $\pm\alpha\pm\beta$ after subtraction. For two from one side and one from the other, use the within-side difference, the omitted nonzero-position sum and a cross difference. This gives rank two at rank one and rank three at rank two.

## 3. A and B ties after C has been removed

At rank one an A tie means the two retained slots are zero, with the third nonzero. There is only one such end since subtraction of $2s/3$ would otherwise require two more equal slots of that value.

At rank two write the unique relation as $\sum c_i p_i=0$. An A tie at $i$ means $c_i=0$. A B tie at $j$ means $c_j=2\sum c_i/3$ by the involution $p_l\mapsto p_l-2s/3$. A C tie at $k$ means $c_k=\sum c_i/3$, by the span of the forms $s,p_i-p_j$. Thus A and B cannot both occur after C has been removed. For different indices the remaining index would give C, and for the same index it would itself give C.

Orient at the unique active end, normalized to $m=0$. Group terms as follows, with the actual pencil and the inactive marked rows fixed.

- At rank one the two zero slots are inactive.
- At rank two with no zero slot the unique dependent pair is inactive.
- At rank two with a zero slot that slot alone is inactive. The other two are independent.

Deleting an active row recovers the block. Indeed the retained span has dimension one less than the current rank, so every switch meeting that marked row has at most the current rank. Lower ranks and C ties at this rank are gone. The retained slots in each case therefore identify the inactive list exactly. The pencil stabilizer is finite as in [BALANCED §3](BALANCED.md#3-which-rows-meet-at-the-maximum). After signed averaging we have an alternating cycle on the active lists, including augmentation with one active row. Cone it at one common fresh marked fibre on the pencil. The active deletions in the extended lists are exactly the tied terms of the quartics by §1. Their ordinary deletion signs give the original cycle after cancellation of the new cone faces. All other terms have higher rank. This removes the blocks. Remove every term without a tie by the single fresh quartic of §1. Rank one is now finished. At rank two apply this section only **after** §§4–6.

## 4. Rank two with a zero axis

Assume no rank below two remains. A link axis at a distinguished pair has image zero exactly when $\alpha=\pm\beta$. In the centered link write its actual label as $b$. The other axis has image $A$ and the even base has image $q$. The even vertex images are $q,q+A$, and so are the odd ones. Thus $q,A$ are independent. There is only one distinguished pair with a zero axis. At either other pair the two possible axes, up to sign, are obtained by subtracting half that pair sum and one other pair sum from a pencil parameter. These are nonzero by independence. Each row on the zero axis also recovers the distinguished pair since at the other divisor its axis image is half the other sum up to sign. No rank-three switch can meet these rows.

Use the block and graph of [PRISM-DESCENT §§1–2](PRISM-DESCENT.md#1-the-block-of-a-fixed-axis) with these uniqueness checks in place of the height tests. There is no integrality restriction. Fix the distinguished divisor and average over its stabilizer, then work separately at each actual unoriented zero axis. The result is a cycle on positions $z$ of the edge $z\to z+h_b$, with graph steps the other link directions. Centered inversion acts as $-J$ where $Jz=-z-h_b$. The cycle is $J$-invariant.

Here $b=-b$ is possible. In that case the oriented positions satisfy $[z+h_b]=-[z]$, and the same relation holds on graph edges encoding the squares. Use the literal lift given by applying $(1-T_{h_b})/2$ to any representatives, where $T$ translates positions. This commutes with the graph differential and inversion and is a section of the quotient. Inversion acts as $-J$ on this lift too, since $T_{h_b}$ acts by negation. This covers $b=0$ as an actual point as well.

Fill in the unrestricted graph by the walk construction of [PRISM-DESCENT §3](PRISM-DESCENT.md#3-a-filling-with-bounded-positions), using only steps of **nonzero** image. Indeed the old steps already satisfy this. To join a base to its $J$ image take a free first step with fresh image and then six directions for the remaining even translation by [FRESH-LABELS §1](FRESH-LABELS.md#1-statement) with empty vertex set. Each avoids the zero image. Commuting the reflected walk and cancelling inverses uses only those labels. Omit formal commutations between equal or opposite axes as in that proof.

Translate the finite filling **twice** by fresh independent axes as in [PAIR-LINK §5](PAIR-LINK.md#5-moving-away-from-bad-vertices), correcting the original good boundary by two sets of prisms. The second translation handles the possible even origin. In each correcting graph square the base image and original step are independent, and the correcting step is independent of them. In each twice translated graph square the position image $Q$ is independent of its two step images $a,c$ taken together, though $a,c$ need not be independent of each other.

Append $b$ as the final axis of each graph square. The four faces through $b$ give precisely the graph boundary, hence cancel the block as in [PRISM-DESCENT §4](PRISM-DESCENT.md#4-all-terms-outside-the-block). The other six terms come from the five grades
$$
      0,\quad Q,\ Q+a,\ Q+c,\ Q+a+c,\qquad M=2Q+a+c.
$$
The two triples through zero use opposite corners, so have rank $\dim\langle Q,a,c\rangle$ by taking the sum and difference of the two opposite-corner grades and the omitted difference. Their axes at zero have images $\pm a,\pm c$, both nonzero. Their other axes have coefficient $\pm1/2$ on $Q$. The four triples away from zero have the same rank since the three corners give differences spanning $a,c$ and the omitted difference has coefficient one on $Q$. All axes there have coefficient $\pm1/2$ on $Q$. Thus these terms have rank at least two and none has a zero axis. This eliminates the whole zero-axis case, even with dependent commuting steps.

## 5. Rank two with equal parameter images

We prove a replacement for a single switch with $m=n$ in $V/B$ and rank two, retaining its marked equations. The actual parameters are distinct. The replacement consists of rank-three terms modulo quartics and $\ker\rho\cap\ker\delta$.

**Independent entries.** First suppose the three differences of the two entries in each of the residual pairs are independent modulo the switch span after centering at $m=0$. The six entry images then have just the relation that their sum is zero. Apply the [peak-switch certificate](HIGH-SWITCHES.md#2-a-correction-that-preserves-every-marked-equation). The additional [rank replay](elliptic_rank.py) tests each coordinate's three slot forms $l_i$ by adjoining the row $(1,1,1,1,1,1)$ and subtracting one from the resulting rank. This is exactly their rank on the six entries subject to that one relation. Since $l_i=2m-3p_i$ in that coordinate, this computes the switch rank. The counts are

| Score | Rank | Coordinates |
|---|---|---|
| 972 | 2 | 15 |
| 567, 324, 243, 0 | 3 | 180, 180, 120, 45 respectively |

The certified vector is supported at the input alone among those fifteen coordinates and belongs to $\ker\rho\cap\ker\delta$ after specialization. This proves the replacement under the entry condition.

**A cone calculation.** Consider any pentad with two actual pairs $X,Y$ of equal image $L$ and three other sums $u_1,u_2,u_3$ spanning an affine plane. Suppose $L$ lies outside that plane. Its six mixed triples have rank three. Their included differences span a plane through one of the $u_i$, and their omitted difference from $L$ to the third remaining sum supplies the third dimension. The triple on $u_1,u_2,u_3$ has equal parameter images. The three triples through $X,Y$ are edges on the actual pencil parameters $m_i=M-u_i$ as in [HIGH-SWITCHES §3](HIGH-SWITCHES.md#3-cones-at-a-fixed-pair-of-divisors). Here and below a plane is affine, so that lying outside is tested by independence of differences.

Cone any cycle on these edges at one fresh parameter $m_0$, allowing edges from different pentads with these same $X,Y$. For each edge $i,j$ the new three sums other than $L,L$ are
$$
       m_i+m_j-2L,\quad m_i+m_0-2L,\quad m_j+m_0-2L .
$$
They span an affine plane with $L$ outside it whenever $m_i-m_j$ and $m_i+m_j-3L$ are independent. For the old pentad this follows because the former is a difference of two of the $u$'s and the latter is the third $u$ minus $L$. Thus every new mixed term has rank three as well. If the old pencils on the edge vertices have no triple fibres, use [SPLIT-GRADES §1](SPLIT-GRADES.md#1-simultaneous-prescription) on the common fresh point $s(X)+s(Y)-m_0$ to make the two new entry differences independent over all earlier data and the new parameter. This can be done simultaneously for the whole cone. The new equal-parameter switch therefore satisfies the independent-entry condition whenever its one retained pair had entry difference independent of the old sum and parameter data used for that edge.

**Preparing arbitrary entries.** Use the first cone of [HIGH-SWITCHES §4](HIGH-SWITCHES.md#4-removing-pattern-i-with-arbitrary-internal-labels) with independent marks in place of prescribed numerical grades. Normalize $m=n=0$. Extending by a fresh $t$ gives the above pentad with $L=-t$ and $u_i=p_i$. They span a plane and $L$ is outside. The three edge pencils have no triple fibres for generic $t$ by [SPLIT-GRADES §4](SPLIT-GRADES.md#4-varying-the-pencil-through-two-fixed-pairs). Cone their triangle with entry control. After cancellation through $X,Y$ the three new equal-parameter terms each have two controlled pairs, meaning their two entry differences are independent modulo all their centered sums.

Distinguish the remaining pair $U$, center it and write $\nu,\omega$ for the other two sums. These are independent. If the switch is already inverted it vanishes. Otherwise apply [FOUR-DIRECTIONS](FOUR-DIRECTIONS.md#1-statement) with the open conditions on the edge pencils in [HIGH-SWITCHES §4](HIGH-SWITCHES.md#4-removing-pattern-i-with-arbitrary-internal-labels). That verification only concerns the actual geometry and applies here unchanged. Take the new labels independent modulo the old data subject to the stated sum equations. Explicitly the middle base sum $r$, the directions $a,d$ and the two middle entry differences can be taken independent. This follows from the independence of $r$ and the four differences in [§4 of that lemma](FOUR-DIRECTIONS.md#4-specialization-and-independent-grades).

The three even-step lists of sums in the prisms are
$$
      (0,\nu,\omega),\quad (0,r,r+\omega-\nu),\quad (0,-\omega,-\nu).
$$
Each spans a plane. The two other sums coincide in the quotient at each odd step because the original parameter images agree. Their common value is $(\nu+\omega)/2+a$ at the first odd step and $-(\nu+\omega)/2-d$ at the second, outside the adjacent planes. All non-$U$ pairs of the even steps have controlled entry differences independent of these sums and parameters, including the reflected pairs of the last step.

Orient the four prisms consecutively. At each odd step the two triangles of edges on $X,Y$ cancel their common edge through $U$ because this is the shared square. Cone the four remaining edges with entry control as above. Each retained pair is a controlled non-$U$ pair, so every resulting equal-parameter switch satisfies the independent-entry condition. The mixed terms all have rank three. The opposite squares at $U$ telescope to twice the input up to sign. This proves the claimed single-switch replacement.

## 6. Rank two with equal pair images

Suppose two pair images agree, say $X,Y$ with common image $L$. These two are unique, since three equal images would give rank at most one. Every term meeting a marked row through $X,Y$ has rank at most two and hence belongs to this block. As in §1 obtain a literal cycle of edges through these pairs. For each edge $m_i,m_j$ the third sum is $m_i+m_j-2L$. Rank two means precisely that $m_i-m_j$ and $m_i+m_j-3L$ are independent. Cone the cycle by the calculation in §5. No control of entries or ramification is needed for this cone. Each mixed term has rank three, and each remaining term has rank two with equal parameter images. Use the single-switch replacement of §5 on the latter terms.

## 7. Order and scope

Eliminate rank zero, then use §§2–3 at rank one. At rank two apply §4 first, then §§5–6 and §2 to the remaining C ties. Section 4 can produce other rank-two cases but no zero axes. Sections 5–6 and the rank-two use of §2 produce only rank three. Finally apply §3 at rank two and use one fresh quartic wherever there are no ties. Each phase has finite support and removes its designated terms without creating any further terms of that phase. Every completed operation preserves the marked equations and changes the output only by quartic relations. This proves the theorem.

**Consequence for complete fibres.** In $\delta h'$ every surviving triple admits a selection of one point per fibre whose three images after centering at a third of the pencil parameter are independent modulo $B$. Indeed at the first end these three centered marks are $2m/3-p_i$, and at the second end the same formula uses $n$. Thus $\delta h$ modulo quartic boundaries can be represented with no fibre whose three entries differ only by elements of $B$ in the rationalized group. For such a fibre all three centered choices would lie in $B$. In particular this removes every fibre supported on a translate of torsion, and it can also exclude every fibre supported on a translate of the original finite span.

The [replay](elliptic_rank.py) runs the archived peak certificate and computes the five rank counts by exact integer matrices.

    .venv/bin/python -B roadmap/elliptic_rank.py

The initial marked lift is still assumed. This argument replaces low rank, including torsion data, by new independent labels. It does not keep a fixed height bound or eliminate a general full-rank sum. Combining this theorem with the [high-switch reduction](HIGH-SWITCHES.md) would require a separate argument that the two reductions terminate together.
