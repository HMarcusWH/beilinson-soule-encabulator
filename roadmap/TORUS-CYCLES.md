# Deletion cycles and diagonal actions on line bundles

27 December 2026 · Research proof for review · [Projective comparison](PROJECTIVE-SYMBOLS.md) · [Elliptic application](SHARED-FACES.md) · [Replay](shared_faces.py)

Use the [first-failure setting](FIRST-ORBIT.md#4-a-universal-test) with $A=k[C-O]$, $k$ algebraically closed, $m=n+1$, $n\ge 2q\ge4$. Use rational chains throughout. Write $z$ for the projective determinant sum of a class $x\in H_n(\mathrm{GL}_m(A))$. Use the [projective rows](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed) $\overline W_s$ with **all ranks** unless a quotient is specified. We write $\delta$ for their signed deletion and $R$ for their projective evaluation, with subscripts giving the number of columns in the input row for deletion and the output row for evaluation.

**Theorem.** Under lower-weight vanishing as in [the detection lemma](FIRST-ORBIT.md#2-a-detection-lemma-for-actions), the following condition suffices to kill the weight-$q$ primitive projection of $x$ over $k(C)$ modulo constants. Find a finite rational combination $a$ of admissible function tuples of length $m+1$ such that
$$
                       \delta_m z=\delta_m R_m a.                    \tag{1}
$$
This is an equality on every row including exterior rows. More generally one may first change $z$ by evaluations, deletions or deficient rows, then test (1) on an actual representative. The deletion in (1) is taken **before** any rank projection. No compatibility of column representatives across occurrences is required. There is no wedge condition in this test.

For the universal test on pure primitives one can require (1) on the original projective target with the [original pole bound](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves). Existence for all inputs is equivalent to rational Beilinson–Soulé vanishing. We have not proved this existence. The distinction from [the vector criterion](DETERMINANT-SYMBOLS.md#5-eliminating-the-deletion-columns) is important. A deletion cycle with a nonzero wedge need not bound by deletions. We prove that its contribution can be represented by group cycles fixing vertices, modulo allowed moves.

## 1. Reducing the number of different rows at one determinant

Fix a nonconstant determinant $f$ with simple affine zero set $D$ and put $G=(k^\times)^D/k^\times$. The block at $f$ is the oriented simplex on $G$ modulo simultaneous translation. Its deletion homology in degree $n$ is $\bigwedge^n(G\otimes\mathbb Q)$ by [the simplex resolution](DETERMINANT-SYMBOLS.md#5-eliminating-the-deletion-columns). Constants give zero in the sizes used here.

Choose a reference point in $D$. Generate $G$ by units supported on one other point, with value one elsewhere. Expand an exterior product into products of $n$ such generators. For each product partition $D$ into these distinct singleton points and the nonempty complement. By naturality of the simplex calculation the product is represented by a cycle constant on each of the blocks. An alternating sum of successive partial products in all orders gives such a representative, with the factor $n!$ in the wedge convention. Thus any deletion cycle is a sum of these cycles modulo deletions. This argument retains mixed products on distinct points.

If there are fewer than $m$ blocks every representative in this smaller group has deficient rank. Such rows are evaluations by [the finite reduction](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations). It remains to treat exactly $m$ blocks. Denote the effective diagonal torus on these blocks by $T=(k^\times)^m/k^\times$. We use it as a discrete group. We may choose the first block as reference when writing its elements as vectors.

## 2. A comparison on unit lines

Let $X$ be the full simplex on the lines with all coordinates nonzero in $k^m$. They are a free transitive $T$-set. Let $K$ be the subcomplex of nonspanning simplices. The space
$$
 Q=\left(C_n(X)/(C_n(K)+\partial C_{n+1}(X))\right)_T
$$
is the signed space of block arrays modulo deficient rows and deletions. Here and below a subscript on parentheses denotes coinvariants. Repeating rows according to the blocks sends these relations to the corresponding ones at $f$.

Use ordered tuples of these lines with every square minor of size at most $m$ nonzero, including minors of every subtuple. Their alternating face chains with augmentation are a free $\mathbb QT$-resolution. Indeed a finite chain can be coned by a new general line. Each new minor imposes a proper condition by expansion down the new column, and $k$ is infinite. The ordered action is free. The map to oriented simplices of $X$ is a comparison over the augmentation, hence gives the same group homology. In particular any class in §1 on $m$ blocks has a representative $b$ which is a cycle of these ordered tuples **in coinvariants**. The map to the larger block of $f$ preserves deletion.

For such a tuple of length $m$ write $M$ for the matrix of its columns. Put $M^\vee=M^{-t}$. This also has nonzero entries. Its columns are well defined as lines, and a common diagonal translation induces the inverse translation. The following equality concerns a **sum** over $b$:
$$
                        \sum_b [M^\vee]=\sum_b [M]\quad\text{in }Q.      \tag{2}
$$
We include the rational coefficients of $b$ on both sides. A single tuple need not satisfy this equality.

For every ordered subtuple of lengths $1,\ldots,m-1$ choose a unit line in the annihilator of its span under the coordinate pairing. No coordinate vanishes identically on this annihilator. Indeed deleting one row leaves full column rank. Choose the lines equivariantly with inverse translation, possible by freeness on ordered tuples. For length $m$ choose any unit line with this same equivariance. Use the choices on the vertices of the barycentric subdivision, taking subtuples in their induced order. The oriented sum on maximal flags gives an augmentation-preserving chain map $F$ through degree $n$ into $C_*(X)$ with inverse translation. Repeated vertices in an oriented simplex give zero.

Two calculations determine $F$.

1. **On cycles.** This chain map is chain homotopic through degree $n$ to entrywise inversion on the original tuple. Lift the difference in each degree successively using the free ordered chains and acyclicity of $X$, with the target action twisted by inversion. After coinvariants the action of inversion on degree-$n$ group homology is $(-1)^n$ by the exterior formula. Thus $F(b)$ has class $(-1)^n\sum_b[M]$ modulo boundaries, also in $Q$.
2. **On one tuple.** On the subdivided boundary, the line chosen for a nonempty proper subset $I$ lies in the span of the dual columns indexed by $I^c$. On a nested flag all the lines lie in the proper span for the complement of the smallest subset. The boundary map is therefore homologous in $K$ to the complementary flag map on the dual boundary. More explicitly send each $I$ to the least indexed column of $M^\vee$ outside $I$. The simplicial prism between the two choices stays in that proper span on each flag. On dual faces the least-vertex map is the usual subdivision comparison, carried by each face. Complement reverses the order of the $m$ labels and reverses the list of $m-1$ proper faces. Its orientation sign is
$$
            (-1)^{m(m-1)/2+(m-1)(m-2)/2}=(-1)^n .
$$
   Indeed a boundary flag from a permutation has its successive initial sets replaced by final sets of the same permutation, read in reverse. Thus the boundary of $F(M)-(-1)^n[M^\vee]$ bounds in $K$. Subtract that filling and fill the resulting cycle in $X$. This gives equality modulo nonspanning chains and boundaries even before taking coinvariants.

Combining gives (2). In the second calculation the comparison may depend on the full tuple. In the first calculation the choices on proper faces must agree up to the **inverse** translation. The ordered resolution provides exactly this.

## 3. Realizing the dual arrays by a group action

Write $D_1,\ldots,D_m$ for the blocks, viewed as effective divisors on the affine curve. The $A$-module
$$
                         L=\bigoplus_i\mathcal O(D_i)(C-O)
$$
is free of rank $m$. Its determinant is trivial because $\sum_i D_i$ is the affine divisor of $f$, so this follows from the same Dedekind module classification used in [the vector presentation](DETERMINANT-SYMBOLS.md#1-rows-and-moves). Let $s_i$ be the canonical section of the $i$-th summand with zeros $D_i$. Fix a free basis of $L$. Represent $T$ by diagonal constants in the summands, taking first entry one.

For a line $a$ normalized by $a_1=1$ assign the vector $(a_i s_i)_i$ in $L$. This assignment is equivariant. For a tuple of length at most $m-1$ the vectors are independent in all affine fibres. At most one summand vanishes and deleting that row preserves independence. At length $m$ the determinant is $f$ up to a constant. At a point of $D_i$ the kernel is the line of the $i$-th column of $M^{-1}$, since exactly row $i$ disappears. In the convention of writing the point data as **rows**, the resulting array is $M^{-t}$ repeated on the blocks.

This partial assignment through degree $n$ computes the projection of the pushforward of $b$ to group homology in rank $m$. To see this, map the ordered free resolution to the augmented vector complex. In the indicated degrees the assignment is a chain map. It extends on free generators by acyclicity, and two augmentation-preserving choices are homotopic by the same lifting argument. This is the [group-cycle comparison](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows). No disjoint-minor condition is being asserted on a list of $m+1$ vectors from this assignment.

The group fixes a vertex in the affine building at $O$. Take the direct sum of lattices on the generic lines, each preserved by its constant scalars. Its positive-degree orbit image is zero. By (2), modulo projective deletions and deficient rows, the original cycle is the projected determinant cycle of this group class.

## 4. Consequence for simultaneous equations

Given (1), apply §§1–3 separately to every block of $z-R_m a$. This gives a sum $t$ of group classes with zero orbit image. The projective determinant sum of $x-t$ lies in the span of evaluations and deletions. Deficient rows can first be removed by the finite reduction. By [the projective comparison](PROJECTIVE-SYMBOLS.md#3-restoring-deletions-and-checking-both-directions) the generic primitive projection of $x-t$ in weight $q$ is constant. The same holds for $t$ by [detection](FIRST-ORBIT.md#2-a-detection-lemma-for-actions). This proves sufficiency, including any preliminary changes by the indicated moves.

For a pure input at a first failure the constants vanish. Conversely, if full vanishing holds, the stable primitive is zero by [localization](FIRST-ORBIT.md#3-sharp-size-and-stabilization). The bounded vector solution then exists by [determinant detection](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves). Project and apply $\delta$ to obtain (1) with that bound. The universal equivalence follows. For an elliptic pure input over $\overline{\mathbb Q}$ in weight two and degree four, a successful (1) implies that every sufficiently large general preparation is a boundary by [the terminal comparison](TERMINAL-DIFFERENTIAL.md#4-every-prepared-group-input-is-a-cycle). One can then find a finite solution by enumerating the actual moves in the [small window](POLE-WINDOW.md#1-the-test-and-its-quantifiers) over this effective field. This implication does not supply a uniform length bound.

An equivalent formulation of (1) uses the simplex of functions up to constants, with simple pairwise disjoint affine zero sets. Let $\partial$ delete a function. Evaluation satisfies $\delta_m R_m=-R_{m-1}\partial$ by the two orders of omission. The function complex is a cone with vertex $1$. Thus (1) asks for
$$
              R_{m-1} d=\delta_m z,\qquad \partial d=0              \tag{3}
$$
on the **same** chain $d$ of length-$m$ tuples. Given such a $d$, take $a=-[1]*d$ with the usual zero for a repeated apex. The pole bound is unchanged. The coning identity holds on projective functions, since rescaling an entry has no effect after projective evaluation.

The group-link calculation supplies evaluation expressions for $\delta_m z$ before requiring the second equation. A change of such an expression by an element of $\ker R_{m-1}$ need not obviously make it closed. This is the remaining simultaneous problem. The [shared-face theorem](SHARED-FACES.md) solves a family with genuine interactions between different determinants.

[Two markings](RANK-TWO.md) reduce the remaining primitive test to finding the correction among rank-two relations. Necessity for a stably zero input follows from the same markings on the stabilized cone.

## 5. A nonzero wedge with incompatible representatives

Run

~~~sh
python3 -IB roadmap/shared_faces.py --engine ../Riemann-Encabulator-2
~~~

On $y^2=x^3+17$ use $f=(x+2)(x-2)(x-4)$ with the [six listed points](pole_descent.py). Use the first five points as separate blocks, adding the last point to the first block. The four torus directions are $(1,p,p^2,p^3,p^4)$ for $p=2,3,5,7$. Triangulate by successive partial products in every order starting at the identity, signed by the permutation. Entries of a simplex are the powers of five distinct positive rationals. All square minors are nonzero. A linear dependence in a square minor would give a nonzero polynomial with as many distinct positive roots as nonzero monomials, impossible by Rolle's theorem after dividing by the smallest power and inducting on the number of monomials.

The 24 ordered simplices have zero deletion and fourth wedge coefficient 24, measured by prime valuations of the ratio of the second to the first coordinate. Adjacent swaps identify internal faces without translation. Moving the first direction to the end also identifies opposite faces by translation by that direction. These two paths disagree. There is no consistent simultaneous lift of those specified face identifications.

The replay checks the deletion signs, the transports, the dual kernel lines, all complementary flag orientations and the RE2 relative image test on the one-dimensional kernel. It also checks the odd sign in degree three with three directions. The dual columns are coefficient vectors of the polynomials vanishing at all nodes except one. On proper faces repeat the first root until the polynomial has degree $n$, giving compatible annihilator lines. The computation checks the finite example. Sections 1–4 are the general argument.
