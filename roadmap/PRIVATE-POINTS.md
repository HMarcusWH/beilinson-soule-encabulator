# Filling first-test sums with private points or directions

26 December 2026 · Research proof for review · [Simple-list reduction](DERIVATIVE-LIFTS.md#5-why-actual-switch-errors-have-zero-period) · [First test](FINITE-COMPANIONS.md#3-the-finite-first-test) · [Pair link](PAIR-LINK.md#1-divisors-with-a-condition-at-u)

Let $k=\overline{\mathbb Q}$ and $T=E(k)$. Use finite rational chains modulo translations and affine changes of scalar labels, with odd inversion. Use $C=C^{(2)}$, the degree-two list complex, and its simple subcomplex $S$ of lists of distinct points. Write $H_0\subset H'\subset H_4(C)$ for the rectangle and first-test subgroups.

For four distinct nonzero points with distinct nonzero scalar labels put
$$
     \beta(X,Y,Z,W)=d[0,X,Y,Z,W\mid 1]
$$
in the unrestricted complex. The point at zero has scalar label zero and is distinguished. Capital letters denote labelled points and lower-case letters their point coordinates. Every face of this boundary belongs to $S$ by [four-entry interpolation](FINITE-LIFT.md#3-every-four-list-is-interpolable).

**Theorem.** Suppose a finite sum of these boundaries with nonzero coefficients represents a class in $H'$. The following suffices for the displayed sum to bound in $S$. Successively delete lists, each time finding in the current list an entry $x$ with $2x\ne0$ occurring just once up to sign among the remaining lists, counting the current list. If the process deletes all lists, **each** original five-list interpolates by a degree-two function. In particular this fills the sum itself without any further rectangle correction.

Section 3 weakens the private point condition. It gives a finite test that can work even when every point is shared.

## 1. The period at a distinct pair

Fix $x$ with $2x\ne0$. At the pair $D=\{0,x\}$ put
$$
      \Lambda_x=\langle l_a\ (a\in T\setminus D)
                     \mid l_{x-a}=-l_a\rangle_{\mathbb Q}.
$$
Choosing any half of $x$ as origin identifies these with the rational axis labels of [PAIR-LINK §2](PAIR-LINK.md#2-the-graph-and-the-good-cubes). In the unshifted coordinates an edge from an even pair of sum $p$ to a pencil of sum $m$ reads $l_{m-p}$. Its reverse reads $-l_{m-p}$.

Evaluate a signed marked pair as follows. Distinguish each residual pair that is a translate of $D$. Move it first with the permutation sign. Translate it to $D$ and read the selected point on the opposite complete fibre as an axis. Add the contributions if both rows qualify. The translating element is unique since $2x\ne0$. Inversion followed by renormalization acts by $a\mapsto x-a$. This proves that the evaluation $A_x$ respects the signs. At every distinguished occurrence in a switch the marked output reads a square boundary, or zero for a trivial switch. Thus $A_x\rho=0$.

For a cycle representing a member of $H'$, lift its four-lists to their pole pairs and take the star sum $\ell$ as in [FINITE-COMPANIONS §3](FINITE-COMPANIONS.md#3-the-finite-first-test). Then
$$
                         A_x j\ell=0 .                              \tag{1}
$$
This follows from $j\ell\in\operatorname{im}\rho$. We calculate (1) on an individual boundary, without requiring the individual boundary to belong to $H'$.

On a star $E_U$ the contributions with first residual pair $U$ always telescope, as in [the double-point calculation](DERIVATIVE-LIFTS.md#5-why-actual-switch-errors-have-zero-period). On $[0,X,Y,Z\mid1]$ the lifted star is $-E_U(x,y,z;0)$. For the second residual pair $D$ the terms using the displayed $x$ are
$$
                      -(U,D;p-z)+(U,D;p-y),\qquad p=s(U).
$$
Their value after row exchange is
$$
                L_x(Y,Z)=l_{x+z-p}-l_{x+y-p}.                       \tag{2}
$$
Indeed in $(U,D;r)$ the opposite selected point is $x-r$. The other possible pole sum is $x+y+z-p$, giving the same (2) by reflection. For an occurrence of $-x$ instead of $x$, invert the whole list with a minus sign first. Count both occurrences if present. No second residual pair contributes except through such an occurrence, since every second residual pair contains the distinguished point zero.

Moving $X$ to the first place after zero with the permutation sign, its contribution in the boundary of the five-list is therefore
$$
             L_x(Y,Z)+L_x(Z,W)+L_x(W,Y).                            \tag{3}
$$
The three signs follow by deleting $W,Y,Z$, respectively, reversing the last two surviving entries for deletion of $Z$.

## 2. A zero period on one triangle forces interpolation

We prove that (3) is zero **if and only if** the five-list interpolates. More precisely, if it does not interpolate, no two of the six directed axes in (3) are opposite. At least two of the six are nonzero in $\Lambda_x$.

Normalize the scalar label of $X$ to one. Each of $Y,Z,W$ defines an odd vertex of the pair link by the pencil through $D+[y]$, $D+[z]$ or $D+[w]$ with the specified three labels. Indeed the [residue pairing](FINITE-COMPANIONS.md#2-pencils-and-companions-from-labels) gives the pencil, and a base point would make two of the labels equal by the same pairing on the remaining two positions. A good even vertex $U$ is adjacent to the vertex of $Y$ exactly when the function with poles $U$, normalized to values zero and one on $D$, realizes $Y$. The normalization is possible since $s(U)\ne x$ and $U$ misses $D$. For the converse direction on incidence, the two fibres $D+[y]$ and $U+[x+y-s(U)]$ force disjointness and all label exclusions, so the three-entry formula applies.

Choose a support for each of $YZ,ZW,WY$ with $0,X$ understood. This gives a closed walk of length six in the link, alternating the three odd vertices and these three even supports. Its directed axis sum is (3). A common even neighbor of the three odd vertices gives exactly the desired interpolant. Conversely an interpolant gives zero in (3) by using the common support.

For the other direction work in coordinates centered at a half of $x$. Write $h_a=(e_a,1)$ for the directed steps of the link in these coordinates, so opposite steps are labelled $a,-a$. Here the centered $a$ means the original axis minus that half. Suppose some pair of steps have opposite labels. The other four steps still sum to zero in the generalized Jacobian with parity. Their labels can also be paired oppositely. Indeed for any ordering $a,b,c,d$ of the four we have
$$
                 e_a+e_b=e_{-c}+e_{-d}.
$$
If the ordinary sum $a+b$ is nonzero, [uniqueness of the pair](PAIR-LINK.md#1-divisors-with-a-condition-at-u) gives equality of the two multisets. Otherwise $b=-a$ and $d=-c$.

We now have three opposite pairs around a hexagon.

- **Adjacent steps.** A backtrack repeats a vertex. The odd vertices are distinct, so two even supports agree. This gives a common neighbor.
- **Steps two apart.** A segment with labels $a,b,-a$ has displacement $h_b$. Its endpoints are a good even and a good odd vertex, so they are adjacent. This shortcut joins a support to the third odd vertex.
- **Steps three apart.** If the preceding cases do not occur, the labels starting at an odd vertex $R$ are $a,b,c,-a,-b,-c$. The odd vertices are $R,R+h_a+h_b,R+h_b+h_c$. A common even neighbor in the full link is $M=R+h_b$. To see that it is good, put $r=s(R)$ in the centered coordinates. The first existing even support $R+h_a$ has sum $r+a$. If $r+b=0$, then the first two odd sums $r$ and $r+a+b$ add to $r+a$. These sums are the two extra point entries in the centered coordinates because the distinguished pair has sum zero. Their labels would coincide on the degree-two function with that support. This contradicts the distinct labels. Hence $s(M)=r+b\ne0$.

This proves that any opposite pair forces interpolation. Without such a pair, the self-inverse axes occur at most once each. There are only four of them since they are translates of $E[2]$. Every other occurrence contributes with no internal cancellation to its basis direction in $\Lambda_x$. In particular (3) cannot vanish.

## 3. A finite deletion test

For the private point theorem apply (1) at the private $x$. The sum contains a single occurrence contributing to (3), counted with a nonzero signed coefficient. Its period vanishes, so §2 supplies the interpolant. Removing that boundary preserves membership in $H'$. Induction proves the theorem.

The following more general procedure uses no new geometric points. For each of the four occurrences in each remaining list, with $2x\ne0$, use (3) to write down the six directed axes. Use one representative for $x$ up to sign as in §1. Record each nonzero direction up to reflection $a\leftrightarrow x-a$, with the **occurrence** that supplied it. Do this before collecting signs.

- Remove any list already interpolating. This is decided by finding the at most two supports of one face and checking the missing value.
- If any nonzero direction occurs only at one occurrence, allowing repeats within its six axes, (1) forces cancellation inside that occurrence. By §2 its list interpolates. Hence it too can be removed.

On a genuine input, after removing all interpolable lists, every surviving nonzero direction must occur at **two different occurrences** or more. Thus the absence of a nonempty subfamily with this property suffices for a filling, without needing private points. All checks use finite sums, algebraic interpolation and comparisons of points. This test permits repeated use of the same four point positions across the lists.

After the [mixed correction](FINITE-LIFT.md#2-prescribing-a-scalar) and [repeated-point reduction](DERIVATIVE-LIFTS.md#5-why-actual-switch-errors-have-zero-period), any first-test class modulo rectangles has some description by the simple boundaries used here. Indeed the remaining simple cycle bounds in the unrestricted complex. If the unrestricted filling uses doubled entries, one can instead use the simple unrestricted complex. The argument of [FINITE-COMPANIONS §§4–5](FINITE-COMPANIONS.md#4-homology-with-unrestricted-labels) works unchanged for this complex. The ordinary lists already have no repetitions, and the distinguished resolution still contracts before taking coinvariants by coning at a fresh point with a fresh label. The augmentation and inversion action are unchanged. Hence inclusion induces an isomorphism on unrestricted fourth homology.

The proof above does not ensure a favorable description for every class. In particular it leaves open sums with cancellation between occurrences on every direction.

## 4. Two lists on exactly the same four points

There is a second criterion that does not require a private point or a private direction. Fix the ordered positions $0,x_1,x_2,x_3,x_4$, distinguishing zero. Suppose all $2x_i\ne0$, no $x_i=-x_j$ for $i\ne j$, and each difference $x_i-x_j$ for $i\ne j$ is nontorsion.

**Theorem.** Consider two boundaries at these positions with arbitrary rational coefficients, with scalar labels allowed to differ. Suppose the labels of the lists agree at $0,x_1,x_2$ after affine normalization. If the combination belongs to $H'$ in homology, it bounds in $S$. More precisely, after collecting identical lists and removing zero coefficients, every surviving list interpolates.

Here is a version for larger families on the same positions. Fix the order before reading coefficient signs. Discard zero coefficients and lists already interpolating. In the remaining family, for an elliptic point $p$ count the number of different indices $i$ for which $p$ is the pole sum of a realization of the face omitting $x_i$ on **some positive** summand. Write $r_+$ for the maximum of this count over $p$, or zero for an empty family. Define $r_-$ using negative summands. We prove the following.

- If $r_++r_-\le2$ and the combination represents a member of $H'$, the weighted pole-sum distributions on each face vanish separately, with the multiplicities below.
- In particular the sum bounds in $S$ if all coefficients have the same sign, or if the lists can be made to agree on $0,x_1,x_2,x_3$ by affine normalization. These alternatives permit arbitrarily many summands.

**Pole sums as finite measures.** For face $i$ of each list, pick one pole sum $p$ and take the measure
$$
                      [p]+[q],\qquad q=\sum_{j\ne i}x_j-p.
$$
This gives $2[p]$ for a single realization, by [the companion construction](MARKED-PAIRS.md#2-one-row-changes-and-companions). Let $\mu_i$ be the sum of these measures with the given coefficients. In one noninterpolating list no pole sum occurs on two different faces. Indeed realizations on the two faces with that sum give projectively equivalent functions of degree two which agree on the three common values, and so agree everywhere. This would interpolate all five entries. Thus $r_++r_-\le2$ holds automatically for two noninterpolating lists of either sign.

Let $T_j$ act on formal measures by $T_j[p]=[p-x_j]$. Write $\epsilon_{rjki}$ for the sign of a permutation of $1,2,3,4$. For each $r$ the period equation at $x_r$ gives a **literal** measure identity
$$
            \sum_{j,k,i}\epsilon_{rjki}\, T_j\mu_i=0,               \tag{4}
$$
where the sum uses all permutations with first position $r$. Indeed on the oriented face $r,j,k$ the axes in (2) read $l_{p-x_j}+l_{q-x_j}$. Reversing $j,k$ negates the value by reflection. On the measure itself the reflection $a\mapsto x_r-a$ carries $T_j([p]+[q])$ to $T_k([p]+[q])$. Thus the left side of (4) is anti-invariant and projects to twice the period, with the permutation signs of §1. None of the axes is excluded, by the distinct face labels. The projection to the odd quotient is injective on anti-invariants over $\mathbb Q$. This proves (4).

**Maximum argument.** Choose an additive grade $g$ on the finitely generated subgroup of $T$ containing the positions and the supports of the measures. It takes integer values and separates the four $-x_j$, since their pairwise differences are nontorsion. For instance choose a linear form on the free abelian quotient avoiding finitely many hyperplanes. Reorder the indices for this calculation so that $d_j=g(-x_j)$ satisfy $d_1<d_2<d_3<d_4$.

Temporarily use formal measures with grades bounded above and finite support in each grade. The operator $T_1-T_2$ is invertible there, with inverse
$$
             -T_2^{-1}\sum_{n\ge0}(T_1T_2^{-1})^n.
$$
Indeed the summands shift the grade strictly down as $n$ increases. Set $B=(T_1-T_2)^{-1}(\mu_1-\mu_2)$ and $A=\mu_1-T_1B$. Equations (4) on indices $1,2,i$ give
$$
                         \mu_i=A+T_i B\qquad(1\le i\le4).
$$
All shifts commute, and multiplication by $T_1-T_2$ verifies each equality directly.

If $A$ has a positive coefficient, let $a$ be the highest grade of any such coefficient, attained at $p$. At most $r_+$ of the four $\mu_i(p)$ are positive. Thus $B$ has negative coefficients at $p+x_i$ for at least $4-r_+$ choices of $i$. Its highest negative grade $b$ satisfies
$$
                         b\ge a-d_{r_++1}.
$$
At a negative coefficient of $B$ of grade $b$, at location $q$, at most $r_-$ indices can have $\mu_i(q-x_i)<0$. Indeed each such coefficient equals $\mu_i(\sum_j x_j-q)$ by the defining companion symmetry, so the count is at one common point. Hence $A$ has positive coefficients at $q-x_i$ for at least $4-r_-$ choices. It follows that
$$
                        a\ge b+d_{4-r_-}.
$$
The two inequalities contradict $d_{r_++1}<d_{4-r_-}$. Therefore $A$ has no positive coefficient. Negating the family interchanges the two bounds and proves $A=0$. Now if $B(q)\ne0$, all four $\mu_i(\sum_j x_j-q)=B(q)$ have that same sign, again impossible. Thus $B=0$ and all $\mu_i$ vanish. The formal series were used only to prove a finite identity.

**Conclusion.** With coefficients of one sign, zero measures imply the remaining family is empty. If the labels on $0,x_1,x_2,x_3$ agree, each support of face $3$ determines the last label at $x_4$. Indeed three fixed values on $0,x_1,x_2$ determine the projective coordinate in the degree-two series of prescribed sum. Thus different lists give disjoint supports on face $3$, so again no nonzero coefficient survives. For two remaining lists agreeing only at $0,x_1,x_2$, cancellation on face $3$ forces the labels at $x_4$ to agree, and cancellation on face $4$ forces agreement at $x_3$. The two lists are identical and their coefficients sum to zero. This proves both versions.

These results do not settle the general case. The four-position proof uses the same $x_i$ across all summands, and its maximum argument relies on the bound for different omitted indices at a common pole sum.

## 5. Arbitrarily many lists with one fixed projective face

Here we drop the omitted-index bound entirely. Keep just the assumptions on the positions from §4. Write
$$
          h_i=x_4-x_i,\qquad i=1,2,3,
$$
for the three nonzero differences. Take any number of lists, all coefficients of one sign in the fixed order. Suppose the scalar labels on $0,x_1,x_2,x_3$ agree up to a projective transformation, which may depend on the list. In particular one may vary the label at $x_4$ arbitrarily with all other labels fixed. If the combination represents a member of $H'$, **every list interpolates**.

Negate the family if needed so that all coefficients are positive. All four measures in §4 are then nonnegative. Put $s=\sum_j x_j$ and $c_i(p)=s-x_i-p$. The support $M$ of $\mu_4$ consists of at most two points and is exactly the set of possible pole sums on face $4$ of **each** list. Indeed a projective change matching the face labels preserves regularity at those four entries and preserves the sum of the pole divisor of a degree-two function, since it just changes the chosen fibre.

Choose the grade of §4 with all $d_j$ distinct. Negating the grade if needed and permuting the first three indices, take $g(h_1),g(h_2)>0$. The remaining $g(h_3)$ can have either sign. The geometric-series inverse used in §4 works with any two indices, putting the smaller $d_j$ first. Thus $\mu_i=A+T_i B$ with $A$ bounded above in grade. Subtract the formula for $\mu_4$ at $p$ from the formula for $\mu_i$ at $p+h_i$. The two $B$ terms cancel, giving
$$
             A(p+h_i)-A(p)=\mu_i(p+h_i)-\mu_4(p).                 \tag{5}
$$
In particular for $p\notin M$ the right side is nonnegative.

We prove that $A$ is supported on $M$. A useful identity follows by summing (5) for $i=1$ over the points of grade at least $L$. For $L$ sufficiently low the right side is zero since both measures have total mass twice the sum of coefficients. The sums on the left are finite since $A$ is bounded above with finite support at each grade. Hence
$$
                 \sum_{L\le g(p)<L+g(h_1)} A(p)=0                  \tag{6}
$$
for every sufficiently low $L$.

**Positive coefficients.** Suppose some $A(p)>0$ outside $M$. Take $p$ of greatest grade among these. Then (5) forces both $p+h_1,p+h_2$ into $M$. They are distinct, so they exhaust it. If $g(h_3)>0$, the same argument gives a third point, impossible.

Suppose $g(h_3)<0$. Then $p+nh_3$ for $n\ge1$ has positive coefficient by (5), since both points of $M$ lie above $p$. We claim that all sufficiently low coefficients of $A$ are nonnegative. Put $J=\langle h_1,h_2,h_3\rangle\subset T$. In every coset other than $p+J$ there is no point of $M$. There (5) prevents a positive coefficient by iterating the step $h_1$ upward, and prevents a negative coefficient by iterating $-h_3$ upward. Both contradict boundedness above of the support. In $p+J$ the coefficients are constant below some grade. Indeed below a fixed threshold all right sides in (5) vanish by finite support of the measures. Between any two points in the coset below the threshold take a walk by the steps $\pm h_i$, ordering the descending steps first and the ascending ones last. It stays below the threshold, so all coefficients agree. The ray from $p$ shows that this constant is positive. Taking $L=g(p+nh_3)$ for $n$ sufficiently large now contradicts (6).

**Negative coefficients.** We have $A\le0$ off $M$. By (6) all sufficiently low coefficients are zero. If any $A(p)<0$ outside $M$, take such $p$ of least grade. Applying (5) one step back shows $p-h_1,p-h_2$ belong to $M$, again exhausting it. If $g(h_3)>0$ there would be a third point. If $g(h_3)<0$, the ray $p-nh_3$ for $n\ge1$ avoids $M$ and has negative coefficients by (5), contradicting boundedness above. Thus $A$ is supported on $M$.

Finally if $\mu_i(q)>0$ for $i\le3$, use (5) with $p=q-h_i$. Either $q\in M$ or $p\in M$, since otherwise both $A$ terms and $\mu_4(p)$ vanish. In the latter case the companion $c_i(q)=c_4(p)$ belongs to $M$ as well, by symmetry of face $4$. Thus every realization on face $i$ has either its own sum or its companion sum in $M$. Positivity guarantees this statement for each summand. Its face $i$ and face $4$ share a possible pole sum, so the five-list interpolates by the common-three-values argument of §4. This proves the claim without requiring any agreement on the fourth label.

The general first test allows coefficients of either sign and varying projective faces. Neither propagation argument above covers those sums in general.
