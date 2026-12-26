# Geometric cuts in the translate test

26 December 2026 · Research proof for review · [Rank criterion](CLOSURE.md#3-a-rank-test-that-reaches-every-weight) · [Single-prime problem](VANISHING.md#31-supply-inputs-with-known-geometry) · [Replay](translate_chains.py)

**Result.** In an induction on **chain degree**, a closed combination of proper concatenations cannot be a first counterexample. One degree higher, in the translate test, one may discard all interior cuts and the simultaneous occurrence of both endpoint cuts in the final rank computation. The two endpoint products separately contain precisely the terms for which induction could be circular. An unconditional special case fills arbitrary closed sums of consecutive hypersurface products in every degree above their weight. Sections 5–6 give an exact single-prime implementation, including weights three and four.

**Scope.** These statements concern ordered cubical cycles with rational coefficients. They do not prove that the remaining rows satisfy the rank bound.

## 1. Conventions and descent

Write $C_a(L)$ for the codimension-$a$ complex of admissible cycles over a field $L$ on the affine cubes with coordinates $Y=y/(y-1)$ and faces $0,1$. Use ordinary cycles modulo pullbacks omitting a coordinate, without alternating projection. Write $H_n(C_a)$ for its homology. The differential is
$$
             d=\sum_{i=1}^n(-1)^{i-1}(\partial_i^0-\partial_i^1).
$$
An irreducible support must meet **every** face in codimension at least $a$ there. In particular $C_a(L)_n=0$ for $n<a$. See [Park, §2](https://arxiv.org/pdf/2108.13561#page=3) and [the repository conventions](../proofs/P8-campaign3-cycles.md#1-conventions-fixed-for-all-of-campaign-3).

The arguments on complexes do not require identifying the groups with Adams eigenspaces. For the implication to the [field target](../target.md) assume the rational cubical comparison
$$
 H_n(C_a(L))\simeq K_n^{(a)}(L)_{\mathbb Q}
$$
naturally for the field inclusions in use, including imperfect fields. We use [the affine-line sequence in Adams weights](VANISHING.md#1-one-sufficient-identity-in-each-weight) separately. Neither a formal residue quotient nor comparison for just a sublibrary suffices.

We use rational descent of a finite boundary identity over an algebraic closure. All subvarieties, components, multiplicities and identities in the witness descend to some finite extension $M/L$. Indeed the ideals and the equalities involve finite sets of coefficients, and geometric components can be defined over a common finite extension. Field extension is faithfully flat, preserving dimensions and proper intersections, and injects on cycle groups with multiplicities. Different integral supports have disjoint sets of geometric generic components, recovered by contraction. A cylinder condition descends by faithful flatness for the full inverse image of a projection, or by comparing dimensions of projections. If a geometric component is a cylinder, its contraction is a cylinder too. This follows by contracting the ideal extended in the omitted variable coefficient by coefficient.

Restriction and finite pushforward commute with the face maps and preserve degenerate cycles. For restriction, intersecting with the coordinate divisor commutes with flat extension, with lengths on all components. Concretely, at a generic point over a face component, filter the old zero-dimensional intersection module by residue fields and tensor with the flat extension. This multiplies its length by the length of the local extended residue field. Computing on generic components first gives the same answer by additivity of kernel-corrected length for multiplication by the face equation. For pushforward the corresponding calculation takes place over the one-dimensional local domain at a generic point of a face divisor. The finite module of the source contains a free submodule of its generic rank with finite-length cokernel. Multiplication by the face equation on the cokernel has kernel and cokernel of equal length. Thus the intersection length multiplied by generic rank equals the sum of the lengths upstairs weighted by the residue degrees. Finite pushforward after restriction multiplies by $[M:L]$ by the dimension of the generic fibre algebra, also for inseparable extensions. Divide by this integer. In particular a boundary over $\bar L$ of a chain defined over $L$ is already a rational boundary over $L$.

## 2. Cuts and their intersections

First work over an algebraically closed field. For $1\le a<m$ put $P_a\subset C_m$ equal to the span of products of a weight-$a$ cycle on an initial block and a weight-$(m-a)$ cycle on the remaining coordinates. Here cycle means algebraic cycle, with no closedness requirement. A *cut* records the first weight $a$. The place in the coordinate list is allowed to vary. For a nonempty set $I=\{a_1<\cdots<a_r\}$ of cuts put $a_0=0$, $a_{r+1}=m$ and
$$
 P_I=\bigcap_{a\in I}P_a
      \ \simeq\ \bigotimes_{i=1}^{r+1} C_{a_i-a_{i-1}} .             \tag{1}
$$

To see this, work with the basis of nondegenerate irreducible supports. Over an algebraically closed field the product of integral varieties is integral. Faces split into faces on the two blocks, giving properness in both directions. Multiplicities are those on the restricted block by flat base change. A product is degenerate exactly when one factor is. The differential on two factors is $dA\times B+(-1)^{\deg A}A\times dB$, where degree counts cube coordinates, so the concatenation maps are chain maps.

For a proposed cut take the closures of the two projections. The support equals their product exactly when its dimension is the sum of their dimensions, by irreducibility. Two product presentations at different places give a product on the three successive blocks by projecting either presentation to the blocks of the other. The middle block has positive codimension since otherwise the original support would be degenerate. Thus each first weight fixes a unique place, simultaneous cuts refine to all their consecutive blocks, and product basis tensors have distinct images. This proves (1), including its injectivity. This argument would not justify arbitrary interleavings of blocks modulo permutation signs.

For a finite family $P_{I_j}$ the sum has a resolution by intersections, degreewise. Order the family. For $r$ distinct members in increasing order place $P_{\cup I_j}$ in horizontal degree $r-1$. The horizontal map is alternating deletion of one member with sign $(-1)^{l-1}$ in position $l$, using inclusion. Augment at degree zero by addition into the sum. Each basis support gives the augmented simplex on the members containing it, which is exact by coning at its least member. On the nonaugmented total complex use the horizontal map plus $(-1)^{r-1}d$. The two unsigned maps commute, so the two mixed contributions cancel. Taking horizontal homology first computes the homology of the sum. Taking vertical homology first gives terms
$$
                   H_{D-r+1}(P_{\cup I_j})                       \tag{2}
$$
in total degree $D$. This is a finite filtration in every total degree. By (1) each such homology is the graded tensor product of the homologies of its factors. Over $\mathbb Q$ this follows by splitting each complex as its homology and contractible pairs. Thus sums with nonclosed individual factors are covered.

## 3. What can be removed at the first possible failure

Write $N=2q+s$, $q\ge2$, $s\ge0$. At stage $N$ assume for every field and every positive weight $b$ that
$$
              H_j(C_b)=0\quad\text{if}\quad 2b\le j<N .          \tag{3}
$$
This is strict induction on chain degree, with **all** nonpositive cohomological degrees included. Section 4 covers weight one.

**At the target.** Put $m=q$. In degree $N$ the sum of all proper cuts has zero homology. Indeed with $r$ distinct cuts, (2) is computed on $r+1$ positive-weight factors. Each chain degree $n_i$ in a nonzero tensor is at least the factor weight $b_i$, hence positive and strictly less than $N$. The sum of the cohomological degrees $2b_i-n_i$ is $r-1-s$. Some factor therefore has nonpositive cohomological degree. Apply (3). It follows that
$$
             H_N(C_q)\longrightarrow H_N(C_q/\textstyle\sum_a P_a)
$$
is injective. For a closed input it suffices to find a boundary agreeing on **all uncut rows**, even if different summands of the residual chain have different cuts. This can be done over the algebraic closure, then descended as in §1.

**One degree higher.** Put $m=q+1$. Over an algebraically closed field there is a natural isomorphism by concatenation
$$
 H_{N+1}\left(\sum_{a=1}^{q}P_a\right)
 \simeq
 \left(H_1(C_1)\otimes H_N(C_q)\right)
 \ \oplus\
 \left(H_N(C_q)\otimes H_1(C_1)\right).                         \tag{4}
$$
Indeed in total degree $N+1$ the cohomological sum in (2) is $r-s$. Again some factor has nonpositive cohomological degree. Its chain degree is at most $N+2-2r$, strictly less than $N$ for $r\ge2$. For $r=1$ the only way to avoid (3) is a factor of degree $N$ opposite one of degree one, forcing an endpoint cut and the indicated weights. There is no outgoing differential from horizontal degree zero. An incoming differential could start in total degree $N+2$ at $r\ge2$. There the cohomological sum is $r-1-s$ and each factor degree is at most $N+3-2r<N$. All those terms vanish by (3). This proves (4) as a statement inside the product subcomplex, without claiming injection into the ambient homology.

Consequently take
$$
                  B=\sum_{a=2}^{q-1} P_a + P_{\{1,q\}} .
$$
Then $H_{N+1}(B)=0$. To verify this directly by (2), any $r$ members from this displayed family impose at least $r$ cuts. For $r\ge2$ the same inequality as for (4) applies. For $r=1$ the interior choices give two factors of weight at least two, while the final choice gives three positive-weight factors. Each factor degree is at most $N-1$. Thus (3) applies in each case.

**Reduced translate test.** At stage $N$ use closed inputs of weight $q+1$ and chain degree $N+1$ over $R(t)$ as in [CLOSURE §3](CLOSURE.md#3-a-rank-test-that-reaches-every-weight), allowing cohomological degree $1-s$. The proof there by disjoint translated primes applies unchanged in this degree by [affine-line localization](VANISHING.md#1-one-sufficient-identity-in-each-weight). Use the same constants and boundary columns and the same translates. Pass to the algebraic closure of $R(u)(t)$ for the **row calculation**, retaining all geometric multiplicities. Delete the rows in $B$ of the common output degree only. If the rank increase on adjoining $n$ copies of the input list is less than $n$, every class in the list comes from $R$.

Indeed every linear relation after row deletion leaves a closed error in $B$. The preceding vanishing fills it and §1 descends the identity. The constant columns must already be closed over $R(u)$ or be justified separately by transfer. Arbitrary constants over a larger field without a descent argument are not allowed. The true dimension modulo constants is bounded above by the reduced rank increase, and disjoint residues give the lower bound $n\dim\overline V$. Equivalently one can work directly over $R(u)(t)$ and discard an original row when every geometric component belongs to $B$.

If the reduced tests succeeded for arbitrary inputs at each stage, they would give $H_N(C_q(F))=0$ universally by the residue surjection, the field presentation and continuity in [VANISHING §1](VANISHING.md#1-one-sufficient-identity-in-each-weight). Here negative degrees are handled at their own stages. This avoids presuming that vanishing in lower **weights** already controls all negative degrees. Conversely if all groups in the target range vanish, localization gives tests with one copy and no need to discard any rows, subject to §1's comparison. There is no proof here of the reduced rank inequality for arbitrary inputs. In particular (4) does not justify discarding a lone endpoint cut. Single-prime transfers in §5 have exactly such an endpoint presentation before inspecting the other factor.

## 4. A direct filling in all weights

Here is an unconditional case on the complexes. For $m\ge1$ and $n>m$, any closed sum in $C_m(L)_n$ which geometrically consists of consecutive blocks of codimension one is a rational boundary. By (1) with all cuts, Künneth and descent, it suffices to prove $H_l(C_1)=0$ for $l>1$.

Use the multiplicative group of rational functions on the $l$-cube regular and invertible at every vertex, modulo nonzero constants. Taking divisors identifies this group with the codimension-one groups **before** dividing by degeneracies. Indeed the polynomial ring is factorial. A prime divisor is admissible exactly when it avoids all vertices, since each face contains vertices and a nonzero restriction cuts a divisor or the empty set. A rational function invertible at the vertices has reduced numerator and denominator nonzero there, by unique factorization in the local rings. Substitution on a face computes the face map on divisors, with cancellations and multiplicities. Use additive notation for this group, rationalizing when needed.

Let $s_i$ insert an unused variable in position $i$. Apply the commuting projections $1-s_i\partial_i^0$. They give the same class modulo degeneracies and identify the quotient with the intersection of the kernels of the zero faces. In fact each projection kills the corresponding degeneracies, and the difference from the original lies in their sum. The differential on this intersection is $\sum_i(-1)^i\delta_i$ where $\delta_i=\partial_i^1$, preserving zero-face normalization. A normalized cycle thus has literal differential zero in the rational function group modulo constants.

For $1\le i<l$ let $h_i$ substitute $Y_iY_{i+1}$ for $Y_i$, shifting later variables. This preserves the condition at vertices and zero-face normalization. If $g$ is a normalized cycle with $\delta_jg=0$ for $j<i$, then
$$
             d h_i g=(-1)^i h_i\delta_i g .
$$
The adjacent faces at $i,i+1$ cancel. The earlier ones vanish, and the later ones give $-\sum_{j>i}(-1)^j h_i\delta_jg$ by the index shift. Subtract $(-1)^i d h_i g$ from $g$. The new $i$th one face is zero since $\delta_i h_i$ is the identity. Earlier one faces stay zero by the face identities. Do this for $i=1,\ldots,l-1$. The last one face vanishes by closedness.

After clearing denominators in the chain, represent the result by a single rational function $f$. All its face restrictions are constants and they coincide since $l>1$ and intersecting faces share vertices. Divide by the common constant. The function $1-Y_0+Y_0f$ is a unit at every vertex and has boundary $-g$ in the convention of §1, with $Y_0$ prepended. Together with the preceding corrections this fills the original cycle after restoring rational coefficients. No hypothesis that a tensor's individual factors are closed was used.

## 5. A single-prime relation

Let $P$ be any monic irreducible in $R[t]$ and $E=R[a]=R[t]/P$. For a closed $v\in C_q(E)_N$ let $c_P(v)$ be the finite pushforward from $E(t)$ of the product with the graph $[t-a]$ first. As in [the single-prime construction](VANISHING.md#31-supply-inputs-with-known-geometry), use the original coordinate $y=t-a$ in that notation. In the affine cube the equation is
$$
                  (t-a-1)Y-(t-a)=0.
$$
Over the parameter line this cuts the graph away from $t=a+1$. Its face $Y=0$ is $t=a$ with multiplicity one, and $Y=1$ is empty. Products with $v$ have proper faces by the product formula. The finite projection preserves properness. At the zero face the residue field is $E$ and the map to the fibre at $P$ has degree one. In particular no derivative of $P$ is required. Any other faces cancel modulo degeneracies by closedness. Thus the generic chain is closed, with that prescribed finite residue at chain level.

If $v=dW$ write $G_j(W)$ for the analogous pushforward with $t+u^j-a$ in the front. Over the generic point the front face differential is zero, so
$$
      \iota_1 c_P(v)-\iota_2 c_P(v)
                        =d\left(G_2(W)-G_1(W)\right).            \tag{5}
$$
This works for all $N,q$, including purely inseparable primes. The added base contribution of any one closed chain over $R$ cancels in the difference. Section 4 supplies the hypothesis on $v$ for products of consecutive hypersurfaces at $N=2q+s$. In the first-failure induction §3 also supplies it for a closed sum of arbitrary proper cuts at that degree. In general (5) with a filling supplied in advance would assume the very information sought.

## 6. Geometric replay in weights three and four

From the repository root run

    .venv/bin/python -B roadmap/translate_chains.py --engine

Omit the flag for the local arithmetic replay. The [script](translate_chains.py) computes $v$ as an entire kernel basis before generating any next-degree columns. It tests a family for which §4 independently predicts filling. It uses no list of planted boundaries. The full finite candidate library is specified below.

**Fields and graphs.** Take $R=k(z)$, $P(X)=X^e-z$, $E=k(a)$ with $a^e=z$, for $k=\mathbb Q,\mathbb F_2,\mathbb F_3$. Use $e=1$ throughout, also $e=2$ over $\mathbb Q$ and $e=p$ over $\mathbb F_p$. Irreducibility follows by Eisenstein at $z$. In the front coordinate use $L-a$ for $L=0,t,t+u,t+u^2$. The minimal equation over the base is
$$
                 \big(L(Y-1)-Y\big)^e-z(Y-1)^e=0 .
$$
It has degree $e$ and constant nonzero value $(-1)^e$ at one. Its root recovers $a=L-Y/(Y-1)$, proving irreducibility by the extension degree. Over the generic point the front coordinate is untouched on every nonempty face. It recovers the coefficient field, so the pushforward multiplicity is one and **all** later faces have their original multiplicities over $E$. Even in the inseparable case they can be encoded in $E$ with that front equation as their label, without expanding over an algebraic closure. Different front labels give disjoint coordinate sets of the cycle space, verified by the equations. No row projection from §3 is used here.

**Residual alphabet.** Put $q=m-1$ and $N=2q$. For every positive composition of the residual degree into $q$ ordered blocks, allow the following letters in the first block of length $l$.

- $A_l(h)$ has equation $h-\prod_{i=1}^l Y_i=0$ for $h=a,a+1,a-1,a^2,(a-1)^2$, deduplicated in $k(a)$.
- $B_{i,j}$ for $i+j=l$ and $i,j>0$ has equation $(a-\prod_{r=1}^i Y_r)^2-\prod_{s=1}^j Z_s=0$.

Later blocks use only $A_l(a)$. Each letter is geometrically integral by primitivity and linearity in the last variable. Its leading coefficient is a monomial coprime to its constant term. All letters involve every variable. Different defining equations are distinct up to scalar after the indicated deduplication, by their monomials and the fixed coefficient of the last product. The cut uniqueness in §2 identifies the rows without losing ordering.

The script checks every vertex by sparse polynomial substitution in $k[a]$. For every codimension-one restriction it multiplies the proposed factors back, restoring omitted variables. Zeroing one of the $Z$ coordinates in $B_{i,j}$ gives the square of $a-\prod Y_r$. Setting it to one with $j=1$ gives $A_i(a-1)$ times $A_i(a+1)$, including the double factor in characteristic two. Over every field the resulting multiplicities are **integer** coefficients. Unused variables give degeneracies. All surviving faces must index the specified next lower library or the check fails.

**Linear replay.** For the residual degrees $N-1,N,N+1$ write $J$ for the differential from degree $N$ and $S$ for the differential into it. Compute $C$ with independent columns spanning $\ker J$ over $\mathbb Q$. Check $JS=0$, solve $SX=C$ and replay every row. The rank supplied by the library is $\operatorname{rank} S=\dim\ker J$. The native run also asks Encabulator 2 to certify this gap.

For the input list use $c_P(C)$ plus the closed base list with $L=0$. In the three row blocks $0,t+u,t+u^2$, the allowed and translated columns are
$$
        A=\operatorname{diag}(C,-S,-S),\qquad
        T=\begin{pmatrix} C&C\\ C&0\\0&C\end{pmatrix}.
$$
The minus signs arise from the front coordinate. The verified substitution uses $I$ in both base blocks and $-X$ on the respective translated blocks. The difference of the two translates gives (5). The native run checks the two final ranks over $\mathbb Q$ as well.

| Characteristic | $m$ | Residual degree-$N$ inputs | $\dim\ker J$ | Columns of $S$ | Rank of $A$ | Rank of $[A\mid T]$ |
|---|---:|---:|---:|---:|---:|---:|
| 0 and 3 | 3 | 18 | 8 | 26 | 24 | 24 |
| 0 and 3 | 4 | 60 | 41 | 95 | 123 | 123 |
| 2 | 3 | 15 | 7 | 22 | 21 | 21 |
| 2 | 4 | 50 | 34 | 80 | 102 | 102 |

Both choices of $e$ in each characteristic give the same matrices since the distinct front labels each recover $a$. The rank increase is zero. The controls remove a needed target row, change a filling sign, reverse one nonclosed boundary entry and lower a face multiplicity. Each change fails its identity. For the [wrong-degree symbol](VANISHING.md#a-control-that-must-fail) $\{t+u^j,z\}$, take residues at $t=-u^i$ and then order at $z=0$. Up to a uniform sign the two-by-two matrix is the identity since $u$ and $u^2$ are distinct as rational functions. The implementation checks this rank in all three characteristics. A universal homotopy ignoring cohomological degree would contradict it.

**Remaining obligation.** The library contains products only. In particular it says nothing about a first failure represented by an uncut geometric cycle. A universal translate inequality on the retained rows in §3, or a proof that such rows can always be filled modulo the allowed product errors, is still needed.

## 7. Allowing arbitrary interleavings

The cuts in §3 can be strengthened. At grade $N$ and weight $q$, test only supports which do not split as a product on **any** partition of the coordinates into two nonempty parts. At grade $N+1$ and weight $q+1$ retain such supports and the two-factor supports of weights $1,q$ in either order. Here use the finest factorization. These assertions about which rows suffice still use (3). For §4 the conclusion extends unconditionally to interleaved hypersurface products. We give the additional argument since arbitrary permutations of individual summands need not preserve closedness.

### 7.1. Alternation on the whole chain

The signed permutation average $\operatorname{Alt}_n$ is a chain projection. In the differential of a permuted list, deleting position $j$ corresponding to old position $i$ multiplies the sign of the induced permutation on survivors by $(-1)^{i+j}$ to recover the original permutation sign. For each fixed $i$ and permutation of survivors there are $n$ choices of $j$, giving $d\operatorname{Alt}_n=\operatorname{Alt}_{n-1}d$.

Here is a direct proof that this projection induces the identity on homology. It is also consistent with [Levine, §4, Lemma 4.10 and Theorem 4.11](https://www.esaga.uni-due.de/f/marc.levine/publ/HigherChowRevisit.pdf#page=40), which treats an alternating model including additional symmetries.

Apply the zero-face normalization and the successive one-face corrections of §4 in **any** codimension, on raw cycle groups before dividing by degeneracies. The zero-face projections identify the degeneracy quotient with the intersection of kernels as before. Use flat pullback by multiplication of adjacent cube coordinates for $h_i$. This map is flat since $L[X,Y]$ is torsion-free over the principal ideal domain $L[XY]$, and the other coordinates give a base change. On each face it is a flat map to a target face. In the product slot it is either multiplication, an identity, or a map to a point with any unused variable free. Thus proper intersection is preserved. The two one-face restrictions at the multiplied coordinates give the original support with its multiplicity. For a zero-face restriction the result is the pullback of the old zero face with one unused variable. To check multiplicities take the generic point of each component, where the unused variable is invertible and multiplication is a change of coordinate. Other faces commute with flat pullback. Hence the same differential calculation as in §4 produces an equivalent representative $Z$ whose every face is literally zero.

Now pull back $Z$ by the map replacing old slot $i$ by the product of new slots $i,i+2$ with the other old coordinates in order, for $1\le i<n$. The same flatness and face calculation applies. The only surviving faces are the two one faces. Their signs agree and they give $Z$ and the transposition of $i,i+1$ in $Z$. Their sum is therefore a boundary. A permuted $Z$ still has zero faces, so iteration gives the sign action on these representatives. Averaging proves the assertion. Consequently projection to the alternating complex is a quasi-isomorphism, with inclusion as inverse on homology.

### 7.2. Factor filtration

Work over an algebraically closed field. Denote the direct sum of the alternating complexes of positive weights by $A$, using concatenation followed by alternation for the product. Equivalently take signed permutation coinvariants, isomorphic to the average by rational coefficients. The product is associative and graded commutative with sign $(-1)^{n_1n_2}$ from exchanging blocks of lengths $n_1,n_2$. The differential is a derivation by the ordered product formula. No comparison of this multiplication with a multiplication on $K$-groups is needed.

An integral nondegenerate support has a unique finest product partition. Indeed two product partitions refine simultaneously by taking the closures of projections to each block of the first partition and using the second product description to split that projection into the nonempty intersection blocks. All factors have positive codimension. Every symmetry therefore permutes whole finest blocks, possibly with internal permutations. The resulting signed basis is precisely the free graded-commutative basis on the unsplit supports up to signed permutations. An odd internal stabilizer kills a generator and exchanging two equal factors of odd degree kills their product. These are all sign losses, since after fixing an ordered representative of each factor orbit, every remaining stabilizer is generated by internal stabilizers and exchanges of equal blocks. Repeated even factors are allowed.

Let $F^k$ be the subcomplex spanned by terms with at least $k$ factors, and $Q=A/F^2$. The filtration is finite in each weight. There is an isomorphism of complexes
$$
          F^k/F^{k+1}=\operatorname{Sym}^{k}_{\rm graded}(Q).
$$
Indeed when differentiating a factor only its unsplit output contributes to this quotient. On homology the right side is the same construction on $H(Q)$ by Künneth and exactness of finite signed coinvariants. This deals with the overlaps without imposing the signs of permutations on just part of a cycle.

### 7.3. Strict degree induction after alternation

Assume (3). First $H_j(Q_b)=0$ for $2b\le j<N$, where the subscript $b$ denotes weight. Proceed by increasing $j$. For any $k\ge2$ in weight $b$ and total chain degree $j-1$, all factor degrees are below $j$ and the sum of their cohomological degrees is $2b-j+1\le1$. Some factor has nonpositive cohomological degree, so the inductive statement for $Q$ kills the tensor. The finite filtration gives $H_{j-1}(F^2_b)=0$. Use $H_j(A_b)=0$ by (3) and §7.1 in the exact homology sequence for $Q_b$. The induction starts since all factor degrees are positive.

The same counting for weight $q$ in degrees $N$ and $N-1$ gives $H_N(F^2_q)=H_{N-1}(F^2_q)=0$. Thus $H_N(A_q)\simeq H_N(Q_q)$. In weight $q+1$ and degrees $N+1,N$, every tensor with three or more factors has factor degrees below $N$ and cohomological sum at most two. Therefore $H_{N+1}(F^3_{q+1})=H_N(F^3_{q+1})=0$. In degree $N+1$ the two-factor quotient also vanishes on all weight pairs with both weights at least two, by the bound $N-1$ on factor degrees and cohomological sum $1-s$. This proves that the subcomplex spanned by at least three factors and by pairs of weights both at least two has zero homology there. The whole two-or-more-factor subcomplex has just the possible summand
$$
                  H_{N+1}(F^2_{q+1})
                     \simeq H_1(C_1)\otimes H_N(C_q).
$$
The two orders of (4) have been identified by the exchange sign.

For a proposed reduced rank witness, the closed error supported on discarded rows therefore becomes a boundary on applying alternation. By §7.1 and §1 this suffices for the original error. One may alternatively alternate **all** columns before projecting the rows. For the hypersurface assertion, in weight $m$ the interleaved products alternate into $F^m_m$, which is the graded symmetric power on the weight-one complex itself. Section 4 gives zero homology in degrees above $m$, without (3). The geometric replay in §6 uses the stronger requirement of equality on the entire ordered row space.
