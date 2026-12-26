# Ordinary orbit chains that select a primitive Adams weight

26 December 2026 · Research proof for review · [First failure](FIRST-ORBIT.md) · [One missing type](OPPOSITE-PANELS.md) · [Chains and slopes](LATTICE-INTERVALS.md)

Use rational homology of discrete groups. Write $k$ for an algebraically closed field, $(C,O)$ for a smooth connected projective pointed curve, $A=k[C-O]$, $F=k(C)$ and $G_s=\mathrm{GL}_s(A)$. Use the building $X_s$, ordinary quotient $Y_s$ and orbit map $e_s$ of [FIRST-ORBIT §3](FIRST-ORBIT.md#3-sharp-size-and-stabilization).

**Results.** One can run the universal test on **every** group cycle of degree $n$ at size $n+1$, without a primitive or Adams witness. We give one fixed linear combination of geometric chain maps per $(n,q)$. For an elliptic curve over $\overline{\mathbb Q}$ in degree four, just two sign projections suffice at size five. The proposed exterior-square test in size ten then has exactly six times the standard stabilized orbit class. Producing the opposite sign by a separate geometric argument would prove vanishing. The coefficient calculation alone does not produce that sign.

## 1. Removing products before testing a weight

Take $n\ge4$, $s=n+1$, $N=ns$. In stable rational homology identify the primitives with positive $K$-groups by Hurewicz, and use the free graded commutative algebra structure for the direct-sum product as in [track C](trackC.md). Let $x\in H_n(G_s)$ be arbitrary and $p(x)\in K_n(A)$ its stable primitive component. For $1\le l\le n$ put
$$
 d_l(g)=g^{\oplus l}\oplus I_{N-ls},\qquad
 b_l=(-1)^{l-1}\binom nl/l .
$$
Then $\sum b_l(d_l)_*x$ in $H_n(G_N)$ is exactly the Hurewicz image of $p(x)$ under stability. In fact stable $l$-fold direct sum is the diagonal followed by addition. It multiplies a primitive by $l$ and a product of $t$ primitives by $l^t$ since addition is homotopy commutative. No product in degree $n$ has length above $n$. The alternating binomial sum gives $\sum b_l l^t=[t=1]$ for $1\le t\le n$, by the $n$th finite difference of $l^{t-1}$. Stability here and below is [the determinant extension argument](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) used in FIRST-ORBIT.

For a fixed source rank $R$, let $L_m$ be the representation taking the $m$th exterior power, followed by padding with a trivial summand to a common target of size at least $n+2$. Suppose $y\in H_n(G_R)$ stabilizes to a primitive $u$. Its image by $L_m$, after stabilization, is primitive and is represented in $K_n(A)$ by
$$
 \sum_{j=1}^m \binom R{m-j}\lambda^j(u).
 \tag{1}
$$
This holds even when $y$ is specified only at an unstable rank. Here are the comparison details.

Use [Weibel IV, Proposition 5.3, Example 5.3.1, (5.3.2) and Corollary 5.5.1, pp. 48–49](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=48). The maps on the plus construction denoted by $\lambda^j$ restrict on $B\mathrm{GL}_R$ to the maps induced by the virtual representations $\lambda^j(V-R)$, where $V$ is the standard representation. In the representation ring use $\lambda_t(V)=(1+t)^R\lambda_t(V-R)$. Taking coefficient $m$ and dropping the constant gives the restriction of the sum of maps in (1), with addition in the target infinite loop space. Thus the representation map to the stable plus construction factors up to homotopy through stabilization. On a rational Hurewicz primitive a based map acts by its map on homotopy, and a sum of maps acts by the sum. This proves (1) without treating an exterior power as an additive functor on direct sums. In positive $K$-degree, $\lambda^j=(-1)^{j-1}\psi^j/j$.

On weight $w$ the multiplier in (1) is therefore
$$
 C(R)_{w,m}=\sum_{j=1}^m (-1)^{j-1}\binom R{m-j} j^{w-1}.
 \tag{2}
$$
For $R\ge s$, take rows and columns $1,\ldots,s$. This is a Vandermonde matrix on $1,\ldots,s$ times an upper triangular matrix with diagonal $(-1)^{j-1}$. In particular
$$
 \det C(R)=(-1)^{s(s-1)/2}\prod_{1\le i<j\le s}(j-i).
$$

For clarity, $K_n(A)$ has only weights $1,\ldots,n+1$. Localization expresses it as an extension of a subgroup of the field group by an image of the groups at the closed points with the codimension-one shift. Use the rational Adams decomposition on smooth schemes and the field weight range as in [DIAGONAL §1](DIAGONAL.md#1-lifting-a-field-class) and [Weibel IV, §5, Theorem 5.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=51). Including $n+1$ avoids dropping the support contribution. No lower-weight hypothesis is needed here.

## 2. A test on all inputs

Set $M=\max(n+2,\binom N1,\ldots,\binom Ns)$ and pad all $L_m$ from rank $N$ to rank $M$. For $2\le q\le n/2$ let $a=C(N)^{-1}\mathbf e_q$ with $\mathbf e_q$ the $q$th coordinate vector. On cellular orbit chains put
$$
 \mathcal T_{n,q}=\sum_{l=1}^n\sum_{m=1}^s b_l a_m (L_m d_l)_\# .
 \tag{3}
$$
Use the [lattice interval construction](LATTICE-INTERVALS.md#2-the-representation-maps) for each summand. In particular these are maps from the same input complex to the same output complex. On homology
$$
             \mathcal T_{n,q}e_s(x)=e_M\big(p(x)^{(q)}\big).
 \tag{4}
$$
Indeed, the sum in $l$ at rank $N$ has already removed all products before applying (1). The inverse matrix selects precisely the indicated weight. On the right we use the inverse stability isomorphism in rank $M$.

**Universal test.** For the fields and curves of [FIRST-ORBIT §4](FIRST-ORBIT.md#4-a-universal-test), require (3) to bound on the orbit of every $n$-cycle of $G_{n+1}$, for every $n\ge2q\ge4$. This is equivalent to rational Beilinson–Soulé vanishing for all fields.

Indeed, full vanishing implies the lower-weight hypothesis there, so localization identifies $K_n^{(q)}(A)$ with the zero field group. Conversely take the first failure in a fixed characteristic, minimizing weight, then fixing the failing degree, then minimizing transcendence degree. The reduction in FIRST-ORBIT gives such a curve with a nonconstant class in $K_n^{(q)}(A)$ and the lower-weight hypothesis. Lift its Hurewicz image at size $n+1$. By [the detection lemma](FIRST-ORBIT.md#2-a-detection-lemma-for-actions) the right side of (4) is nonzero, since the finite-dimensional stabilizer condition holds also at size $M$. This contradicts the test.

The input still has to be realized by group homology. We have no surjectivity assertion for $e_s$. One can equivalently ask for the [cofinal upper bound at size $M$](LATTICE-INTERVALS.md#4-cofinal-estimates-in-arbitrary-stable-size). The rank here can be very large. The original size $n+2$ remains useful for a known primitive of pure weight.

## 3. Elliptic curves and double covers

Take $k=\overline{\mathbb Q}$ and let $C$ be a double cover of the projective line with $O$ over a branch point. The elliptic case uses the quotient by inversion. Choose the coordinate $t$ with that branch point at infinity. Let $\iota$ be the covering involution and let $d$ be matrix inverse transpose. Both act on orbit chains, by acting on the field or taking dual lattices with the induced orientation. Set
$$
                       P=(1-\iota)(1+d)/4.
$$

**Claim.** For **every** $x\in H_4(G_5)$ the following identities hold with $u=p(x)^{(2)}$ and $j$ the ordinary block inclusions of the required sizes.
$$
\begin{aligned}
 e_r(j_*P x)&=e_r(u) && (r\ge6),\\
 e_{10}\big((\textstyle\bigwedge^2)_*P x\big)&=3 e_{10}(u),\\
 e_{10}\big(((\textstyle\bigwedge^2)_*+3j_*)P x\big)&=6 e_{10}(u).
\end{aligned}                                                     \tag{5}
$$
In fact the image in the first line is canonically isomorphic to $K_4^{(2)}(F)$. Thus it suffices to fill the projected stabilization of every group cycle, even before extracting primitives. The rest of the proof also constructs, **at size five**, a replacement with unchanged orbit cycle stabilizing to a pure primitive.

**Field weights.** The groups $K_2(k)$ and $K_4(k)$ vanish by [Borel and continuity](SWAP.md#1-two-facts-about-the-coefficients). Consequently localization injects $K_j(A)$ into $K_j(F)$ for $j=2,4$. The ring $A$ is finite free over $k[t]$ since it is finite torsion-free there. Transfer from $A$ lands in $K_j(k[t])=K_j(k)=0$ in these degrees. Generic pullback of that transfer gives $1+\iota$. Hence both groups are odd, including all of $K_2(A)$.

Matrix duality acts by $(-1)^w$ on field weight $w$, and top weight is Milnor theory by [KRS, §9.6.1 and Lemma 9.5, p. 99](https://arxiv.org/pdf/2606.23863#page=99). Here the fourth Milnor group is zero rationally. Indeed $K_2^M(k)=0$ rationally, so the same holds for $K_3^M(k)$. By [affine-line localization, Weibel V, §6.7.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=43) in weight three, $K_3^M(k(t))=0$ rationally, since all finite residues lie in copies of $K_2^M(k)$. Write $L=k(t)$. In a Milnor symbol over $F$, two entries $a,b$ outside $L$ have $b=u+va$ with $u,v\in L$ and $v\ne0$. For $u=0$ use alternation over the rationals. Otherwise expand the Steinberg relation
$$
                  \{-va/u,\ b/u\}=0 .
$$
It replaces the pair by terms with at least one entry from $L$. Repetition leaves at least three entries in $L$ in a symbol of length four. This proves the assertion. Thus $P$ on the stable primitive component gives exactly $u$. Weight-two localization is an isomorphism by [FIRST-ORBIT §3](FIRST-ORBIT.md#3-sharp-size-and-stabilization).

**Products.** In stable degree four, products not involving degree one are products of two degree-two primitives. They are even under $\iota$, so $P$ removes them. All remaining decomposables lie in the span of $H_1*H_3$ for the direct-sum product. This span is preserved by both involutions.

We give the rank-five lift detail because products containing a determinant-one class could otherwise survive a determinant-only check. Stable $H_1=K_1(A)$ is generated by scalars on invertible modules by [the localization and ideal resolution in ORBIT §2](ORBIT.md#2-decompositions-of-a-lattice-chain). For any such line $D$ write
$$
                   A^5\simeq D\oplus B^{\oplus4}
$$
with $B$ invertible. Indeed $\operatorname{Pic}(A)$ identifies with the degree-zero Picard group of $C$ by the rational puncture, and is divisible since multiplication on the Jacobian is surjective on algebraically closed points. Take a fourth root of $D^{-1}$ and use the Dedekind classification. The image of $H_3(\mathrm{GL}_4(A))$ acting on $B^{\oplus4}$ surjects onto stable $H_3$. In the free case this is stability. Tensoring by $B$ induces an equivalence on the category of projectives with inverse tensoring by $B^{-1}$. On group completion it is an additive equivalence, so it remains one on identifying the rank components with the identity component by translation. The homology map in question is precisely that equivalence applied to the free case, since padding the projective summand by its fixed complement adds a constant object. The same group completion description identifies the block product with the Pontryagin product.

We can therefore lift any such product by the cross product on
$k^\times\times\mathrm{GL}_4(A)$ acting on the two displayed summands. Its orbit vanishes already in size five. At $O$ choose frames for the lines. The group acts on $X_4$ through the second factor and maps equivariantly into $X_5$ by adjoining the fixed first line using normalized lattice representatives. The determinant valuations are zero and the scalar is a local unit. Thus the orbit projection factors through a quotient of dimension three. Its exterior-square orbit in size ten also vanishes, by composing with the representation chain map. This argument uses no nullity assumption on $SK_1$.

Subtract these product lifts from $P x$, obtaining $y$ with the same $e_5$ and stable image $u$. If desired project the lifts by $P$ again. Since $Y_5$ has dimension four, equality of top homology classes is literal equality of cellular four-cycles. Apply (1) with $R=5$ and $m=2$, giving $5u-\psi^2(u)/2=3u$. This proves (5). The first line is onto the stated primitive image by stability and injective on the primitives by [FIRST-ORBIT §2](FIRST-ORBIT.md#2-a-detection-lemma-for-actions), since $K_4(k)=0$. This also explains why the [unbounded square](SQUARE.md) is excluded.

**Consequence for the proposed cancellation.** The unconditional geometric comparison gives a **plus** three. An independent proof that the same exterior-square orbit is **minus** three times the standard orbit on the projected inputs would suffice. Imposing that sign on the coefficient table would assume the desired vanishing. The [opposite-panel calculation](OPPOSITE-PANELS.md) lets one work in rank six instead.

## 4. Replay

From the repository root run

    .venv/bin/python -B roadmap/exterior_maps.py --engine

The [script](exterior_maps.py) checks (2) over the rationals for $n=4,\ldots,12$, at ranks $n+1$ and $n(n+1)$, with determinant, inverse and direct-sum checks. Encabulator replays both full ranks $n+1$ for each degree. For $(n,R)=(4,5)$ the first two columns on weights two and four are $(1,3)$ and $(1,-3)$ as rows. The kernel of the second row is generated by $(3,1)$, with checked gap zero and value six on the first row. The script also checks [four finite chain maps](LATTICE-INTERVALS.md#2-the-representation-maps). It does not check the comparison to $K$-theory or fill general orbit cycles.
