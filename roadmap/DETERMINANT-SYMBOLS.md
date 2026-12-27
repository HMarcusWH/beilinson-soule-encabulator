# Two moves on functions for the all-weight problem

27 December 2026 · Research proof for review · [Universal input](FIRST-ORBIT.md#4-a-universal-test) · [Slope control](BOUNDED-BAR.md) · [Replay](determinant_symbols.py)

Let $C$ be a smooth connected projective curve over an algebraically closed field $k$ of any characteristic, $O\in C(k)$, $A=k[C-O]$, $G_s=\mathrm{GL}_s(A)$. Use rational coefficients. Fix $n\ge2q\ge4$, $m=n+1$ and $r=m+1$. We give an alternative to the [two ranks of flag equations](ADDITIVE-FLAGS.md). The columns below only use functions and their values at finite sets of points. Both the targets and the required columns can be bounded in pole order in terms of $n$ and the genus.

**Theorem.** From $x\in H_n(G_m)$ form the finite sum $z(x)$ of §2. Then
$$
 \operatorname{stab}(x)\in\operatorname{im}\big(H_n(G_n)\to H_n(\mathrm{GL}(A))\big)
 \quad\Longleftrightarrow\quad
                    z(x)\in \operatorname{im} R_m+\operatorname{im}\delta_{m+1}. \tag{1}
$$
This is equality in the free signed row space of §1, including every row outside the target. For the bounded choices of §4, the same equivalence holds with bounded moves.

Quantify over the [first-failure inputs](FIRST-ORBIT.md#4-a-universal-test), where $x$ stabilizes to a pure weight-$q$ primitive. Solvability for all of them is equivalent to rational Beilinson–Soulé vanishing over fields. Indeed full vanishing makes each such stable class zero by [localization](FIRST-ORBIT.md#3-sharp-size-and-stabilization). At a first failure the lower weights vanish and the generic primitive is nonconstant. The rank-$n$ exclusion in that same calculation contradicts the left side of (1). This includes all $n\ge 2q$ in each characteristic, using the weight-one base case there. **Open.** We have no proof of membership for every such input.

[The projective comparison](PROJECTIVE-SYMBOLS.md) permits further column scalings and a full-rank projection for the primitive test. The original vector comparison below keeps all its hypotheses.

## 1. Rows and moves

For $s\ge3$ use nonzero $f\in A$ with simple affine zeros, taken up to $k^\times$. Allow constants. At every zero $P$ take an ordered row of $s$ nonzero elements of $k$ up to a common scalar **at that point**. Write
$$
                  [f\,;\,a_1,\ldots,a_s]
$$
for the whole array with the same ordering at all points. The $a_i$ can be viewed as units modulo $f$. An odd simultaneous permutation of the columns negates the row. A negative stabilizer kills it, in particular the empty array for constant $f$. Call this rational signed space $W_s$. There are no independent column rescalings.

- **Deletion.** On $W_{s+1}$ let $\delta_{s+1}$ be alternating deletion of one column at every point simultaneously, keeping $f$.
- **Evaluation.** For $s+1$ nonzero functions $t_0,\ldots,t_s$ of $A$ with simple, pairwise disjoint affine zero sets, use the column
$$
              R_s(t)=\sum_{j=0}^s(-1)^j
                    [t_j\,;\, t_0,\ldots,\widehat t_j,\ldots,t_s].
$$
Here each retained entry is evaluated at all zeros of the omitted function. We write $\operatorname{im} R_s$ for the rational span. The identities $\delta_s\delta_{s+1}=0$ and $\delta_s R_s(t)=-\sum_j(-1)^jR_{s-1}(t_{\widehat j})$ follow by pairing the two orders of omission.

**Vector description.** Let $V_s$ be the simplicial complex on vectors of $A^s$ using the following rule on every subset of a simplex.

1. Up to size $s-1$ the vectors are independent in every affine fibre.
2. At size $s$ the determinant is nonzero with simple affine zeros.
3. At size $s+1$ the maximal minors have pairwise disjoint affine zero sets.

This complex is acyclic with augmentation. Cone a finite subcomplex with a new general vector. For (1) failure at any specified point has codimension at least two in the new vector. For (2) a double zero imposes two independent conditions on its first jet, since the other $s-1$ vectors are independent there. For (3) avoid the span of the old $s$ vectors at the finitely many zeros of their determinant. Indeed at such a point any $s-1$ of the old vectors span the same hyperplane. Away from the zeros, two vanishing minors with the new vector require two of its coordinates in the old basis to vanish, again codimension two. A finite space of sections with arbitrary first jets at each individual affine point suffices, by Riemann–Roch. Incidences of codimension two over a curve have proper projected closure. The argument works in arbitrary characteristic. The same choice works on any finite list of simplices.

The oriented $(s-1)$-chains of $V_s$ in $G_s$-coinvariants are $W_s$. Take the determinant and at each zero the kernel line of the matrix of columns. Its entries are nonzero by (1) of the vector rule. Every array arises by taking the first $s-1$ coordinate vectors and a last column with bottom entry $f$ and upper entries lifting $-a_i/a_s$ by the Chinese remainder theorem. Two such matrices $M,N$ with the same data differ by $NM^{-1}\in G_s$. Indeed $N\operatorname{adj}(M)$ vanishes at all zeros of the simple determinant and the determinant ratio is a unit.

The image of the next boundary is exactly $\operatorname{im} R_s$. Take the alternating maximal minors of the $s+1$ columns as a kernel vector. At a zero of one minor the remaining entries give precisely the kernel line of the corresponding face. Conversely a tuple $t$ in the evaluation rule is unimodular and $A^{s+1}/At$ is free by the determinant classification over a Dedekind domain. In a basis of this quotient the images of the coordinate vectors give the required configuration. At every affine point the relation has at most one zero entry, so any $s-1$ columns are independent. The signed minors recover $t$ up to a common unit.

Projection from one vector of an $s$-tuple to the quotient by that vector keeps its determinant up to a unit and deletes the corresponding kernel entry. The quotient is free. The same operation on a longer simplex respects the rules in rank $s-1$, by adjoining the chosen vector when testing independence and minors.

## 2. Sending group cycles to rows

Use a free acyclic simplicial model for $G_s$, for example the infinite join of copies of its left regular set, with vertices ordered by the copy index. Work on finitely many simplex orbits supporting a cycle and its faces. Assign vectors equivariantly to the vertices to get a simplicial map to $V_s$. There are only finitely many constraints up to translation. Within a simplex the colours are distinct, so each new vector is used only once. The general choices in §1 apply also after any of the finitely many required invertible changes of frame. In rank $m$ the images of the oriented $n$-simplices give $z(x)$ after summing and collecting in $W_m$.

One can also use free simplicial chains over a building as in §4. In either construction the map computes the ordinary edge projection from group homology to $H_n(C_*(V_m)_{G_m})$. Indeed the augmented chains of a free acyclic model are a free resolution. A partial equivariant chain map on a based subcomplex extends one generator at a time by acyclicity, and two augmentation-preserving choices are equivariantly chain homotopic by the same lifting argument. Thus changes of choices affect $z(x)$ only by evaluation columns. Section 3 explains why deleting columns handles the change after stabilization.

## 3. Detecting the full change of rank

Use the augmented equivariant double complex for $G_s$ on $V_s$, with simplex degree $p\ge-1$ and group degree $l\ge0$. It is acyclic in total by the augmentation of §1 and freeness of the group resolution. Take group homology first.

- At $p=-1$ we get $H_l(G_s)$.
- At $p=0$ we get $H_l(G_{s-1})$. The stabilizer of a vector maps onto $G_{s-1}$ with additive kernel, by splitting off the vector. In positive characteristic the kernel is locally finite. In characteristic zero a central scalar in the quotient acts on the kernel by multiplication by two, hence by $2^j$ on its rational homology in degree $j$. For $j>0$ the homology of the quotient with those coefficients vanishes, since a central element acts as the identity on group homology with its simultaneous action on coefficients. The split extension therefore gives the assertion. The augmentation is stabilization.
- At $1\le p\le s-2$ the entire column vanishes. The ordered tuples are transitive since their projective complement has trivial determinant and is free. Their pointwise stabilizer has the homology of $G_{s-p-1}$ by the same scalar argument. Permutations act trivially on that quotient and by their signs on orientations. Finite rational coinvariants give zero.
- At $(s-1,0)$ the second page is $B_s=W_s/\operatorname{im} R_s$ by §1.

There are no incoming higher differentials to this last position. Its first possible higher differential is $d_{s-1}$ to column zero. On the surviving subspace the next differential gives an isomorphism
$$
     d_s:\ker(d_{s-1}\mid B_s)
       \ \xrightarrow{\ \sim\ }\ H_{s-1}(G_s)/\operatorname{im} H_{s-1}(G_{s-1}).       \tag{2}
$$
Indeed the intermediate columns vanish, there is no other higher source for that cokernel, and the total homology is zero. Up to the overall totalization sign the inverse is the projection of §2. Explicitly, start with a group cycle in the augmentation column. Apply the equivariant comparison from the free resolution in increasing simplex degree. The successive horizontal boundaries are the images of the group boundaries, giving the staircase for (2) in reverse. Equivalently use the diagonal of the free simplicial resolution, sending the front face to vector chains and keeping the back face in the group resolution. Its boundary in the augmented double complex is the original cycle in column $-1$ and its top term is precisely the projected cycle.

To see the kernel introduced by the **next** rank, apply the same calculation at $s=m+1$. The image of $d_m$ from $B_{m+1}$ onto column zero is exactly
$$
                        \ker(H_{m-1}(G_m)\to H_{m-1}(G_{m+1})).
$$
There is no other possible higher source. Its image under the projection (2) at size $m$ is exactly $\delta_{m+1} B_{m+1}\subset B_m$. The following comparison checks this assertion, including the direction from a proposed deletion to a genuine kernel class.

From a vector simplex take the sum over its vertices with alternating signs. Mark that vertex, project the remaining vectors to the quotient by it, and keep the result in the summand indexed by that vertex. A single vertex gives the empty simplex there. Send the original empty simplex to zero. This map lowers simplex degree by one and anticommutes with the boundary, by deletion in the two orders. The target is the induced complex from the stabilizer of one vector acting on the augmented complex of the quotient. Use the same free group resolution restricted to this stabilizer. After Shapiro's identification the additive kernel acts trivially on the quotient chains, but a scalar may act nontrivially on them. To compare the sequences **map** the stabilizer resolution to the quotient group resolution by the group projection. This is a map on every column. It is an isomorphism on the empty-simplex column by the scalar argument with trivial coefficients, and on the bottom row by surjectivity. No isomorphism on the other columns is needed.

At $(m,0)$ this composite is deletion on $B_{m+1}$. On column zero into column $-1$ it takes the stabilizer homology to $H_*(G_m)$ and then to the cokernel in (2) on page $m$. Naturality, with the shift sign, gives the assertion. In particular every deletion lands in the surviving subspace, even though no claim is needed that every element of $B_m$ survives. This proves (1), since $H_n(G_{m+1})$ is stable by [the rank comparison](FIRST-ORBIT.md#3-sharp-size-and-stabilization).

## 4. Bounding the target and both moves

Here are explicit, nonoptimal bounds. Put
$$
 a=\max(1,2g-1),\qquad b=a+2+m(2m+1),\qquad b'=b+r(2r+1),
 \qquad D=(r-1)b'+2g+2,\qquad L=rD+r-1 .
$$
For each $x$ use the following representative in §2. Work in the building of $G_m$ at $O$. By [bounded equivariant chains](BOUNDED-BAR.md) every group class comes from the subcomplex with adjacent slope gaps at most $b$. Use a free coloured model over it. A vertex consists of a lattice vertex and a group element in one of infinitely many colours. Take finite sets of distinct colours whose lattice projections span a simplex, allowing repetitions of the lattice vertex. The group acts on both entries. This computes equivariant homology. Indeed over each simplex the enlarged complex is an infinite join of nonempty sets, acyclic by adding a fresh colour. The double complex of simplex inclusions and chains over simplices gives a homology equivalence to the base, using the least containing simplex in the other direction. Apply a free group resolution and use freeness upstairs. Over the whole building this is a free acyclic model.

Normalize lattice degrees in $[0,s-1]$ in rank $s$. Assign vectors at each vertex from the sections of its bundle twisted by $DO$. For either rank through gap $b'$ the width is at most $(r-1)b'$ and the mean slope is nonnegative. Thus even after subtracting two affine points with repetition the minimum slope exceeds $2g-2$. Serre duality gives arbitrary first jets. The vector construction of §2 applies. On a simplex the lattices are nested within one step. All columns are sections of the largest bundle twisted by $DO$, so their determinant has pole order at most $sD+s-1$ by taking its top exterior power. The affine module is standard. This bounds the target.

Suppose the left side of (1) holds. We describe a certificate with **every determinant and every evaluation function** of pole order at most $L$. Include the lower-rank correction explicitly.

1. Choose a cycle for the correcting class at size $m-1$ in the same gap range $b$ by [the same bound](BOUNDED-BAR.md). Stabilize it into size $m$ by adjoining the standard line to the normalized lattices. This preserves simplices and the gap bound, since the mean lies in $[0,1)$ and the added slope is zero. Take disjoint colours for the two cycles. Realize the correction by vectors in rank $m$ of the form $(v_i,c_i)$ with $v_i$ general sections in the lower bundle and $c_i$ general sections of the added line twisted by $DO$. The resulting correction symbol need not be zero. We account for it below.
2. The difference of the cycles bounds after stabilization to rank $r$. It already bounds through gap $b'$ by [the relative statement](BOUNDED-BAR.md). Keep the prescribed vectors on the rank-$m$ boundary by appending an additional general **constant** coordinate. Any $m$ of these lifted vectors on a boundary simplex are unimodular in every fibre. At a determinant zero it suffices to avoid one linear equation on their last coordinates. Add a collar if necessary as described below, and assign general vectors on the rest of the bounding chain. Attach the negative cone on its boundary with apex the last coordinate vector $e_r$. This cone is formed on the original boundary modulo $G_m$, which fixes $e_r$. A top cone determinant is the signed boundary determinant, and independence with the apex follows from the rank-$m$ rules.
3. At each ordinary coloured vertex sum the projected opposite faces of the resulting closed chain, with the vertex deletion signs. This is an actual cycle of vectors in its quotient module. Indeed transport every occurrence to one representative of the vertex. Its stabilizer in the coloured model is trivial, so all matched faces at that vertex agree after transport. At a boundary vertex the transports on the cone side are the original lower-rank transports, which fix the apex. No freeness at the apex is required. Fill the projected link by coning with a general extra vector in the quotient, lifted from sections at the marked vertex. The first-jet argument of §1 applies, also after quotient by a fixed unimodular vector. Each projected determinant is, up to a unit, an original determinant with the marked vector restored. The extra lift lies in the same largest lattice bound. The apex, if present, lies there as well on the cone side. Hence these links are sums of evaluation columns of order at most $L$.
4. The alternating projections from all vertices of every top simplex sum to its deletion column. At the apex the projected link is exactly the original target minus the correction, up to overall sign. Subtract the ordinary link evaluations from the sum of the deletions. This gives the desired certificate for the difference.

**Collar convention.** The bounding chain may have other incidences on the same vertex orbits. Relabel its colours into a fresh set. Join the two copies of the boundary by the usual simplicial prism in the coloured model, ordered by the original colours. Its projections still lie over the same base simplices. The prescribed vertices in each prism simplex form a single boundary face. Every free vertex occurs only once there. Extend over all the new colours by the general choices of §1. This also handles repeated base vertices. The same prism shows that changing a vector assignment over one bounded cycle costs only bounded evaluations, now in the original rank. Use disjoint colours for the two ends and an intermediate generic copy so no simplex contains two incompatible prescribed assignments.

**Removing the correction.** On the size-$(m-1)$ cycle there are $m$ vertices in a top simplex. The lower parts of their vectors can be chosen to satisfy the rank-$(m-1)$ rules, but they alone do not form a rank-$m$ simplex of the required dimension. To see the correction symbol is zero modulo the moves, cone the rank-$m$ cycle of lifted vectors to $e_m$ **in rank $m$**. Every $m$-tuple containing $e_m$ has determinant a lower minor. At each zero of such a minor, the $m-1$ lower vectors have rank $m-2$ and the remaining lower vector increases it, by the lower rules. General last coordinates make the full determinant nonzero at all these finitely many places. All smaller independence requirements with $e_m$ come from the lower ones. The full determinant can be made simple by arbitrary first jets of the last coordinates since the lower matrix has rank $m-1$ everywhere. The cone gives bounded evaluation columns as $e_m$ is fixed by the correcting group. This proves the bounded implication. The other direction uses (1) without bounds.

Only pole orders have been bounded. The number of values in a single array is bounded as a consequence, but the number of arrays in a solution and their coefficients have no bound here.

## 5. Eliminating the deletion columns

For each nonconstant $f$ put $U_f=\prod_{f(P)=0} k^\times$ and $U_{f,\mathbb Q}=U_f\otimes_{\mathbb Z}\mathbb Q$. Keep the whole product. Independent projections to its factors would lose mixed wedges. On the block of rows at $f$ use
$$
      \Omega_s[f\,;\,a_1,\ldots,a_s]=
         (a_2/a_1)\wedge\cdots\wedge(a_s/a_1)
                      \ \in\ \bigwedge^{s-1} U_{f,\mathbb Q}.
$$
The ratios denote their images in the rational vector space. The expression is alternating by subtraction of the first vertex in additive notation. Extend the row convention to sizes one and two within a nonempty block.

**Criterion.** It is necessary and sufficient to find a finite combination $y$ of evaluation columns such that, separately at **every** $f$ in the union of supports,
$$
             \delta_m(z(x)-y)_f=0,\qquad
             \Omega_m(z(x)-y)_f=0 .                              \tag{3}
$$
The same evaluation pole bound applies. Once (3) holds the remaining moves require no new determinants. In particular a target satisfying (3) with $y=0$ is solved.

Indeed the alternating chains on ordered members of $U_f$ before common multiplication are the oriented simplex on $U_f$. Its augmented chains are acyclic. They form a rational projective resolution of the trivial module, since a finite nonempty subset has finite translation stabilizer, acting with the orientation sign. Taking coinvariants gives precisely this block with deletion boundary, in degree $s-1$. The homology of an abelian group over $\mathbb Q$ is the exterior algebra on its rationalization, by filtered unions of finitely generated subgroups, finite averaging and the product calculation for infinite cyclic factors. The identification is measured by $\Omega_s$ up to the nonzero factor $(s-1)!$. Indeed the homogeneous bar resolution maps to oriented simplices by sending a tuple to its vertices. This is a comparison over the augmentation. The alternating product cycle for $u_1,\ldots,u_{s-1}$ uses successive partial products in each permutation, starting at the identity. Its wedge is $(s-1)!$ times their exterior product. The alternating face formula kills boundaries. This proves (3). For a cycle with zero wedge one can work already in the subgroup generated by its finitely many entries. Rationalization and exterior powers preserve this inclusion. Enumerating its finite sublists and solving the exact boundary equation therefore terminates given equality tests.

If $k$ is algebraic over a finite field the wedge condition is automatic. In general (3) keeps both equations, including all products of different point coordinates. A cycle after quotienting by evaluations need not be a deletion cycle beforehand.

For [primitive detection in the projective space](TORUS-CYCLES.md), one can drop the wedge requirement by accounting for group classes fixing building vertices. The exact vector-space criterion above is unchanged.

## 6. Replay and limits

Run

~~~sh
python3 -IB roadmap/determinant_symbols.py --engine ../Riemann-Encabulator-2
~~~

For $m=5,\ldots,9$ take $t_i=x-2^i$, $0\le i<m+2$, on $y^2=x^3+17$ over $\overline{\mathbb Q}$. All roots are simple, in pairs above the distinct indicated values. Evaluate and delete in the two orders of §1. The script canonicalizes the projective signs, verifies the two boundary identities, and checks exact ranks with every exterior row retained. It also checks a signed stabilizer and a rescaling. At the two points over $x=1$ the four units $(2,1),(3,1),(1,2),(1,3)$ give a deletion cycle with mixed wedge coefficient 24, despite both individual point projections having zero fourth wedge. This illustrates (3) before evaluation moves. Withhold the first evaluation as target and sum the negatives of all remaining signed columns.

| $m$ | Total rows | Target rows | Exterior rows | Required moves in this list |
|---|---:|---:|---:|---:|
| 5 | 42 | 6 | 36 | 13 |
| 9 | 110 | 10 | 100 | 21 |

Deleting a second evaluation preserves the target coordinates of that sum and makes exact simultaneous membership fail. The RE2 relative image calculation sees the intersection with the target support drop from dimension one to zero. This uses a zero following map on the raw rows. Direct multiplication checks the specified vector in the positive case.

At $g=1,n=4$ the displayed bound gives $b=58$, $b'=136$, $D=684$ and $L=4109$. These concern determinants in a group homology test. The [rank-two pole bounds](BOUNDED-RELATIONS.md) measure different functions. The finite computations certify neither the geometric comparison nor existence in (3). The remaining task is to supply the evaluation combination for the prescribed group inputs.
