# Eliminating a large axis in the simultaneous switch equations

26 December 2026 · Research proof for review · [Height](BALANCED.md#1-integral-grades) · [Link squares](PAIR-LINK.md#2-the-graph-and-the-good-cubes) · [Independent labels](FRESH-LABELS.md)

Keep the rational, odd translation quotient and the integral vector grades of [BALANCED](BALANCED.md). Use $r\ge1$ coordinates, the Euclidean norm and the height $H$ of that note. Take a nonempty finite sum $h$ of switches with $\rho h=0$, and let $H_*$ be its maximum height. As in the isolated-pair argument, we allow extensions of the grading on new points while fixing the grades of the finite data already used.

**Theorem.** Distinguish a pair $U$ in a switch and center $U$ as in [PAIR-LINK §1](PAIR-LINK.md#1-divisors-with-a-condition-at-u). Suppose one of the two axes of this link square is a point $b$ with grade $\lambda$. Set
$$
      L=\|\lambda\|,\qquad R=H_*-30L^2,\qquad
      K=\sqrt{R/20}+\sqrt r .
$$
Here $R\ge0$ by §1 below. If $L\ge60K$, one can remove the switch along with its entire block of occurrences of this axis by adding finitely many whole quartic lifts. All new terms after summation have height strictly less than $H_*$. In particular this removes a maximum term in [BALANCED (7)](BALANCED.md#6-the-surviving-cases) whenever
$$
     \min(\|\alpha+\beta\|,\|\alpha-\beta\|)\le4\sqrt r,
     \qquad H_*\ge 6\,912\,734\,r .                        \tag{1}
$$

The block uses the actual axis and pair up to the signed identifications. It can include terms initially below the maximum. Some intermediate faces may exceed the old maximum. The proof cancels all those faces with signs before comparing heights.

## 1. The block of a fixed axis

Let $p$ denote the uncentered integral grade of the pair sum of $U$. Subtract a point of grade $p/2$ to center $U$. In the link group $G\times\mathbb Z/2$ of [PAIR-LINK §2](PAIR-LINK.md#2-the-graph-and-the-good-cubes), let $q(z)$ be the grade of the ordinary elliptic sum at a vertex $z$. Restoring the uncentered coordinates adds $p$ at an even vertex and $3p/2$ at an odd vertex. Thus $q(z)$ lies in $\mathbb Z^r$ at even vertices and $p/2+\mathbb Z^r$ at odd ones. Every axis has grade in $p/2+\mathbb Z^r$.

Orient the axis $b$ by choosing one of $b,-b$. The two differ since $L>0$. For a square with axes $b,a$, write $A$ for the grade of $a$. The four vertex grades, starting at an even vertex of grade $q$, are
$$
              q,\quad q+\lambda,\quad q+A,\quad q+\lambda+A .
$$
Here one can negate either axis label and its grade to start at that corner. The mean is $C=q+(\lambda+A)/2$. Reversing axes or moving to a different corner does not affect the mean. The two even grades are the other two pair sums in centered coordinates. The two odd grades are the two completion parameters there. Consequently $\alpha,\beta$ of [BALANCED §5](BALANCED.md#5-removing-an-isolated-exceptional-pair) are up to sign $(A+\lambda)/2,(A-\lambda)/2$, respectively. Applying the unrounded part of the height in centered coordinates gives
$$
        H=30L^2+30\|A\|^2+20\|C\|^2+\sum_j d(s_j)^2 ,        \tag{2}
$$
where $s$ is the sum of the **uncentered** integral pair grades and $d(x)=\operatorname{dist}(x,6\mathbb Z)$. In particular $\|A\|,\|C\|\le K$ for all original squares containing $b$.

The distinguished occurrence is intrinsic for this block. The other axis at $U$ has norm at most $K$. At either remaining pair, the half-difference of the other two pair sums has norm at most $\|C\|/2+(L+\|A\|)/4$, and the half-difference of the two parameters still has norm at most $(L+\|A\|)/2$. Thus either axis there has norm at most $3L/4+5K/4<L$. No switch is counted twice.

Group the terms with this distinguished pair and axis, up to simultaneous translations, inversion and reversal of the axis. The choice of a half for centering can change a centered axis label by two-torsion. More precisely transport the occurrence to one representative of $U$, fix the centering there and use the orbit of the unoriented axis under the finite stabilizer of $U$. An isometry preserving $U$ in these coordinates has the form $x\mapsto\pm x+t$ with $2t=0$. On an edge between the pair $V$ and a pencil of sum $m$ the axis oriented from $V$ has label $m-s(V)$, so the induced label is $\pm(m-s(V))+t$. This preserves its grade up to sign. Transport to a common uncentered representative preserves integrality. Indeed if the original pair grades are $p,p'$, then both $p/2$ and $p'/2$ equal the grade of the axis up to integers. Their difference and sum are integral, so any translation used in this transport has integral grade.

Orient the distinguished occurrence first with the row sign. Average the block over the stabilizer with the inversion sign. The result is a literal sum of squares in this link that is odd under centered inversion. Its boundary is zero on all edges of the specified axis orbit. Indeed a marked-pair row containing $U$ and such an edge can be reached only from a square containing that edge. Every contributing original switch therefore belongs to this block by (2) and uniqueness of the distinguished occurrence. On the marked-pair row itself the axis at the other pair is short. For a vertex of even grade $q$ its norm there is $\|q/2\pm\lambda\|$ with the sign giving the original pencil grade $q\pm\lambda$. Since $q$ differs from $\mp\lambda/2$ by at most $3K/2$, this norm is at most $3L/4+3K/4<L$. Thus the row also recovers the distinguished occurrence. The signed identifications on these rows reduce to the same finite stabilizer. Averaging commutes with the restricted deletion and gives the asserted literal cancellation. This uses all marked-pair equations, without a uniform choice of marks.

## 2. A graph of parallel edges

Work separately with each actual unoriented axis in that finite orbit. Inversion preserves each one. Orient it again by choosing $b$ with grade $\lambda$. Write $h_a=(e_a,1)$ as in [PAIR-LINK](PAIR-LINK.md#2-the-graph-and-the-good-cubes).

- **Vertices** are positions $z$ of an oriented edge from $z$ to $z+h_b$. A position is good if both endpoints are good.
- **Edges** are translations $z\to z+h_a$ with $a$ outside $U$ and distinct from $\pm b$, with grade in $p/2+\mathbb Z^r$. Use the sign of reversal, replacing $a$ by $-a$. Each such edge records the oriented link square with ordered axes $a,b$.
- **Squares** are commutations of two such steps with distinct labels up to sign. A square on good vertices represents a good link cube with the axis $b$ appended last.

Restrict to the positions with $q(z)$ integral for even $z$ and in $p/2+\mathbb Z^r$ for odd $z$. The allowed steps preserve these conditions. Write
$$
                       x(z)=q(z)+\lambda/2 .
$$
For each edge from an original switch, the two positions have $x$ values $C\pm A/2$ up to order. Hence both have norm at most $3K/2$.

The original link squares containing $b$ give a graph cycle $\Gamma$ by §1. Indeed the components of their boundaries parallel to $b$ are exactly the graph differential. Put
$$
                        Jz=-z-h_b .
$$
The involution $J$ negates the label on a graph edge and sends $x$ to $-x$. Centered inversion of a link square negates both labels. To put the $b$ axis back into the chosen orientation requires one reversal. Thus centered inversion acts as $-J$ on these chains. Oddness means $J\Gamma=\Gamma$.

## 3. A filling with bounded positions

We show that $\Gamma$ is a sum of boundaries of graph squares on good vertices with
$$
                            \|x(z)\|\le6K .                      \tag{3}
$$
In this construction we can use steps newly assigned their grades by the [independence lemma](FRESH-LABELS.md#1-statement). First allow all positions, even bad ones.

Split the finite cycle into a rational sum of closed walks by clearing denominators and following oriented edges. Since $J\Gamma=\Gamma$, it suffices to fill $\gamma+J\gamma$ for each closed walk $\gamma$ and divide by two. Let $z$ be its base. Join $z$ to $Jz$ by a path $\eta$ as follows.

The required translation $-2z-h_b$ has odd parity and ordinary grade $-2x(z)$. Prescribe seven steps. Choose the first point in a grade in $p/2+\mathbb Z^r$ nearest zero, avoiding $U$ and $\pm b$ by torsion shifts. The remaining even translation can be realized by six directions using [FRESH-LABELS §1](FRESH-LABELS.md#1-statement). Prescribe the intermediate values of $x$ after steps two through six nearest zero in their required cosets $\lambda/2+\mathbb Z^r$ or $\lambda/2+p/2+\mathbb Z^r$ according to parity. The final value is $-x(z)$. The six prescribed differences lie in $p/2+\mathbb Z^r$ and have the correct sum. Thus all positions on $\eta$ have norm of $x$ at most $2K$, including the first step. The new labels can avoid both signs of $b$.

Take the closed walk made of $\gamma$, then $\eta$, then $J\gamma$, then the reverse of $\eta$. Its graph chain is $\gamma+J\gamma$. Commute the steps of $J\gamma$ past $\eta$ to start that walk at $z$ instead. Every resulting position has $x$ equal to a position value on $\eta$ plus a difference of two values on $J\gamma$, of norm at most $5K$ in total. Commuting equal labels changes nothing. Opposite labels give two backtracking paths, each zero as a chain. All other commutations use graph squares. The two copies of $\eta$ now cancel.

The remaining word is $a_1,\ldots,a_k,-a_1,\ldots,-a_k$. Commute $-a_1$ leftwards and cancel the first pair, then repeat. If $x_i$ denotes the value after $i$ steps along $\gamma$, every position in these commutations has value $x_0+x_i-x_j$ for some $i,j$. Indeed after cancelling the first $j$ pairs the first half follows the original walk shifted by $x_0-x_j$. Commuting the next inverse step replaces that shift by $x_0-x_{j+1}$ on the portion traversed. The second half follows the negated original walk with a fixed shift until the corresponding cancellation. Thus these positions have norm at most $9K/2$. This gives a finite filling on unrestricted vertices bounded by $5K$, independent of the walk lengths.

Finally translate this whole filling by a single $h_t$ of grade nearest zero in $p/2+\mathbb Z^r$. All link vertices involved, including the endpoints shifted by $h_b$, have ordinary grade of norm at least $L/2-5K>0$. Hence the even origin never occurs. By [the one-step avoidance argument](PAIR-LINK.md#5-moving-away-from-bad-vertices), a generic choice in this grade makes every translated position good. It can avoid the finitely many old axes up to sign by torsion shifts. Correct the translated boundary by prisms from the original **good** cycle to its translate. The four corners of each correcting graph square are good by construction. The shift has norm at most $\sqrt r/2$, proving (3).

## 4. All terms outside the block

For each graph square from §3 use the [whole quartic lift](PAIR-LINK.md#3-quartics-at-the-fixed-pair) with the orientation of its link cube. The four faces containing $b$ project exactly to the boundary of the graph square. Indeed for axes $a,c,b$ the first two cubical differences are the ordinary boundary for axes $a,c$ with $b$ appended. Thus the sum of these faces is exactly the block we intended to remove. It remains to estimate **six** terms of each quartic, including the two other link faces and all four terms away from $U$.

Write $D=6K$. In the centered coordinates of the link, one pair of the pentad is $U$ of grade zero. The other four are the even vertices of the link cube. At each position $z$ these have grade $x(z)-\lambda/2$ if $z$ is even and $x(z)+\lambda/2$ if $z$ is odd. Hence the five grades are
$$
      0,\qquad \lambda/2+x_1,\quad \lambda/2+x_2,\quad
      -\lambda/2+x_3,\quad -\lambda/2+x_4 ,
      \qquad \|x_i\|\le D .
$$
The same-parity corners of the graph square are opposite. Therefore $x_1+x_2=x_3+x_4=M$, the centered pentad total, with $\|M\|\le2D$. The uncentered data of every switch are integral. The even vertex grades restore to integral pair sums, and a known restored pencil parameter plus the omitted pair sum gives the restored pentad total.

The four terms already accounted for have triples containing zero and one grade from each sign. For the other six, write $s'$ for the sum of the three centered pair grades. The two triples containing zero have $5s'-6M=\pm5\lambda-M$. The four triples omitting zero have $5s'-6M=\pm5\lambda/2+4M-5x_i$ where $i$ denotes the omitted nonzero-position index. Thus each has
$$
                    \|5s'-6M\|\ge 5L/2-13D\ge72K .
$$
The sum of squared norms of the five grades is $L^2+\sum_i\|x_i\|^2$ since the cross terms cancel. By [the height formula for a pentad](BALANCED.md#2-all-ten-switches-in-a-quartic), subtracting their common mean can only decrease this sum of squares. Evaluate the unrounded part in the centered coordinates and bound the rounding on the restored integral data by $9r$. Each of the six heights is at most
$$
         30L^2+120D^2+9r-(72K)^2 <30L^2\le H_* .
$$
Here $120\cdot36+9<72^2$. Subtracting the signed sum of the complete lifts therefore proves the theorem, with all marked-pair rows still zero.

For (1), distinguish the pair supplied by [BALANCED (7)](BALANCED.md#6-the-surviving-cases). Then $\|C\|\le(7/2)\sqrt r$. Choose the shorter of the two axes as $a$, so $\|A\|\le4\sqrt r$. Equation (2) at the maximum gives $R\le734r$, whence $K<8\sqrt r$. The threshold in (1) is $(30\cdot480^2+734)r$, so $L\ge480\sqrt r$. The theorem applies.

**Scope.** This removes the two alternatives involving $\alpha+\beta$ or $\alpha-\beta$ in (7) at sufficiently large maximum height. For $\alpha$ or $\beta$ small see [the other two patterns](HIGH-SWITCHES.md). The bound also leaves low heights, including height zero, and this calculation assumes the initial lift is closed on marked pairs.

## 5. Arithmetic replay

    python -B roadmap/elliptic_prism.py

The [replay](elliptic_prism.py) uses a formal graph with an integer tag to separate labels of equal grade. It varies the base parity and the integral pair grade modulo six, and includes repeated and opposite directions. It compares the signed sum of the boundaries of the translated squares and correcting prisms to the input plus its reflected walk. In 168 examples it checks 21,504 graph squares and evaluates all 129,024 other switch heights on restored integral data. This tests the chain arithmetic. The existence of good elliptic labels and the general estimates use the proofs above.
