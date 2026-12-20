# Two ways to treat arbitrarily long sums

These arguments concern the cycle $Z$ of [Motion](Motion.md). They are sufficient criteria. They do not prove that every cycle admits one of the decompositions. Keep $k=E\cap\overline{\mathbb Q}$ in a chosen algebraic closure, and use [Comparison §5](../campaign6/Comparison.md#5-other-consequences-and-limits) for rational fields over $k$ by finite definition.

## 1. Gluing along subfields

**Claim.** Suppose a cycle is a sum of chains over at most three subfields of $E$, each purely transcendental over $k$. The chains need not be separately closed. Then the cycle bounds. The same holds for any finite number of such fields if the matching of their boundary rows can be arranged along a graph in which no edge lies on more than one simple cycle.

We give details about the field input, as equality in the free symbol space is stronger than equality in a Bloch group. Write $B(F)=P_4(F)/dP_5(F)$ and $V(F)=F^\times\otimes\mathbb Q$. Over characteristic-zero fields use the natural exact sequence

$$
 0\longrightarrow K_3^{(2)}(F)_{\mathbb Q}
 \longrightarrow B(F)\xrightarrow{\partial}\bigwedge^2 V(F)
 \longrightarrow K_2(F)_{\mathbb Q}\longrightarrow0 .
$$

This is [Suslin, §§1, 5](https://www.maths.dur.ac.uk/users/herbert.gangl/Suslin_K3_Bloch_group.pdf) in rational coefficients with Matsumoto's presentation, as summarized in [Kupers–Rudenko–Sierra, p. 3](https://arxiv.org/pdf/2606.23863#page=3). Indeed $[x]+[1/x]$ and $[x]+[1-x]$ are torsion by Suslin's lemmas 1.2–1.5. Their images give the two generating sign symmetries, and inverting the last two appropriate arguments of the standard five-term relation gives the deletion formula of [Endpoints §1](../campaign13/Endpoints.md#1-signs-and-specialization). Every five-word admits this normalization. Reversing the sign of the wedge map has no effect on the argument.

Here are the exact consequences used.

* $B(I)\to B(E)$ and $K_2(I)_{\mathbb Q}\to K_2(E)_{\mathbb Q}$ are injective for any subfield $I$. For finite extensions use rational K-theory transfer after restriction, whose composite is the degree, on $K_2$ and $K_3^{(2)}$, and injectivity of exterior squares of vector spaces. For general extensions any equality involves only finitely many elements. Present it by five-term and signed relations, or by Steinberg relations and multiplicative identities for $K_2$. Specialize the finitely generated $I$-algebra of their coordinates at a closed point, inverting every denominator and required nonzero difference first. The residue field is finite over $I$, and the equality still holds.
* The kernel of $\partial$ in $B(k(t_1,\ldots,t_m))$ comes from $B(k)$ by iterating [Rudenko, Corollary 4.2](https://arxiv.org/pdf/1511.00520#page=18). For infinitely many variables every expression here uses a finite subset.
* For finitely many subfields $F_i$, $\bigcap_i V(F_i)=V(\bigcap_i F_i)$ inside $V(E)$. Clear rational denominators and then take a common power to remove all roots of unity from the equalities. Exterior squares also preserve these intersections, by choosing a basis for a pair of subspaces adapted to their intersection and iterating.

Let $F_i$ be the vertex fields and write $Z=\sum Z_i$. Arrange $dZ_i$ as signed divergences of edge labels $b_{ij}\in P_4(F_i\cap F_j)$. This is always possible on the complete graph. For each row, connect its nonzero contributions to one of them as a hub and transfer their coefficients with signs. A ratio in a row defined over both fields lies in their intersection since the six transforms and inverses are rational over $\mathbb Q$. A common orientation can be chosen for each row.

In $B(E)$ this edge assignment has zero divergence at every vertex. On a graph with the stated property every bridge carries zero, and each cycle carries one common class in cyclic orientation. For instance subtract the fundamental cycle of each non-tree edge with its coefficient. These cycles have disjoint edges and the remaining flow on a tree vanishes by successively removing leaves.

Take such a common class $\alpha$. Its exterior image lies in $\bigwedge^2 V(I)$ with $I$ the intersection of **all** fields on the cycle. Its $K_2$ image is zero over $E$, hence over $I$. Choose $b\in P_4(I)$ with that exterior image. Over one vertex field the difference $\alpha-[b]$ has zero exterior image and thus comes from $B(k)$. Add a representative over $k$ to $b$. Now subtract this same $b$ from the edge labels around the cycle. This changes no divergence even as free signed words. Every resulting edge label is zero in $B(E)$, hence bounds over its own intersection field by injectivity. Pick such a finite filling on each edge. Subtract their signed divergences from the $Z_i$ to make each closed without changing their sum. Each vertex cycle bounds over $F_i$. This proves the claim, including the complete graph on at most three vertices.

## 2. Arbitrarily many words with an algebraic face

**Consequence.** A cycle bounds if all but at most **three** of its five-words have some algebraic four-point face. A face here counts even if killed by its stabilizer. The number of different transcendental coordinates can be arbitrarily large.

Separate out the wholly algebraic words. Group each remaining word having an algebraic face by the rational field $K=k(t)$ of its normalized coordinates. By [Four §1](Four.md#1-rows-and-fields), every transcendental face of this word generates **that very field** over $k$. Different groups have disjoint transcendental rows. Call a group active if its total boundary has a nonzero transcendental part.

For an inactive group its boundary lies over $k$. Evaluate the group at a value of $t$ in $k$ avoiding the finitely many collisions and poles. The difference from its evaluation is a cycle over $K$ and bounds there. Replace the group by its evaluation. This strictly decreases the number of such groups and does not change the homology class of the sum.

An active group has at least **four** distinct surviving transcendental rows. To see this, project its zero exterior boundary to the wedge of the degree-zero divisors on $\mathbb P^1_k$ by taking orders at the rational points, on the linear functions at issue. Equivalently discard the coordinate at infinity and use the finite valuations. A linear symbol with pole $a$, zero $b$ and value 1 at $c$ gives

$$
 (e_b-e_a)\wedge(e_c-e_a).
$$

This is the oriented triangle on $a,b,c$ in the exterior square of the free vector space on the points. The identification with the finite valuation calculation sends $e_i-e_\infty$ to the finite basis vector $e_i$. Different signed rows give different unordered triples. Each edge of a surviving triangle needs another triangle, and a distinct triangle shares at most one edge. Thus at least four triangles are needed.

All these rows must occur in the at most three exceptional words. Two distinct ones occur in a single exceptional word, defining that word over $K$. Two different active groups cannot select the same word. Indeed a row generating the first field would be defined over the second, and conversely. This gives at most three active groups.

* With none, use [Four](Four.md).
* With one, its selected word is known over $K$ and at most two other exceptional words remain. Apply the propagation estimate of [Four §2](Four.md#2-a-two-word-estimate) after collecting signed classes. In this application use only the exceptional words as the unknowns. Known terms can be moved to the known sum whenever definitions coincide.
* With two, the one possible remaining word has at least three surviving transcendental rows, each defined over one of the two fields by cancellation. Two belong to the same field and determine the word.
* With three, each exceptional word has already been assigned.

After these steps §1 applies. This criterion does not assume that removing all the algebraic-face words leaves a cycle.

## 3. Averaging over a finite Galois group

This separate argument assumes [the natural field comparison and finite transfer of Endpoints §4](../campaign13/Endpoints.md#4-field-input-and-audit-boundary). Let $L/F$ be finite Galois with group $G$. Choose subgroups $H_i$ whose fixed fields satisfy $D(L^{H_i})=0$. One may for example take intermediate fields purely transcendental over number fields. Let

$$
 e_i=|H_i|^{-1}\sum_{h\in H_i}h,\qquad A=\sum_i e_i\in\mathbb Q[G].
$$

**Claim.** Every closed chain $Z$ in $\sum_i e_i P_5(L)$ bounds over $L$. More generally a computable projector $P$ onto the common kernel gives $[Z]=[PZ]$ for every cycle. If the cycle came from an intermediate field, vanishing descends to that field by rational injectivity.

Indeed each $e_i$ has zero image on $D(L)$ by Galois descent. In the regular representation the $e_i$ are orthogonal projectors individually. The kernel of $A$ is the intersection of their kernels because $\langle Av,v\rangle=\sum_i\|e_i v\|^2$. Let $P$ be the orthogonal projection onto this kernel. It is rational by the Gram matrix formula and commutes with right translations, so is left multiplication by an element of $\mathbb Q[G]$. Set $T=(A+P)^{-1}$ in the same representation. Thus

$$
 Pe_i=e_iP=0,\qquad 1-P=TA=AT
$$

in the group algebra itself, hence on chains and on homology. In particular $P$ is the identity on homology and annihilates each summand in the claim. This argument never takes the homology class of a nonclosed part. Successive subtraction of the different averages could fail because they need not commute.

For example, one can take any finite family of rational fields inside a common finite extension of $F$, each containing $F$, and pass to a common Galois closure. Any cycle whose words are individually defined over members of this family bounds. No restriction on the graph of cancellations is needed in this situation. One may also allow an invariant sum of words in place of each individually defined word.

**A cubic example.** Over $\mathbb Q(t)$ take the splitting field of $X^3-tX+1$. The rational function $t=x^2+1/x$ has degree three, so the polynomial is irreducible. Its discriminant $4t^3-27$ is nonsquare, giving group $S_3$. The three root fields are rational, while the discriminant field is the function field of the smooth cubic $v^2=4t^3-27$. Every cycle assembled from the three root fields bounds. For arbitrary words the projector still leaves the alternating component. Declaring the discriminant field solved would add the order-three subgroup, but its vanishing is not an input here.

[trace.py](trace.py) checks all nonempty subsets of point stabilizers in $S_3,S_4$ and three nested choices in the Klein four group, plus the additional-subgroup control in $S_3$. For the full point-stabilizer lists the remaining dimensions in the regular representations are 1 and 14. These are **not dimensions of motivic cohomology**. The control checks the group algebra identity only.

## 4. Where the methods stop

The graph argument can leave simultaneous cycle values on a shared edge. The Galois argument can leave a nonzero chain in the common kernel. The support argument leaves a minimal relation with at least five nonalgebraic words, of which at least four have no algebraic face. These are necessary difficulties for a surviving example, not evidence that any such cycle fails to bound. No step above gives a decreasing measure on all such relations.
