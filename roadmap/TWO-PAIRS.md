# Remove two nonsplit pairs in a closed cubic combination

[Three nonsplit pairs](MIXED.md#3-remove-three-nonsplit-fibres-from-a-closed-combination) · [Quartic table](CUBIC.md#6-a-quartic-relation-and-its-remaining-terms)

**Proposition.** Let $k$ be a field. Given a rational $J$-closed combination of degree at most three in which all prime factors have degree at most two, one can reduce to symbols of degree at most two and cubics with at most one irreducible quadratic in their three fibres altogether. The reduction uses only the unrestricted formal relations. In particular it works for inseparable quadratic factors.

Use the [three-pair reduction](MIXED.md#3-remove-three-nonsplit-fibres-from-a-closed-combination) first. If three irreducible quadratics still occur on a single symbol, its degree is two. On any fixed such triple there is just one triangle, since the three forms span a pencil and the scalar in the function is fixed by the one-fibre. The all-distinct projection of $J$ used in that reduction kills this triangle modulo the three-term relation and constants. Thus assume every symbol contains at most two irreducible quadratics.

Let $U$ be the rational symbol space modulo relations, degree at most two, and cubics with at most one irreducible quadratic and no higher prime. In $U$ it suffices to compute cubics with **split poles**. Indeed among three fibres having only two nonsplit pairs one splits entirely. Inversion exchanges zeros and poles. If only the one-fibre splits, use the three-term relation followed by inversion to obtain two symbols with split poles. Do this also for degree-two symbols involving two irreducible quadratics, keeping their actual coefficients in the closed input. All these operations preserve $J$.

## 1. Parametrize by three poles

Fix distinct homogeneous irreducible binary quadratics $B,L$ for the zero and one fibres, respectively. In the quadratic field $K=k[t]/(L(t,1))$ write $\theta$ for the image of $t$. Identify rational labels with
$$
 A=K^\times/k^\times
$$
by sending a point to the class of its vanishing linear form evaluated at $(\theta,1)$. This is a bijection because evaluation on linear forms identifies the two-dimensional vector space with $K$. Write the group additively. The original infinity label is $0$. Put
$$
 D=[B(\theta,1)]\in A,\qquad \sigma(a)=D-a.
$$
This involution requires no separability. Labels and evaluations below always refer to the original variable, even after changing coordinates in a calculation.

For $p,q,r\in A$ write $P$ for the product of their linear forms. There are unique linear forms $Z,V$ with
$$
 P=ZB+VL.
$$
Indeed $B,L$ are coprime, so their two spaces of linear multiples are complementary in the space of cubics. Neither $Z$ nor $V$ is zero because $P$ splits. Write $F(p,q,r)\in U$ for the class of $ZB/P$. Its rational zero before cancellation is the root $z$ of $Z$. Evaluating at $\theta$ gives
$$
 z=p+q+r-D .
$$
If a pair among $p,q,r$ sums to $D$, the remaining pole is $z$ and the function reduces to degree two, so $F(p,q,r)=0$. Conversely this is the only possible cancellation. Every genuine cubic with these residual pairs and split poles has the indicated form by the uniqueness of $Z,V$. No choices of scales affect its class.

## 2. A relation with a free pole

We claim that for every $n\in A$,
$$
 F(p,q,r)-F(n,q,r)+F(n,\sigma(p),z)=0. \tag{1}
$$

For a genuine cubic choose a coordinate $x$ sending the rational zero $z$, the chosen pole $p$, and the rational one-point to $0,\infty,1$ respectively. Write $f=xB_0/A_0$ with $B_0(1)=A_0(1)=1$. Here $B_0$ is the transformed zero pair and $A_0$ the product of the two remaining pole forms, written as polynomials of degree at most two. The affine degree of $B_0$ is exactly two. Set
$$
 L_0=\frac{xB_0-A_0}{x-1},\qquad
 T=L_0-B_0=\frac{B_0-A_0}{x-1}.
$$
The polynomial $L_0$ represents the transformed irreducible one pair. The nonzero form $T$ has homogeneous degree one. Its root is $\sigma(p)$ since the homogeneous difference of the two degree-two forms $L_0-B_0$ is the product of the linear forms of $p$ and of the root of $T$, and its value at $\theta$ has class $D$. This remains true when $T$ is constant in $x$.

For $n\ne p$ let $n_x$ denote its finite coordinate and let $b$ be the leading coefficient of $B_0$. Set
$$
 N=b(x-n_x),\qquad M=B_0-(x-1)N,\qquad S=L_0-xN .
$$
Both $M,S$ have affine degree at most one, with $M(1)=1$ and $S(0)=L_0(0)\ne0$. They satisfy $A_0=S+x(M-S)$ and $T=N+S-M$. Thus [the free-parameter substitution](MIXED.md#31-move-the-rational-one-point-arbitrarily) applies unchanged to $R_3(x,N/M,M/S)$. It uses no irreducibility of $A_0$. Its possible cubic terms, modulo inversion, are
$$
 -[f]+[d]+[a]+[b']-[g]-[h]
$$
with
$$
 d=\frac{-B_0 S}{A_0 N},\quad
 a=\frac{MT}{A_0 N},\quad
 b'=\frac{B_0 S}{MTx},\quad
 g=\frac{B_0 S}{TxN},\quad
 h=\frac{A_0 N}{TS}.
$$
The three terms $a,b',h$ have at most one irreducible pair since $A_0$ splits. The differences of denominator and numerator for $d,g$ are $ML_0$ and $(N-M)L_0$, respectively. Both linear factors are nonzero since $N=M$ would give $B_0=xM$. Thus their classes are $F(n,q,r)$ and $F(n,\sigma(p),z)$, even if they reduce to degree two. This yields (1) with the displayed signs.

For $n=p$ the last term of (1) is zero by the complementary pair $p,\sigma(p)$. If $p,q,r$ already contain a complementary pair, check (1) directly. When $q+r=D$, one has $z=p$ and all terms vanish. When $p+q=D$, one has $z=r$ and $\sigma(p)=q$, so the last two terms cancel. The case $p+r=D$ is identical with the labels exchanged.

## 3. From four symmetric slots to a function of one label

Write $s=\sigma(z)=2D-p-q-r$. Substituting $n=s$ in (1) gives $F(p,q,r)=F(s,q,r)$, because the third term contains $s,\sigma(s)$. Thus $F$ defines a symmetric function $G(p,q,r,s)$ on four labels summing to $2D$. For two pairs $X=(a,b)$ and $Y=(c,d)$ of equal sum put
$$
 E(X,Y)=G(a,b,\sigma(c),\sigma(d)).
$$
Given another pair $X'=(n,a+b-n)$, apply (1) to $p=a,q=\sigma(c),r=\sigma(d)$. It gives
$$
 E(X,Y)=E(X',Y)-E(X',X).
$$
In particular $E$ is a difference of potentials on every set of equal-sum pairs. Define
$$
 \beta(a,b)=E((a,b),(a+b,0)).
$$
Then $E((a,b),(c,d))=\beta(a,b)-\beta(c,d)$ and $\beta(a,0)=0$.

The symmetric function $\beta$ is a two-cocycle. Indeed the difference $\beta(a,b)-\beta(b,c)$ compares the unordered pairs $(a,\sigma(a+b))$ and $(c,\sigma(b+c))$ with the other two slots $b,D$ fixed. It is
$$
 E((a,\sigma(a+b)),(c,\sigma(b+c)))
 =G(a,b+c,\sigma(a+b),\sigma(c)).
$$
The difference $\beta(a,b+c)-\beta(a+b,c)$ compares $(a,b+c)$ and $(a+b,c)$ with the other two slots $\sigma(a+b+c),D$ fixed. It gives the same value.

It follows that there is a function $\phi:A\to U$ with
$$
 \beta(a,b)=\phi(a)+\phi(b)-\phi(a+b).
$$
For an elementary proof, give $U\oplus A$ the abelian group law $(v,a)+(w,b)=(v+w+\beta(a,b),a+b)$. The embedded $U$ stays injective after tensoring over $\mathbb Z$ with $\mathbb Q$. Choose a rational linear retraction to $U$ and evaluate it on $(0,a)$ to obtain $\phi(a)$.

Now
$$
 G(a,b,c,d)=\phi(a)+\phi(b)-\phi(\sigma(c))-\phi(\sigma(d)).
$$
Symmetry between $a$ and $c$ implies that $\phi(a)+\phi(\sigma(a))$ is constant, since $a,c$ may be prescribed arbitrarily and the two other labels then chosen to reach sum $2D$. Subtract half this constant from $\phi$ to obtain $\psi:A\to U$ with $\psi(\sigma(a))=-\psi(a)$. Consequently
$$
 F(p,q,r)=\psi(p)+\psi(q)+\psi(r)-\psi(z). \tag{2}
$$

## 4. Closedness detects the class

For each fixed ordered pair $B,L$, use the corresponding $\psi$. Write $J_{a\wedge L,B}$ for the coordinate with first wedge $e_a\wedge e_L$ and last factor $e_B$, with the indicated order of wedge factors. Denote the original infinity label by $\infty$. Apply the following linear functional with values in $U$ to the actual tensor $J$:
$$
 -\sum_{a\ne\infty}(\psi(a)-\psi(\infty))J_{a\wedge L,B}
       +2\psi(\infty)J_{B\wedge L,B}. \tag{3}
$$
The sum runs over finite rational labels and is finite on each tensor.

On $ZB/P$ the first coordinates are the finite coefficients of $[z]-[p]-[q]-[r]$ in the free vector space of labels. The last coordinate in (3) is $1$. Thus (3) gives exactly (2), since the coefficient sum including infinity is $-2$. On a quadratic with these same zero and one pairs and split poles, the two poles have sum $D$ by evaluation at $\theta$. Formula (3) gives their two $\psi$-values added, hence zero. On the opposite orientation with $L$ in the zero fibre and $B$ in the one fibre there is no $B$ in the last factor of $J$. Terms missing either prime contribute zero as well.

Applying (3) to the closed sum therefore gives zero for the sum of all the indicated cubic classes in $U$. Do this for each ordered pair. This proves the proposition. ∎

The following appendix gives a finite procedure for this step. The [one-pair case](SIX.md) closes for finite fields and remains open in general. Use the [symbolic verification](w3_quartic.py) and [finite cocycle checks](w3_pairs.py) from the repository root.

    .venv/bin/python -B roadmap/w3_quartic.py
    .venv/bin/python -B roadmap/w3_pairs.py

## Appendix. Recovering a finite witness by merging labels

One can dispense with the rational retraction in §3 and the function $\psi$. Retain the symmetric cocycle $\beta$ constructed there. For a fixed ordered pair $B,L$ as in §4, a genuine cubic satisfies
$$
\begin{aligned}
 F(p,q,r)
 &=E((p,q),(\sigma(r),z))\\
 &=\beta(p,q)-\beta(\sigma(r),z)\\
 &=\beta(p,q)+\beta(p+q,r)-\beta(z,D).
\end{aligned}
$$
Indeed $z+\sigma(r)=p+q$. Apply the cocycle identity to $(z,\sigma(r),r)$, using $\beta(\sigma(r),r)=0$ by the complementary pair. For a quadratic with the same ordered primes and poles $p,q$, insert the zero term $\beta(p,q)$, since $p+q=D$. Include these terms with the actual coefficients of the closed sum in the orientations chosen in §4.

To the cost $\beta(a,b)$ of merging the labels $a,b$ into $a+b$ attach the formal boundary $[a]+[b]-[a+b]$ in the free vector space on **all** labels, including infinity. The cubic expression above has boundary $[p]+[q]+[r]-[z]-[D]$, and the quadratic expression has boundary $[p]+[q]-[D]$. The sum of the coefficients of these symbols is zero by $J_{B\wedge L,B}=0$, so the contributions $-[D]$ cancel. The coefficient at every finite label $a$ in the remaining boundary is $-J_{a\wedge L,B}=0$. Its total coefficient is twice the sum of the symbol coefficients, also zero. This proves cancellation at infinity as well.

Clear denominators and separate the positive and negative costs, with repetitions. The boundary equality says that the multiset of all positive input pairs together with the negative output labels is the same as the multiset of all negative input pairs together with the positive output labels. Here each pair contributes its two occurrences separately. Start from this common multiset. Merge all positive pairs in the first description, or all negative pairs in the second. Both routes leave precisely the multiset of all output labels. If nonempty, finish both routes with identical merges to one label.

These complete merge trees have equal cost. Reassociation of three subtrees preserves the cost by the cocycle identity, and exchanging two children preserves it by symmetry. To compare the trees, reassociate each to a left-associated expression, then match the leaf orders by adjacent swaps, temporarily grouping the two leaves being swapped. This uses finitely many identities from §3, each obtained from (1). Cancelling the common final merges and dividing by the cleared denominator yields the desired relation. Retain all smaller terms of the defining relations throughout to recover a finite witness for the two-pair step.
