# A criterion using complements of linear and quadratic equations

26 December 2026 · [Full target](../target.md) · [Translation problem](VANISHING.md)

**Proved here, subject to the standard inputs in §2.** Rational Beilinson–Soulé vanishing for all fields is equivalent to an explicit dimension bound in **positive** cohomological degree on a family of smooth rational affine varieties over the prime fields. Each variety is obtained by deleting hypersurfaces of degree at most two. The number of equations, the dimension and the weight are unbounded.

**Open.** The dimension bound itself. The proof identifies the precise quotient that still needs to vanish. It supplies neither a homotopy for arbitrary cycles nor a proof of vanishing.

## 1. Statement

Use rational higher Chow groups throughout. Write $T_d=\mathbb G_m^d$ over $k=\mathbb Q$ or $\mathbb F_p$ for any prime $p$. Take $d\ge1$ and an irreducible nonunit Laurent polynomial $P\in k[x_1^{\pm1},\ldots,x_d^{\pm1}]$. Let $D=V(P)\subset T_d$. For $n\ge1$ put

$$
U_n(P)=\{(x,z_1,\ldots,z_n)\in T_d\times T_n:\ z_1+\cdots+z_n=P(x)\}.
$$

Write $U_0(P)=D$. Eliminating $z_n$ makes $U_n$ a dense open in $T_{d+n-1}$. In particular $U_n$ is smooth even when $D$ is singular.

For $q>0$ put

$$
b_q(k)=
\begin{cases}
1 & k=\mathbb Q\ \text{and }q\text{ is even},\\
0 & \text{otherwise}.
\end{cases}
$$

**Theorem.** There is an exact sequence of rational vector spaces

$$
0\longrightarrow B\longrightarrow
CH^{q+n}(U_n(P),2q+n)_{\mathbb Q}
\xrightarrow{\ \partial^n\ }
CH^q(D,2q)_{\mathbb Q}
\longrightarrow 0,\qquad
\dim B=b_q(k)\binom{d+n}{n-1}.
\tag{1}
$$

Here $\partial^n$ means successive localization boundaries on different spaces. It is not a power of the differential of a single complex. The middle term is $H^n_M(U_n(P),\mathbb Q(q+n))$.

**Criterion.** For each $k,d,P$ choose just one $n$ by the construction in §4. Rational Beilinson–Soulé for all fields is equivalent to

$$
\dim_{\mathbb Q} CH^{q+n}(U_n(P),2q+n)_{\mathbb Q}
\ \le\ b_q(k)\binom{d+n}{n-1}
\quad\text{for all such choices and all }q>0.
\tag{2}
$$

Equivalently, one can ask for surjectivity of restriction from the ambient torus in §6. The reverse inequality is unconditional. No finite-dimensionality assumption on the middle term is made. Over $\mathbb F_p$, (2) asks for vanishing. Over $\mathbb Q$, it asks for vanishing for odd $q$ and an explicit upper bound for even $q$.

## 2. Inputs and a torus calculation

Use Bloch's simplicial higher Chow groups, including the groups of cycles **on** an equidimensional singular scheme. For a singular scheme we do not identify these groups with ordinary motivic cohomology. The required inputs are as follows.

