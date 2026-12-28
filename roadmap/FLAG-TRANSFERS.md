# Changing representatives and balancing two flag deletions

28 December 2026 · Research proof for review · [Replay](flag_transfers.py) · [A gluing theorem](TRANSLATED-GLUING.md)

A face of a flag is called a panel. We give an exact transfer calculation for the [primitive test](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations). After a first choice of lifts, only two panel equations are needed. They must use the **same coefficients**. The transfer generators are differences of two presentations of the same residue data. They allow unequal lifts around loops.

**Proved here.** The transfer generators span the full freedom with the intermediate panels balanced. A solution gives a finite filling with all exterior rows. For sufficiently general preparations, stable zero supplies a solution. In the elliptic case one can work inside $L_6$ in degree four. In any genus and weight one can allow the union of finite pole bounds. Sections 7–9 show how to solve either end exactly while moving the other error past every prescribed finite pencil test.

**Open.** We do not prove existence of a joint solution on every prescribed primitive. The example in §6 shows why two separate solves on one finite pool do not suffice.

**Further result.** [The local generator theorem](SOURCE-FACTORIZATION.md#2-local-generators-and-an-exterior-quotient) describes the corrections preserving $J$ at a determinant. The [source formula](SOURCE-FACTORIZATION.md#4-a-source-formula-with-matching-cofactors) constructs a joint solution under a face matching hypothesis.

## 1. The flag lifting equation

Work over an algebraically closed field $k$ with a smooth connected projective pointed curve $(C,O)$ and $A=k[C-O]$. Use rational oriented chains. Put $m=n+1$ for $n\ge 2q\ge4$ and $s=m-1$. Use $L_D=H^0(C,\mathcal O(DO))$ inside $A$. Take an actual projective array sum $b$ with $m$ columns as in [projective symbols](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed). Set $r=\delta_m b$ before dropping any rows. We assume that the following holds for each term of $r$.

- Its determinant $f$ has simple, nonempty affine zero set $Z_f$ of size at least $m$.
- Every $j$ of its columns restrict independently to every $j$ points, $1\le j\le s$.

These finite open conditions hold for the general faces used in §5. We need them on the collected faces only. Columns are lines of units in $k^{Z_f}$. Simultaneous scaling is by $G_f=(k^\times)^{Z_f}/k^\times$. For a list of $s$ columns take the signed sum over all orders of the nested initial spans, **including** the whole $s$-space. Collect by determinant and simultaneous $G_f$-orbit. Call the resulting map $S$. Thus $Sr$ is the proper flag sum of $b$ with sign $(-1)^{m-1}$, by moving the omitted entry to the end.

Take finite sums $X$ on ordinary flags
$$
      U_1=kf < U_2 < \cdots < U_m \subset L_D,\qquad \dim U_i=i.
$$
Require the same determinant condition at $f$ and that $U_i/kf$ evaluate on $Z_f$ with every maximal minor nonzero for $2\le i\le m$. Call these flags allowed. In particular $U_2$ has no common affine zero. Each evaluated space has trivial stabilizer in $G_f$. Indeed all products of the appropriate number of coordinate multipliers are equal, and one can change just one coordinate of the indexing subset.

Let $\Pi$ record $f$ and the orbit of the evaluated flag from $U_2$ through $U_m$. Let $d_i$ delete space $i$ with sign $(-1)^{i-1}$ and keep the remaining **actual subspaces**, with the missing dimension recorded. The lifting equation is
$$
             \Pi X=Sr,\qquad d_i X=0\quad(1\le i\le m).              \tag{1}
$$
This distinguishes different flags even when their evaluated orbits coincide. There is no condition on the joint ordering of different zero sets.

## 2. A flag solution gives an actual filling

For every subspace occurring in $X$ choose one function $p_U\in U$ up to scalar, using $f$ on its line. Choose them with simple, pairwise disjoint affine zeros **within each flag**. For $i\ge2$ the space contains a pencil with no common affine zero and a member with simple zeros, namely $f$. A general member is simple. Indeed the ratio of $f$ to another generator of that pencil is separable by its simple zeros. The associated map to projective space from the larger system has nonzero differential off a finite set. Avoid those points and impose the two independent conditions for a double zero elsewhere. Disjointness for a pair follows by varying the larger space and avoiding a finite set. A finite intersection of these opens suffices. Distinct flags may have overlapping zero sets.

Replace each flag by the list of its $m$ chosen functions, in order, and call the sum $d$. Then $\partial d=0$ by (1). We show
$$
                    R_s d-r\in \delta_m(\text{deficient arrays}).     \tag{2}
$$

**Later slots.** Fix $j>1$ and $U_j=W$. Evaluate at $p_W$ and sum the signed rows from just this slot and space. This is a deletion cycle. For every other omitted slot $i$ use $d_i X=0$, since the remaining data still specify $W$. Choose one unit line on this divisor from $W$, for example an earlier function in any one of these flags. Cone the cycle with that line. In every resulting $m$-column term the new line and the $j-1$ earlier columns lie in the image of $W/kp_W$, of dimension at most $j-1$. The cone is deficient and its deletion is the desired cycle. Constant divisors contribute zero.

**First slot.** At each $f$ take the link, the sum of flags after removal of $kf$ in this block. It is a cycle by the equations for $i>1$. On its vertices $U_i$ we have two choices of unit line in the evaluated space. One is $p_{U_i}$ restricted to $Z_f$. For the other, choose a unit line in each evaluated subspace equivariantly, using the trivial stabilizers. Include the subspaces of $Sr$ in these choices. The two maps on the link give cycles differing by the deletion of a deficient chain. Indeed use the simplicial prism which switches choices at each successive vertex, repeating that vertex with both choices and alternating signs. Its boundary is the difference of the two maps on a cycle. Every prism simplex lies in the last evaluated space of dimension $s$.

The second map factors through $\Pi$. By (1) its result is the same as applying the equivariant choices to the subdivision of $r$. This equals $r$ modulo deletions of deficient arrays. For detail, on each nonempty subface $F$ of a list in $r$ form $B(F)=a_{\langle F\rangle}* B(\delta F)$ with augmentation at the empty face. Here $a$ is the equivariant unit choice and $*$ prepends it. This is the ordered subdivision with the orientation sign for reversing the order of the flag. The homotopy
$$
 H(F)=a_{\langle F\rangle}*(F-B(F)-H(\delta F)),\qquad H(\varnothing)=0
$$
satisfies $\delta H+H\delta=1-B$ by the cone identity. It stays in the span of $F$. Apply it to $\delta r=0$. All top homotopy terms are deficient. This also follows from the [flag comparison](TERMINAL-FLAGS.md#1-when-flags-detect-the-entire-quotient). This proves (2).

Now $\delta_m R_m=-R_s\partial$ and $\partial([1]*d)=d$. Hence $a=-[1]*d$ gives $\delta_m R_m a=R_s d$. If $R_s d-r=\delta_m e$ in (2), then $b+e-R_m a$ is an actual deletion cycle. Use [finite elimination of deficient arrays](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations) and the [torus theorem](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations). This kills the prescribed primitive modulo constants under lower-weight vanishing. The elimination of $e$ can use higher orders than $D$.

## 3. All changes of representatives

For a line $kf$ and a list $u=(u_1,\ldots,u_s)$ in $L_D$ form the signed sum
$$
 P(f;u)=\sum_{\pi\in S_s}\operatorname{sgn}(\pi)
 [kf < \langle f,u_{\pi(1)}\rangle < \cdots <
                          \langle f,u_1,\ldots,u_s\rangle].
$$
Use lists for which all these flags are allowed. Intermediate deletions $d_2,\ldots,d_{m-1}$ vanish by pairing consecutive swaps. A **transfer** is
$$
 P(f;u)-P(f;v),\qquad
 v_j|_{Z_f}=c_j\alpha\,u_j|_{Z_f},\quad
 \alpha\in(k^\times)^{Z_f},\quad c_j\in k^\times.                  \tag{3}
$$
Every transfer has zero projection and zero intermediate deletions. The first and last deletions are retained with their actual keys.

**Transfer theorem.** These transfers span $\ker\Pi\cap\bigcap_{i=2}^{m-1}\ker d_i$ on allowed flags, with finite sums and auxiliary flags in the same $L_D$.

Fix $f$ and the last subspace $W=U_m$. The intervening spaces give the proper flags of $W/kf$. The intermediate equations say their coefficients sum to zero after deleting any one proper space. Group the different $W$ by the orbit of their evaluated $s$-space. Within a group identify each $W/kf$ with a chosen reference space by evaluation and the unique simultaneous scaling up to scalar. Injectivity of evaluation on $W/kf$ and triviality of the stabilizer give this identification on the whole flag complex. In these coordinates the chains from all $W$ in the group sum to zero, by $\Pi$. Subtract each nonreference chain paired with its transport to the reference. This exhausts the sum. It remains to expand each chain in signed basis flags.

For a cycle on proper flags $F_1<\cdots<F_{s-1}$ in the common $s$-space, choose a line $a_F$ in every space occurring, and one line in the whole space. Replace each flag by the signed basis flags of $(a_{F_1},\ldots,a_{F_{s-1}},a_{\rm whole})$. These choices can be made so that every $j$ selected lines are independent on every $j$ points. For a fixed subset of lines in increasing order and a fixed set of $j$ points, the space for its $l$-th line has restriction rank at least $l$ by the minor hypotheses. Choose the lines successively for this test, then intersect the finitely many nonempty opens. Translation preserves the tests.

The sum of the replacements is the original cycle. The identity permutation gives the input flag. In any nonidentity permutation take the least $i$ for which $i+1$ precedes $i$. When line $i$ enters, the lines $1,\ldots,i-1$ and $i+1$ are already present. The span including $i$ is independent of $F_i$, since lines $1,\ldots,i+1$ span $F_{i+1}$, with the whole space used at the end. The terms before $i$ enters also ignore $F_i$. This permutation therefore sums to zero by the corresponding panel equation. Transporting each basis to the paired spaces gives (3). All steps are finite.

## 4. The two equations and their separate solutions

Lift each term of $r$ to $P(f;u)$ and keep its coefficient. Call the result $X_0$. This always works for large enough $D$ by interpolation. On an elliptic curve at order six, a general four-column face can be scaled pointwise into the evaluation hyperplane of $L_5$. One can also choose lifts separately on each five-column term of $b$ by the [unique hyperplane normalization](TERMINAL-DIFFERENTIAL.md#1-generators-and-signs) and then take its signed faces.

Write $L=d_1$ and $J=d_m$. For any finite family of transfers $T_i$ the test is
$$
        \sum_i c_i LT_i=-LX_0,\qquad
        \sum_i c_i JT_i=-JX_0.                                    \tag{4}
$$
Equation (1) is equivalent to solvability for some finite family by §3. Choosing a different initial lift changes the right side by actual transfer columns. At $m=5$ each transfer uses two signed sums of $4!$ flags and gives at most $96$ nonzero coordinates across the two equations.

Two separate constructions explain the issue.

- **Last deletion.** When every row of $b$ lifts to an ordered list at its determinant with the indicated minor conditions on its proper sublists, use these lists to lift its signed deletion. Each $J$ cancels by two omissions. For unrestricted pole order one can first append general columns as in [pole preparation](POLE-WINDOW.md#1-the-test-and-its-quantifiers), preserving $\delta b$.
- **First deletion.** On original group inputs the [marked link formula](RANK-TWO.md#2-a-target-computed-from-the-cycle) gives a function chain $Y$ with $R_sY=r$. Take its signed flags of initial spans, summing over all orders of the $m$ entries. Only the last deletion can survive. The projection is $Sr$. The required open conditions for the link functions follow from [maximal minor dominance](POLE-WINDOW.md#3-all-but-one-maximal-minor-vary-freely) at sufficiently large twists. This construction allows large $D$.

The difference of these lifts is a sum of transfers. To combine them one must solve the remaining equation **in the kernel of the equation already solved**. Even when both lifts are available, this conclusion does not follow from the transfer theorem.

## 5. Scope and necessity

If $b$ is a sum of general evaluations $R_m a$ plus actual deletion cycles, put $d=-\partial a$. For each tuple in $d$ take all signed flags of its initial spans including its full span. This produces $X$ in (1). Indeed every intermediate or first deletion vanishes by a consecutive swap. Last deletion gives the signed flags of $\partial d=0$. Projection gives $S R_s d=S\delta_m b$. It suffices that the flags in this construction be allowed. The same calculation works after a correction by deficient arrays since $S\delta_m$ vanishes on them by subdivision with repeated spans sent to zero.

**Elliptic case.** Stop a general [preparation](SHARED-FACES.md) at order six in degree four, giving $b$. If the stable class is zero, [terminal comparison](TERMINAL-DIFFERENTIAL.md#4-every-prepared-group-input-is-a-cycle) gives $V_5(b)$ as a finite sum of $D_6$ modulo subdivisions for every sufficiently large general preparation. Each $D_6$ is $V_5$ of an actual deletion at order six. Subtract those deletions from $b$ without changing $r$. Each remaining term differs from its $V_5$ expansion by the evaluation on its determinant and five lifts in $L_5$. These are bases of $L_5$, giving independent lists with the determinant in $L_6$. The subdivisions at order five are deletions modulo deficient rows. The flags needed from the evaluations are allowed by generality of the faces and [child dominance](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set). This uses the general choices in the necessity construction, where finitely many further nonvanishing conditions can be imposed. Thus (1) holds inside $L_6$ with first lines of orders five and six. This uses the stopped group representative throughout. It does not identify it term by term with the [grid target](TERMINAL-GRIDS.md#1-working-in-the-smaller-quotient).

**All weights.** In the [first-failure test](FIRST-ORBIT.md#4-a-universal-test) allow $D$ to vary and use sufficiently large general group assignments. For a stably zero input the [genuine boundary construction](POLE-WINDOW.md#5-applying-the-comparison-to-a-genuine-group-boundary) expresses the original array sum modulo deletions by evaluations on general balanced lists or on one high entry with general lower entries. The replacement by adjoining columns preserves its deletion. In those evaluation lists, for each fixed determinant the other functions can prescribe arbitrary values on any $s$ of its zeros by Riemann–Roch at sufficiently large twist. The lists vary dominantly by items 2 and 4 of that construction. Thus all required minors are nonzero on a dense open, and the finitely many lists can be used together. Take $D$ at least their maximum order. Conversely §2 gives vanishing modulo constants, which contradicts a first failure by minimality of weight and transcendence degree. This gives another equivalent universal test, conditional on the cited comparisons. It uses no square matrix assumption on the full array at a higher-genus determinant.

All arguments above use finitely many equations, unit conditions, rank conditions and identities of subspaces at a time. Auxiliary general data may be specialized together over the algebraically closed ground field preserving these conditions. On effective countable inputs one may enumerate transfers and check rational solvability, keeping all exterior coordinates. This is a positive search unless existence is proved.

## 6. A finite failure of separate solves

Run

~~~sh
python3 -IB roadmap/flag_transfers.py --engine ../Riemann-Encabulator-2
~~~

Use the split sextic $h=(x^2-4)(x-4)$ on $y^2=x^3+17$. In the [six-point example](pole_descent.py) replace the entry in zero-based position $(2,3)$ by $23$ to avoid a vanishing minor. For each omitted column $i$, scale the other columns by the corresponding dual row divided by the residue weights, then lift them to $L_5$ as $t_{ij}$. Clear denominators within each group. Put $p_{ij}=t_{ij}+(3+6i+j)h$. For each $i$ take the signed flag sum of the boundary of the ordered list $(h,(p_{ij})_{j\ne i})$ with coefficient $(-1)^{i+1}$. These six cycles contain 720 flags at $h$ in total. Pairing the two orders of omission there gives 15 transfers. Their projection vanishes. Take the other 3,600 flags as $X_0$. They already solve the last equation.

For the transfer at indices $0,1$ set $q_{01}=h$, $q_{0i}=p_{0i}$ and $q_{1i}=p_{1i}$ for $i>1$. Complete by
$$
                   q_{ij}=(q_{0i}q_{1j}-q_{0j}q_{1i})/h .
$$
Use skew symmetry. Divisibility follows from the common scaling on the divisor. Each of the 15 pairs of indices now yields a transfer by the Plücker identities. In the signed sum, grouping the terms by their first index gives the signed full flags of the five incident functions, hence zero first deletion. Its last deletion has 720 surviving coordinates.

| Transfers used | Joint rank | Joint rank after adjoining the target |
|---|---:|---:|
| Original 15 and the 14 new ones | 29 | 29 |
| Remove the one common transfer | 28 | 29 |

In the second list the first equation alone has rank 28 and is soluble. The last equation alone has zero target. The two are jointly inconsistent. Restoring the common transfer gives a unique solution in this pool. This counterexample concerns separate tests on a fixed list only.

The [script](flag_transfers.py) computes actual subspace keys by primitive exterior coordinates. The Plücker equalities are over the integers. For a nonsplit divisor it checks minors by good reduction. If an exterior coordinate in the point basis vanished it would vanish for every simultaneous multiplication of the columns by a power of $x$. Full rank of those exterior vectors in the power basis excludes that possibility. The [RE2 solver](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d8aec001050055fcd77eca3ce668f6d3580a2c91/verification/check_relative_image.py) solves both systems over the rationals. The replay verifies the returned coefficients on the original flags and rejects a solution which leaves exterior panels.

## 7. Both partial solutions inside the elliptic window

Let $m=5$. For a sufficiently general elliptic group preparation stopped at order six, **both** partial solutions of §4 exist with $D=6$, using first labels of orders five and six. This needs no stable vanishing assumption.

Only the first deletion requires a further argument. Start with the $Y$ of §4 at large twist. The initial replacement by adjoining columns does not change $r$. Each later evaluation move changes $r$ by $R_4$ of the signed function boundary, with the opposite sign. Thus $r=R_4 Y'$ with $Y'$ a finite sum of general balanced lists of length five. The new lists are sublists of the general descending evaluations. At the stop all entries in the original construction of $Y'$ have order at least six.

Suppose the maximum order in $Y'$ is $d>6$. Apply the [signed two-lift identity](COMPARING-LIFTS.md#2-the-signed-identity-and-mixed-orders) in size four to each tuple of maximum order $d$. It replaces its evaluation by one evaluation for each face. At every high first label the resulting list has all other entries of order $d-1$. At every low first label the list is balanced of maximum $d-1$ and has at least one entry of that maximum. At a given high face we can replace its single-high evaluation by one chosen evaluation of that same projective row, at a cost of balanced evaluations of maximum $d-1$. This is the same signed identity with all leading adjustments zero. To justify a common choice for finitely many occurrences, use the intersecting partner opens of [the comparison proof](COMPARING-LIFTS.md#3-reduction-independent-of-general-choices). The two-lift step is valid since $d\ge 4+2$.

Now the chosen high evaluations cancel with their collected coefficients. Indeed the target $r$ has no order-$d$ component, and each such evaluation has just one face there. Orient rows consistently, using the same operation on a negative occurrence. A general high row has no nontrivial permuting stabilizer, by the distinct ordered ratio test. Repeat in descending order. We get a presentation $r=R_4 Y_6$ by general lists of orders six and five with at least one six. All comparisons are of actual evaluations before rank projection. The required minor conditions on sublists are open and hold generally by the elliptic face calculation. Concretely, at a sextic the other columns range in the evaluation hyperplane and at a quintic the lower columns range in a hyperplane while a sextic gives a general complementary value. Their restrictions on at most four points have full freedom. Taking the flags of $Y_6$ gives the first-deletion solution.

## 8. Moving the error past every finite set of pencils

A pencil here is the actual two-dimensional function space $U_2$. Both end panels retain it. Fix any finite set of pencils in $L_6$. For the inputs of §7 one can solve (1) with either of the following relaxations, keeping the projection and all intermediate equations exact.

- Keep $J=0$ everywhere and require $L=0$ on all the specified pencils.
- Keep $L=0$ everywhere and require $J=0$ on all the specified pencils.

The same assertions hold with $m\ge5$ on elliptic curves at orders $m,m+1$ by the same argument. In the first-deletion construction of §7 the size is $m-1$ and the threshold $d>m+1$ suffices. We give the details to distinguish this result from a finite-family gluing assertion.

**Keeping the last equation.** Work one term of $b$ at a time at its determinant $h$ of order $m+1$. Adjoin a general unit column $y$ and replace the term by the other $m$ faces with the signs obtained by solving its deletion relation. This preserves $r$. Lift every new $m$-column term by its unique common scaling into $L_m$ and take its signed faces, keeping $J=0$.

For a fixed omitted old column, the remaining $m-1$ old columns have a two-dimensional space of simultaneous multipliers into the evaluation hyperplane. This space meets the torus. Varying $y$ selects a general line in that two-space. Indeed choose a general multiplier $u$ there, and take $y=u^{-1}t$ with $t$ a general column in the hyperplane. Then the $m$ scaled columns span it, forcing that multiplier. Every retained old column times $u$ varies projectively since its entries are units. The new scaled column $t$ also varies. Thus each resulting pencil, the span of $h$ and one such lift, avoids any given finite list on a dense open. Intersect over the finitely many positions. The difference from the initial lift is given by the paired transfers at the two omissions of the augmented list.

**Keeping the first equation.** Use the presentation in §7. Write a general list in it as $p_0=h,p_1,\ldots,p_{m-1}$ with $h$ high. Take a second general lift $w_i\in L_m$ of the projective row of the other entries at $h$. Extend it by arbitrary leading coefficients
$$
     q_{0i}=w_i+c_i h,\qquad
     q_{ij}=(p_i q_{0j}-p_j q_{0i})/h\quad(i,j>0).
$$
Extend by skew symmetry. Divisibility follows from equality up to a common multiplier at $h$, after fixing the column constants. All orders are at most $m+1$. Replace the evaluation of the old list by the signed sum of the evaluations on $(p_i,(q_{ij})_{j\ne i})$. This is exactly the [paired cancellation](COMPARING-LIFTS.md#2-the-signed-identity-and-mixed-orders). The first faces agree and all other faces pair by the Plücker identities. In the flag calculation the projection stays fixed and first deletion still vanishes.

Here are the open conditions for this use of arbitrary leading coefficients. For the list at $0$, the $w_i$ form general lower lifts by the two-lift incidence, so the new entries can be taken general. For any one $i>0$ put $c_l=t a_l$ and rescale every entry other than $p_i$ in that list by $1/t$. At infinity the list consists, up to signs, of
$$
              p_i,\quad a_i h,\quad
              (a_j p_i-a_i p_j)_{j\ne 0,i}.
$$
For general $p$ and independent $a$ these are general in their order pattern. Fix $a_i\ne0$ and choose $p_i$ first. If it is high, a lower $p_j$ together with the free multiple $a_jp_i$ ranges densely in the higher space. In every other case varying $p_j$ already gives the needed space. This proves admissibility and the minor conditions for general finite coefficients, by openness, simultaneously for all lists. The degrees at the limit equal the generic degrees of the rescaled lists here.

It remains to show that **every** pencil in these lists moves for fixed general original data. At $0$ this follows by varying $w$ in the two-dimensional multiplier space for pairs involving $h$, and varying a leading coefficient for a pair of the other entries. Their restrictions at $h$ are independent. At $i>0$ each $q_{ij}$ restricts modulo $p_i$ to the corresponding $p_j$ times the same unit $-w_i/h$ up to signs. This includes $j=0$. The unit is nonconstant on this divisor. Otherwise $w_i$ would belong to $\langle h,p_i\rangle$, since the kernel of evaluation on $L_{m+1}$ at $p_i$ is $kp_i$ for either order. The latter follows from $L_1=k$. Membership would make the second multiplier at $h$ scalar, excluded by general choice. Thus the pencil of $p_i,q_{ij}$ varies with $c_i$ for $j>0$, using the term $-c_i p_j$. For $j=0$ use the term $-c_i h$. A pair $q_{ij},q_{il}$ has independent restrictions at $p_i$. Vary a coefficient $c_j$ or $c_l$ with positive index different from $i$ to add a multiple of $p_i$ to just one member. The span changes. This proves the second assertion.

**Consequence.** A rational functional on the two panel spaces that annihilates all transfers and detects the residual in (4) must have support on infinitely many pencils on **each** side. Otherwise use the construction that keeps the other side zero. This argument allows arbitrary functionals on finitely supported chains. It supplies no limit of the different finite moves. In particular increasing the list of pencils until the restricted equations pass cannot prove simultaneous filling.

The [replay](flag_transfers.py) checks both exchanges on the example of §6. In each, a sum of 120 flags is replaced by the opposite of the other 600 flags of the corresponding zero-projection sum. It verifies disjoint pencil sets and the unchanged vanishing end equation.

## 9. Arbitrary curves and weights with unrestricted poles

There is a stronger avoidance statement when $D$ can vary. On the original sufficiently general group inputs of §4, fix any pole cutoff $B$. Each partial solution can keep its solved equation while moving the entire other residual off **all** pencils contained in $L_B$.

For $J=0$ lift the full terms as in §4, prescribing arbitrary sufficiently high orders greater than $B$ for the individual lifts. This is possible by interpolation, since the functions can be changed by arbitrary multiples of their determinant. The lifts are used together on every face. Every occurring two-space contains a lift above the cutoff.

For $L=0$ take the general lists $p$ of $Y$. Choose independent functions $a_i$ of a common sufficiently large order and use
$$
                  q_{ij}=a_i p_j-a_j p_i .
$$
Again use the lists $(p_i,(q_{ij})_{j\ne i})$ with signs $(-1)^i$. Their evaluation is unchanged. At $p_i$ the multiplier is $a_i$. At $q_{ij}$ the two occurrences agree up to a common factor by $p_i q_{jl}-p_j q_{il}=-p_l q_{ij}$, and their incidences are opposite. Every $q_{ij}$ generally has order greater than $B$ so every pencil in these lists leaves $L_B$.

For admissibility the $p_i,p_j$ have no common affine zero. Thus arbitrary first jets of the $a_i$ give arbitrary first jets of $q_{ij}$ locally. This gives simple zeros by the incidence count on the curve. Avoid all the original divisors and make each $a_i$ a unit there. At $Z_{q_{ij}}$, fix $a_i,a_j$ first. The retained $p_i$ is a unit. Each further $q_{il}$ has arbitrary values on any $s$ of these points by varying $a_l$ and interpolating, since $p_i$ is nonvanishing there. The needed interpolation bound depends on $s$ and the genus, not the degree of $q_{ij}$. Thus the remaining entries are units with every required minor nonzero, generally. Intersect the finitely many opens for all pairs. This justifies all flags, projections and cancellations.

If (4) fails in the union, extension of a basis gives an algebraic linear functional annihilating the transfer image and nonzero on the target. It can have infinite support. By the two constructions its restriction to each side must involve pencils of unbounded pole order. This excludes a class of obstruction arguments. It does not exclude arbitrary algebraic functionals or give a common finite filling.
