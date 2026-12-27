# Bounded representatives and relative chains in equivariant homology

27 December 2026 · Research proof for review · [Lattice intervals](LATTICE-INTERVALS.md#3-a-replacement-in-bounded-width) · [Application to functions](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves)

Let $C$ be a smooth connected projective pointed curve over an algebraically closed field, of genus $g$, and $G=\mathrm{GL}_s(k[C-O])$, $s\ge2$. Use the reduced building $X$ at $O$ and rational coefficients. Write $X_b$ for the full invariant subcomplex on vertices whose **largest adjacent gap** in the Harder–Narasimhan slopes, repeated by rank, is at most $b$. Normalize actual bundle degrees in $[0,s-1]$. Use integer
$$
                     b\ge \max(1,2g-1)+2.
$$

**Theorem.** In every degree the map
$$
      H_*^G(X,X_b)\longrightarrow H_*^G(X,X_{b+s(2s+1)})
$$
is zero. In particular every group homology class is represented through the latter bound. A cycle through the first bound which bounds over the whole building already bounds through the latter one, by the relative exact sequence. This gives bounds for arbitrary group cycles and for fixed boundaries. We do not construct a $G$-equivariant retraction of buildings.

## 1. Stabilizer homology across a cut

Consider the equivariant cellular spectral sequence of the pair, with the stabilizer homology in degree $l$ on each simplex orbit and signed incidence maps. The action preserves types and has no inversions. First keep all simplices, then quotient the subcomplex through gap $b$.

For a simplex use all cuts where some vertex has
$$
          d_i(D)=\max(0,\lfloor\mu_i(D)-\mu_{i+1}(D)-b\rfloor)>0.
$$
Use [the simultaneous splitting](LATTICE-INTERVALS.md#3-a-replacement-in-bounded-width). Adjacent lattices have corresponding slopes differing by at most one with common direction. Hence all chosen gaps at all vertices are at least $b$. The canonical prefix subbundles at these cuts filter the entire lattice chain. Lifting the shears on the fibre gives a simultaneous splitting. The original simplex stabilizer is then block upper triangular, with diagonal subgroup $M$ the product of the stabilizers of the graded chains. It contains every such block-diagonal transformation. The kernel of projection is $1+J$ for the strictly upper triangular part $J$ of the endomorphism algebra preserving the diagram.

The inclusion of $M$ induces an isomorphism on rational homology. In positive characteristic the kernel is locally finite. A finite list in $J$ generates a finite-dimensional algebra over the prime field by nilpotence. In characteristic zero filter by block superdiagonal distance. The successive additive quotients have rational homology the exterior powers of their underlying rational spaces, by filtered unions. Scale the diagonal blocks by descending powers of two. This element central in $M$ acts on superdiagonal distance $j>0$ by $2^j$. The extension spectral sequences give in each positive homological degree a finite filtration on the kernel homology with eigenvalues strictly greater than one on its pieces. In particular the central element minus the identity is invertible there, also as an $M$-module map. The group homology of $M$ with these coefficients vanishes, since the central action induces the identity on it. The split extension proves the isomorphism.

In a fixed row $l$ we can therefore carry any coefficient by $M$. A face loses cuts only where all its surviving shifts are zero. On that face the old blocks are merged and $M$ includes in its diagonal subgroup with that coarser choice. These maps compute the original face homomorphism, by composing inclusions into the face stabilizer. Any two compatible splittings of the original diagram differ by an automorphism carrying one to the other. Inner conjugation on the original homology is trivial. On the outputs the same transformation identifies the two images, including the transported subgroup. This explains why the operations below are well defined on the stabilizer row.

## 2. Interpolating on each row

At time $t=0,1,\ldots$ replace $d_i$ by $\min(t,d_i)$ in [the change of degrees](LATTICE-INTERVALS.md#3-a-replacement-in-bounded-width). At a vertex twist the prefix above each cut down by the indicated amount at $O$. In a single time layer extend these new vertex assignments to a chain map by [the interval prism](LATTICE-INTERVALS.md#1-lattice-intervals). At time zero use the original simplex. Keep every simplex in $X_b$ unchanged. More generally keep any unchanged simplex, including faces. Transport the coefficient using $M$ into each output stabilizer. In fact $M$ fixes every new actual lattice, their sums and intersections, and all intermediate lattices in that prism construction. Project actual chains to reduced ones with orientations, discarding degeneracies. The resulting operations commute with the horizontal differential by §1.

For precision, compare consecutive layers by a chain homotopy. On each original simplex use the interval of **both** sets of assigned actual vertex lattices. It contains the corresponding face intervals. Inductively fill the difference of the two chain images minus the homotopy on the boundary. This chain is a cycle, augmented in degree zero, and the same interval prism fills it. Use zero homotopy on unchanged simplices. Carry the original coefficient along all terms by the same block subgroup. This works before projecting the actual chains to reduced chains. For an incidence with fewer cuts the construction on its own interval agrees after inclusion and conjugation by §1. In particular all these homotopies respect the relative quotient. There is no width bound needed during the homotopy outside the fixed subcomplex.

Every individual simplex and its faces eventually stop changing. Use the same recursive prism whenever the data are unchanged, so the resulting sum of consecutive homotopies is locally finite on finite chains. In the final layer each vertex has adjacent gaps at most $b+1$, since each selected gap has decreased by its full $d_i$ and stays positive. For any two assigned vertex lattices $L,L'$ in that layer,
$$
                             \pi^s L\subseteq L'.
$$
Indeed the original variation is at most one and at most $s-1$ shifts differ by one on a given block. Every intermediate lattice lies between $\pi^s L$ and $\pi^{-s}L$. Its individual slopes therefore vary by at most $s$ from those of $L$, by slope monotonicity. Adjacent gaps are at most $b+1+2s$. Normalizing the overall degree does not change gaps.

## 3. From rows to the abutment

The map of pairs from the threshold $b$ to $b+2s+1$ induces zero on the second page. Indeed §2 homotopes the inclusion on each first-page row to a map supported inside the new threshold. The spectral sequences are natural, with column indices $0,\ldots,s-1$. The map is thus zero on all associated graded pieces of equivariant homology. It lowers the increasing filtration by at least one, without any splitting assumption. Compose $s$ successive maps with threshold increment $2s+1$. The filtration is exhausted, which proves the theorem.
