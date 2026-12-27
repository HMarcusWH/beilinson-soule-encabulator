# A square formula with no upper bound on the commutator

27 December 2026 · Research proof for review · [Shared-edge comparison](MIXED-QUARTICS.md#1-comparing-inverse-conjugators-at-an-edge) · [Edge presentation](MATRIX-LOOPS.md#5-the-edge-equation) · [Replay](high_traces.py)

Use the rational complexes of [MATRIX-LOOPS §§1–3](MATRIX-LOOPS.md#2-two-sets-of-labels) on a smooth connected projective curve of positive genus over $\overline{\mathbb Q}$ with one distinguished point $O$. Take a finite $e\in Z_1(\mathcal K)$ and discard pairs without hyperbolic single symbols by pair acyclicity. On an ordered pair write $f=\operatorname{tr}[g,h]-2$ using the group commutator and determinant-one lifts. Put $d=-v_O(f)$ and let $D_{\max}$ be the largest such order on the remaining input. If none remain the problem is already solved.

**Result.** Construct a pair square chain $k$ with $\partial k=e$ such that $Dk$ is supported entirely on hyperbolic symbols whose trace orders satisfy
$$
                          N\le 2D_{\max}-4.                          \tag{1}
$$
In fact each surviving symbol requires an unmatched reflection at an input edge as specified below. If every comparison in a choice of witnesses for $De=0$ satisfies
$$
                          N\ge d_1+d_2-3,                           \tag{2}
$$
then $Dk=0$. This gives an actual filling, without needing elliptic inversion or restricting the number of zeros of $f$. After the discards, at most $4D_{\max}(D_{\max}+3)$ squares per input edge suffice for this construction in pair chains. The bound includes the case when it gives a filling in $\mathcal K$.

## 1. Which comparisons to test

Expand $De$ with all its single terms. Express its vanishing by finitely many signed comparisons at equal single rows, using rational linear combinations. This includes a comparison of an occurrence with itself under a negative stabilizer. Such an expression exists by the definition of the coinvariants. One can equivalently clear denominators, double the chain and match opposite occurrences in each signed orbit, including pairing equal copies in a killed orbit. For a known cycle the witnesses can be found by enumeration over the algebraic coefficients as in [LOW-COMMUTATORS §6](LOW-COMMUTATORS.md#6-termination-and-checks).

At each end of a comparison use the matrix $J=gh-hg$ on the whole fixed product for the ordered pair. For the product symbol use $gJ$ as inverse-conjugator. On this fixed product $J$ and $gJ$ act identically since $J$ preserves it and $g$ fixes it. In particular there is one geometrical action per pair, independent of which single symbol is being compared. It is an involution since $J$ has trace zero. It commutes projectively with every simultaneous centralizer because the two lift signs multiply $J$ by a scalar.

Align the two edges and single symbols by the witness. Call the comparison compatible if the two inverse-conjugators act identically **on the two endpoints** of the aligned edge. They need not preserve that edge. This test is finite and does not require the full centralizer. Here is why (2) forces it.

Use the product $M$ of the two aligned inverse-conjugators as in [MIXED-QUARTICS §1](MIXED-QUARTICS.md#1-comparing-inverse-conjugators-at-an-edge), with $T=\operatorname{tr} S$ and $N=-v_O(T)$. Each inverts the shared symbol $S$. The product commutes with it. After replacing the product by $MS^j=a+bS$, the coefficient $b$ is regular away from $O$, vanishes at the moving place $P$ and satisfies
$$
                        v_O(b)\ge\lceil(N-d_1-d_2)/2\rceil .
$$
The entry and eigenvalue arguments there use no elliptic hypothesis. Under (2) the right side is at least $-1$. There is no nonconstant function with just a simple pole on a positive-genus curve. Thus $b=0$ and the original product acts trivially on the fixed product of $S$. Both inverse-conjugators are involutions projectively, so the two images of each endpoint coincide.

**First possible exception.** If $N=d_1+d_2-4$ and the comparison fails, there must exist a function $u$ with unique pole $2O$ vanishing at $P$ and a constant $\lambda\ne0$ such that
$$
                 f_1 f_2=u^2(1-\lambda T+\lambda^2).               \tag{3}
$$
Indeed $b\ne0$ then has pole order two. The two eigenvalue valuations of the normalized product must differ by exactly $N$, since otherwise the bound would be strictly better before rounding. Choose $S_*=S$ or $S^{-1}$ so that multiplying by $S_*$ swaps these valuations. Use $1,S_*$ as basis, changing only the sign of $b$ if needed. The coefficient $b'$ for the new product has the same pole bound, is regular away from $O$ and vanishes at $P$ by the same entry estimates. The space of functions with poles bounded by $2O$ and vanishing at $P$ has dimension at most one, since one can cancel any common leading term and there is no simple pole. Hence $b'=\lambda b$. Since $b'=a+bT$ in this basis, the determinant gives (3) with $u=b$. A zero $\lambda$ would make the determinant pole order four, contrary to $d_1+d_2=N+4$. On an elliptic curve $u$ must be a nonzero multiple of $x-x(P)$. Failure of (3) suffices for compatibility at this order.

## 2. A simultaneous contraction

Let $J$ also denote the pair-preserving operator that acts on the **cell** by the involution of §1 and leaves its ordered pair label attached. On the full pair complex it commutes with $\partial$, and
$$
                              DJ=-D.                               \tag{4}
$$
Indeed on every projected cell there is the inverse-conjugator of §1, including for the product label, and the orientation of its image is transported.

Fix an ordering of all the finitely many possible moving places of the input. Take the coordinate path $h_0(v)$ from each vertex $v$ to $Jv$ in this order. For an edge $l:v\to w$ put
$$
 Z_l=Jl-l-h_0(w)+h_0(v),\qquad h(l)=(K_vZ_l+K_wZ_l)/2,
$$
where $K_u$ is [the coordinate prism](QUARTIC-FIBRES.md#4-a-simultaneous-square-formula) contracting a cycle to $u$. In each coordinate take paths from the chosen base entry to the old entry, placing the path before the edge being contracted. The sum of diameters of the pair subtrees is at most $d$ by [the commutator estimate](MATRIX-LOOPS.md#7-a-restriction-on-the-pairs-that-can-matter). All paths stay in those subtrees. Averaging the two endpoints respects edge reversal. The formula is natural under simultaneous conjugation since the matrices do not permute the places. Thus
$$
                        \partial h(e)=Je-e.
$$
After projection to a single symbol the formula only uses the two endpoints and their two reflected images. Therefore a compatible comparison cancels in $Dh(e)$, with the original inversion and orientation signs. The two prism constructions can be in different pair products. Their projected paths agree since the ambient tree paths are unique.

Take any pair filling $\partial q=e$ by averaging and contracting [as before](LOW-COMMUTATORS.md#1-filling-pairs-and-keeping-the-residual). Set
$$
             k=\tfrac12(q+Jq-h(e)),\qquad
             \partial k=e,\qquad Dk=-\tfrac12 Dh(e).               \tag{5}
$$
The last equality is (4), with no choice of signs left on the right. The only possible contributions are differences of prisms from incompatible comparisons. This proves (1) and the filling criterion. The averaging for $q$ uses at most four simultaneous centralizer elements, since that group injects into the two lift signs. Each contraction of an edge costs at most $d$ squares. Each $Z_l$ costs at most $2+2d$ edges and both endpoint contractions together at most $2d(2+2d)$ squares. Including $q+Jq$ gives the stated bound.

## 3. What remains after the contraction

For every input the chain in (5) gives the exact remaining equation
$$
                          \partial Dp_3=-Dh(e)/2 .                  \tag{6}
$$
A solution gives $k-\partial p_3$ in $\mathcal K$. Conversely subtract any filling in $\mathcal K$ from $k$ and use $H_2(\mathcal P)=0$. This checks the same obstruction in both directions. The restriction (1) is on the **single labels of the residual**, not on the commutator orders of a new edge representative. Iterating (5) does not by itself lower $D_{\max}$. Nor can one discard the other single labels in a proposed $Dp_3$.

There are generator pairs with arbitrarily large orders in the numerical range (2). For example start with $\operatorname{diag}(2,1/2)$ and the matrix with rows $(1,1)$ and $(t,1+t)$ for a nonconstant $t\in k[C-O]$. The commutator function is $-9t/4$. Apply $(g,h)\mapsto(h,gh)$ three times. The three trace orders are then $2d,3d,5d$, by the recursion $a,b,c\mapsto b,c,bc-a$ in trace coordinates. The commutator trace and fixed product are preserved. Any edge cycle using such pairs at one common order meets (2). The criterion does not require these special forms.

Run the exact controls with

~~~sh
python3 -IB roadmap/high_traces.py --engine ../Riemann-Encabulator-2
~~~

Across 2,608 signed square tests the formula changes 1,700 original square chains while preserving their boundaries. The maximum final support there is 27. In the comparison box 32 of 33 edge corrections are nonzero. A changed reflection alters 14 corrections. Encabulator B9 checks the ordinary boundary images and B10 checks joint cancellation, with a sign mutation. These finite computations use interval products. The comparison and scope of (6) are proved above. The unrestricted elliptic case and [universal flag test](ADDITIVE-FLAGS.md#5-all-weights-and-the-dilation-equation) remain open.
