# The split locus cannot supply a rank-six filling

Use [the elliptic orbit notation](ORBIT.md). The argument works over an algebraically closed field of arbitrary characteristic. All chains and homology have rational coefficients. Let $Z_n\subset Y_n$ consist of cells for which the associated bundle with its partial flag decomposes into at least two nonzero direct summands as a flagged bundle. A face inherits such a decomposition, so this is a subcomplex. This is a geometric splitting condition. Merely requiring a nonscalar automorphism gives a potentially larger subcomplex in characteristic zero.

**Proposition.** The block map from $Y_5$ to $Y_6$ induced by adding a line maps into $Z_6$ and is injective on fourth homology with target $Z_6$. More generally the images from the different unordered two-summand decompositions of $A^n$, up to $G_n$, are independent on $H_{n-2}(Z_n)$ after taking the coinvariants of block permutations preserving the isomorphism classes. In particular every filling in $Y_6$ of the stabilization of a nonzero top cycle of $Y_5$ must use indecomposable flagged chambers. This includes the [finite-characteristic fillings](FINITE-ORBIT.md).

## 1. The resolution

Fix a cell and distinguish the individual occurrences of its indecomposable summands, of which there are $m$. Consider the poset of partitions of these $m$ occurrences into at least two nonempty parts, ordered from finer to coarser. Form its normalized rational chain complex and take coinvariants by the permutations of isomorphic occurrences. For $m=1$ the complex is empty. For $m\ge2$ its augmentation to the rationals is a quasi-isomorphism, since the discrete partition is initial and rational finite-group coinvariants are exact.

Intrinsically the basis in degree $q$ consists of isomorphism classes of flags of decompositions, with $q$ consecutive strict coarsenings. Indeed the finest decomposition is a splitting of the object into nonzero subobjects, and each higher level simply groups those subobjects. Krull–Schmidt identifies the resulting isomorphism classes exactly with the orbits of partition chains used above. Passing to a face preserves the given decomposition and its coarsenings even if some of the individual summands split further. This gives a coefficient system, without any need to choose compatible indecomposable splittings at neighboring cells.

Sum over cell orbits with the usual cellular differential. The resulting double complex with cellular degree $p$ and resolution degree $q$ computes $H_*(Z_n)$ by the preceding augmentation. The map on the $q=0$ column simply forgets the chosen splitting.

## 2. A dimension bound

