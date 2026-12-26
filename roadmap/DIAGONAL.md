# The generic point, the diagonal and Frobenius

26 December 2026 · Research proof for review · [Field target](../target.md) · [Products of curves](FROBENIUS-PRODUCTS.md)

Use rational coefficients throughout. Put $H^i_q(F)=K_{2q-i}^{(q)}(F)$, with $i\le0$ and $q\ge2$.

- **Over any base field**, weight two descends unchanged through the function field of a smooth projective geometrically integral variety whose geometric generic point is rationally equivalent to a constant point with rational coefficients. This includes rationally chain connected varieties.
- **Over a finite field**, a first failure in transcendence degree forces a restriction on every rational relation among Frobenius images of the generic point in the Chow group of zero-cycles. A sufficient test for the full conjecture in this characteristic uses just these relations, including on smooth projective alterations of finite covers.
- **For surfaces over finite fields**, one explicit homologically trivial correspondence suffices to test all weights and nonpositive degrees. If even one positive composition power is supported over proper subvarieties as in §4, all these groups vanish on the function field. This holds in particular for surfaces with finite-dimensional Chow motive in the sense of Kimura. Proving the support condition for arbitrary surfaces remains open.

## 1. Lifting a field class

Let $X/L$ be smooth, projective and geometrically integral of dimension $d>0$, with $F=L(X)$. Write $n=2q-i$. The restriction
$$
                      K_n^{(q)}(X)\longrightarrow H^i_q(F)         \tag{1}
$$
is an isomorphism whenever, for every point $x$ of codimension $s>0$ with $s<q$,
$$
             H^{i-2s}_{q-s}(\kappa(x))=
             H^{i+1-2s}_{q-s}(\kappa(x))=0.                       \tag{2}
$$

