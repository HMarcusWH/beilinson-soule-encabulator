# Varying an elliptic cycle modulo translations

26 December 2026 · Research argument for review · [Ordinary coinvariants](COINVARIANTS.md) · [Local comparison](VARIATION.md#2-a-comparison-for-families-over-a-local-ring) · [Normal form](SUMS.md#1-the-remaining-linear-map)

All coefficients are rational. Let $X/k$ be elliptic with $k=\overline{\mathbb Q}$, $T=X(k)$, $F=k(X)$ and $M=K_4^{(2)}(F)$. Let $\rho$ denote odd projection on $H_4(\mathcal C_T)$ followed by the canonical projection of [COINVARIANTS §5](COINVARIANTS.md#5-the-edge-and-the-extra-vertex-term) and the identification of the absolute summand with $M$ by [TREES §4](TREES.md#4-the-split-calculation). The result here depends on those comparisons and the local cubical calculation of [VARIATION §2](VARIATION.md#2-a-comparison-for-families-over-a-local-ring).

**Affine variation lemma.** Let $D$ be a finitely generated abelian group. On $\mathbb Q[D^3]$ put
$$
 J=\bigcap_{\epsilon,\delta=\pm1}\ker\pi_{\epsilon,\delta},
 \qquad \pi_{\epsilon,\delta}(a,b,c)=(\epsilon a-c,\delta b-c),
$$
using the induced group ring maps. Fix $h\in J$. Substitute group homomorphisms $D\to X(k)$ varying by morphisms on a parameter elliptic curve $S=X$. Add the same shift $q\in X(k)^3$ to each triple, also varying by morphisms. Work on the nonempty open where $\pm a,\pm b,\pm c$ in each resulting triple are six distinct points.

For each triple take the four terms
$$
 \sum_{\epsilon,\delta=\pm1}\epsilon\delta\, C(\epsilon a,\delta b;c,-c)
$$
of [DEFECT §3](DEFECT.md#3-quadruple-normal-form), and use the defect-one correction there with cones chosen equivariantly. Denote the class of this combination with coefficients from $h$ by $z$ in $H_4(\mathcal C_T)$. On the specified open the value $\rho(z)$ is a constant plus an additive map $S(k)\to M$. **No vanishing of the volume is assumed.**

The main issue is specialization of a class whose faces match only after translations depending on the parameter. We keep the translations in the comparison by using derived coinvariants. We remove the stable vertex on both sides to include ordinary cycles of nonzero volume.

## 1. The parameter tower and the local cycle

Use the tower of copies $S_m$ of $S$ mapping to $S$ by $[m]$, with $S_{mr}\to S_m$ given by $[r]$. Put $L=\varinjlim k(S_m)$. At a regular parameter $s_0$ choose compatible lifts $s_m$ in this tower. They exist by divisibility, for example along the factorial subsequence. Use the filtered unions
$$
 O=\varinjlim\mathcal O_{S_m,s_m},
 \qquad V=\varinjlim\mathcal O_{X\times S_m,\eta_X\times s_m}.
$$
The transition maps are étale. Uniformizers stay uniformizers, so these are discrete valuation rings with a common uniformizer from the first level. Their fraction fields are $L,H=L(X)$ and their residue fields are $k,F$. All finite bundles, matrices and identifications used below can equally be taken at finite levels.

By properness and the description of maps between elliptic curves,
$$
 \Gamma=X(O)=X(L)=T\oplus(\operatorname{End}(X)\otimes\mathbb Q).
$$
Indeed a rational point at level $m$ is a morphism $S_m\to X$, the sum of its value at the origin and a group homomorphism. Indeed after subtracting the constant, the difference $f(x+y)-f(x)-f(y)$ pulls the invariant differential back to zero, since every regular differential on $S_m$ is invariant. In characteristic zero this difference is constant and it vanishes at the origin. Transition multiplies that homomorphism by $r$. In particular $\Gamma$ is divisible. Evaluation at the chosen lifts is a surjection $\Gamma\to T$ split by constants. The generic group and field are independent of these lifts.

Use the restricted framed complexes $Y,Z$ of [VARIATION §2](VARIATION.md#2-a-comparison-for-families-over-a-local-ring) over $O$ and over the two field bases $L,k$. The restrictions use rational marks over fields. On each complex translations act by inverse pullback, including on the framing ring. For the special complex use $T$ via evaluation, and for the other two use $\Gamma$. Changes of frame and translations thus act by a semidirect product.

**The local cycle.** The substituted sum lies in $J$ for the group of sections. Group maps commute with the projections, and a shift multiplies all projected terms by a common unit. The four-term sum satisfies the leading boundary equation in translation coinvariants. Indeed [DEFECT (6)](DEFECT.md#4-scalar-equations-and-a-family-of-odd-cycles) holds by the two root reflections. The remaining rows are given by the exterior products
$$
 ([a]-[-a])\wedge([b]-[-b])\wedge([c]-[-c])
$$
modulo simultaneous translation, as in [SUMS §1](SUMS.md#1-the-remaining-linear-map). Translating each expanded ordered triple to put its third entry at zero gives exactly the four projections and their simultaneous negatives.

The same cancellations hold over $O$. The individual faces and changes of roots are the ones checked in [VARIATION §3](VARIATION.md#3-affine-variation). Any translation used above is a section and transports all the marked data. For the lower differential $R$ of [DEFECT §3](DEFECT.md#3-quadruple-normal-form), use a cone prepending $t+d$ to a list with defect-one label $t$. Choose a constant $d$ avoiding zero and the finitely many forbidden differences on the special fibre. This prescription commutes with every translation. The lower chain to be coned is an ordinary simplex cycle after translating its label $t$ to zero. This follows by $d_{\mathcal C}^2=0$ on the geometric generic fibre and uniqueness of the defect-one label with two marks. The resulting section identities hold over $O$ by separatedness, and the degree-one extensions are unique up to units as in VARIATION. Thus the corrected chain is closed here too. Two choices give the same generic class by the boundary of the iterated cone. This gives a single generic cycle class independent of $s_0$. In the full special-fibre complex the correction also agrees in homology with coning at $t$ itself as in [VOLUME §2](VOLUME.md#2-quadruples-in-the-quotient). Their difference is an equivariant defect-one cycle and bounds by the simplex cone after translating each label to zero.

## 2. A comparison retaining the translation action

Use $(A,B)=(O,V),(L,H),(k,F)$ and let $\Delta$ be $\Gamma,\Gamma,T$ respectively. Put $G=\mathrm{PGL}_2(B)$, $G_0=\mathrm{PGL}_2(A)$ and $P(B)=B^\times\rtimes C_2$ with inversion, and similarly for $P(A)$. Write $B_{\rm cl}J$ for the classifying space of a group $J$ and $\mathcal P(B)=C_*(B_{\rm cl}P(B))$. Use rational chains, or equivalently rational spectra. Write $C_*^G$ for derived frame coinvariants and $U$ for the subcomplex of simple vertices of $Y$.

The augmentation $C_*^G(U)\to\mathbb Q$ is a quasi-isomorphism. There is a single frame orbit, with rationally acyclic stabilizer by [VARIATION §2](VARIATION.md#2-a-comparison-for-families-over-a-local-ring). For the orbit assertion, geometrically simple unmarked bundles have odd degree and are stable by the elliptic bundle argument of [TREES §5](TREES.md#5-a-single-bundle-in-genus-one). In even degree the semistable possibilities there have nonscalar endomorphisms. Normalize to determinant $\mathcal O_X(0)$ by line twist, using divisibility of $X(A)$. Over $O$ the generic line twist extends and the only vertical prime divisor is principal. A stable degree-one bundle has a unique section up to scalar, nowhere vanishing, with nonsplit extension by the determinant. Over $O$ cohomology and base change lift a generator and the extension class is a generator of a free module of rank one. This proves uniqueness. Odd multiplication pullback on $X$ preserves this orbit by [COINVARIANTS §5](COINVARIANTS.md#5-the-edge-and-the-extra-vertex-term), applied on geometric fibres.

The derived frame coinvariants of $(Y,Z\cup U)$ map by quasi-isomorphism to ordinary frame coinvariants by the simple stabilizer calculation. All remaining cells have nonempty mark sets, so their translation stabilizers are finite. A translation preserving a finite nonempty list as a set acts faithfully on it. Consequently taking derived translation coinvariants of these complexes computes the ordinary double coinvariants, by the induced-module calculation in each cellular degree. Removing the vertices has no effect on ordinary fourth homology.

Here is the target of the comparison. Use the full connective rational $K$-theory spectrum. Define
$$
 \begin{aligned}
 D_K&=\mathcal P(B)\amalg^h_{\mathcal P(A)} K(A),\\
 R&=\operatorname{cofib}(D_K\longrightarrow K(B)),\\
 R^+&=\operatorname{cofib}(C_*^G(U)\longrightarrow R).
 \end{aligned}                                                     \tag{1}
$$
The maps from projective group classifying spaces to $K$ use the representation on traceless two-by-two matrices by conjugation. In particular use this representation on both monomial groups. The vertex map forgets the vertex, then goes through $C_*(B_{\rm cl}G)\to K(B)\to R$.

There is a natural map
$$
 C_*^G(Y,Z\cup U)\longrightarrow R^+
$$
in the derived category with translation action. In the split homotopy pushout of [VARIATION §2](VARIATION.md#2-a-comparison-for-families-over-a-local-ring) use the actual apartment of split summands on the coordinate axes. It is translation invariant. Augmenting its chains and using the adjoint representation on the constant group maps the split part to $D_K$. Forgetting the arbitrary cell maps the ambient part through $C_*(B_{\rm cl}G)$ to $K(B)$. This gives the map to $R$ on the relative complex before removing $U$, and taking the vertex cofiber gives the assertion.

For precision one may take functorial bar constructions, use the split homotopy pushout as a common source mapping by quasi-isomorphism to $C_*^G(Z)$, and form the cofibers on these diagrams. The representation map is induced by the inclusion of a free module and its isomorphisms in the category defining $K$, as in [ORBIT §1](ORBIT.md#1-the-cellular-diagram). Use fixed matrix bases and scalar extension on free modules, so the representations commute with ring maps. All these constructions are natural for the changes of rings, the translations with their group maps, and inversion. These are diagrams of equivariant spectra with bar and cone maps, so taking homotopy coinvariants precedes taking homology. We need no splitting of $K$-theory into Adams summands as an equivariant spectrum.

Over $k$ one can also start with the full tree product and all nonsimple cells of [TREES](TREES.md). Use the quasi-isomorphism from the split part to the nonsimple part there. Inclusion of the restricted pair into this full pair commutes with the maps just described. In the full model the comparison commutes with odd multiplication pullback by [COINVARIANTS §1](COINVARIANTS.md#1-the-action-on-derived-coinvariants), including the subdivision maps, the standard apartment and the vertex orbit. We only require pullback on the **target** (1) over $O,L$. On the vertex term pull back the framed unmarked bundle with the induced frame. Its forgetful map commutes with the ring inclusion from multiplication pullback. This avoids any assumption that the restricted marked family complex is preserved by that operation.

## 3. Homology of the target

In this section write $A^\times,B^\times$ for the rationalized groups of units. Put $W=\bigwedge^2 B^\times/\bigwedge^2 A^\times$. The cone sequences give
$$
 \begin{aligned}
 H_0(R)&=H_2(R)=0,\qquad H_1(R)=B^\times/A^\times,\\
 0\longrightarrow K_3(B)/K_3(A)&\longrightarrow H_3(R)
 \longrightarrow \ker\big(W\to K_2(B)/K_2(A)\big)\longrightarrow0,\\
 H_4(R)&=K_4(B)/\big(K_4(A)+\operatorname{im}H_4(P(B))\big).
 \end{aligned}                                                     \tag{2}
$$
Here and below inclusions of $K$-groups denote the images of their natural maps. The map $W\to K_2(B)/K_2(A)$ is onto. Passing to $R^+$ changes only degree one, where $H_1(R^+)$ is an extension of $\mathbb Q$ by $H_1(R)$.

Indeed $K_i(A)\to K_i(B)$ is injective. For a field base, extend a finite witness to an open of $X$ and specialize at a constant point avoiding its complement. For $O$ use also injectivity into its fraction field by [VARIATION §3.2](VARIATION.md#32-residues-at-every-closed-point-and-a-global-lift). The two monomial groups have zero odd homology and even homology given by the corresponding exterior powers. In positive even degree the pushout homology is their larger exterior power plus $K_i(A)$ modulo the common smaller exterior power. In odd degree it is $K_i(A)$, since the maps on exterior powers are injective. In degree zero it maps isomorphically to $K_0(B)$ using the constant $K$-theory summand.

On the projective diagonal the representation is the sum of a trivial line, the ratio and its inverse. The line representation takes an exterior product of units to their $K$-theory product. Indeed on a product of circles representing the units the multiplication of line representations is tensor product. Apply the induced product on the reduced fundamental classes, as in [Weibel IV.1.10](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=7). Thus the degree-two map gives twice the symbol and is onto by [Weibel III, Theorem 5.10.5](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.III.pdf#page=43). The degree-four torus image over a field has Adams weight four. This proves (2) and gives on field fibres the well-defined map
$$
 H_4(R^+)\ \longrightarrow\
 \overline M_A=K_4^{(2)}(B)/\operatorname{im}K_4^{(2)}(A),
 \qquad w\longmapsto\tfrac14\operatorname{pr}_2(w).                   \tag{3}
$$

The factor $1/4$ makes (3) agree on absolute projective group homology with [TRANSGRESSION §3](TRANSGRESSION.md#3-lift-the-configuration-cycle-in-rank-two). Lift rationally through $\mathrm{SL}_2$ as in [VARIATION §3.1](VARIATION.md#31-the-generic-class-and-the-local-lift). There the adjoint plus a trivial line is the tensor square of the standard representation, by self-duality. Apply the diagonal in homology and the tensor product in $K$-theory. The two outer terms in degree four each give twice the ordinary stabilization by the rank. The middle term is a sum of products of two $K_2$ classes and has weight four. Terms with degree one vanish by perfectness. This proves the claimed factor.

## 4. Positive translation homology

Fix an odd $n>1$ and write $P_n$ for pullback by multiplication by $n$ on the geometric curve $X$. It fixes parameter functions. We use the exponents of [COINVARIANTS §§1, 4](COINVARIANTS.md#1-the-action-on-derived-coinvariants). An upper bound $b$ means a finite invariant filtration with scalar factors $n^e$ for integers $e\le b$. These bounds pass to subquotients and extensions. They concern geometric pullback, independently of Adams weights.

Both translation groups are divisible. Take exact coinvariants by the locally finite torsion subgroup, then apply division by $n$ to every entry of the rationalized translation bar complex, using $P_n$ on coefficients. This works since $P_n$ takes translation by $t$ to translation by any $u$ with $nu=t$, and is natural for evaluation $\Gamma\to T$. A coefficient module with trivial translations and exponent $e$ thus contributes exponent $e-p$ in group homology degree $p$.

We prove the bound
$$
 H_p(\Delta,H_j(R^+))\text{ has exponents at most zero}
 \quad (p\ge1,\ 0\le j<4).                                         \tag{4}
$$
In particular this addresses the varying translations on the local ring, whose action on the residue field factors through evaluation.

### 4.1. Curve localization

Let $b=L$ or $k$, with translation group $X(b)$, and $B'=b(X)$. Write $J_i$ for the image of $K_i(X_b)$ in $K_i(B')$. Modulo constants $J_i$ has trivial translations and scalar $n$. Indeed the evaluation argument of [COINVARIANTS §3](COINVARIANTS.md#3-pullback-on-the-field-terms) works over $b$. Evaluate at the generic point, its translates and its multiples after base extension to $B'$. Rank and determinant on the smooth curve and the projection formula give additivity of evaluation minus evaluation at zero.

The group of classes on $X_b$ supported on finite sets of closed points has a translation-stable filtration with trivial actions on its factors and exponents at most two. To see this, generate it by pushforwards from individual closed points by [localization, Weibel V.6.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=47). Over a finite extension $b'/b$ each such contribution can be written as the pushforward from $X_{b'}$ of a product of a constant class in $K_i(b')$ with a rational point class. Take $b'$ equal to the residue field and the diagonal rational point. By [Weibel II.8.2.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.II.pdf#page=76) the point classes belong to the Picard summand of $K_0(X_{b'})$. On this summand the degree-zero subgroup and degree quotient have trivial translations and scalars $n,n^2$ respectively. This follows by adding the preimages of a geometric point in the elliptic group law and using the origin to split degree. Finite pushforward commutes with the flat pullbacks used here. Taking the sum of these filtered sources and its image proves the assertion.

For $i=1,2,3$ use the exact sequence
$$
 0\to J_i\to K_i(B')\to
 D_i=\bigoplus_{y\in X_b^{(1)}}K_{i-1}(\kappa(y))\to L_i\to0,
$$
where $L_i$ is the supported image in $K_{i-1}(X_b)$. For the full group $X(b)$ the middle point module has no positive translation homology, by induction from stabilizers. Each stabilizer is finite since it permutes the finite geometric support faithfully. The two short exact sequences therefore give, for $p>0$,
$$
 H_p(X(b),K_i(B'))\quad\text{of exponents at most }1-p.                \tag{5}
$$
Indeed the bounding terms come from $H_p(X(b),J_i)$ and $H_{p+1}(X(b),L_i)$.

We also need the case $b=k$ acted on by $\Gamma$ via evaluation. The same argument for $J_i,L_i$ applies. For $D_i$ the group splits as $T\oplus N$, with $N$ the kernel of evaluation. Take $T$-homology first. The regular point module gives only the coinvariants $K_{i-1}(k)$ and $P_n$ then acts by $n^2$, by summing all preimages of one point. The further $N$-homology has exponent $2-p$. The splitting by constants commutes with division by $n$ on the rationalized groups, so this gives the bound $2-p$ on $H_p(\Gamma,K_i(F))$ for $p>0$. The same bound holds directly for $i=0$.

For the vertical ring $V$ localization gives
$$
 0\to K_i(V)\to K_i(H)\to K_{i-1}(F)\to0
$$
by the coefficient-field calculation in [VARIATION §3.2](VARIATION.md#32-residues-at-every-closed-point-and-a-global-lift). The sequence is equivariant by flat pullback and the common uniformizer. No equivariant choice of splitting is needed. The terms $H_p(\Gamma,K_i(H))$ and $H_{p+1}(\Gamma,K_{i-1}(F))$ now both have upper bound $1-p$. In all three cases of §2 we conclude
$$
 H_p(\Delta,K_i(B)/K_i(A))\quad\text{has exponents at most }1-p
 \qquad(p>0,\ 1\le i\le3).                                         \tag{6}
$$
Here the constants have trivial action and $P_n$ is identity on their coefficients.

### 4.2. The exterior square

For $b,B'$ as above put $\Delta=X(b)$ and let $\mathcal D$ be the rational divisor module, $\mathcal I$ the principal divisor module and $\mathcal M=\operatorname{Pic}(X_b)_{\mathbb Q}$. We have $\mathcal M=\mathbb Q\oplus\Delta_{\mathbb Q}$ in degree and elliptic sum coordinates. This description uses the rational origin. As in [COINVARIANTS §4](COINVARIANTS.md#4-bounds-for-the-third-row), translation by $t$ sends $(a,v)$ to $(a,v+a\bar t)$ and $P_n$ sends it to $(n^2a,nv)$. This calculation works also at nonrational divisors by the geometric group sum.

The sequence $0\to\mathcal I\to\mathcal D\to\mathcal M\to0$ and its exterior-square resolution give
$$
 H_p(\Delta,\mathcal I)=H_{p+1}(\Delta,\mathcal M),\qquad
 H_p(\Delta,\bigwedge^2\mathcal I)
   =H_{p+2}(\Delta,\operatorname{Sym}^2\mathcal M)\quad(p>0).
$$
Indeed the intermediate terms in the second resolution are $\bigwedge^2\mathcal D$ and $\mathcal D\otimes\mathcal M$. The divisor module is a sum of modules induced from finite stabilizers. The maps of the resolution commute with simultaneous pullback, using sums of preimages on divisors. Tensoring one with any rational translation module is still induced from such a stabilizer, and the exterior square is a direct summand of the tensor square.

For $j>0$ the projection of $H_j(\Delta,\operatorname{Sym}^2\mathcal M)$ to homology of the degree quotient of exponent four is zero. After quotienting by $\operatorname{Sym}^2\Delta_{\mathbb Q}$ the connecting map from this top quotient is twice exterior comultiplication
$$
 \bigwedge^j\Delta_{\mathbb Q}\longrightarrow
 \Delta_{\mathbb Q}\otimes\bigwedge^{j-1}\Delta_{\mathbb Q}.
$$
Indeed translating the square of the degree generator adds twice the translation class times that generator in this quotient. Applying the bar boundary to an alternating lift gives the stated map, injective by wedging back. Thus the bound on $H_{p+2}(\Delta,\operatorname{Sym}^2\mathcal M)$ is $3-(p+2)=1-p$.

Filter $\bigwedge^2(B'^\times)$ by the constants. Its other factors are $b^\times\otimes\mathcal I$ and $\bigwedge^2\mathcal I$. The preceding bounds therefore give exponents at most $1-p$ in positive translation homology. The same holds for $\bigwedge^2 V^\times$, a direct summand in the generic calculation since a uniformizer from $O$ splits the valuation equivariantly. Quotienting by $\bigwedge^2 A^\times$ introduces only a possible term of exponent $1-p$ from degree $p-1$ of the constants. This proves the bound for $H_p(\Delta,W)$.

Now combine (2) and (6). For the kernel on the third row use $H_p(\Delta,W)$ and $H_{p+1}(\Delta,K_2(B)/K_2(A))$. For the extra quotient on the first row the vertex augmentation gives exponent $-p$. This proves (4).

## 5. The projected edge

In the spectral sequence
$$
 E^2_{p,j}=H_p(\Delta,H_j(R^+))
 \ \Longrightarrow\ H_{p+j}((R^+)_{h\Delta})
$$
all the total-degree-four terms with $p>0$ satisfy (4). So do the potential sources of differentials into $(0,4)$, since their bidegrees are $(r,5-r)$ for $r\ge2$. The complexes are connective. Choose a polynomial $Q$ with $Q(n)=1$ annihilating the finitely many indicated terms, for all three bases at once. Finite filtrations allow this by taking the factors $t-n^e$ with sufficiently high multiplicities. Increase the multiplicities to kill the whole quotient of the abutment in degree four by its filtration-zero part.

On field bases the map (3) factors through translation coinvariants and has scalar $n$ on its target. Indeed each weight-two field class is unramified by [VARIATION §3.2](VARIATION.md#32-residues-at-every-closed-point-and-a-global-lift), and §4.1 applies to the global lift modulo constants. On these classes a difference by a constant ordinary $K_4$ class can be projected to weight two by naturality. Inversion acts by minus one by the same evaluation argument. Consequently all incoming differentials are killed by (3), page by page, since their sources have exponents at most zero.

For a total class first apply $Q(P_n)$, then lift its filtration-zero value to $H_4(R^+)_\Delta$ and apply (3). The result over either field is well-defined and independent of $Q$. For the latter assertion compare two polynomials by applying their product. On the filtration-zero part (3) intertwines $P_n$ with $n$. This construction commutes with $P_n$ and inversion.

Over $k$ the resulting map on the full cubical model is precisely $\rho$. On absolute classes it agrees by (3), the comparison in §2 and [TREES §4](TREES.md#4-the-split-calculation). It kills the even part by inversion. On the odd part it kills the other primary summands by [COINVARIANTS §5](COINVARIANTS.md#5-the-edge-and-the-extra-vertex-term), since their exponents are different from one. The restriction to the family model has the same value by the inclusion of pairs in §2.

## 6. Specialization and descent from the tower

Apply §5 over $L$ to the single generic class of §1. Choose a representative $\alpha\in K_4^{(2)}(H)$ of the resulting coset. By continuity this class comes from a finite level $k(S_m)(X)$. One can also descend the Adams projection by projecting an arbitrary representative at that level. By [VARIATION §3.2](VARIATION.md#32-residues-at-every-closed-point-and-a-global-lift) the finite-level class lifts to
$$
 \widetilde\alpha\in K_4((S_m)_F).
$$
This uses all closed points of this smooth curve, including those outside the regular locus. Choose this global lift once.

At each regular $s_0$ use the local cycle with compatible lifts in the tower. Apply the same polynomial to its image in $H_4((R^+)_{h\Gamma})$ over $O$. Its value is in filtration zero. Choose a representative there, first in $H_4(R^+)_\Gamma$ and then by (2) in $K_4(V)$. Divide this last representative by four and call the result $\beta$. The specialized and generic images of the edge representative are legitimate representatives for the two field calculations, by naturality of the bar filtration and the maps of §2. Hence
$$
 \operatorname{pr}_2\beta_\eta-\alpha\in\operatorname{im}K_4^{(2)}(L),
 \qquad
 \operatorname{pr}_2\beta_0=\rho(z(s_0)).
$$
The second equality uses $K_4(k)=0$ by [SWAP §1](SWAP.md#1-two-facts-about-the-coefficients).

For a common uniformizer $\pi$ the specialization $\lambda_\pi=\partial([\pi]\cdot-)$ preserves weights, agrees with restriction on extended classes, and takes the image from $K_4(L)$ through $K_4(k)=0$ by [VARIATION §§3.2–3.3](VARIATION.md#33-evaluation-and-the-group-law). These properties pass through the tower by flat localization with ramification index one. Thus
$$
 \rho(z(s_0))=\lambda_\pi(\alpha)=\widetilde\alpha|_{s_m}.
$$
This comparison uses an arbitrary local lift $\beta$ for each parameter and a single global lift on the parameter curve. It needs no compatibility of the local representatives away from that parameter.

Finally the evaluations on $S_m(k)$ are a constant plus an additive map by the projection formula and the degree-zero divisor class calculation in [VARIATION §3.3](VARIATION.md#33-evaluation-and-the-group-law). Project them to weight two if necessary. The additive part kills the finite kernel of $[m]$ and so descends along $[m]$ to $S(k)$. This proves the affine variation lemma.

**Scope.** The comparison treats the indicated centered triples and their equivariant defect-one corrections. It supplies no reduction of arbitrary cross-pencil relations to such chains.
