# How large can a rank-six filling be?

26 December 2026 · [Orbit map](ORBIT.md) · [Specialization](FINITE-ORBIT.md) · [Product obstruction](SQUARE.md) · [Symplectic test](SYMPLECTIC.md)

Fix a rational cellular four-cycle $z$ on $Y_6$ over $\overline{\mathbb Q}$ with data over a number field. Use [the conventions on good places](FINITE-ORBIT.md). Write $p$ for the residue characteristic, $q$ for the residue field size at $v$ and $b_v$ for the minimum number of chambers in a rational filling of $z_v$ over $\overline{\mathbb F}_p$. All constants below may depend on the input. All sufficiently large residue characteristics are allowed.

**Results for review.** Every filling lies in a fixed [slope range](HN.md). We have
$$
 b_v=O_z(q^{14}).
$$
If the input does not bound in characteristic zero then
$$
 b_v\gg_z\log\log p,\qquad
 b_v\gg_z\frac{\log p}{\log\log p}
 \ \text{outside a set of primes of counting function }O_z(\sqrt X).
$$
These are different scales. There is no uniform constant here. The [product example](SQUARE.md) shows that there cannot be such a constant for all inputs, even limiting to stabilizations from rank five on the example curve. The obstruction in that example is decomposable.

For the requested **primitive weight-two** inputs, a uniform bound along infinitely many primes would follow already from $o(\log\log p)$ chambers along a sequence. It suffices to attain this estimate for the number of [simple chambers](SPLIT-LOCUS.md#4-in-fact-only-simple-chambers-need-to-be-counted), meaning those with flagged endomorphism algebra equal to the ground field. Neither estimate for those inputs is proved here.

**Larger size.** In an input-dependent fixed rank [puncture transfer](PUNCTURE-TRANSFER.md) gives $O_z(q_v^4)$ for the projected elliptic inputs after a fixed extension of the field of definition. The rank-six estimate here is unchanged.

## 1. Fill over the original finite residue field

We first show that the finite-field orbit space itself has $H_4=0$. This avoids an unknown degree of extension in the upper bound. Enlarge the number field of definition once so that the panels, identifications making $z$ closed and the specified trivializations are defined over it. Alternatively, over any given field of definition take all these data there from the start. In the bound above $q$ refers to this field. Work with $R=\mathbb F_q[E-O]$ and $G_n=\mathrm{GL}_n(R)$.

**Stability over finite constants.** Here is the rational-coefficient argument, since a finite constant field does not have arbitrarily large families of units with nonzero partial sums. Use the augmented ordered frame complex $C_j$ of $j$ columns admitting a left inverse, with the empty frame in degree zero, and differential alternating deletion. The complement of a split frame is free by determinant and the Dedekind classification. This is the completable frame complex. By [Schlichting, §3, Lemma 3.1, pp. 9–10](https://arxiv.org/pdf/1502.05424#page=9), or the van der Kallen acyclicity used there, $H_j(C)=0$ for $j\le n-2$, since the stable rank is at most two. This part holds over general rings with the stated stable rank bound.

Apply derived group coinvariants with rational coefficients. The spectral sequence starting with $E^1_{j,i}=H_i(G_n,C_j)$ has abutment zero in total degree $\le n-2$. Each frame orbit is transitive with stabilizer an extension of $G_{n-j}$ by an additive matrix group. That kernel is locally finite in positive characteristic. Shapiro and projection to the complement give $E^1_{j,i}=H_i(G_{n-j})$, including the two ends with $G_0=1$. The differential $d^1$ is stabilization for odd $j$ and zero otherwise. To see the signs, use the standard last $j$ columns and the block section on the first $n-j$ coordinates. Every deletion induces the same inclusion on that section after permuting the final coordinates.

All higher differentials vanish by the two-column comparison of [Schlichting, proof of Proposition 3.5, p. 13](https://arxiv.org/pdf/1502.05424#page=13), with the preceding simpler first page. Here are details. Include rank $n-2$ in rank $n$ and append to each frame the signed pair sum
$$
 (a,b)-(a,b-a)+(b,b-a),\qquad (a,b)=(e_{n-1},e_n).
$$
The extra deletion terms cancel. This is a chain map raising frame degree by two, inducing the identity under the first-page identifications for every output column $j\ge2$ by the block sections. On page two it is surjective in those columns. At $j=2$ the outgoing differential on page one was zero, and the incoming column $3$ corresponds to column $1$ in the smaller rank. Induct on rank, starting at zero and one, and then on page. Every source of a higher differential comes from the smaller rank, so its differential is zero. Consequently the cokernel and kernel of $H_i(G_{n-1})\to H_i(G_n)$, the first two columns on page two, vanish respectively for $i\le n-2$ and $i\le n-3$.

Thus $H_4(G_6)$ is stable. By [Harder–Soulé, Geisser, Theorem 8, p. 3](https://www.mathsoc.jp/assets/file/sections/algebra/algsympo/algsymp10/geisser.pdf#page=3), localization at the one rational puncture and the rational Hopf algebra calculation as in [FINITE-ORBIT §1](FINITE-ORBIT.md#1-existence-of-the-finite-characteristic-fillings), it is zero. Every cell stabilizer is finite and the action preserves types. The orbit space therefore has the same rational homology as the group. In particular there is a finite rational filling over $\mathbb F_q$ itself. Mapping to the geometric orbit space can only decrease support.

## 2. Count the available panel equations

Any finite filling can be thinned to one with independent boundary columns by subtracting a multiple of a dependence to remove a chamber, retaining only the previous support. By [the slope argument](HN.md) its size is therefore bounded by the number of panel orbits in the fixed slope range. The slope argument applies over $\mathbb F_q$ itself. The Harder–Narasimhan cut is canonical and descends, the extension and evaluation vanishings hold over that field by base change, and shears already act transitively on the complement of the fixed line over that field.

Choose one of the five retained vertex types on a panel, normalized to degree $d\in[0,5]$. There are finitely many type choices. The vertex is a bundle $D$ with $\det D=\mathcal O_E(dO)$ and a panel through it is given by a partial flag in its fibre with successive dimensions $2,1,1,1,1$ in some order. We count flags modulo bundle automorphisms.

**Underlying bundles.** If the geometric decomposition has $b$ indecomposable occurrences, the number of rational isomorphism classes in the slope range is $O_z(q^{b-1})$. Indeed only finitely many rank and degree lists occur. On ordering the occurrences, Frobenius permutes them by one of finitely many permutations. In an orbit of length $a$ the first determinant ranges over a translate of $E(\mathbb F_{q^a})$, the others being determined. For the last orbit impose the total determinant. The trace $1+\mathrm{Fr}+\cdots+\mathrm{Fr}^{a-1}$ onto $E(\mathbb F_q)$ is surjective. It is an isogeny since its composite with $\mathrm{Fr}-1$ is $\mathrm{Fr}^a-1$, and every geometric preimage of a rational point is fixed by $\mathrm{Fr}^a$. Thus the last choice saves a factor of order $q$ by the Hasse bound. For each determinant there are at most $6^2$ choices per indecomposable by [Atiyah, Theorem 7, p. 434](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=21), since the determinant map on that parameter curve is multiplication by the gcd of rank and degree.

Two rational bundles which are geometrically isomorphic are isomorphic over $\mathbb F_q$. Their isomorphism torsor is under the smooth connected unit group of a finite-dimensional algebra, an open subset of an affine space. Apply [Lang's theorem, Poonen, Theorem 5.12.19(a)](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=170). Moreover one can arrange that Frobenius permutes the actual summands. Indeed the variety of ordered splittings into the prescribed geometric isomorphism classes is homogeneous under this same connected group by matching summands. Twist the ordering by the indicated permutation to obtain the rational structure. Concretely, the Frobenius translate of an ordered splitting, reordered back, is some $g$ times the original. Solving $h^{-1}\mathrm{Fr}(h)=g^{-1}$ by Lang gives a compatible splitting. Thus a torus scaling the occurrences acts on the rational flags, with rational points of size $\prod_a(q^a-1)\gg q^b$, one factor per orbit.

**Flag orbits.** Apply Burnside to this finite torus. An element with $\ell$ distinct geometric eigenvalues has multiplicities $m_1,\ldots,m_\ell$ summing to six. There are $O(q^\ell)$ such elements, by fixing the equality pattern and then the Frobenius permutation on the distinct scalars. The scalar case gives $O(q^{14})$ fixed flags per element since the full flag dimension is $15$ and one step is omitted. For $\ell\ge2$ the number of fixed flags per element is
$$
 O\left(q^{\sum_j\binom{m_j}{2}}\right)\le O(q^{15-\ell}).
$$
Indeed an invariant flag splits along eigenvalues. Choose the sequence of dimensions in each eigenspace and then the flags in one eigenspace per Frobenius orbit over its field of definition. Full flags bound their number by the usual product of projective point counts. The maximal exponent occurs for multiplicities $7-\ell,1,\ldots,1$ and is at most $15-\ell$. Thus the Burnside numerator is $O(q^{15})$. Dividing by the torus size gives $O(q^{15-b})$ flag orbits per underlying bundle. Multiplication by the bundle count gives $O_z(q^{14})$ panels. This proves the asserted upper bound.

## 3. Arithmetic lower bounds if the cycle does not bound

Take the twist $r=h=\lceil W\rceil+2$ in [the fixed atlas](HN.md#3-one-finite-type-atlas), which contains every chamber in any finite filling. Take $m_v=b_v$.

**Bounded tests.** Removing any one vertex gives a panel by elementary modification and flag operations. For each of the six types, equality of two such panels in the orbit space is constructible on the product of two parameter spaces by [the constructibility argument](FINITE-ORBIT.md#2-bounded-chains-specialize-in-both-directions). The same holds for equality with any of the fixed panels of $z$. In finite affine charts write each of these finitely many tests, including parameter membership, as a finite union of systems of polynomial equalities and inequations. Each inequation $f\ne0$ can be encoded by a fresh variable and the equation $uf=1$. The number of variables, number of equations, degrees and coefficient heights in **each local test** are bounded independently of $v$ and of the size of the filling.

**Arithmetic estimate.** At a place where a filling with $m=m_v$ chambers exists, fix its incidence pattern and its rational coefficient solution, choose one chart per chamber and one satisfied disjunct per test. For each class of identified panels compare every member with a single reference. Thus at most $6m+|\operatorname{supp}z|$ comparisons suffice. Extra identifications are harmless by [the constructibility argument](FINITE-ORBIT.md#2-bounded-chains-specialize-in-both-directions). The resulting equations use $O_{z,h}(m+1)$ variables and equations of bounded degrees and heights. Convert to integer polynomials by representing the fixed number field via one algebraic integer satisfying its minimal polynomial and clearing fixed denominators. Discard places dividing those denominators. All size bounds still hold. A complex solution for any embedding gives one over $\overline{\mathbb Q}$ by the weak Nullstellensatz and then one for the original embedding by conjugation. It would realize the same rational filling in characteristic zero.

If $z$ does not bound, [Krick–Pardo–Sombra, Arithmetic Nullstellensätze, Theorem 1](https://mate.dm.uba.ar/~krick/KrPaSoWait01.pdf#page=1) gives a nonzero integer $D$ in the ideal of these integer polynomials with $\log |D|\le\exp(O_{z,h}(m+1))$. Existence of the given residue-field solution forces $p\mid D$. Thus $\log p\le\exp(O_{z,h}(m+1))$, giving $b_v\gg_z\log\log p$ for sufficiently large $p$. Each estimate concerns only the pattern realized at the given place, with constants uniform over all pattern choices. No bound on rational coefficients, residue degrees or the number of patterns is needed.

**A stronger estimate for most residue characteristics.** Under the same slope restriction, assume $z$ does not bound in characteristic zero. The number of rational primes $p$ for which some good place above $p$ admits such a filling with at most $m$ chambers is at most
$$
 \exp(C_{z,h}m\log(m+1)) \qquad(m\ge1).
$$
Indeed, number the chambers and partition their panel occurrences and the fixed boundary panels into classes. There are at most $N^N$ choices with $N=6m+|\operatorname{supp}z|$. For each pattern admitting rational coefficient solutions, fix just one. The equations for the coefficients use only the incidence pattern, so their choice contributes no extra factor. The number of chart and disjunct choices for each pattern is at most exponential in $m$ because the number of local tests is linear. For each resulting system, all its residue characteristics divide a single integer $D$ with $\log |D|\le\exp(O_{z,h}(m+1))$. Counting prime divisors and summing over systems and sizes gives the estimate.

Consequently, except for a set of rational primes with counting function $O_{z,h}(X^{1/2})$, every such filling satisfies
$$
 m_v \ge c'_{z,h}\frac{\log p}{\log\log p}.
$$
Indeed take $m=\lfloor c'_{z,h}\log X/\log\log X\rfloor$ with sufficiently small positive constant and use eventual monotonicity of $\log X/\log\log X$. Under a uniform slope bound for all fillings the same conclusion applies to the actual minimum $b_v$.

## 4. A sharp constant for a local family

Here is a test where a uniform minimum can be proved against *all* fillings, including those leaving the chosen star. Work over an algebraically closed field with an elliptic curve and origin. Take the type-one vertex given by a rank-six indecomposable bundle of determinant $\mathcal O_E(O)$. It exists by [Atiyah, Theorem 7](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=21). The slope filtration splits on this curve by Serre duality, so the bundle is semistable. Coprimality gives stability and hence its endomorphisms are scalar. Denote the vertex by $v_*$.

The cells through $v_*$ are thus classified by actual flags in a six-dimensional vector space. Pick an ordered basis at the origin. A permutation $w$ gives a chamber $C_w$ by removing basis lines successively in that order. Orient by increasing type. Write $\epsilon_w$ for its parity and $i_w\in\{0,\ldots,719\}$ for its zero-based lexicographic position. Put
$$
 u=\sum_w i_w\epsilon_w C_w,\qquad z_*=\partial u.
$$
This definition retains the opposite panels as well, collecting any orbit coincidences there. The minimum size of a filling of $z_*$ equals **719**, over the original algebraic closure and at all good reductions where the vertex remains simple. Simplicity persists after spreading out by upper semicontinuity of the dimension of endomorphisms, with the scalars present in every fibre.

**Lower bound.** Take any filling and retain only its chambers containing $v_*$. Their panels through $v_*$ have the prescribed boundary there, since no other chamber can meet such a panel as a face. Project the link to the coordinate apartment without increasing support. Explicitly send a subspace to the span of basis vectors indexed by jumps of its intersection dimensions with the standard ascending flag. Inclusions preserve the jump sets by injection of the associated graded subspaces, dimensions are preserved and coordinate subspaces are fixed. Thus this projection preserves incidence and signs and it fixes the prescribed through-vertex panels. After projection each such panel equation involves just two permutations differing by adjacent exchange, with equal incidence signs.

The adjacent-exchange graph is connected and bipartite by parity. Hence the joint kernel is exactly the line spanned by $(\epsilon_w)_w$. Every projected solution is of the form $((i_w+c)\epsilon_w)_w$ and at most one entry vanishes. The given $u$ attains the lower bound. More generally the through-vertex problem is solved by propagating an arbitrary initial zero coefficient along a spanning tree, checking every edge and shifting along the parity vector to cancel the most frequent signed value. This last minimization concerns the equations through the vertex only. For a full input one must check the opposite panels separately.

**Replay.** The [checker](rank_six.py) regenerates both inputs to the [stored certificate](evidence/rank-six/gap.json) and builds the panel keys from chains of subsets. It uses [Encabulator 2](../ENCABULATOR.md) to compute the kernel modulo the parity column over $\mathbb Q$. It independently reconstructs solutions by graph traversal, checks repeated values and detects three separate single-panel corruptions per rank.

    .venv/bin/python -B roadmap/rank_six.py --engine
    out=$(mktemp -d)
    .venv/bin/python -B roadmap/rank_six.py --generate "$out/rank-six"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$out/rank-six/gap.json" "$out/rank-six/J.json" "$out/rank-six/S.json"

| Rank | Through-vertex panels | Chambers | Rank of matrix | Kernel modulo parity | Minimum in example |
|---|---|---|---|---|---|
| 3 | 6 | 6 | 5 | 0 | 5 |
| 4 | 36 | 24 | 23 | 0 | 23 |
| 5 | 240 | 120 | 119 | 0 | 119 |
| 6 | 1,800 | 720 | 719 | 0 | 719 |

The input is a constructed boundary. No argument places every primitive orbit cycle in this family.

**Alternate model, 26 December 2026.** The [rank-two approach](TREES.md) gives [a different counting bound](TREE-BOUNDS.md) and [explicit fillings for a subclass](SUMS.md). For a primitive weight-two input covered by that vanishing result, [ORBIT §5](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) gives a characteristic-zero rank-six filling, hence bounded size outside finitely many places by [specialization](FINITE-ORBIT.md). The comparison gives no numerical bound for its size.
