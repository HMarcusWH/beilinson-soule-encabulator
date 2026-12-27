# Four directions on an elliptic curve

26 December 2026 · Research proof for review · [Translated boxes](TRANSLATED-BOXES.md) · [Enumeration](four_patterns.cpp) · [Rational replay](four_patterns.py)

Use the [unipotent family](MATRIX-BOX.md) on an elliptic curve $E/\overline{\mathbb Q}$ with origin $O$. First take $y$ with pole divisor $4O$ and four distinct simple zeros $P_i$. Section 7 allows repetitions. Keep the trace assumptions there, including $\tau\ne0,\pm2$. For a nonzero single label $s$ put $T=\tau+s y$. There is **no** simplicity assumption on the zeros of $T^2-4$.

**Result.** All inputs in this family with pole order at most four give zero in $K_4^{(2)}(k(E))$. The nine cases left by the nerve calculation are eliminated in §§3–6. This includes the cases where marks are nonzero three-torsion points. This assertion concerns the image in the primitive quotient. At one step it uses elliptic inversion, so it need not give a square filling of an even chain.

The later [displacement proof](TRACE-FIBRES.md) gives square fillings for the same family at every pole order without the elliptic involution.

## 1. Which translations matter?

For one label consider its translation group $\Lambda$ containing $\delta=(1,1,1,1)$. Write a projected vector as four integers modulo adding a constant to all entries. Define its spread by the maximum minus the minimum, and its cost by
$$
      c(v)=\min_{j\in\mathbb Z}\sum_i|v_i-j|
          =d+c-b-a\quad\text{for sorted entries }a\le b\le c\le d .
