# Track C, step 5.1: checking the rank deduction

25 December 2026 · [Plan, §3 Track C](PLAN.md#3-three-routes-and-why-each-one-needs-a-new-idea) and Phase 5

**Update, 26 December 2026.** The [orbit argument](ORBIT.md) supersedes the rank-three work plan below. In this draft ranks through four give zero in weight two and Schlichting's stability bound gives rank five as an upper bound. The remaining question is equality of the two orbit images in (3), equivalently the [bounded filling criterion](FINITE-ORBIT.md) for the corresponding stabilized cycles. The original analysis below records the $K_2$ calibration and the older approach.

**Sources read in full:**
- Knudson, [*On the K-theory of elliptic curves*](https://arxiv.org/abs/math/9809173) (1999).
- Wendt, [*Homology of GL₃ of function rings of elliptic curves*](https://arxiv.org/abs/1501.02613) (2015). This is a 7-page note that calls itself "a snapshot of work in progress".

Wendt's full paper, [arXiv 1609.08278](https://arxiv.org/abs/1609.08278), computes over finite fields and has not been read yet. The "elliptic dilogarithm complex" it cites as in preparation has not been found.

**Verdict.** The deduction holds, and one of its steps holds more generally than the plan said. But it does not make Track C easier on its own, because the same argument applies to $K_2$, where classes of rank 3 are known to exist.

What does sharpen Track C is Wendt's description of $\mathrm{GL}_3$. Together with two lemmas below, it reduces the rank-3 question to a precise piece of the $\mathrm{GL}_3$ equivariant spectral sequence that is not of product type.

**Status labels.** Each claim is marked as one of:
- **verified:** checked against the sources and standard facts;
- **sketch:** a complete argument written here, but not refereed;
- **heuristic:** a guess, to be tested.

## Setting

- $k$ is a number field and $E/k$ an elliptic curve in Weierstrass form, with $O\in E(k)$.
- $A=k[E\smallsetminus O]$ and $F=k(E)$. These are exactly Knudson's hypotheses: an affine Weierstrass curve over an infinite field.
- $H_*(\mathrm{GL}(R),\mathbb Q)$ is a commutative, cocommutative Hopf algebra, so it equals $\operatorname{Sym}(K_*(R)_{\mathbb Q})$ naturally (Milnor–Moore). Write $\mathrm{pr}$ for the natural projection onto the primitives $K_*(R)_{\mathbb Q}$. It kills products of classes of positive degree.
- Rank filtration (Knudson §2): $r_mK_n(R)_{\mathbb Q}=\operatorname{im}\{H_n(\mathrm{GL}_m(R),\mathbb Q)\to H_n(\mathrm{GL}(R),\mathbb Q)\}\cap K_n(R)_{\mathbb Q}$.

## The deduction

**Claim C.** Every nonzero $x\in K_4^{(2)}(F)_{\mathbb Q}$ comes from a unique $x_A\in K_4^{(2)}(A)_{\mathbb Q}$. This $x_A$ is not in $r_2K_4(A)_{\mathbb Q}$, and it lies in $r_mK_4(A)_{\mathbb Q}$ for some $3\le m\le N$, where $N$ is the stability bound. **Verified.**

1. **$K_4^{(2)}(A)_{\mathbb Q}\cong K_4^{(2)}(F)_{\mathbb Q}$, for every base field $k$, not only number fields.**
   - For smooth $X$ over a field, $K_n^{(q)}(X)_{\mathbb Q}=H^{2q-n}_{\mathcal M}(X,\mathbb Q(q))$.
   - For a closed point $z$, the Gysin sequence is
     $$H^{-2}(z,\mathbb Q(1))\to H^0(X,\mathbb Q(2))\to H^0(X\smallsetminus z,\mathbb Q(2))\to H^{-1}(z,\mathbb Q(1)).$$
   - The outer groups vanish: weight-one motivic cohomology of a field is $k(z)^\times$, in degree 1 only.
   - Pass to the limit over finite sets of points.

   **Verified.**
2. **$K_4(A)_{\mathbb Q}\to K_4(F)_{\mathbb Q}$ is injective.** In the localization sequence $\bigoplus_{\mathfrak p}K_4(A/\mathfrak p)\to K_4(A)\to K_4(F)$, every residue field is a number field, so its $K_4$ is torsion (Borel). Knudson §3 states this for every $K_{2m}$. **Verified.**
3. **$r_2K_4(A)_{\mathbb Q}=0$.** Knudson's Prop. 2.1 holds for every $n$: the image of $r_2K_n(A)_{\mathbb Q}$ in $K_n(F)_{\mathbb Q}$ equals the image of $r_2K_n(k)_{\mathbb Q}$. For $n=4$ this lies in $K_4(k)_{\mathbb Q}=0$, and step 2 then gives the claim. This is Knudson's Prop. 3.2 with $n=4$ in place of $n=2$. **Verified.**

   One step of Knudson's proof is left implicit: an element of $H_n(\mathrm{GL}(k))$ whose image in $H_n(\mathrm{GL}(F))$ is primitive must itself be primitive. This holds for two reasons.
   - $K_*(k)_{\mathbb Q}\to K_*(F)_{\mathbb Q}$ is injective. The transfer along $k(x)\subset F$ splits it, and $K_*(k)\to K_*(k(x))$ is injective.
   - So $H_*(\mathrm{GL}(k),\mathbb Q)\to H_*(\mathrm{GL}(F),\mathbb Q)$ is an injective map of Hopf algebras.
4. **Stability.** The earlier estimate $N\le10$ used a secondary account of van der Kallen's range. The [special linear stability argument](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) now gives $N\le5$ directly.

**Correction to the plan.** The plan contrasted "rank 2 over $F$" (the KRS column) with "rank at least 3 over $A$". These are not in tension, so the contrast gives no leverage. A class can need $\mathrm{GL}_3$ over $A$ and only $\mathrm{GL}_2$ over $F$.

## The calibration that matters: $K_2$

Run the same argument with $n=2$:

- Knudson's own Prop. 3.2 gives $r_2K_2(A)_{\mathbb Q}=0$.
- Nesterenko–Suslin give $r_3K_2(A)_{\mathbb Q}=K_2(A)_{\mathbb Q}$.
- Knudson's Prop. 3.1 gives $K_2(E)_{\mathbb Q}\hookrightarrow K_2(A)_{\mathbb Q}$.

For some curves $K_2(E)_{\mathbb Q}$ is nonzero. For example, Bloch's elements for CM elliptic curves over $\mathbb Q$ have regulator a nonzero multiple of $L(E,2)$. So **classes of weight 2 and rank exactly 3 exist over $A$ in degree 2.**

Consequence: "rank at least 3" cannot force vanishing on its own. Track C must explain why rank 3 and above produce weight-2 classes in degree 2 but not in degree 4. This gives a test that every proposed method must pass: it must reproduce the rank-3 classes of $K_2(A)$.

## Two lemmas

**Lemma 1 (cell stabilizers contribute nothing to $K_{2i}$).**

*Statement.* Let $m\ge1$, let $\sigma$ be a cell of the Bruhat–Tits building of $\mathrm{GL}_m(F_O)$, and let $i\ge1$. Then
$$\mathrm{pr}\circ\iota:\;H_{2i}(\mathrm{Stab}_{\mathrm{GL}_m(A)}(\sigma),\mathbb Q)\to H_{2i}(\mathrm{GL}(F),\mathbb Q)\to K_{2i}(F)_{\mathbb Q}$$
is zero. **Sketch.**

*Proof.*
- **The stabilizer is a unit group.** $\mathrm{GL}_m(A)$ preserves types, since determinants lie in $k^\times$ and so have valuation 0. Hence $\mathrm{Stab}(\sigma)$ fixes the chain of lattices $\sigma$. That makes it the unit group $\Lambda^\times$ of the finite-dimensional $k$-algebra $\Lambda$ of endomorphisms of the corresponding chain of vector bundles on $E$.
- **Pass to the Levi factor.** Let $J$ be the Jacobson radical of $\Lambda$. $\Lambda^\times$ preserves the flag $J^jE_\eta$ of the generic fibre, so it maps into a parabolic subgroup $P(F)$. Over a field of characteristic 0, $H_*(P(F),\mathbb Q)\cong H_*(L(F),\mathbb Q)$ by the usual central-element argument. So rationally the map into $\mathrm{GL}(F)$ factors through $(\Lambda/J)^\times\to\prod_j\mathrm{GL}(\mathrm{gr}_j)$.
- **Factor through K-theory.** Each $\mathrm{gr}_j$ is a $(\Lambda/J,F)$-bimodule. The functor $M\mapsto\bigoplus_jM\otimes_{\Lambda/J}\mathrm{gr}_j$ is exact, since $\Lambda/J$ is semisimple, and it induces an infinite-loop map $K(\Lambda/J)\to K(F)$. $\mathrm{pr}$ is natural for such maps, so the composite factors through $K_{2i}(\Lambda/J)_{\mathbb Q}$.
- **That group is zero.** By Morita invariance it is $\bigoplus K_{2i}(D_j)_{\mathbb Q}$, with $D_j$ division algebras over number fields. Base change to a splitting field, composed with the transfer, embeds this into $K_{2i}$ of number fields, which vanishes by Borel. ∎

This argument avoids the shortcut of killing unipotent radicals inside the stabilizer. That shortcut fails: $\mathrm{Aut}(E_L(2,0))\supset 1+kN$ is a central unipotent subgroup that no torus element moves.

*Consequence.* In the equivariant spectral sequence of $\mathrm{GL}_m(A)$ acting on the building at $O$, $\mathrm{pr}\circ\iota$ kills filtration 0. Hence $r_mK_4(A)_{\mathbb Q}$ is spanned by the images of classes of filtration $p\ge1$, that is, by contributions $E^\infty_{p,4-p}$ with $1\le p\le\min(4,m-1)$.

The same holds for $K_2$, consistent with the calibration: $K_2(A)_{\mathbb Q}$ comes entirely from filtration $\ge1$.

**Lemma 2 (central products vanish in $K_4$).**

*Statement.* Let $Z=k^\times$ be the centre of $\mathrm{GL}_3(A)$ and $\mu:Z\times\mathrm{GL}_3(A)\to\mathrm{GL}_3(A)$ the multiplication map. For $z\in H_a(Z,\mathbb Q)$ and $y\in H_b(\mathrm{GL}_3(A),\mathbb Q)$ with $a,b\ge1$,
$$\mathrm{pr}\,\mu_*(z\otimes y)=\mathrm{pr}(z)\cdot\mathrm{pr}(y),$$
where the right side is the product $K_a(k)\times K_b(A)\to K_{a+b}(A)$. **Sketch.**

*Proof.*
- **Identify the map.** $\mu$ is the tensor product $\mathrm{GL}_1(k)\times\mathrm{GL}_3(A)\to\mathrm{GL}_3(A)$. On $K$-theory spaces it is $(u,w)\mapsto uw+3u+w$, where $u=[L]-1$ and $w=[V]-3$.
- **Drop the linear terms.** $\mathrm{pr}$ is additive over sums of maps up to decomposables. The terms $3u$ and $w$ each depend on one variable only, so they contribute $\varepsilon(y)$ or $\varepsilon(z)$, both zero.
- **Only primitives survive.** The product $m(u,w)=uw$ is bi-additive and vanishes when $u=0$ or $w=0$. So $m_*$ sends a decomposable in either variable to a decomposable, and $m_*(p\otimes q)=p\cdot q$ for primitives $p,q$. ∎

For $a=2$: $\mathrm{pr}(z)\in K_2(k)_{\mathbb Q}=0$, so **classes of the form $z\cdot y$ with $z\in H_2(Z)$ contribute nothing to $K_4(A)_{\mathbb Q}$.**

For $a=1$ and $a=3$ the products have weight at least 3, because $K_3^{(1)}(A)=0$ and $K_1(A)_{\mathbb Q}$ has weights at least 1. So they contribute nothing to the weight-2 part.

## What Wendt's description leaves at rank 3

$\mathrm{GL}_3(A)$ acts on the two-dimensional building $X_C$ at $O$. The quotient's vertices are rank-3 bundles on $E$ that are trivial on $E\smallsetminus O$ (Wendt §2, using Atiyah's and Pumplün's classification).

- **Parabolic part** (Thm 3.3, 3.4). Cells with non-central stabilizers form a Hecke graph of groups $\Gamma(C,k)$:
  - its vertex groups are $(k^\times)^3$, $\mathrm{GL}_2(k)\times k^\times$, $\mathrm{GL}_3(k)$, $k(a)^\times\times k^\times$, $k(b)^\times$ (where $a$ and $b$ are points of degree 2 and 3 on $\mathrm{Jac}(E)$), and $k^\times\times k^\times$;
  - its edge groups are $k^\times\times k^\times$, up to a unipotent subgroup;
  - a long exact sequence computes its homology $\hat H_\bullet$.
- **Rest** (Thm 4.1, 4.2). Every other cell has stabilizer exactly $Z$, and $Q_C=\mathrm{GL}_3(A)\backslash X_C/P_C\simeq S_C\vee\Sigma\Gamma$ is a wedge of 2-spheres. There is a long exact sequence of $H_*(Z)$-modules:
  $$\cdots\to\hat H_4\to H_4(\mathrm{GL}_3(A))\to H_4(Z)\oplus H_2(Z)\otimes\big(\mathrm{St}_3(k)\oplus H_1(\Gamma)\big)\xrightarrow{\ \partial\ }\hat H_3\to\cdots$$
  - The map to the $H_4(Z)$ term is induced by the determinant. Since $\det$ restricted to $Z$ is cubing, which is invertible on $H_4(Z,\mathbb Q)$, the inclusion of $Z$ splits this term. Classes of $Z$ are stabilizer classes, so Lemma 1 lets us ignore the term.
  - Wendt does not know the part $\sigma$ of $\partial$ on $\mathrm{St}_3(k)$ (in degree 2). He shows that $\partial$ is injective on $H_1(\Gamma)$.

By Lemma 1, $r_3K_4(A)_{\mathbb Q}$ is the $\mathrm{pr}$-image of two pieces.

- **(a) Loops.** The part $\ker\big(\bigoplus_{\text{edges}}H_3(\mathrm{Aut})\to\bigoplus_{\text{vertices}}H_3(\mathrm{Aut})\big)$ of $\hat H_4$: classes of degree 3 in the stabilizers, carried around cycles of the Hecke graph.
- **(b) Non-product Steinberg classes.** Let $q\in\mathrm{St}_3(k)\oplus H_1(\Gamma)$.
  - If $\partial q=0$, then $q$ lifts to $y\in H_2(\mathrm{GL}_3(A))$, and $z\otimes q$ is the image of $z\cdot y$. By Lemma 2 this is invisible in $K_4$.
  - What remains are the $q$ with $\partial q\neq0$ but $z\cdot\partial q=0$ in $\hat H_3$. This is the kernel of multiplication by $H_2(Z)$ on $\operatorname{im}\partial\subseteq\hat H_1$, a question about the explicit groups of the Hecke graph.

**Calibration check (sketch).** In degree 2 the corresponding terms are $\mathrm{St}_3(k)\oplus H_1(\Gamma)$ *untensored*, together with the degree-1 loops. Nothing there is a central product, so Lemma 2 does not apply. That is consistent with rank-3 classes existing in $K_2(A)$. Wendt's Conjecture 1 identifies this degree-2 piece with the Goncharov–Levin complex.

**Heuristic.** The loops in (a) look like products of $K_1(k)$ with classes transported around the Hecke graph. If so, their weight is at least 3. Whether (b) is empty depends on $\sigma$.

## Revised Track C

| Step | Statement | Status |
|---|---|---|
| C1 | Claim C (rank at least 3 over $A$) | **Done** (this note) |
| C2 | Lemma 1: no contribution from cell stabilizers, for every $m$ | Sketch. Have it checked. |
| C2′ | Lemma 2: central products vanish in $K_4$, and have weight at least 3 in general | Sketch. Have it checked. |
| C3 | (a) and (b) have no weight-2 image, so $r_3K_4^{(2)}(A)_{\mathbb Q}=0$ | Heuristic. This is the next real work: (a) by computing in the Hecke graph of groups, (b) through $\sigma$. It must reproduce the degree-2 rank-3 classes. |
| C4 | Ranks 4 to $N$: $r_mK_4^{(2)}(A)_{\mathbb Q}\subseteq r_3K_4^{(2)}(A)_{\mathbb Q}$ | Open and hard. No building computation exists for $\mathrm{GL}_4$ of these rings. Lemma 1 holds there, but the quotients are unknown. A general statement that weight-$q$ classes appear by bounded rank would suffice, but such statements are close to Rognes' stable-rank conjecture, which already implies rational Beilinson–Soulé. |

**Honest assessment.** Track C is alive and better posed than before.
- If C2, C2′ and C3 hold, they give a genuinely new theorem: the rank-3 part of $K_4^{(2)}$ of an affine elliptic curve over a number field vanishes.
- That is still not OB-1, because C4 remains, and C4 is where the difficulty of the conjecture reappears.
- The calibration explains why: the rank filtration alone cannot see weight. Weight enters only through Borel's vanishing for the groups over $k$ (Lemma 1) and through the product structure (Lemma 2). Both arguments become harder to apply as the rank grows.

## Who to ask

- **Wendt.** His 2015 note promises further work on $\sigma$ and on $\mathrm{GL}_4$. The full paper [arXiv 1609.08278](https://arxiv.org/abs/1609.08278) works over finite fields. Whether the number-field case or the elliptic dilogarithm complex has appeared is worth asking him. Lemmas 1 and 2 are the kind of claim he could check quickly.
- **Knudson.** His book *Homology of Linear Groups* (2001, §4.5) has the $\mathrm{GL}_2$ case in final form.
