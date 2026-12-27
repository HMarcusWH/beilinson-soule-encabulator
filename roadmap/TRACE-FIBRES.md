# Simultaneous filling on trace fibres of arbitrary degree

27 December 2026 · Research proof for review · [Bounded equation](BOUNDED-RELATIONS.md) · [Earlier nerve test](TRANSLATED-BOXES.md) · [Exact replay](trace_fibres.py)

Use a pointed smooth connected projective curve $(C,O)$ of positive genus over $k=\overline{\mathbb Q}$, with $A=k[C-O]$ and $F=k(C)$. Use the rational horizontal complexes of [MATRIX-LOOPS §§1–3](MATRIX-LOOPS.md#1-keeping-the-vertical-loops). A column of $\partial D$ uses a whole three-cube with a noncommuting pair label. Every face outside the target must cancel.

**Theorem.** A finite two-cycle $c$ of single symbols supported as in §1 has a finite solution
$$
                              \partial D p_3=c.
$$
This works at every pole order, with arbitrary multiplicities in each allowed fibre. A piece at trace order $N$ uses solving pairs of single order at most $N$ and commutator order $2N$. The construction gives a terminating search on promised inputs. Section 5 allows some overlaps between the supports.

In particular this solves the [bounded equation (1)](BOUNDED-RELATIONS.md) on such collected targets, with genus-one solving orders at most 11 and 22. It also gives an actual filling in $\mathcal K$ for the whole [unipotent family](MATRIX-BOX.md) with the restrictions on degree, number of zeros and simplicity removed. No elliptic involution is needed. The support condition for an arbitrary bounded target remains **open**.

## 1. Which cells are allowed

For each projective trace choose one of the two signs $T\in A$ with $N=-v_O(T)>0$, and put
$$
                      S=\begin{pmatrix}0&-1\\1&T\end{pmatrix}.
$$
Use the standard lattice at every horizontal point. At each chosen value $\tau\in k-\{2,-2\}$ take the **whole** fibre $T=\tau$ with multiplicities $m_P=v_P(T-\tau)$. They sum to $N$. The two roots on reduction are distinct. At each point of the fibre the fixed subtree of $S$ is the eigen-apartment. Indeed the roots lift, and their difference is a unit, so the two eigenprojectors preserve every stable lattice. Use integer coordinates with origin the standard vertex. Choose a root $\lambda$ of $X^2-\tau X+1$ uniformly on the fibre. Orient so that $S-\lambda I$ translates by $+m_P$ there. Its determinant is $-\lambda(T-\tau)$ and it fixes all other standard vertices. Write $\delta_\tau$ for this translation vector.

Use the unit cubical cells of a box $Q=\prod_{P\in I}[0,w_P]$ based at the standard vertices, with all other horizontal vertices standard. There are two choices.

- **One value.** Take $I$ the fibre of $\tau$ and $w_P=2m_P$.
- **Two distinct values.** Take $I$ the union of the fibres of $\tau,\tau'$ and $w_P=m_P$ on each.

Use the image of these cells labelled by $[S]$ in $\mathcal B$, including simultaneous projective changes of frame, orientation signs and $[S^{-1}]=-[S]$. Reversing the chosen root on a whole fibre gives the same image by translating by a multiple of $\delta_\tau$. The other trace sign simply renames the values after a constant change of companion frame.

For each $T$ allow any number of boxes on disjoint sets of values. The two-chain on each is automatically a cycle. Distinct projective traces cannot have common edge rows, and conjugation does not permute the moving places. One can also use any sum of cycles already separated by box. Section 5 gives a further gluing rule. Requiring a cell to lie in the stated image includes the condition on passive vertices. Just reading the two values at its moving places does not suffice.

## 2. A displacement bound before squaring

Let $\Lambda\subseteq\mathbb Z^I$ consist of the translation vectors of projective centralizers of $S$ fixing all the other standard horizontal vertices. Centralization is literal on a lift because the trace is nonzero. The centralizer is the quadratic field group modulo scalars by [MATRIX-LOOPS §3](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). Write a representative as $M=aI+bS$. At $O$ let $U$ be the eigenvalue of valuation $-N$. Write
$$
        h(M)=v_O(a+bU^{-1})-v_O(a+bU).
$$
Multiplication by $S$ adds $2N$ and changes no horizontal vector. Normalize by this operation to $|h|\le N$.

**Lemma.** The residue of $h$ modulo $2N$ is a homomorphism on $\Lambda$. Every nonzero vector $v$ satisfies
$$
                        \|v\|_1+|h|\ \ge\ 2N.                 \tag{1}
$$
In the equality case with $0\le h\le N$ the directed vector and this integer $h$ determine a unique representative of the form $S-a_1 I$ with $a_1\in A$. The function $a_1$ has pole order $N-h$, with order zero meaning a nonzero constant. The affine divisor of $q(a_1)=1-a_1T+a_1^2$ is $\sum |v_P|P$.

**Proof.** In the companion frame the minimum entry valuation of $M$ at $P\ne O$ is $\min(v_P a,v_P b)$, with the usual convention for zero. Thus elementary divisors give
$$
          \|v\|_1=\sum_{P\ne O}\big(v_P\det M-2\min(v_P a,v_P b)\big).
$$
Here the summands outside $I$ are zero by the passive vertex requirement. If $b\ne0$, subtract the two eigenvalues at $O$. Since $v_O(U-U^{-1})=-N$,
$$
          v_O b\ge N+\min\big(v_O(a+bU), v_O(a+bU^{-1})\big).
$$
It follows that $v_O(\det M/b^2)\le |h|-2N$. The sum of the affine valuations of this same function is at most $\|v\|_1$. Its divisor has degree zero. This proves (1) whenever the normalized matrix is nonscalar. A vector zero forces the normalized matrix to be scalar, so the kernel before normalization is exactly the scalars times powers of $S$. This proves well-definedness and uniqueness. Additivity follows by multiplying eigenvalues.

Equality forces $v_P b=\min(v_P a,v_P b)$ everywhere off $O$. Divide by $b$ and set $a_1=-a/b$. This gives the asserted affine divisor and regularity. At $O$ equality in the difference estimate makes the valuations of $U-a_1,U^{-1}-a_1$ equal to $-N,-N+h$ respectively. Since $v_O(U^{-1})=N>0$, the second valuation proves the pole assertion, including $h=0,N$. This proof uses no smoothness assumption on the affine spectral equation.

## 3. Every triangle has a determining edge

In fact let $Q$ have any positive integral widths on these split sites with $\sum w_P\le 2N$ and $w\in\Lambda$. The boxes of §1 satisfy both conditions. We show that the image of its single-symbol chains has zero $H_2$.

All identifications between cells come from translations by $\Lambda$ and inversion with the symbol minus sign. Indeed in the basis $1,U$ conjugation in the quadratic algebra takes $S$ to $S^{-1}$ by an invertible matrix over $A$. It fixes standard vertices and negates coordinates. Every other inverse-conjugator differs by a centralizer. The reflection $x\mapsto w-x$ is therefore available.

Take the nerve of $v+Q$ for $v\in\Lambda$. Its simplices are the finite nonempty sets of centres with each coordinate range at most $w_P$. As in [the intersection calculation](TRANSLATED-BOXES.md#1-the-intersection-calculation), the required homology is
$$
                       H_2(C_*(\mathrm{nerve})_\Lambda)^- .
$$
Indeed, in the double complex of centre simplices and cells of their intersection, take translation coinvariants first. Over a cell one gets a simplex of containing boxes. Over a centre simplex one gets a nonempty product of intervals and points. Nonzero translations stabilize neither a cell nor a finite set of centres. Both augmentations commute with the reflection, which negates centres. The minus projection is exact over $\mathbb Q$.

Take any triangle. Its three edge lengths in the one-norm sum to twice the sum of the coordinate ranges, at most $4N$. Its three distances on the phase circle $\mathbb Z/(2N)$ sum to at most $2N$, by comparing each with its successive circular gap. By (1) both sums are maximal. Each edge satisfies equality, every coordinate has range $w_P$, and we can traverse the vertices with successive phase increments
$$
            0\le h_1,h_2,h_3\le N,\qquad h_1+h_2+h_3=2N.
$$
This includes coincident phases with increments $0,N,N$.

For the three directed edges write the representatives from §2 as $S-aI,S-bI,S-cI$. Their product has vector zero and actual increment $2N$, so it is a scalar times $S$. The constant coefficient after using $S^2=TS-I$ gives
$$
                     T=a+b+c-abc,\qquad q(a)=(1-ab)(1-ac).
$$
The second identity holds cyclically. Hence
$$
                         H=(1-ab)(1-bc)(1-ca)
$$
has affine divisor $\sum w_P P$. Indeed $H^2=q(a)q(b)q(c)$ and each coordinate contributes twice its range to that divisor of the square. In particular $H$ is nonzero and is fixed up to a constant across all triangles, since $A^\times=k^\times$.

Pick an edge with $h_1<N$. There is always one. Fix its directed vector $u$. Up to translation, inversion and choice of traversal, every triangle containing the same unoriented edge orbit can be presented with that first vector and the same nonnegative increment $h_1$. For the opposite vector apply inversion and reverse traversal, which preserves the increments in reverse order. Thus $a$ is fixed, of positive pole order $N-h_1$. The other two increments are strictly positive. Consequently $b+c$ has pole order strictly below $N$. Now
$$
                      K=1-bc=H/q(a),\qquad b+c=T-aK .
$$
The scalar ambiguity in $K$ is uniquely resolved by cancellation of the order $N$ term of $T$. This fixes $bc$ and $b+c$, hence the unordered pair $\{b,c\}$. Exchanging the two remaining vectors gives the same triangle orbit by $x\mapsto u-x$ after starting at zero.

Finally each oriented edge survives the sign quotient. Reflection exchanging its ends reverses orientation and has the extra symbol sign. In the boundary traversed around a triangle, repeated occurrences of one edge orbit add with equal sign. Opposite directed vectors would repeat a vertex. The determining edge therefore has nonzero coefficient in that triangle and occurs in no other triangle orbit. This proves injectivity of the signed nerve boundary in degree two and the asserted vanishing. In particular no abstract lattice with a nonzero signed defect in [the modulus-three test](TRANSLATED-BOXES.md) can occur under these hypotheses.

## 4. Realizing every cube by a pair

A single-symbol filling alone would leave the product relations unproved. Here each solving cube actually has a pair with $D=-[S]$ on the whole cube, with no second hyperbolic symbol.

**One value.** Choose $\lambda+\lambda^{-1}=\tau$. Use
$$
             g=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
             h=\begin{pmatrix}\lambda&0\\T-\tau&\lambda^{-1}\end{pmatrix}.
$$
The product has trace $T$ and constant nonzero upper right entry. The basis $e_2,gh e_2$ takes it to $S$ over $k[T]$. Both factors have constant trace and the [commutator function](MATRIX-LOOPS.md#7-a-restriction-on-the-pairs-that-can-matter) is $(T-\tau)^2$. They do not commute projectively, since even anticommutation would force zero product trace.

First work over the $T$-line at $\tau$. The pair fixes the step retaining $e_1$ and in the basis $e_1,(T-\tau)e_2$ the first matrix reduces to the identity. The second reduces to a lower triangular matrix with distinct eigenvalues, so there is a second step other than the direction back. Both lie on the product apartment. On pulling back to $P$, distances between those lattices scale by $m_P$ by elementary divisors. The fixed path contains all the intermediate vertices. Its direction is uniform across the fibre. In the companion frame it is therefore the desired interval up to a shift by $2\delta_\tau$ if needed.

**Two values.** Choose roots $\rho,\rho'$ for $\tau,\tau'$ and choose $\lambda,\mu$ with $\lambda\mu=\rho$ and $\lambda/\mu=\rho'$. Neither is $\pm1$ since the traces differ. Put
$$
 g=\operatorname{diag}(\lambda,\lambda^{-1}),\qquad
 h=\begin{pmatrix}u&1\\uv-1&v\end{pmatrix},\qquad
 u+v=\mu+\mu^{-1},\quad \lambda u+\lambda^{-1}v=T .
$$
Here $u,v$ are affine in $T$. Again $gh$ has a unit upper right entry, so the same companion construction works. Its factors have constant traces. The commutator function is $(T-\tau)(T-\tau')$ by the trace identity. The lower left entry of $h$ vanishes at both values, where $(u,v)$ equals $(\mu,\mu^{-1})$ or its reversal. Thus the common step retaining $e_1$ on the line pulls back to length $m_P$ on the curve. One can translate on either fibre independently. The product has nonzero trace and the factors do not commute.

In both constructions the companion frame is integral invertible at every horizontal point. Translating the pair by a centralizer moves its fixed cells and keeps the single label unchanged. Give each cube of the filling from §3 the negative of its coefficient in this pair frame. This proves the claimed equality in the entire chain space, including every exterior row.

## 5. Gluing along shared fibres

For each value $i$ let $B_i$ denote the signed image of the smaller box with widths $m_P$ on just that fibre, standard elsewhere. Consider a finite collection of distinct boxes of §1 at a common $T$. The following suffices even if their fibre sets overlap.

**Edge condition.** Whenever two boxes share a nonzero edge row moving in fibre $i$, that row belongs to $B_i$.

For example this holds if the only translations on the union of the sites fixing the remaining standard vertices are the independent full shifts $\delta_i$ and their combinations. Indeed in a two-value box every vertex on a fibre absent in the other box must then be an endpoint vector, removable by a shift. Inversion preserves each small image. The condition makes no demand on coincidences of squares.

**Proof.** In a single small box, before inversion the only possible identifications of distinct cells are between the two opposite corner vertices $0,\delta_i$. A difference has norm at most $N$. A nonzero translation requires norm $N$ and $|h|=N$ by (1). Choose the representative with $h=N$. Then $a_1$ is constant, and $S-a_1 I$ translates on a complete fibre with one uniform sign. This proves the assertion. Consequently before inversion the first homology is one-dimensional, generated by a path from $0$ to $\delta_i$, by identifying the ends in a contractible box. After taking the minus part its class is still detected by integrating the displacement in any one coordinate of that fibre. This linear form on oriented edges is invariant under translation and negated under inversion, so it descends with the symbol sign and vanishes on square boundaries in the entire collection.

Distinct $B_i,B_j$ share no vertex row other than the image of the common origin, which is zero with the inversion sign. Indeed subtract a full shift on each fibre if needed to reduce each distance to the origin to at most $N/2$. If the two vertices agree up to translation and possible inversion, the resulting translation has norm at most $N$. Equality would require a single full fibre as above, impossible with these two bounds. A zero translation leaves both vertices at the origin.

Assign the squares of the given cycle arbitrarily to boxes containing them, writing it as $\sum_Q c_Q$. Every row left in $\partial c_Q$ is shared. By the edge condition it belongs to a $B_i$. The parts $r_{Qi}$ of this boundary in each $B_i$ are themselves cycles by the vertex argument and $\partial^2=0$. Each has zero coordinate displacement, since the total boundary does and the other fibres contribute zero in that coordinate. Thus each bounds in $B_i$. Choose a common linear section $s_i$ of the boundary on its image in $B_i$. Then
$$
                  c'_Q=c_Q-\sum_i s_i(r_{Qi})
$$
is a cycle in the original box, since $B_i$ is contained in every box using $i$. Also $\sum_Q c'_Q=\sum_Q c_Q$ by linearity and $\sum_Q r_{Qi}=0$. Apply §§3–4 to each corrected cycle. This proves the gluing rule.

## 6. Edge cycles and termination

For $e\in Z_1(\mathcal K)$ choose $q\in\mathcal P_2$ with $\partial q=e$ using [pair acyclicity](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). If the collected cycle $Dq$ has the stated support, the theorem gives
$$
               D(q-\partial p_3)=0,\qquad \partial(q-\partial p_3)=e.
$$

In particular take any mixture of pairs from [MATRIX-BOX §1](MATRIX-BOX.md#1-common-fixed-cells) with $y$ nonconstant of arbitrary degree, any multiplicities, $c\ne d$ and $\tau\ne\pm2$, now allowing zero as well. In the frame there, the two possibly hyperbolic labels are constant upper unipotent conjugates of
$$
             U_s\begin{pmatrix}\lambda&0\\y&\lambda^{-1}\end{pmatrix},
                      \qquad s=c,d .
$$
For $s\ne0$ these have unit upper right entry and trace $\tau+s y$. The common path calculation of §4 over the $y$-line still applies. At a zero of multiplicity $m$ the path already has length $2m$ and the commutator function $(d-c)^2 y^2$ bounds the diameter by $2m$. The common fixed set there lies in the apartment of a hyperbolic label with distinct residual roots, so the path exhausts it. Elsewhere away from $O$ only the standard vertex is common. The constant upper unipotents fix the path pointwise by the same middle-lattice calculation on the line. Thus all projected squares in a pair contraction lie in one-value boxes, with a uniform direction on each fibre. This also handles either ordering and a vanishing parameter. With signs of the traces aligned, one-value boxes are identical or have disjoint fibre sets. This proves the edge assertion without a bound on the number of directions.

For promised boxes enumerate the finite lists of their unit cubes and **all** their square faces with signed labels. Enumerate witnesses for simultaneous projective changes of frame between square occurrences, including the target, allowing inverses with the extra sign and negative self-identifications. This uses enumeration of maps over algebraic numbers and the finite valuation checks of [LOW-COMMUTATORS §6](LOW-COMMUTATORS.md#6-termination-and-checks). At each stage solve the rational linear system with the currently witnessed relations as additional columns. Output only an exact identity on the complete list. The proof gives a solution in the true quotient, which uses only finitely many witnesses. Hence this process terminates without an oracle for non-equivalence. If a promised finite choice of boxes is not supplied, interleave the searches over finite lists of algebraic values. Every proposed answer still has to satisfy the original equation.

## 7. Replay and scope

Run

~~~sh
python3 -IB roadmap/trace_fibres.py --engine ../Riemann-Encabulator-2
~~~

On $y^2=x^3+17$ use $T=2+2x^2$ and the fibres at $5/2,0$. Order the four $x$ values as $1/2,-1/2,i,-i$ and repeat them on the other sheet. With chosen roots $2,i$, the matrices $S-2I,S-iI,S-xI$ give the translations
$$
       (1,1,0,0),\qquad (0,0,1,1),\qquad (-1,0,1,-1)
$$
repeated on both sheets. The phases are $4,4,2$ modulo eight. The triangle with $a=2,b=x,c=-x$ satisfies §3. The finite replay uses the subgroup generated by the displayed translations. It makes no saturation claim.

| Exact test | Result |
|---|---|
| Signed nerve of this subgroup | 6 edge orbits, 3 triangles, zero defect |
| Signed box on eight axes | 870 squares, 888 cubes, all 506 cycle dimensions covered |
| Abstract modulus-three control of [TRANSLATED-BOXES §4](TRANSLATED-BOXES.md) | 14 triangles, defect 2 |
| Six facets available in a four-cube | All 6 target rows match, 6 of 18 exterior rows remain, no common lift |
| Add the opposite facet | Same target, every exterior row cancels |

The last two tests take half the oriented boundary of one facet as target, with sign chosen from the four-cube boundary. Each other facet is allowed its signed half coefficient or zero. Orient rows as in the original four-cube. Each facet has zero sum across those rows, so coordinatewise nonnegative residual forces equality. The upgraded [RE2 search](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a598844914bbc272e6ca3da66e9015ff86b64d77/companions/discovery/tensor_transfer.py#L67) folds the fixed contribution. The [separate checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a598844914bbc272e6ca3da66e9015ff86b64d77/verification/check_tensor_transfer.py#L161) checks the selected lift or all 64 negative assignments. Relative image ranks also check the unrestricted rational span of those columns.

**Open.** The genus-one bounds allow [other passive lattices](#8-why-the-numerical-pole-bounds-do-not-suffice), repeated residual roots at trace $\pm2$ and interactions beyond §5. No reduction of every such target to these cycles modulo pair boundaries and diagonal inputs is given here. The proof concerns the rank-two presentation. The [all-weight test](EXECUTION.md) still requires its own simultaneous upper bound.

## 8. Why the numerical pole bounds do not suffice

Here is a soluble bounded equation requiring a pair with **at least two hyperbolic entries** among the two factors and their product. It exhibits the passive-vertex issue even on smooth split fibres. It does not assert that this particular chain is forced by the prescribed edge lifts of a nonzero graph cycle.

Use the same elliptic curve as §7, now with $T=x$, $N=2$ and $S$ its companion. Set
$$
     v=(-1,y)^t,\qquad h=I+v(-y,-1),\qquad f=1-xy+y^2 .
$$
The row kills $v$, so $h$ is unipotent. We have $\operatorname{tr}(Sh)=x+f$ and $\operatorname{tr}[S,h]-2=f^2$. The zeros of $f$ are six points of distinct $x$ values, unramified for $x$, with $x\ne\pm2$. Indeed eliminate $y$ using $xy=x^3+18$. The resulting polynomial
$$
              p=(x^3+18)^2-x^2(x^3+17)
$$
is coprime to $p' x(x^2-4)(x^3+17)$ already modulo five, as checked by the replay.

Choose any three of the six points $P,Q,R$. At each, $Sv=yv$ on reduction. Take the cube $\sigma$ starting at the standard vertices and moving toward the residual line of $v$ at these three places. The pair fixes it. Take the target $c=\partial D((S,h),\sigma)$, with the displayed one-cube solution. Its single orders are 2 and 6, and the commutator order is 12. It is also $D$ of the corresponding pair boundary. All numerical bounds in [the genus-one table](BOUNDED-RELATIONS.md) hold.

We use a consequence of §2 specific to $T=x$. Any centralizer translation of norm at most four on the indicated split fibres and their partners has **equal absolute displacements on both sheets** over each $x$ value, provided the other horizontal vertices stay standard. For a nonzero vector normalize $|h(M)|\le2$ and write $M=S-zI$ projectively. Let $d$ be the degree of the affine pole divisor of $z$. The elementary divisor formula gives
$$
               \|v(M)\|_1=-v_O(1-xz+z^2)+2d\ge 4-|h(M)|+2d .
$$
Thus $d\le1$. If $d=1$ then $|h(M)|=2$. At $O$ the two eigenvalue valuations are unequal with difference two and the smaller is $-2$ by subtraction. Thus $z$ is regular there. A function with a single simple pole is impossible in genus one. Hence $d=0$. A pole of $z$ at $O$ of order greater than two would make the norm greater than four. Therefore $z\in k+kx$, so the affine determinant valuations agree on the two sheets.

In apartment coordinates orient the three selected steps from zero to one. Consider the square with moving points $P,Q$ and passive coordinate one at $R$, on the $[S]$ side. It survives inversion. Indeed negation followed by translation would need displacements $1,1,2$ there and zero at their partners. It cannot match the opposite face either, since that would require only the step at $R$, or displacements $1,1,1$ after inversion. All are excluded by the preceding calculation. No other face has these moving points and this trace.

A box from §1 containing this square would have to use the two distinct values $x(P),x(Q)$. Choose the roots to match the two active steps. Inversion preserves that box image and can be absorbed by reflecting the box. A translation into the box must remove the step at $R$ while leaving its partner fixed. The active coordinates already coincide and the two partners of $P,Q$ permit at most one step each. The norm is at most three, a contradiction.

Finally any column producing this row with the other two traces constant would give exactly such a box. By moving a factor across the product, write the occurrence as the product of two constant-trace factors fixing the cell. For their traces $a,b$ the commutator function $T^2-abT+a^2+b^2-4$ must vanish at both moving points. Its discriminant $(a^2-4)(b^2-4)$ is nonzero. Diagonalize the first factor and scale the upper right entry of the second to one, possible because both off-diagonal entries are nonzero by the commutator formula. This is precisely the two-value pair of §4. Its common fixed sets lie on the first factor's apartments and are the indicated paths, since their lengths attain the [diameter bound](MATRIX-LOOPS.md#7-a-restriction-on-the-pairs-that-can-matter) everywhere. Thus no such column can hit the surviving square. The example rules out solving all numerically bounded equations using only those columns. It is **not** a counterexample to vanishing.
