# Closed exceptional parts with at most one short word

Assume [Six §1](Six.md#1-minimality-and-cuts). Suppose six ordinary exceptional words have zero total boundary with their given nonzero coefficients. We prove that they bound, conditional on the earlier field and small-support results. Auxiliary words can be discarded by [Reduction](../campaign16/Reduction.md). Assume a failure, hence a circuit also for the full boundary matrix. Every column has five different transcendental rows with signs. Every used row has at least two occurrences. A pair of columns shares at most three rows by [Four §2](../campaign14/Four.md#2-a-two-word-estimate).

## 1. The simple complete graph

Here every pair shares a separate row and every row occurs twice. We prove directly that the six terms are a scalar multiple of the alternating faces of a single six-word. This calculation needs no vanishing assumption.

Label each point in each word by the other word meeting its deletion. The two ordered quadruples at an edge have the same four labels. If on every edge the label-preserving bijection is projective, identify two words along their four common labels. Their two extra points differ, since otherwise the two classes coincide. Any third word agrees with each of these two via projectivities agreeing on three points, hence fits the same six-point configuration. Its boundary signs up to common scalar follow from connectedness and the two occurrences per row.

Otherwise choose a failing edge $A,B$. Label the four remaining words $C_i$, $0\le i<4$, in a common order. The discrepancy on the ordered cross-ratio is a nonidentity anchor transformation. The ratio is transcendental, so there is no nontrivial anchor stabilizer. Simultaneously reordering conjugates the transformation, giving the two representatives $\beta(x)=1-x,1/(1-x)$. Normalize
$$
 A=[\infty,0,1,x,y],\qquad B=[\infty,0,1,\beta(x),z].
$$
Set the coefficient of $A$ to one. That of $B$ is $-\operatorname{sgn}\beta$. Let $u_i,v_i$ be the ordered deletion ratios at slot $i$ in $A,B$. By ordering the common triple, $C_i$ can be written
$$
 [\infty,0,1,u_i,\tau_i(v_i)].
$$
Matching slots 4 and 3 of this word to $A,B$ respectively forces coefficient $-(-1)^i$ and $\operatorname{sgn}\tau_i=\operatorname{sgn}\beta$. This leaves $2\cdot3^4=162$ profiles. A match of slots $p,q<3$ in $C_i,C_j$ by transformation $h$ requires
$\operatorname{sgn}(h)(-1)^{p+q+i+j}=-1$.

[star.py](star.py) and [curves.py](curves.py) apply the following necessary tests in $\mathbb Q[x,y,z]$.

1. For each of six pairs at least one signed ratio comparison must succeed. Each of twelve slots must also participate. In each of these eighteen lists take the union of irreducible factors of the determinants. An identity leaves the list unrestricted. Remove factors forcing a numerator, denominator or difference to vanish, or forcing a coincidence among the nine already fixed edges together with the three new slots of any **one** $C_i$.
2. From a smallest restricted list take every possible vanishing factor $f$. No factor common to all restricted lists involves two or more variables. A nonzero univariate polynomial cannot vanish since $x,y,z$ are separately transcendental. Eliminate a variable occurring in $f$. Every list not containing $f$ requires at least one vanishing resultant with $f$. These resultants are nonzero as polynomials by coprimality. Vanishing is necessary even when leading coefficients specialize to zero.
3. In the two remaining coordinates any such relation puts the point on a unique irreducible rational divisor, since each coordinate is transcendental. Its polynomial must divide some resultant in each required list. This is a divisibility test without numerical root selection. The totals are 3,247 first choices, 67,734 first resultant pairs and 65,795 candidate projected factors before the other lists.
4. Only profile $(3;3,5,3,5)$ in the zero-based orbit ordering of star.py retains a projection. Each pair then has only one admissible match and factor. There are three distinct forced polynomials $P_j$. The Encabulator solves the $153\times105$ coefficient system for multipliers of degree at most four. The program expands the identity
$$
 \sum H_jP_j=x^2(x-y)
$$
with 35 nonzero multiplier coefficients and checks that dropping the first summand breaks it. This contradicts distinctness in $A$. The last entry of [simple.json.gz](simple.json.gz) gives the polynomials and the multipliers.

Separately, the signed matrices on the first nine edges have rank five, while each full generic inconsistent profile has rank six. The zero-twist control has fifteen rows, rank five, and the expected alternating kernel. The resultant test above is needed to exclude rank changes after specialization.

## 2. Two occurrences per row with multiple shared rows

The absolute coefficients agree along every edge. A disconnected graph would give a proper dependence. In a connected graph normalize the absolute coefficients to one. By the cut rule every triple spans at most five edges, since otherwise its boundary uses $15-2\cdot6=3$ rows or fewer. [graphs.py](graphs.py) enumerates all multiplicities from zero to three with degree five, testing triples and removing all relabellings. There are 33 graphs. [multiple.py](multiple.py) checks their oriented incidence ranks with the Encabulator.

For 30 graphs there is an ordering starting with a multiple edge, then meeting at least two earlier rows at every step. Write the first words as
$$
 [\infty,0,1,x,y],\quad [\infty,0,1,x,\phi(y)] .
$$
Cancellation in both shared slots forces an even $\phi$ and opposite coefficients. Identity is excluded by collection. Conjugate to $\phi(y)=1/(1-y)$. If the edge is triple, require one more signed match. At each insertion try all selections of the required old rows from each earlier word. The first two determine the new column up to anchor twists of the second, with the sign fixed by the first. Try every compatible twist and every bijection to the further required slots. Require all unused new rows to be distinct from each other and all previously introduced rows.

For clarity, the following specialization rule is also used in §§3–4. A nonidentity matching determinant must vanish on some irreducible factor involving both $x,y$. Once forced, all subsequent comparisons are exact modulo that factor, since the kernel in $\mathbb Q[x,y]$ is principal. Transcendence of a row is tested by differentiating along the curve in characteristic zero. All identities before any factor is forced persist where the defining points and faces are valid. Cancelling common polynomial factors is safe on these loci because neither homogeneous coordinate pair can be simultaneously zero there. At a first specialization all earlier distinctness tests are repeated. Further coincidences would change the diagram and are covered in its own enumeration.

The prefix counts from length two through six are 195, 1,818, 20,799, 2,922 and 12. The last twelve lie on three quadratic equations in $x$ with discriminants $-3$ times squares in $y$. Thus all terms are in $k(y)$ and the cycle bounds.

Of the three remaining graphs one is §1. The others have codes 310100101301103 and 310100101310013 in lexicographic edge order. Each consists of three disjoint triple pairs. Between two pairs there are two edges, one leaving each member and one arriving at each member. For a triple pair retain one outgoing ratio $u,v$ from each member towards another pair.

[links.py](links.py) checks 12 possible normalized triple matches times four choices of outgoing rows. In each case the kernel of the 16 monomials of bidegree at most $(3,3)$ evaluated at $u,v$ has dimension one. Its generator has bidegree exactly $(3,3)$ and is the defining equation, since a generator of any smaller bidegree would have at least two independent multiples in this space. Two more kernel solves give $x,y$ as ratios in $u,v$ of bidegree at most $(1,2)$, with nonzero denominators checked in the function field.

Apply both orders and every anchor change on both outgoing ratios. Normalize the resulting equation by its leading coefficient and retain **all** transformations giving its least string. The 144 presentations group into four equations, 36 presentations each. Transport the seven row classes by the computed inverses. For each equation all presentations have exactly the same seven distinct row orbits. Thus two triple pairs sharing the two outgoing rows would also share all seven, impossible in either diagram. These comparisons use orbit equality without sign, a necessary condition.

## 3. Parity

Scale all six rational coefficients to primitive integers. Summing over rows modulo two shows that the number of odd columns is even. Two would have identical supports, which is impossible. For four odd columns consider those four alone. Each row there is used twice or four times. Choose a pair $A,B$ with maximum overlap $m$. Then $2\le m\le3$ because five slots cannot be paired against three other words with overlap at most one. Let $q$ of the $m$ common rows be quadruple. The two remaining odd words $C,D$ both contain those $q$. They split the $10-2m$ private rows of $A,B$ equally and share all other new rows with one another. We have $q<m$ by maximality, since each of $C,D$ also receives private rows.

[odd.py](odd.py) uses the two normalizations of Four §2, including both parities of $\phi$. Choose every possible quadruple subset and private split, insert $C,D$ by the rule of §2 ignoring signs, then recover the true signed matrix. Exactly eight completions pass, each of rank four. Each lies on a factor linear in one coordinate, so at least four exceptions lie in a rational field. The second cut of Six §1 applies regardless of the other two coefficients.

## 4. All six coefficients odd

Every row now occurs two, four or six times. The all-binary case was covered above. [even.cpp](even.cpp) adds the six labelled columns to a multiset of row masks. For each existing type choose how many copies acquire the next bit, respecting the pair cap, and start enough fresh rows to give degree five. The last column must join exactly the odd prefix rows. Keep only diagrams with a nonbinary row and at least four crossing rows for every triple cut. The crossing count bounds net support from above, even with partial cancellation.

[even.py](even.py) checks that the 470,770 labelled multisets are the disjoint union of 940 complete permutation orbits. Each has an order with at least two previous matches from the second column on. [intersections.py](intersections.py) stores these orders by the multiset of old masks used at each step. Enumerate the actual selected representatives in each mask and all two-row recoveries, from both possible first twists. Require no unintended orbit identifications. At the end reconstruct the whole signed boundary matrix and compare its row masks. A circuit of the reduced columns with closed ordinary boundary must have full boundary rank five with a nowhere-zero null vector. Retain all such matrices without any extra parity restriction.

[finish.py](finish.py) tests three sufficient conclusions. A curve linear in one variable is rational. For a quadratic with discriminant of square-free degree at most two, the field after extending constants is rational by parametrizing the resulting line or conic. A net cut of size at most three uses Six §1. Finally, glue two words along a matched deletion in every projective ordering, check the six resulting deletions against the actual input words by two ordered cross-ratios each, and check the permutation signs against the null vector. This is a direct six-point certificate. In the generic case the equalities specialize as well. The six points cannot merge on a valid input, since every pair appears together in an identified five-face. Equivalently, if the two extra points merged then the two initial words would coincide. The original matrix remains valid wherever the diagram has exactly the specified distinct transcendental rows.

The prefix counts from length two through six are 1,164, 9,751, 44,642, 7,840 and 606. Of these 606 terminals, 592 pass the rank and support condition. The rational test covers 336. The six-point test covers 236 on curves and 20 generic cases. These are counts of search outputs, which can include different presentations of the same chain. All 592 matrices are checked using 512 distinct native certificates. This proves the ordinary part of case 2 of Six.

## 5. One short word with pairwise cancellation

Assume instead that five exceptions are ordinary, one has three surviving rows, and the exceptional boundary cancels with exactly two occurrences per distinct surviving row. A row is counted once per word regardless of its coefficient. [last.py](last.py) enumerates paired degrees $(5,5,5,5,5,3)$ up to permutations fixing the last vertex. Require at least four crossing edges for each pair and each triple as in Six §1. The 40 graphs all have an ordering of the first five words in which each after the first has two or more matches to predecessors. In particular those five are connected by binary matches and have equal absolute coefficients. The last word has to have three equal absolute weights. The duplication shape is impossible.

Run the signed reconstruction of §2 on the first five, reserving the unmatched rows for the short word. The prefix counts are 271, 3,693, 27,243 and 54. The 54 possibilities close as follows, without any need to guess the last word.

* In 24 cases the two-parameter chart lies on one of the rational curves of §4. The short word is defined there by recovery from two of its three matched rows.
* In 12 cases [symmetry.py](symmetry.py) glues the first two words and verifies that the five known terms agree with five signed deletions of one six-point configuration. It computes the projectivities on ordered triples and the actual permutation signs. Subtract that scaled boundary. At most two terms remain. The generic identities persist on every admissible specialization by the same reasoning as in §4.
* In the remaining 18 cases there is a quadratic symmetry. Write $L=k(x,y)$ for the field of the first chart. All six words are defined there by recovery. Exchange one of the five points of the first word with its last point and renormalize. This gives a birational involution of the coordinates, $(x,y)\leftrightarrow(r,s)$. The computation finds a chart where the defining polynomial $h(r,s)$ has degree two in $s$. It obtains the relation by substituting the inverse rational transformation into the original polynomial, factoring and checking vanishing on the original curve. If $s\in k(r)$ we are done by rationality. Otherwise the other root $s'$ defines the nonidentity automorphism $\sigma$ of $L/k(r)$. Its formula, nonzero denominators, distinctness from $s$ and both transformed coordinates are checked modulo the defining equation. Applying it fixes the signed first, second and fifth terms and interchanges the signed third and fourth. These equalities use the full ordered five-words. Thus $Z-\sigma Z$ is closed with at most two terms and bounds. Meanwhile $Z+\sigma Z$ bounds by rational transfer from $k(r)$, as in [Descent §3](../campaign14/Descent.md#3-averaging-over-a-finite-galois-group). Adding yields $2Z$. This argument takes the class of the **closed** difference and norm, never that of the five-term prefix alone.

More generally if a finite group acts on the field of definition, its fixed field has zero $D$, and every translate differs from a cycle by at most five exceptional terms after collection, the cycle bounds. Campaign 17 kills the differences and rational transfer kills the norm. This is a sufficient criterion at any length. We have no general construction of the required action.

## 6. One short word with nonbinary matches

Keep five ordinary columns and a sixth with three surviving rows. Remove the binary diagrams of §5. In a minimum failure the five ordinary columns are independent as full signed columns. A dependence would also be a reduced dependence. Scale the six coefficients to primitive integers. By the odd absolute weight sum of every column an even number of coefficients is odd. If the short coefficient is even, two odd ordinary columns are impossible by overlap, and four odd ordinary columns are covered by §3. Hence assume the short coefficient is odd. It contributes at exactly one or three positions modulo two. A single odd ordinary column could not cancel against it. Thus **three or five** ordinary columns are odd, and the set of rows where their incidence count is odd is contained in the last column, with size one or three.

[residual.cpp](residual.cpp) enumerates the masks of column degrees $(5,5,5,5,5,3)$, forcing every singleton to be covered at the last insertion. The pair caps are three between ordinary words and two against the short word by [Five §1](../campaign15/Five.md#1-starting-with-four-words-without-an-algebraic-face). Keep diagrams with a nonbinary row, at least four crossing rows on every triple cut and the parity property just proved. [residual.py](residual.py) checks that the 896,090 labelled multisets split into 8,130 complete orbits under the five ordinary column permutations. Every one has an ordering that permits two-row recovery of all five ordinary words starting with a multiple match.

Use the same reconstruction as in §4 through five columns. Let $A$ be their signed matrix and choose each possible set $Q$ of three actual rows for the short column, as prescribed by the last masks. Delete those rows to get $B$. Retain only $\operatorname{rank}A=5$. The kernel of $B$ has dimension at most one. Indeed $A$ embeds it into the space of exterior relations on the three distinct rows, which has dimension at most one by Cuts §1. The computation checks this bound. A genuine failure supplies a vector in this kernel with all five entries nonzero and with $Av$ supported on exactly $Q$. This use of the kernel imposes no guessed sign or multiplicity on the missing word.

There are 516 such outputs. [recheck.py](recheck.py) independently rebuilds each full signed matrix from the normalized coordinates and verifies the archived rank certificates for $A,B$.

* On 306 outputs the curve is rational by §4, and the three matched rows define the last word there by recovery.
* For all 210 remaining outputs the checker gives five matching faces of a six-word with precisely the given signs and common scale. It constructs that six-word by aligning a shared deletion, checks distinctness, identifies possible permutations by row orbits, then checks the two ordered coordinates under each proposed identification. The five known words are removed by subtracting this signed boundary, leaving at most two words. Generic identities specialize on the input diagram as in §5.

Thus an exceptional part closed by itself with at most one short word is covered, completing case 2. Neither this calculation nor the parity argument allows replacing two unknown short columns by a single three-row remainder.
