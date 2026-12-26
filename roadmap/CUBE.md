# A fixed formula for the correction at a quadratic point

26 December 2026 · [Configuration map](SIX.md) · [Local tensor](CORRECTION.md) · [Elliptic test](w3_elliptic.py)

**Theorem.** For each oriented one-pair cubic the formula below uses at most **216** quadratic column occurrences, followed by explicit degree-one corrections. On every input, including a noncycle, it leaves exactly the odd moment in a specified slot of $J$. Applied to a five-point configuration this is the image of its boundary. Hence the construction takes cycles to closed representatives with no search over growing sets of labels. It does not decide when these representatives vanish modulo formal relations.

## 1. The certificate on eight labels

Use [the notation for correction](CORRECTION.md#1-the-local-tensor). All tensors are rational and $A$ is any abelian group, written additively. For two pairs $X,Y$ of equal group sum put
$$
 C(X,Y)=(v_Y-v_X)\otimes v_X,\qquad v_X=\sum_{i\in X}e_i .
$$
Define $p_a(u)=(e_{a+u}-e_a)\otimes e_a$ and $f_a(u)=p_a(u)-p_0(u)$. We require
$$
 F(a,b,c)=f_a(b+c)-f_a(b)-f_a(c).
$$
Take the ordered list $0,c,b,b+c,a,a+c,a+b,a+b+c$, with indices $0$ through $7$. Concatenating two indices denotes a pair. The table gives $2F$ as the sum of the six positive columns minus the six negative columns.

| $+X$ | $+Y$ | $-X$ | $-Y$ |
|---|---|---|---|
| 03 | 12 | 24 | 06 |
| 05 | 14 | 07 | 34 |
| 07 | 25 | 25 | 34 |
| 25 | 07 | 34 | 25 |
| 34 | 07 | 35 | 17 |
| 27 | 36 | 47 | 56 |

**Verification.** Work in the free abelian group on $a,b,c$. On expanding the table the only surviving columns in the second tensor factor are $e_a,e_0$. Their first factors are $2(e_{a+b+c}-e_{a+b}-e_{a+c}+e_a)$ and $-2(e_{b+c}-e_b-e_c+e_0)$ respectively. The [Encabulator solution](evidence/w3-cube/solve.json) uses the [64 by 24 matrix](evidence/w3-cube/matrix.json) of **all** ordered distinct equal-sum pairs of pairs on these labels and the [target](evidence/w3-cube/target.json) for $F$. [The replay](w3_cube.py) regenerates both inputs and multiplies out every row with exact fractions.

Every assignment of the three generators induces a linear map on the free label space and its tensor square. It takes this equality to the desired identity. A collapsed pair of pairs contributes zero. Otherwise the two pairs are disjoint by cancellation in $A$, including when a point inside a pair repeats. At a quadratic centre $B$, each surviving column is the local tensor of a genuine quadratic by [the pencil construction](CORRECTION.md#1-the-local-tensor).

## 2. A correction even on a single face

Write an oriented cubic with poles $P$, ones $O$ and zeros $B,z$. Its local tensor is $\Delta\otimes W$ with $\Delta=v_O-v_P$ and $W=v_P-e_z$. Use occurrences with signs. For each of the four occurrences $a$ of $W$, its part before multiplying by its sign is
$$
 \sum_i\Delta_i p_a(i-a).
$$
Indeed $\sum\Delta_i=0$. Replace $p_a$ by $p_0+f_a$. On either triple use
$$
 f_a(b)+f_a(c)+f_a(d)=f_a(b+c+d)-F(a,b,c)-F(a,b+c,d)
$$
where $b,c,d$ are the labels of the triple minus $a$. The final sums agree for $P$ and $O$. Subtract the signed quadratic columns of §1 for the remaining four defects. For each occurrence of $p_0(u)$ subtract $\tfrac14 C((0,0),(u,-u))$ with the same coefficient. This leaves $(e_u-e_{-u})\otimes e_0/2$. Counting before cancellations gives at most $4(4\cdot12+6)=216$ columns.

The residual local tensor is $m\otimes e_0$, where
$$
 m=\tfrac12\sum_{a,i} W_a\Delta_i(e_{i-a}-e_{a-i}).
$$
It is the universal odd moment since pairing with any odd $\psi$ gives formula (2) of [the annihilator computation](CORRECTION.md#2-determine-the-annihilator-of-the-quadratic-columns). Restore infinity, with label $0$, and put $b_B=e_B-2e_0$. The tensor
$$
 J_*(m)=\tfrac12(b_B\wedge m)\otimes b_B
$$
has exactly the required components involving $B$ by direct expansion. The difference between the corrected $J$ and $J_*(m)$ is supported on rational points, has degree zero in every slot and has total wedge zero. Remove it by the [degree-one procedure](CORRECTION.md#3-complete-the-correction). For $s$ rational labels including infinity, at most $2\binom{s}{3}$ independent columns suffice by the [degree-one basis](../campaign22/PLAN.md#a-solved-base-case-and-a-canonical-target-for-split-maps).

On a five-point generator choose the cubic of [SIX §1](SIX.md#1-five-points), using zero on the specified degeneracies. Write $\widetilde T$ for this corrected representative and $C_{\rm odd}$ for the quadruple cochain of [CORRECTION §4](CORRECTION.md#4-image-of-the-configuration-map) with $\psi(u)=(e_u-e_{-u})/2$. We have shown
$$
 J\widetilde T=J_* C_{\rm odd} d .
$$
This is an equality on generators. Choices of representatives can be made on an oriented orbit basis, putting zero on orbits with an odd stabilizer. In the latter case the right side is already zero, and the original $T$ vanishes by alternation. Different choices give the same class on cycles by [CORRECTION §4](CORRECTION.md#4-image-of-the-configuration-map) and the injection into $U$. No evaluation of the motivic residue is built into this identity.

## 3. Exact elliptic exercise

Use $K=\mathbb Q(y)[\theta]/(\theta^2-y^3-17)$ and the six points
$$
 \infty,\quad 0,\quad 1,\quad \theta,\quad 2+3\theta,\quad 1+y+(3-y)\theta .
$$
Their coordinates generate $K$. The last coordinate recovers $y$ after subtracting $1+3\theta$ and dividing by $1-\theta$. The [checker](w3_elliptic.py) evaluates determinants in this field, recovers the pole and one triples, and verifies the binary form identities over $\mathbb Q(y)$ by clearing coefficients. It reconstructs $J$ directly from the three fibres for each cubic, quadratic and degree-one column. It tests the displayed identity face by face and then sums the six signed faces. With repeated identical ordered columns collected **within each face**, the counts are six cubics, 899 quadratic and 2,001 degree-one terms. All six single deletions give nonzero tensors. These counts describe the implementation and make no minimality claim.

The full run adds the points $2$ and $5-2\theta$, testing every six-subset and detecting 156 omissions of a face with nonzero moment. A zero-moment face cannot be detected by this check. These inputs are boundaries by construction. The experiment checks the lift on the actual field, with no inference about arbitrary classes of $D(K)^-$.

    .venv/bin/python -B roadmap/w3_cube.py
    .venv/bin/python -B roadmap/w3_elliptic.py --full

Regenerate into a temporary directory with [Encabulator 2](../ENCABULATOR.md) and use the independent checker.

    out=$(mktemp -d)
    .venv/bin/python -B roadmap/w3_cube.py --generate "$out"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$out/solve.json" "$out/matrix.json" "$out/target.json"
