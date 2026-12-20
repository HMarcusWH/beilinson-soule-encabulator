# Six exceptional classes

This is a computer-assisted argument for review. Work in characteristic zero with finite rational chains. Assume [the field inputs](../campaign13/Endpoints.md#4-field-input-and-audit-boundary), [Four](../campaign14/Four.md), [Cuts](../campaign15/Cuts.md), [Reduction](../campaign16/Reduction.md) and [Five exceptions](../campaign17/FiveExceptions.md). As there, pass to algebraically closed constants $k=\overline{\mathbb Q}$ in a compositum, descending a finite filling by finite definition and injectivity. Algebraic dependence, normalized projective coincidences and signs are unchanged. All assertions about a rational field below mean a subfield $k(t)$ with one transcendental generator unless specified otherwise.

**Result.** Take a closed chain and collect its signed five-classes. Suppose exactly six classes have no algebraic four-face, checked even before killing a row with an odd stabilizer. The chain bounds in either of the following situations.

1. The field generated over $k$ by the normalized coordinates of the six exceptional words has transcendence degree at least two.
2. At least five are ordinary and the exceptional part alone has zero boundary.

The bound on other words is unrestricted. Case 2 is proved in [Matchings](Matchings.md). For case 1 we use only its simple complete graph calculation. These are sufficient conditions. A six-class failure would have transcendence degree one on the exceptional part and either at least two words with repeated faces or a nonzero boundary on that part.

## 1. Minimality and cuts

Let $P_j$ be the rational signed projective classes of $j$ distinct points, with differential $d$ given by alternating deletion. Write $D(E)=\ker(d:P_5\to P_4)/dP_6$. Use $q,R$ from Reduction. A transcendental row $r$ defines an oriented triangle at $k(r)$, on the three constant preimages of the anchors in a chosen generator. The map $Rq=bd$ takes its directed edges. A nonzero net triangle chain in one such field makes it active. In a cycle it must be closed. It therefore has at least four distinct triangles, as each of the three edges of any one triangle needs a different neighbour.

In a six-exception failure the reduced columns form a circuit. Otherwise split off a dependence on a proper subset, clearing one coefficient. Both resulting reduced supports have at most five terms. By Reduction the closed lifts suffice and by Campaign 17 they bound. We may choose a closed lift whose moving auxiliaries occur only at active fields. It is defined over the field of the six exceptional words, since a generator of each active field is among their rows, and all other data for the lift can be chosen over the constants.

Use two cuts.

* A partition with at least two exceptions on each side and at most three net transcendental boundary rows on one side, after allocating auxiliaries, suffices. By Cuts §4 the two sides can be closed by adding opposite chains costing at most one exception each. The two counts are then at most five.
* A rational field $F$ containing at least three exceptions suffices. Take the whole part of the lift defined over $F$. Each outside exceptional word has at most one distinct row over $F$ by two-row recovery. An outside auxiliary has none, since each moving row generates its group field. Apply Cuts over $F$ to close the inside at a cost of at most one exception, including the case of zero moving boundary. The inside bounds over $F$, and the other side has at most four exceptions. This argument also applies if there are fewer than two outside terms.

Write $\delta[r]=\bar r\wedge\overline{1-r}$ with constants removed as in Cuts §1. It is nonzero on each transcendental row and kills every word boundary. It also kills every closed triangle chain in a single active field, by the cone construction in Reduction, since the extra faces are algebraic.

## 2. A word with two independent coordinates

Call a word independent if its two coordinates after normalization have transcendence degree two. Such a word $W$ is ordinary, with five distinct unit rows. Any two of these are algebraically independent by recovery. In particular their five generated subfields are distinct, even after taking relative algebraic closures in $E$. A dependent exception has transcendence degree one. Its surviving rows number three or five, all in one relative algebraic closure.

Suppose a failure contains an independent $W$. Take any rational function field $F$ in two variables containing $W$, for example $k(W)$, the field of its two coordinates. Then $D(F)=0$ by the field inputs. The second cut of §1 works verbatim for this $F$, using $D(F)=0$. Thus $F$ contains at most two exceptions.

Suppose it contains exactly two, $W,V$. Restrict the reduced equation to fields contained in $F$. Each of the four outside exceptions supplies at most one distinct row there, counted regardless of its weight.

* If $V$ is independent, its five fields are also distinct. Each field containing just one of the ten contributions needs at least one outside occurrence. Two contributions in a field, unless their rows agree, require at least two outside occurrences, by the four-triangle bound or literal cancellation. With $h$ shared rows, $10-2h\le4$. Three shared rows force dependence by Four §2.
* If $V$ is dependent, let $I$ be the relative algebraic closure of its coordinate field in $E$. At most one row of $W$ belongs to $I$. If none does, five outside occurrences are needed. Otherwise the other four require all four outside occurrences, one per field. In the fields contained in $I\cap F$ there remains just the boundary of $V$ and one row of $W$. Applying $\delta$ gives a contradiction.

Consequently $W$ is alone in each such rational two-variable field. For $F=k(W)$ the five other words have to supply one row each, in five different fields. Every match cancels literally, as two different triangles cannot close. This holds for every independent word. A short exceptional word (three surviving rows) is impossible. By Four it is defined over $k(t)$, and if it matches $W$ at $r$, then $t$ is algebraic over $k(r)$. Taking any other row $s$ of $W$, both words are defined over the rational two-variable field $k(t,s)$, contrary to what was just proved.

Now all six words are ordinary. Let $n$ be the number of independent words. Different dependent words meet $W$ at algebraically independent rows. Thus their one-dimensional relative algebraic closures are pairwise different and they cannot interact with each other. In each such closure the dependent word has $5-n$ unpaired rows left, which must form triangle cycles by themselves. One through three are impossible. Four are impossible too, since subtracting their exterior image from that of the whole word would kill the one paired row. Thus if any dependent word occurs, $n=5$. In both remaining cases $n=5,6$ every pair meets in one separate cancelling row, and all fifteen rows are distinct. The [simple matching theorem](Matchings.md#1-the-simple-complete-graph) supplies the filling.

## 3. Only curves remain for six

If every exceptional word has transcendence degree one, group them by the relative algebraic closures of their coordinate fields in $E$. No two different groups use a common triangle field. Hence each group separately gives a reduced dependence. The circuit condition forces just one group. Its compositum still has transcendence degree one. This proves case 1.

The proof here does not replace an arbitrary function field of a curve by a rational one. Even the restriction to one relative algebraic closure allows many distinct embedded rational subfields. A nonzero net triangle cycle in such a field is why cancellation between exceptional rows alone need not describe the whole problem.

## 4. A restriction on active fields

Let $L$ be the field generated by the exceptional words over $k$ in a proposed six-exception failure. The first cut actually implies that **any three exceptions generate $L$**. For a subfield containing between three and five exceptions take the whole part of the closed lift defined there. At most three moving boundary rows remain, by recovery on the outside and the generator property for auxiliary groups. For three or four inside use the first cut. For five inside there is at most one row, so the exterior image forces no moving boundary, and constant adjustments close both parts without adding exceptions. Thus no such proper subfield exists. Likewise a proper subfield with two exceptions needs four distinct surviving outside contributions, one from every other exception.

Suppose **no active field contains an exception**. Then for any two different active fields $K,J$ we have
$$
 KJ=L .
$$
Here $KJ$ denotes the compositum inside $L$. In particular two active groups whose compositum is rational suffice to settle a cycle under this hypothesis. Also, every word meeting both groups must be ordinary, since its own field equals $KJ$ by recovery and $L$ is nonrational.

To prove this, each active group uses at least four different words, as each exception has at most one row in the field. Thus at least two words meet both groups. Put $F=KJ$. Each common word is defined over $F$ and conversely its coordinates generate $F$, since it supplies generators of both $K,J$. If $F$ is proper, there are just two such words $A,B$, no other exceptions defined over $F$, and both groups use four words each with the common words as their intersection. In each group the four triangles are distinct. Every outside word has already supplied its only possible row in $F$. No other active field can be contained in $F$, as it would require four words by hypothesis. All remaining rows of $A,B$ must therefore cancel literally with each other.

The two words have the same number of rows. If ordinary, three cancel. This is precisely a signed triple match as in [Matchings §2](Matchings.md#2-two-occurrences-per-row-with-multiple-shared-rows), with seven distinct rows in the pair. Take as outgoing ratios the two generators at $K$, one from each word. The inverse identities in [links.py](links.py) express both word coordinates in these two ratios. They therefore put both words in $K$, a contradiction. This use only needs the inverse identities.

If both have three rows, neither can be a duplication. A duplication has only one row not generating its word field and the groups contain no exception. For the cubic form, [Cuts §3](../campaign15/Cuts.md#3-comparing-the-other-covers) writes the boundary using the three functions
$$
 \frac{1-t}{t^2-t+1},\quad \frac{t}{t^2-t+1},\quad
 \frac{t(t-1)}{t^2-t+1}.
$$
Each short word has parameter field exactly $F$. For either parameter the three functions differ by precomposition with anchor permutations of the parameter (use $1-t$ and $1/t$). Each has the same branch values $\{1,-1/3\}$, by differentiating the third function, including infinity. The two parameters differ by a fractional linear transformation since both generate $F$. The one shared remaining row is equal up to an anchor transformation on the **values**. Such a transformation must preserve this branch pair. It fixes 1 and then also $-1/3$, so it is the identity among the six choices. Equality of one function now forces equality of the unordered triples. Indeed they are the three roots of a monic cubic with first elementary sum one and second sum zero, and one nonzero root determines the product. This contradicts the distinct rows at $K,J$ and completes the proof.

The hypothesis about active fields matters. If an active field contains a word, that word can supply several triangles there. Nor does generation of $L$ by two rational subfields imply that $L$ itself is rational.

## 5. The case of seven active fields

Continue under the hypothesis that no active field contains an exception. If two words meet the same four active fields, the curve of $L$ must have genus one, and those four fields each have index two in $L$.

Indeed choose any two of the four fields and generators $x,y$. By §4 we have $L=k(x,y)$ and the two words are ordinary. Each has a presentation on three constant anchors, $x$ and $T(y)$, for an invertible fractional linear $T$ over $k$. This follows by normalizing the common three points of the chosen deletions. The remaining three mixed ratios arise from the three pairs of anchors. As in [Grids §2](../campaign15/Grids.md#2-a-curve-on-a-four-by-four-grid), each is a quotient of two bilinear forms on the product of projective lines with two simple base points, the cells $(a,T^{-1}(a))$ for the two chosen anchors $a$. The forms have no common component.

For each of the other two shared fields the corresponding mixed ratios of the two words differ by a fractional linear change over $k$ because both generate that field. If both comparisons are identities on the product of lines, the two pairs of base points coincide in the respective comparisons. Their union recovers all three cells for each word, including the correspondence determining $T$. The words coincide up to sign, impossible. Hence some comparison gives a nonzero equation of bidegree at most $(2,2)$. The irreducible curve of $x,y$ is nonrational. Its bidegree must be $(2,2)$ and it is smooth of genus one by the genus calculation in Grids. In particular both projections have degree two. Repeating for any choice of two of the four gives the index assertion.

With $g$ active fields we have $4g\le30$, so $g\le7$. At seven, record for each word the set of fields it misses. Each set has size at least two and the six sizes sum to at most $42-28=14$. At least four sets have size exactly two. Four two-element subsets of a seven-element set cannot be pairwise disjoint, so two words miss at most three fields between them and share at least four. Thus the genus-one restriction always applies at seven. This leaves an elliptic configuration problem, with no assertion here that every such configuration fills.

## 6. At seven, all projections have degree two

In fact under the same hypothesis with $g=7$, **every surviving row has degree two on the elliptic curve**, including any rows cancelled outside the active fields. Here degree is the index of its generated field in $L$.

Each word meets at least three groups by the total incidence lower bound of 28. Thus all words are ordinary by §4. There are at most two inactive occurrences among the thirty slots. Inactive rows must cancel literally, so if present there are two in different words. Every word consequently meets four or five groups.

We use the following degree calculation. Given two shared chart coordinates of degrees $d,e$ generating $L$, the curve on the product of lines has bidegrees $e,d$ and the three mixed functions for a word using these coordinates have degrees
$$
 d+e-m_i-m_j,\qquad 1\le i<j\le3,
$$
where $m_i$ is the multiplicity of the curve at the corresponding anchor cell, zero off the curve. Indeed the bilinear pencil has degree $d+e$ before removing base points. At each of the two relevant cells its two sections generate the maximal ideal locally, as their independent linear parts are local coordinates. The common order on a branch is the smaller order of the coordinates, and their sum over branches is the multiplicity, by intersection with a generic line. There are no other base points.

For $d=e=2$ the curve is smooth and $m_i$ is zero or one. If four rows have degree two, the fifth does also, since two mixed pairs with both endpoints on the curve cover all three cells. If exactly three rows have degree two, both remaining rows have degree three.

Let $q$ count active degree-two fields. We know $q\ge4$ by §5. No field has degree one since $L$ is nonrational.

* If $q=4$, the two words sharing four fields have a fifth quadratic row apiece. Both consume inactive slots. All other words must meet all three nonquadratic fields, since each needs four words. Each of these four words also meets two quadratic fields. Some two share a quadratic field, so they share four fields including a nonquadratic one, contrary to §5.
* If $q=6$, some word meeting the remaining field has five active rows, since that field needs four words and only two words could be missing an active row. Its four quadratic rows force the fifth.
* If $q=5$, at least two words have only quadratic rows by §5 and the degree calculation. Each of the two nonquadratic fields must meet all four other words. At least two of these four have five active rows. Each of those two words therefore has three quadratic rows and the same two cubic fields. Choose generators of those cubic fields as the two chart coordinates. By §4 their product model has bidegree $(3,3)$ and normalization of genus one. For each of the two words the three mixed degrees are all two, so $m_i+m_j=4$ on all pairs, forcing three double points. The arithmetic genus is $(3-1)(3-1)=4$ and each singular point lowers the genus of the normalization by at least one, by the normalization exact sequence. Thus there are at most three singular points. Both triples of cells are precisely that same set. They recover the same anchors and fractional linear map, contradicting distinctness.

Hence $q=7$. Each word has at least four quadratic rows, proving the assertion. This provides a concrete remaining test on degree-two pencils. It does not settle their simultaneous signed compatibility.
