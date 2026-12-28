# Reducing elliptic five-point cycles to degree three

28 December 2026 · BS107–111 · Research proof for review · [Replay](degree_descent.py) · [Bar inputs](TWISTED-LISTS.md#6-a-finite-trace-test-for-the-remaining-elliptic-inputs)

Let $X$ be a smooth elliptic curve over $k=\overline{\mathbb Q}$ and $F=k(X)$. Write $P_r$ for the rational alternating lists of $r$ distinct points of $\mathbb P^1(F)$ modulo simultaneous projectivities over $F$. Repeated points give zero. Use alternating deletion $\partial$ starting with plus. The degree of a quadruple is the degree of its cross-ratio as a map on $X$, zero for a constant. All six choices give the same degree. For longer lists use the largest degree of a quadruple. Write $P_r^{\le d}$ for the resulting filtration.

**Theorem.** For every $d\ge4$,
$$
 \ker(P_5^{\le d}\longrightarrow P_4^{\le d}/P_4^{\le d-1})
 \ \subseteq\ P_5^{\le d-1}+\partial P_6^{\le d}.
$$
Consequently **every** five-point cycle is homologous to a cycle of degree at most three. This includes all the dense full-trace-field inputs of BS99–106. Section 5 gives an explicit cost and describes the remaining cubic equation. The proof uses the genus-one hypothesis. It leaves the degree-three kernel to be filled.

## 1. The input and the model

For the application use the projective simplex comparison of [TRANSGRESSION §3](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two), including [KRS Lemma 6.1](https://arxiv.org/pdf/2606.23863#page=68) and [Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102), an unrefereed input. It gives
$$
 K_4^{(2)}(F)_{\mathbb Q}
 \simeq H_4(\mathrm{PGL}_2(F))/\operatorname{im} H_4(F^\times)
 \simeq \ker(\partial:P_5\to P_4)/\partial P_6 .
$$
On homogeneous group chains evaluate the partial products at one common point, then alternate. Thus one may work directly from the original bar inputs. No splitting of their joint transport group is needed. This changes presentation on homology. It does not preserve the support of a twisted chain.

Choose a rank-two bundle $B$ with generic fibre identified with $F^2$. A rational point of the projective line gives a saturated line $L_i\subset B$ by intersection at the local rings. Put
$$
 h_i=\deg(B)/2-\deg(L_i).
$$
All heights are integral or all half-odd-integral. Twisting the whole model by a line does not change them.

- **Contacts.** The determinant of $L_i,L_j$ vanishes at their coincidences, with total multiplicity $h_i+h_j\ge0$. The cross-ratio of four points is a quotient of products of two determinants each. Their common line bundle has degree the sum of the four heights. The two products have a common zero precisely at a fibre containing a coincidence of at least three of the four points. Thus the sum is an upper bound and equality holds in the absence of such a triple.
- **Modification.** Take the kernel of evaluation at a fibre modulo a line in that fibre. The degree of $B$ drops by one. Lines through the chosen direction keep their degree. Every other line loses one. Hence heights change by $-1/2$ and $+1/2$ respectively. Locally this uses the basis $e_1,t e_2$ with $t$ a uniformizer and $e_1$ lifting the chosen direction. Reversing the change is another such move up to twist.
- **Balance.** Call a model balanced for a list if it has no triple coincidence anywhere. For five points modify toward any triple until none remains. The sum of the five heights drops by at least $1/2$ each time and is nonnegative by the pair inequalities. In the balanced model the degrees of the five faces are exactly the sums with one height omitted.

We use two elementary line facts. In even degree there is a line of height at most zero. Normalize the bundle to degree zero and twist up by a point. By Riemann–Roch there are two independent sections. If they span only a line generically, its saturation has degree at least two by Riemann–Roch on the elliptic curve. Otherwise their determinant has degree two and has a zero. A nonzero combination vanishes there. Untwisting gives the assertion. In odd degree normalize to degree one. Every line of degree zero maps nontrivially into the bundle by Riemann–Roch. Saturate. This gives height at most $1/2$, and infinitely many choices of height $1/2$ if no negative height occurs. Negative height is unique when it occurs by the pair inequality.

Here is a useful exclusion. Three different lines of height $1/2$ disjoint from a line $N$ of height $-1/2$ must coincide somewhere with one another, all three together. Each splits the quotient $B/N$. Their differences are sections of the same degree-one line $\operatorname{Hom}(B/N,N)$, whose nonzero sections have the same zero.

## 2. Comparing all strict extensions

Fix an ordered four-list $x$ of degree $d$. Call a fifth point $y$ strict if $x$ is the only face of degree $d$ and all the others are lower. Equivalently some balanced model **of $x$** satisfies
$$
                     h_y< a=\min_{i\in x} h_i .
$$
Use a balanced model of the five points for necessity and the upper bounds for sufficiency. Write the fifth point last, so its deletion has sign plus. If $y,z$ are strict and every quadruple consisting of two points of $x$ and $y,z$ has degree below $d$, then
$$
                  [x,y]\equiv[x,z]\pmod{P_5^{\le d-1}+\partial P_6^{\le d}} .
$$
Indeed use $[x,y,z]$. This costs one six-list and at most four lower five-lists. Coincident choices require no move.

**The models of $x$.** Up to scalar lattices these form a finite box. Here are details accounting for multiplicities. At one place the local models are homothety classes of lattices. Any three distinct generic directions admit a unique class where all three reductions differ. In coordinates $\infty,0,1$ this follows by taking primitive columns for the first two as basis and using the unit ratio for the third. For four points choose an order and normalize to $\infty,0,1,u$. If $u$ avoids $0,1,\infty$ in reduction the balanced class is unique. Otherwise permute so $v(u)=l>0$. In the affine coordinate $z/t^j$ the classes for $0\le j\le l$ are balanced. One pair has remaining contact $l-j$, its complement $j$.

To check exhaustion, the reductions in a balanced class are either all distinct, one pair and two singles, or two pairs. The ratio of determinant products records the partition with positive contact, and the order $l$ is the sum of the two opposite contact orders. Indeed the other two products are units in primitive columns. For the indicated partition the disjoint directions $0,\infty$ therefore give a basis. In that basis the coordinate is a scalar times $z$, with valuation of that scalar between $-l$ and zero. This also proves uniqueness when all three products are units. At different places the lattice choices are independent by intersecting the prescribed local lattices inside the generic fibre, with changes at just finitely many places. Homotheties amount to a line twist.

There are three axes of totals, one for each partition into complementary pairs. Each has total length $d$ from one of the fibres $0,1,\infty$ of a cross-ratio. In one orientation the three coordinate sums are
$$
                  h_0+h_1,\qquad h_0+h_2,\qquad h_0+h_3.
$$
The opposite totals are their complements in $d$. These determine the heights since $\sum h_i=d$. A step toward any contacting pair decreases that pair's total by one and increases the opposite total by one. The new class stays balanced for $x$.

**Connectivity.** Call a balanced model interior here if its four heights are integers at least one. At each such model choose any auxiliary line of height at most zero. It is strict. Two interior models at box distance at most two give equivalent extensions. In the first model the other auxiliary line has height at most one. A mixed quadruple has degree at most $d-2+0+1<d$.

From any interior model transfer one unit from any $h_j\ge2$ with $j\ne0$ to $h_0$. Modify toward $(j,k)$ and then $(j,l)$ for the two remaining indices $k,l$. Both contacts are available since the two totals are positive and in different axes. This reaches $(d-3,1,1,1)$ in at most $d$ transfers. Such a model exists for every $d\ge4$ by the box description. At fixed totals any two positions are connected by transferring one contact unit at a time between two places of the same axis. Each exchange costs distance two and keeps all four final heights unchanged. At most $3d$ exchanges suffice.

For a general strict extension take a balanced five-point model. Then $-a\le h_y\le a-1$, so $a\ge1/2$. In the integral case compare directly to a chosen low line. In the half-odd-integral case at least two heights of $x$ are at least $3/2$. Otherwise three heights are $1/2$ and $h_y=-1/2$, contradicting the exclusion in §1. Modify toward the two largest heights to reach an interior model. Its low line has height at most $1/2$ in the old model. The mixed sum is at most $d-2a+(a-1)+1/2<d$. We have proved that all strict extensions compare to a fixed one in at most $4d+2$ moves. The same inequalities rule out strict extensions altogether for $d\le3$.

## 3. Separating tied top faces

Take a balanced five-list with increasing heights, allowing equality. A unique minimum gives a strict extension. In a tie write the heights as
$$
             (a,a,b,c,e),\qquad 0\le a\le b\le c\le e,\qquad d=a+b+c+e .
$$
Assume $d\ge4$. In this section we may use **trial** models with triple coincidences. Upper bounds for heights suffice when estimating degrees. A cone means adjoining a fresh point and using the signed six-list to replace the old term by its five other faces.

**Direct cone.** If the five heights are at least one and the four largest sum to at most $d$, choose a line of height at most zero in even degree or $1/2$ in odd degree. All quadruples using it have degree below $d$. Each output is therefore lower or strict. The same argument works for upper estimates if the new point is known to be fresh. For $a\ge1$ this finishes the split.

**Two large heights.** If $a=1/2$ and $c\ge3/2$, move once toward the last pair. If $a=0$ and $c\ge2$, move twice toward that pair. The available contact is $c+e$. Even after one step the remaining total is $c+e-1$. The upper estimates are obtained by lowering the last two by $1-a$ and raising the first three by $1-a$. They are all at least one and sum to $d+1$. If another line also follows a modification its actual height could be smaller. In these moves the first contact is free of any third point by balance. At that place the other three reduce to the reverse direction, separate from the chosen pair. A second contact at another place is unchanged. Thus the estimates here are exact.

**Two zeros.** When $a=0,c=1$, the case $b=0$ is impossible. Three zero lines are everywhere disjoint and trivialize the projective bundle, in which height one would give a degree-one map to the projective line. For $b=1$ the tuple is $(0,0,1,1,d-2)$. Move once toward the last two to get
$$
                   (1/2,1/2,3/2,1/2,d-5/2).
$$
Cone with a fresh line of height at most $1/2$ by §1. Omitting either entry of height at least $3/2$ gives degree below $d$. Otherwise the same two large entries remain. Modify toward them, which is possible by their positive total contact. This gives upper bounds at least one with sum $d+1$ as before. Use the following rule to cover a line following that modification or a negative auxiliary height.

**Rule for estimates.** Whenever a direct cone is invoked with integral upper estimates at least one of sum $d+1$, all actual heights are integral. Each unit lost reduces the total by one. If every actual height is positive use the direct cone. If at least one is nonpositive, omitting any other entry leaves sum at most $d-1$. Indeed the four retained upper estimates sum to at most $d$ and at least one retained entry has lost a unit. Thus at most one face has degree $d$. This rule will be used again in §4.

## 4. Four equal small heights

The remaining tuples are $(a,a,a,a,d-3a)$ with $a=0$ or $1/2$. Write $y$ for the last point. First take $a=1/2$. We will also use this case on a trial model.

**If the trial model is unbalanced**, modify once toward a triple. Three lows alone, with or without the high, would give three zeros and a one, impossible by §3. If all four lows coincide then modifying toward them gives degree at most $d-1$. A triple consisting of the high and exactly two lows gives $(0,0,1,1,d-2)$. This has total $d$. If still unbalanced, finish balancing. The total drops strictly below $d$, so there cannot be a tie at $d$, since in a balanced tie the minimum is nonnegative. Every operation preserves the generic points. Thus we get a lower term, a strict extension or the balanced two-zero case of §3. This also explains why no extra contact condition at a returned two-zero model is required.

**Balanced case.** For each low choose one place where it meets $y$. This is possible since the contact degree is $d-1$. The four places are distinct by balance. Modify toward these four contacts, once at each. In the resulting bundle $B'$ the four low heights are $3/2$ and the high has height $d-7/2$. Choose a fresh $z$ of height at most $1/2$. For $d=4$ the special choice below is required. Cone on $z$.

- **Omit a low.** Reverse just the modification for the omitted low. The three remaining old lows now have height one, $y$ has height $d-3$, and $z$ has height at most one. These bounds give §3's direct cone or its estimates rule.
- **Omit $y$.** Back in the original model $h_z\le5/2$. The new degree is at most four, sufficient when $d>4$.

**The return at degree four.** A generic height-$1/2$ choice on $B'$ would only reproduce the upper bound four. If a negative line exists take it. Then the returned degree is at most three. Otherwise prescribe that $z$ pass through a contact of two original lows. It has degree one and is away from all four changes. Modify $B'$ toward this prescribed direction and take a line of height at most zero in the even bundle. In $B'$ its height is at most $1/2$, hence exactly $1/2$. It must have passed through the prescribed direction or the change would have increased its height. It differs from $y$ by balance at this place and from all four old lows by height. On return either its height is below $5/2$ or a triple with $z$ occurs. In the latter case use the trial argument.

**Four zeros.** Use the same four separate changes, one at each contact of an old low with $y$. The changed heights are $(1,1,1,1,d-2)$. Take a fresh line of height at most zero. Omitting $y$ gives degree at most two in the original model. Omitting a low and backing up just its change gives three heights $1/2$, a fourth at most $1/2$ and a high $d-3/2$. If the fourth is smaller only its own omission can reach $d$. Otherwise this is the four-halves case just treated.

## 5. Descent, cost and the remaining equation

Use §§3–4 to replace each top term by lower terms and strict extensions, allowing six-boundaries. Every cone stays in degree at most $d$ by the bounds on all five new faces. The longest branch uses in order the four-zero cone, the four-halves cone, the two-zero cone and a direct cone. Thus at most $5^4$ leaves and $(5^4-1)/4$ cones suffice per term.

Now group strict extensions by the projective orbit of the unordered top face. Transport each to one ordering, carrying the sign. By §2 they all agree modulo lower terms and six-boundaries. If the face has an odd stabilizer compare the chosen extension to its transform under that stabilizer. The transform represents the negative after reordering, so half the comparison kills the extension. Otherwise the coefficient of the common extension is zero by the stated kernel condition. This proves the theorem, including for faces which already vanish on alternation.

For example, set
$$
 L=5^4,\qquad c_d=(L-1)/4+2L(4d+2),\qquad r_d=L+8L(4d+2).
$$
For $m$ input terms one step costs at most $m c_d$ six-lists and leaves at most $m r_d$ lower terms, allowing a second comparison per leaf for signs. Starting at degree $D$ gives a total cost at most
$$
 m\sum_{d=4}^D c_d\prod_{j=d+1}^D r_j .
$$
This bounds reduction in the projective complex. The [universal bar bound](LINEAR-LAYERS.md#5-a-support-bound-equivalent-to-the-full-target) has different quantifiers and must also fill the remainder.

**Normal form at three.** Every term of degree exactly three can be represented modulo six-boundaries and lower terms on a stable degree-one bundle by four lines of height $1/2$ and a line $y$ of height $3/2$. Triple coincidences are allowed here.

Indeed there are no strict extensions by §2. The balanced possibilities are $(0,0,0,0,3)$, $(0,0,1,1,1)$ and $(1/2,1/2,1/2,1/2,3/2)$ by the pair inequalities and exclusion of three zeros and a one. For the first use the four-zero cone of §4, which still works since $d-2=1$. For the second modify toward two of the ones. The resulting models have the stated heights whenever degree three persists, since a smaller fourth low would leave only a possible strict top. Twist to degree one. If a negative line exists, its height is $-1/2$ by the pair inequalities. All four low lines then split the same quotient and coincide together by §1. Modifying toward them lowers the bound to two. Hence the bundle is stable.

**Cubic rows.** Order the four lows and put $y$ last. Its deletion has degree two at most. For any three remaining lows indexed by $i,j,l$ put $D_i$ equal to the contact divisor of $i$ with $y$ and $p_{jl}$ equal to the contact of $j,l$. These have degrees two and one. The three distinguished fibres of the corresponding cubic cross-ratio are
$$
                    D_i+p_{jl},\quad D_j+p_{il},\quad D_l+p_{ij}.
$$
Use the determinant products of §1, with their order fixed by the ordered quadruple. If they have a common point the degree drops. Otherwise the three divisors recover the ordered cross-ratio with the prescribed target values, since zeros and poles fix it up to a constant and the third fibre fixes that constant. Thus the cubic equation is alternating deletion of one low, collecting **these actual triples of divisors**, with the signed permutations coming from the four-point order. The degree-two and constant rows must still cancel in an absolute cycle.

The balanced degree-two possibilities are four constants and a degree-two map in a trivial projective bundle, or five heights $1/2$. In the second case the same negative-line argument forces stability. These and the cubic terms, together with constant lists, suffice to generate cycles after descent. This is a restriction on generators of representatives. It does not assert that all relations among them occur in degree three.

## 6. Exact checks

Run from the root with the [pinned RE2 checker](SPLIT-FILLINGS.md#3-exact-exterior-row-test).

~~~sh
python3 -IB roadmap/degree_descent.py
python3 -IB roadmap/degree_descent.py --full --engine /path/to/RE2
~~~

The second command checks the integer height cases through degree 36, with heights doubled. It also builds every interior position in each displayed box. The length partition is used on each of the three axes. These are formal local models, whether or not a curve realizes the ramification pattern. Choose one low line per interior position. The next map sends each position to the same oriented top face. The columns are the two surviving terms of the six-list comparisons of §2 on this associated graded piece. The first run of the rank test freezes the first coordinate, the second allows every distance-two move. The checker verifies the kernel inclusion before computing the ranks. A corrupted sign must fail.

| Lengths per axis | Positions | Full moves | Frozen deficit | Full rank |
|---|---:|---:|---:|---:|
| 1,1,1,1 | 216 | 1,296 | 1 | 215 |
| 4 | 1 | 0 | 0 | 0 |
| 2,1,1 | 64 | 240 | 2 | 63 |
| 1,1,1,1,1 | 4,000 | 90,000 | 1 | 3,999 |
| 2,2,2 | 2,628 | 50,769 | 2 | 2,627 |
| 3,2,2 | 7,520 | 188,580 | 3 | 7,519 |
| 8 | 35 | 150 | 4 | 34 |
| 12 | 165 | 972 | 8 | 164 |

Every full deficit is zero here. These are exact checks of the top deletion calculation only. The geometric existence and the unbounded argument are in §§1–5. The cubic equation and the full conjecture are open.
