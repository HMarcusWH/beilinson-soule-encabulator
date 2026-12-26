# Reduction of the large spans in $\mathbb Z\oplus B$

**Proposition.** Let $B$ be any nontrivial abelian group. Every finitely supported rational edge cycle on $A=\mathbb Z\oplus B$ is congruent, modulo finitely many admissible columns $\varepsilon(q)$, to a cycle whose widths $(x,y)$ belong to

$$
(0,0),\qquad (1,1),\qquad (0,2).
$$

The algorithm uses only the group operations, equality tests and a choice of one nonzero element of $B$. The upper reduction also preserves integral coefficients. The statement concerns the projected widths in the displayed free factor, with no bound on the transverse coordinates in $B$.

## Coordinates

Use the [edge model](W3.md#71-the-edge-model) with $\partial(X\to Y)=(v_Y-v_X)\otimes v_X$ and $v_X$ the sum of the two label vectors, counting multiplicity. For $X,Y$ of equal group sum let $x,y$ denote the absolute differences of their integer coordinates. The two widths have the same parity. Their maximum $n$ is the span. On the smallest containing interval $[\ell,\ell+n]$ write

$$
P_j(a,b)=\{(\ell+(n-j)/2,a),(\ell+(n+j)/2,b)\}.
$$

Here $j$ has the parity of $n$, $0\le j\le n$, and $a,b\in B$. For $j=0$ the two coordinates in $B$ are unordered. An edge $P_x(a,b)\to P_y(c,d)$ requires $a+b=c+d$ and distinct points.

Write a tuple as $q=(g,u,v,w)=(p_\infty,p_0,p_1,q_5)$ with additional labels $t=v+w-g$, $d'=u+g-v$, $r=2u-v$, $z=u+w-g$. The admissibility conditions are that $g,u,v$ are distinct, $w\ne g$, and $t\notin\{g,u\}$. Row numbers below refer to the [eleven directed terms](L-Z-C2.md#1-conventions-and-a-check-of-the-relation). All these formulas hold with addition in $B$. The row calculations for integer coordinates depend only on the free factor.

We process the greatest span $n\ge2$ of the current cycle. All coordinates in tables of tuples are relative to the left endpoint $\ell$ in the integer factor. Every subtraction uses the full column, including smaller spans.

## Two useful columns

For $n\ge3$ define the incoming edge

$$
E_k(a,b)=P_{n-2}(a,b)\to P_n(b-k,a+k),\qquad a,b,k\in B.
$$

These parameters uniquely describe every edge of widths $(n-2,n)$ on the interval. Use the following columns.

| Name | Integer tuple | Transverse tuple | Restriction |
|---|---|---|---|
| $V_k(a,a';b)$ | $(n,1,2,n)$ | $(a+k,a,2a+k-b,a'+k)$ | $a\ne a'$ |
| $W_k(b,b';a)$ | $(n-1,n-1,n,0)$ | $(b,b',a+k,b-k)$ | $b\ne b'$ |

The restrictions exclude the only possible forbidden coincidences, respectively $w=g$ and $u=g$. In $V$ the only terms at span $n$ are rows 6 and 3, with sum $E_k(a,b)-E_k(a',b)$. In $W$ the only terms at span $n$ are rows 7 and 10, with sum $E_k(a,b')-E_k(a,b)$. This follows by substitution. In particular the four derived integer labels $(t,d',r,z)$ in the two rows of this table are $(2,n-1,0,1)$ and $(1,n-2,n-2,0)$ respectively.

For use one span higher we need a second property of $V$. At widths $(n-1,n-1)$ only row 2 contributes. Its interval is $[\ell+1,\ell+n]$ and its source and target have transverse pairs $(a',a+k)$ and $(a,a'+k)$. Indeed row 2 is $\{g,z\}\to\{u,w\}$. The other widths, in the order of the eleven rows, are recorded here to include $n=3$ explicitly.

| Row | 1 | 2 | 3 | 4a | 4b | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $V$ widths | $(0,2)$ | $(n-1,n-1)$ | $(n-2,n)$ | $(n-1,n-3)$ | $(n-3,n-1)$ | $(n-1,n-3)$ | $(n-2,n)$ | $(1,1)$ | $(0,2)$ | $(n-3,n-1)$ | $(n-2,n-2)$ |

## Cancelling diagonals at every $n\ge2$

Use the coordinates

$$
D_k(a,b)=P_n(a,b+k)\to P_n(b,a+k),\qquad a\ne b.
$$

Every diagonal of widths $(n,n)$ has this form. On one fixed interval write $d_k(a,b)$ for its coefficient, taking $d_k(a,a)=0$. Write $O(s,t)$ for the sum of all coefficients with source $P_n(s,t)$, including diagonals.

At the tensor entry $((\ell,s),(\ell+n,s+k))$ and its reverse, respectively, closedness gives

$$
\sum_a d_k(a,s)=O(s,s+k)=\sum_b d_k(s,b).
$$

In both orientations the negative term $-v_X\otimes v_X$ gives $-O$. The positive term $v_Y\otimes v_X$ can reach separation $n$ only on a diagonal and is counted in the displayed sums. In particular the diagonal coefficients form a circulation at each $k$.

For this interval and this $k$, subtract the following **whole sum** of columns, taken at span $N=n+1$ on $[\ell-1,\ell+n]$,

$$
\sum_{a\ne b} d_k(a,b)\,V_k(b,a;0).
$$

Its span-$N$ part is $\sum d_k(a,b)(E_k(b,0)-E_k(a,0))=0$ by the circulation identity. Its diagonal part at span $n$ equals $\sum d_k(a,b)D_k(a,b)$ by row 2. Hence it removes exactly the requested diagonals. This is valid even when $n=2$. There are finitely many intervals and $k$ to process, and no new diagonal of span $n$ appears anywhere. The displayed boundary equations now imply $O(s,t)=0$ for every source.

## Cancelling outgoing edges at every $n\ge2$

Fix $X=P_n(a,b)$ and let $Y=P_y(c,d)$ with $h=a+b=c+d$. For $2\le y<n$ set $s=y-1$ and $j=(n-y)/2$, both positive. Use $J$ as follows.

| Name | Integer tuple | Transverse tuple |
|---|---|---|
| $J$ | $(n,j+1,2j+1,j+s)$ | $(b,h,c+b,0)$ |

The derived integer entries are $(j,j+s+1,1,0)$. These integer coordinates already ensure admissibility. Rows 2, 4a and 4b give the only span-$n$ terms, of widths $(n,y-2)$, $(n,y)$ and $(y,n)$ respectively. Row 4a is $-(X\to Y)$. Process in decreasing $y$.

Now the only possible outgoing targets have width $p=n\bmod2$. Write $n=2m+p$. The reference target for the source $X$ is $P_p(0,h)$. If $P_p(c,d)$ differs from this reference, use

| Name | Integer tuple | Transverse tuple |
|---|---|---|
| $H$ | $(n,m+p,n,m)$ | $(b,d,b-c,c)$ |

The derived integer entries are $(m,m+p,p,0)$. Admissibility requires $c\ne0$ to distinguish $v$ and $g$, and when $p=0$ requires $d\ne0$ to distinguish $t$ and $u$. Both conditions hold by the exclusion of the reference target. The outgoing terms, rows 2 and 4a, are

$$
(X\to P_p(c,d))-(X\to P_p(0,h)).
$$

All other terms at span $n$ are incoming. Transfer each coefficient to the reference target. Its remaining coefficient is $O(a,b)=0$. At $n=2$ this finishes the claimed reduction.

## Cancelling incoming edges at $n\ge3$

After doing the preceding steps on **all** intervals, let $S_k(\ell)$ be the sum over $a,b$ of the coefficients of $E_k(a,b)$ on $[\ell,\ell+n]$. With $M=\partial f$ the boundary of the current remainder, consider

$$
\sum_{s\in B}\left(
M_{(\ell,s),(\ell+n-1,s+k)}
-
M_{(\ell+n-1,s+k),(\ell,s)}
\right)=0.
$$

The sum has finite support. Negative terms cancel by symmetry. A smaller span contributes through a positive term only if both widths are $n-1$, since the greatest possible separation is $(x+y)/2$. For such a diagonal the right label minus the left label is the same in both orientations by equality of the group sums, so its contribution cancels. At span $n$ only widths $(n-2,n)$ can contribute. In the first orientation the difference of the transverse labels is $b-(b-k)=k$ on $[\ell,\ell+n]$. In the second it is $(a+k)-a=k$ on $[\ell-1,\ell+n-1]$. Consequently

$$
S_k(\ell)=S_k(\ell-1),\qquad S_k(\ell)=0
$$

by finite support. Transfer $E_k(a,b)$ first to $E_k(0,b)$ using $V_k(a,0;b)$, then to $E_k(0,0)$ using $W_k(0,b;0)$, skipping any zero difference. The coefficient at the reference edge vanishes.

For the remaining edges $P_x(a,b)\to P_n(c,d)$ we have $0\le x\le n-4$ and $j=(n-x-2)/2\ge1$. Fix $\eta\ne0$ in $B$.

| Name | Condition | Integer tuple | Transverse tuple |
|---|---|---|---|
| $F$ | $x>0$ or $a\ne b$ | $(n-j,1,2,n)$ | $(0,c-b,c-2b,d)$ |
| $G$ | $x=0,\ a=b$ | $(n-1,j+1,n,j+1)$ | $(0,a,d,\eta-d)$ |

The derived integer entries are $(j+2,j+x+1,0,j+1)$ for $F$ and $(j+2,j,0,1)$ for $G$. In $F$ the only potential forbidden coincidence is $t=g$ when $x=0$, excluded by their transverse difference $a-b$. In $G$ the only potential forbidden coincidence is $t=g$ when $j=1$, excluded by $\eta\ne0$. In $F$ row 3 alone reaches span $n$, and in $G$ row 8 alone reaches it. Each is the desired edge with coefficient $-1$.

## Termination and checks

At a fixed span each step is a finite sum. The only use of a larger span is the diagonal sum, whose larger-span terms cancel identically. The other steps either decrease the target width of an outgoing edge or remove one of the indicated classes without regenerating an earlier class. After the incoming step the maximum span strictly decreases. This proves termination and the proposition.

The script [w3_rank.py](w3_rank.py) tests the two- and three-vertex diagonal cycles directly for spans $2$ through $8$ where available, and reduces rational combinations of columns for $B=C_2,C_3,C_2^2,\mathbb Z,\mathbb Z\oplus C_2$. It checks admissibility, re-expands the witness and verifies closedness and the remaining widths. Run from the repository root with the command below.

    .venv/bin/python -B roadmap/w3_rank.py
