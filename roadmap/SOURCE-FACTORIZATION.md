# Correcting a whole source complex at once

28 December 2026 · Research proofs for review · [Flag calculation](source_factorization.py) · [Group cycle](source_torus.py)

Use the [first-failure setting](FIRST-ORBIT.md#4-a-universal-test) with $n\ge 2q\ge4$, $m=n+1$, $k$ algebraically closed, a smooth pointed projective curve $(C_0,O)$ and $A_0=k[C_0-O]$. All chains have finite support and rational coefficients. Capital $C$ below denotes a matrix of corrections.

**Proved here.** The corrections preserving the last deletion admit a local presentation. At a fixed determinant, after two elementary families of relations, the remaining space is exactly an exterior power. We give a source factorization on families with matching cofactor data, including rational mixtures and repeated exterior labels. Two explicit group boundary equations impose the primitive and weight restrictions in every characteristic.

**Open.** We have not proved the factorization on the entire indicated source kernel. Section 6 identifies the precise unrestricted dual statement. Neither the elliptic case nor rational Beilinson–Soulé vanishing over fields is claimed.

**Further reduction.** [A single new determinant](COMMON-SOURCE.md) suffices for the source in the function version. Its correction can be recovered from a kernel on the other determinants.

## 1. The source and the actual rows

A top source simplex $U$ is an ordered list of $m$ coloured vertices, modulo simultaneous change of frame. Use [the free model and vector choices](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows) on any finite subcomplex. Its determinant row at $f$ has the $m$ kernel coordinates, taken as unit lines on the zero set $Z_f$. Keep every rank. Write $b$ for the sum of these arrays, or a preparation made linearly on the source columns. The input to the lifting equation is the actual deletion $\delta b$.

In the [flag model](FLAG-TRANSFERS.md#1-the-flag-lifting-equation) use $\Pi$ for the residue projection, $L=d_1$ and $J=d_m$ for the two end panels. Impose every intermediate equation. Work only with the allowed flags there. The elliptic application uses sufficiently general preparations stopped at order $m+1$, including the two partial lifts of [§7](FLAG-TRANSFERS.md#7-both-partial-solutions-inside-the-elliptic-window). For the group criterion with no openness restrictions we use §3 below.

Write $\mathcal T$ for the zero-projection changes, always subject to the intermediate equations. Set $K_L=\mathcal T\cap\ker L$ and $K_J=\mathcal T\cap\ker J$. Two partial lifts $X_L,X_J$ with the required projection and their respective end zero give the obstruction
$$
 \omega=[X_L-X_J]\in\mathcal T/(K_L+K_J)
       \simeq L(\mathcal T)/L(K_J).
$$
Indeed $L$ induces the isomorphism by the first isomorphism theorem. Changing either partial lift changes the difference by a member of its kernel. If $X_L-X_J=u+v$ with $u\in K_L$, $v\in K_J$, take $X_L-u=X_J+v$. This also proves necessity.

Only $X_J$ is needed for computation. Choose it on **each source simplex** by lifting all $m$ columns together and taking signed faces. With $P$ as in [the transfer theorem](FLAG-TRANSFERS.md#3-all-changes-of-representatives) put
$$
 Q_f(u)=\sum_{j=0}^{m-1}(-1)^jP(f;u-j),\qquad R(U)=-L X_J(U).
$$
Here $u-j$ omits slot $j$. Two omissions give $JQ_f=0$. Each correction column is $L t$ for a specified $t\in K_J$. Store the lift $t$ as well. Since $J$, every intermediate panel and $\Pi$ retain $f$,
$$
 K_J=\bigoplus_f K_{J,f},\qquad \operatorname{im} C=\sum_f L(K_{J,f})                 \tag{1}
$$
for the full dictionary. The right sum can have intersections. Within one summand $L$ is injective, since reinserting the fixed line recovers the flag.

For a source boundary matrix $B$, including any extra rows from §5, the question is
$$
              R=CA+HB.                                                            \tag{2}
$$
Here $A$ is a coefficient map and $H$ assigns a vector on the original first-panel rows to each source boundary coordinate. Auxiliary input columns have residual zero. For $Bz=0$, add the stored transfers with coefficients $Az$ to $X_J(z)$. Equation (2) makes the first panel zero. The other equations stay exact. The [flag-to-function construction](FLAG-TRANSFERS.md#2-a-flag-solution-gives-an-actual-filling) then supplies a filling under its stated hypotheses.

**Linear criterion.** Equation (2) holds if and only if $R(\ker B)\subseteq\operatorname{im} C$. Choose a section $s$ on $\operatorname{im}B$ and extend it by zero on a complement. Take $H=Rs$. Lift each column of $R(1-sB)$ through $C$ to form $A$. The converse is immediate. This also works for algebraic direct sums by choosing bases. A finite source satisfying the inclusion needs only finitely many columns of $C$, by lifting a basis of its kernel. This argument supplies no bound on which columns suffice.

**Protected elimination.** For a finite transfer list with matrices $L_0,J_0$, take a kernel basis $N$ of $J_0$ separately at every determinant, then set $C=L_0N$. If only rows $I$ may change, use $C_I\ker C_{I^c}$. Compute the second kernel **after** combining the determinants. Its image has dimension
$$
 \operatorname{rank} C-\operatorname{rank} C_{I^c},\qquad
 \operatorname{rank} C=\operatorname{rank}\binom{L_0}{J_0}-\operatorname{rank} J_0.
$$
Both follow by subtracting kernel dimensions. Include every row touched. One can successively remove protected rows from $I$. If the full residual belonged to the image before a step, subtracting any allowed correction solving the next row leaves it in the new protected image. Gaussian elimination terminates on finite dictionaries. This does not prove that the initial image contains a prescribed residual.

## 2. Local generators and an exterior quotient

Fix $f$ with simple affine zero set of size $d\ge m$. Write $G_f=(k^\times)^{Z_f}/k^\times$. Let $V=L_D/kf$ and use evaluation into $k^{Z_f}$. We treat either of two cases.

- Evaluation is onto. This includes unrestricted poles by enlarging $D$ once for each finite calculation.
- $d=m+1$ and the image is a hyperplane with all normal coordinates nonzero.

These include both orders $m,m+1$ in the elliptic window $D=m+1$ by [evaluation and normalization](TERMINAL-FLAGS.md#2-canonical-flags-without-ordering-the-roots). At order $m$ the kernel in $L_{m+1}$ is $fL_1=kf$. At order $m+1$ the image is the residue hyperplane.

Call a list of unit lines good when every square minor through size $m$ is nonzero, wherever defined. Use oriented lists modulo simultaneous $G_f$ translation. Every good $m$-list lifts, with translation allowed. In the hyperplane case its span has a full-support normal by the maximal minors. Translate to the evaluation hyperplane and lift. Write $q(w)$ for the sum of the $Q_f$ of actual lifts in an oriented chain $w$ of length-$m$ lists in $V$. Let $\pi$ project lists to their translated residue arrays. Only lists with good evaluation enter $w$.

**Local theorem.** Every member of $K_{J,f}$ is $q(w)$ for such a $w$ with $\delta\pi w=0$. Generate a subspace $E_f$ by

1. differences $Q_f(u)-Q_f(v)$ for lifts of the same oriented residue list, with the permutation sign included,
2. the signed sum of $Q_f$ over independently lifted faces of any good $(m+1)$-list on the divisor.

Then there is a canonical exact sequence
$$
 0\longrightarrow E_f\longrightarrow K_{J,f}
 \xrightarrow{\ \kappa\ }\bigwedge^{m-1}(G_f\otimes\mathbb Q)\longrightarrow0,
 \qquad \kappa(q(w))=[\pi w].                                                     \tag{3}
$$
The last identification uses deletion homology. In particular a third family of generators is given by lifting translated $(m-1)$-cubes in good position. The statement concerns one determinant. It says nothing about independence after summing (1).

**From a flag cycle to a list.** Remove the first $kf$ from each flag, retaining the fixed determinant as a label. A member $x$ of $K_{J,f}$ is now a cycle on flags of dimensions $1,\ldots,m-1$ in $V$, with zero translated evaluation. Evaluation is injective on each occurring subspace. Choose a line inside each such subspace, equivariantly on evaluated subspaces under translation, pulling it back by this injection. This is possible by [triviality of stabilizers](FLAG-TRANSFERS.md#1-the-flag-lifting-equation). The choices on each flag can be made good simultaneously. For a test on $j$ selected spaces at $j$ points, the $l$th selected space restricts with rank at least $l$ by its minor conditions. Choose the lines successively for this test. Within a flag their dimensions differ, so no two choices are tied. Intersect the finitely many nonempty opens.

Replace the vertices by these lines, producing a list cycle $z$ with $\pi z=0$. Let $S$ sum over signed permutations of a list and take the nested spans including the final span. Then $Sz=x$. Indeed the identity order returns the flag. In another order take the least $i$ for which $i+1$ precedes $i$. Once line $i$ enters, the first $i+1$ lines already span space $i+1$. Before it enters the result also ignores space $i$. Sum using the panel missing $i$. This is the permutation argument of [the transfer proof](FLAG-TRANSFERS.md#3-all-changes-of-representatives).

Cone $z$ to a general line in $V$, obtaining $w$ with $\delta w=z$. For minors of size at most $m-1$ the evaluation image restricts onto the selected points in either case. For size $m$ this also holds, since in the hyperplane case one coordinate remains. Thus a general cone point satisfies every test. Now $q(w)=S\delta w=x$ and $\delta\pi w=0$. Conversely any such $w$ works by subdivision and two omissions.

**Independence of the class.** Suppose $q(w)=0$ and $\delta\pi w=0$. We show $[\pi w]=0$ in the full simplex of unit lines modulo translation. Work on all sublists of $\delta w$ and all their subfaces. Use a single equivariant choice of a line $a_F$ inside each occurring span $F$ as above. Write $b$ for subdivision by spans followed by this choice. It commutes with deletion. Define
$$
 h(I)=a_{\langle I\rangle}*(I-b(I)-h(\delta I)),\qquad h(\varnothing)=0
$$
with $*$ prepending a line, and repeated lines sent to zero. The cone identity gives $\delta h+h\delta=1-b$ by induction. All the intermediate lines are units. No minor condition is needed on these homotopy lists. Projected $h$ depends only on the translated input, since the evaluated choices do. Thus $\pi h(\delta w)=0$. Also $b(\delta w)=0$ **before projection**, since $S\delta w=0$. Hence $w-h(\delta w)$ is an ordinary cycle. Coning it to a unit line in the full simplex and projecting proves the assertion. This proves well-definedness even when two list expansions of the same flags share no common basis.

**Kernel and surjectivity.** The oriented complexes of good lists and of all unit lists compute the same group homology. Both augmented complexes are acyclic by coning finite supports. The translation stabilizer of an unordered finite list is finite, since it acts faithfully on its entries. Over $\mathbb Q$ the induced orientation modules are projective by averaging over these finite stabilizers. The inclusion therefore compares projective resolutions. The [abelian simplex computation](TORUS-CYCLES.md#1-reducing-the-number-of-different-rows-at-one-determinant) gives the exterior power. In particular if $[\pi w]=0$, then $\pi w$ already bounds a finite chain of good lists. Lift its faces independently as in generator 2. The remainder is generated by 1, by collecting signed orbits. A sign-reversing stabilizer is covered by the same rule with division by two.

For surjectivity, lift the terms of a good representative of any homology class. For an explicit spanning family, take the signed sum over all orders of cumulative products of $m-1$ elements of $G_f$, starting at the identity. Internal faces cancel by adjacent interchange and the ends by translation. The usual alternating bar convention sends this cube to the wedge up to a nonzero factorial. To impose goodness on arbitrary wedge factors $g_i$, write $g_i=(g_i a_i)a_i^{-1}$ and expand by multilinearity. Choose all $a_i$ generally. For each of the finitely many choices of one factor per slot, the selected elements vary independently. Their successive partial products range freely after the initial identity. The minor tests are nonempty opens, also when a column is the identity. This proves (3). Over an effective countable algebraically closed field the finite good-chain comparisons can also be found by enumeration, with termination for the zero-class comparisons just proved.


## 3. A function version without a minor hypothesis

There is a second choice of matrices in (1)–(2). This version allows unrestricted poles and works directly on all the original group inputs. It uses no rank projection, no goodness condition and no stable vanishing assumption.

Use the [function lists](RANK-TWO.md#1-two-operations-on-lists) $\mathcal F_l$ of length $l$ with simple disjoint affine zero sets. Functions are taken up to constants. Include the constant line once. A pointed word $(f;t_1,\ldots,t_{m-1})$ has an alternating tail. Keep all actual function labels. Use these operations.

- $J$ deletes from the tail with the ordinary alternating signs starting at zero.
- $\Pi$ evaluates the tail on $Z_f$ modulo pointwise translation and column constants, keeping $f$. It is zero at a constant first entry.
- $L$ compares the possible first entries of a common unordered $m$-set. Fix an order on the set, order each tail accordingly and multiply its coefficient by $(-1)^i$ if the first entry had position $i$. Output each adjusted coefficient minus the adjusted coefficient at position zero, skipping the zero position.

Thus $\ker L$ consists exactly of the images of oriented function lists under
$$
 \iota_l(t)=\sum_i(-1)^i(t_i;t-i).
$$
Here $l=m$, and the analogous identification at $l=m-1$ gives $J\iota_m=-\iota_{m-1}\partial$. The maps $\iota_l$ are injective. Also $\Pi\iota_m=R_{m-1}$ in the notation of [the torus comparison](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations).

Write $Q_f(u)=(f;\partial u)$ for a length-$m$ tail before deletion. Given any projective determinant row, lift it by choosing actual functions $u_i$ with the prescribed values, simple zeros and disjoint divisors, also disjoint from $Z_f$. One can interpolate the values and arbitrary first jets at each further affine point using a sufficiently large pole bound. The bad double-zero and common-zero conditions each cost two equations at a moving point of a curve, as in [projective elimination](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations). Take $X_J=Q_f(u)$. Ignore a constant determinant. This gives $\Pi X_J=\delta b$ and $JX_J=0$.

Let $K_{J,f}$ now be the pointed words at $f$ killed by $J$ and $\Pi$. The three families of §2 generate them with unrestricted lifts. Indeed cone the tail cycle to a fresh function to obtain $w$. Then $\delta\pi w=0$ directly. Two such $w$ differ by an ordinary cycle bounding by another cone, so the projected class is independent. Use all unit lists in the argument of §2. Include single $Q_f$ columns projecting from a list with repeated residue lines, since that oriented list is zero. At a constant first label every $Q_f$ is itself allowed. This convention handles determinants with fewer than $m$ zeros too.

Consequently (2) on a given kernel is equivalent to the [full equation](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations)
$$
                 \partial d=0,\qquad R_{m-1}d=\delta b.                         \tag{4}
$$
In one direction take the adjusted pointed chain, read off $d$ using $\ker L$, and use the two identities for $\iota$. Conversely $\iota_m d-X_J$ is in $\bigoplus_f K_{J,f}$. This establishes both directions without claiming that the two finite dictionaries in §§2 and 3 coincide.

## 4. A source formula with matching cofactors

Here is a sufficient geometric condition for (2) with the actual group boundary alone. This condition permits arbitrary overlaps between the supports of different source columns. The inputs may also be taken on the flag side when all indicated lists satisfy the minor tests there.

For a list $t$ of $m+1$ admissible functions one has
$$
                    \sum_{i=0}^m(-1)^i LQ_{t_i}(t-i)=0.                       \tag{5}
$$
Indeed the pointed sum before $L$ is $-\iota_m\partial t$, by the two orders of omission. For flags it is the negative of the sum of the signed full flags on the boundary of $t$. Swapping the first two entries cancels the first panels.

Write the matrix of assigned vectors at a source simplex $U$ as $M$. Choose an extra vector $a$ and take $t$ to be the ordered maximal minors of $(a,M)$, omitting one slot at a time. Individual signs of functions have no effect. Require the simple disjoint divisor conditions and full fibre independence for every $m-1$ vectors. Then $t_0=f_U$. At each zero of a minor the remaining minors give, up to signs, the kernel of the corresponding face by cofactor expansion. Thus $Q_{t_0}(t-0)$ has the prescribed projection, and
$$
 D_{U,i}(a)=Q_{t_{i+1}}(t-(i+1))
$$
lifts the signed deletion of the array of $(a,U-i)$, ordered with $a$ first. The external sign of this lower simplex will be $(-1)^i$. The same formulas hold at a constant label using §3.

**Which cofactor lists occur.** For a nonconstant $f=\det M$, every simultaneous lift of the prescribed full residue list by admissible $u_1,\ldots,u_m$ occurs projectively. Rescale its columns by constants so that $u(P)$ spans $\ker M(P)$ for each $P\in Z_f$. The vector
$$
                           a=M u/f
$$
is regular away from $O$, since $f$ has simple zeros and $Mu$ vanishes there. Cramer's rule gives $\operatorname{adj}(M)a=u$. Thus the other maximal minors are exactly the requested functions up to sign. At every affine point at most one maximal minor of $(a,M)$ vanishes. This also proves independence of each $m-1$ columns, since a dependence would kill both maximal minors containing them. This converse does not say that the choices around different simplices can be made compatible.

Allow finitely many choices at each $U$ with rational weights summing to one. Write $Q_U^a$ and $D_{U,i}$ for the weighted sums at the original and the other determinants. Require the following **face condition**. For each oriented source face $F$, all incidences $F=U-i$ have the same $\Pi D_{U,i}$ after transport to $F$, with orientation understood. The projected sums may involve several determinants. No equality of lifts or privacy of labels is required.

**Factorization theorem.** Choose $D_F$ from any one such incidence. Define
$$
 H(F)=-L D_F,\qquad
 T_U=Q_U^a-X_J(U)+\sum_i(-1)^i(D_{U-i}-D_{U,i}),                              \tag{6}
$$
where $D_{U-i}$ denotes the chosen $D_F$. Then $T_U\in K_J$ and
$$
                 R(U)=L T_U+H(\partial_{\rm gr}U).
$$
All summands in the differences are $J$-closed. Projection kills the differences by the cofactor identity and the face condition. Equation (5) gives $LQ_U^a=\sum_i(-1)^i LD_{U,i}$. This proves the formula including its sign. One can use the $T_U$ as correction columns directly. For a finite catalogue of choices the matching problem and the requirement that weights sum to one are rational linear equations. Solving them and applying (6) terminates. Failure of that system excludes only the proposed choices.

**A family in all ranks.** If the identifications transport the chosen extra vectors projectively across the faces, the cofactor data match. For example take a group fixing a free direct summand line and use its generator for $a$. Choose the other vectors generally, in a free coloured model for the subgroup. A basis beginning with $a$ exists by determinant classification. Coning by that first vector is compatible up to scalar. The remaining independence and simple-divisor conditions follow by the [vector construction](DETERMINANT-SYMBOLS.md#1-rows-and-moves), starting with that vector and imposing the conditions on all sublists. The same proof allows a finite invariant collection of such lines with uniform weights, by imposing the finitely many tests separately. This statement concerns the function version. It puts no upper bound on the preparatory poles.

**Limits of the formula.** General extra vectors exist on individual simplices. That argument imposes no equalities between the projected cofactor sums of two occurrences of a face. Choosing one common vector in unrelated local frames would lose the group action. The theorem does not assume that the given class already bounds, and does not establish the face condition for general primitive inputs.

## 5. Encoding the actual primitive restriction

There is a small way to impose the source restriction by adding group boundary columns. It avoids testing stable zero. Work with the ordinary coloured group chains for $G_s=\mathrm{GL}_s(A_0)$. Use
$$
 M=\max(2m,\tbinom m2),\quad
 i(g)=g\oplus I,\quad D(g)=g\oplus g\oplus I,\quad W(g)=\bigwedge^2 g\oplus I
$$
padded to size $M$. Apply them vertex by vertex, retaining colours. Write $\alpha=m-2^{q-1}$. On one $n$-chain $x$ at size $m$ and two $(n+1)$-chains $y,z$ at size $M$, put
$$
 B(x,y,z)=\left(\partial x,\ (D-2i)x-\partial y,\
                         (W-\alpha i)x-\partial z\right),\qquad
 R(x,y,z)=R(x).                                                                  \tag{7}
$$
Use all the rows in each block. The symbol $M$ in this section denotes a rank.

**Lemma.** The projection of $\ker B$ to $x$ consists exactly of the cycles stabilizing to a primitive of weight $q$, including zero. For this assertion the two higher chain spaces are unrestricted.

By [stability](FIRST-ORBIT.md#3-sharp-size-and-stabilization) size $M$ is stable. On the free graded commutative rational homology algebra, $D$ acts by $2^t$ on a product of $t$ primitives, by the diagonal followed by addition. Thus $D-2i$ selects precisely the primitive kernel in positive degree. On primitives the [exterior power formula](EXTERIOR-MAPS.md#1-removing-products-before-testing-a-weight) gives $W=m-\psi^2/2$, so on weight $w$ it is $m-2^{w-1}$. The distinct rational eigenvalues give the assertion. Equality in homology is exactly the existence of finite $y,z$. In the elliptic case $m=5$ and $q=2$, the common target rank is ten and $\alpha=3$. The sign is positive.

**Quantifiers.** For (7) take any finite complex of original coloured simplices, with admissible choices, and finite lists of the two kinds of auxiliary simplices. Use §3 and allow the correction columns to depend on this data. The following universal assertion is equivalent to rational Beilinson–Soulé vanishing for fields under the repository comparisons.

> For every such finite source in the [first-failure range](FIRST-ORBIT.md#4-a-universal-test), there is a finite list of corrections such that (2) holds on all its columns.

For sufficiency, take a first failure in a fixed characteristic, of least weight and then least transcendence degree for the failing pair. The cited reduction gives a nonconstant pure class and a rank-$m$ lift. Include finite $y,z$ witnessing (7). Equation (4) and [the torus criterion](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations) kill its primitive class modulo constants, a contradiction. Conversely full vanishing implies stable zero for these pure classes by localization. [Determinant detection](DETERMINANT-SYMBOLS.md#3-detecting-the-full-change-of-rank) then gives the projected evaluations and deletions. Taking $\delta$ and coning as in the torus criterion gives (4) for each element of a finite kernel basis. Unite the lists and use §1. Stable zero enters only this necessity direction.

For an individual elliptic curve over $\overline{\mathbb Q}$ in weight two and degree four the same argument gives the equivalence for that curve, since lower-weight vanishing holds and the degree-four constants vanish. This statement uses the unrestricted function version. Restricting the two auxiliary lists can make a finite test vacuous.


## 6. Which separating functionals can survive

Use the unrestricted function version. A separator for an input means a rational linear functional $\ell$ on the first rows with $\ell C=0$ and $\ell R(x)\ne0$. All algebraic functionals are allowed. There is no boundedness or finite-support hypothesis. We give an equivalent description by functions of residue arrays.

For each nonconstant $f$ take a rational functional $\phi_f$ on oriented length-$m$ lists of unit lines on $Z_f$ modulo translation. Set $\phi_1=0$. Require both conditions.

1. $\phi_f$ kills every deletion cycle in coinvariants. Equivalently it kills the boundaries of length-$(m+1)$ lists and all translated cubes of §2.
2. On every admissible list $t$ of $m+1$ functions,
$$
                \sum_i(-1)^i\phi_{t_i}((t-i)|_{Z_{t_i}})=0.                     \tag{8}
$$

**Dual theorem.** On the span of $LQ_f$ the functionals killing $C$ are precisely $\ell LQ_f(u)=\phi_f(u|_{Z_f})$ with these properties. In particular failure for some pure input is equivalent to such a family having nonzero pairing with that input.

Indeed the differences of lifts and the local generators give condition 1 and well-definedness. Equation (5) gives condition 2. Conversely define the value on each $Q_f$ by the rule above. Relations between the $Q_f$ at a fixed label have zero actual tail boundary and therefore project from deletion cycles. The rule descends to the space of $J$-cycles, since these are all sums of $Q_f$ by coning. Its kernel contains $K_J$. A $J$-cycle in the kernel of $L$ is $\iota_m d$ with $\partial d=0$. The function complex contracts to $1$, so $d$ is a sum of boundaries of admissible lists. Now (8) gives zero. This proves descent through $L$. Extend from its image by a vector-space complement. If a target is missing, a functional separating it from the image exists by extending a basis. This uses algebraic direct sums throughout.

**A smaller reciprocity test.** It suffices in (8) to take one entry equal to $1$. Indeed the left side is a functional on length-$(m+1)$ function lists. It vanishes on a boundary of length $m+2$ by the two orders of omission and condition 1 at each retained determinant. Apply this to the cone to $1$ on a list avoiding the constant. This argument uses the full function complex and keeps every other determinant.

**Two further restrictions.** Each $\phi_f$ vanishes on deficient lists by (8) and the [finite elimination of every deficient array](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations). Moreover a nonzero family has support in unbounded pole orders. Given an array at $f$, choose the lifts of each entry at orders above any proposed cutoff, using the interpolation argument of §3 with nonzero leading coefficients. If the family vanished there, (8) would give zero on the original array. This also explains the limitation of a finite negative certificate.

Let $c_\phi$ be the class on $G_m$ defined by evaluating $\phi$ on the projected determinant sum. This is well defined by (8) and [the comparison on group chains](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows). For each finite cycle one can choose its own admissible vectors. Changes are sums of evaluation relations. Rational cohomology with trivial coefficients is the full algebraic dual of rational homology, by splitting vector spaces.

The exact remaining assertion for (7) is
$$
 c_\phi\ \in\
 (D^*-2i^*)H^n(G_M;\mathbb Q)
     +(W^*-\alpha i^*)H^n(G_M;\mathbb Q)
 \quad\text{for every family satisfying 1 and 2}.                              \tag{9}
$$
In fact a linear form vanishing on the joint kernel factors through the image of the two maps together, then extends to the two target spaces. The converse follows by evaluation. The sign $\ell R=-\phi(b)$ has no effect on membership. This identifies the cohomology statement that would prove the missing inclusion. The eigenvalues alone say nothing about (9) on their common kernel.

**A restriction on possible diagonal arguments.** A linear combination of group operations whose restriction to every selected primitive is already zero cannot yield a nonzero scalar there just from the two eigenvalue calculations. In particular $W$ and $3i$ agree on the elliptic primitive component. An identity giving the opposite sign would require a separate calculation on the actual residue functionals. We have no such identity.

## 7. Exact replays

Use the [RE2 relative image checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d8aec001050055fcd77eca3ce668f6d3580a2c91/verification/check_relative_image.py). From the repository root run

~~~sh
python3 -IB roadmap/source_factorization.py --full --engine ../Riemann-Encabulator-2
python3 -IB roadmap/source_torus.py --engine ../Riemann-Encabulator-2
~~~

**A source boundary in the elliptic window.** Use the [six-function construction](FLAG-TRANSFERS.md#6-a-finite-failure-of-separate-solves) with $t=(h,p_{01},\ldots,p_{05})$. Realize its six vertices by the coordinate vectors in $A_0^6/A_0t$, a free rank-five module by [determinant symbols](DETERMINANT-SYMBOLS.md#1-rows-and-moves). The six top sources are the facets, with boundary rows their fifteen common faces. Their determinant labels are $t_i$ up to constants, with kernel coordinates $t-i$ on that divisor. This is a genuine coloured boundary. The vector assignment need only match the six chosen coloured vertices and their translates. At $h$ replace the row by the other five faces of the augmented list, with signs preserving its deletion. This changes its lifted $Q$ by the signed sum of the fifteen transfers. The projection is checked by the representative identities.

The [script](source_factorization.py) computes $A,H$ column by column, checks every coefficient of (2) and recovers the full signed flag apartment, including the first label at $h$. The residual has 720 coordinates. The union of the two panels of all transfers and the original residual columns has 2,268. Protecting even one nonzero coordinate of the residual in addition to the entire exterior forces the confined correction dimension down from one to zero in this pool.

| Pool | $\operatorname{rank}L_0$ | $\operatorname{rank}J_0$ | Joint rank | $\dim L_0(\ker J_0)$ | Factorization |
|---|---:|---:|---:|---:|---|
| All 29 | 28 | 28 | 29 | 1 | Yes |
| Omit the shared transfer | 28 | 28 | 28 | 0 | No |
| Omit one of the 14 other original transfers | 27 | 28 | 28 | 0 | No |
| Omit one of the 14 additional transfers | 28 | 27 | 28 | 1 | Yes |

For the last two rows the script checks the ranks and membership for every deletion. The source kernel is one-dimensional. For the shared omission it also checks a normalized separator. This refutes only the inference from individual ranks in a finite pool.

**Elimination control.** The full script with the engine also checks 600 deterministic small rational systems. The independent block rank test is $\operatorname{rank}\begin{pmatrix} B&0\\ R&C\end{pmatrix}=\operatorname{rank} B+\operatorname{rank} C$. Project the block image to the first coordinate and its kernel is $R(\ker B)+\operatorname{im} C$ on the second coordinate. The two tests agree on 128 negative and 472 positive cases. These are software controls.

**Auxiliary boundary control.** The group elements at colours $i=0,\ldots,5$ are $\operatorname{diag}(2^i,1,1,1,1)$. Choose the vector assignment at each colour so this vertex receives the indicated coordinate vector. The four auxiliary simplices in the two blocks of (7) are the images of the entire simplex under $(D,i)$ and $(W,i)$ respectively. The resulting matrix has ten columns, 39 rows and rank nine. Its kernel has auxiliary coefficients $(1,-2,1,-3)$ for the oriented boundary. Removing the last auxiliary column makes that kernel zero. Both the positive and the negative pool are tested with the full kernel.

**Independent cochain check.** The [solver development revision](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/44533be79585ba3bffae23d3e767a6ac1b4ba25b) includes [homotopy equations](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/44533be79585ba3bffae23d3e767a6ac1b4ba25b/companions/solver/src/homological.rs). With that revision in a separate directory and its Cargo dependencies available, run

~~~sh
root=../RE2-solver-63
cargo build --offline --locked --release --manifest-path "$root/companions/mcp/native/Cargo.toml" --bin encabulator-solver
python3 -IB roadmap/source_factorization.py --full --engine "$root" --solver-root "$root"
~~~

The source complex has $B$ in degrees $0,1$ and the target has $C$ in degrees $-1,0$. The map is $R$ in degree zero. A null homotopy is exactly (2). Restrict the boundary coordinates to pivot rows injective on $\operatorname{im}B$ and the target coordinates to pivot rows injective on $\operatorname{im}[C,R]$. The script checks both ranks, submits the actual matrices to Rust, verifies the returned evidence with the [independent checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/44533be79585ba3bffae23d3e767a6ac1b4ba25b/verification/check_solver_homological.py) and lifts the positive result to every original row. The restricted pool is certified nonhomotopic. The optional native command uses the development checkout. The standard workflow runs the rational checks with the pinned release checker.

**Torus generator.** At the split sextic of the [translated four-cube](TRANSLATED-GLUING.md#5-a-four-cube-with-incompatible-representatives), form the sixty paired transfers on actual flags. Independent column constants are removed by cross ratios at the six points. The last-deletion rank is 59. Its one relation has 2,880 flags and 2,880 surviving first rows. The fourth exterior coefficient 24 from the same cube detects its image in (3). Thus this block cannot be built just from the first two families at that determinant.

**A nonbounding source.** The [second script](source_torus.py) works over $y^2=x^3+17$ in the unrestricted function version. Use the four commuting diagonal matrices with a single entry $2,3,5,7$ respectively in the four different slots, all other entries one. For each permutation take the successive products starting with the identity, with permutation sign. Use all five starting colours $r$ with vertex colours $r+j$ modulo five at step $j$. These are oriented lists of distinct colours, ordered along the path. Deleting internal vertices cancels by adjacent swaps. The end terms pair by a cyclic shift and simultaneous translation, shifting the starting colour by one. The script constructs the actual group face keys and verifies the signed boundary.

The four prime valuations on rational determinant values extend to rational linear forms on $k^\times\otimes\mathbb Q$ by extending a basis. The determinant of the four differences from the initial vertex in these coordinates is an invariant cocycle by alternating multilinearity, or the boundary formula for affine volume. Its pairing is 120, so this group cycle does not bound. Doubling a block doubles every determinant valuation. The pairing is therefore multiplied by $16$. The pairing with $(D-2i)x$ is 1,680, so this class fails the primitive test in (7).

The matrices fix the fifth vector. The assigned coloured columns use integral linear combinations of $1,x,y$. The original residual is built using separate extra vectors $e_4+(11+j)e_5$ for top simplex number $j$ starting at one. Use $e_5$ for (6). The script checks simple disjoint divisors by good reduction and compares projective ratios by exact polynomial remainders. There are 120 source simplices, 300 identified faces and 420 independent correction columns. The residual has 2,400 entries. Formula (6) leaves 3,600 pointed terms with both ends zero. Reading off one coefficient per list gives a 720-term function chain with zero boundary, checked again by ordinary deletion. A second calculation solves from the matrices alone, and checks its lift on every row. Reversing a coefficient sign and removing the correction family are negative controls. This tests matching across a nonzero homology class, without claiming a nonzero primitive.
