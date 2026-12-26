# One 22-term relation reduces every split quadratic

26 December 2026 · [Campaign 23](../campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule) · [Weight three](W3.md) · [Full plan](VANISHING.md) · [Checker](w3_split.py)

**Proved in the formal presentation, unrefereed.** Let $k$ be a field. In the rational weight-three presentation of [Kupers–Rudenko–Sierra (KRS), Definition 7.20, (39)–(41), p. 80](https://arxiv.org/pdf/2606.23863#page=80), every split map $f\in k(t)$ of degree two reduces to a sum of constants and degree-one symbols by one instance of (41) and inversion. Split means that all points over $0,\infty,1$ are rational. Repeated points are allowed. Consequently **(S)** of [W3 §4](W3.md#4-the-local-obstruction-vanishes-on-every-group-tested) holds at degree at most two.

The [single-centre assertion](SPLIT-OBSTRUCTION.md) is false. Its restricted relation family omits the simple substitution used here.

## 1. Normalize the input

Choose a point in each of the zero, pole and one fibres. They are distinct across fibres. Use the unique Möbius coordinate $x$ taking these three points to $0,\infty,1$, respectively. In this coordinate the reduced numerator of $f$ has degree two and vanishes at zero. The denominator has degree at most one with nonzero constant term. Scale that term to one. Write
$$
 f=\frac{a x^2+b x}{1+c x}.
$$
Since $f(1)=1$, we have $a+b=1+c\ne0$. Set $e=1+c$ and $d=a/e$. Thus
$$
 U=1+(e-1)x,\quad V=1+d(x-1),\quad W=1+e(d-1),\qquad
 f=\frac{exV}{U}.
$$
Both $d$ and $e$ are nonzero. Also $d\,U(1-1/d)=W$. If $W=0$, $V$ and $U$ would have a common root, contradicting degree two. This verifies all nonvanishing conditions in (41) for the triple $(x,d,e)$.

The remaining zero is $1-1/d$, the remaining pole is the root of $U$ (infinity for $e=1$), and $exV-U=(x-1)(edx+1)$. Thus double zeros, poles and one-points correspond to $d=1$, $e=1$ and $ed=-1$. The argument includes their intersections, even $x^2$ in characteristic two. No separability or infinite-field assumption enters.

## 2. Read off the identity

Substitute $(x,d,e)$ in $R_3$. The following display lists the three cyclic blocks. The entry in each cell is the argument of a symbol, and the first column gives its coefficient.

| Sign | First | Second | Third |
|---|---|---|---|
| $+$ | $U$ | $V$ | $W$ |
| $+$ | $U/(ex)$ | $V/(xd)$ | $W/(de)$ |
| $+$ | $W/(Ud)$ | $U/(Ve)$ | $V/(Wx)$ |
| $-$ | $U/e$ | $V/x$ | $W/d$ |
| $+$ | $-Wx/U$ | $-Ud/V$ | $-Ve/W$ |
| $-$ | $W/(Ude)$ | **$U/(Vex)=1/f$** | $V/(Wxd)$ |
| $+$ | $x$ | $d$ | $e$ |

Add $[-xde]-3[1]$. The bold term has coefficient $-1$. Every other argument has numerator and denominator of degree at most one. Since $[1/f]=[f]$ by (39), **delete the bold term and keep the signed sum of everything else**, including the final constants. This is the promised representative of $[f]$. Substitution of the Möbius coordinate preserves degree. The number of quadratic symbols in a finite split input drops at every application.

For [Campaign 23](../campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule), take $a,b\ne0,1$ and
$$
 f=\frac{(1-a)(1-b)t}{(t-a)(t-b)},\qquad
 x=\frac{(1-a)t}{t-a},\quad d=\frac1a,\quad e=\frac{a(1-b)}{(1-a)b}.
$$
Then $W=1/b$ and $exV/U=f$. These parameters allow $a=b$ and $ab=1$. The normalization in §1 covers double zeros too. For $d=e=1$ the formula reduces modulo inversion to the distribution identity $[x^2]=4[x]+4[-x]$.

## 3. Pass from one symbol to (S)

The relations preserve $J$ as in [Campaign 22, §3](../campaign22/PLAN.md#3-a-proposed-exact-matrix-test). Given a finite split combination in $\ker J$, replace every quadratic by §2. The remaining degree-one combination still has $J=0$ and so is a sum of three-term relations modulo constants and inversion by the [degree-one lemma](../campaign22/PLAN.md#a-solved-base-case-and-a-canonical-target-for-split-maps). This proves (S).

For an individual map, let $P$ contain the three fibres and infinity. Subtract the canonical expansion $N_P(f)$ of that lemma from the output of §2. The difference is closed and of degree at most one. Apply the lemma to the union of all points involved. This proves $[f]-N_P(f)\in V_0+\mathcal R$ with no assumption that intermediate labels stay in $P$.

**Implication.** For the unrestricted degree-two problem, [Step A](W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic) removes triangles with multiple irreducible vertices. For each remaining quadratic centre where (L) is available, subtract the **full** relations lifting its local witness. Their other terms are split. Once all centres have been removed, (S) finishes the reduction. In particular this works when every local input lies in a subgroup covered by the [rank-one proof](L-Z-C2.md) or [the proof for $\mathbb Z$](W3.md#73-theorem-l-holds-for-amathbb-z). It leaves general (L), the stricter $E$-only generation question and degree three and above open.

## 4. Replay

Run from the repository root with the [repository environment](../HANDOVER.md#5-set-up-and-check-everything).

~~~sh
.venv/bin/python -B roadmap/w3_split.py
~~~

The [checker](w3_split.py) compares the displayed formula term by term with the independent [Campaign 22 encoder](../campaign22/pilot/pilot.py) over $\mathbb Q(x,d,e)$ and on specializations. It also recomputes the integral tensor $J$ for every admissible normalized parameter pair over the prime fields of orders $2,3,5,7,11,13$, and rejects the excluded parameters. The proof for every field is the coefficient argument above.
