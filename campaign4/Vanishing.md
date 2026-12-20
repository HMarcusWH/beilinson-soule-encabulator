# Two families of cycles in the Beilinson–Soulé range

**Research note, 20 December 2026.** The arguments below concern restricted families. The arguments in Sections 2–4 are proposed mathematical proofs for review. Their originality and the geometric steps have not been independently refereed or formalized. Section 1 includes an explicit integral construction and separately checked computational certificates.

## 1. A uniform filling over both elliptic function fields

Let $a=0,1$ and let $F=\mathbb Q(E_a)$ where $E_a$ has affine equation $y^2+ay=x^3-x$. These are the curves called E32 and E37 in the experiments. Put $f=2y+a$ and $g=x+2$. In the cubical cycle complex use the affine coordinate $v=1-2t/(t-1)$, where $t\in\mathbb P^1-\{1\}$. The two faces are $v=1,-1$, in that order. Use the alternating sum of the first face minus the second. All chains below are over the function field.

For a list $S=(k_1,\ldots,k_n)$ of distinct nonnegative integers, $n\ge2$, define
$$
X_S^{e,h}=\left\{\prod_i v_i=e f,\quad \prod_i v_i^{k_i}=h g\right\},\qquad e,h\in\{1,-1\}.
$$
Write
$$
 Z_S=\sum_{e,h}e X_S^{e,h},\qquad W_S=X_S^{1,1}+X_S^{1,-1}.
$$

**Geometry.** All coordinates are units since their product is. At a face the remaining equations have the same form, with adjusted signs. With at least two coordinates left, eliminate one via the first product. The vector of remaining exponents is formed from the differences $k_i-k_1$. A unimodular monomial change gives one equation $T^m=\pm g/f^{k_1}$, with $m$ the positive gcd of those differences, times a free torus. At a place above $x=-2$, $f$ is a unit and $g$ has order one, since $4x^3-4x+a^2$ is nonzero there. Eisenstein gives irreducibility. The equation is smooth in characteristic zero and every face has multiplicity one. If exactly one coordinate remains the equation would imply $g=\pm f^k$, which the same valuation excludes. With no coordinates left $f$ would be constant. Thus every face satisfies the codimension bound. This proves admissibility including all corners.

These cycles are nondegenerate. On a given component the product equation determines any one coordinate from the others. Also $f,g$ are multiplicatively independent modulo constants by the preceding valuation and nonconstancy of $f$. If the same prime belonged to two different lists of the same length, dividing the second equations would give a constant sign for a monomial in the coordinates. Its exponent vector must lie in the rational span of the two defining rows, by restriction to the connected kernel torus. Clearing denominators and using independence forces that vector to be zero. The lists and both signs then agree. Hence the stated $Z_S$ are linearly independent as chains.

**Boundary calculation.** For $n\ge3$, setting $v_i=-1$ sends $(e,h)$ to $(-e,(-1)^{k_i}h)$ and deleting the positive endpoint preserves the signs. For $D$ the formal alternating deletion of one entry, linear extension gives
$$
\partial W(c)=Z(Dc),\qquad \partial Z(c)=2 Z(Dc).
$$
The involution $[-1]$ of each elliptic curve negates $f$ and fixes $g$, so $Z(c)$ is anti-invariant on chains. Anti-invariance alone says nothing about whether it survives in homology.

**Filling formula.** Suppose $c$ is any integral linear combination of length-$n$ lists, $n\ge3$, with $\partial Z(c)=0$. Independence implies $Dc=0$. Choose a fresh nonnegative integer $b$ and prepend it to every list. The identity
$$
D(b*c)=c-b*(Dc)
$$
gives the integral filling $\partial W(b*c)=Z(c)$. This uses the free ordered lists and does not require antisymmetrizing permutations. The exceptional endpoint $n=2$ is excluded. The same proof works for a field with $f,g$ satisfying the independence and valuation conditions above in characteristic zero. It gives a formula for the whole family, regardless of the size of the original support.

**Example.** A string of digits denotes an ordered list of single-digit indices. The first closed combination found by the solver is
$$
Z_{0123}-Z_{0124}+Z_{0134}-Z_{0234}+Z_{1234}=\partial W_{01234}.
$$
The left side has 20 distinct prime terms, the right uses two degree-five primes. The five computed examples span the kernel for the 15 increasing lists on $\{0,\ldots,5\}$ in this signed family. The equations for both curves induce the same matrix. These are five patterns realized twice, not ten independent experiments. The examples have zero class, as the displayed formula predicts.

