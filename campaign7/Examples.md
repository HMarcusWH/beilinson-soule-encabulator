# Two explicit corrections and four larger tests

## 1. Two examples on ten labels

Use the ordered list $(\infty,0,1,-1,x,1/x,y,1/y,z,1/z)$, with indices starting at zero. Digits inside brackets denote **indices**. Define
$$
c=2t-(h_0+h_\infty)dt,\qquad
w=h_\infty h_0c-2du .
$$
For each example $c$ satisfies the three conditions. Its double cone has nonzero projection, $\pi_5w=0$, and $dw=(h_0-h_\infty)c$. The factor two on $du$ corresponds to the doubled closed extension. Run [examples.py](examples.py) with SymPy to verify these identities independently of the census and the Encabulator. It enumerates all permutations on the active symbols and checks signed sums by reduction modulo the defining equation.

### A genuine quadratic label

Let $x$ be transcendental, $x^2+xy^2-x-1=0$ and $z=-x$. Then $y$ has degree two over $\mathbb Q(x,z)$ since $y^2=1+1/x-x$ has an odd pole at zero. Both $x$ and $z$ have relative degree one. The curve has a genus-one model $(xy)^2=-x^3+x^2+x$ with a squarefree cubic.
$$
\begin{aligned}
t={}&[247]-[256]-[268]+[279]-[346]+[357]\\
    &-[369]+[378]+[467]+[567]-[678]-[679],\\
u={}&2(-[012479]+[013469]-[014679]).
\end{aligned}
$$
This is chart 0, kernel column 9 in the stored normalization.

### All three relative degrees one

Use $2x^2+xy^2+xy-y^2+y=0$ and $z=-x/y$ over the function field of this curve. Each representative is rational over the other two since $x=-yz$. The curve equation is irreducible. As a quadratic in $x$ its discriminant is $y^4+2y^3+9y^2-8y$, with a simple zero at zero.
$$
\begin{aligned}
t={}&[234]-[235]+[236]-[237]+[249]-[258]\\
    &+[268]-[279]+[489]+[589]-[689]-[789],\\
u={}&-2([012349]+[012368]+[014689]).
\end{aligned}
$$
This is chart 2, kernel column 8. Relative degree one does not require the entire field to be rational.

## 2. Four pairs over a fixed genus-one field

Now use $y^2+2x^2y+1=0$ with transcendental $x$. Equivalently $(y+x^2)^2=x^4-1$. The quartic has four simple roots, so the double cover has genus one. Conjugation over $\mathbb Q(x)$ sends $y$ to $1/y$. Take $x,y,a,b$ and their reciprocals together with the four fixed labels and anchors as before, giving 12 labels in total.

Let $V$ be the reduced kernel, $W$ the sum of its subspaces omitting at least one pair, and $Z$ the projected double cone. The last two columns give the eigenspace dimensions of conjugation on $Z(V)$, before passage to homology. The last support is not stable under conjugation.

| Extra representatives $a,b$ | $\dim V$ | $\dim W$ | $\dim Z(V)$ | $\dim Z(W)$ | Plus | Minus |
|---|---:|---:|---:|---:|---:|---:|
| $-x^2,-x$ | 22 | 22 | 2 | 2 | 1 | 1 |
| $-x^2,-y$ | 16 | 16 | 3 | 3 | 1 | 2 |
| $xy,x/y$ | 22 | 18 | 0 | 0 | 0 | 0 |
| $-x^2,x^2y$ | 17 | 15 | 2 | 2 | — | — |

The first row retains a genuine quadratic pair $y,1/y$. In the third row each representative lies in the field of the others. All four satisfy $Z(W)=Z(V)$, so [the three-pair claim](ThreePairs.md) gives corrections for their entire triangle spaces. The last two disprove the stronger assertion $W=V$ in general. In the second row averaging alone loses two projected directions. Both admit fillings, so their presence gives no nonzero class in homology.

These are selected development tests. [four.py](four.py) computes $W$ by imposing zero coefficients on every triangle meeting the omitted pair. For the stable supports it checks the involution as a field identity on every label before computing eigenspaces. It does not assume that a general quadratic extension can be handled by averaging.
