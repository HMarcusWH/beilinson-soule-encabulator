# Exactly which order-six families contribute to the five-column test

28 December 2026 · Research proof for review · [Block kernel](GRID-BLOCKS.md) · [Five-column obstruction](FIVE-SYMBOLS.md) · [Terminal differential](TERMINAL-DIFFERENTIAL.md) · [Replay](terminal_grids.py)

Use the signed elliptic setting of [the one-label calculation](FIVE-SYMBOLS.md), over the general extension, before the optional order-five subtraction. Use the extra generality in [the order-six preparation](GRID-BLOCKS.md#7-use-on-prescribed-classes). Coefficients are rational.

At all order-five determinants together let $Q$ be the space of five-column projective arrays modulo the **sum** of deficient arrays and $\ker\delta$. Take the kernel on the full array chains. Equivalently compare $\delta$ of actual representatives modulo $\delta$ of deficient arrays. These operations are blockwise in the determinant. Write $T(z)$ for the class of [the signed sum of bases](FIVE-SYMBOLS.md#3-what-the-thirty-terms-measure) in $Q$.

**Theorem.** For the prescribed class the remaining test is
$$
                        T(z)\in \operatorname{span}_Q
                  \{D_6(f,V): (f,V)\text{ general}\}.               \tag{1}
$$
Here $D_6$ is [the thirty-term differential on arrays](TERMINAL-DIFFERENTIAL.md#1-generators-and-signs), applied to actual generators. For necessity use every sufficiently large twist and every preparation as above. For sufficiency one witness suffices. All the exterior determinants in (1) count. More precisely, for the full order-six kernel on the even part for complementation, the only family needed for its image in $Q$ is the twenty-grid family with that sign. Its image is the negative of $D_6$ with the corresponding dual projection. The odd curve sign can be taken as well.

[The flag equations](TERMINAL-FLAGS.md) give an exact way to check (1) on any finite candidate list of general generators. They require no search for the deficient correction.

The comparison starts from the actual grid target. It does not assume that two terminal representatives chosen by different procedures agree. **Open.** Prove (1) for every prescribed class. The theorem supplies neither a general expression by these generators nor a termination bound for the search.

## 1. Working in the smaller quotient

Write $P_g$ for marking $g$ and erasing leading coefficients at order five. On any sum of the [nine- and thirty-term families](FIVE-SYMBOLS.md#2-a-decomposition-at-each-label), $T$ in $Q$ is well defined by their signed formulas. In fact for each marked part $w$ use any strict right lift $Rb=w$. Then
$$
                           \delta T=-\eta(Lb)
             \pmod{\delta(\text{deficient five-column arrays})}.      \tag{2}
$$
Every local comparison in [the proof](FIVE-SYMBOLS.md#1-why-the-one-label-data-suffice) uses precisely these relations. The four exterior factors in a formal cone span at most three dimensions. In a triangle the three last entries span at most two. In the basis calculation $\eta(S_1)$ is deficient. No evaluations at higher poles are needed for (2). The map also applies whenever the strict marked part is closed in both directions and its concatenation bounds, by the decomposition theorem. These conditions hold for the grade-five part of any mixed boundary of height at most five with general terms there.

In particular, suppose $dB$ agrees through height five with a target $z$ of height at most five, where $B$ has height at most five with general terms at five. For the order-five block, (2) gives
$$
                  \delta T(z)\equiv (R_4 c\Gamma B)_5.               \tag{3}
$$
The subscript on the right selects the order-five blocks. This follows by using $P_g B$ as right lift. The assertion is local to those blocks, with no hypothesis on the lower terms of $B$.

## 2. Why all corrected ties give zero in this quotient

Let $U$ be the triangular inverse of a kernel generator in a block with **several** highest labels. In particular $A_6 U=0$ and all one-label components of $Z_{3,3}U$ vanish. Use the same triangular change $Z$ of [the splitting](GRID-BLOCKS.md#1-removing-the-coupling-between-highest-determinants) for sizes $(2,3)$ and $(2,4)$ at order six. Its face argument works for each operation separately. In the new coordinates the part of $d$ or $D$ retaining order six keeps exactly the faces preserving the entire highest set.

Put $W=DU$. Its height-six part is a deletion cycle there and still has no one-label components in these coordinates. Choose a general rank-two chain $H$ of length six at order six with
$$
                    (dH)_6=W_6,\qquad
                    (Z_{2,4}H)_{\rm single}=0.                      \tag{4}
$$
Indeed in each nonempty active block of $Z_{2,3}W_6$ this is just a right cone at fixed row data and fixed active columns, using one more free column with zero leading coefficients. Even with no free columns use the augmented cone. The total size increases from five to six. Restore the incidence sign and apply the triangular inverse. These are exactly the [allowable extensions](GRID-BLOCKS.md#2-what-the-blocks-are).

Now $B=W-dH$ has height at most five, with all height-five terms general by the [face theorem](ITERATED-GRIDS.md#2-a-face-that-loses-height), and $dB=dD U$. Use the [residue identities](ELLIPTIC-HEIGHT.md#1-what-must-be-preserved) to obtain
$$
              R_4 c\Gamma B=\delta Y,\qquad Y=R_5 c\Gamma H .
$$
Indeed $\Gamma DU=0$, $\Gamma d=-d\Gamma$, $cd=1-dc$, $R_4\Gamma H=0$ and $R_4 d=-\delta R_5$. Here the last $d$ acts on functions. Crucially **$Y_6=0$ as an array chain**. By [the pair formula](PAIRED-STARS.md#3-a-residue-test-on-the-collected-target), $Y=\delta J_6(H)-J_5(dH)$. Each highest block of $J$ uses only concatenation and ignores the leading coefficients. Both highest terms therefore vanish by (4) and the absence of one-label components for $W_6$.

We verify that $Y_5=0$ in $Q$. Expand the evaluations defining $Y$ on a unit followed by the five functions of a star.

- If no function has order six, every order-five face is deficient by the hyperplane of values of $L_5$ there.
- Otherwise scale the high functions to be monic. At a high face $h$, replace each other high $h'$ by $h'-h$, keeping all lower functions. The resulting descending evaluation starts with $h$. Its other entries are the unit and four single replacements with leading coefficients erased in the chart of $h$. They are admissible and independent on $Z_h$. To see independence, the four second factors span the perpendicular of the two first factors. After multiplying by the fixed first factor the constant could be in this four-space only if the weighted sum of the ratio of the two first factors were zero. This fails for a general pair. The other four functions have order five by generality.
- The high array determines this descending evaluation up to the signed identifications. The five independent columns must span the evaluation hyperplane, so the common scaling into that hyperplane is unique up to scalar because its annihilator has full support. Then the lifts of orders at most five are unique. Thus the descending evaluations cancel **as a sum** since $Y_6=0$.
- To compare their low faces with the original ones, the two contributions at a difference $h'-h$ agree with opposite signs since $h'=h$ in values there. At an original low determinant the required equality is exactly [the subdivision identity (4)](COMPARING-LIFTS.md#4-genus-one-and-the-last-order). It uses deletions and deficient arrays only. The differences are units on the relevant divisors by admissibility of the descending lists. This identity allows a retained constant among the low entries. Deletions vanish in $Q$ since $\delta^2=0$.

This proves the claim on $Y_5$. Equations (2)–(3) now give $T(dD U)=0$ in $Q$. The argument uses all lower blocks of the triangular inverse. It would fail if (4) supplied only a deletion lift without the second equality.

## 3. The second pivot of a strict grid

For a zero-leading grid at order six let $f$ be its pivot. Use the [weighted pairing](STRICT-GRIDS.md#1-the-extension-spaces) there and write $s_{ij}\in L_5$ for the lift of $u_i v_j$ for a row $i$ and column $j$. All $s_{ij}$ have order five. These are the only possible order-five minors because replacements of size at least two have order at most four. Mark $g=s_{ij}$ by exchanging these two slots. In the new chart, with the exchanged slots listed first within each direction, the replacements have the form
$$
       \begin{pmatrix}
          f & s_{ib}\\
          -s_{aj} & (g s_{ab}-s_{aj}s_{ib})/f
       \end{pmatrix}.                                               \tag{5}
$$
This follows by solving for the old pivot slot. The top-left position is the only one of order six. To retain $g$ but lose $f$ a mixed face must therefore omit the distinguished row, the distinguished column or both. Erasing order-five leading coefficients on such a face keeps exactly the products on $Z_g$ of
$$
             u'_0=1,\quad u'_a=-s_{aj}/f,\qquad
             v'_0=f,\quad v'_b=s_{ib}.                              \tag{6}
$$
The distinguished index $0$ here is a fresh symbol preceding the other indices. No retained rectangle uses both distinguished entries. The old $f$ has no zero on $Z_g$.

**Four-grid boundaries.** Fix the three rows and take four columns as in [the kernel proof](GRID-BLOCKS.md#3-basis-sums-and-boundaries). At a given occurrence $i,j$, the remaining columns run over a triangle. Their images $s_{ib}|_{Z_g}$ span a plane. Indeed the map from the original three-dimensional perpendicular space has kernel the line of $v_j$, by injectivity at $Z_f$ and the kernel $kg$ of evaluation on $Z_g$ in $L_5$. In the mixed faces omitting the distinguished row but retaining the distinguished column the triangle boundary cancels. Those omitting the distinguished column give the nine-term family of [the one-label calculation](FIVE-SYMBOLS.md#2-a-decomposition-at-each-label), up to a common sign. For the required generality of the first triple against each pair, delete the original pivot slot $i$ first. This gives a height-five $(3,2)$ list general at its plane by the face theorem. Its marked factors are exactly the required ones. Thus the contribution is zero in $Q$.

**Twelve-grid sums.** For each omitted row in [the twelve-term construction](GRID-BLOCKS.md#5-all-blocks-with-one-highest-label), a $g$ using the extra column gives the same triangle calculation. At a $g$ using one of the original triangle columns, the two choices of the other triangle column have proportional images on $Z_g$. Indeed they differ after scaling by a multiple of the marked column. The remaining factors in (6) agree. The two orientations cancel, including the faces omitting that other column. This proves zero in $Q$. The transposes in both arguments give transposed triangles, also zero by the direct right lift in [§3 of the one-label calculation](FIVE-SYMBOLS.md#3-what-the-thirty-terms-measure).

## 4. Twenty grids give the terminal differential

Take the basis sum $S_3(u,v)$ on six indices, with $v$ a general ordered basis of the factor space at $Z_f$ and $u$ its paired dual. Fix distinct $i,j$ and put $g=s_{ij}$. There are six terms with $i$ a row and $j$ a column. Use (6) on the distinguished index and the other four indices in increasing order.

**Duality at the new determinant.** These five lines on each side form paired dual bases up to scalars. The pairing of $1$ with $f$ on $Z_g$ is nonzero by the simple pole of $f\omega/g$ at infinity. The other entries in its row and column vanish by the order-five evaluation hyperplane. For the remaining entries, residues give
$$
     (u'_a,v'_b)_g
       =-\sum_{Z_g}\operatorname{res}\frac{s_{aj}s_{ib}\omega}{fg}
       = \sum_{Z_f}\operatorname{res}\frac{s_{aj}s_{ib}\omega}{fg}
       =(u_a,v_b)_f .
$$
There is no pole at infinity since the numerator has order at most ten and the denominator order eleven. At the old zeros cancel $s_{ij}=u_i v_j$ in values. This calculation includes the diagonal $a=b$. In particular the basis on the column side is exactly the child $(f,(s_{ib})_{b\ne i,j})$ of [the terminal differential](TERMINAL-DIFFERENTIAL.md#1-generators-and-signs). Its generality as a projective array follows from [child dominance](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set).

**Signs.** Write $A,B$ for the two ordered pairs partitioning the four remaining indices. Move $i,j$ to the start of their own blocks before exchanging them. With original indices numbered from zero the coefficient on the resulting grid is
$$
          -\epsilon_{ij}\operatorname{sgn}(A,B),\qquad
              \epsilon_{ij}=(-1)^{i+j-\mathbf 1_{j>i}}.
$$
Indeed the shuffle before exchange is the sign of $(i,A,j,B)$ and the exchange is one transposition. In the new lists $(0,A)$ and $(0,B)$ the face omitting both distinguished entries gives the summand with missing index $0$ in $L S_3(u',v')$. The faces omitting the distinguished column alone give the terms in that expression with $0$ a retained row. The others give exactly the terms with $0$ a retained column in $R S_2(u',v')=L S_3(u',v')$. The shuffle of $(A,0,B)$ has the same sign as $(0,A,B)$. Count the double omission only once. Thus all thirty terms occur with the common multiplier $-\epsilon_{ij}$.

Let $\Lambda_5$ send a five-column basis to $L S_3$ formed with its paired dual on the row side. Write $P$ for the whole order-five marking and erasure. Summing over ordered pairs gives the chain identity
$$
              P A_5 S_3(u,v)=-\Lambda_5 D_6(f,v).                    \tag{7}
$$
In particular the contribution in $Q$ is $-D_6(f,v)$. Complementation on the original six slots transposes the blocks with factor $(-1)^9$ and reversing the two blocks in the shuffle contributes $(-1)^9$ again. Consequently the even projector averages the two input bases $v,u$ on the right of (7). It produces a Gale-odd mixed output since $*dD=-dD*$. Curve inversion transports the formulas, with any common rescalings absorbed in the projective data.

## 5. Necessity and sufficiency

For necessity use the [full general preimage](GRID-BLOCKS.md#7-use-on-prescribed-classes) of the prepared $z$ if the stable class vanishes. It belongs to the kernel on all order-six rows. Apply the block decomposition, retaining the triangular inverse. Sections 2–4 compute the class of every family on return. This proves (1), even with the two sign projections transported from the source.

For sufficiency a general $D_6$ is zero modulo evaluations and deletions at orders through six. Indeed take the six evaluations with initial entry $f$ and remaining entries $s_{ij}$ for fixed $i$, with deletion sign $(-1)^i$. The faces at $f$ form the deletion of the original six-column array, since multiplication by $u_i$ is a common pointwise scaling. The other faces sum to $-D_6$. The relations defining $Q$ also disappear on applying $\delta$ modulo $\delta\operatorname{im}R_5$. Thus (1) implies [the five-column criterion](FIVE-SYMBOLS.md#3-what-the-thirty-terms-measure) after simultaneous specialization. This implication does not need any unproved exactness of the terminal complex.

It follows that for the signed grid test one can keep **just twenty-grid basis sums** provided the comparison of their order-five outputs is made in $Q$ by (2). The projection is essential. For example even a four-grid boundary can have [240 genuine height-five rows](GRID-BLOCKS.md#6-exact-checks). The problem remaining in (1) couples the thirty output determinants of each $D_6$. An expression working separately at each marked label does not prove (1).

## 6. Exact comparison

Run

~~~sh
python3 -IB roadmap/terminal_grids.py --engine ../Riemann-Encabulator-2
~~~

Use the [six-point elliptic data](STRICT-GRIDS.md#5-exact-descent-at-order-six). The [replay](terminal_grids.py) forms the mixed faces on actual integral minors and erases the leading coefficients separately at every order-five pivot by column operations. It checks consistency of the opposite label at every repeated square. A second calculation constructs the thirty children of $D_6$ and uses the order-four lifts from (5). The four replacement labels at a fixed strict pivot determine the square since their nonzero values at a pivot zero fix their scalings up to row and column units. Both computations agree on all 900 rows with the sign in (7). [RE2](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d6bd63f748196c6728807f4a00d954a2ed86b5ff/verification/check_relative_image.py) reconstructs all thirty coefficients and checks rank thirty including the mixed result. This checks one instance before either involution. It gives no evidence that an arbitrary prescribed sum is a boundary merely because it is a cycle.

The full replay also projects each of the six smaller examples in the [block table](GRID-BLOCKS.md#6-exact-checks) before either sign. In table order the counts of nonzero determinant blocks are $12,12,8,4,0,0$. Each nonzero block has nine rows. The last two examples illustrate literal cancellation. A row count of nine alone would not prove the quotient calculation in §§2–3.
