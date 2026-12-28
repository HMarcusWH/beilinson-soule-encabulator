# Reducing the number of highest minors at order five

28 December 2026 · Research proof for review · [Order-six kernel](GRID-BLOCKS.md) · [One-label test](FIVE-SYMBOLS.md) · [Exact check](grid_blocks.py)

Use the [signed elliptic preparation](FIVE-SIX-GRIDS.md#2-preparation-and-equivalence) in degree four with the [generality choice](GRID-BLOCKS.md#7-use-on-prescribed-classes). Work over the extension of $\overline{\mathbb Q}$ with rational chains. The height is the largest pole order of the minors. A top is a minor attaining order five.

**Result.** By subtracting actual mixed boundaries of height five one can leave only quadruples with **at most two** tops. This works for any simultaneous cycle of height at most five whose height-five terms are general at their planes. It respects both signs. The procedure below keeps all new rows, including those of lower height. The prepared target satisfies this generality condition. Indeed the starting rows can be taken above six, and [the face theorem](ITERATED-GRIDS.md#2-a-face-that-loses-height) applies at a drop to five. If the second face retains five it just forgets a factor in a top chart, with total size at most five.

## 1. Which extra grids exist

Use [the orthogonal chart](STRICT-GRIDS.md#1-the-extension-spaces) at a general monic $f$ of order five, writing $X=Y+f C$. The factor space has dimension five. We use two facts.

**Ordinary sizes.** For $p+q\le5$ the general independent data at fixed $C$ have the affine conditions and the stated exact orders of [strict descent §2](STRICT-GRIDS.md#2-why-the-affine-tests-are-generically-possible). Here are the checks for lowering its cutoff. The square block size $j$ is at most two. The eigenline estimate $5-j-1$ is at least two. At a pivot zero, after pairing that point with one other, the three remaining diagonal values of multiplicity at most two allow one more unequal pair. The matching proof for leading coefficients and dominance of the first coefficient uses $2\min(p,q)\le5$. The argument for fixed $C$ and simple disjoint branches is then unchanged. Generality in another highest chart follows from [the dimension count](ITERATED-GRIDS.md#1-measuring-generality-at-infinity) for $p+q\le5$. In particular highest labels are distinct.

**One dependence.** For $p=q=3$, suppose $C$ has at least two nonzero rows. Take general independent $u_1,u_2,u_3$ and three general $v_j$ in their **two-dimensional** orthogonal complement. Then the grid is admissible. Every mixed face of height five is general at its plane. There is also the transposed assertion with at least two nonzero columns and a dependence on the first side.

Here are details since this is outside the independent range. Use actual columns before slot scalings. Each single replacement has the ordinary general data, by projection of the two lists. In particular at the zeros of $f$ all single replacements are nonzero. The formulas for minors give a projective Plücker vector of sections through order five with no common zero. At an affine point off $Z_f$ use the pivot itself. At $O$ use its leading coefficient. This already defines a Grassmannian map, without assuming the remaining admissibility tests. The generic kernel plane contains precisely one constant line. In pivot coordinates a constant relation is a constant combination of the exterior columns with constant pivot coefficients. Its lower coefficients must vanish identically, equivalently the combination of the $v_j$ is zero by evaluation and the nonzero factors. The pivot coefficients are then forced. The complementary plane has no constant line by the independence of the $u_i$.

One can delete any exterior column and obtain general independent data of size $(3,2)$. We claim this too for deletion of a pivot slot with a nonzero row of $C$. Exchange it with an exterior slot in a nonzero position of that row. The new pivot $g$ is a general single replacement of order five with simple zeros. We check the dimension argument for changing charts in this case.

- The leading planes in the two charts determine each other. At fixed plane the transcendence degree of the map is
  $$
                          4+15+6-5=20 .
  $$
  The terms count the monic $f$, the first factors, the second factors and the common pointwise ambiguity. The map recovers all this data modulo that ambiguity.
- At $Z_g$ the new single replacements form pointwise matrices of rank one. Indeed the pivot has corank one by simplicity, and the whole list spans by the absence of common zeros. Factor these matrices, allowing some zero entries for now. Orthogonality follows by residues. The dimension of relations in each factor list is intrinsic by the constant-line calculation above. That calculation still applies since at each point **some** entry of each factor vector is nonzero and the lower lift is unique. Hence the two ranks remain three and two.
- The same count is an upper bound in this chart, including with zero entries. The independent first list and the second list spanning its perpendicular form an irreducible open in a vector bundle. The pointwise ambiguity is free and can be normalized on charts by a nonzero coordinate at each point. Attaining the bound forces generality, hence all individual entries are nonzero. Dropping the exchanged slot now forgets one of the three second factors. Any two are a general basis of the perpendicular. This proves the claim.

Thus at least five of the six deletions preserve height and give admissible general five-slot lists. Every triple and every two adjacent triples use at most four slots, so they occur together in such a list. All affine tests follow. Any mixed face retaining height five can first delete its omitted slot, which must be among the height-preserving deletions, then project in a retained chart. This proves its generality. For the transposed case use complementary minors.

## 2. Four or more tops

At infinity the tops are the basis pairs of the leading two-plane. With four or more there is no slot in every pair and none outside all pairs. In a top chart the two by two leading matrix therefore has no zero row or column. Append a zero row and column to it. Complete the old independent pair of row factors to three by a general vector perpendicular to both column factors. Append a general column factor in the span of the old two. These choices give exactly the general data of §1 with one dependence. Indeed forgetting the added factors is dominant on the old data and these are its general fibres.

In the resulting grid the new pivot slot belongs to every highest triple and the new exterior slot to none. Projecting the former and deleting the latter restores the original quadruple with positive sign. Any other mixed face keeps at most three tops. On the old four slots at most three basis pairs contain, or avoid, any given slot. Thus every such target term can be removed separately.

## 3. Three tops

A rank-two list on four slots with three basis pairs is either a triangle with a zero slot or its complement, a three-edge star. Indeed the nonzero slots are partitioned by proportionality, with all pairs between different parts present. At a triangle, the part of $d$ retaining all three labels deletes exactly the zero slot. No star contributes there. Thus for each fixed oriented triangle the coefficients of its extensions sum to zero. The triple has distinct labels, so its slot stabilizer is trivial. On stars apply the complementary argument to $D$. It suffices to realize differences at a fixed triangle without introducing any further three-top terms.

Order the triangle as two pivot columns and one exterior column. Fix actual representatives. Let $u_1,u_2$ be the row factors, $W=\langle u_1,u_2\rangle^\perp$ of dimension three, $l\in W$ the factor of the third column and $c$ its leading column, with both entries nonzero. Write $Q_l(v)$ for the quadruple with an extra column of factor $v\in W$ and zero leading column. The optional fourth slot is last. By the [normalization of free lines](GRID-BLOCKS.md#2-what-the-blocks-are) these extra lines are general over the fixed normalized triangle. We may choose a general scale for each. To connect two use one common intermediate vector general over all the old data, reducing to the case of two jointly general vectors $v,w$. Representatives of the fixed triangle can themselves be chosen general independently of the extra lines over its normalized orbit.

**A change within a plane.** For a general pair $l,v$ take columns with factors $l,v,v+l$ and leading columns $c,0,0$ padded by a zero last row. Append a general third row factor perpendicular to $l,v$. This is an instance of §1. To justify generality with the displayed sum, the scale of $v$ is free and general. In the plane of $l,v$ the line of $v+l$ is then a general third line. Its own scale is immaterial because its leading column is zero. Only projection of the added pivot and deletion of one of the last two columns retains three tops. The result there is
$$
                             Q_l(v)-Q_l(v+l).
$$

**A change across planes.** Put $l'=w-v$. Take the leading columns $c,c,0$ padded by a zero last row. Add a general third row factor in the span of $u_1,u_2$. Use the two lists of exterior factors
$$
                          (l,l',v),\qquad (l,l',w).
$$
Each is a general basis of $W$ since the change from $(v,w)$ to $(l',v)$ or $(l',w)$ is invertible. This is the transposed case of §1. Subtract the second grid from the first. All faces deleting the last column cancel identically. Among the others a face retaining at least three tops must project the added pivot and delete one of the first two exterior slots. Indeed those two slots are parallel at infinity, so deleting either old pivot leaves just two leading pairs. Projecting an old slot and keeping the last zero slot leaves at most two tops. With positions numbered from zero the resulting difference on three tops is
$$
                   Q_{l'}(v)-Q_{l'}(w)-Q_l(v)+Q_l(w).
$$
The first two terms are the within-plane change just proved, since $w=v+l'$. The pair $l',v$ is jointly general over the initial triangle data. Subtract that change and adjust the overall sign. This removes the prescribed difference in three grids.

Use complementary minors to treat a star, reversing the sign of $dD$. The additions leave only terms with at most two tops and preserve both outgoing equations. Projection to the two signs preserves the bound. The elimination is finite, and the [specialization argument](ITERATED-GRIDS.md#5-returning-to-the-original-input) applies to all its identities. No division by a determinant at a specialized zero is needed.

## 4. Replay and scope

Run

~~~sh
python3 -IB roadmap/grid_blocks.py --engine ../Riemann-Encabulator-2
~~~

The [script](grid_blocks.py) uses the vertical pair over $-2$ and the three points where $y=7x-19$ on $y^2=x^3+17$. The pivot is $(x+2)(y-7x+19)$. It interpolates lower lifts with the exact derivative weights, divides the actual minors and checks the affine conditions by good reduction. All counts use unnormalized signs.

- For the two by two leading matrices with rows $((1,0),(0,1))$, $((1,2),(3,0))$, $((1,2),(3,6))$ and $((1,2),(3,5))$, the top counts are respectively $4,5,5,6$. Each output has the four signed copies at that count, and 116 other rows with fewer than four tops.
- For the across-plane difference the numbers of rows with zero through three tops are $72,32,80,16$. After the within-plane subtraction they are $124,68,104,8$. The last eight are exactly the two requested quadruples with both signs.

The reduction stops at two because neither extension in §1 works with just one nonzero entry of $C$. [A separate test](FIVE-SYMBOLS.md) absorbs tied terms by a rank-two deletion calculation. It does not construct an individual order-five grid for a two-top row.
