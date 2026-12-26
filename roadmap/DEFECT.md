# A two-term calculation for elliptic cubes of defect at most two

26 December 2026 · Research proof for review · [Rank-two cubical model](TREES.md)

Let $E$ be an elliptic curve over $k=\overline{\mathbb Q}$. Use the rational complex $\mathcal C$ and the signs of [TREES §1](TREES.md#1-the-chains-and-signs). Write $E(k)$ additively. A sum of points inside $\mathcal O(\cdots)$ denotes a divisor unless expressly identified with a point by the group law.

**Result.** There is an increasing filtration by subcomplexes $\mathcal C^{\le r}$. In degree four $r=4$ already includes all generators. Defect one has zero fourth homology. Defect at most two has a fourth homology given by the kernel of an explicit map on quadruples of points, equations (3)–(5) below. Representatives and the reductions to those representatives use finite sums. The fixed-sum families in this kernel, including explicit odd classes, all bound in defect three by §5. Higher defects can supply further relations and classes. We do not infer a nonzero class of $K_4^{(2)}$ from a nonzero kernel here.

## 1. Defect and a distinguished orientation

For a cube with underlying bundle $D$ and $p$ marks take a line in the generic fibre and let $L$ be its saturated subbundle. Put
$$
 \delta_L=\deg D-2\deg L+\#\{i:l_i\ne L|_{x_i}\},\qquad
 r=\min_L\delta_L.
$$
This is invariant under twisting. Reversal at an aligned mark decreases $\deg D$ by one, keeps $L$ and makes the mark transverse. At a transverse mark the new line bundle is $L(-x_i)$ and the new flag is aligned. Thus $\delta_L$ is intrinsic, and a face preserves or decreases it. Reorienting all flags along $L$ is canonical for a fixed generic line. After twisting by the inverse of the resulting subbundle we have
$$
 0\longrightarrow\mathcal O\longrightarrow D\longrightarrow A\longrightarrow0,
 \qquad \deg A=\delta_L,\qquad l_i=\mathcal O|_{x_i}. \tag{1}
$$
A split extension here would contradict simplicity. A nonpositive $\deg A$ is impossible. Indeed if $H^0(A^{-1})\ne0$ it gives a nonscalar flagged endomorphism. Otherwise $H^1(A^{-1})=0$ by Riemann–Roch in nonpositive degree for $A$. Thus every simple cube has $r\ge1$. Conversely, for $p>\deg A>0$, any nonsplit extension (1) with arbitrary distinct marks is simple. Every flagged endomorphism preserves $\mathcal O$, as its component into $A$ vanishes at all marks. Its two diagonal scalars agree by nonsplitting, and $H^0(A^{-1})=0$.

For two distinct generic lines $L,M$, work in the orientation (1) for $L$. The map $M\to A$ identifies $M$ with $A(-H)$ for an effective divisor of degree $h$. Nonsplitting gives $h\ge1$. Exactly the marks in $\operatorname{supp} H$ are aligned with $M$. Therefore
$$
 \delta_L+\delta_M=p+2h-\#\{i:x_i\in\operatorname{supp} H\}\ge p+1. \tag{2}
$$
In particular for $p\ge2r$ the minimizing line is unique. For $p\ge1$, the stable corner in [TREES §5](TREES.md) implies $r\le p$. Its normalized bundle $V$ has degree one. At any first mark $x$, the kernel of the quotient map at $x$ is semistable of degree zero, since every line in it has degree at most zero by stability of $V$. It has a degree-zero subline. Indeed twist the kernel by a degree-one line. The result has two independent sections by Riemann–Roch and semistability. Some nonzero combination vanishes at some point, by taking a zero of their determinant, or any point if the determinant vanishes identically. Saturate and untwist. Its saturation in $V$ still has degree zero and agrees with the flag there. This gives $\delta_L\le 1+p-1$.

Let $\mathcal C^{\le r}$ denote the subcomplex spanned by the simple cells of defect at most $r$. From now on write $S$ for an ordered list of distinct marks and $\partial$ for ordinary alternating deletion. The following descriptions classify isomorphism classes including twists. For fixed $L$ the orientation (1) has no residual reversal. The extension class up to the two scalar changes of frame, hence its projective class, captures all remaining bundle data with that line. A second possible $L$ is accounted for below.

## 2. Defects one and two

For $p\ge2$ defect one means a unique minimizing line and (1) with $A=\mathcal O(t)$ for $t\in E(k)$. There is just one nonzero projective extension class by Serre duality. Denote the generator by $F(t;S)$, alternating in $S$. For $p\ge3$ its differential is $-\partial$ in the marks. Each modification would give defect zero, hence a nonsimple face. Thus the needed positive-degree rows are ordinary simplex chains. For any finite cycle, prepending a fresh point gives a cone $h$ with $\partial h+h\partial=1$. In particular $H_4(\mathcal C^{\le1})=0$.

For $p\ge3$ use (1) with $\deg A=2$. By (2) this gives defect exactly two. Serre duality identifies the projective class with a nonzero functional on $H^0(A)$ up to scale. Its kernel is spanned by a section of divisor $a+b$, with $a,b\in E(k)$ possibly equal. Thus $A\simeq\mathcal O(a+b)$ and the class is evaluation at either root of this divisor. All unordered pairs occur. Denote these generators by $T(a,b;S)$, symmetric in $a,b$, alternating in $S$. For $p\ge4$ there are no other identifications by (2). For $p=3$ there is exactly the additional rule generated by
$$
 T(a,b;a,u,v)=T(a,u+v-b;a,u,v), \tag{3}
$$
where $u+v-b$ on the right is a point in the group law.

Indeed a second minimizing line $M$ at $p=3$ forces $h=1$ in (2), and the unique point of $H$ has to be a mark. A lift of $A(-x)$ exists precisely when the class restricts to zero on $H^0(A(-x))$, hence when $x=a$ or $b$. Such a lift is unique since $\deg A(-x)=1$, and saturated by nonsplitting. For $x=a$ orient along $M=A(-a)$ by reversing $u,v$. These two flips give positive sign. The new determinant before normalization is $A(-u-v)$ and the new line is $M(-u-v)$. Their ratio as in (1) is $A^{-1}(2a+u+v)$. One root is still $a$ because the old line is another minimizing line agreeing there. The other is $u+v-b$ by the degree-two divisor class. This proves (3), including a double root. All changes of minimizing line are covered, so in particular they introduce no negative stabilizer sign.

For $p\ge4$ the differential of $T$ has defect-two part $-\partial$. The modification at a mark $x$ replaces $A$ by $A(-x)$ and pulls back the extension. It is split at $a,b$, and otherwise gives $F(t;S-\{x\})$ with $t=a+b-x$ in the group law and sign $(-1)^{i-1}$ at position $i$. These claims follow from the same restriction of the functional and the uniqueness in defect one.

## 3. Quadruple normal form

Use generators $C(a,b;x,y)$ for four **pairwise distinct** points, alternating in $a,b$ and in $x,y$ separately. Set $C(a,b;x,y)=T(a,b;a,b,x,y)$. This is equivalently the cube on $\mathcal O\oplus\mathcal O$ with the four flag directions $0,\infty,1,1$. Indeed the section $(s_a,s_b)$ of $\mathcal O(a)\oplus\mathcal O(b)$ is nowhere zero, where $s_a,s_b$ have divisors $a,b$. Its quotient is $\mathcal O(a+b)$ and the extension cannot split by degrees. Both summands lift the corresponding degree-one lines, identifying the two roots. Reversing $a,b$ trivializes the summands, with the reversed directions the two coordinate axes and the remaining flags diagonal. The two reversals preserve the sign.

Define $B$ by
$$
 \begin{aligned}
 BC(a,b;x,y)={}&-T(a,b;b,x,y)+T(a,b;a,x,y)\\
              &-T(a,b;a,b,y)+T(a,b;a,b,x).
 \end{aligned} \tag{4}
$$
Use (3) in its target. The remaining part of $dC$ is
$$
 RC(a,b;x,y)=F(a+b-x;a,b,y)-F(a+b-y;a,b,x).
$$
Then
$$
 \boxed{\quad H_4(\mathcal C^{\le2})\simeq\ker B.\quad} \tag{5}
$$
For $Bc=0$, $Rc$ is a cycle by $d^2=0$. A representative for (5) is $c+hRc$, using the ordinary cone on $F$ above.

**Proof of exhaustiveness and uniqueness.** For a given cycle temporarily separate the defect-two part by unordered root pair. Write its four-mark chain for one such pair as $z$ in the ordinary simplex on $E(k)$. The triple chain $b_0=\partial z$ can only involve triples meeting $\{a,b\}$, since away from those points (3) gives no identifications with any other generator. Exterior multiplication $h_a$ by the first root contracts the simplex, with a repeated mark interpreted as zero. Subtract $\partial h_a z$ from $z$, leaving $h_a b_0$. This is an allowed change by a five-boundary, since its defect-two part is $-\partial$ and any extra terms have defect one. For a double root the remainder vanishes. For distinct roots every remaining tuple contains both roots. This gives precisely the $C$ generators and now $B$ must vanish. Conversely a five-boundary in this subcomplex has leading part an ordinary simplex boundary for each pair. A chain supported on tuples containing both roots cannot be such a boundary unless zero, as its deletion of $a$ recovers every coefficient. Finally two choices of lower correction differ by a defect-one cycle and hence by a five-boundary. This proves (5).

## 4. Scalar equations and a family of odd cycles

Write $W(a,b;x,y)$ for the coefficient in the displayed order, alternating separately in each pair and zero on repeated points. The equations $Bc=0$ are equivalent to
$$
 W(a,b;x,y)+W(a,x+y-b;x,y)=0, \tag{6}
$$
for pairwise distinct arguments on the first term, and
$$
 \sum_y \big(W(a,b;x,y)-W(a,x;b,y)+W(b,x;a,y)\big)=0 \tag{7}
$$
for distinct $a,b,x$. Indeed a row with one distinct marked root $a$ has the two possible partners in (3). A coincident partner leads to the same vanishing by rational coefficients. A double root supplies no $C$ generator. This gives (6). A row with two distinct marked roots has exactly the three choices of pair inside its three marks under (3). Sorting the marks in (4) gives (7).

Fix $s\in E(k)$ and restrict the support by $x+y=s$. Write $j(t)=s-t$. Then (6) and alternation impose oddness in each of $a,b$ separately under $j$. Swapping $x,y$ imposes it in $x$ as well, taking $y=j(x)$. Nonzero entries require three distinct two-element orbits of $j$, represented by $a,b,x$. For each such unordered triple of orbits, choose a representative per orbit and choose a cyclic order. There are exactly three parameters in that order
$$
 W(a,b;x,j(x)),\quad W(b,x;a,j(a)),\quad W(x,a;b,j(b)).
$$
The only equation on them is zero sum, by (7). Indeed changing a representative multiplies each of the three terms by the same sign. All repeated-orbit cases vanish by alternation and (6). Thus each triple gives a two-dimensional space of finite cycles modulo defect-at-most-two boundaries, odd under simultaneous $j$. Taking $s=0$ makes this the elliptic involution. Any such nonzero class that dies in $\mathcal C$ requires a filling involving defect at least three. The next section constructs such fillings.

## 5. Fixed-sum cycles bound in defect three

**Theorem.** Every cycle in §4 supported at one value of $s=x+y$ is a boundary in $\mathcal C^{\le3}$. In particular the odd families there have explicit fillings with two five-cubes per basic difference.

Use three distinct two-element orbits of $j$, written $(t,t'),(a,b),(c,d)$, so
$$
 t+t'=a+b=c+d=s
$$
in the group law. Denote the common degree-two bundle by $P$, and choose sections $p_{ab},p_{cd},p_{tt'}$ of $P$ with these respective divisors. Write $s_t$ for the section of $\mathcal O(t)$ vanishing at $t$. Let $Q_t$ be the five-cube with ordered marks $t,a,b,c,d$, all aligned to the nowhere-zero section
$$
 L=(s_t,p_{ab})\quad\text{of}\quad D=\mathcal O(t)\oplus P .
$$
Here $L$ also denotes the corresponding subbundle. This is (1) with $A=P(t)$ and extension class evaluation at $t$ since $P=A(-t)$ lifts. The extension cannot split by degrees. Thus $Q_t$ is simple of defect three by (1)–(2). Reversing $a,b,t$ makes the underlying bundle trivial with flag multiplicities $2,2,1$.

The modification at $t$ splits with all remaining marks aligned to the old line $L$ since restriction kills the extension class. Call the deletion at $t$ the four-cube $J_t$. We claim
$$
 \begin{aligned}
 dQ_t={}&-J_t\\
 &+2\big(C(t,a;c,d)-C(t,b;c,d)+C(t,c;a,b)-C(t,d;a,b)\big). \tag{8}
 \end{aligned}
$$
Indeed at $i\in\{a,b,c,d\}$ modification gives $T(t,s-i;t,V)$ with $V$ the remaining ordered three marks of that set. Restricting the extension functional still gives evaluation at $t$. For deletion instead, orient along $P$, reversing the three marks of $V$ and keeping $t$. This contributes a negative sign. The new distinguished line is $P(-V)$. The quotient after normalization is $P^{-1}(t+V)$, of degree two. One root is $t$ since the old line still meets the new one just at $t$ and lifts the quotient twisted down by that point. The other root is $s-i$ since $\mathcal O(V)=P^2(-i)$. Thus the two terms in modification minus deletion add. Sorting the marks gives (8).

**Equality of the two remaining faces.** Reverse $c,d$ on $J_t$, preserving the sign. The line $M=\mathcal O(t)$ in the first summand becomes $M'=\mathcal O(t-c-d)$ and all four flags now align to it. To find a different line in the modified bundle, consider the graph of a homomorphism
$$
 \mathcal O(t)\longrightarrow P,\qquad
 s_t\longmapsto\lambda p_{tt'}.
$$
Choose $\lambda$ so that $p_{ab}-\lambda p_{tt'}$ vanishes at $c$. The residual zero is $d$ by the degree-two divisor class. Neither section vanishes at $c$, so $\lambda$ exists and is nonzero. The graph therefore survives both modifications as a degree-one subline, different from $M'$.

After twisting by $(M')^{-1}$ the quotient is $P^2(-t)=P(t')$, and the graph is a lifted $P$. The class of this nonsplit extension must be evaluation at $t'$. Indeed the kernel of restriction to $H^0(P(t')(-t'))=H^0(P)$ has dimension one in the dual space. This identifies the reoriented cube with $J_{t'}$ including the order of its flags. Thus $J_t=J_{t'}$.

Subtract (8) for $t'$ from (8) for $t$. On the cyclically ordered representatives $t,a,c$ the result has parameters $(2,0,-2)$ of §4. Cyclically permuting which orbit supplies the singleton gives a second independent difference. Over the rationals these span the zero-sum plane. The displayed boundaries have no defect-one terms, and any extra defect-one cycle contracts by §2. This proves the theorem.

**Remaining limitation.** Equations (6) preserve $s$. Equation (7) allows cancellations between different values of $s$. The argument in this section neither separates these cancellations nor treats all higher-defect inputs.

**Further reduction.** The [eight-sum theorem](SUMS.md) separates certain mixed sums and computes the precise quotient left by these fillings.

The [pencil calculation](PENCILS.md) gives explicit mixed-sum fillings, including the first odd nine-sum cycle. See [cyclic support](CYCLIC.md) and [variation](VARIATION.md) for arguments using the comparison with $K$-theory, and [descent](DESCENT.md) for higher-defect inputs.
