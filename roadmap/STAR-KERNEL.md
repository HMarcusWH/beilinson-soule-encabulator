# The star kernel and simultaneous repair of vector boundaries

27 December 2026 · Research proof for review · [Rank-two test](RANK-TWO.md) · [Exact replay](star_kernel.py)

Use rational chains, $k$ algebraically closed, $A=k[C-O]$ as in the [universal test](FIRST-ORBIT.md#4-a-universal-test). Write $d$ for vector deletion, $\partial$ for function deletion and $\Gamma$ for the [star map](RANK-TWO.md#1-two-operations-on-lists). All sums have finite support.

**Results.** Complementary minors identify the whole star kernel modulo rank-three projections with a relative homology group. On elliptic curves over $\overline{\mathbb Q}$ in degree four we give generators using ordinary group chains in sizes two and three. Every odd vector cycle then has a terminating filling procedure. The remaining equation for an odd two-mark chain $W$ is
$$
                v=dW\ \in\ d\ker\Gamma_5.                         \tag{1}
$$
This uses only quadruples. We prove that $v$ is both a deletion and a projection, and exclude one component of the relative generators from (1). Section 5 solves the equation by finite descent for simultaneous lifts to determinant labels, in every genus and all the degrees of the test. It gives a length bound independent of the functions.

[Stable duality](STAR-DUALITY.md) subsequently removes the separate vector test for first-failure detection, restricts the elliptic equation to one Gale sign and gives a new family with terminating repair.

**Open.** We have no proof that every prescribed $v$ admits such lifts or satisfies (1). The elliptic case and full field vanishing remain open. No stabilized bounding chain is assumed below.

## 1. Complementary minors and the full kernel

For $s\ge2$ let $V_s$ be the complex of free lines in $A^s$ from [projective comparison](PROJECTIVE-SYMBOLS.md#2-why-passage-to-lines-still-detects-the-primitive). Use generators up to $A^\times=k^\times$. Test independence in each affine fibre through size $s-1$, nonzero determinant with simple affine zeros at size $s$, and pairwise disjoint zero sets of maximal minors on every $s+1$ entries. Coning any finite subcomplex by a general vector proves augmented acyclicity by the [first-jet argument](DETERMINANT-SYMBOLS.md#1-rows-and-moves).

Write
$$
      G_s=\mathrm{GL}_s(A)/k^\times,\qquad
      P_{s,l}=C_{l-1}(V_s)_{G_s},\qquad P_{1,l}=\mathcal F_l .
$$
Here $G_s$ is the indicated quotient of matrices. We do not enlarge it to all scheme-valued projective automorphisms. Use oriented simplices, so an odd stabilizer gives zero. For $l\ge3$ the rank-two space is exactly the domain of the star map modulo frame, scale and orientation relations. A vector vanishing in a fibre would violate disjointness of two incident minors.

Alongside $d$ use $D$ taking the alternating sum over slots, each time projecting all other vectors by the selected vector. The quotient is free by determinant classification over a Dedekind domain. In rank two this is $\Gamma_l$, with the determinants as functions. On rank one put $d=\partial$. On the ranges where used,
$$
             d^2=D^2=0,\qquad dD=-Dd .
$$
Pair the orders at two different slots. For two projections the final quotient depends only on the span, including the case of rank three projecting to functions.

For $s,l-s\ge2$ take the $s$ by $l$ matrix $M$ of columns. It is surjective in every affine fibre and hence split surjective over $A$. Take a basis of its free kernel, form the matrix with these basis vectors as columns and transpose. This defines the Gale involution
$$
                    *:P_{s,l}\ \simeq\ P_{l-s,l}.
$$
For $l=s+1$ use instead the list of signed maximal minors in $\mathcal F_l$. Its inverse takes the images of the coordinate vectors in the quotient by the function vector, which is unimodular by disjointness. The quotient is free. The relation has at most one zero coordinate at a point, giving the required independence.

For the other sizes, complementary minors agree up to signs and a common unit by the split exact sequence. Independence in the dual on $l-s-1$ slots is surjectivity of the kernel onto those coordinates, equivalent to spanning by the other $s+1$ columns. Adjacent maximal minors, differing by one index, correspond to adjacent maximal minors. Thus simplicity and disjointness transfer. Dualizing the exact sequence shows involutivity. Independent slot scalings become inverse scalings, and permutations retain their signs.

With slots kept in order we have $*d=D*$ and $*D=d*$ wherever both sides are defined, allowing the corank-one identification. For instance, deleting a column restricts the kernel to the hyperplane with that coordinate zero. On the dual this quotients by the corresponding coordinate functional. At corank one the same statement follows from the complementary minor formula. None of the signs on individual minors affect the orientations of the lists.

**Kernel theorem.** Set $m\ge4$, $r=m-2$, $N_m=\ker(\Gamma_m:P_{2,m}\to\mathcal F_{m-1})$. With $P_s$ graded by $l-1$,
$$
 \begin{split}
       *N_m&=Z_{m-1}(P_r,d),\\
       N_m/D P_{3,m+1}&\simeq H_{r+1}(P_r,d)
              \simeq H^{G_r}_{r+1}(V_r,S_r).                         \tag{2}
 \end{split}
$$
Here $S_r$ contains all simplices with at most $r-1$ entries and the $r$-tuples with unit determinant, with their faces. If working on raw lists add the frame, scaling and orientation relations to the kernel description.

The first two identifications are the operation identities. To obtain the last one, quotienting by $S_r$ does not change cycles or boundaries in degree $r+1$ since $\dim S_r\le r-1$. Each remaining simplex has finite stabilizer. On $r$ lines with nonunit determinant take a zero. The unique relation there has all entries nonzero. Any matrix fixing the lines multiplies each generator by a constant and must use the same constant on all by that relation. It is scalar over the fraction field. For $r+1$ or more lines use the full-support generic relation on $r+1$ of them. Setwise stabilizers therefore inject into finite permutation groups. Resolve the group and take group homology first on the relative oriented chains. All higher rows vanish rationally, leaving the ordinary orbit chains with the orientation signs. This proves (2).

This also gives independent generators. Compute cycles of the mapping cone of
$$
                  (S_r)_{hG_r}\longrightarrow BG_r ,
$$
where the subscript denotes the homotopy quotient. Use the group resolution tensored with chains on $S_r$ and the augmentation to the group resolution with trivial coefficients. Replace the target by the corresponding double complex on $V_r$. This does not change homology by augmented acyclicity and freeness of the resolution. More explicitly, lift the group chain to vertex degree, then correct its boundary against the prescribed $S_r$ part. The error at the first step has zero augmentation. Fill it by coning, then fill the resulting error in the next simplex degree, continuing up to total degree $r+1$. The errors are cycles in the simplex direction by the double complex identities. In each group degree the resolution is free, so this is ordinary coning on finitely many copies. Project the top part to orbits and apply $*$ back. Along with $D P_{3,m+1}$ these generate $N_m$. No basis of relative homology is needed. Section 4 makes the group input particularly small in the elliptic case.

## 2. A third marking and two different obstructions

Take the [coloured group cycle](RANK-TWO.md#2-a-target-computed-from-the-cycle) $X$ on $m$ slots, $m\ge5$. At each vertex choose vectors $v_i^0,v_i^1,\ldots,v_i^{m-2}$ equivariantly, general together as in that construction. Only the first four are needed through the third marking. For $1\le a\le m-2$ take all weak compositions $\sum_i a_i=a$. Project by the entire collection
$$
        (v_i^j:0\le j<a_i)
$$
and keep the ordered slots $(v_i^{a_i})_i$ in the quotient. Sum with coefficient one times the original simplex coefficient. Call this $L_a(X)\in P_{m-a,m}$. Use $L_0$ for the original tuple sum.

For each $a\ge1$ in this range,
$$
                    dL_a=D L_{a-1}.                                 \tag{3}
$$
A deletion at $i$ with $a_i>0$ agrees with the projection at $i$ for the composition with $a_i$ decreased by one. Both incidences have the sign of that slot. For $a_i=0$ the term only uses the remaining face and its marks. Those terms sum to zero by the cycle equation in the coloured group model. This uses face transports and requires no common frame on the cycle.

Set $W_a=*L_a$ for $a\ge1$. In particular $W_1=Y$, $W_2=W$ with the signs of [the two-mark table](RANK-TWO.md#the-two-mark-identity) obtained by returning the marked entries to their original positions. Taking complements in (3) gives
$$
               \Gamma_m W=\partial Y,\qquad
               v=dW=D W_3,\qquad dv=Dv=0.                          \tag{4}
$$
For $m=5$ both $v$ and $*v$ are **boundaries** for $d$, the latter by $*W_3$. Separate membership in the two images in (4) will matter below.

In every genus the exact sequence for filling $K=\Gamma_m W$ consists of two tests.

1. Find $B\in N_m$ with $dB=v$.
2. For one such $B$ require the class of $W-B$ to vanish in
$$
     H_{m-1}(P_2,d)\ \big/\ \operatorname{im}
          \big(N_m\cap\ker d\longrightarrow H_{m-1}(P_2,d)\big).
$$

Indeed the ambiguity of $B$ is precisely $N_m\cap\ker d$. After changing $B$ accordingly, solve $dZ=W-B$. Then $K=-\partial\Gamma_{m+1}Z$. Conversely a solution with that sign gives $B=W-dZ$. The second test is independent of the chosen repair. A procedure filling $d$-cycles alone would leave the first test untouched.

## 3. Odd elliptic vector cycles always fill

Let $C=E$ be elliptic with origin $O$, $k=\overline{\mathbb Q}$ and $\iota=[-1]$ acting on functions. Use superscript $-$ for the image of $(1-\iota)/2$. For the degree-four pure weight-two test we may take $X^-$ with transported marks on a fresh copy. Indeed $K_4^{(2)}(A)$ is odd by the [transfer to the rational quotient](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers) and localization. The stable primitive is unchanged. The signs throughout this section are for the **curve** involution.

**Proposition.** For even $j\ge4$,
$$
                             H_j(P_2,d)^-=0 .                         \tag{5}
$$
In particular the second test in §2 always succeeds on odd elliptic inputs in degree four.

First $H_*^{G_2}(S_2)^-=0$. Vertices have one orbit represented by the first coordinate, with stabilizer an extension of $k^\times$ by the additive group of $A$. The latter contributes no positive rows to the extension spectral sequence. Scaling by two acts by $2^a$ on degree $a$ of rational additive homology and is central in the quotient. A central element with its coefficient action induces the identity on group homology, so all those rows vanish for $a>0$. The surviving constant subgroup is fixed by $\iota$. The unit edges have one orbit represented by the standard pair, with constant monomial stabilizer modulo scalars and the permutation orientation. This too is fixed by $\iota$. Use the cellular spectral sequence and exactness of the odd projector. By the argument of (2) and the long exact sequence,
$$
                   H_j(P_2,d)^-\simeq H_j(G_2)^-\qquad(j\ge3).
$$

For the group use [Knudson, Theorem 4.3 and the paragraph following, p. 8](https://arxiv.org/pdf/math/9809173#page=8) in the infinite algebraically closed case. In positive degrees the generators come from stabilizer inclusions of split diagonal groups modulo scalars and copies of $\mathrm{PGL}_2(k)$. There are no nonsplit quadratic terms. We need the action on their **images**. By [Theorem 5.1 and its matrix identifications, pp. 8–10](https://arxiv.org/pdf/math/9809173#page=9) they are conjugate over $k(E)$ to the respective constant subgroups. The following lattice argument checks how $\iota$ acts over $A$.

Transport the lattice $A^2$ by the same conjugation. It is stable under the indicated ordinary constant matrices. In fact projective equality leaves a scalar whose square is constant by determinants, hence the scalar itself is constant. In the diagonal case the two coordinate idempotents lie in the $k$-span of the group, giving a splitting $L\oplus M$ of the lattice into invertible $A$-modules, $M\simeq L^{-1}$. In the full matrix case use the matrix units in the same span. They identify both summands with one module $L$ and the group acts on $L^{\oplus 2}$ by the standard matrices. In this case $L^2\simeq A$.

Under $\operatorname{Pic}(A)\simeq\operatorname{Pic}^0(E)$, the involution sends a line to its inverse, since $P-O$ goes to $(-P)-O$. For the diagonal action identify the two transformed summands with the old summands in reverse order. Thus the transformed homomorphism is conjugate **over $A$** to the old one precomposed with inversion on the ratio $k^\times$. On its rational degree-$j$ homology this acts by $(-1)^j$, by the exterior formula for abelian groups. For the full group use one isomorphism $\iota^*L\simeq L$ in both slots. It intertwines the constant matrices without any change. Conjugation induces the identity on group homology. These images span, proving (5), and also $H_2(G_2)^-=0$.

**Terminating procedure after repair.** Use an effective algebraic presentation of $\overline{\mathbb Q}$ and of the given curve. Project a repair to the odd part if necessary. Enumerate finite initial lists of admissible six-tuples of vectors in $A^2$ in exhausting order and solve $dZ=W-B$ by exact elimination on the union of their faces and the target. Each step is effective.

- Enumerate elements of $A$ as polynomials in Weierstrass coordinates reduced by the curve equation. Nonzero determinants, simplicity of affine zeros and disjointness are decidable by polynomial arithmetic, for instance by testing the ideals of common zeros and of a function and its differential on the smooth curve.
- To compare ordered tuples test the unique generic projectivity on the first three slots. With the first two as a basis over $k(E)$, normalize the multiplier on the first to one. The third determines the other multiplier. Check all multipliers are nonzero constants and the resulting matrix and inverse are over $A$. These checks are necessary because permitted scalings are units. Try the finite permutations, keeping signs and killing negative stabilizers.
- The system retains every exterior coordinate. Equation (5) gives a finite rational chain in this enumeration. The search therefore stops. One may project its output to the odd part.

The argument applies to the analogous cycle search in all even degrees at least four. It gives no uniform length or pole bound. In particular (1) is necessary and sufficient on the odd elliptic input, by §2 and the [rank-two comparison](RANK-TWO.md#3-equivalence-for-the-prescribed-inputs).

## 4. Which relative generators can enter the repair

Continue with the elliptic setup. Put $H=\mathrm{GL}_2(A)$ embedded in $G_3$ by $h\mapsto[\operatorname{diag}(1,h)]$. Let $\pi:H\to G_2$ be projectivization. Then
$$
       (N_5/D P_{3,6})^-\simeq H_4(G_3,H)^-.                         \tag{6}
$$
In $S_3$ every dimension is a single orbit. For a vertex the stabilizer is an extension of $H$ by the additive maps from the complement to the line. For two lines its ordered version has constant diagonal quotient modulo scalars, with additive kernel. Both kernels drop out by the doubling argument, using simultaneous scaling on the selected lines. For three lines forming a basis the stabilizer is constant monomial. Oriented permutations in dimensions one and two leave only even homology for $\iota$. Thus the inclusion of the first vertex with its block subgroup gives an isomorphism on odd equivariant homology from $BH$ to $(S_3)_{hG_3}$. Its augmentation is the stated inclusion in $G_3$. Apply (2).

**Explicit lifts.** Use pairs $(a,b)$ of finite group chains of degrees four and three, with $\partial a=i_* b$ and $\partial b=0$, where $i:H\hookrightarrow G_3$. Use the [free coloured resolution](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows) for both, with compatible colours. Assign general rank-three lines equivariantly on the finite input. On $b$ require that the assigned lists also form simplices after prepending the fixed line $e_1$. This can be imposed by the same coning argument since $H$ fixes that line. Let $A(a),A(b)$ denote the assignments. Form
$$
                    T=A(a)-e_1*A(b)\in P_{3,5},                     \tag{7}
$$
where $e_1*$ here means the oriented cone, taken before passing from $H$-orbits to $G_3$-orbits. Then $dT=0$. To see that (7) represents the comparison in (6), keep the free resolution coordinate and take the graph of the assignment in the homotopy quotient. On the subgroup part the assignment is homotopic to the constant first vertex along the indicated cones. Use the triangulated cone on each simplex, extending the free coordinate from the base by projection along the homotopy cylinder. Projecting to ordinary simplex chains gives the ordinary cone, since the base contracts linearly to $e_1$ and the constant end is degenerate. Equivalently, on chains the homotopy is $c\mapsto e_1*c$ on positive degrees with the constant vertex term at degree zero. The graph over the full resolution computes the comparison by augmented acyclicity. This gives (7) on relative orbit chains. Taking odd parts and applying the Gale involution gives generators in addition to $D P_{3,6}^-$.

**Restriction from the third marking.** In (1) one can limit (7) further to pairs with
$$
           [b]\in\ker\big(H_3(H)^-\xrightarrow{\pi_*}H_3(G_2)^-\big)
               \simeq H_1(G_2)^-\otimes\bigwedge^2(k^\times\otimes\mathbb Q).
                                                                       \tag{8}
$$

To prove this, the map $D:H_4(P_3)^-\to H_3(P_2)^-$ identifies, up to a common sign, with the relative boundary in (6) followed by $\pi_*$. Here are details accounting for the low-dimensional stabilizers. On ordinary simplex chains of $V_3$ mark a vertex and project the remaining lines, summing with incidence signs into the induced complex over all vertices. At a singleton put the **empty** simplex of its quotient in degree $-1$. Use the augmented complex of $V_2$ as target, shifting degrees by one. This anticommutes with deletion and sends $S_3$ into the corresponding augmented $S_2$ complex, since projecting a unit basis gives a unit basis. Take group resolutions, use the vertex stabilizer and project its group chains to $G_2$ by its action on the quotient. This is the marked-vertex comparison of [the change-of-rank proof](DETERMINANT-SYMBOLS.md#3-detecting-the-full-change-of-rank), now for lines. On the high relative orbit chains it is exactly $D$.

The full augmented target is equivariantly acyclic. Its relative connecting map identifies the odd relative group in degree three with odd equivariant homology of augmented $S_2$ in degree two. This last group is $H_3(G_2)^-$ via the empty simplex, since unaugmented $S_2$ has zero odd homology. On the source low complex the vertex inclusion $BH$ is an odd homology isomorphism as above. That vertex maps to the empty simplex via precisely $\pi$. Naturality of connecting maps proves the assertion.

If $B$ repairs $v$, then $T=*B$ satisfies $DT=*v=d(*W_3)$ by (4). Thus $\pi_*[b]=0$ for the **total** relative class of the repair. For (8) the homomorphism $(\pi,\det):H\to G_2\times k^\times$ is surjective with finite kernel since constants have square roots. Use rational Künneth, trivial action on constants and $H_2(G_2)^-=0$. In particular the allowed boundary classes are generated in the product space by one odd diagonal class from §3 and two constant determinant directions. Representatives can use determinant-one diagonal lifts and scalar matrices, allowing rational factors of two. Retain the condition that the specified $b$ bounds in $G_3$.

**Exact remaining equation.** On the odd two-mark inputs in degree four, it suffices and is necessary to write
$$
                 v=dD U+d(*T),                                       \tag{9}
$$
with $U\in P_{3,6}^-$ and $T$ an odd sum from (7) satisfying (8). Indeed take the class of any repair in (6) and subtract its representative. What remains is a rank-three projection. Conversely $D U+*T$ has zero star and (9) gives its entire required boundary. Apply §3. The case $b=0$ in (7) still includes absolute group cycles in size three. Nothing in the restriction (8) eliminates them. Neither a decomposition by separate faces nor a rank computed on the target alone proves (9).

## 5. A terminating descent with determinant labels

Let $I$ be a finite totally ordered set of size $N$. Use symbols $(B;R)$ with $B$ an unordered $b$-set and $R$ an oriented list of $l$ distinct elements disjoint from $B$. In the free rational space $Q_{b,l}$ on these symbols define
$$
 \begin{split}
   d(B;R)&=\sum_{i\in R}\epsilon(R,i)(B+i;R-i),\\
   D(B;R)&=\sum_{i\in R}\epsilon(R,i)(B;R-i).
 \end{split}
$$
The two operators square to zero and anticommute. We first keep every label, with no orbit identifications.

**Finite theorem.** For $b,l\ge1$ and $N\ge b+l$,
$$
  (\ker d\cap\ker D)_{b,l}=dD Q_{b-1,l+2},\qquad
  h(b,l)=\dim(\ker d\cap\ker D)_{b,l}
       =\sum_{j=1}^b(-1)^{j-1}\binom N{b-j}\binom{N-b+j-1}{l+j}.    \tag{10}
$$
No additional labels are required.

For fixed $B\cup R$ the $d$ complex is the augmented simplex on that set. Its cone $p$ takes the least element out of $B$ and prepends it to $R$ if it belongs to $B$, and gives zero otherwise. For fixed $B$ the $D$ complex is the augmented simplex on $I-B$. Its cone $c$ prepends the least element of $I-B$, giving zero when repeated. Thus $dp+pd=1$ and $Dc+cD=1$ in the degrees used. In particular $d$ is injective at $b=0$ for $l>0$.

Given $dv=Dv=0$, stop on zero. Otherwise set $w=pv$, so $dw=v$. Now $Dw$ is killed by both operators at $(b-1,l)$. Recursively find $u$ with $dD u=Dw$, using zero when $Dw=0$. Then
$$
                w'=w+du,\qquad Dw'=0,\quad dw'=v,\qquad
                t=cw',\quad dD t=v .
$$
Each call decreases $b$ and at $b=0$ a simultaneous cycle is zero. This proves (10) on images and gives the algorithm. Its output has at most $M_b(l)|\operatorname{supp}v|$ terms, with $M_0(l)=0$ and $M_b(l)=1+(l+1)(l+2)M_{b-1}(l)$. Indeed $p,c$ do not increase support, $Dw$ has expansion factor at most $l+1$ and $du$ at most $l+2$. Counting instead of expanding, $d$ on $\ker D$ at $(b-1,l+1)$ surjects onto the desired space by the construction. Its kernel has dimension $h(b-1,l+1)$. The source has dimension $\binom N{b-1}\binom{N-b}{l+1}$ by the ordinary simplex calculation. Iteration with $h(0,l)=0$ gives the formula.

**Realization.** For the $m$-slot problem take $l=m-1$ and vectors indexed by $I$ in ambient rank $s=b+m-3$. Project by $B$, keep $R$, then take the Gale dual. At $(b,l)$ this gives a rank-two tuple. At $(b-1,l+2)$ it gives a rank-three tuple. The faces $d,D$ on labels are respectively deletion and projection after Gale duality. For example, each pair minor at $(B;R)$ is the determinant on
$$
                         B\cup(R-\{i,j\}).
$$
Use the vector conditions of §1 on the ambient list. It also suffices to check the actual contracted lists in the certificate. For a base of size $a$ and residual rank $s-a$, check the determinants on the base plus each $(s-a)$-subset and disjointness on every $(s-a+1)$-subset of remaining slots. At each point some determinant in the latter list is a unit locally, showing the base is independent in that fibre. A dependent $(s-a-1)$-subset after contraction would give two zero determinants in such a list. Hence these checks suffice whenever there are at least $s-a+1$ remaining entries.

The following are two ways to use (10).

- **Lift only $v$.** Suppose $v$ is a sum of realizations of simultaneous labelled cycles, possibly on different lists. Apply (10) on each, obtaining $v=dD U$. This gives the first test of §2 on the original input even if $W$ has completely different representatives. In the odd elliptic case take odd parts and finish by §3.
- **Lift $W$.** Suppose a lift $w\in Q_{b-1,m}$ satisfies $Ddw=0$ on labels. Apply (10) to $dw$, then $z=p(w-Dt)$ gives $dz=w-Dt$. Consequently $K=-\partial\Gamma_{m+1}Z$ after realization. When $b=1$ the difference is zero by injectivity. This solves both tests, in every genus. The construction uses at most $|\operatorname{supp}w|+(m+1)M_b(m-1)|\operatorname{supp}dw|$ filling terms. The algorithm is [implemented here](star_kernel.py).

A sufficient condition to recognize the lift **from the actual equation** is that all ambient $s$-minors in the list are nonconstant and projectively distinct for different subsets. Then the two outputs on $v$ separately retain their full labels. For $D$ the lists have entries indexed by $B\cup(R'-i)$ with $|R'|=m-2$. Their intersection recovers the base, their union adds all remaining indices, and the missing label gives each slot. For $d$ use the pair minors indexed by $B'\cup(R'-\{i,j\})$ with $|R'|=m-2\ge3$. The intersection and union again recover the two sets. The missing pairs determine the slots since a permutation fixing all pairs of at least three indices is the identity. Thus neither map from the respective labelled output space to its realization identifies different symbols or kills an orientation. The conditions $dv=Dv=0$ imply the two labelled equations on a lift supported in this list. For a lift of $W$ we only need injectivity on the $Dd$ output. Full lists with this distinctness property exist by the [two-point and first-jet argument](RANK-TWO.md#7-a-sharp-minimum-outside-the-shared-family). They allow changing the base at every term.

For a prescribed library of lists one may instead form all $dD$ columns of (10) and solve simultaneously after realization, including every exterior row. This is a finite decision for their combined span even when the sufficient distinctness condition fails. A general coloured group cycle only has local systems of columns related by frame changes on faces. Equation (4) gives two cancellations after passing to orbits. It does not supply one simultaneous lift to $Q$.

## 6. Why projection to bounded rows cannot certify repair

For $m\ge5$ fix any height $H_0$ and retain in $P_{2,m-1}$ the rows all of whose pair minors have pole order at $O$ at most $H_0$. With **unrestricted incoming moves**, the projection of $dD P_{3,m+1}$ onto those rows is surjective, even before imposing either cycle condition on the target.

Take one such row represented by vectors $a_1,\ldots,a_{m-1}$ in rank two. In rank three prepend $e_3$ and lift each $a_i$ by adding a last entry $c_i$. Append a fresh general vector $w$. Arrange that every three-minor other than the ones on $(e_3,a_i',a_j')$ has pole order greater than $H_0$. Here primes denote the lifts.

For details take the $c_i$ independently in $L(hO)$ for sufficiently large $h>H_0$ with arbitrary first jets at each affine point. At a zero of a pair determinant avoid the single condition making its lifts proportional. A triple of lifts has determinant linear in its three last entries with coefficients signed pair minors. There is no common zero of the coefficients, so a double zero costs two conditions. For two triples sharing a pair the vanishing conditions are independent in the two unshared entries away from the finite zero set of that pair. At exceptional points avoid vanishing for the triples individually. Also avoid zeros of a triple at each zero of an incident prescribed pair. These checks cover all four-subsets including those with $e_3$. Pole order at most $H_0$ is a proper linear condition on each new determinant, as one can vary a single last entry of order $h$ with nonzero coefficient. Choose $w$ last by §1, likewise avoiding small pole order for every minor containing it by varying an entry with nonzero cofactor. All conditions are finite general choices.

In $dD$ project by $e_3$ and delete $w$ to recover the given row up to sign. If $w$ survives or is projected by, a retained minor uses $w$. If $w$ is deleted and a different slot is projected by, there is a triple of lifts among the retained minors. Thus every other term lies outside the height cutoff. This proves surjectivity. In particular there is no nonzero linear functional supported on bounded rows annihilating all these moves. A finite solution must cancel the omitted coordinates as well. This observation does not address a window that bounds the **moves** too.

## 7. Exact replay

Run

~~~sh
python3 -IB roadmap/star_kernel.py --engine ../Riemann-Encabulator-2
~~~

Use the [same elliptic boundary](RANK-TWO.md#6-exact-replay-on-a-group-boundary) on $y^2=x^3+17$. The input has six original columns in rank five and two further copies at each vertex. The script checks the third-mark identity on labels, with the additional third copies cancelling before any function evaluation. It normalizes actual functions, checks the required simple and disjoint zero sets by good reduction as in the original replay, and checks distinctness for the 261 different five-subsets needed for the certificates.

Let $T,Z$ be the two-mark and one-mark sums on the bounding simplex itself, respectively. Before taking a boundary $D T=W+dZ$ since the unmarked omissions now give $W$. The script checks this equality on labelled configurations and multiplies back on the actual function lists.

| Repair on quadruples | Result |
|---|---:|
| Target rows of $dW$ | 450 |
| Additional rows in $dD T$ before collection | 90 |
| Rank of the 21 available columns | 21 |
| Rank on the exterior | 20 |
| Dimension satisfying both outgoing maps on target support | 1 |
| Dimension covered there | 1 |

The RE2 [relative image and joint cancellation checks](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/b4e60896ac063cd25b1fb6cc3028c845956969f4/verification/check_relative_image.py) reconstruct the coefficients. All 21 are nonzero and the columns independent, so each is needed **within this list**. Removing the first leaves a residual. A sign reversal fails the outgoing checks. The independent recursion of §5, given only $W$ and the label pool, returns 56 rank-three terms, a 248-term change and 78 six-vector filling terms for the same 150 function rows. This count is for the descent, which does not minimize length.

For the full labelled systems the script checks both ranks in (10) and runs the descent on a linear combination of the moves.

| $(N,b,l)$ | $(6,1,4)$ | $(7,2,4)$ | $(8,3,4)$ | $(8,2,4)$ | $(8,2,5)$ |
|---|---:|---:|---:|---:|---:|
| Dimension of simultaneous cycles and rank of $dD$ | 1 | 6 | 21 | 41 | 7 |

These are finite checks. The example is a group boundary by construction. The general outstanding elliptic assertion is (9) for every odd pure input. The [full field test](RANK-TWO.md#3-equivalence-for-the-prescribed-inputs) requires the two tests of §2 in every indicated degree and characteristic.

## 8. Overlapping lists and the obstruction before forgetting labels

The descent works on overlapping lists even when **no choice of frames puts the given lists in one pool**. Here is an exact criterion for the labelled method, plus a limit on applying it directly to the universal inputs.

Let $\mathcal K$ be a simplicial complex on ordered labels. Allow $(B;R)$ only when $B\cup R$ is a simplex. For realization assign admissible ambient vectors separately on each maximal simplex. On an overlap the assignments must agree up to changes of frame and slot units. The transition can depend on the overlap. All the realizations and face identities of §5 are then defined. The calculation on labels needs no assumption of realizability.

Use $l=m-1$ and define
$$
   J_{b,l}(\mathcal K)=
   (\ker d\cap\ker D)_{b,l}/dD Q_{b-1,l+2}(\mathcal K),\qquad b\ge1.
$$
The cone $p$ of §5 still works since it never changes the union. At fixed base $B$ the $D$ complex is exactly the augmented simplex-chain complex of the **link** of $B$, the sets disjoint from $B$ whose union with it is a simplex.

**Theorem.** Suppose for every base of size $1,\ldots,b-1$ the reduced rational homology of its link vanishes in degrees $l-1,l$. Then
$$
               J_{b,l}(\mathcal K)\simeq\widetilde H_l(\mathcal K;\mathbb Q).
                                                                       \tag{11}
$$
In the direction detecting zero on the left, vanishing in degree $l$ alone on the links suffices. For finite lists the map and all necessary lifts are computed by finite elimination.

Here is the map. At $b=1$ take $w=pv$, so $dw=v$. We have $Dw=0$ by injectivity of $d$ at base zero. Thus $w$ is a simplicial $l$-cycle. Since $d$ is injective there, $v=dD t$ exactly when $w=D t$. Conversely every such cycle gives $v=dw$. For $b>1$ take any $w$ with $dw=v$ and send $v$ to $Dw$ at base size $b-1$. Changing $w$ by a $d$-cycle changes $Dw$ by a mixed boundary, since the $d$-cycle is a $d$-boundary by $p$. Adding a mixed boundary to $v$ has no effect, using its $D$-part as the change of $w$.

- **Injectivity.** If $Dw=dD u$, then $w+du$ is a $D$-cycle of length $l+1$ at base size $b-1$. Fill it by $D$ separately on each link using the degree-$l$ hypothesis. This gives a mixed filling of $v$.
- **Surjectivity.** Given a simultaneous cycle at base size $b-1$, fill it by $D$ on each link using degree $l-1$, obtaining $w$. Now $dw$ is a simultaneous cycle mapping to the prescribed one.

Iterate. Call the resulting ordinary cycle using $p$ the trace. To fill a zero class, first fill the trace, then solve the link equations in reverse order. The routine in [the replay](star_kernel.py) does exactly this, even when only the encountered equations are known to be solvable. If lifting the whole $W$ the last $p$ of §5 still uses no new unions.

### A check with nontrivial changes of frame

Take 16 labels cyclically and the 16 charts of eight consecutive labels. For each chart use the corresponding columns from the [elliptic input](rank_two.py), starting at zero. When the index passes 15, use the column with index reduced modulo 16 acted on by $g=I+x e_{01}$, with indices starting at zero. The chart transitions agree on overlaps. On consecutive charts the seven common labels determine the projectivity uniquely, since any five columns are generically independent and six give a projective frame. The first 15 transitions in the linear order are identities. The last to the first is $g$ or its inverse, a nonidentity projectivity. Hence these representatives cannot be made simultaneous by independent frame choices and slot scalings.

The chart complex has the homotopy type of a circle. For example take open arcs from just before the first label to just after the last in a circle of circumference 16 with labels one unit apart, extending each end by less than a quarter unit. They cover, have the same nerve as the maximal simplices, and every nonempty intersection is contractible since each arc is shorter than a semicircle. The nerve lemma applies to both covers. For a fixed nonempty base of size at most two, the windows containing the base form a consecutive interval of starts, unwrapped around a common label. In the link, each successive simplex intersects the preceding union in its intersection with the immediately preceding simplex. This is a simplex on at least five vertices after removing the base. These links are contractible. Thus (11) gives zero for $(b,l)=(3,4)$.

Run the command in §7. The code checks the full normalized minors on overlaps, their distinctness across 560 five-sets and all required disjointness tests. To manufacture a test cycle take one $dD$ column per chart with base the second and third labels in chart order. Consecutive columns cancel across common faces. Forget that decomposition and use only the 448-row sum $v$ and the charts. Link elimination returns 131 rank-three terms. For $w=pv$ the final deletion lift uses 202 terms and the replay multiplies back on all 310 target function lists, cancelling every exterior list. The RE2 run checks the repair columns against both outgoing maps. The counts measure this algorithm, with no minimality claim.

### What retaining every group label costs

In the first example of §7 keep only sets of labels whose colours form a **proper** subset of the six original vertices. Each colour has three copies. This complex retracts onto the boundary of the five-simplex by identifying copies, with a simplicial section selecting the originals. The composite is contiguous to the identity since adding original copies preserves the colour set. Every link at one or two labels is a cone on an unused copy of one of their colours. Its $J_{3,4}$ is therefore one-dimensional by (11). The computed trace of the 450-row sum projects to the oriented six-facet boundary. It cannot fill on these charts. Allowing all six colours together in §7 removes precisely this obstruction. The distinction already arises for an actual group boundary.

More generally take the free coloured model of [the group input](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows) for $\mathrm{GL}_m(A)$. Over each vertex allow all three copies, still requiring a single group label at that colour. Take orbits of the resulting **labelled simplices**, remembering every relative group element. Faces with the same colours can now be distinct. The proof of (11) still applies. Indeed order by colour and copy, so $p$ is equivariant. At a nonempty base the stabilizer is trivial, hence its link chains downstairs are the original link chains at a chosen lift. Those links are cones for bases of size one and two. At base zero the ordinary complex is the orbit complex of a free acyclic model, by the fresh-colour cone upstairs. Consequently
$$
       J_{3,m-1}\simeq H_{m-1}(\mathrm{GL}_m(A);\mathbb Q)
$$
in this labelled construction. For a group cycle $X$ the trace of $dW$ gives **$[X]$ itself**. In taking the successive $d$-preimages use the two-mark chain, the one-mark chain and the original chain in that order. The marked identity (3) on labels gives these steps directly, and changing the preimages preserves the class by (11).

Thus a universally successful descent retaining all raw group labels would already have to kill the input in the original group homology. Realization can identify many more rows. Any proof via (9) must account for the additional freedom, for example by changing to charts on which the trace bounds or by using the relative generators. The nonzero labelled trace is **not** an obstruction to the actual star filling.
