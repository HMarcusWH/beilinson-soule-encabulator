# A plan for rational Beilinson–Soulé over fields

26 December 2026 · [Target](../target.md) · [Weight-two plan](PLAN.md) · [Local proof](L-Z-C2.md) · [Handover](../HANDOVER.md)

**Open.** The target is $H^i_M(F,\mathbb Q(q))=0$ for every field $F$, every $q>0$ and every $i\le0$. The new theorem resolves one local step for one group. There is still no proof even of the general weight-two, degree-zero case.

**Decision.** Run two efforts in parallel. Use the local theorem to attack the split and higher-rank problems in the formal trilogarithm calculation. At the same time, test an identity on higher Chow cycles that makes sense in every weight. The mathematical connection is the residue exact sequence below. A proof in the cycle complex can bypass the entire formal route.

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

### 2.1 The next split experiment has at most three free directions

The [local theorem](L-Z-C2.md) cancels the $P$-local projection of a closed input on $\mathbb Z\times C_2$. Lift its output to **whole** 22-term instances with [`w3torus.py`](w3torus.py). Record the resulting split terms. Throwing those terms away loses the remaining problem.

There is a useful size reduction for the single-triangle statement (S$_T$) in [W3 §6.1](W3.md#61-the-torus-model-with-the-whole-of-j). Work modulo degree-one symbols. Translation of every label by $g$ takes $L_c$ to $L_{c+2g}$, preserves the local and split terms of each instance, and preserves validity. In this quotient the degree-one terms have already been projected away. Their actual full lifts must be recomputed at the end. Translating one entry of the first pair to zero gives the normal form

$$
\{0,c\},\qquad \{a,c-a\},\qquad \{b,c-b\}.
$$

These labels and the distinguished involution generate a subgroup with free rank at most three. A witness in that subgroup maps into the ambient group. There is no analogous bound here for a sum of arbitrarily many local edges. For the split problem this reduces the search to ranks at most three, including repeated labels within a point. It gives no bound on the integer coordinates.

**Proposed finite branching procedure.**

1. Fix the three bits and the order of the three points in the symbol. In the free part start with $c,a,b$ equal to the three basis vectors of $\mathbb Z^3$. Seek one rational identity modulo degree one using three-term columns and actual instances. Keep every exterior row. A useful way to generate candidate relations among split terms is to take the kernel of the local projection on a chosen set of full instances.
2. A specialization sends the free vectors by an integer linear map and keeps the bits. The generic identity descends whenever all its instances stay valid. A collapsed triangle is zero and a three-term column then collapses with it. For each possible failure of validity in a used instance, branch on the corresponding equality of group labels. Opposite bits cannot coincide. With equal bits, this imposes a nonzero integer linear relation on the remaining free variables.
3. Divide the relation by the gcd of its coefficients, since the free target has no torsion. Use an integral basis change to quotient by that primitive vector. Repeat the generic search in one lower rank. Discard a branch if the target triangle collapses. At rank zero $C_2$ has no line with three distinct pair points.
4. **Exit.** Supply the actual identity at every nontrivial node, its validity list and the basis changes. The rank decreases on each exceptional branch. The unsolved part is finding those identities, even at rank one. The argument bounds recursion depth only. If identities need additional free directions, record the required extension and prove it is available in every intended ambient group before changing the target.

### 2.2 Local groups and the choice of centre

- **Higher rank.** Start with $C_2\times\mathbb Z^2$. Filter by first-coordinate span. Derive the analogues of the two boundary equations retaining the entire second coordinate, and search for differences generating the kernel at each leading type. Test whether a secondary width decreases when a move preserves the first. Projecting a finite support injectively to $\mathbb Z$ can introduce new linear coincidences in a witness. Every such coincidence must lift. An alternative is [Conjecture 7.4](W3.md#74-what-remains-for-l) followed by a reduction of its generators to valid instances. The structure conjecture on its own does not provide that reduction.
- **Prescribed primes.** The chosen split centre and an input quadratic have different quantifiers. On rational bases over $\mathbb Q$, also treat the two exceptional constant extensions in [W3 §6.1](W3.md#61-the-torus-model-with-the-whole-of-j). Test groups with $C_4$ and $C_6$ torsion and allow the full torsion subgroup in the witness. The failures of single-centre split reduction for finite cyclic groups are negative controls. A different approach is to extend the constants, check the change in the comparison hypotheses, and descend the **motivic** result by transfer. Do not assume a transfer on the formal symbols.
- **Exit.** Give a reduction for every required rank and torsion group, or a proved way to move around a missing case. Then combine Step A, the local lifts and the split witnesses. A closed remainder in degree one is handled by the [degree-one calculation](../campaign22/PLAN.md#a-solved-base-case-and-a-canonical-target-for-split-maps). This finishes the degree-two range under its field hypotheses.

### 2.3 The first arithmetic step

Use [W3 §§5–6](W3.md#5-what-this-says-about-the-conjecture). Separate the maximum degree of the rational functions from the maximum degree of irreducibles in their divisors. Also separate both from the support of the **motivic residues**. The first experiment is degree three with only linear and quadratic factors, on $x^2-y$ and $x^2-(y^3+17)$ over $\mathbb Q(y)$. Keep the additive field data. Repeat with cubics allowed and with the finite-field control where degree-four auxiliaries are needed.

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
| First | Lift the [rank-one witnesses](L-Z-C2.md) to full $E$ columns. Run the normalized split search of §2.1, starting with the smallest mixed and square cases. | Recompute $J$, confirm all local coefficients cancel and retain the actual degree-one output. A nonzero residual directs the next instance search. |
| In parallel | Compute the first-coordinate conditions at free rank two and audit the $C_4,C_6$ cases. | A lift must preserve equalities, validity and descent. Reject a lossy one-dimensional encoding. |
| In parallel | Implement (2) first at $m=3$ and then at $m=4$, including the negative control. | Require a nonzero test kernel, exact face replay and detection of each planted error before scaling up. |
| After the degree-two witnesses | Compare actual descent and translation differences at degree three on matched genus-zero and genus-one primes. | If one works where the other stalls, extract a parameter family and enumerate exceptional specializations. |
| Before any general conclusion | Audit the field, model and comparison hypotheses. Prove coverage in all degrees and weights, including characteristic $p$, or restrict the statement explicitly. | A characteristic-zero proof of (G3) finishes only the first target. A uniform proof of (T) on the actual groups finishes [the full target](../target.md) by §1. |

Use [Encabulator 2](../ENCABULATOR.md) for matrix solves, kernels, rank certificates, and independent replay. The research code must supply and verify the geometry, the quantified family and the descent argument. The first unclosed step of the general route is constructing the smaller remainder in §3.3 for arbitrary cycles. No such construction is claimed here.
