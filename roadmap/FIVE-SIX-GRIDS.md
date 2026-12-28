# An order-five target and order-six moves for the signed elliptic equation

27 December 2026 · Research proof for review · [Iterated descent](ITERATED-GRIDS.md) · [Global projection](DUAL-CONES.md) · [Exact check](strict_grids.py)

Let $E/\overline{\mathbb Q}$ have origin $O$. Use the [prescribed pure weight-two input in degree four](STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling), the odd representative and rational coefficients. Use $\sigma$ of [the global test](DUAL-CONES.md#1-the-new-test), retaining full-field rows of height at least five with no constant vector on either side. As before a column of the mixed map has thirty signed terms before the two involutions.

**Theorem.** Vanishing of the given class is equivalent to existence of a finite preparation as in §2 and a finite solution of
$$
             \sigma z=\sigma dD U,\qquad
             U\in P_{3,6}\text{ of height at most six},\qquad
             *U=U,\qquad \iota U=-U .                                \tag{1}
$$
The prepared target $z$ has height at most five. One can even require that all contributing grids in $U$ have height **exactly six**. Check (1) on every retained row of heights five and six, including those absent from the target. No higher output is possible. Preparation can use higher orders.

**Independence of preparation.** The substantive necessity statement is stronger than existence of a pair of finite witnesses. Fix the group representative in §2. If its stable class vanishes, then for every sufficiently large twist and **every generic preparation** of §2 the full equality $z=dD U$ holds over a further extension with all grids of height six. Generic preparation is possible independently of vanishing. Conversely even one such full equality over an extension suffices by simultaneous specialization. The test on the ground field allows the weaker projected equality (1).

The existence assertion for **every** prescribed class is open. The theorem restricts the orders in this rank-two system. It does not bound the number of grids, and it does not assert that every low chain equivalent to $z$ by unbounded moves will admit such a solution. Compare the [earlier small window for projective arrays](POLE-WINDOW.md#1-the-test-and-its-quantifiers).

## 1. Removing a high order from a filling

Work first over the transcendental extension of [iterated descent §1](ITERATED-GRIDS.md#1-measuring-generality-at-infinity). Suppose $U$ is even under complementation and $dD U$ has height at most five. Suppose each term of $U$ of height at least seven is general at its plane. We lower all such heights without changing $dD U$.

Take a highest label $f$ of order $b\ge7$. It occurs at most once per term by generality. Move the three pivot slots to the front with their sign. The marked chain $w$ has bidegree $(3,3)$ in the [rectangular complex](DETERMINANT-LINKS.md#1-rectangular-arrays-at-one-determinant), and
$$
                         LRw=0,\qquad Tw=-w,                         \tag{2}
$$
where $T$ is transposition **without** a permutation sign. Indeed only projection of a pivot and deletion outside it can retain $f$. The output is the marked part of $dD U$, which vanishes there. Under complementation the pivot moves to the other three slots, and moving that block back to the front has sign $(-1)^9$. This sign is essential.

Now $Rw$ is a simultaneous cycle in bidegree $(3,2)$. The [concatenation map](DETERMINANT-LINKS.md#2-the-obstruction-and-its-inverse-construction) has
$$
         \delta\eta(w)=\eta(Lw)-\eta(Rw),\qquad
         \eta(Ts)=(-1)^{pq}\operatorname{inv}\eta(s)
                     \quad(s\text{ of bidegree }(p,q)).
$$
The second identity follows since the concatenation uses the **inverse** of the first factor list. On $H_4((k^\times)^{D_f}/k^\times;\mathbb Q)$, with $k$ now the coefficient field of the curve over the extension, inversion acts by $+1$ by the [exterior description](TORUS-CYCLES.md#1-reducing-the-number-of-different-rows-at-one-determinant). Since $TRw=LTw=-Lw$ and $3\cdot2$ is even,
$$
             [\eta(Rw)]=[\eta(Lw)]=-[\eta(Rw)] .
$$
Thus the axis obstruction vanishes rationally.

For clarity, the full sequence of lifts is as follows. Choose $A\in B_{4,2}$ and $B\in B_{5,1}$ with
$$
                         LA=Rw,\qquad LB=RA.
$$
Then $RB$ is a cycle on the first axis, homologous to $\eta(Rw)$ up to sign by the same concatenation identity. Choose $F\in B_{6,0}$ with $LF=RB$. Return by
$$
    R C_3=F,\qquad R C_2=B-LC_3,\qquad R C=A-LC_2 ,
$$
with $C_3,C_2,C$ in $B_{6,1}, B_{5,2}, B_{4,3}$ respectively. Hence $LRC=Rw$. Finally $R(w-LC)=0$, so choose $H\in B_{3,4}$ with $RH=w-LC$. Thus
$$
                              w=LC+RH .                              \tag{3}
$$
The existence and generality arguments for these lifts are precisely the [marked restrictions, extensions and axis replacement](ITERATED-GRIDS.md#4-preserving-generality-throughout-a-pass). The largest size is seven, permitted by $b\ge7$. All fresh minors can have strictly lower order. In particular every new occurrence of a top label other than the marked pivot is inherited from an old face.

Forget the marking. On $C$ the part of $D$ retaining $f$ has sign $+L$. On $H$ the part of $d$ retaining $f$ has sign $(-1)^3R$. Consequently
$$
                     U\ \longleftarrow\ U-(D C-dH)                  \tag{4}
$$
removes $f$ while preserving the mixed output since $dD D=dD d=0$. Reproject to the even part for $*$. This keeps the cleared labels absent since $*$ preserves the label set and the old output was already anti-invariant. Every surviving high term is still general by the [face theorem](ITERATED-GRIDS.md#2-a-face-that-loses-height). Clear the finite set of top labels and descend in $b$. Each face in (4) loses at most one order. Thus if $U$ started only at heights at least six, it ends supported entirely at six. If the desired output is odd for $\iota$ one can restore that sign at the end.

## 2. Preparation and equivalence

Use the [free coloured building model](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves) in rank six for the stabilization of the original class. Denote the representing cycle by $X$. Choose admissible flags and form
$$
                 v^*=*D L_3(X),\qquad
                 P=(1-\iota)(1-*)/4,\qquad
                 P'=(1-\iota)(1+*)/4 .
$$
Here the superscript distinguishes the chosen rank-six representative. The [stable flag calculation](STAR-DUALITY.md#1-stable-maps-on-group-cycles) says that $v^*$ and the original $v$ differ by a mixed boundary. In particular both outgoing differentials vanish and the residue hypothesis is preserved. Choose any finite mixed subtraction with
$$
                           z=P(v^*-dD A),\qquad\operatorname{ht} z\le5.
$$
These are the preparation data. No bounding chain for $X$ is required to produce them. One may use the iterated descent below, or the existence of the [height reduction](ITERATED-GRIDS.md) and the flag comparison. For an enumeration on a fixed input one may keep the underlying $X$ fixed and search over admissible markings, $A$ and $U$ together.

**Generic preparation, defined independently of a solution.** Work over an algebraically closed extension with an infinite supply of transcendentals. At twist $N$ take independent generic coefficients for the flags on the vertex orbits of $X$ as in [the marking argument](ITERATED-GRIDS.md#3-generality-of-the-prescribed-rows). Require the subtraction $A$ to consist of grids of height at least six, each grid above six general at its plane in the sense of [the dimension count](ITERATED-GRIDS.md#1-measuring-generality-at-infinity). Require the displayed height bound for $z$. Such preparations exist for each sufficiently large $N$, by the first line of the size calculation below and [strict iteration](ITERATED-GRIDS.md#4-preserving-generality-throughout-a-pass). No reference to a filling, or to a chain over the stabilizing group other than $X$, enters these requirements.

**Sufficiency.** The difference $v_--z$ is mixed with the specified signs since $P dD=dD P'$. Thus (1) solves the [global projected test](DUAL-CONES.md#1-the-new-test), by adding back the actual mixed difference. This gives vanishing of the given class. In this direction no generality condition on a certificate is needed.

**Necessity.** Suppose the class vanishes. By [stability and localization](FIRST-ORBIT.md#3-sharp-size-and-stabilization) the cycle $X$ bounds in rank six. Work in the free model over the whole building, so a group bounding chain $B$ exists there. Fix this $B$ once. Take the twist threshold large enough for the finite interpolation and jet conditions on $B$ and $X$. For any twist above it and any generic preparation already made on $X$, extend the same flags to the other vertex orbits of $B$ by independent generic coefficients over the preparation data. This can use a further transcendental extension. All the flag coefficients are then jointly general over the ground field. The subtraction $A$ is kept unchanged. By [the flag identity](STAR-DUALITY.md#1-stable-maps-on-group-cycles),
$$
                 d L_3(B)=D L_2(B)+L_3(X),\qquad
                 v^*=dD(*L_3(B)).
$$
Indeed $D L_3(X)=-dD L_3(B)$ and complementation reverses the mixed sign.

Both the starting rows of $v^*$ and the incoming terms $*L_3(B)$ are general at their planes over the extension. Here are the sizes for [the marking argument](ITERATED-GRIDS.md#3-generality-of-the-prescribed-rows).

| Terms before complementation | Ambient rank | Projected columns | Retained columns | Quotient rank |
|---|---:|---:|---:|---:|
| $D L_3(X)$ | 6 | 4 | 4 | 2 |
| $L_3(B)$ | 6 | 3 | 6 | 3 |

In that argument replace the number three of projected columns by the third column of this table, and the number $n$ of retained slots by the fourth. In both cases the projected list is shorter than the ambient rank and the total list longer. Thus the same two lattice bounds follow from the first-coefficient maps. In the exact sequences (4) there use the actual ranks of $S$ and $J$ and one copy in each direct power for each retained column. The finite specialization for the endomorphism equation works for either number of projected columns. The tangent dimension is the length of the retained list times the height minus the product of quotient rank and corank, before the one scalar constraint. This proves generality in both sizes. All initial heights may be taken above six.

For the fixed generic preparation, $P'(*L_3(B)-A)$ is a mixed preimage of $z$ meeting the hypotheses of §1. Apply (4) there to obtain a mixed preimage of height exactly six on every term. Its equality holds before projecting by $\sigma$. Specialize all finite data together [back to the ground field](ITERATED-GRIDS.md#5-returning-to-the-original-input), preserving the indicated pole orders. Use transported choices for inversion, which is defined over the ground field. This gives the ground-field witness. The same specialization works for any full equality over an extension, independently of its construction. We specialize the full equality before taking $\sigma$, so no preservation of the field-generation test under specialization is required. The only use of a stabilized bounding chain was in necessity. The threshold may depend on that chain and the proof gives no effective bound for it.

## 3. Twenty grids with simultaneous exterior cancellation

At any simple $f$ of exact order six take a basis of the six-dimensional space at its zeros and its dual basis under the weighted pairing of [strict descent](STRICT-GRIDS.md#1-the-extension-spaces). Label both by the same ordered set of six indices. For each three-element subset $I$ use the first basis on $I$ for the rows and the dual basis on $I^c$ for the columns, both in increasing order. Give the grid the sign of the concatenation $(I,I^c)$. Use zero leading matrix in the strict lift. All twenty grids are admissible simultaneously on a dense open by [the affine tests](STRICT-GRIDS.md#2-why-the-affine-tests-are-generically-possible). Only the pivot is of order six.

The full order-six part of their mixed sum cancels. Indeed it is $LR$ at $f$. After removing a row and a column, the remaining two row indices and two column indices are disjoint. There are exactly two ways to place the two missing indices. Moving the omitted row to the end of its block and the omitted column to the start of its block introduces the product of the two incidence signs, since the first block has length three. The two concatenations now differ by swapping the middle two indices. The replacement values on the retained indices are identical, giving the same actual square. Apply both output signs. This gives a family of height-five relations with no order-six remainder.

Run

~~~sh
python3 -IB roadmap/strict_grids.py --engine ../Riemann-Encabulator-2
~~~

Use the [same six points and cofactor construction](STRICT-GRIDS.md#5-exact-descent-at-order-six), now on all twenty subsets. The [script](strict_grids.py) computes every triple minor and forms all thirty outputs per grid with the unnormalized signs $1-\iota$ and $1-*$. It checks the following figures.

| Sorted minor orders | Distinct rows | Nonzero after summing |
|---|---:|---:|
| $4,5,5,5,5,6$ | 360 | 0 |
| $4,4,4,5,5,5$ | 960 | 960 |
| $3,4,4,4,4,5$ | 720 | 720 |

All rows survive $\sigma$ by the consecutive orders and the checked span bound of four. The 1,680 target rows have span five and coefficients of absolute value one. The order-six matrix has rank 19 and the full matrix has rank 20. [RE2](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d6bd63f748196c6728807f4a00d954a2ed86b5ff/verification/check_relative_image.py) solves for the predicted coefficients on the entire matrix. Removing **any one** grid makes this solution impossible within the remaining list. This is a constructed mixed boundary, with no claim that an arbitrary prescribed group cycle is assembled this way.

**Update, 28 December 2026.** [The block theorem](GRID-BLOCKS.md) handles shared order-six rows on general grids. [Height-five elimination](TWO-TOPS.md) reduces the number of highest minors. [A one-label test](FIVE-SYMBOLS.md) isolates the remaining obstruction.

**Open.** Establish generation for the prepared targets in (1). In particular one must account for shared order-six rows when a grid has several highest determinants. The twenty-grid family proves cancellation for a common pivot under a specific pairing of representatives. It gives no general decomposition or stopping argument for (1). The [all-weight test](FIRST-ORBIT.md#4-a-universal-test) has additional degrees, curves and characteristics.
