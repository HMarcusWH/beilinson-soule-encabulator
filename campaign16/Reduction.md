# An exact reduction to exceptional words

Throughout use characteristic zero and finite rational chains. The signs and the target
$D(E)=\ker(d:P_5(E)\to P_4(E))/dP_6(E)$ are those of [Comparison §1](../campaign6/Comparison.md). Use the [field inputs](../campaign13/Endpoints.md#4-field-input-and-audit-boundary) for the indicated vanishing and transfer steps. A word means a class modulo projectivities and permutation signs. Test algebraicity of the four-point faces **before** discarding zero rows, including those with an odd stabilizer. Collect equal five-classes with signs before counting support.

## 1. The maps

Let $k$ consist of the elements of $E$ algebraic over $\mathbb Q$. Let $A$ be the span of five-words with at least one algebraic face, and $q:P_5\to V=P_5/A$. The other words are called exceptional. Let $e$ count their nonzero coefficients. For each distinct **embedded** subfield $K=k(f)$ with $f$ transcendental choose one generator $t_K$. Regard the points of $\mathbb P^1(k)$ as the vertices of a simplex, separately for each $K$.

An oriented four-row generating $K$ can be written uniquely as an oriented triangle $[a,b,c,t_K]$ on the constants. Indeed its normalized ratio is a generator and hence fractional linear in $t_K$ by multiplicativity of degrees. Take the preimages of $\infty,0,1$ in this order. The six changes of anchor have permutation signs, and the kernel of the permutation action on ordered cross-ratios consists of even permutations. Conversely this prescription recovers the signed class. A change of generator just relabels that copy of the simplex.

Map a transcendental row to the three directed edges $[b,c]-[a,c]+[a,b]$ of this triangle and an algebraic row to zero. Call this $b$. On a moving word in $A$ normalize four of the labels to constants. Its four moving rows are the triangular faces of a tetrahedron, in the same field. Hence $bd$ kills $A$. We have a complex
$$
 P_6(E)\xrightarrow{qd}V\xrightarrow{R}\bigoplus_K C_1(\mathbb P^1(k),\mathbb Q),\qquad Rq=bd .
$$
Each exceptional word costs at most fifteen signed edge occurrences. The map $Rqd$ vanishes by double deletion.

## 2. Why it computes the desired quotient

If $RqZ=0$, the transcendental part of $dZ$ is a finite sum of triangle cycles $T_K$. Call precisely the fields with $T_K\ne0$ active for that representative. For counting active fields always take the representative consisting just of the exceptions. In each copy choose a vertex $o$, prepend it to every triangle of $T_K$ and drop repeats. Since $\partial h_o+h_o\partial=1$, the resulting tetrahedra have boundary $T_K$. Append $t_K$ last and subtract those five-words from $Z$. Their extra faces are algebraic. The remaining boundary $B$ lies in $P_4(k)$ and already bounds over $E$. Use injectivity of $P_4(k)/dP_5(k)\to P_4(E)/dP_5(E)$ from [Descent §1](../campaign14/Descent.md#1-gluing-along-subfields) to subtract a chain over $k$ with boundary $B$. For algebraically closed $k$ one can instead evaluate the entire adjusted chain at a closed point of a finitely generated $k$-model inverting the finitely many denominators and nonzero differences. This also explains the good-point test in the implementation. We have constructed a closed lift.

If the projection of a closed chain equals $qdU$, subtract $dU$. What remains is a closed chain supported in $A$. It bounds by [Descent §2](../campaign14/Descent.md#2-arbitrarily-many-words-with-an-algebraic-face). Explicitly the moving groups have separately zero transcendental boundary. Subtract a good constant evaluation in each group and fill the resulting cycle over its rational field. Fill the remaining constant cycle over $k$. The converse follows by projection. Thus under the stated inputs
$$
 D(E)\simeq\ker R/\operatorname{im}(qd).
$$
All operations used here involve finite chains. The argument for $A$ uses the field vanishing results for existence and gives no bound on the size of those fillings. In particular constructing the closed lift and filling it are different operations.

## 3. An extension and two simplifications

The same proof works with a relatively algebraically closed base $k\subset E$ in place of the algebraic constants whenever the two vanishings for $k,k(t)$ and the four-row quotient injection hold. Relative algebraic closure guarantees that a nonconstant ratio is transcendental. One may change the base for an individual proof only after establishing these hypotheses. With algebraically closed constants, enlarging the ambient field by constants in the original problem is justified by finite definition and the separate injectivity assumption on $D$.

Any dependence among the reduced columns of a proper subset of a proposed minimal counterexample splits off a smaller cycle. Subtract a multiple clearing one coefficient. Both resulting supports shrink. Thus one may restrict a support induction to **circuits**, with a unique dependence up to scale and every coefficient nonzero. Likewise, a word in a rational field whose reduced image is already zero can be removed using just its own closed lift. A minimal failure of size greater than one has neither property. These statements concern dependence on all edges, including edges absent from the target support.
