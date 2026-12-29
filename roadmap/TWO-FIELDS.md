# BS105–106 · Independent rational fields on the two sides

28 December 2026 · Research proof for review · [Linear changes](LINEAR-LAYERS.md) · [Replay](two_fields.py)

Let $k=\overline{\mathbb Q}$ and let $E$ be the function field of any smooth connected projective curve over $k$. Take a finite complex carrying an integral four-cycle. Consider a flat matrix labeling over $E$ of any rank with a cut of the following kind.

- The retained arrows lie on two sides, with matrices over $K_0=k(f)$ and $K_1=k(g)$ respectively after choices of vertex frames. Here $f,g\in E$ are nonconstant.
- The equations for the crossing arrows are precisely $L_e X_v=X_u R_e$ for a finite directed graph of unknowns, with $L_e$ transports from the first side and $R_e$ from the second. Reversing an edge uses inverses. Allow an edge with $u=v$ and identity transports.

Examples are a bipartition of a triangulation and the deletion of all edges of one fixed size in [the cube source](LINEAR-LAYERS.md#3-a-fixed-source-for-the-rank-question). The crossing matrices themselves may be arbitrary over $E$ subject to flatness.

**Theorem.** The stable primitive weight-two value is zero. This applies when $k(f,g)=E$ has positive genus and even when the two sides together cannot descend to a rational field by changes of frame. In the least failing weight the same proof applies to $n$-cycles with $n\ge 2q$ under the hypotheses of [LINEAR-LAYERS §1](LINEAR-LAYERS.md#1-a-linear-change-preserves-the-selected-class).

## 1. Rectangles of compatible systems

Write $v(A,B)$ for the value with the two sets of retained arrows $A,B$. Work over a common extension. The crossing system has an invertible solution exactly when the two graph representations given by $L,R$ are isomorphic. By the linear change theorem, $v$ is independent of the chosen isomorphism. If all four corners exist, then
$$
 v(A,B)+v(A',B')=v(A,B')+v(A',B). \tag{1}
$$
Indeed take a direct sum of the two systems on the left. Permuting summands at every vertex of the second side of the right-hand sum puts its retained data in exactly the same order. Its crossing matrices give another invertible solution to the same linear system at double rank. Apply the linear change theorem and additivity of primitive evaluation. This step uses actual isomorphism, including extension data. Equality of traces on the graph would not suffice.

## 2. A nonconstant common field

Suppose $K_0\cap K_1$ contains a nonconstant $h$. Choose a finite Galois closure $N/k(h)$ containing $E$. Let $H_i$ fix $K_i$ in that Galois group and put $H=\langle H_0,H_1\rangle$. The isomorphism class of the graph representation over $N$ is fixed by both $H_i$, since it has a model on each side. Thus all pairs $(aA,bB)$ with $a,b\in H$ admit invertible gluings over $N$. Put $v_{ab}=v(aA,bB)$.

The mean over $b$ with $a=1$ is fixed by $H_0$, since the Galois action permutes the terms and fixes the first side. It is zero. Indeed rational invariants on the K-group come from $K_0$ by transfer, restriction respects weights, and the indicated weight vanishes on the rational field. The other mean at $b=1$ vanishes by $H_1$. All other row and column means are conjugates of these two. Average $v_{11}=v_{1b}+v_{a1}-v_{ab}$ from (1). All three means vanish. Rational restriction $E\to N$ is injective on the K-group, which proves the assertion.

## 3. Constant intersection

Suppose $K_0\cap K_1=k$. We verify that each graph representation is isomorphic to one fixed representation over $k$. Extend scalars to an algebraic closure of $E$. The product of general linear groups at the graph vertices acts by frame changes on the affine space of all arrow matrices. The two representations have the same orbit.

For each degree bound, take the subspace of polynomials of that degree or less vanishing on the orbit. It is defined over each $K_i$. Indeed substitute independent invertible changes of basis into the arrows and clear denominators. Coefficient comparison in the frame entries gives finitely many linear equations over $K_i$ for the polynomial coefficients. The unique reduced row echelon basis of the subspace therefore has entries in the intersection $k$. This holds in every degree, so the orbit closure is defined over $k$. It is irreducible since the frame group is irreducible. The orbit contains a nonempty open subset of its closure by [constructibility](https://stacks.math.columbia.edu/tag/054K). The $k$-points are dense even after extension. For example expand the finitely many coefficients of a polynomial in a $k$-basis and use the Nullstellensatz on each coefficient. Hence a $k$-point lies in the orbit, as claimed.

The isomorphism to this fixed graph system exists already over each $K_i$ by linear equations and the simultaneous determinant test of [§2](LINEAR-LAYERS.md#2-a-descent-test-with-no-rank-cutoff). Replace $f$ and $g$ on the two sides by independent variables $u$ and $w$. The retained arrows remain flat on their sides. The rational changes of basis to the constant graph system combine into a gluing over $k(u,w)$. The value there vanishes by rationality under the stated weight hypotheses. Now extend to $E(u,w)$ and specialize $u=f$, $w=g$ successively. Every denominator used by the constructed gluing is a product of nonzero one-variable denominators, and invertibility persists. Use the DVR argument of [§1](LINEAR-LAYERS.md#1-a-linear-change-preserves-the-selected-class) at each step. The resulting gluing and the original one give the same value. This proves the theorem without assuming the two functions are algebraically independent on the curve.

## 4. A family with joint elliptic trace field

Take $y^2=x^3+17$, the four-dimensional cube source, and cut on size four. Use any positive multiple $r$ of ten. Number ground colours $0,\ldots,4$ and matrix indices cyclically modulo $r$. On the two sides put $t=x,y$ respectively. For singleton $j$ use
$$
 A_j(t)=1+\sum_{\ell\equiv j\bmod5} w_\ell(t)e_{\ell,\ell+1},
 \qquad w_0(t)=t,\quad w_\ell(t)=1\quad(\ell\ne0).
$$
Use the same nonzero constant scalar on both sides for each size-two or size-three label, allowing different labels to have different scalars. All matrices here are independent of the other bits.

For a size-four edge missing colour $i$ use a diagonal matrix with entries $h_\ell$. Impose
$$
 w_\ell(x)h_{\ell+1}=h_\ell w_\ell(y)\quad(\ell\not\equiv i\bmod 5).
$$
The remaining edges of the index cycle form a forest. Put one at the start of each path and propagate. This solves every required square. Imposing the omitted edges as well would force $x=y$ by multiplication.

Within either side take the closed walk of length $r$ on singleton edges in cyclic colour order starting at colour zero. Each step toggles the first bit. Backward traversal negates the off-diagonal part since its square is zero. A term in the trace must stay still throughout or move forward $r$ times. In the latter case there are $r/5$ possible starting indices, all of colour zero. Thus the trace is
$$
 r+(r/5)(-1)^{r/2}t.
$$
The two traces recover $x,y$. The retained data on this cut cannot be put jointly over a rational subfield of $E$. But $k(x)$ and $k(y)$ have the common nonconstant function $x^3=y^2-17$, so §2 applies. This is a test of the two-field hypothesis. Other arguments can also kill special examples of this form.

## 5. What the finite checks do

~~~sh
python3 -IB roadmap/two_fields.py
python3 -IB roadmap/two_fields.py --engine /path/to/RE2
~~~

The second command uses [the same pinned checker](SPLIT-FILLINGS.md#3-exact-exterior-row-test). On rectangles of sizes $3\times2$, $5\times7$ and $9\times8$, the row and column sum relations leave deficits 2, 24 and 56. Adding (1) with a fixed base corner gives deficit zero in each case. The checker solves for the individual base corner and the code multiplies the solution back. These calculations are in the free rational space of corners. The Galois and gluing arguments justify imposing the relations.

At $(x,y)=(2,5)$ the program verifies 40, 80 and 200 active gluing equations at ranks 10, 20 and 50, tests the omitted edges, and multiplies the actual sparse words for the traces. The formula in §4 is the general proof. The remaining question is whether every needed class admits a decomposition into such cuts, the other proved families and boundaries. No such generation theorem is established here.
