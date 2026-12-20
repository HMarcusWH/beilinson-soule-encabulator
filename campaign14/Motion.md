# Finite corrections with at most three moving points

Use the notation and deletion signs of [Endpoints §§1–3](../campaign13/Endpoints.md). Work over any characteristic-zero field $E$ and take rational coefficients. Put

$$
 V(r,s)=[\infty,s,r,1,0],\qquad A=(1-s)/(1-r),\qquad q=Ar.
$$

Here $r,s\notin\{0,1\}$ are distinct. Take a finite sum $b=\sum n_i H(r_i,s_i)(\lambda_i z)$ with $\lambda_i\ne0$, and put $Z=\sum n_i V(r_i,s_i)$. Thus $s_0b=-dZ$. Substitution is made in **every term** of its own $H$. There is no independent change of variables in a pre-existing identity.

**Proposition.** Given $Z=dU$ with $U$ a finite six-chain, one can write $b$ as the boundary of at most $34N+240M$ five-words, where $N,M$ count the displayed terms of $b,U$. Each output word has collisions at both places, at least three distinct labels at each reduction, and at most three nonconstant coordinates. Each nonconstant coordinate has degree one. The bound is on the labels in a chosen representative, before projective normalization.

This implication is a chain identity. In the reverse direction, even a solution in $J_5$ forces $Z$ to bound under [endpoint equality on closed chains](../campaign13/Endpoints.md#4-field-input-and-audit-boundary), by subtracting that solution from $\sum n_i W_i$. Consequently the degree restriction and the demand for individual collisions cost no generality for this problem under that input. There is **no bound on $M$ in terms of $N$ here**.

## 1. Changing a path

A moving point from $a$ to $b\ne a$ is represented in homogeneous coordinates by $\tilde a+z\tilde b$, for any two nonzero lifts. Its start is at zero and its destination is at infinity. Constant points stay fixed. For this proof write $\equiv$ on four-chains for equality modulo boundaries of the allowed output words.

Let $P,Q$ be lifts of the same ordered five distinct starting labels differing just at position $i$, numbered from zero. Skip the change if the functions agree projectively. Otherwise form $R$ by inserting both versions consecutively, old then new. The starting points ensure six distinct functions. Using $d^2R=0$ gives

$$
 dP-dQ=\sum_{j\ne i,i+1}(-1)^{i+j}d(R\setminus j).
$$

Each of the four remaining words retains the initial collision. We arrange that $R$ has four distinct final values, with either two pairs or one triple. Each deletion then leaves three or four distinct final values. A triple surviving distinctly can always be used to normalize, as in [Support §7](../campaign6/Support.md#7-a-specialization-criterion-allowing-collisions-of-auxiliary-points). When the union has at most three movers this proves $dP\equiv dQ$ at a cost of four words.

* For a single mover landing on a constant, change the destination or the scale freely while landing on a constant. The union has two pairs or a triple.
* To switch from mover $i$ to mover $j$, pick separate target indices $u,v$ outside $\{i,j\}$. Redirect $i$ to $u$, add the movement $j$ to $v$, restore $i$ to its constant start, then redirect $j$ as required. All unions have the indicated pattern. This costs at most four changes.
* Start with six distinct constants. Move point 0 to point 1 and point 2 to point 3, using indices. Every face has one or two movers and some collision at infinity. If a surviving mover lost its target in the deletion, redirect it to a surviving constant different from the other destination. In the union the old destination is a singleton and both pairs are present. With two complete pairs, restore one mover to its constant start. Its old start is a singleton in this union. The two operations together cost at most two changes and never use more than three movers.

## 2. Passing to signed classes

For each projective five-set choose an ordering and normalize positions 0, 3 and 4 to $\infty,1,0$. Choose $[\infty,s,r,1,z]$ as its lift. To compare a one-mover lift, reorder it and apply the **constant** projectivity carrying its start to the chosen form. Section 1 applies with the permutation sign. If two signs are possible, average the two calculations. The chosen lift cancels, as required for an odd stabilizer. This costs at most $2\cdot4\cdot4=32$ output words.

Write $L$ for the resulting linear choice on signed five-classes, using zero for killed classes. For any six-word $T$, use the two-mover construction above. Its six faces give

$$
 0=d^2\widetilde T\equiv dL(dT).
$$

Explicitly the sum of the emitted boundaries is $-dL(dT)$. The cost is at most $6(2+2\cdot4)4=240$ per $T$.

Finally [Endpoints §3](../campaign13/Endpoints.md#3-distinct-simple-endpoints) writes each $H$ as the boundary of two allowed terms $B(F,\lambda z)-C(0,r,q)$ with the indicated substitution throughout, minus the boundary of $[\infty,s,r,1,\lambda z]$. The latter agrees modulo the output moves with $dL(V)$. This also works when $q=1$. Sum the comparisons with their minus signs, then use the six-words of $U$. This proves the asserted bound.

## 3. Starting from the original split functions

Suppose a sum of split quadratic symbols with distinct simple singular endpoint values, and optionally linear fractional symbols singular at at least one endpoint, has exterior product zero and both specializations zero. Permute the target anchors with sign. Choose a point above 1 in the original coordinate for each quadratic. This expresses the quadratic as the leading symbol of some $H(r,s)(\lambda z)$ **in that coordinate**. Subtract the corresponding signed $H$'s. The remainder is linear, exterior-zero and zero at infinity. [Linear elimination](../campaign13/Endpoints.md#2-linear-terms-and-two-classes-of-quadratic-terms) writes it using at most one allowed cone per remaining term. In particular its specialization at zero vanishes. The $H$ sum therefore satisfies exactly $dZ=0$. The proposition applies whenever that cycle bounds. This includes a repeated point above 1.

For triangles the direction runs the other way. Fill $Z=\pi_5h_\infty h_0c$ by any of the results here and lift the resulting six-chain to $u$. Then $w=h_\infty h_0c-du$ is the desired correction over the input field, by [Comparison §1](../campaign6/Comparison.md#1-the-obstruction).

## 4. Search and independent check

[search.py](search.py) starts from sets of constants and generates a column using a quadruple $T$ and a mover $p:a\to b$ outside $T$. In $[T,p]-[T,b]$ the constant deletion terms cancel. To clear each moving face $\pm[T\setminus i,p]$ subtract the signed cone $[\infty,p^{-1}(T\setminus i),z]$. The residue consists of constants and $L(r,s)$ terms, has zero exterior product and vanishes at infinity. It is zero by the finite valuation wedge calculation. At zero the resulting closed lift has column

$$
 [T,a]-[T,b]-\sum_{i=0}^3(-1)^i[b,T\setminus i,a]=d[T,b,a].
$$

This explains both the compression and its limitation. One choice per six-set suffices. The column space is exactly that of six-boundaries on the chosen constants. More scale choices alone cannot fix its rank. The program generates a basis of cycles by successive independent columns, solves the compressed systems and uses [motion.py](motion.py) to emit actual words. [verify.py](verify.py) independently compares the entire signed boundary with the original quadratic and eight linear terms over $\mathbb Q(z)$.
