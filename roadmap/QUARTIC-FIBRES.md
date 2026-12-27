# An edge homotopy for the two-fibre obstruction

27 December 2026 · Research proof for review · [Matrix presentation](MATRIX-LOOPS.md) · [Cubic calculation](LOW-COMMUTATORS.md) · [Replay](quartic_fibres.py)

Let $k=\overline{\mathbb Q}$ and let $E$ be the smooth projective curve $y^2=p(x)$ for a squarefree cubic $p$. Use the point $O$ at infinity, the involution $\iota(x,y)=(x,-y)$, $F=k(E)$ and $A=k[E-O]$. Use the rational edge complex $\mathcal K=\ker D$ of [MATRIX-LOOPS §2](MATRIX-LOOPS.md#2-two-sets-of-labels) with all simultaneous identifications, inversion signs and cell orientations.

**Theorem.** Take $e\in Z_1(\mathcal K)$. For every ordered pair contributing a hyperbolic single symbol, choose determinant-one lifts $g,h$. Suppose
$$
 \operatorname{tr}g,\ \operatorname{tr}h,\ \operatorname{tr}(gh)\in k[x],
 \qquad f=\operatorname{tr}(ghg^{-1}h^{-1})-2,\qquad -v_O(f)\le4.   \tag{1}
$$
Then the odd part $(e-\iota e)/2$ bounds in $\mathcal K$. After removing pairs with all single symbols zero, at most **80 squares per input edge** suffice. The primitive image of $e$ vanishes by [MATRIX-LOOPS §§4–5](MATRIX-LOOPS.md#5-the-edge-equation) and [elliptic inversion](VARIATION.md#1-a-family-of-cycles), with the rank-two comparison used there. There is no bound on the individual trace degrees. The two fibres may vary with the pair, coincide or meet branch points.

This covers the case in which both diagonal entries in the constant semisimple reduction of §1 are nonconstant. The proof of (1) does not cover every pair of commutator pole order four. Section 5 gives the precise remaining distinction.

## 1. Why the cubic argument stops and which pairs descend

On $y^2=x^3+17$ take
$$
  g=\operatorname{diag}(2,1/2),\qquad h=
    \begin{pmatrix}x&1\\ x(x-1)-1&x-1\end{pmatrix}.
$$
Then $\det h=1$, $\operatorname{tr}h=2x-1$ and $f=-9(x^2-x-1)/4$. The pole orders of $\operatorname{tr}h$ and $f$ are two and four. Thus $\operatorname{tr}h$ cannot be a polynomial in $f$. Both finite roots of $f$ have two distinct preimages. The new argument uses the two fibres of $x$ and does not require either trace to be a polynomial in $f$.

All retained pairs fixing a horizontal edge have nonzero $f\in A$ by [the commutator lemma](MATRIX-LOOPS.md#7-a-restriction-on-the-pairs-that-can-matter). We may suppose $f$ is nonconstant because a nonzero constant admits no edge. Even without the trace hypothesis in (1), the reversible generator changes of [LOW-COMMUTATORS §2](LOW-COMMUTATORS.md#2-descent-to-one-cubic-function) give a constant first trace. Indeed if all three traces are nonconstant with pole orders $2\le\alpha\le\beta\le\gamma$, then the product has order at least six. A unique largest term of order greater than four is impossible. Hence $\gamma=\alpha+\beta$ and the new trace has pole order at most $\max(4,2\beta)-\gamma=\beta-\alpha$ or is zero.

Under (1) every intermediate trace belongs to $k[x]$. The following forms give one common frame for the whole pair.

- If the constant is $\lambda+\lambda^{-1}$ with $\lambda\ne\pm1$, use the diagonal first matrix and normalize the upper right entry of the second to one. The diagonal entries $u,w$ solve two constant linear equations in the two remaining traces. The lower left entry is $uw-1=-f/(\lambda-\lambda^{-1})^2$.
- Otherwise change lift sign to make the constant two. The first matrix is nonscalar since $f\ne0$. Let $b,d$ be the other two traces and $z=d-b$, so $f=z^2\ne0$. Use
$$
        \begin{pmatrix}1&z\\0&1\end{pmatrix},\qquad
        \begin{pmatrix}0&-1\\1&b\end{pmatrix}.
$$
Indeed put the first in upper unipotent form, normalize the lower left entry of the second to one by diagonal conjugation, then make its upper left entry zero by an upper shear. The trace difference fixes the first upper entry.

Reverse the generator changes. This proves that each retained pair has a frame over $F$ with both matrices in $\mathrm{SL}_2(k[x])$. Choose one such representative per simultaneous projective conjugacy class. The involution fixes these representatives. Every projective centralizer element of the pair is fixed by $\iota$ too. Conjugation on the two lifts specifies two signs and the kernel of the signs is trivial projectively by [MATRIX-LOOPS §3](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). The involution does not change the signs.

## 2. A length budget on the horizontal trees

For each finite value $a$ of $x$ put $n_a=v_a(f)$ on the rational line. Then $\sum n_a\le2$. Consider a horizontal edge of the product of trees fixed by the pair. Use its midpoint in the moving tree and vertices elsewhere.

At an unramified fibre identify the two trees by $\iota$. Write $d_a$ for the distance between the two entries of this tuple. Both belong to the same fixed subtree because the matrices descend. Its diameter is at most $n_a$ by the commutator lemma. Thus $d_a\le n_a$, and $d_a\le n_a-1/2$ if the edge moves there. A nonzero $d_a$ means the tuple moves under $\iota$ in that fibre.

At a finite ramification value the standard vertex is fixed by the matrices and comes from the rational line. When $n_a=0$ it is the only fixed vertex. When $n_a=1$ the common fixed subtree is a path of length two, pulled back from a base edge. To see this, reduce the pair at $a$ on the base. The commutator difference has determinant $-f$. Its residual singularity gives a common eigenline. Indeed for a diagonal nonscalar first matrix the product of the off-diagonal entries of the second must vanish, and in Jordan form its lower left entry must vanish. The scalar case is immediate. The resulting base edge pulls back to two steps. At the middle vertex at least one residual action is nonscalar, since if both were scalar their matrix difference $gh-hg$ would be divisible by the square of a uniformizer, contrary to determinant valuation two. There are at most two invariant directions there and the diameter bound excludes extensions past the endpoints. This proves the assertion. If $n_a=2$ at a branch value, there is only one possible horizontal direction. Its graph is a subtree and has no edge cycles even modulo the finite centralizer by exact averaging. Discard this zero component.

Thus at branch values every used vertex is fixed by $\iota$. Call a vertex intermediate if it is the middle one. The other vertices are represented by lattices extended from the base. In the fixed frame, determinant valuation modulo two is zero on the latter and one on the intermediate vertex. Give each intermediate vertex cost one, each extended vertex cost zero and each moving branch edge cost $1/2$. Write these costs as $b_a$. For any edge under consideration
$$
        \sum_{\rm unramified}d_a+\sum_{\rm finite\ branch} b_a
             \le \sum n_a-\tfrac12\le\tfrac32 .                    \tag{2}
$$

## 3. Shared symbols force descent of the comparison

**Lemma.** Let two such edges carry hyperbolic symbols $s,s'$ in their chosen frames. Let $U\in\mathrm{PGL}_2(F)$ take the first edge to the second and $s$ to $s'$ or its inverse projectively. If at least one tuple moves under $\iota$, then $\iota U=U$ in $\mathrm{PGL}_2(F)$.

Take any matrix lift of $U$. Set
$$
 H=U^{-1}\iota U,\qquad a=\frac{(\operatorname{tr}H)^2}{\det H}\in k(x).
$$
Indeed $\iota H=H^{-1}$. Since both symbols descend, $H$ commutes with the first lift. Projective commutation is literal for this lift by its nonzero trace. Its centralizer algebra is a quadratic field by [MATRIX-LOOPS §3](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). Thus a nonscalar $H$ cannot have split characteristic polynomial over $F$.

**Poles.** At an unramified fibre the displacement by $H$ of either first entry is at most $d_a+d'_a$ in the notation of (2), where here the subscript denotes the fibre. This follows by going first from that entry to its involuted partner and then applying $U^{-1}$ to the analogous path in the second tuple. A pole order of the trace invariant is at most any displacement. For a vertex this follows by scaling the matrix to integral elementary divisors $0,l$ and bounding the trace. For a midpoint, a pole gives two eigenvalues of distinct valuations by simple-root lifting, with difference of valuations equal to the pole order. The action translates its apartment by that length and projection to the apartment does not increase distance. There is no pole at infinity. The first symbol is hyperbolic there, with an eigenbasis over the completion of $k(x)$, since its trace has a pole there. In eigenbases over this completion $U$ is monomial. Corresponding entries of $U$ and $\iota U$ have equal valuations, so the two eigenvalues of $H$ are units.

**Finite branch values.** Use corresponding endpoints if the edge moves at a branch value. There is no pole because $H$ fixes the first vertex. If both vertices are extended from the base, $a=4$ on reduction. In extended bases the comparing matrix is a scalar times an integral invertible matrix. The involution is trivial on residues, so $H$ reduces projectively to a scalar. When the edge itself is at this branch value choose the first extended endpoint and the corresponding second endpoint.

Let $B$ be the set of branch values where the chosen vertices are not both extended. Each costs at least one across the two budgets. At an active branch edge both budgets pay $1/2$, whether or not a loss occurs. Since at least one tuple moves, $|B|\le2$ by (2). The pole degree of $a$ on the rational line is at most $3-|B|$, and $a-4$ vanishes at the other $3-|B|$ finite branch values.

**Equality is impossible for a nonconstant function.** Otherwise every inequality just used is an equality. The zeros of $a-4$ are exactly those branch values and are simple. At each lost value exactly one chosen vertex is intermediate. Indeed two intermediate vertices would waste one full unit, and at an active branch edge we chose an extended first endpoint. The determinant valuation of $U$ is odd there. The identity
$$
 a=\frac{\operatorname{tr}(\operatorname{adj}(U)\,\iota U)^2}
          {\det U\,\iota(\det U)}
$$
shows that the valuation of $a$ on the base is odd there. The trace in the numerator before squaring is invariant by symmetry of the two-by-two determinant polarization. The denominator is a norm, with base valuation equal to the upstairs valuation of $\det U$ at a ramified place.

At any other finite zero of $a$, away from branch values, equality in the pole budget implies $d_a+d'_a=0$. Hence $H$ fixes a vertex there and the valuation of $a$ is even by the trace formula in an integral invertible representative. At a pole the valuation of $a(a-4)$ is even. Consequently the finite odd valuations of $a(a-4)$ are precisely the three roots of $p$. Over the algebraically closed constants, $a(a-4)/p$ is a square in $k(x)$ by factoring numerator and denominator. Thus $a(a-4)$ is a square in $F$. This splits the characteristic polynomial of $H$, since its discriminant is $(\operatorname{tr}H)^2(a-4)/a$ for nonconstant $a$. This is a contradiction.

So $a$ is constant, and an unlost finite branch value gives $a=4$. The centralizer is a field, so repeated eigenvalues force $H$ scalar. This proves the lemma.

## 4. A simultaneous square formula

Fix an order on the finitely many moving places, including their partners. Use the same order on every tuple. For a product vertex $v$ let $h_0(v)$ be the path from $v$ to $\iota v$ following the unique tree paths one coordinate at a time in this order. For an oriented edge $l:v\to w$ form the one-cycle
$$
                   Z(l)=\iota l-l-h_0(w)+h_0(v).
$$
For either endpoint $u$ contract this cycle to $u$ in the product of trees. Write $K_u Z$ for the resulting square chain with boundary $Z$. Concretely, in the chosen order replace one coordinate at a time by $u_i$. On the current cycle take the product of the oriented path **from** $u_i$ to the old coordinate with each edge in a different factor, placing the path first. An edge in the contracting direction contributes zero. The prism identity gives the current cycle minus the collapsed one, so the boundaries telescope. Set
$$
              h_1(l)=\tfrac12(K_v Z(l)+K_w Z(l)).
$$
The average respects edge reversal. Both paths and squares remain in the common fixed product by convexity and descent of the matrices. Each path has length at most four by the summed diameter bound. The cycle costs at most ten edges. In each contraction a given edge contributes at most four squares in total, again by the sum of diameters. Thus $h_1(l)$ costs at most eighty squares.

Keep the pair attached throughout. The formula is natural for linear changes of frame commuting projectively with $\iota$, including the pair centralizers of §1. Consequently $\partial e=0$ in pair chains gives
$$
                      \partial h_1(e)=\iota e-e.
$$
Now expand **all** single-symbol terms of $De$. The formula for a given edge is independent of the pair carrying it. For each comparison of moving edges the lemma gives precisely the equivariance needed, including a change to the inverse symbol and an orientation reversal. If both tuples are fixed, both corrections are zero. This also handles a symbol identified with its negative. Hence every relation making $De=0$ is respected in square degree, and $D h_1(e)=0$. Taking $-h_1(e)/2$ proves the theorem. The action of $\iota$ on the primitive target is minus one by transfer to the rational quotient. The even part therefore contributes zero to that target. We do not claim an even square filling.

A component with no hyperbolic label can instead be removed in $\mathcal K$ by [the pair contraction](LOW-COMMUTATORS.md#1-filling-pairs-and-keeping-the-residual). For explicitly presented cycles one can find the chosen frames by the reversible reductions in §1. If edge identifications are supplied only in the quotient, enumerate algebraic matrix witnesses for the finitely many signed cancellations as in [LOW-COMMUTATORS §6](LOW-COMMUTATORS.md#6-termination-and-checks). The construction uses the finite paths on those representatives and requires no search over larger pole orders.

## 5. Scope and reproducibility

At order four, if $u,w$ in the semisimple reduction are both nonconstant, each has pole order two. On the elliptic curve such functions are affine in $x$ by Riemann–Roch. Thus all three original traces are polynomials in $x$ by reversing the words. This resolves the obstruction of §1, even for multiple roots, shared rows and arbitrarily long words. If one diagonal entry is constant, the other can contain $y$. In the unipotent reduction the trace difference has order two but the second trace can contain $y$ as well. The [quartic lattice proof](QUARTIC-LATTICES.md#6-what-this-resolves) treats the remaining semisimple case and shows how to combine the two at order four. [Mixed quartics](MIXED-QUARTICS.md) supplies the compatibility for the remaining mixtures through order four. The argument does not assume that one can discard arbitrary pairs from a mixed cycle.

Run the exact controls with

~~~sh
python3 -IB roadmap/quartic_fibres.py --engine ../Riemann-Encabulator-2
~~~

The word test takes the trace degree to 13 with $f$ unchanged, by finite differences and the word-length bound. Across the six interval shapes of §2 and every coordinate order the replay checks 946 edge formulas. The largest combined support tested is 14. The branch accounting includes 16 equality cases in the aggregate budget test. Encabulator B9 checks the ordinary square images. B10 glues the transported square rows on 24 nonzero edge corrections, including orientation reversal, translation and the symbol sign. There are 28 uncancelled rows before gluing, zero afterwards, and the changed coefficient is rejected. These are finite coordinate controls. The proof of descent is §3.
