# A bound at arbitrary support

Work after extending the algebraic constants to $k=\overline{\mathbb Q}$ as in [Six](Six.md). Write $D_{\le d}(E)$ for the sum in $D(E)$ of the images of $D(F)$ for subfields $k\subset F\subset E$ of transcendence degree at most $d$. It is enough to use finitely generated fields over $k$ since chains are finite.

**Claim for review.** Count $n$ collected five-classes whose normalized coordinates are algebraically independent. Include any number of other terms. Every closed chain $Z$ satisfies
$$
 [Z]\in D_{\le d(n)}(E),\qquad
 d(n)=
 \begin{cases}
 1 & n=0,\\
 2 & 1\le n\le6,\\
 \lfloor n/2\rfloor & n\ge7.
 \end{cases}
$$
This is a generation statement. In particular for $n\le6$ it would suffice to prove vanishing on curves and surfaces, even if the remaining words are very numerous. The claim does not assume that vanishing. The ingredients are the [four-row quotient injection](../campaign14/Descent.md#1-gluing-along-subfields), [Four §2](../campaign14/Four.md#2-a-two-word-estimate), [Cuts §1](../campaign15/Cuts.md#1-a-common-multiplicative-function) and the [simple matching calculation](Matchings.md#1-the-simple-complete-graph).

## 1. Grouping and splitting

For a nonalgebraic word take the relative algebraic closure of its coordinate field in $E$. Use the same convention for a transcendental row. Call a field so obtained a line field for transcendence degree one, or a surface field for degree two. These names refer only to dimension. In particular two algebraically dependent transcendental rows determine the same line field. Any two different line fields in one surface field generate a subfield of transcendence degree two. It follows that different surface fields share at most one line field.

A dependent nonconstant word has all its transcendental rows in its own line field. An independent word has five rows in five distinct line fields, all contained in its surface field, by two-row recovery. Group the independent words by surface field. Say a group uses a line field if it has an independent word with a row there. The **uses** refer to the individual words, even if the rows cancel internally.

Remove the dependent words in each line field unused by all groups. Together they have algebraic boundary. By injectivity of $B(k)=P_4(k)/dP_5(k)$ in $B(E)$ one can close them with a constant chain and leave the opposite adjustment in the remainder. These closed pieces belong to $D_{\le1}$. This proves the case $n=0$, including an all-constant remainder. Assign each remaining dependent word to any group using its line field, and constant terms arbitrarily. Every group is now defined over its surface field.

Fix $N>0$ and suppose a counterexample to membership in $D_{\le d(N)}$ exists with $n\le N$. Minimize $n$. After the removals there must be at least two groups. If some nontrivial partition has at most one line field $I$ used on both sides, the boundary of one side is defined over $I$ (over $k$ if none). Indeed a transcendental row in this boundary must appear on both sides. By injectivity of $B(I)\to B(E)$ the boundary can be filled by a finite five-chain over $I$. Adding opposite copies closes both sides and introduces no independent words. Both have smaller $n$, a contradiction. Thus each group has at least two different line fields shared with other groups, and at least two distinct neighbours.

## 2. Small groups

In any one line field, the exterior images of the contributions from independent words sum to zero. Indeed the remaining contributions in it come from entire boundaries of dependent words, up to constants. Each individual row has nonzero exterior image. If exactly two independent occurrences lie there, their wedges are proportional. By Cuts §1 their signed row orbits agree and their coefficients must cancel.

A singleton group therefore uses five shared line fields, requiring five different neighbours. A two-word group needs at least three. Otherwise at least three rows of its first word would have line fields private to the group. In each the other word would have to match that row literally. Three shared rows contradict independence by Four §2.

Suppose $n\le6$. A singleton forces six singleton groups. Every pair then meets in exactly one line field with just two independent occurrences, and these cancel literally. The six independent words bound by the simple complete graph calculation. What remains belongs to $D_{\le1}$. If there is no singleton, there must be at least three groups, each of size at least two. This leaves only sizes $2,2,2$, impossible by the three-neighbour requirement. This proves the improved bound at small $n$.

## 3. The arbitrary bound

For each singleton choose five neighbours, one for each shared line field. For each larger group choose two neighbours at different shared line fields. Order all groups uniformly at random. Adjoin their surface fields in that order. A group adds at most two to the transcendence degree, at most one if a chosen neighbour has preceded it, and zero if two have preceded it. The latter follows since the two shared line fields are different.

Among the group and its $m$ chosen neighbours, the rank of the group is uniform. Thus its expected upper bound is $(2+1)/(m+1)$, equal to $1/2$ for a singleton and one for any larger group. This costs at most half the number of independent words in each group. The compositum itself does not depend on order. Its transcendence degree is therefore at most $\lfloor n/2\rfloor$. The remaining cycle is defined over this compositum, contrary to minimality.

One can implement the descent using any available splitting partition, recursively, and use the compositum bound when splitting stops. The operations that appeal to injectivity are existence arguments. No uniform running time or algorithm for recognizing all subfield relations is claimed.
