# Finite companion reductions via degree-two functions

26 December 2026 · Research proof for review · [Marked pairs](MARKED-PAIRS.md) · [Finite moving theorem](COMPANIONS.md) · [Two tests](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation)

Work over $k=\overline{\mathbb Q}$ with $T=E(k)$, using rational coefficients. All chains in this note are **finite**. Use translation coinvariants followed by odd inversion, denoted together by $F$. We describe the first test by a complex of points with scalar labels. It incorporates the cancellation on each individual marked fibre of each pencil.

The new differential is alternating deletion. The conditions on its degree-five generators are explicit interpolation conditions by degree-two rational functions. In §4 we compute what happens if one admits arbitrary labels in every degree. That larger complex detects a mixed term $(T\otimes\mathbb Q)\otimes_{\mathbb Q}(k^\times\otimes\mathbb Q)$. The [full tensor calculation](FINITE-LIFT.md) now kills this term modulo rectangles. Replacing unrestricted fillings by the required ones remains open.

## 1. Labelled lists

In degree $n$ take ordered lists of $n$ points $x_i$ of $E$, with labels $\lambda_i\in k$. Use alternating signs on positions. In addition distinguish a position, linearly with coefficients in

$$
                    \mathbb Q^n/\mathbb Q(1,\ldots,1).
$$

Thus the sum over all choices of distinguished position is zero. Write the distinguished entry after a vertical bar. The differential deletes a position with sign $(-1)^{i-1}$, dropping its coefficient, so deleting the distinguished position gives zero on that generator. Use lists up to simultaneous affine change $\lambda_i\mapsto A\lambda_i+B$, $A\ne0$.

Distinct points must have distinct labels. Allow a point twice, with the same label, supplying also a nonzero first derivative of the label there, a covector on the tangent line. This derivative scales by $A$, is transported on changing the point by translation or inversion and is forgotten when one copy is deleted. Allow no higher repetitions. Two double points would give zero by alternation since some repeated pair avoids the distinguished position. Use the same convention for the empty list, whose coefficient space is zero. Apply $F$ to these chain spaces.

Call the resulting complex $C^{\rm all}$. Use its subcomplex $C^{(2)}$ spanned by lists on which all labels, including derivatives, come from **one** degree-two function $f$ regular at the entries. The function itself is forgotten. Before forgetting it let $\widetilde C^{(2)}$ retain the pole divisor $U$ up to the same simultaneous operations on all entries.

Indeed a pair $U$ determines the function up to affine transformation. By Riemann–Roch $H^0(\mathcal O(U))$ has dimension two with one-dimensional constant subspace, and a nonconstant member $f_U$ has pole divisor exactly $U$. Its fibre involution is $x\mapsto p-x$ for $p=s(U)$, since the divisor of every fibre has sum $p$. In particular the derivative at $a$ is zero precisely for $2a=p$ away from the poles. For fixed $U$ the permitted lists therefore consist of points off $U$ with no two positions summing to $p$, including equal positions in that test.

**Exactness before forgetting $U$.** In list degrees $n\ge3$ the complex $\widetilde C^{(2)}$ is exact. Fix $U$ temporarily without the signed quotient. Start both of the following complexes in degree one.

- Ordinary alternating lists $A$ without a distinguished position are exact in degrees at least two by coning at a fresh point. Lists with repetitions vanish here.
- Lists $M$ with a distinguished position, before the diagonal relation, are exact even in degree one. Cone by prepending a fresh point with the old distinguished position retained. The deletion formula gives the identity on cycles.

Both cones use the label of $f_U$ and avoid the finitely many forbidden points. The diagonal map $A\to M$ summing over all distinguished positions is an injective chain map and its cokernel is the desired complex. This remains true at repeated entries by rational averaging over permutations. The homology sequence gives the assertion. This argument avoids assuming that a cone on marked lists preserves the diagonal relation. Now use one representative per orbit of $U$ and signed averaging over the finite stabilizer.

## 2. Pencils and companions from labels

