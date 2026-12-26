# Four choices for the extra defect-four boundaries

26 December 2026 · Research proof for review · [Quartic relation](QUARTIC-SWITCH.md#3-signs-and-the-projected-boundary) · [Higher boundaries](FIFTH-DEFECT.md#4-which-extra-relations-this-tests) · [Remaining quotient](CLOSURE.md#2-what-would-close-the-elliptic-case)

Use the signed rational complex of an elliptic curve over $\overline{\mathbb Q}$, with translation coinvariants and odd inversion. Use $K,R_5,R_{\le4},R$ as in [FIFTH-DEFECT §4](FIFTH-DEFECT.md#4-which-extra-relations-this-tests). For a cycle $z$ in degree four of $D_3$ let $b(z)$ be its [complete-fibre triple vector](SWITCHES.md#1-two-ends-of-each-incidence).

**Result.** Each defect-four four-cell $F$ has eight even corners, grouped into four opposite pairs. Each pair $i$ gives a five-cell $H_i(F)$ with
$$
                        dH_i(F)=-F\pmod{D_3}.
$$
Choose any one pair $0$ as reference. Then
$$
 R_{\le4}= R_5+
 \operatorname{span}_{F,\ i\ne 0}
      b\big(d(H_i(F)-H_0(F))\big).                                \tag{1}
$$
It suffices to take one ordered representative of each orbit of underlying four-cells, **including** those killed by signs. Thus beyond the five-term quartics, at most three vectors per orbit suffice in defect at most four. Section 6 gives an exact presentation before projecting these differences to $K/R_5$. We do not know whether any of them survive that projection.

## 1. The four choices

A corner is even when its bundle has even degree. In a cell of defect equal to the number of marks, at any even corner the bundle is semistable. A maximal line there has degree half the bundle degree and meets none of its marked flags. Such lines exist by [FIFTH-DEFECT §1](FIFTH-DEFECT.md#1-opposite-even-corners). Reversing all four marks interchanges the corners of a pair.

Choose maximal lines at two opposite even corners of $F$. At one corner, after twisting, the data are
$$
      0\longrightarrow L=\mathcal O\longrightarrow D
       \longrightarrow A\longrightarrow0,\qquad \deg A=4 ,
$$
with all flags on $L$, and a maximal line $M$ of degree two in $D$. Here $L$ comes from the opposite corner by reversing all four marks. Reversing four marks has positive sign. The lines meet in a divisor of degree two off the old marks. Prepend any point $u$ in its support with their common flag. Call this five-cell a cap. Keep the sign of the presentation of $F$.

It has defect four, since adding a flag cannot lower any line's defect. Modification at the new mark lowers the defect using $L$, as do modifications at old marks. Deleting any old mark lowers it using $M$. This gives the asserted differential, as in [DESCENT §1](DESCENT.md#1-every-four-cycle-reduces-to-defect-at-most-three). We prove that all caps for this *one* opposite pair give the same answer in (1). The proof needs the degenerate cases of the quartic relation.

## 2. Two distinct maximal lines meeting marked flags

Take an aligned presentation of a defect-four five-cell as above, with $\deg D=4$. The bundle must be semistable. Indeed a line of degree at least three has defect at most $4-6+5=3$. Any maximal line meets at most one marked flag.

**Claim.** If two distinct maximal lines each meet a marked flag, the entire boundary lies in $D_3$ and its vector belongs to $R_5$.

The two lines split $D=P\oplus Q$ by the degree of their determinant. Their flags are distinct everywhere, so they meet two different marks. Deleting any mark lowers the defect using at least one of these two lines. All modifications lower it using $L$.

We project the boundary to lists of four complete fibres and take alternating deletion. A face with two distinct minimizing lines of defect three cannot contribute to this projection by [SWITCHES §1](SWITCHES.md#1-two-ends-of-each-incidence). Neither can an aligned evaluation cell. If $P\simeq Q$, every flag lies on a maximal line, by the constant lines after twisting to a trivial bundle. All five lines at the flags are distinct. Every deletion thus has several lines of defect three. Every modification retains a degree-two subline, giving evaluation in degree three. Indeed the lift of this line kills the restriction of the extension to sections vanishing at a point. The modified extension cannot split since $D$ has no degree-three subline. This proves the claim in this case.

Suppose $P\not\simeq Q$. These are the only maximal lines. The two components of $L$ have disjoint degree-two zero divisors $U,V$, respectively. Both components are nonzero by saturation. Order the marks $u,v,a,b,c$ with $u\in U$, $v\in V$. Write $p=s(U),q=s(V)$ for group sums. Thus $u$ meets $Q$, $v$ meets $P$, and the extra marks miss both. Modifying at $u$ or $v$ gives evaluation as before. Deleting an extra mark leaves two lines of defect three.

If a degree-one subline passes through $a,b,c$, it has defect four. On deleting $u$ or $v$ it gives a second line of defect three. On modifying an extra mark it again gives a second such line, since it is aligned at that mark. Thus the whole projection is zero. Otherwise the line condition of [QUARTIC-SWITCH §1](QUARTIC-SWITCH.md#1-data-for-the-five-cube) holds. If no two extra marks sum to $p$ or $q$, that theorem gives the five-term quartic.

**A forbidden pair sum.** By symmetry suppose $a+b=p$. Use $F_t$ for the pencil after modification at $t\in\{a,b,c\}$ and write
$$
    A'=F_b(c)-[c],\qquad B'=F_a(c)-[c],\qquad W=F_a(b)-[b]=V .
$$
The last equality follows from the fibre $V+[p-a]$. As in [QUARTIC-SWITCH §1](QUARTIC-SWITCH.md#1-data-for-the-five-cube), the residual pairs are unchanged on interchanging the two modification points. The pencils remain base-point-free since neither maximal line meets any extra mark.

Modifying at $a$ or $b$ gives a repeated fibre through $v$ and the other mark of the pair. Deleting $u$ gives a repeated fibre through $v$ and $c$, since after orienting along $P$ the fibre is $V+[a+b+c-p]$. For the two remaining faces put
$$
 G_U=U+[q-c],\quad G_V=V+[p-c],\quad
 G_a=B'+[a],\quad G_b=A'+[b].
$$
Modification at $c$ gives $[G_U,G_V,G_a,G_b]$. Deleting $v$, reorienting along $Q$ and reflecting by $j_p$ gives $[G_U,G_b,G_a,G_V]$.

To check the latter formulas one uses only the fibre computation in [QUARTIC-SWITCH §2](QUARTIC-SWITCH.md#2-five-lists-of-four-fibres), before its distinctness test. Indeed $D^{abc}$ is stable because the summands lose all three marks and no degree-one line meets all three. For two extra marks, a lifted degree-one line in their double modification saturates in $D$ in degree one, since a summand would lose both marks. It misses the third by the line condition. Thus the computed reflected fibres at $a,b,c$ are $A'+[p-a],B'+[p-b],W+[p-c]$, also when some coincide. The first fibre is $U+[p+q-a-b-c]$.

In the cubical boundary the signs of modification at $c$ and deletion of $v$ are both positive. Three reversals and odd reflection together preserve the sign. The two lists have opposite permutation signs or both vanish. This proves the claim even with further forbidden sums and repeated roots.

## 3. Independence within a corner pair

Fix $L$ and vary $M$ or the common point used in the cap. Equal points give identical caps. For two distinct points $u,u'$ prepend both, in that order, to $F$ along $L$. This six-cell is simple because its old flags already force scalars. It has defect four by $L$ and the old four-cell. All its modifications have defect at most three. Its first two deletions give the difference of the caps. For each old deletion we have the following alternatives.

- If the same maximal line was used twice, it hits both new marks and has defect three after the old deletion.
- Otherwise two distinct maximal lines meet marked flags. A surviving face of defect four has boundary in $D_3$ with vector in $R_5$ by §2.

Apply $d^2=0$. Five-cells in $D_3$ give zero vector on taking their boundary. Indeed in an aligned cubic pencil their four-fibre projection is ordinary alternating deletion up to sign, with repeated fibres counted as zero, and a second deletion gives zero. Evaluation contributes nothing. It follows that the boundary of the difference of caps gives a vector in $R_5$.

To vary $L$ with $M$ fixed, reverse all four old marks. The two corners interchange and the new point and common flag are unchanged. The sign is positive. Now use the argument just given. This proves independence for arbitrary choices at both ends of a fixed pair. It includes a corner with only one maximal line, even when the intersection has just one point in its support.

## 4. Exhaustion of the five-cells

Take a five-cell of defect four. Align it along a minimizing line $L$ as in [DEFECT §1](DEFECT.md#1-defect-and-a-distinguished-orientation). This gives a semistable $D$ of degree four as in §2. If no maximal line meets a flag, prepend a point where any maximal line meets $L$, with the common flag. It exists off all marks. The six-cell is again simple and of defect four. Its boundary replaces our five-cell, modulo $D_3$ and six-boundaries, by at most five aligned five-cells each having a maximal line through a flag. Indeed all modified terms lower the defect using $L$. The old deletions keep the added mark. The case of two or more such maximal lines was settled in §2.

Suppose exactly one maximal line $M$ meets a flag, at $u$. Delete $u$ to give $F$. If $F$ has defect four, our original cell is a cap up to the ordering sign. If all lines on $F$ have defect at least four then it is simple by the nonsimplicity test in [FIFTH-DEFECT §1](FIFTH-DEFECT.md#1-opposite-even-corners), so this case includes every such $F$.

In the remaining case some line $N$ has defect at most three on $F$. It has degree one and meets exactly three of its four flags. Indeed a maximal line meets none there, and a line of nonpositive degree cannot have defect below four. A fourth hit by $N$ anywhere on the original cell would give defect at most three there. Write $a,b,c$ for the three hits and $d$ for the other mark of $F$.

Reorient the five-cell along $M$ by reversing $a,b,c,d$. The new distinguished line has degree $-2$, so twist up by degree two to normalize. The old $L$ survives all four modifications and $N$ loses just $d$. Both therefore become distinct degree-two sublines. The first hits $u$ and the second hits the new flag at $d$ because it was transverse there before reversal. This is precisely §2 in the new orientation. This argument also treats the original bundle being a nonsplit extension of a degree-two line by itself.

## 5. Collecting the coefficients

Let $Y$ have defect at most four with $dY\in D_3$. The reductions in §4 change $Y$ only by six-boundaries or by five-cells whose boundaries are in $D_3$ with vectors in $R_5$. By §3 it remains to collect four caps over each ordered representative $F$, transporting signs from the original terms. If $F$ survives the signed quotient, the sum of its cap coefficients must be zero by the defect-four part of $dY$. This gives exactly differences as in (1).

If $F$ is killed by a sign, there is an identification carrying it to itself with sign $-1$. Apply that same identification to each cap, carrying the new point along. Permutations and reversals of old positions have the same sign on the cap. The identification permutes the four corner pairs. Thus modulo the choices of §3 each cap is the negative of another, possibly itself. Its boundary vector is half the vector of their difference modulo $R_5$. Here the transported caps individually have boundary in $D_3$ in the quotient. This proves the forward inclusion of (1). The reverse inclusion holds since the cap differences have boundary in $D_3$.

## 6. An exact presentation before projection

Let $B=D_4/D_3$ in the signed quotient. In $B_5$ let $Z_0$ be generated by five-cells all of whose geometric faces drop to $D_3$ or are nonsimple. Test this before imposing signs or other identifications. Their classes in $H_5(B)$ map into $R_5$. Indeed the proof in §4 applies. In the case of no maximal line through a flag, its six-cell construction yields only five-cells whose new mark meets a maximal line and whose deletion of that mark gives an old face of lower defect. These have all their faces in $D_3$ by the remaining cases of §4.

Let $P$ be the space of four-cells of defect four with an **unordered pair of opposite even corners** specified. Impose all signed identifications carrying the specified pair along. Write $\epsilon:P\to B_4$ for forgetting this choice. We give a presentation
$$
       H_5(B)/\operatorname{im} Z_0
         \ \simeq\ (\ker\epsilon)/J
         \ \twoheadrightarrow\ R_{\le4}/R_5 .                      \tag{2}
$$
Here the first map takes a relative cycle to its cap coefficients. We specify $J$ as follows.

For a five-cell $Q$ of defect four, order its marks and orient it along a minimizing line $L$. In this chart form
$$
              T_L(Q)=\sum_{j=1}^5(-1)^{j-1}(f_jQ,i_L)
                    \quad\text{in }P.                              \tag{3}
$$
Keep just deletions $f_jQ$ of defect four. The pair $i_L$ consists of the current corner of this face and its opposite. Their degrees are even since the chart was normalized to degree four. Include the overall sign relating the chart to $Q$.

Whenever a second minimizing line $N$ changes the orientation at **two** marks, put $T_L(Q)-T_N(Q)$ in the generating list for $J$. It has at most three differences of corner choices. Indeed only deletions of the three common aligned marks can survive. At either changed mark, forgetting in one orientation lowers the defect using the other line. In terms of the aligned bundle of degree four, $N$ is exactly a degree-one subline meeting three flags. The two reversals have positive sign. In particular these relations can be formed from the ordinary alternating deletion on the three common marks.

**Proof of (2).** For any minimizing line $N$ the number of transverse marks in the $L$ chart equals twice $\deg N$ by its defect. This leaves only zero, two or four changes. Zero gives identical corner choices. In case of four changes only deletion of the one common mark can survive. On this face the corners are opposite and define the same pair. Thus (3) is independent of the minimizing line modulo $J$. It respects all signed identifications and $\epsilon T_L(Q)=-dQ$ in $B_4$, giving $J\subseteq\ker\epsilon$.

The resulting map $B_5\to P/J$ kills $Z_0$ and all six-boundaries in $B$. Indeed align any six-cell of defect four along one minimizing line. Its modified faces have lower defect. On every surviving deletion use the same aligned chart in (3). The two orders of deleting any two marks give the same corner pair with opposite signs. A final face of defect four has both intermediate faces of defect four, since faces cannot increase defect. Those intermediate deletions are simple by [DEFECT §1](DEFECT.md#1-defect-and-a-distinguished-orientation), since five marks exceed the aligned degree.

Conversely send a decorated four-cell to any of its caps in
$$
                         B_5/(Z_0+dB_6).
$$
The choice at its two corners is immaterial by §3. In that six-cell argument each additional five-face is already zero in $B_5$ or belongs to $Z_0$, and the six-cell has defect four. Hence this assignment respects signed identifications of decorated cells. Applied to (3) it gives back $Q$ in this quotient. To see it with a fixed chart, if a maximal line meets a flag, all deletions except possibly that flag drop out. Either $Q\in Z_0$ or it is already the cap with precisely the indicated sign. If no maximal line meets a flag, prepend a common point as in §4. The boundary of this six-cell is $-Q$ plus the caps in (3), modulo $Z_0$ and $D_3$. In fact each old deletion with $f_jQ$ of lower defect has all faces of lower defect, using the newly hit maximal line on deleting any other old mark. This proves the assertion for every chart and shows that $J$ maps to zero.

Finally the image of a cap under (3) is the original decorated four-cell. The two maps are inverse. Taking the kernel of the relative differential, which corresponds to $-\epsilon$, gives the isomorphism in (2). Its last arrow is induced by taking the vector of the full boundary. This arrow is onto by definition of $R_{\le4}$, and $Z_0$ maps into $R_5$ as above. It may have a further kernel.

## 7. Computing a cap with eight lists

The vectors in (1) can be computed without handling any of their lower corrections. Use the chart of §1, let $U$ be the intersection divisor of $L$ and $M$, let $p=s(U)$, and let $q$ denote the group sum of $M$. The quotient $D/M$ is $\mathcal O(U)$ by the inclusion of $L$, so $\det D$ has sum $p+q$. Write $t$ for any one of the four marks and $y,z,w$ for the other three, in inherited order.

The modification $D^t$ is stable of degree three. Indeed no maximal line passes through $t$. Write $F_t$ for its cubic pencil and $R_{ty}=F_t(y)-[y]$ for the residual pair. This pair is symmetric in its indices by the commuting double modifications and restriction of the extension functional. For a list of four fibres use brackets as in [QUARTIC-SWITCH](QUARTIC-SWITCH.md), setting the list to zero for a repeated fibre. Put
$$
\begin{aligned}
 A_t={}&[U+[q-t],\ R_{ty}+[y],\ R_{tz}+[z],\ R_{tw}+[w]],\\
 B_t={}&[U+[p+q-y-z-w],\ R_{zw}+[p-y],\ R_{yw}+[p-z],\ R_{yz}+[p-w]] .
\end{aligned}
$$
Then the four-fibre projection of $dH_i(F)+F$ is
$$
                 f_i(F)=\sum_{j=1}^4(-1)^j(A_{x_j}-B_{x_j}),      \tag{4}
$$
with the overall sign of the presentation of $F$. Thus the vector in (1) is $\partial(f_i(F)-f_0(F))$. Only the difference is claimed to give an element of $K$.

**Verification.** Use the cap at $u\in U$. Modification at $u$ retains $M$ and gives evaluation. Modification at $t$ gives $A_t$ because $M(-t)$ lifts with intersection divisor $U$ against $L$. For deletion of $t$, orient along $M$ by reversing $y,z,w$. The resulting $D^{yzw}$ is stable of degree one. Indeed every maximal line loses three marks. A degree-one line surviving all three would have defect at most three already on $F$. Twist by $M^{-1}(y+z+w)$ to normalize. The old $L$ gives the fibre $U+[y+z+w-q]$ at $u$.

For the fibre at $y$, write $R_{zw}=[r]+[r']$. The [degree-two extension](DEFECT.md#2-defects-one-and-two) in $D^{zw}$ supplies a degree-one lift of sum $r$. Its saturation in $D$ has degree one since a maximal line would lose both marks. The lift misses $y$, again by the defect of $F$. It loses $y$ on reversal and meets the new flag there. After normalization its sum is
$$
                        r+z+w-q=p-r'.
$$
The other residual point at $y$ is $p-r$ by the new determinant sum $p-q+y+z+w$. Applying this at all three marks and reflecting by $j_p$ gives $B_t$. This works for $p=q$ and for a double residual root. The three reversals and reflection cancel in sign. Since $x_j$ is in position $j+1$ of the cap, this proves (4).

Combined with [FIFTH-DEFECT (3)](FIFTH-DEFECT.md#4-which-extra-relations-this-tests), formula (1) gives a spanning family for $R$ using quartics, differences between opposite-pair choices and the surviving defect-five components. To use it for vanishing still requires a generation argument for arbitrary inputs in $K$. No equality between these successive boundary spaces is asserted.