Indeed the rational Adams decomposition and coniveau spectral sequence in [Geisser, §3.1, pp. 115–116](https://www2.rikkyo.ac.jp/web/geisser/Tate_KtheoryJournal.pdf#page=7) give
$$
 E_1^{s,t}=\bigoplus_{x\in X^{(s)}}K_{-s-t}^{(q-s)}(\kappa(x))
        \ \Longrightarrow\ K_{-s-t}^{(q)}(X).
$$
The terms in positive columns on total $K$-degree $n$ are covered by the first vanishing. Differentials out of $(0,-n)$ land in $(s,-n-s+1)$, on total $K$-degree $n-1$, covered by the second. For $s\ge q$ the weights are nonpositive and both $K$-degrees positive, so use [the field weight range, Weibel IV, proof of Theorem 5.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=51). There are no incoming differentials at column zero. The filtration is finite and its edge map is the restriction in (1).

In particular (2) holds in the following cases.

1. For $q=2$ only weight one occurs and its indicated degrees are negative. Use [weight one](TRANSLATE-BOUND.md#2-local-and-curve-facts). This works over every base field. For $q=3$ an unramified class always lifts, since only the first differential out of the generic term can be nonzero.
2. Suppose $L$ is algebraic over the prime field and $d$ is the least transcendence degree of a failure in this characteristic, minimizing over all positive weights and nonpositive degrees together. The residue fields have strictly lower transcendence degree. This works over infinite algebraic extensions by continuity. It works also for minimal transcendence degree among strictly negative failures alone, since both exponents in (2) are strictly negative.
3. For $L$ algebraic over a finite field and $d\le2$, all the residue fields have transcendence degree at most one. Use the [one-curve result](FROBENIUS-PRODUCTS.md) to obtain (2) in all the indicated weights and degrees.

## 2. What the generic point detects

Assume $\alpha\in H^i_q(F)$ has a lift $\beta$ in (1). Let $\Omega$ be an algebraic closure of $F$. The generic point gives an $\Omega$-point $\eta$ of $X$. Evaluation of $\beta$ defines a homomorphism
$$
                 CH_0(X_\Omega)_{\mathbb Q}\longrightarrow H^i_q(\Omega).
                                                                    \tag{3}
$$
Indeed send a point to its skyscraper class in $K_0(X_\Omega)$, multiply by $\beta_\Omega$ and push to $\Omega$. This gives the point evaluation by the projection formula. A principal divisor on a curve gives zero by rank and determinant on the normalization followed by proper pushforward. See [the zero-cycle argument](TRANSLATE-BOUND.md#3-evaluation-on-the-jacobian-and-a-product-bound). Each point value has weight $q$ by pullback. The image of $[\eta]$ is the restriction of $\alpha$, which detects $\alpha$ by [rational restriction injectivity](SWAP.md#1-two-facts-about-the-coefficients).

**Descent to the base.** Suppose $[\eta]$ equals the base change of a rational zero-cycle of degree one on $X$ in $CH_0(X_\Omega)_{\mathbb Q}$. Then $\alpha$ comes from $H^i_q(L)$. Indeed for each closed point $P$ of the cycle transfer the value of $\beta$ from $\kappa(P)$ to $L$ and take the indicated rational combination. After extension to $\Omega$ this is exactly (3) on the base-changed cycle. For inseparable points this follows by filtering $\kappa(P)\otimes_L\Omega$ with residue-field quotients at its local factors, giving their lengths by additivity. The result has weight $q$ by naturality of restriction and injectivity, and its image in $F$ equals $\alpha$ by the same injectivity.

Thus in weight two
$$
                         H^i_2(L)\simeq H^i_2(L(X))               \tag{4}
$$
whenever the stated zero-cycle condition holds. For instance it holds if $\deg:CH_0(X_\Omega)_{\mathbb Q}\to\mathbb Q$ is an isomorphism, using a closed point of $X$ divided by its degree. It suffices that any two geometric points over $\Omega$ can be joined by a chain of rational curves, since two points on a projective line are rationally equivalent. The same proof applies to a smooth projective generic fibre over the function field of an arbitrary base. Equation (4) can be iterated.

**Support in smaller dimension.** Suppose all the groups $H^i_q(\kappa(x))$ vanish at nongeneric points of $X$. In particular this holds in case 2 of §1 for a first failure among all nonpositive degrees, and in case 3. Every geometric point projecting to a nongeneric point of $X$ then has value zero in (3). It follows that $\alpha=0$ if $[\eta]$ is a rational combination of such points in $CH_0(X_\Omega)_{\mathbb Q}$.

For example, a decomposition of a nonzero multiple of the diagonal into cycles supported on $D\times X$ and $X\times Z$, with $D,Z$ proper closed subsets of $X$, suffices. Restriction over the generic point of the first factor kills the first support and leaves only points over $Z$. This argument concerns the geometric generic point. Knowing $CH_0$ just over the algebraic closure of the constant field does not give the required relation.

## 3. A sufficient condition in one characteristic

Now take $L=\mathbb F_r$ of characteristic $p$, and write $\pi:X\to X$ for $r$-power Frobenius. Form the rational vector space
$$
 D_X=CH_0(X_\Omega)_{\mathbb Q}\big/
     \left\langle [P]\ :\ P\text{ projects to a nongeneric point of }X\right\rangle .
$$
For $Q(T)=\sum_j a_jT^j$ set
$$
                    v_X(Q)=\sum_j a_j[\pi^j\eta]\quad\text{in }D_X.
$$
Here $\pi$ acts on the variety defined over $\mathbb F_r$, leaving the scalar field of the base change fixed.

**Necessary condition for a first failure.** If $\alpha\ne0$ as in §2 and the smaller-dimensional groups vanish, then
$$
                       v_X(Q)=0\quad\Longrightarrow\quad Q(r^q)=0.
                                                                    \tag{5}
$$
Indeed $\pi^j\eta$ is generic with field map given by $r^j$-power followed by the chosen inclusion into $\Omega$. The $p$-power field map acts by $\psi^p$ by [Weibel IV, Corollary 5.5.2](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=50). Thus (3) sends $v_X(Q)$ to $Q(r^q)\alpha_\Omega$. This computation also covers case 3 of §1, without assuming a first failure.

Consequently it would suffice to find, for every such $X$ over every finite field of characteristic $p$ and each $q\ge2$, **one** polynomial $Q$ with $v_X(Q)=0$ and $Q(r^q)\ne0$. Indeed a counterexample gives one of minimal transcendence degree by continuity. This degree is positive by finite-field vanishing. Take a projective integral model of the finitely generated field. [De Jong, Theorem 4.1 and Remark 4.2](https://mahalex.net/teaching/seminars/gabber/de%20Jong%20Smoothness%2C%20semi-stability%20and%20alterations.pdf#page=17) give a projective smooth alteration, geometrically integral after using its finite field of constants. The field inclusion preserves the nonzero class and its weight, and the transcendence degree is unchanged. Case 2 of §1 and (5) now apply. The test allows a different alteration for each model. Checking a relation on the base of a finite cover alone gives no relation on the cover.

## 4. An explicit correspondence when the weight is at least the dimension

Let $X$ be as in §3. For $\ell\ne p$ put
$$
 P(T)=\prod_{j=0}^{2d-1}
       \det\left(T-\pi^*\mid H^j_{\rm et}(X_{\overline{\mathbb F}_r},\mathbb Q_\ell)\right).
$$
Write $\Gamma$ for the graph with first projection the identity and second projection $\pi$. Use composition of correspondences for multiplication, the diagonal for the unit, and the action on cohomology that pulls back along the second factor and pushes along the first. Choose a degree-one rational zero-cycle $o$ on $X$. Form
$$
                    W=P(\Gamma)-P(r^d)(o\times X)
                         \quad\text{in } CH^d(X\times X)_{\mathbb Q}. \tag{6}
$$

By [Deligne, La conjecture de Weil I, Theorem 1.6](https://numdam.org/item/10.1007/BF02684373.pdf#page=5), $P$ is integral and the roots from degree $j$ have complex modulus $r^{j/2}$. In particular $P(r^q)\ne0$ for every $q\ge d$. The polynomial kills cohomology below degree $2d$ by Cayley–Hamilton. On top degree Frobenius acts by $r^d$, and $o\times X$ projects onto precisely that degree. Therefore $W$ has zero cohomology class by the Künneth formula and Poincaré duality.

The cycle $o\times X$ is idempotent and commutes with $\Gamma$ up to rational equivalence, with either product equal to $r^d(o\times X)$. Indeed the two products use pushforward of $[X]$ by $\pi$ and flat pullback of $o$ by $\pi$, respectively. Frobenius is finite flat of degree $r^d$ on the smooth variety, as seen in étale coordinates. Each closed point has a unique preimage with the same residue field under $r$-power, so the length in its pullback is $r^d$. Thus for every $m\ge1$,
$$
                W^{\circ m}=P(\Gamma)^m-P(r^d)^m(o\times X).
$$
Restrict to the generic point of the first factor and extend to $\Omega$. The second term disappears and the image in $D_X$ is $v_X(P^m)$.

In the setting of (5), **if $q\ge d$ then every positive power of $W$ survives in $D_X$**. In particular no power can be rationally equivalent to cycles supported over proper subsets on the two sides as in §2. This would give a homologically trivial correspondence that is not nilpotent. One needs just a single power with zero image in $D_X$ to exclude this possibility. Nilpotence of numerically trivial correspondences is sufficient, for instance for a finite-dimensional Chow motive by [Kahn–Sujatha, Proposition 3.3.2(a)](https://webusers.imj-prg.fr/~bruno.kahn/preprints/birat-pure-s.pdf#page=26).

For a smooth projective geometrically integral **surface** over a finite field, §1 and the vanishing for the fields at all nongeneric points are unconditional. Every $q\ge2$ satisfies $q\ge d$. Hence the same $W$ works simultaneously for every weight and nonpositive degree, with weight one known separately. This isolates a single sufficient condition on each surface without requiring the Tate conjecture for its divisors.

**Limit.** Homological triviality on its own does not prove the required zero-cycle relation. In dimension $d>q$ even the nonvanishing of $P(r^q)$ can fail, as the omitted top degree is then above degree $2q$. The general test in §3 is still open.

## 5. Restriction to abelian geometric fundamental group

There is a further reduction which works in all characteristics. Let $k$ be the algebraic closure of a prime field. Suppose $X/k$ is smooth projective integral of dimension $d\ge2$ and $\alpha\ne0$ in $H^i_q(k(X))$ has a lift $\beta$ as in §1. Then there is a smooth projective integral $Z/k$ of the **same dimension**, with ample canonical bundle, such that
$$
     \pi_1^{\rm et}(Z)\simeq\pi_1^{\rm et}(X)^{\rm ab},
     \qquad H^i_q(k(Z))\ne0.                                      \tag{7}
$$
In particular this applies to any weight-two failure and to any first failure in transcendence degree at least two. If the abelianization is finite we can take a connected finite étale cover of $Z$ and retain nonvanishing by restriction injectivity, reaching a simply connected model.

### 5.1. The symmetric square and a section

Let $B$ be the blowup of $X\times X$ along the diagonal, $E$ its exceptional divisor and $p_1,p_2$ its maps to $X$. Write $\tau$ for the involution exchanging the two factors, $Y=B/\langle\tau\rangle$ and $\nu:B\to Y$ for the quotient map. The quotient exists by taking invariants on invariant affine neighborhoods, available since $B$ is projective. The map $\nu$ is finite, and $Y$ is proper.

Here are local details, in particular in characteristic two. Off $E$ the action is free. At a closed point of $E$ take the same local parameters $x_i,y_i$ on the two copies of $X$ at the point under it. After reordering, the completed blowup chart has coordinates $x_1,\ldots,x_d$, $u=y_1-x_1$ and the ratios $t_i=(y_i-x_i)/u$ for $2\le i\le d$, centered at their specified values. The $t_i$ and $x_i-t_i x_1$ for $i\ge2$ are invariant. With these held fixed the remaining coordinates are $x_1,y_1$, interchanged. The invariant power series ring has remaining parameters $x_1+y_1,x_1y_1$. Indeed the full ring is free of rank two over this power series ring with basis $1,x_1$, by the monic quadratic equation, and invariance forces the second coefficient to vanish. Taking invariants commutes with the flat completion at the quotient point since it is a kernel, and the orbit here is a singleton. This proves smoothness of $Y$ and finite flatness of $\nu$.

Choose a very ample divisor $H$ on $X$. For $m$ sufficiently large the line bundle
$$
        M=\mathcal O_B\big(m(p_1^*H+p_2^*H)-E\big)
$$
is ample by relative ampleness of $-E$ for the blowup. The norm of $M$ on $Y$ pulls back to $M\otimes\tau^*M=M^{\otimes 2}$. Indeed one can trivialize $M$ over inverse images of open neighborhoods on $Y$ by first trivializing over each finite semilocal fibre neighborhood. For transition units $v$ take $v\tau(v)$, which descends by invariance. The norm is ample by finite surjective pullback. Take a sufficiently high power $D$ of the norm, written as a divisor, so that $D$ is very ample and $K_Y+dD$ ample. Then
$$
           \nu^*D\ \sim\ a(p_1^*H+p_2^*H)-bE,\qquad
           a=mb,\qquad b>0.
$$
Take $m$ large enough also that $a^d\deg(H^d)>2b^d$.

The induced map $Y\to\operatorname{Sym}^2 X$ is proper birational. Thus [Biswas–Hogadi, Theorems 1.1 and 1.2](https://arxiv.org/pdf/1311.6086#page=1) identify $\pi_1^{\rm et}(Y)$ with $\pi_1^{\rm et}(X)^{\rm ab}$. Intersect $d$ general members of $|D|$ to obtain $Z$. By [Bertini](https://stacks.math.columbia.edu/tag/0FD6) and [Grothendieck–Lefschetz, SGA 2, XII, Corollary 3.5](https://arxiv.org/pdf/math/0511279#page=128), the intermediate intersections and $Z$ are smooth and connected with the same fundamental group as $Y$. The final cut is in dimension $d+1\ge3$. The canonical bundle of $Z$ is ample by adjunction. We can and do choose $Z$ meeting $\nu(E)$ in dimension at most $d-1$.

### 5.2. Computing the value on the section

A generic point of $Z$ parametrizes an unordered pair of distinct points of $X$. The sum of the two evaluations of $\beta$ gives a class $\gamma\in H^i_q(k(Z))$. Indeed the pair splits over a separable extension of degree at most two and the sum descends by [rational Galois descent](PRIMITIVE-LAWS.md#2-finite-galois-supports). Equivalently take $\nu_*p_1^*\beta$ and restrict to the generic point of $Z$. Only the value over the free locus is needed.

Put $F=k(X)$ and let $x$ be its generic point on $X$. The fibre over $x$ of $p_1$ is the blowup of $X_F$ at $x$. Intersect it with $\nu^{-1}Z$. This is a finite scheme, possibly with multiplicities. Indeed the preimage of $Z$ has dimension $d$ by finite flatness, and its intersection with $E$ has dimension at most $d-1$. Thus over $x$ the intersection is at most zero-dimensional, disjoint from $E$. Each component there lies over the generic point of $Z$ since its closure has dimension $d$ and $\nu$ is finite.

The pushforward by $p_2$ of the resulting zero-cycle on the blowup has class
$$
                   a^d H_F^d-b^d[x]\quad\text{in }CH_0(X_F)_{\mathbb Q}.
                                                                    \tag{8}
$$
In fact the intersection is proper, with lengths given by the intersection product since the fibre is smooth and the equations form a system of parameters wherever they meet. Its class is the $d$th power of $aH_F-bE_x$ with $H_F$ pulled back to the blowup. Mixed terms vanish since the pullback of $H_F$ is trivial on the exceptional divisor. The top exceptional power pushes to $(-1)^{d-1}[x]$ by its normal line bundle $\mathcal O(-1)$. In particular the length is $a^d\deg(H^d)-b^d>0$.

Extend (8) to $\Omega=\overline F$ and sum the two evaluations at each ordered pair $(x,y)$ with its intersection multiplicity. The first coordinates contribute the length times $\alpha_\Omega$. The second coordinates contribute $-b^d\alpha_\Omega$ by (3) and (8), since $H^i_q(k)=0$ by [vanishing over algebraic constants](TRANSLATE-BOUND.md#2-local-and-curve-facts). The sum is therefore
$$
                    \big(a^d\deg(H^d)-2b^d\big)\alpha_\Omega\ne0.
$$
Each summand before collecting is the restriction of $\gamma$ along an embedding of $k(Z)$ into $\Omega$. This proves (7).

In fact when (1) is an isomorphism the construction gives a **split injection** from $H^i_q(k(X))$ to $H^i_q(k(Z))$. The inverse on the image extends to a map on the whole target. Restrict a class over $k(Z)$ to the residue fields of the finite intersection over $x$, transfer to $F$ with their local lengths as coefficients, and divide by $a^d\deg(H^d)-2b^d$. After extending to $\Omega$ this is the same sum over geometric points with lengths as above, so it preserves weight by restriction injectivity. The variety $Z$ is independent of the class. In weight two the same $Z$ works for every nonpositive degree.

**Consequence for §3.** In positive characteristic dimension one is known by the curve calculation. A first failure would therefore yield a model as in (7) by passing to algebraically closed constants after alteration. The variety, its ample canonical bundle and the nonzero generic class descend to a finite field after enlarging the constants, by finite presentation and continuity. Weight can be checked after restriction. Thus the sufficient test in §3 can be restricted to smooth projective geometrically integral varieties with ample canonical bundle and **abelian geometric étale fundamental group**. The argument does not force that group to be finite.

## 6. Simply connected models in positive characteristic

Here is a further reduction over $k=\overline{\mathbb F}_p$. In the setting of §3, **one may restrict the test there to geometrically simply connected models with ample canonical bundle**. The dimension is unchanged. The proof uses a large product with fixed Albanese sum, followed by the construction of §5. We give details since controlling the fundamental group alone would not ensure that the generic class survives.

Let $X/k$ be a smooth projective model of a first failure $\alpha$, with lift $\beta$ as in §1. Write $a:X\to A$ for its Albanese map based at $o_0\in X(k)$, $g=\dim A$. For smooth projective varieties over $k$ the map from the abelianized étale fundamental group to that of the Albanese is surjective with finite kernel. In particular $a^*$ is an isomorphism on $H^1$ with rational $\ell$-adic coefficients. See [Esnault–Srinivas–Stix, §3.2 and references there](https://www.math.uni-frankfurt.de/~stix/research/preprints/ESNAULT-SRINIVAS-STIX-pi1obstruction20220821.pdf#page=10). Thus it suffices to produce a smooth projective $d$-fold carrying a failure with $H^1=0$. Its Albanese then vanishes, and §5 followed by a finite étale cover finishes the reduction. Assume $g>0$ and recall $d\ge2$.

### 6.1. Low cohomology on the fibre

Choose a large prime $n\ne p$ with $n>2g+1$. Here $n$ counts factors. Form
$$
             f_n:X^n\longrightarrow A,\qquad
             (x_j)\longmapsto\sum_j a(x_j).
$$
The map is dominant since $a(X)$ generates $A$ and contains zero. The dimensions of successive sum images increase until they reach $g$, since equality forces stability under $a(X)$. Write $G_n$ for the cyclic group rotating the factors. For $t$ in a dense open of $A$ the geometric fibre $V=f_n^{-1}(t)$ satisfies
$$
                         H^0(V)=\overline{\mathbb Q}_\ell,\qquad
                         H^1(V)^{G_n}=0.                           \tag{9}
$$
Cohomology in this subsection is geometric étale cohomology with $\overline{\mathbb Q}_\ell$ coefficients, $\ell\ne p$.

To prove (9), descend the varieties and maps to a finite field and put $K=Rf_{n*}\overline{\mathbb Q}_\ell$. Use the [finite-field decomposition and purity theorems, BBD 5.3.8 and 5.4.5](https://math.commelin.net/files/decomposition.pdf#page=1). Since the source is smooth and the map projective, geometrically $K$ splits into its shifted perverse cohomology sheaves, which are semisimple. The same holds for the invariant direct summand, by the averaging projector. Equivalently, the perverse spectral sequence degenerates and one can take invariants on its graded pieces.

For **every** finite extension of the field of definition and every nontrivial character of the finite group of points of $A$ over it, take the rank-one local system $\mathcal L$ from the Lang isogeny $\operatorname{Fr}-1$ of $A$. Its geometric monodromy is nontrivial since that finite étale cover is connected. Its trace function is the character or its inverse, by the translation action on a fibre of the Lang map. It is multiplicative by addition of lifts under the isogeny. By the Albanese fundamental group statement, $a^*\mathcal L$ remains geometrically nontrivial. Thus
$$
         H^j(A,K\otimes\mathcal L)
          = H^j\left(X^n,(a^*\mathcal L)^{\boxtimes n}\right)=0
                                       \qquad(j<n)
$$
by projection formula and Künneth, as the individual $H^0$ vanish.

For $i=0,1$ put $\mathcal P_i={}^{p}H^{g+i}(K)$, where the superscript denotes perverse cohomology. The entire hypercohomology of $\mathcal P_i\otimes\mathcal L$ vanishes. Indeed its possible degrees lie in $[-g,g]$ by the perverse support bounds and duality, so its contribution after shifting lies in $[i,2g+i]$, below $n$. Geometric splitting suffices for this assertion.

By the trace formula and finite Fourier inversion the alternating trace function of $\mathcal P_i$ on the finite group of points of $A$ is constant over each finite extension. On a common dense open these sheaves are $(R^i f_{n*}\overline{\mathbb Q}_\ell)[g]$ with lisse coefficients. Enlarge the finite field so the open has a rational point. On every further finite extension the trace there equals the trace at every other point of the open over that extension, with the same shift sign. By Chebotarev density and Brauer–Nesbitt the arithmetic semisimplification of each lisse sheaf agrees with the constant geometric sheaf having the Frobenius action at the chosen point. Geometric semisimplicity now gives **trivial geometric monodromy** for each of the two lisse sheaves.

Consequently the full-support constituents of $\mathcal P_i$ over $k$ are copies of the constant perverse sheaf on $A$, with multiplicity the rank of the indicated lisse sheaf. This uses intermediate extension from the open. For $i=0$ the rank is one since the map is dominant and the total $H^0(X^n)$ has dimension one. In degree one this constant summand already contributes $H^1(A)$ to the invariants. By Künneth the invariants of $H^1(X^n)$ are the diagonal copy of $H^1(X)$, of the same dimension. There is no room for any invariant full-support summand for $i=1$, each of which would also contribute $H^0(A)$ in degree one. Proper base change proves (9).

### 6.2. A smooth section with finite abelianization

For all sufficiently large $n$ and general $t$ the fibre $V$ is a projective local complete intersection of pure dimension $nd-g$ by generic flatness and smoothness of the base. Its singular set has dimension at most $n(d-1)+g-1$. Indeed the pullback of invariant differentials on $A$ is injective by [Igusa's lemma, Lemma 1.3](https://www.numdam.org/item/CM_1987__64_2_191_0.pdf#page=6). At a critical point some nonzero invariant form pulls back to zero at all $n$ coordinates. For a fixed form each coordinate belongs to a proper closed subset, and the space of choices of a form up to scale has dimension $g-1$. The nonfree locus for $G_n$ has dimension at most $d$, since $n$ is prime and only the small diagonal can occur.

Let $H$ be very ample on $X$. Choose a very ample bundle on $X^n/G_n$ whose pullback has class $s\sum_j H_j$, where $H_j$ denotes $H$ in slot $j$ and $s>0$. Such a multiple exists by tensoring translates of the external product and descending the products of transition functions as in §5. Restrict its system to the fibre and cut by
$$
                        N=d(n-1)-g
$$
general hyperplanes. Both bad loci just bounded have dimension strictly less than $N$ for sufficiently large $n$. Hence the ordered section $T$ avoids both. It is smooth of dimension $d$ by Bertini on the free smooth locus of the quotient and étale pullback. Each intermediate cut is a local complete intersection by proper intersection with the base-point-free ample system. By the same [SGA 2, XII, Corollary 3.5](https://arxiv.org/pdf/math/0511279#page=128), connectedness and the fundamental group are preserved at every cut. The hypotheses here use depth at least three before each cut and purity of local complete intersections at closed points away from the hyperplane. Therefore $T$ is connected, and $H^1(T)=H^1(V)$ equivariantly. The smooth projective quotient $Z_n=T/G_n$ has $H^1(Z_n)=0$ by (9) and finite étale descent.

### 6.3. The generic class survives for at least one section

Take $g+1$ distinct sufficiently large primes $n$ and choose **one common** $t\in A(k)$ in the intersection of the preceding dense opens. Require also that the sum of $n-1$ factors has expected fibre dimension over $t-a(x)$ for the generic point $x$ of $X$. This is an open general choice for each $n$, since translation sweeps out $A$. For example one can require $t$ itself to be in the flat locus on the base, then use $a(o_0)=0$ and openness. Choose sections as above for these finitely many $n$.

On $T$ sum the pullbacks of $\beta$ along all $n$ coordinates. At the generic point this is invariant and thus descends to a class on $k(Z_n)$ by rational Galois descent. We show that these descended classes cannot all vanish.

Fix $x$ as above and work over $\Omega=\overline{k(X)}$. Over the first coordinate $x$ the remaining $n-1$ factors are constrained by their sum being $u=t-a(x)$. The pullback of the point class $[u]$ under that sum is the fibre cycle, by the expected dimension. Its intersection with $N$ hyperplanes has positive degree by ampleness. In particular $T$ dominates the first factor, and this zero-cycle is the finite generic fibre of $T\to X$ with lengths. If the class on $k(Z_n)$ vanishes, the sum of the $n$ evaluations over this cycle with multiplicities is zero. Indeed each point maps to the generic point of $T$ before scalar extension.

Compute this sum by intersection theory on the $n-1$ factors. The cycle class there is
$$
         f_{n-1}^*[u]\cdot s^N\bigg(\sum_{j=2}^n H_j\bigg)^N .
$$
Pair each coordinate with (3), taking the constant first coordinate to contribute the degree times $\alpha_\Omega$. This depends only on the cycle class, by proper pushforward to the indicated factor. Set $h=\deg(H^d)/d!$. Divide the sum by $s^N N! h^{n-1}$. On expansion the divisor powers in each slot take the form
$$
             C_e=\frac{H^{d-e}}{(d-e)!\,h},\qquad 0\le e\le d,
             \qquad\sum_{j=2}^n e_j=g.                             \tag{10}
$$
Here $C_0=[o_0]$ in rational Chow. Indeed two closed points on $X/k$ lie on a connected chain of projective curves, for example by ample sections through the points. On each normalized curve degree-zero classes over $k$ are torsion since Jacobian points are defined over finite fields. Thus every rational zero-cycle of degree one on $X$ is equivalent to $[o_0]$.

With this replacement a slot of index zero disappears from the sum constraint because $a(o_0)=0$. More precisely intersecting with the inclusion of that point pulls back $f^*[u]$ to the corresponding shorter sum by functoriality of Chow cohomology. The point $u$ is fixed independently of $n$.

- **First coordinate.** For $l$ positive indices, the coefficient after summing over their positions is $\binom{n-1}{l}$ times a number independent of $n$, obtained by summing over ordered positive indices of sum $g$. Here $l\le g$. For $l=g$ all indices are one and the number is strictly positive. A smooth connected complete-intersection curve of class $H^{d-1}$ generates $A$ up to translation. Otherwise the map to a nontrivial quotient of $A$ would contract the curve although the pullback of an ample divisor from that quotient has positive intersection with $H^{d-1}$. The positivity follows by taking a hyperplane meeting the image properly and nontrivially. Thus the sum from $g$ copies of this curve to $A$ is dominant by successive dimension increase, hence generically finite. The projection formula gives positive degree against $[u]$ even if that particular value is special. The first contribution is a polynomial of degree $g$ in $n$ with nonzero leading coefficient times $\alpha_\Omega$.
- **Other coordinates.** For an evaluated slot with $e<d$ the projection of the product is supported on a proper closed subset defined over $k$, using representatives of $H^{d-e}$. Its contribution vanishes by the first-failure hypothesis in §2. For $e=d$ there are at most $g-d$ other positive indices. Choosing the evaluated slot and the remaining positions gives coefficients $(n-1)\binom{n-2}{l}$ with $0\le l\le g-d$. The associated values in $H^i_q(\Omega)$ are independent of $n$ by the zero-slot removal. This part is absent if $g<d$, and otherwise has degree at most $g-d+1<g$.

Hence the normalized sum is a vector-valued polynomial of degree $g$ with nonzero leading coefficient. It cannot vanish for all $g+1$ choices by interpolation. Some $Z_n$ therefore carries a nonzero class of the original weight and degree. Its abelianized fundamental group is finite by §6.1's Albanese statement. Apply §5 and take the connected finite étale cover corresponding to the trivial subgroup of the resulting finite fundamental group. Pullback preserves ampleness of the canonical bundle and nonvanishing in the function field. Descending to finite constants as in §5 finishes the reduction.

**What remains.** Simply connectedness does not supply the Chow relation in §3. Even on surfaces the argument leaves the possible nonvanishing of every power in §4 on a simply connected model.

## 7. Synchronizing the fibres in characteristic zero

The simply connected reduction of §6 also holds for a first failure over $k=\overline{\mathbb Q}$ in dimension $d\ge2$. Here one cannot replace the degree-one class $C_0$ of (10) by a prescribed point. We instead choose a **different zero-cycle of parameters for each product size** so the coefficients of the interpolation polynomial remain independent of size.

**Geometric input.** Use the notation of §6. The case $g=0$ follows already from §5 and finiteness of the abelianized fundamental group. For $g>0$ the assertion (9) holds on a dense open in characteristic zero. To see this, fix $n>2g+1$ prime and spread $X,A,a,f_n$ and the group action out over a localization of the integers of a number field with good reduction. We need the following properties in the reduction.

1. The induced map on geometric fundamental groups is onto. In characteristic zero this follows from the Albanese property on first integral homology modulo torsion over $\mathbb C$ and comparison. It persists by naturality and [surjectivity of specialization for smooth proper schemes](https://stacks.math.columbia.edu/tag/0BUQ). Thus all the nontrivial Lang characters used in §6.1 remain nontrivial on the reduced $X$.
2. The first Betti number of the reduced $X$ is $2g$ by smooth proper base change, taking a fixed $\ell$ invertible on the base. The sum map is dominant in the good fibres after shrinking, by properness and dominance on the generic fibre.

These are precisely the Albanese inputs to §6.1, so that argument applies in the reduction. To transfer (9) back, in characteristic zero generic smoothness gives a dense open of $A$ over which the projective sum map is smooth. Spread that open out with smooth proper inverse image, shrinking so the open meets each remaining fibre densely. On this connected open the degree-zero and degree-one cohomology sheaves are lisse by [smooth proper base change](https://stacks.math.columbia.edu/tag/0EYU) and proper base change. The image of the averaging idempotent on degree one is lisse as well. Their required ranks can be checked at a single geometric point in a good finite fibre where (9) holds. This proves (9) on the characteristic-zero open. It uses no specialization of the motivic class.

Now §6.2 applies, choosing smooth fibres on this open. In characteristic zero there is no singular locus to avoid there. The diagonal is avoided by the same dimension estimate. In particular for every sufficiently large prime $n$ there is a nonempty open of parameter values $t$ on which we can form the smooth quotients $Z_n$ with $H^1=0$ and do the generic-fibre intersection of §6.3. As there, impose the additional open condition for the sum of $n-1$ factors.

**Matching the coefficients.** Take $g+1$ such sizes and let $N_*$ be their maximum. Write $*$ for the Pontryagin product on rational zero-cycles of $A$, induced by addition, and use $[0]$ for the zeroth power. Set
$$
             \lambda=(-a)_* C_0,\qquad
             \tau_n=\lambda^{*(N_*-n)} .
$$
Each has degree one. By the [moving lemma](https://stacks.math.columbia.edu/tag/0B0D) represent $\tau_n$ by a rational linear combination of points of the allowed open for $n$. Choose a section as above for each point of this finite support. Suppose all the descended generic classes on these sections vanish. Then the normalized intersection sums in §6.3 vanish also after averaging over these parameter cycles.

We explain why the same polynomial argument now works. Fix the generic first coordinate $x$ and expand as in (10). The other $n-1$ slots contain $l$ positive indices and $n-1-l$ zero indices. A zero slot is supported on constant points, so its evaluation is zero. In the sum constraint, a point $y$ in such a slot replaces $t$ by $t-a(y)$. By linearity, removing that slot convolves the parameter cycle with $\lambda$. This holds in Chow groups over $\Omega$ before the point-evaluation pairing. Indeed the refined intersection with a fixed slot pulls the constraint back by translation along the smaller sum map. Push to an evaluated coordinate and apply (3), or take degree for the first-coordinate term. Both operations respect rational equivalence.

After removing all zero slots the parameter cycle, before the common translation by $-a(x)$, is therefore
$$
         \tau_n*\lambda^{*(n-1-l)}
                     =\lambda^{*(N_*-1-l)} .
$$
It depends only on $l$ for this entire comparison. It still has degree one. Hence the first-coordinate calculation has the same nonzero leading term as in §6.3 by the projection formula. Other coordinates with $0<e<d$ still give zero by proper support, and a slot with $e=d$ has at most $g-d$ other positive slots. Its coefficients are therefore polynomial of degree at most $g-d+1<g$. This again contradicts vanishing at all $g+1$ chosen sizes. Applying §5 and a finite étale cover to a surviving section gives a simply connected model with ample canonical bundle in dimension $d$.

**Scope across characteristics.** Together with continuity, alterations and restriction injectivity, the argument allows the following division of the all-field problem, minimizing transcendence degree across all weights and nonpositive degrees in each characteristic.

- In dimension one it remains to treat curves over $\overline{\mathbb Q}$, including the elliptic case.
- In dimensions at least two it suffices to treat smooth projective geometrically simply connected varieties with ample canonical bundle over the algebraic closure of each prime field. In positive characteristic the sufficient Frobenius test of §3 applies to finite-field forms of these varieties.

Neither statement supplies vanishing on the remaining models. In particular, the averaging needs $d\ge2$ for the strict inequality of polynomial degrees.