- **Homotopy invariance and localization.** See [Mazza–Voevodsky–Weibel, Properties 17.4, p. 136](https://www.claymath.org/wp-content/uploads/2022/03/Motivic-Cohomology.pdf#page=151). For a pure codimension-$c$ closed subset $Z\subset X$, the boundary goes from $CH^a(X-Z,l)$ to $CH^{a-c}(Z,l-1)$. The preceding map is restriction. All schemes used here are quasi-projective.
- **Field and smooth comparisons.** See [Mazza–Voevodsky–Weibel, Theorem 19.1](https://www.claymath.org/wp-content/uploads/2022/03/Motivic-Cohomology.pdf#page=174) and the [field case in the proof](https://www.claymath.org/wp-content/uploads/2022/03/Motivic-Cohomology.pdf#page=176). For fields use $CH^a(F,l)_{\mathbb Q}=H^{2a-l}_M(F,\mathbb Q(a))=K_l^{(a)}(F)_{\mathbb Q}$ in the [target conventions](../target.md).
- **Prime fields.** The positive rational $K$-groups of finite fields vanish by [Quillen's computation, Weibel IV, Corollary 1.13](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=10). For $\mathbb Q$ use [Déglise, §5.1, p. 40](https://arxiv.org/pdf/2408.06233#page=40) for passage from the integers to the field, and [Corollary 5.1.13, p. 47](https://arxiv.org/pdf/2408.06233#page=47) for the weights. For $l\ge2$ the only nonzero $CH^a(\mathbb Q,l)_{\mathbb Q}$ have $l=2a-1$ with $a\ge3$ odd, and each has dimension one.

We need two consequences of localization. We give details to account for singular $D$ and finite ground fields.

**Fibre lemma.** For an equidimensional $X$ and a closed point $a$ of $\mathbb A^1_k$, pushforward from $X_{k(a)}$ along that fibre into $X\times\mathbb A^1$ is zero on higher Chow groups. The same holds for a nonzero fibre in $X\times\mathbb G_m$.

For a rational $a$ use the curve in $\mathbb A^1_u\times\Delta^1_s$ defined by $s(u-a+1)=1$, with $s$ the coordinate with endpoints $0,1$. Its endpoint at $0$ is empty and its endpoint at $1$ is $u=a$ with multiplicity one. Take the exterior product of a cycle on $X$ with this curve. Its boundary is, up to sign, pushforward at $a$.

Here is the chain detail of that product. For a chain in simplicial degree $l$ use the alternating sum of the $l+1$ prism maps $\Delta^{l+1}\to\Delta^l\times\Delta^1$ with vertex lists

$$
(0,0),\ldots,(j,0),(j,1),\ldots,(l,1)\qquad(0\le j\le l).
$$

Each is an affine isomorphism. On a face, projection to $\Delta^l$ is a flat affine projection onto a face (possibly the whole simplex), identifying the two copies of $j$ if both occur. The extra equation only restricts to the open $s\ne0$ and solves for $u$. This proves admissibility on every face. The two common faces of neighbouring prisms cancel in pairs. The remaining faces give the two endpoint maps and the prism applied to the original boundary, which is zero for a cycle. For a nonrational $a$ use the rational point with coordinate $a$ after base change to $k(a)$, then push forward along the finite projection. The resulting map on the specified fibre is the original inclusion. Restrict to the open $\mathbb G_m$ for the last assertion.

Thus localization at $0$ and homotopy invariance give

$$
0\longrightarrow CH^a(X,l)\longrightarrow CH^a(X\times\mathbb G_m,l)
\longrightarrow CH^{a-1}(X,l-1)\longrightarrow0.
\tag{3}
$$

Negative cycle degrees and negative codimensions are zero. This also applies to $X=D$.

**Torus lemma.** Over any field, restriction from $T_r$ to its generic point is injective on higher Chow groups. Indeed, first pass to the generic point of the last $\mathbb G_m$ factor. A class killed there is killed on the inverse image of a nonempty open of that factor. This follows by spreading the finitely many cycles and face equalities in a boundary witness. Localization expresses the class as a sum of pushforwards from closed fibres, all zero by the fibre lemma. Induct on the remaining factors over the new field. In particular restriction from a torus to **any** dense open is injective.

## 3. Successive residues and the dimension formula

For $j\ge1$ put $V_j=T_{d+j-1}$ with coordinates $x,z_1,\ldots,z_{j-1}$. Inside $V_j$ the equation $P(x)-\sum_{i<j}z_i=0$ cuts out $U_{j-1}$ as a divisor. Its complement is $U_j$. In the localization sequence both maps from $V_j$ to $U_j$ on either side of the boundary are injective by the torus lemma. Consequently

$$
0\longrightarrow CH^{q+j}(V_j,2q+j)
\longrightarrow CH^{q+j}(U_j,2q+j)
\longrightarrow CH^{q+j-1}(U_{j-1},2q+j-1)
\longrightarrow0.
\tag{4}
$$

The right map is surjective also for $j=1$. No smoothness of $D$ enters. Iterating gives the surjection in (1). Its kernel has a finite filtration with one quotient $CH^{q+j}(V_j,2q+j)$ for every $1\le j\le n$.

Apply (3) repeatedly to that quotient. For $0\le h\le d+j-1$ it gives $\binom{d+j-1}{h}$ copies of

$$
CH^{q+j-h}(k,2q+j-h)
$$

as filtration factors. If $a=q+j-h\ge0$, the cycle degree is $a+q$. When $a=0$ it is positive, so $CH^0(k,a+q)=0$ directly from the constant simplicial group. When $a>0$ the cycle degree is at least two. The prime-field calculation in §2 leaves only $a=q+1$, or $h=j-1$, with multiplicity per copy $b_q(k)$. Summing gives

$$
\dim B=b_q(k)\sum_{j=1}^n\binom{d+j-1}{j-1}
=b_q(k)\binom{d+n}{n-1}.
$$

This proves (1).

## 4. A presentation with equations of degree at most two

Multiply $P$ by a nonzero scalar to clear rational denominators if necessary. This leaves $D$ unchanged and rescales every $z_i$ in the definition of $U_n$. Write

$$
P=\sum_{i=1}^{n} c_i w_i,\qquad
c_i\in\{0,1,-1\},\qquad
w_i=x^{\lambda_i},\quad
\lambda_i-\lambda_{i-1}\in\{0,\pm e_1,\ldots,\pm e_d\}\quad(i>1).
$$

To construct the list, expand integer coefficients by repetition (choose integer lifts in finite characteristic). Walk from one monomial to the next by unit steps in the exponent lattice, placing zero coefficients at intermediate vertices. We may pad the list to have $n\ge2$.

Put $s_0=s_n=0$, $b_1=1$ and $b_i=w_{i-1}/w_i$ for $i>1$. In $T_d\times\mathbb A^{n-1}$ with coordinates $x,s_1,\ldots,s_{n-1}$ define

$$
y_i=b_i s_{i-1}+c_i-s_i,\qquad z_i=w_i y_i.
$$

The $s_i$ terms telescope, giving $\sum_i z_i=P(x)$. Conversely $s_i=b_i s_{i-1}+c_i-z_i/w_i$ for $i<n$ recovers all the $s_i$, and the sum determines $z_n$. These are inverse regular maps over $T_d$.

Thus $U_n(P)$ is the open of $\mathbb A^{d+n-1}$ obtained by deleting $x_j=0$ for every $j$ and $y_i=0$ for every $i$. Clear an inverse $b_i=x_j^{-1}$ by multiplying its equation by $x_j$. All these polynomials have total degree at most two and coefficients in $\{0,1,-1\}$. Every intersection of $h<n$ of the $y_i=0$ over $T_d$ is $T_d\times\mathbb A^{n-1-h}$, by solving for any omitted $z_i$. Their total intersection is exactly $D$. It need not be smooth. In particular this argument makes no normal crossings assumption at the total intersection.

## 5. Why the criterion covers every field

By (1), (2) is equivalent to $CH^q(D,2q)=0$ for all the indicated torus hypersurfaces and $q>0$. We verify both implications to and from the field conjecture.

**First recover negative degrees on the hypersurfaces.** For $s\ge0$ the product $D\times T_s$ belongs to the same family. The Laurent polynomial stays irreducible after adjoining independent invertible variables. Repeated application of (3) gives a surjection

$$
CH^{q+s}(D\times T_s,2q+2s)\twoheadrightarrow CH^q(D,2q+s).
$$

So (2) kills the group on the right, for every $q>0$ and $s\ge0$.

**Pass between a variety and its function field.** Suppose the field conjecture holds for every finitely generated extension of $k$ of transcendence degree less than $r$. For any integral quasi-projective $X$ of dimension $r$ over $k$ and $l\ge 2q$, $q>0$, restriction gives an isomorphism

$$
CH^q(X,l)\ \xrightarrow{\ \sim\ }\ CH^q(k(X),l).
\tag{5}
$$

Indeed stratify the complement of any dense open into finitely many locally closed pieces of pure codimension, removing successive closed strata in the remaining space. For a stratum $Z$ of codimension $c\ge1$, the outer groups in localization are $CH^{q-c}(Z,l)$ and $CH^{q-c}(Z,l-1)$. They vanish. For $q-c>0$, both cycle degrees are at least $2(q-c)$ and the claim follows by induction on dimension from the field hypothesis. For $q-c=0$ both degrees are positive, and for $q-c<0$ there are no cycles. One can use integral strata by separating components and their intersections first. This argument starts in dimension zero, where there is nothing to remove. Passing to the filtered union of dense opens gives (5) since cycles, their face conditions and boundaries spread over a dense open.

**From (2) to fields.** Induct on transcendence degree $r$. Every finitely generated field $F/k$ of transcendence degree $r$ is the function field of some such $D\subset T_{r+1}$. Choose a separating transcendence basis over the perfect prime field and a nonzero primitive element of the remaining finite separable extension. Clear denominators in its minimal polynomial and remove the content. The resulting primitive irreducible polynomial remains irreducible in the Laurent ring since it is not a variable up to a scalar. In the trivial extension one may use the polynomial $x_{r+1}-1$. See [Stacks, Lemma 10.42.3](https://stacks.math.columbia.edu/tag/030I) and the [primitive element theorem](https://stacks.math.columbia.edu/tag/09HZ). Apply (5) to $D$ and the vanishing just proved on $D$. Finally arbitrary fields are filtered unions of finitely generated subfields. A finite cycle and its boundary identities descend after enlarging such a subfield, so the vanishing passes to the union.

**From fields to (2).** Under the field conjecture apply (5) directly to every $D$ and use (1). This proves the equivalence. By [the affine-line residue argument](VANISHING.md), it is also equivalent to the all-weight translation problem.

## 6. Equivalent formulation by restriction from a torus

In fact the natural restriction

$$
\rho_n:H^n_M(T_{d+n},\mathbb Q(q+n))
\longrightarrow H^n_M(U_n(P),\mathbb Q(q+n))
$$

is injective and has cokernel isomorphic to $CH^q(D,2q)_{\mathbb Q}$. Thus one can ask just for surjectivity of these explicit maps. Here $U_n$ is embedded by its $x,z$ coordinates.

**Proof.** Write $H^a_b$ for rational motivic cohomology in degree $a$, weight $b$ on smooth schemes. For $n=1$, the projection $T_{d+1}\to T_d$ induces an isomorphism on $H^1_{q+1}$ by (3), since $H^0_q(T_d)=0$. This last assertion follows by (3) and the prime-field calculation, including the zero and negative codimension cases. Now (4) for $j=1$ gives the claim.

For $j\ge2$ compare the smooth pairs
$$
(V_j,U_{j-1})\longrightarrow(V_j\times\mathbb A^1,V_j\times\{0\})
$$
by the graph of $P(x)-\sum_{i<j}z_i$. Both divisors are smooth and the pullback is transverse since a derivative in $z_1$ is $-1$. Use the motivic Gysin sequences for both pairs, with naturality under transverse pullback as in [Déglise, *Around the Gysin triangle I*, diagram (1.17.a) and Proposition 1.19(1), p. 11](https://arxiv.org/pdf/0804.2415#page=11). The smooth comparison in §2 and the torus lemma give injectivity of restriction from each ambient space to the corresponding open. For the product with $\mathbb A^1$ this also follows from the section at $1$ and homotopy invariance. Applying this injectivity in consecutive degrees gives a map of short exact sequences

$$
\begin{array}{ccccccccc}
0&\to&H^j_{q+j}(V_j)&\to&H^j_{q+j}(T_{d+j})&\to&H^{j-1}_{q+j-1}(V_j)&\to&0\\
&&\downarrow{\rm id}&&\downarrow\rho_j&&\downarrow\rho_{j-1}\\
0&\to&H^j_{q+j}(V_j)&\to&H^j_{q+j}(U_j)&\to&H^{j-1}_{q+j-1}(U_{j-1})&\to&0.
\end{array}
$$

The left map is the identity by projection to $V_j$. The kernels and cokernels of the other two vertical maps therefore agree. Induction proves the claim. This comparison only uses motivic Gysin sequences for smooth pairs. The last, possibly singular divisor $D$ was handled by higher Chow localization at $j=1$.

**What remains.** The smaller intersections alone cannot give the desired bound by deletion. Formula (4) retains the full contribution of the last intersection, even though no individual deleted equation has degree above two. A proof by this route would have to establish surjectivity or bound the group of the smooth open independently of vanishing on that intersection. No general motivic Lefschetz theorem is assumed here.

## 7. Check the change of variables

The [small symbolic check](horner.py) tests the forward and inverse identities, including each choice of omitted coordinate, on three Laurent polynomials. It also checks the degree and coefficient bounds and the binomial sum. It does not compute higher Chow groups. From the repository root run

~~~sh
.venv/bin/python -B roadmap/horner.py
~~~

## 8. A bound of at most one by alternating the coordinates

There is a smaller equivalent target. Let $S_n$ permute the $z_i$ and fix $x$. Write $A^{\mathrm{sgn}}$ for the image of the projector
$$
\operatorname{Alt}_n=\frac1{n!}\sum_{\pi\in S_n}\operatorname{sgn}(\pi)\pi^*
$$
on rational groups. The coefficient field is $\mathbb Q$ even in characteristic dividing $n!$.

**Theorem.** In the notation of (1) there is an exact sequence of rational vector spaces
$$
0\longrightarrow H^n_M(T_{d+n},\mathbb Q(q+n))^{\mathrm{sgn}}
\xrightarrow{\rho_n}
CH^{q+n}(U_n(P),2q+n)_{\mathbb Q}^{\mathrm{sgn}}
\xrightarrow{\partial^n}
CH^q(D,2q)_{\mathbb Q}\longrightarrow0.
$$
The left term has dimension $b_q(k)$. Consequently the entire field conjecture is equivalent to the following bound for the same family as (2):
$$
\boxed{\displaystyle
\dim_{\mathbb Q} CH^{q+n}(U_n(P),2q+n)_{\mathbb Q}^{\mathrm{sgn}}
\ \le\ b_q(k).}
\tag{6}
$$
This bound is independent of the dimension of the hypersurface and the length of the walk.

**1. Which ambient classes occur.** Hold $n,q$ fixed. By (3) and §2,
$$
\dim CH^{q+n}(T_r,2q+n)_{\mathbb Q}=b_q(k)\binom r{n-1}.
$$
Replacing any coordinate by $1$ acts by an idempotent on this group. These commuting idempotents split it into pieces indexed by subsets $I$ of coordinates. On the piece indexed by $I$, the idempotents for coordinates in $I$ act by zero, and the others act by one. Indeed the projectors are products of the relevant idempotents and their complements. For a subset $J$, the sum of the pieces with $I\subseteq J$ is exactly the pullback from the torus on $J$, by the section inserting ones. Thus its dimension is $b_q(k)\binom{|J|}{n-1}$. Subtracting the contributions of proper subsets inductively shows that only $|I|=n-1$ occurs, with dimension $b_q(k)$ for each such $I$.

**2. Identify the kernel of the actual higher Chow residues.** Every piece on the ambient $T_{d+n}$ omits some $z_i$. Its restriction to $U_n$ extends to the open on which $z_i$ may also be zero, since the coordinate projection to the torus on $I$ is still defined. This open is smooth, since one can eliminate $z_i$. Take the residues in (4) in order $z_n,\ldots,z_1$. Up to the step removing $z_i$, the class still extends across $z_i=0$. Indeed each earlier residue can first be taken with $z_i$ allowed to vanish, then restricted back, by naturality of localization for open inclusions. At the $z_i$ step the residue therefore vanishes by exactness. This proves $\operatorname{im}\rho_n\subseteq\ker\partial^n$ for the higher Chow boundaries of (1). Both sides have the same finite dimension by §3 and the injectivity in §6, hence equality. In particular this kernel is $S_n$-stable.

**3. The quotient carries the sign action.** For $n\ge2$ first take the boundaries at $z_n,\ldots,z_3$. They commute with the swap of $z_1,z_2$. In $T_d\times\mathbb A^1$ with coordinate $z_1$, the remaining two divisors are $Y_1=(z_1=0)$ and $Y_2=(P-z_1=0)$. Their intersection is $D$. Taking the two residues in opposite orders gives opposite signs.

For the last assertion take the localization boundary on $Y_1\cup Y_2$ and represent it by a closed chain $C$. Split its irreducible terms into $C_1+C_2$ supported on the two components, assigning terms in the intersection to either one. Each $C_i$ is admissible on $Y_i$ since the components have equal dimension. Its restriction away from $D$ represents the first residue along $Y_i$ by naturality. The chains $dC_i$ are supported on $D$ and sum to zero. On $D$ the codimension drops by one, so the very same face bounds give admissibility. These chains represent the two iterated residues by the definition of the localization boundary. This also proves the sign rule for two coordinate divisors, on replacing the ambient space by a product with $\mathbb A^2$.

Thus $(1\,2)$ acts by $-1$ on the quotient. By conjugacy the same holds for every transposition, and they generate $S_n$. For $n=1$ the sign group is trivial. Applying the rational sign projector preserves exactness.

**4. Count the ambient sign classes.** If a piece in step 1 omits at least two of the $z_i$, swapping those two fixes the piece pointwise. Its alternating projection vanishes. The remaining pieces use exactly $n-1$ of the $z_i$ and no $x$ coordinates. They form a transitive set of $n$ pieces. On one such piece the stabilizer $S_{n-1}$ acts by sign. Indeed the piece is the pullback from $T_{n-1}$. Successive coordinate residues there surject onto $CH^{q+1}(k,2q+1)$ by (3), and both dimensions are $b_q(k)$. Swapping the final two coordinates negates the composite by the two-divisor argument, and conjugacy gives every swap. For $n\le2$ the stabilizer is trivial. A sign vector on the sum of these pieces is now uniquely determined by its component in any one of them. Every component extends by signed permutation because the stabilizer already acts by sign. This proves the claimed dimension and (6).

**Remaining task.** Prove (6) independently of the vanishing for $D$. Over $\mathbb Q$ for even $q$ the one allowed direction is explicit. Take the pullback of a generator of $CH^{q+n}(T_{n-1},2q+n)_{\mathbb Q}$ along the projection to $z_1,\ldots,z_{n-1}$ and apply $\operatorname{Alt}_n$. In the other cases every alternating cycle must bound. The reduction does not supply these fillings.
