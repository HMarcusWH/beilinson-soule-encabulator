# From a weight-two class to a finite projective matching problem

Research argument for review, 20 December 2026. All vector spaces are over $\mathbb Q$. Throughout, $F$ has characteristic zero. The target in this note is precisely $H^0(F,\mathbb Q(2))=CH^2(F,4)_{\mathbb Q}$. No claim about the full Beilinson–Soulé conjecture or about priority is made.

## 1. Statement

Let $C_k(S)$ be the vector space of oriented $k$-element subsets of a finite set $S\subset\mathbb P^1(F)$. We index by **number of points**. Write $d$ for alternating deletion, with first sign positive. Quotient by projective identifications, preserving the permutation sign. Thus an odd stabilizer kills a generator. Write $\pi_k$ for this quotient, $J_k(S)=\ker\pi_k$, and $P_k(S)=C_k(S)/J_k(S)$. In identifying two subsets the projectivity need only carry one onto the other. It need not preserve $S$. We have $dJ_k\subset J_{k-1}$. Write $P_k(F)$ for the union over finite sets. No new equality between old generators appears on enlarging $S$.

**Proposed reduction.** There is a surjection

$$
\underset{S}{\operatorname{colim}}\,
\frac{J_4(S)\cap\ker d}{dJ_5(S)}
\simeq
\frac{\ker(d:P_5(F)\longrightarrow P_4(F))}{dP_6(F)}
\twoheadrightarrow CH^2(F,4)_{\mathbb Q}.
$$

In fact the second map also kills differences of endpoints of semilocal families of closed projective chains. In particular, proving the left hand side zero would suffice. The converse has not been established here.

This replaces the unknown support of a class by a finite collection of **four-point identifications whose ordinary triangular boundary vanishes**. Each instance has a finite linear test. A nonzero answer at a single support can disappear on enlarging the support. Section 6 gives such an example.

## 2. Passing from the field to semilocal simplices

Write $A_m$ for the coordinate ring of the algebraic simplex $\sum_{i=0}^m t_i=1$ over $F$, localized at the multiplicative set of elements nonzero at every vertex. Restriction gives a simplicial ring. Below $H_i$ always means simplicial homology in the $m$ direction, with alternating face differential $\partial$.

We use two external inputs.

