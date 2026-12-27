# A terminating square reduction for pairs with a unipotent member

26 December 2026 · Research proof for review · [Matrix presentation](MATRIX-LOOPS.md) · [Exact checks](matrix_loops.py)

Use the notation of [the edge equation](MATRIX-LOOPS.md#5-the-edge-equation) on a pointed smooth projective curve $(C,O)$ over $k=\overline{\mathbb Q}$. This calculation concerns degree four and weight two. It works in particular for elliptic curves. All chains are rational.

**Family.** Take either order of the following two projective matrices. Use determinant-one lifts $g,h$ with
$$
     g\ne I,\quad \operatorname{tr}g=2,\qquad
     \operatorname{tr} h=\tau+c y,\qquad
     \operatorname{tr}(gh)=\tau+d y.
$$
Here $\tau\in k-\{0,2,-2\}$, $c,d\in k$ with $c\ne d$, and $y\in k[C-O]$ has two or three simple zeros and no other zeros. All parameters, including the function $y$, may vary from pair to pair on the same curve. On an elliptic curve in short Weierstrass form the second affine coordinate supplies a three-zero example. A general translate of the first affine coordinate supplies two zeros.

**Result.** Every cycle in $\mathcal K_1$ supported on this family bounds in $\mathcal K_2$, using only pairs from the family. Thus any input admitting [MATRIX-LOOPS (7)](MATRIX-LOOPS.md#5-the-edge-equation) of this form has zero primitive image. We do not know that every input can be put in this form.

The [trace-fibre proof](TRACE-FIBRES.md#6-edge-cycles-and-termination) now removes the restrictions on degree, number of zeros and multiplicity for this family.

For [arbitrarily many directions](TRANSLATED-BOXES.md) the corresponding calculation works under a further condition on the translates. The unrestricted finite test fails for an abstract subgroup in four directions.

## 1. Common fixed cells

Group first by the line $k y$ and the constant $\tau$ up to sign. Fix representatives and a root $\lambda$ of $\lambda+\lambda^{-1}=\tau$. Use
$$
 U_a=\begin{pmatrix}1&a\\0&1\end{pmatrix},\qquad
 B=\begin{pmatrix}\lambda&0\\y&\lambda^{-1}\end{pmatrix},\qquad
 H_{l,r}=U_l B U_r .
$$
Every pair in the group has a simultaneous projective frame with $g=U_a$ and $h=H_{c,0}$, $a=d-c$. In fact choose the unipotent frame first. The trace difference then forces the lower left entry of $h$ to be $y$. Conjugate by an upper unipotent over the function field to put the bottom right entry at $\lambda^{-1}$. The determinant and trace force the remaining entries. The ambiguity of splitting $c=l+r$ is conjugation by a constant upper unipotent. Each distinct global ordered pair is used only once. The common centralizer in $G$ is trivial since the unipotent trace is nonzero and the second trace is not identically zero, and the matrices do not commute.

The obstruction function [MATRIX-LOOPS (10)](MATRIX-LOOPS.md#7-a-restriction-on-the-pairs-that-can-matter) is $a^2 y^2$. Away from $O$ and the zeros the only common fixed vertex is standard. At each zero the common fixed subtree is a path of **length two**.

Indeed at the standard vertex $U_a$ has just one invariant residual line, spanned by the first basis vector. This is the first direction for both matrices. In the neighboring lattice with basis $e_1,y e_2$, the upper unipotent becomes the identity on reduction, and the other matrix reduces to
$$
                   \begin{pmatrix}\lambda&0\\1&\lambda^{-1}\end{pmatrix}.
$$
The second coordinate line is the direction back, leaving exactly one direction forward, that of the eigenvalue $\lambda$. There are no further vertices by the diameter bound two. The initial calculation with a single edge at each zero would miss this extra neighbor. Use the complete box $Q=[0,2]^m$, where $m$ is the number of zeros, with its unit cubical cells. At each factor the path is independent of $l,r,a$. Every constant upper unipotent fixes the whole box pointwise.

Each $H_{l,r}$ is conjugate by such a matrix to $g_s=U_s B$ with $s=l+r$. It contributes zero to the single-symbol space for $s=0$. Otherwise it is hyperbolic at $O$ with trace $\tau+s y$. Use the same rule for the product with $U_a$, replacing $s$ by $s+a$. Thus on labels alone $D$ is the matrix
$$
               M:(U_a,H_{l,r})\longmapsto [s]-[s+a]
$$
in either order, setting $[0]=0$.

**Separation of groups.** If two nonzero single labels contribute to a common edge or square row, their traces agree up to sign, since conjugation and inversion preserve projective trace squared. The active point of any such edge is fixed by the action on the index set of places. At this point both functions vanish, giving equality of the constants up to sign. After choosing that sign the nonconstant terms agree, so the two functions span the same line. Within a group different nonzero parameters give distinct labels since $\tau\ne0$. Thus the equations on edges and squares separate over the groups even for a mixed input.

## 2. Single-label identifications

Fix $s\ne0$. In degrees one and two the map $p_s$ from box cells to the single-symbol chains is a quotient by a translation subgroup
$$
         \mathbb Z(1,\ldots,1)\subseteq \Lambda_s\subseteq\mathbb Z^m
$$
and simultaneous inversion with the extra minus sign of the symbol. Carry orientations with each operation. Compare two cells in the box whenever these operations in the ambient grid relate them.

To see this, at each zero the eigenvalues of $g_s$ are distinct on reduction. The standard lattice splits by its eigenprojectors. Both forward steps in §1 follow the eigenline with residual eigenvalue $\lambda$. The path lies in the eigen-apartment. The centralizer is the quadratic torus of [MATRIX-LOOPS §3](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). Restrict it to elements fixing the standard vertices outside the zeros and $O$. Its translations on the $m$ apartments give the subgroup $\Lambda_s$. The matrix $g_s-\lambda I$ has determinant $-\lambda s y$. It centralizes $g_s$, is invertible integral at every other horizontal place and translates by a common unit step at the marked points. Also
$$
            J_s=\begin{pmatrix}1&-s\\(1-\lambda^2)/s&-1\end{pmatrix}
$$
is invertible constant and satisfies $J_s g_s J_s^{-1}=g_s^{-1}$. It fixes the standard vertices and reverses the $m$ apartments. All inverse-conjugators arise this way followed by a centralizer element. This proves the description, including all possible identifications. The subgroups for different $s$ may differ.

## 3. Exhausting the possibilities

For an oriented cell of dimension $j$ record its active directions in increasing order and its lower corner. Modulo common translations record the first $m-1$ coordinates minus the last. The spread of a vector here is the maximum minus the minimum after adjoining zero. Both the corner and the lower corner of the reflected cell have spread at most two. The reflected corner in the original coordinates is minus the original corner minus the indicator of the active set. The combined sign is $(-1)^{j+1}$.

Only the part in spread at most four of a subgroup of $\mathbb Z^{m-1}$ matters for these comparisons. Replace the subgroup by the span over $\mathbb Z$ of that part, which changes no such comparisons.

- In rank zero there is one possibility.
- In rank one a generator must have spread at most four, since some nonzero multiple does.
- In rank two two independent vectors of spread at most four have absolute determinant at most sixteen. This follows by maximizing a bilinear form over the hexagon with corners $(1,0),(1,1),(0,1)$ and their negatives, scaled by four. Thus the index of the generated subgroup is at most sixteen. Enumerate Hermite bases $(a,0),(b,c)$ with $a,c>0$, $ac\le16$, $0\le b<a$.

Intersect again with the spread-four set and discard duplicates. This gives five patterns in two directions and 131 in three. To label a corner take the least vector of spread at most two in its coset, testing differences in this finite part. Do the same for the reflection. Choose the earlier version with the indicated sign if reflected. Kill a tie with negative sign. This works even if the representative used as key is not itself a box cell.

## 4. A finite solution on the whole box

For each group take the finite set of nonzero parameters occurring in its single labels. Adjoin, for each such $s$, the pair $(U_s,B)$. Its $D$-value is $-[s]$ with exactly the map $p_s$ of §2 on cells. In the pair space choose a basis of $\ker M$ and these independent extra columns as a complement, using any already present column only once. This works even when the subgroups $\Lambda_s$ differ. Every copy uses the same ordinary box boundary. In this basis the task separates into ordinary cycles and cycles in $\ker p_s$ for individual $s$.

For the first part fill ordinary one-cycles in $C_1(Q)$. For the complement fill one-cycles in $\ker p_s$ with squares in $\ker p_s$. These two finite equalities hold by the following exact calculation.

    python3 -IB roadmap/matrix_loops.py --engine ../Riemann-Encabulator-2

| Directions | Edges | Squares | Ordinary cycle rank | Subgroup patterns | Range of kernel dimensions on edge cycles | Missing in each pattern |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 12 | 4 | 4 | 5 | 3–4 | 0 |
| 3 | 54 | 36 | 28 | 131 | 17–28 | 0 |

For each pattern take every square with zero image and differences with the first square of the same signed orbit, adjusting the coefficient sign. These generate the square kernel. The [replay](matrix_loops.py) checks every boundary against all required rows and performs rational elimination. Encabulator B9 independently checks the coverage ranks and rejects a reversed incidence. These computations give a terminating algorithm by solving the finite systems and changing the pair basis back. The resulting chain belongs to $\mathcal K_2$, with the prescribed original edge boundary.

One need not decide whether a proposed extra translation is impossible to run this algorithm. Enumerate centralizer witnesses for the finitely many possible identifications, starting with the common translation and inversion. Use the function field over the algebraic numbers with exact equality. Each witness can be checked on the finitely many places of nonintegrality and on all marked fibres. At any stage test the actual given edge equations using only witnessed identifications. They eventually hold since the input is a cycle. Use the smallest subgroup generated by those witnesses. The rank calculation applies to this subgroup too, and all its square identifications are genuine. This proves termination on promised inputs.

## 5. A concrete comparison on the elliptic curve

The general proof permits extra translations. For an independent check we determine the actual rows for $E:y^2=t^3+17$, $\lambda=2$ and $s=1,2,3$. In this case only common translations occur in comparisons between box cells.

Write $u$ for the eigenvalue of $g_s$ with $u+u^{-1}=5/2+s y$. Use its quadratic field $L$ over $F$. Over each $P_i$ with $y=0$ the two values are $2,1/2$. After using $J_s$ if necessary, an identification is by the centralizer $R=L^\times/F^\times$.

The three translation lengths are signed differences of the two eigenvalue valuations at each $P_i$, with the same convention at all three points. Outside these three points and $O$ the identifying element fixes the standard vertices. The ratio $\beta=b/\bar b$ of a representative $b\in L^\times$ is therefore a unit at all those places. The bar is the automorphism interchanging $u$ and $u^{-1}$.

For two cells in the box, the spread (largest minus smallest) of the three translations is at most four, even when comparing a reflected cell to an unreflected one. If they differ, multiply the ratio by a power of $(u-2)/(u-1/2)$ to subtract the common minimum from the valuations over $u=2$. This gives the three valuations $0,m,d$ in some order, with $1\le d\le4$ and $0\le m\le d$. Over $u=1/2$ they are the negatives. The two remaining places are above $O$, and there $u$ has opposite orders three by its trace. The leftover valuations sum to zero. Multiply by a power of $u$ to arrange valuations $n,-n$ at $0,\infty$ in the $u$ coordinate, with $n=-1,0,1$. The calculation below excludes every such function. This proves that the translations must be equal, so the relations already listed are complete.

### The jet calculation

Choose $w_0=t/\sqrt[3]{-17}$, so
$$
       w_0^3=1-\rho(u+u^{-1}-5/2)^2,\qquad
                        \rho=1/(17s^2).                            \tag{1}
$$
Require the polynomial $u^2-\rho(u^2-5u/2+1)^2$ to have simple roots. This omits only finitely many $s$ and holds for $1,2,3$, since a repeated root would force $u=\pm1$ and $17s^2=(\pm2-5/2)^2$. The extension over $k(u)$ is cubic by the order two pole on the right, and $u,w_0$ generate $L$. At both zero and infinity there is a unique place, totally ramified, with $w_0$ of order $-2$.

Multiply the hypothetical function above by $(u-1/2)^d$. The result is regular away from zero and infinity, with orders at least $n$ and $-3d-n$ there. Consequently it is a linear combination of
$$
       u^i w_0^j,\qquad
       0\le j\le2,\qquad 3i-2j\ge n,\quad 3i+2j\le 3d+n.          \tag{2}
$$
Indeed the affine equation (1) off zero and infinity is smooth by the simple-root condition, so its coordinate ring is already normal. All regular functions there are Laurent polynomials in $u$ with basis $1,w_0,w_0^2$. Distinct monomials in this basis have distinct orders at each of the two omitted places.

At the three points above $u=2$ impose vanishing to orders $0,m,d$ respectively, and above $u=1/2$ impose $d,d-m,0$ in the matching order. In each fibre order by $w_0=1,\zeta,\zeta^2$ for a primitive cube root of unity $\zeta$. These match the same base points $P_i$ in the two fibres. Require the matrix of the vanishing conditions on (2) to have full column rank, for every $d,m,n$ above and each ordering of the base points. This additional test establishes that the common translation suffices in this example. Full rank excludes the desired nonzero function. In computing the jets put $x=u+u^{-1}-5/2$. Around either centre the $j$th power of $w_0$ is its constant value times
$$
                           1-j\rho x^2/3
$$
through order three, since $x$ vanishes there. Thus for each fixed ordering and $d,m,n$ the entries are polynomial in $\rho$.

The [script](matrix_loops.py) verifies full column rank for $s=1,2,3$ by reducing at $1009$ with $\zeta=374$. The $126$ matrices have at most nine columns. All denominators are invertible there. A nonzero maximal minor modulo this prime is nonzero in characteristic zero. In these three rational cases cycling the ordering just rescales the columns, and interchanging the last two roots is field conjugation. This covers all six permutations. For arbitrary parameters test both root choices. Since the minors are polynomial and each test succeeds at $s=1$, the excluded parameters form a finite set.

The same script tests four genuine ordered pairs from the associativity identity for $U_1,B,U_2$. On one square their four circuits have signed single-label map of rank three with one relation. B4 verifies the graph basis and this kernel, and B10 checks the joint cancellation. A changed sign and a missing basis circuit are rejected. The checks include [the mixed trace condition](MATRIX-LOOPS.md#6-a-presentation-using-only-integral-tuples-up-to-simultaneous-conjugation) on two individually admissible triples whose union is inadmissible. Conjugate the triple by $\operatorname{diag}(1/y,y)$. The mixed product of the shifted $U_1$ with the original $B$ has trace $5/2+1/y$. These finite calculations do not show that the family generates arbitrary edge classes.
