# Cross-pencil cancellation in defect three

26 December 2026 · Research proof for review · [Descent](DESCENT.md) · [Reconstruction](elliptic_switch.py) · [Certificate](evidence/pencil-switch/gap.json)

Let $E/\overline{\mathbb Q}$ be elliptic. Use the signed rational complex $\mathcal C$ and its [defect filtration](DEFECT.md#1-defect-and-a-distinguished-orientation) $D_r$. The subscript $T$ means ordinary coinvariants under simultaneous translation by $T=E(\overline{\mathbb Q})$. A superscript $-$ means odd under inversion. Defect subspaces are spanned by invariant subsets of the signed basis, so passing to these coinvariants respects their inclusions and quotients.

**Result.** In $((D_3/D_2)_T)^-$, cancellation across different cubic pencils reduces to one problem on lists of **complete fibres without marks**. All relative four-cycles with zero alternating deletion on these lists reduce to zero. This includes every relative cycle with at most three occupied fibres per cell. No uniformity of the pencils or restriction to unramified fibres is required. Section 4 describes the residual group exactly. [All relative classes lift in the translation quotient](LOWER-LIFT.md). The step from this relative theorem to actual classes uses [additional comparisons](VOLUME.md).

## 1. Two ends of each incidence

Use [aligned presentations](DESCENT.md#2-a-restricted-descent-in-defect-three). Remove evaluation cells and the pattern $2+2$ by the explicit reductions there. In a base-point-free cubic pencil, modification lowers defect. Deletion contributes in defect three precisely on triples occupying three distinct fibres. Use ordinary alternating deletion $\partial$ to record these terms, so the top differential has the opposite sign.

Form a bipartite graph. Order the three positions throughout and impose the sign of permutations. Take simultaneous translations throughout.

- **Fibre vertex $Q$.** Keep the three distinct ordered fibre divisors $(G_1,G_2,G_3)$, each of degree three. Two of them determine the pencil since the divisors are disjoint and their sections span it.
- **Incidence $e$.** Choose one mark $x_i$ from each $G_i$. Keep $Q$ and all three choices.
- **Marked vertex $P$.** Keep the signed three-cell but forget the minimizing line, hence also the chosen chart. Section 2 gives the identifications.

Write $J(e)=Q-P$. The incidence vector $w$ of a four-chain is the sum of its distinct-fibre deletions with their signs. Its marked component vanishes for a relative cycle. Its fibre component is
$$
 b=\partial f,\qquad
 f=\sum [G_1,G_2,G_3,G_4],                                      \tag{1}
$$
where $f$ retains coefficients and order but only the cells occupying **four** fibres. Indeed a $2+1+1$ list gives a difference of two edges at the same $Q$, and $3+1$ gives no edge. A four-fibre list has a unique minimizing line by [the two-line inequality](DEFECT.md#1-defect-and-a-distinguished-orientation). This makes $f$ independent of chart. An evaluation cell cannot have a four-fibre chart by that uniqueness.

## 2. Changing the line

Write $G_i=(x_i,y_i,z_i)$ as a multiset and let $m$ be the common elliptic sum. For $\{i,j,k\}=\{1,2,3\}$ the following change fixes the chosen marks in their original positions.
$$
\begin{aligned}
 G'_i&=(x_i,y_i,x_j+x_k-z_i),\\
 G'_j&=(x_j,x_k+y_k-z_i,x_k+z_k-z_i),\\
 G'_k&=(x_k,x_j+y_j-z_i,x_j+z_j-z_i).                             \tag{2}
\end{aligned}
$$
It is allowed to interchange $y_i,z_i$ before applying this formula.

**Geometry.** Let $A$ be the degree-three quotient. The lift of $A(-x_i-y_i)=\mathcal O(z_i)$ exists by the kernel-section criterion, including a double zero when $x_i=y_i$. It is unique by positive degree and saturated by stability. Reverse $x_j,x_k$ and twist by $\mathcal O(x_j+x_k-z_i)$ to normalize. The sign is positive. A degree-two subline in the new bundle would come from a line of degree at least one surviving both modifications, by old stability. That would put $x_j,x_k$ in the same fibre. The new bundle is thus stable. Its quotient sum is $m+x_j+x_k-2z_i$.

The old distinguished line now meets the new one along $x_i+y_i$ and gives the first row. The lift of $\mathcal O(y_k)=A(-x_k-z_k)$ survives at $x_k$ and loses $x_j$. Its new degree is one and its sum is $x_k+y_k-z_i$. Since it was transverse at $x_j$ it now meets the new flag there. This gives one residual point of the second row. The determinant supplies the other. Interchanging $j,k$ gives the last row. The new marks still occupy distinct fibres since the three-cell has intrinsic defect three. This proof includes all multiplicities internal to a row.

**Exhaustion.** By [DEFECT (2)](DEFECT.md#1-defect-and-a-distinguished-orientation) a second minimizing line $A(-H)$ has either $\deg H=2$ meeting just one mark, or $\deg H=3$ meeting all three. Stability excludes degree one for $H$. The first case is exactly (2). In the second case the line is $A(-x_1-x_2-x_3)$. If trivial it does not lift, since the divisor of the three marks is not a fibre. Otherwise it lifts uniquely by vanishing of both cohomology groups of its inverse. Any such lift is saturated, since saturation of higher degree would have to meet at least two of the three marks.

The second case is already generated by (2). Apply the switch at $i$ and repeat at $i$ using the retained $y_i$ as the point to lift. Substitution adds $\sigma=x_1+x_2+x_3-m$ to **both** unmarked entries in each original row, with the three marks unchanged. The two reversals have been undone at both places. The net normalizing twist, after removing the twists from reversing twice, has degree zero and sum $x_j+x_k-z_i-y_i=\sigma$. If $\sigma\ne0$ this gives the other aligned line in the original corner. This proves exhaustion, with no change of sign except permuting positions.

**Squares.** If $y_i\ne x_i$, mark both in row $i$ and keep $x_j,x_k$. The same switch presents this very four-cell in the primed chart, with the same sign. The two distinct-fibre deletions in the first chart minus the two in the second give
$$
        e(Q,x)-e(Q,y)-e(Q',x)+e(Q',y),                            \tag{3}
$$
up to overall sign, where $y$ changes only position $i$. These squares are changes of presentation of the zero four-chain. If $y_i=x_i$ the expression is already zero.

## 3. Exactness at the incidence space

**Lemma.** On the odd part, $\ker J$ is generated by (3).

**Universal calculation.** Start with three rows $(a_i,b_i,-a_i-b_i)$ in a free group on six generators. Work modulo translation, sorting within rows, sorting the rows with sign and translating the least point to zero. The [generator](elliptic_switch.py) closes this set under (2) for every choice of distinguished entries. It computes the marked vertices by signed connected components of chart changes. It also checks the inversion action and the sign propagated around all loops. There are 80 fibre vertices, 270 marked vertices, 2,160 incidences and 3,240 squares before inversion. These are counts of formal labels. We make no claim that six independent points on a particular elliptic curve determine concurrent sections.

| Inversion | Incidence dimension | Rank of $J$ | Rank of squares | Gap |
|---|---:|---:|---:|---:|
| Odd | 1,080 | 174 | 906 | 0 |
| Even | 1,080 | 175 | 869 | 36 |

Represent an odd coordinate by $e-[-1]e$ in the full incidence space. Map it to the full 350 vertex coordinates. Check $JS=0$ on all 1,620 projected square columns, ignoring duplicates up to sign. Select 906 columns by elimination modulo 2147483647. Independence modulo this prime suffices for a lower bound over $\mathbb Q$. The [Encabulator certificate](evidence/pencil-switch/gap.json) uses the full $J$ and these actual selected columns. Both ranks are checked over $\mathbb Q$. Their sum proves exactness. The even calculation uses FLINT separately. It illustrates the limitation of a claim without the odd projection.

**Why specialization preserves the lemma.** Temporarily use fully ordered arrays with ordered slots $(x_i,y_i,z_i)$ modulo common translation. Act on them by internal permutations, row permutations and the ordered formula (2), keeping the displayed slot order. All operations commute with translation, and each switch is involutive. They are defined on arrays with common row sum. Equality of two words at the ordered universal array, up to translation, implies equality as transformations on elliptic arrays modulo translation. Indeed translate by a third of the negative row sum and substitute the six entries in the free group. The formulae are integral. The same test applies to compositions on the right, by using rational formal labels to center an intermediate array.

Thus the ordered universal orbit is a torsor for a finite group of transformations. Finiteness follows from the enumeration and at most $(3!)^4$ orderings per vertex. More explicitly take the transformations on the rational vector space of centered arrays, centering after each operation. Evaluation on the free array detects their matrices. Equal words act equally on elliptic arrays by the preceding integral substitution, without choosing any canonical division. Inversion is central and preserves the orbit, as checked by the enumeration.

For any actual ordered starting array, its orbit is therefore the quotient of that torsor by right multiplication by its stabilizer. All transformed arrays are valid by §2. To form fibre vertices, edges and marked vertices one imposes, on the left, successively the relevant signed relations. For edges use row permutations and permutations of the residual slots. For fibre vertices forget the choice in every row. For marked vertices use the switches with the marks fixed. These constructions and the span of (3) commute with the right quotient. In particular signs of accidental stabilizers are imposed, and repeated choices either agree or give zero squares. No extra marked identifications join different orbits by exhaustion in §2. Taking coinvariants of a finite group is exact over $\mathbb Q$ by averaging, and commutes with odd projection. This proves the lemma on every actual orbit and hence on arbitrary finite supports.

## 4. The remaining group

Let $A_r$ be the space of alternating lists of $r$ distinct complete fibres at one base-point-free cubic pencil, with the pencil retained, summed over all pencils, modulo translations and projected to the odd part. Use ordinary deletion for $r\ge3$. Let $B$ be the quotient of $A_3$ identifying the two fibre ends of every switch (2). Denote this quotient map by $\pi$. Equivalently, choose one entry $r_i$ per row and simultaneously replace
$$
                r_i\longmapsto r_i+m-\sum_j r_j .                 \tag{4}
$$
Indeed in (2) choose $(r_i,r_j,r_k)=(z_i,x_j,x_k)$, reflect the output by $x_i+y_i$ minus the point and transpose rows $j,k$. The two minus signs cancel. This identifies the same vertices as (4).

There is an isomorphism
$$
 H_4(((D_3/D_2)_T)^-)
 \ \simeq\ \ker\big(A_4/\partial A_5\xrightarrow{\ \pi\partial\ } B\big)
 \ \simeq\ \ker(\partial:A_3\to A_2)\cap\ker\pi .                  \tag{5}
$$
The second map takes $f$ to $b$. At a fixed pencil the fibre simplex is exact in these degrees by coning. A translation preserving the pencil preserves its degree-three line bundle, so belongs to the finite subgroup $T[3]$. Take orbits of pencils, average over the stabilizer and project to the odd part. This proves the second isomorphism.

**Well-definedness.** A marked cancellation gives $\pi b=0$ by §1 since all fibre vertices over a marked vertex agree in $B$. The projection of a five-boundary in $D_3$ comes only from five distinct fibres, giving $-\partial A_5$, or from one duplicated fibre with opposite projected deletions. The remaining cases project to zero. This uses uniqueness of the four-fibre chart also in a face. Conversely every element of $\partial A_5$ is realized by choosing marks and taking a five-boundary.

**Injectivity.** If $b=0$, both ends of $w$ vanish. Express $w$ as a sum of squares by §3. Subtract the corresponding signed differences of presentations of $2+1+1$ cells. The four-chain is unchanged and now every distinct-fibre deletion cancels at its own pencil. At each pencil orbit take a representative and average over its finite translation stabilizer, so the cancellation holds literally before applying [fixed-pencil descent](DESCENT.md#2-a-restricted-descent-in-defect-three). This reduces to $3+1$ cells. Each such relative class is fixed by a [reflection](DESCENT.md#3-individual-symmetry-of-the-remaining-31-cells), which acts as inversion modulo translations. Its odd part is zero. All these operations use finite chains.

**Surjectivity.** Given $f$ in the kernel, choose one mark per listed fibre in each term, then take the odd projection. Express $b$ as a sum of signed differences of fibre vertices along switches. Each difference lifts to a difference of incidences at the same marked vertex by (2). This gives a vector with fibre end $b$ and marked end zero. Its difference from the incidence vector of the chosen lifts has zero fibre end. At a fixed fibre vertex any such vector is a sum of differences changing one choice at a time, by the connectedness of a product of nonempty sets under one-coordinate changes. Each difference comes from a $2+1+1$ cell. The statement passes to the signed quotient by right exactness of coinvariants and the odd projector. Adding these cells gives the required relative cycle.

**What is still needed.** The gap zero calculation is at the **edge** space. It does not show $\ker\pi\cap\ker\partial=0$ at the fibre vertices. In fact the formal graph is connected and its signed orientation gives one odd component class, as checked by propagating signs in the generator. One must still relate the different graphs meeting a single pencil along its pairs of fibres. For absolute classes it suffices to handle the subspace in (5) reached by actual cycles, modulo boundaries from higher defect. The [quartic relation](QUARTIC-SWITCH.md#3-signs-and-the-projected-boundary) gives explicit elements to subtract. With the comparisons in [VOLUME](VOLUME.md), spanning that subspace by these or other full boundaries would suffice. The [lower image calculation](LOW-IMAGE.md) now gives the converse for all higher boundaries, conditional on comparisons. The [support theorem](QUARTIC-FOUR.md) gives quartic generation when each complete triple lies in a translate of three- or four-torsion.

## 5. Reproduction

From the repository root with the [engine configured](../HANDOVER.md), run

```bash
dest=$(mktemp -d)/pencil-switch
.venv/bin/python -B roadmap/elliptic_switch.py --both --generate "$dest"
diff -r roadmap/evidence/pencil-switch "$dest"
python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/{gap,J,S}.json
```

The ordinary run without arguments reconstructs both stored matrices and checks all odd square columns. The [tests](../tests/test_plan.py) also remove a corner from a square and require rejection. The independent checker verifies the matrix certificate. The geometric derivation and specialization require mathematical review.
