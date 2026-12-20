# Seven active fields

**Claim for review.** Under the inputs in [Six](../campaign20/Six.md), a closed chain with six exceptions and seven active fields bounds. There is no condition on how many other words occur, or on containment of exceptions in the active fields. More than seven is impossible since a nonempty triangle cycle needs at least four distinct triangles.

Use the terminology of [Reduction](../campaign16/Reduction.md) and work over algebraically closed algebraic constants $k$ as in Six. Suppose a failure exists. Its six exceptional words generate a nonrational curve field $L$. By Six §§1–4 the reduced columns form a circuit, any three words generate $L$, and a proper subfield containing two needs one distinct contribution from each of the four outside words. An occurrence below means one distinct surviving row in a column, regardless of weight.

## 1. Containment

At least 28 of at most 30 occurrences generate active fields. There is at most one short word. An inactive occurrence requires a second one from another word, so each ordinary word meets active fields at least four times. If there is a short word or an active field with six occurrences, every occurrence is active. A field with four occurrences carries a tetrahedron with equal absolute row coefficients by [Five exceptions §1](../campaign17/FiveExceptions.md#1-choices-and-cuts).

For an exception with rational coordinate field $F$, let $q$ count the occurrences generating $F$. The rest each generate a different proper subfield by two-row recovery. In the ordinary case $q\ge2$ implies $q=2$ or $4$ by [Five exceptions §2](../campaign17/FiveExceptions.md#2-one-exception-inside-an-active-field). The four-generator case has a single quadratic row. A short word has either two generators and one quadratic (duplication) or three quadratics (cubic). Only a rational coordinate field can have two occurrences generating the same field.

**One word over its own rational field.** Suppose only this exception is defined over $F$. Each outside word has at most one row in $F$. At most ten occurrences are in $F$, so at most two active fields are contained in it. For an ordinary word this forces four generators. Their field $F$ must be active. The four generators alone cannot form a tetrahedron. Their valuation wedge is the negative of that of the quadratic row, which is nonzero. Thus at least five occurrences are at $F$, leaving no room for an inactive pair, and at most two outside generator rows there.

This is impossible. Indeed the four signed unit triangles of the word would have the same edge sum as at most two weighted triangles up to scale and sign. On the projective line of $F$, the divisor wedge of the quadratic has as support the complete tripartite graph on its three anchor fibres, with multiplicities the products of local degrees, by [Five exceptions §2](../campaign17/FiveExceptions.md#2-one-exception-inside-an-active-field). Unless two are double fibres it has at least eight edges. If two are double, the edge between them has magnitude four. All four unit triangles must use this edge with the same sign. Their third vertices are distinct, leaving eight other edges uncancelled, whereas the required graph has only five edges in total.

For a short word the two fields force duplication. All eight available occurrences in $F$ are needed for two tetrahedra. Every outside word is ordinary and supplies one row there. Two outside words have coefficient magnitude twice that of the duplication, the other three have the same magnitude as the duplication. We return to this case below.

**Two words over their own rational field.** First suppose both have the same coordinate field $F$. There are at most fourteen occurrences there, hence at most three active fields. The other four active fields need at least sixteen outside occurrences. As each of the four outside words has one row in $F$ by the cut, this forces precisely three active fields inside, four outside and sixteen outside occurrences. Each outside word is ordinary, and all its rows outside $F$ are active.

Each ordinary inside word needs at least two generators of $F$ to have four active occurrences in three fields. If there is a short word it must also be inside. All occurrences are then active, forcing four generators for the ordinary inside word. The short cannot be cubic since its three proper fields would also be active. Duplication would give at least six occurrences at $F$, impossible with only 28 in total. Thus both inside words are ordinary. Four generators on either would force at least six at $F$ and hence all occurrences active. Then the other cannot have two generators since it would require three more fields, or four since that would exceed six at $F$. This leaves two generators on each. Each word needs one inactive occurrence. These are the only inactive occurrences in the whole chain.

An outside word cannot have two rows generating the same field. Otherwise its own rational field would either contain just that ordinary word, already excluded, or contain two words. In the latter case the two coordinate fields coincide since the smaller could not contain just one ordinary word. The preceding count would force that outside word to have an inactive occurrence. Hence all four outside words meet each of the four external groups. Any two external fields generate $L$ by recovery and the three-word property. Apply the bidegree argument of [Six §5](../campaign20/Six.md#5-the-case-of-seven-active-fields) to these four shared fields. It needs only this generation and two distinct ordinary words. All four indices are two. The fifth row of each outside word also has degree two by [Six §6](../campaign20/Six.md#6-at-seven-all-projections-have-degree-two). Its field is contained in the proper field $F$, so equals $F$. This puts at least eight occurrences at $F$, a contradiction.

If two coordinate fields are strictly nested and the larger is rational, the smaller is rational by Lüroth. It contains just one exception and so can only be the short duplication above. But then the larger contains at most twelve occurrences including four outside rows and must again have three active fields inside. All occurrences are active. The ordinary word needs four generators, leaving its one quadratic row as the only possible contribution below its own field. The short word needs two different active fields strictly below. Together these two fields require eight occurrences, while the short, that quadratic and the four outside rows supply at most eight. In particular all four outside rows lie strictly below. The four generators alone would have to be a tetrahedron, already excluded by the wedge.

This also completes the earlier duplication case. Every outside ordinary word has no repeated generating field by the preceding exclusions. The five further groups have four distinct outside contributors each. Two such groups overlap, and all five outside words occur. Their magnitudes must agree, a contradiction. Consequently no exception has rational coordinate field, so in particular none is defined over any active field.

## 2. Symmetric coordinates on an elliptic curve

Apply [Six §§4–6](../campaign20/Six.md#4-a-restriction-on-active-fields). The curve of $L$ has genus one and every occurrence has degree two. Each word has five distinct row fields. A degree-two map is determined up to a change of target by the point sum $X$ of a fibre, by the divisor criterion on the elliptic curve. We call this map up to target change a pencil. Choose an origin making the first pencil sum zero, possible by divisibility over $k$.

Order a word by the labels of its **deleted slots**. Write $X_i$ for their sums. There is a point $\tau$ with $2\tau=\sum_i X_i$. The triangle for deletion $i$ has one vertex per partition $ab|cd$ of the other slots, given by the unordered fibre
$$
 \{\tau-X_a-X_b,\ \tau-X_c-X_d\}.
$$
Retain multiplicities. With the four remaining slots in order $a,b,c,d$, the three fibres for $ab,ac,ad$ have a common orientation convention, multiplied by $(-1)^i$ with zero-based positions.

Here is a derivation including the dependence on the ordering. Order the points as three anchors followed by $x,y$ of sums $X,Y$. The last two **slot** labels are $Y,X$ in that order. The two maps generate the curve field by recovery. A proper subfield generated by either pair of distinct index-two subfields is impossible. The product model is smooth of bidegree $(2,2)$, and all three cells $p,q,r$ lie on it by the degree formula of Six §6. The first three labels are
$$
 D_p=X+Y-q-r,\quad D_q=X+Y-p-r,\quad D_r=X+Y-p-q .
$$
Set $\tau=2(X+Y)-p-q-r$. This gives the asserted double and $p=\tau-D_q-D_r$, with its two companions. For deletion of the third anchor, [Grids §3](../campaign15/Grids.md#3-fibre-arithmetic-on-the-smooth-curve) gives the fibres in anchor order as
$$
 \{X-q,Y-p\},\quad\{X-p,Y-q\},\quad\{r,D_r-r\}.
$$
These are exactly the pairs for $ad,ac,ab$. The other mixed deletions follow by permutation, and for deletion of either variable the formula just pairs each cell with its mate. Thus the code's reverse order introduces the same global sign on every triangle. A permutation of four slots acts on the three partitions with its own sign.

The data also recover the word. Choose the last two maps with the given pencil sums. The three cells just recovered give the three anchors in each target and determine the projectivity aligning them. Changes of target charts give projectively identical words. In particular translation of the geometric points by $u$ takes the data to
$$
 (X_i+2u,\ \tau+5u).
$$
Use pullback by the inverse translation on functions. This formula follows directly from the cells and respects all orderings.

## 3. Incidences and integral equations

There are at least five fields with exactly four contributors. Any two such fours intersect, and every word belongs to one since each has at least four active occurrences. All coefficients therefore have the same magnitude. In each active field there are evenly many triangles counting occurrences, by reducing the three edges per triangle modulo two. Hence either six groups have four words and one has six, or seven have four with two inactive occurrences cancelling each other.

[seven.py](seven.py) enumerates missing pairs of words for the groups of four, up to simultaneous word permutations and reordering those groups. Each word occurs exactly five times including any inactive pair. There are 18 patterns. In [pencils.cpp](pencils.cpp) take six $\tau$ variables and all pencil variables except the first, which is zero. Start with the six double equations. Impose fibre equalities as integral equations. Once the sums agree, the first point may equal **either** point of the other fibre. This includes ramification.

* For four words, the first triangles $A,B$ share two vertices. Try all choices and bijections for that pair. The two remaining triangles must each use the two unshared vertices and one of the shared ones. Try both allocations and all three-vertex matches.
* For an inactive pair, equate all three vertices in every order. Leave a six-contributor group for the final test.

The row lattice uses only integer additions, row swaps and changes of sign. The Euclidean pivot step subtracts a multiple and swaps to replace a positive divisor by its smaller remainder until one entry vanishes. The subsequent reductions of entries above pivots preserve the lattice. Identical states after a whole field need only be continued once. Reject forced equality of different pencil labels, identical word data or the two unshared vertices. In particular the computation never divides a relation by an integer to deduce a new constraint on points.

There are 26 terminal lattices, in counts 16, 8 and 2 at zero-based patterns 0, 1 and 3. The Python replay checks Hermite form with FLINT, reconstructs the fibres and computes signed edges anew. A tetrahedron cannot undergo any further vertex identification because any two vertices occur together in some face. The same holds for a matched pair. Thus any realization must satisfy these edge equations even after specialization. RE2 checks the ranks on independent rows, and the verifier tests dependencies and kernels against the original equations.

Twenty-four have rank six already. Each of the remaining two has rank five, with kernel
$$
 (-1,-1,1,-1,1,1).
$$
Each also passes the six-contributor edge test. No inference of existence is required.

## 4. Cancellation by translation

The two presentations have incidence masks $(60,58,53,43,23,15,63)$ with bit $j$ denoting word $j$. In both, $h=X_6$ satisfies $7h=0$ in the integral quotient and is distinct from $X_0=0$ in any realization. Match word $a$ to $5-a$ for $a=0,1,2$. The required multiples of $h$ for translation are respectively $(2,3,6)$ in one presentation and $(3,2,1)$ in the other. The checker verifies all five translated labels, the translated $\tau$ and the permutation sign for each match. Each matched pair has opposite signed coefficients. The reflection reversing the word indices would instead negate the cycle and by itself gives no descent.

For any elliptic curve over $k$, the involution $t\mapsto u-t$ acts by $-1$ on $D(k(C))$. Its fixed field is rational by the degree-two pencil of sum $u$, so the invariant part vanishes by [rational transfer](../campaign13/Endpoints.md#4-field-input-and-audit-boundary). Every translation is a product of two such involutions and acts trivially. Apply this to a **closed lift** of the exceptional part. The sum of its seven translates has zero exceptional projection by the pairings, hence bounds by Reduction. Its class equals seven times the original class. Rational coefficients finish the proof. This uses no vanishing assumption for an elliptic function field.
