# Simultaneous cancellation by height

26 December 2026 · Research proof for review · [Switch signs](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair) · [Two tests](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) · [Arithmetic replay](elliptic_balance.py)

Work over $\overline{\mathbb Q}$ with finite rational chains, simultaneous translation coinvariants and odd inversion. Use the signed switch space $S$, the marked-pair deletion $\rho$ and the ten-switch lift $\theta$ of a five-term quartic relation. Thus $\rho\theta=0$. Replacing $h$ by $h-\theta w$ preserves all marked-pair equations and changes its output $\delta h$ only by an element of $R_5$.

**Result.** Starting with $\rho h=0$, a terminating reduction removes every *regular* part at maximum height, over arbitrary cubic pencils. It allows ties between numerical grades without identifying the corresponding geometric points. The reduction also removes a class of exceptional terms by odd inversion. It gives no descent on pure torsion labels. The initial existence of $h$ for prescribed output is a [separate problem](MARKED-PAIRS.md).

## 1. Integral grades

Write $T=E(\overline{\mathbb Q})$. Choose a surjective homomorphism $g:T\to\mathbb Q^r$. Use representatives with integral grades of the three pair sums $p_i$ and two completion parameters $m,n$. In numerical formulas these letters denote their grades. Then
$$
                  s=p_1+p_2+p_3=m+n .
$$
No integrality on individual points inside a residual pair is required. Any finite input admits such grades. Project $T\otimes\mathbb Q$ onto the finite span of the indicated points and clear denominators in a basis. Grades on that span can be retained when extending to a larger one. Every prescribed grade has infinitely many representatives by torsion shifts. The construction is relative to supplied linear coordinates.

For an integer $x$ put $d(x)=\operatorname{dist}(x,6\mathbb Z)$. Use the nonnegative integer height
$$
 H=\sum_{\text{coordinates}}
 \left(30\left(\sum_i p_i^2+m^2+n^2\right)-25s^2+d(s)^2\right).          \tag{1}
$$
The part before rounding equals $30(\sum_i(p_i-s/3)^2+(m-n)^2/2)$.
A translation of grade $z$ adds $2z$ to each pair sum and $3z$ to each parameter. If both representatives are integral then $z$ is integral, also for the identification of two marked-pair rows since the row retains both a pair sum and a parameter. Thus $s$ changes by $6z$ and the height is well defined. It also respects inversion, permutation and switching ends.

Form the product box $R=R(s)$ of integers $a$ satisfying $|s-6a|\le4$ in each coordinate. Use $jR$ for the sum of $j$ copies. A factor is $\{k\}$ for $s=6k+u$ with $u=-1,0,1$, and $\{k,k+1\}$ for $u=2,3,4$.

- **Active mark.** At end $m$ this means $a=m-p_i\in R$, and similarly at $n$.
- **Exceptional switch.** Some $p_i\in2R$, or an end with an active mark belongs to $3R$.
- **Regular switch.** All others.

These conditions are invariant under the identifications. Every exceptional switch has some $\|3p_i-s\|_\infty\le7$. Indeed for $p_i\in2R$ the bound is four. In the other case $p_i$ belongs to $3R-R$, with entries from $2k-1$ through $2k+3$ in a double factor and $2k$ in a singleton.

A regular switch has active marks at **at most one end**. If $m-p_i=a$ and $n-p_j=b$ are active with $i\ne j$, the remaining pair sum is $a+b$. If $i=j$, then $2p_i=s-a-b$. In a singleton coordinate integrality forces $p_i=2k$, and in a double coordinate $2k\le p_i\le 2k+2$. Both cases contradict regularity.

## 2. All ten switches in a quartic

