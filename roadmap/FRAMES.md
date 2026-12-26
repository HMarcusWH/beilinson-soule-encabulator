# Acyclicity for projective symplectic frames on an affine curve

26 December 2026 · [Application to the elliptic obstruction](SYMPLECTIC.md)

Let $A$ be the coordinate ring of a smooth connected affine curve over an algebraically closed field $k$ of characteristic zero, with $A^\times=k^\times$. Put $M=A^m$ with its standard nondegenerate alternating form, for even $m$. Use simplicial chains with rational coefficients, including the augmentation in degree $-1$. There is no ordering on simplices apart from the sign of orientation.

Call a tuple **unimodular** if it extends to a basis. For a tuple of at most $m$ vectors this just means linear independence in every closed fibre. Indeed the full-size minors then generate the unit ideal, the cokernel is projective with trivial determinant, and the Dedekind classification makes it free. A tuple is **good** if every pairing is constant and every positive even principal Pfaffian is a unit. The complex $X_m(A)$ has as simplices the good unimodular tuples of lines, with primitive vectors identified up to rescaling by $k^\times$.

**Theorem.** For $m\ge2$,
$$
 \widetilde H_i(X_m(A))=0\qquad (i\le m/2-2).
$$
The proof gives upper endpoints zero through three for $m=4,6,8,10$ respectively. In particular it does not yield vanishing of $H_3$ at $m=8$.

## 1. Auxiliary complexes

Fix a unimodular outside tuple $S$, possibly empty, and put $t=m-|S|$. It need not be good. For any unimodular tuple call an inclusion-minimal subset failing goodness a defect. Defects have at least two vertices. They are either bad pairs or even sets with zero Pfaffian and all proper subsets good.

In $X(S)$ take simplices $T$ for which $S\cup T$ is unimodular with distinct entries and all its defects are contained in $S$. We prove acyclicity through
$$
 g(t)=\lfloor t/2\rfloor-2
$$
for $t\ge2$. The assertion at $-1$ is just nonemptiness. For $S=\varnothing$ this gives the theorem.

Let $Y(S)$ have the same vertices, with no further conditions beyond unimodularity together with $S$. For every finite list of simplices of $Y(S)$ of size at most $t-2$, one can choose a single vertex of $X(S)$ coning them in $Y(S)$.

Indeed the alternating pairing map $M\to A^{|S|}$ against $S$ splits since $S$ is unimodular. Take a finite-dimensional $k$-space of possible vectors consisting of a lift of all constant pairing lists plus the $k$-span of finitely many $A$-module generators of the kernel. Its evaluations span every fibre. The vertex conditions on the new vector are finitely many nonvanishing conditions on the constant pairing list. For each odd good subtuple of $S$, its Pfaffian with the added vector is a nonzero linear form in these constants by expansion along the new vector. This includes singleton subtuples. These tests are sufficient, because a minimal bad subset containing the vector must have a good complement within that subset.

For each listed simplex the locus of vectors failing independence with it and $S$ at a specified point has codimension at least two in the parameter space. As the point varies on a curve, the incidence variety has dimension at most the parameter dimension minus one. Its projection therefore has proper closure. Avoid finitely many such closures and the forbidden linear conditions. Include the empty simplex in the list. This proves the coning assertion, including nonemptiness at $t=2,3$.

## 2. Remove defects

Proceed by induction on $t$. For $t\ge4$ let $z$ be an $i$-cycle of $X(S)$ with $0\le i\le g(t)$. First cone it in $Y(S)$ by §1, since $i+1\le t-2$. Denote the resulting $(i+1)$-chain by $u$.

For a simplex $T$ occurring in $u$, mark the union of the parts outside $S$ of all defects of $S\cup T$ not contained in $S$. If nonempty this set has at least two vertices by the vertex conditions. Pick a largest such set $\sigma$ among the simplices in the support, with $b=|\sigma|$. The defects marking its vertices are already present in $S\cup\sigma$. Thus every simplex containing $\sigma$ has precisely this marked set by maximality.

Gather **all** terms of $u$ containing $\sigma$, with orientations adjusted to put $\sigma$ first. Write their sum as the join $\sigma*L$. Then $L$ is a chain of $X(S\cup\sigma)$ since no defect can involve an unmarked vertex outside $S\cup\sigma$. Moreover $\partial L=0$ in augmented chains, since $\partial u=z$ has no face containing $\sigma$. Its degree is $i+1-b$, and
$$
 t-b\ge2,\qquad i+1-b\le g(t-b)
$$
by $2\le b\le i+2\le\lfloor t/2\rfloor$ and $1-b+\lceil b/2\rceil\le0$. Use induction to write $L=\partial D$ in that auxiliary complex.

Subtract $(-1)^b\partial(\sigma*D)$ from $u$. This cancels $\sigma*L$ and replaces it by terms with strictly smaller marked sets. Indeed $S\cup\sigma$ together with any simplex of $D$ is unimodular and has no defect using a vertex of $D$. All the joins are in $Y(S)$, and after deleting a vertex of $\sigma$ no new defect can be created. First the number of terms with largest marked size decreases and then that size decreases. This terminates in a filling in $X(S)$. ∎
