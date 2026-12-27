# Stable duality and the odd elliptic repair

27 December 2026 · Research proof for review · [Star kernel](STAR-KERNEL.md) · [Two markings](RANK-TWO.md) · [Exact replay](odd_star.py)

Let $A=k[C-O]$ for a smooth pointed projective curve over an algebraically closed field, $F=k(C)$, $n\ge 2q\ge4$, $m=n+1$. Use rational coefficients. Keep the notation of [the kernel computation](STAR-KERNEL.md#1-complementary-minors-and-the-full-kernel). On arrays of lines $d$ deletes a slot, $D$ projects by a slot, and $*$ takes complementary minors without reordering. In rank two $D=\Gamma$. Write $v=dW$ for the [prescribed two-mark target](STAR-KERNEL.md#2-a-third-marking-and-two-different-obstructions).

**Elliptic result.** For the odd pure inputs on $E/\overline{\mathbb Q}$ in weight two and degree four, the following are equivalent.

1. The stable input vanishes.
2. $v\in d(\ker\Gamma_5)$.
3. $v\in dD P_{3,6}$.
4. The following equation holds on **all** quadruples, with $\iota$ curve inversion.
$$
            \boxed{\quad \frac{v-*v}{2}=dD U,\qquad
                  U\in P_{3,6},\quad *U=U,\quad \iota U=-U .\quad}     \tag{1}
$$

In fact $(v+*v)/2$ **always** has a finite mixed filling. Here a mixed filling means a preimage under $dD$. The proof uses repeated direct sums, dual flags and the primitive weight. It makes no assumption that the stable input vanishes. The relative terms in [the earlier equation (9)](STAR-KERNEL.md#4-which-relative-generators-can-enter-the-repair) can be omitted for this existence question.

**All weights.** The universal assertion $v\in dD P_{3,m+1}$ alone is equivalent to rational Beilinson–Soulé vanishing over fields. So is $v\in d(\ker\Gamma_m)$ alone. Section 5 disposes of the residual vector homology in the first-failure argument even in odd homological degree. No vanishing of that individual homology group in general is asserted.

[Paired stars](PAIRED-STARS.md) gives two terminating procedures after collecting the signs, with a nonzero example crossing two pencils.

**Open.** We have not proved (1) on every odd pure input. The first-failure assertion in all weights also remains open. Section 6 gives a terminating construction for the complementary component and the exact remaining test.

## 1. Stable maps on group cycles

Write $P_{s,l}$ for oriented lists of $l$ lines modulo frame changes, with the fibre and minor conditions of [STAR-KERNEL §1](STAR-KERNEL.md#1-complementary-minors-and-the-full-kernel). Use the function lists $\mathcal F_l$ for $P_{1,l}$. For $1\le p\le n-1$ put
$$
          J_{p,n}= P_{p,n}/dD P_{p+1,n+2}.
$$
Only the indicated quotient is needed. The representatives below are cycles for both outgoing operations when defined. The identities $*d=D*$ and $*D=d*$ give $*dD=-dD*$, and $*$ interchanges $J_{p,n}$ with $J_{n-p,n}$.

For $s\ge p+1$ and a coloured $n$-cycle $X$ for $\mathrm{GL}_s(A)$ take flags at its vertices, equivariantly. Each flag is an ordered list of successive columns. For a simplex use all choices of prefix lengths $(a_i)$ summing to $a$. Project by the union of the prefixes and keep the **next** column at each vertex, in the original slot order. Denote the sum of these terms by $L_a(X)$. This is the flag operation of [Goncharov, §4, formulas (103)–(107) and the main construction, pp. 42–43](https://arxiv.org/pdf/1510.07270#page=42), with the integral conditions below and positions numbered from zero. It extends [the marking identity](STAR-KERNEL.md#2-a-third-marking-and-two-different-obstructions).

We require only the following conditions on **prefix unions**, including zero prefixes. A union of at most $s-1$ columns is independent in every affine fibre. At size $s$ the determinant is nonzero with simple affine zeros. Two different size-$s$ subprefixes of a common size-$(s+1)$ prefix union have disjoint affine zero sets. One need only test unions available in the chosen lists. These conditions suffice since testing a retained sublist after projection restores a prefix at every slot. A prefix of size less than $s$ spans a direct summand, with free quotient by determinant classification. Columns added to earlier columns in their own flag and nonzero constant scalings have no effect.

On chains with boundary $\partial_{\rm gr}$,
$$
            dL_a(X)=D L_{a-1}(X)+L_a(\partial_{\rm gr}X),              \tag{2}
$$
where $L_{-1}=0$. Deleting at a positive prefix gives the projection with that prefix one shorter. A deletion at a zero prefix depends only on the remaining face. The signs in both terms are the unchanged slot signs. In particular
$$
       \Phi_p(X)=[D L_{s-p-1}(X)]\in J_{p,n}                            \tag{3}
$$
kills group boundaries, by $D^2=0$ and $Dd=-dD$. When $s=m$,
$$
           [K(X)]=*\Phi_{n-1}(X),\qquad [v]=*\Phi_{n-2}(X),             \tag{4}
$$
since $K=D(*L_2)=*dL_2$ and $v=d(*L_2)=*D L_2$.

**Choices.** Work in the infinite join of coloured copies of the group as in [the group-chain construction](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows). One can extend a finite assignment to a collar with fresh colours and then over a specified finite chain. Subdivide away from the prescribed boundary so each simplex meets it in a face. In particular two choices on the same cycle can each be compared to one fresh choice by triangulated prisms. Each prism has old vertices on one face only, and the fresh variables in it have distinct colours. To impose the prefix conditions assign the fresh columns in sequence, using sufficiently large poles for unrestricted first jets. For independence use codimension at least two at a given point and for simple zeros use the value and first derivative. For disjointness of two incident determinants the common $s-1$ columns are independent at every point. If the last new column lies in the shared part, the two unshared columns together with the other shared columns form an already assigned size-$s$ prefix union. Away from its zeros the two hyperplanes are distinct. At its finitely many zeros avoid both. If the last new column belongs to only one determinant avoid the zeros of the other. These are the [same incidence estimates](DETERMINANT-SYMBOLS.md#1-rows-and-moves) restricted to prefix unions. Consequently (2) on the comparisons gives choice independence. The use of group boundaries here only requires the one free coloured resolution.

**Stabilization.** In rank $s+1$ lift the flags on $X$ by adding a last coordinate, and use an unmarked first apex $e$ equal to the last coordinate vector. On $B=e*X$ take the projections only from ordinary slots. The missing projection at the apex in (2) gives, with $a=s-p$,
$$
            d L_a(B)=D L_{a-1}(B)-L_{a-1}(X)+L_a(jX).
$$
Here $jX$ has the lifted flags and $X$ on the right has the original ones. The cone makes sense on orbits because the block subgroup fixes the apex. Apply $D$ to obtain $\Phi_p(jX)=\Phi_p(X)$. For this comparison one may start with general flags of independent columns, use the [constant last-coordinate construction](RANK-TWO.md#4-pole-control-and-admissibility) on the finite lists, and then invoke choice independence. The proof uses any finite number of columns per vertex. Thus $\Phi_p$ is a linear map on stable rational homology, including on inputs presented at size $p+1$.

## 2. Tensor flags for repeated direct sums

Let $s\ge n+1$, and let $[r]$ denote the operation induced by $r$ identical diagonal blocks. We compute (3) on $[r]X$ for $1\le r\le n$. Give each colour a distinct $t_i\in k$. Use $k^r$ as the dual of the polynomials of degree less than $r$ in $z$. Let $e_{i,j}^{(r)}$ extract the coefficient of $(z-t_i)^j$ in the expansion at $t_i$. This uses Hasse derivatives, so no division by factorials is involved.

At vertex $i$ take a frame $g_i$ of $A^s$ with columns $g_{i,1},\ldots,g_{i,s}$. Assign these equivariantly. Use $A^s\otimes k^r$ with flags in successive blocks
$$
       (g_{i,1}\otimes e_{i,j}^{(r)},\ldots,g_{i,s}\otimes e_{i,j}^{(r)})
                      \qquad (j=0,\ldots,r-1).                      \tag{5}
$$
Permuting the two tensor factors by a fixed frame change makes no difference. Section 3 checks admissibility.

Write each prefix length as $a_i=s c_i+b_i$ with $0\le b_i<s$. Put $h=r-\sum_i c_i$. Projecting away all complete blocks identifies the remaining space with $A^s\otimes k^h$. Indeed the polynomials annihilating the removed jets are exactly
$$
         \prod_i(z-t_i)^{c_i}\,k[z]_{<h}.
$$
The next jet at $i$ is evaluation at $t_i$ multiplied by $\prod_{j\ne i}(t_i-t_j)^{c_j}$, a unit. Thus the remaining quotient and ordered slots depend only on $h$ and the $b_i$. In (3) we have
$$
            \sum_i b_i=sh-p-1,\qquad h\ge1 .
$$
For each such list there are $\binom{n+r-h}{n}$ choices of the complete block counts on $m=n+1$ slots. No upper truncation is needed since $\sum c_i=r-h\le r-1$.

Let $T_h$ denote the sum after removing the complete blocks, with fixed $h$ and all the allowed partial prefixes, **before** applying $D$. It uses ordinary evaluations $e_{i,0}^{(h)}$. Then
$$
           \Phi_p([r]X)=\sum_{h=1}^r \binom{n+r-h}{n}[D T_h].          \tag{6}
$$
Use the same frames and colour parameters in every term. The representatives on the right need not be separately invariant under changes of choices for this computation.

**The last coefficient.** For $h=n=m-1$ associate to the $m$ blocks the map
$$
    (A^s)^m\longrightarrow A^s\otimes k^n,\qquad
                   (u_i)\longmapsto\sum_i g_i u_i\otimes e_{i,0}^{(n)}.
$$
Its kernel consists of the vectors $(\lambda_i g_i^{-1}u)_i$ for $u\in A^s$, where $\lambda_i=\prod_{j\ne i}(t_i-t_j)^{-1}$. This follows by Lagrange interpolation in degree less than $m-1$. The evaluations span and the map splits.

In a term of $T_n$ project by $b_i$ columns per block and keep one next column. The kernel of the retained configuration is the projection onto the retained slots of the preceding full kernel **restricted to zero on all later slots**. Indeed any relation lifts uniquely on the projected independent columns. In the description by $u$, the later slots impose the last $s-1-b_i$ functionals of $g_i^{-t}$. The retained coordinates are the next functionals in reverse order, up to $\lambda_i$. Thus the Gale dual has precisely the reversed dual flags, with prefixes
$$
           b_i'=s-1-b_i,\qquad
           \sum_i b_i'=s-(n-p).
$$
Every composition of this total occurs once. The group label acts on these flags by inverse transpose, written $\tau$. The slot order has not changed. Hence, using (2) on the closed group cycle,
$$
              [D T_n]=[*dL_{s-(n-p)}(\tau X)]=*\Phi_{n-p}(\tau X).
                                                                         \tag{7}
$$

## 3. Admissibility in every characteristic

Here are details on the simultaneous generality required in (5). They matter because the same frame repeats in every block. It would be incorrect to impose general position on arbitrary subsets of those columns.

**At a point.** First use arbitrary matrix entries as variables at each vertex and then restrict to invertible matrices. After discarding complete blocks as in §2, a full prefix determinant, up to invertible factors, has columns
$$
                      x_{i,j}\otimes e_{i,0}^{(h)},\qquad
                   1\le j\le b_i<s,\quad\sum b_i=sh.
$$
The $x_{i,j}$ are independent column variables. For $h=0$ the determinant is a unit. Otherwise it is a nonzero irreducible polynomial on the unrestricted matrix space.

To prove this, label each column by one of the $s$ coordinate directions in expanding the determinant. A monomial has nonzero coefficient exactly when each direction is used $h$ times, always at distinct vertices for that direction. Its coefficient is a signed product of Vandermonde determinants. Such assignments exist by listing the blocks consecutively and cycling through the $s$ directions. These statements also hold in positive characteristic.

The determinant has degree one in each column and degree $h$ in each coordinate direction. Any factorization splits the columns between factors, and each factor must be homogeneous in each coordinate direction. Indeed degrees of the lowest and highest nonzero homogeneous components add in a product in a polynomial domain. Any two used columns can exchange different direction labels between two nonzero monomials with all other labels unchanged. Within one vertex just permute them. For two vertices put their blocks first in the cyclic assignment. Each of the two sets of directions has one outside the other, since both sizes are positive and less than $s$ and their overlap has the smallest possible size. Assign these two exclusive labels to the selected columns and exchange them. If the columns belonged to different factors the degree in a direction of one factor would change. This proves irreducibility. The determinant is not a full single-frame determinant since every $b_i<s$.

Two full prefixes differing by moving one column between vertices have distinct partial length vectors modulo $s$. When both reduced polynomials are nonconstant they therefore involve different column sets. They are nonassociate irreducibles, so their common zero has codimension at least two. To test independence at size $sr-1$, complete by one new column at a fresh parameter. Failure of independence implies that every coefficient in this new variable vanishes. These coefficients have no common nonunit factor by the irreducibility just proved, giving codimension at least two. Any shorter failure extends to such a failure by adjoining fresh columns. This argument only uses extra variables to estimate codimension.

Passing to determinant-one frames preserves the estimates and reducedness of the determinant divisors. On the invertible locus write each frame as a determinant-one frame times a diagonal matrix scaling its last column. The partial polynomials omit these last columns. Complete blocks only contribute units. Thus the relevant conditions descend along a product of split tori. Reversal and inverse transpose give the same estimates on dual flags. At a fixed affine point the prescribed group transports act by invertible frame changes, with determinant a constant, so the estimates still apply.

**On the curve.** To vary the frames over $A$, choose a product of conjugates by constant matrices of elementary one-parameter subgroups of $\mathrm{SL}_s$ with surjective differential at zero. Such a product exists since the off-diagonal matrix units and their conjugates span the trace-zero matrices. Conjugation by $I+e_{ji}$ of $e_{ij}$ gives the diagonal difference modulo off-diagonal terms, also in characteristics dividing $s$. Use two independent copies of the product multiplied together. At a given point the parameterization is smooth if either product is smooth there, so the bad parameters have codimension at least two. Take independent parameters in a space of sections with arbitrary first jets at each individual affine point. At a smooth parameter the first jets map smoothly to first jets of frames, by the differential in the derivative variables. The nonsmooth part already costs two conditions in the values.

On the frame space a double zero costs two conditions. Away from the singular locus this follows from the value and derivative of a reduced determinant divisor. Its singular locus has codimension at least two over the perfect ground field. A prescribed varying group transport acts invertibly on first jets as well. The other failures cost two conditions already in values. Varying the point on the affine curve leaves proper closed exceptional sets after taking closures of the incidence images. The vertices in each simplex use distinct colours, so the variables are independent there. The union over the required simplices, prefix choices, tensor sizes and dual flags is finite. We may therefore make all choices together.

## 4. The stable duality formula

Rational stable homology is the free graded commutative algebra on the positive $K$-groups, with multiplication by block sum, as in [the primitive projection calculation](EXTERIOR-MAPS.md#1-removing-products-before-testing-a-weight). Let $S$ act on a product of $a$ positive primitives by $(-1)^a$. Block repetition $[r]$ acts on that product by $r^a$. Both commute with $\tau$. In degree $n$ put
$$
             \Omega=\sum_{r=1}^n(-1)^{n-r}\binom{n+1}{n-r}[r]
                         =(-1)^n S .
$$
For the equality, the polynomial $r^a$ has zero finite difference of order $n+1$ for $1\le a\le n$. Evaluate on $-1,0,\ldots,n$ and use the zero at $0$. In particular $\Omega^2=1$.

The same coefficients in (6) extract $h=n$ alone. This is the coefficient identity from $(1-z)^{n+1}(1-z)^{-n-1}=1$. Substituting (7) proves
$$
                 \boxed{\quad\Phi_p(\Omega x)=*\Phi_{n-p}(\tau x).\quad} \tag{8}
$$
This holds on **all** stable degree-$n$ classes, since they admit representatives at size $s\ge n+1$ by [stability](FIRST-ORBIT.md#3-sharp-size-and-stabilization). We did not apply duality to an individual quadruple by identifying its generic frame with an integral one.

## 5. Removing the vector homology test in all weights

We first show that for every $d$-cycle $C\in P_{2,n+1}$ there exists $z\in H_n(\mathrm{GL}_2(A))$ with
$$
                    [\Gamma_{n+1} C]=\Phi_1(z)\quad\text{in }J_{1,n}.   \tag{9}
$$
The cycle itself may have a nontrivial homology class. For the proof let $G(R)=\mathrm{GL}_2(R)/k^\times$ for $R=k,A$. Use the pair $V_2,S_2$ of [the relative computation](STAR-KERNEL.md#1-complementary-minors-and-the-full-kernel), over either ring. The relative group in equivariant degree $n$ equals the ordinary degree-$n$ orbit homology since the excluded simplices have dimension at most one and the other stabilizers are finite. The full equivariant group is $H_n(G(R))$.

In the equivariant homology of $S_2$ the inclusion from $k$ to $A$ is an isomorphism. The one vertex orbit has upper triangular stabilizer modulo scalars. The additive radical has no higher contribution by the [scalar argument](STAR-KERNEL.md#3-odd-elliptic-vector-cycles-always-fill) in characteristic zero and local finiteness in positive characteristic. The unit edge orbit has the same constant monomial stabilizer with orientation in both cases. The cellular spectral sequence proves the isomorphism. Evaluation at an affine $k$-point splits the inclusion of the two full groups, hence the map on their homology is injective.

Now take the relative connecting image of $[C]$ in degree $n-1$ of $S_2$. Lift it through the isomorphism just proved. Its image in $H_{n-1}(G(k))$ is zero by injectivity. By exactness the lift is the connecting image of a relative class over $k$. Subtract that constant class upstairs. The difference comes from $H_n(G(A))$. It lifts to $H_n(\mathrm{GL}_2(A))$ since $\mathrm{SL}_2(A)\to G(A)$ is surjective with finite kernel, using square roots of constant determinants. The orbit image of the lift is computed by assigning general lines, by [the free-resolution comparison](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows). All star lists on constant configurations are zero because they repeat the same constant. A $d$-boundary changes their sum by a mixed boundary. This proves (9) in odd as well as even degree.

**Detection.** Use lower-weight vanishing as in [FIRST-ORBIT §§1–3](FIRST-ORBIT.md#1-removing-constants-at-the-spectrum-level). If $dW=dB$ with $\Gamma_m B=0$, set $C=W-B$. Equations (4), (9) and (8) give
$$
        *\Phi_{n-1}(x)=[K(X)]=\Phi_1(z)=*\Phi_{n-1}(\tau\Omega z).
$$
Here and below $z$ on stable homology maps denotes its stabilization. Lift $x-\tau\Omega z$ at size $m$. Its $K$ target lies in $dD P_{2,m+1}=\operatorname{im}(\partial\Gamma_{m+1})$ by (4). The [sufficiency argument](RANK-TWO.md#3-equivalence-for-the-prescribed-inputs) applies also to this possibly nonprimitive difference. It only uses the equations of [TORUS-CYCLES §4](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations) to kill the primitive weight-$q$ projection modulo constants.

On primitive projection $\Omega$ multiplies by $(-1)^{n+1}$. The involution $\tau$ preserves products and comes from the same size-two group on $z$. Its primitive weight-$q$ projection is already zero modulo constants by the [rank bound](FIRST-ORBIT.md#3-sharp-size-and-stabilization), since $2\le n$. Consequently the primitive weight-$q$ projection of $x$ is constant. This proves sufficiency without first finding a vector boundary for $C$.

**Necessity for a stably zero input.** Equation (4) and stability of (3) immediately give $v\in dD P_{3,m+1}$. One may also see the witness directly. On the [closed cone minus a bounding chain](RANK-TWO.md#3-equivalence-for-the-prescribed-inputs) in size $m+1$ use three markings, excluding the apex, with $W_a'=*L_a$ on the closed chain. The apex term of (2) as in §1 gives
$$
                          dW_2'=D W_3'+W,\qquad v=-dD W_3' .
$$
Take one extra spare vector at each vertex for the third marks. The [same pole bound](RANK-TWO.md#4-pole-control-and-admissibility) applies to the maximal minors in this construction, since the finite choices extend to the extra columns. This direct construction assumes a stabilized boundary. It cannot be used to infer existence without that hypothesis.

For the [universal family](FIRST-ORBIT.md#4-a-universal-test) these implications give both equivalences in the introduction. Full vanishing makes every prescribed primitive zero by localization. Conversely, at a first failure the lower weights vanish and the chosen primitive has nonconstant generic image. A repair as above would contradict detection. Here $dD P_{3,m+1}\subseteq d(\ker\Gamma_m)$ by $D^2=0$. None of these conclusions requires equality of those two subspaces on arbitrary inputs.

## 6. The elliptic sign and a terminating partial filling

Let $E/\overline{\mathbb Q}$ have origin $O$, take $n=4$, $q=2$ and let $x$ stabilize to a pure weight-two primitive. Curve inversion $\iota$ acts by $-1$ on that primitive by transfer and matrix inverse transpose $\tau$ acts by $+1$ by weight, as in [the two sign projections](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers). Take the odd representative using transported columns on a fresh copy. The two involutions commute with all the relevant operations on their respective sides. In particular $\iota$ acts on functions, while $*$ acts on integral configurations.

Now $\Omega x=-x$ stably, so (8) at $p=2$ and (4) give
$$
                 [*v]=\Phi_2(x)=-*\Phi_2(x)=-[v].
$$
This proves $v_+=(v+*v)/2\in dD P_{3,6}$ without a vanishing assumption. The other component $v_-=(v-*v)/2$ is odd for both $\iota$ and $*$. Since $*dD=-dD*$, a filling of $v_-$ may always be projected by $(1-\iota)(1+*)/4$. For $v_+$ use $(1-\iota)(1-*)/4$. Section 5 with weight one and $K_4^{(2)}(\overline{\mathbb Q})=0$ now proves the four equivalences in the introduction.

For the known component there is a terminating procedure on these promised inputs. Compute $v_+$ by complementary minors. Enumerate admissible six-tuples in $A^3$ in exhausting order and apply the indicated projector on them. Form $dD$ on each and solve for $v_+$ on the union of **all** rows touched so far and the target. Use [exact orbit tests](STAR-KERNEL.md#3-odd-elliptic-vector-cycles-always-fill) or the edge description below on the odd part. All checks use finite polynomial arithmetic. The proved membership guarantees a finite stopping index. There is no analogous stopping proof here for arbitrary $v_-$.

For an actual solution of (1) add its chain to a filling of $v_+$ to get $U_0$ with $v=dD U_0$. Then $B=D U_0$ satisfies the requested $dB=dW$ and $\Gamma_5 B=0$. The [odd vector-cycle procedure](STAR-KERNEL.md#3-odd-elliptic-vector-cycles-always-fill) fills $W-B$ and returns the signed star filling. All three steps terminate whenever the middle equation has a certified solution.

### Six function labels and opposite pairs

On an ordered quadruple record the six nonzero functions $p_{ij}$ up to **individual** constant factors, with the original slot ordering. In the odd calculation this fully determines the configuration.

Indeed the three products on opposite pairs satisfy the Plücker relation. If all three are proportional then every minor is constant. Indeed a zero of a nonconstant minor would force a zero on a different partition sharing a slot, contrary to disjointness. With all minors constant the first two columns are a basis and the others have constant coordinates in it, so $\iota$ fixes the configuration. Discard these rows. In every remaining case the products span a plane over $k$ and have a unique relation up to scale.

Suppose two actual quadruples have the same six labels, with ratios $c_{ij}$ between their minors. Uniqueness gives
$$
                 c_{12}c_{34}=c_{13}c_{24}=c_{14}c_{23}.
$$
Hence $c_{ij}=u_i u_j$ for constants, by choosing $u_1^2=c_{12}c_{13}/c_{23}$ and $u_j=c_{1j}/u_1$. After these slot scalings the generic change of frame has determinant one and lies over $A$. At every affine point some pair is a local basis by disjointness, so the change and its inverse are regular everywhere there. This proves the claimed classification on actual rows.

The involution $*$ interchanges opposite edge labels. A nonconstant configuration is fixed as an oriented orbit by $*$ **if and only if at least one pair of opposite minor labels agrees**. For sufficiency, composing $*$ with a double transposition of the slots can swap just the chosen pair of opposite labels and leave the other four in place. The slot permutation is even. Conversely the generic cross ratio is nonconstant and unchanged by $*$. Any slot permutation matching the two configurations must act trivially on that cross ratio. The six rational transforms of a nonconstant cross ratio are distinct, so the permutation belongs to the Klein four group of double transpositions and the identity. After composition with $*$ at least one opposite pair is swapped without changing its labels. This also rules out odd slot stabilizers in the nonconstant case.

**Consequence.** In forming the left side of (1) discard all such matched rows. In particular every prescribed odd input supported on these rows has a terminating repair, even with no common labelling between its quadruples. More generally the same holds when all the remaining terms pair under $*$ with equal oriented coefficients. These conditions concern the **collected** $v$. An unmatched quadruple on its own need not be a cycle.

The entire remaining equation can be written on the signed part of a three-term complex
$$
 P_{3,6}^{\,\iota=-1,*=+1}
 \xrightarrow{\ dD\ }
 P_{2,4}^{\,\iota=-1,*=-1}
 \xrightarrow{\ \Gamma_4\ }
 \mathcal F_3^{\,\iota=-1}.                                         \tag{10}
$$
In the middle the two outgoing tests agree up to sign and the rank-two triangle identification by $*d=D*$. A column is obtained from the twenty triple minors $t_{ijk}$ of six rank-three vectors. Project by $i$ and delete $j\ne i$, with sign $\epsilon(I,i)\epsilon(I-i,j)$. The remaining six labels are $t_{iab}$ on the four surviving slots. Across the thirty choices include both involutions with the prescribed signs. The inclusion of the prescribed targets in the middle kernel follows from (2). Exactness there on those targets is the unsolved assertion. The proof does not give a dimension bound on their span.

## 7. Exact checks

Run

~~~sh
python3 -IB roadmap/odd_star.py --full --engine ../Riemann-Encabulator-2
~~~

The [script](odd_star.py) uses the [RE2 exact linear and relative image routines](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d6bd63f748196c6728807f4a00d954a2ed86b5ff/verification/check_relative_image.py). The source pin is the alpha.9 tree. The finite computations check the formulas. The stable homology comparisons use the proofs above.

- **Differences.** For degrees 4 through 12 recover the coefficients of $\Omega$ from the powers $r^a$ by rational elimination. Check both the signs on products and that only $h=n$ survives in (6). In degree four the coefficients in increasing order are $(-10,10,-5,1)$, giving $-1$ on primitives.
- **Prefixes.** At the prime $2147483647$, use five frames of size five and five distinct nodes. The full run checks all $126,1001,3876,10626$ prefix determinants in ranks $5,10,15,20$ against the complete-block factorization. It includes the order sign on moving the complete blocks first, the product of frame determinants, the confluent Vandermonde factor $\prod_{i<j}(t_j-t_i)^{s c_i c_j}$ and the next-jet factors of §2. For the confluent factor take successive polynomial basis elements given by the products of the preceding linear factors with nodes repeated by their multiplicities. This monic triangular change gives the displayed determinant by evaluating the first surviving jet. In rank 20 the code also checks one common signed complementary-minor ratio on all full prefixes using at most five columns per block, constructing the kernel directly from the reversed dual frames. These are arithmetic identities at a point.
- **Opposite pairs.** On $y^2=x^3+17$ use the coordinate basis, $(f,g)$ and $(g+c,u)$ with $f=1+x+y$, $g=5+2x+3y$, $u=7+3x+5y$. For $c=0$ one opposite pair agrees and the joint odd projection has empty support. For $c=1$ it has four terms. The checks include disjointness at common vertices and all permutations with signs.
- **Projected repair.** Use the [450-row input](STAR-KERNEL.md#7-exact-replay). Apply $(1-\iota)(1-*)$ to its quadruples and $(1-\iota)(1+*)$ to its 21 rank-three columns before $dD$. The unnormalized factors avoid dividing both sides by four. Rebuild the latter by swapping the roles of the projected and deleted indices on complementary triples. The script checks the two orders give the required signs, both outgoing maps vanish, all 1,800 target rows are recovered and 360 exterior rows cancel. The 21 columns have rank 21, with exterior rank 20. Removing the first column or using the other target sign fails in that list. The underlying group chain is a boundary by construction.

**What is left.** Prove (1) for every prescribed odd elliptic input, or give an independent vanishing argument. For arbitrary curves and weights prove the single mixed inclusion of §5 on the first-failure inputs. [The joint projection](PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation) permits keeping only elliptic rows generating the function field with no constant vector in the row plane. The repeated-block comparison solves the complementary sign and eliminates a separate homology test. It gives no general generation result for the surviving sign.
