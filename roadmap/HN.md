# A uniform slope bound for top-dimensional fillings

Work with a pointed elliptic curve $(E,O)$ over any algebraically closed field $k$. Use the building quotient $Y_n$ of [the orbit calculation](ORBIT.md) with $n\ge3$. A chamber is an orbit of full lattice chains, a panel is an orbit of codimension-one cells, and a chain has finite support. Normalize every individual vertex bundle by twisting at $O$ so its degree lies in $[0,n-1]$. Define its width
$$
 w(V)=\mu_{\max}(V)-\mu_{\min}(V)
$$
using the extreme Harder–Narasimhan slopes. Width does not change under twisting.

**Theorem.** Let $u$ be any rational chamber chain with boundary $z$, and take $B\ge0$ bounding the width of every vertex of the panels in the support of $z$. Then every vertex of every chamber in the support of $u$ has width at most
$$
 W=(n-1)\big(1+\max(1,B)\big).
 \tag{1}
$$
In particular all its normalized slopes lie in $[-W,1+W]$. For $z=0$ the theorem applies with $B=0$. There is no dependence on the number of chambers or the characteristic.

## 1. Separated bundles and flags

Suppose there is a gap strictly greater than $h>1$ between consecutive Harder–Narasimhan slopes of a vertex bundle. Cut the filtration across that gap, with high-slope subbundle $U$ and low-slope quotient $V$. Then
$$
 \mu_{\min}(U)-\mu_{\max}(V)>h.
$$
The extension splits because $\mathrm{Ext}^1(V,U)$ is dual to $\mathrm{Hom}(U,V)=0$ by Serre duality on an elliptic curve. Every automorphism preserves $U$. Moreover
$$
 \mathrm{Hom}(V,U)\longrightarrow\mathrm{Hom}_k(V|_O,U|_O)
$$
is onto, since its obstruction group $\mathrm{Ext}^1(V,U(-O))$ is dual to $\mathrm{Hom}(U,V(O))=0$. Here and below we use the elementary slope criterion that a map is zero if the minimum slope of its domain exceeds the maximum slope of its target. These statements also hold for a given direct sum $U\oplus V$ with the displayed separation, since the Harder–Narasimhan filtration then has the indicated cut.

Every flag in the fibre can be made split by an automorphism of the bundle. Indeed take bases adapted to the induced flags in the high subspace and low quotient. Choose lifts of the latter basis adapted to the original flag. Their differences from the standard lifts in $V|_O$ can be removed by one shear from $V|_O$ to $U|_O$, which lifts by surjectivity.

Represent a chamber by its periodic chain of vector bundles
$$
 D_i\supset D_{i+1},\qquad D_{i+n}=D_i(-O),
 \qquad \operatorname{length}(D_i/D_{i+1})=1
$$
with all quotients supported at $O$. A split flag at $D_0=U\oplus V$ gives $D_i=U_i\oplus V_i$ throughout the chain, with one summand taking the step at each index. Neither summand needs to be trivial off $O$. If the separation at $D_0$ is greater than $h$, then at every $D_i$ it is greater than $h-1$. Indeed for $0\le i<n$ one has $U(-O)\subseteq U_i\subseteq U$ and $V(-O)\subseteq V_i\subseteq V$. The minimum slope cannot decrease on enlarging a bundle by a torsion quotient, and the maximum cannot increase on shrinking it by a torsion quotient. These inequalities follow by composing with the extreme Harder–Narasimhan quotient or subbundle. Periodicity gives the bound at all indices.

**An absolute bound for indecomposable chambers.** If the flagged bundle of a chamber is indecomposable then each of its vertices has width at most $n-1$, independently of the boundary. Indeed a gap greater than one at any vertex permits splitting the whole flag as above. In particular simple chambers in rank six use width at most five, so the atlas in §3 can take $r=7$ for those chambers.

## 2. Propagation to a contradiction

Suppose a chamber of nonzero coefficient has a vertex with width greater than (1). Start the periodic chain there. There are at most $n-1$ gaps, so some gap is greater than $h=1+\max(1,B)$. Use §1 to split the chain into two blocks. Every vertex now has separation greater than $\max(1,B)$.

Choose two cyclically consecutive steps, first on $U$, then on $V$. Such a pair exists since both letters occur. Drop the vertex between them, say $D_{i+1}$. Refinements of the resulting panel are the lines in
$$
 D_i/D_{i+2}
   =(U_i/U_{i+2})\oplus (V_i/V_{i+2}),
$$
two one-dimensional spaces. The panel stabilizer preserves the first line by separation. It contains every shear from the second to the first in this two-dimensional quotient. In fact in the fibre of $D_i$ one may choose a shear factoring through $V_i/V_{i+2}$ with image represented by a lift of the high line. It fixes the remaining flag and lifts to an automorphism by §1. The orbit set of refinements therefore consists of exactly two elements, represented by taking the steps in the two possible orders. This orbit calculation is valid in $Y_n$ because any identification between refinements must preserve their common panel, the omitted vertex type being fixed.

The panel has zero coefficient in $z$ by the width at $D_i$. Orient by type so incidences of this panel all have the same sign. The two chambers therefore have opposite nonzero coefficients. Pass to the chamber with the steps interchanged, simultaneously at all periodic translates of the pair. At the changed vertex the high summand has grown by one in degree and the low one has shrunk by one. Separation cannot decrease. Hence the same operation can be repeated indefinitely.

This contradicts finite support. In detail the integer
$$
 \sum_{j=0}^{n-1}\deg U_j
$$
increases by exactly one at each operation, also for the pair crossing the end of the period. The degrees of the whole bundles $D_j$ at each index remain fixed. Given their orbit, these degrees fix the individual twists, and $U_j$ is the canonical Harder–Narasimhan subbundle of its fixed rank. Thus finitely many chamber orbits cannot have unbounded values of this integer. This proves (1). ∎

## 3. One finite-type atlas

For fixed boundary data over a number field, take an integer $m$ such that the twists by $mO$ of all its normalized vertex bundles and their duals are globally generated. Spread out these finitely many surjections over a localization of the ring of integers. This works by properness of the curve and gives $B=2m$ simultaneously in every remaining fibre, since the extreme slopes of the untwisted bundles are then between $-m$ and $m$.

For an integer $r>W+1$, every normalized vertex $D$ occurring in a filling has $D(rO)$ globally generated with $H^1=0$. Indeed $\mathrm{Hom}(D(rO),\mathcal O_E(x))=0$ for every geometric point $x$, so $H^1(D(rO)(-x))=0$ by Serre duality. If $d=\deg D$, Riemann–Roch gives $h^0=nr+d$. Consequently every such $D$ is obtained by untwisting a locally free quotient
$$
 \mathcal O_E^{nr+d}\twoheadrightarrow D(rO)
$$
of rank $n$ and degree $nr+d$. Use the relative Quot schemes for the $n$ possible degrees $d$ and the flag varieties at the section. Impose $\det D\simeq\mathcal O_E(dO)$, which ensures triviality away from $O$ by the classification of projectives over Dedekind domains. Normalization of faces only uses elementary modifications, twisting and forgetting parts of the flag. The isomorphism tests of [the bounded support argument](FINITE-ORBIT.md#2-bounded-chains-specialize-in-both-directions) are constructible on these finite-type parameter spaces. Thus chambers, panels and face identifications admit a fixed finite collection of constructible charts over the localized ring, independent of the size of the filling. The atlas need only contain all the relevant cells. It may also contain others.
