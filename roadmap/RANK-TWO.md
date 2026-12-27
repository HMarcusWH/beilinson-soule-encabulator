# Two markings reduce the universal test to rank-two relations

27 December 2026 · Research proof for review · [Torus comparison](TORUS-CYCLES.md) · [Exact calculation](rank_two.py)

Keep the [first-failure inputs](FIRST-ORBIT.md#4-a-universal-test) with $A=k[C-O]$ over an algebraically closed field, $n\ge 2q\ge4$, $m=n+1$ and rational coefficients. The characteristic and genus are arbitrary. A pure input $x$ is represented by a finite coloured group cycle in rank $m$ whose stabilization is primitive of weight $q$.

**Result.** There is a test with rows given by lists of $m-1$ functions and moves from two-by-two minors of $m+1$ vectors. There are no residue-array comparisons in the resulting matrix. Section 2 constructs the target $K(x)$ without a bounding chain. It is always a sum of the rank-two expressions $\Gamma_m$ of §1 and is a cycle. The test is
$$
                 K(x)\ \in\ \operatorname{im}(\partial\Gamma_{m+1}).   \tag{1}
$$
This means a finite sum in all the rows at once. There is also a bounded version in §4.

- A solution kills the weight-$q$ projection modulo constants under [lower-weight vanishing](FIRST-ORBIT.md#1-removing-constants-at-the-spectrum-level).
- If $x$ stabilizes to zero, the equation has a solution. In particular full rational Beilinson–Soulé vanishing over fields is equivalent to solvability for all the indicated pure inputs.
- For an elliptic curve over $\overline{\mathbb Q}$ in weight two and degree four, vanishing of the given pure class is equivalent to the test with four-function rows and six-vector moves. Section 5 solves a shared family over arbitrary curves. Section 7 proves a sharp minimum for a family outside it. **Open.** We have not proved (1) on every group input, even on elliptic curves.

## 1. Two operations on lists

Let $\mathcal F_l$ have generators ordered lists of $l$ nonzero functions in $A$ up to an independent constant factor on each. Require simple pairwise disjoint affine zero sets. Allow constants. Work with the permutation sign, so a repeated constant gives zero. Use the ordinary alternating boundary $\partial$, with positions starting at zero and incidence $\epsilon(U,i)=(-1)^{\operatorname{pos}_U(i)}$. An entry in a list may be specified by its label. Write $U-i$ for deletion. This complex contracts by adding $1$ at the front. Use $R_{l-1}$ for [projective evaluation](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed) on these lists.

For $l$ vectors $a_i\in A^2$ put $p_{ij}=\det(a_i,a_j)$. Require that for each $i$ the list $(p_{ij})_{j\ne i}$ is admissible in $\mathcal F_{l-1}$. Opposite edges need not have disjoint zeros. Define
$$
                    \Gamma_l(a)=\sum_i(-1)^i [(p_{ij})_{j\ne i}].
$$
The order inside each list is inherited. Changes of frame over $A$ and individual constant factors on vectors have no effect. Permuting the vectors gives the orientation sign. The two identities needed are
$$
         R_{l-2}\Gamma_l=0,\qquad
         \partial\Gamma_l=-\Gamma_{l-1}\partial_{\rm vec}.         \tag{2}
$$
Here $\partial_{\rm vec}$ omits a vector. The second identity pairs the orders of deletion. In the first, the terms at $p_{ij}$ and $p_{ji}$ have opposite signs. On their divisor the remaining lists agree up to a common pointwise scale since
$$
           p_{iu}p_{jv}-p_{iv}p_{ju}=p_{ij}p_{uv}.
$$
Every retained entry is a unit there. Constant determinants contribute zero. Use the first identity where the evaluation size is at least three, the only case needed below.

We also use a way to produce a move without computing a basis of a rank-two module. Given $l$ columns in a free module of rank $l-2$, take for $p_{ij}$ their maximal minor omitting $i,j$, with the complementary signs and skew symmetry. The signs in the entries themselves are immaterial. Suppose all the resulting lists are admissible. At every affine point at least one maximal minor is nonzero, since two incident minors cannot vanish together. Hence the columns give a split surjection. Its kernel is projective of rank two with trivial determinant, thus free over the Dedekind domain $A$. Take the rows of a matrix of its two basis vectors as the $a_i$. Their minors are the indicated complementary minors up to a common unit, by completing the two vectors with lifts of the target basis and expanding the inverse matrix by cofactors. This proves that the construction gives allowed moves.

## 2. A target computed from the cycle

Use the [free coloured model](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows) and write $X$ for the input chain. Assign a vector $v_i$ and two more vectors $w_i,u_i$ at each vertex, equivariantly. Make general choices on the finitely many vertex orbits. On each simplex allow all three vectors per vertex simultaneously and use the [vector conditions](DETERMINANT-SYMBOLS.md#1-rows-and-moves) in rank $m$ on every sublist. These are finitely many open conditions. Within each simplex the variables are independent even for the three vectors at the same vertex. The second vectors $u_i$ are only needed to exhibit the target in the span of $\Gamma_m$.

For an ordered top simplex $U$ put
$$
          f_U=\det(v_l)_{l\in U},\qquad
          g^i_{U,j}=\det((v_l)_{l\in U-j},w_i),\quad j\ne i.
$$
Define, linearly on oriented chains,
$$
 Y(U)=\sum_{i\in U}\epsilon(U,i)
          [f_U,(g^i_{U,j})_{j\in U-i}]\in\mathcal F_m,
              \qquad K(X)=\partial Y(X).                            \tag{3}
$$
The notation $K(x)$ in (1) means this target with the choices made. No independence of the raw list from these choices is needed. A different frame changes determinants only by constants.

Let $z$ be the projective determinant sum with columns from the kernel lines of the $v_l$. Then
$$
                         R_{m-1}Y(X)=\delta_m z.                     \tag{4}
$$
Indeed at $f_U$ the list of minors gives the kernel coordinates with slot $i$ deleted. At each zero the column $w_i$ lies outside the span of the $v_l$ by the disjoint-minor condition. There is a common factor at that point and possible constant signs on the columns. For the other faces fix $i$ and project by $v_i$. The list in (3) consists of the maximal minors of the projected tuple $(w_i,(v_l)_{l\in U-i})$. Its evaluation is the signed boundary in the vector description. A face deleting $v_j$ depends only on the marked face $U-j$ with $i$ retained, since the kernel lines on that face are intrinsic. Its sign equals $-\epsilon(U,i)\epsilon(U-i,j)=\epsilon(U,j)\epsilon(U-j,i)$. It cancels by $\partial X=0$. This argument uses full arrays before rank projection.

### The two-mark identity

Here is a calculation valid in rank $s$ on a closed chain of $s$-tuples. Allow at most one distinguished apex $*$, always listed first when present. Use the formula for $Y$ in (3) at that rank with the sum only over **ordinary** vertices. Assume the data match on identified faces up to frame changes. For each simplex take the following $\Gamma_s$ columns by the complementary-minor construction, projecting by the two listed vectors. Such pairs span a direct summand by the vector conditions and the quotient is free by determinant classification.

| Indices | Project by | Ordered remaining list | Coefficient before the simplex weight |
|---|---|---|---|
| Ordinary $i$ | $v_i,w_i$ | $u_i,(v_l)_{l\in U-i}$ | $\epsilon(U,i)$ |
| Ordinary $i<j$ in simplex order | $v_i,v_j$ | $w_j,w_i,(v_l)_{l\in U-\{i,j\}}$ | $-\epsilon(U,i)\epsilon(U-i,j)$ |

Let $Z$ be the weighted sum of these rank-two configurations. We have
$$
                 \partial Y_{\rm ord}=\Gamma_s Z+
                            Y_{\rm apex\ link}.                       \tag{5}
$$
The last term is zero without an apex. Otherwise it uses the induced vectors and first marks on the link in the quotient by the apex vector, weighted by the original apex-first simplex coefficients. Only matching over the faces is needed for this identity.

For the first line the star omitting $u_i$ consists of the $g^i_{U,j}$, as is seen by restoring the two projected vectors to each determinant. It gives the terms of $\partial Y_{\rm ord}$ omitting $f_U$. On the second line the first two stars give
$$
      [f_U,(g^i_{U,l})_{l\ne i,j}]-[f_U,(g^j_{U,l})_{l\ne i,j}].
$$
This accounts for both orders of the two ordinary indices with the sign in the table. Every other star from either line omits a vertex $v_l$ outside the marked set. Each of its minors omits that vertex, so the entire list is determined on $U-l$. In the first line its sign is $\epsilon(U,l)\epsilon(U-l,i)$. In the second line it is $-\epsilon(U,l)\epsilon(U-l,i)\epsilon(U-\{l,i\},j)$. These terms cancel on the closed chain, including when $l$ is the apex. The unpaired terms of $\partial Y_{\rm ord}$ omit $g^i_{U,*}$. For an ordinary index in position $i$ their sign is $(-1)^{i+1}=(-1)^{i-1}$, the link sign. The remaining minors all retain the apex, giving exactly the last term of (5).

Taking $s=m$ and no apex proves $K(X)=\Gamma_m W$ for the explicit two-mark chain $W$. Also $\partial K(X)=0$ and $R_{m-2}K(X)=0$. This last assertion follows directly from (2). The equation (1) asks for more than both of these necessary tests.

## 3. Equivalence for the prescribed inputs

**Sufficiency.** Given $K(X)=\partial\Gamma_{m+1}Z'$, put
$$
                         d=Y(X)-\Gamma_{m+1}Z'.
$$
Equations (2)–(4) give $\partial d=0$ and $R_{m-1}d=\delta_m z$. These are exactly [the two simultaneous equations](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations). Coning $d$ to $1$ gives the evaluation correction there. The torus comparison treats the residual deletion cycles without imposing any wedge equation. This kills the projection modulo constants under the lower-weight hypothesis.

**Necessity for a stably zero input.** Work in rank $r=m+1$ where $X$ bounds by [stability](FIRST-ORBIT.md#3-sharp-size-and-stabilization). Lift the boundary vectors and their marks by appending constant last coordinates. Use a collar and a bounding chain $B$ as in [the bounded construction](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves). Attach a cone with apex the last coordinate vector $e_r$. Use the closed chain
$$
                          L=\operatorname{cone}_{*}(X)-B,
$$
where the cone is ordered apex first. The letter $X$ on this side means the stabilized chain. The apex is fixed by the original group. Boundary transports preserve that vector. Section 4 checks that the vector conditions with all marks can be imposed simultaneously.

Apply (5) with $s=r$ on $L$. The apex link gives the original $Y(X)$ since projection forgets the added coordinates. Thus
$$
              \partial Y_{\rm ord}(L)=\Gamma_{m+1}Z+Y(X).
$$
Taking a second boundary gives (1) with $Z'=-Z$. No assumption about generation of the full kernel of $R_{m-1}$ enters the proof. Only this specific correction to this specific chain has been produced, conditional on the stabilized boundary.

If full vanishing holds, [localization](FIRST-ORBIT.md#3-sharp-size-and-stabilization) makes the pure stable inputs zero. Conversely a first failure has vanishing lower weights and zero constant group for the chosen weight and degree, contradicting sufficiency. For the elliptic application use $K_4^{(2)}(\overline{\mathbb Q})_{\mathbb Q}=0$ and weight one as in [the pole test](POLE-WINDOW.md#6-what-remains).

## 4. Pole control and admissibility

One may use the [same bounds](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves) throughout. Set
$$
 b=\max(1,2g-1)+2+m(2m+1),\qquad b'=b+r(2r+1),\qquad
 D=(r-1)b'+2g+2,\qquad L_0=rD+r-1.
$$
Represent $X$ through gap $b$ and take $B$ through gap $b'$ when it exists by [bounded relative homology](BOUNDED-BAR.md). Adding the standard line stays in the indicated gap bound. Assign all three vectors from the vertex sections twisted by $DO$. The simultaneous vector conditions follow by the same first-jet argument with independent variables at each occurrence in a simplex. Every determinant above, including the complementary minors, is a determinant in the full ambient rank after restoring the projected vectors. Its pole order is at most $L_0$ since the vertex lattices lie in one period. The bound is on the functions $p_{ij}$, with no bound needed on the entries of a chosen basis of the kernel.

Here are details on keeping the boundary data. For each prescribed simplex use the whole list of vectors and marks in rank $m$ and add independent general constant last coordinates. An $m$-subset of lifted columns is independent everywhere by avoiding one linear equation at each zero of its determinant downstairs. Shorter lists were already independent. Lists containing the apex have the corresponding lower-rank minors on deleting that coordinate.

- A determinant of $m+1$ lifted columns without the apex is a general constant combination of their lower maximal minors. These have simple pairwise disjoint zeros, so the system has no affine base point. If they are all constant take a nonzero constant combination. Otherwise the ratio with a nonconstant denominator has a simple pole, hence is separable. Outside finitely many points the system separates first jets. At those finitely many points avoid vanishing. This gives simple zeros in every characteristic.
- For $m+2$ lifted columns, take two maximal minors. At a point where the common $m$ columns have nonzero lower determinant the two conditions are independent in the last coordinates of the two unshared columns. At the finitely many other points avoid vanishing, possible since each lower list of length $m+1$ spans. When the apex occurs, the lower maximal minors are already disjoint and the one new determinant can avoid their finitely many zeros.

All choices are finite open conditions, so the last coordinates can be chosen at once. The collar ensures that the prescribed vertices of each remaining simplex lie on one boundary face. Assign fresh vectors and marks there by unrestricted section choices with arbitrary first jets as in the original construction. The apex is used only in its cone. This proves the claimed bound for necessity, while sufficiency works even with unrestricted poles.

## 5. Shared rank-two configurations in any genus

Take any $N\ge m+1$ vectors $a_i$ in $A^2$ satisfying the following conditions.

1. Their pair minors $p_{ij}$ are nonconstant, simple, pairwise disjoint at each index, and projectively distinct for different unordered pairs.
2. On $D_{p_{ij}}$, among the columns $p_{il}$ for $l\ne i,j$, all ratios of distinct ordered labels are projectively distinct.

For $|F|=m$ and $i\in F$ let $E_{F,i}=\epsilon(F,i)[(p_{ij})_{j\in F-i}]$ in $\mathcal F_{m-1}$. Then the joint kernel of $R_{m-2}$ and $\partial$ on this space equals the span of $\partial\Gamma_{m+1}(a_U)$ on $|U|=m+1$. Its dimension is $\binom{N-1}{m}$. No compatibility of representatives of the original determinant rows is required, only the stated support of the collected $K(X)$.

Indeed at $p_{ij}$ in the evaluation only stars with center $i$ or $j$ can contribute. By the ratio test the other labels are determined as an ordered list up to permutation, with no negative stabilizer. The Plücker identity matches the two centers with opposite signs. Thus the coefficients of $E_{F,i}$ for fixed $F$ agree. Write the common coefficient as $c_F$. In $\partial$ the shorter stars now have unique centers and labels by distinctness of the pair minors, since at least two edges remain. Consequently $\partial c=0$ on the ordinary simplex of indices, with the two omission signs as in [the shared-face proof](SHARED-FACES.md#3-solving-both-equations). Cone to any one index and use (2). The opposite faces again give independence. In particular the result applies to targets specified only on a subcollection when the missing entries are set to zero.

Such lists exist on every curve. For example take $a_i=(1,t_i)$ for general $t_i\in L(dO)$ with $d\ge 2g+3$. Differences have simple disjoint zeros at each index by first jets, and are projectively distinct. For each fixed pair, after fixing its difference the other differences from its first endpoint range independently over $L(dO)$. Their values at any two distinct zeros of the fixed difference can be prescribed by Riemann–Roch. Thus the ratio tests hold generally, including reversed pairs. There are only finitely many conditions. This does not prove that the two-mark configurations of arbitrary inputs can be put in such a list.

## 6. Exact replay on a group boundary

Run

~~~sh
python3 -IB roadmap/rank_two.py --engine ../Riemann-Encabulator-2
~~~

On $y^2=x^3+17$ use the boundary of one simplex of six vectors in rank five, all with the identity group label. The [fixed input generator](rank_two.py) uses coefficients in $1,x,y$ and constant last coordinates after stabilization. It checks all required function lists by good reduction at $2147483647$, verifies the four-index identities over the integers and normalizes whole functions over $\mathbb Q$. This example has $30$ terms in $Y$ and $150$ terms in $K$. The no-apex identity expresses $K$ using $90$ rank-two configurations of length five.

Two fillings of that same $K$ are checked. The short one projects the original six vectors by each $v_i$, inserting $w_i$ first in the remaining list. The sum of the six $\Gamma_6$ outputs with signs $(-1)^i$ equals $Y$ plus the boundary of the list of all six original maximal minors. The long one uses the closed chain and both markings of §3. The script verifies (5) before the final boundary and multiplies both fillings back after it.

| Check on $\partial\Gamma_6$ | Direct | Stabilized |
|---|---:|---:|
| Columns and full rank | 6 | 111 |
| Total row support | 165 | 1,740 |
| Rows outside the target | 15 | 1,590 |
| Exterior rank | 5 | 110 |
| Dimension covered on target support | 1 | 1 |

The RE2 [relative image calculation](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/b4e60896ac063cd25b1fb6cc3028c845956969f4/verification/check_relative_image.py) uses the next ordinary boundary on every coordinate. Its kernel on the target support has dimension 30. Each of the two lists covers exactly the one indicated line, with every column needed in its own list by independence and the nonzero coefficients. A reversed sign is rejected. This is a prescribed-target calculation on an actual boundary. It gives no claim that the other 29 directions satisfy the other necessary tests or that the lists exhaust available moves.

## 7. A sharp minimum outside the shared family

Let $I$ have size $m+1$, $m\ge5$. Use the boundary of one simplex on these labels in rank $m$ as $X$, with its first marks as above. Write $f_a$ for the determinant omitting $a$. Write $g^i_{ab}=g^i_{ba}$ for the determinant omitting $a,b$ and appending $w_i$, with $i$ distinct from both labels. Assume the vector conditions and that all these functions are nonconstant and projectively distinct across these labels. These conditions hold generally over every curve by taking vectors with sufficiently large poles. For distinctness prescribe evaluations at two affine points, since the two determinant polynomials on different sets of columns are nonproportional. The same prescriptions allow nonconstancy. Intersect the finitely many open conditions.

**Theorem.** The minimum number of nonzero moves $\partial\Gamma_{m+1}$ filling $K(X)$ is $m+1$, even with unrestricted auxiliary functions and rational coefficients. Every minimum filling uses exactly $\binom{m+1}{2}$ distinct exterior rows. Yet the target cannot be supported on a single shared list of §5.

The $m(m+1)$ terms of $Y$ have underlying sets
$$
                  B_{a,i}=\{f_a\}\cup\{g^i_{ab}: b\ne a,i\},
                                \qquad a\ne i.
$$
Two different sets intersect in $f_a$ for common $a$, in $g^i_{ab}$ for common $i$ and different $a,b$, and otherwise are disjoint. Thus each contributes all $m$ distinct facets to $K(X)$ without collisions. The target has $m^2(m+1)$ rows.

**Construction.** For each $i$ project by $v_i$ and take $(w_i,(v_l)_{l\in I-i})$ in that order. This list of $m+1$ columns in rank $m-1$ gives an allowed $\Gamma_{m+1}$ by §1. Sum with coefficient $\epsilon(I,i)$. The star at $w_i$ gives the list of the $f_a$ for $a\ne i$. The star at $v_a$ gives the list for $B_{a,i}$ with coefficient
$$
                -\epsilon(I,i)\epsilon(I-i,a)
                           =\epsilon(I,a)\epsilon(I-a,i).
$$
Hence the sum is $Y+\partial[(f_a)_{a\in I}]$. Apply $\partial$ to obtain the target.

**Optimality.** Each move has $m+1$ stars, each a list of $m$ functions before deletion. A star with a repeated function gives zero. If two different facets of one star hit target rows, the two rows share $m-2>1$ entries. They must come from the same $B_{a,i}$. Their union determines that full star set. Every other star hits at most one row unless it too is a full set.

Count the distinct full sets in one move. Any two intersect since their common edge belongs to both. A pairwise intersecting collection of at least three different $B_{a,i}$ must have common $a$ or common $i$, by the intersection rule. Three with common $a$ are impossible in one move, since the edges joining them would repeat $f_a$ in a single nonzero star. There are at most $m$ distinct full sets. If there are $r\le m-1$, the number of different target rows hit is at most
$$
                  rm+(m+1-r)\le m(m-1)+2<m^2.
$$
This counts duplicated full sets only once. If there are $m$ distinct full sets, they have the same $i$. At each such star all $m-1$ internal edges are forced to be $g^i_{ab}$. The edge to the last star is forced to be $f_a$. Hence the last star consists of the $m$ different $f_a$ for $a\ne i$ and hits no target row. This gives the maximum $m^2$.

At least $m+1$ moves are necessary. Equality requires the maximum in every move with disjoint target supports. Thus there is exactly one move per $i$ and the remaining rows are precisely the lists of all $f_a$ except two. Each occurs twice and cancels. No selection of other functions can shorten this filling.

**Failure of a common list.** If the target lay on the shared list of §5, it would consist of complete groups of stars there by $R_{m-2}K=0$. Each function label would name one unordered edge. In every complete group using it, exactly two words contain that edge, one at each endpoint. Different groups share no words. All facets of a fixed $B_{a,i}$ must have the same center since any two have at least two common edge labels, which determine at most one common vertex.

For odd $m$, the words containing $f_a$ split into $m$ groups of $m-1$ facets each, all from one center per group. It is impossible to balance the two endpoints. For even $m\ge6$ fix $a,b$. Each label $g^i_{ab}$ occurs only in the groups for $B_{a,i},B_{b,i}$, so their centers must be opposite endpoints of that edge. Each center is also an endpoint of $f_a$ or $f_b$ respectively. There are at most four possible edges between these two pairs of endpoints and $m-1>4$ distinct labels $g^i_{ab}$. This too is impossible.

For the example of §6 the replay checks the intersections on the normalized functions, the five components of four words at each $f_a$, the impossibility of splitting these into two tens, and the 25 target rows per direct move with the forced exterior support. The minimum is for the specified rank-two equation on the fixed target. The original group class of this example is zero by construction.

[The kernel calculation](STAR-KERNEL.md) identifies the changes modulo rank-three projections, fills odd elliptic vector cycles and gives a terminating algorithm under simultaneous labelling.

**Remaining problem.** For arbitrary two-mark outputs $W$, one must express $\Gamma_m W$ as a boundary of rank-two stars, equivalently change $W$ by a member of $\ker\Gamma_m$ to a vector boundary. The last equivalence follows from (2). A separate filling of the star at each center need not give a single such change.
