# A small pole window for the primitive test

27 December 2026 · Research proof for review · [Targets](SIMULTANEOUS-DESCENT.md) · [Relations](COMPARING-LIFTS.md) · [Replay](pole_window.py)

Fix an algebraically closed field $k$, a smooth connected projective pointed curve $(C,O)$ of genus $g\ge1$, and $A=k[C-O]$. Use rational chains. Fix $n\ge 2q\ge4$ and put
$$
          m=n+1,\qquad r=m+1,\qquad a=mg,\qquad B=(m+1)g.
$$
Use [the projected presentation](PROJECTIVE-SYMBOLS.md). The degree of each function is its pole order at $O$. In a projected equation keep every row of rank $m$ in the target and in all moves.

**Result.** In [the universal first-failure test](FIRST-ORBIT.md#4-a-universal-test) the *residual* equation can be taken to have targets at degree $a$ and moves through degree $B$. In genus one the residual equation can instead be restricted to degree-$m$ deletions and the [sharp relations](SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher). For $n=4$ these are five-point deletions and thirty-row relations realized through order six.

The reduction to the residual equation uses higher orders. We bound neither the number of preparatory moves nor the number of terms in a residual solution uniformly here. We prove that **if the stable class is zero**, the small equation is soluble for general choices at all sufficiently large initial twists. This necessity direction does not assume an original filling by general moves. Sufficiency uses only actual signed identities. The assertion that every prescribed input passes the small equation is still **open**.

## 1. The test and its quantifiers

Use a finite coloured cycle representing $x\in H_n(\mathrm{GL}_m(A))$ as in [the bounded construction](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves). On a simplex the corresponding normalized vertex lattices lie in one period. The cycle stabilizes to a pure weight-$q$ primitive. It suffices to do the following.

1. Choose a sufficiently large integral twist $N$ and an admissible assignment of sections with that twist. For every top simplex append a column at its determinant and solve the resulting deletion for the original row.
2. On each other face descend using actual evaluations of §1 of [single-degree descent](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set), decreasing the degree by one at every step to $a$. Keep the signs and **all** the children. Call the resulting sum $T$.
3. Require a finite filling of $T$ through $B$, or use the two indicated families in genus one. Include all exterior rows of this last equation.

For sufficiency it is enough that **some** such assignment, appended columns and trees work, with no generality requirement. For necessity we prove the stronger general-choice assertion in §5. In particular one need not test an unspecified open condition to verify a positive certificate. One may enumerate the finite choices jointly on effective countable inputs. This is a search for witnesses, with no claim of termination in the absence of a witness.

Write $Q$ for the quotient through $B$ of [the comparison theorem](COMPARING-LIFTS.md), or for its smaller genus-one presentation. Write $\rho$ for the value of a general row there. It respects iteration of general descending evaluations. In the first version if a tree continues from $B$ to $a$, these last moves already hold in $Q$.

## 2. One high function with a large gap

We first extend the [signed comparison](COMPARING-LIFTS.md#2-the-signed-identity-and-mixed-orders). Use $L_t=H^0(\mathcal O(tO))$. Consider a general evaluation on
$$
          (f,v_1,\ldots,v_m),\qquad \deg f=h,\quad
          \deg v_i=d_i<h,\qquad \max d_i-\min d_i\le1 .
$$
Put
$$
             \lambda=h-\sum_{i=1}^m(h-d_i+g-1).
$$
**Lemma.** For $\lambda\ge2$ all its rows lie in the domain of $\rho$ and its signed value is zero. In applying this lemma we may use the identity in $Q$ for any moves through the cutoff in the chosen presentation.

If the tuple is balanced this was proved in [COMPARING-LIFTS](COMPARING-LIFTS.md). Otherwise compare it with a lift $(w_i)$ at $f$ of orders $h-1$. At $D_f$ require the list $w$ to be a common pointwise multiple of $v$. The comparison entries are
$$
                   b_{ij}=(v_iw_j-v_jw_i)/f
                         \ \in L_{\max(d_i,d_j)-1}.
$$
We need both the high parent to be general and, for each $l$, dominance of
$$
               (v_l,w_l,(b_{lj})_{j\ne l})                           \tag{1}
$$
in the indicated spaces. Here is the full interpolation verification.

**The parent.** At $D_f$ the annihilator of the possible values of $v_i$ is given by $H^0(\omega((h-d_i)O))$ divided by $df$, of dimension $h-d_i+g-1$, by residues and Riemann–Roch. Every $d_i$ is at least $\lambda+mg-1$, by the formula for $\lambda$. Thus the residual systems in the [independent-block argument](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set) have degrees at least $2g-1$. The sum of block sizes is $h-\lambda$. Exactly that argument gives dominant parent map and a vector bundle of lifts on the full-rank open. The same holds with all orders $h-1$. The two choices over the same parent therefore form an irreducible incidence over their common full-rank open. Both projections to the two lists with $f$ are dominant.

**Returning from a lower tuple.** Fix $l$, put $d=d_l$, $v=v_l$, $z=w_l$ and prescribe a general tuple $v,z,s_j$ of degrees $d,h-1,\max(d,d_j)-1$, respectively, for $j\ne l$. We will realize $b_{lj}=s_j$. The following system of rows on $D_v$ is independent, with differentials divided by $dv$ on evaluation:
$$
         \bigoplus_{j\ne l} s_j H^0(\omega((h-d_j)O))
                       \quad\text{and}\quad z H^0(\omega).            \tag{2}
$$
Indeed their total size is $d-\lambda+1\le d-1$. Each block has size at least $g$. Every $s_j$ and $z$ ranges on $D_v$ over a space containing
$$
                  W=\operatorname{im}(L_{d-1}\to k^{D_v})
                    =(H^0(\omega)/dv)^\perp ,
$$
where the last expression means the annihilator of the evaluated regular differentials. Each block of differentials evaluates independently at any subset of its size on general $D_v$, by the same residual-system argument. The complementary degree is at least $2g-1$ since the other $m-1$ blocks each have size at least $g$. Choose disjoint blocks of the stated sizes and one common spare point. In each slot specialize to a vector in $W$ supported on its own block plus the spare point and nonzero throughout that support. Such vectors exist since every $g$ coordinates give independent regular differential evaluations. Restricting to the blocks proves the rank assertion. As usual the specialization need not itself have the exact orders.

**Leading coefficients.** Use a fixed local parameter at $O$. Write $v_d,z_{h-1},s_{j,d}$ for the indicated pole coefficients, allowing $s_{j,d}=0$. Seek $p\in k^{D_v}$ and functions satisfying
$$
 \begin{array}{lll}
       f|_{D_v}=zp, & f\in L_h, & f_h=z_{h-1},\\
       v_j|_{D_v}=-s_jp, & v_j\in L_{d+1}, & (v_j)_{d+1}=-s_{j,d}.
 \end{array}                                                       \tag{3}
$$
For $d_j=d-1$ additionally require $v_j\in L_{d-1}$. This costs no extra condition because $L_{d-1}$ and $L_d$ have the same evaluation image on $D_v$. For $d_j=d$ the indicated coefficient is already zero.

To solve (3) first choose any functions with the prescribed leading coefficients. The remaining variations for $f$ are $L_{h-1}$ and for the $v_j$ have the image of $L_d$. Thus the inhomogeneous linear conditions on $p$ have rows $z H^0(\omega((d-h+1)O))$ and $s_j H^0(\omega)$ divided by $dv$. They are independent by (2). Their common homogeneous kernel contains the vector of ones since $z\in L_{h-1}$ and $s_j\in L_d$. We can therefore choose $p$ with every coordinate nonzero.

Choose the $v_j$ accordingly and put
$$
                         w_j=(f s_j+v_j z)/v.
$$
All affine poles cancel. The coefficient at possible order $h+d$ in the numerator cancels by (3), giving $w_j\in L_{h-1}$. Vary $f$ by a multiple of $v$ and update $w_j$ by the same multiple of $s_j$. The quotient $f/v$ has simple poles over the zeros of $v$, hence is separable. We obtain simple zeros of $f$ avoiding $z$ and all $v_j$, which are nonzero functions by (3). At $D_f$ the $w_j$ are the required nonzero common multiples.

For membership in the main incidence we must verify the two ranks back at $D_f$. A dependence for the first list would give
$$
       \sum_i v_i\eta_i=f\eta',\qquad
       \eta_i\in H^0(\omega((h-d_i)O)),\qquad \eta'\in H^0(\omega).
$$
Restrict to $D_v$ and cancel $p$. Equation (2) forces $\eta'=0$ and all $\eta_j=0$ for $j\ne l$, whence also $\eta_l=0$. The rank for the second list follows by the common scaling and the inclusion of regular differentials in all the first spaces. This construction lies over the full-rank open with orders bounded above. Exact orders and the remaining admissibility requirements are nonempty opens of the same irreducible incidence by parent dominance. This proves dominance in (1).

**Induction.** Use (3) of [the signed comparison](COMPARING-LIFTS.md#2-the-signed-identity-and-mixed-orders). Its first comparison tuple $(f,w)$ is general balanced. Each other one has leading entry $w_l$ of order $h-1$, up to permutation and sign. Its remaining orders are $d_l$ and $\max(d_l,d_j)-1$. They are $d_l$ or $d_l-1$. If $d_l=h-1$ it is balanced. Otherwise its new margin is
$$
                      \lambda+\sum_{j\ne l}\max(d_l-d_j,0).
$$
This is at least two. All tuples are simultaneously general by dominance. Induct on the maximum order, using the initial quotient when reached. Each original row occurs as the first face in the original order of a comparison tuple. This proves the lemma.

## 3. All but one maximal minor vary freely

Let $s=m$ or $r$. Fix $s+1$ vertex bundles $U_i$ with common affine frame and determinant supported at $O$ in that frame. Suppose
$$
                     U(-O)\subset U_i\subset U
$$
for a fixed largest one $U$. Choose sections $v_i$ independently in $U_i(NO)$, for sufficiently large $N$ depending on this finite list. Write $M$ for the matrix and $p_i$ for its signed maximal minors. Let $d$ denote their largest general pole order.

**Lemma.** The individual general orders $d_i$ are $d$ or $d-1$. After omitting **any one** minor $p_b$, the remaining ordered functions vary dominantly in $\prod_{i\ne b} L_{d_i}$.

**At the point.** As in [the projection lemma](SIMULTANEOUS-DESCENT.md#2-forgetting-one-column-of-a-group-simplex), a general square submatrix has order $sN+\deg U$ minus the corank of its values at $O$ in $U(NO)$. This uses free first-order terms after the allowed values have been chosen. Deleting one of $s+1$ vectors changes the rank of the full list of values by at most one. Away from $O$ the matrix is generally surjective everywhere by the codimension-two incidence count. Let $E$ be its image bundle, so
$$
      U((N-1)O)\subset E\subset U(NO),\qquad
      0\longrightarrow L^{-1}\xrightarrow{p}\mathcal O^{s+1}
                    \xrightarrow{M}E\longrightarrow0,\quad
      L=\det E=\mathcal O(dO).
$$
The inclusions follow from a maximal-order square submatrix at $O$. Its columns already span the image lattice there. The kernel map uses the signed minors in the given affine frame.

**Differential.** First vary all columns by sections of $E(-O)$, allowed independently. Locally the differential of maximal minors gives an exact sequence
$$
 0\longrightarrow\mathfrak{sl}(E)(-O)
 \xrightarrow{S\mapsto SM} E(-O)^{s+1}
 \xrightarrow{\mathrm d p} L(-O)^{s+1}\longrightarrow0.             \tag{4}
$$
In a local frame with matrix $(I,0)$ one obtains the entries of the last variation column and the trace of the first $s$ columns, up to signs. This proves exactness in every characteristic. Here $\mathfrak{sl}$ means the kernel of trace. We will show that variations supported only at the missing coordinate $b$ already map onto $H^1(\mathfrak{sl}(E)(-O))$ by the connecting homomorphism.

By Serre duality a covector on this last group is represented by
$$
                  \Phi\in H^0(\operatorname{End} E\otimes\omega(O))
$$
modulo scalar differentials. Indeed the trace pairing identifies the dual sheaf with the quotient by scalars, and $H^1(\omega(O))=0$. No splitting by division by $s$ is used. To compute the pairing, include the left side of (4) into $\operatorname{End} E(-O)$. The comparison exact sequence is obtained by dualizing the kernel sequence and tensoring by $E(-O)$. It has the same middle term and last map $\dot M\mapsto\dot M p$ to $E\otimes L(-O)$. The comparison on the right is $\dot p\mapsto-M\dot p$ by differentiation of $Mp=0$. Thus the missing coordinate tests the classes obtained by applying the connecting map to $-v_b t$ for every $t\in H^0(L(-O))$.

Equivalently, if $\Phi$ annihilates this test then
$$
                      \Phi v_b=\sum_i\beta_i v_i,\qquad
                      \beta_i\in H^0(\omega(O))=H^0(\omega).         \tag{5}
$$
Indeed pull the comparison sequence back along multiplication by $v_b$ from $L(-O)$, or use the following diagram. The dual kernel sequence tensored by $\mathcal O(-O)$ maps to that same comparison sequence by multiplication by $v_b$. Its connecting map lands in $H^1(E^\vee(-O))$. The dual on the left sends $\Phi$ to $\Phi v_b$ since the trace pairing with the endomorphism $v_b\otimes\ell$ gives $\ell(\Phi v_b)$. Exactness of the Serre-dual sequence gives (5).

The left side uses a matrix differential in $H^0(\operatorname{End} U\otimes\omega(2O))$ by the lattice inclusions. The [finite interpolation proof](SIMULTANEOUS-DESCENT.md#3-excluding-extra-solutions-of-3) applies verbatim with one additional column. At the first $2g-1$ points set $v_b=0$ and all $s$ other columns independent. Then follow the line filtration of $U$ at disjoint blocks of points for $v_b$. Since all bundles before twisting are fixed, sufficiently large $N$ supplies all values. This proves that generally $\Phi$ is scalar, so the covector vanishes. The asserted surjectivity of the missing-coordinate connecting map follows.

It follows from (4) that the differential hits arbitrary variations through order $d-1$ of the retained minors. To vary their leading order-$d$ coefficients as well, scale the input columns infinitesimally by constants $c_i$ with $\sum c_i=0$. This scales $p_i$ infinitesimally by $-c_i$. The omitted $c_b$ absorbs the sum, so the retained high coefficients vary independently. This proves surjectivity of the differential to the stated smooth target and hence dominance. ∎

## 4. General faces can suffice for a special deletion

Let $d$ exceed the cutoff for the chosen presentation. For a list of $m+1$ columns at one degree-$d$ determinant, suppose each of its $m$-column faces lies in a suitable dense open of $X_{d,m}$ from [single-degree descent](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set). Then the signed sum of the $\rho$ values of the faces is zero. Indeed shrink this open so that appending a general column to each face puts the enlarged list in the good locus for deletions from [the comparison theorem](COMPARING-LIFTS.md#3-reduction-independent-of-general-choices). Choose the same extra column for every face. The assertion follows by taking the two orders of deletion from the full enlarged list. Here and below one applies the identities to the arrays before rank projection and evaluates the resulting terms afterwards.

Likewise, suppose only the $(m-1)$-column sublists of an $m$-column array vary dominantly, with the determinant. The output value of the replacement by a general appended column in §1 is independent of that general column. In fact for two appended columns the difference is a sum of deletions on the $(m-1)$-column sublists with both extra columns. These are general by dominance. On a dense open in the original assignment space this comparison holds for a dense open of pairs of columns. Two general choices can then be compared by a common third one as in [the two-lift argument](COMPARING-LIFTS.md#3-reduction-independent-of-general-choices). In particular we may use special joint choices across several arrays, provided each individual array with its chosen column lies in the good open of this construction.

## 5. Applying the comparison to a genuine group boundary

Suppose $x$ stabilizes to zero. At size $r$ its class is already zero by [stability](FIRST-ORBIT.md#3-sharp-size-and-stabilization). We construct the data in the proof of [the bounded determinant criterion](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves) with different twists. The following order of choices matters.

**Choose the line before the bounding chain.** Fix the finite rank-$m$ cycle of §1 with vertex degrees in $[0,m-1]$. Choose $K$ so large that $K-\mu_{\max}(U)>2g-2$ at every vertex bundle $U$ in it. Stabilize its vertices by adding $\mathcal O(KO)$ with the standard affine frame. This gives a simplicial equivariant chain over the rank-$r$ building, using degrees in $[K,K+r-1]$ to normalize throughout that building. On the coloured model include the group elements by block inclusion. The map computes stabilization since both models over the full buildings are free and acyclic. The normalized lattices of every simplex still lie in one period. Indeed nested representatives of a building simplex can be chosen in one period and then cyclically shifted to any interval of $r$ consecutive degrees.

Choose a finite bounding chain in this free model. As in the original prism comparison, use fresh colours in the interior with a collar on the given boundary. In each simplex the variables at different colours are independent. Now twist **every** rank-$r$ vertex by $NO$, with $N$ sufficiently large for all the finitely many bundles and incidences, and choose general sections simultaneously. On the given boundary these have the form $(v_i,z_i)$ with $v_i$ the original rank-$m$ assignment at twist $N$ and $z_i\in L_{N+K}$. No upper bound on this preliminary $N$ is needed.

Attach the oppositely signed cone on this boundary with apex $e_r$, the last coordinate vector. On each ordinary marked vertex link, add one general vector at that vertex to fill the projected link by a cone in its quotient. It is an independent new section of the marked bundle, transported with the marked vertex. As in [the original link construction](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves), the marked links are cycles because the ordinary coloured vertices have trivial stabilizers. For boundary vertices the identifications on the apex cone use the original block transports, which fix the apex. No freeness at the apex is required.

Here is the list of all terms in this comparison. The signed projections of the top simplices of the closed chain are deletions. The ordinary links express the sum of their ordinary-vertex projections by evaluation moves. The remaining apex projections give the original target up to a global sign. These assertions are just alternating omission of one vertex and the cone boundary formula. Projection to a quotient by a marked vector deletes its kernel coordinate, and each determinant in the quotient is the full determinant with the marked vector restored.

1. **Top simplices without the apex.** Every face of their deletion is general by [the one-column projection lemma](SIMULTANEOUS-DESCENT.md#2-forgetting-one-column-of-a-group-simplex) in size $r$. That proof works for arbitrary fixed bundles in one period at large twist. The gap bound there only quantifies how large. Section 4 kills each such deletion.
2. **Ordinary links without the apex.** After including the new coning vector there are $r+1$ vectors of rank $r$. The evaluation functions in the quotient by the ordinary marked vector are all the maximal minors **except** the minor omitting this marked vector. By §3 these functions are general balanced. Thus the evaluation has value zero.
3. **Top simplices with the apex.** Let $f$ be the original determinant and $c=(c_i)$ the original kernel entries on $D_f$. The additional entry at the apex is represented by $-\sum_i z_i c_i$. On a fixed simplex these added values range over all of $k^{D_f}$. Indeed the square matrix of the $v_i$ from $\mathcal O^m$ to its bundle $E$ in [the projection lemma](SIMULTANEOUS-DESCENT.md#2-forgetting-one-column-of-a-group-simplex) has simple determinant. Its dual exact sequence has quotient the duals of the kernel lines on $D_f$, by the local diagonal form. Twist by $(N+K)O$. Surjectivity on global sections follows from $H^1(E^\vee((N+K)O))=0$ since $E\subset U(NO)$ and $K$ was chosen at the start. In particular the apex entry is generally nowhere zero on $D_f$, so the vector conditions with the apex hold. This deletion is exactly the replacement in §1. All its ordinary faces are general by the rank-$m$ projection lemma and the freedom of the extra entry. Section 4 permits using these correlated extra entries.
4. **Ordinary links with the apex.** The list before projecting consists of the apex and $m+1$ vectors $(v_i,z_i)$, including the new vector at the marked vertex. Let $p_i$ be the signed maximal minors of the $m$ by $m+1$ matrix of the $v_i$. If the marked index is $b$, the evaluation list in the quotient consists, up to signs, of
$$
                  H=\sum_i z_i p_i,\qquad (p_i)_{i\ne b}.             \tag{6}
$$
   The lows are general balanced among themselves by §3. Given the full matrix of the $v_i$, the $z_i$ make $H$ range over $L_{d+N+K}$, where $d=\max_i\deg p_i$. Indeed dualize the kernel sequence in §3 and twist by $(N+K)O$. The same $H^1$ vanishing as in item 3 gives surjectivity. Hence (6) is a general tuple of its stated orders. Here $d=mN+O(1)$, with the bounded term fixed by the vertex data, and the low orders are $d$ or $d-1$. Consequently
$$
            \lambda\ \ge\ d+N+K-m(N+K+g)=N+O(1).
$$
   For large $N$ the evaluation has value zero by §2, including at the row of $H$.

All vector and evaluation requirements used here are open. At ordinary vertices the projected cones can be chosen on the finitely many transported lists at once, since the additional variable is independent of each list. The one-period condition holds with the extra copy of the marked lattice. Dominance for each occurrence suffices to intersect finitely many opens in the common section space. In item 3 the unextended original array itself need not be general. Only the ordinary projections are used as direct inputs to $\rho$.

The sum of **all** ordinary projections has value zero by items 2 and 4. Those belonging to top simplices without apex already sum to zero by item 1. The rest are exactly the replacement of the original target by item 3, with the sign from moving the apex. Thus its reduced value in $Q$ is zero. The open of section assignments just used projects to a dense open of the original assignments. For each of these, replacement by independent general columns gives the same answer by §4. Every subsequent general descending tree gives that same value by the comparison theorem. Only finitely many choices are needed for a fixed twist. This proves necessity.

## 6. What remains

Full rational Beilinson–Soulé vanishing over fields makes every stable primitive in the universal test zero by [localization](FIRST-ORBIT.md#3-sharp-size-and-stabilization), so §5 applies. Conversely any successful test in §1 undoes to an actual projected solution. The [projective comparison](PROJECTIVE-SYMBOLS.md#3-restoring-deletions-and-checking-both-directions) excludes a first failure. Genus zero uses [the single pencil](PROJECTIVE-SYMBOLS.md#5-a-degree-descent-for-one-pencil). Weight one and the reduction to the indicated fields are as in [FIRST-ORBIT §4](FIRST-ORBIT.md#4-a-universal-test).

Thus the universal **existence** of the small solutions is equivalent to the original conjecture. For the elliptic weight-two, degree-four case over $\overline{\mathbb Q}$ the corresponding equivalence uses the pure primitives for that curve, since lower weights and the constant group in this degree vanish. One must still generate the terminal sums, with their actual rational coefficients, by the indicated relations. A proof that a stable boundary would yield these relations cannot itself be used to assume such a boundary.

For genus one [the terminal complex](TERMINAL-DIFFERENTIAL.md) gives a necessary cycle condition and proves generation on individual general incoming supports and some unions.

## 7. Exact checks

Run

~~~sh
python3 -IB roadmap/pole_window.py --engine ../Riemann-Encabulator-2
~~~

- **A gap of two.** On $y^2=x^3+17$ use the [seven integer rows](pole_window.py) in the two-column construction of [the comparison replay](COMPARING-LIFTS.md#5-exact-elliptic-replays). The original orders are $12,10,10,10,10,10$, so the margin in §2 is exactly two. The other lift has order eleven in each slot. There are ten determinants of order nine. Integer Plücker identities give the matches, with good reduction at 1021 checking simplicity, disjointness, ranks and the flag test. All fifteen exterior rows cancel. RE2 checks that omitting any one of the six moves loses the solution. A reversed exterior incidence fails the rational rank test.
- **Two differentials.** On the same curve over $\mathbb F_5$, take a trivial rank-$s$ bundle with $N=7$ and omit minor zero. The script differentiates the remaining maximal minors by cofactors in the basis $x^i,x^i y$ of allowed orders. For $s=5,6$ the target dimensions are $175,252$ respectively. Seed one gives deficient ranks $172,251$ and is retained as a negative control. Seeds two and five respectively attain the full dimensions. In particular the first computation works when the characteristic divides the rank.
- **Added line.** On the full-rank size-five input, use $K=1$. The map in (6) on the six extra coordinates has rank $43$ from dimension $48$, all of $L_{43}$. The rank tests are separate from the open conditions on zero divisors. No assertion that every finite-field point has these properties is used.

The comparisons in §§2–6 are mathematical arguments for review. These finite checks test individual identities and rank computations.
