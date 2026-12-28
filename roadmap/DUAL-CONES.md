# Using both planes of an elliptic quadruple

27 December 2026 · Research proof for review · [Equation (10)](PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation) · [Height argument](ELLIPTIC-HEIGHT.md) · [Local generation](DETERMINANT-LINKS.md)

## 1. The new test

Use the prescribed pure weight-two input in degree four over $E/\overline{\mathbb Q}$ with origin $O$. Take the [odd representative and Gale sign](STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling). Retain a quadruple on the signed part only when **all three** conditions hold.

1. Its six minor labels generate $k(E)$ over $k$.
2. At least one minor has pole order at least five at $O$.
3. Neither the generic row plane nor the kernel plane contains a nonzero constant vector in $k^4$.

Write $\sigma$ for projection onto these oriented orbits. The tests are independent of frame and slot units. They commute with curve inversion $\iota$ and complementation $*$, since complementation exchanges the two planes and permutes the labels. They are effective by the [field and cone tests](PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation).

**Theorem.** For these prescribed inputs vanishing of the given class is equivalent to
$$
          \sigma(v_-)=\sigma(dD U),\qquad *U=U,\qquad \iota U=-U,
                \qquad U\in P_{3,6}.                                \tag{1}
$$
Projection applies to **every** term of the full equation. In particular every exterior row satisfying these tests counts. We give the sufficiency proof below. Necessity follows from the unprojected equation. This is a smaller test for an individual class. **Open.** We have not proved that (1) is always solvable.

