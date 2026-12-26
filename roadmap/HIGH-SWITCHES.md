# Reducing every high marked switch

26 December 2026 · Research proof for review · [Height](BALANCED.md) · [Large axis](PRISM-DESCENT.md) · [Certificate](evidence/peak-switch/solve.json) · [Generator](elliptic_peak.py)

Use the signed rational switch space for $E/\overline{\mathbb Q}$, modulo simultaneous translation and odd under inversion. Keep the notation of [the exact sequence](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation), especially $N=\ker\delta\cap\ker\rho$. We may subtract both quartic lifts and elements of $N$. The latter freedom is necessary by the [volume example](PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift).

**Theorem.** Take any finite $h$ with $\rho h=0$. Choose $r\ge1$ integral grade coordinates on its pair sums and pencil parameters as in [BALANCED §1](BALANCED.md#1-integral-grades). Extend grades to new labels as needed, retaining their prescribed values on the entire old finite span. There is a terminating reduction
$$
      h=\theta z+k+h_0,\qquad k\in N,\qquad \rho h_0=0,
      \qquad H(e)<6\cdot 10^{15}r\quad(e\in\operatorname{supp}h_0).         \tag{1}
$$
All chains here are **finite**. The constant is generous to simplify the estimates. There is no bound here on the number of geometric labels or on their arithmetic heights. In particular torsion is invisible to the grading. Equation (1) does not solve the [initial lift problem](COMPANIONS.md) or prove that the bounded remainder vanishes.

## 1. Two patterns

Write $u=\sqrt r$, let $H_*$ be the maximum height, and put $D=\sqrt{H_*/60}$. Assume $D\ge10^7u$. Use a vector $A$ of norm at most $D$ which can vary with the block being removed. For estimates, a grade within $10^5 u$ of a specified vector will be called close to it. All estimates use Euclidean norms.

The height is
$$
 H=30(\sum_i\|p_i\|^2+\|m\|^2+\|n\|^2)-25\|s\|^2+\sum_j d(s_j)^2,
 \quad s=\sum p_i=m+n,\quad d(t)=\operatorname{dist}(t,6\mathbb Z).
$$
Write $C=(s-3p_1)/2,\ \alpha=(p_2-p_3)/2,\ \beta=(m-n)/2$. Then
$$
                H=60\|\alpha\|^2+60\|\beta\|^2+20\|C\|^2+\sum_j d(s_j)^2. \tag{2}
$$

Every pentad used below has two distinguished pairs $X,Y$ of sums close to $A,-A$ and three other pairs of small sums. We use its ten switches in three groups.

- **One switch on the three small sums.** Its two pencil parameters are close to $A,-A$. We call this pattern I.
- **Three switches containing both $X,Y$.** The third sum and the two parameters are small. We call this pattern II.
- **Six mixed switches.** Each has one pair sum close to $\pm A$ and two close to zero. One parameter is close to the same $\pm A$ and the other to zero. All six have height strictly less than $H_*$.

For the last assertion the unrounded part is a positive semidefinite quadratic form on the sum constraint by (2). Its square root is a seminorm. On the exact mixed pattern its value is $\sqrt{35}\|A\|$. On the error its value is at most $\sqrt{150}\cdot10^5u$ by dropping the negative term. Thus even including the rounding, $\sqrt H\le\sqrt{35}D+\sqrt{150}\cdot10^5u+3u<\sqrt{60}D$. We check the actual sizes below. In each pentad the completion parameters on a triple are $M-p_j,M-p_k$ at the omitted positions, where $2M$ is the sum of all five pair sums.

## 2. A correction that preserves every marked equation

First handle a switch of pattern I under an **additional** condition. Suppose each individual entry of its three residual pairs has integral grade close to zero. Suppose its first pencil sum $m$ and the three selected marks have integral grades close to $A$. Reversing the switch permits interchanging the ends. We claim the switch is a sum of strictly lower terms modulo $N$.

Start with the [formal switch orbit](MARKED-PAIRS.md#3-the-span-of-all-changes-of-lift) on the rows
$(e_1,e_2,-e_1-e_2)$, $(e_3,e_4,-e_3-e_4)$, $(e_5,e_6,-e_5-e_6)$.
Select the last entry in each. For every flag take the three integral forms $l_i$ equal to three times its selected entry minus the sum of its row. Evaluate the forms with all $e_i=-1$, obtaining $v_i$. The [enumeration](elliptic_peak.py) checks that
$$
                Q=6\sum v_i^2+(\sum v_i)^2
$$
is independent of the flag used for a signed switch coordinate. Every form has sum of absolute coefficients at most ten, checking **both** ends.

| $Q$ | 972 | 567 | 324 | 243 | 0 |
|---|---:|---:|---:|---:|---:|
| Coordinates | 15 | 180 | 180 | 120 | 45 |

At each of the 40 signed triple representatives, each choice of two rows and each of the nine slot choices on those rows, sum the signed flag weights over the third choice. The resulting 1,080 rows have rank 496. Append the 15 coordinate rows with $Q=972$. The new rank is 511. The [exact solution](evidence/peak-switch/solve.json) on 134 coordinates has zero two-row sums and gives the original oriented switch on these 15 coordinates, zero on the other fourteen. The ordinary replay substitutes every coefficient in all 1,095 equations.

These sums kill $\rho$ even before collecting different triples at a pencil. Summing over the other choices kills $\delta$. To specialize, center the three original rows by a common third of $m$ and substitute their six residual entries for the $e_i$. This defines the required map on the signed orbit by the [integral substitution argument](SWITCHES.md#3-exactness-at-the-incidence-space). Repeated choices are added with multiplicity. A trivial switch vanishes. The specialized vector belongs to $N$. All complete entries after undoing centering are integral in grade since the replacements use sums and differences of the original points and commute with translation.

For the estimate, the value of each centered input generator differs from $-A/3$ by at most $(4/3)10^5u$. At any switch the square root of the unrounded height is
$$
         \sqrt{\frac59\left(6\sum_i\|l_i\|^2+
                                       \left\|\sum_i l_i\right\|^2\right)} .
$$
Indeed $l_i=2m-3p_i$ in that switch's own coordinates. At the ideal input $-A/3$ this norm is $\sqrt{5Q/81}\|A\|$. The change is at most $\sqrt{15}\cdot(40/3)10^5u$ by the coefficient bound and Cauchy–Schwarz. For $Q\le567$ this gives
$$
              \sqrt H\le \sqrt{35}D+\sqrt{15}\cdot(40/3)10^5u+3u
                     <\sqrt{60}D .
$$
Subtracting the specialized solution proves the claim, even when the original switch is only an intermediate term above the old maximum.

## 3. Cones at a fixed pair of divisors

Keep the actual two divisors $X,Y$ fixed, with sums $p,q$. Work first with ordered representatives before the signed quotient. A switch on $X,Y,W$ with parameters $m_i,m_j$ is determined by these parameters. Use the extra points
$$
       a_i=p+q-m_i,\qquad a_j=p+q-m_j .
$$
Indeed at the pencil through $X,Y$ of sum $m_i$ the third fibre has mark $a_j$ by $m_i+m_j=p+q+s(W)$. Thus $W=R_{ij}$ is the fibre through $a_j$ with that point removed, of sum $m_i+m_j-p-q$. Here $s(W)$ denotes the ordinary sum. The two rows on $X,Y$ in $\rho$ give the ends of the directed edge between the parameters with opposite signs.

For a finite cycle of such edges cone at a common fresh parameter $m_0$, using $a_0=p+q-m_0$. The [quartic through $X,Y$](QUARTIC-SWITCH.md#1-data-for-the-five-cube) exists on every triangle $i,j,0$. Indeed the axes of the old edge satisfy the two-point exclusions by the [switch extension](QUARTIC-SWITCH.md#4-extending-a-switch-by-a-fresh-fourth-mark). The line condition excludes the old third fibre at $m_i$, and all the remaining exclusions on $a_0$ are finite. Its five pairs are
$$
                     X,\quad Y,\quad R_{ij},\quad R_{i0},\quad R_{j0}.
$$
The three switches containing $X,Y$ give exactly the three edges of the triangle with their cyclic signs up to a common sign. This follows already from $\rho\theta=0$ on $X,Y$ since the three parameters are distinct. Choose that common sign to reproduce the original edge. All new edges incident to $m_0$ cancel by the cycle equation.

If the edge sum was obtained by taking the three edges from one quartic, the cone uses three other quartics. Subtracting them from that quartic cancels **every** term containing both $X,Y$. This leaves the original switch on the three other pairs, three more switches of pattern I each retaining just one of these pairs, and the mixed terms. We will also use this construction for a cycle of four edges.

For the sizes, assume $\|p-A\|,\|q+A\|\le1000u$ and $\|m_i\|\le5000u$ for the old vertices, and give $m_0$ grade zero. In this paragraph the same letters denote grades. Every $R_{ij}$ has sum of norm at most $12000u$. The total $M=m_i+m_j+m_0-p-q$ has norm at most $12000u$. The two parameters of pattern I are within $13000u$ of $\pm A$, and its selected marks are within $25000u$ of the corresponding sign. In mixed switches the parameters lie within $24000u$ of the required vectors. Hence the mixed terms are strictly lower by §1.

When the pencils at the old vertices have no triple fibres, use [simultaneous prescription](SPLIT-GRADES.md#1-simultaneous-prescription) to choose $a_0$ of grade $p+q$ so that every $R_{i0}$ has **both entries** of integral grade. Give one entry grade zero and the other the required sum. For these new pairs that sum has norm at most $7000u$. The hypotheses use distinct *actual* parameters, with duplicates collected first. The numerical grades need not be distinct. Without simplicity of ramification one can still use the cone with the indicated grade by torsion shifts, controlling only the pair sums.

## 4. Removing pattern I with arbitrary internal labels

It suffices here to start from a switch on three pairs of integral sum grades $p_i$ of norms at most $50u$, with $m,n=s/2\pm A$. We need no assumptions on the individual entries. All auxiliary grades below refer to the uncentered coordinates unless specified.

**First use of the cone.** Extend the switch by [a fresh mark](BALANCED.md#2-all-ten-switches-in-a-quartic) of grade zero, giving the other two pairs $X,Y$ of grades $m,n$. The three pencil sums for the edges through $X,Y$ are $M-p_i$, with $M=s-t$ and $t$ the fresh point, as actual labels. These three pencils have **no triple fibres** for generic $t$. Each contains the completions of two fixed original pairs, so apply [the varying pencil lemma](SPLIT-GRADES.md#4-varying-the-pencil-through-two-fixed-pairs). Torsion shifts suffice to avoid the finitely many exceptions. Their parameter grades have norms at most $100u$.

Cone those three edges as in §3 with $m_0$ of grade zero. The six mixed terms of the first quartic already satisfy §1, and those of the new quartics satisfy §3. Hence modulo quartics and lower terms we have replaced the switch by three switches of pattern I, each retaining one old divisor $U$ and two new ones $V,W$. The new sums have norms at most $50u$ since $s(R_{i0})=m_i-p-q$ has grade $-p_i$. Both entries of each new pair have integral grades of norms at most $50u$. The half-difference of the parameters is still $\pm A$, since the two omitted pairs are $X,Y$.

**Removing the last uncontrolled pair.** Distinguish $U$ and center at a half of its sum off its support, of grade $P/2$ where $P$ is the uncentered sum grade of $U$. In the [link](PAIR-LINK.md#2-the-graph-and-the-good-cubes), translate the square on $V,W$ to its inversion using [four directions](FOUR-DIRECTIONS.md#1-statement). In the exceptional case of an already inverted square the switch is zero. Otherwise prescribe the following grades in the notation of that lemma.

- Give the ordinary sum $r$ of the middle base $z$ centered grade zero. Its opposite has centered sum grade $\omega-\nu$ where $\nu,\omega$ are the centered sum grades of $V,W$.
- Take grades of $a,d$ nearest zero in $P/2+\mathbb Z^r$ (here the exponent is the dimension). The two remaining grades are forced by $a+b=-\nu,\ c+d=-\omega$. All four lie in this coset and have norms at most $101u$.
- On both middle pairs $Z,Z'$ give one entry uncentered grade zero and the other the required uncentered sum. These sums have norms at most $150u$. The final two even pairs are the reflections of $V,W$ in the sum of $U$, hence also have controlled integral entries.

In each prism the five pairs are $U$, two small pairs from an even step, and two large pairs $X,Y$ from the adjacent odd step. Indeed the four even vertices of a link cube give the four other divisors. The large pair grades come from the original centered odd sums shifted by $a$, or the final centered odd sums shifted by $-d$, then restored by adding $P$. Thus their grades are integral within $1000u$ of $\pm A$. The five pair grades have total twice the pentad parameter $M$, whose grade is integral since any one pencil sum and the omitted pair sum give it. In more detail the even-step pencil grades are integral, and the original integrality on even vertices is preserved by two successive shifts. The three small sums have norms at most $150u$. Hence $\|M\|\le(2000+450)u/2$, and the three vertex parameter grades for the edges through $X,Y$ have norms below $5000u$. All six mixed terms are strictly lower.

**Ramification for the next cone.** We need the old pencil parameters through the two large divisors at each odd step to have no triple fibres. For the first prism, the three relevant pencils each contain two of the three fixed small pairs of the starting switch. Their sums vary nontrivially with $a$. Indeed the large pair sums are the two odd sums shifted by $a$ in centered coordinates, so $M$ varies by that same shift. Equivalently use the explicit total in [PAIR-LINK §3](PAIR-LINK.md#3-quartics-at-the-fixed-pair). Apply the varying pencil lemma to all three. For the second prism keep $a$ fixed and vary $b$. The two large pairs are now fixed. Two of the pencils are the completions of $U,X,Y$ already used in the first prism. The third has sum $M-P$ in uncentered grades, and as an actual point its parameter varies by the shift in $b$, since both middle pairs vary by that shift in their sums. Apply the same lemma now to $X,Y$. These are nonempty open conditions on the ordered directions $(a,b)$ after excluding degeneracies. Indeed concurrence and existence of a triple fibre are algebraic tests, the latter by testing the finitely many thirds of a parameter. Starting from the final square with directions $-d,-c$ gives the other two prisms. The four-direction lemma permits these open conditions at once.

**Cancellation.** Orient the four whole quartics by the prism boundaries. The opposite squares at $U$ telescope to the difference of the original switch and its inversion, twice the original switch up to sign. In each consecutive pair of prisms around an odd step, the terms through both $X,Y$ are two edge triangles. Their shared edge with $U$ cancels by this telescoping. Thus the four remaining edges form a cycle at $X,Y$. Each has as third divisor one of the controlled even-step pairs. This argument takes place on literal labels before projecting the terms.

Cone that cycle using §3 with control of the new entries. Each resulting pattern I term now has three controlled pairs, one from an even step and two newly introduced. Their entries and selected marks meet §2 by the bounds in §3. Consequently each can be removed modulo $N$ and lower terms. This accounts also for the terms away from $U$. Divide by two to finish the reduction of pattern I.

## 5. Removing pattern II at the maximum

Suppose a maximum term has $\|C\|\le3.5u$ and $\|\beta\|\le4u$. Take $A=\alpha$ in (2). Translate by an integral grade so the first sum has each component of magnitude at most one. Call the other two divisors $X,Y$ and their grades $p,q$. Thus
$$
       \|p-A\|,\|q+A\|\le4.5u,\qquad
       H_*-60\|A\|^2\le(20\cdot3.5^2+60\cdot4^2+9)r=1214r .
$$
Take the block of terms containing these same two divisors, allowing exchange, inversion and translations **of integral grade** between integral representatives. These are precisely the changes allowed between integral switch representatives by [BALANCED §1](BALANCED.md#1-integral-grades). In particular all contributions meeting a marked row through the two divisors stay in this block, since the row retains a pencil parameter. This convention avoids inferring integrality of a translation from a pair sum alone.

Every term of the block has the same $\alpha$ up to sign when the third divisor is placed first. Thus its $\|C\|\le8u,\ \|\beta\|\le5u$ by (2). Its third sum is $(p+q)/2-C$, of norm at most $12.5u$, and its two parameters have norms below $16u$ since their mean is $3(p+q)/4-C/2$. Consequently the two large divisors are intrinsically distinguished by their mutual sum difference. No term contains a second occurrence of this block since the two other differences have norms at most $\|A\|+17u<2\|A\|$.

Order the two divisors and average over the finite stabilizer of the unordered pair with the signs of exchange and inversion. The $\rho$ equations at their rows give a literal edge cycle as in §3. Indeed each edge through $X,Y$ has just these two rows on them, and all identifications of such rows preserve the unordered pair. This works also for a stabilizer killing an individual row. Cone this entire cycle with parameter of grade zero. No control of individual entries is needed here. Each resulting pattern I term has three pair sums of norms at most $41u$, by $s(R_{ij})=m_i+m_j-p-q$. Its parameter half-difference is $\pm A$. Apply §4 to each of them. This eliminates the whole block and introduces only strictly lower terms after all corrections.

## 6. Termination and scope

Start each level by the [regular cancellation and isolated-pair reduction](BALANCED.md#6-the-surviving-cases). If terms of height $H_*$ persist, each admits an ordering with $\|C\|\le3.5u$ and at least one of $\|\alpha\|,\|\beta\|,\|\alpha+\beta\|,\|\alpha-\beta\|$ at most $4u$.

- For either of the last two use [large-axis cancellation](PRISM-DESCENT.md). Its threshold is below the present one.
- For small $\beta$ use §5 on the whole indicated block.
- For small $\alpha$ take $A=\beta$. Translate as in §5 to make $\|p_1\|\le u$. Since $p_2,p_3=p_1+C\pm\alpha$, all pair sums have norms below $50u$. Apply §4.

After each completed operation the sum remains $\rho$-closed, and at least one maximum term is gone without new terms of that height or higher. For steps involving blocks use the current sum, including all its lower terms. Thus the lexicographic pair of maximum height and number of maximum terms decreases until (1) holds or the sum is empty. The requested fresh points exist by the cited lemmas. One can retain a finite spanning list of old points, add fresh independent labels as specified there and otherwise use rational combinations and torsion shifts. In a step where only a sum is used, no grade for the individual summands has to be fixed in advance. If needed extend any consistent grading over a larger finite span by linear algebra. For a finite input the proof can also be used existentially followed by enumeration of finite witnesses, with rational linear relations between algebraic points certified by clearing denominators modulo torsion.

For a concrete consequence, the image of $\delta(\ker\rho)$ modulo $R_5$ has representatives coming from finite closed lifts of bounded height for each prescribed initial grading, with the extensions above. A nonzero remainder might also be killed by further changes of lift. Bounded height for one grading does not give a finite-dimensional search space. In particular rescaling and repeating the theorem changes the auxiliary labels and supplies no common terminal lift of height zero.

## 7. Reproduction

    .venv/bin/python -B roadmap/elliptic_peak.py
    dest=$(mktemp -d)/peak-switch
    .venv/bin/python -B roadmap/elliptic_peak.py --generate "$dest"
    diff -r roadmap/evidence/peak-switch "$dest"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/{solve,matrix,target}.json
    .venv/bin/python -B roadmap/elliptic_prism.py
    .venv/bin/python -B roadmap/elliptic_cones.py

The [new solve](elliptic_peak.py) certifies the finite calculation in §2. The [signed cone replay](elliptic_cones.py) checks 18 formal examples of the three-edge cone, the four successive oriented prisms, the two four-edge cones and the remaining heights, keeping auxiliary rows. The [prism replay](elliptic_prism.py) tests the other two exceptional alternatives as described in [PRISM-DESCENT §5](PRISM-DESCENT.md#5-arithmetic-replay). The geometric constructions and the induction are written arguments for review.
