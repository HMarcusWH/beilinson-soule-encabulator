# Finite descent on complete fibre triples

26 December 2026 · Research proof for review · [Triple quotient](SWITCHES.md#4-the-remaining-group) · [Integral prescription](RESIDUAL-GRADES.md) · [Exact replay](elliptic_energy.py)

Use the signed rational spaces $A_i$ on complete fibres over $\overline{\mathbb Q}$, modulo simultaneous translation and odd under inversion. Recall
$$
 K=\ker(\partial:A_3\to A_2)\cap\ker\pi,\qquad
 R_5=\operatorname{im}\delta\theta\subset K .
$$
Here $\pi$ identifies both ends of each switch and $\delta\theta$ gives the [ten switch differences](PAIR-COMPLEX.md) of a quartic boundary. We work directly with $b\in K$. We do **not** assume a closed marked lift of $b$.

Choose representatives of the finite input. Grade their points by a rational linear functional $g$ on a finite subspace of $E(\overline{\mathbb Q})\otimes\mathbb Q$, taking integral values on those points. This includes any rational coordinate after clearing denominators. In numerical formulas use letters for the grades. For a triple of fibres with common row sum $m$ put
$$
 W=\sum_{i,j}(z_{ij}-m/3)^2=\sum_{i,j} z_{ij}^2-m^2.              \tag{1}
$$

**Theorem.** There is an extension of the given functional on finite data and a finite sum $w$ of quartics such that
$$
                 b=\delta\theta w+b_0,\qquad b_0\in K ,
$$
with integral point grades on representatives throughout and $W<2\cdot10^{11}$ on the support of $b_0$. The bound is deliberately coarse. A separate result below gives strict descent at **every** maximum supported entirely on triples with no minimum row.

The functional is retained on every previously graded point. At each step we may enlarge its domain. Translations of any prescribed integral grade are available by adjoining a fresh independent point. When two integral lists agree by translation or reflected translation, the translating point has integral grade by taking a difference or sum of two entries. Thus (1) and the comparisons below respect the quotient. A *minimum row* is a row of least squared centered norm among integral triples of its sum. Exactly the rows of width at most one qualify, by moving one unit from a largest to a smallest entry. Call a triple **regular** if it has no minimum row.

## 1. The ten terms and their sizes

Select one point in each row. Let $x_i$ be its **centered** grade, $S=\sum x_i$, and $F_i$ the squared centered norm of the whole row. The [switch](QUARTIC-SWITCH.md#4-extending-a-switch-by-a-fresh-fourth-mark) subtracts $S$ from each selected grade. The new sum is $n=m-S$. In centered coordinates the change in each row adds $S/3$ everywhere and subtracts $S$ in the selected slot. This is an orthogonal reflection on the six-dimensional space of centered arrays. The new row energies are
$$
                  G_i=F_i+2S(S/3-x_i).
$$
Their sum is $W$. Every switch preserves (1), including those with zero change of grade and nonzero geometric increment.

Use a fresh point of grade $t$ at both ends, with the finite exclusions in the cited extension. Write $u=t-m/3$. Let $e,f$ be half the squared grade differences of the two residual pairs in the auxiliary fibres at $m,n$ respectively. Balanced integral splitting gives $e,f\in\{0,1/2\}$. With residual pair sums $p_i$ in the old rows the five pair sums and total are
$$
         (p_1,p_2,p_3,m-t,n-t),\qquad M=m+n-t .
$$
Each three-subset gives a switch completed at $M$ minus either omitted sum. Orient the relation so the initial switch occurs positively. The **decrease** from $W$ for each of the six switches retaining two old pairs is
$$
       F_i-\tfrac32u^2-e,\qquad G_i-\tfrac32(u+S/3)^2-f,           \tag{2}
$$
where $i$ is omitted. At the corresponding old end one simply replaces row $i$ with the new fibre. For the switch retaining only old pair $i$ the decrease is
$$
 F_j+F_k+2x_jx_k+2Sx_i-\tfrac32 S^2+(2x_i-S)u-u^2-e-f,
 \qquad \{i,j,k\}=\{1,2,3\}.                                    \tag{3}
$$
For example complete the three retained pairs at $M-p_j$. A pair of sum $p$ and half squared difference $D$ completed at $l$ contributes $D+\tfrac32(p-2l/3)^2$. Substitute $p_i=2m/3-x_i$ and $D_i=F_i-\tfrac32x_i^2$ to obtain (3). The replay also constructs the nine entries at both ends of each switch directly.

The signs needed below follow from ordinary alternating deletion on each [four-fibre list](QUARTIC-SWITCH.md#3-signs-and-the-projected-boundary). At an old end the contribution of the original triple has the opposite sign to each triple with one row replaced in place by the auxiliary fibre. Each other switch contributes **both** its ends. A switch of zero actual increment is the zero difference and needs no quartic.

## 2. Balanced splitting at two ends

For an individual nontrivial switch we can prescribe integral balanced splits at both ends, with one exception in which the switch difference itself is zero in $A_3$.

For two noncyclic pencils with distinct residual characters use [simultaneous prescription](RESIDUAL-GRADES.md#1-statement). With the same character the sums agree modulo torsion. On the common cover the two difference maps have equal positive norm by [the degree pairing](RESIDUAL-GRADES.md#3-integral-choices-for-a-repeated-character). If independent, prescribe both differences freely. If dependent, they agree up to sign modulo constants, which here are torsion by anti-invariance. Use zero for an even sum and compatible signs of one for an odd sum. The [specialization proof](RESIDUAL-GRADES.md#4-one-specialization-for-all-pencils) applies to these choices as well. One cyclic pencil can be included by prescribing the grade of $\zeta t$ as in [§5 there](RESIDUAL-GRADES.md#5-cyclic-pencils).

Suppose both pencils are cyclic. For a common residual pair $x,y$ of actual points, write their generators with the same linear part $\zeta$ of order three. The two generators must take opposite directions on this pair. Indeed equal directions would give the same affine map, hence identical fibres and a trivial switch. A double point would force the same map fixing it. Order each pair so the generators give
$$
                y=\zeta x+\alpha,\qquad x=\zeta y+\beta .
$$
Thus the three pairs are translates of one by $h\in\ker(1-\zeta^2)=\ker(1-\zeta)$. This group has order three, since $(1-\zeta)^2=-3\zeta$ and multiplication by three has degree nine. Disjointness uses all three translates. In particular all three pair sums agree modulo torsion. In the first row the two completing marks have sum $x+y$ by the switch formula, since the sum of the three translations is zero. Reflection in $x+y$ exchanges the two completed lists with $h\mapsto-h$. That transposition cancels the inversion sign. The endpoints agree in $A_3$.

## 3. Regular triples at the maximum

On a fixed switch orbit every linear combination of regular triples killed by $\pi$ is a sum of switch differences between regular triples for which **all nine** decreases are strictly positive. Consequently such a combination can be replaced modulo $R_5$ by terms of strictly smaller $W$. This assertion needs no lower bound on $W$.

**A single cone suffices.** Use the [ordered formal orbit](SWITCHES.md#3-exactness-at-the-incidence-space), retaining signs. Take a largest centered entry over the entire orbit, allowing inversion. Place it in the third row. Every transversal avoiding that position has $S\le0$, since switching would add $S/3$ to that largest entry. Sort rows one and two increasingly and write their successive gaps as $(d,e),(a,b)$ with $d\ge a$ by interchanging rows. Put $h=d-a$, $p=d+2e$, $q=a+2b$. Three times the centered grades are
$$
\begin{pmatrix}
 p-3e-3d & p-3e & p\\
 q-3a-3b & q-3b & q\\
 2(3f+p+q)+3c & -3f-p-q-3c & -3f-p-q
\end{pmatrix}.
$$
Here $c$ is the gap between the smaller entries in row three and $-f$ is the sum of the maxima in the first two rows and the middle entry in row three, in centered units. So $v=(h,e,a,b,c,f)$ is nonnegative integral. The maxima in the first two rows differ by an integer, hence $h+2e-2b\equiv0\bmod3$. Using a new starting vertex and reordering slots only reindexes the formal orbit.

**Finite proof on unbounded boxes.** The [script](elliptic_energy.py) constructs all 40 signed vertices and 540 switch columns from the integral substitutions. It evaluates three times each centered grade on the six rays. The row maximum and minimum can be chosen at the same positions throughout the cone, checked coefficientwise. Widths have nonnegative integral coefficients. Replace each coordinate by $0,1$ or $2$ where $2$ denotes the whole interval $[2,\infty)$. Discard a box only when the congruence above is already impossible on the fixed coordinates. Regularity is constant throughout each box.

For each edge try the nearest integral $t$ to $m/3$ or to $n/3$. The auxiliary row at the chosen end is minimum by balanced splitting, hence gives three strict inequalities there. At the other end multiply (2) by 18, and multiply (3) by 36. At the unrounded choice, with $e=f=0$ in (2)–(3), each expression is a homogeneous quadratic $P(v)$. The symbols $e,f$ in the cone coordinates are unrelated to the splitting costs. For rounding error $\epsilon$ in $3t$, $|\epsilon|\le1$, the change before costs is
$$
               \epsilon L(v)-k\epsilon^2,\qquad k=3\text{ or }4.
$$
The script obtains $P$ by polarization on axes and sums of two axes, and $L$ by differentiation in $3t$. Including balanced costs, sufficient inequalities are $P>|L|+12$ for (2) and $P>|L|+40$ for (3). Require nonnegative quadratic coefficients, the strict inequalities at the corner and $\partial_jP\ge|\partial_j L|$ there for every free coordinate. These tests imply both signs of the inequalities everywhere on the box by expansion about the corner. No cutoff on the free coordinates is used.

On **586** boxes the accepted columns give a spanning tree on all regular vertices. The other **eight** have none. The full signed incidence has rank 39. In each nonempty case the tree has rank the number of regular vertices minus one. Its image therefore equals the intersection of the full incidence image with the regular coordinate subspace. Indeed a connected signed incidence of rank 39 on 40 vertices has a left null vector nonzero everywhere, by propagation along edges.

**Specialization.** The finite group argument in [SWITCHES §3](SWITCHES.md#3-exactness-at-the-incidence-space) applies also to the simultaneous replacements, which are integral involutions commuting with translation. The actual signed orbit is the right stabilizer quotient of the formal one. Its incidence map and vertex spaces are obtained by taking those coinvariants. Regularity is invariant under that stabilizer. Lift a regular vector with zero switch quotient by averaging over the finite stabilizer. It stays regular and lies in the formal incidence image by exactness of rational averaging. Use the tree there and project its expression back. This deals with coincident specializations, signed stabilizers and repeated entries, without requiring the chosen tree itself to be invariant. For each nonzero difference apply §§1–2 successively, retaining all prior grades.

## 4. Two extreme entries

Let $W_*$ be the current maximum, at least $2\cdot10^{11}$. First remove all terms, **including those below the maximum**, having entries $r,s$ in different rows with grade difference $4D=g(r)-g(s)>0$ satisfying
$$
                        W_*-12D^2\le100 .                         \tag{4}
$$
In centered coordinates use the model
$$
                   (2D,-D,-D),\quad(-2D,D,D),\quad(0,0,0).
$$
This is the orthogonal projection onto that line with $r,s$ first in their rows. Indeed the unit-scale direction has squared norm 12 and inner product $3(g(r)-g(s))$ with the centered data. Hence $W\ge12D^2$ and the squared error is at most 100. In particular $D\ge10^5$, and both extremes are unique. Call the first two rows heavy and the third light.

**Keeping the extremes.** On the formal orbit evaluate the first two slots of the three rows at $(0,0,-1,-1,1,1)$. The replay finds the model up to reordering at every vertex, with $D=1$. The 240 columns selecting model entries $-1,1,0$ have rank 39. In the actual array each such switch keeps both extreme points literally. The model stays fixed since its selected sum is zero, and orthogonality preserves the error bound. By lifting paths starting at the given vertex we can thus reach the entire signed orbit with the two points fixed. Equivalently, apply the spanning argument of §3 with these columns. If a geometric switch is trivial it contributes nothing.

Group these orbits by the actual extreme pair up to signed identifications. Translate to representatives with fixed $r,s$ and $\epsilon=g(r)+g(s)\in\{0,1\}$. In all lifted triples the mean grade has absolute value at most $10.5$, by the two extremes. Every entry differs from its uncentered model value by at most 21. Put the positive extreme first, the negative second and the light row last, taking the row sign. The only possible ambiguity after matching the extreme pair is reflection $j(t)=r+s-t$ followed by interchanging heavy rows, of combined sign $+1$. Indeed the grades distinguish the two extremes. Average over this involution.

The part of $b$ in one such block has zero $\pi$ since it consists of whole switch orbits intersected with the support. Write it as a finite sum $h$ of oriented switches as above, meaning that $\delta h$ is this part of $b$. We use lifts with the actual extreme points fixed, averaging again over the involution. This gives literal equality on ordered triples after averaging. The signed quotient on this block only identifies the two representatives just described. The coefficients sum to zero at each actual heavy pair $H$ on forgetting the light row. Indeed any term of $b$ meeting that pair has the same two extremes by (4) and the projection estimate. Its deletion has the light row last. Thus $\partial b=0$ gives precisely this equation after averaging.

**Why a single fresh mark needs more work.** For a switch fixing $r,s$, extending by one mark gives two other switches retaining the heavy residual pairs. Deletion on the heavy rows can cancel the replacement triples at the old ends, but that calculation misses the opposite ends. Instead we will make a literal cycle at each pair of heavy residual divisors and cone the cycle. This accounts for both ends.

### 4.1. A finite incidence calculation

Write the actual heavy pair and a choice of two retained divisors as
$$
 H=(\{r,x,u\},\{s,j(z),j(v)\}),\quad x+u+z+v=r+3s,\qquad
              U=\{r,x\},\quad V=\{s,j(z)\}.
$$
Call $(x,z)$ a slot and write $I(H;x,z)$ for the incidence. Repetitions within either of the two small pairs give just one choice of that entry. Reflection and interchange transpose $H$ and swap $x,z$. A switch with these retained divisors gives the difference of its two incidences. Denote the sum of those differences for $h$ by $I(h)$. Its sums at each slot vanish by construction, and its sums at each $H$ vanish by the preceding deletion equation.

Let $B$ be the finite set of all $x,u,z,v$ so far, each within 22 in grade of $-D$. For every three members, allowing repetitions, adjoin the fourth completing the sum $r+3s$. Its grade is within 68 of $-D$, since $g(r+3s)=-4D+2\epsilon$. Use all partitions and orders of each of these quadruples, including transposes. The heavy rows are disjoint by grade, and have equal sums, so determine a pencil. The original pairs are included.

For fixed $x$, two entries $z,v$ determine $H$ uniquely by the sum. Write
$$
       D_x(z,v)= I(H;x,z)-I(H;x,v) .
$$
For each $x$ use one fresh $l_x$ of grade within one of $-D$ and include the following triangles for **every** required pair $z,v$ at $x$, and their transposes:
$$
         D_x(z,v)+D_x(v,l_x)+D_x(l_x,z).                        \tag{5}
$$
This enlarges the finite incidence space by just the incidences used and their transposes.

**Claim.** $I(h)$ is in the span of (5) and their transposes. To prove this, test against any functional killing those triangles and average the functional by transposition since $I(h)$ is invariant. Write its values as $F_H(x,z)$. For the original and completed quadruples, (5) gives
$$
      F_H(x,z)=a_x(z)+b_H(x),\qquad a_x(z)=F(D_x(z,l_x)),
$$
where $b_H(x)$ is independent of the second choice in this row. By transposition the same value is $a_z(x)+b_{H^\mathsf{T}}(z)$. Consequently $f(x,z)=a_x(z)-a_z(x)$ is antisymmetric and on every partition satisfies
$$
             f(x,z)-f(x,v)-f(u,z)+f(u,v)=0 .                     \tag{6}
$$
For any triple $x,y,z\in B$, with fourth entry $v$, subtract the rectangle with row and column pairs $(x,y;z,v)$ from the sum for $(x,z;y,v)$ and $(x,v;y,z)$. They force $f(x,y)+f(y,z)=f(x,z)$. Indeed writing the six entries in order $xy,xz,xv,yz,yv,zv$ as $A,B',C,D',E,F'$, the equations are
$$
      B'-C-D'+E=0,\quad A-C+D'+F'=0,\quad A-B'+E-F'=0 .
$$
These imply $2(A+D'-B')=0$. Repetitions are harmless. Thus $f(x,z)=g_x-g_z$ on $B$ by fixing one base entry. Replace $a_x(z)$ by $a_x(z)-g_x$ and add $g_x$ to $b_H(x)$. Now the $a$ values are symmetric on $B$, and $b_H(x)=b_{H^\mathsf T}(z)$ is constant on the choices at each original $H$. This expresses the functional there as a slot function plus a heavy-pair function. Both annihilate $I(h)$. Finite rational linear algebra proves the claim and computes the required coefficients.

### 4.2. Realizing the triangles with small light rows

Use the [one-row triangle](MARKED-PAIRS.md#2-one-row-changes-and-companions) at
$$
     U=\{r,x\},\quad p=r+x,\quad
     a=j(z),\quad b=j(v),\quad d=j(l_x),\quad c=s .
$$
When $z=v$ the triangle vanishes. Otherwise the three variable entries are distinct. Their grades are within 69 of $D$, the grade of $s$ is near $-2D$ and that of $p$ near $D$. Thus the exclusions involving $U$ and the forbidden pair sums hold by separation. Exclude also $a+b+d+c=2p$ and the finitely many forbidden geometric choices for $d$. The first two completed heavy rows are precisely $H$. The companion is the residual pair of the fibre through $p-d$ in this pencil. Its three triples are connected by three switches with zero total $\delta$. At each vertex the two incidences retain $U$ and respectively $\{s,a\},\{s,b\}$ or their cyclic replacements. Thus the incidence output is (5) up to orientation. Transposes are obtained by reflection and interchange.

Choose $p-d$ simultaneously for the required pencils at this $x$, of integral grade making $g(l_x)$ nearest to $-D$. Its grade has absolute value at most 71. Each old pencil sum has absolute grade at most 137. For noncyclic pencils [simultaneous prescription](RESIDUAL-GRADES.md) makes companion grades integral with absolute values at most $104+3/2$. For the cyclic pencils use generators $\zeta t+\alpha_P$ with the same linear part. They all send $r$ to one of the other points in its row. Thus differences of the $\alpha_P$ have integral grade of absolute value at most 136. Prescribe the grade of $\zeta(p-d)$ so one first companion grade is zero. Then all first grades have absolute value at most 136 and all second grades at most $137+71+136$. This uses the freedom proved in [RESIDUAL-GRADES §5](RESIDUAL-GRADES.md#5-cyclic-pencils), also when other old points have already been graded. The remaining light marks are $p-a,p-b,p-d$, of absolute grade at most 137.

Each new small label on the first side is determined by the four-point sum, hence within $2+68+68+1=139$ of $-D$. Allowing reflection, all heavy entries are within 140 of their model values and all light grades have absolute value at most 350. Subtract the computed combination of these switch triangles from $h$. Its triple output is unchanged and **every individual incidence now has coefficient zero**.

### 4.3. Coning at a slot

For one fixed $(x,z)$, keep $U,V$ as in §4.1. The switches at this slot form a cycle on the actual pencil parameters $m$, since $U,V$ and $m$ recover $H$ and the incidence coefficients vanish. Use the [cone at fixed divisors](HIGH-SWITCHES.md#3-cones-at-a-fixed-pair-of-divisors) with a fresh common extra mark $t$ of grade zero. In detail the edge from $m$ to $n$ has extra marks $p+q-m,p+q-n$ with $q=s(V)$. The triangle with $t$ is a quartic by §1. The three switches retaining $U,V$ give its oriented edges, and **both ends** of the added edges cancel by the cycle equation. The remaining seven switches must be estimated.

Each old sum has absolute grade at most 281. Choose the new residual pairs at all these pencils simultaneously as in §4.2. Their entries have absolute grades at most 561, using 280 for the bound on cyclic differences. In the model the chosen heavy grades are $-D,D$, the light grade is zero and $S=t=m=n=0$. The six mixed switches have model energies $6D^2$ for the four replacing a heavy row and $12D^2$ for the two retaining both heavy pairs. The latter have just been accounted for by coning. The three switches of (3) have energies $6D^2,6D^2,2D^2$ by substitution.

For safety use $11D^2$ as upper bound on the seven model energies. The old pair sum errors are at most 700, the two new sum errors at most 281 and the error in $M$ at most 562. Thus every completing mark $M-p_i-p_j$ differs from its model value by at most 1962. All entries have error at most 2000. Orthogonal centering cannot increase the error norm. Therefore
$$
                  \sqrt W\le\sqrt{11}D+6000
                              <\sqrt{12D^2-100}\qquad(D\ge10^5).
$$
This removes the block at the cost of terms strictly below $W_*-100$. No new block satisfying (4) can occur among them. This finishes the extreme-pair step.

## 5. Minimum rows at the maximum

Assume some terms still have energy $W_*$ after §4. Normalize their grade sums to $m=0$ or $1$ by integral translation and inversion. Minimum rows have grades $(0,0,m)$. There are at most two such rows per triple. Group by actual pencil and the ordered list of nonminimum rows, up to the signed identifications. Move minimum rows first.

Deleting a minimum row determines the pencil from the remaining two fibres. Any missing row has at least that minimum energy. Thus every term of $b$ meeting this deletion is at $W_*$ with the same nonminimum list. As in [the signed block argument](BALANCED.md#3-which-rows-meet-at-the-maximum), average over the stabilizer including the permutation sign on that list. A translation preserving a pencil belongs to $E[3]$, so this is finite. We obtain a literal cycle in minimum rows, including augmentation when there is just one.

For one minimum row split the cycle into differences against one fresh minimum fibre. For two, cone the cycle to a fresh minimum fibre to express it as a sum of triangles. In both cases choose the new fibre through a fresh independently graded point $w$ of grade zero, with balanced split at this pencil by §2's single-pencil argument. Use $w$ itself as its selected mark. Select one grade-zero point in each old minimum row, consistently on repetition. Below we explain the finite additional exclusions on $w$.

### 5.1. A strictly decreasing choice off the minimum faces

In each difference or triangle take the three rows to be the first minimum row and two rows $A,B$. Select uncentered grades $0,a,b$. When there are two minima put the other one in $B$ and take $b=0$. Keep the choices on the fixed nonminimum rows constant. Append a common fresh point of grade $t=0$ to each triple of this small cycle, using balanced splits at all ends. Put $R_A,R_B$ equal to half the squared difference of the two residual grades in the corresponding rows. Write $P$ for the residue of $a+b$ in $\{0,1\}$ modulo two. Here $S=a+b-m$, $e=m/2$ and $f=P/2$. Substitution in (2) at $n$ gives in row order
$$
 \begin{aligned}
 Z&=((a+b)^2-P)/2,\\
 X&=a(m-b)+(b^2-m-P)/2+R_A,\\
 Y&=b(m-a)+(a^2-m-P)/2+R_B .
 \end{aligned}
$$
In (3) the corresponding three decreases are
$$
             -ab+m(a+b)-m+R_A+R_B-P/2,\qquad Y,\qquad X.
$$
All six are strictly positive in the following cases.

- $a\ge 1+m$, $b\le-1$ and $|a+b|\ge2$. Here $a(m-b)$ and $b(m-a)$ are positive and the first expression of (3) is $(a-m)(m-b)+R_A+R_B-P/2$.
- $a\ge4$, $0\le b\le m$ and $R_A\ge2$. The terms involving $R_A$ pay the rounding losses. In $Y$ the quadratic term dominates $a$.
- With two minima take $a\ge4$ for $m=1$. For $m=0$ take $a\ge2$ and $R_A\ge2$. These assertions follow on setting $b=0$.

At $m$ the auxiliary row is minimum. Thus the first three inequalities of (2) are strict except for replacement of a minimum row. The original switched end at $n$ is regular since each of its row energies exceeds that of its auxiliary fibre by the displayed strict inequalities. For a tied replacement at $m$ the other end is **also regular**. Indeed the removed mark and $t$ both have grade zero, so the two residual grades are $0,m$ in either case. The new triple has the same numerical array before the switch up to ordering, with the same selected grades. Hence the opposite array has exactly the same grades as the original switched end. Its actual labels may differ.

At the $m$ ends the tied replacements cancel by the alternating cycle equation on minimum rows, since the appended fibre is common. This is the ordinary identity for deleting from a cone, including the augmentation in a difference. Thus subtracting the quartics leaves only regular triples at $W_*$ from this cycle. Only the entire subtraction, including all opposite ends and smaller terms, is used as a relation in $K$.

### 5.2. Existence of the choices

For two minima the remaining row has large width. When $m=1$ its largest entry is at least four. When $m=0$ the two successive gaps cannot both be less than two. Select the extreme opposite a gap of at least two, using inversion if necessary. Both extreme magnitudes are at least two by the sum and $W_*$.

For one minimum suppose the first choice fails in both row orders. A nonminimum row has a negative and a positive entry. At least one row has maximum $P_1\ge100$, since otherwise all entries are between $-198$ and 99. Name that row $A$. Every negative of $B$ lies within one of $-P_1$. Thus its maximum $P_2\ge(P_1-1)/2$. Every negative of $A$ lies within one of $-P_2$. Likewise every entry above $m$ in $A,B$ is within two of $P_1,P_2$ respectively.

Let $i,j$ count entries above $m$ and below zero in $A$ and $k,l$ the corresponding counts in $B$. Each is one or two. The sums give
$$
          |iP_1-jP_2|\le7,\qquad |lP_1-kP_2|\le7 .
$$
Thus $|ik-jl|P_1\le28$ and $ik=jl$. Either both rows have a middle entry in $[0,m]$, or their counts are $(1,2)$ and $(2,1)$ in some order. In the first case choose $a=P_1$ and the middle entry of $B$ as $b$. The other two entries in $A$ differ by at least two. This gives the second choice.

In the last case let $r$ be the sole large positive of one row and $s$ the sole negative of the other, writing their grades here. Then $|r+s|\le1$ and the two remaining entries of each row differ by at most two, by failure of the first choice. If $R_1,R_2$ are half the squared differences of those remaining entries,
$$
            W_*-\tfrac34(r-s)^2
            =\tfrac34(r+s)^2-m(r+s)+m^2+R_1+R_2\le 6.75 .
$$
This was removed in §4. Hence one of the choices always works.

### 5.3. Simultaneous balanced splitting

It remains to justify the common auxiliary point used in §5.1. In all choices $S\ne0$, so the other pencils have sums of grade different from $m$. The old pencil and any one opposite pencil cannot both be cyclic since the three residual sums have different grades in at least two positions, by §2.

In a difference or triangle there is just one triple without $w$. For each triple involving $w$ the opposite pencil has actual sum $2m-a-b-w$, writing actual selected points and using $a,b$ for the other two. It contains completions of two fixed residual pairs with distinct sums. By [varying the pencil](SPLIT-GRADES.md#4-varying-the-pencil-through-two-fixed-pairs) exclude finitely many $w$ to ensure that each such opposite pencil has no triple fibres. In particular these pencils are noncyclic. Their sums are distinct as actual points since in a triangle the two old minimum marks lie in different fibres. The [simple character calculation](SPLIT-GRADES.md#2-distinguishing-the-quadratic-covers) therefore distinguishes them even when their sum grades coincide. Their sums differ modulo torsion from the opposite sum on the old triple by independence of $w$ over the original data. Thus all noncyclic characters in this small cycle are distinct by [RESIDUAL-GRADES §2](RESIDUAL-GRADES.md#2-equal-characters-force-equal-sums-modulo-torsion). There is at most one cyclic pencil. This permits exactly the simultaneous balanced splits required, one common auxiliary point per difference or triangle. Different cycles may use different auxiliary points.

## 6. Termination and scope

Subtract the quartics in §4, then those of §5. Each subtraction preserves membership in $K$. The part still at the maximum is killed by $\pi$ separately since switches preserve $W$. Apply §3 to it. Each stage uses finite lists, finite linear systems and finitely many geometric choices. The maximum is a nonnegative integer and decreases strictly. Iteration proves the theorem.

The initial attempt to use only cancellation at the old ends of the quartics in §4 would have left two uncontrolled opposite ends. The incidence argument and slot cones are essential to this proof.

**Open.** The terminal bound is on one scalar grading. Its sublevel set includes every pure torsion configuration at $W=0$, and arbitrary points in the kernel of the extended grading. Neither support size nor the number of auxiliary labels is bounded. Rescaling a functional changes the required extension and the output. The [full-rank moving result](LOW-SWITCHES.md) concerns already closed lifts and introduces new points as well. These descents do not give a common terminating order. The missing assertion for this route is that every remaining $b_0$ is in $R_5$, or that other full boundaries kill its image. The [all-weight test](CLOSURE.md) is a further question.

From the repository root with [the engine configured](../HANDOVER.md), run

    .venv/bin/python -B roadmap/elliptic_energy.py --engine

Omit the flag for the exact local replay. The native run also checks the tree ranks and both full and restricted incidence ranks with Encabulator 2. The arithmetic tests supplement the geometric arguments above.
