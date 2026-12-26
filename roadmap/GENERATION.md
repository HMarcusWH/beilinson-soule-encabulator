# Generation by curve classes and simply connected varieties

26 December 2026 · Research proof for review · [Diagonal and section constructions](DIAGONAL.md) · [Field target](../target.md)

Write $H^i_q(F)=K_{2q-i}^{(q)}(F)_{\mathbb Q}$, with $i\le0$ and $q\ge2$. All cycles, correspondences and $K$-groups have rational coefficients. Fix a prime field $k_0$ and its algebraic closure $k$.

## 1. Statement

**Unconditional weight-two theorem.** For every field $F$ of the chosen characteristic, $H^i_2(F)$ is spanned by
$$
     \operatorname{Tr}_{L/F}\operatorname{res}_{L/K(Y)}
                          (\gamma|_{K(Y)}),                       \tag{1}
$$
where $L/F$ is finite, $K/k_0$ is finite, $K(Y)$ embeds in $L$, and $\gamma\in K_{4-i}^{(2)}(Y)_{\mathbb Q}$. The variety $Y/K$ is smooth, projective and geometrically integral. It is either a curve or a variety of dimension at least two with ample canonical bundle and trivial geometric étale fundamental group.

If $F$ has finite transcendence degree $d\ge2$, the higher-dimensional varieties can all have dimension **exactly $d$**. In dimension one only curves are needed. In dimension zero the group vanishes. In positive characteristic the curve terms vanish by the [one-curve calculation](FROBENIUS-PRODUCTS.md#2-exactly-how-many-variables-survive).

**General weights.** The same theorem with $\gamma\in K_{2q-i}^{(q)}(Y)_{\mathbb Q}$ holds if
$$
               H^{i+1-2s}_{q-s}(E)=0\quad(1\le s<q)              \tag{2}
$$
for all fields $E$ in the given characteristic. Thus lower-weight vanishing in strictly negative degrees suffices. For a fixed finite $d$ it suffices to impose (2) for $s\le d$ and $\operatorname{trdeg}_{k_0}E\le d-s$. For the **image of global classes** on a smooth projective model over $k$, the generation argument of §§2–5 uses no lower-weight hypothesis.

The point of the proof is an identity of linear maps, valid simultaneously for all the input classes on a given model. Interpolation retains one correction from a single complete-intersection curve. No vanishing assumption on classes from that curve enters the identity.

## 2. Transfers and lifts

Set $b=2q-i$. We use the following facts.

- **Field transfers.** For a finite extension $M/F$, transfer is restriction of scalars. Its composite after field restriction is $[M:F]$ times the identity on $K_b(F)$. After any base change $E/F$ write $M\otimes_F E$ as a product of local Artin rings, with residue fields $E_j$ and lengths $m_j$. Restriction of the transfer to $E$ equals the sum of the transfers from the $E_j$ of the corresponding restrictions, with coefficients $m_j$. Indeed fibrewise tensor product gives the base change, and a composition series on each factor gives the formula by additivity. In particular over an algebraic closure transfer is a sum of restrictions with multiplicities. This proves it preserves weights by [restriction injectivity and naturality](SWAP.md#1-two-facts-about-the-coefficients). It includes purely inseparable extensions. Towers compose by transitivity.
- **Cycles over a field.** Let $X/k$ be smooth projective and $\beta\in K_b^{(q)}(X)$. For any $F/k$ there is a pairing
  $$
           \langle[P],\beta\rangle_F
                =\operatorname{Tr}_{\kappa(P)/F}\beta(P),
         \qquad CH_0(X_F)_{\mathbb Q}\longrightarrow H^i_q(F).     \tag{3}
  $$
  To check rational equivalence extend to an algebraic closure and use the transfer formula. There, evaluation is the pushforward of the product with the skyscraper class. A principal divisor has zero skyscraper sum by rank and determinant on the normalized curve followed by proper pushforward, as in [the Jacobian calculation](TRANSLATE-BOUND.md#3-evaluation-on-the-jacobian-and-a-product-bound). Restriction injectivity proves the assertion over $F$. For a proper map the pairing with a pushforward equals the pairing with the pulled-back class, by transitivity and the degree formula on each point. Points of $X(k)$ have value zero by [vanishing over algebraic constants](TRANSLATE-BOUND.md#2-local-and-curve-facts).
- **Global trace classes.** If $\nu:T\to Z$ is finite flat between smooth projective varieties and $u:T\to X$, use the weight-$q$ part of $\nu_*u^*\beta$. Evaluation at a field point of $Z$ is the sum of the traces of the values upstairs with the fibre lengths. This follows by base change of the exact direct image on vector bundles and the same Artin ring calculation. Projection to weight $q$ leaves these evaluations intact. We use the [rational Adams decomposition on smooth projective schemes](https://www2.rikkyo.ac.jp/web/geisser/Tate_KtheoryJournal.pdf#page=7).
- **Lifting.** A generic class on a smooth projective integral $X/k$ lifts to $K_b^{(q)}(X)$ under (2). In the [coniveau spectral sequence](DIAGONAL.md#1-lifting-a-field-class) the first-page terms containing the targets of the differentials out of $(0,-b)$ in column $s>0$ are sums of $K_{b-1}^{(q-s)}(\kappa(x))$. For $s<q$ these are the groups in (2), and for $s\ge q$ they vanish by the field weight range. There is no incoming differential. When $q=2$ only weight one needs consideration, and it vanishes in negative degrees since $\mathbb Z(1)\simeq\mathbb G_m[-1]$.

Write $F=k(X)$ for the next three sections, let $d=\dim X\ge2$, and write $\alpha$ for the generic value of $\beta$. A finite correspondence at the generic point means a zero-cycle over $F$ on the source of the class being evaluated. A point above the generic point of that source gives exactly a transfer as in (1), now over $k$. We keep track of this dominance condition.

## 3. Removing the finite abelianization case

Suppose first that $\pi_1^{\rm et}(X)^{\rm ab}$ is finite. We describe explicitly a factorization of $\beta\mapsto\alpha$ by transfers from a simply connected $d$-fold. This is the [symmetric-square construction](DIAGONAL.md#5-restriction-to-abelian-geometric-fundamental-group).

Blow up $X^2$ along the diagonal, with exceptional divisor $E$, and take the quotient by interchange. Write $B$ for the blowup, $p_j$ for its projections, and $\nu:B\to Y$ for the finite flat quotient of degree two. Smoothness of $Y$ also holds in characteristic two. In local coordinates along the diagonal use ratios $t_j=(y_j-x_j)/(y_1-x_1)$ in a blowup chart. Holding $t_j,x_j-t_jx_1$ fixed for $j>1$ leaves two variables $x_1,y_1$ interchanged. The completed invariant ring uses their elementary symmetric functions and the completed cover is free of rank two. See [the chart and norm calculation](DIAGONAL.md#51-the-symmetric-square-and-a-section). The proper birational map $Y\to\operatorname{Sym}^2 X$ gives $\pi_1^{\rm et}(Y)=\pi_1^{\rm et}(X)^{\rm ab}$ by [Biswas–Hogadi, Theorems 1.1–1.2](https://arxiv.org/pdf/1311.6086#page=1).

Choose a very ample $H$ on $X$. Taking a high power of the norm of $\mathcal O_B(m(p_1^*H+p_2^*H)-E)$ for large $m$ gives a very ample $D$ on $Y$ with
$$
       \nu^*D\sim u(p_1^*H+p_2^*H)-vE,\qquad
       u=mv,\quad v>0,\quad u^d\deg H^d>2v^d .
$$
Indeed the line bundle upstairs is ample for large $m$ by relative ampleness of $-E$, and the pullback of its norm is its square. Take a smooth complete intersection $Z$ of $d$ general members of $|D|$, with $K_Y+dD$ ample. By [SGA 2, XII, Corollary 3.5](https://arxiv.org/pdf/math/0511279#page=128), $Z$ is connected with the same fundamental group as $Y$. It has ample canonical bundle by adjunction.

Take on $Z$ the restriction of the global trace class from $\nu,p_1$. Over the generic first point $x$ of $X$, the preimage of $Z$ cuts a zero-cycle on $\operatorname{Bl}_x X_F$. Its pushforward to $X_F$ is
$$
                         u^d H_F^d-v^d[x].
$$
Indeed expand the divisor power, using that mixed terms with the exceptional divisor vanish and its top power has degree $(-1)^{d-1}$. The intersection is proper, since $\nu^{-1}Z$ has dimension $d$, and avoids $E$ over $x$ by general choice. Every point of this finite fibre lies above the generic point of $Z$ since its closure has dimension $d$ and $\nu$ is finite. Sum the transferred values from $Z$ with the local lengths of this fibre. The first coordinates give $(u^d\deg H^d-v^d)\alpha$. The second coordinates give $-v^d\alpha$ by (3), since $H^d$ is constant. Dividing by $u^d\deg H^d-2v^d$ recovers $\alpha$.

Finally take the connected finite étale cover of $Z$ corresponding to the trivial subgroup. It is simply connected, and has ample canonical bundle by étaleness. On the field of $Z$ replace its class by the transfer of the pullback divided by the degree. Base change and transitivity as in §2 give the desired factorization.

## 4. Sections of a product with fixed Albanese sum

Let $a:X\to A$ be the Albanese morphism with a base point sent to zero. Put $g=\dim A$. The map from the abelianized étale fundamental group to that of $A$ is onto with finite kernel, and induces an isomorphism on rational $\ell$-adic $H^1$ for $\ell$ invertible in $k$. See [the Albanese comparison](https://www.math.uni-frankfurt.de/~stix/research/preprints/ESNAULT-SRINIVAS-STIX-pi1obstruction20220821.pdf#page=10). If $g=0$, §3 applies. Assume $g>0$.

Here are the section properties we use and their geometric justification. They concern only $X$ and its Albanese. No failure or vanishing of motivic cohomology is involved.

For a sufficiently large prime $n$ invertible in $k$ put $f_n:X^n\to A$, $f_n(x_j)=\sum_j a(x_j)$. Use the cyclic group $G_n$ rotating the factors. For $t$ in a nonempty open of $A$, the fibre $V=f_n^{-1}(t)$ is connected with $H^1(V)^{G_n}=0$ in geometric $\overline{\mathbb Q}_\ell$ cohomology. We recall the proof of [the low cohomology calculation](DIAGONAL.md#61-low-cohomology-on-the-fibre).

1. In positive characteristic work over a finite field of definition. For every finite extension and every nontrivial character of the points of $A$ over it, the Lang isogeny gives a multiplicative rank-one sheaf $\mathcal L$ with this trace character up to inversion. It stays geometrically nontrivial on $X$ by the fundamental group surjection. By Künneth all cohomology of $Rf_{n*}\overline{\mathbb Q}_\ell\otimes\mathcal L$ in degrees below $n$ vanishes since each factor has zero $H^0$.
2. By [geometric decomposition and semisimplicity, BBD 5.3.8 and 5.4.5](https://math.commelin.net/files/decomposition.pdf#page=1), for $j=0,1$ the perverse cohomology in degree $g+j$ has zero hypercohomology after each such twist. Its possible contributions are in degrees $j$ through $2g+j<n$. By the trace formula and finite Fourier inversion its trace function is constant on every finite extension. On a common dense open it is the shifted lisse sheaf $R^j f_{n*}\overline{\mathbb Q}_\ell[g]$. After choosing a rational point of the open over a finite extension, Chebotarev and Brauer–Nesbitt identify its arithmetic semisimplification with the geometrically constant sheaf with that fibre Frobenius. Geometric semisimplicity gives trivial geometric monodromy. Hence the full-support constituents are constant perverse sheaves. Dominance and $H^0(X^n)$ give generic degree-zero rank one. The degree-one invariants of the total space are the diagonal $H^1(X)=H^1(A)$, already contributed by this degree-zero summand. Degeneration of the perverse spectral sequence and exactness of finite averaging leave no invariant generic degree-one summand.
3. In characteristic zero spread the maps over a localization of the integers of a number field. The geometric fundamental group surjection persists by [smooth proper specialization](https://stacks.math.columbia.edu/tag/0BUQ), and the first Betti numbers persist by smooth proper base change. These suffice for steps 1–2 on a good fibre. Spread out a nonempty characteristic-zero open where the sum map is smooth and proper, shrinking so this open meets good fibres densely. On it the required ranks are locally constant, including after applying the averaging projector. One good geometric fibre as above suffices. See [the specialization argument](DIAGONAL.md#7-synchronizing-the-fibres-in-characteristic-zero).

Write $N=d(n-1)-g$. Cut $V$ by the pullbacks of $N$ general hyperplanes of $X^n/G_n$ whose common divisor class upstairs is $s\sum H_j$ for some $s>0$, with $H_j$ pulled back from a fixed very ample $H$ on $X$. Such a multiple exists by tensoring translates of the external product and descending the products of transition functions. Take $t$ general so $V$ is a projective local complete intersection of the expected dimension. In positive characteristic its singular set has dimension at most $n(d-1)+g-1$, since a critical point requires a nonzero invariant differential to vanish after pullback at all $n$ entries. Each such vanishing locus is proper by [Igusa's lemma](https://www.numdam.org/item/CM_1987__64_2_191_0.pdf#page=6). In characteristic zero use smooth fibres. The nonfree locus lies on the small diagonal of dimension $d$. Both bad loci have dimension below $N$ for large $n$.

Thus the ordered section $T$ avoids both loci and is smooth by Bertini and étale pullback. Each cut is a local complete intersection. [SGA 2, XII, Corollary 3.5](https://arxiv.org/pdf/math/0511279#page=128) preserves connectedness and fundamental group throughout, by depth at least three before each cut and purity at the points off the cut. In particular $T$ is integral. The quotient $Z=T/G_n$ is smooth projective, with $H^1(Z)=H^1(T)^{G_n}=0$. Its abelianized fundamental group is finite.

The first projection $T\to X$ is dominant and generically finite. Indeed for the generic $x$ the last $n-1$ slots have sum $t-a(x)$ with fibre of dimension $N$. This holds on a further nonempty open of $t$ by taking $t$ in the flat locus on the base of $f_{n-1}$ and using $a(o_0)=0$ at the base point. The $N$ ample cuts on this fibre have positive top intersection. Since $T$ is integral of dimension $d$, its generic fibre over $X$ is finite.

## 5. The interpolation identity with the curve term retained

For each of $g+1$ distinct sufficiently large primes $n$ choose the parameter cycle
$$
  h=\deg(H^d)/d!,\qquad C_e=\frac{H^{d-e}}{(d-e)!\,h}\ (0\le e\le d),
  \qquad \lambda=(-a)_* C_0,\qquad
  \tau_n=\lambda^{*(n_*-n)} ,
$$
where $n_*$ is the largest chosen prime and $*$ denotes Pontryagin product on $CH_0(A)_{\mathbb Q}$, with unit $[0]$. The $C_e$ are fixed for the whole argument. The class $\tau_n$ has degree one. By the [moving lemma](https://stacks.math.columbia.edu/tag/0B0D) write it as a finite rational combination of points of the allowed open of §4. Use a section $T\to Z$ as above for each such $t$.

Take the global trace class on $Z$ from the finite étale quotient $T\to Z$ and the first projection to $X$. Its generic value pulls back to the sum of the evaluations of $\beta$ on all $n$ slots. Restrict this generic value to $k(T)$ and transfer to $F=k(X)$ by the first projection. Denote the result by $S_{n,t}$. It is a transfer from a class on $Z$ via a common finite extension. Define
$$
                S_n=\frac{\sum_t \tau_n(t)\,S_{n,t}}{s^N N!\,h^{n-1}},
$$
where $\tau_n(t)$ denotes the coefficient in the chosen representative. Use the same hyperplane system for the finitely many $t$ at this $n$.

Over the first generic point $x$, the finite fibre cycle on the remaining slots is
$$
            f_{n-1}^*[t-a(x)]\cdot
                 s^N\bigg(\sum_{j=2}^n H_j\bigg)^N
               \quad\text{in }CH_0((X^{n-1})_F)_{\mathbb Q}.
$$
The sum fibre has expected dimension and is cut properly. The intersection lengths therefore give the actual finite fibre. After extending to an algebraic closure this description includes inseparable multiplicities by §2. For the first coordinate use the degree times $\alpha$, and for each other coordinate push the cycle forward and use (3). These operations calculate $S_{n,t}$.

After normalization the multinomial expansion assigns indices $0\le e_j\le d$ to the last $n-1$ positions, with $\sum e_j=g$, and inserts $C_{e_j}$ in each. Let $l$ be the number of positive indices. A zero slot is a constant zero-cycle of degree one, so its evaluation vanishes. In the constraint on the other slots, a point $y$ in that slot replaces $t$ by $t-a(y)$. This is an equality on Chow groups by pulling the constraint back along the inclusion fixing that slot and using the projection formula. It does not require the shorter sum to be flat there. After removing all zero slots the parameter cycle before translation by $-a(x)$ is
$$
                 \tau_n*\lambda^{*(n-1-l)}
                    =\lambda^{*(n_*-1-l)} .
$$
In particular this depends only on $l$. This use of parameter cycles works in both characteristics.

For each ordered list $e=(e_1,\ldots,e_l)$ of positive indices summing to $g$, set
$$
       D_e=f_l^*\left(\operatorname{trans}_{-a(x)}\right)_*
                          \lambda^{*(n_*-1-l)}
                          \cdot (C_{e_1}\times\cdots\times C_{e_l})
                          \quad\text{on }(X^l)_F ,
$$
with all constant cycles base changed to $F$. Pullback is in Chow cohomology of smooth varieties. It gives a zero-cycle after the displayed intersection. Put
$$
       B_l=\sum_e\left(\deg(D_e)\alpha+
                 \sum_{j=1}^l\langle(\operatorname{pr}_j)_*D_e,\beta\rangle_F
                    \right).
$$
The sums are independent of $n$ for the chosen finite set of sizes. Choosing the $l$ positions in increasing order gives the exact identity
$$
                    S_n=\sum_{l=1}^g\binom{n-1}{l}B_l.             \tag{4}
$$
This step retains every other-coordinate evaluation. In particular no vanishing at a point of intermediate transcendence degree was used.

There is just one list for $l=g$, with all indices one. Choose a smooth integral complete-intersection curve $C$ of class $H^{d-1}$ by Bertini and connectedness. Then $C_1$ is a positive rational multiple of $[C]$. The cycle $D_{(1,\ldots,1)}$ is the pushforward of a rational zero-cycle $D$ on $(C^g)_F$, obtained by pulling the translated parameter cycle back under the sum on $C^g$ and using that same scalar in each slot. Its degree $b_0$ is positive. Indeed $a(C)$ generates $A$ up to translation. Otherwise the quotient by the abelian subvariety generated by its differences would contract $C$, whereas the pullback of a hyperplane meeting the image of $X$ properly and nontrivially in that quotient has positive intersection with $H^{d-1}$. Successive sums of $g$ copies of the curve then dominate $A$ by dimension increase. This map is generically finite, so the projection formula gives positive degree against any degree-one parameter cycle.

Extract the leading coefficient of (4) by Lagrange interpolation. This gives
$$
 \boxed{\displaystyle
 \alpha=\frac1{b_0}\left(
   \sum_n \frac{g!\,S_n}{\prod_{m\ne n}(n-m)}
   -\sum_{j=1}^g\langle(\operatorname{pr}_j)_*D,\beta|_C\rangle_F\right).} \tag{5}
$$
The product uses the other chosen primes. A point of $C_F$ either projects to a constant point of $C$, giving zero, or projects to its generic point, giving a transfer of the generic class of $\beta|_C$. This is the only lower-dimensional source in the formula.

By §3 every class on a $Z$ used in $S_n$ can itself be evaluated at the generic point by transfers from simply connected $d$-folds with ample canonical bundle. Composing with the correspondences defining $S_n$ uses the finite algebra base-change formula of §2. Every field factor still contains the corresponding source function field, since a unital map from a field is injective. This proves generation over $k(X)$ for every generic image of a global class. When restriction in §2 is an isomorphism the same choices give a split injection of the entire group into the finite direct sum of source groups, with (5) and §3 giving the left inverse.

### 5.1. An identity before evaluation

In fact (5) gives a decomposition of $[x]$ in
$$
          CH_0(X_{k(X)})_{\mathbb Q}/
                     \operatorname{im} CH_0(X)_{\mathbb Q}.        \tag{6}
$$
Here a term through $Y$ means a finite sum of the following operations. Choose a finite extension $M/k(X)$ containing $k(Y)$, extend a generic zero-cycle on $X_{k(Y)}$ to $M$, then push it down to $k(X)$. These operations respect the quotient by constant cycles since transfer after restriction multiplies constant classes by the field degree.

To check the identity, replace evaluation on $X$ by the point cycle itself, leaving all pushforwards to $X_F$ in place. In §5 the contribution of the first coordinate is the same degree times $[x]$. The zero slots contribute cycles supported on constant points and thus vanish in (6). The expansion (4) and interpolation (5) now hold verbatim with these cycle values. The last term goes through the generic point of $C$, since points projecting to a constant point give zero in (6).

For a section $T\to Z$ the generic cycle over $k(Z)$ is the fibre of this quotient pushed to $X$ by the first projection. This operation extends to all zero-cycles on $Z$ by flat pullback to $T$ and proper pushforward to $X$, and carries constant cycles to constant cycles. For $Z$ itself the calculation in §3 gives the generic diagonal identity modulo constants, since its additional term $u^d H^d$ is constant. Apply the operation just described to that identity and then extend to $k(T)$ and transfer to $F$. Flat base change and transitivity of pushforward give the composite terms through the simply connected cover of §3. The same length formula as in §2 holds for zero-cycles by the definition of flat pullback. This proves the decomposition in (6) using the same single curve and simply connected varieties. In particular its coefficients and geometric correspondences do not depend on $i$ or $q$.

## 6. Arbitrary fields and finite constants

Let $\xi\in H^i_q(F)$, assuming (2) for general $q$ and no extra hypothesis in weight two. By continuity and restriction injectivity, take a finitely generated $F_0\subset F$ supporting $\xi$ in the same weight. For finite transcendence degree include a full transcendence basis in $F_0$. Write $d=\operatorname{trdeg}_{k_0} F_0$. The case $d=0$ follows from vanishing over algebraic constants.

Inside an algebraic closure form $kF_0$. Choose a smooth projective integral $X/k$ of dimension $d$ with $k(X)$ finite over $kF_0$ by [de Jong, Theorem 4.1](https://mahalex.net/teaching/seminars/gabber/de%20Jong%20Smoothness%2C%20semi-stability%20and%20alterations.pdf#page=17) applied to a projective model. By §2 the restriction to $k(X)$ lifts globally. In dimension one use this very curve. Otherwise apply §§3–5. Transfer back to $kF_0$ and divide by the alteration degree. This gives an equality over $kF_0$ in terms of finite extensions of $kF_0$ containing the specified source function fields over $k$.

Here is the finite descent needed for (1). Choose a common finite extension $K/k_0$ in $k$ over which the finitely many source varieties and their global classes are defined. Vector bundles and the finite diagrams for their $K$-classes descend by finite presentation and continuity. Project to weight $q$ on the descended smooth projective models. The projection commutes with extension of scalars. Geometric integrality, geometric simple connectedness when required, and ampleness of the canonical bundle are checked over $k$.

Enlarge $K$ so each finite extension of $kF_0$ used in the equality has a model finite over $K F_0$ with the stated embeddings of $K(Y)$. Indeed take a basis including $1$, descend its multiplication table and the coordinates of the images of finitely many function field generators. The span over $K F_0$ inside the given field is a finite-dimensional domain, hence a field. Its scalar extension to $kF_0$ is exactly the original field by the basis choice. The embeddings restrict to the chosen models. Thus the proposed equality over $K F_0$ becomes the established one after extending to $kF_0$ by the transfer formula. It already holds by restriction injectivity.

Transfer to $F_0$ and divide by $[K F_0:F_0]$. Finally extend to $F$ by the Artin ring formula of §2. This gives exactly (1), including for inseparable extensions.

**Scope.** Generation does not show vanishing on the source groups. The curve and simply connected cases remain to be proved. With (2) available, vanishing on their global generic images would suffice in that weight.
