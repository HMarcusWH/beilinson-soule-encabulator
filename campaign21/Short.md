# Closed exceptional parts with repeated faces

**Claim for review.** Under [Six §1](../campaign20/Six.md#1-minimality-and-cuts), if a closed chain has six exceptions and its exceptional part is closed, it bounds. Equivalently this covers zero active fields. There is no bound on the auxiliary words.

Discard the auxiliary cycle by [Reduction](../campaign16/Reduction.md). The cases with at most one short word are [Campaign 20](../campaign20/Matchings.md). Suppose there are $s=2,\ldots,6$ short words and the cycle fails to bound. The six full boundary columns have rank five, since a proper dependence would also be a reduced dependence. Use the two cuts of Six §1. A partition into sizes two and four or three and three requires at least four distinct net rows on either side. Three words cannot be defined over one rational field.

## 1. Signed supports

A row means an orbit up to the six anchor changes. Give it one of its two orientations. By [Four](../campaign14/Four.md) and [Five §1](../campaign15/Five.md#1-starting-with-four-words-without-an-algebraic-face), ordinary columns have five different unit entries up to sign. Short columns have three surviving entries with magnitudes $(1,1,1)$ or $(1,2,2)$. The pairwise overlap bounds are three for two ordinary, two for one of each and one for two short.

[shapes.cpp](shapes.cpp) adds the labelled columns in turn. Within a type of row with the same earlier participants, choose how many to extend. Introduce the remaining occurrences as fresh rows, and require no singleton at the end. Reject at most three crossing rows on any triple cut. Start with any short column and include every column meeting the known rows in at least two places. Reaching three columns puts those three in the initial rational field by two-row recovery. [shapes.py](shapes.py) verifies complete relabelling orbits and uses a necessary parity test. Scale the kernel to primitive integers. Some coefficient is odd, and the sum of its and all other odd columns must vanish modulo two. For a short column allow either all three odd positions or one.

Choose column orientations so that coefficients are positive and orient each row by its first entry. [signs.cpp](signs.cpp) tries all signs and every choice of unit position for a duplication. It uses fraction-free elimination. Every nonzero equation on a positive vector needs both signs. At rank five, a partial row has zero pairing with the dependence precisely when it belongs to the row space. Count the nonzero pairings for each cut. [census.py](census.py) checks every output by native RE2 rank certificates, a positive primitive kernel and direct multiplication on all cuts.

| Short columns | Labelled supports before cuts | Orbits after cuts and recovery | Passing parity | With signed outputs | Signed matrices |
|---:|---:|---:|---:|---:|---:|
| 2 | 1,476,749 | 936 | 809 | 238 | 1,034 |
| 3 | 257,882 | 110 | 109 | 54 | 186 |
| 4 | 40,823 | 24 | 24 | 24 | 245 |
| 5 | 5,267 | 3 | 3 | 3 | 37 |
| 6 | 520 | 4 | 4 | 4 | 1,048 |

## 2. Choosing the first two words

[order.py](order.py) partitions the 2,550 matrices. A recovery order means every subsequent word sees two already known distinct rows. The order may be fixed in advance since knowing more rows never removes a possible next column. Only one successful order per matrix is necessary.

* For 1,410 matrices one can first recover all ordinary words from a multiple match, then add all short words. Use §4.
* For 1,057 matrices start with two short words sharing a row, with rational compositum. If a double-weight row is shared it generates the corresponding word field, which is contained in the other one. Otherwise both words in this category are duplications sharing their quadratic slot. They give square roots of anchor transforms of a single generator. The two branch pairs are contained in the same three anchors. Equal pairs give the same extension. Distinct pairs reduce to adjoining $\sqrt t,\sqrt{1-t}$, a rational conic. The whole diagram follows by recovery and the rational-field result applies.
* For ten matrices start with two short words sharing a row, and for 69 start with disjoint short words. Use §3.
* Four matrices have neither order. These are precisely the two signings each of indices 8 and 9 in the two-short list. Their masks in increasing order of size are $(3,3,3,6,9,12,12,12,18,a,33,b,48)$ with $(a,b)=(20,40)$ or $(24,36)$. The pairs of ordinary columns $(0,1)$ and $(2,3)$ each have three cancelling rows. The masks 6 and 9 connect the two pairs with one row from each member. The inverse and orbit test in [Matchings §2](../campaign20/Matchings.md#2-two-occurrences-per-row-with-multiple-shared-rows) then makes all seven orbits of one pair coincide with the seven of the other, contrary to the masks.

## 3. Equations and specialization

Use the signed formulas of [Cuts §§2–3](../campaign15/Cuts.md), up to a global column sign. For duplication they are
$$
 -2[z]-2[-z]+[z^2].
$$
For the cubic they are $[u]+[v]+[w]$ with
$$
 (u,v,w)=(1-z,z,z(z-1))/(z^2-z+1).
$$
All permutations of the cubic slots are realized by changes generated by $z\mapsto1-z,1/z$. The duplication doubles are interchanged by negation. Thus when beginning with two short words [seeds.py](seeds.py) uses one order, both overall signs for each, and two transcendental parameters $x,y$. Store each required signed representative by using the ratio or its reciprocal. If a slot is common require equality of oriented orbits. Otherwise use the initial two-variable chart without imposing a relation.

For each later short word, try all six anchor changes on each known ratio, testing the relative sign and weights. Given two cubic ratios $u,v$ the test is
$$
 u^2+uv+v^2-u-v=0,\qquad w=1-u-v.
$$
Two doubles must sum to zero. A unit and a double in a duplication have the unit equal to the square of the double after the anchor choices. In each case the third entry is determined. Require agreement with an occupied slot or assign the new one. For an ordinary word use the first two prescribed rows $r,s$ to form $[\infty,0,1,r,\phi(s)]$, trying all compatible anchor twists and all assignments of the other three rows. This works by ordering the common triple of the two deletions. The relative sign fixes the parity of the twist.

As in [Matchings §2](../campaign20/Matchings.md#2-two-occurrences-per-row-with-multiple-shared-rows), the first nonidentity condition must vanish on some irreducible rational factor involving both variables. Try all such factors by FLINT. Further equations are exact in the quotient by that factor. Both inputs are separately transcendental, so no additional independent rational polynomial can vanish. Use the derivative test in [Four §2](../campaign14/Four.md#2-a-two-word-estimate) and check that all assigned orbits remain distinct at a first specialization. Before specialization an identity persists on every admissible configuration. Chart denominators and the homogeneous coordinates used to compute a ratio cannot vanish together on a valid input. A coincidence on a different diagram is covered at its own masks.

Whenever the relation is linear in one variable, or quadratic with square-free part of the discriminant of degree at most two, all coordinates lie in a rational field over the algebraically closed constants. This includes a split quadratic. All later words lie there too by the chosen recovery order. The 79 short starts leave no full case outside this test.

## 4. Ordinary starts and actual six-boundaries

[prefix.py](prefix.py) uses the ordinary-first order chosen when relabelling the supports. The first pair takes the forms
$$
 [\infty,0,1,x,y],\quad [\infty,0,1,x,\phi(y)]
$$
where simultaneous anchor permutation leaves $\phi(y)=1-y$ or $1/(1-y)$. Try both two and three common rows. At each subsequent ordinary insertion choose old rows with the prescribed earlier participant masks, then try all twists and further matches. Use the signs from actual alternating deletion. The test on the first $j$ columns compares sorted nonzero rows modulo row signs, allowing all relative column signs. One column sign may be fixed because reversing every column is absorbed by the row orientations.

[short.py](short.py) rebuilds the ordinary columns and assigns every possible signed tail with that prefix, including all different placements among indistinguishable occupied slots. Empty slots are unlabelled until assigned. Use the short equations from §3 to finish. Prefix construction permits extra diagrams with no short continuation in this order. The final lookup restricts to the 1,410 assigned matrices. The two-variable prefixes after the rational-field test number 12,591 for two short columns, 1,127 for three and 28 for four. An unsplit run postponing this test to the end of the ordinary prefix gave the same multisets. There are 29,440 rational exits during short insertion and 80 complete remaining records. Counts here are search outputs with repetitions allowed.

[recheck21.py](recheck21.py) reconstructs all 80 over their curve equations. Each has four ordinary words. For the other two, try the six twists on two rows and check the whole signed boundary. The short word with these rows is unique up to orientation by the short pair bound. Check the original matrix against its kernel. Glue two ordinary words along one deletion by trying permutations of the four labels. Require six distinct points, then compare the deletions to actual five-words by triple normalization, checking both remaining ratios and the permutation sign.

* In 74 records the entire chain agrees with a signed six-boundary.
* In six records three terms agree at the same scale. Subtract the boundary. The six remaining terms have zero boundary by direct multiplication and row counts $3,5,5,5,5,5$. If collection or an algebraic face lowers the exceptional count use Campaign 17. Otherwise these are five ordinary words and one short, covered by Campaign 20.

Thus every candidate is eliminated or filled. The proof uses the earlier field results for existence in the rational and smaller cases. It gives no uniform size bound for the resulting six-chains.