Append the fibre through a fresh point of grade $t$ at the first pencil, selecting this point. Avoid all occupied fibres and the finitely many points for which a new triple of selected points sums to the pencil parameter. The original switch is nontrivial. Thus [completion](QUINTIC.md#2-completing-a-marked-list-of-four-fibres) gives a pentad with graded data
$$
           P=(p_1,p_2,p_3,m-t,n-t),\qquad M=s-t,\qquad \sum P_i=2M .
$$
Each three-subset has sum $s'$ and completions $M-P_j,M-P_k$ at the omitted positions. Substitution in (1) gives its height per coordinate as
$$
        30\sum_{i=1}^{5}(P_i-2M/5)^2-(5s'-6M)^2+d(s')^2.         \tag{2}
$$
Since $5s'-6M\equiv -s'\pmod 6$, the last two terms sum to at most zero.

Choose $t$ nearest to $s/6$ in each coordinate, breaking ties either way. The starting switch attains the upper bound. Another switch with $s'=s+\Delta$ ties exactly when
$$
                       |6t-s+5\Delta|\le3                          \tag{3}
$$
in every coordinate. There are only the following possibilities.

- **Replace one pair.** For replacement by position four, $\Delta=m-p_i-t$. Test (3) is exactly $m-p_i\in R$, and $R(s')=R(s)$ in a tie. For position five use $n$ instead. Indeed in a singleton one must have $\Delta=0$. In a double factor $t=k$ permits $\Delta=0,1$ and $t=k+1$ permits $\Delta=-1,0$ for the indicated nearest choices.
- **Retain just one old pair.** Here $\Delta=p_i-2t$, so (3) implies $p_i\in2R$ by the same calculation.

Thus one quartic removes a regular term with no active mark, at the cost of strictly lower terms. With activity at $m$, the only possible ties are replacements at that same pencil. All such ties stay regular. The new pair sum $m-t$ is outside $2R$ since $m\notin3R$, and both ends cannot be active by §1.

## 3. Which rows meet at the maximum

Consider the marked-pair row obtained by deleting an active mark $a=m-p_i$ of a regular switch. Keep the actual two remaining marked fibres fixed. They determine the pencil and its sum $m$. Any switch meeting the row can be oriented with this end first. Write its third pair sum as $p_i+b$. Then its other end is $n+b$, and $s$ becomes $s+b$. By (1) the height difference, summed over coordinates, has summands
$$
             35 b^2 +10(s-6a)b + d(s+b)^2-d(s)^2 .              \tag{4}
$$
Each is nonnegative. For $|b|\ge2$ use $35b^2-40|b|-9>0$. For $b=1$ equality holds just for $s-6a=-4,-3$, and for $b=-1$ just for $s-6a=3,4$. These follow by substituting the nine possible values. In equality, including $b=0$, $a-b$ is active and the box is unchanged. The new pair sum is again outside $2R$ because $m\notin3R$.

Consequently at **maximum height** every contribution to this row belongs to the same block. A block fixes the actual active pencil, $R$ and the list of its inactive marked fibres, up to the signed identifications and at the given height. All active deletions recover these same data from their rows, among switches of this height. In fact at most two marks are active here. With three, $3m=s+\sum a_i$ forces $m\in3R$. In a singleton coordinate $m=3k$ by integrality, and in a double coordinate $3k\le m\le3k+3$. The other end cannot contribute such a deletion since it is inactive.

Choose representatives, place the $\ell$ active rows first, and order the remaining rows with the appropriate sign. Only finite stabilizers are involved. A translation preserving a pencil lies in $E[3]$, so including inversion there are at most eighteen possibilities. Average with signs, including the permutation of the inactive list. Equivalently take coinvariants by this stabilizer in both the active lists and their deletions, then identify coinvariants with invariants by averaging. A row identifying two such deletions must preserve their recovered data by (4). This gives a literal alternating cycle on the active lists with ordinary deletion, including the augmentation for $\ell=1$. No agreement of weights on separate triples was imposed.

## 4. Filling a block

Use one block at a time, with $1\le\ell\le2$. We realize the cycle as the top of quartic relations, with all other terms strictly lower.

In a singleton factor all active marks have grade $k$. In a double factor write the grades as $k+y$ with $y=0,1$. For an active list let $c$ count the ones. Since $p_i=m-k-y$ for each such entry, $L=s-6k+c$ is constant throughout the block. Write $D=L-3$, so $-1\le D\le\ell+1$. The numerical condition on each list is
$$
                     D-1\le c\le D+1 .
$$
Call an enlarged list with $\ell+1$ active entries usable if its count $C$ in each double factor satisfies
$$
                           C\in\{D,D+1\}.                          \tag{5}
$$
On deleting bit $y$ the new $s-6k$ equals $3+D-C+y$, either $2+y$ or $3+y$. Thus every active deletion gives the original box and the omitted point is a nearest choice for that face. This is automatic in singleton factors. With the inactive entries restored, the enlarged list has four rows. If geometrically admissible, its quartic has as top exactly the signed deletion on its active entries. Indeed §2 applies from any one such face. Each newly active entry has sum outside $2R$ by $m\notin3R$, and all the original inactive rows are unchanged. The signs are ordinary deletion at this pencil by [the definition of the lift](PAIR-COMPLEX.md#2-resolving-the-marked-equations), up to a common orientation.

**First cone.** Prepend one common fresh marked fibre to the cycle. Use grade $k$ in singleton factors. In each double factor use bit zero for $D\le0$, one for $D\ge\ell$, and zero for the remaining case $\ell=2,D=1$. The alternating boundary in active entries is the original cycle. Check the possible counts using $0\le c\le\ell$ and $|c-D|\le1$. In each factor the enlarged list either satisfies (5), has all zeros with $C=D-1$, or has all ones with $C=D+2$.

**Second cone.** For any unusable enlarged list cone its entire active boundary at one further fresh marked fibre. In each double factor choose the new bit as follows.

| Old count | New bit |
|---|---|
| $C=D$ or all zeros with $C=D-1$ | $1$ |
| $C=D+1$ or all ones with $C=D+2$ | $0$ |

Now deleting any old bit gives count $C+\text{new bit}-\text{old bit}$ in (5). The resulting $\ell+1$ lists are usable and their combined boundary equals the boundary of the replaced list, by $d(v*z)=z-v*dz$. The same identity with the augmentation works for one active entry.

At each cone choose a point of the prescribed grade avoiding the finitely many occupied fibres and forbidden sums, simultaneously for every list where it will be used. The original triples are admissible and every new forbidden triple involving this point excludes just one point. This makes the intermediate lists admissible as well. This works with repeated points inside a fibre. Hence at most three quartics per term **after averaging** suffice. Subtract the complete lifts, including every lower term. This preserves $\rho h=0$ on all pencils, including the new ones.

## 5. Removing an isolated exceptional pair

Suppose $p_1\in2R$ and distinguish the corresponding divisor $U$. Put
$$
 C=(s-3p_1)/2,\qquad \alpha=(p_2-p_3)/2,\qquad \beta=(m-n)/2 .
$$
Thus $\|C\|_\infty\le2$. **If all four vectors**
$$
                 \alpha,\quad\beta,\quad\alpha+\beta,\quad\alpha-\beta       \tag{6}
$$
**have Euclidean norm greater than $4\sqrt r$, six quartics reduce this switch to strictly lower height.** This does not require the marked-pair equations. We allow the grading to be extended on new points while fixing its values on the entire finite calculation so far.

Use the [square based at the second pair](PAIR-LINK.md#2-the-graph-and-the-good-cubes), in coordinates centered at a half of the sum of $U$, off $U$. The centering point has grade $p_1/2$. The two even vertices have centered sums $C\pm\alpha$, the odd ones $C\pm\beta$. The six translations of [FRESH-LABELS §4](FRESH-LABELS.md#4-translating-a-link-square-to-its-inversion) take this square to its inversion, with the same oriented axes after two reversals. In centered coordinates prescribe the successive common means of the four sums to be
$$
                 C,\quad B,\quad A,\quad B,\quad A,\quad B,\quad -C .
$$
Choose $A\in C+\mathbb Z^r$ and $B\in C+p_1/2+\mathbb Z^r$ each coordinatewise nearest zero. Thus both have entries of magnitude at most $1/2$. Prescribe the six differences as grades of the six directions. They sum to $-2C$, as required by the ordinary sum of the link translation. The [independence lemma](FRESH-LABELS.md#1-statement) allows these grades. At odd steps the even and odd vertices exchange roles. Restoring the original coordinates adds $p_1$ to even sums and $3p_1/2$ to odd sums, so all are integral. For example $B\pm\beta+p_1$ differs from $C\pm\beta+3p_1/2$ by an integer vector.

Each [prism](PAIR-LINK.md#3-quartics-at-the-fixed-pair) has five centered pair sums, up to order,
$$
                     0,\quad X\pm\alpha,\quad Y\pm\beta ,
$$
where $X$ is the mean at the even step and $Y$ the mean at the odd step of its two ends. Its centered total is $M=X+Y$ by summation, in grades. Centering need not be integral. In using (2) we center **only the unrounded part**, which is unchanged, and take $d$ on the uncentered integers. All ten switches have integral data since the four other pair sums are the four even vertices and a known integral pencil parameter plus its omitted pair sum gives the uncentered total.

Two switches are the opposite squares, with triples $0,X\pm\alpha$ and $0,Y\pm\beta$. The other **eight** are all the lateral faces and all terms not containing $U$. For those eight the quantity $5s'-6M$ in centered coordinates takes the forms
$$
    -X+4Y\pm5\alpha,\qquad 4X-Y\pm5\beta,\qquad
    -X-Y\pm5\alpha\pm5\beta .
$$
Their norms exceed $(20-8.5)\sqrt r$ by (6). The original height is at least
$60(\|\alpha\|^2+\|\beta\|^2)+20\|C\|^2$.
By (2) the height of each of the eight minus the original height is bounded above by
$$
   36(\|X\|^2+\|Y\|^2)-48 X\cdot Y-20\|C\|^2+9r-\|5s'-6M\|^2 .
$$
The part before the last subtraction is at most $130r$. Indeed in an end prism $X=\pm C$, giving at most $16\cdot4+36/4+48+9=130$ per coordinate. In the interior $|X|,|Y|\le1/2$ coordinatewise, giving at most $39$. Since $11.5^2>130$, all eight terms are strictly lower.

Orient the six prism boundaries consecutively. The opposite squares telescope, regardless of their heights. The last square is the inversion of the starting square, hence its negative in the signed quotient. Dividing by two gives the asserted reduction. This uses all six **whole** quartics and does not discard any terms away from $U$.

## 6. The surviving cases

At the maximum height use §§2–4 on all regular blocks, and §5 whenever available. This either eliminates that level or leaves only exceptional terms there. A surviving switch has some index, say one after permutation, satisfying
$$
 \|3p_1-s\|_\infty\le7,\qquad
 \min\{\|\alpha\|,\|\beta\|,\|\alpha+\beta\|,\|\alpha-\beta\|\}
       \le 4\sqrt r .                                           \tag{7}
$$
Indeed when no pair lies in $2R$ take the pair at an active mark with its end in $3R$. Then $|\beta|=|m-s/2|\le2$ coordinatewise at that end. Otherwise apply §5. This leaves two independent linear constraints up to bounded errors. The choice of which pair to distinguish and which inequality holds can vary from term to term.

One may continue through **all** heights even if a level survives. At a lower level keep any independent subset of the current regular columns spanning their active deletion image in each block. Use rational elimination to rewrite the coefficients on these columns, and remove the resulting difference by §4, since its active deletion is zero. Remove all regular columns without active marks and all terms passing §5 as before. No earlier level changes. The remaining regular coefficients serve only to match rows from strictly higher levels by (4). In particular the top of any nonempty remainder satisfies (7). The lower regular coefficients need not vanish. At every step the span on which grades have been fixed need only grow by finitely many labels. For the cones one can use rational combinations of existing generators and torsion shifts. For §5 use the finite tests of [FRESH-LABELS §3](FRESH-LABELS.md#3-obtaining-the-rational-independence). This terminates by finite support at each nonnegative integer height.

This is a reduction of the **second test** in [PAIR-COMPLEX](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation). The surviving inputs must still be handled modulo changes of lift in $\ker\delta\cap\ker\rho$. The two bounds do not bound the third independent variable or the geometric supports. No vanishing conclusion follows from bounded grades alone.

**Further reduction.** [High switches](HIGH-SWITCHES.md) treats all four alternatives in (7) at sufficiently large maximum height. It uses both quartics and changes of lift.

## 7. Replay

    .venv/bin/python -B roadmap/elliptic_balance.py
    .venv/bin/python -B roadmap/elliptic_balance.py --engine

The [replay](elliptic_balance.py) checks the finite tie and cone cases, exercises (2) on integral pentads, and checks all eight height differences for sample half-integral shifts as well as the uniform numerical bounds in §5. In a separate finite test take $\ell=2$ with three double factors, $D=1$ in each. Use two formal marked fibres of each bit pattern. All 120 edges are allowed. The 272 usable triangles have rank 105, and active deletion has rank 15. The exact gap is zero. This finite example tests the combined constraints on the active entries. The geometric lifting, termination and scope use the proofs above.
