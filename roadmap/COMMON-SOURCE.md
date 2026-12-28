# Moving a whole finite source to one determinant

28 December 2026 · Research proof for review · [Exact check](common_source.py) · [Source notation](SOURCE-FACTORIZATION.md#3-a-function-version-without-a-minor-hypothesis)

Use the unrestricted function presentation on a smooth connected projective pointed curve $(C_0,O)$ of genus $g$ over an algebraically closed field $k$. Put $A_0=k[C_0-O]$, $L_D=H^0(C_0,\mathcal O(DO))$, $m=n+1$ and $n\ge 2q\ge4$. Use rational oriented chains. A line of functions is taken up to a nonzero constant. The zero sets below are affine.

**Result.** For any finite source, move **all** its projected rows to a single new determinant $h$ by explicit correction columns. The resulting tails can use globally distinct functions with every square evaluation minor nonzero. We give bounds for this preparation and an exact test using only corrections away from $h$. Neither step assumes stable vanishing or matching cofactors.

**Open.** We have not proved the inclusion in §3 for every primitive input. Even with this preparation, the exterior equations are essential. The [common determinant theorem for the terminal complex](COLUMN-POOL.md) concerns a different degree and specific incoming supports.

## 1. The transfer identity

Write $Q_f(u)=(f;\partial u)$ for an actual list $u$ of $m$ functions with simple pairwise disjoint zeros avoiding $Z_f$. Its last deletion $J$ is zero. Let $L$ compare the signed choices of first slot and $\Pi$ project each tail to the corresponding residue array. Put $K_f=\ker J\cap\ker\Pi$ at the first label $f$. Thus the full correction matrix $C$ has image $\sum_f L(K_f)$. We allow simple $h$ avoiding the zeros of every $u_j$. Suppose
$$
          h|_{Z_{u_j}}=c_j f|_{Z_{u_j}}\quad (0\le j<m),\qquad c_j\in k^\times .
$$
No relation between the $c_j$ is required. Put
$$
 T_j=Q_{u_j}(f,u-j)-Q_{u_j}(h,u-j).
$$
Here $u-j$ means omission. At $u_j$ the two residue lists agree projectively. Thus $T_j\in K_{u_j}$. Subtract [the alternating identities (5)](SOURCE-FACTORIZATION.md#4-a-source-formula-with-matching-cofactors) on $(f,u)$ and $(h,u)$. One obtains
$$
                 LQ_f(u)-LQ_h(u)=\sum_{j=0}^{m-1}(-1)^j L T_j.                 \tag{1}
$$
This is equality on every original first row. Equivalently, on the full arrays the difference is the difference of the two evaluation columns, since all their other faces agree.

For a row with original last-closed lift $X$ and matching projection $\Pi Q_f(u)=\Pi X$, the new residual $R_h=-LQ_h(u)$ is $-LX$ plus $L(X-Q_f(u))$ and the right side of (1). Extend linearly over every source column and assign zero to the auxiliary columns. Thus for an explicit coefficient map $P$,
$$
                   R_h=R+CP.
$$
One may start with a list lift for each nonconstant array and remove constant rows. If only a collected lift is given, its difference from the chosen sum is a sum in the $K_f$. A factorization for either residual gives one for the other by adding or subtracting $P$, without changing $H$ or $B$.

## 2. Simultaneous construction and pole bound

Take the finite list of nonconstant input arrays before deletion, one for each required occurrence. Repeated entries, stabilizers and cancellations are allowed. For every occurrence take $m$ fresh functions, with $N$ functions in total. Assume $N>0$. Let $d$ be the largest input order.

- **Lifts.** Use the distinct orders $d+2g+1,\ldots,d+2g+N$. At the corresponding determinant $f$ prescribe the given unit values. Require all $N$ zero sets to be simple, pairwise disjoint and disjoint from all input divisors. These choices exist. For a function of order $b$, subtracting the prescribed points and the length-two jet at any further point leaves degree at least $2g-1$. Riemann–Roch gives arbitrary values and jets there. A double zero costs two conditions at a moving point on a curve, so its incidence has image in a proper closed subset after closure. Exact pole order and avoidance of finitely many points each remove a proper affine subspace. Choose successively. These functions are linearly independent by their distinct orders.
- **Interpolation.** Write $S$ for the union of their zero sets and $s$ for its cardinality, the sum of those orders. Take any $D\ge s+2g+N$. In $L_D$ prescribe $h=f$ on the zeros of all lifts belonging to $f$, simultaneously for every $f$. This is a single interpolation problem on $S$. The same argument gives a simple $h$ of order $D$ avoiding all input zeros. Arbitrary further finite point avoidances outside $S$ are possible.
- **Minors.** For $1\le l\le N$, fix $l$ lifts. Their evaluations at $l$ variable points have determinant nonzero on a nonempty open. Indeed the evaluation vectors span $k^l$ by independence of the functions. The bad locus on ordered distinct affine points outside $S$ has dimension at most $l-1$. Requiring $h$ to vanish on such a tuple imposes $l$ independent equations after interpolation since $D-s-l\ge2g-1$. Its incidence therefore misses a dense open in the affine space of choices of $h$. Intersect for all subsets. This proves the claimed simultaneous minor condition.
- **Separation.** The bound gives $D>2\max_j \deg(u_j)$ for $N\ge m\ge5$. If two ordered pairs of distinct columns had equal projective ratio on $Z_h$, a difference of cross products up to a scalar would vanish there, hence identically by degree. Pairwise disjoint nonempty divisors force the same ordered pair. Consequently two lists of distinct columns of length at least two agree up to translation and permutation only by using the same entries. An ordered list has no nonidentity projective permutation stabilizer.

These bounds make the preparation finite. On effective countable algebraically closed fields with the indicated curve arithmetic one can enumerate the linear choices and test the open conditions. Existence proves termination. The rank and separation conclusions concern this choice of representatives. They do not assert dominance in the space of all arrays on $D$ points.

In particular, the projected deletions of the different occurrences at $h$ have disjoint support and are individually nonzero. This is possible even for an original zero sum, because (1) retains its correction columns. Local correction at $h$ alone could never account for a nonzero combination of these deletions. Indeed $L$ is injective on the entire space with first label $h$, and $K_h$ has zero projection.

**Dual consequence.** For every [reciprocity family](SOURCE-FACTORIZATION.md#6-which-separating-functionals-can-survive) the values on the original rows equal the corresponding values at $h$ by (1). This works simultaneously for every such family with the same $h$ and the same lifts. Thus values on any finite set can be read in a single sufficiently high degree. The determinant can depend on that finite set.

## 3. Recovering the part at the common determinant

Put $P_{\ne h}=\bigoplus_{f\ne h}K_f$. For each unordered $m$-set of functions order it with $h$ first if present. For $X\in P_{\ne h}$ use the [sign-adjusted coefficients](SOURCE-FACTORIZATION.md#3-a-function-version-without-a-minor-hypothesis) on that set. Define $E X$ by comparing all coefficients at first labels other than $h$ to the first of these. Keep every comparison on sets avoiding $h$. On a set containing $h$ the original coefficient at $h$ is zero, and $E$ compares the other $m-1$ coefficients among themselves. Let $T X$ be the pointed chain at $h$ obtained by assigning there the adjusted coefficient at the first of the other entries on each such set.

**Recovery lemma.** For $X\in\ker E$, $T X$ is the unique chain at $h$ with $L(X+T X)=0$, and $J T X=0$ automatically.

The first assertion follows from equality of all the adjusted coefficients. For the second write $X+T X=\iota_m d$ with $d$ an oriented chain of function lists. Apply $J$. Then
$$
                        J T X=-\iota_{m-1}\partial d
$$
because $JX=0$. The left side is supported only at $h$. Every nonzero coefficient of $\partial d$ contributes at **every** first label of its own $(m-1)$-set, with no possible contribution from another set. Since $m-1\ge2$, this forces $\partial d=0$. This proof applies even to words with a constant entry.

Write $Y$ for the map assigning the sum of the new $Q_h$ to each source column, so $R_h=-LY$. Use the actual boundary $B$, including [both primitive witnesses](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) when testing vanishing. Then
$$
 \boxed{\quad R=CA+HB\text{ for some } A,H
       \quad\Longleftrightarrow\quad
           \Pi Y(\ker B)\ \subseteq\ \Pi T(\ker E).\quad}                        \tag{2}
$$

Indeed if a joint correction exists for $Yz$ with $Bz=0$, split it as $X+V$ with $X\in P_{\ne h}$ and $V\in K_h$. The equation $L(X+V+Yz)=0$ implies $EX=0$ and $TX=V+Yz$. Conversely given $EX=0$ and $\Pi TX=\Pi Yz$, the lemma gives $TX-Yz\in K_h$. The correction is $X+(TX-Yz)$. Use (1) and the [linear factorization criterion](SOURCE-FACTORIZATION.md#1-the-source-and-the-actual-rows) to pass between the two residuals and obtain $A,H$ on all source columns. Only finitely many exterior columns are needed for a finite source if the inclusion holds, by taking a basis of $\ker B$.

Thus it suffices to search away from $h$. Given any finite exterior dictionary, first compute the kernel of $E$, then compare the projected recovered tails with the prescribed image on $\ker B$. Failure excludes just that dictionary. A proof that the full exterior image always suffices for the prescribed primitives remains missing.

[Repeated lifts](EXTERIOR-EXCHANGE.md#1-what-repeated-lifts-can-recover) at the same $h$ give exact differences in this exterior image. Coverage of the original direction requires a further argument.

## 4. An elliptic boundary with six original determinants

Run from the root with the [RE2 checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d8aec001050055fcd77eca3ce668f6d3580a2c91/verification/check_relative_image.py).

~~~sh
python3 -IB roadmap/common_source.py --engine ../Riemann-Encabulator-2
~~~

Work on $y^2=x^3+17$ over $\overline{\mathbb Q}$. Use the six Vandermonde rows at $2,\ldots,7$ in the basis $1,x,x^2,x^3,xy,y$, giving $f_0,\ldots,f_5$. As in [the six-facet test](SOURCE-FACTORIZATION.md#7-exact-replays), use the ordered coordinate vectors of $A_0^6/A_0(f_i)_i$ and both auxiliary blocks. On the facet at $f_i$ lift $f_j$ by $u_{ij}=f_j+v_{ij} f_i$. In lexicographic order over $i\ne j$ take the monomials $v_{ij}$ of orders $2$ through $31$, using $x^{b/2}$ at even $b$ and $yx^{(b-3)/2}$ at odd $b$. The thirty divisors have total degree $675$.

For an explicit rational choice put $p(x)=\prod \operatorname{Norm}(u_{ij})$ for the quadratic extension by $y$. For $u_{ij}=c+dy$ and $f_i=a+by$, solve
$$
               dr\equiv da-cb\pmod{\operatorname{Norm}(u_{ij})}
$$
for the unique rational polynomial $r$ of degree less than $675$. Use $h=r+yp$ of order $1353$. The [script](common_source.py) checks the leading coefficients, coprimalities, inverses and final congruences modulo $2147483647$. The polynomial remainders and inverses defining the rational solution commute with reduction since the leading coefficients and resultants are units there. Thus the rational solution has the tested reduction. Simple disjoint zeros follow by good reduction. The example uses separation by degree and disjointness. It does not need or test the additional generic minor condition of §2.

Before transport the alternating sum has zero first residual by (5) of the source proof. After transport the six facets give thirty distinct pointed terms and 120 nonzero first rows. The six changes of lift and thirty differences (1) are independent after $L$. The matrix $E$ has rank 35 on these 36 columns. Its unique relation up to scale recovers the prescribed tail even before projection. The factorization on the augmented source gives a repaired chain of 330 pointed terms with both ends zero. Removing the first or the last transfer makes the exterior kernel zero. Both restricted systems fail. This is a group boundary, so it tests the transfer and recovery on the zero homology class.

For the optional native replay use [RE2 development revision 4d2b484](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/4d2b484016c0b91f51779bf3d3c8978fce12ab06) with the [build command](SOURCE-FACTORIZATION.md#7-exact-replays) and run

~~~sh
python3 -IB roadmap/common_source.py --engine "$root" --solver-root "$root"
~~~

The native solver and its separate checker see $B$ with all auxiliary columns and the surviving image $L(\ker E)$ in this finite dictionary, or zero after removal of the last column. This compression preserves membership on $\ker B$ because $R_h$ lies in the distinguished block. The ordinary rational script also solves the uncompressed systems and checks all original rows.
