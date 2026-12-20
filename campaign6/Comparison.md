# What would a universal correction prove?

Research note, 20 December 2026. All vector spaces and homology groups in this note have rational coefficients. Fix a characteristic-zero field $F$. The result below uses a 2026 preprint as an input. Its application here is a deduction for review.

## 1. The obstruction

Let $X=\mathbb P^1(F)$, $G=\mathrm{PGL}_2(F)$ as a discrete group, $C_j=\bigwedge^j\mathbb Q[X]$ and $P_j=(C_j)_G$. Use $d$ for alternating deletion, $h_a$ for left exterior multiplication by $[a]$, $J_j$ for the kernel of projection $\pi_j$ to coinvariants and $J_j^{\rm aff}$ for the analogous affine kernel. Write $\rho(x)=1/x$. The problem is to solve
$$
dw=(h_0-h_\infty)c,\qquad w\in J_5,
$$
for all finite $c\in C_3$ satisfying $dc=0$, $c\in J_3^{\rm aff}$ and $\rho c=-c$. The ambient group is
$$
D(F)=\ker(d:P_5\to P_4)/dP_6.
$$

Put $z=h_\infty h_0c$. Since $d h_a+h_a d=1$, its boundary is $(h_0-h_\infty)c$. The term $h_\infty c$ is affine-trivial, and $h_0 c=-\rho h_\infty c$ is projectively trivial. Hence $\pi_5 z$ is closed. A projected filling $\pi_5 z=d\pi_6 u$ gives $w=z-du$. Conversely a correction makes $z-w$ literally closed, so $u=h_\infty(z-w)$ suffices. All these spaces consist of finite linear combinations.

**Surjectivity of the triangle description.** For any projected cycle choose a lift $z'$ and let $b=dz'\in J_4$. Since the affine group and $\rho$ generate $G$, telescoping $(gh-1)v=(g-1)hv+(h-1)v$ writes $b=A+e$ with $A\in J_4^{\rm aff}$ and $\rho e=-e$. Put
$$
c=\tfrac12 de=-\tfrac12 dA,\qquad
w_0=h_\infty A+\tfrac12(h_\infty+h_0)e .
$$
The three conditions on $c$ follow immediately. The first term of $w_0$ is affine-trivial and the second is anti-invariant under $\rho$, so $w_0\in J_5$. Then $b-dw_0=(h_0-h_\infty)c$. Apply the cone to $z'-w_0-h_\infty h_0c$. This proves that **the universal correction assertion over F is equivalent to D(F) = 0**. This repeats the key link from [Campaign 5 §8](../campaign5/Reduction.md) without a choice of normalizing charts.

## 2. A projective resolution

Let $M=\ker(\mathbb Q[X]\xrightarrow{\epsilon}\mathbb Q)$, with $\epsilon[x]=1$. Contraction by $\epsilon$ is $d$. Splitting off one point, or applying the cone, shows that $\ker(d:C_j\to C_{j-1})=\bigwedge^j M$ for $j>0$. Thus
$$
\cdots\longrightarrow C_6\longrightarrow C_5\longrightarrow C_4
\longrightarrow C_3\xrightarrow{d}\bigwedge^2 M\longrightarrow 0
$$
is exact. For $j\ge3$ each summand of $C_j$ indexed by a $G$-orbit of unordered sets is induced from the orientation character of the set stabilizer. That stabilizer is finite, since its permutation action is faithful by sharp transitivity on ordered triples. The character is projective over its rational group algebra by averaging. Induction and direct sums preserve projectivity here. The displayed sequence therefore computes group homology. Degree zero is $C_3$ and degree two is $C_5$, giving
$$
D(F)\simeq H_2(G,\bigwedge^2 M).
$$

## 3. Identifying the coefficient module

