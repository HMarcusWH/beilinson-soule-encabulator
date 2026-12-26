# Local closure through free rank two

26 December 2026 · [Edge model](W3.md#71-the-edge-model) · [Large spans](RANK.md) · [Span two](TWO.md) · [Checker and solver](w3_unit.py)

**Theorem.** In the rational edge model, (L) holds for
$$
 A=\mathbb Z^r\oplus C_m,\qquad 0\le r\le 2,\qquad m\in\{1,2,4,6\}.
$$
More generally the same induction works for any cyclic $C_m$ of order at least three for which (L) holds in free rank zero. Here $C_1$ is trivial. The reduction terminates on finite support. It may use exterior labels. This is a written proof with computational checks, unrefereed.

The [product-generator conjecture](#6-why-the-product-generators-do-not-suffice) fails already in rank two. We instead split off one free coordinate and work directly with the relations.

## 1. Reduce to unit intervals

Write $A=\mathbb Z\oplus B$. The induction step assumes that (L) holds for $B$, where $B$ is finite cyclic, infinite cyclic or $\mathbb Z\oplus C_m$. The cases $|B|\le2$ already have separate proofs for [the integers](W3.md#73-theorem-l-holds-for-amathbb-z) and [two colours](L-Z-C2.md), so suppose $|B|\ge3$.

Use [the large-span reduction](RANK.md), then [the incoming span-two reduction](TWO.md). Only edges within an integer slice and edges between adjacent slices remain. We use $q=(g,u,v,w)$ and the [eleven directed rows](L-Z-C2.md#1-conventions-and-a-check-of-the-relation) throughout. Every relation mentioned below means a whole column, including its smaller-span terms.

On each interval $[i,i+1]$ denote the edge from transverse labels $(a,b)$ to $(a+h,b-h)$ by $D_i(a,b,h)$, in order from left to right. Set $D_i(a,b,0)=0$. Write $d_i(a,b,h)$ for the coefficients and **complete with loops** by taking $d_i(a,b,0)=-\sum_{h\ne0}d_i(a,b,h)$. This expresses the negative terms of the boundary. All sums are finite.

At this interval the two cross-slice parts of the boundary vanish. In addition to zero sum over $h$ for fixed $a,b$, the array has zero sum for fixed $(a+h,b)$ and for fixed $(a,b-h)$. Indeed each is a coefficient of the boundary and only the indicated interval contributes. In coordinates
$$
 (a,b,c),\qquad c=a+h-b,
$$
these are precisely the three zero coordinate marginals. Thus $d_i$ lies in $I\otimes I\otimes I$, with $I=\ker(\mathbb Q[B]\to\mathbb Q)$ the augmentation ideal. This follows by splitting off the basis element of zero from each factor.

Let $[s]$ be the group-ring basis element for $s\in B$, with $[0]=1$. Define
$$
 \mu_i=\sum_{a,b,h}d_i(a,b,h)[h]\in I^3.
$$
Indeed $h=-a+b+c$, so this is ring multiplication after inversion of the first factor. Write $\overline{\phantom{f}}$ for inversion. Then $\mu_i=\bar\mu_i$. To see this, project the boundary within slice $i$ to the first label minus the second. An edge within the slice gives an inversion-invariant element, since on two pairs of the same sum swapping both endpoints negates the difference. Adjacent edges contribute $\mu_i+\bar\mu_{i-1}$. Hence $\mu_i-\bar\mu_i$ is constant in $i$, and is zero by finite support.

## 2. Clear the total displacement

Put $H(s)=[s]+[-s]-2$. The invariant part of $I^3$ is spanned over $\mathbb Q$ by $H(s)H(k)$. Indeed split each of the three augmentation factors into even and odd parts. Each even part is a linear combination of $H$'s, and two odd factors multiply to an even augmentation element. With three even factors combine the first two. Only products with an even number of odd factors survive averaging.

We exhibit whole columns supported in $[i,i+2]$ whose sum has only spans at most one, with total $-H(s)H(k)$ on the first unit interval and zero on the second. Take $s,k\ne0$. At fixed right label $R$ write $e(a,b)$ for the arrow with source $a,b$ at $i+1$ and target $a+b-R,R$ at $i,i+2$. Identify it with the symmetric product $[a][b]$ in the **symmetric square of the vector space**, keeping the two labels separate here. Let $\Phi(e(a,b))=H(a-b)$.

- **First family.** Take integer entries $(1,0,0,2)$ relative to $i$ and transverse entries $(a,a+b+k-R,a+b-R,R)$, with $s=a-b\ne0$. These conditions and $k\ne0$ give $u\ne v$ and $t\ne g$, the only possible failures. The span-two part is
  $$
  L=e(a,b+k)+e(a+k,b)-e(a,b)-e(a+k,b+k).
  $$
  The unit terms are on the first interval with displacements $k,-k,k,-k$ and positive signs (rows 1, 5, 6, 7). The total is $2H(k)$.
- **Second family.** Take integer entries $(1,1,2,0)$ and transverse entries $(g,u,R,t+g-R)$, where $g,u,t$ are pairwise distinct. This gives exactly the necessary admissibility conditions. The span-two part is
  $$
  L'=e(u,g)+e(t,u)-e(u,u)-e(t,g).
  $$
  All unit terms are on the first interval. Rows 1 and 9 give $H(u-t)$, rows 2 and 6 give $H(u-g)$, and rows 4a and 4b give $-H(t-g)$. Thus the total is $\Phi(L')$.

The $L'$ span the symmetric square of $I$. Indeed $-L'$ is $([u]-[g])([u]-[t])$. Add the expression with $u,g$ interchanged to get $([u]-[g])^2$, choosing any third label. These squares span by polarization with a common basepoint. Since $L=-([a+k]-[a])([b+k]-[b])$, express it as a sum of $L'$ with coefficients. Subtract the corresponding second-family columns from the first. The span-two part cancels, and the total is
$$
 2H(k)-\Phi(L)=2H(k)-H(s-k)-H(s+k)+2H(s)=-H(s)H(k).
$$
This clears every $\mu_i$ separately. From now on treat a single unit interval with $\mu_i=0$.

## 3. Two universal identities between adjacent slices

Let $M=\mathbb Q[B\oplus B]$ with independent monomials $P_a,Q_b$. Write $t_h=D_i(0,0,h)$, so $D_i(a,b,h)=P_a Q_{-b}t_h$, and $t_0=0$. Work in the free $M$-module on these nonzero $t_h$, recording only unit terms. The two boundary components are the $M$-linear maps taking
$$
 t_h\longmapsto(P_h-1,\ Q_h-1). \tag{1}
$$
The total $\mu$ sends $t_h$ to $[h]-1$ and augments $M$.

Use both of the following relations, interchanging $P$ and $Q$ for the second.
$$
 (P_k-1)(t_{h+k}-Q_k t_h)
 =(P_{h+k}-1)t_k+P_k Q_k(P_h-1)t_{-k}. \tag{2}
$$
They hold modulo the projected valid columns. Indeed the tuples below, in order, give the right side minus the left after multiplication by the displayed monomial, by the eleven-row table.

| Integer entries | Transverse entries | Multiplier |
|---|---|---|
| $(0,0,0,1)$ | $(0,h+k,h,-h)$ | $Q_k$ |
| $(0,1,1,0)$ | $(0,0,-k,h+k)$ | $Q_{h+k}$ |

They are valid when $h,k,h+k$ are nonzero. Otherwise the equation is an identity with $t_0=0$. These two patterns have only unit and same-slice terms. Multiplication by any monomial is permitted here because shifting every label $(j,b)$ by $(0,\alpha+(j-i)\beta)$ preserves the formulas and admissibility. It gives arbitrary independent shifts of the two slices. This argument makes **no** closure assumption about multiplying general relations by the invariant ring of [W3 §7.2](W3.md#72-the-invariant-form).

## 4. The unit calculation

**Lemma.** For $B$ as in §1, if (1) and $\mu$ vanish, the element is zero modulo (2) and its interchange.

The character decomposition below is only for a finite cyclic summand $T$ of $B$. Extend scalars to a cyclotomic field containing the roots of unity of order $|T|$. This is faithful. A finite solution descends by applying a rational linear functional taking $1$ to $1$ to its coefficients. On each component fix a generator $b$ of $T$, and let $P_b=p$, $Q_b=q$ be scalars. The remaining ring is either the scalar field or the two-variable Laurent ring with $P=P_e,Q=Q_e$ for a free generator $e$.

### 4.1 Nontrivial character pair

By symmetry assume $p\ne1$. The total $\mu$ is zero automatically on this component. Put
$$
 s_h=t_h-\frac{P_h-1}{p-1}t_b.
$$
These elements satisfy both forms of (2) because the first coordinate in (1) satisfies them. We have $s_b=0$. Thus
$$
 s_{h+b}=q s_h+\frac{pq}{p-1}(P_h-1)s_{-b}.
$$

If $q\ne1,p$, compare this formula with its counterpart from the interchanged relation, whose coefficient of $s_h$ is $p$. Hence every $s_h$ is a multiple of $s_{-b}$. The images of $t_b,t_{-b}$ in (1) have determinant $(p-1)(q-1)(p^{-1}-q^{-1})\ne0$. This proves injectivity here.

Suppose $q=1$ or $q=p$. Iterate the recurrence starting at $h=0$ for $m=|T|$ steps. The coefficient sum $\sum_{j=0}^{m-1} q^{m-1-j}(p^j-1)$ is $-m$ or $m/p$, respectively. Thus $s_{-b}=0$ and $s_{h+b}=q s_h$. Now put $h=b$ in (2) for the $s$'s. It follows that
$$
 s_{-k}=-\lambda_k^{-1}Q_k^{-1}s_k,\qquad
 \lambda_k=1\ \text{if }q=1,\quad \lambda_k=P_k\ \text{if }q=p.
$$
Substitution in (2) gives
$$
 (P_k-1)(s_{h+k}-Q_k s_h-\lambda_h s_k)=0.
$$
Replace $k$ by $k+b$. The second factor is multiplied by $q$, and the first becomes $pP_k-1$. The two first factors generate the unit ideal since $p\ne1$. The second factor therefore vanishes. This recurrence expresses every $s_h$ as a multiple of $s_e$ if the free generator exists, and as zero otherwise. The second boundary value of $s_e$ is $Q-1$ or $Q-P$, respectively. Each is a nonzero divisor. The first boundary value of $t_b$ is a unit, completing this case.

### 4.2 Trivial character pair

Here $P_b=Q_b=1$. If $B$ is finite then $\mu$ detects every $t_h$, so suppose $B=\mathbb Z e\oplus T$. First the differences $t_{je+a}-t_{je}$, $a\in T$, are killed by both $P-1$ and $Q-1$ modulo the relations. To see it, fix $h=je+c$ and compare (2) for $k=e+a$ and $k=e$ **after subtracting the average over $c\in T$**. The right sides disappear since $P_h$ is independent of $c$. The averaged terms on the left agree by permutation. What remains is
$$
 (P-1)(t_{(j+1)e+c+a}-t_{(j+1)e+c})=0.
$$
Interchange $P,Q$ for the other identity. When $T$ is trivial the difference step is empty.

It remains to consider $t_{je}$. The two images of $t_e,t_{-e}$ have nonzero determinant $(P-1)(Q-1)(P^{-1}-Q^{-1})$. For every integer $j$ there are Laurent polynomials $a_j,b_j$ interpolating
$$
 R^j-1=a_j(R-1)+b_j(R^{-1}-1),\qquad R=P,Q.
$$
Indeed $F_j(R)=(R^j-1)/(R-1)$ is Laurent, and one can solve $F_j(R)=a_j-b_j/R$ since $F_j(P)-F_j(Q)$ is divisible by $P-Q$. Subtract these lifts and put $w_j=t_{je}-a_jt_e-b_jt_{-e}$. Then $w_0=w_1=w_{-1}=0$. The $w$'s satisfy (2) along the free axis, by (1) and injectivity on the two lifts. In particular
$$
 (P-1)(w_{j+1}-Q w_j)=(Q-1)(w_{j+1}-P w_j)=0.
$$
Induction in both directions kills $(P-1)w_j$ and $(Q-1)w_j$.

Thus after imposing the zero boundary, only scalar multiples of the torsion differences and the $w_j$ remain. Here scalar means the coefficient evaluated at $P=Q=1$ since both differences annihilate these elements. In $\mu$ the coefficient of $[je+a]$ for $a\ne0$ first detects each torsion difference. For $|j|\ge2$ the coefficient of $[je]$ then detects $w_j$ separately. The assumed zero total eliminates them all. This proves the lemma.

## 5. Finish and recover rational witnesses

Sections 2–4 leave a sum of edges within individual integer slices. Their boundaries live in disjoint coordinates, so each slice is a cycle in $B$. Apply (L) in $B$ and lift each of its witnessing tuples into that slice. This proves the induction step. The finite bases $C_1,C_2$ have zero kernel. For $C_4,C_6$ the [checker](w3_unit.py) forms the complete integer boundary and valid relation matrices, verifies the zero composite and proves equality of kernel and span by exact rank.

The argument is constructive. For a simple alternative to implementing character arithmetic, solve for the required columns of (2) by increasing finite boxes, retaining **all** projected unit rows. A finite solution exists by the lemma, so this search terminates. The same argument gives a slower implementation of the entire result by increasing finite boxes of full tuples and exact elimination against the original input. Never discard terms with exterior labels. Finite tests alone would not give termination.

## 6. Why the product generators do not suffice

[Conjecture 7.4](W3.md#74-what-remains-for-l) fails in every free rank at least two. Project to $\mathbb Z^2$ and send the basis element for $(u,v,c)$ of §7.2 to $T^{u_1+c_2}$. Every $\Delta(a,b)$ is divisible by $(T-1)^6$ after this substitution, by its quadratic first factor and four augmentation factors. This property persists under multiplication and finite sums.

Take the admissible tuple $q=(0,e_1,e_2,e_2)$. In the same substitution the edge representative of $\varepsilon(q)$ has fourth moment
$$
 \sum_{u,v,c} f(u,v,c)(u_1+c_2)^4=48.
$$
The [checker](w3_unit.py) evaluates this integer sum directly. It would be zero for any Laurent multiple of $(T-1)^6$, by applying $(T\,d/dT)^4$ at $1$. Thus an actual valid relation is missing from the proposed module generators. This refutes the proposed structure statement and is consistent with (L).

## Checks

From the repository root run

~~~sh
.venv/bin/python -B roadmap/w3_rank.py
.venv/bin/python -B roadmap/w3_two.py
.venv/bin/python -B roadmap/w3_unit.py
~~~
