# One mixed column and four complete fibres

28 December 2026 · BS71–BS75 · Research proofs for review · [Frame comparison](FRAME-RESIDUES.md) · [Exact calculation](fibre_residues.py) · [Returns](RESIDUE-RETURNS.md)

**Results.** Fix a single separable pencil on a pointed curve. In the unrestricted projective test one can take every surviving row over complete fibres of that pencil, with at most one column varying on the fibres. For the elliptic pole-five test over $\overline{\mathbb Q}$ the entire residual equation can use exactly four ordinary fibres of $x$ per nonzero row. In the sharp order-six family one can also replace a general thirty-output relation by a sum of relations with at most twenty outputs each, modulo the order-five deletions. The general bound in elliptic size $m\ge5$ is $m(m+3)/2$ in any characteristic. The number of relations can grow. Universal simultaneous membership remains open.

## 1. A fixed pencil for the whole equation

Use the [projective presentation](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed), unrestricted poles, $s=m=n+1$. Work modulo deficient arrays, which have a [finite evaluation reduction](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations). Choose a nonconstant $t\in A$ with only pole $O$ giving a separable map. One can use a large pole order prime to the characteristic by Riemann–Roch. Call a full-rank row a fibre row if the determinant is a product of distinct $t-b$ with unramified fibres and all but one columns have representatives constant on each of those fibres. The ordering and the common pointwise scaling remain part of the projective convention.

**Transfer.** At a determinant $f$ of degree $d$ whose simple zeros have distinct $t$ values, multiply all columns by the same general unit $u$ on $Z_f$. Interpolate each by $p_i(t)$ of polynomial degree at most $d-1$. Use the evaluation on
$$
                            (f,p_0(t),\ldots,p_{m-1}(t)).
$$
The original row is the first face. Its replacement is the sum of the other faces with coefficients $(-1)^i$ in the order starting with $f$. All are fibre rows or deficient. Every $p_i$ ranges over the entire polynomial space as $u$ varies. At a putative common root away from the nodes two evaluation equations in $u$ are independent, since every interpolation weight is nonzero and the two columns are nonproportional. Varying the root costs one dimension. Avoid repeated roots and the finite branch set. Intersect the finitely many conditions. This proves admissibility simultaneously.

If $t$ does not separate $Z_f$, first lift the columns to functions with simple pairwise disjoint zeros, on which $t$ is separating for each individual function. This is possible by interpolation with arbitrary first jets and arbitrary values at two other distinct points. Pairs of distinct affine points with equal $t$ have dimension at most one, so two zeros there cost two equations before varying the pair. Avoid all branch fibres and the prescribed points. Take the other faces of this evaluation and apply the previous construction to each surviving row. This preparatory step may increase pole orders.

**Simultaneity.** Let $V$ be the free signed space after discarding deficient rows. Make a choice on each oriented basis orbit, send the opposite orientation to its negative and send zero orbits to zero. On fibre rows choose the identity. The resulting linear map $P$ onto their span satisfies $v-Pv\in I$, with $I$ the full move space in $V$. Thus
$$
                         v\in I\quad\Longleftrightarrow\quad Pv\in P I.
