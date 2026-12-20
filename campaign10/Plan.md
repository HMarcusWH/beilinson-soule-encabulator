# Closing the finite-correction problem

**Research plan · 20 December 2026 · Based on [Campaign 9 at fdf3891](https://github.com/HMarcusWH/beilinson-soule-encabulator/tree/fdf38913733f62feeec5fd4c7fadad07792c43ba)**

**Recommendation.** Make the next campaign prove or break a uniform reduction via specialization. Run the unresolved support cases as independent tests. Stop using the number of algebraic constraints as the main induction parameter. Even a complete classification at three constraints would leave unboundedly many higher levels.

**What would count as closing it.** For every characteristic-zero field and every admissible finite rational triangle input, produce a finite correction or prove that one exists over that field. Under the [field comparison](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign6/Comparison.md), this is exactly degree zero in weight two. It would answer the degree-four projective homology question in characteristic zero. It would leave the other bidegrees of Beilinson–Soulé and the positive-characteristic extension to be addressed on their own terms.

**New proposal for review.** Below I reduce this target to generating relations between rational functions that become 1 on a hypersurface. Only one explicit five-term relation is required if we allow one temporary variable. I have checked the algebraic identities and run a finite pilot. The generation theorem itself remains open. This is a strategy for proving it, with a specific first failure to investigate.

**Pilot in brief.** All 7,599 known Campaign 9 directions now have a second verification through a corrected rational lift. Matching residues alone handled 7,087. A restricted five-word search handled 464 of the other 512. The 48 that resisted it all yielded to principal-unit relations. The sample consists entirely of known positives. The deliverable for the first new campaign is a proof converter and a verified reduction. The next campaign must prove termination for arbitrary inputs.

## 1. What the previous campaigns established

| Work | What we can use | What it rules out as a finishing strategy |
|---|---|---|
| [Campaigns 1–3](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/final-report.md) | The curve motive reduction, formal countermodels, explicit cycle machinery and failed observability tests | Repeating realizations, operator words or specialization pairings without a genuinely new relation |
| [Campaign 4](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign4/Vanishing.md) | Geometric families with controlled faces can be moved to a rational base | Assuming every cycle moves in such a family |
| [Campaign 5](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign5/Reduction.md) | An exact finite projective matching problem, followed by the two-anchor triangle reduction | A fixed support can fail. Generic extra labels can preserve the defect. Rigid elliptic incidences defeat a naive deformation. |
| [Campaign 6](https://github.com/HMarcusWH/beilinson-soule-encabulator/tree/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign6) | Identification of the obstruction, rational-field vanishing, pruning, and specialization even when auxiliary labels collide | A closed input need not remain closed when its curve equation is removed. |
| [Campaign 7](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign7/ThreePairs.md) and [Campaign 8](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign8/TwoConstraints.md) | Up to three reciprocal pairs, or at most two independent constraints, subject to the earlier arguments | Insisting that the two types of faces vanish separately |
| [Campaign 9](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign9/FourPairs.md) | At four pairs and transcendence degree one, two active binomial comparisons spanning a saturated rank-two lattice suffice. A smallest height-three failure would have 4–10 pairs. | Original-label filling is impossible for 222 recorded targets. An extra point works for each. This minimum does not extend automatically to other vectors. |

Here height is the number of reciprocal pairs minus the transcendence degree of their representative field. The computer-assisted support arguments are research results subject to review. The proposed universal route uses the projective comparison and rational-field result. Its logic does **not** require the classifications in Campaigns 7–9 to be exhaustive or correct.

## 2. A single target for the next campaign

Let $L=\mathbb Q(t_1,\ldots,t_n)$, let $p$ be an irreducible nonconstant polynomial over $\mathbb Q$ in these variables, and put $k=\operatorname{Frac}(\mathbb Q[t_1,\ldots,t_n]/(p))$. Write $v$ for order along $p$. Set

$$
U=\{u\in L^\times:v(u-1)>0\}.
$$

Take the rational vector space generated by $e(u)$ for $u\in U$, subject only to $e(1)=0$ and $e(u^{-1})=-e(u)$. Define

$$
\partial e(u)=u\wedge(1-u)\quad (u\ne1)
\quad\text{in}\quad
\bigwedge^2_{\mathbb Q}(L^\times\otimes\mathbb Q).
$$

For the auxiliary field $L(s)$ take the valuation that first reduces at $p$ with $s$ independent, then reduces at $s=0$ on $k(s)$. Its value group is ordered lexicographically, so $0<v(s)<v(p)$. Use $U'$ for the analogous group in this field.

**Proposed generation theorem G.** Whenever a finite $\beta=\sum_i n_i e(u_i)$ over $U$ satisfies $\partial\beta=0$, its image over $U'$ is a finite rational combination of the following relations, where $a,b\in U'$ and $c=a+b-1$.

$$
\boxed{R(a,b)=e(a)+e(b)-e(c/a)-e(c/b)+e(c/(ab)).}
$$

Here $c$ is a unit reducing to 1. If either argument is 1 the identity is trivial. Every input to G is a relation between explicitly factorable rational functions, even when the original field was the function field of a curve of large genus. The extra variable occurs only in the proof. Both specializations are required to return to the original field.

**Why this is worth trying.** Exterior products are exact sparse integer vectors after factorization. The allowed rewrite has two parameters and five terms. All supports and all transcendence degrees now share the same operation. The difficult part is a finite reduction that respects the condition of reducing to 1. Ordinary five-term generation allows terms outside this group and does not settle G.

## 3. Derivation and points to audit

### 3.1 The obstruction and a rational ambient field

Let $P_j(E)$ be the rational space on oriented distinct $j$-tuples in $\mathbb P^1(E)$ modulo projective identifications, with alternating deletion $d$. An odd stabilizer kills its symbol. Set

$$
D(E)=\ker(d:P_5(E)\to P_4(E))/dP_6(E).
$$

For the three original hypotheses $dc=0$, $\pi_{\rm aff}c=0$ and $\rho c=-c$, put $z=h_\infty h_0c$. The projected class is closed. A filling $d\pi_6u=\pi_5z$ gives $w=z-du$ with $\pi_5 w=0$ and $dw=(h_0-h_\infty)c$. The converse and surjectivity of the triangle description are in [Comparison §§1–3](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign6/Comparison.md). The group comparison uses [Kupers–Rudenko–Sierra, Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102), together with the rank-two module identification. Treat this preprint and the identification as explicit audit items.

Every finite configuration and all equalities needed to show it is closed descend to a finitely generated field. The maps matching tuples are determined by three points. By a transcendence basis and the primitive element theorem, every finitely generated field of characteristic zero can be presented as such a $k$. Clear denominators in the minimal polynomial and take its primitive irreducible factor. A rational field can use a linear $p$.

The earlier comparison gives $D(L)=D(L(s))=0$. One uses the number-field result at $\mathbb Q$ and invariance under adjoining an independent variable, also discussed in [Example 10.8](https://arxiv.org/pdf/2606.23863#page=103). No vanishing over the finite extension $k$ is presumed.

### 3.2 Move failure of closure down one degree

Apply [Campaign 6, Support §7](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign6/Support.md) to specialize configurations. Normalize the first three labels to $\infty,0,1$. Return the reduced class if all residues are distinct, and zero otherwise. Call these two possibilities good and bad. Specialization is onto in each degree used here and commutes with deletion from sizes six and five. Let $I_j$ be its kernel on $P_j(L)$.

For a cycle $z$ over $k$, choose any lift $\widetilde z$ over $L$. Its boundary lies in $I_4$. There is an isomorphism

$$
D(k)\ \simeq\ (I_4\cap dP_5(L))/dI_5,\qquad
[z]\longmapsto[d\widetilde z].
$$

Indeed changing lifts adds $dI_5$ and a six-boundary lifts to a six-boundary. Surjectivity follows by reducing a preimage. If $d\widetilde z=dh$ for $h\in I_5$, then $\widetilde z-h$ is closed over $L$ and bounds there. Specialize that filling. This last implication uses $D(L)=0$.

Write $[x]=[\infty,0,1,x]$. The six transforms permuting $0,1,\infty$ act with sign. The singular four-point space $S$ is spanned by ratios reducing to $0,1,\infty$. Moving the residue to 1 leaves exactly the inversion sign, so $S$ is the space on $e(u)$ above. For $x,y$ having the same residue outside $0,1,\infty$, the bad word $[\infty,0,1,x,y]$ has boundary

$$
[x]-[y]+T(x,y),\quad
T(x,y)=[y/x]-[(1-y)/(1-x)]+[x(1-y)/(y(1-x))].
$$

All three last ratios reduce to 1. Thus modulo $dI_5$ every good-face difference becomes singular. For an odd stabilizer downstairs, align the ratios with the sign, or subtract the matching harmonic constant $-1,2$ or $1/2$ whose upstairs class vanishes. This proves $I_4=S+dI_5$.

It follows that $D(k)\simeq(S\cap dP_5(L))/(S\cap dI_5)$. The numerator equals $\ker\partial$ on $S$. To check the nontrivial inclusion, the rational five-term quotient maps onto $P_4(L)/dP_5(L)$ and its exterior map is injective here. Indeed the kernel is rational indecomposable $K_3$, zero over $\mathbb Q$ by Borel and unchanged by adjoining indeterminates. See [Rudenko, §4 and Corollary 4.2](https://arxiv.org/pdf/1511.00520#page=18), [the Suslin exact sequence](https://arxiv.org/pdf/2606.23863#page=3) and [Weibel, chapter VI](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf#page=24). The sign convention for the exterior map can be reversed throughout. For sufficiency of G alone, only the elementary direction $dP_5\subseteq\ker\partial$ is needed.

### 3.3 Why G would suffice, and why it is a plausible exact target

**Sufficiency is short.** The boundary of $[\infty,0,1,1-a,b]$ is $-R(a,b)$ after the signed four-point identifications. It has bad reduction. Subtract the bad five-point words used in §3.2 from the lift, leaving only a singular boundary $\beta$. If G holds, cancel this last boundary by bad words over $L(s)$. The corrected lift still specializes to $z$. Since $D(L(s))=0$, a finite six-point filling exists there. Specialize first at $p$ and then at $s=0$. All auxiliary choices disappear. This yields a finite filling over $k$, hence over the original field. There is no need to choose a rational section of the residue map.

**Reverse direction for review.** The following argument explains the specific relation and the extra variable. It can fail independently without compromising the sufficient route.

1. Let $B$ be the span of bad five-point words over $L$. Then $dI_5=dB$. In fact, two good lifts of the same oriented residue word can be normalized and ordered to agree on their first three labels and have matching residues in the last two. Replace one of the last two at a time. If the point changes, the union gives a six-tuple with exactly one colliding pair. Its two good faces give the difference and the four other faces have bad reduction. Apply $d^2=0$. Reordering an odd residue stabilizer handles a killed word by dividing by two. Signed orbit differences and killed words span the kernel.
2. A bad five-word with a good four-face can be ordered and normalized to the form in §3.2. If all faces are bad, normalize three labels to $\infty,0,1$. Both remaining labels reduce to one of these. If they reduce to different members, permute the anchors to make them reduce to 0 and 1, which gives $R$ up to sign. If they reduce to the same member, move it to 0, say $x,y\to0$. The face containing $\infty,0,x,y$ forces $y/x$ to reduce to $0,1$ or $\infty$. Interchange $x,y$ if necessary so the ratio reduces to 0 or 1. Scale by $1/x$. The two remaining labels $1/x,y/x$ now reduce to different anchors.
3. For the words with a good four-face, regard $x\to y$ as an oriented edge joining two lifts of the same regular residue. Its good boundary is $[x]-[y]$ and its singular part is $T(x,y)$. If an edge sum has zero good boundary only after the signed sixfold quotient, apply the signed average over the six transformations **to the edges**. The resulting boundary vanishes in the free vertex space, because the signed average realizes the rational sign quotient. The singular part is unchanged. Indeed simultaneous $x,y\mapsto 1-x,1-y$ and $x,y\mapsto 1/x,1/y$ both negate $T$. In each residue fiber the graph is complete. Coning a finite cycle to a vertex decomposes it into triangles. Thus the remaining generators have the form
$$
C(x,y,z)=T(x,y)+T(y,z)+T(z,x).
$$
4. The triangles can be removed after adjoining $s$. For three distinct congruent regular lifts $x,y,z$, set $\lambda=(x-z)/(x-y)$. If $\lambda$ reduces to 0, use the three functions $f(t)=t,1-t,(1-t)/t$, with signs $+,-,+$. Let $B(X,Y)=d[\infty,0,1,X,Y]$. Direct calculation gives
$$
C(x,y,z)=\sum_f \operatorname{sign}(f)\, B(f(y)/f(x),f(z)/f(x)).
$$
The three values of $(1-Y)/(1-X)$ are $\lambda,\lambda,\lambda y/z$. Their terms and those multiplied by $X/Y$ cancel with signs. Each $X,Y$ reduces to 1 and both remaining face ratios reduce to 0. Hence these three words have only bad faces.
5. For a general triple choose $h=x+s$. All original nonzero differences in the fiber have larger valuation than $s$. In each of $(x,h,y),(y,h,z),(z,h,x)$ the new $\lambda$ reduces to 0. The sum of their $C$ values is $-C(x,y,z)$ by antisymmetry. This replaces a triangle by at most nine all-bad words and hence at most nine $R$ relations. Repeated vertices contribute zero.

Consequently, if $D(k)=0$, then every exterior-zero element of $S$ belongs to $dI_5$, and the five steps write it as in G. The auxiliary valuation is the composition of two ordinary discrete specializations. A collision after the first step stays killed, and a word good after the first step uses ordinary reduction for the second. There is no limiting series or passage from approximate to exact equality.

**Audit priority.** Verify the sufficient direction first. Then independently check the normalization of all-bad words, signed averaging including harmonic and equianharmonic stabilizers, the rational Bloch-group input, and the comparison of the two specializations. The algebraic checks in the pilot verify the formulas, not those external theorems.

## 4. Pilot with the Encabulator

I used the [Campaign 9 witness file](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/campaign9/witnesses.json.gz) as a set of known positives. The pilot takes the reduced triangle $t$ and the word sum $h_\infty h_0t$ with its recorded normalization, lifts its monomial point coordinates to $\mathbb Q(x,y)$, and uses the recorded irreducible curve equation as $p$. It does not read the recorded six-chain to find a solution. These targets were produced by the previous search and are not an independent sample of arbitrary inputs.

**First test.** On all 7,599 directions the chosen direct lift had nonzero boundary. I matched the four-faces by residue and used the $T$ identity to remove the good differences. On 7,087 directions the remaining singular terms canceled exactly. The other 512 left between 6 and 22 distinct symbols each.

**Second test.** All 512 exterior sums vanished under exact factorization, including the rational constant primes. On their respective symbol lists the kernel dimensions were 1 in 390 cases, 2 in 120, and 3 in two. The nullity counts concern the listed columns. They do not measure motivic cohomology. The observed one-dimensional cases make minimal linear dependencies a good unit for discovery.

**Third test.** For two distinct nonidentity principal units $u,v$ and the formulas
$$
x=(1-v)/(u-v),\qquad y=ux,
$$
the word $[\infty,0,1,x,y]$ is bad since $y/x$ reduces to 1. It also satisfies $(1-y)/(1-x)=v$. Solve simultaneously on **all** its four-faces. This search permits good four-faces to cancel across different words. The conversion in §3.3 explains how to replace such a solution by pure $R$ moves. Conversion of every pilot witness into a list of $R$ moves has not yet been implemented.

| First successful procedure | Additional directions | Remaining |
|---|---:|---:|
| Directly lift the original labels | 0 | 7,599 |
| Match good residues and cancel the remaining terms | 7,087 | 512 |
| Use $u,v,v/u$ all drawn from remaining symbols and inverses | 338 | 174 |
| Allow $v/u$ outside that list | 97 | 77 |
| Also use symbols canceled during the first matching | 9 | 68 |
| Two rounds of quotients with factors restricted to the original numerator, denominator and difference factors | 12 | 56 |
| Test a further list using ratios of all congruent four-faces on the original labels | 0 | 56 |
| Use differences of five-words with the same projective reduction, allowing one label change | 56 | **0** |

**Result.** The first searches produced 7,543 corrected lifts, including all 222 targets needing an extra point in the original support search. For the other 56, write $W$ for a five-set of the original labels sharing at least four labels with a word in the input. If $W$ and $V$ agree projectively after reduction with sign $\epsilon$, use $d(W-\epsilon V)$ upstairs as a column. This has zero specialization. Include killed words as half the difference supplied by an odd stabilizer. On each of the 56 targets these columns alone expressed the original lifted boundary. The checker recomputed both cross ratios for each matching permutation. Of the 56 certificates, 48 used three differences, five used six and three used ten.

This accounts for **all 7,599 known directions** by corrected rational lifts. The pilot certifies closure of these lifts. Existence of their six-point fillings uses rational-field vanishing. Campaign 9 supplies the original explicit fillings independently of this argument. The finite success rate establishes no coverage theorem for new inputs.

**A simpler order of operations.** I also tested the five-word procedure alone on all 512 nonzero residual cases, using the original lifted boundary. It succeeded on 464. The other 48 were exactly the 48 previously requiring a new point among those 512. The principal-unit search got 36 of those on the first list, 10 on the second and two by controlled factor expansion. This suggests trying the inexpensive residue matching first, the five-word procedure second and the broader unit search third. The perfect split here needs an independent test.

**A decisive example.** Start at chart 248, curve 336, column 21, with
$$
p=x^2y^2-x^2y-x^2+y,\qquad (z_1,z_2,z_3,z_4)=(-x,xy,y,x/y).
$$
A twelve-symbol residual survived the first searches. The last ratio list had 32 units and 27 surviving columns of rank 23, rising to 24 with the target. For a five-set $A$ write $\langle A\rangle$ for the word in increasing order. Number the labels $\infty,0,1,-1$ then the four representatives each followed by its reciprocal, starting at index 4. Set $H$ equal to
$$
\begin{aligned}
 &-2(\langle0,2,6,10,11\rangle-\langle0,1,2,4,8\rangle)\\
 &+2(\langle0,3,4,5,6\rangle+\langle0,1,2,4,8\rangle)\\
 &+2(\langle0,3,4,5,7\rangle-\langle0,2,7,10,11\rangle).
\end{aligned}
$$
The matching permutations on the right, using positions 0 through 4, are $(4,3,2,1,0)$, $(2,3,1,0,4)$, and $(2,1,4,3,0)$. Their signs are $+,-,+$. Each parenthesis specializes to zero. The full equation $dH=d\widetilde z$ holds in projective coinvariants over $\mathbb Q(x,y)$. This example separates a failure of a particular generating list from a genuine obstruction.

[RE2 at a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) handled 367 distinct compressed exterior matrices, 307 distinct compressed singular-symbol solution systems and 38 compressed five-word systems. Across those three separately cached runs there were 711 distinct input payloads. Fresh generation made 712 calls each to core_linear and core_rank_check and 1,024 to core_witness_check, giving **2,448 native calls**. The adapters use FLINT and SymPy for polynomial arithmetic, generating candidates, elimination and checking the full equations. The native solves certify the reduced systems. They do not perform algebraic geometry or certify the infinite statement.

The replay checks the original-input hash, derives the 7,599 tails again, recalculates the factor matrices, checks the recorded positive solutions by alternating deletion, checks the 56 recovery certificates and verifies 56 exact separating functionals for the preceding ratio lists after removing forced-zero columns. The checker rejects a sign error in the triangle subdivision and a missing nonzero coefficient in each reconstructed solution. The archive includes the lists, regeneration code and precise limitations.

## 5. Campaign sequence and decision rules

The numbered campaigns below are proposed work. The pilot in §4 is complete. Begin with the exact reduction and the 56 examples where five-word differences rescued the search. Do not spend the first large run enumerating all triples of affine factors.

### Campaign 10 · Establish the reduction and convert certificates

1. **Audit the short argument.** Check the coefficient module and preprint version used for $D(L)=0$, specialization as a chain map in both degrees, and the lift from every finite input. Redo the four-face calculation with independent signed ratios. A failure in the reverse implication leaves G as a sufficient target if the forward argument stands.
2. **Build a converter.** Given a corrected lift, write every difference of matched five-words as a telescoping sequence changing one point after normalization. Keep the four bad faces per change. Separate words having only bad faces, average the remaining signed edges, cone their fiber cycles, and apply the nine-word identity. Output a list $(q_i,a_i,b_i)$ with the full equality $\beta=\sum q_iR(a_i,b_i)$. Check it without access to the discovery process. Require rational equality, the two valuations, coefficient signs, and final specialization.
3. **First acceptance test.** Convert the worked $248/336/21$ example. Next convert $239/431/3$ as the zero-tail control and the factor-expansion cases $244/22/6$ and $244/207/6$ that previously needed a change of auxiliary point. Finally replay every nonzero tail. Include wrong signs, an omitted face, an invalid denominator and reversed valuation order as negative controls. Prove the generic symbolic identities separately from all finite checks.
4. **Extract what changed.** In each of the 56 former misses record the first term outside the failed list, which new factors it uses and which old separating functional it defeats. Padding a functional by zeros gives a diagnostic only. Recompute the left kernel on all old and new rows before claiming a decrease. Compress the successful patterns up to permutations and inversion. Test them on held-out curves before reuse.

**Exit.** A verified implication from G to the correction theorem and a checked converter. If the converter fails, isolate the first invalid rewrite or exceptional stratum. Do not expand the search budget until that is understood.

### Campaign 11 · Look for the missing descent

The main proof effort belongs here. Factor $u=A/B$ in lowest terms over $\mathbb Q[t_1,\ldots,t_n]$. Then $p\nmid AB$ and $p\mid B-A$. Write the multiplicative group additively after rationalization using irreducible polynomials and rational primes. Write $\ell(f)$ for the resulting vector. The exterior column is

$$
\partial e(A/B)=(\ell(A)-\ell(B))\wedge(\ell(B-A)-\ell(B)).
$$

In particular a pair of factors occurring in exactly one nonzero column coefficient forces that column out of a dependency. Perform this elimination first.

**A base case that can be proved immediately.** Suppose every $A,B$ is a nonzero constant times either 1 or a single monic irreducible to the first power, and every $B-A$ is a nonzero constant times a positive power of $p$. Then the distinct columns up to inversion are independent. If both endpoints have nonconstant factors $q,r$, the row $q\wedge r$ singles out that unordered pair. Reduction to 1 fixes the scalar ratio uniquely for those factors since neither vanishes modulo $p$. After deleting those columns, a remaining single factor $q$ is detected by $q\wedge p$ with nonzero coefficient. Two constant endpoints give no nonidentity unit. This establishes a small base for peeling. Composite endpoints and extra factors of $B-A$ are the hard cases.

**Primary induction to attempt.** Fix a well-order on reduced fractions up to inversion, for example total degree bound, primitive integral coefficient height, then a fixed ordering of the finitely many ties. Use the same polynomial variables throughout a proof. A circuit means a minimally dependent finite set of exterior columns. Every finite dependency is a sum of circuits by elementary elimination. Seek the following local statement for the largest symbol in a circuit.

> Using a finite collection of $R$ moves, express that symbol in terms of strictly earlier symbols. Temporary expressions may be larger or involve $s$. They must cancel before measuring decrease. The surviving earlier symbols must lie in the original $U$.

Subtracting this rewrite times its coefficient leaves a smaller exterior-zero vector. The exterior map for $L$ embeds in the one for $L(s)$ by the inclusion of rational vector spaces. A well-founded induction proves G. This local statement specifies the intended certificate. Proving it is the real problem.

**How to search for that proof.**

- Start at a factor $q$ of maximal degree in a circuit. For the valuation $\nu_q$, contract the exterior-zero equation to get
  $$
  \sum n_u\big(\nu_q(u)\,\ell(1-u)-\nu_q(1-u)\,\ell(u)\big)=0
  $$
  in the full multiplicative vector space. This identity is stronger than reducing a tame symbol modulo $q$. Split it into cancellations of individual factors. Distinguish $q=p$, endpoint factors and factors of the difference.
- Try a common denominator. If $A,B,C$ have the same nonzero residue and $D=A+C-B$, the move is
  $$
  e(A/B)+e(C/B)-e(D/A)-e(D/C)+e(DB/(AC))=0.
  $$
  Two new differences are $A-B$ and $C-B$ and $DB-AC=-(A-B)(C-B)$. This lets the search move the same troublesome factor to a different denominator. Choose $C$ by polynomial remainders or by a second term in the contracted identity. Test cancellation of the **whole** maximal block. New factors of $D$ are a specific risk.
- First use a positive-degree factor as a univariate polynomial in a selected coordinate over the field of the others. Test Euclidean reduction and simultaneous congruences at $p$ and $q$. Clear coefficient denominators and record their factors before scoring complexity. A different coordinate can change the leading coefficient. A proof must bound the effect of this change or use a consistent global order.
- Where direct reduction increases the largest term, permit a bounded collection of temporary words, then eliminate their entire row block by a kernel calculation. Compare the projected images with and without those words. Turn a recurrent successful pattern into a symbolic identity with explicit nonvanishing hypotheses. Use separate strata for coincident roots, harmonic ratios and disappearing leading coefficients.
- **Fallback to a relative degree filtration.** For a chosen coordinate, filter both the symbol space modulo $R$ and the exterior space by irreducible polynomial degrees. Compute the kernel on each proposed graded piece. Prove that the filtration is exhaustive and bounded below and that previously eliminated degrees do not reappear after denominator clearing. An injective map on all graded pieces would finish the proof. [Rudenko’s degree filtration](https://arxiv.org/pdf/1511.00520) is a model for the absolute calculation. The outstanding extra requirement is to keep every relation in the principal-unit space.

**Exit.** A proof of strict descent or of injectivity for every graded piece. If either fails, save the smallest failing circuit, the attempted complexity measure, and a dual witness for the exact finite rewrite space. A local search obstruction does not refute G.

### Campaign 12 · Adversarial tests outside the pilot

Run this work alongside the proof search. Keep generation independent of the certificates it will be used to judge.

| Test family | Construction and purpose |
|---|---|
| Remaining four-pair charts | Start with the 108 higher-index equation-pair orbits from Campaign 9. Use Smith form to find any algebraic constants. Account for components, forced collisions and overlaps. Present the actual field over $\mathbb Q$. Do not assume that a root chosen over an extension descends. |
| Rank-zero and rank-one binomial cases | Generate signed incidence patterns before selecting factors. Use exact elimination, saturate by forbidden collisions, test prime components and retain exceptional loci where a coefficient vanishes. Keep a holdout set with no monomial chart. |
| Larger supports | Prioritize five pairs and the constrained ten-pair edge of the height-three bound. Sample higher heights too. These are tests of a uniform proof. They must not be used to assert a finite bound at arbitrary height. |
| Relations independent of triangles | Build principal units from random and structured congruent polynomials. Compute the **entire** exterior kernel and extract circuits, including ones unrelated to any saved filling. Include nonmonic primes, repeated powers, rational constants, mixed-variable coefficients and common high-degree factors. |
| Arithmetic controls | Use rational residue fields, positive-genus function fields, and number-field constants encoded through a primitive polynomial. Include changes of transcendence basis and different lifts of identical inputs. The yes/no theorem must be independent of those choices. |

The most informative failure would be a circuit forcing a new kind of intermediate factor. For a finite failure, retain enough data to rerun it in a different chart. A counterexample to the universal statement would need a functional that annihilates **every** permitted move and detects the target, or an independent nonvanishing theorem.

### Campaign 13 · Prove coverage and close the loop

Require the following before publishing a closure claim.

1. Prove the descent or an alternative universal generation argument. No numerical cap on the number of labels, factors, field degree, genus or height may remain.
2. Check both specializations and that only finite chains are used. A sequence of improving approximations requires an independent finite termination argument. Transfer cannot simply be run backwards from a rational base to a finite extension.
3. Reconstruct the path from an arbitrary closed projective five-chain through the relative theorem, then to a finite six-chain and finally $w$ in the original label complex. Where a previous result proves existence, say so. If an algorithm with a runtime bound is claimed, it needs a separate proof.
4. Independently audit the rank-two module, rational coefficients, the input field scope and the theorem references. Formalize the finite combinatorial identities and any genuinely finite exhaustive lemmas. Keep the unformalized mathematical bridge visible.
5. Update the claim registry only at the bidegree actually obtained. If G is proved in characteristic zero, the next separate targets are the other degree and weight cases in the [original statement](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/fdf38913733f62feeec5fd4c7fadad07792c43ba/target.md). The group comparison alone does not supply them.

### How to allocate Encabulator calls

Start with a budget of roughly 12,000 native and discovery operations after replay. This is a proposed allocation, not an evidentiary threshold. Reassign effort to a mathematically new obstruction as soon as one appears.

| Allocation | Question | Tool and acceptance rule |
|---|---|---|
| 2,000 | Which extra columns actually enlarge the image on the 56 examples and the two chart-244 controls? | core_linear, core_rank_check and core_witness_check. Save independent pivot minors, original-coordinate solutions and separating rows. |
| 4,000 | Which denominator changes eliminate the leading block of a circuit? | Generate rational-function candidates with the adapter. Use exact elimination of temporary rows, then native linear and witness checks. Check on all polynomial identities after lifting back. |
| 2,000 | Do a small set of transformations and orderings explain the successful reductions? | For a genuinely closed finite state space use discover_quotient and check_quotient. For proposed polynomial rules use search_strategy and its checker. Declare the operator domain explicitly. A finite quotient cannot certify that no state is missing. |
| 3,000 | Where does the conjectured rewrite fail off the original charts? | Run blinded circuits and incident configurations. Deduplicate inputs by full normalized data, retain failed cases, and compare alternative lifts of the same target. |
| 1,000 | Can the evidence survive mutation and independent reconstruction? | Hold back until identities and pivots are frozen. Alter coefficients, parameter order, stabilizer signs and valuation order. Require clean replay. |

Use the [native core guide](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/mcp/CORE.md) and [composition guide](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/mcp/COMPOSITION.md). The 24-by-24 native interface requires a recorded exact reduction for large systems. Modular filters may propose pivots. A rank claim or a failure of span must be justified in characteristic zero. Count fresh calls, cache hits, distinct data and replays separately.

### If the primary route stalls

Use the dual problem as a diagnostic. A function on principal units, odd under inversion and annihilating every $R$, should restrict on the original units to $u\mapsto B(u,1-u)$ for an alternating rational bilinear form on the multiplicative vector space. This is the linear dual of the required injectivity on the original span, by extension of linear functionals. Seek identities forcing that factorization from the five-term equation. Test arbitrary algebraic functionals, since continuity or measurability would restrict the dual. A finite dual witness can guide a new relation but cannot establish failure in the infinite space.

Keep the multiplicative route through [Kupers–Rudenko–Sierra, Theorem 10.6 and §10.5](https://arxiv.org/pdf/2606.23863#page=102) as a cross-check. Its weight-three edge-map question carries the same obstruction in the all-fields formulation. Invoking its injectivity without a new argument would relocate the difficulty.

**First action after review.** Convert $248/336/21$ to pure $R$ terms, eliminate the temporary rows and identify the first relation that defeats its rank-23 obstruction. Repeat on the two chart-244 controls. This asks for a reusable operation with a demonstrable effect on three concrete problems before scaling the search.
