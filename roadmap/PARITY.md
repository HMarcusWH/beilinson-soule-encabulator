# Putting the first three pairs over the quotient line

Research argument for review · [Join generators](JOINS.md) · [Graph periods](PERIODS.md)

Keep $A=k[E-O]$ and $k=\overline{\mathbb Q}$. Write $\iota$ for elliptic inversion, $t$ for the Weierstrass horizontal coordinate and $R=A^\iota=k[t]$. Let $G=\mathrm{Sp}_8(A)$ and $C=H_3(X_8(A))_G$. All homology is rational.

**Result.** In the [period description](PERIODS.md#1-removing-the-last-pairing-list) one can take the six vectors of $S$ in $R^8$, even before projecting onto $C^-$. The Pfaffian $f$ of the six vectors is a nonconstant polynomial in $t$, and can be taken to have simple zeros on $E-O$ outside any prescribed finite set. This is an alternative choice of generators. The new divisor is invariant, so the disjointness with its inverse in the original construction no longer applies.

The construction moves one vertex at a time by actual boundaries. The full determinant of the **eight** vectors serves as an interpolation modulus. Only the Gram matrix of the **first six** vectors is forced to descend. The last two vectors can retain essential data on the double cover.

## 1. Prepare the eight columns

Use a generator from [JOINS §§2–3](JOINS.md#2-a-generating-family) with first three pairs $S=((v_i,b_i))_{1\le i\le3}$, join $L$, and last difference $[x]-[y]$. Let $M=A^8$. Whenever all eight columns are listed write $D$ for their determinant in the standard symplectic basis, equivalently their Gram Pfaffian up to a fixed sign. We arrange the following conditions.

1. Every seven columns are unimodular. Every transversal, meaning a choice of one from each pair, is a simplex. Pairings across different pairs are nonzero constants. All four internal pairings are nonconstant, with the last one $q$ outside $R$.
2. $D$ is nonconstant, and its zeros on $E-O$ are simple, outside the branch fibres and disjoint from their images under $\iota$. The zeros of $D$ and $f$ are disjoint.
3. For each $1\le i\le3$ the six columns left by deleting $v_i,b_i$ have nonzero Gram Pfaffian over the fraction field. The same holds for the six columns obtained from $S$ by replacing $v_i$ by the new last vertex $w$ below.
4. The first six retain [transversality](JOINS.md#3-transversality-in-matrix-size-eight). The zeros of $f$ are simple and avoid a prescribed finite set, taken to include the branch points.

Telescope the last difference through one new vertex $w$. We impose the requirements for $(S,x,w)$ and $(S,y,w)$ simultaneously. Consider first the one with $x$. Vary $w$ with freely chosen constant pairings against $S$ and arbitrary variations in $S^\perp$. Use a finite-dimensional space including generators of this kernel so evaluations span every fibre. The pairing $q=\omega(x,w)$ can be varied by arbitrary functions since $S,x$ is unimodular. Include variations outside $R$ and variations realizing all first jets and separating every pair of points, as in [JOINS §3](JOINS.md#3-transversality-in-matrix-size-eight). Enlarge the space for $y$ as well. Finitely many nonempty open conditions on the common parameter space can be imposed simultaneously.

Failure of independence for any seven columns containing $w$ has codimension two at a specified point, so can be avoided along the curve. The required Pfaffian inequalities for transversals are proper linear exclusions on the constants by expansion at $w$. For condition 3, the first Pfaffian has coefficient of $q$ up to sign the Pfaffian of two whole earlier pairs. This is nonzero, since it is a product of two nonconstant functions plus a constant and all units of $A$ are constant. The same four-column Pfaffian occurs as coefficient of $\omega(b_i,w)$ in the second test. The tests are therefore proper.

Off $f=0$ the determinant $D$ varies by $f$ times the variations of $q$ up to sign. A double zero at a moving point and simultaneous zeros at two moving distinct inverse points off $f=0$ each impose two independent conditions. These failures have incidence projections with proper closure. At the finitely many zeros of $f$, and also at their inverse points and at branch points, simply require $D\ne0$, possible since $S,x$ is unimodular and evaluation of $w$ is onto. Nonconstancy is another proper exclusion. This proves the preparation statement.

## 2. Interpolation while moving one vertex

Fix $i\le3$, let $v=v_i,\ b=b_i$, and keep the other seven columns $U$ fixed. Let $T$ be the old seven columns omitting $b$, thus including $v$. Seek a replacement $z$ with **constant** prescribed pairings $c\in k^7$ against $T$ and
$$
 a'=\omega(z,b)\in R.
$$
Since $T$ is unimodular, the solutions for the prescribed constants before imposing $a'\in R$ have the form $z_0(c)+hu$ with $h\in A$, where $z_0$ is linear and $u$ generates $T^\perp$. Indeed the pairing map splits and its kernel has rank one with trivial determinant. Moreover $\omega(u,b)$ is a unit multiple of $D$, by taking a completing basis vector for $T$ and noting its pairing with $u$ is a unit. Thus $a'$ is free subject only to its residue modulo $D$.

Because $D$ has simple zeros $p$ with distinct $t(p)$, the required values of $a'$ at those points admit ordinary polynomial interpolation in $t$, linearly in $c$. Let $B(t)=\prod_{D(p)=0}(t-t(p))$. After interpolation add $B(t)h_0(t)$ with $h_0\in k[t]$ of sufficiently large bounded degree. This describes a finite-dimensional affine family of replacements. We record three properties of its evaluation.

- At a point off the zeros of $D$ and their inverses, $z$ varies over the full ambient fibre. Indeed $c$ and the value of $a'$ are free and the old eight columns form a basis.
- At $p$ with $D(p)=0$, pairing against $T$ still has rank seven. The column $z$ can be required to lie outside the hyperplane spanned by $U$. In fact $T$ and $U$ span the same hyperplane there. The kernel of the pairing map against $T$ is the orthogonal line contained in that hyperplane, so lying outside imposes just one nonvanishing on $c$.
- At $\iota p$ with $D(p)=0$, the list of seven pairings of $z$ against $U$ is free. The six common entries of $T$ and $U$ are arbitrary constants. At $p$ the expression for $b$ in the basis $T$ of the hyperplane has nonzero coefficient at $v$ by independence of $U$. Hence $a'(\iota p)=a'(p)$ varies freely via the seventh constant $\omega(z,v)$.

At both types of exceptional points the new determinant $D'$ can consequently be required nonzero. For the third case use that the orthogonal line to the hyperplane spanned by $U$ is inside that hyperplane. Also at either exceptional point the new list against $U$ can reproduce the old list of $v$ at that point. At $p$ choose the old pairings for $c$ there. This is a pointwise test for a proper exclusion. The choices used to test different exclusions need not agree.

## 3. Preserve the conditions

The new column can replace $v$ by an edge in the common link of the remaining three pairs. More precisely, for each transversal triple of those pairs, the triple together with $v,z$ must be a simplex. Its old four columns are good, so the new Pfaffian conditions are proper linear exclusions on $c$. Independence follows from the seven-column condition for the new configuration for transversals, and for the five-column edge test use the following separate argument. Off the exceptional points the five-column failure has codimension four. At the exceptional points require $D'\ne0$. At old zeros of $D$ this puts $z$ outside the old hyperplane. At inverse points, independence with the old four is a proper exclusion because pairing against $T$ ranges over all of $k^7$ there and the four span only a four-space. These arguments also enforce all cross-pair conditions. Joining the edge with the other three differences shows the two cycles are homologous.

Off the exceptional points each new seven-column failure has codimension two at a specified point. At exceptional points $D'\ne0$ suffices. For the first-six transversality test consider a triple containing $z$, with two retained vertices $a_1,a_2$ from different pairs. The radical vector
$$
 \omega(a_2,z)a_1+\omega(z,a_1)a_2+\omega(a_1,a_2)z
$$
must pair nontrivially with at least one of the other three columns of the new six. Pairing with the mates of $a_1,a_2$ gives two independent linear tests at each nonexceptional point, since the four old columns of those two pairs are independent and $\omega(a_1,a_2)\ne0$. For a triple without $z$, its radical can be orthogonal to the two retained mates only at finitely many points, by the nonconstant mate pairing as in [JOINS §3](JOINS.md#3-transversality-in-matrix-size-eight). Avoid orthogonality with $z$ there. At exceptional points all tests of first-six Gram transversality can use the old list against $U$ to show each failure is proper.

Both nonvanishings of condition 3 persist. For any affected Pfaffian evaluate at a nonexceptional point where its old value is nonzero and use the full freedom of $z$ there. Impose nonconstancy of $a'$ by a nonzero high-degree variation. The last pairing $q$ is unchanged.

## 4. Control of the two new Pfaffians

Keep the slightly stronger preparation condition that $D$ also avoids the inverse zeros of $f$, as obtained in §1. Write $r$ for the radical vector of the Gram matrix on $U$, given by its signed six-column Pfaffians. It is nonzero at every point since the seven columns span a hyperplane in a perfect alternating space. The determinant $D'$ is, up to sign, its pairing with the new list against $U$. In particular the coefficient $r_b$ of $a'$ is not identically zero by condition 3. At least one of the two last-pair coordinates of $r$ is also not identically zero, by the other test in condition 3.

**Inversion.** The lines $k(E)r$ and $k(E)\iota r$ are distinct. Otherwise $r$ would be in the kernel of the difference of the Gram matrix of $U$ and its inverse translate. This difference is block diagonal, with a nondegenerate last two-by-two block because $q\ne\iota q$. This contradicts the last-pair coordinate test. Consequently off a finite set the two conditions $D'(p)=D'(\iota p)=0$ impose two independent linear equations. Indeed the lists at those two points are equal and free, and their coefficient lines are distinct. At finitely many exceptions impose nonvanishing of $D'$ directly by §2.

**Simplicity.** Away from finitely many points the coefficient of $a'$ in $D'$ is nonzero, and the same holds for the new six-column Pfaffian $f'$ by the four-column calculation in §1. Off the branch fibres and the zeros of $B(t)$ we can prescribe the first jet of $a'$ independently of $c$. For either new Pfaffian a double zero therefore imposes two independent conditions on this open curve. At the remaining finitely many points require $D'\ne0$. At the zeros of $B(t)$ and at branch points require $f'\ne0$ as well, possible by reproducing the old list locally, since the old $f$ avoids these points. At any other zero of the coefficient of $a'$ in $f'$, one can either impose nonvanishing or, if the value is forced zero, require nonzero derivative. Indeed match the old list at that point. All other entries changed in the six-column Gram matrix are constants before and after the move. The derivative of $a'$ is multiplied by zero there, so the derivative of $f'$ now matches that of the old $f$, which was simple at any zero. At each point of the prescribed avoidance set, require $f'\ne0$ using the old list as before. Both $D'$ and $f'$ can be required nonconstant by varying $a'$ by a sufficiently high multiple of $B(t)$.

**Separation.** The simultaneous equations $D'(p)=f'(p)=0$ impose two independent conditions away from finitely many points. Indeed the first coefficient list has a generically nonzero last-pair entry and the second has none, with nonzero coefficient at $b$ generically. The same applies with $f'(\iota p)$ as the second equation since the variable pairing lists are identical at $p$ and $\iota p$. At the exceptional points require $D'\ne0$.

Every moving incidence of codimension at least two above has projection with proper closure because its base is a curve. Intersect the finitely many nonempty open conditions in the affine parameter space. This proves that the replacement can be made while retaining the preparation. Repeat for $v_1,v_2,v_3$ successively. Earlier internal pairings are untouched by each later replacement. Thus the six-column Gram matrix now has coefficients in $R$.

## 5. Descend seven columns and identify the remaining sign

Take $S$ and either one $x$ of the last vertices. Their seven-column Gram matrix is over $R$. Its signed principal six-column Pfaffians generate the unit ideal over $A$ by completing the columns and expanding the resulting unit Pfaffian. They also generate the unit ideal over $R$ since every finite value of $t$ occurs on $E-O$. Thus a final row and column over $R$ can be chosen to give Pfaffian one. This perfect alternating form is standard over the principal ideal domain $R$, by successive splittings of hyperbolic planes. We obtain seven vectors over $R$ with the same Gram matrix as $S,x$. A symplectic change of basis over $A$ carries the old seven to these by the hyperplane argument of [JOINS §4](JOINS.md#4-a-period-in-coinvariants). In particular $S$ and the join $L$ may be taken over the quotient line.

By [PERIODS §§1–2](PERIODS.md#1-removing-the-last-pairing-list), the resulting periods generate $C$. Choose the basis of the rank-two orthogonal complement over $R$ and extend scalars, possible by the splitting of the pairing map against $S$ over $R$. This identifies the stabilizer with $\Gamma_A(f)$ compatibly with inversion. The period map is invariant under simultaneous translation of the data and now satisfies
$$
 \iota\delta(g,L)=\delta(\iota g,L).
$$
It therefore suffices to take the **odd part of each single level graph** to generate $C^-$, with no passage between two different levels. Periods of elements over $R$ vanish by [PERIODS §3](PERIODS.md#3-a-family-of-zero-periods).

This argument does not put both last vertices over $R$ simultaneously. It gives no vanishing of the odd graph homology or of its image in the primitive obstruction.

## 6. The order-six symmetry on the example

There is a simultaneous version for $E:Y^2=X^3+1$ over $k$, hence also for the example after scaling. Let $B$ be the cyclic group of order six generated by $(X,Y)\mapsto(\zeta_3 X,-Y)$ for a primitive cube root of unity $\zeta_3$. In §§1–5 one can take
$$
 t=X^3=Y^2-1,\qquad R=A^B=k[t].
$$
In this version $S$ and $x$ descend simultaneously to both polynomial subrings $k[X]$ and $k[Y]$.

Here are the changes to the proof. Require the initial determinant to have simple zeros disjoint from all nonidentity $B$-translates and away from every ramified fibre. Avoid the entire $B$-orbit of the zeros of $f$. In §1 impose the two-point exclusions for each nonidentity group element, since the variations separate distinct points. Require the last pairing $q$ to be moved by every nonidentity element. These are finitely many proper linear exclusions since $A$ has faithful action and the variation space can be enlarged. In §2 the roots of $D$ still project to distinct values, so the interpolation works. At *each* other point of a fibre meeting $D=0$, the same argument gives arbitrary lists against $U$ because $a'$ is constant on that fibre. All these points are treated individually by finite open conditions. Preserve avoidance of all ramified fibres for $f$.

In §4 the radical coefficient line is moved by each nonidentity element since the last block of the Gram difference is invertible over the function field for each such element. Thus all simultaneous zero tests on distinct sheets are proper as before. The first-jet argument uses only that $t$ is unramified off the excluded fibres. This proves the claimed extension.

In particular the period map from each level graph is $B$-equivariant and kills loops coming from either polynomial subring by [PERIODS §3](PERIODS.md#3-a-family-of-zero-periods). There is also a sign restriction independent of this last vanishing. Put $\sigma(X,Y)=(\zeta_3X,Y)$. The field $k(E)$ has fixed fields $k(X)$ for $\iota$ and $k(Y)$ for $\sigma$. Both have zero rational $K_4^{(2)}$ by homotopy invariance, localization and the number-field calculation. In detail the possible residue groups are $K_3^{(1)}(k)=0$, as in [ORBIT §4](ORBIT.md#4-the-only-possible-contribution-to-weight-two). By finite transfer or rational Galois descent the target therefore has neither $\iota$-invariants nor $\sigma$-invariants. One can use the projector
$$
 e=\frac{1-\iota}{2}\left(1-\frac{1+\sigma+\sigma^2}{3}\right)
$$
on the source and on the transgression, since all the maps are natural and the target is entirely in its image. Equivalently, after extending scalars only the two faithful order-six characters can matter. No vanishing of this remaining part is asserted.

## 7. The graph source remains infinite dimensional

At **every** nonconstant level $f$ chosen above, with reduced zeros away from the branch points, we have
$$
 \dim_{\mathbb Q} H_1(\Gamma_A(f)\backslash\mathcal T)^-=\infty .
$$
For the levels of §6 this holds even after applying $e$. Thus one cannot kill the graph source as a whole. There is no injectivity assertion for the period map.

Choose one point from each inverse pair of zeros of $f$. By the Chinese remainder theorem choose $h\in A$ with values $1$ on the chosen points and $-1$ on their inverses. We may take the odd projection of $h$. Fix one chosen point $p$ and write $p'=\iota p$. Put
$$
 g=\begin{pmatrix}0&-1\\1&h\end{pmatrix},\qquad
 P=g(p),\quad Q=g(p'),\qquad
 N(b)=\begin{pmatrix}1&0\\ b&1\end{pmatrix}.
$$
We have $P^3=-I$, $Q^3=I$, so $g^6\in\Gamma_A(f)$ by reducedness. Let $v$ be the standard lattice vertex and $\alpha$ the path from $v$ to $gv$. Concatenate its six translates by $g^j$, $0\le j<6$, to obtain a loop in the quotient. Left translate the entire path by $d_n=N(5n(1-h))$, $n=1,2,\ldots$, giving another loop since the congruence subgroup is normal. Subtract the inversion translate of each loop to form an odd cycle.

On vertices of the form $av$ for $a\in\mathrm{SL}_2(A)$, the matrix
$$
 \Phi(av)=a(p')a(p)^{-1}
$$
is well defined on congruence orbits. The stabilizer of $v$ in $\mathrm{SL}_2(A)$ is $\mathrm{SL}_2(k)$ and congruence matrices specialize to identity at both points. Inversion inverts the label.

The interior vertices of $\alpha$ are outside the entire $\mathrm{SL}_2(A)$ orbit of $v$. Indeed write $g=w u(h)$ with $w$ the constant Weyl matrix and $u(h)$ upper unitriangular. For a uniformizer $\pi$ at $O$ and pole order $r>0$ of $h$, take the segment of lattices generated by $\pi^{-i}e_1,e_2$ for $0\le i\le r$. The shear $u(h)$ fixes the last vertex and moves its predecessor. The segment followed by its translated return under the shear is therefore the geodesic from $v$ to $u(h)v$. Translating by $w$ gives $\alpha$. Every interior vertex is thus a translate of a vertex with bundle $\mathcal O(iO)\oplus\mathcal O$, $i>0$, which is unstable even after a common twist. The orbit of $v$ is semistable. At every joint the two directions are distinct. At $v$ the outgoing direction is $ke_2$ and the direction toward $g^{-1}v=u(-h)v$ is $ke_1$. They stay distinct in the graph since the congruence stabilizer of any $av$ is trivial, by normality and reduction of constant matrices.

The only labelled vertices on the $n$th loop are therefore labelled by $N(10n)Q^jP^{-j}$. In order the six right factors are
$$
 I,\quad N(2),\quad
 \begin{pmatrix}-1&-2\\0&-1\end{pmatrix},\quad
 -I,\quad -N(2),\quad
 \begin{pmatrix}1&2\\0&1\end{pmatrix}.
$$
The label $N(10n+2)$ occurs exactly once across all positive-index loops and never in an inverse translate. Indeed the only lower unitriangular products are those from the first two factors, with positive lower entries. The inverted labels have negative entries in those cases. An edge at the unique joint therefore has nonzero coefficient only in that odd cycle. As a graph has no two-chains these odd classes are independent.

For §6 choose an orbit of six zeros and use the three labels defined with first points $p,\sigma p,\sigma^2 p$, second points their respective inverses. Give the first three points signs $(+,+,-)$ for $h$. At the joints the three labels are the preceding matrix, itself again, and its inverse. The six translates cyclically permute the tuple and simultaneously invert it in the inversion coset. The tuple with first two entries $N(10n+2)$ and last entry $N(-10n-2)$ now occurs exactly once among all the loops and their six translates, counting each group element once. No other index or position can produce it by the same matrix list. The identity coefficient of $e$ is $1/3$, so the separating edge still has nonzero coefficient in the projection. This proves independence for the faithful part. ∎

The [finite check](elliptic_sums.py) verifies the two matrix orders, the six labels and the separating labels for the first 32 translates. The infinite family follows from the displayed formulas.

## 8. An infinite-dimensional kernel on the faithful part

One may sharpen the choice of levels on the example. Take
$$
 u=XY,\qquad t=u^6=(X^3)^2(X^3+1)^3.
$$
The descent of §§1–5 holds for this $t$ as well. In fact for any nonconstant $t\in A$ replace the simultaneous inverse-point tests by tests on all distinct pairs of points in one fibre of $t$. Here are details for this generalization.

The map $t:E-O\to\mathbb A^1$ is finite, with nonempty fibres, and unramified off finitely many fibres. Avoid those fibres for both $D$ and $f$. Off the ramified fibres the space of ordered pairs of distinct points with the same $t$ is a finite étale cover of an open curve, possibly disconnected. Each component projects dominantly to $E-O$ on either coordinate. In §1 two-point tests again have codimension two over a one-dimensional base, since independent variation of $q$ is available at distinct points. Require $q$ to separate a generic pair on each component by separating just one chosen pair there, a finite set of proper exclusions. Require $D$ to avoid every fibre meeting $f=0$. In §2 the roots of $D$ still project to distinct values, and at every other point of a fibre meeting $D=0$ the seven pairing entries against $U$ are free as before. In §4 the radical coefficient lines of $U$ differ generically on each component by the invertible last block of the Gram difference. Thus the two-point exclusions remain proper. All first-jet arguments work off the ramified fibres. This proves descent over $k[t]$ with the asserted refinements.

Now $t=u^6$ is invariant under the order-six group, and $u$ transforms by a faithful character. Choose $S$ over $k[t]$ and a basis for its complement there. For each of the finitely many values of $t$ under the divisor of $f$, the six distinct values of $u$ form a free transitive set under the group. Indeed each value occurs since $u$ has only one pole, and the zero fibre of $t$ was avoided. Assign the values $+1,+1,-1$ on a chosen triple of $u$-values related by $\sigma$ and the negatives on its inverse triple. Interpolate these choices by a single polynomial $h$ in $u$, taking its odd part. The assignment is shared by all points with the same $u$, and applies in particular to the distinguished orbit of §7.

The independent projected loops of §7 now all have zero period. Before projection the elements represented are $d_n g^6 d_n^{-1}$, since the path starts at $d_nv$ and ends at $d_ng^6v$. Their matrices have entries in $k[u]$ in the chosen complement basis. They extend by the identity on the six-vector summand to matrices over $k[u]$ by [PERIODS §2](PERIODS.md#2-the-congruence-group) over this polynomial ring. Indeed $g^6$ reduces to identity at every zero of $f$ in the $u$-line by the same trace calculation, and $f$ is squarefree there. The extension agrees after scalar extension with the one over $A$ by uniqueness over the fraction field. Both $S$ and these automorphisms now have entries in $k[u]$, so [PERIODS §3](PERIODS.md#3-a-family-of-zero-periods) applies. Equivariance kills their projections too. Thus for this still sufficient family of levels the kernel on the faithful graph component is infinite dimensional. This does not identify the quotient by that kernel.
