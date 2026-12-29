# Cyclic cubic pencils with points of arbitrary order

26 December 2026 · Research proof for review · [Remaining test](CLOSURE.md#2-what-would-close-the-elliptic-case) · [Quartic result for torsion](HESSIAN.md)

Let $k=\overline{\mathbb Q}$ and let $E/k$ have an automorphism $z$ of order three fixing the origin. Work over $\mathbb Q$ in the odd translation quotient. In the [notation of SWITCHES §4](SWITCHES.md#4-the-remaining-group), take $K=\ker\partial\cap\ker\pi$ on complete triples. Write $R$ for the image on these triples of full five-boundaries lying in defect at most three. The image of the five-term quartic relations is $R_5\subseteq R$.

**Result subject to the comparisons in §1.** On arbitrary pencils of this curve,
$$
                         (1+z+z^2)K\subseteq R.                  \tag{1}
$$
In particular **every input in $K$ on the cyclic cubic pencil belongs to $R$**, including inputs with points of infinite order. No bound on orders or on the rank of the support enters. For mixed inputs, one can remove every cyclic-pencil term simultaneously without leaving $K$. The stronger inclusion in $R_5$ for torsion on the cyclic pencil has the [separate proof in HESSIAN](HESSIAN.md#6-including-all-three-primary-orders).

**Update, 29 December 2026.** [Arbitrary cyclic inputs in $K$](CYCLIC-QUARTICS.md) now have a separate quartic proof. [The moving theorem](PENCIL-MOVING.md) also removes cyclic terms from mixed inputs modulo quartics. It leaves the general inclusion (1) with $R_5$ in place of $R$ open.

## 1. The map needed from absolute classes

Set $F=k(E)$ and $T=E(k)$. Use the following surjection and identification, with the hypotheses of the linked arguments.
$$
 K_4^{(2)}(F)_{\mathbb Q}\ \simeq\ H_4(\mathcal C)
 \ \twoheadrightarrow\
 H_4(\mathcal C_T)^-/\operatorname{im}H_4((D_2)_T)^-
 \ \simeq\ K/R .                                                 \tag{2}
$$

- **First map.** Use [TREES §4](TREES.md#4-the-split-calculation), including its rank-two comparison.
- **Middle map.** Use only the surjectivity in [LOW-IMAGE (1)](LOW-IMAGE.md#1-two-terms-to-cover), including [COINVARIANTS](COINVARIANTS.md). The injectivity argument via variation over families is unnecessary here.
- **Last map.** By [descent](DESCENT.md#1-every-four-cycle-reduces-to-defect-at-most-three) we may represent a class in defect at most three. Its relative image gives $b\in K$ by [SWITCHES (5)](SWITCHES.md#4-the-remaining-group). Changing the representative adds an element of $R$ and low cycles give zero. Surjectivity follows by [lower lifting](LOWER-LIFT.md). Indeed the kernel before dividing by low cycles is exactly their image. If $b\in R$, subtract a full boundary giving $b$, then a boundary in defect at most three by relative exactness. What remains is a low cycle.

All arrows commute with the action moving labels by $z$, with the convention $(z^{-1})^*$ on the field. For the first arrow a curve automorphism permutes the local trees, preserves the split and nonsimple subcomplexes and acts on matrices by the field automorphism. The torus inclusion and passage to the stable weight-two component commute with that automorphism. For the second arrow, $z$ normalizes translations, commutes with inversion and preserves defect by transporting the saturated lines. For the last arrow, the transported presentation has the transported pencil and complete fibres in the same list order. Thus one may transport any chosen descent with its input. The resulting map on the quotient is independent of the choices.

## 2. Transfer

The quotient $q:E\to E/\langle z\rangle$ has target $\mathbb P^1_k$ by Riemann–Hurwitz, since the origin is ramified. Every $\alpha\in K_4^{(2)}(F)_{\mathbb Q}$ lifts to $\widetilde\alpha\in K_4(E)_{\mathbb Q}$ by [localization and the residue weight shift](COINVARIANTS.md#3-pullback-on-the-field-terms). Indeed the residues would lie in $K_3^{(1)}(k)_{\mathbb Q}=0$.

The finite map $q$ is flat since the target is a smooth curve and its direct image of the structure sheaf is torsion-free. Direct image of vector bundles is exact here and defines [transfer](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=24). It takes $\widetilde\alpha$ to zero since the [projective bundle formula, V.1.5.4](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=6) gives
$$
 K_4(\mathbb P^1_k)_{\mathbb Q}\simeq K_4(k)_{\mathbb Q}^{\oplus 2}=0
$$
by the [number-field calculation and continuity](TREES.md#4-the-split-calculation). At the generic point direct image is restriction of scalars. Pulling back there gives the sum of the three conjugates by the decomposition
$F\otimes_{F^{\langle z\rangle}}F\simeq\prod_{g\in\langle z\rangle}F$
with its two field actions. Hence $(1+z+z^2)\alpha=0$. This computation uses the Galois decomposition only at the generic point. Ramification introduces no assumption on a decomposition over the closed points. Applying (2) proves (1).

## 3. Reduction on triples

The cyclic pencil has fibres $C(x)=[x]+[zx]+[z^2x]$ as effective divisors, also at ramification points. Moving by $z$ fixes each fibre without permuting the slots of a list of fibres. A simultaneous translate is fixed in translation coinvariants as well. Thus $zb=b$ for any input represented entirely by these triples, and (1) gives $3b\in R$.

This includes every Galois cubic pencil on $E$. A generator of its deck group has a fixed point by Riemann–Hurwitz. Moving that point to the origin gives $z$ or $z^2$. Indeed a finite-order origin-preserving automorphism is determined within the finite origin stabilizer by its derivative. A nonidentity power series tangent to the identity has first nonlinear coefficient multiplied by the number of iterations, impossible for finite order in characteristic zero. The order-three subgroup of $k^\times$ is unique.

More generally, put $e=(1+z+z^2)/3$. Both tests defining $K$ commute with $z$ by transporting rows, selected entries and pencils. Consequently the operation
$$
                 b\ \longmapsto\ (1-e)b=(2b-zb-z^2b)/3           \tag{3}
$$
gives a representative in $K$ of the same class in $K/R$. It kills each cyclic term individually and carries noncyclic terms to noncyclic terms. This works even if the cyclic part alone fails the switch test. If $(z-1)b\in R_5$, the right side of (3) belongs to $R_5$ since $R_5$ is stable under $z$ and $2-z-z^2=-(z+2)(z-1)$. In that case $b\in R$.

## 4. Finding a finite witness

There is a terminating search under the hypotheses of (1) for a cyclic input $b\in K$, or for $b$ with $(z-1)b\in R_5$. The same search works for $eb$ for arbitrary $b\in K$. Take a four-cycle $X$ lifting the desired triple input by [SWITCHES §4](SWITCHES.md#4-the-remaining-group) and [LOWER-LIFT](LOWER-LIFT.md). For the switch expression one may enumerate finite sums of signed switch differences until equality holds. The input is promised to lie in $K$.

Search for finite rational chains $Y$ in degree five and $Z$ of defect at most two in degree four with
$$
                           X=dY+Z\quad\text{in }(\mathcal C_T)^- .
$$
Such chains exist by (2) and the preceding proof. The equality forces $dZ=0$. Here are details ensuring the search needs only finite positive certificates.

- **Cubes.** Use a generic frame and lattices at finitely many places, standard elsewhere, as in [TREES §1](TREES.md#1-the-chains-and-signs). Matrices with entries in $F$ suffice for local lattice bases by approximation to finite order. Enumerate these data, ordered points and residue lines over the countable effective field $k$. Simplicity, including for faces, is a finite linear test. A preserving endomorphism in the chosen frame has entries regular away from the listed places. At a listed place with basis matrix $P$, the requirement $P^{-1}MP$ integral bounds the poles of $M$ by the pole bounds on $P$ and $P^{-1}$ added together. In those Riemann–Roch spaces impose integrality and preservation of the marked lines by linear equations. The dimension must be one.
- **Low terms.** Include a generic line with each term of $Z$. Its saturations and degree are computed by taking local primitive vectors, and [the defect formula](DEFECT.md#1-defect-and-a-distinguished-orientation) checks the required upper bound.
- **Equality.** Enumerate finite rational linear combinations of the defining signed relations, translation and odd inversion, including explicit generic changes of frame and divisor twists for isomorphisms. Lattice equalities need checking only at listed places and the poles of a change of frame or its inverse, with twists and translated places included. All other lattices stay standard. Equality in the quotient has such a finite certificate by its definition.

Enumerate the chains together with the certificates so a failed candidate never blocks the search. No size bound follows. This argument gives no quartic generation for infinite order. On this curve the remaining general test is $(1-e)K\subseteq R$. Even a nonzero rational representation with $1+z+z^2=0$ is possible, for example multiplication by a primitive cube root on its quadratic field. For curves without the automorphism, (3) is unavailable.
