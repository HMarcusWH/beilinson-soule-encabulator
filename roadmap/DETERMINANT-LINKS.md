# Simultaneous generation at prescribed determinants

27 December 2026 · Research proof for review · [Paired stars](PAIRED-STARS.md) · [Global reduction](ELLIPTIC-HEIGHT.md) · [Exact replay](determinant_links.py)

Use the [rank-two orbit chains](STAR-KERNEL.md#1-complementary-minors-and-the-full-kernel) over $A=k[C-O]$ with $k$ algebraically closed, in any characteristic. Use rational coefficients and $n\ge4$. For a set $S$ of **nonconstant** function labels let $\rho_S$ retain every tuple having **at least one** minor in $S$. A label includes the function up to a nonzero constant. Let $J_n$ be the [residue array of a tuple](PAIRED-STARS.md#3-a-residue-test-on-the-collected-target).

**Theorem.** Suppose $v\in P_{2,n}$ satisfies $dv=Dv=0$. For every finite $S$,
$$
  \boxed{\quad \rho_S v\in\rho_S dD P_{3,n+2}
        \quad\Longleftrightarrow\quad
      J_n(v)_f\in\delta\overline W_{n+1}(f)\quad(f\in S).\quad}       \tag{1}
$$
This includes **all** the exterior rows touching any of these determinants. It allows coincidences between the other minors. One can also take $S$ to consist of all nonconstant labels of bounded pole order, all labels vanishing at any of finitely many affine points, or the union of these sets with a finite set.

Every prescribed input satisfies the right side, including the remaining elliptic sign after the [stable comparison](STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling). The left side has a terminating construction for these inputs. At $n=4$ include the inverse images under $\iota$ in $S$ to use the signed projector. Complementation preserves the set of six labels. The resulting mixed preimage of the signed part may be required to be even under $*$ and odd under $\iota$.

**Scope.** The quantifiers here are $\forall S\,\exists U_S$. A single $U$ working at every determinant would give a global filling modulo constant configurations. Section 5 measures the difference in an example. There is no uniform stabilization assertion in (1).

## 1. Rectangular arrays at one determinant

Fix a nonconstant $f$ with simple affine zero set $Z$ and put $G=(k^\times)^Z/k^\times$. Let $B_{p,q}$ for $p,q\ge1$ consist of configurations in $P_{p,p+q}$ with the first $p$ columns distinguished as a pivot of determinant $f$ up to a unit. Apply orientation signs separately to permutations of the pivot and of the other $q$ columns. In rank one take the pivot function followed by an admissible list. Keep the marking, including if another minor has the same label. Write $L$ for signed projection by one pivot column, and $R$ for signed deletion of a column outside the pivot, numbering from zero within each list. They commute, with square zero separately. In a full mixed boundary on these slots the sign for this part is $(-1)^{p-1}LR$.

Here is a useful description by functions. For pivot matrix $M$ and remaining columns $N$ put $X=fM^{-1}N$ over the fraction field, fixing a representative of $f$. Its entries are integral. They are the minors replacing a single pivot slot up to a common unit. Each is invertible on $Z$. There
$$
                     X_{ij}=u_i v_j
$$
pointwise by the adjugate formula. In particular the $u_i$ give the pivot kernel line, with all entries nonzero. We use $u_i,v_j$ as elements of $G$. Their common freedom is $u_i\mapsto gu_i$, $v_j\mapsto g^{-1}v_j$. A replacement of $r$ pivot positions by $r$ other slots has label
$$
                  \det(X_{I,J})/f^{r-1}.                             \tag{2}
$$
This follows by taking minors in the frame $M$. The operations $L,R$ just remove a row or column of $X$. Taking complementary minors and putting the new pivot first exchanges the two directions and transposes the replacement data up to signs on representatives. When treating the two lists as separately ordered, use transposition without the sign of moving the lists past one another.

Conversely, an integral $X$ with the indicated factorization at $Z$ comes from a configuration if its minors (2) and $f$ pass the usual nonzero, simple and adjacent-disjoint tests. Choose a pivot with determinant $f$ and kernel line $u$ on $Z$ by the [kernel-line construction](DETERMINANT-SYMBOLS.md#1-rows-and-moves), also valid for $p=2$. Then $MX/f$ is integral. Fibrewise independence through size $p-1$ follows because a dependent sublist of size $p-1$ would force two adjacent maximal minors to vanish. Smaller sublists extend to that size. The rank-one statement uses function lists. Independent constant scalings of the entries of $X$ are allowed only insofar as the resulting replacement data are the same up to row and column units. Indeed after fixing one reference point of $Z$, one can normalize all entries to $1$ there using just row and column units.

Complete the edges of the rectangle by
$$
   B_{p,0}=C_{p-1}(G)_G,\qquad B_{0,q}=C_{q-1}(G)_G ,
$$
using oriented simplices on the set $G$ modulo translation. Use the ordered lists of $u_i^{-1}$ and $v_j$ respectively. Forgetting the last column or last row gives just that list. A repeated entry gives zero. These definitions are compatible with all the face operations used below.

**Exactness in each direction away from the axes.** For fixed $p\ge1$ the augmented $R$ complex down to $B_{p,0}$ is exact. Fix the ordered pivot. Its projective data are precisely the array of kernel coordinates modulo common point scaling and slot units. The pivot with this data is unique up to frame and slot changes by the adjugate argument. Its pointwise stabilizer modulo scalars is trivial, since the nonzero kernel coordinates at any one zero force equal slot scalings. The possible column extensions are the augmented chains of a complex in which any finite set of simplices admits a common cone. Use the [general vector construction](DETERMINANT-SYMBOLS.md#1-rows-and-moves) with the pivot included in every list. In rank one add a function avoiding the finitely many old zeros. Passing to the signed coinvariants of the finite pivot permutations preserves exactness. This also handles a vanishing oriented pivot. Transposition proves the assertion for $L$ at fixed $q\ge1$.

A refinement used below is that in all these conings every **new maximal minor** can avoid a prescribed finite list of labels, be nonzero at finitely many prescribed affine points, and have pole order greater than any prescribed threshold. Each minor involving the new vertex is a nonzero linear map on the space of candidate sections with unbounded image as the allowed pole grows. At a prescribed point independence of the old $p-1$ columns makes evaluation surjective. Thus these extra conditions remove finitely many proper linear subspaces in a sufficiently large section space. This remains true under transposition by (2) or complementary minors. When coning on an ordered pivot followed by signed coinvariants, one may first average over the finite permutations, then cone and project. Only old minor labels and freshly chosen ones occur.

## 2. The obstruction and its inverse construction

Define
$$
         \eta(X)=[u_1^{-1},\ldots,u_p^{-1},v_1,\ldots,v_q]
                                       \in C_{p+q-1}(G)_G .
$$
Subscripts in this display merely list the entries. It is well defined since all entries change by the same translation. On the axes use the identity. With $\delta$ ordinary deletion,
$$
                    \delta\eta=\eta L+(-1)^p\eta R.                  \tag{3}
$$

For $w\in B_{2,q}$ with $Lw=Rw=0$, $q=n-2$, one has
$$
                  w\in LR B_{3,q+1}
              \quad\Longleftrightarrow\quad [\eta(w)]=0
                                \text{ in } H_{n-1}(G;\mathbb Q).    \tag{4}
$$
The simplex with translation computes the displayed group homology since every stabilizer of a finite nonempty subset under translation is finite. Thus the obstruction can also be evaluated in $\bigwedge^{n-1}(G\otimes\mathbb Q)$ by wedging differences from the first entry. The equivalence itself only needs the signed simplex chains.

The forward direction follows from (3) on $R$ of a preimage. For the inverse take the following finite sequence of lifts.
$$
\begin{aligned}
 A_i&\in B_{2+i,q+1-i} &&(1\le i\le q),\\
 L A_1&=w,\qquad L A_{i+1}=R A_i &&(1\le i<q).
\end{aligned}
$$
The lifts exist by §1 since $L$ and $R$ commute. The last $T=R A_q\in B_{n,0}$ is a cycle. By (3) its homology class is that of $\eta(w)$ up to sign. Take $F\in B_{n+1,0}$ with $L F=T$. An explicit deletion preimage of $\eta(w)$ gives one by successively adding signed $\eta(A_i)$ using (3). Return in the other direction by choosing
$$
 \begin{split}
       &C_{q+1}\in B_{n+1,1},\qquad R C_{q+1}=F,\\
       &C_i\in B_{2+i,q+2-i},\qquad
                  R C_i=A_i-L C_{i+1}\qquad(i=q,\ldots,1).
 \end{split}
$$
Each right side is $R$-closed by the preceding step, with the first lift taken over the augmentation. Now $LR C_1=w$. No implicit choice of a bounding group chain is involved.

## 3. Restoring the original tuples

For a rank-two tuple with a **unique** occurrence of $f$, move its two slots to the front with the permutation sign and keep their original order. This identifies the corresponding orbit space with marked rectangles having no additional minor labelled $f$. For a sum supported on these and on tuples without $f$, denote the marked part by $w$. Under that identification,

- $Rw$ is the part of $dv$ retaining $f$,
- $Lw$ is the part of $\Gamma v$ retaining $f$, with that function first,
- $\eta(w)=-J_n(v)_f$.

Indeed with the pivot in slots zero and one, the minor at slot zero against a remaining slot is the **second** row of $X$ up to sign and a unit, and the corresponding minor at slot one is the first row. The two pivot stars give the first-row deletion minus the second-row deletion. To check the last sign translate the concatenated list in §2 by the second pivot kernel coordinate. Interchanging its first two entries gives exactly [the residue array](PAIRED-STARS.md#3-a-residue-test-on-the-collected-target). No other star can contain $f$.

If the hypotheses on the right in (1) hold, apply (4). In all conings avoid $f$ for every new minor. The lifted grids inherit at most the single marked occurrence. More precisely, every old minor in an extension is inherited from the face being extended, and coning a linear combination extends its simplices individually. New pivots at an augmentation carry just $f$. Thus in the unmarked $dD C_1$ a surviving minor can equal $f$ only when its pivot slot was projected and a nonpivot slot was deleted. The sign $(-1)^{3-1}$ is positive. Consequently subtracting $dD C_1$ removes every occurrence of $f$, with exact cancellation on the new rows containing $f$ as well.

### Multiple occurrences in any degree

Nonconstant equal minors have disjoint pairs of slots. Suppose the maximum multiplicity is $a\ge2$. On each tuple attaining it put the $2a$ paired vertices first, with orientation sign. Organize by the core of these paired vertices up to frame, scaling and permutation. The remaining slots form a cycle for deletion with that core fixed. Indeed these are precisely the terms in $dv$ still having multiplicity $a$. When there are no remaining slots use the augmented complex in degree $-1$.

The stabilizer of the core modulo scalars is finite by three distinct generic lines. Average and cone the remaining slots by one general rank-two vector, avoiding $f$ on all new minors. This gives a chain $T$ of length $n+1$ with $dT$ equal to the top part modulo lower multiplicities. For each of its tuples prepend $e_3$ and lift the other entries to rank three by appending one coordinate each. Projection from $e_3$ recovers the tuple. Choose the added coordinates so that every triple minor not using $e_3$ avoids $f$ and meets the open conditions of §1.

For clarity, the minors containing $e_3$ are the old pair minors. At a point where an old pair is proportional, avoid proportionality of its lifts by one nontrivial linear condition. Every old triple spans, so its lifted determinant has arbitrary first jets from the added coordinates. For two lifted triples sharing a pair the equations in the two unshared coordinates are independent away from the finitely many zeros of that pair. At those zeros avoid both. This gives the required open conditions with any extra finite exclusions as in §1. Projecting from any slot other than $e_3$ retains at most one $f$ because the equal pairs are disjoint. Subtract the mixed boundary of these lifted tuples. Multiplicity drops, so iteration reaches §3.

### Finishing the argument

[The residue identity](PAIRED-STARS.md#3-a-residue-test-on-the-collected-target) makes $J_n(dD U)$ a deletion boundary at each determinant by applying it to $D U$. This proves necessity in (1) and preserves the hypotheses after each subtraction. Clear the finitely many labels of $S$ appearing on the initial support in any order. Keep the other labels of $S$ out of every fresh choice by §1. The same proof works with the infinite exclusions stated in (1), since only finitely many of the initial labels belong to them. Multiplicities are reduced before the single-pivot step.

For effective inputs one can enumerate the lifts with the displayed identities and exclusions. Alternatively enumerate admissible $P_{3,n+2}$ columns and solve for $\rho_S v$ over all projected rows seen, retaining all exterior rows of this projection. The preceding theorem proves a stopping index when (1) holds. The constructive proof also explains why using the unrestricted projection to a bounded list of quadruples would lose the local obstruction.

## 4. A strict limit on decreasing the pole by coning

On an elliptic curve in characteristic zero take $f$ of exact order $d$. In a $3$ by $3$ filling grid, suppose all nine single replacements have order **strictly below** $d$. The pivot is taken in $P_{3,6}$, so $\det X$ is nonzero. Evaluation of $L((d-1)O)$ on $Z$ is injective, with image the hyperplane with weights $(\omega/df)(P)$ for a nonzero invariant differential $\omega$. Use the [residue calculation](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set), or sum residues of $x\omega/f$ and compare dimensions for $d\ge2$.

The three row factors $u_i$ must be independent in $k^Z$. A dependence would, after multiplying by each column factor and using injectivity, give a dependence between the rows of $X$. The same holds for the three column factors. These two three-spaces are orthogonal under the nonsingular weighted pairing, since every entry evaluates in the hyperplane. Therefore
$$
                              d\ge6.                                 \tag{5}
$$
In particular there is no such grid at order five. This excludes a straightforward strict descent. It does not exclude equal-order moves, temporarily higher orders, or a sum with all higher terms cancelled.

**One step above this obstruction.** [Strict elliptic descent](STRICT-GRIDS.md) removes one highest order under open conditions starting at six, including ties between distinct determinants.

## 5. Exact example at the first remaining order

Run

~~~sh
python3 -IB roadmap/determinant_links.py --full --engine ../Riemann-Encabulator-2
~~~

The [script](determinant_links.py) uses the [RE2 rational relative image routines](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d6bd63f748196c6728807f4a00d954a2ed86b5ff/verification/check_relative_image.py). Work first with three independent prime directions in $G$. On the homogeneous translation complex take the ordered partial sums of the three coordinate vectors in all six orders with permutation signs. This cycle has wedge coefficient six. Cone it to $B_{4,1}$ in two different ways, giving $a,c$, and cone $La,Lc$ on the right, giving $b,d$. Then
$$
                w=Lb,\qquad z=Ld
$$
are simultaneous cycles. Subtract the transpose of each grid, with the two coordinate lists negated on exchange since the first list in $\eta$ is inverted. Both differences have wedge coefficient $-12$. Consequently neither can be filled individually at the pivot, even with arbitrary auxiliary grids. Their difference fills. Indeed take $Rh=a-c$ and $Rk=b-d-Lh$. Then $LRk=w-z$. Antisymmetrize. RE2 solves on the resulting list and separately rejects both individual targets.

| Computation | Value |
|---|---:|
| Signed difference before curve inversion | 72 rows |
| Other rows at the pivot before inversion | 318 |
| Mixed columns | 48 |
| Rank and exterior rank | 48 and 47 |

For the actual functions use $y^2=x^3+17$, $f=(x-2)(y-1)$. The two points with $x=2$ have $y=\pm5$, and the other three have $y=1$. The torus coordinates are valuations at $2,3,5$ of the ratio of a value on the first block to one on the second. Thus the abstract wedge is detected on the subgroup of rational ratios. It is still nonzero over $\overline{\mathbb Q}$ since the subgroup embeds after rationalization, and exterior powers preserve injections. For a required positive rational ratio $a/b$ the lift is
$$
           24 b+(a-b)(x^3+16)+\lambda f
$$
divided by $b$ with a chosen integral $\lambda$. The code clears denominators before expanding (2) and checks each division in the curve ring. It verifies all 20 maximal minors per grid, including simplicity and disjointness by good reduction. The counts at orders five, six and seven are respectively 48, 432 and 480 over the grids. The pivot is the only order-five minor in each. All targeted squares have minor orders $5,6,6,6,6,7$ and span at least four dimensions. In particular they generate the function field by the relatively prime orders, and neither plane admits a constant vector.

Take the unnormalized signs $1-*$ and $1-\iota$ on the output. The pivot and its curve inverse are distinct. The code checks the full signed mixed column against its rectangular part for every grid. On the two pivots the 48 columns produce 144 target rows and cancel all 636 other rows. There are 4,140 distinct rows across the full columns. The **same solution** has 2,688 nonzero rows off the two pivots. Of those, 960 have three order-six labels and 1,728 have one. All 4,140 rows have span four and both orders six and seven. Thus even the [stronger global projection](DUAL-CONES.md#1-the-new-test) retains them all. The isolated 144-row target fails both outgoing tests without them. The full sum passes both outgoing tests. These are local examples, with no assertion that either isolated target arose from a prescribed group cycle.

**Open.** For the surviving rows of [the global test](DUAL-CONES.md#1-the-new-test), remove all determinants with one finite chain, or show that the coefficients left over have a separate terminating repair. The example and (5) show why merely running (1) at each observed label does not prove this.
