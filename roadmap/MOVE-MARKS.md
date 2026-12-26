# Reducing a four-cycle to at most one mark in a prescribed set

26 December 2026 · Research proof for review · [Simple cubes](TREES.md) · [Elliptic filling](SUMS.md)

Let $C$ be a smooth connected projective curve over $k=\overline{\mathbb Q}$, $F=k(C)$. Use finite rational chains in the simple rank-two complex $\mathcal C$ of [TREES §1](TREES.md#1-the-chains-and-signs).

**Moving theorem.** For any finite set $T\subset C(k)$, every four-cycle is homologous by five-cubes to a sum of four-cubes each involving **at most one** point of $T$. In particular $T$ may contain the entire original list of marks, and auxiliary points can be chosen outside any extra finite exclusion by including it in $T$. This first argument gives no bound on their resulting total number. With the rank-two comparison, [§6](#6-moving-all-marks-at-once-through-the-jacobian) moves off all of $T$ at uniformly bounded cost.

The proof removes the parts with four, three and two prescribed directions, in that order. For the one remaining direction it gives a group-homological description. Moving the marks can create new ones. This is not a proof of vanishing.

## 1. The semilocal calculation

Assume $T\ne\varnothing$. Let $R$ be the semilocal ring of rational functions regular on $T$. It is a semilocal Dedekind domain, with trivial Picard group. Residues can be prescribed simultaneously by the Chinese remainder theorem. Write $U=R^\times$ and $D$ for the projective diagonal torus with ratios in $U$. For a subset $A\subseteq T$ let $I_A\subset\mathrm{PGL}_2(R)$ consist of matrices preserving $\infty$ on reduction at each point of $A$.

**Lemma.** For $A\ne\varnothing$, $H_j(D)\to H_j(I_A)$ is onto for $j=1,2$.

Use the oriented simplex complex on sections of $\mathbb P^1(R)$ whose residues at $A$ avoid $\infty$. A simplex consists of sections with pairwise distinct reductions at each point of $T$. These are represented by primitive columns and every pair forms a basis. The complex is rationally acyclic in positive degrees and connected. Any finite part can be coned using a fresh constant avoiding all its reductions. Filter its group homology spectral sequence by simplex dimension, with the orientation sign in each stabilizer. In the first two columns there is a single orbit in each.

- Send a vertex to $0$ by completing its column, choosing the other column to reduce to the line at infinity on $A$. This is possible by prescribing residues in a basis. Its stabilizer is a triangular group with diagonal ratios $U$ and additive kernel the ideal of functions zero on $A$. Its rational homology is that of $D$. Indeed a constant diagonal scales the kernel by $2$, acting on positive homology in degree $j$ by $2^j$. The homology of $U$ with these coefficients vanishes by the central element argument, since the same central element acts as the identity on that homology.
- For an ordered edge the two columns form a basis, with the prescribed reduction line distinct from both columns on $A$. Rescale a column by a unit with prescribed residues to normalize this third line at every such point. Thus one may take the pair $0,1$. Its pointwise stabilizer is diagonal in the pair basis with ratio group
$$
                        U_1=\ker(U\to(k^\times)^A).
$$
The swap $z\mapsto 1-z$ inverts ratios. With orientation sign the edge column is zero in even homological degrees and $H_j(U_1)$ in odd degrees. In degree one the boundary to the vertex is twice the inclusion up to sign. Indeed the two endpoint ratios are inverse, read on the point line versus its quotient. This boundary is injective.

It remains to show that the row of stabilizer degree zero has no homology at simplex degree two. Compare with the affine action of
$$
                         B=\prod_{x\in A}\operatorname{Aff}_1(k)
$$
on the simplex complex of points of $k^A$ required to be distinct coordinate by coordinate. That complex is acyclic by the same coning argument. Reduction gives a bijection of **ordered triple orbits**. A triple in general position over $R$ determines a unique projective transformation to any other such triple by the basis argument and rescaling. If the reduced triples are affinely equivalent on $A$, this transformation fixes $\infty$ there, so lies in $I_A$. Existence of lifts follows by choosing arbitrary distinct reductions at $T-A$, then applying the Chinese remainder theorem. Likewise every ordered quadruple downstairs lifts. The comparison commutes with permutations and deletion. It is consequently an isomorphism on oriented triangle chains modulo tetrahedron boundaries, since the oriented edge coinvariants are zero for both actions.

For $B$ the vertex stabilizer is the product of multiplicative groups, inducing an isomorphism on all rational homology by simultaneous dilation as above. The edge column vanishes, and ordered stabilizers beyond it are trivial. In particular at $(2,0)$ the only possible higher differential is to $(0,1)$, where the edge map to group homology is already injective. Nothing in total degree two survives outside the vertex column because that column maps onto $H_2(B)$. This proves the claimed zero in the comparison row. Returning to $I_A$, in total degrees one and two only vertex images remain. This proves the lemma.

## 2. Fixing some of the directions

Give a cube bidegree $(a,b)$ according to how many of its edges are at points of $T$ and how many outside. Put the directions in $T$ first. The differential is the sum of the two face differentials with their product signs. For fixed directions $A\subseteq T$, $|A|=a$, consider the vertical complex deleting only directions outside $T$. Denote its homology in degree $b$ by $V_b(A)$.

Write $X$ for the restricted product of the trees outside $T$. At $T$ fix one standard cell $\sigma$, with standard vertices and edges starting at the standard vertex with line $\infty$ at $A$. All such cells with these directions are in a single $\mathrm{PGL}_2(F)$ orbit by weak approximation of matrices. This only uses approximation at finitely many places to finite precision, since local cell stabilizers are open. Let $J_A$ be its setwise stabilizer, with orientation character $\epsilon$. The subgroup preserving each endpoint is $I_A$. Indeed after scaling by a rational function of prescribed valuations at $T$ a matrix fixing the standard vertices lies in $\mathrm{GL}_2(R)$. The group $J_A/I_A$ gives all independent flips of the marked edges, again by approximation.

Let $Z'\subset X$ consist of cells nonsimple when combined with $\sigma$, and $Z$ of cells split with these same conditions. We have
$$
          V_b(A)= H_b^{J_A}(X,Z';\mathbb Q_\epsilon)
                \simeq H_b^{J_A}(X,Z;\mathbb Q_\epsilon).             \tag{1}
$$
Indeed the ordinary vertical orbit chains use exactly these orientation coinvariants. For the first equality the stabilizer of a simple full cube is rationally acyclic in positive degrees as in [TREES §2](TREES.md#2-determinants-and-stabilizers). Hence passage to derived coinvariants changes no homology for the simple relative complex. For the second equality use [TREES §3](TREES.md#3-remove-the-nonsplit-nonscalar-cells) with the fixed horizontal conditions. To spell out the restriction, first intersect $J_A$ with $\mathrm{PSL}_2(F)$, leaving a locally finite quotient and no inversions in the subgroup. Its cell stabilizers are exactly the projective automorphisms preserving the full set of flags. The canonical nilpotent line and the degree of the sheaf of maps from quotient to line vanishing at all transverse flags are computed with the full set. Vertical faces retain that line whenever still nonsplit. The proof there prepends a fresh aligned edge **outside** $T$ and every finite support in use, so it remains in this vertical complex. It preserves those stabilizers and raises that degree by one at every surviving modified term. The same finite bound $2g(C)-2$ and iteration kill every relative row for $(Z',Z)$. Taking exact coinvariants with the remaining character gives (1).

## 3. Split chains and the reversal sign

Suppose $a>0$. Use the restricted product of diagonal apartments outside $T$, with the standard splitting also at $\sigma$. Its normalizer in $J_A$ is
$$
              N_A=D\rtimes\langle w\rangle ,
$$
where $w$ exchanges the two coordinate lines, reversing all $a$ edges at once. Explicitly use an antidiagonal matrix with the ratio of the two nonzero entries chosen to exchange the two lattice classes on each marked edge and to have valuation zero on $T-A$. Such a rational function exists by approximation. The square is projectively trivial. A diagonal translation preserving $\sigma$ must have zero valuation throughout $T$.

This apartment computes the split equivariant homology with the indicated normalizer. Here are details accounting for the fixed conditions.

- Any generic pair of splitting lines can be carried to the coordinate pair by an element of $J_A$. Choose a basis along them. At each point of $T$ the cell in this basis is in the diagonal apartment. Diagonal translations suffice to move each vertex or unoriented edge to the prescribed one. Realize all the needed translations by one rational ratio. Independent reversals are allowed.
- As in [TREES §4](TREES.md#4-the-split-calculation), compatible splittings at a full cell are conjugate by its projective flagged automorphisms, by Krull–Schmidt. Thus the normalizer gives precisely the same orbits, and represents all component actions including inversions. More explicitly the full stabilizer modulo projective flagged automorphisms is locally finite by determinant square classes. Any such action transports the coordinate splitting to another one and can be corrected back by a flagged automorphism fixing the cube pointwise.
- A horizontal mark distinguishes the two summands as flagged lines. The pointwise flagged automorphisms modulo scalars are therefore a constant torus extended by at most one additive off-diagonal group. Its positive additive homology is removed by scaling as in §1. The intersection with the normalizer is exactly the constant torus. Thus the inclusion is an isomorphism on stabilizer homology, also after taking the locally finite quotient with the signs of both sets of directions. Comparison of the cellular spectral sequences proves the assertion.

The apartment has acyclic augmented chains. Since $w$ acts by inversion on $D$ and by $(-1)^a$ on the horizontal orientation, we obtain
$$
 H_j^{J_A}(Z;\mathbb Q_\epsilon)=
 \begin{cases}
 H_j(D),&a+j\text{ even},\\
 0,&a+j\text{ odd}.
 \end{cases}                                                     \tag{2}
$$
The map into $H_j^{J_A}(X;\mathbb Q_\epsilon)=H_j(J_A;\mathbb Q_\epsilon)$ is induced by inclusion of the normalizer. This identification keeps track of the simultaneous reversal as well as the separate ones.

## 4. Three eliminations

For $a>0$, finite averaging identifies $H_j(J_A;\mathbb Q_\epsilon)$ with the signed coinvariants of $H_j(I_A)$. Thus the split-to-full map in §3 is onto for $j=0,1,2$ by §1. Indeed $H_j(D)$ maps onto these coinvariants, and already factors through the signed coinvariants for the simultaneous flip in its normalizer. For $j=0$ the target itself is zero.

Apply the relative sequence in (1). In total degree four the entries with $a\ge2$ vanish.

| $a$ | $b$ | Reason after the surjection in degree $b$ |
|---|---|---|
| 4 | 0 | No negative homology |
| 3 | 1 | The split term in degree zero is zero by (2) |
| 2 | 2 | The split term in degree one is zero by (2) |

For a four-cycle take its part of greatest horizontal degree $a$. It is a vertical cycle separately for each set $A$ of those directions. If $a\ge2$ choose a vertical filling of each, using the table. Subtract its **full** boundary with the product sign. This cancels that part and creates terms only at horizontal degree $a-1$. Three steps at most prove the moving theorem. All chains used are finite since ordinary cellular chains here use direct sums.

The reduction is constructive in the sense of a terminating search over $\overline{\mathbb Q}$ in a given effective presentation. One can enumerate finite labelled sums of candidate vertical fillings and witnesses to the vertical equations. For example represent bundles by rational lattice modifications, each bounded between two twists, and flags by linear algebra in the finite quotients. Simplicity is a system of linear conditions on rational matrix entries with prescribed pole bounds. For equality of cells allow finitely many corner reversals, a divisor twist and a rational change of basis as in [TREES §1](TREES.md#1-the-chains-and-signs). Enumerate these data in parallel for all candidates. Positive identifications with the correct signs suffice to witness that a chain is zero, including identifications with opposite orientation. There is no need to certify a universal bound on pole orders or to reject every impossible identification. Existence above ensures termination at each of the three steps.

## 5. What the last direction measures

For $A=\{x\}$ the split term in degree two vanishes and in degree three it is all of $H_3(D)$. Thus
$$
 V_3(\{x\})\simeq
   H_3(I_{\{x\}})^-\big/\operatorname{im} H_3(D),                    \tag{3}
$$
where minus refers to the single edge reversal and the image uses signed projection. This is the exact obstruction to filling a given remaining vertical three-cycle without changing its horizontal degree. A different choice of earlier fillings may change that cycle.

There is also a configuration description of (3) before taking the sign. Use the transverse simplex complex of §1 and take its oriented $I_A$-coinvariants, denoted $L_*$. In all degrees $j>0$ the edge column on page one is $H_j(U_1)$ for odd $j$ and zero otherwise. For odd $j$ the boundary is twice inclusion up to sign, injective since these are exterior powers of rationalized abelian groups. Ordered stabilizers of tuples of size at least three are trivial, and finite permutations do not affect that vanishing in positive homological degrees. Hence the only contribution to $H_3(I_A)$ beyond the torus comes from $(3,0)$. Its only possible differential after page one is
$$
                d^3:H_3(L_*)\longrightarrow H_2(U).
$$
Here $E^3_{0,2}=H_2(U)$ since $E^1_{1,2}=E^1_{2,1}=0$. Consequently the kernel of this differential is canonically $H_3(I_A)/\operatorname{im} H_3(D)$. For one mark one may transport reversal to this kernel by that identification, since the antidiagonal reversal normalizes $D$. No simplicial action of the reversal on transverse tuples is assumed.

In particular surjectivity of $H_3(D)\to H_3(I_{\{x\}})^-$ after projection for every $x\in T$ would remove all the remaining old marks. Even that assertion would still permit a four-cycle on entirely new points. Iteration with ever-changing $T$ has no proved termination at zero.

## 6. Moving all marks at once through the Jacobian

Here is a different result using the comparison with genuine weight-two $K$-theory in [TREES §4](TREES.md#4-the-split-calculation). It bypasses the last vertical obstruction for global cycles without asserting vanishing of (3).

**Uniform moving theorem.** For every fixed finite rational four-cycle $z$ there is a number $B_z$ such that for every finite $T\subset C(k)$ there are a four-cycle $z'$ using no marks in $T$ and a five-chain $h$ with
$$
      z-z'=\partial h,\qquad
      |\operatorname{supp}z'|+|\operatorname{supp}h|\le B_z.        \tag{4}
$$
In particular representatives can be made pairwise disjoint in their sets of marks with the same bound on the cost of comparison to the initial cycle. The bound counts cubes. The moving chain itself need not avoid $T$.

**A group identity over a common field.** Let $x$ be the class of $z$ in $K_4^{(2)}(F)$. For a field $L$ write $G(L)=\mathrm{PGL}_2(L)$ and $D(L)$ for its diagonal torus. Use the natural isomorphism
$$
       H_4(G(L))/\operatorname{im}H_4(D(L))
                  \longrightarrow K_4^{(2)}(L)
$$
from [the rank-two comparison](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two), including its use of KRS. Choose a bar four-cycle $b$ over $G(F)$ representing $x$.

By [coniveau in weight two](DIAGONAL.md#1-lifting-a-field-class) lift $x$ to $\beta\in K_4^{(2)}(C)$. Fix $o\in C(k)$ and write $i:C\to J$ for $P\mapsto[P-o]$ in the Jacobian. By [the Poincaré line bundle formula](TRANSLATE-BOUND.md#3-evaluation-on-the-jacobian-and-a-product-bound) there is a global class on $J$ with additive evaluations $f_L:J(L)\to K_4^{(2)}(L)$ and
$$
                    f_F(i(\eta))=x
$$
for the generic point $\eta$ of $C$, since $K_4(k)=0$ rationally. For genus zero this already proves $x=0$ and (4) follows with $z'=0$. Assume positive genus. Choose a bar four-cycle $b_J$ over $G(k(J))$ representing the generic evaluation.

Use the function field $M=k(C\times J)$. Write $a$ for the generic second coordinate. The two maps to $J$ given by $i(\eta)+a$ and by $a$ are both dominant, so they give **field embeddings** on $k(J)$. The resulting bar cycles satisfy
$$
 b-b_J(i(\eta)+a)+b_J(a)=\partial H + d
                 \quad\text{in } C_4(G(M)),                      \tag{5}
$$
for a finite bar five-chain $H$ and a finite torus four-cycle $d$. Indeed the left side has zero weight-two image by additivity on this one field. Apply the comparison, choose the torus representative of its homology class and fill the difference. This argument uses no specialization of an equality of $K$-groups along a nondominant morphism.

**Specialization on matrices.** On a nonempty open of $a_0\in J(k)$, (5) specializes as a bar identity over $F$. To see this, choose matrix representatives for the finitely many entries, including the products used in cancellations of faces, and include nonzero scalars witnessing equality of projective matrices. Remove from the parameter space the loci where a required denominator, determinant or scalar becomes identically zero on $C$. These are avoided on a nonempty open since there are finitely many nonzero rational functions on $C\times J$. The same procedure keeps both specialized copies of $b_J$ and the torus term closed. The term $b_J(a_0)$ is now constant.

There is also a fixed dense open $U\subset J$ on which the matrices in $b_J$ and their inverses are regular. Impose $i(t)+a_0\in U$ for every $t\in T$. Each is a nonempty open condition by translation on $J$, so their intersection meets the preceding open even for arbitrarily large finite $T$. Then every matrix in $b_J(i(\eta)+a_0)$ preserves the standard local vertex at each member of $T$.

**A bounded cellular projection.** Use the product of all trees from [TREES §1](TREES.md#1-the-chains-and-signs) with base vertex $v$ given by standard lattices. On homogeneous bar simplices define an equivariant augmentation-preserving chain map to cellular chains. Send a vertex $g$ to $gv$. Inductively fill the already defined boundary inside the product of the finite subtrees spanned in each factor by the images of the vertices of this simplex. Factors with only one vertex contribute nothing to the dimension. These products are contractible and nested under passage to faces. Choose fillings on orbit representatives and translate, which is possible since the homogeneous tuples have free diagonal action. One may use the unnormalized bar resolution. The map computes the orbit projection by comparison of resolutions, or by lifting the graph of this map to the product with the free bar resolution using its diagonal. Pass to ordinary signed coinvariants and discard nonsimple cubes. Denote the resulting map by $\rho$.

This construction annihilates positive-dimensional constant chains and takes diagonal chains into the split apartment, hence to zero under $\rho$. For matrices fixing the vertices at $T$ no cube in the image uses a mark of $T$. By the comparison in TREES, $z-\rho b=\partial h_0$ for one fixed finite five-chain $h_0$. Equation (5) now gives (4) with
$$
          z'=\rho\, b_J(i(\eta)+a_0),\qquad h=h_0+\rho H(a_0).
$$

To see uniformity, include the finitely many partial matrix products used in passing to homogeneous bar coordinates. On a smaller fixed nonempty open the sums of pole orders on $C$ of all their entries and inverse entries are bounded independently of $a_0$. For instance on affine charts write each rational function as a quotient of two finite sums of fixed functions of $C$ with coefficients rational in $a$. Bound the pole divisors of numerator and denominator by fixed divisors and use equality of the degrees of zeros and poles of the denominator. Exclude denominators specializing identically to zero. This shrinking is independent of $T$.

At any point, if all entries of a matrix and its inverse have pole order at most $m$, its image lattice lies between the standard lattice multiplied by $\pi^m$ and by $\pi^{-m}$ for a local uniformizer $\pi$. Its distance to the standard vertex is at most $2m$ by elementary divisors. Thus the sum over all places of all distances to $v$ in each tuple is bounded independently of $T$. If this bound is $D_0$, the finite coordinate subtrees together use at most $D_0$ edges by taking the union of paths to $v$. Their product has at most $3^{D_0}$ cells, since a tree with $e$ edges has $1+2e\le3^e$ cells. The number of bar terms is fixed. This proves (4).

**Quantifiers.** For any required finite number of alternatives, include the earlier sets of marks in $T$ at each step. The new comparison always starts from the original $z$. In particular the bound does not accumulate. The same proof gives a common bound for a finite collection of starting cycles. It does not bound a filling from $z$ to zero.

## 7. Preserving a fixed boundary in degree five

**Follow-up.** The [projective-line construction](FOUR-MARKS.md) removes both obstruction spaces in (6) by subtracting global cycles. It proves $B_5=B_2$ with the notation below.

The distinction between finding another representative and bounding a fixed representative matters here. Suppose $u$ is a four-cycle all of whose terms have at most two marks in $T$, and some five-chain has boundary $u$. Its part of horizontal degree five can always be removed by subtracting a boundary, since $V_0(A)=0$ for $A\ne\varnothing$. The next two vertical homologies are
$$
           V_1(A)=\mathbb Q\quad (|A|=4),\qquad
           V_2(A)=U\otimes\mathbb Q\quad (|A|=3).                 \tag{6}
$$
Indeed in both cases §1 and the split-to-full surjection remove the absolute term. For four marks the connecting map identifies $V_1$ with the split degree-zero term by (2), since the absolute signed degree-zero group is zero. For three marks the split degree-one term is $H_1(D)$. Its map to signed absolute homology vanishes. The vertex calculation of §1 identifies $H_1(I_A)$ with $U/U_1$ rationally, by the edge differential and the absence of the $(2,0)$ term on page two. Equivalently use the map recording the reduced ratios at $A$. At a reversed edge the two one-dimensional graded pieces are interchanged and the ratio is inverted. At the other edges the ratios are preserved. Thus the representation on $(k^\times\otimes\mathbb Q)^A$ has only the individual sign characters, with no simultaneous sign for $|A|=3$.

Here is a precise way to use (6). Let $\mathcal F_j$ be the subcomplex of horizontal degree at most $j$ and let $B_j$ be the space of four-cycles in $\mathcal F_2$ bounding in $\mathcal F_j$, $j\ge2$. Then $B_5=B_4$ and there are surjections from **subspaces** of
$$
            \mathbb Q^{\binom{|T|}{4}}\ \longrightarrow B_4/B_3,
 \qquad
            \bigoplus_{\substack{A\subseteq T\\|A|=3}}
                     (U\otimes\mathbb Q)\ \longrightarrow B_3/B_2 .
$$
For each arrow take the subspace of top vertical classes of five-chains in $\mathcal F_j$ with boundary in $\mathcal F_2$, $j=4,3$ respectively. Send the class to that boundary modulo $B_{j-1}$. A zero vertical class can be filled vertically in degree six and its full boundary subtracted from the five-chain, lowering the horizontal degree without changing $u$. This proves well-definedness and the assertions.

In particular the first potential loss from restricting fillings to at most three prescribed marks has dimension at most $\binom{|T|}{4}$, independently of genus and of the number of unmarked auxiliary points. A nonzero vertical class of a **chosen** filling need not survive in that quotient.
