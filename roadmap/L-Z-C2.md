# Local closure for $\mathbb Z\oplus C_2$

26 December 2026 · [W3](W3.md) · [Full plan](VANISHING.md) · Written proof, not refereed

**Theorem (L).** Set $A=\mathbb Z\oplus\mathbb Z/2$. In the rational edge model of [W3, §7.1](W3.md#71-the-edge-model), every finitely supported $f$ with $\partial f=0$ has an effectively computable presentation

$$
f=\sum_q c_q\,\varepsilon(q),\qquad c_q\in\mathbb Q,
$$

using finitely many valid instances of $E$. Hence $Z(A)=0$. If all input labels lie in $I\times C_2$ for an integer interval $I$ of width $M\ge2$, **all eight labels of each instance can be kept in the same interval**. There is no restriction on the sums defining lines. For an input of width one, adjoining one neighbouring integer suffices.

The proof below works directly with edges. Its key step is a boundary identity at separation $n-1$. Two colour sums are constant as the outer interval moves along $\mathbb Z$. Finite support makes them zero. The proof uses no assumption about the Fourier decomposition.

## 1. Conventions and a check of the relation

Write a group element as $(i,a)$, with $a$ a bit. All bit arithmetic is in $\mathbb F_2$, all coefficients of edges in $\mathbb Q$. A point $X$ is an unordered pair of labels, allowing a repeated label. Put $v_X=e_s+e_t$ for $X=\{s,t\}$, counting both occurrences even if $s=t$. An edge $X\to Y$ has distinct points of the same group sum. Use the full basis of $\mathbb Q[A]$, including $e_0$. The boundary is

$$
\partial(X\to Y)=(v_Y-v_X)\otimes v_X.
$$

Write $q=(g,u,v,w)=(p_\infty,p_0,p_1,q_5)$ and put

$$
t=v+w-g,\quad d=u+g-v,\quad r=2u-v,\quad z=u+w-g.
$$

The [admissibility conditions in W3, §3](W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic) are that $g,u,v$ are distinct, $w\ne g$, and $t\notin\{g,u\}$. With $ij$ denoting the unordered pair $\{i,j\}$, the directed expansion of $\varepsilon(q)$ is as follows. Drop loops and add coincident terms.

| Row | Signed edge | Row | Signed edge |
|---|---|---|---|
| 1 | $+(uz\to tr)$ | 2 | $+(gz\to uw)$ |
| 3 | $-(dz\to wr)$ | 4a | $-(gz\to dt)$ |
| 4b | $-(dt\to gz)$ | 5 | $+(gu\to vd)$ |
| 6 | $+(ud\to gr)$ | 7 | $+(ut\to vz)$ |
| 8 | $-(uu\to vr)$ | 9 | $+(dt\to uw)$ |
| 10 | $-(gt\to vw)$ | | |

In particular $\partial\varepsilon(q)=0$. To see this before any coincidences, let $\delta_j$ be the signed first factor $v_Y-v_X$ of row $j$. The coefficients at the second tensor factors $e_g,e_u,e_z,e_d,e_t$ vanish in that order by the following identities, each obtained by substitution.

$$
\begin{aligned}
&\delta_2+\delta_{4a}+\delta_5+\delta_{10}=0,\\
&\delta_1+\delta_5+\delta_6+\delta_7+2\delta_8=0,\\
&\delta_1+\delta_2+\delta_3+\delta_{4a}=0,\\
&\delta_3+\delta_{4b}+\delta_6+\delta_9=0,\\
&\delta_{4b}+\delta_7+\delta_9+\delta_{10}=0.
\end{aligned}
$$

Coincidences preserve these equalities. Translation of all labels, and reflection in the integer coordinate, preserve the formulas and admissibility.

## 2. Leading coordinates

The width of a point is the absolute difference of its two **integer** coordinates. If $X,Y$ have widths $x,y$, their integer midpoints are equal, so $x\equiv y\bmod 2$. The smallest integer interval containing the edge is $[\ell,\ell+n]$ for $n=\max(x,y)$. Call $n$ its span. Fix this interval. At width $j\le n$ of the correct parity the point with sum bit $h$ and left bit $a$ is

$$
P_j(h,a)=\{(\ell+(n-j)/2,a),\ (\ell+(n+j)/2,a+h)\}.
$$

At $j=0,h=1$ the two values of $a$ give one mixed point, for which we choose $a=0$. At $j=0,h=0$ there are two squares. Denote the edge $P_x(h,a)\to P_y(h,b)$ by $[x,y;h,a,b]$, with the interval understood. When $x=y=n>0$, necessarily $b=1+a$. Call these edges diagonals.

Process the largest span $n$ first. At a fixed span order the pairs $(x,y)$ lexicographically, largest first. Finish each pair of widths across all intervals before moving to the next pair. The span-$n$ terms of each reducer for $n\ge2$ occur on a single integer interval, though they can have different sum bits. Within a pair of widths we can therefore work separately on each interval, always subtracting **the complete relation**.

Let $D_{h,a}$ be the coefficient of the diagonal starting at $P_n(h,a)$ and let $O_{h,a}$ be the sum of all coefficients starting at this point, including the diagonal. Assume $n>0$. At ordered tensor coordinates $((\ell,a),(\ell+n,a+h))$ and their reverse, closedness gives

$$
O_{h,a}=D_{h+1,a+1}=D_{h+1,a}. \tag{1}
$$

Indeed $-v_X\otimes v_X$ gives $-O_{h,a}$ in both directions. The positive term can reach separation $n$ only on a diagonal. Its endpoint in $Y$ has the opposite bit from the corresponding endpoint in $X$. This gives the two indicated coefficients. In particular the two diagonals of each sum bit have equal coefficient. After cancelling all diagonals, the outgoing totals are zero.

## 3. A list of admissible reducers

All integer coordinates in the tables are relative to the left endpoint $\ell$. The bits on $(g,u,v,w)$ are

$$
(\gamma,\ \gamma+U,\ \gamma+V,\ \gamma+W).
$$

Thus those on $(t,d,r,z)$ are $\gamma+(V+W,U+V,V,U+W)$, meaning add $\gamma$ to each entry. The following table specifies $q$ by its first four integer entries. It also gives the other four entries so that all support and leading-term checks can be made by inspection. In H write $n=2m+p$, $p\in\{0,1\}$.

| Family | Integer $(g,u,v,w)$ | Integer $(t,d,r,z)$ | Restrictions |
|---|---|---|---|
| D | $(n,1,1,n-1)$ | $(0,n,1,0)$ | $n\ge2,\ V=U+1$ |
| J | $(n,j+1,2j+1,j+s)$ | $(j,j+s+1,1,0)$ | $s,j\ge1,\ n=s+2j+1$ |
| H | $(n,m+p,n,m)$ | $(m,m+p,p,0)$ | $n\ge2,\ V=1$. If $p=0$, require $U=W$ |
| F | $(n-k,1,2,n)$ | $(k+2,k+x+1,0,k+1)$ | $n=x+2k+2,\ k\ge1,\ x\ge0$. If $x=0$, require $V+W=1$ |
| G | $(n-1,k+1,n,k+1)$ | $(k+2,k,0,1)$ | $n=2k+2,\ k\ge1$. If $k=1$, require $V+W=1$ |
| V | $(n,1,2,n)$ | $(2,n-1,0,1)$ | $n\ge3,\ W=1$ |
| W | $(n-1,n-1,n,0)$ | $(1,n-2,n-2,0)$ | $n\ge3,\ U=1$ |

All entries lie in $[0,n]$. For admissibility the only possible forbidden integer coincidences are $u=v$ in D, $g=v$ and possibly $t=u$ in H, $t=g$ in the indicated cases of F and G, $w=g$ in V and $u=g$ in W. The bit conditions exclude each coincidence in $A$. In particular, F at $x=0$ and G at $k=1$ genuinely use torsion.

Here is the leading calculation, given before the common bit shift $\gamma$. Apply the shift by adding $\gamma$ to both left bits $a,b$ and leaving $h$ fixed. The mixed width-zero point always uses its canonical bit. In the last two rows $e(h,a,b)$ means $[n-2,n;h,a,b]$.

| Family | Rows that reach span $n$ | Part at the largest $(x,y)$ |
|---|---|---|
| D | 2, 3, 4a, 4b, 9, 10 | $-\sum_a[n,n;U+W,a,1+a]$ |
| J | 2, 4a, 4b | $-[n,s+1;U+W,U+W,V+W]$ |
| H | 2, 4a, 4b, 7, also 6 and 8 if $p=0$ | $[n,p;U+W,U+W,W]-[n,p;U+W,U+W,W+1]$ |
| F | 3 | $-[x,n;V+W,U+W,V]$, with canonical $a=0$ if $x=0$ |
| G | 8 | $-[0,n;0,U,V]$ |
| V | 3, 6 | $e(V,U,V)-e(V+1,U+1,V)$ |
| W | 7, 10 | $e(V+W+1,V+W,W+1)-e(V+W,V+W,W)$ |

To verify the table, a width-$n$ point must pair integer entries $0$ and $n$. In D the two such points are $gz$ and $dt$. Rows 4a and 4b exchange them, while the other span-$n$ rows end at width $n-2$. In J only $gz$ reaches width $n$. The widths in rows 2, 4a, 4b are $(n,s-1),(n,s+1),(s+1,n)$. In H, rows 2 and 4a start at $gz$ and end at $uw$ and $dt$. These targets differ in both bits. The other span-$n$ rows are incoming. In F and G the only width-$n$ pairs used are respectively $wr$ and $vr$. In V they are $wr,gr$, and in W they are $vz,vw$. Substituting their bits gives the last four rows.

## 4. Reduction at a span $n\ge2$

**Diagonals.** By (1), D cancels both diagonals for either $h$ in one step. Choose $U=0,V=1,W=h$. All remaining outgoing totals are zero.

**Outgoing edges.** For $x=n$ and $2\le y<n$, use J with $s=y-1$, $j=(n-y)/2$ in decreasing order of $y$. For a desired $(h,a,b)$ choose $\gamma=a+h,\ U=h,\ W=0,\ V=b+\gamma$. This cancels one coefficient with no other contribution at the same or higher pair of widths. The last possible target width is $p=n\bmod2$. For fixed $h,a$, the total to these targets is zero by (1). When $p=0,h=1$ the only target is mixed, so the coefficient vanishes. Otherwise there are two targets. H gives their difference for $\gamma=a+h,\ W=b+\gamma,\ U=h+W,\ V=1$. This clears all outgoing edges.

**The two parity sums.** The remaining span-$n$ terms are incoming, $x\le n-2,y=n$. For $n\ge3$ let $S_c(\ell)$ be the sum of coefficients of the edges $e(h,a,b)$ at $[\ell,\ell+n]$ with $h+a+b=c$. For $n=2$ count each bit occurrence in the middle point $X$ separately in place of $a$. Let $B=\partial f$ be the boundary of the current remainder. For each bit $c$ take the difference

$$
\sum_{\alpha+\beta=c}
\left(B_{(\ell,\alpha),(\ell+n-1,\beta)}
     -B_{(\ell+n-1,\beta),(\ell,\alpha)}\right).
$$

It is zero. Every $-v_X\otimes v_X$ cancels by symmetry. A lower-span edge can contribute through $v_Y\otimes v_X$ only if both widths are $n-1$, since the greatest possible separation is $(x+y)/2$. In that case the two orientations give the same bit sum and cancel. Similarly an incoming span-$n$ edge can contribute only at $x=n-2$.

For $n\ge3$ the forward contribution is from the left endpoint of $Y$ and the right endpoint of $X$ in $[\ell,\ell+n]$, with sum $b+(a+h)$. The reverse is from the right endpoint of $Y$ and the left endpoint of $X$ in $[\ell-1,\ell+n-1]$, with sum $(b+h)+a$. At $n=2$ adding $h$ preserves the multiset of the two central bits, so the same count works with multiplicities. We have proved

$$
S_c(\ell)-S_c(\ell-1)=0,\qquad
\boxed{S_0(\ell)=S_1(\ell)=0}. \tag{2}
$$

The second conclusion uses finite support in $\ell$. This identity holds at each interval, even though closedness itself couples different intervals.

**Incoming at $n\ge3$.** For $x=n-2$, V and W give differences along the two moves

$$
(h,a,b)\longleftrightarrow(h+1,a+1,b),\qquad
(h,a,b)\longleftrightarrow(h+1,a,b+1).
$$

For V take $\gamma=b+h,\ U=a+\gamma,\ V=h,\ W=1$. For W take $\gamma=a+h,\ U=1,\ W=b+\gamma,\ V=h+W$. Thus both moves are available from every vertex. They preserve $c=h+a+b$ and connect all four vertices at that $c$. First use V to clear $a=1$, then W to clear $a=0,b=1$. The coefficient left at $(c,0,0)$ is $S_c(\ell)$, which vanishes by (2).

Now $0\le x\le n-4$ and $k=(n-x-2)/2\ge1$. For $x>0$ or $h=1$ use F with $\gamma=0,\ V=b,\ W=h+b,\ U=a+W$. For $x=0,h=0$ use G with $\gamma=0,\ U=a,\ V=b,\ W=1+b$. Each has just one span-$n$ term. This finishes the step for every $n\ge3$.

## 5. The exceptional spans

### Span two

After D and H, the remaining maximal edges on $[\ell,\ell+2]$ are

$$
A_{ab}=[0,2;0,a,b],\qquad B_b=[0,2;1,0,b].
$$

Write their coefficients as $\lambda_{ab},\mu_b$. Each square contributes twice to its own parity. Each mixed point contributes once to each parity. Equation (2) reads

$$
2(\lambda_{00}+\lambda_{11})+\mu_0+\mu_1
=2(\lambda_{01}+\lambda_{10})+\mu_0+\mu_1=0.
$$

One more boundary test is needed. Fix the second bit $a$ and sum the forward entries $\partial f((\ell,b),(\ell+1,a))$ over $b$. Each span-one edge contributes zero, since its source and target both have exactly one left occurrence. Among the remaining span-two edges only those on $[\ell,\ell+2]$ contribute, through the left endpoint of $Y$. Therefore

$$
2(\lambda_{a0}+\lambda_{a1})+\mu_0+\mu_1=0.
$$

It follows that $\lambda_{00}=\lambda_{10}$, $\lambda_{01}=\lambda_{11}$, and $\mu_0+\mu_1=-2(\lambda_{00}+\lambda_{01})$.

For $j,k\in\{0,1\}$ let $s=1$ when $j=k$ and $s=-1$ otherwise. Take $R_{jk}=\varepsilon(q)$ with integer entries $(1,1+s,1+s,1-s)$ relative to $\ell$, and bits $(0,j,1+j,j)$. Here $u\ne v$ by the bits and $t$ differs from $g$ by bit one. All four are valid. In the table of §1, rows 2 and 9 start at the two squares, while rows 3 and 10 start at the mixed point. These are all the span-two contributions, giving

$$
R_{jk}\big|_{n=2}= A_{0j}+A_{1j}-2B_k.
$$

Use $\lambda_{00}R_{00}+\lambda_{01}R_{10}$ to clear all $A$. The remaining $B$ coefficients are opposite. Use $R_{01}-R_{00}$, with leading part $-2B_1+2B_0$, to clear them. The integer entries of $(t,d,r,z)$ are $(1,1,1+s,1)$, so support stays in the interval.

### Span one

There are just four diagonals on each unit interval. Since $O_{h,a}=D_{h,a}$, (1) makes all four coefficients equal. Let $T$ be the sum of these four edges on $[0,1]$, and $C_i$ the sum of the two opposite arrows between the two squares at integer $i$. Write $E(i_0,i_1,i_2,i_3\,|\,b_0b_1b_2b_3)$ for the edge expansion with the indicated integer coordinates and bits. We use the identity

$$
\begin{aligned}
2T-C_0-C_1={}&E(2,1,2,1\,|\,0111)+E(2,1,2,1\,|\,0010)\\
 &+E(1,0,0,2\,|\,0010)+E(1,0,0,2\,|\,0101).
\end{aligned} \tag{3}
$$

All four instances are admissible. To check (3), write $P=\sum_{a,b}A_{ab}-2\sum_b B_b$ on $[0,2]$. Substitution in §1 gives $-P+C_1$ for the first two instances together and $P+2T-C_0-2C_1$ for the last two. Use the **whole sum** as one reducer, multiplying by half the common coefficient. The labels of the four instances lie in $[0,2]$. Reflect by $i\mapsto1-i$ to use $[-1,1]$ instead. For each translated unit interval one of these choices fits in any ambient $I$ of width at least two.

### Span zero

At each integer $i$ there is no edge on the mixed line. The only possible arrows go between the two squares. For the arrow from bit $a$ to bit $1+a$, the boundary entry at $((i,1+a),(i,a))$ is four times its coefficient, with no other contribution. Hence a closed remainder is zero.

## 6. Termination and a basis count

Fix an ambient interval $I$ as in the theorem. Choose the largest remaining edge by the lexicographic key

$$
(n,x,y,\ell,\eta,a,b,h),\qquad
\eta=\mathbf1_{(x,y)=(0,2),\,h=0}.
$$

Let $r$ be its reducer from sections 3–5, including any indicated combination of instances. Subtract $f_e\,r/r_e$ and record the corresponding multiple of its list of instances. The boundary stays zero. At the same $(n,x,y,\ell)$ the following choices give strict descent.

- D pivots at $a=1$. J, F and G have a single leading term. H pivots at $b=1$.
- V pivots at $a=1$. W then pivots at $a=0,b=1$. Equation (2) forces the two residual coordinates to vanish.
- At span two, the $A$ coordinates precede the $B$ coordinates. Pivot at $A_{1j}$ for each $j$, then at $B_1$.
- At span one use (3) at the largest of the four diagonals. At span zero there is no nonzero closed remainder.

The boundary identities ensure that a dependent coordinate cannot be the largest remaining edge. In particular (2) is used only after all outgoing edges at that span have been cleared across all intervals. The support bound keeps this key in a finite set. Every step strictly decreases it, so the procedure ends and the recorded combination expands to $f$. Conversely §1 gives closedness of every instance. This proves the theorem. $\square$

**A quantitative bound.** For each interval of span $n$ the number of possible pivots is

$$
d_0=0,\quad d_1=1,\quad d_2=7,\qquad
d_n=8n-8-4(n\bmod 2)\quad(n\ge3).
$$

For $n=2$ there are two D, two H and three incoming pivots. For $n\ge3$ there are four diagonals and, in each direction, eight edges per positive smaller width and six more if width zero occurs. This gives $8n-4(n\bmod2)$ coordinates. The pivot lists above leave two dependent diagonal coordinates, four dependent outgoing coordinates and two dependent incoming coordinates. Each chosen pivot is realized by a closed vector with that leading coordinate. Distinct leading coordinates give linearly independent vectors. Consequently, with all line sums allowed,

$$
\dim_{\mathbb Q}K_I=\sum_{n=1}^{M}(M-n+1)d_n.
$$

This is also an upper bound on the number of reduction steps, with at most four instances per step.

**Denominators.** On integral inputs the coefficients of the output belong to $\tfrac12\mathbb Z$. The only nonunit pivots are at $B_1$ and span one, each of absolute value two. The $B_1$ reducer has no other $B_1$ coordinate. It has even coefficients at span one. In $R_{0k}$ the only span-one rows are 1, 5, 6 and 7, all with positive sign. Rows 1 and 5 give the same edge, and so do 6 and 7. Thus the remainder at span one is still integral in those coordinates. Identity (3) cannot create another unit interval. In particular doubling an integral cycle gives an integral sum of valid instances.

## 7. Exact checks and reuse

The companion [`w3_z_c2.py`](w3_z_c2.py) implements the proof. Only Python 3.10+ is needed for reduction. The function `reduce_closed(f, interval=None)` takes a dictionary from edges to rational coefficients. Each edge is a pair of sorted two-element points. Each label is a pair of integers `(i, bit)`. It returns a dictionary from valid quadruples to rational coefficients, with a final exact check that `expand(witness) == f`. Pass `interval=(lo,hi)` to specify an ambient interval of width at least two.

The command-line input is a JSON list of rows `[coefficient,X,Y]`. Witness rows have the form `[coefficient,q]`. Use integers or rational strings for coefficients. The sample is the left side of (3).

```bash
python3 -IB roadmap/w3_z_c2.py sample > cycle.json
python3 -IB roadmap/w3_z_c2.py reduce cycle.json > witness.json
python3 -IB roadmap/w3_z_c2.py verify cycle.json witness.json
```

Run these commands from the repository root with its Python dependencies and a full sibling installation of [Encabulator 2 at d82dd20](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/d82dd20609d5e47e27e48c5f14e6cf6b3fd72994). Use a temporary directory for fresh certificates.

```bash
out=$(mktemp -d)
.venv/bin/python -B roadmap/w3_z_c2.py check 60 --repo .
for M in 2 3 4 6 8 10
do
  .venv/bin/python -B roadmap/w3_z_c2.py window "$M" --repo . \
    --engine ../Riemann-Encabulator-2 --save "$out/local-z-c2-w$M"
  diff -r "roadmap/evidence/local-z-c2-w$M" "$out/local-z-c2-w$M"
done
```

The first command checked 14,048 instance occurrences in the chosen pivots through span 60 against the [repository expansion and boundary](w3ring.py). The window test builds a basis by rational elimination on the boundary alone, reduces every basis vector and re-expands every witness. Here $J$ is the edge boundary matrix, and $S$ contains the **individual** distinct valid instances used in those witnesses. Encabulator checked $JS=0$ and certified the ranks over $\mathbb Q$. Its separate checker replayed every certificate.

| $I$ | Edges | $\operatorname{rank}J$ | Basis vectors reduced | Columns of $S$ | $\operatorname{rank}S$ | Gap |
|---|---:|---:|---:|---:|---:|---:|
| $[0,2]$ | 30 | 21 | 9 | 11 | 9 | 0 |
| $[0,3]$ | 72 | 43 | 29 | 33 | 29 | 0 |
| $[0,4]$ | 146 | 73 | 73 | 79 | 73 | 0 |
| $[0,6]$ | 414 | 157 | 257 | 267 | 257 | 0 |
| $[0,8]$ | 898 | 273 | 625 | 639 | 625 | 0 |
| $[0,10]$ | 1,662 | 421 | 1,241 | 1,259 | 1,241 | 0 |

The [registry](evidence/registry.json) records the six `local-z-c2-w*` certificates and the corresponding digests. The [quick tests](../tests/test_plan.py) check the reducer against an independent FLINT kernel, reconstruct the stored matrices using [`w3ring.py`](w3ring.py), and compare all their entries. The [evidence audit](../tests/audit_evidence.py) verifies the digests and replays the certificates with the [CI checker](../.github/workflows/research.yml). For the largest case alone, use

```bash
d=roadmap/evidence/local-z-c2-w10
python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py \
  "$d/gap.json" "$d/J.json" "$d/S.json"
```

These computations check the implementation. The argument for unbounded span is in sections 1–6. The result concerns the local obstruction for $\mathbb Z\oplus C_2$ only. The higher free ranks, the split part and the global Beilinson–Soulé problem remain separate.
