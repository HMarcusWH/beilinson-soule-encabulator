# An obstruction to the fixed-centre split assertion

26 December 2026 · [Torus model](W3.md#61-the-torus-model-with-the-whole-of-j) · [Check](w3_obstruction.py)

**Theorem.** The assertion $(S_T)$ fails on $A=\mathbb Z\oplus C_2$ and on $\mathbb Z^r\oplus C_2$ for every $r\ge1$. It also fails on $\mathbb Z$ and in the full torus of $P=t^2-2$ over $\mathbb Q$. These are obstructions to using the family $E$ at one fixed irreducible centre. They survive arbitrarily large relation windows.

The proof gives a rational linear functional that vanishes on the three-term relations, all degree-one symbols and every instance of $E$ centred at $P$. It takes the value $8$ on a split symbol. The split reduction with unrestricted relations is proved separately in [SPLIT.md](SPLIT.md).

## 1. A functional with four labels

Use additive notation. In a symbol $\langle\{X,Y\};Z\rangle$ the first pair is unordered by inversion and $Z$ is the distinguished vertex. Keep $P$ as a separate formal point. On each line $L_c$ the other points are unordered pairs of elements with sum $c$, allowing repetition. Send constants, collapsed triangles and all symbols on the degree-one line $L_\infty$ to zero.

First take the label group $C_4=\mathbb Z/4$. For $X=\{a,b\}$ set $s(X)=1$ if $a=b$ and $0$ otherwise. On distinct vertices put

$$
\begin{aligned}
\lambda\langle\{P,X\};Y\rangle &= L(X,Y)=-(1+s(X))s(Y),\\
\lambda\langle\{X,Y\};P\rangle &= -L(X,Y)-L(Y,X),\\
\lambda\langle\{X,Y\};Z\rangle &= S(X,Y,Z)=8-12s(Z).
\end{aligned}
$$

The last rule is for three split vertices on one $L_c$. Use $L(X,X)=0$ and $S=0$ whenever two vertices coincide. The three-term sum of values is zero on triangles through $P$ by definition. For a split triangle the only lines with three distinct pairs are

| $c$ | Pairs |
|---|---|
| $0$ | $\{0,0\},\{2,2\},\{1,3\}$ |
| $2$ | $\{1,1\},\{3,3\},\{0,2\}$ |

Each contains two squares, so the three values sum to $-4-4+8=0$. All rules respect inversion.

## 2. Checking every formal instance

Write $q=(g,u,v,w)=(p_\infty,p_0,p_1,q_5)$. In the [torus expansion](w3torus.py) of $E$, ten terms involve $P$ and there is one split term on a line through $P$. Its sign is negative. The remaining terms have degree at most one. For the terms on lines through $P$, translating all labels preserves the equality tests and the square indicators. We may therefore subtract $g$ throughout and use $g=0$.

Write $ij$ for the unordered pair $\{i,j\}$, and set

$$
t=v+w,\qquad d=u-v,\qquad r=2u-v,\qquad z=u+w,
\qquad X=0z,\quad Y=dt,\quad Z=uw.
$$

By the [directed expansion](L-Z-C2.md), the local contribution is

$$
\begin{aligned}
F(u,v,w)={}&L(uz,tr)+L(X,Z)-L(dz,wr)-L(X,Y)-L(Y,X)\\
 &+L(0u,vd)+L(ud,0r)+L(ut,vz)-L(uu,vr)\\
 &+L(Y,Z)-L(0t,vw).
\end{aligned}
$$

The split contribution is $-S(X,Y,Z)$. The table lists the common values of $F$ and $S$ in order $w=0,1,2,3$ for all $64$ normalized triples. A dash denotes four zeros.

| $u\backslash v$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|
| $0$ | — | — | — | — |
| $1$ | — | — | $(0,-4,0,0)$ | $(0,0,0,8)$ |
| $2$ | — | $(0,0,-4,0)$ | — | $(0,0,-4,0)$ |
| $3$ | — | $(0,8,0,0)$ | $(0,0,0,-4)$ | — |

To check an entry by hand, discard every $L$ with equal points or a nonsquare target. Each remaining $L$ contributes $-2$ for a square source and $-1$ otherwise, before its sign in $F$. For $(u,v,w)=(1,3,3)$ one gets $(t,d,r,z)=(2,2,3,0)$, so $X=00$, $Y=22$ and $Z=13$. The five surviving summands give $1+2+2+2+1=8=S(X,Y,Z)$. Thus $\lambda(E)=0$ for every tuple, **including inadmissible tuples**.

The command below checks the table and independently evaluates the columns of [w3torus.py](w3torus.py) at all $4^4=256$ tuples, with no validity filter. It also checks the three-term sums and the witness of §3.

```bash
.venv/bin/python -B roadmap/w3_obstruction.py
```

## 3. Pullback and a witness

For any homomorphism $\phi:A\to C_4$, apply $\phi$ to each label in a pair, keeping $P$ separate. Use the preceding rules on the images. A collapsed triangle has all three orientations valued at zero. A triangle collapsed before projection stays collapsed. Degree-one symbols stay on $L_\infty$ or collapse. A noncollapsed triangle on $L_c$ cannot become a degree-one triangle, since only one pair of a given sum contains the identity.

All the formulas for the other four labels of $E$ commute with $\phi$. Consequently evaluating a column after projection gives exactly the value on the formal image tuple. No exterior term is discarded. The check of inadmissible tuples is essential here, since distinct labels can merge. This gives a functional on the whole group with no support restriction.

Take $A=\mathbb Z x\oplus C_2$, with $x$ a free generator and $\theta$ the nonzero element of $C_2$. Set $\phi(x)=1$, $\phi(\theta)=2$. The pairs

$$
X=\{0,0\},\qquad Y=\{\theta,\theta\},\qquad Z=\{-x,x\}
$$

lie on $L_0$. Their images are $00,22,13$, so $\lambda_\phi\langle\{X,Y\};Z\rangle=8$. Any purported reduction to degree one by three-term and fixed-centre $E$ relations would give zero. This proves the assertion for one free generator. Send all other free generators to zero for the same conclusion in higher rank.

For $A=\mathbb Z$, take $\phi$ to be reduction modulo four and use $X=\{0,0\}$, $Y=\{-2,2\}$, $Z=\{-1,1\}$. They have the same images and sum zero on each pair.

## 4. A fixed quadratic over the rationals

Let $P=t^2-2$, $\alpha=\sqrt2$, $K=\mathbb Q(\alpha)$ and $A=K^\times/\mathbb Q^\times$. Use the valuations at $\mathfrak p_+=(3+\alpha)$ and $\mathfrak p_-=(3-\alpha)$ in $\mathbb Z[\alpha]$. These are distinct primes of norm $7$, as reducing $\alpha$ to $-3$ and $3$ respectively gives the two maps onto $\mathbb F_7$. Their product is $(7)$.

For $y\in K^\times$ define

$$
\phi([y])=v_{\mathfrak p_+}(y)-v_{\mathfrak p_-}(y)
       +2\,\mathbf 1_{N_{K/\mathbb Q}(y)<0}\pmod 4.
$$

Conjugation exchanges the two valuations, so their difference vanishes on rationals. A rational factor multiplies the norm by a positive square. The norm sign is multiplicative, and the factor $2$ makes its contribution additive modulo $4$. This proves that $\phi$ is a well-defined homomorphism. The involution $\theta=[\alpha]$ has image $2$ because $N(\alpha)=-2$. The class $x=[3+\alpha]$ has image $1$ and infinite order by the valuation difference.

The [torus identification](W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic) sends a finite $t$-value $a$ to $[\alpha-a]$ and $\infty$ to the identity. Since $(\alpha-3)(\alpha+3)=-7$, the witness of §3 becomes

$$
X=\{\infty,\infty\},\qquad Y=\{0,0\},\qquad Z=\{-3,3\}.
$$

These are the zero, pole and one fibres of $9/t^2$. The functional is defined on **all** of $A$, so introducing further rational labels at this centre cannot remove the obstruction.

## 5. The unrestricted relation

The [22-term formula](../campaign22/pilot/pilot.py) permits $R_3(f,1,1)$ for $f=3/t$. The three auxiliary values $1+x_i(x_{i-1}-1)$ are $1,f,1$, all nonzero. After inversion, the contributions of its three cyclic blocks and the final two terms are

| Block | Contribution |
|---|---|
| $i=0$ | $2[f]+[-f]$ |
| $i=1$ | $2[f]+[-f]-[f^2]+[1]$ |
| $i=2$ | $[-f]+2[1]$ |
| Final | $[-f]-3[1]$ |

Adding gives $[9/t^2]=4[3/t]+4[-3/t]$. Thus the displayed symbol reduces immediately once this relation is allowed. The obstruction concerns the proposed fixed-centre route to the split part, and is compatible with [the general split reduction](SPLIT.md).