Take homology first in the cellular direction. In resolution degree $q$, fix the number $b$ of blocks in the finest partition. Fixing an order on these blocks gives the system $P_b$ of [ordered decompositions](ORBIT.md#2-decompositions-of-a-lattice-chain), together with a finite choice of a flag of $q$ strict coarsenings on their indices. Take coinvariants for simultaneous permutations of the blocks and the indexing data. This is a direct summand rationally.

For fixed ordered summands $U_1,\ldots,U_b$ of $A^n$ up to $G_n$, the orbit chains for $P_b$ are those of the split building modulo the product of the corresponding automorphism groups. The [norm description](ORBIT.md#2-decompositions-of-a-lattice-chain) gives the product of the smaller building quotients with the relative-scale factor $\mathbb R^{b-1}$. Contract this factor by linear interpolation of relative scales. In the cellular topology this can also be done on each product of apartment cells separately. Every compact polytope traced out there meets only finitely many cells of that apartment, and the formulas agree on overlaps. The remaining dimension is at most $\sum_i(\operatorname{rk}U_i-1)=n-b$. Thus after taking cellular homology every surviving term satisfies
$$
 p\le n-b,\qquad q\le b-2,\qquad p+q\le n-2.
$$
No differential can enter the term $(p,q)=(n-2,0)$ and none can leave it. This term therefore injects into $H_{n-2}(Z_n)$ by the edge map, which forgets the splitting. Only $b=2$ contributes there, giving exactly the asserted direct sum modulo permutations.

For ranks $5,1$ the two summands cannot be interchanged. The split quotient for $A^5\oplus A$ is $Y_5\times\mathbb R$, giving the asserted injection. For the other choices of determinant class the projective rank-five module is a sum of five copies of an invertible module by divisibility of $\operatorname{Pic}(A)$, so each gives another copy of $H_4(Y_5)$. The block map uses any fixed relative scale in determinant-normalized norm coordinates. It commutes with the maps from group homology by equivariance for $g\mapsto\operatorname{diag}(g,1)$, since the action on the relative scale is trivial. Its homology image has a finite cellular representative in $Z_6$ by cellular homology, even when the chosen relative-scale section is not cellular. ∎

## 3. Counting indecomposable chambers suffices

Let $u$ be any finite rational chamber chain with boundary $z$ in $Y_n$, $n\ge3$. Let $N_j$ be the number of chambers of nonzero coefficient whose flagged bundle has exactly $j$ indecomposable summands, counting multiplicity. Put $s=|\operatorname{supp}z|$. With $W$ as in [the slope bound](HN.md), define
$$
 L=1+\lceil 2n^2(W+1)\rceil,\qquad
 C=3n\sum_{a=0}^{L}(3n)^a.
$$
Then
$$
 N_j\le C(s+N_{j-1})\qquad (2\le j\le n). \tag{1}
$$
In particular, for a fixed boundary in the good-reduction setting it is equivalent to bound the number of all chambers of a filling or just its indecomposable chambers. The constants above are deliberately coarse.

**Local calculation.** Fix a chamber with $j\ge2$ summands. As in [the slope proof](HN.md#1-separated-bundles-and-flags), view the chamber as a periodic lattice chain whose steps are colored by the summands. Suppose two consecutive steps lie in different summands $U,V$. Drop the vertex between them, producing a panel. Forgetting this vertex changes none of the flags induced in an individual summand except to erase a repetition, since each summand takes at most one step in this pair. Thus the panel still has exactly $j$ indecomposable summands by Krull–Schmidt. The quotient at the gap is two-dimensional, with the two coordinate lines furnished by $U,V$.

The image of the panel endomorphism algebra on that quotient is a subalgebra of $\operatorname{Mat}_2(k)$ containing the diagonal algebra. Its possibilities are diagonal, triangular and full, by multiplication by the two coordinate projections. At the group level the diagonal torus lifts by scaling the summands. For any present off-diagonal direction one can sandwich an endomorphism between the two summand projections, so this direction lifts to a shear. Hence there are at most three orbits of refinements. They are represented by the two coordinate lines and possibly a mixed line. The mixed line is a separate orbit only in the diagonal case.

Both coordinate choices have $j$ summands since they interchange the two steps while leaving the flags on individual summands unchanged. In the diagonal case the mixed choice has exactly $j-1$ summands. Indeed the other $j-2$ blocks still split off, and the mixed refinement of $U\oplus V$ is indecomposable. Otherwise forgetting the middle vertex gives a decomposition of $U\oplus V$ in the panel. By uniqueness up to isomorphism this must be the same pair of indecomposable blocks up to a panel automorphism. The intermediate line would therefore be conjugate to a coordinate line, contrary to the orbit calculation.

**Propagation.** Starting on a chamber counted by $N_j$, mark one summand. Choose a step of this summand immediately followed by a step of a different summand and consider their panel. If the panel occurs in $z$, stop. If it has an incident chamber counted by $N_{j-1}$, stop as well. Otherwise the zero-boundary equation forces the two coordinate choices to give distinct chamber orbits of opposite nonzero coefficients. Indeed an orbit represented by both choices would be the only nonzero incidence, and there is no cancellation between faces of one chamber since their omitted types differ. Move to the interchanged order, carrying the marked summand along, and repeat. Each move increases by one the sum of degrees of the marked block across one period of the lattice chain. The marked block need not be canonical.

Choose the initial period so that the degrees of the ambient bundles are $n-1,n-2,\ldots,0$. They stay so throughout. The slope bound gives all ambient slopes in $[-W,1+W]$ and thus also all slopes of a direct summand, by the subbundle and quotient inequalities. The degree sum for the marked block lies between $-n^2(W+1)$ and $n^2(W+1)$. Propagation must therefore stop in at most $L$ steps.

Each stopping panel is either among the $s$ boundary panels or one of at most $nN_{j-1}$ faces of the preceding class of chambers. The calculation above shows that each such stopping panel used by the process has at most three incident chamber orbits. Retracing one step involves at most $n$ choices of panel, each with at most three incident orbits if it is eligible for a move. Counting the reverse paths of length at most $L$ gives (1). ∎

## 4. In fact only simple chambers need to be counted

Call a chamber simple if its full flagged endomorphism algebra is $k$. We prove a bound for $N_1$ in terms of just the number $N_{\mathrm{simple}}$ of simple chambers of nonzero coefficient, and $s$ as in §3. Here indecomposable need not mean simple. The distinction accounts for nonscalar unipotent stabilizers.

Fix an indecomposable nonsimple chamber $C$ of nonzero coefficient, with periodic lattice chain $D_i$. Its finite-dimensional endomorphism algebra is local with residue field $k$. Write $N$ for its nonzero radical and $a=\dim_k N$. The elements of $N$ are nilpotent and act by zero on every one-dimensional step quotient. Let $d$ be the greatest integer such that
$$
 \alpha D_i\subseteq D_{i+d}
 \quad\text{for all }\alpha\in N\text{ and all }i.
$$
Thus $d\ge1$. With $h=\lfloor W\rfloor+1$ one has
$$
 a\le n^2h,\qquad d<nh.
$$
Indeed $\mathrm{Hom}(D_0,D_0(-hO))=0$ by the slope bound, and restriction to the length-$h$ neighborhood of $O$ is therefore injective on endomorphisms. Choose $i$ and $\alpha\in N$ inducing a nonzero map from the $i$th step to the $(i+d)$th step. Necessarily $n\nmid d$. Otherwise periodicity would repeat the nonzero map on those one-dimensional steps indefinitely under iteration, contradicting nilpotence.

Drop $D_{i+1}$ and its translates. The resulting panel $P$ has gap quotient $Q=D_i/D_{i+2}$ with distinguished line $l=D_{i+1}/D_{i+2}$. Let $R$ be its endomorphism algebra. Then $\operatorname{End}(C)$ consists of precisely the elements of $R$ preserving $l$. Orbit identifications between choices of the missing vertex use exactly the unit action of $R$ on lines in $Q$.

**If $d\ge2$,** in fact all of $R$ preserves $l$. Otherwise take $\beta\in R$ moving the line, so some vector of $D_{i+1}$ maps to a nonzero class modulo $D_{i+1}$ in $D_i$. On the original lattice chain $\beta$ drops the filtration by at most one step at any index. Hence $\alpha\beta$ carries every $D_j$ into $D_{j+d-1}$, and it induces a nonzero map on steps from $i+1$ to $i+d$. Since $d-1\ge1$, this is a chamber endomorphism acting by zero on the steps and thus in $N$, contradicting the definition of $d$.

It follows that $R=\operatorname{End}(C)$ acts by scalars on $Q$, since $N$ acts there by zero. Every other extension line therefore gives an indecomposable chamber with exactly the same algebra and radical. Its displacement is strictly smaller. Indeed a lift from any line different from $l$ has nonzero image under $\alpha$ modulo $D_{i+d+1}$, since its component in the $i$th step is nonzero. The lattice $D_{i+d+1}$ is unchanged because $n\nmid d$. Thus in the new chain the displacement at step $i+1$ cannot reach $d$. In particular, even though there may be infinitely many incident chambers, at most one incident orbit can qualify as the larger-displacement chamber for this panel: it must have strictly greater displacement than every other choice.

**If $d=1$,** the action of $\alpha$ on $Q$ is a nonzero nilpotent with image and kernel $l$. The image of $R$ on $Q$ must preserve $l$. Indeed if $\beta$ moved $l$, then $\alpha\beta$ would preserve $l$ and act by a nonzero scalar on $l$ and by zero on $Q/l$. This contradicts the equal diagonal scalars of every element of the local chamber algebra. Thus $R=\operatorname{End}(C)$ once again. Its image is the two-dimensional algebra of scalar matrices plus multiples of this nilpotent. Its units have precisely two orbits on lines, the fixed line and its complement. Choosing the other orbit cuts out the subalgebra in which the off-diagonal entry is zero. It is local with radical of dimension $a-1$, being the scalars plus a codimension-one subalgebra of $N$. The new chamber is indecomposable, and simple if $a=1$. Again there is just one possible larger orbit at this panel.

**Counting.** Order the pairs $(a,d)$ lexicographically with simple chambers first. Every chamber just treated has an associated panel at which it is the unique larger orbit. If the panel is absent from $z$, at least one of its other incident chambers must have nonzero coefficient. Thus the number of chambers at any given pair of parameters is bounded by $s$ plus $n$ times the number of nonzero chambers of lower parameters. There are fewer than $n^3h^2$ pairs. For example
$$
 N_1\le (n+1)^{n^3h^2}(N_{\mathrm{simple}}+s).
$$
Together with (1), this gives a uniform bound for the full support of any finite filling in terms of its simple chambers, the size of the prescribed boundary and the slope bound. ∎

## 5. The remaining relative boundary map

Let $Z'_n$ be the subcomplex of cells with endomorphism algebra larger than $k$. It is a subcomplex because forgetting flag structure can only enlarge the endomorphism algebra. Then
$$
 H_{n-2}(Z_n)\longrightarrow H_{n-2}(Z'_n)
$$
is injective. Indeed suppose that a cycle supported on $Z_n$ bounds in $Z'_n$. Its filling has no simple chambers. If an indecomposable chamber occurs, choose one of least $(a,d)$ from §4. The panel there is itself indecomposable since $R=\operatorname{End}(C)$ is local. The boundary vanishes at this panel and all other incident chambers are indecomposable with strictly smaller parameters, a contradiction. Thus the filling is already supported on $Z_n$.

Consequently any nonzero stabilized top cycle as in §2 remains nonzero in $H_{n-2}(Z'_n)$. It can be filled in $Y_n$ precisely when its class belongs to the image of
$$
 H_{n-1}(Y_n,Z'_n)\longrightarrow H_{n-2}(Z'_n).
$$
The domain consists of finite linear combinations of simple chambers summing to zero over each simple panel, since all incidence signs at a given panel agree. On a simple panel the set of extension lines is a full projective line with no identifications, and each extension is simple. This describes the relative problem without requiring a classification of nonscalar stabilizers. The estimates in §§3–4 show that bounding the simple support of such a relative preimage suffices, even if a chosen correction on $Z'_n$ is initially given without a support bound.
