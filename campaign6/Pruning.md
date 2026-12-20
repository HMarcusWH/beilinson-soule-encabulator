# Eliminating a pair of relative degree at least three

This strengthens [Support §3](Support.md) without a restriction on the total number of algebraic relations. Work with the reduced chain $t$ there, so all its labels are finite and nonzero. Its two equations are inversion anti-invariance and $A(t)=0$. Coefficients are rational. Let $u,v=1/u$ be a reciprocal pair and let $K$ be the field generated over $\mathbb Q$ by all the other labels.

**Lemma.** One can delete every term containing $u$ or $v$ without changing $A(t)$ or $Z(t)$ in any of these cases.

- $u$ is transcendental over $K$.
- $[K(u):K]\ge4$.
- $[K(u):K]=3$ and $u$ is transcendental over $\mathbb Q$.

The first case is in Support §3. Below assume finite degree at least three. In particular a nonconstant rational function of $u$ of degree at most two cannot belong to $K$. Write $[x,y,z]$ for an oriented triangle, using its affine class when discussing rows.

## 1. Which rows could cancel?

Call a triangle of $t$ with just one of $u,v$ a single, and write the doubles as $D_j=[u,v,j]$ with coefficient $d_j$. Anti-invariance gives $d_j=d_{1/j}$. A single $[u,x,y]$ forces its partner $[v,1/x,1/y]$ with opposite coefficient.

Use the normalized ratio $(z-x)/(y-x)$ of a triple. Reordering acts by the six maps permuting $0,1,\infty$. A nonconstant linear fractional function of $u$ is therefore classified up to reordering by the unordered preimage of these three points. Indeed equality between such functions at $u$ is an identity by the degree bound. There are no odd stabilizers for such rows. The preimages for singles are
$$
\{x,y,\infty\},\qquad \{1/x,1/y,0\}
$$
for the displayed partners. The face rows $[0,u,k]$ have preimage $\{0,k,\infty\}$, and $[0,v,1/k]=-[0,u,k]$. The double row $D_j$ has ratio
$$
F_j(u)=u(j-u)/(1-u^2).
$$
Allow $j=0$ here for the face $[0,u,v]$. Only $j=\pm1$ gives a function of degree one, with preimage $\{0,\mp1,\infty\}$.

Consequently a single with nonzero coefficient must match a degree-two row, and its partner must also match one. For relative degree at least four this is impossible. Comparing functions of degrees one and two would give an equation of degree at most three. This reasoning does not require ruling out matches between two degree-two functions.

A second useful constraint comes from the coefficient of $[0,u,k]$ with $k\ne0,\pm1$. In $A=\pi_{\rm aff}(2t-h_0dt)$, the contributions from the faces of the doubles sum to $d_k+d_{1/k}=2d_k$. Thus if $d_k\ne0$, one of the following must hold.

1. $k$ or its inverse occurs among the constants in an active single.
2. The face row matches some degree-two row.

These are exhaustive since all the ratios just discussed are outside $K$. In particular for degree at least four only $D_{1},D_{-1}$ can remain. We next show the same for the stated cubic case.

## 2. Cubic matches

Write the monic minimal polynomial as
$$
f(T)=T^3-aT^2+bT+e,\qquad e\ne0.
$$
To match a single $[u,x,y]$ or a face $[0,u,k]$, some reordering of $F_j(u)$ must be affine linear in $u$ with nonzero slope. Up to replacing the value by one minus itself, the choices are $F_j,1/F_j,1/(1-F_j)$. The last is impossible for $j\ne\pm1$, since its denominator has degree at most one and cross multiplication has degree at most two. Comparing coefficients of $f$ for the other two gives this complete table. The pair in the last column consists of the inputs where the linear expression takes values zero and one.

| Type | Expression at $u$ | Required data | Pair |
|---|---|---|---|
| I | $F_j=(u-e)/(a-e)$ | $a\ne e$, $j=(1+b)/(a-e)$ | $\{e,a\}$ |
| II | $1/F_j=(u-r)/e$ | $r+j=a-e$, $rj=b$ | $\{r,r+e\}$ |

For example, subtract $(mT+n)(1-T^2)$ from $T(j-T)$. The difference must be $mf(T)$, yielding type I. Reversing numerator and denominator gives type II. In particular a match with $[0,u,k]$ requires $k=e$ or $-e$.

For $v$ the polynomial coefficients $(a,b,e)$ become $(-b/e,-a/e,1/e)$. Apply the table to $v$ and invert both entries of the resulting pair to describe the constants $\{x,y\}$ of the original single. A swap of $u,v$ in $D_j$ only reorders its row. With zero entries excluded, the two additional possibilities are
$$
\mathrm{I}'=\{e,-e/b\},\qquad
\mathrm{II}'=\{e/p,e/(p+1)\},\quad
p+q=-b-1,\quad pq=-ae .
$$
A single needs one type from each table simultaneously.