Fix a nonzero invariant differential $\omega$. Let $Z$ be the divisor of the entries of a list, and take a tuple of labels including the prescribed first derivatives, considered as a function $\lambda$ on the finite scheme $Z$. The functional on $H^0(\mathcal O(Z))$ given by

$$
             h\longmapsto
     \sum_{x\in\operatorname{supp}Z}\operatorname{res}_x(\lambda h\omega)
$$

determines $\lambda$ modulo constants, and its projective class determines it modulo affine change whenever it is nonzero. Indeed the space of principal parts with poles bounded by $Z$ pairs perfectly with functions on $Z$ by the local residue pairing, including double points. The image of global sections in principal parts is exactly the annihilator of constants by the residue theorem and Riemann–Roch. Changing $\omega$ by a scalar leaves the projective class unchanged.

**Three entries.** Put $Z=[a]+[b]+[c]$. On labels from $f_U$, the kernel is the cubic pencil $P$ of $B_U(a,b;c)$ in [MARKED-PAIRS §2](MARKED-PAIRS.md#2-one-row-changes-and-companions). It contains constants and the section cutting out $U+[s(Z)-p]$. Indeed for the latter section $h$, multiplication by $f_U$ has poles only on $Z$. These two independent sections give the whole kernel since the labels are nonconstant. Consequently for this fixed triple, equality of pencils is exactly equality of affine label classes.

**Four entries.** Use the order $(a,b,d,c)$, with the last position distinguished and $a,b,d$ distinct. All nonzero generators have this form up to ordering. Two distinct pole pairs $U,V$ realize the same labels exactly when they are companions in [MARKED-PAIRS §2](MARKED-PAIRS.md#2-one-row-changes-and-companions).

First align their functions by an affine transformation. The difference has zeros containing $Z$, with multiplicity two at a repeated entry, and poles bounded by the maximum of $U,V$. Since it is nonzero, degree forces disjoint pole pairs, zeros exactly $Z$ and poles $U+V$. Hence $s(U)+s(V)=s(Z)$. The sums are distinct. Otherwise both functions are coordinates on the same degree-two linear series and differ by a projective transformation fixing at least three distinct values. That transformation is the identity. By the three-entry calculation the pencil through $\{a,b,c\}$ is common, and the fibre completing $V$ there is $V+[p-d]$, recovering the companion formula.

Conversely companions give the same pencil on each three-entry deletion, by the simultaneous replacement in that section. The affine label classes therefore agree on these triples. For four distinct entries align on two entries, then match the remaining two using triples containing those two fixed entries. For a repeated point align the value and derivative at that point and use both triples containing its two copies. This proves the equivalence. If $s(Z)=2p$ there is just the one realization and no transfer to a distinct pair.

## 3. The finite first test

Use $L,n,j,R_0,R_1$ of [MARKED-PAIRS §6](MARKED-PAIRS.md#6-the-resulting-test). Write $d$ for the marked single deletion retaining the pencil, as in [COMPANIONS §1](COMPANIONS.md#1-splitting-with-exclusions). There is an isomorphism

$$
             H_4(C^{(2)})\ \simeq\
             \frac{L\cap\ker n\cap\ker(dj)}{R_1}.             \tag{1}
$$

To see this identify the following groups, writing only point entries and the distinguished **position** in the notation on the left.

- In $\widetilde C^{(2)}_2$, send $[a,c\mid 2]_U$ to $(U,\{a,c\})$ in the ordered residual-pair space. Reversing the entries and again distinguishing the second changes neither side. This gives an isomorphism, also for $a=c$.
- In $\widetilde C^{(2)}_3$, send $[a,b,c\mid 3]_U$ to $B_U(a,b;c)$ in $L$. For fixed $U$ and second complete fibre the three choices of centre give the three differences of markings with cyclic sum zero. If two entries coincide there is just one independent difference. A triple point has no difference and needs no generator. Distinct groups of data have separate ordered coordinates. This gives an isomorphism and deletion corresponds to $n$.
- In $C^{(2)}_3$ send the analogous generator to $(P,\{a,b,c\};a)-(P,\{a,b,c\};b)$, where the semicolon indicates the mark. This map is injective by §2 and the same difference calculation. Thus forgetting $U$ in degree three is exactly the test $dj$.

These identifications respect stabilizers and signs. For example, before the signed quotient the last map admits a retraction on its image by taking the zero-sum part of each marking vector, retaining only the underlying triples and pencils that occur. This is equivariant.

Lift a four-chain to $\widetilde C^{(2)}_4$ and take its differential there. On $[a,b,d,c\mid4]_U$ this gives precisely the star $E_U(a,b,d;c)$. By §2 the ambiguity on forgetting the chosen realization consists exactly of the companion differences, giving $R_1$ after deletion. Indeed the kernel of forgetting the choice is generated by differences of choices, also after passing to coinvariants by right exactness. A cycle maps into the numerator of (1). Conversely every member of that numerator lifts by exactness in degree three and becomes a cycle on forgetting $U$. If its class modulo $R_1$ vanishes, adjust the lift by differences of choices to obtain a cycle before forgetting $U$, hence a boundary by exactness in degree four. Every boundary downstairs has zero class because a five-chain can itself be lifted. This proves (1).

In particular, let $H'$ consist of the classes in (1) with $j\ell\in\operatorname{im}\rho$, and let $H_0$ be the image of $R_0$. These conditions are well-defined since $jR_1=\rho(\ker\delta)$ and $jR_0=0$. The first obstruction group in [PAIR-COMPLEX (3)](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) is precisely $H'/H_0$ by [MARKED-PAIRS (3)](MARKED-PAIRS.md#6-the-resulting-test) and $d\rho=0$. Thus the entire first test can be carried out with alternating deletion on scalar-labelled lists, using the stated input and rectangle conditions.

## 4. Homology with unrestricted labels

For comparison there is a natural isomorphism

$$
 H_4(C^{\rm all})\ \simeq\
      (T\otimes_{\mathbb Z}\mathbb Q)\otimes_{\mathbb Q}
                    (k^\times\otimes_{\mathbb Z}\mathbb Q).          \tag{2}
$$

We give details using rational group homology of discrete groups. Write $G=T\times\operatorname{Aff}_1(k)$. First take the complexes $A,M$ from §1 with unrestricted labels, **before** imposing $G$ or inversion. Their short exact sequence with the distinguished-position quotient stays exact on taking $G$-coinvariants and the odd part. In each degree one can retract the diagonal by averaging the position coefficients, equivariantly.

**Distinguished lists.** Take the distinguished entry first. Its point and scalar label can be normalized to $(0,0)$ by $G$. Its stabilizer is $k^\times$, acting by scalar multiplication on remaining labels and derivatives. For $n\ge2$ the normalized lists before this stabilizer quotient form projective modules for $k^\times$. A stabilizer of the remaining entries is trivial since their points are distinct, and either a nonzero scalar label or a nonzero derivative is present. If there is a second copy of the first point, its derivative belongs to the data until this second copy is deleted. Other repetitions vanish by alternation. Up to the common sign of the deletion on the remaining positions, the resulting complex is an augmented resolution of $\mathbb Q$ with $n=2$ in resolution degree zero. Cone a finite cycle at a fresh point with a fresh nonzero label, also for lists with derivatives.

Consequently $H_n(M_G)$ for $n\ge3$ is $H_{n-2}(k^\times,\mathbb Q)$. Inversion acts as the identity on this homology because it fixes the normalized entry, commutes with the stabilizer and lifts the identity on the augmentation. The comparison theorem for resolutions applies also to the action negating the derivative at the normalized point. Thus the odd part vanishes. The short exact sequence identifies $H_4(C^{\rm all})$ with $H_3(A_G)^-$.

**Ordinary lists.** Put $I=\ker(A_1\to\mathbb Q)$ using the augmentation. The complex from $A_2$ upwards is a projective resolution of $I$, again by fresh coning. Indeed repetitions vanish, and a stabilizer is finite since a translation is determined by the image of one entry and an affine change by the images of two distinct labels. The modules induced from these finite stabilizers with orientation signs are projective over $\mathbb Q$. Hence $H_3(A_G)=H_1(G,I)$. By Shapiro's lemma $H_i(G,A_1)=H_i(k^\times,\mathbb Q)$ since $A_1$ is the permutation module of the orbit of $(0,0)$. These terms again have trivial inversion action. Taking the odd part of the homology sequence for $I\to A_1\to\mathbb Q$ gives

$$
                 H_1(G,I)^-\simeq H_2(G,\mathbb Q)^- .
$$

By the rational Künneth formula the only odd summand on the right is the tensor product of the two first homology groups. Indeed inversion acts trivially on the affine factor and by $+1$ on $H_2(T,\mathbb Q)=\bigwedge^2(T\otimes\mathbb Q)$. The affine group has abelianization $k^\times$, as commutation with multiplication by two gives every additive translation. This proves (2).

## 5. Computing the mixed tensor

The following formula tests exactly whether a cycle from (1) bounds with unrestricted labels. In an ordinary labelled triple $i,j,k$, put

$$
 \begin{aligned}
 Y(i,j)&=(x_j-x_i)\otimes(\lambda_j-\lambda_i),\\
 J(i,j,k)&=Y(i,j)+Y(j,k)+Y(k,i).
 \end{aligned}
$$

The second tensor factor is written multiplicatively as an element of $k^\times$ before rationalization. Here the points are distinct. Reversing an edge negates $Y$ since $-1$ is torsion in $k^\times$. The sum $J$ is unchanged by affine change of the labels because the three point differences sum to zero. It respects translations and odd inversion, and it kills the ordinary boundaries of four-lists by edge cancellation.

On $H_3(A_G)^-$ this is an isomorphism to the tensor product of (2). Here is a chain verification to specify the normalization. For nontorsion $u\in T$ and $s\in k^\times$ of infinite order take commuting elements

$$
             g=(u,s),\qquad h=(u,s^2)
$$

using dilations in the affine factor. At $o=(0,1)$ the two ordinary triples

$$
               [o,go,gho]-[o,ho,gho]                          \tag{3}
$$

are allowed and give a cycle after taking coinvariants. Their $J$ value is $u\otimes s$. Indeed the first edges have scalar differences $s-1,s^2-1$ respectively and the second edges have differences $s(s^2-1),s^2(s-1)$.

For clarity, these cycles realize the connecting map of §4 on commuting pairs up to a common orientation sign. Use the usual free resolution for the two generators of $\mathbb Z^2$ acting by $g,h$. The top differential sends the square to $(1-h)e_g+(g-1)e_h$, and the edges have boundaries $g-1,h-1$. Lift the augmented generator to $o\in A_1$, the two edges to $[o,go],[o,ho]\in A_2$, then the square to (3). Its ordinary boundary is exactly the required edge combination. This computes the connecting map by lifting into the resolution of $I$ after the augmentation lift. Equivalently, compose a free resolution of the trivial $G$-module into $A_1$ in degree zero by a lift of augmentation, and in higher degrees into $A_2,A_3,\ldots$ by successive boundary lifts. This gives the connecting map by dimension shifting. Restrict along $\mathbb Z^2\to G$ and compare with its free resolution. The lifts agree up to homotopy by exactness of the augmented list complex and freeness of the source. Thus one may use precisely the lifts just displayed.

The mixed component of this commuting pair in the Künneth formula is $u\otimes s^2-u\otimes s=u\otimes s$. These pure tensors span. After odd projection the other components vanish, proving the assertion for $J$.

**Formula on stars.** Represent $\ell$ in (1) by a sum of stars and compute for each one

$$
           E_U(a,b,d;c)\longmapsto
           \tfrac13 J\big((a,f_U(a)),(b,f_U(b)),(d,f_U(d))\big).
                                                               \tag{4}
$$

Sum with the given coefficients. Indeed lift the corresponding four-cycle to $M_G$ with the centre distinguished. Its boundary is diagonal by the cycle condition. To obtain the connecting class in $A_G$ take the average of the three position coefficients in this boundary. For one star this is one third the ordinary sum of the three triples $(a,b,c),(b,d,c),(d,a,c)$ with labels from $f_U$. On applying $J$ all edges through $c$ cancel. If $c$ repeats an arm, two of these triples are zero, and the remaining triple gives the same formula by cyclic permutation. Thus (4) computes the image of (1) in (2), and vanishing of the total is **equivalent** to a finite filling in $C^{\rm all}$.

**Torsion case of the relaxed test.** Suppose each term of $w=\rho h$ has its six points in some translate of the torsion subgroup, and $qw=0$. There is then a representative of its first obstruction with zero mixed tensor. Translate each term to torsion points. The splitting and star construction of [MARKED-PAIRS §§4–5](MARKED-PAIRS.md#4-splitting-the-error-with-zero-residual-totals) use only sums, differences, transport between equivalent finite lists, and auxiliary points outside finite exclusions. The auxiliary points can all be torsion since the torsion subgroup is infinite. Transports between such representatives preserve torsion. Every point difference in (4) then vanishes after rationalization. This gives a finite filling with arbitrary labels for such a representative, without asserting that its five-lists admit degree-two interpolation.

## 6. What remains with finite support

Write $\Phi$ for (4) on $H_4(C^{(2)})$. There is a short exact sequence

$$
 0\longrightarrow
 \frac{H'\cap\ker\Phi}{H_0\cap\ker\Phi}
 \longrightarrow \frac{H'}{H_0}
 \longrightarrow \frac{\Phi(H')}{\Phi(H_0)}
 \longrightarrow 0 .
$$

This follows by subtracting an element of $H_0$ when the tensor lies in $\Phi(H_0)$. The [comparison loop with arbitrary evaluation points](FINITE-LIFT.md#2-prescribing-a-scalar) proves the right quotient is zero. What remains here is the interpolation constraint on a finite unrestricted filling, again allowing rectangles. The second test of [PAIR-COMPLEX](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) is separate.

## 7. A nonzero rectangle tensor

In fact $\Phi(H_0)\ne0$. Thus $dj\ell=0$ alone cannot force the tensor to vanish, even when $j\ell=0$. We exhibit a loop of comparisons from [MARKED-PAIRS §4.2](MARKED-PAIRS.md#42-twelve-rectangles-suffice).

Embed $k$ in $\mathbb C$, write the elliptic curve as a complex torus, and use the real functional $\log|\cdot|$ on the second tensor factor. Write $L(x)=\log|\sigma(x)|$ for the Weierstrass sigma function on the covering plane. Use additive lifts throughout each computation. Products of a point with a real number below mean tensors in $T\otimes_{\mathbb Z}\mathbb R$, projecting the point to the curve.

For each reduced $U=\{v,w\}$ normalize $f_U$ to have residues $1,-1$ with respect to the uniformizing differential, up to simultaneous sign. Use any additive constant. This normalization works with translations and reflections. For a double pole normalize the leading coefficient instead. Changes from algebraic normalizations do not affect (4) since the sum of the three point differences is zero. On an ordered marked pair with second complete fibre $\{a,b,c\}$ and selected point $a$ use the value

$$
 \Omega=\sum_{y=b,c}(y-a)\log|f_U(y)-f_U(a)| ,
$$

taking a zero summand for $y=a$. This defines a linear functional with tensor values. Its value on a star is twice the real image of $J$ in (4), by cancellation of the terms through the centre. Thus $\Omega/6$ computes the real image of $\Phi$ on the numerator of (1). We can also evaluate it before cancellation on individual symmetric rectangles.

Use the notation $e_t(a,b)$ of the cited comparison. On the symmetric rectangle with residual expression
$e_t(a,b)-e_t(a,d)-e_t(c,b)+e_t(c,d)$, choose lifts with $a+b+c+d=3t$. Then $\Omega/6$ is $-1/2$ times the same four-term combination of

$$
 \begin{aligned}
 D_t(a,b)&=b h(a)-a h(b)+(b-a)g(a+b),\\
 h(x)&=L(x)-L(t-x),\qquad
 g(x)=L(2t-x)-L(t-x).
 \end{aligned}
$$

To check this, write $F=\{0,a,c\}$ and $G=\{t,t-b,t-d\}$. On $G$ the two functions with pole pairs $\{0,a\},\{0,c\}$ differ by an affine transformation by §2. The log absolute ratio of their differences, first over second, is
$$
     C=L(a)-L(c)+\sum_{z\in G}(L(z-c)-L(z-a)).
$$
Indeed $f_{\{0,a\}}(x)=\zeta(x)-\zeta(x-a)$ up to constant and sign, with $\zeta=\sigma'/\sigma$. Its difference at $x,y$ is up to sign
$$
 \frac{\sigma(a)\sigma(x-y)\sigma(x+y-a)}
 {\sigma(x)\sigma(x-a)\sigma(y)\sigma(y-a)} .
$$
Both sides as functions of $x$ are elliptic with the same divisor, and the residue at zero fixes the sign. Use any two entries of $G$ and $s(G)=a+c$ in the chosen lifts.

The ordered rectangle therefore contributes $3(d-b)C$ to $\Omega$, by subtracting the rows marked at $t-d$ and $t-b$. Its exchange contributes $3(a-c)C'$ where $C'$ exchanges $(a,c)$ and $(b,d)$ in $C$ by reflection in $t$. To see the displayed expression for $D$, put $f(x)=L(2t-x)$. Then

$$
 C=h(a)-h(c)+f(a+b)+f(a+d)-f(c+b)-f(c+d).
$$

Use $f(x)-f(3t-x)=g(x)$ to expand $(b-d)C-(a-c)C'$. This gives the claimed four-term combination. We will use only generic choices for which all four positions are distinct and all sigma arguments are off the lattice.

Compare $e_t(a,b)$ to $e_u(a,b)$ by the two triangle sums in [MARKED-PAIRS §4.2](MARKED-PAIRS.md#42-twelve-rectangles-suffice). Take $r=t-u$ upstairs. The tensor of the six rectangles for this difference is $-1/2$ times

$$
 D_t(a,b)-D_u(a,b)-\Delta(t,u;a)+\Delta(t,u;b),
 \qquad \Delta(t,u;x)=D_t(x,r)-D_u(x,-r).
$$

Indeed $D$ is skew and the three Hamiltonian sums recover the triangle sum by ordinary linear combination. Use the same lifts on all four positions for those Hamiltonian sums, choosing the fourth by the exact sum upstairs. The intermediate identity between residual pairs requires no rectangle.

Now sum the three comparisons along $t,u,v,t$, fixing $a,b$. The result belongs to $R_0$ since its ordered residual totals telescope. Take $a,b,u,v$ generic torsion points, then vary $t$. The conditions of the three comparisons and distinctness of the positions exclude only finitely many values after choosing the torsion points generically. Indeed the four positions for a comparison from $t$ to $u$ are

$$
 (a,b,t-u,2t+u-a-b),\qquad (a,b,u-t,2u+t-a-b)
$$

and similarly for the other two comparisons. All forbidden equalities are nontrivial integral linear conditions, avoidable first for those independent of $t$ and then for the rest.

For torsion $x$ direct substitution gives
$$
 \Delta(t,u;x)=
 2(t-u)\big(L(x)+L(t+u-x)-L(t-x)-L(u-x)\big).
$$
The comparison $u,v$ thus contributes zero to the sum of the $\Delta$ terms. Cancelling the $D$ terms around the loop leaves the real tensor

$$
 t\left(
  \log\left|
    \frac{\sigma(t+u-a)\sigma(t+v-b)}
         {\sigma(t+u-b)\sigma(t+v-a)}
      \right|
   - L(u-a)+L(v-a)+L(u-b)-L(v-b)
 \right).
$$

The ratio is elliptic in $t$ by the sigma transformation law since the shifts have equal sums. It has a pole at $t=b-u$ for the generic choices above. Choose a nontorsion algebraic $t$ sufficiently close to that pole, avoiding the finite exclusions. Such points are dense by translating the dense torsion subgroup by one [nontorsion algebraic point](PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift). The real coefficient is nonzero and so is the tensor. This proves $\Phi(H_0)\ne0$ by a real functional. The [multiplicative refinement](FINITE-LIFT.md) proves $\Phi(H')=\Phi(H_0)$.
