# Beilinson–Soulé · A closure plan after Campaign 21

21 December 2026 · [Research baseline 3688f64](https://github.com/HMarcusWH/beilinson-soule-encabulator/tree/3688f64e4113795bfa770a93630d110b594e26ab) · [Encabulator 2 baseline](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2)

**Recommendation.** Put the main effort into proving a generation theorem for formal trilogarithm identities over rational function fields. Keep the six-class curves as independent stress tests. Solving each remaining six-class pattern would still leave every larger support size to handle.

**What changed.** The comparison paper already used in Campaign 6 gives a route back from weight three to the original correction problem. Over the particular fields we need, a finite matrix of orders of zeros and poles detects exactly which inputs require an identity. Its degree-one part has an explicit inverse after elementary relations. The missing step is to realize every higher-degree dependency by formal relations over the starting field.

**Status.** The reduction and linear algebra below are arguments for review, conditional on the cited comparisons. The [pilot](pilot/README.md) contains exact finite calculations. The [follow-up](README.md) executes the first sign search and gives a minimum-support certificate. The generation theorem, universal descent and universal correction are open. This concerns rational coefficients, characteristic zero and degree zero in weight two only.

## 1. What survives the review

Links in this table refer to the merged research. The later case classifications provide tests. The main proposed implication uses the comparison and rational-field results directly.

| Campaigns | Reusable result | Consequence for the plan |
|---|---|---|
| [1–3](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/final-report.md) | Formal countermodels and failed detection by the available realizations, alongside explicit cycle machinery | Use symbolic identities with checkable coefficients. Numerical agreement alone cannot settle a class. |
| [4–6](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign6/Comparison.md) | Concrete fillings, the triangle reduction and a projective homology group measuring exactly the remaining obstruction | Keep the return to a literal finite correction as the final check. |
| [7–9](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign10/Plan.md) | Two independent constraints covered under the earlier arguments, part of the third and examples that require another point | An unsuccessful search limited to the input alphabet is weak evidence. |
| [10–13](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign13/README.md) | Principal units, 9,786 moves, 636 elimination rules on 512 lists and a bounded endpoint theorem | Reuse exact elimination and endpoint tests. The general simultaneous endpoint step still needs proof. |
| [14–16](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign16/Reduction.md) | Reduction to five-point classes having no algebraic four-face, with a precise edge boundary | Count exceptional classes after collection. This differs from counting reciprocal pairs. |
| [17–19](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign19/README.md) | At most five exceptions under the field inputs, gluing tests and a route back to finite corrections | Retain actual witness reconstruction. The Lean results cover structural steps. |
| [20–21](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign21/README.md) | A failure with six exceptions lies on a curve. Closed exceptional parts, seven active fields and six active fields with all rows quadratic are covered under the stated inputs. | One to six active fields remain possible. Six with no containment has a much narrower incidence problem. A theorem uniform in support would bypass this classification. |

An active field carries a nonzero collected triangle chain from the exceptional terms. The entire chain can be closed while that part is open. The [translation argument](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign21/Descent.md) handles torsion and one extra translation. A second independent translation introduces an additional compatibility problem. Preserve this distinction in all regression cases.

## 2. What would close the problem

Use the repository's oriented projective configuration spaces $P_j(F)$ with deletion $d$. For a finite rational triangle input $c$ satisfying $dc=0$, $\pi_{\rm aff}c=0$ and $\rho c=-c$, put $z=h_\infty h_0c$. Campaign 6 identifies the obstruction group as

$$
D(F)=\ker(d:P_5(F)\longrightarrow P_4(F))/dP_6(F)
\simeq K_4^{(2)}(F)_{\mathbb Q}.
$$

If it vanishes, choose a finite literal six-chain $u$ with $d\pi_6u=\pi_5z$. Then $w=z-du$ satisfies $\pi_5w=0$ and $dw=(h_0-h_\infty)c$. The comparison uses [Kupers, Rudenko and Sierra (KRS), Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102) and the rank-two module identification in Campaign 6. Keep these as explicit dependencies.

### It suffices to work on a rational tower

Let $R_n=\mathbb Q(x_1,\ldots,x_n)$, $R_0=\mathbb Q$, and write $A(F)=H^1(\Gamma_3(F))$. This is the kernel on the formal weight-three Bloch group of the map $[f]_3\mapsto [f]_2\otimes f$, with $[1]_3$ mapping to zero. Write $K(F)=K_4^{(2)}(F)_{\mathbb Q}$.

[KRS, Example 10.8 and Theorem 10.9(i)](https://arxiv.org/pdf/2606.23863#page=103) give $K(R_n)=0$ and

$$
0\longrightarrow A(R_n)\longrightarrow A(R_n(t))
\longrightarrow\bigoplus_{p} K(R_n[t]/(p))\longrightarrow0,
$$

where $p$ runs over monic irreducibles. For a general base, the right side would involve quotients by the image of the base. Here that image vanishes.

Consequently it suffices to prove surjectivity on the left **for every rational base $R_n$**. A finitely generated field in characteristic zero is a finite simple extension of a rational function field by a transcendence basis and separability. It occurs in that direct sum. An arbitrary finite configuration and all projectivities witnessing its cancellations are defined over a finitely generated subfield. A filling over that subfield remains one over the original field. The converse follows by the same sequence and comparison. See also [KRS, Corollary 10.13](https://arxiv.org/pdf/2606.23863#page=104).

This separates two questions. The base $R_n$ itself is already covered. The information about its **finite extensions** is in what changes on adjoining one more variable to the weight-three complex.

## 3. A proposed exact matrix test

Fix $R=R_n$ and $L=R(t)$. All multiplicative groups in tensors are rationalized and written additively. Let $V$ be the free rational space on $[f]$ for $f\in L^\times$, $V_0$ its base-symbol subspace, and $\mathcal R$ the span of the three families in [KRS §7.3.1, equations (39)–(41)](https://arxiv.org/pdf/2606.23863#page=80). They are even inversion, the three-term relation with its $[1]$ term, and the 22-term relation with its constant correction. Check all nonzero conditions on the three parameters and the three auxiliary expressions. Use even inversion in weight three. The weight-two inversion sign is opposite.

Write $D_t f=\sum_p\operatorname{ord}_p(f)e_p$ in the free space $U$ on monic irreducibles in $R[t]$. Define the following map on nonconstant symbols and set it to zero on base symbols.

$$
J[f]=(D_t f\wedge D_t(1-f))\otimes D_t f.
$$

**The one remaining generation statement is**

$$
\boxed{\ker J=V_0+\mathcal R\quad\text{for all } n\geq0.}\tag{G3}
$$

This is a formal linear identity problem. A proof must allow relations that temporarily introduce new arguments. For every finite input set $S$, the precise finite version asks for some finite $T\supseteq S$ and finitely many admissible columns on $T$ spanning the zero-extended kernel on $S$, modulo base symbols. Existence for each vector implies existence for each finite $S$ by taking a union over a basis. A uniform bound on $T$ would be useful but is unnecessary.

### Proof of the reduction for review

**Step 1.** Put $M=L^\times_{\mathbb Q}$ and $C=R^\times_{\mathbb Q}$. The weight-two map $B_2(L)\to\bigwedge^2 M$ is injective here. At $\mathbb Q$ its kernel is rational indecomposable $K_3$, zero by Borel's rank theorem and the Suslin sequence. [Rudenko, Corollary 4.2](https://arxiv.org/pdf/1511.00520#page=18) gives induction up the rational tower. See [KRS, introductory comparison](https://arxiv.org/pdf/2606.23863#page=3) and [Weibel, chapter VI](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf#page=24). Thus the **full** kernel defining $A(L)$ before dividing by relations is detected by

$$
\Theta[f]=(f\wedge(1-f))\otimes f,\qquad \Theta[1]=0 .
$$

An overall sign is immaterial. A full multivariate factorization must retain rational primes as well as primitive polynomial factors. This injectivity need not hold over an arbitrary algebraic extension.

**Step 2.** On finite sums of symbols, $Jv=0$ if and only if $\Theta v$ lies entirely in $\bigwedge^2 C\otimes C$. Here are details of why the mixed terms cannot hide an extra condition.

Split $M=C\oplus U$ by monic polynomials. Each wedge $f\wedge(1-f)$ has zero tame symbol at every finite prime. A linear combination of such wedges whose projection to $\bigwedge^2 U$ vanishes must belong to $\bigwedge^2 C$. Indeed the remaining mixed part has the unique form $\sum_p c_p\wedge p$ with $c_p\in C$. Its tame symbol at $p$ detects $c_p$ up to sign, since $R^\times_{\mathbb Q}$ injects into the rationalized units of the residue field.

Now write $T=\Theta v$. Contract its last slot with any coefficient functional of $U$. The hypothesis $Jv=0$ and the wedge observation place the result in $\bigwedge^2 C$. Thus the component of $T$ ending in $U$ is in $\bigwedge^2 C\otimes U$. Total exterior multiplication of $T$ is zero term by term. Its component with two $U$ factors forces the $\bigwedge^2 U\otimes C$ component to vanish, since wedging on that summand is injective. Contracting in the last slot with functionals of $C$ and applying the same wedge observation now puts the entire component ending in $C$ in $\bigwedge^2 C\otimes C$. Finally the component with one $U$ factor forces the remaining $\bigwedge^2 C\otimes U$ part to vanish. The reverse implication is immediate.

**Step 3.** Choose a good $t_0\in R$ for the finite list, avoiding the zeros and poles of the nonconstant $f$ and $1-f$. If $Jv=0$, then $\Theta v$ is constant by Step 2. Evaluation on the group of functions regular and invertible at $t_0$ gives $\Theta(v-v(t_0))=0$. Hence surjectivity $A(R)\to A(L)$ implies $v\in V_0+\mathcal R$. Conversely, if (G3) holds, any full cycle is a sum of relations and a base vector. That vector is itself closed by the injection on constant tensors and Step 1. This proves surjectivity. The evaluation affects only a chosen finite representative and its tensor. No specialization homomorphism on the formal weight-three quotient is presumed. Compare [KRS Remark 10.10](https://arxiv.org/pdf/2606.23863#page=104).

### A solved base case and a canonical target for split maps

Take a finite set $P$ of $m$ distinct rational points of the projective $t$-line including infinity. Restore the infinity coordinate so the divisor space $U_P$ is the sum-zero hyperplane in $\mathbb Q^P$. For a fractional linear map with zero $a$, pole $b$ and value one at $c$, the column is

$$
((e_a-e_b)\wedge(e_c-e_b))\otimes(e_a-e_b).
$$

For each unordered triple there are six such maps. Inversion pairs them and the three-term identity removes one of the three remaining directions modulo constants. Two independent directions survive. To see independence, keep the coordinates with three distinct indices in the ambient point space. The triple is then isolated, and cycling $a,b,c$ gives, up to fixed orientation signs, the differences of three coordinate vectors on the three choices of last slot. They have rank two.

All columns lie in the kernel of total wedging. Its dimension for $\dim U_P=m-1$ is

$$
(m-1)\binom{m-1}{2}-\binom{m-1}{3}=2\binom m3.
$$

The columns just constructed therefore give a basis of that kernel. This proves (G3) on degree-one inputs of **arbitrary support**. It also gives a unique expansion $N_P(f)$ of $J[f]$ in the chosen basis whenever the zero, pole and one fibres of $f$ are supported on $P$. The outstanding formal identity is $[f]-N_P(f)\in V_0+\mathcal R$, interpreting the expansion as a sum of symbols. The dimension argument alone says nothing about that last membership.

[Rudenko's one-variable theorem and proof of Wojtkowiak's formula](https://arxiv.org/pdf/1511.09110#page=5) explain the closely related divisor calculation for analytic identities. [Gangl §3](https://arxiv.org/abs/math/0207222) supplies test identities and a connection to the 22-term family. The step from functional equality to a finite formal derivation is essential.

## 4. What the Encabulator pilot established

The pilot first enumerates reduced nonconstant $f=A/B$ for which $A,B,B-A$ are signed products of a chosen alphabet of primitive polynomial factors, each of total degree at most the test bound. It identifies $f$ with $1/f$. It forms the full $\Theta$ matrix independently of the relation search. It then generates three-term and 22-term columns whose individual arguments are in the test set or are 1, dropping the constant $[1]$ in the comparison. A second test works modulo all available base symbols for one variable. The chosen alphabets do not test arbitrary rational content.

| Test | Symbols after inversion | Full kernel | Three-term rank | Combined rank | Relative kernel including base | Gap after allowing base |
|---|---:|---:|---:|---:|---:|---:|
| Five letters, degree 2 | 15 | 5 | 5 | 5 | 7 | 0 |
| Nine letters, degree 2 | 81 | 30 | 27 | 30 | 35 | 0 |
| Nine letters, degree 3 | 96 | 43 | 32 | 43 | 48 | 0 |
| Cyclic three-variable test, degree 4 | 66 | 23 | 22 | 23 | 33 | 0 |
| Nine letters, degree 4 | 102 | 49 | 34 | 48 | 54 | **1** |
| Ten letters, degree 4 | 156 | 81 | 52 | 81 | 86 | **0** |

The useful failure is over $\mathbb Q(y)(x)$ with letters $x,y,x-1,y-1,x-y,xy-1,x+1,y+1,x+y$. The restricted search has 61 distinct nonzero columns. In the inversion quotient the coefficient of $[(x+y)/(xy+x)]$ minus that of $[(-x-y)/(xy-y)]$ annihilates all 61 and all nine available base symbols. It evaluates to 1 on the archived 26-symbol target.

Adding just the factor **$xy+1$** at the same degree bound permits a combination of 25 three-term and nine 22-term columns. It recovers that target with all 54 new coordinates zero. Deleting a particular used column breaks exterior cancellation. This proves failure of the stated confined search and success of one enlargement. There is no minimality or uniqueness claim. All these two-variable factors are linear in $x$ or constant, so the gap already occurs in the split problem.

The [pilot archive](pilot/evidence.json) records 115 distinct native requests. SymPy and FLINT build and reduce the large matrices. Encabulator 2 supplies solutions and dual obstructions on the reduced blocks with native rank checks. An offline replay verifies the certificates and the lifted equalities, checks the projected and mixed ranks, and rebuilds the tests. A separate SymPy-only checker rebuilds the 177 columns of the two decisive tests, both full ranks, the dual obstruction and the lifted equality. It rejects deletion of a needed term. These computations establish finite statements only.

## 5. Campaigns 22–26

### 22 · Make the new criterion independently checkable

**Question.** Does every implementation agree on exactly what has to be proved?

1. Write the argument in §3 as separate lemmas on the relative wedge, the tensor and good evaluation. Recheck the hypotheses of the KRS sequence and the presentation of $B_3$. Preserve a list of every imported theorem.
2. Build two independent encoders. One uses homogeneous divisors including infinity with degree weights for nonsplit points. The other computes full primitive factorization including rational primes, then removes only the all-base component. Verify agreement on the kernel. Test rational content, repeated roots, cancellations at infinity, $[1]$, cyclic parameters equal to 1 and forbidden zero denominators.
3. Rebuild the pilot and verify its two-coordinate obstruction without reading the saved solution. Extend the test set with irreducible quadratics and cubics over $\mathbb Q(y)$ and algebraically independent parameters. Generate the inputs before the candidate relations. Keep a separate set of known identities as positive controls.
4. Save the original sparse matrices, exact elimination data, lifted witnesses and dual vectors. Independently mutate signs, inversion parity, an infinity multiplicity, and one coefficient on an added row. Reject each bad certificate for the expected reason.

**Exit.** A reviewer can recompute the 49 versus 48 miss, its repair, the relative version, and the arbitrary-support degree-one lemma. A failure of the projected criterion sends the project back to full tensors until resolved.

### 23 · Derive a formal split-fibre rule

**Question.** Can a single nonlinear split map be replaced by its canonical degree-one expansion?

Start with the unramified quadratic family

$$
f(t)=\frac{(1-a)(1-b)t}{(t-a)(t-b)} .
$$

Its zeros are $0,\infty$, its poles $a,b$ and its one-fibre $1,ab$. Normalize a split quadratic with distinct fibres by sending its two zeros to $0,\infty$ and a point of its one-fibre to 1. This gives exactly the displayed form. Require the six points distinct. Handle double fibres separately by direct admissible identities, using inversion and three-term symmetry where justified. Do not substitute into a formula across a zero denominator.

* Compute $N_P(f)$ from §3 before any search. Build candidate arguments from cross-ratios of the marked points, differences of their numerators, and $1-uv$ for signed known arguments. The last operation predicts the successful extra factor in §4.
* Search the KRS family backwards. If a desired argument is $U=1+(a-1)b$, choose a permitted $a\ne1$, recover $b=(U-1)/(a-1)$ and close the cyclic conditions on the third parameter. Prioritize a column meeting a nonzero coordinate of the current dual vector. Keep all its new rows.
* For a candidate matrix $B$ partition the rows into original $S$ and exterior $E$. Use a basis $H$ of $\ker B_E$ and solve $B_SHv=b$. This tests exact outside cancellation. A dual obstruction is evidence only against that candidate list.
* If direct search stalls, use the correlator decomposition in [KRS §7.3.2–4](https://arxiv.org/pdf/2606.23863#page=81) to organize related 22-term instances. Check the conversion to the chosen presentation. Verify parameter identities by clearing denominators in a rational function field. Reserve numerical specialization for rejecting bad conjectures.

Then move to split cubics with simple and repeated fibres. Test a uniform reduction by removing one zero and pole using a degree-one map matching a chosen one-point. Dividing $f$ by this map reduces its divisor degree, but the new one-fibre may cease to split. Record that failure explicitly. Try combining two or more identities so unwanted nonsplit symbols cancel before recursion.

**Exit.** Require a symbolic quadratic derivation with its exceptional strata, followed by either an all-degree decrease or a precise record of the first failure. A split theorem alone leaves Campaign 24 indispensable.

### 24 · Eliminate arbitrary closed points over the original field

Use two filtrations in parallel experiments. The first is rational map height $h_t(A/B)=\max(\deg_t A,\deg_t B)$ after cancellation. The second is the maximum degree of a prime in the three fibres, then map height. The second separates failed splitting from mere growth in the number of linear factors.

There is a precise induction test. For the height filtration write $V_d$ for the symbols of height at most $d$ and $I_d=J(V_d)$. At every $d>0$ prove

$$
\ker\left(V_d/V_{d-1}\longrightarrow I_d/I_{d-1}\right)
=\operatorname{image}\left(\mathcal R\cap V_d\longrightarrow V_d/V_{d-1}\right).
$$

A top combination on the left has a lower representative for its image. Subtract that representative to get a genuine kernel element. Conversely, if the displayed equality holds, subtract a finite relation combination with the required top and iterate down to constants. Thus it is an exact induction target. The right side allows temporary high arguments whose total coefficient cancels. Retaining only raw tensor rows of highest apparent degree can give the wrong left side.

**First construction to try.** Fix a prime $p$ of highest degree and contract the last slot of the full tensor with $\operatorname{ord}_p$. For a relative cycle $\sum n_f[f]$ Step 2 gives the exact equation

$$
\sum n_f\operatorname{ord}_p(f)\, f\wedge(1-f)=0.
$$

Invert at poles so each contributing argument $g$ vanishes at $p$. Then $1-g$ is a principal unit, connecting to Campaigns 10–13. Over the rational ambient field the wedge equation has a five-term witness by Step 1. In projective notation any two such witnesses differ by a six-boundary because $D(L)=0$. This freedom is useful for synchronizing the witnesses at different $p$.

1. For a generic 22-term identity construct its table of five-term witnesses, one per prime. Check by literal projective deletion. Compute how its leading rows change under parameter inversion, cyclic permutation and common substitutions.
2. Given a top prime $p$, represent residue data by remainders of degree below $\deg p$. Lift multiplicative equalities by polynomial division, for example $AB-C=pQ$ with $A,B,C$ reduced modulo $p$. Try $C/(AB)$ and its complement $pQ/(AB)$ as arguments in the backward search. Log every new prime and its degree.
3. Assemble those tables into a simultaneous linear system, with six-boundary changes allowed in each witness and exact cancellation on new primes. For a first test take one quadratic prime, then two intersecting quadratic supports, then one cubic. Test high powers separately from multiple distinct primes.
4. Extract a parameterized operation on a whole kernel direction. Prove it decreases the chosen filtration **after** temporary cancellation. Prove coverage of the top kernel by these operations. The existence of individual five-term witnesses supplies neither synchronization nor coverage.

**Fallback.** A finite constant extension splitting the fibres can guide candidate selection. An orbit sum of identities over that extension is still a sum of extension symbols. Require an actual elimination into base symbols. Assuming injectivity on $A(R(t))/A(R)$ after passing to an algebraic closure would assume the hard step, since [KRS Corollary 10.11](https://arxiv.org/pdf/2606.23863#page=104) makes the target there zero.

**Exit.** Produce either the graded identity uniformly or a smaller, explicitly stated obstruction. No bounded experiment substitutes for the induction.

### 25 · Challenge the induction and keep a second route alive

Run this alongside 23 and 24. Use two independent implementations of symbolic column expansion, including a direct implementation of (41) that does not share the pilot's parameter generator. Test whether any proposed rule silently assumes a split prime, a generic specialization or a bound on the number of symbols.

* **Old problem.** Work the [105 incidence patterns](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign21/SixFields.md) with six groups of four and three cancelling pairs in the no-containment case. Enforce actual embedded-field equalities, ramification and at least one nonquadratic row. Separately test containment and one through five active fields. Distinguish an incidence pattern from an actual curve. Recheck signed cancellations and the auxiliary chains.
* **New problem.** Independently build populations with arbitrary coefficients, high multiplicities, overlapping primes and large sparse supports. Use unsuccessful examples to design the next operation. Test new rules on held-out families, including cases with rational factors 2 and 3. Compare finite kernels with and without auxiliary arguments.
* **Bridge.** For a concrete curve written as a finite extension $R[t]/p$, try constructing a chain-level representative of the corresponding summand in §2. KRS supplies a group-level statement. Until a converter is proved, record the old and new tests as separate experiments. An arbitrary choice of a lift into weight three cannot serve as evidence that the two represent the same class.

A genuine negative result would require an invariant vanishing on **every** permitted relation and on base symbols, together with a kernel vector it detects. Any dual vector obtained at a fixed cutoff must survive unrestricted enlargement before it can have that meaning.

### 26 · Close the implication and audit the result

1. Combine the base case, a uniform top-generation proof and a well-founded decrease to get (G3) for arbitrary finite support and every $R_n$.
2. Apply §3 and the exact sequence in §2, then the primitive element and finite-definition arguments. Check every field and every map in this chain. This route should not depend on the exhaustiveness of the six-class computations.
3. Return through $D(F)$ to $w=z-du$ and check both requested equations on literal chains. Existence follows from vanishing. For effective input over a presented finitely generated field, an exhaustive enumeration of projective six-words with exact linear solves will then terminate. An efficient direct converter would be a further result.
4. Replay the historical examples and the new certificates independently. Formalize the linear and induction lemmas with all imported statements visible. Audit the KRS preprint, the rank-two module identification and the older citation warnings separately. No proof claim should be based on the number of passing tests or on a Lean wrapper whose main hypothesis is still open.

## 6. How to spend Encabulator time

| Work | Tool and verification |
|---|---|
| Kernel directions, membership and separating functionals | Use [core_linear and core_rank_check](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/mcp/CORE.md) through the [Campaign 6 engine](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign6/engine.py). Keep all row operations when solving small blocks. Verify every solution and dual on the original sparse matrices. |
| Integral incidence and congruences | Use [lattice_smith, lattice_hermite and lattice_homology](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/mcp/PROFILES.md) on suitable small blocks after clearing denominators. Track rational free rank separately from integral torsion. |
| Polynomial screening | FLINT for exact factorization and rational-function arithmetic. Use the multivariate profile for bounded polynomial, root and modular checks. Recompute final identities in characteristic zero. |
| Repeated parameter families | If the update really is a fixed finite linear operator, use the [discovery companion](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/discovery) to conjecture a recurrence and check the whole model. A sequence of observed ranks is insufficient to prove stability. |
| Proof review | Exact replay in a fresh environment, a second symbolic parser, deliberately corrupted certificates, and Lean for the elementary lemmas. Separate every conditional implication from its open input. |

**First run, now reproducible with [search.py](search.py).** Reproduce the two-coordinate miss from §4 and require the generator to rediscover an enlargement from the original nine letters alone. Score genuinely unseen families separately. As a calibration, substitution $(a,1,1)$ into (41) gives $[a^2]=4[a]+4[-a]$ after even inversion, with the $[1]$ terms cancelling. Verified by direct expansion for indeterminate $a$. The next serious test is the two-parameter quadratic in Campaign 23. If it resists, isolate the failed symbolic equality before increasing the number of cases.

**Decision rule.** Spend search effort on finding reusable operations that lower a proved measure. Keep the 105 patterns as a separate check on the older route. The project is complete only when the generation argument or an independent proof of $D(F)=0$ works with no support bound and returns the original finite correction.
