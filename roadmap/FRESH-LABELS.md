# Six independent directions for a prescribed link translation

26 December 2026 · Research proof for review · [Generalized Jacobian](PAIR-LINK.md#1-divisors-with-a-condition-at-u) · [Good cubes](PAIR-LINK.md#2-the-graph-and-the-good-cubes)

Use $E/\overline{\mathbb Q}$ with origin $0$ and $U=[y]+[-y]$ with $y\ne0$, allowing a double point. Write $G$ for the generalized Jacobian with modulus $U$, $s:G\to E(\overline{\mathbb Q})$ for the ordinary sum and $e_x$ for the class of $[x]-[0]$ off $U$. In $G\times\mathbb Z/2$ use $h_x=(e_x,1)$, so $h_{-x}=-h_x$. An even vertex $(z,0)$ is good if $s(z)\ne0$. An odd vertex $(z,1)$ is good if $z$ is not any $e_x$.

## 1. Statement

Let $g\in G$ and take a finite-dimensional rational subspace
$$
      B\subset E(\overline{\mathbb Q})\otimes_{\mathbb Z}\mathbb Q
$$
containing the image of $s(g)$. Let $Z$ be a finite set of good vertices such that $Z+(g,0)$ also consists of good vertices. There exist six points $x_i$ outside $U$ such that

- $\sum_{i=1}^6 e_{x_i}=g$.
- Writing $\bar x_i$ for their images modulo $B$, the only rational relations among them are multiples of $\sum_i\bar x_i=0$.
- For every nonempty proper subset $I$ of the six indices, all vertices in $Z+\sum_{i\in I} h_{x_i}$ are good. On these intermediate translates, the even vertices can also avoid any fixed finite list of translation classes of pairs.

Enlarge $B$ to include any finite list of old points. The six directions are distinct up to sign and avoid the old list up to sign. Any rational linear map on $B$ extends over these six points with any prescribed values summing to its value on $s(g)$. This follows immediately from the relation statement. We allow $g=0$.

## 2. A linear system and the avoidance conditions

Represent $g$ by a degree-zero divisor $D$ off $U$. Write $L=\mathcal O_E(D+6[0])$ with its trivialization on $U$ from the divisor. Take
$$
         W=\{f\in H^0(E,L):f|_U\text{ is constant in this trivialization}\}.
$$
Riemann–Roch gives $\dim W=5$. The restriction to $U$ is onto before imposing constancy since $L(-U)$ has positive degree. A section with nonzero constant restriction has all its zeros off $U$ and the six zeros give the required sum in $G$. For double $U$, the restriction is taken on the entire scheme of length two, so the first derivative is included.

For $1\le k\le3$, let $A$ vary over ordered $k$ distinct points off $U$, also writing $A$ for their divisor. The restriction to $A+U$ is onto since $6-k-2>0$. Thus the sections of $W$ vanishing on $A$ form a vector bundle of rank $5-k$ on the space of these tuples. Its projectivization, the incidence of sections and ordered $k$ zeros, is geometrically irreducible of dimension $k+(4-k)=4$. In particular any proper closed condition on the tuples occurs over a subset of dimension at most three in $\mathbb P(W)$. We can also exclude a zero on $U$ and all multiple zeros. Indeed the former condition is a hyperplane. A double zero at a varying point off $U$ imposes two independent conditions for each point by the same restriction argument, giving dimension at most three.

**Good translates.** For $k\le3$ consider a vertex in $Z$ and add $h_{x_1},\ldots,h_{x_k}$ in order. With the preceding vertex good, all but finitely many choices of the next point yield a good vertex and meet the extra exclusions on even vertices, by [the one-step calculation](PAIR-LINK.md#5-moving-away-from-bad-vertices). The even origin exception there cannot occur on a path of good vertices.

The tests are constructible in the tuple. Indeed the ordinary sum determines the only candidate for a bad odd vertex. For a forbidden difference $d$ at an even vertex of sum $r$, the possible pairs are $[u]+[u+d]$ with $2u=r-d$. This adds only a finite cover. In each test equality of the two generalized divisor classes is a constructible condition. To see it explicitly, separate positive and negative divisors of equal degree off $U$ and first test equality of their ordinary sums. On this locus a function for the divisor difference can be obtained by repeatedly combining two points $a,b$ into $a+b,0$ on a plane cubic with origin a flex. Divide the chord through $a,b$ by the line cutting out $[a+b]+[-a-b]+[0]$, using tangents for repeated points. The common third intersection cancels. These functions are piecewise rational in the points. Testing the resulting ratio for constant restriction on $U$ uses values and, in the double case, first derivatives. Simultaneous zeros of numerator and denominator can be cancelled by taking their first nonzero local coefficients, with orders bounded by the degree of the products of lines.

Thus the bad tuples lie in a proper closed subset after taking closure. In fact at the first failed step the last choice has finite fibres over earlier good choices, so the full failed locus has dimension at most $k-1$. Apply the incidence bound to all these conditions and to all orders of the tuple.

For the other subset sizes start at the vertices in $Z+(g,0)$ and add the negatives of the complementary labels. Negation acts on the tuple space since $U$ is symmetric. This again excludes only proper closed subsets of the parameter space. Together with the prescribed total sum this proves all the desired geometric avoidances on a nonempty open subset of $\mathbb P(W)$.

## 3. Obtaining the rational independence

Choose a number field $K$ over which the curve, the divisors, the vertex data, the prescribed differences and points representing a spanning list of $B$ are defined. Enlarge it first if necessary so that the open subset in §2 is defined over $K$. Over that open subset the incidence of **ordered distinct pairs of zeros** is a finite étale cover of degree $6\cdot5=30$. Indeed the zero divisor is finite over the base by properness and finite fibres, and the zeros are simple. Taking ordered pairs and removing the diagonal gives the stated cover. Its total space is geometrically irreducible by §2.

Only finitely many torsion points of $E$ have degree at most 30 over $K$. As in [the volume argument](PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift), take two primes of good reduction of different residue characteristics. Over extensions of degree at most 30, the residue fields at either prime have bounded size. [Silverman VII.3.1](https://www.math.ens.psl.eu/~benoist/refs/Silverman.pdf#page=208) bounds the prime-to-residue-characteristic part of the order by injection under reduction. Combining the two primes bounds the full order. Exclude every ordered pair of zeros whose difference belongs to this finite set. This is a finite union of proper closed conditions as in §2, stable under Galois over the same $K$.

By [Serre, *Topics in Galois Theory*, Proposition 3.3.5](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf#page=39) and [Theorem 3.4.1](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf#page=40), some $K$-rational section up to scalar in the remaining open has irreducible ordered-pair fibre. More explicitly, take a primitive element for the function field of the cover over $K(\mathbb P(W))$. Shrink the open so its minimal polynomial gives this cover. This is possible by clearing denominators and restricting to where the powers of the element form a basis. Reducible specializations then lie in a thin set, which together with the removed proper closed subsets cannot cover $\mathbb P^4(K)$.

The Galois action on the six points is therefore doubly transitive. All differences $x_i-x_j$ for $i\ne j$ are nontorsion since each ordered pair is defined over a field of degree at most 30. Suppose $\sum_i c_i\bar x_i=0$. Galois over $K$ fixes $B$ pointwise. Average the relation over the stabilizer of any $i$ in the finite permutation group on the six points. Since this stabilizer is transitive on the other five and $\sum_j\bar x_j=0$, we get
$$
              \left(c_i-\frac15\sum_{j\ne i}c_j\right)\bar x_i=0.
$$
No $\bar x_i$ is zero. Otherwise its point in the rationalized elliptic group belongs to $B$ and is fixed by Galois, making all differences torsion by transitivity. Thus all coefficients equal their common average. This proves §1.

For explicit algebraic input, one may enumerate the $K$-rational sections up to scalar and check the conclusions using sufficient finite tests. Require six simple zeros off $U$, an irreducible ordered-pair fibre by number-field factorization, and nontorsion differences using the two reduction bounds. For example a common multiple of the group orders over the residue extensions of degrees one through 30 at both primes annihilates all possible torsion differences. The finitely many intermediate vertex conditions can be tested directly. Existence above guarantees termination, without giving a height bound for this enumeration.

## 4. Translating a link square to its inversion

Use a [good square](PAIR-LINK.md#2-the-graph-and-the-good-cubes) of axes $a,b$ with even vertices $e(V),e(W)$, suppressing the parity coordinate on these vertices. Take
$$
                        g=-e(V)-e(W).
$$
Translate its four vertices by $(g,0)$. The resulting oriented square is the inversion of the original square. Indeed the inverted square has base $-e(V)$ and axes $-a,-b$. Reversing both axes preserves the orientation and gives the base $-e(W)$ with axes $a,b$. This also works for an axis of order two.

Take $Z$ to consist of all four original vertices and put the old axis labels in $B$. Inversion preserves goodness. The six successive translations by $h_{x_i}$ therefore give six good three-dimensional prisms on the square, with all new axes distinct up to sign and different up to sign from its two axes. Each prism gives a quartic at the distinguished pair by [PAIR-LINK §3](PAIR-LINK.md#3-quartics-at-the-fixed-pair). The opposite square faces telescope. The lateral faces must still be accounted for. The construction by itself gives no cancellation of those faces or of the terms away from the distinguished pair.
