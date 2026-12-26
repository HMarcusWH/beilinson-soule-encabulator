# Restricting a filling to two prescribed directions per cube

26 December 2026 · Research proof for review · [Moving marks](MOVE-MARKS.md) · [Cubical model](TREES.md)

Fix a smooth connected projective curve $C$ over $k=\overline{\mathbb Q}$ and a finite $T\subset C(k)$. Use rational coefficients and the notation of [MOVE-MARKS §7](MOVE-MARKS.md#7-preserving-a-fixed-boundary-in-degree-five). Write $\mathcal F_j$ for chains using at most $j$ marks in $T$ on each cube.

**Fixed-boundary theorem.** Every five-chain whose boundary lies in $\mathcal F_3$ can be replaced, with the **same boundary**, by one in $\mathcal F_3$. In particular $B_4=B_3$. If the boundary already lies in $\mathcal F_2$, one can reduce further to $\mathcal F_2$. Section 5 first reduces the triple terms to constants, then §6 removes the constants. The proof uses an explicit five-cycle on the projective line and transports its connecting class, avoiding any assumption about pullback of individual simple cubes.

## 1. Two types of cube on the projective line

Write $t$ for the affine coordinate. For distinct finite marks $S$ write $F(S)$ for the cube on $\mathcal O^2$ whose lines are $(t,1)$ at the marked points. For at least three marks it is simple, since an endomorphism preserving three different lines is scalar. These flags lie on the saturated subline $\mathcal O(-1)$. The modification at any one of them yields, after twisting, an extension of $\mathcal O(1)$ by $\mathcal O$ with the remaining flags on the latter. It splits since $H^1(\mathcal O(-1))=0$. Consequently in the simple complex, with $\partial_0$ denoting alternating deletion starting with plus,
$$
                        \partial F(S)=-F(\partial_0 S)
                    \quad (|S|\ge4).                             \tag{1}
$$

Now let $Q=(i,j,k_1,l)$ be four distinct finite points and $a$ outside $Q$, also finite. On $D=\mathcal O(1)\oplus\mathcal O(2)$ take the subline $\mathcal O$ given on the affine chart by $(t-a,1)$, homogenizing each entry to its respective degree. It has no zero at infinity. Denote by $T_a$ the cube with marks $(a,Q)$ on this subline, by $R_a$ the one with marks just $Q$. At $Q$ the slopes in the two summands are $1/(t-a)$. No linear polynomial interpolates even three of these values, so both cubes are simple by the triangular form of bundle endomorphisms.

We record all faces.

- Modifying at $a$ leaves a split bundle with the flags on a summand. Indeed in $\mathcal O(1)(-a)\oplus\mathcal O(2)$ the first component of the subline is an isomorphism to the first summand. Forgetting gives $R_a$.
- Modifying at $y\in Q$ leaves a nonsplit extension of $\mathcal O(2)$ by the given $\mathcal O$. A splitting would give a degree-two line in $D$ satisfying the modification, impossible since the only such subline is the high summand and $y\ne a$. Every such nonsplit extension is equivalent up to scalars, by $h^1(\mathcal O(-2))=1$. The model $\mathcal O(1)^2$ with the subline $(t,1)$ is nonsplit, so the resulting four-cube is $F$ on the remaining marks.
- Forgetting $y\in Q$ leaves the high line aligned at $a$ and transverse at the other three flags. Reverse these three. The saturation of the high line drops by three in degree to $-1$ and carries the four new flags. The bundle now has degree zero. The extension with quotient of degree one must be nonsplit because all four flags before reversal gave a simple object, by the same three-value argument. Hence the result is $F$ after the three reversals. The original forgetting face has sign minus relative to $F$.

Number $Q$ from one to four. It follows that
$$
 \partial T_a=-R_a+
          2\sum_{y\in Q}(-1)^{\operatorname{index}(y)}
                      F(a,Q-\{y\}),\qquad
 \partial\big(T_a+2F(a,Q)\big)=-R_a-2F(Q).                       \tag{2}
$$

## 2. A relation with a nonzero four-place projection

Reverse $i,j$ on $R_a$. To identify the new flags, first subtract from the second coordinate the first times the linear polynomial interpolating $1/(t-a)$ at $i,j$. The modified bundle is $\mathcal O(1)\oplus\mathcal O(2)(-i-j)$. In the second coordinate divide by $(t-i)(t-j)$ to use the degree-zero frame. Interchange the summands, then twist by one. The new slopes are zero at $i,j$ and proportional to $t-a$ at $k_1,l$, since the interpolation error before division was a nonzero constant times $(t-i)(t-j)/(t-a)$.

On $R_b$, subtracting the analogous linear polynomial makes the slopes zero at $i,j$ and proportional to $(t-i)(t-j)/(t-b)$ at the other two points. Thus $R_a=R_b$ as oriented cubes whenever
$$
 \frac{k_1-a}{l-a}
     =\frac{(k_1-i)(k_1-j)(l-b)}{(l-i)(l-j)(k_1-b)} .              \tag{3}
$$
There were two reversals, so the sign is positive. We take $Q=(0,1,2,3)$, $a=4$, $b=9/5$. Both sides of (3) equal $2$. By (2) we have the five-cycle
$$
                    Z=T_a-T_b+2F(a,Q)-2F(b,Q).                   \tag{4}
$$

For any set of exactly four horizontal places $A$, take the top vertical class of $Z$ in $V_1(A)$. Recall that this is read by the connecting map to split degree zero in [MOVE-MARKS §7](MOVE-MARKS.md#7-preserving-a-fixed-boundary-in-degree-five). It counts a split endpoint with sign after identifying horizontal directions with the standard ones. A single split endpoint contributes a generator. Indeed in [the apartment description](MOVE-MARKS.md#3-split-chains-and-the-reversal-sign), the four simultaneous reversals have positive sign. Endpoints with the horizontal marks all aligned along a common summand give the same generator, since an ordered splitting along the marked lines can be brought to the standard one without reversing any horizontal edge.

For $A=\{a\}\cup (Q-\{y\})$, only $T_a, F(a,Q)$ have these four directions. The two vertical endpoints of $T_a$ are simple. For $F(a,Q)$ exactly the modification endpoint is split with all remaining flags aligned. Hence the coefficient is $\pm2$ according to order. The same holds with $b$ in place of $a$ and opposite coefficient. For $A=Q$, the two copies with $a$ and $b$ give equal split contributions with opposite coefficients. For every other set the projection is zero by support. In this calculation every nonsimple endpoint used is already split.

## 3. Transporting the relation

For a curve field $L$ put $W_L=L^\times\otimes\mathbb Q$. Apply the connecting map of [TREES §§2–4](TREES.md#4-the-split-calculation) to (4), first over $L=k(t)$. It gives a split equivariant class in degree four with zero image in $H_4(\mathrm{PGL}_2(L))$. Choose a lift
$$
      \eta\in\bigwedge^4 W_L,\qquad
      \eta\mapsto 0\text{ in } H_4(\mathrm{PGL}_2(L)).              \tag{5}
$$
Indeed the split equivariant group is generated by the normalizer and the constant group, by the homotopy pushout in TREES. The normalizer in degree four is the diagonal by finite averaging. The constant group in this degree is generated by its diagonal by [the rank-two comparison](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two) and $K_4(k)=0$ rationally. In the split group that diagonal factors through the constant normalizer as well.

For four distinct places the determinant of their four valuations applied to $\eta$ is precisely the coefficient in §2, up to the common orientation convention. We give more details of this compatibility and its converse, since a map on cubical generators under ramification is unnecessary.

Use a free group resolution tensored with cellular chains throughout. Projection to the highest horizontal degree $|A|$ for the horizontal set $T=A$ is a chain map with degree shift. It is the relative projection discarding the lower horizontal skeleta. It commutes up to the product sign with the connecting maps of pairs. For simple relative cells the augmentations to ordinary orbit chains are quasi-isomorphisms both globally and on the projected vertical complexes by [MOVE-MARKS §2](MOVE-MARKS.md#2-fixing-some-of-the-directions). The split inclusions into nonsimple chains are also quasi-isomorphisms in both calculations. Thus projecting the connecting class agrees with the vertical connecting calculation in §2.

On the diagonal apartment a ratio $f$ translates by the vector of valuations, up to a common sign convention. A wedge of four ratios is represented by the fundamental class from $\mathbb Z^4$ mapping its generators to these ratios. Map $\mathbb R^4$ equivariantly to the apartment by the linear translation coordinates from the standard vertex, using also a map to a free contractible group space in the homotopy quotient. Only finitely many coordinates occur. At four specified places the resulting map of real four-tori has degree the valuation determinant. Indeed one can count preimages of an interior point of the unit cube modulo integer translations, with signs, using cellular approximation. Each such sheet contributes the same degree-zero vertical split generator since diagonal translations preserve the axis ordering. This proves the coefficient formula, including zero determinant by the top homology degree calculation.

We will also use this description at three places. Suppose a wedge has three factors of valuation vectors the three separate unit vectors at those places, with the fourth factor $u$ a unit there. Suppose all factors have zero valuations at the other horizontal places. Its horizontal degree is at most three. At these three directions the remaining vertical split class is $[u]\in H_1(D)$ in the notation of [MOVE-MARKS §3](MOVE-MARKS.md#3-split-chains-and-the-reversal-sign), up to a common sign. In the same torus construction the first three circles cover the horizontal torus once, leaving exactly the fourth circle with monodromy $u$. By multilinearity this reads the contraction of the wedge by the three valuations whenever the joint valuation image on the factors is supported at those three places. Equivalently, choose three uniformizers with the indicated valuation vectors, extend by the kernel of the three valuations, and expand. Terms using at most two uniformizers can be represented in horizontal degree at most two. To see the latter assertion in such an expansion choose the uniformizers separately, so only two coordinate directions move.

**Converse with controlled directions.** Let $L=k(C)$ now. Suppose an element as in (5) is a sum of wedges of functions whose valuations on $T$ are supported on the same subset $A$ of size $j=3$ or $4$. Represent it by a split equivariant four-cycle in horizontal degree at most $j$ as above. It bounds absolutely in the equivariant complex for all trees since that complex computes group homology. We may choose an absolute filling of horizontal degree at most $j$.

Indeed in the absolute complex the vertical groups for a nonempty horizontal direction set $A'$ are $H_b(J_{A'};\mathbb Q_\epsilon)$, by acyclicity of the outside trees. The degree-five positions $(5,0)$ and $(4,1)$ both vanish here. The first is killed by an edge reversal. For the second, the ratio calculation of [MOVE-MARKS §7](MOVE-MARKS.md#7-preserving-a-fixed-boundary-in-degree-five) gives only individual signs, none equal to the full sign on four directions. Remove the highest components of a filling above $j$ by vertical fillings as there. This does not change its boundary.

Project to the simple relative complex and augment. We get a five-cycle in $\mathcal F_j$ whose highest vertical class is read by the formula above, since the connecting maps in [MOVE-MARKS (6)](MOVE-MARKS.md#7-preserving-a-fixed-boundary-in-degree-five) are isomorphisms. At the other sets of $j$ directions it is zero, as the split boundary there was zero. This last assertion uses the vertical connecting isomorphism at each set separately.

## 4. Every four-direction coefficient can be cancelled

Fix a four-element subset $A\subseteq T$. Choose $f\in k(C)$ taking its four points respectively to $4,0,1,2$ with multiplicity one, and taking every other point of $T$ away from the finite set of zeros and poles of the factors in a fixed expression for $\eta$ from §3. These are simultaneous finite jet and value conditions, possible by the Chinese remainder theorem on an affine open containing $T$. Then $t\mapsto f$ is a field embedding. The image of $\eta$ still satisfies (5) by naturality of group homology. The four valuations on $A$ pull back to the four chosen valuations of $k(t)$ by the multiplicity condition. The determinant is therefore $\pm2$.

By §3 there is a five-cycle of horizontal degree at most four with that single nonzero top vertical coefficient. Rational multiples give arbitrary values independently at all four-element subsets. Given an initial five-chain with boundary of horizontal degree at most three, first remove horizontal degree five as in [MOVE-MARKS §7](MOVE-MARKS.md#7-preserving-a-fixed-boundary-in-degree-five). Subtract these five-cycles to kill all top vertical classes at degree four. Now fill vertically and subtract the full boundaries of the resulting six-chains. This proves the fixed-boundary theorem. In particular (4) itself cannot be a boundary, as projection with $T=\{4,0,1,2\}$ detects its class.

## 5. Reduction at three directions

Fix three prescribed points. Contract $\eta$ for $k(t)$ by the three valuations at $a,i,j$ in that order. By §2 and the determinant calculation the resulting element of $W_{k(t)}$ has divisor $\pm 2([k_1]-[l])$. Hence after rescaling it is represented in additive notation by
$$
             [h(t)]+c,\qquad h(t)=\frac{t-k_1}{t-l},
                  \quad c\in k^\times\otimes\mathbb Q.             \tag{6}
$$
This works for any four distinct finite entries of $Q$ and any finite $a,b$ outside $Q$ with $a\ne b$ satisfying (3). The computations of §§1–3 used only those conditions.

For three places $A$ in $T$, any $f$ taking them simply to $a,i,j$ and avoiding the bad set elsewhere in $T$ gives, by §3, a five-cycle of horizontal degree at most three. It realizes $[h(f)]+c$ in the single vertical component $V_2(A)$, normalizing the sign and factor. We claim the realized subspace plus the constants is all of $U\otimes\mathbb Q$.

First it contains every $[u]$ with $u\in U$ equal to one at the three points. Choose $g\in U$ with the three required values $h(a),h(i),h(j)$ such that $h^{-1}(g)$ and $h^{-1}(ug)$ both meet the simple-value and avoidance conditions for $f$. At those three points the prescribed values agree, and only two first derivatives need to be avoided in each case. At the other finitely many places of $T$ avoid the finite forbidden sets for both values. These choices exist by simultaneous approximation. Subtract the two realizations, cancelling the constant and giving $[u]$.

It remains to consider the three residues modulo their common diagonal. Given the values $h(i),h(j)$, keep $Q$ fixed and vary $a$. Equation (3) determines $b$ by a nonidentity fractional linear involution of $a$, so excluding finitely many values suffices. The resulting residues modulo the diagonal are
$$
              \big([h(a)],[h(i)],[h(j)]\big).
$$
Subtract two choices. Ratios of elements in a cofinite subset of $k^\times$ give all of $k^\times$, by avoiding two finite sets. Thus the first entry can vary arbitrarily with zero in the others. Reassigning the ordered places and normalizing the orientation gives the same for each entry. This proves the claim by the residue exact sequence for $U$.

Consequently any five-chain whose boundary lies in $\mathcal F_2$ can be chosen in $\mathcal F_3$ with all its degree-three vertical classes represented by constant units. Equivalently $B_3/B_2$ is a quotient of a subspace of
$$
                 \bigoplus_{\substack{A\subseteq T\\|A|=3}}
                             (k^\times\otimes\mathbb Q).
$$
A remaining constant class of a particular filling can still depend on the choice of filling. This calculation presupposes a filling with the given boundary. It does not construct one for an arbitrary four-cycle.

## 6. The constant term by varying one point

In fact **$B_3=B_2$**. We determine enough about $c$ in (6) without choosing a full formula for it. Keep $Q$ fixed as in §2 and vary $a$, taking $b$ from (3).

**Denominator lemma.** Outside a finite set of values of $a$, the constants $c$ in (6) can be taken to be
$$
                     c(a)=2^{-e}[r(a)]
$$
for one $e\ge0$ and one nonzero $r\in k(a)^\times$.

Only the vertical connecting calculation at the three points $a,i,j$ is needed here. We give the integral details to exclude division by three in this lemma. Put $K=k(a)$ with $a$ indeterminate and $\Lambda=\mathbb Z[1/2]$. Use the three horizontal edges at $a,i,j$ on the projective line over $K$, and outside them use the restricted product of trees at **all closed points**. Work with the vertical group $J_A$ of [MOVE-MARKS §2](MOVE-MARKS.md#2-fixing-some-of-the-directions) over $K(t)$ with those three prescribed directions. The three horizontal points are rational over $K$.

The vertical part of (4) here is $T_a+2F(a,Q)$ with the indicated order, since the $b$ terms have no mark $a$. It is a relative two-cycle modulo split cells. In the two remaining directions the simple endpoints cancel by (2), and every other endpoint is split. All these assertions hold over $K$ by the formulas in §1. To compute its connecting class take the vertical split subcomplex together with these two cells, their faces and all translates. Outside the split locus every cell used is geometrically simple. In fact the simple one-dimensional faces have the form $F$ up to reversal and twisting, and the vertices below those are split or $F$ on three marks. The latter follows from (1), including after reversal since a reversed face just exchanges the two endpoints.

We claim that over $\Lambda$ the vertical connecting class belongs to
$$
          \mathcal O_{\mathbb P^1_K,A}^{\times}\otimes_{\mathbb Z}\Lambda ,
                                                                    \tag{7}
$$
where the ring consists of rational functions regular at the three indicated places. This claim uses just the following two comparisons.

1. For a simple full cell the stabilizer in the projective group injects into determinant square classes. A representative scaled to determinant one preserves all actual lattices and hence is scalar by simplicity. The stabilizer is therefore a locally finite group of exponent two. Its positive homology over $\Lambda$ vanishes by finite averaging. Thus the vertical relative cycle lifts to derived coinvariants over $\Lambda$, as in (1) of MOVE-MARKS. Its boundary in the split complex is a degree-one equivariant class with the horizontal sign.
2. The normalizer calculation of [MOVE-MARKS §3](MOVE-MARKS.md#3-split-chains-and-the-reversal-sign) identifies this latter group with (7). For clarity, take only splittings defined over $K(t)$. The coordinate apartment comparison uses approximation at the three rational places and conjugacy of splittings into flagged lines over $K$. With a marked edge the two line summands are distinct as flagged objects. The pointwise flagged automorphisms modulo scalars have a constant diagonal and at most one additive off-diagonal space over $K$. The positive integral homology of that additive space is a rational vector space, by writing its underlying group as a filtered union of finitely generated free abelian groups and taking exterior powers. Dilation by $2$ eliminates that positive homology in the extension spectral sequence, since $2^j-1$ is invertible on a rational vector space for $j>0$. The remaining stabilizer component quotients are locally finite of exponent two by the determinant argument, so the comparison still works over $\Lambda$. Finally the normalizer quotient has order two and inversion on degree one cancels the sign of the three reversals. No averaging of order three has occurred.

Represent the element of (7) as $2^{-m}[v(a,t)]$ with $v\in K(t)^\times$. It specializes to the corresponding signed vertical connecting class over $k$ for every $a_0\in k$ outside a finite set. Here one can use only finite witnesses, as follows. In the derived complexes take a lift of the relative cycle, a chain witnessing the agreement of its augmentation with the given relative cycle, and a split chain witnessing equality of the connecting class with the indicated apartment class. These are finite sums in the bar and cellular double complexes. The apartment class can be represented by the single group element of ratio $v$ and a path in the apartment between a base vertex and its translate, with the appropriate sign. Only the vertices of that path and cells with directions outside the three fixed marks are needed.

For closed points in the finite data of degree greater than one, extend $K$ by one finite splitting extension. A tree at such a point maps diagonally to the trees over it, with ramification index one under this extension of constants. On a product of trees use the induced map on homology, or subdivide the diagonal of an interval product by the ordered coordinate steps, averaging over step orders over $\mathbb Q$. This is a chain comparison after extension of constants only. It fixes the rational marked cells, carries split cells to split chains, and on the split degree-one group carries the ratio to the **same function** $v$. In particular the coefficient in (7) was computed before this extension. More explicitly, on a diagonal edge take the average of all paths between the two diagonal endpoints that change each new coordinate once. This commutes with reversal and with the group action. Take products of these paths for distinct directions.

Now the finite data live over a finite cover of an open of the $a$-line with all the relevant points given by sections. Shrink the cover so distinct sections stay distinct and the finite matrix identities, flags and split identifications persist. For the lattice description, include the supports of the divisors of the matrices and inverses used, and of the ratios in the apartment. At the finitely many indicated places a lattice equality is checked on a change of basis and its inverse by integrality, after a scalar adjustment for homothety. Preserving the finitely many nonzero leading coefficients and avoiding poles in the parameters preserves the valuations and reductions in these checks. Away from the sections no new exceptional place appears after shrinking, by the divisor descriptions. Thus the finite witnesses specialize, including the orientation signs. The complement of the image contains only finitely many parameter values. This proves the specialization assertion with rational coefficients and the original $2^{-m}$.

By the valuation calculation in §5 the specialized ratio, after normalization by $\pm2$, has divisor $[k_1]-[l]$. The sign is fixed by the order of the three points and the chosen orientation convention. It follows that the same divisor identity holds generically, since any other zero or pole would persist on a dense open after finite splitting. Thus after dividing out the corresponding power of $h(t)$, the remaining function is in $k(a)^\times$. The only extra denominator in this normalization is two. This proves the lemma.

**Conclusion.** The product of the three residues of the normalized class in (6), written additively, is
$$
        2^{-e}\big[ (h(a)h(i)h(j))^{2^e}\, r(a)^3 \big].            \tag{8}
$$
The rational function inside the brackets is nonconstant. Its order at $a=k_1$ is $2^e$ modulo three, which cannot be zero modulo three. Here we may take an order at an excluded parameter value because this is an identity of rational functions. A nonconstant rational function on a projective line over $k$ attains a cofinite subset of $k^\times$ on the allowed open. Thus the sums of residues in (8) span $k^\times\otimes\mathbb Q$.

The realized residue subspace is closed under permuting the three entries by reassigning the ordered points and correcting the sign, as in §5. Summing those permutations gives the full diagonal by (8). Combined with §5 this realizes the entire unit group rationally in the prescribed triple component, independently of the other components. Explicitly one first matches the residues and then matches the difference in the kernel of reduction at those three points.

Subtract the resulting five-cycles to kill the vertical classes for every triple, and use vertical fillings to reduce to at most two prescribed directions per five-cube. This proves the stronger fixed-boundary assertion. It leaves the part with two prescribed directions untreated.

## 7. Consequence for the complex and finite replay

**Corollary.** For every finite $T$ the inclusion
$$
                      H_4(\mathcal F_2)\longrightarrow H_4(\mathcal C)
$$
is an isomorphism. Surjectivity follows from the [three eliminations](MOVE-MARKS.md#4-three-eliminations). For injectivity, take an arbitrary filling of a cycle in $\mathcal F_2$, remove horizontal degree five, then use §§4 and 6. The altered filling still has the given boundary. In particular at least three of the five marks of every cube in this filling are outside $T$. The quantifier is over finite sets. No limit in which $T$ exhausts the curve has been justified.

Run the [finite check](four_marks.py) from the repository root.

    .venv/bin/python -B roadmap/four_marks.py --engine

It verifies the reversed and unreversed slope calculation in §2 by rational interpolation, applies the signed face rules in §1 and checks the four-column relation. The simple face matrix has ten rows and rank three. Encabulator 2 checks that (4) spans its one-dimensional kernel. Eight four-place projections are nonzero. Flipping any one coefficient sign fails the boundary check. This verifies the finite calculation, leaving the geometric identifications and transfer argument to the proofs above.
