# Exactly how many columns can hit one lower flag?

27 December 2026 · Research proof for review · [Two ranks](ADDITIVE-FLAGS.md) · [Local splitting](SPLIT-LOCUS.md#3-counting-indecomposable-chambers-suffices) · [Replay](flag_incidence.py)

Let $C/k$ be a smooth connected projective pointed curve of genus $g\ge1$ over an algebraically closed field, in any characteristic. Set $A=k[C-O]$, $m=n+1$, $r=m+1$. Use the free upper module in the [two-row test](ADDITIVE-FLAGS.md#4-the-matrix). An incidence means a chamber **with one specified omission**, before collecting signs. The lower module may be any projective module of rank $m$.

**Theorem.** For each indecomposable reduced lower chamber of rank $m\ge2$ the complete number of incidences is
$$
                              m(2g-1).                              \tag{1}
$$
Every step of the lower flag has at least one. On an elliptic curve each step has exactly one. Thus in the elliptic weight-two test a prescribed lower coefficient has only **five** possible signed contributions, with occurrences counted even when columns coincide. The proof gives the entire list by section calculations.

This is a count in the original infinite matrix, independent of any proposed dictionary. In [the twist quotient](PICARD-FLAGS.md#3-what-to-enumerate) the same count applies per auxiliary line modulo the lower stabilizer. The same count need not hold on the upper rows. Sections 4–6 give an elliptic case where even the complete list at the prescribed flags forces new columns at other vertices.

## 1. Recovering a split panel

Write a lower chamber as a periodic lattice chain
$$
             U_i\supset U_{i+1},\qquad U_{i+m}=U_i(-O).
$$
Choose one period starting at a fixed lower type. Each step has length one at $O$. Let $P$ be its module off $O$. Choose the degree-zero line $L$ restricting to $(\det P)^{-1}$ there and put $L_t=L(tO)$. Existence and uniqueness follow by extending a line across one point, where the ambiguity consists exactly of twists by that point.

For each $0\le i<m$ and integer $t$ make a panel. Start with $U_i\oplus L_t$, change to $U_{i+1}\oplus L_{t-1}$ in a double step, and use just the other lower steps with $L_{t-1}$ fixed until the end of the period. The module off $O$ is free by the determinant criterion over a Dedekind domain. Reduce the vertices, with the type conventions of [ADDITIVE-FLAGS §1](ADDITIVE-FLAGS.md#1-adding-actual-lattice-diagrams).

These are precisely the possible split panels with that lower projection. Indeed a contributing panel has the two indecomposable summands, of unequal ranks, with the line changing at the double step. By Krull–Schmidt these summands are intrinsic up to an automorphism of the diagram. Start at the vertex just before that step. Normalize its rank-$m$ summand to the chosen representative $U_i$ by a common twist and a lower isomorphism. The lower step coinciding with the line change identifies $i$, and the remaining line degree identifies $t$. The lower **vertices** are all retained. Conversely an isomorphism of two such normalized panels respects the double step, preserves the lower types and leaves that relative degree unchanged. This accounts also for the gap across the end of a period. There is no further choice of a frame off $O$ in the upper quotient.

## 2. Two evaluation maps decide the refinement

Use $V_i=U_i\otimes L^{-1}$, $\omega=\omega_C$ and the bits
$$
 b_i(t)=h^0(V_i(-tO))-h^0(V_{i+1}(-tO)),\qquad
 c_i(t)=h^0(V_i\otimes\omega(-tO))-h^0(V_{i+1}\otimes\omega(-tO)).
$$
The gap quotient of the panel is the direct sum of two one-dimensional spaces. The possible redundant changes of a splitting are governed by off-diagonal maps.

- A map $L_t\to U_i$ already respects the other lattices because it sends $L_{t-1}$ into $U_i(-O)$. Its possible image on the gap has dimension $b_i(t)$.
- A map in the reverse direction must send $U_{i+1}$ into $L_{t-1}$. These maps are exactly the extensions to $U_i$ of maps $U_{i+1}\to L_{t-1}$ since $U_i\subset U_{i+1}(O)$. Those with zero gap map are the maps $U_i\to L_{t-1}$. The dimension on the gap is therefore
$$
 h^0(V_{i+1}^{\vee}((t-1)O))-h^0(V_i^{\vee}((t-1)O))
                       =1-c_i(t-1),
$$
by Serre duality and Riemann–Roch for a one-step modification.

Both directions cannot occur. Their composite on the line would be a global scalar nonzero on the gap. After rescaling, the two maps would split a rank-one summand off the lower flag. Indeed the line component at each subsequent vertex is $L_{t-1}$ and both maps respect it there. This contradicts indecomposability for $m>1$.

The two coordinate refinements are decomposable. The other lines form one orbit under diagonal scalings. A nonzero shear identifies that orbit with a coordinate choice. Without shears the mixed line gives an indecomposable chamber, by [the panel orbit argument](SPLIT-LOCUS.md#3-counting-indecomposable-chambers-suffices). Briefly, a splitting of this refinement would induce a splitting at the panel, conjugate to the original two blocks by uniqueness of the decomposition. Its intermediate line would then be a coordinate line up to panel automorphism. This is impossible for a diagonal image. Thus the exact incidence bit is
$$
                         a_i(t)=c_i(t-1)-b_i(t).                  \tag{2}
$$
When it is one, insert the graph of any isomorphism of the two gap lines. Order the upper vertices by type, delete the inserted one and record the usual omission sign times the permutation sign back to lower type order. This constructs a column with a marked incidence. Its other omissions must still be computed.

## 3. Telescoping and termination

For each $i$, both bits are one far to the left by vanishing of the first cohomology after large positive twists, and zero far to the right by absence of sections. Thus (2) has finite support. Summing over the period replaces neighboring step differences by the difference for one twist. For $N$ large, summing also from $t=-N$ to $N$ gives
$$
 \sum_{i,t} a_i(t)= h^0(V_0\otimes\omega((N+1)O))-h^0(V_0(NO))
                  =m(2g-1).
$$
The terms at the other end are zero. This proves (1). For each $i$ take the largest $t$ with $b_i(t)=1$. A differential nonzero at $O$ exists by Riemann–Roch since $h^0(\mathcal O(O))=1$ for positive genus. Multiplication gives $c_i(t)=1$, so $a_i(t+1)=1$. On an elliptic curve $\omega$ is trivial and the count leaves just this one incidence per step. No monotonicity of section evaluation under a one-point twist was assumed.

Enumerate $0,1,-1,2,-2,\ldots$ with all $i$ at each integer, stopping as soon as (1) is reached. This terminates given the section computations. It makes no search over arbitrary points of a projective line. In particular any finite list of nonzero lower coefficients forces the use of a column from each corresponding finite list. Further lower and upper equations can still force columns outside their union.

## 4. An elliptic family that forces a change of vertex

Let $m\ge4$ and $C$ be elliptic. Choose pairwise distinct nontrivial degree-zero lines $M_1,\ldots,M_m$ of trivial product. One can choose the first $m-1$ generally and take the inverse product. Put
$$
        U_0=\bigoplus M_a,\quad H=U_0|_O,\quad
        B=U_0\oplus\mathcal O,\quad B|_O=H\oplus k e .
$$
Use determinant valuation zero for the initial vertex. Take a flag $H=F_0\supset F_1\supset\cdots\supset F_m=0$ with **all** maximal minors nonzero at every proper nonzero subspace in the given coordinates. Use its preimages in $U_0$ to define $U_i$. Each such subspace has only scalar diagonal stabilizer algebra. In a graph chart with the first coordinates as pivots all graph entries are nonzero by the minors, and preservation equates the scalars across every such entry. The global endomorphisms of $U_0$ are diagonal, so this lower chamber is simple.

Here $L=\mathcal O$ and $t=0$ works at every step. Indeed $H^0(U_0)=0$ and evaluation of $U_0(O)$ at $O$ is an isomorphism by the vanishing of both cohomology groups of $U_0$. Thus $b_i(0)=0$, $b_i(-1)=1$ for every $i$. Use (2). The complete incident list is at the single type-zero vertex $B$. For step $i$ the upper flag has spaces
$$
 V_d=\begin{cases}
 F_d+ke & d\le i,\\
 F_{i+1}+k(e+v_i)& d=i+1,\\
 F_{d-1}& d\ge i+2,
 \end{cases}
 \quad v_i\in F_i-F_{i+1}.                                       \tag{3}
$$
Indices run from $0$ to $m+1$ with $V_{m+1}=0$. The signed lower occurrence is $(-1)^{i+1}$. On deleting any other nonzero type, a mixed space remains and a nonzero proper core subspace is retained by intersection with $H$. Endomorphisms are diagonal at $B$, hence scalar on the core, then scalar on the whole space by mixing. So these panels are simple.

**Deleting type zero.** We give the comparison in detail because an isomorphism of this panel is allowed to change $B$. In the frame of $B$ an endomorphism preserving vertices $1,\ldots,m$ has at worst a simple pole at $O$, since the lattices are between $B$ and $B(-O)$. Its polar part kills $V_1$ and has image in $V_m$, by preservation of the first and last lattices. It is a scalar multiple of $v\alpha$, where $v$ spans $V_m$ and $\alpha$ cuts out $V_1$. Every diagonal residue is zero, since there is no function with just one simple pole. All core components of $\alpha$ are nonzero and $v$ has some nonzero core component. Hence the polar part vanishes. We are back to diagonal endomorphisms, and the same mixed-space argument proves simplicity.

The argument also compares this panel to **any** chamber in the matrix based at $B$. A reduced comparison at equal types is an actual one after the common degree normalization. Its polar part now has the first functional of the source and the last vector of the target. That vector cannot be purely auxiliary, since then every proper subspace of the target contains $ke$ and the chamber splits. The pole vanishes again. The comparison extends over $B$ and is invertible there, by its nonzero constant determinant. It therefore identifies the whole chambers.

Consequently any solution whose prescribed lower vector contains $N$ distinct nonzero rows of the indicated form at $U_0$ requires at least $N$ columns at $B$ and at least $N$ **outside** $B$. Indeed (3) has only one lower incidence. Its type-zero equation can have no second column at $B$, and a new column has only one type-zero omission. This conclusion allows arbitrary other target rows.

## 5. Moving the whole residual to type zero

For a finite link cycle on the actual flags of $H$ satisfying the minor condition, choose $b\in H$ outside every first hyperplane in the support. Put $c=e+b$. In each flag choose a basis adapted to the descending steps. Insert $c$ as the $j$th basis vector for each $1\le j\le m+1$. The upper vertices are the spans of the successive suffixes. Equivalently they are $F_d+kc$ before the insertion and $F_{d-1}$ after it. Use the coefficient $(-1)^{j-1}$ times the lower coefficient.

At each nonzero omitted type the ordinary link equations hold. Deleting a vertex adjacent to the insertion pairs the two neighboring positions with opposite signs. The other deletions use the lower link equations, with the same $c$ throughout. This is the [link suspension](OPPOSITE-PANELS.md#4-a-minimum-local-lift) with descending flags.

Position one gives a decomposable chamber. Discard it. At each position $j\ge2$ the spaces at $1,\ldots,j-1$ are mixed, since $b$ is outside $F_1$. The proof of §4 applies to the type-zero panel and to every nonzero omission retaining a mixed space. Indeed a proper nonzero core subspace remains by intersection, the first functional is nonzero on every core coordinate and the last vector has nonzero core component. The only other omission is type one at $j=2$, giving exactly the original lower row by (3), with total positive sign. Decomposable chambers cannot have indecomposable upper panels. Hence every upper equation except type zero cancels, all lower coefficients are obtained and no extraneous lower coefficient occurs. The cost is at most $m$ columns per input flag. The type-zero outputs cannot cancel at $B$ except through coincident whole columns by §4.

## 6. An exact computation at rank six

Use $m=5$ over $\overline{\mathbb Q}$. Take all permutations of the columns of the matrix at the top of [flag_incidence.py](flag_incidence.py), with permutation signs. This is an actual link cycle by adjacent swaps. Take $b$ to be the sum of those columns. Run

~~~sh
python3 -IB roadmap/flag_incidence.py --engine ../Riemann-Encabulator-2
~~~

The script checks all 251 nonempty square minors. It distinguishes 120 core flags and 240 panels by normalizing the first surviving graph chart and applying its diagonal change to every remaining subspace. The 600 columns of (3) have 1,560 upper rows of multiplicity one and 720 of multiplicity two. Intersecting with the core recovers the retained core spaces. The mixed space additionally recovers $F_i$ by projection and $F_{i+1}$ by intersection. These data suffice since a scaling of the extra coordinate adjusts the nonzero mixed coefficient. The second run computes full simultaneous diagonal orbits directly. In pivot charts an entry from pivot $j$ to coordinate $k$ changes by the ratio of their scalings. Normalize nonzero entries along a deterministic spanning tree, checking connectivity. The normalized charts are complete invariants. Section 4 justifies the same calculation at the missing type zero.

| Columns allowed | Columns | Upper equations | Lower equations | Dual support |
|---|---:|---:|---:|---:|
| All incidences at the prescribed rows | 600 | 2,280 | 120 | 6 |
| Also the longer insertions of §5 | 1,080 | 3,900 | 120 | 6 |

The [RE2 flag checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/71b0f1bd70a7ddf59f9c5dd745534842e53508bb/verification/check_flag_descent.py) compiles both matrices and replays the dual witnesses. Give one lower row value one and its five unique type-zero rows the negatives of the corresponding incidence signs. The resulting functional kills all listed columns and detects the chosen lower coefficient. Changing one sign is rejected. In the enlarged matrix multiplying the suspension back gives the whole input with exactly 600 type-zero terms left and zero elsewhere above. The geometry justifying the labels is separate from the finite checker.

The apartment here is a **link** cycle. Its opposite faces have not been made into a global primitive input. The dual does not exclude other centres. For [universal filling](FIRST-ORBIT.md#4-a-universal-test) the missing step is a construction cancelling all the exterior equations on the same input. A finite count at the lower rows alone gives no uniform bound on that construction.