One may work over a sufficiently small open of $E_a$ by removing zeros and poles of the finitely many functions involved and any exceptional face loci. The identification of the rational degree-four group with the generic one uses localization and $CH^1(\kappa(P),m)=0$ for $m\ge2$ at closed points. No claim is made that the displayed affine equations extend without vertical corrections at every omitted point.

**Formal scope.** Cone.lean verifies the signed one-face identities for both parities, the deletion differential squared, the prepend identity and its consequence on closed formal chains. The dictionary to geometric cycles, irreducibility, and the independence argument are mathematical arguments here.

## 2. A parameter-space observation

Use rational coefficients. Suppose $q>0$, $n\ge2q$, and the field has characteristic zero. Passing to an algebraic closure $K$ is injective on rational higher Chow groups. Indeed, a bounding chain over the closure, together with the required equalities, descends to a finite extension and transfer multiplies the original class by the extension degree. Write $k=\overline{\mathbb Q}\subset K$.

A split torus $T=\mathbb G_m^r$ over $k$ satisfies
$$
 CH^q(T,n)_\mathbb Q=0 \qquad(n\ge 2q,\ q>0).
$$
For $r=0$ this is the number-field calculation and passage to the filtered union. In the induction apply localization for the zero section in $T'\times\mathbb A^1$ and homotopy invariance. The outer terms are $CH^q(T',n)$ and $CH^{q-1}(T',n-1)$. Both vanish, using $CH^0(T',m)=0$ for $m>0$ when $q=1$. The same vanishing holds on the complement of any finite set of proper translated subtori. For a single smooth closed subtorus of codimension $c$ the right term has bidegree $(q-c,n-1)$, which still lies in the required range, or has weight zero and positive degree, or has negative weight. For several, remove them successively. On the next subtorus the earlier deletions are a finite arrangement of translates in a smaller torus, since intersections split into finitely many translates over $k$. Induct first on dimension and then on the number of deletions. An empty stratum contributes zero.

Consequently any closed chain obtained by pulling back a closed chain from such a parameter space, in good position for the pullback, is zero in this range. Here the point of the parameter space can have transcendental coordinates. One can spread the point to the generic point of a smooth $k$-variety mapping to the parameter space. Shrink the source until the finite list of face intersections is proper relative to it. Pull back on the good-position subcomplex and pass to the generic point, followed by field extension. This invokes the usual moving lemma and contravariance for higher Chow groups. It avoids pulling an arbitrarily chosen bounding chain through a possibly improper intersection.

## 3. Application to coordinatewise translations in the original cube

**Proposed restricted vanishing statement.** In the range of Section 2, suppose an admissible closed combination, modulo degeneracies, has the following property after passage to $K$. In the original coordinates $t_i$, the projective closure of each prime is a coordinatewise multiplicative translate $\lambda Y$ of some integral closed $Y\subset (\mathbb P^1)^n$ defined over $k$. The $Y$ and $\lambda$ can vary by summand. Then its class is zero.

**Proof.** The finitely many coordinates of all translators generate, modulo $k^\times$, a finitely generated free abelian group. It has no torsion since $k$ is algebraically closed. Choose representatives $b_1,\ldots,b_r$ of a basis and express every translator coordinate as an element of $k^\times$ times a Laurent monomial in the $b_j$. Replace the $b_j$ simultaneously by independent torus coordinates. Every multiplicative equality up to constants among translators persists as an identity. No algebraic independence of the $b_j$ is required.

Translate each $Y$ over the resulting split torus $T$ and restrict to the open cube. In the projective compactification each family is transported from a product by an automorphism over $T$. Every coordinate face at zero or infinity is preserved. Its irreducible intersection components are therefore translated constant components. If a component disappeared in the original open cube it was contained in some $t_j=1$. The corresponding coordinate before translation was constant over $k$, and the translator coordinate was its inverse. This equality persists identically. Thus any excessive component at any face remains omitted. For the other components the original dimension bounds continue to hold and the codimension-one multiplicities on surviving components are unchanged. This argument also applies when excess occurs in the compactification outside the cube.