1. G. Garkusha, [Semilocal Milnor K-theory](https://arxiv.org/pdf/2007.09044), Remark 3.2 and Theorem 3.5(3). With $K_m=K_2^M(A_m)\otimes\mathbb Q$ we have $H_3(K_\bullet)\simeq H^0(F,\mathbb Q(2))$. The index is $3-p$ for $p=0$. The naive symbol description applies because $F$ is infinite. For the conventional comparison with higher Chow groups see [P0](../proofs/P0-Qt-positive-control.md).
2. B. Mirzaii and F. Y. Mokari, [Bloch-Wigner theorem over rings with many units II](https://arxiv.org/pdf/1108.5452), §3 before Theorem 3.1 and Example 5.5(ii). We use the five-term presentation and the isomorphism $B(F)\to B(A_1)$ on ordinary Bloch groups. Here $A_1$ is a semilocal domain over the infinite field $F$, with fraction field $F(t)$. Only this one-variable instance of Bloch-group invariance is needed. The rings $A_m$ have many units since they are semilocal with infinite residue fields.

For a ring $A=A_m$, let $U=A^\times\otimes\mathbb Q$, $W=\bigwedge^2 U$. Define $P_4(A)$ and $P_5(A)$ by normalized projective configurations, modulo alternating permutations. Each ordered configuration is normalized at its first three entries to $(\infty,0,1)$, with remaining entries $x$ or $(x,y)$. Require that $x,1-x$ and, if present, $y,1-y,x-y$ are units. Equivalently every pair of sections is disjoint at all vertices. The determinants used in every renormalization are then units, so permutations and deletion make sense over $A$. At $m=0$ this gives exactly the projective groups of Section 1.

There is a complex of simplicial vector spaces
$$
P_5 \xrightarrow{d} P_4 \xrightarrow{\delta} W\longrightarrow K\longrightarrow 0,
\qquad \delta[x]=x\wedge(1-x).
$$
Indeed $x\mapsto 1/x$ and $x\mapsto 1-x$ reverse the sign of $\delta$ since $-1$ is torsion. These generate the action on the cross-ratio and its kernel in the permutation group is even. For $(\infty,0,1,x,y)$ put $s=(1-x)/(1-y)$ and $t=ys/x$. The deleted arguments in order are $1/t,1/s,y/x,y,x$. Hence the image in $P_4$ is
$$
[x]-[y]+[y/x]-[t]+[s].
$$
This is exactly the image of the ordinary five-term relation after alternating. Thus $\delta d=0$, $\operatorname{coker}\delta=K$ by the symbol presentation, and $B'=\ker\delta/\operatorname{im}d$ is a quotient of the ordinary rational Bloch group in every simplicial degree. To see the last point, any lift of a $\delta$-cycle to the free symbol space has the very same zero wedge. The ordinary relations map into $\operatorname{im}d$.

It follows that every element of $B'_1$ comes from a constant in $B'_0$. A constant two-simplex has that constant as boundary, since $1-1+1=1$. Therefore $H_1(B')=0$. No invariance in degree two of $B'$ has been assumed.

## 3. Acyclicity and the degree shifts

The simplicial sets of units, of admissible single entries, and of admissible pairs each have fillers for all compatible full boundaries. Here is the ring argument. On any face the localization induced from $A_m$ equals its own vertex localization. Extend a denominator from that face and adjust its value at the missing vertex by adding a multiple of the corresponding barycentric coordinate. The same argument works on intersections. Compatible functions on the faces glue to a lift in $A_m$. In attaching the next face, the discrepancy vanishes on each previously attached intersection. In the coordinate ring of this face it is therefore divisible by the product of the preceding face coordinates. These are distinct prime factors in a localized polynomial ring, or units in the zero-dimensional case. Lift the quotient and correct by that product, preserving all preceding faces. The two endpoints of an edge can also be interpolated directly. Lift tuples coordinatewise. The required inequalities hold at all vertices, which is exactly the unit condition here. The degree-zero sets are nonempty.

Boundary lifting implies contractibility of each simplicial set, for instance by the boundary inclusions criterion for a trivial fibration to a point. The free rational spaces on admissible entries and pairs therefore have only $H_0=\mathbb Q$. Taking the alternating summand is exact by averaging over the finite permutation groups. It kills $H_0$ since permutations act trivially there. Consequently $P_4,P_5$ are acyclic including degree zero. The simplicial **group** of units has zero homotopy groups, hence its normalized chain complex is acyclic including degree zero. Rationalization preserves this. By Eilenberg–Zilber and the alternating direct summand, $W$ is also acyclic.

Put $R=\operatorname{im}\delta$, $L=\ker\delta$, $I=\operatorname{im}d$, $Y=\ker(d:P_5\to P_4)$. The long exact sequences give

$$
\begin{aligned}
0\to R\to W\to K\to0 &\quad\Rightarrow\quad H_3K\simeq H_2R,\\
0\to L\to P_4\to R\to0 &\quad\Rightarrow\quad H_2R\simeq H_1L,\\
0\to I\to L\to B'\to0 &\quad\Rightarrow\quad H_1I\twoheadrightarrow H_1L,\\
0\to Y\to P_5\to I\to0 &\quad\Rightarrow\quad H_1I\simeq H_0Y.
\end{aligned}
$$

In particular $H_0Y=Y(F)/\partial Y(A_1)$ surjects onto the target. For every $v\in P_6(F)$ the cycle $dv$ is zero in $H_0Y$. Normalize a six-tuple and an odd reordering of the same tuple. Interpolate the last three entries linearly between these normalized tuples. Only the two endpoints have to be admissible. Applying $d$ gives a path in $Y$. The two boundaries differ by twice $dv$, and coefficients are rational. This proves the second arrow in Section 1.

For clarity, an arbitrary class represented in $K_3$ by a cycle lifts to $W_3$. Its boundary lifts from $R_2$ to $(P_4)_2$. The new boundary lies in $L_1$. Its image in $B'_1$ is the boundary of a constant two-simplex. Subtract the boundary of a lift of that simplex in $L_2$ to get into $I_1$. Lift there to $(P_5)_1$ and take the boundary in $Y_0$. This explains the surjectivity constructively at the level of existence of lifts. The comparison with a raw cubical prime ideal is an external isomorphism. The code does not perform that conversion.

## 4. The finite correction test

Fix a nonempty finite $S$. A closed class of five-point configurations has a lift $z\in C_5(S)$ with $b=dz\in J_4(S)$ and $db=0$. A change of lift modifies $b$ by $dJ_5$. Every such $b$ occurs, because exterior multiplication $h_p$ by any label $p\in S$ satisfies $dh_p+h_pd=1$, including on tuples containing $p$ where the repeated wedge vanishes. Take $z=h_p b$.

The original projected cycle bounds using $S$ exactly when one can solve
$$
w\in J_5(S),\qquad dw=b.
$$
Indeed $d(z-w)=0$ gives the explicit filling $u=h_p(z-w)$, and conversely $z-du$ is such a $w$. This proves the first isomorphism of Section 1, already at each finite stage. The identifications commute with inclusions and filtered colimits are exact. In particular no assumption on a uniform support bound is needed for the surjection.

**Connection with Campaign 4.** This uses the same alternating deletion identity as [the signed cone](../campaign4/Vanishing.md). The obstruction is precisely whether one can first change the lift to make deletion literally zero. The complexes carry different gradings. A five-point projective chain is not a degree-four cubical cycle by relabeling. A checked six-point filling kills the corresponding class via Sections 2–3. This gives a sufficient criterion for a representative by the zero cycle in the known family. It does not construct an explicit higher Chow chain connecting an input ideal to that representative.

**Two sufficient conditions without a support bound.**

- If a triple occurs in only one four-set which can occur in $J_4$, its coefficient in a closed $b$ must vanish. Such four-sets can be removed repeatedly. If all disappear the test succeeds.
- Write $b=\sum_g(g-1)v_g$ using finitely many projectivities and oriented four-chains. If the subgroup they generate has a finite nonempty orbit $T$ on $\mathbb P^1(F)$, average $h_p$ over $p\in T$. The resulting $h$ commutes with the subgroup. Then $w=hb=\sum_g(g-1)hv_g\in J_5(S\cup T)$ and $dw=b$. This includes all matchings that can be implemented with a common fixed point. In particular the argument works over arbitrary supports when all matching transformations are affine in a single chart.

### A further test using triangles

For a finite presentation $b=\sum_g(g-1)v_g$, collect equal projectivities and remove the identity. Fix an orientation for each triple. For each distinct pair $(g,T)$ with triple $T$ in the support of $dv_g$, form the column $g[T]-[T]$ in the ordinary oriented triple space. If these columns are independent then $b$ is correctable, even if the group has no finite orbit. Indeed $db=0$ gives a dependence with coefficients exactly the coefficients of $T$ in $dv_g$. Independence forces all of them to vanish. Now choose an auxiliary $p$ and take $w=\sum_g(g-1)h_pv_g$. Then $dw=b$, using at most $S\cup\{p\}\cup\{gp\}_g$. A forest on the unoriented triples with one edge for each such column suffices by successively considering leaves. Signs at the endpoints do not affect that proof. Parallel edges count separately and loops are excluded from a forest.

For example this proves correctability whenever all the matching transformations belong to a free subgroup of $\operatorname{PGL}_2(F)$. Expand transformations into a free basis using $(gh-1)v=(g-1)hv+(h-1)v$ and $(g^{-1}-1)v=-(g-1)g^{-1}v$, allowing finitely many intermediate labels. Each unordered triple has trivial stabilizer in this subgroup. Its stabilizer injects into a finite permutation group by sharp triple transitivity, and free groups are torsion-free. Thus the graph on each orbit is a subgraph of a Cayley tree. This is a sufficient condition on an available matching presentation. A general subgroup need not be free.

## 5. When can one new label help?

**Finite candidate lemma.** Let $S$ contain at least five labels and suppose a vector $b$ supported on $S$ belongs to $dJ_5(S\cup\{t\})$ but not $dJ_5(S)$. Enumerate the finitely many nonidentity maps $g$ taking some ordered triple in $S$ to another ordered triple in $S$. Write $k=|S\cap gS|$. Then $t\notin S$ must lie in one of the following sets for at least one such $g$.

| Condition | Allowed new labels |
|---|---|
| $k=3$ | $gS\cap g^{-1}S$ |
| $k\ge4$ | $gS\cup g^{-1}S\cup\operatorname{Fix}(g)$ |

**Proof.** Some generating identification of five-sets must involve $t$. Of its five source-target pairs at most two touch $t$, so three old pairs determine $g$. If exactly three old points map into $S$, the new point must be both the image and the preimage of an old point. Otherwise it can also be fixed. The identity map contributes zero. The list includes odd stabilizers and any nonidentity projectivity has at most two fixed points. Conversely for each candidate we compute the actual identifications and solve the correction equation. Inclusion in the list alone is insufficient. ∎

In particular an independent transcendental label cannot help. This persists for any succession of algebraically independent new labels. A simultaneous extension by dependent labels is a different question. There is also a statement over a fixed field for any number $m$ of new points. A generic $m$-tuple outside finitely many proper incidence loci preserves every old defect. To see it, take the labels successively transcendental. At the last step no generator involving the last label can arise, by the triple argument. All the equality and inequality tests on finite tuples are given by rational expressions with denominators nonzero on the configuration space. Hence this generic behavior holds on a nonempty Zariski open. A search that adds points in general position systematically misses the needed relations.

## 6. A failed lift and its repair

Index $S=(\infty,0,1,-8,-5,-2,3)$ from zero and abbreviate an increasing tuple by its digits. The engine found
$$
z=-[01245]+[01246]+[01256]-[01345]+2[02345].
$$
Here $b=dz\in J_4$, and the coefficient at $0125$ is $2$. On this support $J_5$ is one-dimensional, generated by $[01345]+[02456]$. Its boundary has zero coefficient at $0125$. Evaluation there proves impossibility over $S$. The projected cycle space has dimension seven and the six-point boundaries have rank six.

Append label $7=-1$. Now $u=-[012467]$ works. Explicitly $z-du$ is in $J_5$ by the projective orbit checks. The eight-point space has 15 closed dimensions, all filled. Enumerating all images of triples gave 6,430 distinct nonidentity projectivities and 403 candidate extra rational points. Of these 266 give at least one nonzero identification generator involving the new point. Precisely
$$
-14,\quad -4,\quad -3,\quad -1,\quad 2,\quad 4,\quad 7
$$
permit a correction of this $b$ over $\mathbb Q$. This is an exhaustive **one-point** statement for this example. The example is a control for the finite-support method, with no claim of a nonzero motivic class. See [the calculation](saturation.py) and [the output](extensions.json).

## 7. Elliptic incidence tests

For $a=0,1$ let $E_a$ have equation $y(y+a)=x^3-x$ and work over its function field. Start with
$$
(\infty,0,1,x,y,l,r,h),\qquad l=x-1,\quad r=x+1,\quad h=x(x-1).
$$
Append $y/h$ for E32 ($a=0$), or $y+1$ for E37 ($a=1$). The stored E32 chart scales all finite labels by $h$ to clear the denominator. This is a projective change of variables. Put $v=y$ on E32 and let $v$ be the ninth point on E37.

These tuples retain the curve equation in their ordered four-point matches. Write $[a,b,c,d]_{\rm cr}$ for the coordinate of $d$ after taking $a,b,c$ to $\infty,0,1$. In particular $[\infty,b,c,d]_{\rm cr}=(d-b)/(c-b)$. The following equalities force the indicated formulas when the first three labels are fixed.

| Equality of normalized coordinates | Consequence |
|---|---|
| $x=[\infty,x,l,0]_{\rm cr}$ | $l=x-1$ |
| $x=[\infty,r,x,1]_{\rm cr}$ | $r=x+1$ |
| $x=[\infty,0,l,h]_{\rm cr}$ | $h=xl$ |
| $y=[\infty,v,y,1]_{\rm cr}$ for E37 | $v=y+1$ |
| $[\infty,0,h,y]_{\rm cr}=[\infty,0,v,r]_{\rm cr}$ | $yv=hr$ |

The left entries $x,y$ are themselves normalized coordinates. Thus a rational one-parameter deformation preserving **these particular ordered matches** would give a rational map from the projective line to the smooth projective elliptic curve. Such a map is constant by properness and Riemann–Hurwitz in characteristic zero. In particular there is no such path from the generic point to a number-field point. A smaller subset of matches on an individual chain can behave differently.

The full finite test nevertheless succeeds. For E32, $J_4$ has dimension 24, its closed subspace has dimension six, and the rank of $dJ_5$ is six. For E37 the numbers are 26, five and five. Both include two more independent closed label discrepancies than the corresponding experiments with free $x,y$. The larger projected five-point cycle spaces have dimensions 53 and 54 respectively. The cone argument and the verified corrections together cover every vector in those spaces, including arbitrary rational linear combinations. The numbers are dimensions in the presentation before passing to motivic cohomology.

## 8. Reduction to triangles with two fixed points

There is a further uniform simplification. Work on the whole projective line, with all chains still finite. Let $J_k^{\rm aff}$ be the span of differences $gv-v$ for affine transformations, and let $\rho(t)=1/t$. Consider triangles $c\in C_3$ satisfying

$$
dc=0,\qquad c\in J_3^{\rm aff},\qquad \rho c=-c .
$$

**Claim.** Every class of closed projective five-point chains modulo six-point boundaries has a representative $\pi_5 h_\infty h_0 c$ with these three properties. In particular these triangles still surject onto the weight-two target under the proposed reduction. Conversely each such triangle gives a closed projective chain. The support may grow.

**Proof.** Write $b=dz\in J_4$. Decompose $b=A+e$ with $A\in J_4^{\rm aff}$ and $\rho e=-e$. One way to see existence is to telescope generator differences, since the affine group and inversion generate the projective group. Here is a canonical formula without searching for matching maps. For a four-set $q$ with its orientation define
$$
M(q)=\tfrac14\sum_{a\in q,\ a\ne\infty} (t\mapsto t-a)_*q,\qquad
N(q)=\rho M(q)+\tfrac14{\bf1}_{\infty\in q}\,q.
$$
The second formula averages the four choices of vertex to move to infinity. For a projectivity taking $q$ to $q'$, each corresponding choice gives outputs related by an affine map, since the conjugated change of charts fixes infinity. Orientations are transported throughout. Therefore $N(b)\in J_4^{\rm aff}$. Also $b-M(b)-\tfrac14\sum_{\infty\in q} b_q q\in J_4^{\rm aff}$ by translations. Take $e=(1-\rho)M(b)$ and $A=b-e$.

Set
$$
c=\tfrac12 de=-\tfrac12 dA,\qquad
w=h_\infty A+\tfrac12(h_\infty+h_0)e .
$$
Then $c$ satisfies the three conditions. The first term of $w$ belongs to $J_5^{\rm aff}$ because $h_\infty$ commutes with the affine group. The second is anti-invariant under $\rho$, hence belongs to $J_5$ over $\mathbb Q$. By the cone identity,
$$
b-dw=(h_0-h_\infty)c=d(h_\infty h_0c).
$$
Thus $z-w-h_\infty h_0c$ is literally closed and bounds by the ordinary cone. Conversely $h_\infty c\in J_4^{\rm aff}$ and $h_0c=-\rho h_\infty c\in J_4$, giving the asserted closure. ∎

The [rational replay](triangles.py) verifies the decomposition on the seven-point counterexample before using its extra point. The [record](triangles.json) has 100 nonzero oriented triples and 40 surviving five-sets before projective identifications. It illustrates the cost of the simplification. The intermediate description has fewer kinds of constraints and may be much longer than the original chain.

A sufficient remaining problem is to find $w'\in J_5$ with $dw'=(h_0-h_\infty)c$ for every triangle combination satisfying those conditions. This narrows the kind of input needed for a general proof. Inversion here acts on projective labels. Its sign does not identify it with the elliptic involution in Campaign 4.

## 9. Outstanding issue

A sufficient theorem would give every finite $S$ and every closed $b\in J_4(S)$ a finite extension $S'\subset\mathbb P^1(F)$ and $w\in J_5(S')$ with $dw=b$. The seven-point example excludes $S'=S$ as a general rule. Section 5 excludes choosing independent new variables as a general repair. Neither excludes carefully dependent extensions. One can also use paths in $Y(A_1)$ or the possible kernel of $H_1I\to H_1L$ without proving this stronger theorem. There is no bound here on the number of required labels or proof that a finite repair always exists.

The source theorems in Section 2 are external inputs to the proposed deduction. The deduction and its scope require mathematical review. Computations certify finite linear statements only.