$$
This holds on an entire finite family with the same choices. In particular $P$ applies to **each move column in full**, including all its exterior faces. For the reverse implication subtract the chosen transfers on both sides, then fill every deficient remainder. No argument about the density of an image is involved. A dual functional on the fibre space killing $P I$ extends by composition with $P$ and conversely. This gives a one-mixed-column presentation of the [cokernel in rank $n+2$](FRAME-RESIDUES.md#4-the-comparison-and-both-directions-of-the-test).

## 2. At the minimal order

When $d=m$, a surviving face must have exactly $m-1$ fibres. Indeed the $m-1$ horizontal columns have rank at most the number of roots of $p_i$. A general input also has a version with **one** output. Designate any pivot $i$. Use the unique projective multiplier $u$ that makes the other $m-1$ columns interpolate in degree at most $m-2$. In the top-coefficient pairing on $k[T]/\prod_{P\in Z_f}(T-t(P))$, this is the dual to column $i$. The pairing is nonsingular because its weights are the reciprocals of the derivatives at the nodes. The multiplier is a unit for a general basis. The pivot has exact degree $m-1$.

The open conditions on the new lists hold generally. One can start with an arbitrary basis in degrees through $m-2$ together with any polynomial of exact degree $m-1$, all avoiding the finitely many nodes and branch values, and scale their evaluations by any common unit. Conversely these are the data just recovered. For special inputs check the conditions or use the general-unit construction in §1. A prescribed pivot can fail.

**Elliptic test.** Take $k=\overline{\mathbb Q}$, a Weierstrass curve $y^2=c(x)$ with squarefree cubic $c$, $t=x$ and $m=5$. In the [small elliptic equation](POLE-WINDOW.md#1-the-test-and-its-quantifiers) use general order-five targets, order-five deletions and the sharp order-six combinations producing only order-five rows. Require distinct abscissae for every order-five determinant used. This is a dense open by [child dominance](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set) and the general-choice comparisons in [POLE-WINDOW §5](POLE-WINDOW.md#5-applying-the-comparison-to-a-genuine-group-boundary). An isolated block of deletions at a determinant occurring nowhere else can be discarded. Apply §1 consistently to the remaining order-five rows. Necessity follows by applying $P$ to an actual equality. For sufficiency, any solution undoes in the unrestricted presentation. Use the same argument for genus one and general $m$ with $m-1$ fibres, when the chosen pencil separates the terminal divisors.

Here every remaining determinant is a quartic $g(x)$ with four distinct ordinary fibres. Every surviving row has the form
$$
    [g(x)\,;\, f,\ p_1(x),p_2(x),p_3(x),p_4(x)]
                                           \tag{1}
$$
up to the permutation sign. The last four form a basis modulo $g$. They are not required to be common across rows. The order-five mixed function is $f=a(x)+b(x)y$ with $\deg a\le2$, $\deg b=1$. The section $f$ is unique up to scale from its four ratios between the two sheets when $b$ does not vanish at the four nodes. In fact another such pair $a',b'$ satisfies $ab'-a'b=0\bmod g$, hence identically by degree. Since $x$ separates $Z_f$, a common root of $a,b$ is impossible, including a branch root by simplicity. Thus the representation is proportional. In particular the mixed entry cannot be replaced by a function of pole order at most four with the same ratios. A naïve descent by one more order stops here.

The projection does not require the mixed functions of two different rows to agree. To implement the exact test, include the projected columns of the original deletions and of the incoming relations, with shared orbit choices for equal rows. If separate admissible transfers are used instead, also include their differences. Each such difference already has a finite filling by the two evaluations and deficient reductions. The necessary direction uses general preparations. The sufficient direction only uses the particular finite identities supplied.

### Triangular transfers including special inputs

Here is a version that works on **every** full-rank order-$m$ list separated by $t$, over an algebraically closed field. It replaces a failed pivot by at most $m!$ terms. Its horizontal polynomials have degrees exactly $0,1,\ldots,m-2$. In particular the four horizontal entries in (1) can be taken to be a constant, a linear, a quadratic and a cubic. It permits a single choice for any finite batch at a given determinant, even with vanishing minors.

Write $V=k^m$ on the distinct nodes $x_i=t(P_i)$ and $K_j$ for polynomials of degree less than $j$ evaluated on the nodes. Let $S$ run over spans of nonempty subsets of the indicated bases. Every $S$ contains a unit. For a common diagonal unit $u$ and $d=\dim S$ form
$$
                       k p_S=uS\cap K_{m+1-d}.
$$
For general $u$ this is a line of exact degree $m-d$. Moreover $p_S$ can be required to have simple roots away from the nodes and branch values, and **any two of different degrees** can be required to be coprime. We give details because the multiplier cannot be varied separately for two nested subspaces.

**Individual lines.** For a basis matrix $M_S$ of $S$ set
$$
      D_S(u)=\det[\,\operatorname{diag}(u)M_S\mid 1,x,\ldots,x^{m-d-1}\,].
$$
Use no last block if $d=m$. The monomials are the nonzero maximal row minors times signed complementary Vandermondes, so the determinant is nonzero as a polynomial. This gives the dimension and degree assertion. For dominance, fix a unit $a\in S$, set $u_i=p(x_i)/a_i$ and vary $p$ in degree at most $m-d$. The required determinant is nonzero for the trial polynomial vanishing exactly at the complement of an independent $d$-set of rows. This trial can have zero coordinates. On a nonempty open the coordinates are all units and $p$ spans the intersection. This proves dominance, hence the individual open conditions.

**A coprimality lemma.** On the diagonal torus $D_S$ is either a unit or irreducible up to units. To see it, first factor out the variables present in every monomial. Every variable was present somewhere because $S$ contains a unit. Any further nontrivial factorization of the homogeneous multiaffine remainder uses disjoint variable sets $I,J$ and homogeneous factors of positive degree. All monomials are obtained by taking one from each factor. In particular every basis of rows uses fixed numbers from the two parts and all of the mandatory rows. Their spans in $k^d$ are in direct sum. Indeed the rank of each part is its fixed number since any independent subset extends to a basis. Order rows within each term by these parts and then by index. The maximal minors now factor into the two corresponding determinants and a fixed scalar.

In each part one can exchange a single row of a basis for a different row, since the nonmandatory variables are all present and each part has more rows than its rank. Take both exchanges independently to obtain a two-by-two array of four coefficients. The signs in Laplace expansion separate by row sums, using the fixed ordering of **all** rows by parts. The row-minor factors cancel in the ratio of diagonal to off-diagonal products. The complementary Vandermondes leave, up to inversion,
$$
                     \frac{(x_a-x_b)(x_{a'}-x_{b'})}
                          {(x_a-x_{b'})(x_{a'}-x_b)}
$$
for the two exchanged pairs $a,a'$ and $b,b'$. This cannot equal one at four distinct nodes. It contradicts the factorization. The argument works in characteristic two as well. If $D_S,D_T$ have a common nonunit factor on the torus, their remainders after stripping mandatory variables are proportional. They use the same variables, hence have the same mandatory complement. Comparing degrees gives $\dim S=\dim T$.

Now a common root $z$ of $p_S,p_T$ away from the nodes puts $(u_i/(x_i-z))_i$ on **both** determinant hypersurfaces by polynomial division by $X-z$. For different dimensions their intersection has codimension at least two or is empty. The moving root costs only one parameter. Avoid this proper closed exceptional locus after taking closure, for all finitely many pairs. This proves the claimed simultaneous open.

**Signed reconstruction.** Multiply the columns by $u$. Subdivide every basis by the recursion of §3 with the lines $p_S$. The homotopy identity writes its difference from the subdivision as a deletion plus lists in proper spans. All lines used are units. Each new basis has successively increasing degrees from zero to $m-1$. Use §1 with these very polynomials. Only the face at the last polynomial can survive. Keep its sign $(-1)^{m-1}$, the determinant and the ordered functions in the row. This is a finite construction. On effective countable inputs one may enumerate the common open.

A complete deletion at this determinant cancels literally after the subdivision with one common multiplier, even if some of its faces are dependent. Indeed on a dependent list the recursion gives zero. Induct on the length. Only nullity one needs attention. All contributing omissions then have the same span, so one can factor out its cone vertex and use $\partial^2=0$ on the next omissions, by induction. On the full deletion the same argument factors out the vertex for $V$. Thus cancellation already holds before the last evaluation. The chosen polynomial at every step depends just on the span and $u$.

**An exact simultaneous equation.** For each admissible pair of a terminal basis representative and a multiplier let $\Pi$ record its signed projective row, and $F$ its signed sum of triangular words above. For $F$ one may use formal labels consisting of $f$ up to scalar and all polynomial lines in degree order, before further projective identifications. Keep opposite representatives even when the orbit itself is zero. Let $D$ be the incoming columns of §3, and $T$ a prepared target, all at separated order-$m$ determinants. The following finite-support system suffices in the unrestricted presentation and is necessary whenever $T$ fills by these incoming columns and terminal deletions:
$$
                        T=Da+\Pi b,\qquad F b=0.                    \tag{*}
$$
In the necessary direction expand each terminal deletion using its own common multiplier, discarding the deficient faces. The projected deletion lands in $\Pi(\ker F)$ by the preceding calculation. In the sufficient direction undo the triangular transfers, reconstruct the low deletions by the homotopies and fill the deficient terms. Formal labels make the test stronger on some fixed dictionaries, but the necessary construction uses literal cancellations. There is no assumption of a simultaneous global representative on all orbits. This also handles incompatible choices on occurrences of the same row. The unknowns $a,b$ must still have finite support **jointly**, including every exterior coordinate. Existence for each prescribed source is open.

## 3. Twenty outputs suffice for an incoming generator family

We give a second reduction, **before** §2. Let $E$ be any elliptic curve over an algebraically closed field, $m\ge5$ and $r=m+1$. The argument uses the [incoming differential](TERMINAL-DIFFERENTIAL.md#1-generators-and-signs). Modulo order-$m$ deletions and deficient terms, the general sharp relations in [the pole window](POLE-WINDOW.md#1-the-test-and-its-quantifiers) are generated by relations having at most
$$
                   m(m+3)/2
$$
outputs each. The new relations need only be admissible. Their children need not be general. In size five the bound is twenty.

Write $h$ for a general order-$r$ determinant with $r$ distinct abscissae away from branch fibres, $V=k^{Z_h}$ and $\lambda$ for its residue functional. Evaluation identifies $L_m$ with $\ker\lambda$, where $L_j=H^0(E,\mathcal O(jO))$. For $v\in L_m$ the functional $\lambda(xv)$ is a nonzero constant times the leading pole-$m$ coefficient of $v$, by the residue at $O$ of $xv\,\omega/h$. In particular the kernel in $L_m$ is $L_{m-1}$.

For an ordered basis $M$ of $V$ let $X=M^{-1}\operatorname{diag}(x(P))M$. A lift $t_{ij}$ for $i\ne j$ has values $\lambda_P^{-1}(M^{-1})_{iP}M_{Pj}$. Therefore
$$
                          \lambda(x t_{ij})=X_{ij}.                 \tag{2}
$$
For a basis adapted to the flag $K_j=\langle 1,x,\ldots,x^{j-1}\rangle$ the matrix is upper Hessenberg, since $xK_j\subset K_{j+1}$. Of the $m(m+1)$ off-diagonal positions $m(m-1)/2$ have $i>j+1$. At these positions the order is at most $m-1$ so the corresponding child is deficient. This argument alone gives no right to replace a given $M$ by an adapted basis.

**Subdivision with a fixed flag.** On each nonempty sublist $S$ of a general basis choose
$$
 a_S=\langle S\rangle\cap K_{r+1-|S|}.
$$
These are lines by general position. Use $b(S)=a_S*b(\partial S)$ and the homotopy $H(S)=a_S*(S-b(S)-H(\partial S))$ on proper faces, as in [the circuit calculation](FRAME-RESIDUES.md#3-generators-and-the-extra-constant-dependencies). Now form $b(M)$ as well. Each of its at most $r!$ terms is adapted to $K_\bullet$, since the successive intersections have successively increasing polynomial degrees. The signs are the deletion signs in the recursion. We have
$$
                  \partial M-\partial b(M)=\partial H(\partial M).
$$
A term of $H(\partial M)$ lies in an original hyperplane $P$. Every list of $m$ lines in that hyperplane can be scaled by the same $u$ taking $P$ to $\ker\lambda$. For an independent face this is the unique normalization. On dependent faces first choose the scaling from the containing term.

**Why the difference costs only low deletions.** For a list of $m$ lines in $P$ write its normalized lifts as $t$. Send it to the negative of the other faces of $\bar R_m(h,t)$ after removing the face at $h$. If it is dependent then every output is deficient. In fact at the zero set of one entry the other $m-1$ remain dependent, either by restricting a relation or because the original relation only used the other $m-1$. If the list is independent this is exactly the contribution of the face to the incoming relation. This rule agrees across different choices of containing hyperplane on independent faces.

For a list of $r$ lines in the homotopy, take its $r$ normalized lifts in the same $P$. In the alternating sum from its faces of length $m$ group the outputs by the new determinant $t_j$. They are, up to a common sign there, the deletion of the list consisting of $h$ and the other $m$ lifts, except for the face omitting $h$. This missing face is deficient because evaluation of $L_m$ on $Z_{t_j}$ has rank at most $m-1$, with $t_j$ in the kernel. Thus only order-$m$ deletions and deficient terms remain. Lower determinants are automatically deficient. This proves the claimed generation once the lists are admissible.

**Admissibility of the subdivision.** Work with one original hyperplane $P$ first. It is general, so $P=u^{-1}\ker\lambda$ for a general unit $u$ modulo scalars. Let $W_j$ be the subspace of $L_m$ lifting $u(P\cap K_j)$ for $j\ge2$.

- **First line.** $W_2$ is general in $\mathbb P(L_m)$. Given general $a\in L_m$ choose $u=a/(x-c_0)$ on $Z_h$. Then $\lambda(u)\ne0$ for general $c_0$ because the rational function in $c_0$ has distinct poles and nonzero residues. Thus $P\cap K_2$ is generated by $x-c_0$. This gives the prescribed line. It has simple zeros, avoids $Z_h$ and has distinct abscissae.
- **No common base point.** $W_3$ is base-point-free for general $u$. At any point $p$ of the projective curve let $c_p$ be an extension to $V$ of section evaluation on $L_m=\ker\lambda$, in a local trivialization. For a base point there must be a scalar $d$ with $((c_p)_i-d\lambda_i)u_i$ annihilating the three vectors $1,x,x^2$. The coefficient vector before multiplying by $u$ cannot be zero since $L_m$ is base-point-free. Support of size one or two is impossible by Vandermonde independence. Otherwise the three equations on $u$ are independent. Varying $d,p$ consumes only two dimensions. These incidence estimates use finite local trivializations and a linear splitting to choose $c_p$. This proves the assertion. Every larger $W_j$ contains $W_3$.
- **Simultaneous choices.** Conditional on $P$, the other original lines in this face form a general basis. A smaller subspan of size $l$ meets $P\cap K_{r+1-l}$ in a general line there, by first prescribing the line and then a general subspace through it. For nested subspans the pair of distinct chosen lines is general subject to the nested $W_j$ conditions. Indeed first prescribe a general flag in $P$ in the open cell opposite the increasing flag $P\cap K_j$. It is uniquely recovered by successively spanning its intersection lines, chosen freely in their indicated spaces outside the preceding space. An old line retained below a subspan is general in that subspan. A general subspan of dimension at least two in $P$ lifts to a base-point-free system, by the two independent conditions at a fixed point on two sections. Hence such an old line can avoid the zeros of its ancestor line. At a singleton the two choices coincide and repetitions are zero. Old lines among themselves are general.
- **Consequences.** For the nested pairs the larger $W_j$ is base-point-free and the lines can avoid one another's zeros. A general individual section in each $W_j$ has the stated open properties since the system contains the general $W_2$ line. All intersections give units on $Z_h$. Every nonzero homotopy term uses nested intersections and old lines from the smallest subspan. These arguments cover every list needed in the homotopy for this $P$.

For a face of a new adapted basis one also needs the hyperplanes obtained by omitting positions other than the first. Here is a separate check. For a general original ordered basis the adapted list for any one permutation is a general upper triangular polynomial basis. This follows by the same opposite flag parametrization in $V$. Write the basis as polynomials $v_j$ of exact degree $j$, using indices $0,\ldots,m$, and put $N(T)=\prod_{p\in Z_h}(T-x(p))$. In the pairing with weights $1/N'(x(p))$ the dual polynomials $w_i$ have exact degree $m-i$ by triangularity. For fixed $i$ the dual line is general of that degree. Given the line, the earlier $v_j$ for $j<i$ are arbitrary triangular columns and the later $v_j$ are general in its annihilator subject to the degree. Thus the lifted columns in row $i$ are the unique lifts of
$$
                  \frac{w_i v_j}{\lambda N'}\quad(j\ne i)
                  \quad\text{on }Z_h .
$$
For $j<i$ these products range dominantly over polynomials of degree $m-i+j$ before the fixed scaling, by factorization over $k$. For pairs of children this marginal observation alone is insufficient. The following check treats common zeros.

**A polynomial lift in every size.** Write $J(p)$ for the lift of $p/(\lambda N')$ when $\deg p\le m-1$. Its values have zero residue sum by ordinary interpolation. In a Weierstrass model
$$
             y^2+L(x)y=C(x),\qquad h=A(x)+B(x)y
$$
with $\deg L\le1$ and $C$ a monic cubic, use $\omega=dx/(2y+L)$. The map $x$ is separable, also in characteristic two. In that case $L=0$ would make the model singular. At a zero of $h$ the conjugate of $h$ has value $-B(2y+L)$. Differentiating the norm $A^2-ABL-B^2 C$ therefore shows $\lambda N'$ is proportional to $B$ on $Z_h$. Rescale $J$ once so that $J(p)$ has values $p/B$ there.

Put $b=\lfloor(r-3)/2\rfloor\ge1$. For general $h$, $B$ has degree $b$ and $D=A^{-1}\bmod B$ has exact degree $b-1$. Indeed the residue of $A$ modulo $B$ is general and inversion is an automorphism of the open set of units. Then
$$
                  R=J(1)=\frac{1-AD}{B}-D y.
$$
This affine polynomial has pole order $r-2$, since $1-hD$ has order $r+2(b-1)$. No affine zero of $R$ has $D=0$, by $BR=1-hD$. Consequently it has at most one zero in each fibre of $x$ away from ramification. With $B,D$ fixed, replacing $A$ by $A+B(c_0+c_1x)$ stays in the allowed orders and changes $R$ by $-(c_0+c_1x)D$. Thus a general $R$ avoids the branch fibres and has simple zeros by the two independent jet conditions at a varying unramified point. It also has a simple zero at $O$ as a section of $\mathcal O(mO)$. Simplicity and separation under $x$ are open on its section divisor, allowing this one point at infinity. Every general $J(p)$ with degree bounded by any $e\le m-1$ therefore has these properties. For $e=m-1$ the generic pole is $m$ by the leading coefficient pairing. For $e\le m-2$ it is at most $m-1$, generically $m-1$.

The identities
$$
             J(x)=xR+\tau h,\qquad J(x^2)=xJ(x)+\tau' h
$$
hold with constants, since each difference vanishes on $Z_h$ and has order at most $r$. In particular $\tau\ne0$ by the order of $xR$. The sections $R,J(x)$ have no common affine zero because $R$ is a unit on $Z_h$.

For $i\ge2$ and $w=w_i$ of degree $e=m-i\le m-2$, the two sections $J(w),J(xw)$ have no common affine zero generally. At any affine point the two forms in the coefficients of $w$ have rank at least one since $R,J(x)$ cannot vanish together. If $e\ge1$ their first two columns have determinant
$$
                 R J(x^2)-J(x)^2=h(\tau'R-\tau J(x)),
$$
a nonzero function by linear independence. Rank two off a finite set and rank at least one on that set suffice. For $e=0$ use the same two explicit sections directly. Conditional on $w$, every column space for $j\ne0,i$ contains the images of $1,x$ before requiring the exact degree $j$. For $j>i$ this uses orthogonality to $w$. The first column is fixed up to scale. Thus any other column can avoid the zeros of the first or of another independently chosen column. Individual simplicity and separation for $j>i$ follow since $J(w)$ is already good as a section. For $j<i$ use the polynomial product argument above.

For $i=0$ the hyperplane is general and we already proved the $W_2,W_3$ assertions. For $i=1$ the hyperplane is general subject to containing 1, so $u$ is general in $\ker\lambda$. Its first lifted line is $u$ itself. The base-point calculation for $W_3$ must now include $\lambda(u)=0$. For fixed $p,d$ the original three equations have rank three whenever a solution in units is possible. The extra equation is independent except possibly when
$$
            \left(\frac{1}{(c_p)_i/\lambda_i-d}\right)_i
                   \in K_3.
$$
If a denominator is zero the extra equation is automatically independent. For general $p$ all $r$ ratios are distinct. Equality of any pair is vanishing at $p$ of the nonzero section lifting $e_i/\lambda_i-e_j/\lambda_j$. For these $p$ the reciprocal vectors as $d$ varies span all $r$ dimensions, by their distinct simple poles. Hence the exceptional pairs $(p,d)$ have dimension at most one, including the finitely many exceptional $p$. Four conditions with two parameters, or three with one, exclude a base point for general $u$ in the $m$-dimensional kernel. The later columns are independently general in their nested systems, which contain $W_3$ and the good first line. This finishes the admissibility check.

All the required opens intersect on the irreducible space of general determinant and basis data. The argument works for each elliptic curve over an algebraically closed field. Only finitely many permutations and homotopy terms occur. One can shrink the general domain of the sharp relations by these opens as in [the general deletion comparison](POLE-WINDOW.md#4-general-faces-can-suffice-for-a-special-deletion). For the reverse implication every admissible adapted relation is itself an actual deletion and evaluations. No assertion that its individual terms vanish separately is required.

## 4. Exact elliptic calculation

~~~sh
python3 -IB roadmap/fibre_residues.py --engine ../Riemann-Encabulator-2 --full
~~~

The [script](fibre_residues.py) uses $y^2=x^3+17$, $h=x^3+3x^2+x+4+(x+2)y$ and the triangular polynomial basis generated with seed 719. It computes the dual using the coefficient of $x^2y$ as in [the flag replay](TERMINAL-FLAGS.md#4-a-filling-across-three-different-determinants). It tests (2) in the rational residue algebra and checks all six lists, including low entries. It obtains twenty order-five rows. Every one has rank five by the rank test of §2 on its coefficient matrix. Indeed the four remaining lifts stay independent modulo the omitted order-five lift, and $h$ cannot be in their span there since an order-one quotient is impossible.

For each of those twenty rows test all five normalizations in §2. Eight choices have actual common polynomial factors over $\mathbb Q$ and are **rejected**. With zero-based indices $(i,j)$, putting $h$ first in the child, they are the pivots $0,2,3,4$ at $(2,1)$, $0,3,4$ at $(3,2)$ and $0$ at $(4,3)$. This is why a generic pivot cannot simply be assumed to work for an adapted output.

The 92 valid choices use 92 distinct quartics. Their differences at each parent have total rank 72. RE2 recovers the 38-term difference between the first and last admissible selections. With just these transfer columns the original twenty-row vector alone is outside the image. This is a finite comparison of choices. The incoming relation itself uses the actual six-column deletion. Neither comparison supplies arbitrary incoming coefficients.

**A special deletion.** At $f=47+15x-8x^2+(7+x)y$ use the five points with abscissae $-2,-1,2,8,43$ and ordinates $3,-4,-5,23,282$. The six columns are $\mathbf 1$, $\mathbf1+e_i$ for $1\le i\le4$ and the sum of the second and third columns. The face ranks are $4,5,5,4,4,5$. With the common multiplier from seed 782 the three full faces yield 360 signed occurrences on 180 triangular words over six quartics, of column rank two. Every row cancels. Changing just the last face to seed 783 raises the column rank to three and leaves 240 unmatched coefficients on these formal labels. An actual solution using different multipliers would need to account for the difference.

**All terms of a subdivision.** In full mode the same $h$ and six general polynomial columns from seed 781 give 63 distinct intersection lines. Use signed cofactors to construct them. Check the original basis, all 720 adapted bases and all 516 homotopy lists with their actual rational lifts. In each adapted basis exactly twenty off-diagonal entries produce order five. On 255 common faces the multipliers differ projectively. All 255 are checked to have rank less than five.

On the oriented five-lists of these 63 lines the six original faces support one cycle direction. The 1,236 boundary columns have rank 1,236 with exterior rank 1,235 on 3,705 exterior rows. The prescribed subdivision signs reconstruct the target. Reversing the first homotopy sign fails. Removing all 516 homotopy columns leaves coverage zero in this comparison. These counts concern the subdivision identity before discarding dependent faces. They do not measure the dimension of the primitive image.

**Other sizes.** The same command checks $BR=1-hD$ and the two identities for $J(x),J(x^2)$ in all 21 cases with $6\le r\le12$ and primes $2,3,101$. Use $C=x^3+x+1$ at the first two primes, $C=x^3+17$ at 101, and $L=1$ at 2 or zero otherwise. The original size-six trial with $y^2+y=x^3+1$ over $\mathbb F_2$ fails. None of the 16 pairs of monic $A,B$ of degrees three and one meet all these open conditions over that field. The general-choice proof uses an algebraic closure. Also $R$ and $h$ need only avoid one another as points. Testing coprimality of their norms can instead reject points on opposite sheets.

**Open.** For the prescribed primitive sum one must produce finitely many projected incoming columns and projected deletions with equality on every fibre row. The [signed return theorem](RESIDUE-RETURNS.md#1-what-a-signed-return-certifies) gives a sufficient criterion. Its existence on every prescribed source has not been proved.
