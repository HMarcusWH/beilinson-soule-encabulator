# Fixing two vertex types and reducing to rectangles

26 December 2026 · Research proof for review · [Double boundaries](DOUBLE-BOUNDARIES.md) · [Two punctures](TWO-PUNCTURES.md) · [Replay](anchor_pairs.py)

Take the degree-four comparison $c\in C_{2,2}(6)$ of [TWO-PUNCTURES §§3–4](TWO-PUNCTURES.md#3-comparing-the-same-class-at-two-places) for a pure weight-two primitive on a curve, including the projected elliptic inputs. Use $\partial_1,\partial_2$ for the ordinary simplicial differentials on the two factors. Each includes the alternating face signs, so they commute. The sign of $\partial_1\partial_2$ on tetrahedron pairs is opposite to that of $d_1d_2$. Absorb this sign in the unknown. Write $T_m$ for $m$-fold direct sum on both buildings.

**Results.** In rank 48 it suffices to use tetrahedra with types in $\{0,8,16,24,32,40\}$ containing zero, at both places. These give 100 pairs of type patterns. There are still infinitely many geometric choices. Independently of vanishing, one can match all terms except those containing type zero at **both** places.

Compute this initial match in rank six, with arbitrary choices as in §3. Let $R$ be the remainder. The primitive is constant if and only if $T_{96} R$ is a linear combination of the rectangles in §4 in rank 576. Each rectangle uses four pairs of tetrahedra and has at most 36 surviving triangle pairs. No cycle condition on the coefficients, further change of the initial match or choice of excluded primes is required. This is a more restricted matrix problem at a larger rank. Membership for arbitrary inputs remains open.

## 1. Restricting the building

Let $S$ be a subset of at least four vertex types in a reduced general linear building over the local field of the curve. Write $X^S$ for the full subcomplex on those types.

**Low homology.** $X^S$ is acyclic through degree two, with reduced homology in degree zero. Here is a deletion proof. In a spherical building of subspaces the restriction to any $d$ types has reduced homology zero below $d-1$. Prove this by induction on the vector-space dimension and successive deletion of unwanted types, starting with [Solomon–Tits](OPPOSITE-PANELS.md#1-one-missing-type). At a deleted vertex the remaining link is a join of restricted spherical buildings in that subspace and its quotient. By induction and the augmented join formula it has zero reduced homology below one less than the number of types remaining after the deletion. An empty set of types contributes the empty complex in degree $-1$. The relative complex for one deletion is a direct sum of shifted augmented link complexes since no simplex has two vertices of the deleted type. The exact sequence proves the induction. In the affine building start with contractibility. Each vertex link is spherical, so the same deletion argument gives the assertion.

**Fixed points.** If a type-preserving linear transformation fixes any vertex, its fixed subcomplex in $X^S$ is nonempty and connected. In the full building the fixed set is convex. Every fixed simplex extends to a fixed chamber, by refining the invariant flag at a vertex. The residue field is algebraically closed. At a fixed vertex the invariant full flags are connected by changing one space at a time. Indeed flags with a given initial line are connected by induction in the quotient. For two different invariant lines use flags through their common invariant plane and the same flag above that plane. Passing along fixed edges therefore connects any two fixed chambers by a gallery of fixed chambers. Adjacent chambers retain at least one common vertex of $S$. This proves the claim.

## 2. Why the six types suffice

In rank 48 put $S=\{0,8,16,24,32,40\}$. The comparison of column homology in [DOUBLE-BOUNDARIES §1](DOUBLE-BOUNDARIES.md#1-the-coefficient-calculation-needed-for-1) remains valid if the entire second building is replaced by $X_P^S$.

Indeed for each first simplex stabilizer $J$ there, the [low-degree sequence](DOUBLE-BOUNDARIES.md#3-the-stabilizer-term-in-degree-one) still holds. The other filtration calculates $H_i(J)$ in degrees through two by §1. The vertex and edge term $L_J$ maps isomorphically to its full version. For clarity, this term has generators the individual group elements fixing some vertex, with conjugacy, identification along fixed edges, and additivity on each vertex stabilizer. The first two sets of relations give the same identifications by fixed-point connectedness. For additivity it also suffices to repeat the proof of (5) there. Unipotents are killed in the upper triangular split lattice calculation at a vertex of any prescribed type, since one can choose the relative scales with arbitrarily large gaps and adjust a single scale to reach that type. Scalar relations use a common split lattice, also available in every type. The eigenprojector inverse is unchanged.

Likewise the group image is unchanged. The generators killed in [DOUBLE-BOUNDARIES §4](DOUBLE-BOUNDARIES.md#4-the-group-image-in-degree-two) are products of scalar actions or actions of a constant general linear group on four identical lines. For the latter, use the spare complement to adjust one lattice scale to get a vertex of $S$. For the former, all split scales work. The lower bound on the image follows by mapping to the full quotient. Comparing the exact sequences gives the asserted isomorphism on $H_2$. This uses every vertex of a retained **type**, without restricting bundle classes.

Consequently [the proof of the double-boundary criterion](DOUBLE-BOUNDARIES.md#5-from-constancy-to-a-single-matrix) can use only types of $S$ on both sides. The initial repeated chains and their separate primitives already use these types. The contraction in the first factor and the column fillings in (8) can now be performed within the restriction. Use the exchanged statement for the other correction.

Finally any tetrahedron omitting zero extends to a four-simplex by adjoining one vertex of type zero. Indeed complete the actual simplex in an apartment. The boundary of its boundary expresses the original tetrahedron boundary as a sum of boundaries of tetrahedra containing zero. Do this before taking orbits, independently in both directions. Thus the primitive is constant if and only if
$$
                       T_8 c=\partial_1\partial_2 M                 \tag{1}
$$
using just these pairs. The number of type patterns is $\binom53^2=100$. The reverse direction follows directly by [generic detection](DOUBLE-BOUNDARIES.md#5-from-constancy-to-a-single-matrix).

## 3. Matching seven face positions

Carry out the following operations first in rank six. A marked tetrahedron here means one containing type zero. Let $p_i$ delete its zero vertex in direction $i$ and $q_i$ be the sum of the three other signed faces. Deletion of zero has positive sign since zero comes first. The column of a marked pair has four parts
$$
          p_1p_2,\qquad q_1p_2,\qquad p_1q_2,\qquad q_1q_2 .
$$
They have respectively $1,3,3,9$ face positions and lie on disjoint row sets, according to presence of zero. Write $c_{00},c_{10},c_{01},c_{11}$ in this order.

Choose $U$ on marked tetrahedra times triangles omitting zero, and $V$ in the exchanged shapes, with
$$
       \partial_1 U=c_{00}+c_{10},\qquad
       \partial_2 V=c_{00}+c_{01}.                                 \tag{2}
$$
They exist by separate exactness. Take any separate primitives from the comparison, project away triangles containing zero in the untouched factor and use the coning step of §2 on the tetrahedra. In particular $p_1 U=p_2 V=c_{00}$.

There is always a marked pair chain $B$ with
$$
                             p_2 B=U,\qquad p_1 B=V.                  \tag{3}
$$
Fix an actual representative of a triangle pair omitting both zero vertices. Let $A_1,A_2$ be the two nonempty sets of choices for adding zero, and $H$ its stabilizer in the acting matrix group. The orbit labels above this pair are $H\backslash A_i$ for single choices and $H\backslash(A_1\times A_2)$ for simultaneous choices. Every combination of single choices is possible. With reference choices $a_*,b_*$, take all the coefficients of $U$ on pairs $(a,b_*)$ and of $V$ on pairs $(a_*,b)$ using arbitrary representatives. Subtract their common total at $(a_*,b_*)$. This gives (3) on each base orbit, including those with total zero.

Put
$$
                         R=c-\partial_1\partial_2 B .                 \tag{4}
$$
Only the $11$ rows remain. The chain $R$ is a cycle in each direction and still a boundary in each separately. The construction required no solution of (1). In particular $R=0$ suffices for constancy of the primitive, by (4) and detection.

## 4. Rectangles and the last nine positions

In rank $576$ use types $0,96,192,288,384,480$. Take any actual pair of triangles omitting zero with these types. For a first completion $a$ and second completion $b$ write $[a,b]$ for the orbit of the marked tetrahedron pair over them. A rectangle column is
$$
     q_1q_2\big([a,b]-[a',b]-[a,b']+[a',b']\big).                     \tag{5}
$$
All four choices must use the **same actual pair of triangles**. This column equals the full $\partial_1\partial_2$ of the indicated chain, by cancellation of the two margins. It has at most $4\cdot9$ terms.

**Zero margins.** In any of these ranks every marked pair chain with $p_1=p_2=0$ is a sum of rectangle chains before taking boundaries. Work over one base orbit with $H,A_i$ as above. Modulo these rectangles one has
$$
             [a,b]=[a,b_*]+[a_*,b]-[a_*,b_*].
$$
The first term depends only on the $H$-orbit of $a$. In fact $[ha,b_*]-[a,b_*]$ is unchanged on replacing $b_*$ by any $b$. Choose $b$ fixed by $h$. Such a choice exists because the refinements of a given lattice gap are subspaces of a fixed dimension prescribed by the type, and the linear action on the gap has an invariant subspace of that dimension over the algebraically closed residue field. The lattice representatives are preserved by determinant valuation zero. Now the difference is zero by simultaneous identification. The same holds for the second term with directions exchanged. Hence zero margins give zero modulo rectangle chains. This proof avoids assuming that an arbitrary kernel commutes with group coinvariants.

**Independence of the two separate primitives.** In rank 48 write the six labels as $8i$, $0\le i\le5$. There is an operation $s_2$ on chains whose second triangle omits zero. Repeat both factors twelve times, then insert type zero into the second triangle. The insertion can be chosen to commute with all face operations on the first factor, even after orbit identifications.

Indeed if the triangle labels divided by eight are $i<j<l$ with $i>0$, the gap from $l$ to $i$ cyclically has length $d=6-l+i$ in these units. The required intermediate position is $m=6-l$ steps above $l$. The actual gap is a vector space of dimension $8d$ using the higher lattice at $i$ after one period. The repeated gap has twelve ordered copies. Take the whole first $12m/d$ copies and zero on the others, using $2\le d\le4$. This has dimension $96m$ and the desired intermediate type. The construction is invariant under every simultaneous isomorphism repeated on the copies. Thus
$$
           p_2 s_2=T_{12},\qquad \partial_1s_2=s_2\partial_1
$$
on the indicated shapes. Construct $s_1$ by exchange.

**Theorem.** For any choices in (2)–(4), the primitive is constant if and only if $T_{96}R$ is a finite rational combination of (5).

Suppose the primitive is constant and take $M$ in (1). Put $D=M-T_8B$. Then $\partial_1\partial_2 D=T_8R$ is supported only on the $11$ rows. Thus
$$
              \partial_1 p_2 D=\partial_2 p_1 D=p_1p_2 D=0
$$
by projecting to rows missing zero in at least one direction. Now
$$
               D'=T_{12}D-s_2(p_2D)-s_1(p_1D)
$$
has both margins zero. For example $p_2$ kills the last term by $p_2p_1D=0$ and commutation with $s_1$ in the other factor. Both subtracted terms have zero double boundary by the displayed partial cycle equations. So $\partial_1\partial_2 D'=T_{96}R$ and the zero-margin result applies. Conversely any such expression supplies a double boundary for $T_{96}c$ by (4). Generic detection as in [DOUBLE-BOUNDARIES §5](DOUBLE-BOUNDARIES.md#5-from-constancy-to-a-single-matrix) multiplies the same primitive by 96 and gives the result.

This is why the choice of a separate primitive is free. The argument does not assert that a change of separate primitive vanishes in the rectangle quotient without the extra repetition.

## 5. Checks and open step

Run the [finite replay](anchor_pairs.py) with the [B9 and B10 checks](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/1aa60664a9dd99078fa2f1bb538bee7e8dc2e2ff/verification/check_relative_image.py).

    python3 -IB roadmap/anchor_pairs.py --engine ../Riemann-Encabulator-2

The script checks all ten gaps in §4. In a separate finite simplicial model each side is the join of a four-simplex with two vertices of type zero. Take orbits by **simultaneously** exchanging the two extra vertices on both sides. There are 200 marked pair columns in 500 coordinates. Their full rank is 136, and their rank off the 200 rows with both marks is 100. B9 checks that the 100 rectangle columns cover the 36-dimensional remaining cycle space in this model. B10 tests joint cancellation of the outside rows and rejects removal of a coefficient. B9 rejects a deleted triangle pair. These checks do not assume the fixed-subspace argument for the model involution.

The open issue is (5) for arbitrary geometric $R$ from (4). The finite simplicial model has no general bundle stabilizers. In a geometric search the two completions must be identified simultaneously, retaining distinct simultaneous orbits even when their two single labels agree.
