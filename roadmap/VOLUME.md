# The volume left by translation

26 December 2026 · Research argument for review · [Cross-pencil calculation](SWITCHES.md) · [Detection](COINVARIANTS.md) · [Family comparison](FAMILY-QUOTIENT.md)

Use the notation of [SWITCHES](SWITCHES.md) and write $V=T\otimes\mathbb Q$. This argument assumes the identification of $H_4(\mathcal C)$ with $M=K_4^{(2)}(\overline{\mathbb Q}(E))_{\mathbb Q}$ in [TREES §4](TREES.md#4-the-split-calculation), the projection $\rho:H_4(\mathcal C_T)\to M$ of [COINVARIANTS §5](COINVARIANTS.md#5-the-edge-and-the-extra-vertex-term) after odd projection, and the [affine variation lemma](FAMILY-QUOTIENT.md). Those arguments require independent review.

**Conditional result.** Suppose a class in $H_4(\mathcal C)$ maps in $H_4(\mathcal C_T)^-$ to the image of $H_4((D_2)_T)$. Then it is zero. In particular this applies if a representative after [descent](DESCENT.md) has $b=0$ in [SWITCHES (1)](SWITCHES.md#1-two-ends-of-each-incidence), including after subtraction of [quartic boundaries](QUARTIC-SWITCH.md). We cannot apply the absolute [variation proof](VARIATION.md) directly because a new low-defect representative may be closed only modulo translations.

## 1. A chain map and its volume

For an oriented cube $c$ with ordered marks $S=(x_1,\ldots,x_p)$ form
$$
 \nu(c)=\sum_{I\subseteq\{1,\ldots,p\}}(-1)^{|I|}
       {\bf1}\{\text{the underlying bundle at corner }I\text{ is stable}\}.
$$
Use the stated initial corner and reverse the marks of $I$. Stability is independent of twist. A nonsimple cube has no stable corner, since scalar endomorphisms at one corner would force scalar flagged endomorphisms. Reversing any one axis negates $\nu$. Thus there is a chain map
$$
 c\longmapsto \nu(c)\,[x_1]\wedge\cdots\wedge[x_p]
       \quad\text{to}\quad (\bigwedge^p\mathbb Q[T],-\partial)
$$
with ordinary alternating deletion. Indeed at each position the difference of the modified and forgotten signed counts is $-\nu(c)$. This also explains the sign for a discarded face.

On four marks use the translation-invariant functional
$$
 v(a,b,x,y)=(b-a)\wedge(x-a)\wedge(y-a)\ \in\ \bigwedge^3 V .
$$
It is alternating and kills deletion of five marks, by expansion as the alternating sum of the four triple wedges. Thus $\nu v$ induces $\mathrm{Vol}:H_4(\mathcal C_T)\to\bigwedge^3 V$. Every **absolute** cycle has volume zero. Before taking coinvariants the exterior simplex contracts by prepending any point. Hence its cycles are boundaries, on which $v$ vanishes. Volume changes sign under inversion.

## 2. Quadruples in the quotient

Here are details of the [defect-two normal form](DEFECT.md#3-quadruple-normal-form) in this setting.

- **Top reduction.** Separate unordered root pairs up to translation. A pair has finite stabilizer. Average over it at a representative. The leading deletion away from either root must vanish, since there are no other identifications there. Cone at a root and average the result as in DEFECT §3. Only $C(a,b;x,y)=T(a,b;a,b,x,y)$ remains. On the lower $F(t;S)$ chains we can always cone equivariantly at $t$, interpreting repetition as zero. In particular any residual defect-one four-cycle bounds.
- **One marked root.** The equation [DEFECT (6)](DEFECT.md#4-scalar-equations-and-a-family-of-odd-cycles) is unchanged because the unique marked root is intrinsic and distinguishes a point. Its translation stabilizer is trivial. Coincident partners force zero, and a double root contributes no quadruple. The condition preserves $s=x+y$ with its natural translation action $s\mapsto s+2t$. Translate to $s=0$ and average over the remaining $T[2]$. Thus root choices are odd independently under negation. The final pair $(x,-x)$ is already alternating. All three pairs must be disjoint or have zero coefficient, and a fixed point of negation gives zero.
- **Two marked roots.** By [SUMS §1](SUMS.md#1-the-remaining-linear-map) and the [fixed-sum fillings](DEFECT.md#5-fixed-sum-cycles-bound-in-defect-three), the three cyclic choices of slot for an unordered triple of pairs agree modulo boundaries in the full complex. Their common two-root output is the wedge
$$
        ([a]-[-a])\wedge([b]-[-b])\wedge([x]-[-x])
                  \quad\text{in }(\bigwedge^3\mathbb Q[T])_T .
$$
This follows by expanding the two-root terms of [DEFECT (4)](DEFECT.md#3-quadruple-normal-form) and identifying the three root choices in each marked triple. Use coinvariants of the alternating space, which retain the signs of all possible stabilizers.

For an abelian group $D$ define
$$
 R_D=\mathbb Q[D^3],\quad
 \pi_{\epsilon,\delta}(a,b,x)=(\epsilon a-x,\delta b-x),\quad
 J_D=\bigcap_{\epsilon,\delta=\pm1}\ker(\pi_{\epsilon,\delta}:R_D\to\mathbb Q[D^2]).
$$
Antisymmetrize the preceding wedge outputs before projecting to translation coinvariants. Alternation splits over $\mathbb Q$ and commutes with diagonal translation. The projection of an ordered tensor to coinvariants is exactly $\pi_{+,+}$. Reflecting either of its first two coordinates multiplies the tensor by $-1$. Consequently the relation gives $h\in J_T$ supported on regular triples, meaning the six signed points are distinct. Use the unnormalized alternating tensor divided by $2^3\cdot 3!$ to recover the original wedge coefficients under the following lift.

Write $c(h)$ for the linear combination obtained by replacing $[a,b,x]$ by
$$
 \sum_{\epsilon,\delta=\pm1}\epsilon\delta\, C(\epsilon a,\delta b;x,-x).
$$
For any regular-supported $h\in J_T$ the one-root and two-root equations vanish, the latter by expanding the four projections and their simultaneous negatives. Add $h_tR c(h)$, meaning the cone at each label $t$ on the lower differential of that label. It closes the chain by $d^2=0$. Denote its class by $z(h)$. The preceding reductions show that these classes span the image in $H_4(\mathcal C_T)$, with the replacement of slots justified in the full complex.

## 3. Evaluating the remaining moment

In the aligned four-mark chart $\nu(F)=1$ since only the initial bundle is stable. Every nonempty modification retains the degree-zero line and has degree at most zero. For $C$ only the two single modifications outside the roots are stable. These give nonsplit degree-one extensions. The other single modifications split, triple modifications retain the degree-zero line in negative degree, and even-degree bundles on the elliptic curve are never stable by [TREES §5](TREES.md#5-a-single-bundle-in-genus-one). Thus $\nu(C)=-2$.

For $t_x=a+b-x$ and $t_y=a+b-y$, exterior expansion gives
$$
 v(t_x,a,b,y)=-v(a,b,x,y),\qquad v(t_y,a,b,x)=v(a,b,x,y).
$$
The correction is the first cone minus the second. Its contribution is $-2v$, so the corrected contribution per $C$ is $-4v$. Taking $y=-x$ gives $8a\wedge b\wedge x$. Summing the four signed choices yields
$$
 \mathrm{Vol}(z(h))=32\sum h_{a,b,x}\,a\wedge b\wedge x .             \tag{1}
$$
This uses the equivariant cone at $t$ itself for computation. A fresh equivariant cone gives the same class by coning the difference. The determinant check in [test_elliptic_volume](../tests/test_plan.py) tests the signs on a free basis.

## 4. Why zero volume suffices on this image

We spell out the change of dimension in [VARIATION §§4–5](VARIATION.md#4-polynomial-consequences). Choose a finitely generated subgroup $D=\mathbb Z^r\oplus U\subset T$ containing the support of $h$. Then $h\in J_D$ by injectivity on its projected labels. Fix the finite torsion subgroup $U$. Substitute $u\in T^r$ for the free generators, and translate all triples by the same $q\in T^3$. On the open set where each triple is regular, let $\Gamma_h(q,u)$ be $\rho$ of the resulting class.

**Polynomial extension.** The complement is a finite union of proper linear equations in elliptic points. Each coordinate line and each equal-increment diagonal line meeting the open carries an affine function there by [the family lemma](FAMILY-QUOTIENT.md). Hence $\Gamma_h$ has a unique separately affine extension, with each multilinear coefficient alternating in its arguments. Indeed the augmented vectors $(1,x)$ for a cofinite subset of $T$ span $\mathbb Q\oplus V$. Successive extension in each coordinate preserves all linear relations on the common open of any finite collection of slices, by induction on the number of coordinates. The quadratic term on an equal-increment line vanishes by evaluating on multiples of each nontorsion increment, avoiding finitely many bad values on a generic line. It is independent of the two starting points. Uniqueness in the other variables and polarization give alternation, as in VARIATION §4.

Write $\alpha_h(u)=\Gamma_h(0,u)$ using this extension. It is linear in $h$ and natural for integral substitutions in the free generators. Indeed the three free shifts still give a common open for every fixed substitution, so uniqueness in $q$ proves the identities at zero. For any translation unit $[p]$ in $R_D$, $\Gamma_{[p]h}(q,u)=\Gamma_h(q+p(u),u)$, by the same reasoning. Four successive differences in three shift variables vanish. With $I$ the augmentation ideal this gives
$$
                         \alpha(I^4J_D)=0 .                           \tag{2}
$$
Average over $U^3$. Torsion translations are unipotent on $J_D/I^4J_D$ by the ideal filtration, hence trivial by finite order. The average is the uniform lift of the projected free relation. Conversely the uniform lift of every free relation lies in $J_D$ since each projection maps $U^3$ onto $U^2$. We can now use free group rings and apply $\alpha$ to these uniform lifts. The resulting functions satisfy $\alpha_h(-u)=-\alpha_h(u)$, by simultaneous inversion of the labels and shifts, invariance of the torsion average and the odd projection in $\rho$.

**Degree three.** Put $R=R_{\mathbb Z^r}$ and $J=J_{\mathbb Z^r}$. By [Artin–Rees](https://stacks.math.columbia.edu/tag/00IN) there is $N>3$ with $J\cap I^N\subset I^4J$. Thus only the image in $R/I^N$ matters. In truncated logarithmic coordinates this is an image in the truncated symmetric algebra on $\mathbb Q^3\otimes\mathbb Q^r$. The four kernel ideals have linear generators in the blocks
$$
                 (\epsilon,\delta,1)\otimes\mathbb Q^r .
$$
Any three directions are independent, so each surviving monomial uses at least one variable from each of three disjoint blocks in a corresponding basis. In particular no degrees below three occur.

Test a multilinear coefficient by setting the other variables to zero and relabeling the chosen $n$ variables. Scaling any one free generator by two acts on this coefficient by two. Interpolation in these commuting operators on the truncated algebra retains only multidegree $(1,\ldots,1)$, since on degree $d$ in one generator the eigenvalue is $2^d$. Antisymmetrize in the $n$ generators. This preserves the coefficient by alternation, and on this multidegree it gives $\bigwedge^n\mathbb Q^3$. Thus $n=3$ is the only possibility. In degree three the coordinate on this one-dimensional space is proportional to the determinant of the three label vectors restricted to the chosen generators. This follows by taking one linear factor per generator in the exponential of the logarithm of each unit. These determinants are precisely the coordinates of the sum in (1). They are unchanged by projecting away torsion.

If $\mathrm{Vol}(z(h))=0$, all those coordinates vanish because the inclusion $D\subset T$ induces an injection on rational exterior cubes. It follows that $\alpha_h=0$. At the actual regular substitution this says $\rho(z(h))=0$. The argument applies to a finite sum by using a single $D$ and adding the relations.

Finally, an absolute class has volume zero by §1 and is recovered by $\rho$ by hypothesis. If it has the proposed lower representative, §§2–4 kill it. For the stated application of [SWITCHES (5)](SWITCHES.md#4-the-remaining-group), lift relative five-boundaries back to the full translation quotient, retaining the lower faces. Their subtraction leaves an actual cycle there of defect at most two. This proves the conditional result.
