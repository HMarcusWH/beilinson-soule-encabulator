# Finite corrections for up to three reciprocal pairs

Computer-assisted argument for review. Work over a characteristic-zero field $F$, with rational coefficients and finite alternating chains. We use the definitions and field inputs in [Campaign 6](../campaign6/Comparison.md). In particular we use its deduction from Kupers, Rudenko and Sierra, [Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102), together with [P1](../proofs/P1-theorem-A-weight-two.md), for rational function fields over number fields. No vanishing theorem over arbitrary curve fields is assumed.

## 1. Statement

Let $c$ be a triangle combination on $\mathbb P^1(F)$ with
$$
dc=0,\qquad \pi_{\mathrm{aff}}c=0,\qquad \rho c=-c,\qquad \rho(a)=1/a.
$$
Here $d$ is alternating deletion, $\pi_{\mathrm{aff}}$ takes affine coinvariants, $\pi_j$ takes projective coinvariants on $j$ labels, and $h_a$ prepends $a$. Keep only terms meeting neither $0$ nor $\infty$ and call the result $t$. Ignore $1,-1$ when counting reciprocal pairs among the labels of $t$.

**Claim.** If the count is at most three, a finite five-point chain $w$ over $F$ exists with
$$
\pi_5 w=0,\qquad dw=(h_0-h_\infty)c.
$$

By [Support §§1–3](../campaign6/Support.md) we may use the reduced problem
$$
\rho t=-t,\quad A(t)=\pi_{\mathrm{aff}}(2t-h_0dt)=0,\quad
Z(t)=\pi_5 h_\infty h_0t\ \in\ dP_6.
$$
The last condition is the goal. If $d\pi_6 u=Z(t)$, use $w=h_\infty h_0 c-du$. This also explains why a sum of projected images of previously solved inputs suffices, even if the triangle itself is outside their span.

For fewer pairs, or transcendence degree zero, two or three on three pairs, the claim follows from Campaign 6. Assume three pairs with transcendence degree one over $\mathbb Q$. If two representatives are algebraic, the third is independent and can be removed by Support §3. Hence assume at least two are transcendental. The ten labels in order are
$$
(\infty,0,1,-1,x,1/x,y,1/y,z,1/z).
$$
Adjoining missing fixed points and extending by zero is harmless. Any two representatives now generate a field of transcendence degree one. The order and choice of representatives may change below.

## 2. Affine matches and the use of one equation

For a finite triple $(a,b,c)$ record $(c-a)/(b-a)$. Affine equivalence up to reordering is equality after one of six permutations, with its sign. Triples containing infinity are already zero in affine coinvariants by the reflection exchanging the other two labels. The 84 finite triples give rows. The 31 columns are the signed anti-invariant orbits of triples avoiding the anchors. They include self-orbits with reversed orientation. Equivalences identify rows with sign, and an odd stabilizer kills its row.

Cross multiply the ratios using homogeneous coordinates and factor every nonidentity difference over $\mathbb Q[x,y,z]$. Discard factors forcing collisions. On distinct labels the affine matrix is determined by the generic matches and the **union** of the edge lists of the irreducible factors that vanish. Call such factors active. This uses all comparisons including nontrivial self-comparisons. There are 8,440 possible factors. Reordering the three pairs and inverting representatives relabel the points. Simultaneous negation is an affine projectivity commuting with inversion and fixing the anchors. These operations preserve the problem. Clearing Laurent monomials and normalizing gives 191 orbits. Both the orbit partition and all ranks are computed over the rationals.

Write $K_p$ for the kernel using just the generic matches and the edges from $p$, and $K_*$ for the kernel with all actual matches. Thus $K_p\subseteq K_*$ for active $p$. Adding signed identifications can only lower the rank. The generic rank is 28. Generically $Z$ is zero on the kernel by independent-pair pruning. Projective equalities of five-tuples persist at any specialization with distinct labels, by cross multiplication of their two cross ratios.

**Each $K_p$ for an active $p$ contributes only fillable images.** Here are the details needed when the equation has singular specializations.