$$
The minimum occurs at either middle value. Only vectors of spread at most four are needed by [the nerve test](TRANSLATED-BOXES.md#1-the-intersection-calculation). They give all actual vectors in $\Lambda\cap[-2,2]^4$ by adding back the common shifts.

**Integrality even at multiple branch zeros.** Use the cover $u+u^{-1}=T$ as in [TRANSLATED-BOXES §5](TRANSLATED-BOXES.md#5-excluding-the-failed-pattern-on-smooth-elliptic-data), taking its normalization. The quadratic is irreducible since a root on $E$ would be a unit away from $O$, hence constant. For a centralizer matrix $M$ inducing a translation, write $\beta$ for its eigenvalue on the $u$-line divided by that on the other line. Thus $\beta$ has norm one and is the eigenvalue of $M^2/\det M$ on the $u$-line. We may invert it and multiply by powers of $u$. Its orders above $P_i$ are opposite. The signed list $v_i$ above $u=\lambda$ gives the translation up to an overall sign, with a common shift available using the matrix $g_s-\lambda I$.

At any point outside the marks and $O$, $M$ fixes the standard vertex, so locally it can be rescaled to an invertible integral matrix. Thus $M^2/\det M$ is invertible integral and commutes with $g_s$. The same holds for any product with powers of $g_s$ and for inverses. Each resulting matrix is $aI+b g_s$ over the local field, since $g_s$ is nonscalar. As the upper right entry of $g_s$ is the constant $s\lambda^{-1}\ne0$, both $a,b$ are integral. Its norm-one eigenvalue $a+bu$ has inverse $a+bu^{-1}$. In particular the quotient of their difference by $u-u^{-1}$ is the integral coefficient $b$, even at a multiple zero of $T^2-4$. This also applies to $\beta/u$.

**No positive cost below three.** Choose a cost-minimizing shift. At the zero of $u$ over $O$ let the order of $\beta$ be $n=0,1,2$ after multiplying by a power of $u$ and possibly inverting. Write
$$
 A=\beta+\beta^{-1},\qquad B=\frac{\beta-\beta^{-1}}{u-u^{-1}},
 \qquad A^2-4=(T^2-4)B^2.
$$
For a nonzero projected vector the pole divisor of $B$ is precisely $D=\sum |v_i|P_i$, by the integrality just proved and the distinct eigenvalues at the marks. At $O$ it vanishes to order at least $4-n$. Thus cost at most two would require cost two and $n=2$. In that case $B$ and the analogous $B'$ for $\beta/u$ both have divisor $2O-D$, hence are proportional. Writing $B'=bB$ gives $1=(1-bT+b^2)B^2$ since $2B'=TB-A$. This is impossible at a marked pole of $B$, since the nonconstant factor would have a multiple zero there while $T-\tau$ has a simple zero.

## 2. A finite enumeration of every remaining intersection pattern

Represent a projected vector by $(x,y,z,0)$ and retain the sign for which the first nonzero entry is positive. We describe why enumerating finite-index subgroups of $\mathbb Z^3$ through index 160 suffices, even if the original subgroup has infinite index.

Replace the projected subgroup by the span of all its vectors of spread at most four. If the rank is at most one, the result already follows from [the two-coordinate argument](TRANSLATED-BOXES.md#2-a-sufficient-condition-with-no-bound-on-the-number-of-zeros). Every three vectors of spread at most four have absolute determinant at most 128. Indeed each such vector is in the convex hull of the vectors in $4\{0,1\}^3$ and their negatives. Subtract the minimum from its four coordinates and express the resulting vector by its indicator level sets, then take differences from the last coordinate. Multilinearity reduces the determinant bound to $4^3$ times the maximum zero-one determinant in size three, which is two. For instance border the zero-one matrix by a top row and left column of ones, replacing its entries $a$ by $1-2a$. Subtract the top row from the others and apply the Hadamard bound $16$.

Rank three therefore gives index at most 128. In rank two let $w$ be a primitive integral normal to the plane, $g$ the index in its integral lattice and $M$ the maximum of $|w\cdot v|$ on all spread-four-or-less vectors. Then $gM\le128$ by the same determinant bound applied to two independent short generators and a maximizing vector. Indeed their cross product is an integer multiple of $g w$. Also $M\ge4$ by the coordinate vectors scaled by four. Adjoin a vector pairing to $M+1$ with $w$. This changes no short vector and gives index $g(M+1)\le160$.

Enumerate Hermite bases $(a,0,0),(b,c,0),(d,e,f)$ with $a,c,f>0$, $acf\le160$, $0\le b,d<a$ and $0\le e<c$. Retain the short projected vectors, excluding any subgroup violating §1. Remove duplicate sets and take representatives under permutation of the four original coordinates. Run the signed nerve test in each case.

    python3 -IB roadmap/four_patterns.py --full --engine ../Riemann-Encabulator-2

| Stage | Number |
|---|---:|
| Hermite bases | 2,727,626 |
| After the cost exclusion | 2,383,074 |
| Distinct sets | 43,789 |
| Permutation classes | 2,088 |
| Zero gap | 2,079 |
| Gap one | 7 |
| Gap two | 2 |

The [enumerator](four_patterns.cpp) performs only the bounded integer enumeration. The [replay](four_patterns.py) cross-checks the total count, each canonical representative and the sum of the permutation orbit sizes. It rebuilds the nerve and computes both ranks over the rationals. Encabulator B9 checks the resulting kernel coverage. The pattern numbers below are zero-based in the lexicographically sorted output. All nine exceptional sets are also listed literally in the replay for the quick check. Their additional elliptic tests are in §§3–6, including a [polynomial elimination](flex_jets.py).

## 3. At most one translation of the form $3e_i$

Six exceptional patterns, numbered 23, 25, 26, 27, 35, 36, contain such a vector. It forces $3P_i=O$ by the [single-pole calculation](TRANSLATED-BOXES.md#5-excluding-the-failed-pattern-on-smooth-elliptic-data), using §1 here for integrality in place of its simple branch hypothesis. We show that two different marks cannot have this property of their **translation group**.

Use short Weierstrass coordinates $X,Y$, with $Y^2=X^3+pX+q$. For one such mark $P$ the single-pole argument gives $n=1$ and $\operatorname{div} B=3O-3P$. Put $h=1/B$ and choose a sign of $R=A/B$ so that $T-R$ has smaller pole order than $T$. This is possible since
$$
                       (T-R)(T+R)=4(1-h^2).
$$
Here $h$ has exact pole order three, so $T+R$ has pole order four and $L=T-R$ has pole order two. Thus $L$ is a linear polynomial in $X$, and $h=\alpha(Y-mX-b)$ is a nonzero multiple of the flex tangent at $P$.

The root $x_0$ of $L$ cannot be a branch value of $X$. At a point there we have $h=\pm1$ by the product identity. At a branch point $Y$ is a parameter and $h$ has nonzero first derivative in it, so $1-h^2$ has a simple zero while $L$ has a double one. Hence there are two points above $x_0$. Their $h$-values are distinct, so are opposite. This gives $m x_0+b=0$. In particular $m\ne0$, since the tangent $Y=0$ cannot be a flex tangent here. Write $L=\ell(mX+b)$.

Now
$$
                         T=\frac{L^2+4-4h^2}{2L}.
$$
In the basis $1,X,Y,X^2$ of functions with poles bounded by $4O$, the $Y$ coefficient is $4\alpha^2/\ell$ and the $X^2$ coefficient is $-2\alpha^2/(\ell m)$. Thus $T$ determines $m$ uniquely. But a flex tangent of slope $m$ satisfies $3X(P)=m^2$, by comparing the quadratic coefficient after substituting its line in the cubic. Distinct flexes with that abscissa are opposite points and have opposite slopes, which are nonzero here. This proves the assertion and excludes patterns 27, 35 and 36.

## 4. The two-pair translations

The remaining three patterns 412, 413 and 414 contain $(0,2,2,0)$. We show this forces $y$ even under elliptic inversion, with the permutation of the marks exactly $(1\,4)(2\,3)$ in the displayed order.

Take the signed orders $(-1,1,1,-1)$ or their negatives and again normalize $n$. Then $B$ has four simple poles, one at each mark. The function $b=yB$ has no poles except possibly $O$, with pole order at most $n$. At every mark $b$ is nonzero. The case $n=1$ is impossible since it would give a single simple pole.

If $n=2$, also take $b'=yB'$ for $\beta/u$. Both $b,b'$ are affine linear in $X$. At the marks the ratio $b'/b$ takes the value $\lambda$ or $\lambda^{-1}$ according as $\beta$ has a zero or a pole on the chosen sheet. These values are distinct. Hence the ratio is a nonconstant fractional linear function of $X$ and the two points in each sign group have the same $X$.

If $n=0$, $b$ is a nonzero constant. Put $a=yA$ and write
$$
                  a^2=4y^2+b^2((\tau+s y)^2-4).
$$
At the marks $a/b$ is $\pm(\lambda-\lambda^{-1})$, with the two signs corresponding to the two groups. If the quadratic coefficient on the right is nonzero, complete its square. The product of $a$ minus and plus an affine linear function of $y$ is constant. A nonzero constant would make both factors units away from $O$, hence constant, which is impossible. A zero constant makes $a$ affine in $y$, contradicting the two signs. So the right side is linear with nonzero linear coefficient. Then $a$ has pole order two and separates the two groups by the value of $X$ again.

In both cases each sign group is an opposite pair. Thus $y$ is even by its divisor and its even pole order. In the canonical frames of [MATRIX-BOX §1](MATRIX-BOX.md#1-common-fixed-cells) the matrices are invariant under elliptic inversion. This automorphism permutes the four paths in the indicated order, preserving the initial vertices and the forward edge directions. It must preserve the short translations because it transports the centralizer. Pattern 413 fails this permutation check.

On patterns 412 and 414 the replay computes **zero odd homology** for this permutation on the already signed nerve. It uses the two equations $d_2 z=0$, $(1+\iota)z=0$, with columns $(1-\iota)d_3$. The permutation $\iota$ includes the sign of reordering the centres. It commutes with the differentials, checked on every column. This is separate from inversion of the matrix symbol, already incorporated in the nerve.

The isomorphism [TRANSLATED-BOXES (1)](TRANSLATED-BOXES.md#1-the-intersection-calculation) respects this action by its two equivariant augmentations. Thus an odd edge cycle in the single-label kernel bounds by squares in that kernel. The even part maps to zero in the primitive quotient by [elliptic inversion](TREES.md#5-a-single-bundle-in-genus-one). All connecting maps of [MATRIX-LOOPS §§1–5](MATRIX-LOOPS.md#5-the-edge-equation) are natural for automorphisms fixing $O$. This proves the claim on these patterns.

## 5. A second translation through the flex

Patterns 23, 25 and 26 all contain both $3e_P$ and $3e_Q-e_P$ with distinct marks $P=P_3$, $Q=P_2$. We prove that these two translations cannot coexist. The first fixes a normal form for $T$. The second requires a rational function with incompatible local expansions.

**Normal form.** Translate the abscissa of the flex $P$ to zero and scale the coordinates to make its tangent have slope one, using §3. Since the tangent has triple contact, the equation and the point are now
$$
                 Y^2=X^3+(X+b)^2,\qquad P=(0,b),\qquad b\ne0.
$$
Here and below $b$ denotes the new intercept. The discriminant of the cubic polynomial is $b^3(4-27b)\ne0$. In these coordinates the functions from §3 satisfy $L=\ell(X+b)$ and $1/B=\alpha(Y-X-b)$. At $X=-b$ we have $\alpha^2=-1/b^3$. Substitution in the formula for $T$ in §3 gives, with $t=\ell b/2$ and $d=t^2$,
$$
      T=t(1+X/b)+\frac{X^2-bX+b^2-2(Y-X-b)}{t b^2},
      \qquad T(P)=t+t^{-1}=\tau .                                    \tag{1}
$$
In particular $d\notin\{0,1\}$.

Let $r=X(Q)$, which cannot be zero since $-P$ is not in this fibre. From here on $s$ is a new variable, unrelated to the original single-label parameter. Set $s=(Y(Q)-r-b)/r$ and $j=r/s$. The tangent meets the curve only at $P$, so both parameters are nonzero. The cubic equation and $T(Q)=T(P)$ give
$$
   r=sj,\qquad b=-r(s+2-j)/2,\qquad d=1+s(2-j)/b,\qquad
   Y(Q)=b+(1+s)r .                                                    \tag{2}
$$
In particular $j\ne2$.

**Orders.** Take the norm-one function $\beta$ for the second translation. Invert it if necessary so that its orders on the sheet $u=t$ at $Q,P$ are respectively $3,-1$. Multiply by a power of $u$ so that at the zero of $u$ above $O$ its order is $n\in\{0,1,2,3\}$. Define $B$ anew from this $\beta$ as in §1, and set $V=B'/t$, using $B'$ from $\beta/u$. Then
$$
              \beta=uB-tV .
$$
Both $B,V$ have pole divisor $3Q+P$. At $O$ their orders are at least $4-n,n$ respectively. This uses the integrality from §1 and the orders of $u$ above $O$. We can multiply both by the same nonzero constant in the following homogeneous conditions.

Use the local parameter $z$ with $dz=dX/(2Y)$, centred at each point in turn. It exists formally in characteristic zero and is compatible with translation. At $Q$ and $P$ respectively, expand the root $u/t$ starting at one as
$$
     1+u_1z+u_2z^2+u_3z^3+\cdots,\qquad 1+w_1z+\cdots .
$$
These series are obtained by solving $d v^2-(tT)v+1=0$. Since $\beta$ vanishes at $Q$ on this sheet and at $P$ on the opposite sheet, the necessary equations include
$$
 \begin{split}
   V&=(1+u_1z+u_2z^2+u_3z^3)B+O(z) &&\text{at }Q,\\
   V&=(1-w_1 z)B/d+O(z) &&\text{at }P.                              \tag{3}
 \end{split}
$$
Only terms through the constant term are needed.

## 6. Four linear conditions and their elimination

In this section write $x(A)=X(A)+1/3$, $x_0=1/3$, $p=2b-1/3$, and abbreviate $x=x(Q)$, $y=Y(Q)$. Let $R=P-Q$ and $h=(y+b)/r=j-1$. The line through $Q,-P$ gives
$$
        x_R=x(R)=h^2-x-x_0,\qquad y_R=Y(R)=h(x_R-x_0)-b .
$$
Define $G(Z)=(Y(Z)+y_R)/(x(Z)-x_R)$. This slope has simple poles at $O,R$ with leading terms $-1/z,1/z$, respectively, and zero constant terms at both. At $O$ this follows from $x=z^{-2}+O(z^2)$ and $Y=-z^{-3}+O(z)$. At $R$ use $G(R+Z)=G(-Z)$ by collinearity. The same identity is valid if $R$ has order two. Also $G(-Q)=-h$ by the line through $-Q,-R,P$, the reflection of the earlier line through $Q,R,-P$. This remains true for a tangent since $-Q$ and $P$ have different abscissae. Its derivative is
$$
                        G'(Z)=x(Z)-x(Z-R)
$$
by the slope addition formula and $x'=2Y$, $Y'=3x^2+p$.

A function in $H^0(E,\mathcal O(3Q+P))$ vanishing at $O$ with leading term $z^{-3}$ at $Q$ has the form
$$
    F_{a,c}(A)=-Y(A-Q)-y+a(x(A-Q)-x)+c(G(A-Q)+h).
$$
Indeed $1,x(A-Q),Y(A-Q),G(A-Q)$ are independent by their poles, and the space has dimension four. Normalize the leading coefficient of $B$ at $Q$ to one. Write
$$
                 B=F_{a,c},\qquad V=F_{\tilde a,\tilde c}+C,
                 \qquad C=0\text{ if }n>0 .
$$
At $Q$ the principal part of $F_{a,c}$ is $z^{-3}+az^{-2}-cz^{-1}$ and at $P$ it is $cz^{-1}$. Thus (3) gives
$$
       \tilde a=a+u_1,\qquad \tilde c=c/d,\qquad
       c=-(u_2+a u_1)/(1-1/d).
$$
The constant terms of $F_{a,c}$ at $Q,P$ are
$$
     q(a,c)=-y-ax+ch,\qquad v(a,c)=-y_R-y+a(x_R-x)+ch .
$$
The first three positive coefficients at $O$ are
$$
 \begin{split}
     D_1(a,c)&=-3x^2-p-2ya+cr,\\
     D_2(a,c)&=6xy+(3x^2+p)a+(b-y)c,\\
     D_3(a,c)&=-4y^2-2x(3x^2+p)-4xya+(x^2-x_0^2)c .
 \end{split}
$$
They follow by the same derivatives at $-Q,-P$. The replay also substitutes the expansion of $G$ at $-Q$ into its defining equation through degree three, including its constant $-h$.

Write $\widetilde q,\widetilde v,\widetilde D_i$ for evaluation at $\tilde a,\tilde c$. The two constant equations of (3) are $L_Q+C=L_P+C=0$, where
$$
      L_Q=\widetilde q-q+cu_1-au_2-u_3,\qquad
      L_P=\widetilde v-v/d+w_1c/d.
$$
We now have four equations linear in $a$ for each $n$. The origin equations are exactly the additional vanishings required there.

| $n$ | Ordered rows to set to zero | $l$ | $m$ |
|---:|---|---:|---:|
| 0 | $L_Q-L_P,D_1,D_2,D_3$ | 2 | 20 |
| 1 | $L_Q,L_P,D_1,D_2$ | 5 | 21 |
| 2 | $L_Q,L_P,D_1,\widetilde D_1$ | 4 | 14 |
| 3 | $L_Q,L_P,\widetilde D_1,\widetilde D_2$ | 3 | 14 |

**Finite check over the rationals.** The [replay](flex_jets.py) works over $\mathbb Q(s,j)$ using (2). The divisions above require only nonzero constants and $b,d,d-1$, all nonzero throughout this calculation.

    .venv/bin/python -B roadmap/flex_jets.py

Evaluate the rows at $a=0,1$ to get two columns. At a solution all six two-row minors must vanish. Take reduced numerators and remove monomial factors in $s,j$, both nonzero. Take the five resultants in $s$ of the minor on the last two rows against each other minor. They must all vanish at the required $j$. Their monic gcd is
$$
                       j^l(j-2)^m(j-2/3)^6
$$
with the exponents in the table. Hence $j=2/3$. Substituting this value in all six reduced polynomials gives monic gcd $(s+2/3)^2$ in each case. Thus $s=-2/3$, giving $b=4/27$ by (2). This makes the cubic singular. This contradiction excludes all three patterns.

## 7. Repeated marks

We extend the result to all multiplicities with total degree at most four. The one- and two-direction argument below works for arbitrary multiplicities in those directions.

Let the distinct zeros of $y$ have multiplicities $m_i$. At each such point the common fixed path has length $2m_i$. Indeed put $w_1=e_1+\eta e_2$, $\eta=y/(\lambda-\lambda^{-1})$. The eigen-apartment of the original lower triangular matrix $B$ has vertices with basis $w_1,\pi^j e_2$ for a local parameter $\pi$. These are all the fixed vertices of $B$ because its eigenvalues have distinct residues. For $U_a$ the off-diagonal entries in that basis are $a\pi^j,-a\eta^2\pi^{-j}$ and the diagonal entries are integral. Thus the common segment is exactly $0\le j\le 2m_i$. It is fixed pointwise by every constant upper unipotent. This also handles the pairs with $U_c B$ in place of $B$. Indeed any lattice preserved by $U_a$ is preserved by $U_c$ using $U_c=I+(c/a)(U_a-I)$, and likewise by its inverse.

The path still starts in the direction of the residual $\lambda$-line for every nonzero single label. The matrix $g_s-\lambda I$ translates by the multiplicity vector up to sign. Hence the same orbit and nerve arguments apply with widths $2m_i$ and with the multiplicity vector in place of the diagonal. Separation by traces still works, since only the value of the trace at an active point is needed.

**At most two distinct zeros.** Use the union of translated boxes in the proof of [TRANSLATED-BOXES (1)](TRANSLATED-BOXES.md#1-the-intersection-calculation). Its cellular chains modulo translations form a subcomplex of the chains of the whole grid modulo translations, by the basis of cell orbits. This inclusion is injective on second homology since the larger grid has no three-cells. The whole grid is contractible with free translation action. Its quotient has second homology the second exterior power of the translation group over the rationals. Reflection acts on this power by $+1$, so the required minus part vanishes.

**Multiplicities $(2,1,1)$.** Use the widths $(4,2,2)$. Only translations in the box of differences
$$
             |x|\le4,\qquad |y|,|z|\le2
$$
are needed. The unit coordinate vectors cannot occur. In fact the integrality argument in §1 applies here too. A single simple pole for its coefficient $B$ is incompatible with a zero of order at least two at $O$.

Project by $(x,y,z)\mapsto(x-2z,y-z)$. As in §2 take the span of the short projected vectors. Rank zero gives only the multiplicity vector and its multiples before projection. The projected box lies in the convex hull of $\pm(8,4),\pm(8,0),\pm(0,4)$, so the determinant of two projected vectors has absolute value at most 32. In rank two the index is at most 32. In rank one take a primitive integral normal, write $M$ for the maximum absolute pairing on the projected box and $g$ for the index in the line lattice. Then $M\ge4$ and $gM\le32$ by the determinant bound. Adding a vector of pairing $M+1$ preserves the short vectors and gives index $g(M+1)\le40$.

Enumerate the bases $(a,0),(b,c)$ with $a,c>0$, $ac\le40$, $0\le b<a$, taking the full inverse image in the box of differences. Include rank zero separately. Remove duplicates and sets containing a unit coordinate vector. All **387** resulting sets give zero gap in the signed nerve equations. The last output of the full replay checks this calculation, including Encabulator B9.

    python3 -IB roadmap/four_patterns.py --full --engine ../Riemann-Encabulator-2

## 8. Scope

Use the basis change of [MATRIX-BOX §4](MATRIX-BOX.md#4-a-finite-solution-on-the-whole-box) before testing individual parameters. Components in the ordinary box bound. Each remaining component is carried on the auxiliary pair $(U_s,B)$ and is a cycle in its own single-label kernel. The classification applies to each of these separately. In particular any mixture of the inputs here with the two- and three-direction inputs of that proof has zero primitive image. Larger exceptional supports and general noncommuting pairs require further work. This result imposes no upper bound in other weights.
