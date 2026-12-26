# A six-term cocycle for the one-pair step

26 December 2026 · [One-pair triangles](ONE-PAIR.md) · [Translation law](TRANSLATION.md) · [Configuration homology](../campaign6/Comparison.md)

Fix an irreducible quadratic $B$ over $k$, and let $K=k(\theta)$ be its residue field. The [purely inseparable case](TRANSLATION.md) is already solved. Assume $K/k$ separable, in arbitrary characteristic. Write $\bar x$ for the nontrivial conjugate of $x\in K$ and
$$
 \arg:K^\times\to A=K^\times/k^\times
$$
for the quotient map, written additively. Retain the rational symbol quotient $U$ and the triangle $\tau$ of [the one-pair calculation](ONE-PAIR.md).

For $j\ge1$ put
$$
 P_j(K)=\left(\bigwedge^j\mathbb Q[\mathbb P^1(K)]\right)_{\mathrm{PGL}_2(K)},\qquad
 D(K)=\ker(d:P_5\to P_4)/dP_6
$$
with $d$ the alternating deletion of one entry, starting with positive sign. Superscript $-$ denotes the minus eigenspace for conjugation.

**Theorem.** The one-pair triangles for $B$ define a linear map $D(K)^-\to U$. If this map is zero then the [odd-function criterion](ONE-PAIR.md#3-a-sufficient-condition-for-closedness-to-eliminate-these-triangles) holds for $B$. In particular this proves the one-pair step for every finite field, with no bound on its size.

[The correction theorem](CORRECTION.md) identifies the image with the closed classes represented at this centre. The proof of the six-term identity uses only the one-pair relations and elementary geometry. The argument does not establish that the map is zero in general. In characteristic zero, assuming the vanishing of the source for every quadratic extension would assume the relative weight-two vanishing problem itself.

## 1. Five points

Call any projective image of $\mathbb P^1(k)$ in $\mathbb P^1(K)$ a circle. A triple of distinct points determines a unique circle, by sharp triple transitivity over each field. Circles through infinity are the affine $k$-lines in $K$ with infinity added.

Define $T$ on ordered five-tuples in $\mathbb P^1(K)$ to be zero on repetitions or when four points lie on a circle. Otherwise carry the first point to infinity, and write the other four as $x_0,x_1,x_2,x_3\in K$. Put
$$
 d_{ij}=\arg(x_i-x_j),\qquad
 X=\{d_{02},d_{13}\},\quad Y=\{d_{03},d_{12}\},\quad Z=\{d_{01},d_{23}\}.
$$
These are collinear points of the plane of binary quadratics. Indeed, identify linear forms with $K$ by evaluation at $\theta$ and use the identity
$$
 (x_0-x_2)(x_1-x_3)-(x_0-x_3)(x_1-x_2)
 =(x_0-x_1)(x_2-x_3)
$$
in the symmetric square of the vector space $K$. Two different pairs cannot share a direction, since that would give three collinear affine points. Also $\Sigma X\ne\Sigma Y$, since equality would give a $k$-valued cross ratio and hence a circle through the four affine points. Thus we can set
$$
 T(\infty,x_0,x_1,x_2,x_3)=\tau(X,Y,Z).
$$

This does not depend on the chart taking the first point to infinity. An affine change over $K$ adds a common label to all directions, and $\tau$ is invariant under that change by [translation invariance](TRANSLATION.md), using $\tau(X,Y,Z)=B_{-t}(X,Y)$ for $t\in Z$. Thus $T$ is projectively invariant. It changes sign under conjugation by the reflection law. It is alternating in the last four slots since each transposition exchanges two of the three opposite pairings.

To check the first two slots, normalize to $(\infty,0,1,u,v)$. Write
$$
 A_0=\arg u,\quad B_0=\arg v,\quad C_0=\arg(1-u),\quad
 D_0=\arg(1-v),\quad E=\arg(u-v).
$$
Then $X=(A_0,D_0), Y=(B_0,C_0), Z=(0,E)$ and the two triples of [§1 of the one-pair calculation](ONE-PAIR.md#1-two-triples-of-equal-sum) are
$$
 P=(A_0,D_0,B_0+C_0),\qquad O=(B_0,C_0,A_0+D_0).
$$
After interchanging $0,\infty$ and inverting the coordinate, the last two points become $1/u,1/v$. The resulting triples are $O,P$ shifted by $-A_0-B_0$. This gives the required sign. In particular $T$ defines a map $P_5(K)\to U$.

Every triangle required by the odd-function criterion occurs here. Translate one entry of $Z$ to $0$ and use the displayed names for the other labels. The directions $A_0,C_0$ are distinct and nonzero, so there is a unique decomposition $1=u+(1-u)$ with these two directions, both summands nonzero. Likewise obtain $v$ from $B_0,D_0$. The symmetric-square identity above identifies $Z$ because it is the unique member of the pencil through $X,Y$ containing $0$. The disjointness and unequal sums exclude all circles of four points.

## 2. Four points on one circle

Put $R=d^*T$, the alternating sum on six points. It is alternating and $d^*R=0$ on seven points. Repetitions already give zero, so consider six distinct points. First suppose that four of them belong to a circle. If a fifth belongs too, every term vanishes. Otherwise normalize that circle to $\mathbb P^1(k)$ and write the remaining points as $u,v\in K\setminus k$. For finite $a\in k$ define
$$
 A_a=\arg(u-a),\qquad B_a=\arg(v-a),\qquad
 E=\arg(u-v),\qquad W_a=\{A_a-E,-B_a\}.
$$
Set $A_\infty=B_\infty=0$ and $W_\infty=\{-E,0\}$. We claim that for any three distinct $a,b,c\in\mathbb P^1(k)$ the three pairs $W_a,W_b,W_c$ are collinear, counting repetitions, and
$$
 T(c,a,b,u,v)=\tau(W_a,W_b,W_c). \tag{1}
$$
Give $\tau$ value zero on repeated vertices.

Take $c=\infty$ first. Write $A_0=A_a,B_0=B_a,C_0=A_b,D_0=B_b$, which agrees with the normalization of §1 after the affine change $a,b\mapsto0,1$. If $A_0=B_0$, then $A_0=B_0=E$ and $W_a=W_\infty$. The same holds for $b$ if $C_0=D_0$. If $A_0+D_0=B_0+C_0$, then $E=A_0+D_0=B_0+C_0$ by subtracting the two proportional products $(u-a)(v-b)$ and $(v-a)(u-b)$. This gives $W_a=W_b$. These cases cover all circles through four of these five points, so (1) holds in the degenerate cases.

In the genuine case the following two changes of distinguished occurrences prove (1). From the triples $P,O$ of §1, with extra zero $E$, distinguish $A_0,B_0$. The new triangle is
$$
 X'=(D_0,B_0+C_0),\quad Y'=(C_0,A_0+D_0),\quad Z'=(C_0+D_0,E).
$$
Cyclically order it as $(Z',X',Y')$ and choose $C_0$ from $Y'$. This presents the same value by the triples
$$
 (C_0+D_0,E,D_0+B_0),\qquad (D_0,B_0+C_0,D_0+E)
$$
with extra zero $A_0+D_0$. Now distinguish $D_0+B_0,B_0+C_0$ and cyclically put the new third pair first. The resulting triangle is
$$
 ((D_0+E-B_0,A_0+D_0),(C_0+D_0,E),(D_0,D_0+E)).
$$
Translation by $-D_0-E$ gives exactly $(W_a,W_b,W_\infty)$. All the changes used here preserve collinearity and the value by the [triangle identity](ONE-PAIR.md#2-a-triangle-on-a-line-of-split-pairs).

For finite $c$ apply $x\mapsto1/(x-c)$. For any $a\ne c$ on the original circle the new directions are $A_a-A_c,B_a-B_c$, and the new $E$ is $E-A_c-B_c$. Thus every new pair, including that for $c$ itself, is the corresponding old pair translated by $B_c$. This proves (1).

Consequently the four pairs for the four circle points lie on one line if there are at least two distinct pairs. The four terms of $R$ omitting one circle point cancel by the four-point identity for $\tau$ on that line, also with repeated vertices by alternation. The other two terms vanish. We have proved
$$
 R=0\quad\text{whenever four of the six points lie on a circle}. \tag{2}
$$

## 3. Two disjoint circles

We give the geometry of the remaining case explicitly. Identify $\mathbb P^1(K)$ with the $k$-points of the quadric
$$
 Q:\quad xy=N_{K/k}(z),\qquad (x,z,y)\in k\oplus K\oplus k,
$$
via $z\mapsto (1,z,N(z))$ and $\infty\mapsto(0,0,1)$. Projective changes over $K$ act by projective linear maps on this quadric. Indeed represent a point by the rank-one Hermitian matrix of a column $(1,z)^{\mathsf t}$ or $(0,1)^{\mathsf t}$ times its conjugate transpose and act by $H\mapsto gH\bar g^{\mathsf t}$. The standard circle is the section $z\in k$, so each circle is a smooth plane conic. Conversely any three distinct points span a plane, since this is true for $\infty,0,1$, and its section is their circle.

Group six distinct points into triples on circles $L,M$. If $L,M$ have a common $k$-point $s$, use $d^*R=0$ on the six points and $s$. In every term retaining $s$ a full triple remains, so the term vanishes by (2) or repetition. If $s$ already belongs to one triple, the original six themselves contain four on one circle. Thus $R=0$ in this case.

Now suppose the two circles are disjoint. Their planes meet on a line $\ell$ whose intersection with $Q$ is a degree-two point with residue field $K'$. There are bijections of $L(k)$ and $M(k)$ with the same additive group
$$
 A'=K'^\times/k^\times
$$
and a fixed $D\in A'$ such that two distinct labels $a,b$ on $L$ and two distinct labels $u,v$ on $M$ lie on a circle precisely when
$$
 a+b=u+v+D. \tag{3}
$$

To see this, parametrize each conic over $k$ by the degree-two Veronese map in suitable plane coordinates, using the standard circle above. Over $K'$ choose the common point of the two conics given by the residue-field embedding, and fix one coordinate vector representing it in the ambient four-dimensional space. Its preimage on each parameter line is a nonrational $K'$-point. Label a rational parameter by evaluating its vanishing linear form at that preimage, modulo $k^\times$. This is a bijection by linear independence of the two coordinates over $k$. A chord in the plane of $L$ pulls back to the product of the linear forms at its two endpoints up to a $k$-scalar. Thus its equation evaluated on the fixed ambient vector has class $a+b$ plus a constant depending only on the chosen conic parametrization and representative of the preimage. The analogous statement holds for $M$. The two chord equations restricted to $\ell$ are proportional over $k$ exactly when the two evaluations have the same class, by the same linear independence on $\ell$. This says that the chords meet, equivalently that the four points are coplanar. Subtracting the two constants gives (3). No separability of $K'$ is needed.

## 4. Elementary operations finish the six-term identity

Retain the two circles and label their points as above. Write $R(a,b,c,u,v,q)$ for the value on three points of $L$ and three of $M$. It is invariant under the replacement
$$
 b\longmapsto b'=u+v+D-b. \tag{4}
$$
Indeed, if $u=v$ both sides are zero, and $b=b'$ is immediate. Otherwise apply $d^*R=0$ to the tuple with $b'$ inserted next to $b$. Terms retaining $b,b',u,v$ vanish by (2) and (3). Terms omitting $u$ or $v$ retain four points on $L$ and vanish as well. This leaves equality of the terms omitting $b$ and $b'$. This argument includes repetitions elsewhere. The same replacement is available for any one label using any pair from the opposite triple, changing $D$ to $-D$ for a replacement in $M$.

Keep $a,u$ fixed and put
$$
 x=b-a,\quad y=c-a,\quad z=v-u,\quad w=q-u,\quad h=2u-2a+D.
$$
Reflections of $x$ from the three opposite pairs have the form
$$
 x\longmapsto h+z-x,\quad h+w-x,\quad h+z+w-x.
$$
Their compositions give addition of either $z$ or $w$ to $x$ alone. The same holds for $y$, and conversely either $x$ or $y$ may be added to $z$ or $w$. Inverses give subtractions. Hence any variable may be added to another. For example to add $y$ to $x$, add $y$ to $z$, add $z$ to $x$, undo the change in $z$, then subtract $z$ from $x$.

The first reflection followed by subtraction of $z$ gives $x\mapsto h-x$. Conjugate the operation $y\mapsto y+x$ by this reflection, then add $x$ to $y$ once more. This gives $y\mapsto y+h$. Interchanging the roles of the operations on $x,y$ gives $x\mapsto x+h$ as well. Thus $R$ is invariant under changing the sign of either $x$ or $y$ individually. Together with additions and subtractions, these operations exchange $x,y$. Indeed change $x$ to $x+y$, then $y$ to $x-y$ using the updated $x$, then $x$ to $x-y$ using the updated $y$.

The exchange interchanges $b,c$, so alternation forces $R=0$ over the rational coefficients. This proves $d^*T=0$ in all cases. In particular $T$ induces the claimed map from $D(K)^-$ since it changes sign under conjugation.

## 5. Recover the odd function from a primitive

Suppose that the induced map $D(K)^-\to U$ is zero. Then $T$ vanishes on the full kernel of $d:P_5\to P_4$, since its plus part vanishes by conjugation. Factor $T$ through $d$ and extend linearly from the image to get a map $C:P_4(K)\to U$ with $T=d^*C$. Replacing $C$ by half the difference of $C$ and its conjugate, assume $C$ changes sign under conjugation. In particular $C$ is zero on real quadruples, where here real means in $\mathbb P^1(k)$.

Identify $a\in\mathbb P^1(k)$ with $\arg(\theta-a)\in A$, with infinity labeled $0$. The function
$$
 S(a,b,c)=C(a,b,c,\theta)
$$
is an alternating two-cocycle on these labels. Indeed $T$ vanishes on the five points comprising four real points and $\theta$, and $C$ vanishes on the four real points. The subgroup of $\mathrm{PGL}_2(k)$ fixing $\theta$ acts by all translations on the labels. To verify this, use the linear action on forms by multiplication in $K$ under evaluation at $\theta$, as in [the translation proof](TRANSLATION.md#1-reflection-about-a-pair-sum). The matrix of this substitution fixes $(\theta,1)$ projectively since evaluation of every linear form is multiplied by the same scalar. Its action or inverse on the roots realizes every translation. Thus $S$ is translation invariant. Also $x\mapsto\operatorname{Tr}_{K/k}(\theta)-x$ sends $\theta$ to $\bar\theta$ and negates every label, so $S$ changes sign on simultaneous negation.

For clarity, let $\beta(a,b)=S(0,a,a+b)$ in group labels. The cocycle identity is
$$
 \beta(a,b)+\beta(a+b,c)=\beta(a,b+c)+\beta(b,c).
$$
Moreover $\beta(b,a)=-S(0,-b,-a-b)=-S(a+b,a,0)=\beta(a,b)$ by oddness, translation and alternation. As in [the two-pair calculation](TWO-PAIRS.md#3-from-four-symmetric-slots-to-a-function-of-one-label), a symmetric normalized two-cocycle with rational vector space coefficients is a coboundary. Explicitly, on $U\oplus A$ use the abelian group law $(v,a)+(w,b)=(v+w+\beta(a,b),a+b)$. Tensor with $\mathbb Q$, retract linearly onto the embedded $U$, and apply the retraction to $(0,a)$ to obtain a function $\psi$ with $\beta(a,b)=\psi(a)+\psi(b)-\psi(a+b)$. Taking its odd part preserves this formula. Consequently
$$
 S(a,b,c)=\psi(b-a)+\psi(c-b)+\psi(a-c).
$$

For $x\in K\setminus k$ there is an affine change over $k$ taking $x$ to $\theta$. Its action on the other points converts the labels $\arg(x-a)$ into $\arg(\theta-a')$ without any shift since its slope belongs to $k^\times$. Thus with
$$
 W(a,b)=\psi(a)-\psi(b)+\psi(b-a),\qquad [x]_C=C(\infty,0,1,x)
$$
we have $[x]_C=W(\arg x,\arg(1-x))$. The same holds for $x\in k\setminus\{0,1\}$ with both sides zero.

Alternating deletion now gives
$$
 T(\infty,0,1,u,v)=[u]_C-[v]_C+[v/u]_C
 -\left[\frac{v(1-u)}{u(1-v)}\right]_C
 +\left[\frac{1-u}{1-v}\right]_C .
$$
Substituting the directions of §1 yields
$$
 \begin{aligned}
 &W(A_0,C_0)-W(B_0,D_0)+W(B_0-A_0,E-A_0)\\
 &\qquad-W(B_0+C_0-A_0-D_0,E-A_0-D_0)+W(C_0-D_0,E-D_0).
 \end{aligned}
$$
Expanding $W$ and using oddness gives exactly
$$
 \Phi(X,Y)+\Phi(Y,Z)+\Phi(Z,X),\qquad
 \Phi(X,Y)=\sum_{a\in X,b\in Y}\psi(b-a)+\psi(\Sigma X-\Sigma Y).
$$
Every required triangle occurs by §1. This proves the criterion. ∎

## 6. Consequences and limits

For finite $K$, the alternating complex on $\mathbb P^1(K)$ is exact in positive degrees by coning from a point. Passing to coinvariants of the finite group $\mathrm{PGL}_2(K)$ preserves exactness over $\mathbb Q$ by averaging. Hence $D(K)=0$ for every finite field. Both primitives in §5 can be taken explicitly. Use
$$
 C(p_1,\ldots,p_4)=\frac{1}{|K|+1}\sum_{s\in\mathbb P^1(K)}T(s,p_1,\ldots,p_4),
 \qquad
 \psi(a)=\frac{1}{|A|}\sum_{b\in A}\beta(a,b).
$$
Averaging the six-term identity gives $d^*C=T$. The change of variable in the average preserves projective invariance and the conjugation sign. Averaging the cocycle identity in its last variable gives $\beta(a,b)=\psi(a)+\psi(b)-\psi(a+b)$, and negating both arguments proves oddness.

Applying the theorem to every quadratic prime, then using [the two-pair reduction](TWO-PAIRS.md) and [the degree-two theorem](DEGREE-TWO.md), gives unrestricted (G3) on all inputs of degree at most three whose fibre factors have degree at most two over finite fields.

The finite-field argument extends to algebraic extensions of finite fields. A cycle and the finitely many projective identifications witnessing its zero boundary are defined over one finite subfield, and the filling there remains valid after extension.

The same implication holds whenever $D(K)^-=0$ for all quadratic extensions in question. For example, [the configuration comparison](../campaign6/Comparison.md#4-a-second-calculation-and-number-fields) explains the number-field case independently of general Beilinson–Soulé vanishing. In general characteristic zero that comparison identifies $D(K)$ with $K_4^{(2)}(K)_{\mathbb Q}$. The six-term argument gives a specific map out of the minus part. Showing that this map vanishes without assuming that its source does is still open here. The argument does not address irreducible cubic fibres.

**Check.** Run `python3 -IB roadmap/w3_six.py` from the repository root. The [checker](w3_six.py) implements the exchange using only opposite-pair reflections, then compares the signed five faces, triangle expression and one-pair moment on independent integral labels. The geometry and the homology argument remain written proofs.

## 7. A limitation of the circle condition

Vanishing on four concyclic points by itself cannot force the obstruction to vanish. Every rational linear functional on $D(K)^-$ has a cocycle representative with that property.

Indeed extend the functional by zero on the plus part, then from cycles to $P_5(K)$ by linearity and take the anti-invariant part. Write $T_0$ for the resulting cochain. It still annihilates boundaries. Define a projectively invariant cochain on distinct quadruples by normalization,
$$
 C_0(\infty,0,1,x)=T_0(\infty,0,1,x,\bar x).
$$
A permutation of the normalized quadruple transforms the cross ratio by a word in $x\mapsto 1/x,1-x$. These two maps interchange two of the first three points and commute with conjugation. Thus $C_0$ is alternating. It is zero on a circle and changes sign under conjugation.

For four distinct rational points $a,b,c,d$ and $u\in K\setminus k$, expand $d^*T_0$ on $(a,b,c,d,u,\bar u)$. Each of the first four terms uses three rational points, so the normalizing transformation commutes with conjugation. Their sum is $d^*C_0(a,b,c,d,u)$ since $C_0(a,b,c,d)=0$. The last two terms sum to $-2T_0(a,b,c,d,u)$. Thus $T_0-\tfrac12 d^*C_0$ is zero there. It also vanishes on five rational points by anti-invariance. Projective invariance gives the assertion on every circle. Subtracting this coboundary leaves the original functional on cycles unchanged.

Any proof by this route must exploit additional information, for instance the identities of the actual cubic symbols in $U$.
