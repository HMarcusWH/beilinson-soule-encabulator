# A plan for rational Beilinson–Soulé over fields

26 December 2026 · [Target](../target.md) · [Weight-two plan](PLAN.md) · [Local proof](L-Z-C2.md) · [Handover](../HANDOVER.md)

**Open.** The target is $H^i_M(F,\mathbb Q(q))=0$ for every field $F$, every $q>0$ and every $i\le0$. The [formal degree-two theorem](DEGREE-TWO.md) covers every field. The [split cubic theorem](CUBIC.md) and [mixed cases](MIXED.md) raise the degree for certain inputs. There is still no proof even of the general weight-two, degree-zero case.

**Current execution plan.** [CLOSURE §3](CLOSURE.md#3-a-rank-test-that-reaches-every-weight) uses shifts by powers of a fresh variable. A single nontrivial dependence modulo the base suffices for one closed input. The open task is to produce such dependences in general.

**One quadratic per characteristic.** [Independent copies](SWAP.md) give a third equivalent test. In characteristic zero take the minus part over $\mathbb C/\mathbb R$. In positive characteristic exchange the two factors of a tensor product and pass to fractions. This works for genuine rational motivic groups. Only the degree-zero weight-two case in characteristic zero has the specified cubic endomorphism comparison here.

**Two approaches.** The translation problem below and the [alternating higher Chow bound](HORNER.md#8-a-bound-of-at-most-one-by-alternating-the-coordinates) are each equivalent to the full target. The latter asks for a dimension of at most one over $\mathbb Q$ in even weight $q$, zero in the other cases. The weighted residue group of the last intersection measures the entire excess. An argument that assumes its vanishing is circular.

## 1. One sufficient identity in each weight

Write $H^i_m(K)=H^i_M(K,\mathbb Q(m))=K^{(m)}_{2m-i}(K)_{\mathbb Q}$ in the [conventions of the project](../target.md). Let $k_0$ be $\mathbb Q$ or $\mathbb F_p$ for **any** prime $p$, and set $R=k_0(x_1,\ldots,x_d)$, $d\ge0$. Use a fresh variable $t$. Write $\tau$ for the action induced by $t\mapsto t+1$.

> **Translation problem, open.** For every such $R$, every $m\ge3$ and every $\alpha\in H^1_m(R(t))$, prove that some integer $N=N(\alpha)\ge1$ satisfies
>
> $$
> (\tau-1)^N\alpha=0. \tag{T}
> $$
>
> It suffices to prove the case $N=1$. Allowing larger $N$ makes induction on a filtration possible.

**Why this is enough.** This is a reduction using standard inputs, with no higher polylogarithmic comparison assumed. In particular (T) is itself as strong as the conjecture when quantified as above. The proof explains exactly where a new theorem is needed.

1. **Use genuine motivic groups.** For any field $K$, the affine-line localization sequence in rational Adams weights gives

   $$
   0\longrightarrow H^i_m(K)\longrightarrow H^i_m(K(t))
   \xrightarrow{\partial}\bigoplus_{P}H^{i-1}_{m-1}(\kappa(P))
   \longrightarrow0. \tag{1}
   $$

   Here $P$ ranges over **all** monic irreducibles in $K[t]$, including linear ones. We use $m\ge2$ and $i\le1$. See [Weibel, V, Corollary 6.7.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=43) for the sequence and [Kupers–Rudenko–Sierra (KRS), Example 10.8, p. 103](https://arxiv.org/pdf/2606.23863#page=103) for the weight shift via Soulé, Théorème 4. In $K$-indices the residue decreases $2m-i$ and $m$ by one. The sequence is natural for affine changes of $t$, with the induced identifications on residue fields. Each class has only finitely many nonzero residues.

2. **Kill the residues.** Put $K=R$ and $i=1$. In characteristic zero, (T) makes the span of the forward translates of any one class finite-dimensional. Indeed expanding the power expresses $\tau^N\alpha$ in terms of earlier translates. The residue supports of all its translates then lie in the finite union for those first $N$ classes. A nonempty support cannot have this property. A monic polynomial has finite translation stabilizer, since a chosen root must be sent to a root. Its integer translates in characteristic zero give infinitely many primes.

   In characteristic $p$, $\tau^p=1$. Over the coefficient field $\mathbb Q$, the gcd of $X^p-1$ and $(X-1)^N$ is $X-1$. Thus (T) implies $\tau\alpha=\alpha$ for **every** class. Conjugating this operator identity by $t\mapsto ct$ for $c\in R^\times$ gives invariance under all translations. If $R$ is infinite the same finite-support argument applies. For $R=\mathbb F_p$ the residue fields are finite and their positive rational $K$-groups vanish by [Quillen’s finite-field calculation, Weibel IV, Corollary 1.13](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=10). This handles $p=2$ as well.

   By (1), every class is therefore from $R$. Surjectivity of the residue map forces $H^0_{m-1}(\kappa(P))=0$ for every $P$.

3. **Cover the fields.** Every finitely generated field over its perfect prime field has a separating transcendence basis. By the [primitive element theorem and Stacks, Lemma 10.42.3](https://stacks.math.columbia.edu/tag/030I), the remaining extension is $R[t]/(P)$. Degree one is allowed. Pass to arbitrary fields by continuity of algebraic $K$-theory under filtered unions and naturality of Adams operations. In particular, a finite representative and its weight equation descend after increasing the finitely generated subfield. We obtain degree zero for all weights $q=m-1\ge2$. Weight one follows from $\mathbb Z(1)\simeq\mathbb G_m[-1]$ over fields.

4. **Recover negative degrees.** The $P=t$ component of (1) gives a surjection
   $$
   H^{1-s}_{q+1}(F(t))\twoheadrightarrow H^{-s}_q(F),\qquad s\ge1.
   $$
   Iterating with fresh variables shows that degree zero in weight $q+s$ suffices for degree $-s$ in weight $q$. For instance the first missing negative degree at weight two requires degree zero at weight three by this route. No vanishing assumption on a lower weight in a negative degree entered step 2.

Conversely, the full conjecture annihilates the right side of (1) at $i=1,m\ge3$, so every class comes from the base and (T) holds with $N=1$. This proves the equivalence. The distinction between the affine **scheme** and its **generic point** matters. Homotopy invariance on $\mathbb A^1$ alone leaves all the residue terms.

### A control that must fail

At degree two, the Milnor symbol $\{t,u\}$ gives a negative control for (T) on $H^2_2$. Choose $u=2$ over $\mathbb Q$, or $u=x_1$ over $\mathbb F_p(x_1)$. The difference $\{t+1,u\}-\{t,u\}$ has residue $\pm\{u\}\ne0$ at $t=0$. In characteristic zero the translates have disjoint finite zero primes. In characteristic $p$ use the gcd argument above. A proposed homotopy that works in all cohomological degrees would incorrectly kill this example.

## 2. Use the local theorem where it applies

For the initial formal calculation take $R=\mathbb Q(x_1,\ldots,x_d)$. [KRS, Corollary 10.7 and Example 10.8](https://arxiv.org/pdf/2606.23863#page=102) identify $H^1_3$ on $R$ and $R(t)$ with the corresponding formal $H^1(\Gamma_3)$, using $K_4^{(2)}=0$ on these **rational bases**. For other bases check the product term in Theorem 10.6. For the formal group over a general base, Theorem 10.9 has residue **quotients** by the base image. Using those quotients in (1) would invalidate the all-weight proof.

Apply the [Campaign 22 reduction](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test) with its stated comparisons. A sufficient condition is (G3) in every $t$-degree. For an alternative test, seek a formal relation witness for $(\tau-1)^N z$ **on closed representatives** $z$. If testing $Jz=0$ instead of full closedness, follow the constant and mixed tensor corrections in Campaign 22. In particular, a base remainder suffices for (T) after one more difference. Keep the constants of [KRS Definition 7.20, p. 80](https://arxiv.org/pdf/2606.23863#page=80) during full reconstruction.

### 2.1 Assemble the degree-two proof

The [single-centre assertion](SPLIT-OBSTRUCTION.md) is false. The revised plan uses two different substitutions into the same 22-term relation. The unrestricted [split quadratic step](SPLIT.md) is proved over every field. This removes a whole search from the earlier plan.

1. Apply [Step A](W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic) to a closed combination of degree at most two. Eliminate triangles with more than one irreducible vertex using the three-term relation.
2. At every remaining irreducible quadratic $P$, recover its finite edge cycle. Use the [local theorem](DEGREE-TWO.md#1-complete-local-theorem), lifting every tuple to **whole** 22-term instances with [the explicit field parameters](DEGREE-TWO.md#3-lift-the-actual-local-witnesses), including degree-one terms and constants. They introduce no other irreducible vertex. Over $\mathbb F_2$ use the [direct certificate](DEGREE-TWO.md#4-the-field-with-two-elements) for the entire problem instead. The number of centres decreases.
3. For each remaining split quadratic choose a Möbius coordinate $x$ taking a zero, pole and one-point to $0,\infty,1$. Write $f=ex(1-d+dx)/(1+(e-1)x)$. The [explicit substitution](w3_split.py) into $R_3(x,d,e)$ produces $-[1/f]$ plus terms of degree at most one. Apply inversion. The number of quadratics decreases.
4. Apply the [degree-one lemma](../campaign22/PLAN.md#a-solved-base-case-and-a-canonical-target-for-split-maps) to the closed remainder. Recompute the signed column sum and $J$ from the original field symbols, keeping all exterior coordinates through the final cancellation. The square $9/t^2$ at $P=t^2-2$ is a negative control for the restricted method and a positive control for step 3.

**Current scope.** This proves unrestricted (G3) through degree two over every field. The conjecture using only the family $E$ in place of arbitrary 22-term relations is unnecessary for (G3).

### 2.2 Local groups and the choice of centre

The prime $P$ sets the torus. By the [classification](DEGREE-TWO.md#1-complete-local-theorem) all abelian groups except $C_3$ satisfy (L). A finite subset lying in a subgroup of order three can use a larger subgroup. The torus itself has exactly three elements only over $\mathbb F_2$. Thus neither extra torsion at a prescribed prime nor high free rank requires changing the base field. The [product-generator conjecture](LOCAL-RANK-TWO.md#6-why-the-product-generators-do-not-suffice) fails already in rank two.

### 2.3 The first arithmetic step

Use [W3 §§5–6](W3.md#5-what-this-says-about-the-conjecture). Separate the maximum degree of the rational functions from the maximum degree of irreducibles in their divisors. Also separate both from the support of the **motivic residues**. Use [the split cubic reduction](CUBIC.md), [three pairs](MIXED.md) and [two pairs](TWO-PAIRS.md) first. The remaining [one-pair test](ONE-PAIR.md) uses the positions on the pencil as well as the group law. The [six-term cocycle](SIX.md) and [exact correction](CORRECTION.md) now isolate the map to test.

**Status, 26 December 2026.** For this degree-three range in characteristic zero, [the relative comparison](RELATIVE.md) and [support theorem](PURITY3.md) settle the control with sole nonsplit prime $x^2-y$ over $\mathbb Q(y)$. For $x^2-(y^3+17)$ the possible residue lies in the elliptic function field. Determine whether the [resulting endomorphism](CORRECTION.md#5-the-endomorphism-at-a-quadratic-point) is zero and whether it is onto. A proof of both would kill that relative residue group. Neither is known here. See the [source](CIRCLE.md), [transfer](TRANSGRESSION.md), [rank-five reduction](ORBIT.md) and [bounded filling test](FINITE-ORBIT.md). [Non-Galois cubic points](CUBICPRIME.md) preserve support if no cyclic cubic occurs. A bound on the remaining cyclic ambiguity is weaker than purity.

For a proposed descent, use the filtration by maximum function degree. Let $Z_D$ be the closed combinations supported in degree at most $D$. Seek, for $D\ge3$,

$$
 Z_D \subseteq Z_{D-1}+\mathcal R,\qquad\text{or}\qquad
 (\tau-1)^{N(z)}z\in Z_{D-1}+\mathcal R\quad(z\in Z_D).
$$

Translation preserves the filtration and relations. The second version also suffices by induction once the low-degree classes have been handled. Intermediate relations can have larger degree, but every exterior coefficient must cancel. Use closed representatives throughout. For a proof targeted at a single quadratic residue, **Gen₂** asks for representatives of degree at most two from arbitrary degree. It additionally requires a justified connection to that residue, including purity and moving where used. A single cubic calculation cannot supply this.

**Exit.** Prove the descent for every $D$ and every rational base, with arbitrary prime degrees, multiplicities and finite supports. Passing this step via the formal route would establish degree zero in weight two in characteristic zero, subject to the comparisons. The [configuration route](../campaign6/Comparison.md) and [arithmetic route](trackC.md) remain independent tests for that case.


## 3. A parallel experiment that reaches every weight

Work in Bloch's cubical complex $z^m(L,\bullet)_{\mathbb Q}$ modulo degeneracies, with $L=R(t)$. Use all admissible cycles. In degree $2m-1$ its homology is $CH^m(L,2m-1)_{\mathbb Q}=H^1_m(L)$. Keep the rational comparison and the cubical model as explicit inputs to be audited, especially for imperfect fields. See the [Campaign 3 conventions](../proofs/P8-campaign3-cycles.md#1-conventions-fixed-for-all-of-campaign-3), [Park, Theorem 3.0.1 and §2](https://arxiv.org/pdf/2108.13561#page=5) for cubical localization and [Mazza–Voevodsky–Weibel, Lecture 17](https://www.claymath.org/wp-content/uploads/2022/03/Motivic-Cohomology.pdf#page=151) for the corresponding simplicial formulation. The proof of the reduction in §1 uses the Adams-weight exact sequence directly.

**The first experiment beyond the trilogarithm is $m=4$.** Construct actual chains in
$$
z^4(L,8)_{\mathbb Q}\xrightarrow{d}z^4(L,7)_{\mathbb Q}
\xrightarrow{d}z^4(L,6)_{\mathbb Q}.
$$
The corresponding residue target is $CH^3(\kappa(P),6)_{\mathbb Q}$. This tests degree zero in weight three. Extending an $m=3$ symbol encoder without a comparison to those groups would leave a gap.

### 3.1 Supply inputs with known geometry

- **Positive controls.** Use constants and finite boundaries $z=dB$. The expected fillings are zero and $(\tau-1)B$, respectively. Withhold the chains $B$ from the search. Include the degree-two negative control from §1 and deliberate face-sign and multiplicity errors.
- **Single-prime inputs.** Let $E=R[a]=\kappa(P)$. Take an admissible closed $v\in z^{m-1}(E,2m-2)_{\mathbb Q}$. On $\mathbb A^1_E$ take the graph with first cube coordinate $t-a$ times $v$, then push it along the finite projection to $\mathbb A^1_R$. The first zero face at $t=a$ has multiplicity one and residue field $E$. There is no finite pole face. The other faces cancel modulo degeneracies. With the convention zero minus infinity the boundary is the pushforward of $v$ at $P$. The generic fibre is a closed input with just that prescribed finite residue, possibly zero in homology. Check face properness and pushforward multiplicities in the implementation. Begin with known boundaries for $v$. An algorithm requiring a filling of arbitrary $v$ to start would assume the desired vanishing.
- **Stress tests.** Include inseparable closed points in the implementation, nonlinear cycles outside a chosen graph library, repeated factors, and positive characteristics two and three. Run both a split prime and an irreducible prime. Report kernel dimension and the rank supplied by planted boundaries separately. An empty kernel proves nothing about the search method.

### 3.2 A finite certificate with a universal mathematical target

For a finite list $S$ of admissible generators in degree $2m-1$, compute the exact signed face matrix $D_S$ modulo degeneracies. Let $C$ be a basis matrix for $\ker D_S$. Generate a list $U$ in degree $2m$. In one common coordinate space including **all** its faces and the translated input, seek
$$
 D_U X=(\tau-1)^N C. \tag{2}
$$
Both sides are degree $2m-1$ chains. The previous matrix $D_S$ has rows in degree $2m-2$. Verify $d^2=0$, proper intersection with every face, rational coefficients, multiplicities and all cancellations independently. Verify each column of $X$ by exact substitution. The equivalent rank check is equality of the ranks of $D_U$ and $[D_U\ \ (\tau-1)^NC]$. To reproduce a failure for fixed $U,N$, store a functional annihilating the former but detecting a target column.

Asking for some finite $U,N$ for **every** $S$ is equivalent to (T) in this model. For the reverse construction take the maximum of the exponents on a finite basis and apply the remaining differences to their fillings, then take the finite union of their supports. A bounded failure tests that library and exponent only.

### 3.3 Where a proof could enter

Start by attempting the prism given by substituting $t+s$ with $s$ the affine coordinate on the extra cube, faces $0,1$. Record every place where the closure of a cycle over the parameter line acquires a vertical face or meets a deeper face improperly. The naive prism can fail precisely there. Its endpoints alone do not certify a homotopy.

The concrete proof target is an exhaustive filtration of **closed combinations**, indexed by a well-founded order, such that for every $z$ one can produce a finite admissible $B$ and a closed $z'$ of strictly lower index with
$$
 (\tau-1)z=dB+z'.
$$
Allow a finite sum of smaller terms and handle constants at the bottom. Translation commutes with the boundary. Applying further differences and using induction then gives (2). Start by stratifying the defects of the prism by the deepest failed face, the number of such components and the projection degrees. This ordering is a hypothesis to test. Record examples that preserve or increase it. In particular a defect supported at a single bad fibre need not have simpler geometry than the input.

**What would finish this route.** Prove the cycle construction for all $m$, or show that a smaller family generates every closed class modulo boundaries and prove it on that family. Include a termination proof and a separate argument that field extension, if used, descends the witness, for example by finite transfer and division by the degree over $\mathbb Q$. Repeated success on graphs, or a proof for each of finitely many weights, leaves the coverage problem open.

## 4. Execution order and stop conditions

| Priority | Deliverable | How to decide whether to continue |
|---|---|---|
| First | Reduce the remaining mixed cubics, then irreducible cubic fibres. | Recompute $J$ and retain every lower term. The [quartic identity](CUBIC.md#6-a-quartic-relation-and-its-remaining-terms) still has two extra possible quartic terms. |
| In parallel | Prove surjectivity on the alternating part of [the torus restriction](HORNER.md#8-a-bound-of-at-most-one-by-alternating-the-coordinates). | Construct an admissible filling for a class after subtracting its explicit ambient part. Localization alone returns the original unknown group. |
| In parallel | Implement (2) first at $m=3$ and then at $m=4$, including the negative control. | Require a nonzero test kernel, exact face replay and detection of each planted error before scaling up. |
| After the degree-two witnesses | Compare actual descent and translation differences at degree three on matched genus-zero and genus-one primes. | If one works where the other stalls, extract a parameter family and enumerate exceptional specializations. |
| Before any general conclusion | Audit the field, model and comparison hypotheses. Prove coverage in all degrees and weights, including characteristic $p$, or restrict the statement explicitly. | A characteristic-zero proof of (G3) finishes only the first target. A uniform proof of (T) on the actual groups finishes [the full target](../target.md) by §1. |

Use [Encabulator 2](../ENCABULATOR.md) for matrix solves, kernels, rank certificates, and independent replay. The research code must supply and verify the geometry, the quantified family and the descent argument. The first unclosed step of the general route is constructing the smaller remainder in §3.3 for arbitrary cycles. No such construction is claimed here.