Subtract from $W$ the projections $D U$ for a solution of (1) and $D U_+$ for the known mixed filling of $v_+$. Continue to denote the remaining chain by $W$. Its boundary $z$ is odd for $\iota$ and anti-invariant for $*$, with $\Gamma z=0$. The quantity $r(W)=R_4 c\Gamma W$ of [the height argument](ELLIPTIC-HEIGHT.md#1-what-must-be-preserved) is unchanged and is a deletion boundary. We will make further subtractions leaving this quantity unchanged until that argument applies.

## 2. Isolating the one-sided cones

Call a nonconstant tuple a cone term if its row plane contains a nonzero constant vector. Write $h$ for the [intrinsic cone](PAIRED-STARS.md#1-a-cone-specific-to-each-tuple), which may itself be zero. Split
$$
                         z=a-*a+b+r .
$$
Here $r$ consists of the low terms and terms over polynomial subrings, including constants, using the [elliptic field alternative](PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation). Among the other terms $b$ has a cone on both sides, and $a$ consists of those with a cone only on the row side, with their actual coefficients. All subsums are odd for $\iota$.

For a term of $a$ write the minor bivector as $u\wedge w$ with $0\ne u\in k^4$. The $k$-span $H$ of its labels has dimension three. Indeed, after a constant coordinate change taking $u$ to the first coordinate vector the other three coordinates of $w$ span $H$. A dependence among them is exactly a constant vector in the kernel plane. In particular both-sided terms have span at most two. We use this change only to compute a dimension.

For $u_i\ne0$, the star at $i$ spans $H$, by $u_i p_{jk}=u_j p_{ik}-u_k p_{ij}$. For $u_i=0$ the cone vertex is at $i$ and the star consists of units, hence is zero. Every triangle of the original labels spans at most two dimensions by the same relation on three indices. These triangles give the stars of the complementary tuple. Thus the nonzero stars of $a$ have span three, generate the full field and have maximum pole order above four. None can cancel against stars of $*a$, $b$ or $r$. It follows that
$$
                 \Gamma a=0,\qquad T=da,\qquad\Gamma T=0 .
$$
The cone identity and oddness give $a=dh(a)+h(T)$, since constant errors vanish. Also $\Gamma h(a)=0$. Consequently
$$
                   C=*h(a)\in P_{3,5},\qquad dC=0 .                 \tag{2}
$$

## 3. A filling in rank three

We prove that (2) bounds by deletion. Each nonzero summand has four constant columns in general position and one column $w$ whose coordinates are a basis of $H$. Indeed in the complementary tuple the four triple minors omitting the new cone slot are units. Use three of those four columns as frame, so the fourth is constant too. The six other minors are the old labels up to factors in $k^\times$. The three coordinates of the variable column therefore span $H$. Every face retaining $w$ has three constant basis vectors, and its minors still span $H$. Faces omitting $w$ are constant and vanish in the odd sum. We may work separately for each $H$, grouping with $\iota H$ when taking the odd part.

**Case $1\notin H$.** Use one basis of $H$ to make $w$ identical throughout the summand. In a face retaining $w$, the sole unit triple omits it. Any face identification must match the two variable columns and is constant since it matches three constant basis lines. A constant change of frame fixing the line of $w$ is scalar, since the multiplier is a unit of $A$ and the three coordinates are independent over $k$. Thus these face cancellations still hold with the fixed $w$ before quotienting by frame.

Cone by one general constant point in the projective plane. To check admissibility, avoid all old constant lines and the projective image of $w$ on the affine curve. With $w$ and any one old constant point the new determinant is a general member of a linear system without affine base points by fibrewise independence. It has simple zeros by separability. Avoid the finitely many old determinant zeros for all new triples. At any remaining point, two new triples sharing a pair could vanish together only if the new point coincided with an old point or the three old points were collinear. This proves admissibility. In the boundary of the cone, the old faces retaining $w$ cancel and those omitting it give constants. Apply the odd projector to remove these constants.

**Case $1\in H$.** Normalize $w=(f,g,1)$ for a basis $(f,g,1)$ of $H$. In the affine plane call a line of the form $(p_1,p_2,1)$ a finite point and a constant line of the form $(a,b,0)$ a direction. Use the complex $X$ of all such vertices, $p_i\in A$, with the ordinary rank-three tests. Use the discrete affine group
$$
                    B=A^2\rtimes\mathrm{GL}_2(k).
$$
It acts by translations and constant linear changes. The above five-tuples belong to $X$. We claim that their odd sum is already a cycle in $C_*(X)_B$.

In a face with $w$ the unit triple of constant points may now have competition. A triple containing $w$ and two constants is a unit exactly when the two constants are directions. Indeed the determinant is a constant linear form on $(f,g,1)$, and only the last coordinate can give a constant. There are at most two directions among three independent constants. If the variable slot is matched, the frame change is constant. Its last coordinate on $w$ is constant, so it preserves the line at infinity and gives a member of $B$ projectively. If the variable slot changes, there must be two unit triples. The two directions are their common entries, and the two other entries are $w$ and a finite constant $t$. In affine coordinates the reflection
$$
                            p\longmapsto w+t-p
$$
interchanges these entries and fixes both directions as projective lines. It belongs to $B$ and realizes exactly that transposition, including its orientation sign. Composing with it reduces to the previous case. Thus all face identifications and odd stabilizer relations lift. Faces omitting $w$ are constant. To avoid any dependence on the chosen bases of $H$, take the odd projection after lifting the sum. This proves the claim.

For an exact check run `python3 -IB roadmap/determinant_links.py`. The [reflection test](determinant_links.py) uses $w=(y,xy,1)$ on $y^2=x^3+17$, the two coordinate directions and the finite constants $(2,3),(-1,4),(4,7)$. It checks all triples, the span on the faces and the three possible affine swaps with two unit triples each.

We show
$$
                         H_4(C_*(X)_B)^-=0                           \tag{3}
$$
for the curve-inversion sign. First $X$ is augmented acyclic. Use a general new finite point with arbitrary values and first jets at each individual affine point, by allowing sufficiently large poles. Coincidence with an old finite point costs two conditions. A new triple with two directions has unit determinant. Otherwise the determinant imposes one nontrivial affine linear condition on the value, and a double zero costs a second condition on the jet. For two incident new determinants the two lines through the shared old vertex are distinct outside the finitely many old determinant zeros. Their intersection is empty in the affine plane or a single point. At the exceptional points avoid all the new zeros. These are the required simultaneous conditions.

Thus $H_4^B(X)=H_4(B)$, whose odd part is zero. The additive radical contributes no higher rows by [doubling](PROJECTIVE-SYMBOLS.md#2-why-passage-to-lines-still-detects-the-primitive), and the quotient is constant. Let $S$ contain the vertices, edges and unit triangles. The stabilizers off $S$ are finite by the [relative stabilizer calculation](STAR-KERNEL.md#1-complementary-minors-and-the-full-kernel), since $B$ embeds in the projective frame group. We need $H_3^B(S)^-=0$.

For a simplex of $S$ with a finite point, translate it to the origin. If any remaining finite point has nonconstant difference from the first, the two coordinates of that difference are independent over $k$. Otherwise they are multiples of a common function, which is a unit by fibrewise distinctness. In the independent case the ordered stabilizer is trivial, hence the setwise stabilizer finite. In the other case with all differences constant the orbit has a constant representative and its stabilizer is constant, including the permutations, since every translating vector carrying a finite constant to another is constant. For simplices of directions alone the whole translation subgroup is present, but its positive homology contributes nothing by the central scalar in the linear stabilizer, also with the orientation sign. Thus every positive stabilizer row for $S$ has zero odd part. The dimension is at most two, proving the required vanishing by the equivariant cellular spectral sequence.

The long exact sequence now gives zero odd part in $H_4^B(X,S)$. Relative equivariant homology here equals relative orbit homology by finiteness of the remaining stabilizers. Removing $S$ on orbit chains does not affect degree four since $\dim S\le2$. This proves (3). Map the resulting filling back to $P_3$.

**Conclusion of the two cases.** Write $C=dQ$. Then $h(a)=D(*Q)$ by duality. Hence $dh(a)$ is mixed, and so is its complement by $*dD=-dD*$. Subtract their signed mixed lift from $W$. Its new boundary is
$$
                        (1-*)h(T)+b+r .                             \tag{4}
$$

## 4. Repairing the triangle terms

In (4) the terms of $T$ of height at most four or over polynomial models stay in those families after $h$ and $*$, since new labels are units. Write $T'$ for the remaining sum. Every triple in it has labels spanning a space $L$ of dimension two by §2. This space cannot contain a nonzero constant, for then all three labels would be polynomials in a single function. Each two labels span $L$ by disjointness and nonconstancy. Thus each surviving pair in $\Gamma T'$ determines $L$, has height above four and generates the full field. The other terms of $\Gamma T$ cannot contribute. We get $\Gamma T'=0$ even separately for each $L$, and
$$
                         d(*h(T'))=0.
$$
Here $*h(T')$ is again rank two. Its summands have three constant lines and one variable column $w$ with coordinates a basis of $L$, by the same complementary-minor argument as in §3. Choose that basis once per $L$. In each face retaining $w$ exactly one minor is a unit. Thus $w$ is distinguished. Matching the two constant basis lines and $w$ forces a scalar change of frame as before. Cone the sum for $L$ by one general constant line. Determinants with $w$ belong to the base-point-free pencil $L$ on the affine curve. Generic choices give simple zeros, and distinct members have no common zeros. After taking the odd part the constant errors disappear. This gives
$$
                    dW_L=*h(T'),\qquad R_4 c\Gamma W_L=0,           \tag{5}
$$
where $W_L$ denotes the sum of these cones with the odd projection. For the second assertion, stars at a constant line repeat units. At the variable column the four labels are in $L$. On the divisor of any one, the other three are proportional by constants throughout that divisor. The resulting array with the prepended unit is zero by repetition. The unit itself has empty divisor.

Add $W_L$ to $W$ to cancel the negative complementary term of (4). The remaining boundary consists only of low terms, polynomial terms, $b$ and direct cone terms $h(T')$. The latter have a constant row vector given by their apex determinants. By (5) and the preceding mixed subtractions, $r(W)$ is still the original deletion boundary. Apply [the height theorem](ELLIPTIC-HEIGHT.md#5-descending-and-combining-the-three-families). This proves sufficiency of (1). By [stable duality](STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling), enumeration of the full signed mixed system terminates on inputs for which (1) has a certificate.

## 5. What is still required

The test keeps rows of arbitrarily high order with no constant vector on either side. [Strict elliptic descent](STRICT-GRIDS.md) removes one order under additional open conditions starting at six. [Iterating the descent](ITERATED-GRIDS.md) brings the prescribed target down to five while keeping the full exterior test. For instance the [order-five pivot calculation](DETERMINANT-LINKS.md#5-exact-example-at-the-first-remaining-order) uses such rows. The [earlier signed replay](PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation) also survives. Its rank-four lower bound on the span excludes a cone in either plane. In that replay the target was constructed with a filling.

For a suitable preparation, [the signed comparison](FIVE-SIX-GRIDS.md) permits testing only heights five and six with height-six moves. The [local generation result](DETERMINANT-LINKS.md) proves simultaneous generation on every preassigned finite set of determinant labels of a prescribed input. It applies to the actual simultaneous cycle **before** projecting by $\sigma$. One may then project the equality. The projected residual need not itself be a simultaneous cycle. Full closure would require a single finite filling for (1) with all exterior coefficients zero. Nor would the degree-four elliptic case alone settle the [universal test](FIRST-ORBIT.md#4-a-universal-test).
