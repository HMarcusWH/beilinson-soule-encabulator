# A fixed size for double boundaries

26 December 2026 · Research proof for review · [Two punctures](TWO-PUNCTURES.md) · [First failure](FIRST-ORBIT.md) · [Replay](double_boundaries.py)

Use the product orbit chains $C_{a,b}(r)$ of [TWO-PUNCTURES §1](TWO-PUNCTURES.md#1-chains-and-the-stabilizer-of-one-simplex) over an algebraically closed field $k$, in any characteristic. Thus $O,P$ are distinct points of a smooth connected projective curve $C$, and the matrix group has constant determinant in the sense $\det(g)\in k^\times$. Write $d_1,d_2$ for the anticommuting differentials. Chains are finite and all groups, including $K$-groups, have rational coefficients.

Let $T$ repeat every lattice **eight times by direct sum**, simultaneously at both places. This is simplicial in each factor and equivariant for the repeated block homomorphism in size $8r$. A type $i$ in the range from $0$ to $r-1$ goes to $8i$, so the increasing orientations are preserved. In particular $T$ commutes with both boundaries.

**Main result.** For the elliptic inputs $c$ of [TWO-PUNCTURES §4](TWO-PUNCTURES.md#4-one-equation-for-the-elliptic-case), the weight-two primitive vanishes if and only if
$$
             \boxed{\quad T c=d_1d_2 L,\qquad L\in C_{3,3}(48).\quad}       \tag{1}
$$
There is **no further equation on $L$**. Every pair of tetrahedra in the simultaneous quotient supplies a column with at most sixteen terms. The target uses exactly the same repetition on all its terms. The result is a reduction. [Fixing two types](ANCHOR-PAIRS.md) reduces this to 100 pairs of type patterns and matches seven face positions. We do not know that the required combinations exist on arbitrary projected inputs.

The argument uses the constancy of second homology in a diagram of stabilizers after the rank increase. This is extra geometric information beyond the [formal example](TWO-PUNCTURES.md#6-why-separate-exactness-and-the-sign-do-not-suffice). The proof below also gives a two-place criterion in all weights.

## 1. The coefficient calculation needed for (1)

At $O$ choose one chamber in rank $r\ge3$. At rank $8r$ retain the simplex obtained by eightfold repetition, with its $r$ vertices, and all its nonempty faces. For a face $\sigma$ of the original chamber write $J_\sigma$ for the stabilizer of its repetition in the rank-$8r$ group. Use the **whole** building at $P$ in rank $8r$.

**Lemma.** For every nonempty face inclusion $\rho\subseteq\sigma$ the map
$$
             H_2(J_\sigma\backslash X_P)\longrightarrow
             H_2(J_\rho\backslash X_P)                                 \tag{2}
$$
is an isomorphism.

By transitivity on simplices of each type set at $O$, restricting the first types to multiples of eight gives a subcomplex whose columns have these very orbit chains. Use our fixed representatives, so all face maps are the actual projections for subgroup inclusions. The lemma makes the second homology of the columns a constant coefficient system. Indeed all face maps from the full repeated simplex are isomorphisms and commute with further restrictions. Thus the complex on these homologies with first differential has zero homology in **every positive degree**, by contraction of the simplex. Only a fixed collection of types in the first factor is used here. The assertion with the places exchanged holds as well.

We prove the lemma in §§2–5. It suffices to compare each face to any of its vertices since a pair of nested faces shares a vertex.

## 2. Modules with one flag

Set $B=k[C-P]$ and let $I$ be the ideal of $O$. Pick a vertex of $\sigma$ to be retained and order its lattice chain starting there, taking the other lattices between that lattice and its multiple by the uniformizer. Before repetition this gives a diagram $D$ of projective $B$-modules
$$
            D_1\supset D_2\supset\cdots\supset D_t\supset I D_1,
$$
where $t$ is the number of vertices. Denote the successive quotients by $Q_i$ with $D_{t+1}=I D_1$. Each is nonzero for $D$. Let $\mathcal E$ allow all such flags, including repeated steps and arbitrary ranks. Morphisms preserve the flag. This category has split exact sequences for componentwise exactness.

Here are the details and the needed $K$-groups. Let $F_j(V)$ have a projective $B$-module $V$ through position $j$ and $IV$ thereafter. Every flag is a sum of such objects on lines. Indeed the underlying projective is a sum of lines by the Dedekind classification, and every basis change at $O$ lifts since the projective is also a sum of copies of a single line by divisibility of $\operatorname{Pic}(B)$. In particular rank, determinant of the first component and grade dimensions classify the objects. A flag $D$ with every grade positive is an additive generator up to summands, since in enough copies one can prescribe any flag summand, choosing the remaining rank, grades and determinant of a positive-rank complement. With $\Lambda=\operatorname{End}(D)$, the functor $\operatorname{Hom}(D,-)$ identifies $\mathcal E$ with the finite projective right $\Lambda$-modules. It does so on sums of $D$ by matrices and then on summands by splitting idempotents. In particular
$$
                         J_\sigma=\mathrm{GL}_8(\Lambda).
$$
Indeed $J_\sigma$ preserves all actual lattices at $O$, and conversely every automorphism of the repeated diagram has determinant a unit of $B$, hence constant. The map to the vertex group forgets the flag down to $D_1^{\oplus8}$.

For $i=0,1,2$ there is an isomorphism induced by the underlying module and the first $t-1$ grades
$$
 K_i(\mathcal E)\ \xrightarrow{\sim}\ K_i(B)\oplus K_i(k)^{t-1}.        \tag{3}
$$
We give a verification so that the comparison to any chosen vertex is explicit. Use the abelian category of diagrams of finite $B$-modules with arrows from position $l+1$ to $l$ and a closing arrow $I\otimes D_1\to D_t$, where going around once at any position is multiplication $I\otimes D_l\to D_l$. Kernels and cokernels are componentwise since $I$ is invertible. The objects $F_j(V)$ are projective since maps out of them are exactly maps from $V$ into the component at $j$, by following the arrows. They supply enough projectives by taking free surjections at every component. Subobjects of these sums have torsion-free components, so all arrows are injective by the periodicity condition. Thus they are flags, hence projective by the splitting just given. This proves split exactness on flags and gives resolutions of length at most one.

By [resolution, Weibel V, Theorem 3.2](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=20), compute in this abelian category. The inclusion of a flag into $F_t(D_1)$ has quotient with first component zero and component $D_1/D_l$ at $l>1$. Filter by initial positions. Each resulting single-position object is filtered functorially by its successive vector spaces $Q_j$ for $j<l$. By [additivity, Weibel V, Theorem 1.2](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=2), the identity on the $K$-group therefore factors through the indicated components in (3). This proves injectivity. For surjectivity $F_t$ gives the first summand. On a $k$-space $W$, take the difference between $F_j(B\otimes_k W)$ and $F_t(B\otimes_k W)$ for $j<t$ to give the single indicated grade. This proves (3).

**Why eight.** The ring $\Lambda$ is finite as a module over the central noetherian ring $B$ of dimension one. It satisfies $(\mathrm{SR}_3)$ in [Putman, Example 8.5](https://academicweb.nd.edu/~andyp/papers/TwistedStability.pdf#page=32). Apply [Theorem B there](https://academicweb.nd.edu/~andyp/papers/TwistedStability.pdf#page=7), valid for noncommutative rings, with constant coefficients, polynomial degree and starting index both zero. Stabilization is an isomorphism in homological degree $i$ for matrix index at least $2i+3+1$. Thus in degrees one and two we may use the stable rational homology of $\mathrm{GL}(\Lambda)$. By [rational Hurewicz, Weibel IV, pp. 11–12](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=11),
$$
 H_1(J_\sigma)=K_1(\mathcal E),\qquad
 H_2(J_\sigma)=K_2(\mathcal E)\oplus\bigwedge^2 K_1(\mathcal E).
$$
Indeed direct-sum products split the reduced diagonal in degree two onto its antisymmetric image, leaving the primitive kernel. Under these identifications the vertex map on primitives is the first component of (3). The group maps arise from the forgetful functor on sums of $D$ and then on summands. This also accounts for the translation of components in group completion.

## 3. The stabilizer term in degree one

Put $J=J_\sigma$, $Y=J\backslash X_P$. The equivariant homology spectral sequence for the contractible building gives
$$
 H_2(J)\longrightarrow H_2(Y)\longrightarrow L_J
             \longrightarrow H_1(J)\longrightarrow H_1(Y)\longrightarrow0 .
                                                                        \tag{4}
$$
Here $L_J$ is generated by first homology of vertex stabilizers modulo the two endpoint maps from edge stabilizers, using conjugation for orbit representatives. Indeed this is the low-degree exact sequence with bottom row the cellular chains of $Y$, and $L_J$ the term $(0,1)$ on the second page. All maps are natural for the projections in (2). The group $H_1(Y)$ vanishes by [TWO-PUNCTURES §1](TWO-PUNCTURES.md#1-chains-and-the-stabilizer-of-one-simplex).

**Claim.** With $k^\times$ rationalized,
$$
             L_J=K_0(\mathcal E)\otimes k^\times .
                                                                        \tag{5}
$$
The map to $K_1(\mathcal E)$ sends $[D']\otimes u$ to multiplication by $u$ on $D'$. We prove both the generators and the relations.

For a fixed automorphism fixing some vertices at $P$, its class in $L_J$ is independent of the fixed vertex. Its fixed set is convex in the building and is a subcomplex by type preservation, so its fixed vertices are joined by fixed edges. Conjugation by $J$ also preserves its class.

**Unipotents.** Every unipotent automorphism in $J$ has zero class. Filter the underlying module by the saturated kernels of powers of the automorphism minus the identity. The quotients are projective and one can split the filtration into lines adapting the given flag at $O$ as well. Indeed two flags on a vector space admit a common adapted basis. A change of basis at $O$ respecting the kernel filtration lifts to a block upper triangular automorphism of a splitting over $B$. The diagonal changes lift by the line-root description and the shears lift by surjectivity on homomorphisms of projectives to their fibre maps.

In this splitting the automorphism is upper unitriangular. Choose relative line scales at $P$ making all entries integral. At $O$, entries forbidden by the given coordinate flag vanish on the fibre. The matrix is a product of elementary shears preserving both flags and the chosen lattice at $P$. Indeed eliminate entries in order of increasing distance from the diagonal. Compositions retain the fibre conditions and integrality. Each such shear is a commutator in this vertex stabilizer by conjugating a shear with a constant rescaling of one line by a fixed scalar different from zero and one. The argument works in all characteristics. Fixed-vertex independence proves the assertion.

**Scalar generators.** A vertex stabilizer is the unit group of a finite-dimensional $k$-algebra of endomorphisms by gluing at $P$. Generalized eigenspaces of an automorphism split by polynomial idempotents. Thus modulo unipotents the classes are generated by scalar actions on direct summands, with the identity on the complement. After forgetting the lattice at $P$, each summand is a sum of graded lines over $B$, and the scalar action may be evaluated at a new split lattice at $P$. Embeddings of a given summand are conjugate under $J$ since the complements are classified by rank, determinant and grade dimensions. All scalar labels $[L,j;u]$ on a line $L$ in grade $j$ occur.

Two lines of any specified grades fit simultaneously, since every grade has dimension at least eight and there is a positive-rank complement. The isomorphism classification gives
$$
        [L,i;u]+[M,j;u]=[L\otimes M,i;u]+[B,j;u].
$$
Use a common split lattice for the product of the two scalar actions. Together with multiplicativity in $u$, these relations give a surjection from $K_0(\mathcal E)\otimes k^\times$ onto $L_J$. Explicitly the label for $B$ gives a generator per grade, and the difference for $L$ and $B$ is independent of grade and additive in $\operatorname{Pic}(B)$. These are exactly the grade ranks and determinant coordinates of (3) in degree zero.

**Inverse.** At any vertex or edge take an automorphism to the sum of its generalized eigenspace classes in $K_0(\mathcal E)$ tensored with the respective eigenvalues. This is a homomorphism. In the stabilizer algebra modulo its radical, use the determinants in the matrix factors weighted by the classes of the corresponding indecomposable summands, forgetting the lattice at $P$ afterwards. This gives the stated rule since the image of each polynomial eigenprojector has rank the algebraic multiplicity in that matrix factor. Concretely, the projectors split the object, and the multiplicities of its summands are the ranks after passage to the semisimple quotient as in [ORBIT §1](ORBIT.md#1-the-cellular-diagram). The eigenspace description commutes with the two vertex maps and conjugation because the idempotents are polynomials in the same automorphism. It inverts the surjection. This proves (5).

Under (3), the map from (5) to $K_1(\mathcal E)$ is the scalar map for $B$ on the first component and the identity on the $t-1$ copies of $k^\times$. Consequently forgetting to the chosen vertex induces an isomorphism of its kernel with
$$
              \ker\big(K_0(B)\otimes k^\times\longrightarrow K_1(B)\big).
                                                                        \tag{6}
$$
This accounts for possible relations among scalar automorphisms of nonfree lines.

## 4. The group image in degree two

**Claim.** For $F=k(C)$ the image of the first map in (4) identifies, under generic restriction, with
$$
                  \operatorname{im}\big(K_2(B)\to K_2(F)/K_2(k)\big).
                                                                        \tag{7}
$$
In particular this image maps isomorphically to the corresponding group image at the chosen vertex.

**Classes killed by fixed points.** The $K_1$ group in §2 is generated by scalars on graded lines by (3) and [the ideal resolution](ORBIT.md#2-decompositions-of-a-lattice-chain). Each line of any grade occurs in one copy of $D$ by prescribing the complement. Thus products of two such generators lift on two distinct copies, fixing a common split lattice at $P$. They map to zero in $H_2(Y)$. By stability the whole exterior square is killed.

Similarly the $K_2$ classes induced by tensoring $k$-spaces with a graded line are killed. Realize the degree-two primitive over $k$ on four copies by [field stability](FIRST-ORBIT.md#3-sharp-size-and-stabilization). Acting on four copies of the given line fixes a split vertex. The resulting primitive in §2 is the image under exactly this tensor functor, by additivity and naturality of group completion. Such classes include the grade corrections in (3) by taking differences on two grades. They also cover the kernel of $K_2(B)\to K_2(F)/K_2(k)$ in the underlying component. Indeed remove a constant and apply localization over $B$. Each closed-point pushforward of $K_2(k)$ is the difference of the actions of tensoring with the trivial line and with the point ideal by the two-term resolution and additivity. Thus the group image is a quotient of (7).

**No further kernel.** We spell out the change of degree from [FIRST-ORBIT §§1–2](FIRST-ORBIT.md#1-removing-constants-at-the-spectrum-level). Apply the orbit factorization there to $J$ acting on $X_P$, with its generic representation. Every simplex stabilizer spans a finite-dimensional algebra by the same gluing as for (5). The composite of rational group homology into
$$
             \pi_2\big(K(F)_{\mathbb Q}\otimes_{K(k)_{\mathbb Q}}^{\mathbf L}
                                                    H\mathbb Q\big)
$$
therefore factors through the orbit image. This factorization precedes any weight bound. In the bar spectral sequence the only possible incoming differential to $(0,2)$ is from $(1,2)$, since in length $l\ge2$ the internal degree $3-l$ is less than $l$. Thus the kernel on $K_2(F)$ is
$$
                  K_2(k)+K_1(F)\cdot K_1(k).
$$
Here the multiplication is the ring product. The image of each primitive in §2 over $F$ is exactly the generic class of its underlying module, since the generic representation forgets the flag.

If an element from $K_2(B)$ equals a constant plus $\sum_i [f_i]\cdot [u_i]$ in $K_2(F)$ with $u_i\in k^\times$, its residues throughout $\operatorname{Spec}B$ vanish. The [local product formula](TRANSLATE-BOUND.md#2-local-and-curve-facts) gives
$$
                    \sum_i \operatorname{div}_B(f_i)\otimes [u_i]=0 .
$$
But $F^\times/k^\times\to\operatorname{Div}(B)$ is injective since only one point is missing. Tensor over the rationals. The product sum therefore comes from $K_2(k)$ as well. This proves injectivity on (7), with no assumption that $K_2(k)$ vanishes. ∎

## 5. From constancy to a single matrix

The exact sequence (4) now exhibits $H_2(Y)$ as an extension of (6) by (7). The map to a vertex induces an isomorphism on each of them by §§3–4. This proves (2). The proof works with **any** retained vertex by starting the periodic flag there. Thus it includes faces requiring a change of initial lattice.

Here is the chain consequence. Suppose $A\in C_{a,2}(r)$, $a>0$, with $d_2 A=0$ and $d_1 A$ a second boundary. Then
$$
                 T A=d_1 H+d_2 L,\qquad d_2H=0,                         \tag{8}
$$
with $H,L$ in bidegrees $(a+1,2),(a,3)$ in rank $8r$. Indeed the column homology class of $T A$ is a first cycle on the simplex of repeated types. The given primitive for $d_1 A$ repeats into that subcomplex as well. Contract the constant system of §1 and lift its preimage to a column cycle $H$. The remaining difference is a column boundary, giving $L$. This uses the entire second building in the larger rank. Likewise with factors exchanged.

Suppose $c\in C_{2,2}(r)$ is separately a first and a second boundary and bounds in the total complex. By [TWO-PUNCTURES (2)](TWO-PUNCTURES.md#2-discarding-degrees-zero-and-one-in-both-directions) write
$$
                  c=d_1 A+d_2 B',\qquad d_2 A=d_1 B'=0 .
$$
Then $d_1 A$ is a second boundary, and $d_2 B'$ a first boundary. Apply (8) and its exchange. This gives
$$
                   T c=d_1d_2 L_1+d_2d_1 L_2=d_1d_2(L_1-L_2).
$$
In the elliptic case one may use $B'=-\tau A$ and $L_1+\tau L_1$ as the solution. The plus sign uses anticommutation.

Conversely if $T c=d_1d_2 L$ then it bounds in the total complex by $d_2 L$. For a middle component as in [TWO-PUNCTURES §3](TWO-PUNCTURES.md#3-comparing-the-same-class-at-two-places) arising from a primitive, this forces the primitive to be constant over $F$. Indeed the repeated map comes from the repeated block homomorphism by equivariance. The stable generic image of its averaged axis representative is eight times the original primitive by the direct-sum action on primitives. Use [orbit detection](FIRST-ORBIT.md#2-a-detection-lemma-for-actions) for the group of the larger rank, where the simplex stabilizer condition holds by gluing at both places. No injectivity of repetition on arbitrary orbit homology is assumed.

This proves (1), since $K_4(k)_{\mathbb Q}=0$ in the elliptic application. The same test with $r=6$ works for any pointed curve over any algebraically closed $k$ in degree four and weight two **modulo constants**, taking pure lifts on the axes. Equation (1) is applied to their comparison component as in TWO-PUNCTURES (4). In particular all closed inputs of that specified form are covered if the column membership can be established. The argument does not bound the number of columns needed.

## 6. Higher degrees

Take a separately exact $c\in C_{a,b}(r)$, $a,b\ge2$ and $n=a+b\ge5$. If $c$ bounds then $T c$ has a total filling **supported only on bidegrees with both indices at least three**.

First take the filling in the truncated complex of [TWO-PUNCTURES §2](TWO-PUNCTURES.md#2-discarding-degrees-zero-and-one-in-both-directions). Its $(n-1,2)$ term $A$ is a second cycle. By the boundary equation $d_1 A$ is a second boundary since the term of $c$ at $(n-2,2)$ is zero or a second boundary. Apply (8) and subtract $d(H+L)$ from the repeated filling. This removes $T A$ and affects only one other bidegree, $(n-2,3)$. Repeat this operation in the exchanged directions on the original $(2,n-1)$ term using the same repetition. The second correction affects only that term and $(3,n-2)$, so neither low term is reintroduced. This proves the assertion. When $n=5$ just $(3,3)$ remains, with one partial boundary prescribed and the other zero.

Consequently the following test is equivalent to rational Beilinson–Soulé vanishing over fields. Use the same input tuples, ranks and middle components as in [TWO-PUNCTURES §5](TWO-PUNCTURES.md#5-all-weights-and-all-fields).

- For $n=4$ ask for $T c$ to be a double boundary.
- For $n\ge5$ ask for $T c$ to bound by total degree $n+1$ chains supported on indices at least three in each direction.

Full vanishing makes each $c$ bound before repetition. Separate exactness is automatic from the comparison, so the two assertions follow. Conversely at a first failure the same proof of detection after repetition as in §5 rules out either kind of filling. This argument also applies with the pure inputs at $r=n+2$. The group comparison at a first failure is what justifies this direction, since general cycles could die upon repetition.

## 7. Exact finite tests and limits

A column in (1) is computed from an ordered tetrahedron $u$ at the first place and $v$ at the second. Delete the $i$th vertex of $u$ and the $j$th vertex of $v$ with coefficient $(-1)^{3+i+j}$, using indices starting at zero. Pass to simultaneous orbits and combine. All such columns have both partial boundaries zero. A finite linear combination with all its exterior rows checked would certify the desired equality for that input. There is no bound here on the number of such columns or an assertion that the repeated triangles in the target can be paired individually.

Run the [double-boundary replay](double_boundaries.py) using the [B9 and B10 checks](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/1aa60664a9dd99078fa2f1bb538bee7e8dc2e2ff/verification/check_relative_image.py).

    python3 -IB roadmap/double_boundaries.py --engine ../Riemann-Encabulator-2

The script checks simplex contraction on the repeated types, then uses the two abstract summands and the product of simplices from [TWO-PUNCTURES §6](TWO-PUNCTURES.md#6-why-separate-exactness-and-the-sign-do-not-suffice). This time keep both exchange signs. The 25 tetrahedron pairs give 16 terms per column. Among 102 triangle-pair coordinates the required cycle space has dimension 18 and these columns cover 16. The summand with $g_3,g_2$ already has a total filling, but $g_3$ carries an extra column homology class at first degree three. Add one formal $(3,3)$ generator with partial boundaries $g_2,g_3$ in that order. This removes the row obstruction, gives coverage 17 and leaves precisely the abstract nonboundary of the other summand. Both checks reject dropping a triangle pair. These tests illustrate why the coefficient calculation is needed and why it still leaves genuine column membership to prove.
