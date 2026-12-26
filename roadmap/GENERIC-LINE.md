# Moving the stabilizing line and identifying opposite panels

26 December 2026 · Research proof for review · [Local suspension](OPPOSITE-PANELS.md) · [Sign projections](EXTERIOR-MAPS.md) · [Replay](panel_orbits.py)

Let $E/k$ be an elliptic curve over an algebraically closed field with origin $O$, and $A=k[E-O]$. Use the type-preserving building quotients $Y_s,Y_r$ with normalized degrees, $s\ge3$, $r=s+1$. Chains are rational with finite support. In the application $s=5$.

**Result.** Let $z$ be a top cycle in $Y_s$, and $c$ its flags through the stable vertex $U$ of degree $s-1$. Write $m=|\operatorname{supp}z|$, $h=|\operatorname{supp}c|$. One choice of a line bundle makes the whole of $c$ accessible at the stable centre of degree $s$ in $Y_r$. For general insertion direction the suspension uses $rh$ chambers. Its $sh$ new opposite panels are **simple and pairwise distinct in the arithmetic quotient**. Each has a projective line of completions with at most $r$ unstable ones. The residual cycle has exactly $m-h+sh$ terms.

For the projected group inputs over $\overline{\mathbb Q}$ this replaces the original vanishing problem by filling those residual cycles. The result gives no general upper bound for that last filling. In particular a generic suspension by itself increases support when $h>0$.

## 1. Moving the line without moving the target class

For $M\in\operatorname{Pic}^0(E)$ put $N=M^{-s}$. On normalized lattices use
$$
                  j_M(D)=(D\otimes M)\oplus N .
$$
Choose a frame of the sum off $O$. Its determinant there is trivial, hence it is free by the Dedekind classification. On each simplex one uses the same frame and keeps all inclusions. Changing it gives the same quotient map. This simplicial map takes values in the subcomplex omitting type $s$. It is equivariant for the action on the first summand by tensoring the matrices with $M$ and on the second by the identity. Write $j=j_{\mathcal O}$.

Take $k=\overline{\mathbb Q}$, $s=5$ and $z=e_5(Px)$ with $x\in H_4(\mathrm{GL}_5(A))$ and $P=(1-\iota)(1+d)/4$ as in [EXTERIOR-MAPS §3](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers). Then for **every** $M$
$$
 j_M z-jz\quad\text{is a sum of projected apartment columns in the omitted-type complex.} \tag{1}
