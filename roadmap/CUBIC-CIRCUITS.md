# Two-face circuits and four-fibre representatives

28 December 2026 · Research proofs for review · [Cubic rows](CUBIC-ROWS.md) · [Replay](cubic_circuits.py) · [Cyclic pencils](CYCLIC-FRAMES.md)

Let $X/k$ be elliptic over $k=\overline{\mathbb Q}$, $F=k(X)$. Use the rational alternating projective lists, modulo constants and translations, odd under inversion. Write $M=K_4^{(2)}(F)_{\mathbb Q}$. We use [degree descent §§1–5](DEGREE-DESCENT.md) and [the comparison and variation rule](CUBIC-ROWS.md#1-translation-and-families-for-projective-lists). All assertions about $M$ depend on those inputs.

- **Two faces.** Every cycle of five-lists of degree at most three in which each list has at most two cubic faces is a sum of six-boundaries and lower lists in this quotient. Here count faces before identification. This part is a chain assertion.
- **Four faces.** Up to the kernel of the value map one can use only four constants and a cubic function, together with the two-face lists. We prove the comparison of the two kinds of four-face list by variation. This gives a map to $M$ straight from the complete fibre problem of [SWITCHES §4](SWITCHES.md#4-the-remaining-group), without identifying projective chains with cubical chains.
- **Scope.** The [next argument](CYCLIC-FRAMES.md) kills the image on an order-three quotient pencil, including nontorsion points. The general simultaneous equation on several pencils remains open.

## 1. A two-face list is a switch

A row is the three ordered distinct fibres of a degree-three function on $X$. Write a quadruple as $[u_1,u_2,u_3,y]$, indexing the fibres by the partitions pairing $y$ with $u_i$. This convention intertwines signs since the kernel of the permutation action on the three partitions is the even Klein four group. Three fibres recover the row up to projectivity, including the ordering. Two determine its pencil. Use effective divisors with multiplicities. Write $s$ for elliptic sum and $m$ for the common sum of the three fibres.

Choose a point $r_i$ in each fibre of $T$, giving $G_i=D_i+[r_i]$. Put
$$
          \Delta=m-\sum_i r_i,\qquad
          (\sigma_r T)_i=D_i+[r_i+\Delta].
$$
Use a directed edge $T\to\sigma_rT$, with differential **source minus target**. Reversal negates it. The zero shift gives the zero edge. Keep the chosen slots until imposing permutations of equal points.

**Construction.** Start with three constants and a cubic function $y$ giving these fibres, in the trivial projective bundle. Modify toward $y$ and the corresponding constant along each residual divisor $D_i$. At a multiple point take successive steps along the contact. This is the box construction of [degree descent §2](DEGREE-DESCENT.md#2-comparing-all-strict-extensions). The heights are now $(1,1,1,0)$. The contacts of the zero line with the three ones are precisely the $r_i$. The model of this ordered row with these choices is unique up to twist, by the box description. Any reordering giving the same partition order can first be transported by the corresponding projectivity.

Twist the zero line to $\mathcal O$. The quotient has degree zero and class $\delta=\sum_i r_i-m$. Indeed the ones have classes $\delta-r_i$ in degree $-1$, and the contact of the opposite two has sum $r_j+r_l-\delta$. If $\delta\ne0$, both cohomology groups of the inverse quotient vanish. The second summand $y'$ exists uniquely and its contacts with the ones are $r_i-\delta$. No triple can occur in the five-list. Otherwise at least one of the two candidate cubic faces drops, but exactly one top face is impossible by degree descent. Hence the other row is $\sigma_r T$. The edge is realized by
$$
                    [u_1,u_2,u_3,y,y'] .
$$
The three other faces have degree at most two. If the class is zero, a second disjoint zero would trivialize the projective bundle, impossible with a height-one line. The formal loop is already zero by reversal.

Conversely, balance a five-list with two cubic faces. The height classification in [degree descent §5](DEGREE-DESCENT.md#5-descent-cost-and-the-remaining-equation) forces $(0,0,1,1,1)$. The zeros split the bundle. This is exactly the construction just given. For clarity about the choice of a zero in a four-row presentation, an ordering with any specified last position can be used. The four choices are related by the Klein four projectivities, which transport the box allocation defined **relative to that last position**. They give the same oriented edge list.

## 2. Triangles from a single high line

A degree-three pencil with line bundle $A$ of sum $m$ is the kernel of a projective functional on $H^0(A)$. Take its extension
$$
                 0\longrightarrow\mathcal O\xrightarrow{y}D
                   \longrightarrow A\longrightarrow0 .
$$
It is stable by the [cubic lift calculation](DESCENT.md#2-a-restricted-descent-in-defect-three). Each point $x$ gives the unique saturated low line of class $\mathcal O(x)$, by stability and Riemann–Roch. Its contact with $y$ is $G(x)-[x]$, where $G(x)$ is the fibre through $x$. Indeed the section of $A$ formed by multiplying its quotient map by the section of $\mathcal O(x)$ lies in the kernel pencil. Two different lows $x,x'$ meet at $m-x-x'$.

For three lows in distinct fibres, [the cubic row formula](DEGREE-DESCENT.md#5-descent-cost-and-the-remaining-equation) therefore gives exactly $\sigma_x T$. There is no triple since a contact of $y$ with two lows would meet two different fibres. If two lows $a,b$ lie in the same fibre $[a]+[b]+[c]$, they meet $y$ together at $c$ and the degree drops. All assertions include multiplicities.

Fix a row $T$ at this pencil. Keep marks $d,e$ in its last two fibres. Vary the mark in the first through $a,b,c$. The list $[a,b,d,e,y]$ in low-line notation is the edge joining the rows for the choices $a,b$, with the sign from deletion. To check its actual slots, modify toward $a,b,y$ at $c$. The zeros are now $a,b$. At the end with $a$ the selected points in the three partitions are
$$
                       b,\quad m-a-e,\quad m-a-d .
$$
The shift is $a-b$ by direct substitution, giving the other end. The row order is unchanged by identifying the partitions with the three old pairs. This also follows by moving the chosen zero to the last position by an even double transposition. If the two choices agree the edge vanishes.

Now delete from $[a,b,c,d,e,y]$. The three changes in the first fibre give the triangle on the three switched rows. Deleting $d$ or $e$ gives a five-list on just two fibres, so all its faces are lower. Deleting $y$ gives only lows. Thus this triangle bounds modulo lower lists. Coincident choices give a zero triangle, since the nonzero oriented sides then cancel. The same argument applies after any row permutation.

## 3. Every edge circuit is filled

Run from the root with the [pinned RE2 checker](SPLIT-FILLINGS.md#3-exact-exterior-row-test).

~~~sh
python3 -IB roadmap/cubic_circuits.py
python3 -IB roadmap/cubic_circuits.py --engine /path/to/RE2
~~~

Start with three formal rows $(a_i,b_i,-a_i-b_i)$ in a free group on six generators. Enumerate **simultaneous replacements** of one slot per row. Sort within rows, sort rows with sign, and normalize by translating the least point to zero. Also try inversion with sign minus. The [script](cubic_circuits.py) propagates the signs consistently, checks reversal and checks that every vertex has 27 distinct neighbours. Thus an unordered pair of adjacent formal vertices specifies one edge up to sign. This is a different graph from the bipartite graph in [SWITCHES §3](SWITCHES.md#3-exactness-at-the-incidence-space).

| Vertices | Edges | Triangles | Incidence rank | Kernel | Triangle rank | Missing |
|---:|---:|---:|---:|---:|---:|---:|
| 40 | 540 | 1,080 | 39 | 501 | 501 | 0 |

For each vertex take its 27 neighbours indexed by three slots. Vary just one slot with the other two fixed. These are precisely the triangles of §2 on the formal labels, after removing duplicates. RE2 checks every product with the incidence map and computes the two ranks over the rationals. A flipped coefficient must fail. The other command uses an independent rational kernel calculation.

**Passage to arbitrary inputs.** Before sorting, use ordered slots and rows modulo translation. The slot permutations, row permutations, inversion and replacement in fixed slots generate a finite transformation group. Indeed, center each formal array by subtracting a third of its row sum in the rational vector space. A word is linear there and is detected by its value on the formal array. The enumeration bounds the orbit even before sorting, since the number of orderings and signs is finite. Equal words modulo translation act equally on actual elliptic arrays. Translate an actual array to sum zero by divisibility and substitute the six entries in the integral formulas. Independence of the translation follows from equivariance of replacement and the fact that inversion respects translation classes.

The ordered formal orbit is the group acting on itself. For any actual starting array its ordered orbit is the right quotient by the stabilizer. All steps preserve valid fibres by §1. Vertices, directed edges with reversal and signs are obtained by relations on the left. For edges use the subgroup fixing the selected slots up to row permutation, then the reversal in those slots. The triangles are left templates too, by the explicit slots in §2. These operations commute with the right quotient. In particular a coincident slot is identified by its permutation and a zero shift is killed by reversal. Over $\mathbb Q$ taking this finite stabilizer quotient is exact by averaging. This proves spanning after every specialization. Concurrency of sections is needed only for the actual starting arrays.

Each two-face term lifts to an edge with its exact differential by §1. Hence a cycle using these terms lifts to an edge cycle. Descend the triangle fillings and add the lower terms. This proves the first assertion. In particular the value of the cycle is zero by [CUBIC-ROWS §3](CUBIC-ROWS.md#3-vanishing-on-degree-two).

## 4. Comparing the four-face lists

Work in the projected five-list space modulo cycles of zero value under $\rho_P$, **then** modulo the space of edges. Denote equality there by $\sim$. A cycle mapping to zero in this space has zero value. Indeed the remaining edge combination is itself a cycle and §3 applies. Lower lists and all six-boundaries are zero here.

For four ordered distinct fibres at one pencil let $B(G)$ be the ordered quadruple of their constant values followed by the cubic map. Let $A(G)$ denote four low lines with marks in those fibres followed by $y$ as in §2. Changing any one mark does not change $A(G)$ modulo $\sim$. Use the six-list with both choices. Other deletions give the two-face pattern or a lower list. Set either symbol to zero on repeated fibres. For the low construction this agrees with the value modulo $\sim$ since such a list is an edge or lower. Every stable four-low term has this description. Twist its high line to $\mathcal O$. Stability forces the extension functional to be nonzero and the pencil to have no base point, since a base point would lift a degree-two line.

Both $A$ and $B$ kill alternating deletion of five fibres, by the six-list with five lows or five constants. Their difference on any quadruple is represented by a cycle after adding edges. Indeed each of the four rows for $A$ differs from its $B$ row by exactly the switch of §2. The value of this corrected difference is independent of the choices by §3. We show that
$$
                              A(G)\sim B(G).                         \tag{1}
$$

**A cone identity.** Select $r_i\in G_i$ for each of the four fibres. Let $J_i$ retain the other three fibres after switching in the three selected positions and append the fibre through $r_i$ in that switched pencil. Then
$$
            B(G)+\sum_{i=1}^4(-1)^{i-1} A(J_i)\sim0 .              \tag{2}
$$
In the trivial projective bundle modify toward the cubic map and constant $i$ at $r_i$, for all four $i$. The five heights become one. Take a line $z$ of height at most zero as in [degree descent §4](DEGREE-DESCENT.md#4-four-equal-small-heights) and append it. It is fresh. Omitting the cubic gives a lower list since $z$ has height at most two on return. Omitting constant $i$, undo the modification at $r_i$ only. The three remaining constants have height $1/2$, the cubic has height $3/2$, and $z$ must have height $1/2$ since otherwise the original cubic row would be its unique top face. The bundle is stable since a negative line would force a triple among the three lows and lower that row.

Twist the cubic line to $\mathcal O$. The new determinant has sum $2m-\sum_{j\ne i} r_j$, since before twisting the determinant is the negative of the three modification points and the cubic line has class $-m$ in degree $-3$. The three contacts with the high line are $G_j-[r_j]$. Their completed fibres are the switched triple by taking sums. Finally $z$ meets the high line at $r_i$ since its height falls on doing that modification again. Its completed fibre is precisely the appended one. In deletion order move $z$ before the cubic, accounting for the sign in (2).

If any triple has zero shift, its term cancels $B(G)$ after replacing $A(G)$ by $B(G)$. More explicitly, its switched list is the original quadruple with the omitted fibre moved last. In every other triple the selected point from outside the zero-sum condition switches to the omitted point, so the appended fibre repeats. Thus (2) proves (1) directly in this case.

**Variation for the other tuples.** Fix the first three marks and vary the fourth on $X$. Assume the first three have nonzero shift. Remove the finitely many points causing repeated fibres or a zero shift. The edge-corrected difference is an algebraic family of cycles on this open with the local lifts required in [CUBIC-ROWS §1](CUBIC-ROWS.md#1-translation-and-families-for-projective-lists). Here are details of this use of variation.

- The low lines vary by the degree-one line classes as in [CUBIC-ROWS §2](CUBIC-ROWS.md#2-low-lines). The constant values vary by the pencil map. The ordered frame identifies the three special fibres even over the local base.
- For the correcting edge of §1, the residual divisors are relative effective divisors obtained by removing the marked sections from the fibres. Modification along the residual divisor is the kernel of restriction modulo the cubic direction on that divisor. Locally it uses the equation of the divisor in place of the uniformizer. It commutes with specialization including double points. The resulting second zero line exists relatively by cohomology and base change, since the nontrivial degree-zero difference has both cohomology groups zero.
- At each point of the open all lists have distinct generic directions on the special curve. The signed identities on cubic rows persist by the ordered frame, and the lower rows vanish locally by the degree-two reflection or by removal of constants. These are cycles before taking the parameter value.

Consequently the value is affine in the fourth mark. It is the same at each point of a general fibre by mark independence. Summing a constant plus an additive map on the three points gives a constant, since the fibre sum is fixed. Dividing by three proves constancy on a cofinite subset and hence on the entire indicated open. The latter follows since differences of points of any cofinite subset exhaust the elliptic group.

For an arbitrary quadruple with all shifts nonzero choose two new marks successively avoiding the finitely many prohibited fibres and triple sums with all previously chosen marks. Swap the last two marks, one at a time using a fresh mark as temporary storage. At every step the retained triple and the two endpoints meet the conditions just proved. The value is unchanged and also negated by alternation. This proves (1).

## 5. The map on complete triples

Write $A_r$ for the signed lists of $r$ distinct complete fibres at one cubic pencil, modulo translations and odd under inversion. Keep the notation $\partial$ for alternating deletion, and $\pi$ for identifying switch ends on $A_3$. Define
$$
              K=\ker(\partial:A_3\to A_2)\cap\ker\pi .
$$
For $b\in K$ write $b=\partial f$ on complete fibres. This is possible by coning at each pencil, since two fibres determine it. A translation preserving a pencil belongs to $X[3]$, so use finite averaging and the odd projector. Any two choices differ by deletion from $A_5$. Take $B(f)$, cancel its cubic rows by edges representing $-b$, and apply $\rho_P$. This gives a well-defined linear map
$$
                           \Phi: K\longrightarrow M .
$$
Indeed the edge choice is immaterial by §3 and the cone choice by the six-list on five constants. The map is onto by [CUBIC-ROWS §4](CUBIC-ROWS.md#4-a-single-kernel-still-to-test), (1) and the edge result. After replacing the four-face terms by $B$, the remaining cubic differential must be an edge differential. This gives exactly the two equations defining $K$.

In particular, for a tuple as in (2),
$$
              \Phi\left(\partial\Big(G+\sum_i(-1)^{i-1}J_i\Big)\right)=0.       \tag{3}
$$
Here the argument belongs to $K$ by taking the differential in (2) and (1) modulo edge differentials. If two fibres repeat, (3) still applies with the convention in [HESSIAN §2](HESSIAN.md#2-four-marked-fibres). Terms retaining a repeated fibre are set to zero. Omitting one of two distinct marks in the same fibre leaves the omitted point in the retained residual pair, so the appended fibre repeats. For equal marks the two terms cancel by sign.

The [cyclic proof](CYCLIC-FRAMES.md) uses (3) together with variation. This construction does not say that the kernel of $\pi$ on cycles consists of edge circuits. An element of $K$ is a sum of edges' **ends**. Its lift by edges can have nonzero boundary. That distinction is essential for four-face terms.
