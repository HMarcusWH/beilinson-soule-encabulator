# Arbitrary pairs with commutator pole order at most three

27 December 2026 · Research proof for review · [Edge equation](MATRIX-LOOPS.md#5-the-edge-equation) · [Unipotent family](FOUR-PATTERNS.md) · [Replay](low_commutators.py)

Let $C$ be a smooth connected projective curve of positive genus over $k=\overline{\mathbb Q}$, with point $O$, $F=k(C)$ and $A=k[C-O]$. Use the rational horizontal complexes $\mathcal P,\mathcal B,\mathcal K$ of [MATRIX-LOOPS §§1–3](MATRIX-LOOPS.md#2-two-sets-of-labels). In particular $D(g,h)=[g]+[h]-[gh]$, the single symbols have the inversion sign, and $\mathcal K=\ker D$ uses all simultaneous orbit identifications. We work after passing to $\mathrm{PGL}_2(F)$ coinvariants. A horizontal cell fixes the listed matrices in the sense that they fix it pointwise.

**Theorem.** Take any finite $e\in Z_1(\mathcal K)$ such that every contributing pair with at least one hyperbolic single label satisfies
$$
       f=\operatorname{tr}(ghg^{-1}h^{-1})-2,\qquad
                  -v_O(f)\le3 .                                     \tag{1}
$$
Use determinant-one lifts. Then $e=\partial k_2$ with $k_2\in\mathcal K_2$. There is a terminating search on these promised inputs. No bound on the individual trace poles, no unipotence condition and no restriction on the number of pairs are needed. The correcting pairs need not satisfy (1).

Consequently every class admitting such an edge representative has zero primitive image by [MATRIX-LOOPS (6)–(8)](MATRIX-LOOPS.md#5-the-edge-equation), with the rank-two comparison used there. This includes elliptic curves. The [two-fibre proof](QUARTIC-FIBRES.md) covers the order-four obstruction with two nonconstant diagonal entries on elliptic curves. Producing representatives covered by these theorems for arbitrary classes remains open. The bound is on the **commutator**, different from a bound on the parameter in [the unipotent calculation](MATRIX-BOX.md#1-common-fixed-cells), where $f$ is a constant times a square.

## 1. Filling pairs and keeping the residual

For each global ordered pair in $e$ fill its edge cycle in the product of common fixed subtrees, modulo the finite simultaneous centralizer. This is possible by [MATRIX-LOOPS §3](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). Explicitly average the lift of the cycle over that finite group. Contract to a base vertex one coordinate at a time, taking the product of the path in that tree with each edge in a different direction. The prism identity telescopes. Project back. Write the resulting square chain as $q$. Each path for a retained pair has length bounded by (1), by [the commutator estimate](MATRIX-LOOPS.md#7-a-restriction-on-the-pairs-that-can-matter).

We have
$$
                  \partial q=e,\qquad c=Dq,\qquad \partial c=0 .
$$
It suffices to find $p_3\in\mathcal P_3$ with $c=\partial Dp_3$. Then $k_2=q-\partial p_3$ works. Conversely if $k_2$ exists then $q-k_2=\partial p_3$ by $H_2(\mathcal P)=0$. This reformulation works without (1). In particular we need to lift **whole cubes** in a filling of $c$ to product relations. We do not need to lift their faces independently. Pairs with no hyperbolic single label contribute nothing to $c$.

For a retained pair $f$ is a nonzero element of $A$. Put
$$
                          J=gh-hg .
$$
Then $\det J=-f$ by factoring out $hg$. The matrix $J$ anticommutes with the traceless parts of both lifts by Cayley–Hamilton, so simultaneously inverts $g,h$. It preserves their common fixed set. For the $gh$ label use $gJ$, which inverts $gh$ and induces the same action there. Thus for **each** single term, projecting a cell and projecting its $J$-image give opposite results, with the cell orientation transported by $J$.

Only zeros of $f$ can carry an edge. With fewer than two distinct zeros the square chain is empty. With two simple zeros the common fixed set is at most one square by the diameter bound. If present, both edges reverse under $J$ since the determinant valuation is odd at each zero. The oriented square is preserved, so each single projection is zero by the preceding sign. We may therefore discard these contributions to $c$, even when labels coincide with those of other pairs.

## 2. Descent to one cubic function

Suppose now that $f$ has pole order three. We claim that after conjugation the pair lies in
$$
        \mathrm{SL}_2(k[t]),\qquad t=f,
$$
with both reductions upper triangular at $t=0$. Moreover it generates the same subgroup as a pair consisting of a constant diagonal matrix with distinct eigenvalues and a matrix with upper right entry $1$ and lower left entry a nonzero multiple of $t$.

Write $a,b,d$ for the traces of $g,h,gh$. They belong to $A$ and
$$
                  f=a^2+b^2+d^2-abd-4 .
$$
Permuting these three traces and replacing $d$ by $ab-d$ preserve the generated subgroup up to the indicated choice of generators. Indeed interchange the generators, use $(g,(gh)^{-1})$ to interchange $b,d$, or invert $h$ for the replacement. All steps are reversible words.

If all three are nonconstant, sort their pole orders as $\alpha\le\beta\le\gamma$. Each is at least two because a function with one simple pole would make the curve rational. Comparing the leading orders forces $\gamma=\alpha+\beta$. Otherwise $abd$ or $d^2$ would have unique highest order greater than three. Now $d(d-ab)=f+4-a^2-b^2$ has pole order at most $2\beta$, so the replacement has pole order at most $\beta-\alpha$ or is zero. The sum of nonnegative pole orders strictly drops. Repeat to obtain a constant $a$. It cannot be $\pm2$ since then $f$ would be a square.

Diagonalize the first matrix with eigenvalues $\lambda,\lambda^{-1}$. Scale the upper right entry of the second to $1$, possible since the product of its off-diagonal entries is $-f/(\lambda-\lambda^{-1})^2$. Its diagonal entries $u,w$ lie in $A$, by solving for them from $b,d$. Their product is $1-f/(\lambda-\lambda^{-1})^2$. As the pole order is three, one factor is a nonzero constant and the other is affine in $t$. This proves the claim upon reversing the words. It also shows precisely which lattices are fixed. The diagonal matrix forces a splitting into its two lines by the integral eigenprojectors. The two off-diagonal entries allow the path with relative exponents $0,\ldots,v_x(f)$ at $x$. Other horizontal vertices are forced.

**Separation.** Cancellations in $\partial c$ between order-three pairs must occur within one line $k f$. Indeed a common hyperbolic label has trace, up to sign, a nonconstant polynomial in each of $f,f'$. These polynomials have the same degree $d$ by their pole orders. Take $\eta\ne0$ cancelling the leading term of $f'-\eta f$ at $O$. If the difference has positive pole order $l<3$, the first cross term of degree $d-1$ in $f$ and degree one in the difference has pole order $3(d-1)+l$. Its coefficient is nonzero in characteristic zero and no other term can cancel it. Hence $f'=\eta f+\xi$ with constant $\xi$. At a shared horizontal edge both functions vanish, forcing $\xi=0$. The same argument applies to shared squares. We can now treat each line separately, including when several different order-three functions and labels occur in the initial cycle.

## 3. Fixing a label and the passive vertices

Fix the line of $f$ and a hyperbolic label $s$ up to conjugation and inversion. Use $S$ for the distinct zeros of $f$. After conjugation to $s$ group the cells further by the orbit of their vertices outside $S$ under the centralizer and inverse-conjugators of $s$. Faces of the squares do not change these vertices. Thus $c$ is a cycle in each such summand. Choose a representative of the outside vertices. We call them passive. The remaining quotient on $\prod_{x\in S} T_x^s$ uses the subgroup fixing them. In particular every contributing box has an inverse-conjugator fixing the passive vertices by §1.

**Two distinct zeros.** In this case the residual is zero. Here are details accounting for possible translations. The centralizer is $R=L^\times/F^\times$ for the quadratic eigenfield of $s$. Denote the subgroup fixing the passive vertices by $R'$. Let $R'_0$ be the kernel there of the valuation difference at the two places over $O$. Its cell stabilizers in the active product are finite, by the ratio argument of [MATRIX-LOOPS §3](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels) applied with the passive vertices fixed. Thus rational homology of the active product modulo $R'_0$ is group homology of $R'_0$ by the acyclic resolution. Passing to $R'$ leaves this unchanged since the action is trivial on homology and factors on chains through the finite group $R'/(R'_0\langle s\rangle)$. Any inverse-conjugator acts by inversion on $R'_0$, hence by $+1$ on rational $H_2$. The symbol sign kills that homology. The product has dimension at most two, so the second cycle space itself is zero. This argument also works for arbitrary multiplicities in an isolated two-place summand.

**Three simple zeros.** Each participating box is a unit cube. Its edge in each active tree is reversed by an inverse-conjugator of $s$. We need the following local observation.

For a determinant-one lift of $s$ put $B=s-\tfrac12\operatorname{tr}(s)I$. For an actual lattice $V$ define $d(V)$ as the largest integer $j$ such that $BV\subseteq\pi^j V$, now with $\pi$ a local uniformizer. It is unchanged by homothety and by the inverse-conjugator, which takes $B$ to $-B$. At the two ends of the edge $d$ is therefore equal. Scale $B$ by $\pi^{-d}$.

- If the scaled determinant is a unit, the two distinct residual eigenvalues lift and the integral eigenprojectors split both lattices. The edge lies on the eigen-apartment.
- Otherwise the reduction at the first vertex is nonzero nilpotent. The preserved neighbor must use its unique invariant line. In a basis with this line first the entries have the form $\left(\begin{smallmatrix}a&b\\ c&-a\end{smallmatrix}\right)$ with $a,c$ divisible by $\pi$ and $b$ a unit. In the neighbor the off-diagonal entries become $\pi b,c/\pi$. The same depth forces $v(c)=1$. Thus the scaled determinant has valuation one. The scaled operator generates the ramified quadratic valuation ring, since its square is a uniformizer times a unit. Both lattices are fractional ideals of that ring. Up to base-field homothety there are just two such vertices, giving a unique central edge.

The alternatives are distinguished by the parity of the valuation of $\operatorname{tr}(s)^2-4$. This is a polynomial in $t$ and $t$ is a uniformizer at all three points. The same alternative holds at all three points. In the ramified case the whole support lies in a single cube with its faces. Its image subcomplex is the finite signed quotient of that cube, since every identification preserves the unique central edges. The second homology vanishes by finite averaging. Section 5 lifts this cube if needed. In the split case all cubes lie in the same product of three eigen-apartments. It is invariant under every allowed identification, so there are no additional face identifications from leaving it.

## 4. A lattice calculation for the split case

Identify the **centres** of the unit cubes with $\mathbb Z^3$ by making one participating centre zero. The centralizer preserving the passive vertices acts by a subgroup $\Lambda$ of translations. An inverse-conjugator fixing the chosen cube acts by $z\mapsto-z$ since it exchanges both eigenlines in each factor. Every other inverse-conjugator is this one followed by a translation. Consequently the centres of participating cubes modulo translation form a nonempty subset
$$
          I\subset M[2],\qquad M=\mathbb Z^3/\Lambda .
$$
Indeed each has its own inverse-conjugator taking the cube to itself. Write $u_i$ for the three coordinate generators of $M$.

**Lemma.** In the quotient of the cubical grid by translations with the extra minus sign for inversion, a finite two-cycle supported on faces of the cubes in $I$ bounds using just those cubes and the following enlargements.

- If $M=M[2]$, allow the eight shifts $\sum_{i\in J}\epsilon_i u_i$ of a chosen centre, for arbitrary subsets $J$ and one fixed choice of signs $\epsilon_i=\pm1$.
- Otherwise it suffices to add cubes adjacent across one face to a cube in $I$.

To prove this, the grid modulo translations computes $H_*(\Lambda,\mathbb Q)$ by its free contractible cover. Inversion acts as $+1$ on $H_2$. Taking signed coinvariants is exact by averaging, so a finite filling exists in the full grid quotient. Equivalently realize the signed chains as the minus eigenspace before the final quotient. Inversion reverses orientation in dimension three, so the coefficients of a filling satisfy
$$
                            w(z)=w(-z).
$$
They agree at adjacent centres outside $I$, because the shared face is absent from the lifted target. This statement remains true for loops and parallel adjacencies. If $M=M[2]$ the listed shifts already cover it.

Put $K=M[2]$. Suppose $M/K\ne0$. Use the graph with steps $\pm u_i$. If two nonzero generator images in $M/K$ differ up to sign, the complement of $K$ is connected. To bypass a visit to $z\in K$, the neighbors $z+v,z+w$ with $v,w$ in distinct nonzero sign classes are joined through $z+v+w$. Neighbors in the same class can use a third neighbor from a different class. For a run within $K$ follow it translated by one fixed nonzero step, joining its ends by these bypasses. Every point in $K-I$ has a neighbor outside $K$.

In the remaining case $M/K$ is cyclic and all nonzero steps have the same image up to sign. Reverse axes as needed. On $\mathbb Z^3$ let $l$ be the sum of those coordinates with nonzero step image. For cyclic order $m\ge3$ the complement lifts to slabs
$$
                    jm<l<(j+1)m .
$$
Each is connected. One can transfer a unit between two counted coordinates by two steps through an adjacent level in the slab, and the other coordinates move freely. Translation by $2m$ steps along one counted coordinate belongs to $\Lambda$, since $m$ such steps land in $K$. Thus there are at most two images of slabs, exchanged by inversion if distinct. The infinite cyclic case gives two half-spaces exchanged by inversion. Again points of $K-I$ join the complement.

Finally, for order two any two points of $K-I$ are joined avoiding $I$. Indeed their difference is a sum of an even number of signed nonzero-image steps and any number of zero-image steps. There are at most three counted generators, each of order four with the **same double**, since $2M$ has order two. Thus the counted part reduces to at most two signed steps. To see this, reduce the coefficients modulo two, leaving either two odd coefficients or none. A remaining common double can be absorbed by reversing one odd step, or used as two equal steps. Travel through the other coset, performing the zero-image steps there. If there are no counted steps left, use a step and its inverse. Any outside point not adjacent to $I$ joins $K-I$ in one step.

It follows that $w$ has one common value away from $I$ and its neighbors, whenever that set is nonempty. For infinite $M$ this value is zero by finite support since $K$ is finite. For finite $M$ subtract that constant on all cubes, a signed three-cycle because opposite faces cancel. This proves the lemma.

## 5. Realizing every required cube by actual pairs

We prove that each allowed single-labelled cube lies in $D\mathcal P_3$. Return to the frame of §2 of a participating pair, with the single label represented by a matrix $s(t)$ over $k[t]$. Treating an inverse or changing the orientation just changes a sign. The entire cube is pulled back from the same edge at zero on the $t$-line, using the three local isomorphisms with $k((t))$. The other horizontal vertices are standard in this frame.

In the split case extend this edge by one step along the eigen-apartment on the $t$-line, in either chosen direction. The trace discriminant is already a square locally there, and both eigenvalues are units. Thus $s(t)$ preserves the segment. Pullback allows either of the two edges in **each** of the three active factors independently. This gives every adjacent cube by choosing which end to extend and changing one factor. When $M=M[2]$ it gives all eight required shifts by extending at just one end, since the signs in §4 do not matter in this case. For the ramified case use just the original edge.

Here is why the label lifts on the **whole** chosen segment. Choose the middle lattice for a length-two segment, or an endpoint for a single edge. Glue it to the standard module elsewhere on the affine $t$-line. This module is free because $k[t]$ is a principal ideal domain. In a basis with the one or two directions at zero coordinate, $s(t)$ is polynomial of determinant one, reducing at zero to an upper triangular or diagonal matrix respectively. The subgroup preserving these data is generated by matrices of constant trace that preserve the same data. To check this, remove the reduction by a constant matrix preserving the directions. Factor the remaining polynomial matrix into elementary matrices by Euclidean division. Split each entry into its constant and its multiple of $t$, and move the constant factors to the right. Their product is the identity by evaluation. The other factors are constant conjugates of elementary matrices with entries divisible by $t$. They fix the entire segment and have trace two.

Pull this factorization back to $F$ and conjugate back to the required frame. Each factor is nonhyperbolic at $O$ and fixes the horizontal cube. For successive prefixes $p$ and next factors $u$, sum $D(p,u)$ to obtain $-[s]$. Commuting steps can be omitted. For a nonhyperbolic prefix the commuting elliptic actions have a common fixed vertex at $O$ by projection to the nearest point of the first fixed subtree. For a hyperbolic prefix the determinant-one lift has nonzero trace and irreducible eigenfield by [MATRIX-LOOPS §3](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). A commuting lift with constant trace must be scalar, since the commutant is a field and its characteristic polynomial splits over $k$. Projective commutation here implies literal commutation by nonzero trace of the prefix. Thus every omitted relation really has zero value. This proves the required lift.

Sum the lifts from all summands, with their coefficients, and use §1. The correcting pairs are allowed to introduce other labels. The telescoping identity cancels those labels on the entire cube before any boundary is taken. This finishes the proof.

## 6. Termination and checks

One can find the correction without a decision procedure for the full translation subgroup. Choose the pair fillings in §1. Enumerate finite rational sums of ordered pair cubes together with witnesses of the signed coincidences in $D\partial p_3=Dq$. On a given algebraic curve over $\overline{\mathbb Q}$, rational matrices and finite lattice data are enumerable. Test a proposed identification by comparing lattices and matrices at the finitely many places of nonintegrality and of nonstandard data, checking also the global matrix equalities up to projective scalar and the orientation. A finite equality in the coinvariants always has a finite list of such witnesses. One may use rational linear combinations of the defining signed relations, including a cell identified with its negative. Enumerate by increasing total description size, including witnesses, so a failed candidate cannot block the search. Sections 1–5 prove termination on the stated inputs. There is no uniform bound on the number of trials.

Run [low_commutators.py](low_commutators.py) with

~~~sh
python3 -IB roadmap/low_commutators.py --engine ../Riemann-Encabulator-2
~~~

The script checks word changes on a non-unipotent pair, signs in the grid, and the graph reduction including order two. It retains a finite example where using only the initial cubes misses a cycle. The example tests the need for the enlargement in the grid argument. It does not assert arithmetic realization or a counterexample to vanishing.

Here $\operatorname{diag}(2,1/2)$ and $\left(\begin{smallmatrix}2&1\\ t&(1+t)/2\end{smallmatrix}\right)$ retain $f=-9t/4$ under the tested generator changes. The product trace reaches degree 21, using exact differences at 24 integer inputs and the Fibonacci upper bound from word lengths in the second generator. The graph check considers 1,278 nonempty sets of initial centres across six grids. B9 recomputes the following rational relative ranks, enforcing cancellation on **all** additional faces.

| Centre group | Required cycle dimension | Missing before enlargement | Missing after |
|---|---:|---:|---:|
| $(\mathbb Z/2)^3$, three coordinate centres | 4 | 1 | 0 |
| $\mathbb Z/4\times(\mathbb Z/2)^2$, all three steps nonzero modulo two-torsion | 11 | 3 | 0 |
| $\mathbb Z/10$ | 2 | 0 | 0 |
| $\mathbb Z/6\times\mathbb Z/8\times\mathbb Z/2$ | 8 | 0 | 0 |

In the first row the boundary of the cube centred at zero is supported on the selected faces but is outside the initial span. B10 checks its joint edge cancellation and rejects a reversed coefficient. The infinite-group argument is §4.
