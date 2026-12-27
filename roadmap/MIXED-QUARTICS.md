# Arbitrary elliptic mixtures through commutator pole order four

27 December 2026 · Research proof for review · [Matrix presentation](MATRIX-LOOPS.md) · [Two fibres](QUARTIC-FIBRES.md) · [Quartic lattices](QUARTIC-LATTICES.md) · [Replay](mixed_quartics.py)

Let $E:y^2=p(x)$ be a smooth elliptic curve over $k=\overline{\mathbb Q}$ in cubic form, $O$ its origin at infinity, $\iota$ its inversion, $F=k(E)$ and $A=k[E-O]$. Use the rational horizontal complexes of [MATRIX-LOOPS §§1–3](MATRIX-LOOPS.md#2-two-sets-of-labels). In particular $D(g,h)=[g]+[h]-[gh]$, inversion of a single symbol costs a minus sign, and $\mathcal K=\ker D$. The chain groups already impose simultaneous projective conjugacy and the orientation signs.

**Theorem.** Take any finite $e\in Z_1(\mathcal K)$. On each contributing ordered pair with a hyperbolic single symbol use determinant-one lifts and suppose
$$
          f=\operatorname{tr}(ghg^{-1}h^{-1})-2,\qquad -v_O(f)\le4. \tag{1}
$$
Then $(e-\iota e)/2$ bounds in $\mathcal K$. In particular the primitive image of $e$ is zero under [the rank-two comparison](MATRIX-LOOPS.md#5-the-edge-equation) and [elliptic inversion](VARIATION.md#1-a-family-of-cycles). There is no separate bound on the three trace degrees. The hypothesis applies to the **input**. The correcting pairs may have larger commutators.

The proof treats the shared rows, including those between unipotent reductions and semisimple ones. The first step also gives a separation estimate in arbitrary pole order. There is no proof here that all classes have representatives satisfying (1).

## 1. Comparing inverse-conjugators at an edge

Write $S$ for the lift of a shared single symbol, $T=\operatorname{tr} S$ and $N=-v_O(T)>0$. Align the decorated edges by the given projective comparison. Both copies of the symbol are now $S$ up to sign and inversion. For each pair use
$$
               J=gh-hg \quad\text{or}\quad g(gh-hg)
$$
according as the single term comes from a generator or the product. Then $\det J=-f$ and $JSJ^{-1}=S^{-1}$ by [the commutator calculation](LOW-COMMUTATORS.md#1-filling-pairs-and-keeping-the-residual). This is a linear identity even with the two lift signs. The projective action preserves the common fixed product.

At a horizontal vertex of the common edge, in each local lattice basis, the pair matrices are integral invertible by determinant one. Let $h_S$ be the minimum valuation of the entries of $S-TI/2$ in that basis. It is finite and nonnegative. Every entry of $J$ is divisible by the uniformizer to this power. Indeed if a generator is scalar modulo this power, the two generators commute modulo it. The same holds if their product is scalar. At the moving place both generators are triangular on reduction in a basis adapted to the edge. Thus $J$ is **strictly** triangular there, with the same triangular direction for both pairs.

For any commuting matrix $M$ write $M=aI+bS$ over $F$. This uses the nonscalar two-by-two commutant. If all entries have valuation at least $l$ locally then
$$
                            v(b)\ge l-h_S,                           \tag{2}
$$
by taking the traceless part. At $O$, suppose $v_O(\det M)=-d$. Replace $M$ by $MS^j$ with $j$ integral. The two eigenvalues of $S$ have valuations $\pm N$, so we may make the valuations of the two eigenvalues of $M$ differ by at most $N$. Their sum of valuations is $-d$. Taking eigenvalue differences in the common eigenbasis gives
$$
                  v_O(b)\ge \left\lceil (N-d)/2\right\rceil.        \tag{3}
$$
Multiplying by that power preserves every finite-place entry bound above, since $S$ is integral invertible in all the indicated lattices. It also leaves the action on the fixed product of $S$ unchanged.

**Separation estimate.** Suppose two pairs have orders $d_1,d_2$ and share an edge. Take $M=J_1J_2$ and $d=d_1+d_2$. By (2) its normalized coefficient $b$ is regular away from $O$ and vanishes at the moving place. Indeed the product has entry valuation at least $2h_S$ and at least one there by strict triangularity. If $N\ge d_1+d_2-1$, (3) forces $b=0$. Hence $f_1 f_2$ is a square in $F$ and $J_1J_2$ fixes the product for $S$. This estimate used no quartic hypothesis. The [pair reflection formula](HIGH-TRACES.md) improves the threshold by two and removes these comparisons from the residual.

## 2. Sorting the input without assuming separation

First remove pairs without hyperbolic symbols by [pair acyclicity](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). For all other pairs $f$ is nonzero and regular off $O$, and a moving place must be a zero of $f$. An individual pair component of $e$ is a cycle in pair chains since the boundary preserves the ordered pair. Fill each with squares there. Write $q$ for their sum. Then
$$
               \partial q=e,\qquad \partial Dq=0 .
$$
For each subcollection use the same subscripts on $e$ and $q$. A pair with fewer than two distinct zeros has no square. At order two the only other possibility is two simple zeros, and each single projection of its square vanishes by [the reversal sign](LOW-COMMUTATORS.md#1-filling-pairs-and-keeping-the-residual). Set these parts aside as already filled in $\mathcal K$. There is no function of order one.

The remaining cases are as follows. Here an even trace means membership in $k[x]$.

| Collection | Condition | Single traces |
|---|---|---|
| $C$ | Order three | Polynomials in $f$ |
| $R$ | Order four with $f$ not even | Polynomials in $f$, non-even whenever nonconstant |
| $B$ | Order four with $f$ even but not a square | Even |
| $A_0,A_1$ | Order four with $f$ a square | All three traces even for $A_0$, at least one non-even for $A_1$ |

For order three use [cubic descent](LOW-COMMUTATORS.md#2-descent-to-one-cubic-function). For order four use [constant-trace reduction](QUARTIC-FIBRES.md#1-why-the-cubic-argument-stops-and-which-pairs-descend). In the semisimple case a constant diagonal factor gives the polynomial description and two nonconstant factors give even traces. For $R$ use also [the divided difference](QUARTIC-LATTICES.md#6-what-this-resolves). The unipotent case gives a square. A square of order four has the form $z^2$ with $z$ affine linear in $x$. We may take its zeros to be a distinct pair $P,Q=\iota P$ after the earlier discards. Each such pair has common fixed product of dimension at most two.

**Trace restriction for $A_1$.** The stopped generators have the form
$$
       U_z=\begin{pmatrix}1&z\\0&1\end{pmatrix},\qquad
       H=\begin{pmatrix}0&-1\\1&b_0\end{pmatrix}.
$$
Here $b_0$ is non-even, of order $l\ge3$, and the nonconstant traces $b_0,b_0+z$ have that same order. Undo the descent. Each reverse replacement introduces a trace of order the sum of the two retained positive orders, by the strict leading-order descent. Thus every single symbol of order at most four comes from one of $H,U_z H$ up to signs, inversion and conjugation by a word in the subgroup. Indeed the permutations of the three trace slots use exchange and $(g,h)\mapsto(g,(gh)^{-1})$, and a replacement inverts a generator. The unchanged slots have precisely these equivalences. The new slots have order at least $2l$. In particular **an even hyperbolic trace in $A_1$ has order at least six**.

**First separation.** $C$ cannot share an edge with $R$ or $B$. For $R$ the common positive trace order is a multiple of twelve. For $B$ it is divisible by three and even, hence at least six. Apply §1 since $d_1+d_2=7$ and the product cannot be a square by its odd pole order. Also $R$ cannot share with $B$ by evenness.

## 3. Comparing a square commutator to a nonsquare

Suppose an edge in a square pair of §2, moving at $P$, is matched to an edge with nonsquare commutator function $t$ of order $d=3$ or $4$. Put $I=J_{\rm square}/z$, so $\det I=-1$. Take
$$
                            M=I J_{\rm other}.
$$
Its determinant is $t$. At $P$ the unscaled product is divisible by the uniformizer and has entry valuation at least $2h_S$, so after division by $z$ inequality (2) gives $v_P(b)\ge0$. At $Q$ the same argument without the edge gives $v_Q(b)\ge-1$. There are no other possible finite poles.

For $N\ge d$, (3) therefore makes $b$ a global section of $\mathcal O(Q)$ and hence constant. It cannot be zero since $t$ is nonsquare. In particular **$N>d$ is impossible**. For $N=d$ the normalized matrix is integral at $Q$ in the common lattice. Indeed $a$ is integral too, by $a^2+abT+b^2=t$ with integral coefficients. If $t(Q)\ne0$, both $M$ and $J_{\rm other}$ are invertible integral there. It follows that $I$ fixes the chosen vertex at $Q$.

In any comparison with $C$ or $R$ we have $N\ge d$ by the polynomial description. The other zero $Q$ cannot be a zero of $t$. In fact $t$ lies in the span of $1,x,y,x^2$ with nonzero $y$ coefficient, by the order and the definition of these collections. The two values at $P,Q$ differ. Thus the shared trace is affine linear in $t$, has order three or four, and is non-even. Only $A_1$ can contribute it on the square side. The same comparison excludes **every** sharing of square and nonsquare pairs on traces of order greater than four.

## 4. A shared edge has a unique surviving end

Fix $P,Q$, a non-even trace of order $N=3$ or $4$ up to sign and the single symbol up to conjugation and inversion. Consider the signed edge rows from this square fibre that also occur for $C$ or $R$. We prove that the boundary is injective on their span. We consider only rows nonzero after all sign identifications.

**The two ends.** In the stopped frame for $A_1$ the standard vertex $V_0$ at $P$ is fixed. Since $z$ has a simple zero, the common neighbors correspond exactly to eigenlines of the reduction of $H$. None is the first coordinate line. At each such neighbor the reduction of $U_z$ is nontrivial unipotent. Indeed in a basis starting with the chosen eigenvector, the lower left entry of $U_z-1$ has order one and becomes a unit on passing to the neighbor. Its only invariant direction is back to $V_0$. Thus every common edge is incident to $V_0$. The same description holds at $Q$.

The matrix $I$ fixes $V_0$. Indeed all original words reduce to powers of the same matrix at $V_0$, so $gh-hg$ is divisible by $z$ there and division gives unit determinant. At places outside $P,Q,O$, $I$ fixes the prescribed vertices by integrality. At $Q$ it fixes the passive vertex by §3. Hence the end with entry $V_0$ is zero in signed vertex chains because $I$ inverts the symbol. If $I$ fixed the other end $V$ too, the edge itself would be zero by the same sign. So $I$ moves $V$ by two steps through $V_0$ in this one direction.

In particular there are two neighbors. The reduction of $H$ has distinct eigenvalues. By the trace restriction of §2 the same is true of $S$ at $V_0$, since the two possible stopped matrices agree on reduction and the subgroup fixes $V_0$. Consequently the edge and its image lie on the split eigen-apartment at $P$. The unit eigenvalues are distinct on reduction and their integral projectors split any invariant lattice there. At $V$ the depth $h_S$ is zero at **every** finite place away from $O$. At $P$ this follows from distinct eigenvalues, at $Q$ from the other pair with $t(Q)\ne0$, and elsewhere from $z$ being a unit.

**A commuting matrix with two units of pole allowance.** Work in the lattices at this tuple $V$. Let $M$ commute with $S$, with nonzero constant determinant, integral away from $O$ except for entry poles bounded by $2P$, $2Q$ or $P+Q$. We claim that $M$ acts trivially on the fixed product of $S$. Normalize its determinant to one by a constant scalar and use (3) with $d=0$. Now $v_O(b)\ge2$. For $2P$ or $2Q$, (2) forces $b=0$, since a function with divisor $2O-2P$ or $2O-2Q$ would give a double zero of an affine linear function of $x$ at a nonbranch point.

For $P+Q$, suppose $b\ne0$. Let the normalized eigenvalue orders of $M$ be $n,-n$ with $0\le n\le\lfloor N/2\rfloor$. Then $v_O(b)\ge N-n$ so $n\ge1$. Choose $S_*=S$ or $S^{-1}$ so $MS_*$ has eigenvalue orders $\pm(N-n)$. Use the basis $1,S_*$ for both matrices, renaming the original coefficient $b$ if necessary. Its sign alone can change. The coefficient $b'$ for $MS_*$ vanishes to order at least $n$ at $O$ and has the same finite pole allowance. Both coefficients belong to
$$
          H^0(\mathcal O(P+Q-O))=k\cdot (x-x(P))^{-1},
$$
by degree one and the divisor of $x-x(P)$. Thus $b'=\lambda b$ and $b'=a+bT$ by Cayley–Hamilton. The determinant gives
$$
                      1=(1-\lambda T+\lambda^2)b^2 .
$$
Here $\lambda=0$ contradicts the zero of $b$ at $O$ and otherwise $T$ is even, also impossible. So $b=0$ in every case. Undoing the normalization leaves a scalar times a power of $S$, proving the claim.

**The other end survives.** If an inverse-conjugator $K$ fixed the whole vertex tuple $V$, take any lift and form
$$
                         M=(KI)^2/\det(KI).
$$
It commutes with $S$ and has determinant one. Locally rescale $K$ into the invertible integral group at every horizontal vertex. This does not change $M$. The matrix $I$ is invertible integral except at $P$, where it has at most a simple entry pole by its formula. Thus $M$ has allowance $2P$. The claim says it fixes $V$. But on the eigen-apartment at $P$, $K$ and $I$ are reflections since they interchange the two eigenlines. Their product translates by two steps, as $K$ fixes $V$ and $I$ moves it by two. Its square cannot fix $V$. This excludes the only possible negative stabilizer of that signed vertex.

**Uniqueness there.** If another shared edge in this fibre has the same surviving end in the quotient, align that end and the symbols, allowing inversion. For its normalized inverse-conjugator $I'$ take $M=I'I$. The only possible poles are at the moving places of the two edges, each contributing at most one because the inverse-conjugators fix the other entries with constant unit determinant. Apply the claim. It gives $IV=(I')^{-1}V=I'V$ since an inverse-conjugator squares to a scalar (in an eigenbasis it is antidiagonal). The first edge on the unique two-step tree path from $V$ to that tuple is therefore the same for both. The rows agree up to sign. This proves injectivity, since each nonzero row has precisely one surviving end and no two distinct rows use it.

## 5. Assembling the fillings

At a non-even symbol shared by a square pair and $C$ or $R$, take the entire square-pair contribution to $De$ for that symbol in a fixed fibre $P,Q$. This is a cycle since it is the image of a sum of pair cycles. Its only possible nonzero rows are shared rows. Indeed different square fibres move at disjoint places, $B$ has even traces, and the total $De$ is zero. Section 4 kills this cycle. This reasoning is on the signed **edge** rows. It does not presume individual square fillings respect those rows.

By §§2–4 both $De_C$ and $De_R$ now vanish separately. Apply [the cubic theorem](LOW-COMMUTATORS.md) to $e_C$ and [the quartic lattice theorem](QUARTIC-LATTICES.md) to $e_R$. These give actual square fillings in $\mathcal K$. Take their odd parts. The remaining cycle is $e_B+e_{A_0}+e_{A_1}$.

Use the homotopy $h$ of [QUARTIC-FIBRES §4](QUARTIC-FIBRES.md#4-a-simultaneous-square-formula) on the even-trace pairs $B,A_0$. At the level of pair cycles $\partial h(e_i)=\iota e_i-e_i$. Its compatibility with the single rows applies separately at any symbol where the included edge equations cancel. This follows directly by applying the comparison to all occurrences of that symbol, including any negative stabilizers. On $A_0$ there is also the identity
$$
                      h(e_{A_0})=\iota q_{A_0}-q_{A_0}.              \tag{4}
$$
Indeed their boundaries agree and the relevant pair products have dimension at most two and zero second homology. We claim the following chain lies in $\ker D$:
$$
           h(e_B)+h(e_{A_0})+\iota q_{A_1}-q_{A_1}.                \tag{5}
$$

- **Traces of order at most four.** $A_1$ contributes only non-even symbols there. Hence the $B,A_0$ equations cancel together and the homotopy is compatible. For $A_1$ separately $Dq_{A_1}$ is a two-cycle at each such symbol. Separate by square fibre since their edge directions are disjoint, then by passive orbit. Each part is zero by [the two-place argument](LOW-COMMUTATORS.md#3-fixing-a-label-and-the-passive-vertices). This also holds after applying $\iota$.
- **Traces of order greater than four.** No edge is shared between $B$ and the square pairs by §3. Thus $h(e_B)$ gives zero single projection here. The other two terms combine by (4). The cycle $D(q_{A_0}+q_{A_1})$ is zero here by the same two-place argument, again before and after applying $\iota$.

The two-place argument applies because each contributing box has an inverse-conjugator preserving the passive vertices, and only two tree directions remain. It uses the actual translation quotient, including periods. This finishes (5). Multiply by $-1/2$ and add the fillings already set aside. This proves the theorem. A terminating search on promised finite inputs also follows by [enumerating finite witnesses](LOW-COMMUTATORS.md#6-termination-and-checks) for the odd chain.

## 6. Controls and remaining scope

~~~sh
python3 -IB roadmap/mixed_quartics.py --engine ../Riemann-Encabulator-2
~~~

The controls check 126 generator and product identities, 162 triangular reductions, 8,520 normalizations at infinity and 774 reverse trace triples. On 16 sign choices Encabulator B9 checks the endpoint test, then finds a false cycle if one surviving vertex is killed or two are identified. On both orders of the twin axes B10 checks eight instances of (4) with the square orientation sign and rejects the changed coefficient. The estimates, the orbit comparisons and the passage to the whole input are the arguments above.

The theorem eliminates the primitive image of **all** representatives satisfying (1). To conclude elliptic vanishing by this argument one still needs to generate the [edge quotient modulo diagonal images](MATRIX-LOOPS.md#5-the-edge-equation) by such representatives or treat the larger orders. The [universal flag problem](FLAG-INCIDENCE.md) also requires arbitrary curves, characteristics, weights and all $n\ge2q$. Neither conclusion follows from this pole bound.