Two surviving face components contributing the same prime agree after projective closure. The set of coordinatewise multipliers carrying one constant projective subvariety to another is, if nonempty, a coset of the stabilizer in the split torus. It is defined over $k$ and contains a $k$-point. Closed subgroups of a split torus over an algebraically closed characteristic-zero field are cut out by characters, including the possible finite components. Thus this equality of translated components is expressed by multiplicative equations with constants in $k$. It persists in the universal family. Components pulled back from a coordinate projection stay degenerate, since independent coordinate scaling preserves that product property. Consequently the universal differential vanishes modulo degeneracies, including multiplicities. Flatness of the translated products on restriction to the cube makes evaluation at the chosen point agree with the original chain and its faces. Section 2 proves the claim.

The hypothesis is restrictive even for individual generators. For example take the product of the graphs $(s,(s-1)/(s-c))$ and $(u,(u-2)/(u-3))$ for transcendental $c$. The zeros and poles in each pair are disjoint, giving an admissible degree-four chain. The ratio between the locations of the pole and zero of the second coordinate, in the first coordinate, is invariant under the two coordinate scalings and equals $c$. Hence the first projected graph cannot be obtained by scaling a constant graph. This example tests the hypothesis only. It is not a counterexample to vanishing.

## 4. A separate application to torus cosets in the centered cube

In the coordinates $v_i$ of Section 1, suppose instead each prime is the affine closure of a coset of a connected subtorus in $(\mathbb G_m)^n$. The same rational vanishing follows in the range of Section 2. Here the faces $v_i=\pm1$ move under scaling, so the proof requires a modification.

For a face indexed by $J$, project the subtorus onto the coordinates $J$. Above the open locus where those coordinates are invertible, the image of the closure is contained in the projected coset by its character equations. If projection rank is deficient and the assigned signs lie in that coset, already the intersection inside the torus has excessive dimension. Admissibility excludes this. The locus of translator parameters making this happen is specified by Laurent monomial equalities. Remove these finitely many loci. Each is a finite union of proper translated subtori and the original parameter value is retained.

For a full-rank projection, the fibers on the torus are translates of the kernel, possibly with finitely many connected components. Their closures give the entire face with multiplicity one. To see this, make a finite étale isogeny on the projected coordinate torus so that the projection admits a section after base change (Smith normal form). Group translation then makes the family over this torus a product, including its affine closure in the other coordinates. Closure commutes with the flat base change. The fiber before closure is a disjoint union of smooth cosets in characteristic zero, so the fiber closure is reduced with those irreducible components. This also proves the expected dimension on all full-rank faces.

Use the same finite multiplicative parameter group as in Section 3, including the coordinates of the chosen coset representatives. For every full-rank face, representatives of all component cosets can be expressed using Laurent monomials with rational exponents and roots of unity by Smith normal form. Replace the torus parameters by sufficiently divisible roots, fixing compatible values at the original point in $K$. After this finite cover, all component representatives are Laurent monomials times constants. Equalities of face components are now character identities and persist, by the basis argument of Section 3 applied to the chosen roots. The excluded loci pull back to another finite arrangement. Degeneracies stay degenerate. The resulting closed combination thus comes from a parameter space of Section 2. This proves the restricted claim. Section 1 has the stronger feature of **explicit integral fillings** over the indicated fields.

## 5. Missing implication

These arguments do not show that every closed class admits a representative of either type. In particular a general system of face cancellations can impose additive equations on varying coefficients. Replacing parameters by independent multiplicative variables need not preserve such equations. For the full target it would suffice to prove generation in homology by the two families, or give another construction for the quotient. Neither follows from the rank tests, the interpolation experiments, or the parameter-space argument. Positive characteristic is also outside the two general arguments.

## References and input boundaries

- [F. Déglise, Generic motives and motivic cohomology of fields](https://arxiv.org/abs/2408.06233), Sections 1.2 and 5.1, for the number-field calculation.
- [J. I. Burgos Gil and E. Feliu, Higher arithmetic Chow groups](https://arxiv.org/abs/0907.5169), Sections 2.1–2.2, for the ordinary cubical complex, good-position pullback and the references therein.
- [M. Levine, Bloch's higher Chow groups revisited](https://archive.numdam.org/item/AST_1994__226__235_0.pdf), for background on the higher Chow formalism. Localization, flat base change, homotopy invariance and finite transfer are used as standard inputs.
- [Campaign 3 conventions and target](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/cb1d7bc3c9c7e0c8e59fda89d15abec73288d132/proofs/P8-campaign3-cycles.md).

The parameter-space arguments are deductions presented for review here. These references do not certify those deductions.