Use A. Kupers, D. Rudenko and I. Sierra, [The Goncharov Lie coalgebra of a field](https://arxiv.org/pdf/2606.23863), §§2.4.2 and 2.5.1–2.5.2, especially Proposition 2.14 and the passage to indecomposables.

In rank two the ordinary Steinberg module is $M$, the reduced degree-zero homology of the projective line as a discrete set. The double Steinberg module is $M\otimes M$. A nontrivial direct sum in rank two splits the space as two lines $a,b$. The product of the rank-one generators in the two factors gives the tensor square of the apartment $[a]-[b]$, up to an overall sign. All distinct pairs of lines occur. Consequently the decomposables span the symmetric tensors. Indeed choose a base line $o$ and the basis $e_a=[a]-[o]$ of $M$. The squares $e_a^{\otimes 2}$ and $(e_a-e_b)^{\otimes 2}$ generate both the diagonal and every symmetric cross term by subtraction. The quotient is canonically $\bigwedge^2 M$ with its $G$-action. The scalar center acts trivially.

Proposition 10.5(v) of that preprint, p. 102, identifies $H_2(G,\mathrm{St}^{\infty}_2(F))$ with $K_4^{(2)}(F)_{\mathbb Q}$. Combining the identifications and the usual rational motivic comparison yields
$$
\boxed{D(F)\simeq K_4^{(2)}(F)_{\mathbb Q}\simeq H^0(F,\mathbb Q(2)).}
$$
This strengthens the available comparison at the group level. There is no need to identify the resulting map with the specific semilocal map from Campaign 5. An isomorphism of groups alone would not prove injectivity of that particular surjection.

Thus a proof of the requested universal theorem gives the degree-zero, weight-two vanishing statement itself. This conclusion concerns this bidegree only. No higher-weight result is inferred.

## 4. A second calculation and number fields

There is an independent check of the obstruction. The equivariant homology spectral sequence of the full simplex on $X$ has
$$
E^1_{p,q}=H_q(G,C_{p+1})\ \Longrightarrow\ H_{p+q}(G,\mathbb Q).
$$
It is obtained by tensoring the simplicial chain complex with a free right resolution of the trivial module. The simplex is contractible. The bottom row is the projective configuration complex. For $q>0$ only columns zero and one can be nonzero, by the finite stabilizers above.

- Column zero is the homology of the affine group $F\rtimes F^\times$. It agrees with $H_q(F^\times)$. Indeed positive homology in degree $j$ of the additive group is a rational exterior power, on which the central element $2$ of the acting multiplicative group acts by $2^j$. The induced action on group homology with those coefficients is the identity by the inner-action lemma. Those rows vanish.
- Column one is the homology of the setwise stabilizer of $\{0,\infty\}$ with orientation character. This group is $F^\times\rtimes C_2$. Taking coinvariants of the finite quotient leaves $H_q(F^\times)$ for odd $q$ and zero for even $q$, since inversion acts by $(-1)^q$ before the orientation sign. On odd rows deletion is an isomorphism to column zero. On the diagonal subgroup the two endpoints differ by inversion, so the signed map is multiplication by $\pm2$.

It follows that $E^2_{4,0}=D(F)$ has no incoming or outgoing higher differential. The only other possible graded part in total degree four comes from column zero and is the image of the diagonal subgroup. The edge map from that column is induced by its inclusion through the point stabilizer. Thus
$$
D(F)\simeq\operatorname{coker}\big(H_4(F^\times,\mathbb Q)\longrightarrow H_4(G,\mathbb Q)\big).
$$
No injectivity on the left is claimed. This is the degree-four question in [P. Scholze's 2018 MathOverflow discussion](https://mathoverflow.net/questions/298336/homology-of-mathrmpgl-2f). Its broader higher-degree question is distinct.

**Number-field corollary, independent of the 2026 comparison.** Let $k$ be a number field. By A. Borel and J. Yang, [The rank conjecture for number fields](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806607672440942594-1806607672440942594-e55aa552166a5adbd0e04c526bbaba29.pdf), §§4.1 and 7, especially Lemma 7.4(a), the $k^\times$-invariant real cohomology of $\mathrm{SL}_2(k)$ has no degree-four part. In rank two its surviving positive generators come from complex places in degree three. The real Euler classes do not survive the full determinant action.

The quotient of $\mathrm{PGL}_2(k)$ by $\mathrm{PSL}_2(k)$ is the locally finite group $k^\times/k^{\times 2}$. Homology with rational coefficients in any module vanishes in positive degrees for a locally finite group by filtered colimits and finite-group averaging. The center of $\mathrm{SL}_2(k)$ is finite as well. Hence $H_4(\mathrm{PGL}_2(k),\mathbb Q)$ is the square-class coinvariant quotient of $H_4(\mathrm{SL}_2(k),\mathbb Q)$. Its real dual is the zero invariant group just computed. This proves $D(k)=0$ and gives finite corrections over $k$ itself. Any algebraic support over $\mathbb Q$ lies in one number field. Relations on that support descend since an affine or projective map matching two tuples is defined over their field of definition.

## 5. Other consequences and limits

Using §3 and [P1](../proofs/P1-theorem-A-weight-two.md), the correction property passes to purely transcendental extensions of number fields, and to fields admitting a finite extension purely transcendental over an algebraic field. The latter uses rational finite transfer. For a finite input the result applies to its field of definition, then extends by inclusion. These are existence proofs. For explicitly enumerable fields with effective equality one can enumerate increasing finite sets and solve exact systems until a certificate occurs. The vanishing results give termination there, with no numerical bound claimed.

None of these field arguments shows vanishing for arbitrary positive-genus function fields. The [support theorem](Support.md) instead exploits the shape of the input and includes cases inside such fields.