$$
Indeed replace $P x$ by the class $y$ there with identical top orbit chain and pure stable primitive. In group completion the new stabilization acts on that primitive by tensoring with $M$, since adding the fixed object $N$ is translation. Tensoring acts identically on $K_4(A)_{\mathbb Q}$ by generic triviality and the localization injection there. By stability the two group images at size six agree. Apply the [equivariant relative argument](OPPOSITE-PANELS.md#1-one-missing-type) to the **difference** of the two images of $y$ in the equivariant homology of the complex omitting type five. The relative boundary gives (1) with literal equality of chains. This argument uses realization and the specified projection. We do not assert (1) for arbitrary top cycles.

The geometric arguments below apply to any $z$ in the stated sizes and any characteristic.

## 2. A simultaneous choice

Twist all target bundles by $N^{-1}$ for the calculations, undoing this at the end. Write $U'=U\otimes M^r$. Use the nonsplit extension
$$
 0\longrightarrow U'\longrightarrow V\longrightarrow\mathcal O(O)\longrightarrow0 .
$$
The [stability proof](OPPOSITE-PANELS.md#3-which-opposite-panels-at-the-stable-elliptic-vertex-are-stabilized) uses only the rank, degree and stability of $U'$. Twisting $V$ back by $N$ gives determinant $\mathcal O(sO)$, hence the unique stable centre of that type. Write $B=V|_O$, $H=U'|_O$, $W=\operatorname{ev}_O H^0(U')$. Identify the source fibre projectively with $H$. For $F\subset B$ write $T_F$ for the inverse image of $F$ in $V$. A full flag $F_1,\ldots,F_s$ gives the opposite panel $T_{F_1},\ldots,T_{F_s}$.

For a first line $\ell$ in the source fibre let $D_\ell$ be its inverse image in $U$. This bundle has degree zero and is semistable. It lies in $U$ and contains $U(-O)$, hence its dual lies in $U^\vee(O)$, stable of degree one. All proper subbundles of the dual have degree at most zero. Since $U'(-O)$ has no sections,
$$
             \ell\subset W\quad\Longleftrightarrow\quad
                      H^0(D_\ell\otimes M^r)\ne0.
$$
This requires $M^{-r}$ to occur among the degree-zero Jordan–Hölder factors of $D_\ell$, by saturation of a nonzero map of slope zero. There are at most $s$ such labels and multiplication by $r$ on the elliptic curve is finite of degree $r^2$, even in inseparable characteristic. Exclude at most $sr^2$ choices per distinct bottom bundle. This gives one $M$ for the whole input, and one may avoid any further finite set.

By [the local splitting criterion](OPPOSITE-PANELS.md#3-which-opposite-panels-at-the-stable-elliptic-vertex-are-stabilized), after these twists the stabilized panels at $V$ are exactly the flags ending in $H$ with first line outside $W$. Their source top bundle is necessarily $U$. Indeed the unique quotient to $\mathcal O$ at the last vertex has kernel $U'$ and the splitting section must meet the first line. Thus the whole stabilized $c$ occurs, without any further through-$H$ correction.

Insert $kb$ for $b\in B\setminus H$ as in the [minimum lift](OPPOSITE-PANELS.md#4-a-minimum-local-lift), with sign $(-1)^{r-j}$ for first exit at step $j$ from $H$. Use the common orientation identifying exit $r$ with the prescribed output. The resulting link cycle cones to a chain $u_b$ of $rh$ chambers. The residual
$$
                           R_b=j_Mz-\partial u_b                         \tag{2}
$$
has no overlap between untouched and new panels. Every old top bundle admits a quotient $\mathcal O$ in these coordinates, whereas $T_{F_s}$ for $F_s\ne H$ admits none. The stabilized map is injective on chamber orbits by cancellation of the fixed summand in the category of lattice chains. Indeed the summand $N$ is constant along the chain, and Krull–Schmidt applies as in [ORBIT §1](ORBIT.md#1-the-cellular-diagram).

The exit position itself is intrinsic to an opposite panel. Evaluation of $H^0(V)$ is injective by stability of $V(-O)$, has dimension $s$, and has image $H$ since every section of $\mathcal O(O)$ vanishes at $O$. Therefore
$$
 h^0(T_{F_i})=\dim(F_i\cap H)=
 \begin{cases}i&i<j,\\ i-1&i\ge j.\end{cases}                       \tag{3}
$$
In the original normalization use $\dim\operatorname{Hom}(N,-)$. Thus distinct exit positions cannot be identified, even across choices of $b$ with $M$ fixed.

## 3. All completions of a panel at the stable centre

Fix a bottom line $L\subset B$ and write $T=T_L$. This is semistable of degree zero by the same duality argument as in §2. Use the vector space $J=T(O)/T$ at $O$ and its hyperplane $K=V/T\simeq B/L$. Fix $\lambda$ cutting out $K$ in $J$. Then
$$
             R=\operatorname{End}(T)\longrightarrow J^*,\qquad
                          a\longmapsto\lambda a                         \tag{4}
$$
is a vector space isomorphism. Indeed any $a$ in the kernel preserves $K$ so acts on $V$ by a scalar. Its restriction to $T$ must be that same scalar, necessarily zero. Also $\dim R\ge r$. To see this decompose $T$ into indecomposables, all of degree zero. By [Atiyah, Theorem 5 and Corollary 2, pp. 432–433](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=19) each rank-$d$ summand is a line twist of $F_d$. For $1\le i\le d$ compose the quotient onto $F_i$ with the inclusion back into $F_d$. These endomorphisms are independent since their images form the strictly nested canonical filtration. Sum just the diagonal blocks. This proves (4).

A hyperplane $\ker(\lambda a)$ gives a stable overbundle between $T$ and $T(O)$ precisely for $a\in R^\times$. Sufficiency follows by transport. Necessity follows by applying injectivity in (4) with the new hyperplane. This makes left multiplication by $a$ injective, hence invertible. In particular **the bundle $T$ recovers $L$**. An isomorphism between two bottom bundles can be adjusted by a unit to match their stable overbundles. It then extends to an automorphism of the fixed $V$, which is scalar, recovering the same line.

With $T$ fixed, a panel is determined by the flag of spaces $F_i/L$ for $2\le i\le s$ inside $K\subset J$, modulo the action of $R^\times$ in $J$. This follows by recovering each overbundle as the inverse image of the corresponding space. The endomorphism algebra of the panel is the subalgebra preserving these spaces. For the last space $P_0=F_s/L$ of codimension two in $J$, write
$$
                 P_0^\perp=\langle\lambda,\lambda c_0\rangle .
$$
Here $c_0$ is arbitrary up to nonzero scaling and addition of a scalar. The missing vertex ranges through the hyperplanes with equations $\lambda(a+d c_0)$ for $[a:d]\in\mathbb P^1$. The unstable directions are exactly the roots of
$$
                            \det_J(a+d c_0)=0 .                          \tag{5}
$$
Indeed $R$ acts faithfully on $J$ by (4), and an inverse of an invertible linear operator is a polynomial in that operator. There are at most $r$ distinct roots since the determinant is monic in $a$. When the panel is simple, i.e. has scalar endomorphisms, none of the projective parameters are identified. This lists even the completions at **other** centres.

## 4. Inserting after the first step

Fix a first source line $\ell$ and $2\le j\le s$. Then $L=\ell$ and $T=D_\ell\otimes M^r\oplus\mathcal O$. Indeed the section splitting the stabilized panel lies in $T$ and the kernel is the indicated inverse image. The first summand has no sections and no dual sections by §2 and duality on $E$. Hence
$$
                 R=R_0\times k,\qquad R_0=\operatorname{End}(D_\ell\otimes M^r).
$$
In $J=J_0\oplus k$ the functional $\lambda$ has nonzero last component by (4). The subspace $H/\ell\subset K$ equals $K\cap J_0$ because the quotient map $V\to\mathcal O(O)$ restricts to the split quotient on $T$ followed by $\mathcal O\hookrightarrow\mathcal O(O)$. By (4) the map
$$
                R_0/k\cdot1\longrightarrow (H/\ell)^*,\qquad
                x\longmapsto\lambda(x,0)|_{H/\ell}
$$
is an isomorphism. Indeed $\lambda(-,0)$ identifies $R_0$ with $J_0^*$ and the line of functionals vanishing on $K\cap J_0$ comes from the identity.

Let $E_{s-1}$ be the last proper step of the source flag in $H$. For these exits $F_s=E_{s-1}+kb$. Choose $x\in R_0$ representing a nonzero equation of $E_{s-1}/\ell$ in $H/\ell$. Normalize $b$ by fixing its nonzero image in $B/H$. Then one can take
$$
            c_0=(x-\rho,0),\qquad
            \rho=\frac{\lambda(x,0)(b\bmod\ell)}{\lambda(1,0)(b\bmod\ell)} . \tag{6}
$$
The denominator is constant nonzero and the variable part of $\rho$ is the chosen equation up to a fixed factor. In particular $x-\rho$ is a unit for general $b$. Distinct last source hyperplanes give independently varying affine coordinates $\rho,\sigma$.

**Simplicity.** Any endomorphism $g$ preserving $P_0$ satisfies $g=a+d c_0$ and $c_0g\in\langle 1,c_0\rangle$ by (4). But $c_0^2$ cannot belong to that span. The last component would force the constant coefficient to vanish, and cancelling the unit $x-\rho$ would make $x$ scalar. Hence $g$ is scalar. This also precludes identifications among different flags with this same $P_0$.

**Different last hyperplanes.** If a unit takes $P_0$ to another $P'_0$ with $c'_0=(y-\sigma,0)$, it must satisfy
$$
              g=a+d c_0,\qquad c'_0g=e c_0,\qquad a e\ne0 .
$$
Indeed the constant term of $c'_0g$ is zero by the last component, and both equations come from pulling back the two-dimensional annihilator. Thus
$$
                 (y-\sigma)^{-1}
                    = (a/e)(x-\rho)^{-1}+(d/e)1 .                      \tag{7}
$$
This is impossible for general independent $\rho,\sigma$ when $1,x,y$ are linearly independent. In $R_0/k\cdot1$ the projective classes of the inverses would agree on a dense open in the product of the parameter lines, so both would be constant and equal. Their limits at infinity are $[x]$ and $[y]$ respectively, by expansion of the inverses in the reciprocal parameters. These are different. This argument needs no diagonalization and works in positive characteristic.

By §3 different first lines give different bottom bundles. There are only finitely many flags to compare. Taking the common nonempty open proves simplicity and distinctness for all these exits.

## 5. Inserting first

Now $L=kb$ varies. We need an evaluation description that keeps track of the other steps as $b$ varies. For $\alpha\in E$ let $f_\alpha$ be the fibre functional at $O$ of the unique map up to scaling
$$
                         V\longrightarrow\mathcal O(\alpha).
$$
It exists by stability and Riemann–Roch. It is onto by positivity of all rank-one quotients. In particular $H=\ker f_O$. The family identifies $B$ with the complete space of sections of a line bundle $\mathcal L$ of degree $r$ on the parameter curve, with the $f_\alpha$ as evaluations.

Here are details. On $E\times E$ let $p_i$ be the projections and $\Delta$ the diagonal. Set $Z=V^\vee$. The line
$$
                 I=p_{2*}\big(p_1^*Z(\Delta)\big)
$$
has fibre $H^0(Z(\alpha))$ by base change, since $H^1(Z(\alpha))=0$. Pushing forward the diagonal sequence, using the trivial normal line of $\Delta$ and $H^0(Z)=0$, gives
$$
          0\longrightarrow I\longrightarrow Z
              \longrightarrow H^1(Z)\otimes\mathcal O_E\longrightarrow0 .
$$
Thus $\mathcal L=I^\vee(O)\simeq\det V\otimes\mathcal O(O)$ has degree $r$. Evaluation at $O$ in the first factor gives $I\to B^*\otimes\mathcal O(O)$ as desired. To see injectivity of $B\to H^0(\mathcal L)$, a nonzero vector annihilated everywhere would give a bottom bundle $T_L$ admitting nonzero maps to **every** $\mathcal O(\alpha-O)$ by restriction. These must be Jordan–Hölder factors by semistability, an impossibility. Dimensions agree by Riemann–Roch.

In this description $H=H^0(\mathcal L(-O))$, with the inclusion into $B$ understood. Also $W=H^0(\mathcal L(-2O))$. Indeed for $\alpha\ne O$ the restriction of $V\to\mathcal O(\alpha)$ to $U'$ is nonzero, since it cannot factor through $\mathcal O(O)$. It is the unique such map up to scalar. After removing the base point $O$, these restricted evaluations agree projectively also at $O$ with the family for $U'$ by regularity. The kernel there contains $\operatorname{ev}_O H^0(U')$ since sections of $\mathcal O(O)$ vanish there, and both are hyperplanes.

A general $b$ cuts $r$ distinct points $t_1,\ldots,t_r$ away from $O$. In fact one can freely choose $r-1$ general points and the last is determined by the divisor class. Coincidences and any fixed finite exclusions are avoided on a nonempty open by the elliptic group law. The bottom bundle $T_{kb}$ maps to each $\mathcal O(t_i-O)$ by restriction. They are distinct factors of a semistable bundle of rank $r$ and degree zero, so these maps split it as their direct sum. This follows also by vanishing of extensions between distinct degree-zero lines. In the resulting coordinates on $J$, the inclusion $K=B/kb\to J$ sends $v$ to
$$
                \big(f_{t_1}(v),\ldots,f_{t_r}(v)\big)
$$
up to scaling the coordinates separately. Indeed twisting each restriction by $O$ recovers on $V$ the original map to $\mathcal O(t_i)$. Thus the remaining flag is the flag of evaluations of the source spaces $E_1,\ldots,E_{s-1}$, modulo the diagonal torus.

Write $E_1=ku$. For general $b$ every evaluation of $u$ is nonzero. Any diagonal endomorphism preserving this line is scalar, proving simplicity. For another flag with first vector $u'$, equivalence requires equality of the evaluated spaces of functions $E_i/u$ and $E'_i/u'$ for each $i$. For a fixed pair of flags, if two such function spaces differ, their sum contains $i+1$ independent functions. Evaluation at $i+1\le r-1$ general points retains that independence. Indeed the evaluation functionals span the dual on any nonempty open off the poles. Use the freedom to choose the first $r-1$ points. This proves inequivalence on a nonempty open of $b$ (the rank condition is symmetric in the points).

It remains to consider equality as function spaces at every step. Multiplication by $u'/u$ then takes $E_{s-1}$ into $H$. Its poles are bounded by the fixed divisor of this hyperplane in the degree-$s$ system $\mathcal L(-O)$. That divisor has degree at most one since removing any divisor of degree two leaves only $s-2$ sections by Riemann–Roch. A function with pole degree at most one is constant on $E$. Hence the flags agree. This proves distinctness for $j=1$ after intersecting finitely many nonempty opens.

## 6. Consequences for cancellation

Equations (2)–(3) and §§4–5 give the claimed exact size. For $s=5$ each removed term costs six chambers and leaves five simple panels. Any filling of $R_b$ requires at least $5h$ simple chambers, since each such panel forces at least one incident chamber, all of its refinements are simple and a chamber has just one panel omitting degree five. This is a lower bound for the **residual**, not for an optimized choice of initial lift.

There is also a limitation on varying just the insertion direction. For a fixed $c\ne0$, even the span of **all** the suspension boundaries for good $kb$ has zero intersection with chains supported on the stabilized image. Indeed the $j=1$ panels of a given suspension have bottom $T_{kb}$ which recovers $kb$ by §3. They are distinct within it, disjoint from all later exits by (3), and their top admits no quotient $\mathcal O$. Each coefficient in any finite combination must therefore vanish. This remains true if one allows arbitrary link cycles on one prescribed finite set of good source flags and uses the common open of §5, combining the cycles with the same direction first. The proof does not cover exceptional insertions, other link cycles with different support or changes of centre.

For the projected inputs in §1, $R_b$ bounds if and only if $jz$ does by (1)–(2). Over $\overline{\mathbb Q}$ choose the data once. The comparison chain, the suspension and all identifications spread over one localized ring of integers after a finite extension, as in [the specialization argument](FINITE-ORBIT.md#2-bounded-chains-specialize-in-both-directions). Simplicity and the finitely many nonidentifications persist outside finitely many places. At those reductions the two minimum filling sizes differ by at most the fixed cost of the comparison and suspension, by adding or subtracting the common chain. Thus the [cofinal upper bound](COFINAL-FILLINGS.md) is equivalent for these two inputs. The comparison cost depends on the input. The open problem is to fill (2) including all the untouched panels, or give an independent vanishing argument.

## 7. A replay in the arithmetic quotient

Run the [panel computation](panel_orbits.py) and the [B9 and B10 checks](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/1aa60664a9dd99078fa2f1bb538bee7e8dc2e2ff/verification/check_relative_image.py).

    python3 -IB roadmap/panel_orbits.py --engine ../Riemann-Encabulator-2

Use $y^2=x^3+x+1$ in characteristic $101$, $M=\mathcal O$ and the basis $1,x,y,x^2,xy,x^3$ of $H^0(6O)$. The script gives five sections of $H$ outside $W$ and two choices of $b$. All seven zero divisors are reduced, split and distinct. For each permutation of either basis, the first section determines the bottom bundle by §5 applied to its six zeros, allowing $O$ among them. The next four steps give the nested spans of the evaluation vectors. Quotient by the full geometric diagonal torus. In reduced row form an entry $a_{ij}$ at pivot row $i$ and column $j$ transforms by $d_j/d_i$. Normalize along a spanning forest on the nonzero entries. The remaining entries give a complete orbit key and the number of components gives the endomorphism dimension. Formula (5) counts the distinct zeros of the six coordinate forms on the annihilator of the last space.

The two signed columns have **1,320** distinct opposite panels in their union. The common 120 have endomorphism dimension two. Of the 1,200 simple exterior panels, 240 have five unstable completion directions and 960 have six. The finite counts concern this specific example.

For B9 forget each of the three internal steps, retaining the bottom and last bundles. The prescribed kernel has dimension five. The full rank and exterior rank are both two, giving coverage zero. For B10 include deletion of the last step, grouping rows first by the bottom and final space up to isomorphism, then forgetting this label. Cancellation requires the second operation. Both checks reject dropping a single exterior panel in the designated tests. These next maps deliberately retain the bottom vertex. The full cone boundary identity, including deletion of that vertex, follows from the [flag suspension](OPPOSITE-PANELS.md#4-a-minimum-local-lift).
