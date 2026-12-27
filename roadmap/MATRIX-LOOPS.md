# From four-cycles to relations on edges

26 December 2026 · Research proof for review · [Rank-two presentation](TREES.md) · [Graph cycles](ACTIVE-CUBES.md#3-the-ranks-and-the-remaining-coefficients) · [Elliptic application](MATRIX-BOX.md)

Let $k=\overline{\mathbb Q}$, $C/k$ a smooth connected projective curve, $O\in C(k)$, $A=k[C-O]$ and $F=k(C)$. All chains have finite support and rational coefficients. Use [the comparison with weight two](TREES.md#4-the-split-calculation) including [KRS, Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102).

**Result.** Loops whose horizontal faces cancel with the matrix labels still attached give zero in $K_4^{(2)}(F)$. For general loops we give an exact presentation
$$
          K_4^{(2)}(F)\simeq
          H_1(\mathcal K)/\operatorname{im}\Theta .                 \tag{1}
$$
A coefficient of $\mathcal K$ is a relation among the products of **noncommuting** pairs of projective matrices. Its one-chains live on edges away from $O$. The term $\Theta$ is specified by four diagonal elements. Section 6 replaces the homology in (1) by a test on finite lists of matrices over $A$. Surjectivity of $\Theta$ remains open. The [low commutator theorem](LOW-COMMUTATORS.md) solves (8) directly for arbitrary pairs with pole order at most three in (10). On elliptic curves [mixed quartics](MIXED-QUARTICS.md) treats the odd projection through order four. [Uniform generation](UNIFORM-GENERATION.md) puts every class through order 42.

## 1. Keeping the vertical loops

Put $G=\mathrm{PGL}_2(F)$ and $U=\mathrm{PSL}_2(F)$. Let $T$ be the lattice tree at $O$ and $W$ the restricted product of all the other trees, based at their standard vertices. Use the cellular chains of $X=T\times W$ with $T$ first. First take coinvariants by $U$, which preserves types. Then take coinvariants by $\Delta=G/U$. This last step is exact because $\Delta$ is locally finite. Include the orientation sign throughout.

For a horizontal cube $\sigma$ of $W$ write $\Gamma_\sigma=U_\sigma$, its pointwise stabilizer in $U$. Over its orbit the vertical chains are the graph chains of $\Gamma_\sigma\backslash T$. Put
$$
    \mathcal L_j=
     \left(\bigoplus_{\sigma\in U\backslash W_j}
          H_1(\Gamma_\sigma\backslash T)\otimes\operatorname{or}(\sigma)
     \right)_\Delta .
$$
Here $W_j$ denotes the set of horizontal $j$-cubes. Differential in this notation means ordinary horizontal incidence, using the inclusions on passage to faces. Choices of representatives act by conjugation and change neither the graph maps nor the resulting chains. The total differential on vertical cycles has the additional minus sign from putting $T$ first.

There is an isomorphism
$$
                   H_3(\mathcal L)\simeq H_4(C_*(X)_G).             \tag{2}
$$
Indeed compute vertical homology first. The vertex row, before $\Delta$, is just the restricted cube of horizontal types by approximation with poles at $O$, as in [ACTIVE-CUBES §2](ACTIVE-CUBES.md#2-making-every-cube-use-the-specified-point). Cells in each finite set of factors are related within each type by products of elementary matrices with entries regular outside those factors and $O$. Thus this row is acyclic in positive degrees by the union of finite cubes. The only other row is the graph cycle row. Exact coinvariants and the two-row spectral sequence give (2). The map sends a horizontal cycle of graph cycles to its total chain. Graph cycles are literal chains since the graph has no two-cells.

## 2. Two sets of labels

Make the following spaces at each $\sigma$, with the action by conjugation. A projective matrix in $U$ is called hyperbolic here when it translates a line in $T$. Test this by a pole at $O$ of the trace of either determinant-one lift. In fact integral trace gives a stable lattice by Cayley–Hamilton, and a fixed vertex forces integral trace. For a pole the two roots have opposite nonzero valuations and lie in the completed field by simple-root lifting after scaling by the trace. In an eigenbasis the action translates the apartment.

- $B_\sigma$ has symbols $[g]$ for hyperbolic $g\in\Gamma_\sigma$, subject to $[g^{-1}]=-[g]$. Set all other $[g]$ to zero.
- $P_\sigma$ is free on ordered pairs $(g,h)$ in $\Gamma_\sigma$ that do not commute in $U$. Put
  $$
                       D(g,h)=[g]+[h]-[gh].
  $$
- In **each** space take $\Gamma_\sigma$-coinvariants. Define $K_\sigma$ to be the kernel of $D$ **after** these coinvariants.

Use horizontal incidence on these coefficients exactly as in §1, including the final $\Delta$-coinvariants, to obtain $\mathcal B,\mathcal P,\mathcal K$. The matrix on a boundary face is the same matrix in a larger stabilizer. The natural sequence
$$
       0\longrightarrow\mathcal K\longrightarrow\mathcal P
       \xrightarrow{D}\mathcal B\longrightarrow\mathcal L
       \longrightarrow0                                         \tag{3}
$$
is exact. At the last arrow send $[g]$ to the path from $v$ to $gv$ projected to the quotient graph, for any vertex $v$. Changing the vertex contributes paths cancelling in the quotient. Tree paths compose additively after projection, and a matrix fixing a vertex gives zero.

For exactness, the abelianization of $\Gamma_\sigma$ modulo vertex stabilizers, tensored with $\mathbb Q$, is the cycle space of its quotient graph. Indeed lift a spanning tree and lift each remaining oriented edge from its specified starting vertex. Its end is a group translate of the chosen end vertex. The corresponding translating element closes the edge to a loop using the tree. A path from a vertex to its translate expresses that translating element as the product of these edge elements and vertex stabilizers, by adjusting each successive edge lift at its starting vertex. The non-tree edges freely generate the graph cycle space. This proves the assertion and gives (3) if all product relations are used.

For commuting $g,h$ the cases $g=1$, $h=1$ and $gh=1$ need no relation. Otherwise choose $c\in\Gamma_\sigma$ so that $(h,c),(gh,c),(g,hc)$ are noncommuting. Indeed $\Gamma_\sigma$ is Zariski dense in $\mathrm{PGL}_2$ over $F$. Both root groups have infinitely many parameters with sufficiently high vanishing at a finite set and poles only at $O$, by Riemann–Roch. They preserve all specified lattices. The three exceptional conditions are proper closed subsets. Then
$$
             D(g,h)=D(g,hc)+D(h,c)-D(gh,c).
$$
This proves (3) as stated.

## 3. Acyclic pair labels and the parity of single labels

We have
$$
 H_i(\mathcal P)=0\quad(i>0),\qquad H_{2i}(\mathcal B)=0\quad(i\ge0).
                                                                    \tag{4}
$$
To see the first assertion group the decorated cells by the global $G$-conjugacy class of the ordered pair. For each such class the summand is the oriented chain complex of $W^{g,h}$ modulo the simultaneous centralizer in $G$. This uses both stages of coinvariants. Only nonempty fixed sets occur. They are acyclic, since in each tree a nonempty fixed set is a subtree and one can exhaust the restricted product using a fixed base vertex. The simultaneous centralizer is finite. Conjugation of two determinant-one lifts can only change each by a sign. The kernel of these two signs centralizes two noncommuting matrices literally and is scalar before projectivizing, since the commutant of a nonscalar two by two matrix is commutative. Finite coinvariants are exact.

For $\mathcal B$ first ignore the inversion sign. A hyperbolic $g$ fixing a horizontal vertex has a determinant-one lift with eigenvalues generating a **quadratic field** $L/F$. At every point away from $O$ they are units where defined. If both belonged to $F$ they would be units on $C-O$, hence constant. There is a pole of the trace at $O$. The lift is regular semisimple with nonzero trace. Its projective centralizer is
$$
                   R=L^\times/F^\times .
$$
The extra possibility of conjugating the lift to its negative is excluded by the trace. The two places over $O$ give a homomorphism $\lambda:R\to\mathbb Z$ by taking the difference of valuations. Its kernel $R_0$ fixes the apartment at $O$ pointwise and $\lambda(g)\ne0$.

The homology of $C_*(W^g)_R$ is canonically $H_*(R_0)$.

1. The action of $R_0$ on $W^g$ has finite cell stabilizers. For $t$ in such a stabilizer a positive power fixes a vertex, so the ratio $t/\bar t$ for a representative in $L^\times$ is a unit at every place away from $O$. Indeed a matrix preserving a homothety class has eigenvalues of equal valuation there. At $O$ use $\lambda(t)=0$. Thus the ratio is constant and has norm one, so is $\pm1$. The ratio map on $R$ is injective.
2. The augmented cellular complex of $W^g$ is a rational projective resolution for $R_0$ because the stabilizers are finite, with their orientation representations. Its coinvariant chains compute $H_*(R_0)$. The remaining $R/R_0$ acts by the identity on homology, by commutativity and the resolution comparison.
3. On those chains the action factors through the **finite** quotient by the image of $g$, since $g$ fixes $W^g$ and $\lambda(g)$ generates a nonzero subgroup of the cyclic image. Passing to these coinvariants therefore preserves the homology.

The nonidentity automorphism of $L/F$ acts by an $F$-linear matrix on $L$, conjugates $g$ to $g^{-1}$ and acts by inversion on $R_0$. Hence on homology in degree $j$ it acts by $(-1)^j$, using rational exterior powers for the abelian group. Imposing the symbol sign retains only odd degrees. This proves (4).

## 4. Which cycles disappear

Under (2) the image of $H_3(\mathcal B)$ has zero image in the [simple quotient](TREES.md#1-the-chains-and-signs). Take the summand of $g$ in §3. Every class before imposing inversion comes from $H_3(R_0)$. Take the product with the loop of $g$ in the infinite cyclic group it generates, placing that factor first. The subgroup
$$
                         \langle g\rangle\times R_0\subset R
$$
acts on the product of the axis at $O$ and $W^g$. The cyclic group translates the axis and fixes $W^g$, and $R_0$ fixes the axis pointwise. The product is acyclic with finite stabilizers. Comparison to $X$ and then passage to ordinary $G$-coinvariants sends this group class to precisely the graph cycle construction in (2)–(3). On the axis take the oriented segment from $v$ to $gv$.

The class factors through $H_4(R)\to H_4(G)$. After extension to $L$ this torus is conjugate into the diagonal. Its primitive weight-two image is zero by [TREES (6)](TREES.md#4-the-split-calculation) for $L$, the function field of the smooth projective model of the double cover. Restriction on rational $K$-groups is injective by transfer, which after restriction gives multiplication by two. The comparison is natural on the primitive image. Hence the class already has zero image in the simple quotient over $F$.

For later use the ordinary projection has the exact sequence
$$
 \bigwedge\nolimits^4(F^\times/k^\times)_{\mathbb Q}
        \longrightarrow H_4(C_*(X)_G)
        \longrightarrow K_4^{(2)}(F)\longrightarrow0.             \tag{5}
$$
The nonsimple subcomplex has the ordinary orbit homology of the split one by [the degree-zero stabilizer row in TREES §3](TREES.md#3-remove-the-nonsplit-nonscalar-cells). By [the simultaneous splitting argument](TREES.md#4-the-split-calculation), the latter orbit chains are the chains of the restricted diagonal apartment modulo $F^\times$ and simultaneous inversion. This holds also at the exceptional vertex, since here we only need cell orbits. The translation group is the principal divisors, isomorphic to $F^\times/k^\times$. It acts freely on the apartment, which is acyclic. Inversion kills the odd rational homology and leaves the even exterior powers. The long exact sequence of ordinary orbit chains now gives (5) by the simple presentation there. The chain sequence stays exact under coinvariants because each degree splits as the two invariant sets of cells.

The first map in (5) has concrete representatives. Use the exterior bar cycle on four translations by principal divisors and the equivariant cellular comparison, coning successive boundaries in a common finite rectangular grid containing the vertices. Use the same rule on an orbit of faces by translation. This description covers dependent divisors too.

## 5. The edge equation

Put $\mathcal R=\operatorname{im}D$. The two short exact sequences of (3) and (4) give
$$
 \operatorname{coker}\big(H_3(\mathcal B)\to H_3(\mathcal L)\big)
            \simeq H_2(\mathcal R)\simeq H_1(\mathcal K).           \tag{6}
$$
For the first isomorphism one needs $H_2(\mathcal B)=0$. This is where the inversion action on the centralizer matters. For the second one needs both $H_1(\mathcal P)=0$ and $H_2(\mathcal P)=0$.

Explicitly for a three-cycle of graph cycles choose a lift $b_3$ to $\mathcal B_3$ by closing graph paths with translating matrices. Choose $p_2\in\mathcal P_2$ with $Dp_2=\partial b_3$. Then
$$
                   e=\partial p_2\ \in Z_1(\mathcal K).             \tag{7}
$$
All horizontal boundaries here use ordinary incidence. A change of $p_2$ adds a boundary from $\mathcal K_2$, and a change of $b_3$ can be absorbed by adding a horizontal boundary to $p_2$. Conversely given $e$ first solve $\partial p_2=e$ in $\mathcal P$, then $\partial b_3=Dp_2$ in $\mathcal B$. Both solutions exist by (4). The image of $b_3$ is the required cycle in $\mathcal L$.

Define $\Theta$ by taking the first map in (5), the inverse of (2) and the projection (6). To compute the inverse of (2) on a finite chain, first lift to $U$-coinvariants as a cycle, possible by exactness for $\Delta$. One can average over a finite subgroup containing all determinant classes used to identify cancelling faces. Use [the retraction with $O$ first](ACTIVE-CUBES.md#2-making-every-cube-use-the-specified-point) and pass back to $\Delta$-coinvariants. Apply (7). By §4 the image removed on the left of (6) lies in the kernel of (5). This proves (1).

In particular for a specific input it suffices to write
$$
                  e=\partial k_2+\sum_i a_i e_i,
     \qquad k_2\in\mathcal K_2,                                   \tag{8}
$$
with $e_i$ the outputs of (7) for four diagonal translations each. Conversely a vanishing class admits such a finite expression. Keeping $k_2$ in the kernel requires the pair sums to balance already at each square, with all conjugacy and orientation identifications there. The equation on edges alone in the larger space $\mathcal P$ always has a filling and does not suffice.

## 6. A presentation using only integral tuples up to simultaneous conjugation

A tuple of elements of $U$ is **admissible** if it fixes a common vertex of $W$. Two useful tests for this condition are equivalent.

- The tuple is simultaneously $G$-conjugate into the image of $\mathrm{SL}_2(A)$.
- Choose determinant-one lifts. Their traces and the traces of all two-letter products belong to $A$.

For the first criterion, the horizontal lattices glue to a rank-two projective module over $A$. At every place of $W$ the determinant-one lifts preserve the actual lattice. The group $\operatorname{Pic}(A)$ is divisible, since it is $\operatorname{Pic}^0(C)(k)$ after using $O$ to adjust degree, and multiplication by any positive integer on the Jacobian is surjective. Thus a line twist makes the projective module free by the determinant classification. In a generic frame for the twist all matrices are integral. The converse follows by using the standard horizontal vertex.

For the second criterion work separately at each horizontal tree. Each matrix fixes a vertex by Cayley–Hamilton. Two such fixed subtrees meet if the product fixes a vertex. Indeed if they are disjoint, take the bridge endpoints $a,b$ fixed respectively by $g,h$. The path $b,a,gb$ joins $b$ to $ghb$. Its translates under $gh$ fit without backtracking at $gb$ because $h$ moves the edge at $b$ towards $a$. The length is twice the bridge length, giving an axis. Pairwise intersecting finite families of subtrees have common intersection. Root the tree and take the farthest among their nearest vertices to the root. This vertex belongs to all the subtrees by pairwise intersection. Almost everywhere the standard vertex works. Necessity follows from a common fixed vertex. There is no condition on the traces at $O$.

Define three sets of records. A signed list keeps all entries, including repetitions, in order. All matrices in each record, **including all conjugators at all levels**, must form one admissible tuple. Use only nonempty lists.

1. $\mathscr S_1$ consists of signed lists of noncommuting pairs. Expand their signed $D$-values, omitting nonhyperbolic elements. Pair up the resulting occurrences. Give for each match a conjugator in $U$ taking one to the other for opposite coefficients, or to the inverse for like coefficients.
2. $\mathscr S_2$ consists of signed lists of $\mathscr S_1$ records. Expand each to its signed list of pairs. Match the occurrences with opposite total signs and supply an element of $U$ conjugating each ordered pair to its mate.
3. $\mathscr S_3$ consists of signed lists of $\mathscr S_2$ records. Expand each to its signed list of $\mathscr S_1$ records. Match opposite signs by simultaneous conjugation by an element of $U$ on **the whole record**, including its earlier conjugators.

Let $V_i$ be the rational space freely generated by these records modulo simultaneous conjugation by $G$. For $i=2,3$ send a record to its signed list in $V_{i-1}$, forgetting its outer matching. Then
$$
                     H_1(\mathcal K)\simeq
                 \frac{\ker(V_2\to V_1)}{\operatorname{im}(V_3\to V_2)} .
                                                                    \tag{9}
$$

**Proof.** At each $\sigma$ use the same lists with all entries in $\Gamma_\sigma$, modulo simultaneous conjugation by $\Gamma_\sigma$. Take the free space, with ordinary horizontal faces and final $\Delta$-coinvariants as before, and denote the resulting complexes by $\mathcal V_i$. We have an exact sequence
$$
      \mathcal V_3\longrightarrow\mathcal V_2
       \longrightarrow\mathcal V_1\longrightarrow\mathcal K
       \longrightarrow0 .
$$
Indeed at the first list level expand any integral linear combination of pairs in $K_\sigma$ into occurrences. The vanishing in the single-symbol space means these can be matched with the stated signs and conjugators. In a conjugacy class identified with its inverse first double the list to allow pairing. Clear denominators before this procedure and divide at the end. At the next level the zero equation is in the free space of ordered pairs up to conjugation, and at the third it is in the free space of first records up to conjugation. Thus the same matching procedure gives exactness at both places. These verifications precede the final exact coinvariants. No injectivity of the left arrow is required.

Each $\mathcal V_i$ has zero positive homology and $H_0(\mathcal V_i)=V_i$. As for $\mathcal P$, group its cells by the simultaneous global conjugacy class of the record. The horizontal fixed set of all entries is acyclic and nonempty. The common centralizer is finite since the record contains a noncommuting pair. For $\mathcal J=\ker(\mathcal V_1\to\mathcal K)$ we get
$$
 H_1(\mathcal K)\simeq\ker(H_0(\mathcal J)\to V_1),\qquad
 H_0(\mathcal J)=\operatorname{coker}(V_3\to V_2).
$$
The second equality uses right exactness of $H_0$ for these nonnegative complexes. This proves (9).

To carry (7) to (9), lift the edge terms to first records, take their vertex boundary, and lift that to second records. Forget the vertices. In the other direction start with a cycle of global second records and choose realizing horizontal vertices. The first records in the output cancel globally. Connect matched occurrences after conjugation by paths inside their common fixed sets in $W$. This solves the boundary equation in $\mathcal V_1$. Map the resulting one-chain to $\mathcal K$ to recover the edge class. These are precisely the connecting maps used in the proof.

Accordingly a remaining sufficient and necessary assertion is that every global cancellation of second records is generated by third records together with the images of the diagonal classes in (9). A matching in $V_1$ may use a different conjugator for every occurrence. A third record requires simultaneous admissibility of all its entries. A separate integral frame for each occurrence does not establish that condition.

## 7. A restriction on the pairs that can matter

In all the preceding arguments one may discard pairs for which $g,h,gh$ are all nonhyperbolic. Indeed their $D$-values vanish. Their complexes are direct summands both in $\mathcal P$ and in $\mathcal K$, with zero positive homology by §3. Alternatively omit them from the start in (3) and use only the remaining pairs at every level of §6.

Choose determinant-one lifts and put $a=\operatorname{tr}g,\ b=\operatorname{tr}h,\ c=\operatorname{tr}(gh)$. For every retained pair fixing a horizontal vertex the function
$$
          f_{g,h}=a^2+b^2+c^2-abc-4
                 =\operatorname{tr}(ghg^{-1}h^{-1})-2                \tag{10}
$$
belongs to $A$, is independent of lift signs and is nonzero. The trace identity follows by replacing each inverse by trace minus matrix and applying Cayley–Hamilton. To see nonvanishing, start with the hyperbolic member of $g,h,gh$, changing the pair to $(h,g)$ or $(gh,h)$ if necessary. This leaves (10) unchanged. In its eigenbasis over the quadratic field with eigenvalues $s,s^{-1}$ the expression is $-(s-s^{-1})^2$ times the product of the two off-diagonal entries of the second matrix. If one vanishes, Galois conjugation forces the other to vanish, contradicting noncommutation.

At a horizontal point $x$ any two common fixed vertices are at distance at most
$$
                              v_x(f_{g,h}).
$$
Indeed choose elementary divisor coordinates for the two lattices at distance $d$. Both matrices are integral and upper triangular modulo the $d$th power of the uniformizer, after a possible swap of basis vectors. Their commutator then has trace two modulo this ideal. Thus every path needed for this pair in §6 can be taken of length at most the pole order of (10) at $O$, by summing over the other points. For a list use any one of its pairs. The path between the chosen endpoints can be taken inside the common fixed set of the entire list by convexity in each tree.

In particular **at least two distinct zeros away from $O$** are necessary for the pair to occur with nonzero coefficient in an edge cycle (7). Otherwise $W^{g,h}$ is at most a tree. The first cycle space of its chains modulo the finite centralizer is zero, since there are no squares and its first homology vanishes. The equation $\partial e=0$ holds separately for each global simultaneous conjugacy class of pairs in $\mathcal P$. If for every retained pair the paths of §6 only use a single direction for that pair, the edge class is zero. Indeed the graph using one direction is a disjoint union of subtrees before taking the finite coinvariants. One must check the directions after all the matchings for that pair.

[The elliptic calculation](MATRIX-BOX.md) handles an infinite family with three distinct zeros, using all the edges of its fixed sets. The trace bound depends on the functions in the record. It gives no general bound on the number of records in a filling.