## 3. Excluding active singles in the cubic case

- I with I' gives $ab=-e$ and hence $f(a)=0$, impossible.
- I with II' requires $p=1$ since $p=0$ is excluded. Thus $a=e/2$ and $b=e^2/2-2$. II with I' is the same case after interchanging $u,v$.
- For II with II', put $s=j$, so $r+s=a-e$, $rs=b$. If $r=e/p$ and $r+e=e/(p+1)$, substitution gives $p^2+p+1=0$ and $r^2=1$. Then $f(r)=e(1-r^2)=0$, impossible. In the opposite order, $r=e/(p+1)$ and $r+e=e/p$. Subtracting gives $p(p+1)=1$. Substituting $q=-rs-1-p$ into $pq=-ae$ gives $b=1-(p+1)e^2$.

In every surviving case $a,b$ are algebraic over $\mathbb Q(e)$, so $e$ is transcendental over $\mathbb Q$ by the hypothesis on $u$. For fixed $e$ the possible values of $b$ distinguish all surviving cases. They are $e^2/2-2$, $-1/2$ for the reversed case, and $1-(p+1)e^2$ for the two roots of $p(p+1)=1$. Thus there is at most one unordered pair of constants for active singles with first label $u$.

Reverse $u,v$ if necessary to avoid the reversed case. The required matching double for the single is unique. In I with II' the two constants differ by $e/2$ up to sign, excluding II. In II with II' neither constant is $e$, excluding I, and the ordering $r,r+e$ is unique. The data are therefore

| Constants $x,y$ | Required index $j$ |
|---|---|
| $e,e/2$ | $2/e-e$ |
| $e/(p+1),e/p$ | $(1-(p+1)e^2)(p+1)/e$ |

In both rows $j$ has a nonzero term in $e$ and another in $1/e$. Thus $j$ is outside $\{0,\pm1,\pm e,x,y,1/x,1/y\}$. In particular the required row cannot be the face $D_0$. Neither alternative of the face constraint in §1 is possible for $k=j$. Hence $d_j=0$, a contradiction. This excludes every active single.

## 4. Finishing the deletion

With singles gone, a double of index $k\ne\pm1$ with $d_k\ne0$ in the cubic case requires face matches for both $k$ and $1/k$. Both must lie in $\{e,-e\}$. Thus $e^2=-1$ and both signs are needed. In the table a face with $k=e$ requires $a=0$ or $b=0$, while $k=-e$ requires $r=-e$ and $b=-ea$. Together these give $a=b=0$, contradicting transcendence of $u$ over $\mathbb Q$.

In all cases only $D_1,D_{-1}$ remain among terms using the pair. They have the same $A$ by direct reordering, namely
$$
2[0,u,1]+2[0,u,-1]-[0,u,v].
$$
The first two rows are distinct and have no odd stabilizer. Even if the last row coincides with one of them the displayed vector is nonzero. None of its rows can meet a row over $K$. Hence $d_1+d_{-1}=0$. The two projected five-sets coincide with positive sign by the projectivity of Support §3. Deleting the terms preserves both $A$ and $Z$, as claimed.

[The symbolic check](cubic.py) verifies the polynomial identities, the two possible orderings by ideal reduction, and the parameter exclusions. The proof of exhaustiveness and the affine row argument are mathematical deductions. No degree-two elimination follows from this lemma. Over a quadratic extension even a nonconstant degree-two ratio can land in $K$.

## 5. Why degree two really is different

Take $x$ transcendental and $y=(x+1/x)/2$. Then $x$ has degree two over $\mathbb Q(y)$ because $y^2-1$ has a simple zero at one and cannot be a square. Use the labels $(\infty,0,1,-1,x,1/x,y,1/y)$ numbered from zero. The first nonzero projected basis vector on this divisor in [Support §5](Support.md) comes from the triangle
$$
c=([1]-[-1])\wedge([x]-[1/x])\wedge([1]+[-1]-[y]-[1/y]).
$$
Here single brackets denote actual points. Each factor has augmentation zero, and inversion negates just the second. The [independent calculation](independent.py) checks its affine vanishing and the identities
$$
0\ne\pi_5 h_\infty h_0 c=d\pi_6\big(2[012346]+2[012347]\big),
$$
where the digits denote indices. Deleting the $x$ pair erases every term, so it changes the projected chain. Even a replacement using only the other labels and satisfying both reduced equations has zero projection by Support §3 applied to $y$. This is a failure of deletion preserving the projection. The displayed boundary still gives a finite correction.
