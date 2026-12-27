# Lifting the lattice of quartic boxes

27 December 2026 · Research proof for review · [Low commutators](LOW-COMMUTATORS.md) · [Two elliptic fibres](QUARTIC-FIBRES.md) · [Signed nerve replay](short_nerve.py)

Let $C$ be a smooth connected projective curve over $k=\overline{\mathbb Q}$ of positive genus, $O$ a point, $F=k(C)$. Use the rational horizontal complexes of [MATRIX-LOOPS §§1–3](MATRIX-LOOPS.md#2-two-sets-of-labels) and determinant-one lifts. Discard pairs with no hyperbolic single label as there. For each remaining pair write
$$
                        t=\operatorname{tr}[g,h]-2
$$
with the group commutator inside the trace.

**Theorem.** Suppose all contributing pairs of $e\in Z_1(\mathcal K)$ have commutator pole order **four** at $O$ and, after reversible changes of the two generators and a common change of frame, have the form
$$
   \begin{pmatrix}\lambda&0\\0&\lambda^{-1}\end{pmatrix},\qquad
   \begin{pmatrix}u&1\\-t/(\lambda-\lambda^{-1})^2&w\end{pmatrix},
   \quad \lambda\in k^\times,\ \lambda^2\ne1,\quad
   u w=1-t/(\lambda-\lambda^{-1})^2 ,                              \tag{1}
$$
where one of $u,w$ is constant. Then $e$ bounds in $\mathcal K$. The functions $t$ may vary across pairs. Repeated roots are allowed. The new case for an elliptic curve includes quartic functions with a nonzero $y$ term in Weierstrass coordinates. The argument also works with a common pole order three.

The theorem applies summand by summand when the single-symbol edge equations separate. It does not assert such separation for mixtures with arbitrary other pairs. Section 6 explains what is needed for those.

## 1. The square residual and its boxes

Fill the edge chains separately in the products of fixed subtrees, obtaining $q$ with $\partial q=e$. Use [LOW-COMMUTATORS §1](LOW-COMMUTATORS.md#1-filling-pairs-and-keeping-the-residual). For $c=Dq$ we have $\partial c=0$. We seek a finite filling of $c$ by single-labelled cubes which **each** belong to $D\mathcal P_3$. Lifting those cubes to $p$ will give $\partial(q-\partial p)=e$ and $D(q-\partial p)=0$.

The two members of (1) generate the original subgroup. Their common fixed set is a box. Indeed at each place the diagonal member forces a splitting by its integral projectors. For a finite zero $x_i$ of $t$ with multiplicity $m_i$, the two off-diagonal entries allow the path with relative exponents $0,\ldots,m_i$. Elsewhere the standard vertex is forced, except at $O$ which is omitted. This is the pullback of a single base edge at $t=0$ along the function $t:C\to\mathbb P^1$, with the edge subdivided according to these multiplicities.

Every single trace is a polynomial in $t$, and a hyperbolic one is nonconstant. By the leading pole comparison of [LOW-COMMUTATORS §2](LOW-COMMUTATORS.md#2-descent-to-one-cubic-function), equality of single labels on a common edge forces the same line $k t$. Indeed the polynomial degrees agree since the pole orders of the parameters agree. After scaling, the parameters can differ only by a constant and both vanish at that edge. Rescale to one common parameter in each group.

Fix one such group, a hyperbolic single symbol $s$ up to conjugation and inversion, and an orbit of vertices at the passive places outside the zeros and $O$. The residual is a cycle in each summand. Choose a contributing box as reference, so $s$ is represented over $k(t)$ with standard passive vertices. All other contributing symbols can be aligned with it over $k(t)$ before aligning the passive data. The traces agree up to sign, and nonscalar two-by-two matrices with the same determinant and trace are conjugate by cyclic bases. This includes conjugation to the inverse with the appropriate symbol sign.

For at most two distinct zeros the cycle is zero by [the two-place argument](LOW-COMMUTATORS.md#3-fixing-a-label-and-the-passive-vertices). Hence the remaining width vectors up to permutation are
$$
                     (1,1,1,1),\quad (1,1,2),\quad (1,1,1).
$$

## 2. Split and ramified edges

At zero on the base, the edge in (1) is reversed by an inverse-conjugator of $s$. Indeed $J=gh-hg$ has determinant $-t$ up to a nonzero constant, and $J$ or $gJ$ works according to the label, as in [the sign calculation](LOW-COMMUTATORS.md#1-filling-pairs-and-keeping-the-residual). This statement concerns the original pair after undoing the words. It fixes the passive vertices. The [local depth argument](LOW-COMMUTATORS.md#3-fixing-a-label-and-the-passive-vertices) on the base gives two possibilities, without assuming simple discriminant.

- If the characteristic polynomial is nonsplit locally at zero, at **every simple zero** of $t$ there is a unique central edge. Every box uses that edge. Project the cellular chains of each such interval to its augmentation times the average of its endpoints, killing the edge. This projection is chain homotopic to the identity by the oriented half-paths from the average to the endpoints. Take the product homotopy by changing one factor at a time. It commutes with the centralizer and inverse-conjugators since even endpoint exchange respects it. At most one other direction remains, so the two-cycle projects to zero. This fills the cycle by cubes within the contributing boxes. Section 3 gives their lifts using the original base edge.
- In the split case all boxes lie on the product of the eigen-apartments. Choose the simultaneous orientation from the base so the reference box is $Q=\prod_i[0,m_i]$. Each other box in the same passive frame is a translate of $Q$. The centralizer $R$ of $s$ in $\mathrm{PGL}_2(F)$ is abelian, acting by translations. Let $\Lambda\subseteq\mathbb Z^d$ be the translations of the subgroup fixing the passive vertices, with $d$ the number of zeros counted without multiplicity. The reference inverse-conjugator acts by $z\mapsto m-z$, and all the others differ from it by such translations. Thus on this grid the symbol complex uses exactly translation coinvariants followed by the **minus** part for that reflection. Each participating translate $v+Q$ has its own inverse-conjugator reflecting it into itself. Composing with the reference one gives $2v\in\Lambda$.

The passage to this subcomplex keeps all edge equations. A matrix matching the fixed label to itself or its inverse acts on the entire indicated apartments or central edges, not just on a chosen cell.

## 3. Which additional cubes really lift?

In the split case let $L$ be generated by $\Lambda$ and the participating offsets $v$. Then $2L\subseteq\Lambda$. We prove that **every** unit three-cube in
$$
                     \bigcup_{v\in L}(v+2Q)                       \tag{2}
$$
with the fixed passive vertices and label $s$ belongs to $D\mathcal P_3$. Here $2Q=\prod_i[0,2m_i]$. Two facts are required. The first is a compatibility statement for all the passive vertices.

**Adding offsets.** For a finite nonzero base place $b$, let $V_b$ denote the standard lattice vertex there. Consider the subgroup of $R$ consisting of elements which, at all places over $b$, act on the standard vertices as **one common local centralizer element over the base**. This is a subgroup because the local linear centralizers commute. More precisely use the actual commutant of the nonscalar lift, modulo scalars. An element acting like $r_b$ on those vertices differs from $r_b$ by a member of their stabilizer in that commutant. Products and inverses preserve this description.

Suppose $r\in R$ sends the pullbacks of a single base vertex $W_b$ to the standard vertices. Then there exists a base centralizer element doing this. To see it, work in bases of $W_b,V_b$ and take one completion above $b$. Rescale $r$ locally to an invertible integral transport. The commuting equation in the two bases is a homogeneous linear system over the base valuation ring after clearing denominators. Its integral kernel extends to the upstairs kernel by flatness of the extension of discrete valuation rings. Reduce an upstairs invertible solution modulo the uniformizer upstairs. It is a combination of reductions of base solutions and the residue field is the same $k$. Lift the coefficients to the base. The resulting base solution has unit determinant in those bases, as required. Its pullback works at every place over $b$. In particular $r$ lies in the subgroup just described.

Intersect these subgroups over all passive base places. Every offset is a sum of the translation vector of a member of this intersection and an integral multiple of $m$. In fact after the base alignment in §1 a contributing box uses one base eigen-edge at zero and single base vertices elsewhere. The former differs from the reference edge by an integer shift, pulled back to a multiple of $m$. The centralizer element bringing its passive vertices to the standard ones satisfies the preceding argument. This also covers $\Lambda$ by taking standard passive data. Since the intersection is a group and translations add, the description holds for every $v\in L$.

**Lifting doubled boxes.** Given $v$, undo the centralizer member just obtained. The passive data now descend to one base vertex at each place, standard almost everywhere. At zero take the corresponding base eigen-edge and extend it by one step in the positive direction. Both eigenvalues are local units. The resulting length-two path is fixed pointwise by $s$, and its pullback contains the whole required box after returning to the passive frame. In the ramified case of §2 use just the original edge of a contributing box, with its own descending passive data.

Glue the middle vertex at zero (an endpoint for one edge) and all the prescribed passive vertices on the affine line. This gives a free module over $k[t]$. A basis adapted to the directions at zero makes $s$ polynomial, with reduction diagonal or upper triangular respectively. As in [LOW-COMMUTATORS §5](LOW-COMMUTATORS.md#5-realizing-every-required-cube-by-actual-pairs), remove the constant reduction and split an elementary word into constant conjugates of elementary factors trivial at zero. Each factor preserves the entire path and passive data and has constant trace. Pull back and return to the specified frame. The product relations for successive prefixes telescope to $-[s]$ on the whole cube, with commuting relations contributing zero as in the cited proof. This proves (2).

## 4. Passing from the actual period group to short steps

Let $Y_j=\bigcup_{v\in L}(v+jQ)$ for $j=1,2$. On this union use the unit cubical subdivision. Let $N_j$ be the nerve of these boxes indexed by $L$. A simplex is a nonempty finite set with each coordinate range at most $j m_i$. On the small union the reflection $z\mapsto m-z$ takes centre index $v$ to $-v$. The cycle of §1 is supported there. Realize its signed chain as the minus eigenspace by averaging in translation coinvariants.

The two maps from the intersection double complex give natural homology isomorphisms
$$
             H_*(C_*(Y_j)_\Lambda)
                    \simeq H_*(C_*(N_j)_\Lambda).
$$
Indeed in one direction the boxes containing a given unit cell form a full simplex on their indices. In the other every nonempty intersection is a contractible box. Translations act freely on cells and on nonempty finite sets of indices, so the two augmentations remain exact in the corresponding direction after coinvariants. This argument also proves naturality for inclusion and, for $j=1$, the reflection. The boxes in $Y_2$ need not be preserved by the same reflection.

Write $L_0$ for the subgroup generated by
$$
                    S=L\cap\prod_i[-m_i,m_i].
$$
The components of $N_1$ are the cosets of $L_0$, by joining adjacent indices. Modulo translations by $\Lambda$ choose one representative $v$ for each component orbit. Translate its indices by $-v$. The quotient now uses $\Lambda_0=L_0\cap\Lambda$. The reflection agrees with index negation because $2v\in\Lambda$. It suffices to show that the minus part of second homology in this component maps to zero in the larger nerve, even using just the vertices of this same coset and the periods $\Lambda_0$.

**Averaging with a controlled change of scale.** The group $L_0/\Lambda_0$ is finite since $2L_0\subseteq\Lambda_0$. For any step $a\in S$, inclusion of the small nerve on $L_0$ into the large one and inclusion followed by translation by $a$ are contiguous. The union of a simplex and its translate has coordinate ranges at most $2m_i$. The simplicial prism is translation-equivariant, so this gives the same map on homology after $\Lambda_0$-coinvariants. These steps generate the group. Precomposing by its average therefore leaves the induced map unchanged.

The average commutes with inversion because inversion permutes the translations. Its image in the small complex is naturally the coinvariant complex for **all** $L_0$ by finite averaging. It is enough to prove
$$
         H_2\big(C_*(N_1|_{L_0})_{L_0}\big)^-=0 .                  \tag{3}
$$
This is where using the enlarged cubes matters. Replacing $\Lambda_0$ by $L_0$ without the equivariant prism would not prove the assertion for the original periods.

## 5. All short-step patterns

Use [short_nerve.py](short_nerve.py) with the signed simplex routine of [translated_boxes.py](translated_boxes.py).

~~~sh
python3 -IB roadmap/short_nerve.py --engine ../Riemann-Encabulator-2
~~~

For each width vector let $R$ be the nonzero integer vectors in the indicated symmetric window, taking the lexicographically positive member of each sign pair. A subgroup generated by short steps is determined by the subset of $R$ it contains. Start with the empty subset. For every as yet absent ray adjoin it, compute an integer echelon basis of the generated subgroup, and intersect with $R$ by successive exact divisions. Keep the least representative under sign changes of coordinates and permutations preserving widths. These symmetries preserve the window and commute with inversion. There are finitely many subsets. This procedure reaches every group up to symmetry by induction on a generating list, since every extension by one vector is tried after transport to the representative. The echelon routine uses integer row subtraction and sign changes. Any nonzero remainder decreases the smallest positive pivot candidate until all entries below that pivot vanish.

For each pattern compute all oriented simplices through dimension three modulo translations and the inversion sign. Sort lexicographically, translate the first vertex to zero and keep the smaller of this and the sorted, translated negative. Reversing $l$ vertices gives sign $(-1)^{l(l-1)/2}$ and inversion adds another minus sign. Drop a negative tie. Compute $d_2,d_3$ by signed omission, checking $d_2d_3=0$. The two relevant numbers are $\#\text{triangles}-\operatorname{rank}d_2$ and $\operatorname{rank}d_3$ over $\mathbb Q$. Check equality separately for each pattern. Encabulator B9 repeats the coverage check for every representative with triangles. The table sums dimensions over representatives.

| Widths | Short sets | Representatives | With triangles | Required | Covered |
|---|---:|---:|---:|---:|---:|
| $1,1,1,1$ | 2,561 | 84 | 47 | 277 | 277 |
| $1,1,2$ | 201 | 60 | 30 | 86 | 86 |
| $1,1,1$ | 64 | 16 | 7 | 13 | 13 |

In particular (3) holds. The replay also gives a prism whose coordinate range reaches two. By §4 the signed cycle lifts to a boundary in the ordinary translation quotient of $Y_2$. Project to the full signed complex and apply §3 to every cube of that finite boundary. This proves the theorem. The search for $p$ can be made terminating by [enumerating finite witnesses](LOW-COMMUTATORS.md#6-termination-and-checks), without deciding the entire period lattice.

## 6. What this resolves

For the semisimple constant-trace reduction at order four on an elliptic curve, the product $uw$ has pole order four. A constant factor gives (1). Two nonconstant factors give the [two-fibre theorem](QUARTIC-FIBRES.md), which treats the primitive image via the odd projection. In fact these two semisimple cases can be combined at pole order exactly four on the same elliptic curve. When $t$ is even under $\iota$ all traces of (1) are in $k[x]$. When $t$ is not even, **no** nonconstant polynomial $P(t)$ is even. Indeed $t$ and $\iota t$ have identical leading pole terms at $O$. In the factorization of $P(t)-P(\iota t)$ the divided difference has nonzero leading term, with multiplier $\deg P$. The other factor $t-\iota t$ is nonzero. A single-symbol identification requires equality of traces up to constant sign, even when the symbol is inverted. Thus there are no shared rows between the even and non-even groups. The pair boundaries separate by ordered pair, so this is a decomposition into actual edge cycles. Apply the two proofs separately. The primitive image of the sum is zero under the [rank-two comparison](MATRIX-LOOPS.md#5-the-edge-equation).

Within (1) the result allows all the indicated parameter lines together. It does not justify splitting off a subchain whose single-symbol boundary cancels only with pairs of another kind. In particular a unipotent reduction can have a trace difference of order two and individual traces outside the rational $x$-line. [The shared-edge argument](MIXED-QUARTICS.md) handles all such mixtures through order four. Neither this calculation nor the earlier [affine trace family](FOUR-PATTERNS.md) proves the unrestricted edge equation. The all-weight question is a separate [filling problem](FLAG-CUT.md).
