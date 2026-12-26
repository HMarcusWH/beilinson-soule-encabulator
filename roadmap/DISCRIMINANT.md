# Discriminant lines and a graph of chambers

26 December 2026 · Research proof for review · [One-point prisms](ONE-POINT.md) · [Top orbit detection](FIRST-ORBIT.md#5-what-the-elliptic-prisms-must-carry)

Keep $k=\overline{\mathbb Q}$, a pointed elliptic curve $(E,O)$, $A=k[E-O]$, $F=k(E)$ and $G=\mathrm{Sp}_6(A)$. Homology is rational. Write $X$ for the duality fixed set of the reduced size-six building at $O$. Use the barycentric subdivision giving the fixed set its triangulation and subdivide further if necessary so the actions have no inversions. Call the resulting three-simplices chambers. Orient them by the vertex order of a barycentric subdivision, invariant under all the group actions used here. Every quotient of $X$ below has dimension at most three.

**Result.** The surjection to $K_4^{(2)}(F)$ of [ONE-POINT (3)](ONE-POINT.md#1-the-two-completions) factors through a finite-support cycle on a bipartite graph. Its edges record differences of discriminant lines over individual chambers. A forest of candidate edges contributes zero. At each point a finite-dimensional discriminant orbit of the original top cycle contributes zero even if that cycle is nonzero. We do not show that the remaining graph cycles have zero primitive image.

## 1. The two vertex groups and their intersection

Use the lattice $N=N_6$ of [ONE-POINT §1](ONE-POINT.md#1-the-two-completions) for an affine point $p$ with ideal $I$. Set
$$
 P_p=\operatorname{Aut}(N,\omega),\qquad K_p=K_6(p),\qquad
 Q_p=P_p\cap G,\qquad V_p=N^\sharp/N .
$$
We realize all three groups in $\mathrm{Sp}_6(F)$ by taking the first completion to be the standard lattice. The discriminant $V_p$ is a symplectic plane over $k$ after choosing a generator of $I^{-1}/A$. Let $\ell_0$ be the line corresponding to the standard completion, $\ell_1$ the line of the second coordinate completion. The shears on the last plane in ONE-POINT give
$$
 L_p=P_p/K_p=\mathrm{SL}(V_p),\qquad
 B_p=Q_p/K_p=\operatorname{Stab}_{L_p}(\ell_0).
$$
Indeed, the preimage in $N^\sharp$ of a line is its completion, so preserving the first line is exactly the condition of belonging to $G$ inside $P_p$.

Choose $a_p\in P_p$ acting only on the last plane and carrying $\ell_1$ to $\ell_0$. This is an allowed choice of $g_p$ in ONE-POINT, also in larger size by adjoining standard planes in front. Thus $j_0$ is inclusion and $j_1$ is conjugation by $a_p$ followed by inclusion, since $K_p$ is normal in $P_p$. Denote the image of $a_p$ in $L_p$ by $w_p$. The choice of $w_p$ with this property is unique up to left multiplication by $B_p$.

Write $D$ for the allowed points and $W\subseteq\bigoplus_{p\in D}H_3(K_p)$ for the kernel in [ONE-POINT (2)](ONE-POINT.md#1-the-two-completions). In particular all families have finite support. For $z=([z_p])\in W$ let
$$
 c_p=t_p[z_p]\in H_3(K_p\backslash X),\qquad
 b_p=(\lambda_p)_*((w_p)_*c_p-c_p)
          \in H_3(Q_p\backslash X),                                \tag{1}
$$
where $t_p$ is the [ordinary orbit map](FIRST-ORBIT.md#5-what-the-elliptic-prisms-must-carry) and $\lambda_p:K_p\backslash X\to Q_p\backslash X$ is the quotient. The left $P_p$-action on $K_p\backslash X$ factors through $L_p$, and $\lambda_p$ forgets the $B_p$-action. Thus (1) is independent of the chosen lift taking $\ell_1$ to $\ell_0$. Equivariance of $t_p$ uses conjugation on the group and the action on the building.

Let $r_p:Q_p\backslash X\to G\backslash X$ and $s_p:Q_p\backslash X\to P_p\backslash X$ be the two projections. We have
$$
             s_{p*}b_p=0,\qquad \sum_p r_{p*}b_p=0.               \tag{2}
$$
The first equality forgets the action of $a_p$. The second is the orbit image of the defining homology relation for $W$.

## 2. Why the smaller detector suffices

**Proposition.** The homomorphism $W\to K_4^{(2)}(F)$ factors through the image of $z\mapsto (b_p)_p$.

Fix a finite set $T\subset D$ supporting the input. Take the space with a central vertex space $BG$, outer vertex spaces $BP_p$ for $p\in T$, and cylinders on $BQ_p$ attached at the two ends by the inclusions. This is a homotopy pushout. All groups embed in $\Gamma=\mathrm{Sp}_6(k[E-(\{O\}\cup T)])$, since $P_p$ preserves the standard lattice at every affine point other than $p$. There is a map of this space to $B\Gamma$ constant along the interval coordinate in each cylinder.

We describe the relevant four-class explicitly. On normalized group bar chains put
$$
 u_p=(\operatorname{Ad}(a_p)-1)z_p\in C_3(K_p).
$$
Use the image of $u_p$ also in $C_3(Q_p)$. The conjugation prism $h_p$ on $z_p$ is a chain in $C_4(P_p)$ with $dh_p=u_p$ there, since $a_p$ and $K_p$ both lie in $P_p$. The vertex filling $v\in C_4(G)$ has $dv=\sum_p u_p$ in $G$. In the cone of
$$
 \bigoplus_p C_*(Q_p)\ \longrightarrow\
 C_*(G)\oplus\bigoplus_p C_*(P_p),\qquad
 (u_p)\longmapsto\left(-\sum_p u_p,(u_p)_p\right)
$$
with differential $(d x+\delta u,-du)$ for this map $\delta$, the pair $((v,(-h_p)_p),(u_p)_p)$ is a cycle. This cone computes the homology of the displayed homotopy pushout by the cylinder chain construction. In $\Gamma$ the two inclusions of each $Q_p$ agree literally, so the map adds the vertex chains and sends the shifted edge summands to zero. The result $v-\sum_p h_p$ is exactly the cycle used in ONE-POINT.

Replace each $BJ$ in the diagram by the homotopy quotient $X_{hJ}$ for the indicated subgroup $J$. This gives an equivalent homotopy pushout by contractibility of $X$. Projection to ordinary quotients gives the space $\mathcal Y_T$ with vertices $G\backslash X$ and $P_p\backslash X$ and cylinders on $Q_p\backslash X$. The exact sequence relative to the disjoint union of the vertex spaces gives an injection
$$
                H_4(\mathcal Y_T)\hookrightarrow
                            \bigoplus_{p\in T}H_3(Q_p\backslash X)
$$
because the vertices have dimension at most three. The relative map reads the shifted cylinder components. By naturality these are the orbit images of the $u_p$, precisely the $b_p$ with the common orientation convention above.

It remains to check that this projection controls the primitive image in $\Gamma$. Let $X_v$ denote the analogous duality fixed building at a puncture $v$ and use the product over $\{O\}\cup T$. In the $O$ coordinate keep $X$ throughout. For the central vertex take the standard vertices at the other places. For the $P_p$ vertex use the same choices except at $p$, where we take the midpoint of the geodesic between the local lattice classes of $N$ and $N^\sharp$. Duality exchanges these classes, so the midpoint belongs to $X_p$, and $P_p$ fixes it. Along the edge at $p$ use the geodesic in $X_p$ from the standard vertex to that midpoint. The endpoints are fixed by $Q_p$ and hence so is the entire segment. This construction uses the same inclusions as at the level of classifying spaces. It gives compatible maps to the product homotopy quotient by $\Gamma$ and from $\mathcal Y_T$ to the ordinary product orbit space. For example, take one free contractible $\Gamma$-space throughout, restricting the action to the subgroups.

Consequently vanishing of every $b_p$ implies vanishing of the ordinary product orbit class of $v-\sum h_p$. Apply [FIRST-ORBIT §§2 and 5](FIRST-ORBIT.md#2-a-detection-lemma-for-actions) to $\Gamma$ on that product. The constants $K_4^{(2)}(k)$ vanish. Hence the primitive weight-two image is zero. Applying this kernel statement to differences of inputs proves the proposition. No assertion about an amalgam presentation of $\Gamma$ is needed.

## 3. Chamber labels and the graph

For any group $J$ used at $O$, identify $H_3(J\backslash X)$ with the kernel of the cellular boundary on finite rational three-chains. There are no four-cells. Maps between these quotients send each oriented chamber to an oriented chamber with coefficient one, by the common subdivision and order.

Fix a chamber $\sigma$ of $X$ representing a $P_p$-orbit. Let $H_\sigma$ be the image of its $P_p$-stabilizer in $L_p$. The chambers over that orbit in $K_p\backslash X$ are indexed by $L_p/H_\sigma$. The ones in $Q_p\backslash X$ are indexed by
$$
          B_p\backslash L_p/H_\sigma
             \ \simeq\ H_\sigma\backslash\mathbb P(V_p),\qquad
                  B_p h H_\sigma\longmapsto H_\sigma h^{-1}\ell_0.
$$
This is a bijection by transitivity and the definition of $B_p$. If $c_p$ has coefficients $m_h$ on the first set, the entire part of $b_p$ over this orbit is the finite signed sum
$$
 \sum_{hH_\sigma} m_h
       \big([H_\sigma h^{-1}\ell_1]-[H_\sigma h^{-1}\ell_0]\big).    \tag{3}
$$
Indeed $w_p^{-1}\ell_0=\ell_1$. Thus each contribution lies in the augmentation kernel on the set of line orbits. It vanishes, for example, if $H_\sigma$ is transitive on the projective line. Testing (3) uses only the actual coefficients of $c_p$ and the indicated equivalence of lines.

Form the following bipartite multigraph $\mathcal G$.

- Its left vertices are the chambers of $G\backslash X$.
- Its right vertices are the chambers of $P_p\backslash X$, tagged by $p\in D$.
- Each chamber $\tau$ of $Q_p\backslash X$ gives an edge directed from $r_p\tau$ to $(p,s_p\tau)$. Keep parallel edges distinct.

Give each edge the coefficient of $\tau$ in $b_p$. By (2) the result is a graph cycle. Indeed the graph boundary at a right vertex is the coefficient in $s_{p*}b_p$, and at a left vertex it is the negative coefficient in $\sum_p r_{p*}b_p$. These are literal equalities of top chains because the corresponding homology groups have no top boundaries. Since the graph has no two-cells, its homology class determines every edge coefficient. In particular we have a surjection
$$
          \operatorname{im}\big(W\to H_1(\mathcal G,\mathbb Q)\big)
                         \longrightarrow K_4^{(2)}(F).
$$
This makes no claim that every graph cycle is realized. The coefficients over a given $p$ must also be a cellular cycle in $Q_p\backslash X$, among other restrictions.

**Leaf deletion.** Start with any finite candidate subgraph containing the edges from both terms of (3) at each nonzero coefficient of each $c_p$. One may first discard edges known to have total coefficient zero. Whenever a vertex has exactly one remaining incident edge, that coefficient is zero by the graph boundary equation. Delete this edge and repeat, ignoring isolated vertices. This terminates because there are finitely many candidate edges. If no edges remain, the input has zero primitive image. In particular a forest suffices. Two distinct parallel edges form a cycle of length two, so they cannot be merged for this purpose. More generally any bridge has coefficient zero by summing the boundary equations on one side of the cut.

## 4. Finite-dimensional orbits contribute zero

Suppose for some $p$ the rational span of $L_p c_p$ is finite-dimensional. It is a subspace of the permutation space of finite chamber chains of $K_p\backslash X$. Take a finite basis of translates and let $U$ be the union of their supports. Every translate is supported in $U$. Conversely every chamber in $U$ occurs in a translate, so translating any such chamber again gives a chamber of $U$. Thus $L_p$ acts on a finite set.

This action is trivial. The two elementary unipotent subgroups of $\mathrm{SL}_2(k)$ are copies of $(k,+)$, which is divisible in characteristic zero and hence has no nontrivial finite quotient. They generate $\mathrm{SL}_2(k)$. It follows that $c_p$ is fixed and $b_p=0$. The same conclusion holds if the input class $[z_p]$ has finite-dimensional discriminant orbit in group homology, by equivariance.

In fact fix any third line different from $\ell_0,\ell_1$. The unipotent radical of its stabilizer acts transitively on the other lines, since in an affine coordinate with that line at infinity it acts by translations. If the orbit span of $c_p$ under this one additive subgroup is finite-dimensional, the same finite-support argument makes $c_p$ fixed by it. Choose $w_p$ in that subgroup carrying $\ell_1$ to $\ell_0$ and use (1). Thus a nonzero edge at $p$ forces infinite-dimensional orbit span under **every** such additive subgroup.

Choose the exclusions invariant under elliptic inversion, omitting its fixed points, and transport the data between paired points as in [ONE-POINT §6](ONE-POINT.md#6-scope-and-an-obstruction-to-stronger-claims). Then inversion acts on the graph, and all maps above respect it. The primitive target is odd, so it suffices to treat the odd part of the realized graph cycles. The argument does not eliminate odd cycles surviving these tests.
