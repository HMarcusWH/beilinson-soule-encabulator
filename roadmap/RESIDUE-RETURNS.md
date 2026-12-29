# Signed cancellation and a limit on two-function transfers

28 December 2026 · BS72–BS75 · Research proofs for review · [Exact elliptic checks](residue_returns.py) · [One mixed column](FIBRE-RESIDUES.md) · [Rank-six comparison](FRAME-RESIDUES.md)

**Results.** A finite return matrix has an exact test by signed paths, including a dual calculation when the test fails. An elliptic family has simultaneous fillings across different lifts with a common nonzero quartic remainder. There is also a limitation, valid with unbounded poles. Even allowing every projective identification, evaluations with just two functions above order four cannot fill a nonzero sum supported at order five in the full-rank row space. One needs further relations such as the coupled deletions.

## 1. What a signed return certifies

Use rational finite chains. Let $C$ be actual move columns and $F$ a finite list of vectors containing the required images of a basis of the [primitive source kernel](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) in its span. In the function version use $C=L(K_J)$ with the preimages retained. One may also work with the [total residue presentation](FRAME-RESIDUES.md#4-the-comparison-and-both-directions-of-the-test) and reconstruct afterwards. Suppose that on the **whole** set of rows we have
$$
          F(I-P)=CU,\qquad \sum_i |P_{ij}|\le1.                     \tag{1}
$$
This first equality includes exterior rows, even those which occur in only one lift. Draw an arrow $j\to i$ with sign $\operatorname{sgn}P_{ij}$ for each nonzero coefficient. A loss is a column with strict inequality. A terminal strongly connected component has no outgoing arrow.

**Theorem.** $I-P$ is invertible exactly when every terminal component contains a loss or a negative closed walk. In that case $F=CU(I-P)^{-1}$ is a finite rational construction. There is no iteration to a limit.

Indeed for a left fixed vector $w$ take an entry of largest absolute value. If nonzero, equality in the triangle inequality forces no loss there and forces $w_i=\operatorname{sgn}(P_{ij})w_j$ along every outgoing arrow. Propagate to a terminal component. A loss or a negative closed walk is impossible there.

Conversely, inside a terminal component with neither, choose a root and propagate its value 1 along all signed paths. The signs are well defined by closing paths back to the root. The resulting row is fixed on the corresponding diagonal block, since the absolute column sums are one. Order the components triangularly. This proves singularity of the whole matrix. The same maximum argument within a component gives a one-dimensional left fixed space on each such terminal block. A nonterminal diagonal block has a strict loss on restriction. Thus the union of the nonterminal blocks has invertible $I-P$ on restriction. Assign the terminal values independently and solve the nonterminal equations uniquely. This computes a basis $W$ of the left fixed space. It also proves the version that follows signs from each starting vertex, used in the replay.

**Surviving directions.** Choose any right inverse $S$ of the full-row-rank $W$, using zero columns for an empty basis. Then $\ker W=\operatorname{im}(I-P)$. For any coefficient vector $a$ solve
$$
         (I-P)b=a-SWa,\qquad Fa=CUb+FSWa.                           \tag{2}
$$
Only $FS$ requires additional tests, and only on the combinations $Wa$ requested by the source. This remains true when $F$ has a kernel. The fixed space by itself is not a geometric separator. A separator must annihilate every allowed column and respect all dependencies among the $F$ columns. A positive self-loop of weight one is precisely what the unchanged endpoint in [FLAG-OVERLAPS §4](FLAG-OVERLAPS.md#4-which-terminal-sums-vanish) would produce.

**Dual assertion.** If $\phi C=0$ then $\phi F$ is a row combination of $W$. Apply (2) to all requested coefficients. If the remaining combinations vanish for every algebraic $\phi$ on the full row space killing the full move space, the requested image lies in that space by algebraic basis extension. Conversely such membership kills every pairing. For the unrestricted residue test the relevant functionals must also meet the [two global conditions](SOURCE-FACTORIZATION.md#6-which-separating-functionals-can-survive). For a finite source the vanishing implies the actual factorization $R=CA+HB$ by splitting the boundary image. This argument makes no finite-support assumption on the dual. A functional from one finite dictionary alone cannot establish failure.

## 2. A simultaneous elliptic family

Work on $y^2=x^3+17$ over $\overline{\mathbb Q}$ with involution $\iota:y\mapsto-y$. Set
$$
 L=x+3,\quad Q=x^2+x+1,\quad B_0=Ly,\quad A_0=x^3+1,\quad
 D=QB_0,\quad T=(1,L,Q,y),\quad f_a=A_0+aB_0,\quad s_a=2+aB_0.
$$
Write $P_a=[f_a;B_0,T]$. For any distinct nonzero parameters $a,b$ and any $c$ put $h=f_b+cDf_a$. Use only instances with simple disjoint entries in each evaluation below. These conditions hold for general choices. The pencil $f_a$ has no common affine base point, and the same holds for $s_a$. The added pencil with fixed $a,b$ has no base point since $f_b$ avoids $D f_a$. In characteristic zero general members are simple. Avoiding the finitely many old zeros is an open condition. Zero $c$ gives the original pencil.

Use the actual evaluation of $(f_a,h,1,L,Q,y)$. At $f_a$ the column $h$ is proportional to $B_0$. The face at $h$ has sign minus. At $L,y$ the first two functions agree. At $Q$ their restrictions are $s_a,s_b$ since $x^3=1$ there. Thus exactly
$$
 \bar R_5(f_a,h,1,L,Q,y)
          = P_a-[h;f_a,T]+[Q;s_a,s_b,1,L,y].
$$
The last row is exactly $\bar R_5(Q,s_a,s_b,1,L,y)$. At either small divisor the other small function is a nonzero constant. At $L,y$ both are 2. Subtract the second evaluation to obtain an honest transfer with no exterior coefficient. At $c=0$ the second packet is $P_b$. This is an unrestricted identity even before discarding deficient rows.

All $P_a$ have rank five by injectivity of $L_5$ on an order-six divisor. The packets at $h$ for $c\ne0$ have rank five by the same pole argument since $h$ has order fifteen. Their column ratios generate the full function field because $T$ contains $1,L,y$. The row at $Q$ has rank four, with a unique dependence up to scalar on the first three columns, by independence of $1,x,y,xy$ modulo $Q$. Its unordered pair of parameters can be recovered. Any projective equivalence preserves the dependent triple, and cannot exchange $L,y$ since $L^2/y^2$ is nonconstant modulo $Q$. Hence the common multiplier is constant and the triple determines the pair. For a five-column basis of unit lines there is no odd stabilizer. A nonidentity diagonal translation preserving the set acts freely, as a unit line has no nonidentity stabilizer, and thus has cycles of length five.

**Graph construction.** In the odd subspace put $F_a=P_a-P_{-a}$. Each directed edge $a\to\epsilon b$ supplies $F_a-\epsilon F_b$ with the two exterior repairs above, by subtracting its involute. Attach any number of further packets $[h;f_a,T]$ and their involutes by the same transfers. Work on a finite graph with a path to a negative cycle from every vertex. Choose a directed forest leading to such cycles, taking one negative simple directed cycle in each terminal component and routing the other vertices to them. Theorem (1) gives a terminating simultaneous solution. This applies to every choice of weights on these odd packets. Unbounded further lifts can use $h=f_b+uDf_a$ with arbitrary $u\in A$ under the same admissibility tests. Keep each companion involute with its actual function.

## 3. Why two high entries cannot finish order five

Here is a version for **every** elliptic size $m\ge5$ and also for some higher genera. Let $g\ge1$ in any characteristic, put $\ell=m+g-2$, and suppose
$$
                      \ell\ge 2g+2,\qquad \ell>4g-4.
$$
Use the free projective array space with rank-deficient rows discarded. Project away all determinants of order at most $\ell$. For elliptic curves such rows are automatically deficient. In higher genus this projection is part of the assertion.

Consider only evaluations with at most two functions of order greater than $\ell$, allowing arbitrary poles on these two. Allow every projective identification, including changing the low functions between moves. The projected span intersects the order-$(\ell+1)$ block trivially. For $g=1$ this block has order $m$.

If any row survives then the $m-1$ low functions form a basis $T$ of $L_\ell$, since $\dim L_\ell=m-1$. A single high function gives only a dependent list. With two, the relation is a difference of up to two packets $[f;g_0,T]$ and $[g_0;f,T]$ in the appropriate orientation. At a larger determinant of order $d$, the other function has smaller order or can be reduced to smaller order by subtracting a constant times the determinant. Call it $b$. For a full-rank packet we have $\ell+1\le\deg b<d$. The reduction here is just a description of its values. There is no assertion that the reduced function has simple zeros.

**Uniqueness at the higher end.** Suppose
$$
                           [f;b,T]=\pm[f;b',T']
$$
with both presentations of this reduced kind. Evaluation is injective on $L_{d-1}$. A common multiplier $u$ on $Z_f$ takes the first list to the second up to individual scalings and a permutation. In particular $uL_\ell\subset L_{d-1}|_{Z_f}$.

We claim that $u$ lifts to $L_{d-\ell}$. For a regular differential $\omega$ the values $u\omega$ annihilate $L_\ell$ under the pairing summing $t(P)u(P)\omega(P)/df(P)$ over $Z_f$. Indeed a lift of $tu$ of order at most $d-1$ times $\omega/f$ is regular at $O$. The entire annihilator is evaluation of $H^0(K+(d-\ell)O)$. The same residue argument proves inclusion, evaluation is injective since $\ell>2g-2$, and both dimensions equal $d-\ell+g-1$ by Riemann–Roch.

Denote the corresponding lift by $\eta_\omega$. For any two differentials the section
$$
                   \eta_\omega\omega'-\eta_{\omega'}\omega
             \quad\text{of } 2K+(d-\ell)O
$$
vanishes on $Z_f$ and has bundle degree $4g-4+d-\ell<d$. Hence it vanishes identically. The ratios $\eta_\omega/\omega$ for nonzero $\omega$ define a common function. Regular differentials have no common zero, by Riemann–Roch and the absence of functions of pole order one at a single point. Thus this function lifts $u$ and has no poles except possibly one of order at most $d-\ell$ at $O$.

At least $m-2$ independent members of $L_\ell$ must still land in $L_\ell$ modulo $f$. If the lift of $u$ has pole order $e>0$, then $e\ge2$. The space of possible members has dimension at most $\dim L_{\ell-e}+1$. The extra dimension is for a multiple of $f$ in the difference, since the products have order at most $d$. It is absent when $e+\ell<d$. Here a negative-index space is zero. For $e\ge3$ use $\dim L_{\ell-3}=m-4$. For $e=2$, $\dim L_{\ell-2}=m-3$. This excludes every case except $e=2,d=\ell+2$. Then $\deg b=d-1$ and $ub$ has order $d+1$. It cannot agree on $Z_f$ with a member of $L_{d-1}$, as their difference divided by $f$ would have pole order one. Thus $u$ is constant. The lower active line and the low basis are unique up to scaling and ordering. The active line is distinguished by its pole order after reduction. In particular the full-rank higher endpoint has no odd stabilizer.

**Eliminate all maximal heights.** In any finite combination take the greatest determinant order $d>\ell+1$ with surviving high endpoints in the columns. For an edge between two equal-height labels $f,g_0$, make them monic and set $b=g_0-f$. Both endpoints have the same reduced data $(kb,T)$, since the sign of a column is immaterial. They either both survive or both vanish. An edge to a smaller label has a full-rank high endpoint whenever the low basis is independent. Within a connected block of equal-height edges the reduced data stay fixed by uniqueness, and every high label differs from the others by a constant multiple of $b$.

Choose one ordering of $T$ in that block and put the active entry first. All horizontal edges are differences in these orientations. Every descending edge reaches the **same** lower packet if it exists. Its determinant is $b$ up to scale and the high labels all agree modulo $b$ up to scale. This packet can itself be zero. If the high coordinates cancel, summing their equations shows that the total descending coefficient is zero. This includes blocks consisting of a single vertex. Remove these columns and repeat. At height $\ell+1$, two high functions become dependent with $L_\ell$ after cancellation of the leading term. Thus no nonzero result supported at height $\ell+1$ is possible.

This is an obstruction for a specified family of evaluations. It does not apply when one also uses deletion columns or evaluations with more high entries. In particular §2 starts higher and does not contradict the theorem.

## 4. Replay and remaining claim

~~~sh
python3 -IB roadmap/residue_returns.py --engine ../Riemann-Encabulator-2 --full
~~~

Use the [RE2 rational checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/218f24fc949f421376c631931d7b3d8cd486a3a7/verification/check_relative_image.py). The [replay](residue_returns.py) tests all 2,040 sign choices on cycles of lengths three to ten, three rational branching controls and three cycles of length 210. The last three test the linear criterion only.

The elliptic arcs are $(1,2),(2,3),(3,-1)$, with additional packets at $h=f_2+cDf_1$ for $c=1,2$. Use the actual involutes for the other half. The two extra lifts share the quartic repairs of the first edge. Exact function identities give the congruences, with good reduction for coprimality and simplicity. The script replays (1), constructs all five preimages, and checks their full boundaries. Replacing the closing arc by $(3,1)$ is a separate control.

| Closing arc | Signed edge columns | Quartic unit columns | Rank on all rows | Exterior rank | Covered odd directions |
|---|---:|---:|---:|---:|---:|
| $(3,-1)$ | 5 | 6 | 11 | 6 | 5 of 5 |
| $(3,1)$ | 5 | 6 | 10 | 6 | 4 of 5 |

The six individual repair columns are available independently. All ten high rows and all six quartic rows are retained. The successful reconstruction uses halves. Removing the last repair loses coverage. A finite separator for the positive loop applies to that dictionary only.

**Open.** For arbitrary prescribed sums in [the four-fibre test](FIBRE-RESIDUES.md#2-at-the-minimal-order), prove simultaneous generation using the additional coupled relations. In all weights one still needs the unrestricted assertion on the source of [FRAME-RESIDUES §1](FRAME-RESIDUES.md#1-the-source-and-a-single-differential). The graph calculation neither produces such a graph for every source nor rules out other kinds of fillings.
