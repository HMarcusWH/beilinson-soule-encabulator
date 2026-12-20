# Using the projectivities that match the faces

These are sufficient conditions for arbitrary lengths, independent of the five-word classification. Use characteristic-zero fields and rational chains. For $X=\mathbb P^1(E)$ put $C_j=\bigwedge^j\mathbb Q[X]$. Let $Z$ be a projective cycle and $z\in C_5$ a lift. A matching presentation is a finite identity
$$
 dz=\sum_j (g_j-1)v_j
$$
with $g_j\in\mathrm{PGL}_2(E)$ and $v_j\in C_4$. This is precisely the assertion that $dz$ dies after passing to coinvariants. One can change the representatives of the five-words first. A group $\Gamma$ containing the matching maps suffices for $z$ to be a cycle after taking $\Gamma$-coinvariants. Write $D_\Gamma(X)$ for homology in size five of those coinvariants.

## 1. Two exact sequences

For $M=\ker(\mathbb Q[X]\to\mathbb Q)$ the argument in [Comparison §2](../campaign6/Comparison.md#2-a-projective-resolution) works for every subgroup of the projective group. Stabilizers of unordered sets of at least three distinct points are finite, so the oriented modules in sizes three and higher are projective. Thus
$$
 D_\Gamma(X)=H_2(\Gamma,\bigwedge^2 M).
$$
Use the short exact sequences
$$
 0\to M\to C_1\to\mathbb Q\to0,\qquad
 0\to\bigwedge^2 M\to C_2\to M\to0
$$
from deletion. Suppressing $\Gamma$ in homology, the relevant portions are
$$
 H_4(C_1)\to H_4(\mathbb Q)\to H_3(M)\to H_3(C_1)
$$
and
$$
 H_3(C_2)\to H_3(M)\to D_\Gamma(X)\to H_2(C_2).
$$
By the induced-module description and Shapiro, homology of $C_1$ is the sum over point stabilizers and homology of $C_2$ is the sum over setwise pair stabilizers with orientation signs. These descriptions use **all** $X$-orbits.

## 2. A smaller field for the matching maps

**Claim.** If the $g_j$ are defined over $F\subseteq E$ and $D(F)=0$, then $Z$ bounds over $E$. The labels themselves may generate an arbitrary extension of $F$.

Take $\Gamma=\mathrm{PGL}_2(F)$. A nonidentity element fixing a point satisfies a quadratic equation there. Apart from $F$-points, the only nontrivial point stabilizers come from quadratic elements. For a quadratic point $s$, its stabilizer $T$ fixes its conjugate $s'$ too. It is the torus $F(s)^\times/F^\times$. For instance in coordinates taking $s,s'$ to $0,\infty$, the elements act by multipliers of norm one. The map $z\mapsto s+s'-z$ interchanges the pair and acts by inversion on $T$. In particular the torus is abelian, which also follows directly from simultaneous diagonalization.

There are only two kinds of pairs with nontrivial pointwise stabilizer, two $F$-points and a conjugate quadratic pair. In both cases the pointwise stabilizer is abelian and the setwise stabilizer adds an involution acting by inversion. All other pair stabilizers are finite. For either abelian group $T$, rational homology in degree $j$ is the $j$th exterior power of its rationalization, so inversion acts by $(-1)^j$. Quotienting by the involution with the orientation sign kills $H_2$ and preserves $H_3$. Thus $H_2(C_2)=0$.

Moreover $H_3(C_2)\to H_3(C_1)$ is onto. For each orbit of a quadratic point use the pair of its two conjugates. The two endpoint inclusions differ by inversion after identifying the orbits. Signed deletion on $H_3(T)$ therefore gives multiplication by $\pm2$. Equivalently, map the induced module for the ordered pair with stabilizer $T$ to the oriented pair module and then delete. This composite already surjects on the corresponding summand. For the rational orbit the analogous map from the diagonal torus to the point stabilizer induces an isomorphism before taking the signed difference, by the affine calculation in [Comparison §4](../campaign6/Comparison.md#4-a-second-calculation-and-number-fields). All other point stabilizers contribute zero.

Now every class in $D_\Gamma(X)$ lifts to $H_3(M)$. Modify a lift by the image of $H_3(C_2)$ so its image in $H_3(C_1)$ vanishes. It then lifts to $H_4(\Gamma,\mathbb Q)$. The image from $H_4(C_1)$ is killed, in particular the rational diagonal subgroup. We have a surjection
$$
 \operatorname{coker}\big(H_4(F^\times,\mathbb Q)\to H_4(\Gamma,\mathbb Q)\big)
 \twoheadrightarrow D_\Gamma(X).
$$
The source is $D(F)$ by [Comparison §4](../campaign6/Comparison.md#4-a-second-calculation-and-number-fields). Equivalently, on the rational orbit alone the same two long exact sequences give this identification, since $H_3(C_2)\to H_3(C_1)$ there is also injective. This proves the claim upon projecting the finite $\Gamma$-filling to projective coinvariants over $E$. It does not require transfer for $D$ or any comparison with scalar extension on K-theory.

For example, the criterion works for maps over a rational field over a number field under the earlier field theorem. It also works after choosing a spanning forest of a graph of face identifications and changing each vertex chart to make all forest transports the identity. Only the remaining transports need be defined over $F$.

## 3. A discrete group of matches

**Claim.** Suppose the finitely generated field of matrix entries admits an embedding in $\mathbb C$ for which the subgroup generated by the $g_j$ is discrete in $\mathrm{PGL}_2(\mathbb C)$. Then $Z$ bounds. There is no hypothesis on the number of labels.

Take $\Gamma$ to be this finitely generated subgroup. Its rational $H_4$ vanishes. Indeed take a torsion-free finite-index subgroup by [Selberg's lemma](https://www.math.mcgill.ca/bnica/threetheorems.pdf), using the faithful conjugation representation on matrices. It acts freely and properly on contractible hyperbolic three-space, so has a three-dimensional classifying space by [the Kleinian group action theorem, 1.12–1.13](https://indico.ictp.it/event/a04195/session/7/contribution/5/material/0/0.pdf#page=7). Rational transfer gives the assertion.

Extend the embedding to the finitely generated field needed for any particular point or pair. A subgroup fixing two distinct points embeds as a discrete group of multipliers. Its intersection with the unit circle is finite, and its log absolute values form a discrete subgroup of the real line by compactness of closed annuli. It is virtually cyclic. This gives $H_2(C_2)=0$, including the orientation twist and finite pair extensions.

A point stabilizer acts as a discrete group of complex affine maps. Its subgroup of translations is a discrete lattice of rank at most two. If nontrivial, no multiplier can have absolute value different from one, since conjugation would give arbitrarily small nonzero translations. The possible rotations preserving the lattice form a finite group, as seen by the images of one shortest nonzero translation. If the translation subgroup is trivial, the affine subgroup injects into the multiplier group and is abelian. A nonidentity member has a second fixed point, shared by every commuting element, so the preceding pair argument applies. Thus $H_3(C_1)=0$. Both long exact sequences in §1 now give $D_\Gamma(X)=0$.

## Limit

A finitely generated subgroup need not be discrete under an embedding. For example $z\mapsto2z$ and $z\mapsto z+1$ generate translations by $2^{-n}$. This particular example already has a common fixed point and is covered by [Campaign 5](../campaign5/Reduction.md#4-the-finite-correction-test). No argument here produces suitable matching presentations for every cycle. When the smallest available field of maps is the input field, §2 alone gives no reduction.
