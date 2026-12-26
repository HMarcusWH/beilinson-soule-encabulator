# The remaining one-pair cubics as triangles

[Two-pair step](TWO-PAIRS.md) · [Free-parameter substitution](MIXED.md#31-move-the-rational-one-point-arbitrarily)

Work over any field $k$. Let $U$ be the rational weight-three symbol space modulo the unrestricted relations and symbols of degree at most two. By [the mixed cubic reduction](MIXED.md#1-split-zero-and-pole-fibres-suffice), every cubic with split zeros and poles and at least one rational one-point vanishes in $U$. Thus for cubics with exactly one irreducible quadratic $B$ among all three fibres, the remaining orientation to understand has $B$ among the zeros. Use even inversion if it occurs among the poles.

## 1. Two triples of equal sum

Fix $B$ and identify rational labels with the additive group $A=K^\times/k^\times$ for $K=k[t]/(B(t,1))$ by evaluating linear forms at $(\theta,1)$ as in [the two-pair step](TWO-PAIRS.md#1-parametrize-by-three-poles). In particular $0$ in $A$ denotes the original infinity. Write $\Sigma P$ for the group sum of the labels of a split binary form $P$, with multiplicity. Use the same letter for a multiset and its form up to scale.

For two split triples $P,O$ with $\Sigma P=\Sigma O$, scale the forms to have the same evaluation at $(\theta,1)$. Their difference is a multiple of $B$. Set
$$
 F(P,O)=\left[\frac{P-O}{P}\right]\in U
$$
when $P\ne O$, and set $F(P,P)=0$. This is independent of the common scale. If they share a label the class is zero by cancellation. Otherwise the argument is a cubic with poles $P$, ones $O$ and zeros $B$ together with the rational root $z$ of $(P-O)/B$. Conversely all cubics of the indicated orientation arise this way. Also $F(P,O)=-F(O,P)$ by the three-term relation, even inversion and the vanishing of $[O/P]$ in $U$.

For two split pairs $X,Y$ and $r\in A$ put
$$
 B_r(X,Y)=F(X\cup\{r+\Sigma Y\},Y\cup\{r+\Sigma X\}).
$$
This is skew in $X,Y$ and vanishes if they share a label, if their sums agree, or if $-r$ belongs to either pair. Every $F(P,O)$ is of this shape. Indeed, after distinguishing $p\in P,u\in O$, let $X=P-\{p\}$, $Y=O-\{u\}$. Then
$$
 t=\Sigma Y-p=\Sigma X-u,\qquad F(P,O)=B_{-t}(X,Y).
$$

## 2. A triangle on a line of split pairs

Take three distinct collinear split points $X,Y,Z$ of the plane of binary quadratics. For either root $t$ of $Z$ and every $r\in A$ we have
$$
 \boxed{B_{-t}(X,Y)=B_r(X,Y)+B_r(Y,Z)+B_r(Z,X).} \tag{1}
$$
This is an identity in $U$. It includes repeated roots within a pair.

**Proof.** If the line has a base point then all pairs share a label. If the line passes through $B$, the three sums agree by evaluation. In both cases everything vanishes. Otherwise the pairs have disjoint supports and pairwise distinct sums, since coincidence of evaluations up to scale would put $B$ on the line. Thus $P=X\cup\{p\}$ and $O=Y\cup\{u\}$, with $p=\Sigma Y-t$ and $u=\Sigma X-t$, have disjoint supports. The cubic defining $B_{-t}(X,Y)$ is genuine.

Choose the Möbius coordinate $x$ sending the extra zero $z$, pole $p$ and one-point $u$ to $0,\infty,1$. Use
$$
 f=\frac{xB_0}{A_0},\qquad A_0(1)=B_0(1)=1,\qquad
 L_0=\frac{xB_0-A_0}{x-1},\qquad
 T=L_0-B_0=\frac{B_0-A_0}{x-1}.
$$
Here $A_0,B_0,L_0$ represent $X,B,Y$ respectively. All group labels are still read in the original variable. The homogeneous quadratic difference $L_0-B_0$ has roots $p$ and the root of the linear form $T$. Since its evaluation at $B$ has class $\Sigma Y$, the latter root is $t$. Now $L_0-A_0=xT$ is the unique member up to scale of the pencil through $X,Y$ vanishing at $t$, so it is precisely $Z$. In particular $Z=\{z,t\}$.

Put $n=r+\Sigma Y$. If $n=p$ then $r=-t$ and the last two summands in (1) vanish. Otherwise let $n_x$ be its affine coordinate, $b$ the leading coefficient of $B_0$, and put
$$
 N=b(x-n_x),\qquad M=B_0-(x-1)N,\qquad S=L_0-xN,\qquad H=N-M.
$$
The forms $N,M,S,H$ are nonzero and of homogeneous degree one. Indeed $B_0$ is irreducible of degree two, $L_0$ has the same leading coefficient, $M(1)=1$, $S(0)=A_0(0)\ne0$, and $N=M$ would give $B_0=xM$. If $m,h$ denote the roots of $M,H$, evaluation at $B$ of $B_0=M+(x-1)N=xN-H$ after homogenization gives
$$
 p+m=u+n,\qquad p+h=z+n.
$$
Consequently $m=r+\Sigma X$, $h=r+\Sigma Z$.

Use [the substitution](MIXED.md#31-move-the-rational-one-point-arbitrarily) $R_3(x,N/M,M/S)$. Its three auxiliary expressions are $A_0/S,B_0/M,T/S$ and are nonzero. Its two possible cubic terms with arguments $MT/(A_0N)$ and $A_0N/(TS)$ have split zeros and poles and at least one rational one-point if cubic, by the differences $(M-S)B_0$ and $(S-M)L_0$. Thus both vanish in $U$. The remaining possible cubic terms are
$$
 -[f]+\left[\frac{-B_0S}{A_0 N}\right]
 +\left[\frac{B_0 S}{MTx}\right]
 -\left[\frac{B_0 S}{TxN}\right]=0.
$$
The three differences of denominator and numerator are $ML_0$, $HA_0$ and $HL_0$. Therefore the three classes after $-[f]$, including signs, are $B_r(X,Y)$, $B_r(Z,X)$ and $-B_r(Z,Y)$. The same identification holds with cancellation, since the corresponding triples then share a label. This proves (1). ∎

Conversely every genuine cubic in §1 determines such a triangle. The same calculation gives $Z=\{t,z\}$ on the line through $X,Y$ from $xT=L_0-A_0$. This line has no base point, and $p\ne u$ excludes equal sums. Thus $Z$ is distinct from both $X,Y$, since $t$ belongs to neither.

Write $\tau(X,Y,Z)$ for the value in (1). It is alternating, independent of the chosen root of $Z$, and satisfies the four-point identity on each line by cancellation of the $B_r$ terms with $r$ held fixed. One may also change either distinguished occurrence $p,u$ without changing the value for the same cubic. These statements give relations on $\tau$ and do not claim a presentation of $U$.

## 3. A sufficient condition for closedness to eliminate these triangles

For any odd function $\psi:A\to U$, set
$$
 [X:Y]_\psi=\sum_{a\in X,b\in Y}\psi(b-a),\qquad
 \Phi(X,Y)=[X:Y]_\psi+\psi(\Sigma X-\Sigma Y).
$$
A sufficient statement for the remaining one-pair step is the existence, for each $B$, of such a $\psi$ with
$$
 \tau(X,Y,Z)=\Phi(X,Y)+\Phi(Y,Z)+\Phi(Z,X) \tag{2}
$$
on the triangles with no base point and not through $B$.

Indeed with the notation of §2 the right side is
$$
 [P:O]_\psi+[O:z]_\psi+[z:P]_\psi. \tag{3}
$$
To check this, use $[p:Y]_\psi=[Y:t]_\psi$, $[X:u]_\psi=[t:X]_\psi$ and
$$
 u-p=\Sigma X-\Sigma Y,\quad z-u=\Sigma Z-\Sigma X,\quad p-z=\Sigma Y-\Sigma Z.
$$

Expression (3) is read off from $J$. Extract the $B$-coordinate of the last tensor component. Define a linear map on the original divisor space by
$$
 e_a\longmapsto e_a-e_\infty\quad(a\text{ finite rational}),\qquad
 e_B\longmapsto-2e_\infty,
$$
sending other quadratic primes to zero. Apply its exterior square to the first component of $J$, then apply $e_a\wedge e_b\mapsto-\psi(b-a)$. For the given cubic the wedge after this replacement is
$$
 (e_z-v_P)\wedge(v_O-v_P),\qquad v_S=\sum_{s\in S}e_s,
$$
and its value is (3), with multiplicities and infinity included. For a quadratic with zero $B$ and split poles and ones $P,O$ the value is $[P:O]_\psi=0$, since the two pairs have equal sum and simultaneous reflection about that sum reverses differences. A symbol missing $B$ or having it only in the one-fibre contributes zero.

After the [two-pair step](TWO-PAIRS.md), any remaining degree-two terms with at least two irreducible quadratics disappear by [Step A](W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic), whose coordinates all require two such primes and hence receive no contribution from the remaining cubics. Apply even inversion to put the single nonsplit zero or pole into the zero fibre. Thus (2) would imply that in a closed input the sum of the cubic classes in $U$ is zero, by applying the displayed functional separately for each $B$.

**Update, 26 December 2026.** The [six-term identity](SIX.md) proves (2) when the induced map from the minus part of configuration homology vanishes. This includes every finite field. The [correction theorem](CORRECTION.md) identifies its exact image. The general vanishing question remains open.

**Open step.** The [translation and reflection theorem](TRANSLATION.md) proves individual descent for a purely inseparable pair and explains why odd functions are natural. Formula (1) alone gives a common edge function on each pencil. Obtaining the special form (2) simultaneously on all pencils, or proving a different sufficient statement for closure, remains open here.

## 4. A finite test for the sufficient condition

Fix the field $\mathbb F_p$ and $B=x^2-D$ for the least positive nonsquare $D$ in the following rows. Work in a rational vector space $V$ freely generated by the disjoint equal-sum triples $(P,O)$ modulo skew symmetry. The labels are rational points of the line, with infinity included. For each pair of triples compute the extra zero $z$ by the pencil through $X,Y$ as in §2. Construct two maps.

- **Relations.** Let $R$ be the span in $V$ of (1) with all choices of distinguished points and parameter. Collect duplicates and identify overall signs. A shared point or equal pair sums gives a zero term.
- **Moments.** Use the linear map $M:V\to W$ given by (3), with $\psi(a)$ the universal odd symbol in the rational space $W$ on labels modulo $[a]+[-a]=0$. The coordinates of $M$ use just one representative of each two-element orbit of negation.

The [checker](w3_one.py) independently enumerates the triples to verify coverage. It computes $MR=0$ over the integers and the exact rank of $M$. A modular lower bound on the relation rank reaches $\dim V-\operatorname{rank} M$ in each row. This proves $R=\ker M$ over $\mathbb Q$ in these finite cases. The map $V\to U$ taking a generator to its actual cubic class kills $R$ by (1). Hence it factors through the image of $M$ and extends linearly to $W$, giving (2) for the indicated $B$.

| $p$ | $\dim V$ | Distinct relations up to sign | Rank of $M$ | Gap |
|---:|---:|---:|---:|---:|
| 3 | 8 | 20 | 1 | 0 |
| 5 | 72 | 657 | 2 | 0 |
| 7 | 328 | 6,588 | 3 | 0 |
| 11 | 2,748 | 132,480 | 5 | 0 |
| 13 | 6,118 | 390,915 | 6 | 0 |

Run the first three rows or the full table from the repository root.

    .venv/bin/python -B roadmap/w3_one.py
    .venv/bin/python -B roadmap/w3_one.py --full

In each of these fields every irreducible quadratic can be carried to the chosen one by an affine change of variable. Complete the square and scale by a square root of the ratio of the two nonsquares. This gives the same one-pair calculation for any centre. With [the two-pair step](TWO-PAIRS.md) and [the degree-two theorem](DEGREE-TWO.md), this proves unrestricted (G3) for inputs of degree at most three whose fibre factors have degree at most two over these five fields. The [averaging proof](SIX.md#6-consequences-and-limits) now replaces the finite rank step uniformly over finite fields. Both one-pair arguments leave irreducible cubic fibres outside the calculation.
