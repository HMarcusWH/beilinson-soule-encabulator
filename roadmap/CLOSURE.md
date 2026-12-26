# A proof plan for rational Beilinson–Soulé over fields

26 December 2026 · [Target](../target.md) · [Elliptic calculation](SUMS.md#5-from-the-certificate-to-the-full-cycle) · [All-weight localization](VANISHING.md#1-one-sufficient-identity-in-each-weight)

**Open.** We seek $H^i_M(F,\mathbb Q(q))=0$ for every field $F$, $q>0$ and $i\le0$. Work on two problems in parallel. The elliptic calculation supplies a concrete test for a new family of boundaries. The disjoint translates in §3 give a sufficient rank inequality in arbitrary weight. Neither problem has a general solution here. The arguments below are research drafts for review.

## 1. Fill the corrected elliptic cycle

Use the [signed complex](TREES.md#1-the-chains-and-signs) for $E/\overline{\mathbb Q}$ and its [defect filtration](DEFECT.md#1-defect-and-a-distinguished-orientation). This route relies on the rank-two comparison in [KRS, Proposition 10.5(v), p. 102](https://arxiv.org/pdf/2606.23863#page=102) and the additional arguments in [TREES](TREES.md). Audit the passage to the simple relative complex, the signs of changes of corner and the treatment of stabilizers before using it as a statement about $K$-theory.

1. **Fix the input.** Use $z=c+hR(c)$ from [SUMS §5](SUMS.md#5-from-the-certificate-to-the-full-cycle). The raw first-slot expansion has nonzero boundary. Take the integer labels to multiples of a nontorsion point. Check $dz=0$ and oddness after every change of presentation.
2. **Generate columns.** Start with the two explicit differences in [DEFECT §5](DEFECT.md#5-fixed-sum-cycles-bound-in-defect-three). Generate new columns by the reduction below. For every five-cube retain all ten signed faces, recording why a face vanishes or why two faces agree. Keep all auxiliary marks and $F$ rows.
3. **Solve and replay.** Compute the exact kernel of the defect-three face matrix. Apply the remaining faces to this kernel. Normalize the resulting cycles by [DEFECT §3](DEFECT.md#3-quadruple-normal-form), saving the five-chains for the normalization. In the archived window a new boundary in $\ker J$ detected by the stored functional spans the missing direction modulo $S$. When there are extra rows, embed the old target by zero extension and solve on the union of rows. A nonzero pairing after dropping extra rows has no such implication. Lift the solve all the way back to $dY=z$ and check each original coefficient. Require rejection after changing a sign or omitting a nonzero face.

### Which defect-three columns to try

Write $\mathcal C_r=\mathcal C^{\le r}$ in this paragraph only. To decide which defect-two classes die in defect three, compute the image of
$$
 H_5(\mathcal C_3/\mathcal C_2)\xrightarrow{\delta} H_4(\mathcal C_2).
$$
A representative $y$ for a source class must cancel its defect-three faces. The remaining boundary gives $\delta[y]$. The following reduction concerns this relative calculation only.

**Reduction in the draft model.** Orient a five-cube along a minimizing line, as in [DEFECT (1)–(2)](DEFECT.md#1-defect-and-a-distinguished-orientation). In defect three write its extension data as a degree-three bundle $A$ and a projective functional $\phi$ on $H^0(A)$. For the image of $\delta$ it suffices to use the following five-mark lists.

- If $\phi$ is evaluation at $t$, retain lists containing $t$.
- Otherwise $\ker\phi$ is a base-point-free pencil of degree three. Retain lists whose multiplicities across its fibres are $3+1+1$ or $2+2+1$.

**Argument.** At fixed $(A,\phi)$, all six- and five-mark lists of distinct marks are simple because there are more than three marks. Their defect is three by (2). In these aligned presentations modification lowers the defect, so the differential modulo $\mathcal C_2$ is negative alternating deletion, with the resulting four-mark identifications imposed. In the evaluation case prepend $t$ to a list missing it. The resulting six-boundary replaces the original list by lists containing $t$. This works for any choice of minimizing line in an ambiguous presentation.

In the other case Riemann–Roch gives $h^0(A)=3$ and $h^0(A(-x))=2$. A base point of $\ker\phi$ would make $\phi$ evaluation. Each fibre of the resulting map to $\mathbb P^1$ therefore contains at most three distinct points, even at ramification. The minimizing line at five marks is unique. Indeed another line of defect at most three would force $h=1$ in the proof of (2), and a lift of $A(-x)$ forces $\phi$ to vanish on $H^0(A(-x))$. At four marks a second line of defect at most three would require either the same evaluation case or $h=2$ with both points $x,y$ of the divisor distinct marks. In the latter case the lift of $A(-x-y)$ forces $H^0(A(-x-y))\subset\ker\phi$. Its nonzero section vanishes at both marks, so they lie in one fibre.

Consequently a four-mark list in four different fibres has defect three and a unique minimizing line. It cannot cancel against another parameter or an evaluation row. Its aligned presentation has only the alternating signs on marks. For each fixed nonevaluation parameter let $a$ be its five-chain in the ordinary simplex on the points. If the total relative chain is closed, $b=\partial a$ is supported on at most three fibres per list and $\partial b=0$.

Filter these ordinary simplex chains by the number of occupied fibres, grading by **number of marks**. In the quotient at $r$ fibres, group terms by the particular $r$ fibres. Ordering those fibres identifies each summand with the tensor product of their nonempty simplex complexes, with deletion of a last point in a fibre set to zero. Each factor has homology only in mark degree one by coning. Over $\mathbb Q$ the tensor product has homology only in degree $r$. For $r\le3$ there is no degree-four homology. Descending in $r$ thus gives $b=\partial a'$ with $a'$ using at most three fibres per list. All of these operations use finite chains. The ordinary cycle $a-a'$ is removed by a six-mark cone at a fresh point, hence by a relative boundary. The only other shape is $3+2$. Coning it at a point in a third fibre replaces it by the two shapes listed above. This proves the reduction.

**Next calculation.** At a four-mark collision enumerate every second minimizing line and its reversal sign. Assemble the identifications before taking the kernel. Include ramified fibres and coincidences of different presentations. Test the six-mark replacements by computing their complete boundaries twice. The reduction limits shapes. It leaves infinitely many pencils and gives no surjectivity of $\delta$.

## 2. What would close the elliptic case

| Scope | Required proof | Inadequate test |
|---|---|---|
| One relation | Exhibit the signed five-chain of §1 or prove vanishing independently. | A separator against the two known columns tests that library alone. |
| Infinite cyclic support | Fill $D$ times every alternating seed in [SUMS §3](SUMS.md#3-complete-description-on-an-infinite-cyclic-subgroup), with the cone correction. Include specializations where points coincide. | Translating one determinant does not cover arbitrary orbit triples. |
| All inputs of defect at most two | Kill the full kernel in [SUMS (1)](SUMS.md#1-the-remaining-linear-map) for every finite support in $E(\overline{\mathbb Q})$, including free rank above one and torsion. Allow fillings of higher defect. | The eight-sum argument requires pairwise nontorsion differences. |
| All four-cycles | Reduce a general odd cycle of defects four and three to defect at most two by actual boundaries. Alternatively kill its image directly. Permit five-cubes up to defect five. | Surjectivity of $\delta$ alone leaves cycles born at higher defect. |

For a sufficient descent, at $r=4$ and then $3$ kill the leading class in $H_4(\mathcal C^{\le r}/\mathcal C^{\le r-1})$ for each actual cycle of defect at most $r$. Subtract the lifted boundary and retain the lower terms. If a leading class survives, allow combinations of higher-defect five-cubes whose extra faces cancel, as in §1. The input bound of four follows from [DEFECT §1](DEFECT.md#1-defect-and-a-distinguished-orientation). The [odd projection](TREES.md) suffices over algebraic constants. Finite transfer and continuity give descent to number fields for the curves treated.

**Alternative exits for the same target.** Prove $o(\log\log p)$ support along a sequence for each fixed primitive input in the [rank-six simple-chamber test](SPLIT-LOCUS.md#4-in-fact-only-simple-chambers-need-to-be-counted), or kill the [odd transgression image after primitive projection](SYMPLECTIC.md#7-a-split-quotient-and-the-sign-that-matters). The [graph kernel](PARITY.md#8-an-infinite-dimensional-kernel-on-the-faithful-part) leaves its quotient undetermined. Keep the [product example](SQUARE.md) as a negative control. Count slots, rank-two five-cubes and rank-six chambers separately.

**Limit of this route.** Even success for all elliptic curves over number fields would leave other fields and higher weights. For the characteristic-zero weight-two route via [independent copies](SWAP.md#4-what-must-be-proved-at-the-chosen-quadratic), show both vanishing of the corrected map and generation of every inverse transfer at $t^2+1$ over $\mathbb R$, with the comparisons audited. A one-pair calculation on the test elliptic curve supplies neither general assertion.

## 3. A rank test that reaches every weight

**Disjoint translates.** Use the actual rational groups $H^i_m(L)=K_{2m-i}^{(m)}(L)_{\mathbb Q}$. Fix $m\ge3$, $R=k_0(x_1,\ldots,x_d)$ with $k_0=\mathbb Q$ or any $\mathbb F_p$, and a finite-dimensional subspace $V\subset H^1_m(R(t))$. Use an independent variable $u$ and $n\ge1$ embeddings
$$
 \iota_j:R(t)\longrightarrow R(u)(t),\qquad t\longmapsto t+u^j,
 \qquad 1\le j\le n.
$$
Write $\overline V$ for the image modulo $H^1_m(R)$. Then
$$
 \dim_{\mathbb Q}
 \frac{H^1_m(R(u))+\sum_j \iota_j V}{H^1_m(R(u))}
     = n\,\dim_{\mathbb Q}\overline V. \tag{1}
$$

**Proof.** Use [affine-line localization, Weibel V.6.7.1, p. 43](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=43) in [Adams weights, KRS Example 10.8, p. 103](https://arxiv.org/pdf/2606.23863#page=103), as in [VANISHING (1)](VANISHING.md#1-one-sufficient-identity-in-each-weight). The quotient by the base injects by its finite residues, which take values in $H^0_{m-1}(\kappa(P))$ for monic irreducibles $P\in R[t]$.

A prime $P$ remains prime over $R(u)$ by pure transcendence. Extension followed by the change of variable carries it to $P(t+u^j)$, with residue field identified with $\kappa(P)(u)$. Under this identification the residue is the restriction of the old one. Indeed flat extension of scalars gives an exact functor on the localization sequences. On a module supported at $P$ of length one it gives the residue field at the new prime, still of length one. Dévissage and naturality of the connecting maps give the assertion. This argument also treats inseparable primes. The restriction on residue groups is injective by the same localization sequence in the variable $u$.

For $i\ne j$ even two different original primes cannot yield a common translated prime. A common root would give a difference of two elements algebraic over $R$ equal to $u^i-u^j$, which is transcendental in every characteristic. Thus a sum of the $n$ copies which belongs to the new base has zero residues in each copy separately. Each original summand belongs to the old base. Conversely base classes remain base classes. This gives a direct sum of $n$ copies of $\overline V$ and proves (1).

### A finite certificate

Choose a chain model computing the actual groups, with compatible base and variable-change maps. For example, in the [higher Chow approach](VANISHING.md#3-a-parallel-experiment-that-reaches-every-weight) audit the cubical comparison, degeneracies and flat pullbacks first. Let $C$ be a finite list of closed degree-$(2m-1)$ chains of codimension $m$ over $R(t)$ representing a spanning list for $V$. Put $T_n=[\iota_1 C,\ldots,\iota_n C]$. Make $A$ out of any finite collection of verified boundaries from degree $2m$ over $R(u)(t)$ and closed base chains over $R(u)$. Use **all** rows in common coordinates modulo only verified chain identifications. Compute
$$
 r_n=\operatorname{rank}_{\mathbb Q}[A\mid T_n]-\operatorname{rank}_{\mathbb Q} A .
$$
Passing to homology modulo the base can only decrease this dimension. By (1),
$$
 r_n\ \ge\ n\dim_{\mathbb Q}\overline V.
$$
Thus **$r_n<n$ suffices** to show that every input class is from $R$. For one input this asks for just one dependence
$$
 \sum_{j=1}^n a_j\iota_j c=dY+b,\qquad
 (a_j)\ne0,\qquad db=0,\quad b\text{ over }R(u).
$$
For several inputs a single dependence could involve only classes already known to be constant. Use the rank test or run the single-input test separately. For a rank upper bound one can also supply at most $n-1$ extra columns $L$ and solve $T_n=AX+LY$ exactly. Independently recompute the geometry and substitute each column before accepting it.

### Why the universal test would finish the conjecture

Suppose such finite witnesses exist for every $C$, every $d\ge0$, every prime field and every $m\ge3$, with $n,A$ allowed to depend on the input. Then $H^1_m(R(t))$ comes from $R$. Surjectivity of the genuine localization map forces $H^0_{m-1}(\kappa(P))=0$ at every finite prime. The formal residue quotients of [KRS Theorem 10.9](https://arxiv.org/pdf/2606.23863#page=103) would lose information here.

Every finitely generated field over its perfect prime field has a separating transcendence basis and one further algebraic generator by [Stacks, Lemma 10.45.2](https://stacks.math.columbia.edu/tag/05DU) and [Stacks, Lemma 10.42.3](https://stacks.math.columbia.edu/tag/030I). This realizes it as such a $\kappa(P)$, allowing $P$ linear. Pass to arbitrary fields by continuity. Weight one follows from $\mathbb Z(1)\simeq\mathbb G_m[-1]$. Iterating the linear residue at zero in fresh variables gives
$$
 H^0_{q+s}(F(t_1,\ldots,t_s))\twoheadrightarrow H^{-s}_q(F),\qquad q,s\ge1 .
$$
This gives every negative degree. See [VANISHING §1](VANISHING.md#1-one-sufficient-identity-in-each-weight) for these steps. Conversely full vanishing makes every such class a base class. Take $n=1$, choose base representatives and a finite boundary witness for each difference. Then $r_1=0$. Thus the universal rank test is equivalent to the target, assuming the chosen model computes the indicated groups. Equation (1) gives a **lower** bound. The required upper bound is open.

## 4. Work order and rejection tests

| Order | Deliverable | Acceptance test |
|---|---|---|
| 1 | Verify the new elliptic columns in §1 and build a separate chain encoder for §3. | Replay every signed boundary from the defining data. Check admissibility at all faces, multiplicities and $d^2=0$. Reject a deliberately dropped row. |
| 2 | For $m=3$ then $4$, use $n=2$ on constants and closed boundaries whose fillings are withheld. Include single-prime transfer inputs from [VANISHING §3.1](VANISHING.md#31-supply-inputs-with-known-geometry). | Produce a nonzero translate dependence. Report which inputs were constructed from known boundaries. Do not feed an unknown residue filling into the search. |
| 3 | Test a wrong-degree control, the Milnor symbol $\{t,x_1\}\in H^2_2(R(t))$ for $d\ge1$. Include characteristics two and three. | Each prime $t+u^j$ detects just one copy with nonzero residue $\pm[x_1]$. Any reported $r_n<n$ here invalidates the encoder. |
| 4 | Seek a parameterized relation for a single arbitrary closed chain. Allow a finite sum of simpler closed chains on the right, and additional independent variables. | Prove a well-founded decrease for every remainder, simultaneously over all rational base dimensions. Keep the distinguished variable $t$ out of every enlarged base. By induction the simpler chains are base classes. Then (1) applies. Explicitly record vertical faces and failures of proper intersection in the [prism attempt](VANISHING.md#33-where-a-proof-could-enter). |
| 5 | Audit coverage of all degrees, fields, characteristics and weights. | Prove the construction on arbitrary closed combinations or prove a generating theorem for the family used. A finite search failure concerns only its chosen columns. |

Use [Encabulator 2](../ENCABULATOR.md) for exact matrix solves and certificate replay. Keep the two chain models separate. No map from the elliptic slot matrices to the general higher Chow matrices has been established. The missing mathematical step is a universal way to obtain the dependence in §3, or an independent proof of an equivalent bound such as [HORNER (6)](HORNER.md#8-a-bound-of-at-most-one-by-alternating-the-coordinates).
