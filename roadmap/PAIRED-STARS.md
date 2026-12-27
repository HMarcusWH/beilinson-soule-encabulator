# Two terminating repairs and the exterior description of quadruples

27 December 2026 · Research proof for review · [Stable duality](STAR-DUALITY.md) · [Replay](paired_stars.py)

Use the [star kernel notation](STAR-KERNEL.md#1-complementary-minors-and-the-full-kernel), with $n=m-1\ge4$ and $A=k[C-O]$ over an algebraically closed field. Work rationally. For a prescribed input write $v=dW\in P_{2,n}$. In elliptic degree four one may first subtract the [known mixed boundary](STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling) and work on $v_-=(v-*v)/2$ alone.

**Result.** Each of the following hypotheses suffices for $v\in d(\ker\Gamma_m)$, including cancellation outside the target.

- **Separate choices per row.** The generic row space of every nonconstant tuple in the collected target contains a nonzero constant vector. In particular it suffices that on each tuple the minor functions span at most two dimensions over $k$. The spaces can be unrelated. Section 1 constructs the repair directly.
- **Polynomial parameters.** In characteristic zero each tuple can use its own polynomial parameter, and the two families can be mixed before imposing any cycle condition. [The resulting projection](#7-a-simultaneous-projection-on-the-entire-equation) leaves only full-field quadruples without a constant vector in the elliptic equation.
- **A common parameter with arbitrary degrees.** All nonconstant minor labels in the collected target are polynomials in one $T\in A$. No bound on their polynomial degrees is required. Neither the group chain nor $W$ needs to be defined over $k[T]$. Sections 3–4 give a residue calculation and the proof of termination.

These results apply to $v_-$ in the elliptic application. The resulting repair of $v$ gives [vanishing of the given class](STAR-DUALITY.md#5-removing-the-vector-homology-test-in-all-weights) on the odd elliptic pure inputs, or primitive detection modulo constants under the lower-weight hypothesis in general. These are sufficient conditions. **Open.** We have not proved that every target can be brought into these families.

## 1. A cone specific to each tuple

Call a tuple constant if its orbit comes from $k$. On lists of length at least three this is equivalent to all determinants being units, by using two entries as a basis. For a nonconstant list $a=(a_i)$ let $M$ be the two-row matrix of its columns. Suppose
$$
      \operatorname{row}_{k(C)}(M)\cap k^l\ne 0.
$$
This intersection has dimension one over $k$. Two independent constant vectors would make all the minors proportional. A common affine zero is impossible, so they would all be units. The test only requires solving linear equations over $k$ since membership can be expressed by wedging with the two rows.

Take a nonzero vector $(u_i)$ in the intersection. There is a unique $e$ with $\det(e,a_i)=u_i$. It is integral since at every affine point some pair of columns is a local basis. Since one of these determinants is a unit the vector generates a free summand. Its line is intrinsic, including under individual constant changes of the column generators. If $u_i=0$, the line is already present at $i$, since both columns are unimodular. There is at most one such index.

Define $h(a)$ by prepending $e$, taking zero if already present. New determinants are units when prepending is necessary. For any nonconstant face of length at least three, the restriction of $(u_i)$ is nonzero and the same uniqueness argument applies. Thus the line used on that face is the original line. For a constant face set $h=0$. If the enlarged face was formed by adjoining $e$ to a constant face, its nonzero determinants are all units, so its contribution is constant. We get
$$
                dh+hd=1\ \bmod\text{constant tuples},\qquad
                \Gamma h=-1\wedge\Gamma .                              \tag{1}
$$
In the second formula $1\wedge$ prepends the constant label. The apex star vanishes by repetition and the other stars acquire one constant and one sign change. When the line is already present, the right side is zero for the same reason. In the first formula only deletion of that line contributes to $hd$ in this case, and the two permutation signs give $+1$. The argument uses $h$ only on the indicated tuples and their faces.

Set $h=0$ on constant tuples also in the input. When $dv=\Gamma v=0$, the error $c=v-dh(v)$ is constant. For $v=dW$ choose an affine point $P$ avoiding all determinant zeros on the finite chain $W-h(v)$. Evaluate there, using units and then viewing the result over $A$. This commutes with deletion and respects every orbit identification involved. Therefore
$$
                  B=h(v)+\operatorname{ev}_P(W-h(v)),\qquad
                       dB=v,\quad\Gamma B=0.                          \tag{2}
$$
All stars of the evaluation vanish. On odd elliptic chains one can instead project the cone to the odd part and omit the constant correction. This construction needs no search for new configurations of unbounded degree.

**Two-dimensional span.** Suppose the minor functions of a nonconstant tuple span $\langle f,g\rangle_k$. Write the Plücker vector as $fL+gM'$ for constant bivectors. All Plücker quadrics vanish identically on this pencil since $f/g$ is nonconstant. Thus the two planes represented by $L,M'$ meet in a line. Indeed if they were disjoint, in a basis adapted to their direct sum the sum of the two bivectors would violate the four-index Plücker equation. This works also in characteristic two. Their common line is contained in the generic row plane, as required in (1). A one-dimensional span was already treated by the unit argument.

## 2. Three pairs and cancellation across pencils

Here $n=4$. Let $H$ have basis $e_a$ indexed by the nonzero functions up to constants with simple affine zeros, including the unit label. Write
$$
       (a,A')=(p_{01},p_{23}),\qquad
       (b,B')=(p_{02},p_{13}),\qquad
       (c,C')=(p_{03},p_{12}).
$$
On nonconstant orbits identify $(1-*)q$ with
$$
   (e_a\wedge e_{A'})\wedge(e_b\wedge e_{B'})\wedge(e_c\wedge e_{C'})
                         \ \in\ \bigwedge^3(\bigwedge^2 H).          \tag{3}
$$
Use the unnormalized difference in this convention. The image is the coordinate subspace given by the following conditions.

1. Within each pair the labels differ. Across different pairs the zero sets are disjoint.
2. The three products $aA',bB',cC'$ are projectively distinct and span a two-dimensional space over $k$.

For necessity use the [six-label classification](STAR-DUALITY.md#six-function-labels-and-opposite-pairs). Conversely rescale a member of each pair so that the products satisfy the Plücker equation with the required signs. The resulting decomposable bivector over $k(C)$ generates the determinant of an integral rank-two summand of $A^4$. Indeed intersect the generic plane with $A^4$. At each affine point a unit minor expresses the plane as a graph over the corresponding two coordinates, with integral coefficients. This proves the assertion locally and makes the summand free by determinant classification. A basis gives the required columns, with each column unimodular by disjointness. For signs, the action of slot permutations on the three pairs is onto $S_3$ and preserves the permutation sign. The kernel swaps any even number of endpoints. Each slot transposition induces an even number of within-pair swaps with our orders, as is checked on the three adjacent transpositions. Taking complements swaps all three. Hence on the anti-invariant part each single pair flip changes the sign, with precisely the relations of (3). This proves injectivity as well.

The star in these coordinates is the restriction of $\bigwedge^3\Delta$, where $\Delta(e_f\wedge e_g)=e_f-e_g$. In fact the four stars of $q$ expand to the four terms with an even number of second endpoints in
$$
       \Gamma((1-*)q)=(e_a-e_{A'})\wedge(e_b-e_{B'})\wedge(e_c-e_{C'}).
                                                                         \tag{4}
$$
The four complementary stars give the odd choices. All wedges on the right are in the single exterior space $\bigwedge^3 H$. One may test (4) just on triples without a constant. The sum is a deletion cycle, and on triples containing the constant the part of deletion omitting it is injective.

**One pencil of products.** Fix the two-dimensional span $L$ in condition 2. A nonconstant endpoint determines its mate uniquely in $L$. At any of its affine zeros the product must vanish, and evaluation on $L$ is nonzero by disjointness from a different product. Hence the product line, and thus the quotient label, is fixed. Each pair has at least one nonconstant endpoint. After dropping the constant coordinate the differences in (4) for distinct unordered pairs in this pencil have disjoint, nonempty supports. Their exterior triples are independent. In particular no nonzero anti-invariant cycle on nonconstant rows is supported on just one such pencil.

More generally any choice of one nonconstant endpoint in each pair of a surviving term must occur in another pencil in the collected cycle. A triple found only in the first pencil forces a zero coefficient, which is an exact elimination test. This calculation distinguishes the pencil of the **three products** from the space of the **six labels** in §1. The example in §5 has two product pencils, with a nonzero kernel between them.

## 3. A residue test on the collected target

Use the [projective arrays](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed) $\overline W_l$ with signed deletion $\delta$ and evaluation $R$. Write $c$ for prepending the constant in function lists, so $dc+cd=1$ there. Define a map $J_l:P_{2,l}\to\overline W_l$ for $l\ge4$. For each $i<j$ use $f=p_{ij}$ and sign $s_{ij}=(-1)^{i+j-1}$. Omit unit determinants. On the finite zero set of $f$, put
$$
      x=(p_{ik})_{k\ne i,j},\qquad u=p_{jk}/p_{ik}\quad(k\ne i,j).
$$
All entries are units there. The ratio is independent of the chosen $k$ by the Plücker relation. Sum the signed arrays
$$
                       s_{ij}[f\,;\,1,u^{-1},x].                      \tag{5}
$$
This is well defined under individual constant scalings and frame changes. Interchanging the endpoints replaces $(1,u^{-1},x)$ by $(1,u,ux)$, which after a common translation is the first array with the first two columns interchanged. The other slots keep their induced orientation. This proves alternating symmetry including the stated signs.

For $W\in P_{2,n+1}$ one has
$$
                R_n c\Gamma W=\delta J_{n+1}(W)-J_n(dW).             \tag{6}
$$
For each pair the left side contributes $s_{ij}$ times
$$
        [f\,;\,1,ux]-[f\,;\,1,x]=[f\,;\,u^{-1},x]-[f\,;\,1,x].
$$
These are the first two deletions in (5). The other deletions give precisely $J_n(dW)$ since moving a third slot past the ordered pair has even sign. This works also when a column repeats and the corresponding array is zero.

**Necessary condition already satisfied.** All prescribed targets have
$$
                         J_n(v)\in\delta\overline W_{n+1}.            \tag{7}
$$
Indeed the [first marking](RANK-TWO.md#2-a-target-computed-from-the-cycle) gives $dY=\Gamma W$ and $R_nY=\delta z$. Hence $R_n c\Gamma W=R_n(Y-dcY)=\delta(z+R_{n+1}cY)$. Apply (6). A mixed boundary $dD U$ satisfies (7) by (6) on $D U$ since $\Gamma D=0$. Consequently the condition is preserved on subtracting any known mixed boundaries, in particular on passing to $v_-$ in the elliptic setup.

## 4. Sufficiency over a polynomial subring

Suppose $v$ is a simultaneous cycle on $P_{2,n}$ whose nonconstant labels are polynomials in a single nonconstant $T\in A$. Assume (7). We prove
$$
                v=dD U\ \bmod\text{constant tuples},
                    \qquad U\in P_{3,n+2}.                           \tag{8}
$$
For a prescribed $v=dW$ the remaining constant error is repaired as in (2), now by evaluating $W-DU$. For odd elliptic targets take the odd projection instead. In particular (7) is necessary and sufficient for (8) on these cycles.

**Descent of the data.** Work over $k[t]$ with $t\mapsto T$. If all the labels are constant there is nothing to show. Otherwise a simple zero of a nonconstant polynomial in $T$ implies that $T$ is separable. Exclude its finite branch values in the affine line from all determinant zero sets in the polynomial model. Every affine fibre is nonempty since $T$ has its only pole at $O$. Thus the polynomials in the hypothesis have simple zeros outside those values, and the same disjointness rules.

Each rank-two tuple descends. Its actual minors are polynomials in $T$, including their constant factors. They satisfy Plücker over $k[t]$ by injectivity and give the required integral summand by the local graph argument of §2 on any number of slots. On pullback, equal minors give an integral frame change by the local bases. Conversely, if two polynomial tuples become equal as ordered orbits, after constant scalings their minor vectors are proportional by a constant and the same local argument works over $k[t]$. This works on faces of length at least three, and function-list equality also descends. Thus $dv=\Gamma v=0$ descends, including all orientation signs.

For (7) work separately at each polynomial determinant $f$. An upstairs column coming from $k[t]$ has a common value along each full fibre above a root of $f$. Restrict general arrays to **one chosen point per such fibre**. This respects the two kinds of scaling and commutes with deletion. It is a left inverse on polynomial arrays. Apply it to a deletion preimage in (7) at that determinant. This proves (7) over the polynomial ring, without selecting a common system of representatives for different arrays.

**Deletion homology over the line.** For $s\ge2$ write $P_s^0$ for the complex of polynomial tuples with the finite exclusions above, modulo its constant subcomplex. Then
$$
            H_{l-1}(P_s^0,d)=0\qquad(l\ge s+1).                      \tag{9}
$$
Here are details. Use the pair $V_s,S_s$ of [the relative computation](STAR-KERNEL.md#1-complementary-minors-and-the-full-kernel) over $k$ and $k[t]$. The polynomial vector complex remains augmented acyclic. In coning impose nonvanishing at the finitely many excluded points as well as the ordinary first-jet conditions. The extra conditions avoid finitely many proper hyperplanes. By [Wendt, Theorem 4.7, p. 9](https://arxiv.org/pdf/1011.5110#page=9) applied to $\mathrm{SL}_s$ over the infinite field $k$, inclusion of constant matrices is a homology isomorphism. It gives the same rational conclusion for $\mathrm{GL}_s/k^\times$ by the finite central kernel and surjectivity on these rings. Hence inclusion is an isomorphism on full equivariant homology.

On $S_s$ each length $j$ has one orbit of coordinate lines. For $1\le j<s$ the ordered stabilizer modulo scalars has diagonal blocks $(k^\times)^j$ and $\mathrm{GL}_{s-j}$ modulo the common scalar, and additive radical of maps from the complement to the lines. The radical contributes no positive rows by the [scalar argument](PROJECTIVE-SYMBOLS.md#2-why-passage-to-lines-still-detects-the-primitive). The diagonal part is a product of $j-1$ constant unit groups with $\mathrm{GL}_{s-j}$ after normalizing the first scalar. For this last group use the same special linear theorem and the constant determinant group, or the unit group in size one. These comparisons commute with the finite permutations, including the orientation twist. At $j=s$ the unit bases have the same monomial stabilizer over both rings. Thus the low equivariant homology comparison is an isomorphism as well.

The relative complexes have only finite stabilizers off $S_s$, so their equivariant homology equals ordinary relative orbit homology. Constant orbit chains inject into the polynomial ones, as may also be seen by evaluation. The quotient of the two relative orbit complexes is acyclic. Since $S_s$ contributes only constants on orbits, this proves (9).

**Reconstruction.** Work modulo constant tuples. Choose $W_0$ over the polynomial ring with $dW_0=v$ by (9) in rank two. Its image $\Gamma W_0$ is an honest function cycle because stars of constant tuples vanish. Take $Y_0=c\Gamma W_0$. By (6) and (7),
$$
                 dY_0=\Gamma W_0,\qquad R_nY_0=\delta z_0 .
$$
Here $z_0$ consists of polynomial-model arrays. Every such array is a sum of evaluations $z_0=R_{n+1}t_0$ by [polynomial degree descent](PROJECTIVE-SYMBOLS.md#5-a-degree-descent-for-one-pencil). At each step choose the interpolants nonvanishing also at the finite excluded values. This uses exactly the extra avoidance in that proof. Put $Y'=Y_0+dt_0$. Then $R_nY'=0$ since $R_nd=-\delta R_{n+1}$, and $dY'=\Gamma W_0$.

Now $*Y'$ is in $P_{n,n+1}$ with $d(*Y')=R_nY'=0$ by the [kernel-line interpretation of evaluation](DETERMINANT-SYMBOLS.md#1-rows-and-moves). Solve $dQ=*Y'$ modulo constants by (9) at rank $n$. Then
$$
          d(*W_0+DQ)=* \Gamma W_0-D(*Y')=0
                                      \quad\bmod\text{constants}.
$$
By (9) at rank $n-1$, write $*W_0+DQ=dH$ modulo constants, with $H\in P_{n-1,n+2}$. Apply $*$ and then $d$ to obtain $v=dD(*H)$ modulo constants. All operations used here take constant tuples to constants or zero. Pull back to the curve. The exclusion of branch values ensures every new minor still has simple affine zeros. This proves (8).

For effective inputs the deletion fillings in this argument can be found by finite elimination on successively larger lists of polynomial tuples modulo constants. Frame and scaling tests use the generic basis and one further column with all coordinates nonzero in that basis. Those coordinates fix the ratios of the scalings. Test that they and every other slot scaling are constant, and that the frame change and its inverse are polynomial. Try the finite permutations with signs. One can also enumerate mixed columns directly after (8), using the odd projector in the elliptic case. The proofs give termination under the hypotheses, without a uniform bound on the search.

## 5. A nonzero cycle crossing two pencils

On $y^2=x^3+17$ use $t=y$. For each $z=2,3,5$ put
$$
                  a=t-z,\quad b=t+z,\quad c=t-1/z,\quad d=t+1/z.
$$
Write $[a,b]=e_a\wedge e_b$. The pair vectors $L_z=[a,b]-[c,d]$ and $M_z=[a,c]-[b,d]$ have the same difference under $\Delta$. The product pencils are $\langle1,t^2\rangle$ and $\langle t,1+t^2\rangle$ respectively. All twelve linear labels have disjoint simple zero sets. Form
$$
            L_2\wedge L_3\wedge L_5-M_2\wedge M_3\wedge M_5 .
$$
It is nonzero in (3) and has zero star by (4), hence zero deletion by duality. Inversion $t\mapsto-t$ negates both pair vectors in each factor, giving the odd sign on triples. Its 16 pair terms give 32 oriented quadruples before passing to (3). All six labels on each row lie in $\langle1,t\rangle$, so (2) repairs it. This example tests a simultaneous cycle independently of whether it is a prescribed input.

Run

~~~sh
python3 -IB roadmap/paired_stars.py --engine ../Riemann-Encabulator-2
~~~

The [script](paired_stars.py) realizes each quadruple by vectors $(1,l_i(t))$ using affine $l_i$. It checks the six minors, all slot signs, the star formula, curve inversion and the full cone with apex $(0,1)$. The two star matrices have ranks 8 and 8 separately and rank 15 together. [RE2](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d6bd63f748196c6728807f4a00d954a2ed86b5ff/verification/check_relative_image.py) solves simultaneously for the deletion target and zero star on the 32 cones. All 128 exterior rows cancel. Omitting the first cone fails in this list. It checks all 48 ordered cases for the two exceptional examples of (1), with the apex already present or a constant face. The script also tests the signs of (6) on two-point projective arrays, including repetitions. The finite examples do not assert generation for unrestricted labels.

## 6. Different polynomial parameters on different rows

Assume characteristic zero. In (8) one may choose a **different nonconstant $T$ for each tuple**, provided all its minor labels are polynomials in that tuple's $T$. There is no requirement that the parameters have a common polynomial composite. Neither $dv=0$, $\Gamma v=0$ nor (7) needs to hold separately in the individual subrings. The proof passes all three tests through the union.

Only finitely many $T_i$ are needed. In a chain group, by the space over the union we mean the **sum of the images** of the polynomial chain groups, with the finite exclusions in §4. Every generator comes from one of the rings $A_i=k[T_i]$. We do not allow an arbitrary mixture of entries within a generator. For vector chains work modulo constants. All face maps, projection, complementation in positive corank and coning function lists to $1$ preserve the indicated spaces.

### Intersection of the polynomial models

For a nonempty index set $I$ put $L_I=\bigcap_{i\in I}k(T_i)$ inside $k(C)$. We have
$$
          \bigcap_{i\in I}A_i=A\cap L_I .
$$
Indeed any finite pole of a rational function of $T_i$ would pull back to an affine pole. If the intersection has a nonconstant member $f$, it is itself $k[T_I]$ for a parameter regular away from $O$. Here are details. The smooth projective curve of $L_I$ is dominated by a projective line since $L_I$ lies in one $k(T_i)$. A nonzero regular differential would pull back to a nonzero regular differential there by separability. Thus the genus is zero, and the curve is a projective line by Riemann–Roch. The pole of $f$ on that line must be unique and have only $O$ over it. Take it as infinity. This gives the asserted polynomial generator. If the ring intersection is only $k$, the corresponding vector chains modulo constants contribute zero.

For $l\ge s+1$ an oriented orbit in all the models in $I$ is represented over this intersection. Use **actual** maximal minors in one representative. Each belongs to every ring after accounting for frame and slot units, which are constants. The Plücker vector gives a summand over the intersection by the same local basis argument as in §4, using size-$s$ minors. Independence of a sublist of size $s-1$ can be tested using the maximal minors containing it, since the tuple spans in every affine fibre. Simplicity and disjointness descend, with zeros avoiding the excluded values. Conversely full-fibre pullback gives the required orbits over each $A_i$. This also proves injectivity on orbits and compatibility of stabilizer signs. For lists of fewer than $s$ lines there is only the constant orbit.

At length $s$ use the description by projective arrays at a nonunit determinant $f$ from [projective comparison](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed). For $s=2$ the same kernel-line proof applies, with two columns. Once the first column is normalized to $1$ at every point, each other column is a function on $D_f$ up to a constant. For an array to lie over $A_i$, $f$ must belong to $A_i$ and these functions must be constant on the blocks of equal $T_i$ on $D_f$. This criterion is independent of column order, by dividing again by a different first column. Conversely such values lift by interpolation to the kernel-line description over $A_i$.

We justify that the partition generated by all those block relations is the partition given by $T_I$. Write $d=|D_f|$. The degree-$d$ cover given by $f$ is unramified over zero. Its $d$ embeddings of $k(C)$ over $k(f)$ can be labelled by the points of $D_f$, using expansions at zero in the local parameter $f$. Restrictions agree on $k(T_i)$ exactly when the corresponding points have the same $T_i$ value. Indeed $f$ is a polynomial in $T_i$ with simple roots, and at any such root its inverse power series is unique. The same holds for $T_I$. In the finite Galois closure write the embedding set as $G/H$, with $H$ fixing $k(C)$. The relations in question are equality of cosets modulo the respective subgroups $H_i$ fixing $k(T_i)$. The relation they generate is equality modulo the subgroup generated by all $H_i$, whose fixed field is precisely $L_I$. This proves the partition assertion, and hence the intersection assertion also at length $s$.

Consequently (9) holds for the sum of the polynomial models. To see it, resolve that sum by the alternating complex on nonempty intersections, using one copy for every increasing list of indices. In each chain degree this is exact after augmentation onto the sum. Indeed the orbit chains have an oriented basis after killing negative stabilizers, and at each basis element this resolution is the augmented simplex on the models containing it. In the other direction all the intersection complexes are acyclic by the argument for (9). This includes degree $s-1$ since that argument proved acyclicity of the entire quotient complex. The finite double complex in the index direction gives the assertion.

### Deletion of arrays in the union

It remains to show that a sum of projective arrays at a fixed $f$ which bounds by deletion over $A$ already bounds by deletion in the sum of the models. Use only the indices for which $f\in A_i$. A separate application of a retraction for each index would not justify this step.

Let $U=(k^\times)^{D_f}/k^\times$, and let $U_i$ be its subgroups of functions constant on the respective blocks modulo constants. Use the oriented simplex chains modulo simultaneous translation on each group. In degrees with at least two columns these are exactly the array chains. Include the one-column term for this calculation. Chains for a subgroup inject, since a translation taking a nonempty tuple in that subgroup back into it lies in the subgroup. Their orbit bases intersect in the orbit basis for the subgroup intersection, by normalizing the first entry. Thus the same alternating resolution of a sum applies.

In degree $j$ the homology of each such chain complex is $\bigwedge^j(U_i\otimes\mathbb Q)$, naturally for inclusions, and likewise on intersections and for $U$. Indeed the simplex resolves the trivial module rationally, since setwise stabilizers are finite, and the [abelian group homology calculation](TORUS-CYCLES.md#1-reducing-the-number-of-different-rows-at-one-determinant) applies. We claim the corresponding alternating complex on these homology spaces is exact in positive index degrees and injects from index degree zero modulo relations into the full exterior space.

The reason is a single cyclic permutation of the $d$ sheets preserving **all** the partitions. At infinity $f$ has just one pole, of order $d$. In the completed field choose a uniformizer $w$ with $w^d=1/f$ by extracting a $d$-th root of a unit power series. The $d$ embeddings there are given by $w\mapsto\zeta^a w$ for a primitive $d$-th root $\zeta$. Substitution by $\zeta w$ preserves the field generated by their images and induces a $d$-cycle in the Galois closure. Transport this action to the same embedding set as at zero. The coset partitions are invariant under the group, so each becomes a partition of a cyclic group into cosets of a subgroup.

On $U\otimes\mathbb Q$, averaging on the blocks of each partition now gives commuting idempotents. In fact they are averages of powers of the same cyclic operator, acting modulo the constant functions. The images are $U_i\otimes\mathbb Q$, and the products have images the corresponding intersections. Choose a basis adapted to the simultaneous eigenspaces, allowing arbitrary dimension. In every exterior degree the wedge basis is adapted to all intersections as well. The homology assertion follows, one augmented simplex per basis element in the sum. Taking homology in the subgroup direction first in the alternating resolution proves injectivity of the homology of the sum into the full array homology. In particular every required deletion preimage exists inside the sum. No averaging of individual columns in a proposed chain was used.

### Conclusion and finite check

Repeat §4 inside the sum. Lift $v$ to $W_0$ by deletion there. Form $Y_0=c\Gamma W_0$. Equation (6) makes $R_nY_0$ an array in the sum which bounds in the full group by (7). The preceding injectivity gives $z_0$ in the sum. Apply the polynomial degree descent to each of its terms in a ring containing that term. Both remaining deletion lifts $Q,H$ exist by the intersection argument. This proves (8) on the union. Enumeration as in §4 now terminates, and (2) handles any constant error for a prescribed input.

For the check in [§5](#5-a-nonzero-cycle-crossing-two-pencils), also use $f=x^6-1$ on $y^2=x^3+17$. Its twelve zeros are indexed by a sixth root $x$ and a sign of $y$, with the square root chosen once for each value of $x^3$. The $x$ and $y$ partitions have six and four blocks. The common coarsening is the two-block partition given by $x^3$. The script checks the two orders of averaging on every coordinate. With three independent prime directions per point modulo constants, take the third exterior powers. The ranks are 455 and 84, the common space has rank 1, and the sum has rank 538. RE2 reconstructs the common direction in each list. These finite ranks test the overlap argument only.

The proof of this section uses characteristic zero. The simple common-parameter argument in §4 and the direct cone in §1 do not. None of these proofs reduces a general tuple with labels generating the elliptic function field to polynomial tuples.


## 7. A simultaneous projection on the entire equation

For the prescribed elliptic test, the following reduction applies to the target **and every incoming column**, including exterior rows. Use the ordered-orbit basis with permutation signs. Keep a nonconstant quadruple only if both of these tests hold.

1. Its six actual minor functions generate $k(E)$ as a field over $k$.
2. The generic row plane contains no nonzero vector in $k^4$.

Independent constant factors do not affect either test. Write $\pi$ for this projection **after** forming the signed terms. Then the remaining elliptic equation is equivalent to
$$
             \pi(v_-)=\pi(dD U),\qquad *U=U,\qquad \iota U=-U .       \tag{10}
$$
Neither the target nor any column may be restricted further just to the support of $\pi(v_-)$. One need not assume $\pi$ commutes with $*$.

For the first test let $L$ be the field generated by the labels of a nonconstant row. Its smooth projective curve is dominated by $E$, so has genus at most one by pullback of differentials. If it has genus one, a nonzero regular differential is nowhere zero on both curves. A ramification point would give a zero of the pullback. The map is therefore unramified. A pole of any nonconstant label on the lower curve has only $O$ over it, so the unramified map has degree one. Otherwise the lower curve is rational and the pole argument of §6 places all labels in a single $k[T]$. Thus the dropped rows are exactly the union of the two kinds considered above, including the constants. This also gives an effective test. For a chosen nonconstant label $f$ compute the $k(f)$-span of products of the six labels by starting at $1$ and adjoining products by each generator until the span stops growing. It is a subfield by finite dimensionality, and equality is detected at dimension $\deg f$. The calculations can use the polynomial presentation of the generic fibre of $f$ over $k(f)$, a finite field extension of that degree.

**Joint repair lemma.** More generally, suppose $v=dW$, $\Gamma v=0$ and (7) holds. Suppose its terms are covered by the cone criterion of §1 and the polynomial rings of §6, in any mixture. The same proof works with only one polynomial ring in arbitrary characteristic. We show $v\in d(\ker\Gamma_m)$ without assuming that either subsum is separately closed.

Write $v=a+b$ with $a$ the cone terms and $b$ over the polynomial models, assigning constants to $b$. Put $W'=W-h(a)$ and $v'=dW'$. By (1),
$$
                 v'=b+h(da)\quad\bmod\text{constants}.
$$
Every nonconstant face in $da=-db$ belongs to a polynomial model, and $h$ on this face adds only unit minors or gives zero. Thus $v'$ is over the union. Also $J_n(v')$ bounds by deletion, by (6) on $h(a)$ since $c\Gamma h(a)=0$. We have not assumed $\Gamma v'=0$.

Choose $W_0$ over the union with $dW_0=v'$ modulo constants, by (9) and §6. Put $Y_0=c\Gamma W_0$. Equation (6) and deletion injectivity give $R_nY_0=\delta z_0$ inside the union as before. Use degree descent and the rank-$n$ lift in §4 to get $Y'=Y_0+dt_0$ and $dQ=*Y'$ modulo constants. These steps do not need $\Gamma v'=0$.

Let $Z=W'-W_0-\operatorname{ev}_P(W'-W_0)$ for a point as in (2). Then $dZ=0$ and $\Gamma Z=\Gamma W'-\Gamma W_0$. The key identity is
$$
      dY'=dc\Gamma W_0=dc(\Gamma W'-\Gamma Z)=\Gamma W-\Gamma Z.
$$
Indeed $c\Gamma W'=c\Gamma W$ by (1), and both $\Gamma W$ and $\Gamma Z$ are deletion cycles. On the other hand $dY'=dD(*Q)=-\Gamma d(*Q)$ since constant function lists of this length vanish. Hence
$$
                \boxed{\quad B=W-Z+d(*Q),\qquad dB=v,\quad\Gamma B=0.\quad}
$$
With no polynomial terms §1 suffices. This proves the joint lemma. It also permits a search for $B$ directly by finite elimination with the two sets of equations.

**Equivalence.** Necessity of (10) is immediate from the [full signed equation](STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling). Given (10), subtract the actual mixed boundary $dD U$ from $v_-$ before discarding anything. The full residual satisfies every hypothesis of the joint lemma by §3 and the known mixed filling of $v_+$. Repair it, then add back $D U$ and the known repair of $v_+$. This gives the requested preimage for $v$ and proves sufficiency. The same reasoning permits this projection in the all-weight first-failure test in characteristic zero, keeping positive-genus generated subfields instead of only the full field.

**A check on retained rows.** Run the [projected elliptic replay](STAR-DUALITY.md#7-exact-checks). All 1,800 target and 360 exterior rows survive both tests. Indeed the four leading coefficient rows at orders $15,14,13,12$ in the basis $x^6y,x^7,x^5y,x^6$ have rank four on the six functions, checked exactly. Hence the generated subfield contains functions of pole orders 15 and 14. Its index divides both degrees, so equals one. A constant row vector would express the Plücker vector as a constant vector wedged with one other vector, up to a common factor. Adding a multiple of the constant vector makes one coordinate of the latter zero, giving a span of at most three functions. Thus this sample really tests the surviving system. It has a known mixed preimage by construction.

**Further reduction.** [Height descent](ELLIPTIC-HEIGHT.md) and [the complementary plane](DUAL-CONES.md) allow two more tests in (10). [Local generation](DETERMINANT-LINKS.md) solves it on every preassigned finite set of determinants, with all exterior rows meeting that set.

**Open.** We have not proved (10) for arbitrary prescribed odd inputs. In particular a generic full-field tuple with no constant vector cannot be discarded by this argument. Showing how its remaining coefficients are generated simultaneously is still necessary on this route.
