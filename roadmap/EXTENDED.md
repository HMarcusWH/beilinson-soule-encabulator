# Extending the one-pair calculation to all quadratic points

[One-pair triangles](ONE-PAIR.md) · [Correction](CORRECTION.md) · [Quartic table](CUBIC.md#6-a-quartic-relation-and-its-remaining-terms)

Fix an irreducible quadratic $B$ and let $A=k_B^\times/k^\times$ be its additive group of directions. Write $U$ for the quotient of rational weight-three symbols over $k(t)$ by unrestricted relations and symbols of degree at most two. Let $U_B$ be its further quotient by the classes of cubics satisfying both of the following conditions.

- All the primes of the three fibres have degree at most two.
- The zero and pole fibres do not contain $B$. The one-fibre may contain it.

The formulas below in $U_B$ are formal over any field. In characteristic zero, subject to the comparisons used for [residue support](PURITY3.md), passing to this quotient preserves the entire [closed class space](CORRECTION.md#5-the-endomorphism-at-a-quadratic-point) $H_B$. We give the justification because vanishing in an arbitrary larger quotient would not suffice.

## 1. Why the extra quotient is safe for the closed classes

Assume characteristic zero and the cited comparisons. We claim that $H_B\to U_B$ is injective. If an element of $H_B$ maps to zero, its closed representative is congruent modulo relations to a sum of the cubics killed above and terms of degree at most two. This latter sum is itself closed. We check that it admits a closed representative with no quadratic $B$ in its three fibres.

Run [three-pair descent](MIXED.md#3-remove-three-nonsplit-fibres-from-a-closed-combination). On a triple involving $B$ only the orientation with $B$ in the one-fibre occurs. Its total coefficient is therefore zero by the three-coordinate projection of $J$. Change each such occurrence to a fixed representative of this orientation. In the free-parameter table $B$ here plays the role of the residual one-pair $L$. The other cubic terms have $L$ only in a difference or not at all. Triples missing $B$ stay free of it. Consequently every remaining cubic still satisfies the two conditions above.

Run [two-pair descent](TWO-PAIRS.md). If $B$ occurs in a cubic with two nonsplit pairs, the split fibre is a zero or pole fibre, so inversion suffices to put the poles in split position. Again $B$ is the one-pair $L$ in the free-pole calculation. Each of the smaller cubic terms either misses $B$ or has it only in the one-fibre. The symmetry and merging steps use these same identities. Terms missing $B$ require no such prime in the calculation. Finally reduce the cubics with $B$ as their only nonsplit pair by the [split zero and pole result](MIXED.md#1-split-zero-and-pole-fibres-suffice).

Now there are no cubic occurrences of $B$. Apply [Step A](DEGREE-TWO.md#2-remove-multiple-irreducible-vertices) to remove degree-two terms with multiple nonsplit pairs. The remaining degree-two part containing $B$ has zero $J$-coordinates involving $B$. Its rational remainder can be corrected by degree-one symbols, as in [the correction argument](CORRECTION.md#3-complete-the-correction). That closed degree-two combination vanishes modulo constants and relations. This proves the claimed removal.

By [residue support](PURITY3.md) the new representative has zero residue at $B$. The residue at $B$ is injective on $H_B$ by [the endomorphism calculation](CORRECTION.md#5-the-endomorphism-at-a-quadratic-point), proving the claim. This argument uses no assumption that the residue group vanishes.

## 2. Extended triangles

Let $X$ be any point of the projective plane of binary quadratics other than $B$. Write $dX\in A$ for its evaluation class at the chosen root of $B$. This is $\Sigma X$ when $X$ splits. Denote the linear form of a rational label $a$ by $\ell_a$, up to scale.

For $X,Y\ne B$ and $r\in A$, take cubics
$$
 P=X\ell_{r+dY},\qquad O=Y\ell_{r+dX}
$$
scaled to agree at $B$. Define
$$
 E_r(X,Y)=\left[\frac{P-O}{P}\right]\in U_B
$$
if $P\ne O$, and zero otherwise. The difference is divisible by $B$. A common factor in $P,O$ gives zero by cancellation. In particular $E_r=0$ if $dX=dY$ or $X,Y$ share a root. Even inversion and the three-term relation give skew symmetry in $X,Y$, since $[O/P]$ is killed in $U_B$.

For collinear $X,Y,Z\ne B$ put
$$
 \tau_B(X,Y,Z)= E_r(X,Y)+E_r(Y,Z)+E_r(Z,X). \tag{1}
$$
This is independent of $r$ for **all** collinear triples. When $Z$ is split and $t$ is either root, it equals $E_{-t}(X,Y)$.

To verify the last assertion, use the [one-pair substitution](ONE-PAIR.md#2-a-triangle-on-a-line-of-split-pairs). Base-point lines and lines through $B$ give zero, and repeated vertices are immediate by skew symmetry or cancellation. In the remaining case $X,Y$ may now be nonsplit. The triples $X\ell_{dY-t}$ and $Y\ell_{dX-t}$ are still disjoint. Indeed a coincidence of appended points would give equal sums, while coincidence of an appended point with a root of the opposite pair forces the opposite pair to split and contain $t$. The extra zero $z$ is still the other root of $Z$ by the same calculation with $xT=L_0-A_0$.

In the notation of that substitution the terms $MT/(A_0N)$ and $A_0N/(TS)$ have differences $(M-S)B_0$ and $(S-M)L_0$. Here $A_0,L_0$ represent $X,Y$ and $B_0$ represents $B$. The two terms vanish in $U_B$ by its definition. The remaining four cubic rows give exactly (1) with left side $E_{-t}(X,Y)$. The evaluation identities for the roots of $M$ and $N-M$ use only $dX,dY,dZ$, with no splitting assumption on $X,Y$.

Every line not through $B$ has a split member, by taking a member vanishing at a rational point. For a triple without a split vertex, insert that member into each of the three edges of (1). Skew symmetry cancels the added edges, expressing the value as the sum of three already independent values. The usual alternating four-point identity follows on every line. For split triples the result agrees with the image of the original $\tau$.

## 3. A compatibility between pencils

Take an irreducible quadratic $L\ne B$. For this paragraph only, use the additive group $A_L=k_L^\times/k^\times$ to label rational points. Put $D=[B]_{L}$ for the evaluation class of $B$ at $L$ and $\sigma(a)=D-a$. In the original $A$-labels the same permutation is $a\mapsto dL-a$. Both descriptions send a point to the other root of the member of the pencil $BL$ vanishing there.

For split pairs $X=(a,b),Y=(c,d)$ of equal $A_L$-sum set
$$
 Q_L(X,Y)=\tau_B(X,L,Y).
$$
Then for three such pairs on the same line,
$$
 Q_L(X,Y)+Q_L(Y,Z)+Q_L(Z,X)=-\tau_B(X,Y,Z). \tag{2}
$$
This follows by expanding (1). In addition
$$
 Q_L((a,b),(c,d))=Q_L((a,\sigma(c)),(\sigma(b),d)). \tag{3}
$$
The new pairs have equal sum but generally belong to another line through $L$.

Indeed $Q_L(X,Y)=E_{-c}(X,L)$, where $-c$ in the subscript means the negative of the original $A$-label of that rational point. Its pole triple is $(a,b,\sigma(c))$, and its numerator and one-fibre are multiples of $B,L$ respectively. This determines the rational function uniquely, since the spaces of linear multiples of $B,L$ are complementary in the space of cubics. The other side of (3) has precisely the same pole triple in another order. The equality survives cancellation, including $X=Y$. Equivalently $Q_L$ is a symmetric function of the four slots $(a,b,\sigma(c),\sigma(d))$ of sum $2D$. The first three slots permute as poles, and the last two interchange by choosing the other root of $Y$ in (1).

A conditional form of (3) also holds when $L$ splits. In the original $A$-labels let $\sigma_L(a)=dL-a$. For any two split pairs $U,V$ on a line with $L$, exchange one entry $b$ of $U$ with one entry $c$ of $V$ while applying $\sigma_L$ to both moved entries. Call the resulting pairs $U',V'$. **If** $U',V'$ are also collinear with $L$, then
$$
 \tau_B(L,U,V)=\tau_B(L,U',V'). \tag{3a}
$$
In fact the preceding proof needs only the two collinearities. With the chosen roots $c$ and $\sigma_L(b)$ the two pole triples agree. Alternatively the two appended one-points have labels $dU-c=dU'-\sigma_L(b)$, so both full triples defining the symbols agree. This includes all repeated or cancelling cases.

## 4. A quartic identity with no quartic remainder

Suppose a genuine quartic $f$ has fibres as follows, with multiplicities:
$$
 \text{zeros } B+\{z,k_0\},\qquad
 \text{poles }\{i,m\}+X,\qquad
 \text{ones }\{o,n\}+Y.
$$
Here $z,k_0,i,m,o,n$ are rational and $X,Y$ are arbitrary quadratic points. Assume the pairs singled out in the pole and one fibres satisfy
$$
 i+m=o+n\quad\text{in } A. \tag{4}
$$
Then $dX=dY=:s$ by evaluation at $B$. We give the value of $[f]$ in $U_B$ by four extended cubic terms. Repeating the construction for another admissible choice gives an identity between sums of cubic terms.

Take $x$ sending $z,i,o$ to $0,\infty,1$. Use $B_0$ for the polynomial representing $B$, and choose $M$ with root $m$ and $M(1)=B_0(1)$. Put
$$
 S=\frac{B_0-M}{x-1}.
$$
This linear form has root $n$ by (4) and evaluation at $B$. Its affine degree is one since $B_0$ is irreducible quadratic. Scale the quadratic $A_0$ representing $X$ by $A_0(0)=S(0)$, possible because $z$ is neither pole nor one-point. Define
$$
 K_0=\frac{A_0-(1-x)S}{x},\qquad J_0=A_0+B_0=M+xK_0.
$$
These are respectively of degrees at most one and two. The form $J_0$ represents $Y$. Indeed write $1-f=(1-x)S Y_0/(MA_0)$, absorbing all scales into $Y_0$. Since $f$ vanishes at $B$ and $M=(1-x)S$ modulo $B_0$, the difference $Y_0-A_0$ is a scalar multiple of $B_0$. At zero the difference equals $M(0)-S(0)=B_0(0)$, proving $Y_0=J_0$. It follows that
$$
 f=\frac{xK_0B_0}{MA_0}.
$$
In particular $K_0$ is nonzero and has root $k_0$.

Set
$$
 C=MS+K_0S-K_0M,\qquad H=S-M,\qquad I=K_0-S.
$$
Here $C$ is regarded as a homogeneous quadratic. The equality $(x-1)C=K_0B_0-MA_0$ shows that $C$ is neither zero nor proportional to $B_0$, since $MA_0$ is nonzero at $B$. Also $H\ne0$ since $B_0$ is irreducible.

Use $R_3(x,S/M,K_0/S)$, the [quartic table](CUBIC.md#6-a-quartic-relation-and-its-remaining-terms) with $N=S$. Its three auxiliary expressions are $A_0/S,B_0/M,C/(MS)$ and are nonzero. Its cubic factor $L$ is $SJ_0$. Cancelling $S$ in the other two quartic terms lowers both to degree at most three. The possible terms of degree at least three, apart from $-[f]$, are the following, using even inversion.

| Sign | Argument | Denominator minus numerator |
|---|---|---|
| $+$ | $C/(A_0 S)$ | $I B_0$ |
| $+$ | $B_0 K_0/(M A_0)$ | $(1-x)C$ |
| $+$ | $B_0 S/(Cx)$ | $H A_0$ |
| $+$ | $-Cx/(M A_0)$ | $S J_0$ |
| $+$ | $-B_0 K_0/C$ | $S J_0$ |
| $-$ | $C/(A_0K_0)$ | $I J_0$ |
| $-$ | $B_0 M/(Cx)$ | $H J_0$ |

In particular the middle entry $-A_0S/(SB_0)$ of the fifth row of the original table has degree at most two. All factors in the new table have degree at most two, and rows one, four and six vanish in $U_B$. If $I=0$ the affected terms are constants. The four remaining rows give
$$
 \boxed{[f]=E_{o-s}(X,C)+E_{z-s}(C,X)+E_{i-s}(C,Y)-E_{z-s}(C,Y).} \tag{5}
$$
For example the second row has poles $X$ together with $m$ and ones $C$ together with $o$. The third row has poles $C$ together with $z$ and ones $X$ together with the root of $H$. The same identification works for the last two surviving rows, using the pole at $i$ in the fifth row. The displayed differences have the indicated homogeneous degrees after including the infinity factors. Common factors give zero on both sides of the corresponding cubic identification. The table before projecting to $U_B$ also gives an unrestricted degree reduction of $[f]$ to symbols of degree at most three.

The symbolic [checker](w3_extended.py) compares the eight distinguished terms to the general encoder and verifies all differences and degree bounds.

## 5. Eliminate the auxiliary quadratic from the result

Put $P=\{i,m\}, O=\{o,n\}, Z=\{z,k_0\}$. Formula (5) has a simpler geometric form:
$$
 \boxed{[f]=\tau_B(Y,Z,P)-\tau_B(X,Z,O)\quad\text{in }U_B.} \tag{6}
$$
In particular, when both remaining pairs $X,Y$ split, only the original split-triangle values are needed. The two indicated collinearities follow from
$$
 xK_0=A_0-(1-x)S=J_0-M
$$
with $M$ homogenized to degree two, giving $P$.

For the proof put
$$
 U_1=(s-o,k_0),\quad V_1=(s-z,n),\quad
 U_2=(s-i,k_0),\quad V_2=(s-z,m).
$$
The four cubic arguments in (5) have extra zeros $k_0,n,k_0,m$ respectively. Each is a genuine cubic. For the first the zero $k_0$ is disjoint from the poles of $f$. For the others $C$ does not vanish at $n,k_0,m$, as follows immediately by substituting the corresponding roots of $S,K_0,M$ in $C$. The three labels are in distinct fibres of $f$. The other poles $z,i,z$ in those rows cannot coincide with their corresponding zeros. Thus by §2 the first two extended terms in (5) use the triangles on $X,C,U_1,V_1$ and the other two use those on $C,Y,U_2,V_2$. In particular both sets of four points are collinear. Explicitly (5) reads
$$
 \tau_B(X,C,U_1)-\tau_B(X,C,V_1)
 +\tau_B(C,Y,U_2)-\tau_B(C,Y,V_2).
$$
The four-point identity makes this
$$
 \tau_B(C,U_1,V_1)-\tau_B(X,U_1,V_1)
 +\tau_B(Y,U_2,V_2)-\tau_B(C,U_2,V_2).
$$

Since $dC=s+n-i$, the exchange (3a) at $C$ taking $s-o,n$ to $s-i,m$ changes $(U_1,V_1)$ into $(U_2,V_2)$. The two terms at $C$ cancel. At $X$ the exchange of $s-o,s-z$ gives $(Z,O)$, and at $Y$ the exchange of $s-i,s-z$ gives $(Z,P)$. This proves (6).

## 6. A family of identities on the original split triangles

Suppose the pole labels of a quartic are $p_1,p_2,p_3,p_4$ and the one labels are
$$
 q_1=p_1+h,\qquad q_2=p_2-h,\qquad q_3=p_3-h,\qquad q_4=p_4+h
$$
in $A$. Write $P_{ij}=\{p_i,p_j\}$ and $O_{ij}=\{q_i,q_j\}$. If the zeros are $B+Z$ with $Z$ split, then the two choices of matched pairs $12$ and $13$ give
$$
 \begin{aligned}
 &\tau_B(O_{34},Z,P_{12})-\tau_B(P_{34},Z,O_{12})\\
 &\qquad=\tau_B(O_{24},Z,P_{13})-\tau_B(P_{24},Z,O_{13}). \tag{7}
 \end{aligned}
$$
This takes place in $U_B$. Under the comparisons of §1 in characteristic zero it holds in $U$ too. The justification uses the zero-moment test.

For an odd $\psi$, replace every triangle by its [one-pair moment](ONE-PAIR.md#3-a-sufficient-condition-for-closedness-to-eliminate-these-triangles) $\delta\Phi$. The three pair-sum terms on the two triangles on the left of (7) cancel in the difference since $dO_{34}=dP_{34}$ and $dP_{12}=dO_{12}$. The remaining expression is
$$
 [P_*:O_*]_\psi+[O_*:Z]_\psi+[Z:P_*]_\psi,
$$
where $P_*,O_*$ are the full quadruples. Indeed the additional within-match terms $[P_{12}:O_{12}]_\psi$ and $[P_{34}:O_{34}]_\psi$ vanish by oddness and reflection. The right side gives the same expression. Thus the difference has zero moments, belongs to $H_B$ by [correction](CORRECTION.md), and maps to zero in $U_B$. Apply §1.

Here is a direct parametrization producing instances without solving for roots of quadratic polynomials. Write $\ell_w(t)=\alpha(w)t+\beta(w)$ for the unique linear polynomial with $\ell_w(\theta)=w$ in $K=k_B$. Choose $u\in K^\times\setminus k^\times$ representing $h$ and choose $w_1,w_2,w_3\in K^\times$. Set $v_1=uw_1$, $v_2=w_2/u$, $v_3=w_3/u$. Require all six leading coefficients to be nonzero. Determine $w_4$ up to $k^\times$ by
$$
 \left(\prod_{j=1}^3\alpha(w_j)\right)\alpha(w_4)
 =\left(\prod_{j=1}^3\alpha(v_j)\right)\alpha(uw_4)
$$
and put $v_4=uw_4$. This is a linear equation with a unique projective solution because $\alpha$ and $\alpha\circ u$ are independent as functionals, their kernels being $k$ and $u^{-1}k$. Both leading coefficients on that solution are nonzero. Take the classes of $w_j,v_j$ as $p_j,q_j$ and require the two multisets to be disjoint. With $P=\prod\ell_{w_j}$ and $O=\prod\ell_{v_j}$ the function $f=(P-O)/P$ is a genuine quartic. The difference is divisible by $B$ by evaluation, and it vanishes at infinity as a homogeneous quartic by the equation for the leading terms. Hence $Z$ splits.

For example over $\mathbb Q$ take $B=t^2+1$, $u=1+\theta$ and $w_j=\theta+c_j$ with $(c_1,c_2,c_3)=(2,3,4)$. Then $c_4=-7/9$ and
$$
 \begin{aligned}
 P&=(t+2)(t+3)(t+4)(t-7/9),\\
 O&=(t+1/3)(t-2)(t-5/3)(t-8),\\
 P-O&=\tfrac{88}{9}(t^2+1)(2t-1).
 \end{aligned}
$$
The two distinguished zeros are infinity and $1/2$.

    .venv/bin/python -B roadmap/w3_extended.py

**Limit.** These identities extend the available moves to nonsplit auxiliary points and matched quartics. They do not prove that the induced map from $D(k_B)^-$ vanishes. In particular the primitives in (2) are indexed by $L$ and need not agree away from their respective pencils.
