# Strict descent of one elliptic height

27 December 2026 · Research proof for review · [Determinant links](DETERMINANT-LINKS.md) · [Global projection](DUAL-CONES.md) · [Exact check](strict_grids.py)

Let $E/k$ be elliptic in characteristic zero with $k$ algebraically closed, $O$ the origin, $A=k[E-O]$. Work rationally with the [rank-two orbit chains](STAR-KERNEL.md#1-complementary-minors-and-the-full-kernel). Write $b$ for maximum pole order in a chain. A top label has order $b$.

**One-step theorem.** Suppose $n\ge4$, $b\ge n+2$ and $v\in P_{2,n}$ has height $b$ with $dv=Dv=0$. Assume the following conditions.

1. At each top label $f$ the residue $J_n(v)_f$ is a deletion boundary. This holds for [the prescribed inputs](PAIRED-STARS.md#3-a-residue-test-on-the-collected-target).
2. On each tuple there is no repeated top label. Different top labels may occur together. Repetition is already excluded on the nonzero [Gale-odd quadruples](STAR-DUALITY.md#six-function-labels-and-opposite-pairs).
3. At **each** occurrence of each top label, its marked data lie in the open set constructed in §§1–3. For any fixed simple pivot of order $b$ and fixed leading coefficients these are dense open conditions on its orthogonal factors.

Then there is a finite $U\in P_{3,n+2}$ of height at most $b$ such that
$$
                          \operatorname{ht}(v-dD U)<b.               \tag{1}
$$
This includes all exterior rows of height at least $b$. In the elliptic signed test in degree four we can impose both required signs on $U$ by projection. On effective inputs satisfying the hypotheses finite elimination with the height restriction therefore terminates at this step.

At $n=4$ the threshold is six, sharp for the method of requiring all new replacements to be strictly lower. See the [dimension obstruction at five](DETERMINANT-LINKS.md#4-a-strict-limit-on-decreasing-the-pole-by-coning). This theorem promises **one** decrease. [Iteration on prescribed inputs](ITERATED-GRIDS.md) uses additional arguments about faces and group markings to reach order five.

## 1. The extension spaces

Use [marked rectangles](DETERMINANT-LINKS.md#1-rectangular-arrays-at-one-determinant) with $p$ pivot slots and $q$ other slots, $p+q\le n+2$. For a fixed $f$ of exact order $b$ with simple affine zeros $Z$ write
$$
               \lambda_P=(\omega/df)(P),\qquad
               (u,v)=\sum_{P\in Z}\lambda_P u(P)v(P)
$$
using a nonzero invariant differential. Evaluation on $Z$ identifies $L_{b-1}=H^0(\mathcal O((b-1)O))$ with the hyperplane of weighted sum zero. Indeed evaluation is injective, the sum is zero by residues of $x\omega/f$, and the dimensions agree. Evaluation on $L_b$ has the same image and kernel $kf$.

For an actual rectangle at this pivot use the matrix $X=f M^{-1}N$ of single replacements. Its entries give
$$
 X_{ij}=Y_{ij}+c_{ij} f,\qquad
 Y_{ij}\in L_{b-1},\qquad
 Y_{ij}|_Z=u_i v_j,\qquad (u_i,v_j)=0 .                              \tag{2}
$$
The products are pointwise and all factors have nonzero entries. Choose representatives, so $c_{ij}\in k$ is fixed by the leading coefficient. Use $u_i^{-1}$ and $v_j$ for the axis lists as in the marked construction. Require each family of vectors $u_i$ and $v_j$ to be independent within itself. For fixed $f$ and $C=(c_{ij})$ these orthogonal data form an irreducible open in a vector bundle over the independent first lists. Indeed one chooses the second list in the orthogonal complement. There is room by $b\ge p+q$.

All minors of the resulting rectangle have order at most $b$ by the formula
$$
                        \det X_{I,J}/f^{r-1},\qquad |I|=|J|=r .       \tag{3}
$$
Divisibility holds because the matrix has rank one at each simple zero, by local row elimination. The [integral reconstruction](DETERMINANT-LINKS.md#1-rectangular-arrays-at-one-determinant) applies whenever the open affine tests hold. We prove their generic validity below.

To add a column with **every fresh minor strictly lower**, choose the extra vector $v$ in $\langle u_i\rangle^\perp$ and append a zero column to $C$. Every fresh numerator in (3) then uses a strictly lower entry in each product. Conversely any such extension is of this form. In actual affine coordinates, a candidate column $a$ is recovered from the single replacements $Y$ by $a=MY/f$, integral exactly when its numerator vanishes on $Z$. There the entries of $Y$ must be a multiple of the pivot kernel vector $u$, giving precisely the parameter $v$. This identifies the entire linear space of extensions, allowing zero values before the open tests. The row version follows by transposition.

## 2. Why the affine tests are generically possible

First take $C=0$. Use the coordinates in which the first vectors are covectors $u_i^t\operatorname{diag}(\lambda)$ and the second are vectors $v_j$. They are realized by disjoint rows of a general inverse matrix and columns of the original matrix in $\mathrm{GL}_b(k)$. This parametrizes all independent orthogonal data, by completing an adapted basis. Nonzero entries hold generally.

### Evaluation away from the pivot

For $Q\notin Z\cup\{O\}$ take a function $\phi_Q$ with simple poles at $Q,O$ and no others. It exists by Riemann–Roch in degree two and can be normalized by its nonzero residue against $\omega$ at $Q$. Summing residues of $Y_{ij}\phi_Q\omega/f$ gives
$$
                 X_{ij}(Q)/f(Q)=
                 u_i^t\operatorname{diag}(\lambda) T_Q v_j
$$
where $T_Q$ is diagonal with entries $\phi_Q(P)$ up to one common nonzero factor. The term at $O$ is regular, and adding a scalar matrix makes no difference. For each such $Q$ the diagonal has multiplicities at most two, by degree two. For general $Q$ the entries are distinct. Equality at two distinct points would give $P+P'\sim O+Q$, determining $Q$. We can also define the matrix modulo scalars by the linear functional of evaluation on the hyperplane in §1. Thus the dependence on $Q$ is algebraic.

Here are details on the determinants of square subblocks of size $r\le b/2$ of this pairing. Let $W$ be the span of the $r$ selected column vectors and $H$ the common kernel of the $r$ selected covectors. As the basis varies, these are general flags $W\subset H$ of dimensions $r,b-r$, with the usual smooth surjection of the basis space onto flags. The determinant vanishes just when a line $[w]\subset W$ satisfies $T_Q w\in H$.

- **Non-eigenlines.** Start on the flag variety with $[w]\subset W$ also specified. This adds $r-1$ dimensions. Requiring $H$ to contain $T_Q w$ in addition to $w$ costs $r$ conditions, since the two vectors are independent. Indeed choose $H$ containing their plane and then $W$ between $[w]$ and $H$. This is a smooth irreducible incidence over the open of non-eigenlines.
- **Eigenlines.** For simple spectrum their presence in $W$ costs $b-r$ conditions. Even with multiplicity two it costs at least $b-r-1$. These numbers are at least two here, since $b\ge6$.
- **Reduced divisor for simple spectrum.** The determinant has zeros, for instance on flags containing an eigenline, and is not identically zero by the counts. Its zero divisor is irreducible since the only possible divisorial component is the image closure of the non-eigenline incidence. The general kernel on it is one-dimensional by the same dimension count. On the corank-one open the incidence projects isomorphically to the determinant scheme, by solving for the unique kernel line with an invertible complementary minor. Hence this divisor is generically reduced. The conclusions carry back to bases since the fibres over flags are translates of the connected smooth flag stabilizer.

For two distinct adjacent nonpivot minors the divisors in the basis space are distinct for simple spectrum. To see it, realize the block of pairings with nonzero entries on just a selected matching of row and column indices. Use disjoint pairs of eigenvectors, taking their sum as a column and the difference of the dual vectors as its paired covector. Use unused coordinates for the other slots. With equal sizes choose a matching on the first submatrix only. For sizes differing by one, the smaller index sets are nested in the larger ones by adjacency. Use a matching on the larger one sending one retained row to the omitted column. Thus one determinant is nonzero and the other zero. The test only distinguishes divisors, so these special bases need not be admissible.

Consequently general data have no simultaneous zero of adjacent minors away from $Z$ and $O$. At the ordinary points the two vanishing conditions cost at least two before varying the point. At the finitely many exceptional points avoid all zeros. General data also give simple zeros there on the affine complement of $Z$. Indeed over the generic point of the curve the determinant divisor in the basis space is generically reduced by the calculation above, also after algebraic closure. Components over a single curve point cannot occur since the determinant is never identically zero there. Thus the incidence divisor in the product is generically reduced. Over the generic basis its finite zeros are reduced and separable by characteristic zero, which gives the required open condition. One can equivalently use the sections of the pole bounds $b-r$ in (3). Their leading coefficients are generically nonzero by the same matching argument, using the residue pairing with a function having a double pole at $O$.

### At the pivot zeros

At $P\in Z$ no single replacement vanishes for general data. For (3) with $r\ge2$ we check nonvanishing after division. The matrix of $X/f$ has a simple pole. Its leading pairing matrix in the diagonal description is a nonzero multiple of the coordinate projector at $P$, modulo scalars. For the constant term, on coordinates other than $P$ the diagonal consists, up to scale and addition of a scalar, of the values of a function with simple poles at $P,O$. Indeed apply the same residue calculation to $Y$ vanishing at $P$, which computes $(Y/f)(P)$ from the other coordinates. Such $Y$ realize the entire hyperplane on those coordinates. The diagonal entry at $P$ for the constant term is immaterial.

Pair $P$ with one other coordinate as above. Among the remaining coordinates choose $r-1$ disjoint pairs with distinct values within each pair. This is possible because there are $b-2\ge2(r-1)$ coordinates and multiplicities at most two, with $b\ge6$. For instance order them by equal-value blocks and pair entries at distance $\lfloor(b-2)/2\rfloor$. On this specialization the block determinant has a simple pole with nonzero coefficient. Multiplication by $f$ gives exactly (3). This proves nonvanishing generally for each of the finitely many tests at $Z$.

### Fixed leading coefficients

All these affine conditions persist for general orthogonal data with **any fixed** $C$. For care with the orders at infinity, let $s=\operatorname{rank}(C_{I,J})$ in (3). The order is bounded by $b-r+s$ by expanding along the constant matrix in $X/f=C+Y/f$. The coefficient at that bound is generically nonzero. After constant changes of bases within the selected rows and columns, the leading term is the determinant of the $(r-s)$-block on the null directions of $C_{I,J}$, times a nonzero constant. The leading pairing for $Y/f$ has diagonal entries from the degree-two function at $O$ as above. The same matching of different eigenvalues gives nonvanishing.

For the affine tests scale all $u_i$ by a common parameter. Equivalently replace $C$ by $\epsilon C$ and let $\epsilon$ tend to zero. At finite points the simple zeros at $\epsilon=0$ persist and the tests at $Z$ persist. Possible new zeros near $O$ need a separate check, given next.

Take a uniformizer $t$ at $O$ and write $Y/f=tB+O(t^2)$. The whole $p$ by $q$ matrix $B$ can be taken general. In fact the leading functional on $L_{b-1}$ is computed by summing residues of $Y\psi\omega/f$ for a function $\psi$ of exact order two. Thus $B$ is given by the same pairing with diagonal $T$ of multiplicity at most two. If $q\le p$, choose the $q$ vectors so that together with their $T$-images they are independent, using $q$ pairs of different eigenvalues. The covectors annihilating the original $q$ vectors take arbitrary values on their images. Independent covectors form a dense open since $p\le b-q$. Transpose if $p<q$. This proves dominance, so all the following open conditions on $B$ can be imposed together with the earlier ones.

Put $t=\epsilon z$. After dividing the determinant of the block of $\epsilon C+Y/f$ by $\epsilon^r$ its leading polynomial is
$$
                          \det(C_{I,J}+z B_{I,J}).
$$
For general $B$ this has a zero of multiplicity $r-s$ at zero and $s$ distinct nonzero roots, by reducing the constant block to diagonal form and specializing the varying block to a general diagonal there. The leading polynomials for two distinct adjacent minors have no common nonzero root for general $B$. At any fixed nonzero $z$ the full matrix is arbitrary, so the two distinct determinant equations cost two conditions, and varying $z$ adds only one dimension. Each new nonzero root therefore gives a simple, disjoint branch over $k[[\epsilon]]$ by formal lifting. These account for **all** additional zeros. The old $b-r$ zeros persist and the new $s$ bring the total to the exact pole order $b-r+s$. The pivot itself is unchanged. This proves admissibility over the general parameter, hence on a nonempty open for fixed $C$ by the rescaling. No analytic topology on $k$ is used.

## 3. Compatible open conditions and ties

Here is a precise choice of the open sets in the theorem. Include the two axes with their lists, and the empty list when specifying extension conditions. At an axis require independence of the corresponding vectors and nonzero coordinates. Initially impose the open tests of §2 on the interior, independence and nonzero coordinates throughout, also on all subrectangles. The pole orders specified there are exact for the given constant submatrices. Impose these tests at the indicated marked pivot, without any further change of pivot at this stage.

Use a finite sequence of nested opens. Take the initial conditions for round zero. At each round intersect the preceding open with all of the following requirements, using only the preceding opens as targets.

- Every marked face belongs to its preceding open.
- In each direction where a slot may be added, a general extension with zero new leading entries belongs to the preceding open.
- On the axes add the general padding requirement of §4 for the preceding opens.

All are dense opens for fixed $f,C$. For a restriction, the map to orthogonal data for the subrectangle is dominant. One can complete independent lists without reference to their leading coefficients. In the other direction the forgetful map is an open projection of an open part of a vector bundle, dominant by the dimension bound. Restrict its source to the preceding open with the appended leading entries zero and take its image. Every nonempty fibre open is dense in the extension space. Intersect the two image opens if both directions apply. The axis requirement is justified below. These sets respect slot permutations, row and column units, common pointwise translation of the axis coordinates and transposition.

Thus a datum satisfying round $j+1$ can be restricted or generally extended to meet round $j$. Requiring a fresh vector to work on a smaller subrectangle could by itself be misleading. Orthogonality to the full old list puts extra constraints on that vector. Taking the open projections in the **full** extension space at each preceding step accounts for those constraints.

**Changing a top pivot.** For any fixed underlying rectangle, consider a second pivot $g$ of order $b$. The space of possible added columns with all fresh minors of order below $b$ is intrinsic. Computing it in either pivot by (2) gives linearly isomorphic parameter spaces since the underlying column is the same. In particular general extensions for all the old top pivots are simultaneous, by intersecting finitely many dense opens in this linear space. For extension in the other direction use complementary minors. If an old top determinant is retained on taking a face, that face relative to this determinant is a marked face. These observations apply to actual representatives, so there is no need for one universal normalization over different tuples.

## 4. Clearing the entire top order

First note that the opens for **axis lists alone** can be made hereditary with a permanent common-cone property up to the required size. Given any prescribed finite round number, require all axis sublists to meet its opens. Starting at the largest size and proceeding downwards impose extendibility to the next opens by a general axis entry. Impose this same condition on sublists as needed. There are no orthogonality constraints on the new entry along the axis. Equivalently take a list to be good when, for a general padding by extra entries up to maximum size, every sublist of the padded list meets the given finite-round opens. This is dense open by projection and irreducibility. It is hereditary by forgetting entries and admits common cones for finite systems in the allowed sizes by intersecting dense opens in the same torus. The property is invariant under translation.

A deletion cycle of good axis lists bounding in the full translation complex bounds on good axis lists. On chains before translation, map any good simplex to itself. For any other simplex map its boundary by the construction on shorter lists and cone that cycle to a common general axis vertex. Work with the augmentation at size zero. For each orbit average the choice of chain over the finite setwise translation stabilizer with the orientation sign, then extend equivariantly. This gives a chain map in the required sizes fixing all good chains. Apply it to an ordinary bounding chain. It is enough to work up to length $n+1$.

Use round $10(n+2)N$ in condition 3 of the theorem, with $N$ the number of distinct top labels in the original chain. This is a finite bound on the number of successive restrictions, extensions and axis replacements along any branch of the construction. Indeed for each top label the [rectangular construction](DETERMINANT-LINKS.md#2-the-obstruction-and-its-inverse-construction) has $q=n-2$ forward lifts $A_i$ alternating with restrictions, a restriction to the axis, one axis replacement of the bounding chain, and $q+1$ returning lifts $C_i$ alternating with restrictions. The output uses two more faces. Taking sums and multiplying by signs require no loss of rounds. To use one round for the axis replacement, take the axis cycle satisfying round $j+1$, hence good for padding with the round $j$ opens. The chain map returns a filling meeting round $j$. The internal operations of the chain map do not need further rounds.

To execute the construction, select one top label $f$. Use the actual simultaneous cycle. Its marked part is closed for $L,R$ since no term has two occurrences of $f$. Its axis obstruction vanishes by condition 1. In a right lift fix the left pivot and cone the exterior list of each chain in that fibre by one common column. The fresh single replacements depend on the fixed pivot alone. They can be chosen generally in the common extension space for this pivot by §1. For every other top label occurring on any of the old simplices, the conditions on this column are dense open by §3. Thus one column works for all those simplices. Average over finite pivot permutations as in the [unrestricted argument](DETERMINANT-LINKS.md#1-rectangular-arrays-at-one-determinant). Use the transposed construction on the left. At the turn on the axis the unrestricted bounding chain exists by the residue equation and the rectangular identities. Replace it by the good-axis chain above. All its new pivots have just the label $f$.

The full mixed boundary of the lifted grids now agrees on every row incident to $f$. In all the other terms, **every** top label has been inherited from an old face. In particular no top label has been added or duplicated. All surviving top pivots still meet the reserved requirements for the remaining passes. The outgoing cycle equations and residue conditions are preserved by mixed subtraction. Repeating on the finite list removes the entire top order. This proves (1).
## 5. Exact descent at order six

Run

~~~sh
python3 -IB roadmap/strict_grids.py --engine ../Riemann-Encabulator-2
~~~

On $y^2=x^3+17$ use $f=(x^2-4)(x-4)$, with the six points over $x=-2,2,4$ and $y=\pm3,\pm5,\pm9$ respectively. For $\omega=dx/(2y)$, take the rows of an invertible integer matrix and its cofactor matrix. Use the first rows as $u_i$ and divide the cofactor rows by $\lambda$ pointwise for $v_j$. Then $(u_i,v_j)=0$ for $i\ne j$. The [script](strict_grids.py) constructs (2) by interpolation at the three pairs, checking the curve identities and divisibility in characteristic zero. Good reduction tests simple zeros and disjointness.

Use slots numbered from zero. For $i=0,1,2,3$ take the three rows other than $i$ among the first four, and columns $(4,5,i)$. The four coefficients are $(-1)^i$. First use $C=0$. Then add $f$ to the entry for row zero and column four wherever present. In each of the three changed grids there is now a second pivot $g$ of order six. The code changes pivots by swapping the first pivot slot with the first outside slot. It verifies all twenty resulting labels against the original ones after the permutation. In the new coordinates only the single replacement back to $f$ still has order six.

Form the full $dD$ columns with output signs $(1-\iota)(1-*)$. Use [RE2 exact elimination](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d6bd63f748196c6728807f4a00d954a2ed86b5ff/verification/check_relative_image.py) with target the order-six part of their signed sum. No order-six row is dropped. All have a minor of order five, so their labels generate the full field. The checked span bound of four excludes both cones.

| Four grids | Order-six target | Other order-six rows cancelled | Rank on all top rows | Rank on extra top rows | Nonzero remaining rows, all order five |
|---|---:|---:|---:|---:|---:|
| Single pivot | 96 | 24 | 4 | 3 | 336 |
| Tied pivots | 156 | 24 | 4 | 3 | 276 |

The target here is constructed from the columns. The checker recovers the coefficients on all top rows and on the full sum. Asking for the isolated top target with all lower rows zero fails in the same list. This tests the signed identities and the order drop. It neither tests every round of the abstract open conditions nor assumes the isolated top rows are prescribed cycles.

[Iteration](ITERATED-GRIDS.md) treats the higher orders on prescribed inputs. [The signed comparison](FIVE-SIX-GRIDS.md) limits the last test to orders five and six for an appropriate preparation. **Open.** At height five, even the generic strict extension space for a square of three independent rows and three independent columns fails the dimension test. To use the [global height cutoff](DUAL-CONES.md#1-the-new-test) one still needs a simultaneous repair there, possibly using moves through higher orders.