- If the rank is 28, the generic kernel still spans.
- If $p$ is linear in some representative, write it as $au+b$ in that variable. At the point in question $a\ne0$. Indeed $a,b$ are relatively prime, and simultaneous vanishing would force the other two representatives to be algebraic. Substitute $u=-b/a$ with the other two variables independent. This is the generic point of $p$ and only the recorded identifications hold there. The field is rational, so Campaign 6 gives a finite projected filling. It specializes to the input by [Support §7](../campaign6/Support.md#7-a-specialization-criterion-allowing-collisions-of-auxiliary-points), since the target labels are regular and distinct. The auxiliary points may collide.
- Among the factors with **no** variable of degree one, only the orbits represented by $z^2+1$ and $x^2-xz+z^2-1$ lower the rank. This is checked in the census and by the independent rank calculation. At the generic point each has a free variable. Remove its pair using Support §3. The deleted part has zero projected image by projectivities on the given labels and is separately in the reduced kernel. Both properties persist at the input, even if that variable is no longer independent. The remainder uses at most two pairs and is covered by Campaign 6.

If at most one factor is active we are done. The same holds whenever the actual kernel is spanned by kernels of individual active factors. Equality of rank with one such matrix suffices.

## 3. Covering all intersections

Choose the earliest active orbit in the published ordering in [charts.json](charts.json), and relabel so the corresponding factor is its representative $p$. The first 141 representatives are linear in $z$. The remaining 50 have degree at least two in $z$ and no degree-one variable. Each representative has positive $z$ degree. The ideal of relations on $x,y$ is a height-one prime, generated by one irreducible $g(x,y)$ over $\mathbb Q$.

For a distinct active factor $q$, the nonzero polynomial $\mathrm{Res}_z(p,q)$ is divisible by $g$. If $q$ is independent of $z$, use $q$ itself. Nonvanishing follows from primitivity and irreducibility over the fraction field, and divisibility at a common root also holds if a leading coefficient drops. Thus each possible $g$ occurs in the enumeration. Group together all $q$ giving the same $g$. The counts below are chart and factor pairs, with repetitions between charts possible. They are not counts of distinct curves.

| Outcome | Linear charts | Nonlinear charts |
|---|---:|---:|
| Groups examined | 662,247 | 27,513 |
| Excluded by coincidences, denominators or priority | 41,169 | 254 |
| Direct rational parametrization | 156,522 | 0 |
| Rank implies a lift from a single divisor | 463,122 | 27,134 |
| Requiring further analysis | 1,434 | 125 |

### Linear charts

Here $p=az+b$ with $a\ne0$ at the input. Reject factors of $a$ and of pairwise determinants after substitution. Membership in the group of $g$ is *equivalent* to vanishing of $q$, since the resultant is the substituted value times a power of the unit $a$ up to sign. A group containing an earlier orbit can therefore be skipped. If $g$ is linear in $x$ or $y$, solve for that variable to obtain a rational function field in the other variable over $\mathbb Q$. The coefficient cannot vanish in the field of the irreducible curve. Otherwise compare the resulting rank with the smallest rank among the active single equations. Equality gives the lift of §2.

For the remaining 1,434 groups the field of definition is exactly the fraction field of $\mathbb Q[x,y]/(g)$, with $z=-b/a$. Every projective test uses both cross ratios. A finite-field point of the chart with no collisions filters candidate matches. Every positive match is verified by polynomial remainders modulo $g$ in characteristic zero. The test only needs the signed equivalences used in each filling. No probabilistic vanishing or rank assumption is used.

| Projected dimension | 0 | 1 | 2 | 3 | 4 | 5 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Groups | 951 | 272 | 154 | 38 | 15 | 2 | 2 |

The 483 nonzero images require 778 basis fillings. For each, the checker verifies that the selected columns span the projected kernel and that the recorded six-point boundary has the required signed orbit sums. [The certificate guide](README.md) explains how to reconstruct every vector.

Six groups have a one-dimensional defect on the original labels. In each, $x,z$ are algebraic and the $y$ pair is free. Their existence is already covered by §1. To obtain explicit fillings we delete the free pair from the target and use the two slots for a new reciprocal pair. The old and pruned projections agree. The new boundary fills the pruned projection, so it fills the original projection in the union of the supports. The correction formula in §1 uses the **original** cone. The recorded dual vectors concern only the old support.

### Nonlinear charts

Use only the current and later orbits. The groups of $q$ from resultants can overestimate the true sets, because different factors can meet different roots in $z$. For this reason no earlier-orbit rejection is performed here. Reject collisions on $x,y$ and their fixed labels only. If even the overestimate leaves the rank of the pivot $p$ unchanged, the actual kernel equals $K_p$.

Of the remaining 125 groups, 93 omit one of $x,y$ from both $p$ and $g$. The other one is algebraic, and then $z$ is algebraic by primitivity of $p$. This is the free-pair case. For the other 32, [nonlinear.py](nonlinear.py) checks all 176 nonempty subsets of the candidate factors. The empty subset was covered in §2. For 166 subsets the sum of the individual kernels spans the kernel for the subset. The ten other subsets force the following alternatives.

- Eight in chart 166 force $x+yz=0$ or $xy+z=0$, both in earlier orbit 2. They cannot be first in chart 166.
- Two in chart 181 force $z$ rational over $\mathbb Q(x,y)$, with $g=x^2-xy+y^2+s(x+y)+1$ for $s=\pm1$. As a quadratic in $x$ it has discriminant $-3(y+s)^2$. Hence the field is $\mathbb Q(\sqrt{-3})(y)$ and the number-field rational case applies.

In all ten cases, reduce an active $q$ by the quadratic $p$ in $z$ modulo $g$ after clearing leading coefficients. The code checks the leading coefficient is nonzero modulo $g$ and finds a linear remainder with nonzero slope. This determines $z$ uniquely if the subset occurs. In chart 166 its resultant with the indicated earlier equation vanishes modulo $g$. In chart 181 the calculation of the discriminant uses the actual $g$.

These cases exhaust the comparison patterns for the stated support. The argument establishes the claim subject to the cited field comparisons and the finite computations. It supplies no bound on auxiliary points for the field-theoretic steps. It has not been formalized in Lean.
