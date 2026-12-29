# Auxiliary flags on all faces and the remaining positive prefixes

28 December 2026 · BS61–BS67 · Research proofs for review · [Incidences](flag_overlaps.py) · [Elliptic calculation](overlap_curve.py) · [Colour projections](terminal_colours.py) · [Integral checks](overlap_schur.py)

**Result.** There is a simultaneous choice for which every intermediate face cancels and every omitted projection is a unit. One chain consisting entirely of auxiliary flags remains. After stabilization each proper support of its positive prefixes vanishes separately on a cycle, modulo evaluations and deletion boundaries. The full support has coefficient one. This leaves an explicit test on the original primitive input.

**Scope.** The proof concerns the unrestricted function presentation over $A=k[C-O]$ for a smooth connected projective pointed curve over an algebraically closed field, in any characteristic. Use rational chains, $n\ge 2q\ge4$, $m=n+1$. The computations include a rank-ten filling over an elliptic curve in characteristic zero. The input in that calculation is a group boundary. **Open** for arbitrary elliptic primitives and in all weights.

## 1. The signed equations

Use [the stable determinant map](EXTERIOR-EXCHANGE.md#2-a-stable-determinant-map). Put $a=s-m>0$. At an ordered list of $m$ vertices, sum over weak compositions $p$ of $a$. Project out the first $p_i$ columns at each slot $i$ and retain the next column there. Take the determinant and its marked kernel line at each simple affine zero. Denote the sum by $b$ and restrict it to $p_i<a$ at every short slot to get $b^\circ$. Long slots supply at least $a+1$ columns. Short slots initially supply $a$.

Use the stronger quotient
$$
     M_m=\bar W_m/(\operatorname{im}\bar R_m+
                         \operatorname{im}\bar\delta_{m+1}).
$$
It maps to $\mathcal Q_m$ since deletion squares to zero. The proof of choice independence and stabilization in the cited section works in $M_m$. Indeed each comparison uses only an evaluation on an ordered function list and a deletion of a single longer array, including for the fixed apex. Write $\theta_s(X)$ for the resulting stable class in $M_m$ and $\Theta_s(X)$ for its image in $\mathcal Q_m$. We only require vanishing in the latter for the final test.

For $m+1$ ordered slots $\eta$ write $I$ for the short indices, counted from zero. The [short flag identity](EXTERIOR-EXCHANGE.md#comparing-two-choices-on-a-shared-face) before taking a quotient is
$$
 b^\circ(\partial\eta)=\bar R_m P_\eta-\bar\delta_{m+1}V_\eta+\mu_\eta,
 \qquad
 \mu_\eta=\sum_{i\in I}(-1)^i F_i(\eta-i).                         \tag{1}
$$
Here $P_\eta$ sums all allowed cofactor lists at total prefix $a$. The chain $V_\eta$ sums the square rows at total prefix $a-1$. In $F_i$ project out the complete short flag at $i$ and mark the first columns elsewhere. At a positive prefix $p_i$ the evaluation face has exactly the same projected row as the corresponding deletion at $p-e_i$. Both have slot sign $(-1)^i$ before subtraction. Faces with $p_i=0$ give the left side. Missing positive faces give $\mu_\eta$ with the displayed plus sign.

**Integral elimination before imposing geometric equalities.** Use a vertex for each allowed $p$ and each lower composition $u$ of $a-1$. Join $p$ to $p-e_i$ when $p_i>0$. Each paired row measures a signed difference of the two vertex coefficients. The graph is connected. If $a>1$, any transfer $u\mapsto u-e_i+e_j$ with $u_i>0$, $j\ne i$, passes through the allowed $u+e_j$ since its support has at least two entries. These transfers connect all lower vertices. Every upper vertex has a neighbour. For $a=1$ there is just one lower vertex, possibly alone.

Choose a spanning tree. The paired rows have rank $\#P+\#V-1$ with unit pivots over the integers. With zero right side exactly one common coefficient remains. For other right sides solve along the tree, keeping all equations off the tree and all unpaired rows. This elimination is for **separate occurrence labels**. Identifying geometric rows can enlarge the kernel.

## 2. One choice on every transported intersection

Use the [free coloured resolution](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows). Give each nonempty face orbit a fresh colour. Choose a vertex $u_\sigma$ at a lift of the face $\sigma$ and transport it, for instance by using the first group label with the new colour. Use a fixed ordering for the representative of each oriented simplex and the induced signs. The action on a lifted coloured face has trivial stabilizer. The choice at a subface is thus the same at every incidence after transport. Denote the ordinary copy by $V$.

For a singleton put $S[v]=[u_v]$, $K[v]=[u_v,Vv]$. Inductively prepend the indicated vertex, denoting this operation by $*$.
$$
 S\sigma=u_\sigma*S\partial\sigma,\qquad
 K\sigma=u_\sigma*(V\sigma-K\partial\sigma).
$$
Since $\partial(u*t)=t-u*\partial t$, induction gives
$$
       \partial S=S\partial,\qquad \partial K+K\partial=V-S.         \tag{2}
$$
Every term of $S\sigma$ uses a chain of strictly nested faces. In top degree it has one face of each cardinality $1,\ldots,m$. The occurrences at the same face may have arbitrary multiplicities. Only their total signed boundary coefficient is used. The identities hold on lifts and commute with transport, so they descend to coinvariants.

Take every $u$ short. Apply (1) to $KX$, extending $P,V_\eta,\mu$ linearly (write $V_{\rm sq}$ for the square chain). Then
$$
 b(VX)-b^\circ(SX)
  =\bar R_m P(KX)-\bar\delta_{m+1} V_{\rm sq}(KX)
      +\mu(KX)+b^\circ(K\partial X).                               \tag{3}
$$
Thus the last term factors through the actual group boundary. For a cycle every interior face cancels **before** any row identifications beyond transport. This includes the intersections through singletons. The all-short end $SX$ is still present.

On compatible vertex choices one may instead use
$$
 K[v_0,\ldots,v_{m-1}]
  =\sum_{i=0}^{m-1}(-1)^i[u_0,\ldots,u_i,Vv_i,\ldots,Vv_{m-1}]
$$
and take $S$ to replace every vertex by its short copy. Direct deletion gives (2) again. Use consistent orders or keep ordered source tuples and ordered faces. Section 5 uses this smaller prism.

### The end is forced on separate labels

There is a converse for this particular dictionary. Use the cells of $K$ on the distinct top simplices of any finite support. Keep the paired rows of §1 separate, identify the zero-prefix faces only by their transported flag lists with prefix indices, and set the omitted unit projections to zero as in §3. Suppose $a\ge2$. Prescribing the ordinary boundary coefficients determines **all** the cell coefficients if a solution exists.

Indeed §1 leaves one scalar per cell. Every face has at least one allowed prefix tuple, since the total $a$ can be split between two slots. A cell of depth $k$ has the form
$$
     (u_{\tau_0},\ldots,u_{\tau_{k-1}},V\tau_{k-1}),
$$
where $\tau_0$ is a top simplex and each step deletes one vertex. Use the row given by deleting the last apex. At depth one this is the ordinary top face, unique to this cell. At larger depth the same row occurs at exactly one other cell, the parent with last apex $u_{\tau_{k-2}}$, deleting the indicated ordinary vertex. Indeed the apex colours record their face orbits and cardinalities. The remaining ordinary list identifies the last face and distinct colours identify which vertex was removed. Thus these rows form a triangular minor with diagonal entries $\pm1$ in increasing depth order. The other equations still have to be checked. For a cycle (2) checks them and forces the endpoint $-SX$. Every maximal chain in that endpoint still records its top simplex, so a nonzero ordinary cycle cannot occur alone in this incidence image.

This conclusion concerns only the specified free labels. Further equalities of projective rows, evaluations outside the chosen cells and deletion cycles can change the image.

## 3. Making all omitted projections units

Let $X$ be a finite cycle in original rank $r\ge m$. Stabilize by a trivial block $C_0=k^{m+1}$, writing its extension to $A$ implicitly. Then $s=r+m+1$ and $a=r+1$. Apply (2) in this stabilization.

1. Choose first columns $(0,d)$ in $A^r\oplus C_0$. For auxiliary vertices let $d=d_j$ depend only on the cardinality $j$ of their face. Use different parameters for ordinary colours. Vandermonde vectors make every co-occurring collection of at most $m+1$ first columns independent.
2. Follow each first column by $r$ columns projecting to a frame of $A^r$. Their bottom components are free. Use general frames per colour with equivariant transports. Complete each short flag by one more pure constant column $(0,d')$ for the endpoint calculation. One additional Vandermonde parameter suffices.
3. In $F_i$ there are $m+1$ independent constant columns and exactly one complete upper frame. The determinant is a unit. In the completed endpoint the new terms $p_i=a$ also have $m$ first columns, the extra constant column and one complete upper frame. Hence $\mu=0$ in (3) and $b^\circ(SX)=b(SX)$ in the row space.

**Admissibility.** Here are details for the [prefix tests](STAR-DUALITY.md#1-stable-maps-on-group-cycles). Two complete flags with final constants cannot occur in a union of size at most $s+1$ since $2(r+2)>s+1$. A union containing $m+2$ constant columns must have size $s+1$. It has a complete upper frame and no other variable columns. Every size-$s$ subprefix then drops a constant and has unit determinant.

Otherwise the fixed columns are independent. At a fixed affine point first allow independent unrestricted variables for the remaining columns of each flag. Colours in any one simplex are distinct, including the colours of all its nested faces. Modulo the constant columns, independence failure below size $s$ costs at least two equations by the rectangular matrix rank bound. At size $s$ the determinant is a generic square determinant in the remaining columns, hence reduced and irreducible. Two size-$s$ subprefixes of a common size-$(s+1)$ union have nonassociate determinants. If they use different variable columns, each determinant depends on each of its variable columns. If they differ only in a constant, the retained constant spans are different by independence of their union. Completing one such span with a complement containing a vector of the other separates the two determinant forms.

Restrict to the open set where the upper frames are invertible. This preserves the codimension bounds, allowing some divisors to disappear. Scaling the last variable column of each frame, including its bottom part, splits off the determinant torus. All conditions are invariant under these scalings. Thus the same estimates hold on determinant-one frames, and on their prescribed transports. Apply the [two products of elementary matrices and first-jet argument](STAR-DUALITY.md#3-admissibility-in-every-characteristic) to the top frames, using independent sections with arbitrary first jets for the bottom entries. The nonsmooth parameters already cost two conditions. A double zero costs two on the smooth part, as does a common zero of incident determinants. Varying the point on the curve leaves a proper exceptional set after closure. There are finitely many tests. This proves existence with unrestricted poles.

For the previously assigned flags of [equation (6)](EXTERIOR-EXCHANGE.md#6-prescribing-one-output-and-keeping-every-side-face), suppose the prescribed outputs sum to zero. The old side sum represents $\theta_r(X)$ by (1). Compare ordinary flags by fresh prisms and stabilize as in §1. Equations (2)–(3) now express that same class by the constructed all-short endpoint. This does **not** make arbitrary previously chosen flags agree term by term.

## 4. Which terminal sums vanish

On $SX$ call the face cardinalities colours for this calculation. Every maximal simplex has each of the $m$ colours once. Use the completed endpoint flags of §3. For $J\subseteq [m]$ write $B_J$ for the sum of all terms requiring $p_j>0$ for every $j\in J$. The indices refer to colours, regardless of slot order.

**Projection.** Project the whole representation by the constant direct summand spanned by the $d_j$ for $j\in J$. Remove the first column of precisely those flags and project all remaining columns. The rank becomes $s-|J|$. The change $p\mapsto p-1_J$ bijects the selected terms with all compositions of $a-|J|$ in that rank. Projecting in two stages gives literally the same determinant lines and ordered residues. Every required prefix test lifts by restoring the removed first columns in the containing maximal simplex, even for an empty prefix. The projection commutes with the group action. The quotient representation is the original one with a smaller trivial summand. Consequently (2) and stabilization give
$$
                        [B_J]=\theta_r(X) \quad\text{in } M_m .
$$
The last comparison uses the flags on a cycle. One cannot apply it separately to a simplex with boundary.

**Inversion.** For the sum $A_T$ with exact support $T=\{j:p_j>0\}$ this proves
$$
 [A_T]=\sum_{J\supseteq T}(-1)^{|J|-|T|}[B_J]
     =\begin{cases}0&T\subsetneq[m],\\
                     \theta_r(X)&T=[m].\end{cases}                  \tag{4}
$$
This gives finite fillings of each proper support by taking the same signed combination of the comparisons. All the added cap terms are zero. On the full support what remains is precisely the ordinary prefix sum in rank $r+1$ with total prefix $r+1-m$. All $m$ first columns have been removed. The coefficient is $+1$.

For a nonempty support of size $j$ the number of completed prefix choices is $\binom{r}{j-1}$. Each singleton loses its one cap term on returning to short flags. The following counts are per terminal simplex **before** collecting rows. The cancellations in (4) are after summing the cycle. The column $r$ is the rank **before** padding. In particular the second row has $s=16$, different from the rank-ten calculation in §5.

| $m$ | $r$ | Short choices | Proper support | Full support |
|---:|---:|---:|---:|---:|
| 5 | 5 | 205 | 200 | 5 |
| 5 | 10 | 1,360 | 1,150 | 210 |
| 6 | 6 | 786 | 780 | 6 |
| 7 | 7 | 2,996 | 2,989 | 7 |

~~~sh
python3 -IB roadmap/terminal_colours.py --engine ../Riemann-Encabulator-2
~~~

The script checks projection by every subset, the inverse matrix and the ranks of all differences. In the formal space with one generator per support the differences have codimension one. They leave the full support untouched.

**Why even one term can carry the class.** For $r=m$ one can change flags after the full projection in (4). In $A^m\oplus A$ distinguish one colour $j$. At this colour use $e=(0,1)$ followed by $(v_j,0)$. At the others use $(v_i,0)$ followed by $(w_i,1)$. Choose the upper vectors generally and equivariantly. With total prefix one the projection at $j$ produces the original rank-$m$ row for the $v_i$. At any other slot $i$ the last coordinate survives projection. The only two marks with nonzero last coordinate are $e$ and the new mark at $i$. Their kernel entries are proportional, so the row is zero.

For these prefix tests a union containing $e$ reduces to independent upper variables. Without $e$ there are at most $m-1$ first columns. If there is a second column, eliminate its last coordinate from the others by subtraction. The remaining upper vectors are independent variables in a linear change of coordinates. This gives codimension at least two for rank failure below square size. A square without $e$ has at least two second columns, so its reduced determinant depends on every upper vector, including the one used for subtraction. Incident square determinants are irreducible and nonassociate. If one omits $e$ and the other keeps it, the former uses one additional upper variable. The usual first-jet argument applies. Thus a further change of flags can return the very row with which one started.

## 5. Exact elliptic filling and a change of endpoint

~~~sh
python3 -IB roadmap/flag_overlaps.py --engine ../Riemann-Encabulator-2 --full
.venv/bin/python -IB roadmap/overlap_curve.py --engine ../Riemann-Encabulator-2 --full
~~~

**Incidence checks.** In rank ten with $m=a=5$ and $k'$ short slots in a six-slot prism cell, the counts in (1) are $252-k'$ evaluation lists, $126$ square lists, $756-k'$ positive pairs and $k'$ missing projections. The [first script](flag_overlaps.py) checks all six possibilities. For the two inputs below the ordinary and all-short ends together give the endpoint count. The full recursion uses the cone on every nonempty face. The totals on that recursion are multiplicities from the cell calculation.

| Input | Construction | Cells by number of short slots | Interior faces | Endpoints |
|---|---|---|---:|---:|
| Six facets | Vertex prism | 30 total | 84 | 12 |
| Six facets | All faces | 6, 30, 120, 360, 720 | 3,345 | 726 |
| [Torus](SOURCE-FACTORIZATION.md#7-exact-replays) | Vertex prism | 600 total | 1,680 | 240 |
| Torus | All faces | 120, 600, 2,400, 7,200, 14,400 | 66,900 | 14,520 |

The triangular minor in §2 has six roots and 1,230 additional pivots on the six facets. On the torus it has 120 roots and 24,600 additional pivots. The script checks the parent, coefficient and sign on each such equation. On the six facets the full recursion gives 306,006 evaluations, 155,736 deletions, 928,950 positive pairs and 5,466 missing projections. The torus input here has nonzero doubling defect and tests transport only. The incidence script keeps all-short faces as separate labels. It checks that either vertex prism spans the difference of the two ends and fails to span the ordinary end alone on these labels.

**Actual curve calculation.** The [second script](overlap_curve.py) uses the smaller prism on $E:y^2=x^3+17$ over $\overline{\mathbb Q}$. Use six distinct colours and $g_i=\operatorname{diag}(1,1,1,1,i+2)$ for $0\le i<6$. The input $x=\partial\Delta$ is the boundary of this simplex. For the [primitive test](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) take $y=(D-2i)\Delta$ and $z=(W-3i)\Delta$, using $i$ for stabilization, $D$ for doubling and $W$ for exterior square. The input stabilizes to zero.

For these particular diagonal labels reorder the ten coordinates so the nontrivial diagonal entries lie in the first four positions. There are one, two or four of them respectively. The other six positions are fixed. This is a calculation with a four-dimensional upper block and six constant coordinates. A general exterior square in rank ten does not have this splitting.

At colour $i$ label the short and long flags $2i$ and $2i+1$. For label $b$ use first column $(0,1,t,\ldots,t^5)$ with zero upper block and $t=b+1$. The upper entries in the next four short columns are constant. All other variable entries are integral combinations of $1,x,y$ from the fixed generator in the script. The long flags have five extra columns. In a square with six first columns, eliminate these to get the upper four-by-four determinant up to a constant. With five, apply the functional with coefficients of $\prod_b(T-t_b)$ to the bottom entries to obtain a five-by-five determinant.

Each of the 7,470 evaluation lists is checked on all six omitted minors. Reduction modulo $2^{61}-1$ attains the upper degree bound on the norm of every used minor $c+dy$. The norm $c^2-(x^3+17)d^2$ is squarefree, prime to $d$, and coprime to every other norm in that list. These tests imply the characteristic-zero assertions by nonvanishing of the corresponding leading coefficients and resultants. They give simple disjoint divisors and the marked kernel entries by minors. Every lower square projection needed in (1) is matched this way or is a unit. The calculation requires the actual used lists only.

| Per map | Count |
|---|---:|
| Ordinary rows | 756 |
| All-short rows before simplification | 726 |
| Evaluation lists | 7,470 |
| Square deletion lists | 3,780 |
| Positive pairs | 22,590 |
| Unit projections | 90 |

The ordinary determinants have pairwise distinct normalized norms and the five residue columns have rank five. For an all-short row there are five extra columns, at least two marked since a single short slot supplies at most four extras. The upper four-by-five matrix is constant with every maximal minor nonzero. Its unique relation forces the marked extra coefficients to be proportional at every determinant zero. This kills all those rows in $\bar W_5$. All other internal cancellations are checked using the actual ordered square and the removed slot.

**Returning to the function equations.** In the [function convention](SOURCE-FACTORIZATION.md#3-a-function-version-without-a-minor-hypothesis) let $U$ be the signed sum of the evaluation lists. Set
$$
       d=-\partial U,\qquad T=\iota_5 d-X_J .
$$
Use for $X_J$ the pointed $Q$ terms at the ordinary end. The program expands the pointed sums independently and checks
$$
 \partial d=0,\quad L\iota_5 d=J\iota_5 d=0,\quad
 JT=0,\quad LT=-LX_J .
$$
It checks the projection by omitting the two marked slots in both orders. At a positive face the ordered coefficients are those of the same square kernel line. At a zero prefix the surviving four marks are the ordinary face or the all-short face. The preceding proportionality kills the all-short contribution after signed deletion. Thus $\Pi T=0$ on the constant-frame runs. Since $J,\Pi$ retain the first label, the components of $T$ are allowed corrections, including every exterior label.

Each nonunit square has a formal label. All units have one common label. The formal equations descend under substitution of the functions. Of the 7,470 lists, 6,300 have no repeated unit. A repeated unit gives zero in the alternating list and at every nonconstant face. Per map the replay counts 37,800 terms of $d$, 189,000 terms of $\iota_5 d$, 185,220 terms of $T$ and 3,948 first-panel coordinates of $LX_J$ on these labels. These counts precede any additional equalities of functions. This checks an actual filling on the indicated source cycle.

**Moving frame control.** In the exterior-square calculation keep the ordinary endpoint and change the upper short frames by left multiplication by a constant invertible matrix times
$$
                  \begin{pmatrix} I_2&y I_2\\0&I_2\end{pmatrix}.
$$
The power of $y$ in a minor taking $j$ columns from one such frame is at most $\min(j,4-j)$ by expansion or complementary minors. This supplies the modified norm degree check. The same internal cancellations hold. Now the six all-short terms with five prefix lengths one have distinct norms occurring only once among all endpoints, and each has rank five. All fifteen unordered products of two residue entries, allowing squares, have distinct projective lines. The check substitutes $y=-c/d$ and clears $d$ in each column. Thus no ordered ratio of two distinct entries agrees projectively with a different ordered ratio. This separates the four-mark faces under translation and permutation. These six contributions survive even after deletion in the free projective rows.

The moving calculation checks the difference of endpoints, retaining the all-short term in $\Pi T$. It has 7,470 unrepeated lists and 44,820 terms of $d$. Subtracting its identity from the constant-frame identity fills the moving terminal sum. This control rules out dropping that endpoint during elimination. It supplies no obstruction to the full correction space.

## 6. A sufficient condition with varying covectors

Here is a class for which one can remove the remaining term in (4). It allows the covectors to change from simplex to simplex. Work directly in the original rank $r\ge m$ and put $l=r-m+1$. Assign to every top simplex $\sigma$ a list of $l$ covectors $w_{\sigma,b}$ in $(A^r)^*$, independent over $F=k(C)$. Transport the lists equivariantly. A vertex represented by $g$ uses columns of the form $g v$ for variables $v$ at its colour. Collect all the rows $w_{\sigma,b}g$ at that colour, across all incidences.

At each colour impose the following two tests on the collected matrix.

- Its row rank $h$ over $k$ equals its row rank over $F$. For the former rank expand the finitely many entries in a common basis over $k$.
- The maximal minors of a $k$-row basis generate the unit ideal of $A$.

In characteristic zero these two tests suffice. In positive characteristic additionally require that every size-$r$ prefix union uses at least one column from a colour with $h<r$, or check admissibility directly. Only the $l$ available positions per colour are used for this condition.

**Claim.** On any such finite cycle $X$ there is a terminating filling of $\theta_r(X)$ by evaluations and deletions. The same holds for any finite sum of cycles satisfying these conditions separately.

**Construction.** The $h$ rows at a colour extend to a basis of $(A^r)^*$. Indeed they give a split surjection onto $A^h$ and the kernel has trivial determinant, hence is free over the Dedekind domain $A$. In that frame take the first $h$ coordinates of each variable column to be independent general constants and the others to be independent sections with arbitrary first jets. Transport the resulting columns by $g$. Every $w_{\sigma,b}$ now takes constant values on all the columns in its simplex, even though its transported expressions at different slots need not be equal.

At any affine point all column values in a given simplex are independent variables before imposing open conditions. Thus a rank failure below square size and a common zero of two incident determinants each cost at least two conditions. For a square the incidence with the moving point is generically a smooth determinant divisor. In characteristic zero, on its rank-$(r-1)$ locus project this smooth incidence to the parameter space. Both have the same dimension. Nondominant components can be avoided and the dominant ones are generically étale by separability. The excluded rank-$(r-2)$ locus costs four conditions at a fixed point. Hence a general choice has simple zeros.

For the additional positive characteristic condition choose one column with a free derivative. On the determinant hypersurface the cofactor for varying that column in one available nonzero direction is generically nonzero. Indeed choose the other $r-1$ values to span a hyperplane avoiding the direction. Its exceptional set thus costs a second condition. Elsewhere the derivative equation is independent using the free jet. This supplies the same simple-zero test in that case. Intersect all these finite open conditions.

For each prefix choice, $l-1$ columns are projected out. Their values against the $l$ covectors are constants, so a nonzero **constant** combination $w$ annihilates all of them. Its values on the $m$ marked columns are constants, not all zero since the square is invertible over $F$. Applying $w$ to the relation at each determinant zero gives one nontrivial $k$-linear dependence among the $m$ residue columns on the entire divisor. Thus every row is deficient. Use [the terminating circuit reduction](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations) on each, retaining its exterior faces and signs. This proves the claim. Over the effective countable fields of the first-failure test the open choices can be found by enumeration. The argument gives no bound on the search for covectors themselves.

### A nonbounding example with no invariant finite set of free lines

~~~sh
.venv/bin/python -IB roadmap/overlap_covectors.py --engine ../Riemann-Encabulator-2
~~~

Use the same elliptic curve as §5. In rank five put
$$
 u=(1,1,1,1,1)^t,\quad v=(1,1,1,1,-4)^t,\quad P=I+xuv^t,\quad
 D_0=\operatorname{diag}(1,7,7^2,7^3,7^4),\quad D_1=P D_0 P^{-1}.
$$
Here $P^{-1}=I-xuv^t$. Take the four-dimensional torus with two steps per direction. The colours are the sixteen binary vertices. From each starting colour run through each permutation of the four directions with its sign, toggling one bit at each step. The first three directions multiply by $2I,3I,5I$ respectively. The fourth multiplies by $D_t$ with $t$ the initial fourth bit. Take successive products starting at the identity. Internal faces cancel by adjacent interchange. End faces match by toggling the omitted direction and translating the group labels. The fourth step commutes with the three central steps.

The primes in the determinant give step valuations $5,5,5,10$ along their respective axes. Normalizing at the first remaining vertex recovers the relative labels from the colours and the valuation differences, since the fourth step occurs at most once in a simplex. The [script](overlap_covectors.py) checks 384 top simplices, 960 transported faces and boundary rank 383. The [determinant volume cocycle](SOURCE-FACTORIZATION.md#7-exact-replays) pairs to $384\cdot5^3\cdot10=480000$, proving nonbounding. The pairing with $(D-2i)X$ is $14\cdot480000=6720000$, so this is not a primitive example.

The fourth loop has product $D_0D_1$. A finite orbit of free summand lines would give an eigenvalue of a positive power in $A^\times=k^\times$ and hence a constant eigenvalue of $D_0D_1$ itself. At $x=0$ the only candidates are $7^{2j}$ for $0\le j<5$. At $x=1$ the script excludes all five by integral determinants. Thus the [fixed-line construction](SOURCE-FACTORIZATION.md#4-a-source-formula-with-matching-cofactors) cannot use such an orbit for this transport.

In a simplex starting on side zero take $w=e_5^t$, and on side one take $w=e_1^t P^{-1}$. These are left eigenvectors of the respective steps. The transported covectors at each colour span just these two rows over $k$. They extend to a basis by adjoining $e_3^t,e_4^t,e_1^t+e_2^t$, as the determinant is a unit. The script chooses the first two coordinates constant in this basis, and the remaining three linear in $1,x,y$. Each simplex has a different determinant line of order 16. All residue arrays have rank exactly four, with every four columns independent. For the upper bound apply the displayed covector. For the lower bound the script computes the integral determinants, preserves the norm degrees by good reduction as in §5 and tests all four-column ranks by the cofactor substitution. None of the 384 rows is killed just by two proportional columns. Section 6 therefore gives a simultaneous finite reduction on a nonzero homology class, without selecting a common covector for its two sides.

## 7. The primitive coefficient and the remaining assertion

Use the [actual boundary operator $B$](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction). For an elliptic tuple $(x,y,z)\in\ker B$ put $i,D,W$ in this order. The terminal classes in (4), mapped to $\mathcal Q_5$, are respectively
$$
                \Theta_5(x),\qquad 2\Theta_5(x),\qquad 3\Theta_5(x).
$$
A filling of a combination with coefficient $a+2b+3c\ne0$ suffices. For example, it would suffice to find a representative of $Wx$ homologous to a finite sum of cycles meeting §6. This is a sufficient condition for that primitive. There is no proof that such representatives always exist.

**Integral check.** Use [RE2 at 57e603a](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/57e603aa30553092f57ae24a5ddcee135cbf0dc0/docs/INTEGRAL-COMPRESSION.md#run-and-replay), with Lean 4.37.1 on the path. Set RE2 to this checkout and SOLVER to the built executable. The other scripts need only the checker files from that checkout.

~~~sh
RE2=../Riemann-Encabulator-2
cargo build --locked --release --manifest-path "$RE2/companions/mcp/native/Cargo.toml"
SOLVER="$RE2/companions/mcp/native/target/release/encabulator-solver"
python3 -IB roadmap/overlap_schur.py --engine "$RE2" --solver "$SOLVER" --lean "$(command -v lean)"
~~~

The [replay](overlap_schur.py) uses the complexes $\mathbb Z^b\xrightarrow{M}\mathbb Z^{b+1}\xrightarrow{p}\mathbb Z$ with weights $0,0,1$. Take the five switches $e_j-e_{j+1}$ with $p=(1,\ldots,1)$, then the two primitive relations $(-2,1,0)^t,(-3,0,1)^t$ with $p=(1,2,3)$. In both cases cancellation leaves a single differential $\pm1$ in the last two positions.

| Matrix | Target | Unit pivots | Image member | $p$ on target |
|---|---|---:|---|---:|
| Switches | $e_0-e_5$ | 5 | Yes | 0 |
| Switches | $e_0$ | 5 | No | 1 |
| Witnesses | $(1,1,-1)$ | 2 | Yes | 0 |
| Witnesses | $(0,0,1)$ | 2 | No | 3 |

The native solver, independent checker and formal replay concern these four finite integer problems. In particular the last row only excludes the span of the two witness columns. It does not separate the full geometric correction space.

**Lifting a successful input.** For a basis of the finite kernel, keep the lists from the comparisons and any terminal filling. A row decomposition $b=\bar R_m U+Z$ with $\bar\delta_m Z=0$ gives the function cycle $d=-\partial U$. As in §5, take $T=\iota_m d-X_J$. Its components by first label are in $\ker J\cap\ker\Pi$ and give actual preimages of $R$ under $C$. Use the [section of the boundary image](SOURCE-FACTORIZATION.md#1-the-source-and-the-actual-rows) to extend this to $R=CA+HB$. The [common determinant construction](COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant) then recovers the exterior form $\Pi Y(\ker B)\subseteq\Pi T(\ker E)$, with $T$ now denoting the recovery map of that note. These steps require a successful filling on every kernel basis vector.

**Open.** Produce the full-support filling for every prescribed primitive, or an independent combination as above. The all-weight statement needs every $n\ge2q\ge4$ in each characteristic. The [exterior coefficient](EXTERIOR-MAPS.md#1-removing-products-before-testing-a-weight) is $m-2^{q-1}$. When it vanishes the exterior cube has coefficient $3^{q-1}-m(m+1)/2$, odd since $4\mid m$. For example $(q,n,m)=(5,15,16)$ gives $-55$, checked by the §4 command. The cube would then need its own filling. The [first-failure argument](FIRST-ORBIT.md#4-a-universal-test) applies only after the universal assertion is established. Neither the elliptic case nor rational Beilinson–Soulé vanishing follows from the present cancellations.

[The frame comparison](FRAME-RESIDUES.md) identifies the obstruction to a simultaneous equivariant lift. [Fibre reduction](FIBRE-RESIDUES.md) and [signed returns](RESIDUE-RETURNS.md) give a smaller equation and partial solutions.
