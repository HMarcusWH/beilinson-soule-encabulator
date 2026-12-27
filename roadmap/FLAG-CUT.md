# Cutting a chamber flag between two places

27 December 2026 · Research proof for review · [First failure](FIRST-ORBIT.md) · [Two places](TWO-PUNCTURES.md) · [Replay](flag_cut.py)

Use finite rational chains. The new input is explicit from the top orbit cycle. One can choose where to cut. Only one horizontal type set is needed for the unknown. In degree four this gives a triangle test in rank nine or a graph test in rank seven. The two targets differ. The construction works in every degree of [the universal test](FIRST-ORBIT.md#4-a-universal-test).

## 1. The input and the equations

Let $C/k$ be a smooth connected projective curve over an algebraically closed field, in any characteristic. Choose distinct points $O,P$. Write $A=k[C-O]$, $F=k(C)$, $q\ge2$ and $n\ge 2q$. Take $x\in H_n(\mathrm{GL}_{n+1}(A))$ stabilizing to a pure weight-$q$ primitive. Let $X$ be its top building orbit cycle, padded with one trivial line to rank $r=n+2$. We use **determinant valuation** $i$ in $[0,r-1]$ to choose actual lattices at $O$. In the original rank use $[0,n]$ before padding. Every term of $X$ has types $0,\ldots,n$ in this order.

In rank $N$ take the simultaneous quotient of the two reduced buildings by
$$
 \Gamma=\{g\in\mathrm{GL}_N(k[C-\{O,P\}]):\det(g)\in k^\times\}.
$$
Write $C_{u,v}$ for the rational product chains. Here $d_O,d_P$ are **unsigned with respect to the other factor**. Each uses alternating deletion in its own factor. They commute, and $d=d_O+(-1)^u d_P$ on $C_{u,v}$. Orient a consecutive simplex at $P$ by its actual successive colength-one steps, even across a wrap of the types modulo $N$.

Choose $1\le b\le n-1$, put $a=n-b$ and set $s=b+1$, $N=r+s$. Construct $T_bX\in C_{a,b}$ as in §2. Use the single equation
$$
                  T_bX=d_Od_P L,\qquad L\in C_{a+1,b+1}.             \tag{1}
$$
Allow only simplices in $L$ with $O$ types $\{0,b+1,\ldots,n+1\}$ and cyclically consecutive $P$ types. There are at most $N$ type pairs, each column with at most $(a+2)(b+2)$ terms. The target is separately a boundary in both directions.

**Theorem.** Under [the lower-weight hypothesis (L)](FIRST-ORBIT.md), (1) is solvable if and only if the generic primitive is constant modulo the image from $k$, meaning its class in the quotient is zero. For $b=1$ the same assertion holds with just **one** auxiliary line, $N=n+3$, and with $L$ restricted to differences of two triangles sharing their long edge. Equivalently use §4's graph cycles in a strip fixed before searching.

For $q=2$ the hypothesis is automatic. On elliptic curves over $\overline{\mathbb Q}$ in degree four use also the projected inputs of [EXTERIOR-MAPS §3](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers). There is a pure lift with identical top cycle, and $K_4(k)_{\mathbb Q}=0$. Taking $b=2$ gives $N=9$, tetrahedra of types $0,3,4,5$ at $O$ and at most sixteen terms per column. Taking the short graph version gives $N=7$ and $O$ types $0,2,3,4,5$. These tests need no chosen two-axis comparison. They do not give a filling of the different input of [DOUBLE-BOUNDARIES](DOUBLE-BOUNDARIES.md).

## 2. Coupling an initial segment to extra lines

Use $Z=X$ of dimension $m=n$, or, **if it exists**, a chamber chain $Z=W$ of dimension $m=n+1$ at rank $r$ with $\partial W=X$. Denote unsigned omission by $\delta_i$. All labels retain the original types. Thus
$$
 \delta_i X=0\ (0\le i\le n),\qquad
 \delta_i W=0\ (0\le i\le n),\qquad
 \delta_{n+1}W=(-1)^{n+1}X .                                    \tag{2}
$$
Indeed distinct missing types have disjoint support in the quotient. Padding the original chambers preserves every face identification. It is an equivariant simplicial map since the normalized lattices of a simplex are nested within one period.

Take $B\ge0$ bounding the widths of all vertex bundles in $X$, including the padding. With $g$ the genus choose an integer
$$
 H>(r-1)(1+\max(B,1,2g-1))+2g+5.
$$
This works also for **every** $W$ by [the width bound](COFINAL-FILLINGS.md#2-a-fixed-collection-of-charts). The normalized degrees now lie between $1-r$ and zero. Width is unchanged by twisting, and each slope differs from the mean by at most the width.

Write an individual term as $D_0\supset\cdots\supset D_m\supset\pi D_0$ with uniformizer $\pi$ at $O$. Each step has colength one. Use the same letters for the bundles obtained with the standard frame off $O$. Put $M_i=D_i\oplus\mathcal O_O^s$ at $O$, with $\mathcal O_O$ denoting the local valuation ring. For $0\le j\le\min(s,n)$ choose a basis $e_1,\ldots,e_j$ of $D_0/D_j$ so that $D_i/D_j$ is spanned by the last $j-i$ vectors for $0\le i\le j$. Define a lattice $G_j$ at $O$ by the conditions
$$
 \begin{split}
 &v\in D_0,\qquad w_\ell\in\pi^{-1}\mathcal O_O\ (\ell\le j),
                \quad w_\ell\in\mathcal O_O\ (\ell>j),\\
 &v\bmod D_j=\sum_{\ell=1}^j(\pi w_\ell\bmod\pi)e_\ell .
 \end{split}                                                       \tag{3}
$$
In particular $G_0=M_0$. The $j$ poles and $j$ conditions cancel in the determinant. We have $G_j\supset M_j$ and $\pi G_j\subset M_m$.

At $P$ keep the standard core lattice and take the lattices of $\mathcal O(h_\ell P)$ in the extra slots, where
$$
 -H\le h_1\le\cdots\le h_j\le H,\qquad h_\ell=H\quad(\ell>j).
$$
Use the oriented integral staircase subdivision of [PUNCTURE-TRANSFER §3](PUNCTURE-TRANSFER.md#3-subdivision-and-cost), with coordinates $H-h_\ell$. The large simplex has corner $i$ with the first $i$ heights low and the others high, $0\le i\le j$. Each of its $(2H)^j$ top simplices moves one slot down one step at a time in a unit box. The coefficient is the sign of that order of steps. These are building simplices since no slot moves twice and the core stays fixed.

Pair this $P$ chain with the following $O$ simplices, then sum with the coefficients of $Z$.
$$
 \begin{array}{c|l|c}
       & O\text{ simplex} &\text{bidegree}\\ \hline
 T_j Z &[G_j,M_{j+1},\ldots,M_m] &(m-j,j)\\
 U_j Z\quad(j\ge1)&[G_j,M_j,M_{j+1},\ldots,M_m] &(m-j+1,j)
 \end{array}
$$
Changing the basis in (3) uses a lower triangular constant transformation on the auxiliary slots. It preserves all the $P$ lattices because later heights are at least as large. A change of core representative acts on the whole tuple, preserving the standard core at $P$. Hence these are well-defined simultaneous orbits. This holds even if one keeps actual lattices at $P$.

## 3. Face identities and detection

For $1\le j\le\min(s,n)$ the identities are
$$
 d_P U_j Z=(-1)^j T_{j-1}Z,\qquad d_O U_j X=-T_j X.                \tag{4}
$$
To check the first, interior subdivision faces cancel. On each large facet one identification must work for all the lattices of the small face.

- **Low endpoint.** At $h_1=-H$ lift $e_1$ to the fibre of $D_0$ at $O$. Realize that value on the pole generator by $f:\mathcal O(O-HP)\to D_0$, possible since $H^1(D_0(HP-2O))=0$. Subtract $f(w_1)$ from $v$. Integral $w_1$ maps into $\pi D_0$, so all $M_i$ in the list are preserved. The first pole slot is now free. The core lies in $D_1$ with the remaining condition in $D_1/D_j$. This forgets $D_0$.
- **Merged heights.** At $h_i=h_{i+1}$ arbitrary changes of basis in the merged two-dimensional block preserve the $P$ lattices. The common quotient condition only depends on the coarser flag omitting $D_i$. This forgets that intermediate vertex.
- **High endpoint.** At $h_j=H$ lift the last coordinate of (3) on the core fibre to $f:D_0\to\mathcal O(O+HP)$. This uses $H^1(D_0^\vee(HP))=0$. Subtract $f(v)$ from $w_j$. It is integral on $D_i$ for $i\ge j$. The new slot is integral and free. The remaining condition on $v$ is precisely the one modulo $D_{j-1}$. The suffix starts at $M_j$, giving $T_{j-1}$.

Both vanishings follow by the slope bound and Serre duality. Both shears have determinant one, are regular with regular inverse off $O,P$, and preserve the $P$ lattices along the indicated facet. Thus the low and merged terms vanish by (2). The high facet has sign $(-1)^j$. For $d_O U_j X$, deleting $G_j$ forgets $D_0$ and deleting a later $M_i$, $i>j$, forgets $D_i$. Only deletion of $M_j$ remains, with sign minus. This proves (4).

Consequently $T_bX$ is separately exact by $U_bX$ and $U_{b+1}X$ when $s=b+1$. For any $s\ge b$ the total boundary of $U_jX$ is $-T_jX+(-1)^{n+1}T_{j-1}X$. Thus $T_bX$ represents $(-1)^{b(n+1)}$ times the class of $T_0X$. The latter is the orbit image of $x$ for the block inclusion into $\Gamma$. Indeed the padded building map at $O$ and the high fixed vertex at $P$ are equivariant. Stabilizers of product simplices preserve actual lattices at both points and span finite-dimensional algebras by gluing on the proper curve. By [FIRST-ORBIT §2](FIRST-ORBIT.md#2-a-detection-lemma-for-actions) a total boundary kills the generic primitive modulo constants under (L). A double boundary is a total boundary, since $d(d_P L)=d_Od_P L$.

Conversely, under (L) a constant primitive gives a $W$ by [FIRST-ORBIT §3](FIRST-ORBIT.md#3-sharp-size-and-stabilization). Deleting $G_b$ in $T_bW$ forgets $D_0$. Among suffix deletions only the last contributes, with sign $(-1)^{n+1-b}(-1)^{n+1}$. Thus
$$
          d_O T_b W=(-1)^b T_b X,\qquad L=-U_{b+1}W              \tag{5}
$$
solves (1) by (4), with at most $(2H)^{b+1}|\operatorname{supp}W|$ terms. Its horizontal vertices have exactly the required types. This proves necessity. Formula (5) depends on a filling and cannot serve as the missing construction of one.

## 4. A single line and graph cycles

Put $b=s=1$ and $N=n+3$. Use the actual graph at $P$ whose directed edges are inclusions of colength one, with reverse traversals counted negatively. Keep actual determinant valuations in $[-H,H]$ at both ends. At each fixed $O$ simplex take this graph modulo the stabilizer of that simplex in $\Gamma$. In the graph equation use actual $P$ vertices also for the target.

The test is to write
$$
     T_1X=d_O A,\qquad A\in C_{n,1},\qquad d_P A=0,                \tag{6}
$$
using just these graphs and $O$ types $0,2,\ldots,n+1$. Here the notation for $C$ retains the indicated extra lattice data. Equivalently take $d_O$ of finite circuits in those graphs as columns. Parallel edges must be kept. The graph description follows by partitioning by $O$ simplex orbit. Every finite rational circulation is a linear combination of circuits by clearing denominators and following oriented edges.

If $W$ exists take $A=-T_1W$. Equation (5) gives the first equality. At the two ends of the height interval in $T_1W$, the low shear forgets $D_0$ and the high shear leaves $M_0,M_2,\ldots,M_{n+1}$, forgetting $D_1$. Both vanish by (2). The identifications work on actual $P$ lattices and the determinant valuation there is $-h_1$. The cost is at most $2H|\operatorname{supp}W|$. Conversely a solution projects to reduced product chains and gives $d A=T_1X$. Apply §3. The same endpoint argument and $d_O U_1 X=-T_1X$ show directly that $T_1X$ is a cycle in both directions.

**Consecutive triangles suffice.** Allow the full actual lattice graph for this step. At fixed horizontal simplex, every finite cycle in its quotient is a sum of boundaries of diamonds
$$
         [D,B,E]-[D,B',E],\qquad D\supset B,B'\supset E,           \tag{7}
$$
where $B\ne B'$ and each step has colength one. Indeed $B\cap B'=E$ and $\pi_P D\subset E$, so both triangles project to consecutive building simplices.

First work before quotienting. Two downward paths from $D$ to $E$ agree modulo diamonds. Induct on the length. For distinct first steps, use their intersection, of colength two, then a common descending path to the endpoint. Apply induction below each first step. Every graph loop can be compared to downward paths to a common sublattice of its finitely many vertices. This proves the assertion upstairs.

Now let $J$ be the horizontal stabilizer. Paths from a fixed vertex $v$ to $gv$ give a homomorphism from $J$ onto quotient first homology modulo diamonds. Indeed paths agree there by the upstairs proof, multiplication translates the second path, and every closed edge walk in the quotient lifts starting at a chosen representative of its first vertex. A connecting path changes its basepoint to $v$. Elements fixing a vertex map to zero by going to that vertex and returning along a translate. By [TWO-PUNCTURES §1](TWO-PUNCTURES.md#1-chains-and-the-stabilizer-of-one-simplex), $J$ is generated by such elements. Determinant valuation zero makes any fixed reduced vertex an actual fixed lattice. This proves the assertion downstairs, with rational span understood.

Apply (7) to the solution from $W$, then project to reduced product chains. This gives (1) with $s=1$, the stated restriction on $L$, and at most $4(n+1)$ terms after cancellation per diamond column. The converse again follows from total detection. The strip bound is imposed on (6). The diamond construction may leave it.

## 5. Scope and replay

For every input of [FIRST-ORBIT §4](FIRST-ORBIT.md#4-a-universal-test), choose one admissible cut and one auxiliary point. Requiring a solution for each input is equivalent to the full conjecture. Full vanishing gives (L) and a zero stabilized primitive. Conversely take a least failing weight and then a least transcendence degree for a failing degree in that weight, as in the cited proof. The resulting primitive is nonconstant and (L) holds. Section 3 then rules out a solution at **every** cut. This argument includes strictly negative motivic degrees. There is no rank-two comparison in it.

Run [flag_cut.py](flag_cut.py) with

~~~sh
python3 -IB roadmap/flag_cut.py --engine ../Riemann-Encabulator-2
~~~

The replay uses alternating coloured flags with one fixed final vertex, retaining every deletion. It checks the signed staircase, the endpoint identifications, both partial boundaries, the total sign, (5) and (6). It also checks the lattice diamond calculation on finite intervals. B9 and B10 test boundary images and cancellation after identifying shared faces, with negative controls. These are finite checks of the formulas. The existence of a finite solution for every primitive input remains **open**.
