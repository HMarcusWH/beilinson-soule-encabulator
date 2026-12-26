# Moving the marked error off any finite list

26 December 2026 · Research proof for review · [Companion identity](MARKED-PAIRS.md#2-one-row-changes-and-companions) · [Pair link](PAIR-LINK.md) · [Two tests](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation)

Work over $\overline{\mathbb Q}$ with the rational spaces and signs of [MARKED-PAIRS §§1–2](MARKED-PAIRS.md). Use the translation class of a residual pair, specified by the difference of its two points up to sign. This includes double pairs.

**Finite moving theorem.** Let $h$ be a finite switch sum with $\partial\delta h=0$. Let $D,O$ be disjoint finite lists of pair classes. Suppose the collected error $w=\rho h$ has no residual pair in $D$. There is a finite sum $k$ of companion triangles with

$$
 \delta k=0,\qquad \rho(h+k)\text{ avoiding }D\cup O.
$$

Every switch added in $k$ avoids $D$, even before collection. No restriction is needed on $h$ itself. Thus one can solve the first test on every finite list of pair classes at once. Section 4 gives a consequence for infinite sums and identifies the remaining finite-support question.

## 1. Splitting with exclusions

Use $j:C^o\to C$ and $n:C^o\to N^o$ of [MARKED-PAIRS §4](MARKED-PAIRS.md#4-splitting-the-error-with-zero-residual-totals). Since $qw=\sigma w=0$, write

$$
 w=j\ell,\qquad n\ell=0,\qquad
 \ell=\sum \lambda B_U(a,b;c).
$$

We can insist that every displayed change avoids $D$. In splitting a marked pair average over only the allowed markings of each fibre. The allowed choices are a product, nonempty on the pairs in question. This is equivariant and gives a section of $q$ there. Changing one choice at a time stays allowed.

In correcting the symmetric residual totals by the twelve rectangles of [§4.2](MARKED-PAIRS.md#42-twelve-rectangles-suffice), take the initial $e_t(a,b)$ with differences $a,b$ allowed. All corners in the first comparison use up to sign only these differences and

$$
 r=t-u,\quad 3t-a-b-r=2t+u-a-b,\quad 3u-a-b+r=2u+t-a-b.
$$

Each new difference can avoid $D$ by excluding finitely many $u$. The second comparison substitutes $(-t,-a,-b,u-a-b)$ for $(t,a,b,u)$, again with nonconstant new differences. Each rectangle and its exchange split into changes using just their own corners. This proves the asserted refinement.

There is one more equation. Let $d$ delete one marked row with alternating signs, keeping the cubic pencil $P$ and the remaining marked fibre. Each pair determines the pencil, so $d\rho=0$ by double deletion. In particular $dj\ell=0$. With deletion of the first row positive we have

$$
 djB_U(a,b;c)=(P,\{a,b,c\};a)-(P,\{a,b,c\};b)
$$

where the last entry denotes the selected point.

## 2. Separating the old pairs

Call a pair old if its class is in $O$. Call a mark $r$ on a residual pair $Y$ clean if $r$ is outside $Y$ and every $\{r,y\}$ with $y$ in $Y$ avoids $D\cup O$. For fixed $Y$ this excludes finitely many $r$.

For a summand $B_U(a,b;c)$ with $a\ne b$ put $p=s(U)$. Choose a fresh point $\tau$ depending only on the pencil $P$ of §1, and put $t=p-\tau$. Choose a second fresh point $s$ depending only on $U$. Let

- $V$ be the fibre through $\tau$ in $P$ minus $[\tau]$,
- $W_x$ for $x=a,b$ be the fibre through $p-s$ in the pencil of $B_U(x,t;c)$ minus $[p-s]$.

Write $\equiv$ after applying $j$, modulo outputs under $\rho$ of companion triangles avoiding $D$. Then

$$
\begin{aligned}
 B_U(a,b;c)\equiv {}&
 E_V(a,b,t;c)+ E_{W_a}(a,t,s;c)-E_{W_b}(b,t,s;c)\\
 &+ B_U(a,s;c)-B_U(b,s;c).
\end{aligned}\tag{1}
$$

Indeed replacing all three subscripts on the stars by $U$ gives an identity by expansion. Transfer each star using [the companion identity (2)](MARKED-PAIRS.md#2-one-row-changes-and-companions). The three companion pairs are exactly the ones displayed since the omitted positions are $t,s,s$ respectively.

For these choices impose all the following conditions.

- The three stars at $U$ satisfy the point, pair-sum and total-sum exclusions of that identity. These hold by finite exclusions, choosing $t$ first, then $s$.
- $V,W_a,W_b,\{t,c\},\{s,c\}$ avoid $D\cup O$. For the fibres this follows from [PAIR-LINK §5](PAIR-LINK.md#5-moving-away-from-bad-vertices). In coordinates centering $U$, a pencil through a completion of $U$ gives an odd vertex $g$. Removing the point $r$ from its fibre gives the even vertex $g-e_r$ for generic $r$. This is translation along the axis $-r$. Apply this first to $P$, then to the two pencils determined after choosing $t$.
- Both $t,s$ are clean on $\{a,c\}$ and $\{b,c\}$. Both $a+s+c-p,b+s+c-p$ are clean on $U$.

Consequently every switch in the three triangles avoids $D$. Its residual pairs are $U$, the corresponding companion, and one pair from the second rows of the star.

For equivariance take finite averages. Choose $\tau$ on a representative of each orbit of pencils and average its translates by the stabilizer with equal positive weights. Transport this distribution to the orbit. A translation preserving a base-point-free cubic pencil preserves its degree-three bundle and hence is killed by three. Allowing inversion still gives a finite stabilizer. Do the same for $s$ at each orbit of $U$, whose stabilizer is finite by its support. Use product averages in (1). All exclusions may be imposed for every transported choice at once since the input list and these stabilizers are finite. The formulas for $t$ and the companions commute with translations and reflections. Thus the averaged operations used below respect the signed quotients.

Sum (1) with the coefficients of $\ell$. Two cancellations occur.

1. The terms $B_V(a,b;c)$ in the first stars sum to zero after $j$. They arise from $dj\ell$ by adjoining as first row the fibre at $\tau$ marked there, using only $P$ to choose the distribution. This row is distinct from the retained one by the star conditions.
2. In the last line the terms
   $$
       (U,\{b,c\};p-s)-(U,\{a,c\};p-s)
   $$
   sum to zero by $n\ell=0$, since their parameter depends only on $U$.

What remains has at most one old residual pair on each marked row of $C$, and every such occurrence is clean. Indeed the remaining terms on the last line have second residual pair $\{s,c\}$ and first mark $x+s+c-p$. In the stars any remaining old second residual pair $\{x,c\}$ has mark $t$ or $s$. All the first residual pairs in those stars are new.

## 3. Removing the isolated occurrences

The resulting error $w'=\rho h'$ still comes from a finite switch sum. Fix an old class and a representative $U$. In the link of $U$, distinguish each occurrence of this class with its permutation sign, both in $h'$ and in $w'$. By [PAIR-LINK §§2,6](PAIR-LINK.md#2-the-graph-and-the-good-cubes) the resulting edge chain $f$ of $w'$ bounds a finite sum $A$ of good squares. This uses all occurrences in $h'$, even if two or three occur in one switch. Average with signs over the finite stabilizer before working in centered coordinates so the boundary equation holds literally.

Restrict good vertices further by excluding even pairs in $D\cup O$ and odd vertices whose sum is not clean on $U$. The latter sum is precisely the mark on $U$ in these coordinates. All edges of $f$ already satisfy the restrictions. Translate $A$ along a fresh axis $z$ as in [PAIR-LINK §5](PAIR-LINK.md#5-moving-away-from-bad-vertices). One translation suffices because the even origin is absent, the new even vertices can avoid the listed classes, and new odd sums shift from old even sums by $z$, missing the finitely many forbidden points. Avoid all axes up to sign. If $T_z$ denotes translation and $P_z$ prepends the axis, then

$$
                 \partial(T_z A-P_z f)= f .
$$

All squares here satisfy the restrictions, including the prisms since both endpoint chains do.

Each such square gives a switch with residual pairs $U=\{a,c\},V,W$ and two distinct clean marks $x,y$ on $U$. Place the $U$ row last. The companion triangle changing that row, with entries $x,a,y$ and fixed $c$, contains this switch up to sign. Indeed at the first triple the choice $x$ is replaced by $y$. The other two edges of the triangle have residual pairs $V,W$ and respectively $\{x,c\},\{y,c\}$. This works also for $a=c$. The two original completions supply the required disjointness and pair-sum exclusions except possibly for $x+y$ versus $s(V)$. Here $x+y=s(V)+s(W)-s(U)\ne s(V)$ by distinct sums, and the total of the four positions is $s(V)+s(W)$.

Thus only the original switch of each triangle touches any old class. Subtract the triangles with the square coefficients to cancel $f$ exactly. Since each old occurrence in $w'$ is unique on its row, forgetting the distinction recovers that part with factor one. Doing this for all old classes proves the finite moving theorem.

**Size for one finite list.** If $h$ has $H$ terms and $w$ has $m$ terms, put $M=3\cdot18\cdot4\cdot776m$. Then at most

$$
                    M+60(H+3M)
$$

companion triangles suffice, independently of the size of the forbidden list. Indeed the [count for the splitting](MARKED-PAIRS.md#6-the-resulting-test) is still at most $776m$ changes since restricting the available markings only reduces their number. Each averaged (1) uses at most $3\cdot18\cdot4$ triangles. The pencil stabilizer has size at most $2|E[3]|=18$ and the pair stabilizer at most four, since the image of one support point and the linear sign determine an element. Thus $h'$ has at most $H+3M$ terms. Distinguishing at most three occurrences and averaging gives at most $12(H+3M)$ squares across all the $A$. Their boundaries have at most four times as many edges, giving the factor $60$ after translation and prism correction. All auxiliary points can be found by enumeration outside finite exclusions. The bound counts terms, irrespective of how long the searches take.

## 4. All equations with locally finite sums

Let $S_{\rm lf}$ and $\mathcal P_{\rm lf}$ consist of formal signed sums of switches and oriented pentads, respectively, in which **each pair class occurs in only finitely many nonzero terms**. Denote the finite subspaces by $S,\mathcal P$. The maps $\theta$ to switches, $\rho$ to marked pairs and $\delta$ to complete triples make sense coefficientwise. Every retained residual pair comes from an input term, and every fixed complete row has only finitely many choices of residual pair. The same observation permits the subsequent deletion of one complete fibre.

**Theorem.** For every $b\in K=\ker\partial\cap\operatorname{im}\delta$ there are
$h_\infty\in S_{\rm lf}$ and $z_\infty\in\mathcal P_{\rm lf}$ with

$$
 \delta h_\infty=b,\qquad \rho h_\infty=0,\qquad
 \theta z_\infty=h_\infty.
$$

Start with any finite lift $h$ of $b$. Enumerate the countably many pair classes. At each step use the finite moving theorem with the current class in $O$ and all earlier ones in $D$. Every correction after processing a class avoids that class termwise. Thus the original lift plus all corrections gives the required locally finite $h_\infty$. The equations hold coefficientwise because each coefficient stabilizes after finitely many steps.

Now apply [PAIR-LINK §7](PAIR-LINK.md#7-eliminating-a-finite-list-of-pair-classes) successively to the same enumeration, subtracting quartic lifts from $h_\infty$. Two details justify this use.

- At a given step only finitely many switches touch the current class. Regard just this class as old. The three-old, two-old and one-old steps involve only this finite portion and the finitely many added terms. The closedness used in the two-old and one-old steps is required only on rows touching the old class. These equations hold since the entire current sum is $\rho$-closed, and untouched terms have no such rows.
- Every pentad added avoids all earlier classes. In the first two steps require the new even vertices to avoid those classes too, a finite extra exclusion by [PAIR-LINK §5](PAIR-LINK.md#5-moving-away-from-bad-vertices). In the one-old step impose the same additional exclusions on the link filling. Each pentad consists of the distinguished pair and the four even vertices.

Hence the subtracted pentads form a locally finite $z_\infty$. The remainder vanishes coefficientwise since every switch has a pair class. This proves the theorem.

## 5. The remaining support condition

Write $F_{\rm lf}=\delta\theta$ on $\mathcal P_{\rm lf}$ and put

$$
 \mathcal E=\{z\in\mathcal P_{\rm lf}: F_{\rm lf}z
                      \text{ has finite support}\}.
$$

Then the map induced by $F_{\rm lf}$ gives

$$
 \mathcal E/(\mathcal P+\ker F_{\rm lf})\ \simeq\ K/R_5 .
$$

Indeed $F_{\rm lf}z$ is closed by $q\rho=\partial\delta$ and $\rho\theta=0$. When finite it belongs to $\operatorname{im}\delta$ on finite sums. To see this keep just the switches of $\theta z$ on the finitely many [switch orbits](QUARTIC-SWITCH.md#5-an-explicit-projection-on-triples) meeting that output. Each orbit is finite, and both ends of a switch are in the same orbit. Section 4 now gives surjectivity. A finite quartic output in $R_5$ has a finite preimage by definition, giving the stated kernel by subtraction. Likewise replacing $\mathcal P_{\rm lf},\mathcal P,F_{\rm lf}$ by $\ker(\rho|_{S_{\rm lf}}),\ker(\rho|_S),\delta$ computes $K/\delta(\ker(\rho|_S))$, the first obstruction.

The argument leaves open whether every such locally finite preimage with finite output can be made finite by adding a locally finite element of the corresponding kernel. Removing each individual class after finitely many moves gives no common last step. Only finite relations may be used for the elliptic vanishing problem.

## 6. A second finite reduction by reflection

The following reduction constrains the labels of each star separately. It can start directly from [MARKED-PAIRS §6](MARKED-PAIRS.md#6-the-resulting-test). It does not impose the optional forbidden list of §§1–3.

Use any rational vector grading of the elliptic group as in [BALANCED §1](BALANCED.md#1-integral-grades), scaled so the initial star labels and the sums of their first divisors have integral grades. For a star with four entries $z_1,z_2,z_3,z_4$ (last one the centre) write $p=s(U)$ and $v=s(V)=\sum z_i-p$ for its companion sums, requiring $p\ne v$ as actual points. From here on use the letters for their grades. Define
$$
     x_i=z_i-p/2,\qquad x'_i=z_i-v/2=x_i-\tfrac12\sum_j x_j,
     \qquad B=4\sum_i\|x_i\|^2 .
$$
Changing companions reflects the four positions in their sum-zero hyperplane. In particular $B$ is a nonnegative integer unchanged by this move, by simultaneous translation or by inversion. Call a position minimal on its side if every coordinate has absolute value at most $1/2$. This gives exactly the vectors of least norm in the common coset of the integer lattice for that side.

**Reduction.** Modulo companion differences every star is a finite sum of stars with both of the following properties.

- Some arm $i\in\{1,2,3\}$ is minimal on the $U$ side.
- Some arm $j\in\{1,2,3\}$ is minimal on the $V$ side.

If either fails, choose the failing side by the companion identity. Cone the three arms at a fresh point whose centered grade is minimal on that side. The three resulting stars have the same centre. Each replaces one nonminimal arm, so each has strictly smaller $B$. The point can avoid the finitely many forbidden labels, pair sums and totals by torsion shifts. The new companion sums are integral by their formula. Thus the reduction terminates, and all companion changes give explicit three-switch corrections. The identities preserve the requirement that the combined error is in $\operatorname{im}\rho$ whenever the starting sum was.

For survivors there are two cases, with bounds in each coordinate. If $i=j$, then $|p-v|\le2$ and $|2z_i-p|\le1$. If $i\ne j$ and $k,l$ are the remaining positions, then
$$
              |2z_i-p|\le1,\qquad |z_j+z_i-z_k-z_l|\le2.
$$
Indeed $x_j+x_i-x_k-x_l=2(x'_j+x_i)$. In the second case, if each minimal position is unique among **all four** positions on its side, there is only one possible generator up to sign and lower terms for this fixed set of labelled data. To see it, form the four stars by taking each position in turn as centre and keeping the other positions in order. Their alternating sum with signs $(-1)^{i-1}$ on centre $i$ is zero by grouping the three $B_U$ terms on each omitted triple and applying their cyclic identity. The two choices of minimal centre reduce to lower terms by the cone rule. The other two therefore agree up to sign modulo lower terms. This argument also allows coincidences using the multiset convention.

**Why sums matter.** It is false that each individual star is a companion difference or even a sum of them. Take four labels independent in the rationalized elliptic group and a pair $U$ with two further independent labels, available by [the infinite rank argument](PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift). All exclusions hold. By §1 the marked single deletion of its star has three differences of choices on the triples of labels containing the centre. Different triples cannot agree up to translation and inversion, since their pairwise differences up to sign recover the three indices by independence. Within one triple the only identification is the identity. A nontrivial translation stabilizer would give a torsion difference and a reflection would force a midpoint or torsion difference. Thus this deletion is nonzero. Every companion difference has zero deletion. Actual errors satisfy that extra cancellation, and the two minimality conditions alone do not exploit it.
