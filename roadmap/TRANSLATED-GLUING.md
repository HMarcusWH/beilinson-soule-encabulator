# Gluing elliptic families with translated faces

28 December 2026 · Research proof for review · [Replay](translated_gluing.py) · [General transfer equations](FLAG-TRANSFERS.md)

**Result.** In the elliptic setup, we prove simultaneous generation on families with private exterior determinants and translated faces at common centres. There may be arbitrarily many families at a centre and loops of identifications with incompatible representatives. The exact test uses the **collected deletion**. It allows arbitrary coefficients on that support. Sections 2–3 prove the separation hypotheses for a class of generic multiplicative data in every size $m\ge5$. Section 5 checks a four-dimensional example whose shared faces cannot be lifted compatibly.

**Open.** We have not proved that every prescribed group input has this form. In particular the proof below does not separate arbitrary correlated configurations on different centres.

## 1. Statement and terminating construction

Use the notation of [shared faces](SHARED-FACES.md#1-a-common-intermediate-determinant), $L_j=H^0(E,\mathcal O(jO))$, $s=m-1$ and rational coefficients. Take a finite list of ordered frames
$$
                        U=(h,H_1,\ldots,H_m)
$$
of monic functions of order $m+1$ on an elliptic curve over an algebraically closed field. The first entry is the centre. It may recur. All exterior labels $H_i$ are distinct across the list and different from all centres. Within a frame impose the individual general position, sign and flag conditions of [shared faces §§1–3](SHARED-FACES.md). In particular ordered pairs of distinct columns at each exterior label have projectively distinct ratios. We use $R_j$ for projective evaluation to $j$ columns, $\delta_j$ for deletion of a column and $V_s$ for the [value of an $s$-column array](TERMINAL-DIFFERENTIAL.md#2-why-subdivision-is-enough-for-the-local-comparison).

At each $H_i$ use the $m$ faces with $s$ columns obtained by deleting one column of
$$
                  b_{U,i}=(-1)^i[H_i\,;\,U-H_i].
$$
At each centre use the distinct projective faces of $b_{U,0}=[h\,;\,H_1,\ldots,H_m]$ from all its frames. Identify every match with its orientation sign. Further general $s$-column rows at the centres can be included if they pass the same tests.

Use the following two separation conditions.

1. For the set $F$ of all $m$ exterior labels of a frame, use the lower determinants $B_{F,ij}$ of [shared faces §1](SHARED-FACES.md#1-a-common-intermediate-determinant) for pairs of exterior indices. The only contributions there must be the two specified by that pair, among **all** the supported faces. It suffices to have such pairs forming a connected graph on each frame's exterior indices.
2. On the collected central rows, $V_s$ is injective. It suffices to have one isolated, detectable lower determinant for each distinct signed row, or full column rank on a selection of lower flag functionals.

**Gluing theorem.** On this support,
$$
        \ker(\delta_s,V_s)
                 =\operatorname{span}\{\delta_m R_m(U)\}_U.          \tag{1}
$$
In particular all exterior rows of a filling cancel simultaneously. This also applies when the given input has zero coefficients at all the centres.

**Proof.** Write $r$ for an element of the kernel. At a private exterior label the signed faces of $b_{U,i}$ have distinct secondary faces except for the two orders of omission. The ratio test ensures this after common scaling. At each secondary face exactly two coefficients with opposite incidence are compared. Thus $\delta_s r=0$ forces the part there to be $a_{U,i}\delta_m b_{U,i}$. This includes zero parts.

At a selected $B_{F,ij}$ apply the lower flag detecting either contribution. They have opposite signs in $\delta_m R_m(U)$ by the [two-centre calculation](SHARED-FACES.md#3-solving-both-equations). Hence $a_{U,i}=a_{U,j}$. Connectivity gives one coefficient $a_U$ per frame. Subtract
$$
                     \sum_U a_U\,\delta_m R_m(U).
$$
Each subtracted chain is in the joint kernel by the local theorem, independently of other frames. The remainder is supported on the centres and has zero $V_s$, so it is zero by condition 2. This also proves the converse. The coefficients are unique by the private exterior labels. The construction reads one coefficient per frame and uses at most one evaluation per frame. With $d=-\sum_U a_U\partial U$ it gives $R_s d=r$ and $\partial d=0$.

For a prescribed $b$ stopped at order $m+1$, $r=\delta_m b$ satisfies the two equations by [terminal compatibility](TERMINAL-DIFFERENTIAL.md#3-the-second-boundary-and-the-first-boundary). Thus (1) on its support gives the [primitive test](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations) under the lower-weight hypothesis. No lifting of the matched faces to a common list of columns is required. In the language of [representative transfers](FLAG-TRANSFERS.md#3-all-changes-of-representatives), the full flags of the signed simplex boundaries supply the joint solution. On a shared central row the different presentations can be subtracted in pairs with rational coefficients after the row is collected.

## 2. Central data allowing loops

Fix a general centre $h$ with $m+1$ simple zeros. At every such point $P$ take independent parameters $z_P\in(k^\times)^a$. A column with exponent $u\in\mathbb Z^a$ has values $z_P^u$. Choose finitely many ordered lists of $m$ affinely independent exponents. Subsets of size $s$ give central rows. Additional affinely independent $s$-lists are allowed. Use independent parameter sets at different centres.

Translation of a list in the exponent lattice acts by a common pointwise scaling. At general parameters two such lists of equal length give the same oriented orbit up to sign exactly by a translation and reordering. Indeed normalize by their first entries and compare the ratios at two independent points, permitting all finitely many permutations. No nonidentity translation preserves a finite nonempty list in the lattice.

Every individual list is general up to translation. The exponent differences from its first entry are independent over $\mathbb Q$. By integral changes of basis the map giving their monomials is a product of power maps and a projection, hence surjective over $k$, including in positive characteristic. In particular all individual opens needed for descent can be imposed at once. The lists together need not be jointly general.

**Central separation lemma.** The $V_s$ images of the distinct $s$-rows are independent for general choices.

We prove the stronger separation of each distinguished B label from all other B labels and all C labels. To recall the labels, choose a row with columns $M_i$ and put $\lambda_P=(\omega/dh)(P)$ for a nonzero invariant differential. The simultaneous multipliers for lifts into $L_m$ satisfy
$$
                \sum_P\lambda_P w(P) M_i(P)=0\quad\text{for all }i.
$$
This is a two-dimensional space. Choose a basis $u,v$ and lift $u M_i,v M_i$ to $u_i,v_i\in L_m$. The list of lower labels, with repetitions, is
$$
             B_i=[u_i,v_i]_0,\qquad
             C_{ij}=(u_i v_j-u_j v_i)/h.                            \tag{2}
$$
Here the bracket takes the linear combination cancelling the order-$m$ coefficient. To see the list directly, descend first at the $u_i$. On $Z_{u_i}$ multiply the remaining columns $h,u_j$ by $v_i/h$. Up to sign the latter columns lift to the displayed minors. For the first column subtract the needed multiple of $u_i$ from $v_i$ to obtain the bracket. This gives one B output per distinguished column and C outputs for ordered pairs. Generality ensures the scalings are units and each B output is detected by a [lower flag](SIMULTANEOUS-DESCENT.md#5-a-lower-bound-in-genus-one). See also the [column calculation](COLUMN-POOL.md#2-which-determinants-coincide). The labels are projective and independent of the chosen basis of multipliers.

**B versus B.** Translate the distinguished exponent to zero. Write $D$ for the remaining $m-2$ nonzero exponents. The B label is the line of values $\beta$ in the evaluation image of $L_{m-1}$ satisfying
$$
               \sum_P\lambda_P \beta(P) z_P^d=0\qquad (d\in D).
$$
The image itself has two equations with coefficient rows $\lambda$ and $\lambda a$, where $a$ is a fixed nonconstant vector on the point set. No restriction of $a$ off a single point can be constant. Otherwise the annihilator of the image contains a nonzero vector supported on a singleton, impossible since the image contains $1$.

After division of the columns by the weights the equation matrix has rows $1,a$ and the $m-2$ distinct characters. On deleting any one point the square determinant is a nonzero Laurent polynomial. Assign the nonzero exponents to different points leaving two points with different $a$ values. The corresponding monomial has coefficient their nonzero difference, up to sign. This shows in particular that $\beta(P)$ can be normalized to one, and that this normalization works for **every** variation of $z_P$ once the other points are general. For a different distinguished row or column the normalized exponent set differs. Adjoin any new exponent. The same argument on all $m+1$ points gives a nonzero determinant, so the two B lines are distinct.

**B versus C.** Hold all parameters off one point $P$ general. Translate the exponents for the C pair so that its two columns are $1,r$. Write $t_l$ for the other columns. At $P$ the values $r(P),t_l(P)$ vary independently on the torus. Choose the multiplier $v$ with $v(P)=0$ and $u$ with $u(P)=1$. The first is fixed up to scalar. The second can be chosen affine linear in $r(P),t_l(P)$ by solving the multiplier equations off $P$, since those $m-1$ rows there have full rank. Write $v_1,v_r,u_1,u_r$ for the four lifts. The two $v$ lifts are independent of $z_P$.

For general off-point values, $v_1$ and $v_r$ are a general pair up to common scalar in $L_m(-P)$, meaning sections of $\mathcal O(mO-P)$. Indeed prescribe two general such sections. Their values away from $P$ determine the ratios $r$. The remaining $m-3$ columns can be chosen to complete $1,r$ to a basis of the hyperplane on the other $m$ points annihilated by $\lambda v_1$. This realizes the prescribed pair and proves dominance. The line bundle has degree $m-1\ge4$ and is generated by its sections by Riemann–Roch. Thus the two sections have no common zero in that bundle and both have nonzero first derivatives at $P$ as functions.

At $P$ the numerator of C vanishes. Using a local parameter gives
$$
                  C(P)=(v_r'(P)-r(P)v_1'(P))/h'(P).
$$
Set $r(P)=v_r'(P)/v_1'(P)$. We can still make C a nonzero function. Vary one $t_l(P)$. The change $w$ in $u$ vanishes at $P$ and is independent of $v$ since its pairing with that column changes. Its lifts $w_1,w_r$ lie in the same $L_m(-P)$. If $w_1 v_r-v_1w_r=0$, the ratios $w_1/v_1=w_r/v_r$ define a regular function everywhere by the absence of common zeros. This would make $w$ proportional to $v$. Thus the variation is nonzero. We have specialized C to a nonzero label vanishing at $P$ while every B label remains nonzero there. A projective equality on a dense open would persist here by vanishing of the cross products. This rules it out. No independence of parameter sets for the two compared lists was assumed.

The B line is nonconstant as $z_P$ varies by its equations and the normalization $\beta(P)=1$. Thus independent centres introduce no cross equalities involving B. This proves the central separation lemma.

## 3. Adding the exterior labels

For each of the $m$-lists at $h$ scale the point values simultaneously into the evaluation hyperplane of $L_m$. The scaling is unique projectively. Take the lifted basis $v_1,\ldots,v_m$ and put
$$
                        H_i=h+c_i v_i
$$
with independent general nonzero $c_i$ for each occurrence in each frame. This realizes the required columns at $h$. Each single frame is general. Indeed arbitrary general basis lines in $L_m$ give the normalized array by evaluation, and their scales recover general differences of monic functions. Choose $h$ generally as well.

For a B label on the all-exterior face $F$ with pair $i,j$, vary $c_l$ for $l\notin\{i,j\}$. This changes the hyperplane spanned by the exterior functions, leaving the difference $H_j-H_i$ fixed. In fact $h,H_1,\ldots,H_m$ are a basis of $L_{m+1}$, so the varying span runs through a pencil. Modulo the line of the difference the hyperplanes remain distinct. The corresponding common scalings on its divisor are distinct projectively by uniqueness, and multiplication by the fixed unit $H_i$ stays injective. Hence B varies. Every label in other frames and every central detector stays fixed. Within the same frame the required separation is [the shared-face separation](SHARED-FACES.md#2-why-a-pair-can-be-detected). This proves condition 1 and completes the generic construction.

## 4. What the argument requires

The monomial hypothesis is sufficient for the central comparisons, and is dispensable if the actual tests of §1 hold. Exterior determinants can be used again in a later step provided the subtraction at the current step is justified with **all** remaining contributions included. Individual openness of each row gives no automatic separation across an arbitrary prepared chain. The proof does not give a procedure making all its exterior labels private. In particular we cannot replace a prescribed set of columns by independent variables and then specialize a filling without proving that the given identifications and every needed open condition survive.

## 5. A four-cube with incompatible representatives

Run

~~~sh
python3 -IB roadmap/translated_gluing.py --full --engine ../Riemann-Encabulator-2
~~~

Use $y^2=x^3+17$, $h=(x^2-4)(x-4)$ with the six split points in [the replay](translated_gluing.py). The four parameters at the first two points are $(1,1,1,1)$ and $(2,3,5,7)$, respectively. Follow the cumulative products of the four directions in every order, starting with the identity column. Use the permutation sign. The five exponents on each path are affinely independent. Normalize the resulting arrays at $h$, lift to $L_5$ and add separate multiples to $h$ as in §3.

| Test | Result |
|---|---:|
| Frames and distinct exterior determinants | 24 and 120 |
| External four-column rows | 600 |
| Distinct shared central rows | 60 |
| Rank of central incidence over $\mathbb Q$ | 23 |
| Lower label occurrences counting one per unordered pair and output | 5,760 |
| Isolated exterior B labels and distinct central B labels | 240 and 240 |

Every central row occurs twice. Neighbouring transpositions match the same unscaled columns after deleting the changed partial product. Moving the first factor to the end also pairs the opposite faces, but requires translation by that factor. Following the adjacent swaps fixes a common translation while the last match changes it. The ratio at the second point makes this change nontrivial. Thus no simultaneous choice realizes all the indicated matches as equal columns. Prime valuations of that same ratio give fourth exterior coefficient 24 in the signed sum, using the [torus convention](TORUS-CYCLES.md#5-a-nonzero-wedge-with-incompatible-representatives).

The script checks pointwise scalings over the rationals. Good reduction verifies nonvanishings, distinct lower labels and the flag tests. Equal central rows are identified by their actual rational ratios. [RE2](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d8aec001050055fcd77eca3ce668f6d3580a2c91/verification/check_relative_image.py) reconstructs the 600 exterior rows with zero central output. All 24 evaluations are necessary in this pool by their private rows. This example verifies the incidence and separation calculations. It is not asserted to represent a nonzero motivic class.
