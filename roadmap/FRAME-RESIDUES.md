# Split frames and the total residue

28 December 2026 · BS68–BS71 and BS75 · Research proofs for review · [Source replay](residue_source.py) · [Elliptic reduction](FIBRE-RESIDUES.md) · [Signed returns](RESIDUE-RETURNS.md)

**Result.** The proposed rank-six obstruction has an explicit presentation. On the full space of coinvariants it gives exactly the projective determinant quotient by evaluations and simultaneous deletions. The comparison includes constant dependencies inside a split frame. In particular switching to the frame complex alone cannot erase the obstruction.

Use rational chains. Let $A=k[C-O]$ as in [FIRST-ORBIT](FIRST-ORBIT.md#4-a-universal-test), in either characteristic, $G_s=\mathrm{GL}_s(A)$, $m=n+1$, $r=m+1$, $n\ge2q\ge4$. For each $s$ let $X_s$ be the order complex of nonzero finite-dimensional $k$-subspaces $U\subset A^s$ for which $A\otimes_k U\to A^s$ is a split injection. Equivalently a $k$-basis is independent in every affine fibre. The complement is free by determinant classification. Put $Y_r\subset X_r$ equal to the full subcomplex with $\dim U\ge2$. Use columns first. For covectors pull the action back by inverse transpose.

## 1. The source and a single differential

Keep the [three source equations](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction)
$$
 B(x,y,z)=(\partial x,(D-2i)x-\partial y,(W-\alpha i)x-\partial z),
 \qquad\alpha=m-2^{q-1}.
$$
Here $x$ is at rank $m$ and the other two chains are at rank $\max(2m,\binom m2)$. Write $j:G_m\to G_r$ for one stabilization. The two higher chains constrain the source. Neither is used as a bounding chain for $jx$.

**Connectivity in homology.** Replace $X_s$ by a simplicial complex on its lines. A finite set is a simplex when its $k$-span splits as above. Subdivision followed by span is a homology equivalence, natural under the group action. Indeed, over all spaces contained in $U$ the preimage poset consists of nonempty finite subsets of the lines of $U$, hence is contractible. Alternatively use the double complex of flags of finite sets and flags of spaces with the largest set in the smallest space. In the other direction the fibre has the span as least element. These comparisons induce equivariant maps on homology without choosing invariant lines.

Every finite cycle of dimension at most $s-3$ in the line complex cones to a general constant vector. For each simplex its span has dimension at most $s-2$. The bad vectors lie in the union of its fibre spans, of dimension at most $s-1$ including the moving point. Take the complement of the finitely many closures. For the link $L_\ell=X_{r,>\ell}$ of a line, use two-spaces containing $\ell$ as vertices in the same argument. The extra fixed line costs one dimension, giving vanishing through $r-4$. In this case a general constant vector is adjoined to $\ell$ first. Thus
$$
 \widetilde H_{\le n-1} X_r=0,\qquad
 \widetilde H_{\le n-2} L_\ell=0.
$$
The pair $(X_r,Y_r)$ is a union of cones on the links relative to their bases. Every omitted simplex starts at a unique line. The pair sequence gives $\widetilde H_{\le n-2}Y_r=0$.

Use [Brown, Lectures on the Cohomology of Groups, §5, pp. 32–33](https://pi.math.cornell.edu/~kbrown/papers/cohomology_hangzhou.pdf#page=30) on the free resolution tensored with ordinary chains. The sequence
$$
 E^2_{a,b}=H_a(G_r;H_bY_r)\ \Longrightarrow\ H^{{G_r}}_{a+b}(Y_r)
$$
has just one possible differential leaving $(n,0)$ and no earlier differential into its target. Hence
$$
 H_n^{G_r}(Y_r)\longrightarrow H_n(G_r)
 \xrightarrow{d_n}(\widetilde H_{n-1}Y_r)_{G_r}
 \tag{1}
$$
is exact at the middle. In particular the relevant elliptic map is $d_4$. The domain on the left uses the homotopy quotient. Dividing every individual flag by the group action can lose the obstruction.

## 2. Projection of the link including stabilizers

Fix $\ell=ke_r$, $L=L_\ell$ and $P=\mathrm{Stab}_{G_r}\ell$. Project to the first $m$ coordinates. For $U>\ell$ the kernel on $U$ is precisely $\ell$, since any additional $k$-independent vector in $Ae_r$ violates splitting. The image is split, and strict inclusions stay strict. The map $p:L\to X_m$ has section $s(V)=V\oplus\ell$. We claim
$$
  (\widetilde H_{n-1}L)_P
       \ \xrightarrow[\ p\ ]{\sim}\
  (\widetilde H_{n-1}X_m)_{G_m}.                                      \tag{2}
$$

The kernel $N$ of $P\to G_m$ is the group of shears $\mathrm{Hom}_A(A^m,A)$ extended by the scalings $k^\times$ of $\ell$. It is transitive on the lifts of each flag. Indeed the largest space has lift given by a $k$-linear function to $A/k$. Lift its values to $A$ and extend $A$-linearly on a split basis. The smaller spaces are then forced. At the section the stabilizer is $N_V=S_V\rtimes k^\times$ with
$$
 S_V=\{a:a(V)\subset k\}
$$
for $V$ the largest space. Both $N_V$ and $N$ map by homology isomorphisms to $k^\times$. The additive kernel is locally finite in positive characteristic. In characteristic zero conjugation by 2 acts by $2^b$ on its rational homology in degree $b$. For $b>0$ the homology of the scaling group with these coefficients vanishes, by the central element argument of [DETERMINANT-SYMBOLS §3](DETERMINANT-SYMBOLS.md#3-detecting-the-full-change-of-rank).

The equivariant map for $N\to k^\times$ thus induces an isomorphism $H_*^N(L)\to H_*^{k^\times}(X_m)$ by the stabilizer spectral sequence, since the base action is trivial and the flag orbits correspond. Use the other spectral sequence and its exact edge sequence
$$
 H_n^N(L)\to H_n(N)\to H_{n-1}(L)_N\to H_{n-1}^N(L)\to H_{n-1}(N).
$$
It applies on both sides by the low homology bounds. The four outside maps are isomorphisms, so the middle one is too. The comparison is $G_m$-equivariant by the block section. Taking coinvariants proves (2). This step is essential because taking coinvariants does not generally preserve kernels.

The relative sequence and right exactness of coinvariants now give
$$
 (\widetilde H_n X_r)_{G_r}
 \xrightarrow{\operatorname{Res}}(\widetilde H_{n-1}X_m)_{G_m}
 \longrightarrow(\widetilde H_{n-1}Y_r)_{G_r}\to0.                    \tag{3}
$$
Indeed the link sum is induced from $P$ by transitivity on lines. Take the negative of the residue obtained by dropping the first line, so the convention below agrees with ordinary deletion. Transport each **whole link cycle** to the fixed line, project, then sum. Different transports differ by translates of cycles.

## 3. Generators and the extra constant dependencies

Use the [signed spaces of projective arrays](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed), and write
$$
 M_s=\bar W_s/(\operatorname{im}\bar R_s+\operatorname{im}\bar\delta_{s+1}).
$$
For an admissible ordered square of $s$ vectors send its determinant array to the boundary of the simplex of its lines, in the line complex of §1. Every proper face splits. The rule is well defined on orbits by the [kernel-line classification](DETERMINANT-SYMBOLS.md#1-rows-and-moves), allowing independent constant scalings. A unit determinant contributes zero in homology. Evaluations map to zero by two deletions on an admissible $(s+1)$-tuple.

**Surjectivity.** For $s=m,r$ this map surjects onto $(\widetilde H_{s-2}X_s)_{G_s}$. On an actual finite cycle $z$ of oriented lists of length $s-1$ take a general apex $a$ over $A$. For independent lists the cones are admissible squares. For dependent lists the cones split and their boundaries are null. Sum the boundaries of all cones to recover $z$. The apex can be chosen by the rectangular rank and first-jet tests of [DETERMINANT-SYMBOLS §1](DETERMINANT-SYMBOLS.md#1-rows-and-moves). An independent old list splits by definition.

**In the other direction** associate to $z$ the signed sum of the arrays on $a*z$ from independent lists alone, with values in $M_s$. We check that this rule descends. For two apices $a,b$ apply the alternating square formula to $(a,b,\sigma)$ on each list $\sigma$ of $z$. One can choose the second apex general relative to the first, comparing any two choices by a third. If $\sigma$ is independent this is an evaluation. If it is dependent there is an additional case, proved next. To kill the boundary of an actual length-$s$ simplex $\rho$ of the line complex apply the same formula to $(a,\rho)$. For $\rho$ independent its determinant is a unit. The other cases are the same constant dependencies.

**Constant circuit calculation.** In either tuple every dependence under consideration is among the old columns inside a split $k$-space. If the old nullity is at least two then no square contributes. At nullity one, rescale on the unique minimal circuit of size $h$ so its columns sum to zero. A repeated line cancels in the alternating formula. Otherwise $h\ge3$. Exactly the omissions in the circuit can contribute. They have the same determinant up to units, since exchanging the omitted column is a constant basis change. A general last apex makes this determinant simple, and every retained set of $s-1$ independent columns splits. For two apices first extend each old independent sublist of size at most $s-2$ to a split list with $a$, then apply the same test to $b$. There are finitely many conditions.

At each zero write the new dependence modulo the old circuit, using coefficients $c_i$ on its columns. Omitting $i$ gives the columns $(c_j-c_i)_{j\ne i}$ in circuit order and the same tail on every face. All required differences are units on the divisor. Move the circuit to the front with its common sign. The alternating sum of these stars is zero modulo deletions and deficient arrays.

Here is a finite proof of that last assertion. Work first with the formal edges $e_j-e_i$ in the $(h-1)$-dimensional zero-sum subspace of $k^h$, taking lines. Each star is a basis. Apply signed subdivision and span to its boundary. In each resulting flag exchange the root $i$ and its first neighbour $j$. The first span is unchanged. Every later span is unchanged since the two versions of an edge differ by the first edge. The signs are opposite, being the signs of the two orders beginning $(i,j)$ and $(j,i)$. The entire sum of flags is zero.

For completeness let $D$ be the signed sum of bases. On each nonempty proper span choose a contained edge. Replace every proper sublist $S$ by $b(S)=a_{\langle S\rangle}*b(\partial S)$, with the augmentation in degree $-1$. Define
$$
 h(S)=a_{\langle S\rangle}*(S-b(S)-h(\partial S)),\qquad h(\varnothing)=0.
$$
The parenthesis is a cycle, so $\partial h+h\partial=1-b$. Thus $D-h(\partial D)$ is a cycle in the full simplex on the edges. Cone it to any edge. This writes $D$ as a deletion plus lists in proper spans. Substitute the difference columns and append the common tail. In the deletion, terms omitting a tail entry are deficient since all the edges span at most $h-1$ dimensions. The old proper spans also give deficient arrays. These have a [terminating evaluation filling](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations). This proves the assertion even if the substitution lowers rank.

The alternating formula thus holds in all cases. Terms containing both apices cancel by $\partial z=0$. In the boundary comparison the same formula gives zero. Transporting both the apex and the chain changes no array, so independence of the apex proves descent through coinvariants. Finally on the boundary of an admissible square the resulting map returns its array modulo evaluations, by coning the whole square and taking the alternating formula. This proves that the kernel of the surjection above is contained in $\operatorname{im}\bar R_s+\operatorname{im}\bar\delta_{s+1}$, without asserting that all deletions vanish before taking the cokernel in (3).

## 4. The comparison and both directions of the test

On a subdivided square boundary of rank $r$, the flags beginning with line $i$ give, after projecting by that line, the subdivided boundary of the remaining $m$ columns with coefficient $(-1)^i$ in the negative-residue convention. In fact deleting slot $j$ and moving $i$ to the front gives exponent $j+i-\mathbf1_{j<i}$. This differs by one modulo two from $i+j-\mathbf1_{i<j}$. Projection keeps the determinant and erases just coordinate $i$ of the kernel line. Thus the image in (3) is generated by the **total** deletions of the rank-$r$ arrays. All such arrays occur by the square realization in §3. It follows that
$$
 \boxed{(\widetilde H_{n-1}Y_r)_{G_r}\ \simeq\ M_m.}                    \tag{4}
$$
Surjectivity uses the two cone arguments. Injectivity uses the inverse modulo evaluations and deletions just proved, followed by (3).

Under (4), $d_n(j_*x)$ equals the projective determinant sum of $x$ up to the overall choice of total-complex sign. To see the chain identification, assign general admissible vectors to the coloured vertices in rank $m$ on the finite support and all faces. Through degree $n-1$ this gives a simplicial map to the line complex of $X_m$. In degree $n$ take the boundary of the tuple in that complex. This is the obstruction chain. More explicitly use the front and back faces of the simplicial diagonal in the bar double complex, mapping the back faces of dimension $0$ through $n-1$ by the assignment. Successive boundaries cancel by the diagonal chain identity. The omitted last component would have group degree zero and a full $n$-simplex. Its vertical boundary is exactly the signed square boundary. This computes the edge differential because the intervening reduced homologies vanish. Compose with the span subdivision and $s:X_m\to L\subset Y_r$ from (2). Naturality gives the asserted differential. For the covector convention replace $x$ by its inverse-transpose image, or pull back the whole diagram by that automorphism.

Equivalently, if $\beta$ denotes this sum of link cycles before coinvariants, one needs
$$
 \beta=\operatorname{Res}T+\partial U+\sum_b(h_b-1)Z_b
$$
with $T\in Z_n X_r$, $U\in C_n L$, $Z_b\in Z_{n-1}L$, $h_b\in P$. Here take link residues before projection. Existence follows in reverse from (2)–(3) and the definition of coinvariants. The choices use only finite chains. Individual translated faces cannot be used in place of the $Z_b$.

**Connection to the target.** A solution on a finite basis of $\ker B$ supplies the projective decompositions needed for [source recovery](FLAG-OVERLAPS.md#7-the-primitive-coefficient-and-the-remaining-assertion). The unrestricted function version gives $R=CA+HB$, then [common-determinant recovery](COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant) restores all exterior rows. Conversely if $jx$ bounds then (1) forces zero. Under the [first-failure comparison](FIRST-ORBIT.md#4-a-universal-test), solving this on all indicated inputs is equivalent to rational Beilinson–Soulé vanishing. This also handles $\alpha=0$, since the class tested is $jx$. The proof does not give a universal solution.

## 5. A local sufficient test

Here is a variant that needs just an ordered-edge check. In rank $m$ choose transported covectors $p_i$ and unimodular vectors $v_i$ at the vertices of a finite coloured cycle. Suppose the affine differences of the $p_i$ on each top simplex form a split $(m-1)$-frame, using any one of its vertices as origin. Require
$$
                         (p_j-p_i)v_i\in k
$$
on **every ordered edge** up to transport.

Subdivide once. At singleton $i$ use $v_i$. At each larger face $S$ choose a vector taking independent general constant values on a basis of its differences. Allow arbitrary first jets in the remaining coordinates. These spaces split. Every top flag starts at some $i<\{i,j\}$ in the face poset. Its entire determinant has a constant nonzero relation on the divisor, obtained by applying $p_j-p_i$ to the kernel at each zero. The evaluations cannot all be zero since the square is generically invertible.

For admissibility there is just one fixed column in each flag and it is everywhere nonzero. All other columns have free values in each individual fibre. Rank loss below square size costs at least two conditions. For the square use the column at the edge, with $m-1$ free derivative directions. At least one is independent of the fixed column. On the determinant hypersurface the other $m-1$ columns generically span a hyperplane avoiding this direction. The exceptional set costs a second condition. Elsewhere a double zero costs an independent jet equation. These arguments work in both characteristics as in [the varying-covector proof](FLAG-OVERLAPS.md#6-a-sufficient-condition-with-varying-covectors). Only individual top squares and their subfaces are needed. The deficient reduction terminates. Subdivision and changes of choices are compared by the free resolution as in [the group-chain comparison](DETERMINANT-SYMBOLS.md#2-sending-group-cycles-to-rows).

A weaker prescription of one neighbour per incident top simplex does not justify this construction. The first edge in a maximal flag can go through any other vertex. The chosen neighbour may be absent from that edge. Existence of the ordered-edge data on arbitrary primitive sources is open.

## 6. Exact checks

~~~sh
python3 -IB roadmap/residue_source.py --engine ../Riemann-Encabulator-2 --full
~~~

The [replay](residue_source.py) uses two six-vertex simplices with a common facet. At colour $i$ the diagonal label has first entry $2^i$, with all others one. Use the first seven columns of the deterministic [rank-two example](rank_two.py), retaining their first five entries as the transported vertex values. The untransported choices are obtained by applying the inverse diagonal matrix. On each chamber use the six signed maximal minors. Coprimality of norms, simplicity and rank five of the five retained residue columns are checked by good reduction. The two cofactor lists at the shared facet agree projectively by exact substitution. Perturb each lift by a multiple of its determinant as specified in the script.

| Matrix | Columns | Rows | Rank |
|---|---:|---:|---:|
| All three blocks of $B$ | 19 | 69 | 17 |
| Pointed transfer images $C$ in the joint first rows of $C,R$ | 12 | 268 | 12 |

The two prescribed boundaries with their higher witnesses span the kernel. The script constructs and replays $R=CA+HB$. Both repaired chains have 30 terms, and their difference has 60 before residue identification. Deleting the last correction fails on this list. Both inputs are group boundaries. The full command also checks the source equations at $(n,q)=(5,2),(6,3),(15,5)$ including a zero exterior coefficient.

In rank six the replay checks 720 subdivision flags, including every projected link sign, and 870 star terms for circuit lengths three through six. It repeats the sign checks in rank seven. These are finite checks of the formulas. **Open.** Show that the transgression in (1) kills the whole prescribed image, equivalently generate the required total residues simultaneously.
