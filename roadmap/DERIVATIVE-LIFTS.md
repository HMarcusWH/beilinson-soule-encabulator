# Removing all repeated points from the first marked test

26 December 2026 · Research proof for review · [Labelled lists](FINITE-COMPANIONS.md#1-labelled-lists) · [Derivative reduction](FINITE-LIFT.md#4-a-single-varying-derivative) · [Pair link](PAIR-LINK.md#2-the-graph-and-the-good-cubes)

Work over $k=\overline{\mathbb Q}$ with $T=E(k)$ and finite rational chains. Keep the translation, odd inversion and affine label conventions of the labelled lists. Put $C=C^{(2)}$ and let $S\subset C$ use only lists of **distinct points**. Retain the distinguished position and the diagonal relation in both complexes. Use $H_0\subset H'\subset H_4(C)$ from [the first test](FINITE-COMPANIONS.md#3-the-finite-first-test). Here $H_0$ denotes the rectangle subgroup.

**Result.** There is an exact sequence
$$
  0\longrightarrow H_4(S)\longrightarrow H_4(C)
       \xrightarrow{\ P\ } N_{\mathbb Q}\longrightarrow0.             \tag{1}
$$
The map $P$ takes values in a space of formal odd point sums. It vanishes on **every** element of $H'$. Thus both the input classes and the rectangle corrections have representatives in $S$. Any equality among those representatives in $H_4(C)$ already holds in $H_4(S)$. The reduction of cycles to $S$ terminates.

Individual derivative defects can have nonzero $P$, even after the mixed tensor has vanished. This rules out a termwise filling strategy modulo rectangles. The residual equality $H'=H_0$ in simple-list homology remains open.

## 1. The period

Use the pair link with distinguished pair $D=2[0]$. To match [its origin convention](PAIR-LINK.md#1-divisors-with-a-condition-at-u), take a nonzero two-torsion point $t$ as temporary origin. Keep writing points in the original coordinates. The axes are $a\ne0$, their inverses are $-a$, and the generalized Jacobian $G$ of modulus $D$ has classes $e(a)=[a]-[t]$. We use
$$
  \Lambda_{\mathbb Q}=\langle l_a\ (a\ne0)\mid l_{-a}=-l_a\rangle_{\mathbb Q},
  \qquad
  N_{\mathbb Q}=\ker\big(\Lambda_{\mathbb Q}\to G\otimes\mathbb Q,
                           l_a\mapsto e(a)\big).
$$
This is the rationalized kernel in [PAIR-LINK §4](PAIR-LINK.md#4-homology-of-the-full-cubes). The parity coordinate disappears on tensoring with $\mathbb Q$. Changing $t$ does not change the rational map since $2[t]-2[t']$ has zero class by reflection. The original sums of even pairs are unchanged by this change of origin. A step along axis $a$ from an even pair of sum $p$ goes to a pencil of sum $p+a$ in original coordinates.

Set $P$ to zero on simple four-lists. Move a distinguished double point to the front with its copy second, keeping the permutation sign. Translate it to zero. Write $X=(x,\lambda)$ and $Y=(y,\mu)$ for the remaining labelled points and choose an interpolating pole pair $U$ of sum $p$. Set
$$
       P[0,0,X,Y\mid 1]=l_{y-p}-l_{x-p}.                             \tag{2}
$$
Neither axis is zero, since two positions cannot sum to $p$. The other possible pole sum is $x+y-p$ by [the companion rule](FINITE-COMPANIONS.md#2-pencils-and-companions-from-labels). It gives the same answer by oddness. The two choices of distinguished copy are negatives and all other distinguished positions on this list give zero. This proves the sign and diagonal conventions in (2). The map is odd under inversion. Sections 2–4 show that it induces (1).

## 2. A simplicial model for the quotient

In $C/S$ only lists with one double point survive. Normalize each list as in (2), setting the label at zero to zero and the derivative there to a fixed nonzero covector. This exhausts the translation and affine changes. Inversion acts on the remaining entries by $(x,\lambda)\mapsto(-x,-\lambda)$, since the derivative has to be renormalized. The two deletions at zero vanish in the quotient. The other deletions have the ordinary simplicial signs.

Consequently $(C/S)_n$ in list degrees $n\ge2$ identifies with the odd part of the augmented simplicial chains of $\Gamma$ in dimension $n-3$, defined as follows.

- **Vertices** are $X=(x,\lambda)$ with $x\ne0$ and $\lambda\ne0$.
- **Simplices** have distinct points and distinct labels. A single degree-two function $f$ regular at the entries must give their labels and the normalized value and derivative at zero.
- **Edges** exist for every pair with distinct points and distinct labels by [four-entry interpolation](FINITE-LIFT.md#3-every-four-list-is-interpolable). This also ensures that each vertex occurs.

Call an effective pole pair $U$ off zero with $p=s(U)\ne0$ a support. It gives a unique normalized function $f_U$ since the derivative at zero is nonzero. Let $\Gamma_U$ be the subcomplex given by this function. Its augmented chains are exact by coning at a fresh point on the graph of $f_U$. Avoid the poles, zero, $p$, the finitely many old points and their reflections in $p$. Every edge of $\Gamma$ has one or two supports. Every triangle or larger simplex has exactly one. Indeed two distinct functions agreeing there and to first order at zero would have a difference with at least five zeros and at most four poles.

**Incidence graph.** Take vertices $U$ and $X$ and edges $U$ to $X$ for $X\in\Gamma_U$. This is precisely the graph of the good pair link at $D$ with one extra restriction. Omit odd vertices whose pencils have original sum zero.

To check the identification, a vertex $X$ gives the normalized labels on $D+[x]$. By [the residue pairing](FINITE-COMPANIONS.md#2-pencils-and-companions-from-labels) their kernel is a pencil containing that fibre. For a base point at $0$ or $x$, the kernel would be all sections after subtracting that point. The residue functional on that smaller space is nonzero, respectively by $\lambda\ne0$ and by the nonzero derivative. Conversely a base-point-free pencil through this fibre gives a projective functional annihilating the constant section, hence labels modulo affine changes. The same test gives both nonvanishings, so they normalize uniquely. The pencil is adjacent to $U$ precisely when it contains $U+[x-p]$ as another fibre. Disjointness gives the label exclusions, and the residue formula for $f_U$ proves equality of the normalized labels.

**Squares.** An edge $XY$ with two supports $U,V$ determines one square, up to orientation. The even vertices are $U,V$ and the odd vertices are $X,Y$. Indeed at $U$ the axes are $x-p,y-p$ and the companion sum is $x+y-p$. In the pencil at $X$ the fibre containing $V$ adds $p-y$, and the pencil at $Y$ adds $p-x$. These are exactly the [square formulas](PAIR-LINK.md#2-the-graph-and-the-good-cubes). Conversely in a good square the odd sums $x,y$ are distinct. Their labels on $f_U$ are distinct since $x+y=p+s(V)\ne p$. The two even vertices give the two supports. This also covers self-inverse axes.

## 3. Passing from graph chains to list chains

Let $\mathcal B$ be the incidence graph and $K$ the cubical pair link with the extra restriction of §2 on all vertices. The [moving proof](PAIR-LINK.md#5-moving-away-from-bad-vertices) still applies. In each translation by a fresh axis the extra restriction excludes just one more axis for each even vertex. The first translation produces no bad even vertices, and the second avoids all bad vertices. For a chain already in $K$ both prisms stay in $K$. Thus the inclusion into the full cubical link induces a homology isomorphism. In particular
$$
       H_1(K)=N_{\mathbb Q},\qquad H_2(K)^-=0.                       \tag{3}
$$
In degree one the isomorphism sums the directed axis labels. Indeed a closed graph walk lifts in the product of lines and intervals of [PAIR-LINK §4](PAIR-LINK.md#4-homology-of-the-full-cubes) with displacement the sum of those labels. This identifies its class in the abelian deck group after rationalization. Equivalently, every kernel element can be read as a word of axes giving a closed walk. Walks of displacement zero contract by commuting adjacent axes on squares and cancelling inverse steps, including backtracks on the short axes. Inversion negates displacement.

Temporarily separate the edges of $\Gamma$ according to support. Let $\widehat C$ have the same vertices as $\Gamma$ and in each positive dimension take the direct sum of chains on the $\Gamma_U$. Project to simplicial chains of $\Gamma$ by forgetting the support. The kernel is concentrated in dimension one, freely generated by the differences of edge copies, one per square of $K$ with an orientation chosen.

We have $H_2(\widehat C)=0$ by exactness for each $U$. Also $H_1(\widehat C)=Z_1(\mathcal B)$, the graph cycle space. Send the edge $XY$ with support $U$ to the path $X\to U\to Y$. Triangle boundaries go to zero. A cycle mapping to zero is a cycle separately in each $\Gamma_U$ and bounds there. Conversely, split any graph cycle at each $U$ into paths through it by cancellation of the incoming and outgoing coefficients. If the two endpoints do not span an edge of $\Gamma_U$, insert a fresh compatible neighbor of $U$ and use two paths. This gives a simplicial cycle mapping to the prescribed graph cycle.

Under this identification an edge difference maps to the oriented graph boundary of the corresponding square. The homology sequence gives
$$
   0\longrightarrow H_2(\Gamma)\longrightarrow C_2(K)
     \xrightarrow{\partial} Z_1(\mathcal B)
     \longrightarrow H_1(\Gamma)\longrightarrow0.                    \tag{4}
$$
Here $C_2(K)$ denotes cubical squares. It follows that $H_4(C/S)=H_1(\Gamma)^-=N_{\mathbb Q}$. On an edge the directed path reads $-l_{x-p}+l_{y-p}$, proving formula (2). Also $H_5(C/S)=H_2(\Gamma)^-$ corresponds to odd square cycles. By (3) those are generated by the odd projections of boundaries of good cubes in $K$.

## 4. Lifting the cube boundaries

We show that the connecting map $H_5(C/S)\to H_4(S)$ vanishes. Take a cube from §3. Write $X_1,\ldots,X_4$ for the odd vertices, with point entries $x_i$, and $U_i$ for the even vertex opposite $X_i$, with $p_i=s(U_i)$. Every pair of odd vertices belongs to a square. Thus their points and labels are pairwise distinct. Each $U_i$ supports the triangle on the three other $X_j$.

In $\Gamma$ form the formal tetrahedron boundary on the four $X_i$. It is a cycle, even though the tetrahedron need not be a simplex. Its image in $C_2(K)$ under (4) is the cube boundary up to overall sign. Indeed lift the four triangles to their respective supports. Their six shared edges produce precisely the six edge differences. Their graph boundaries cancel, so the signs are forced up to simultaneous reversal since every cube edge is in two faces and face adjacency is connected.

Lift each triangle back to a five-list with the normalized double point first. The relative deletions cancel. What remains, up to overall sign, is the alternating sum of the four simple lists
$$
          [0,X_1,\ldots,\widehat X_i,\ldots,X_4\mid1].
$$
We now show that the **single simple five-list** with all four $X_i$ realizes this boundary in $S$.

With even base of sum $v$ and axes $a,b,c$, the odd sums and opposite even sums are
$$
  (v+a,v+b,v+c,v+a+b+c),\qquad
  (v+b+c,v+a+c,v+a+b,v).
$$
Hence $x_i+p_i=M=2v+a+b+c$ and $\sum x_j=2M$. For the simple list omitting $X_i$, its pole support $U_i$ therefore has companion sum
$$
                  \sum_{j\ne i}x_j-p_i=M.
$$
This differs from $p_i$ since $x_i\ne0$. By [the companion construction](MARKED-PAIRS.md#2-one-row-changes-and-companions) and [affine agreement](FINITE-COMPANIONS.md#2-pencils-and-companions-from-labels), choose functions of pole sum $M$ realizing the literal values on all four respective lists. Degree-two functions of the same pole sum differ by a projective transformation since they use the same complete linear series. Any two of these four agree on three distinct values, at zero and the two common $X_j$. The transformation is the identity. Thus one function supplies all five values. The remaining alternating sum bounds, proving the claim about the connecting map, also after odd projection.

Finally $H_4(C)\to H_4(C/S)$ is onto. Cone any finite graph cycle of $\Gamma$ at a fresh vertex with point and label distinct from the existing entries. This writes it as a sum of triangle boundaries, allowing triangles without a common support. Each triangle boundary is the projection of
$$
                 d[0,0,X,Y,Z\mid1]
$$
taken in $C^{\rm all}$. Every face lies in $C$ by four-entry interpolation, and the result is a cycle. These lifts already belong to $\ker\Phi$ for the unrestricted homology map $\Phi$. Together with the connecting map calculation this proves (1).

## 5. Why actual switch errors have zero period

Define a linear map $A$ from the signed marked-pair space of [MARKED-PAIRS §1](MARKED-PAIRS.md#1-two-projections-of-a-marked-pair) to $\Lambda_{\mathbb Q}$. For **each** double residual pair, move that row first with its sign and translate its repeated point to zero. Read $l_a$ for the selected point $a$ of the opposite complete fibre in these coordinates. Add the contributions if both residual pairs are double. Disjointness gives $a\ne0$. The prescription respects row exchange, translation and odd inversion.

For a switch, at each double residual pair its marked output gives the four oriented edges of a link square, or zero for a trivial switch. The directed axis sum is zero. This uses the ordinary pair link, allowing also the pencils of sum zero. Thus $A\rho=0$.

For a four-cycle corresponding to $\ell$ under [FINITE-COMPANIONS (1)](FINITE-COMPANIONS.md#3-the-finite-first-test), we have
$$
                            P=A j\ell.                                \tag{5}
$$
Check this on each lifted four-list by the [star formula](MARKED-PAIRS.md#2-one-row-changes-and-companions). If the first residual pair $U$ is double at $u$, then $B_U(a,b;c)$ contributes $l_{a-u}-l_{b-u}$ from this row. The three differences telescope around the star. The second row can contribute only for a list with a repeated point. For $[0,0,X,Y\mid1]$ the lifted star is $-E_U(x,y,0;0)$ by moving the distinguished copy to the end. Its two terms with second residual pair $D$ are
$$
                  -(U,D;p-y)+(U,D;p-x).
$$
Moving $D$ first gives exactly $l_{y-p}-l_{x-p}$. This proves (5). Now $j\ell\in\operatorname{im}\rho$ for $H'$, giving $P(H')=0$.

**Terminating reduction.** Project the given cycle $z$ to the odd graph cycle $e$ in $\Gamma$. For an actual input its period is zero. By (3)–(4) there is a finite triangle chain $F$ of $\Gamma$ with $\partial F=e$. One may enumerate finite collections of triangles with supports over $k$ and solve these equations by rational linear algebra, taking odd projections. All tests are finite on algebraic data and existence proves termination. For each triangle of $F$ take the corresponding five-list with its normalized double point, giving a chain $B(F)$ in $C$. Then
$$
                         z-dB(F)\in Z_4(S).
$$
If the input has only doubled terms, as in the difference form of [FINITE-LIFT §4](FINITE-LIFT.md#4-a-single-varying-derivative), the result is precisely the sum of the ordinary faces $[0,X,Y,Z\mid1]$ of $F$ with their coefficients. The class in $H_4(S)$ is independent of the choices by §4. Applying the same procedure to rectangles gives the subgroup to quotient by in simple-list homology.

## 6. A genuine obstruction to individual derivative fillings

The period can be nonzero on the boundary of one unrestricted five-list, even in the derivative-difference form. Here is a construction over every $E$.

Choose $p\ne0$ and $x,y$ so that $0,x,y$ are distinct, no two positions in $0,0,x,y$ sum to $p$, and $y-p$ is neither self-inverse nor equal up to sign to $x-p$. Choose a pole pair of sum $p$ avoiding the three points. Use its normalized function for $X,Y$. For a fresh $z$ take $x+y+z\ne0$. Choose a nonzero label for $Z$ distinct from those of $X,Y$, subject to the following finite exclusions.

For the edge $XZ$ exclude any possible pole sum $q$ with
$$
                    x-q=\pm(y-p)\quad\text{or}\quad z-q=\pm(y-p).
$$
For $YZ$ use the same test with $y$ in place of $x$ on the left. For each forbidden sum there is at most one label to discard on the given edge. Indeed two normalized functions of sum $q$ matching the prescribed value at $x$ (respectively $y$) differ by a projective transformation fixing zero with derivative one and fixing another distinct value. This forces the identity. Thus suitable labels exist.

The period of $d[0,0,X,Y,Z\mid1]$ now contains the uncancelled basis direction $l_{y-p}$ from $XY$. Its class is nonzero even modulo $H_0$ and maps to zero under $\Phi$. To see the derivative-difference form, interpolate the simple face $0,X,Y,Z$. If its function is ramified at zero, change to its companion of sum $x+y+z\ne0$. With the actual nonzero derivative, the new double five-list bounds trivially in homology because it interpolates. Subtract its boundary. This cancels the simple face without changing the nonzero period.

This example lies outside $H'$ by (5). It is no counterexample to the first test or to elliptic vanishing. For actual inputs the remaining question is whether the simple cycles of §5 are generated in $H_4(S)$ by the reduced rectangles.
