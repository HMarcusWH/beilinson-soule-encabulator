# A bounded support criterion at rank six

Use the notation of [the orbit calculation](ORBIT.md) for a punctured elliptic curve over a number field, after extending constants to $\overline{\mathbb Q}$. Work with rational chains.

**Update, 26 December 2026.** All fillings satisfy [a fixed slope bound](HN.md), and bounding [simple chambers](SPLIT-LOCUS.md) suffices. The resulting [quantitative estimates](FILLINGS.md) still fall short for primitive classes. A [product example](SQUARE.md) rules out bounding all stabilizations, even on the test curve.

**Proposition.** Fix a finite cellular four-cycle $z$ on $Y_6$. Choose a number field of definition of all its cells and a good model outside finitely many places. Over the algebraic closure of each remaining residue field the reduced cycle bounds a finite five-chain. Write $b_v$ for the least number of distinct five-cells in such a filling. Then the following are equivalent.

1. The original cycle bounds.
2. The numbers $b_v$ are bounded outside finitely many places.
3. The numbers $b_v$ are bounded on an infinite set of places.

In particular a nonzero weight-two class would give a **single fixed cycle** whose minimal filling supports tend to infinity. This is a reduction. No uniform bound is proved here.

## 1. Existence of the finite-characteristic fillings

Over $k=\overline{\mathbb F}_p$ the stabilizers are locally finite. Indeed each is a subgroup of units of a finite-dimensional algebra over $k$, and the structure constants and any finite list of elements and inverses descend to a finite field. Thus the rational homology of the orbit space agrees with group homology by the isotropy spectral sequence. The same stability argument as in [§5](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) applies since arbitrarily large $\mathbb F_p$-linearly independent sets of constants have all nonempty partial sums nonzero.

Positive rational $K$-groups of a smooth projective curve over a finite field vanish by Harder–Soulé, as stated in [Geisser, Theorem 8, p. 3](https://www.mathsoc.jp/assets/file/sections/algebra/algsympo/algsymp10/geisser.pdf#page=3). The same holds after removing one rational point, by localization and Quillen's finite field calculation. In degree one use injectivity on $K_0$ of the rational point by degree. Pass to the algebraic closure by continuity. Rational stable group homology is thus zero in all positive degrees by the rational Hopf algebra description. Stability gives $H_4(Y_6)=0$.

## 2. Bounded chains specialize in both directions

Use the bundle and flag description of cells. Normalize the lattice at a chosen vertex of each type by twisting at $O$ to make its degree belong to $[0,5]$. All remaining vertices of the same simplex can then be read as intermediate lattices between that bundle and its twist by $-O$. A representative amounts to the normalized bundle, trivial off $O$, and a partial flag in its fibre at $O$. Comparing two representatives of the same ordered type means testing for an isomorphism carrying the flags to one another.

For finite families such comparisons are constructible in the base. Indeed on a finite stratification the linear maps respecting the prescribed flags are kernels of maps of finite-dimensional vector bundles, by cohomology and base change on the projective curve and rank stratification. The invertible ones form an open condition in these kernels, since failure of invertibility somewhere is a proper projection of a closed set. Take the constructible image by [Chevalley’s theorem](https://stacks.math.columbia.edu/tag/054K). Thus any finite list of fixed cell incidences persists outside finitely many places and distinct cells stay distinct there. Representatives and required identifications may be spread out over a number field because all data are finite. A trivialization away from $O$ spreads out as well. This gives reduction of $z$ and the implication 1 to 2.

Suppose now that at infinitely many places fillings use at most $m$ chambers. Remove any panel-connected component not meeting a panel of $z$, since its boundary is zero. Fix one of the finitely many resulting abstract incidence patterns occurring infinitely often, including all identifications of its panels with panels of $z$. The oriented incidence equations are rational and the same everywhere, so fix one rational solution for the chamber coefficients. No bound on their denominators is required.

For each component take a spanning tree rooted on a panel of $z$. Parameterize chambers successively, starting with this panel and at each step filling the missing vertex of a previously specified panel. For rank six the choice is a line in a two-dimensional successive quotient of lattices. It gives a projective-line bundle, using cyclic repetition of the lattice chain by twisting if the missing vertex crosses the chosen starting type. The other panels are then obtained by forgetting vertices. These operations are algebraic in families, and the constructed bundles stay trivial off $O$ because the modifications occur there. Any chamber incident to a given panel in the quotient can be obtained this way by transporting along an identification of that panel. The remaining prescribed panel identifications are constructible tests as above. Extra identifications may be allowed, since they merely sum compatible incidence equations.

This yields a finite-type constructible solvability condition over the ring of integers localized away from finitely many places. Its image in the base contains infinitely many closed points, hence contains the generic point. A solution over $\overline{\mathbb Q}$ follows and the same rational coefficients give the required filling. This proves 3 implies 1. ∎

**Sharper version.** If the characteristic-zero minimum is finite, then $b_v$ equals it outside finitely many places. A smaller minimum at infinitely many places would lift by §2 with the same bound. The statement includes the zero chain with minimum zero.

**Rank five.** A nonzero cycle in $H_4(Y_5)$ remains nonzero over $\overline{\mathbb F}_p$ outside finitely many places by the same incidence argument and the absence of five-cells. To compare orbit images of a fixed group homology class, take a finite bar cycle and construct a cellular chain map on the finite list of its faces, closed under group translates. On representatives of the free homogeneous bar generators choose finite cellular fillers inductively in the contractible building. This is possible in the degrees used and computes the orbit map by comparison of augmented chain complexes from a free resolution. The finitely many lattices and translates can be spread out using their trivializations off $O$, and all the same relations hold after excluding finitely many places. Thus a rank-five lift of a nonzero stable primitive of weight two must specialize to nonzero rank-five orbit cycles which die upon stabilization to rank six, with unbounded least filling support in rank six.
