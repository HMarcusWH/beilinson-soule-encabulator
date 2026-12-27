# Uniform pole bounds for unrestricted elliptic generation

27 December 2026 · Research proof for review · [Graph comparison](MATRIX-LOOPS.md#5-the-edge-equation) · [Filling through four](MIXED-QUARTICS.md) · [Replay](uniform_generation.py)

Let $E/\overline{\mathbb Q}$ be a smooth elliptic curve with origin $O$, $F=k(E)$ and $A=k[E-O]$. Use the rational horizontal complexes and orientation conventions of [MATRIX-LOOPS §§1–2](MATRIX-LOOPS.md#1-keeping-the-vertical-loops). Write $T$ for the tree at $O$. Measure a trace by its pole order there, using zero for a regular trace. Always take determinant-one lifts.

**Generation theorem.** Every class of $H_1(\mathcal K)$ has a finite representative $e=\partial p_2$ with these properties.

- In every pair $(g,h)$ of $p_2$, all three traces of $g,h,gh$ have orders at most **16**. For $f=\operatorname{tr}(ghg^{-1}h^{-1})-2$ the pole order is at most **42**.
- In the collected square chain $Dp_2$ the single traces have order at most **11**. There is an explicit $b_3$ with that same trace bound and $Dp_2=\partial b_3$.
- The bounds are independent of the curve, the horizontal support and the lengths of the graph walks. They hold before dividing by the diagonal image $\operatorname{im}\Theta$.

Consequently it suffices to kill the images of these particular bounded representatives for the [elliptic weight-two comparison](MATRIX-LOOPS.md#4-which-cycles-disappear). The interval above [order four](MIXED-QUARTICS.md) remains open. A bound on the poles does not bound the number of terms or the size of the coefficient field.

## 1. Heights at every corner

By [the connecting map](MATRIX-LOOPS.md#5-the-edge-equation) start with a finite horizontal three-cycle of vertical graph cycles. At a three-cube $\tau$ take an actual cycle of the graph $\Gamma_\tau\backslash T$ before the final $\Delta$-coinvariants. Here $\Gamma_\tau$ is its pointwise stabilizer in $U=\mathrm{PSL}_2(F)$. Only the horizontal boundary is required to vanish after those coinvariants.

At each corner of $\tau$ and vertical vertex glue the lattices to a bundle $V$ and take the height
$$
             a(V)=\max_{L\subset V}(2\deg L-\deg V)
$$
over saturated lines. Choices of homotheties and projective changes of frame only twist by a line and preserve height. A neighbor changes the height by at most one by saturation. At **every** corner the support vertices of this cycle have height at most four.

Indeed fix the corner. At height $a>4$ the high line $L$ is unique and $V=L\oplus M$, since $H^1(LM^{-1})=0$ on this genus-one curve. The section space of $LM^{-1}(-P-Q-R)$, where $P,Q,R$ are the three horizontal directions, evaluates onto its fibre at $O$ by the same vanishing after subtracting $O$. Its determinant-one shears fix the horizontal cube and act transitively on the vertical directions other than the high line. The high direction increases the height by one. The others decrease it by one, as seen by modifying along $M$. Thus a support vertex of maximal height greater than four has only one possible incident support edge in the quotient. There are no loops there and $U$ preserves types. This contradicts zero boundary. This argument works separately for each corner.

## 2. A short frame

Normalize a horizontal cell with $s=2$ or $3$ edges by $G=\mathrm{PGL}_2(F)$ so a chosen corner is standard off $O$ and every marked direction retains the line $k e_1$. This uses [divisibility and the determinant classification](MATRIX-LOOPS.md#6-a-presentation-using-only-integral-tuples-up-to-simultaneous-conjugation) followed by elementary matrices over $A$ lifting the prescribed changes of lines at the distinct marks. Use the same reference vertex
$$
                     o=[\mathcal O_O e_1+\pi\mathcal O_O e_2]
$$
at $O$ in each normalized frame, with $\pi$ a uniformizer. Its heights at the corners are $1+j$ after taking $j$ marked steps, so all are at most four.

Suppose a vertical vertex has height at most four at every corner. Its orbit under the pointwise stabilizer in $U$ contains a lift at distance at most
$$
                 R_3=11,\qquad R_2=10
$$
from $o$. To see this, choose its actual lattice so the bundle at the standard corner has determinant $\mathcal O(-iO)$ with $i=0$ or $1$. Denote by $V_J$ the modification of $V$ retaining $e_1$ at the marks in $J$, and by $S$ the full mark set. Set
$$
 t=4\quad\text{if }(s,i)=(2,0),\qquad t=5\quad\text{otherwise}.
$$
The bundle $B=V_S(tO)$ has degree $2t-i-s\ge6$ and height at most four. Each line quotient has degree at least one, since a quotient of degree $d$ gives height at least $\deg B-2d$.

There is a section $v$ of $B$ nowhere zero **in $V(tO)$**. Here are the details of the choice.

- Away from the marks the evaluation of $B$ is surjective except at finitely many points and has rank at least one everywhere. Indeed $H^1(B)=0$ by duality. Failure at $X$ requires a nonzero map $B\to\mathcal O(X)$, necessarily onto. Then $B$ splits as the kernel of degree at least five plus $\mathcal O(X)$ by the positive-degree vanishing. The quotient line is unique up to isomorphism and maps to $\mathcal O(X)$ have dimension one. A degree-one line has just one effective divisor.
- At a mark $P$ the evaluation in $V(tO)$ onto the prescribed line has kernel sheaf $V_{S-\{P\}}(tO-P)$. Its degree is $2t-i-s-1\ge5$ and its height is at most four. Thus every quotient line has positive degree and the first cohomology vanishes.
- A zero in the full-rank open set imposes two linear equations with one variable point. The incidence has dimension strictly less than the section space. At the exceptional points and marks remove only finitely many proper linear subspaces. This leaves a choice over $k$.

The resulting saturated inclusion $\mathcal O(-tO)\to V$ has quotient $\mathcal O((t-i)O)$. Lift its rational section $1$ to $w$ in $V((t+1)O)$ using $H^1(\mathcal O(O))=0$. Off $O$ the columns $v,w$ form a frame of constant nonzero determinant. Scale the second column to get determinant one. This matrix preserves every marked line. At $O$, $v$ and $\pi w$ lie in $\pi^{-t}$ times the chosen lattice. The relative elementary divisors of their span have sum $1-i$ and minimum at least $-t$. Their difference is at most $2t+1-i$, proving the bounds by applying the inverse frame.

## 3. Lift edges before adding them

For each support vertex $x$ of a triple graph choose its short lift $v_x$. For each oriented quotient edge $a:x\to y$ choose a lift from $v_x$ to $h_a v_y$. Use $h_{\bar a}=h_a^{-1}$ for the reversal. The displacement of $o$ by $h_a$ is at most $2R_3+1$, hence at most 22 by parity. The projection of the path from $o$ to $h_a o$ is the sum of the connector from $o$ to $v_x$, the chosen edge and the negative connector from $o$ to $v_y$. Backtracking drops out in chains. Nonhyperbolic elements contribute zero as in [the graph map](MATRIX-LOOPS.md#2-two-sets-of-labels).

Use the graph coefficients on the symbols $[h_a]$. On a cycle all the connectors cancel, so this gives the desired $b_3$. Retain the full list of edge occurrences, including zero symbols, for the next operation.

At each square orbit choose one normalized square and transport all incident triples on their relevant face to this square, with incidence and transport signs. The resulting signed sum of graph cycles vanishes in the coinvariants of the square orbit stabilizer in $\Delta=G/U$. Make it vanish literally by averaging over a finite subgroup of that stabilizer. Indeed a zero in coinvariants is a finite sum of differences, and the finitely many determinant classes in those differences generate a finite group. Lift each averaging element by a square transporter. Include any orientation signs, and transport the entire graph and its labels together. This does not change the desired equation in coinvariants.

Consider one such transported triple, by a transporter $l$. Its reference $b=l o$ has height at most four at every square corner. By §2 we may postcompose $l$ by an element of $\Gamma_\sigma$ of the square so that $d(b,o)\le R_2$, with $o$ now in the square frame. This acts trivially on the quotient graph. Write $w_x=l v_x$ and $H=l h_a l^{-1}$. Then
$$
          d(b,w_x)\le R_3,\qquad d(w_x,Hw_y)=1 .
$$
No bound on the matrix of the original transporter was used.

## 4. A square identity

In the square graph choose once and for all short representatives $u_X$ of the projected vertices $X$ and edge elements $t_A$ from $u_X$ to $t_Au_Y$ for the projected edges $A:X\to Y$, with inverse elements for reversed edges. These vertices satisfy §2 since the square corners are triple corners. Within each transported triple choose $a_x\in\Gamma_\sigma$ with $a_xu_X=w_x$, **once per vertex**, even if different vertices in the triple have the same image.

For the edge above put $s=a_x^{-1}H a_y$. The edges from $u_X$ to $s u_Y$ and to $t_Au_Y$ are in the same oriented orbit. Thus $s=r t_A z$ for $r$ fixing $u_X$ and $z$ fixing $u_Y$. In particular $[r]=[z]=0$. Use the temporary product symbol $D$ also for commuting pairs. Then
$$
\begin{aligned}
 D(H,a_y)-D(a_x,s)-D(r,t_A)-D(r t_A,z)
     &=[H]+[a_y]-[a_x]-[t_A].                         \tag{1}
\end{aligned}
$$
In each triple the two vertex terms cancel by the graph boundary. The last terms cancel at the square by the literal graph equation of §3. What remains is exactly the square part of $\partial b_3$. This is why using only one closing element for a long walk is unnecessary.

## 5. All product costs

The following are upper bounds for the three displacements of the indicated centre by the two factors and their product.

| Pair | Centre | First | Second | Product |
|---|---|---:|---:|---:|
| $H,a_y$ | $b$ | 22 | 30 | 32 |
| $a_x,s$ | $o$ | 30 | 20 | 32 |
| $r,t_A$ | $o$ | 20 | 20 | 20 |
| $r t_A,z$ | $o$ | 20 | 20 | 20 |

For example, $a_y$ sends $u_Y$ to $w_y$, so at $b$ its displacement is at most $R_2+R_2+R_3=31$, rounded down to an even integer. The same bound works at $o$. The product $H a_y=a_x s$ sends $u_Y$ to a neighbor of $w_x$, costing at most one more at either centre. Each of $s,t_A,r t_A$ sends $u_Y$ to a neighbor of $u_X$. The stabilizers have the asserted bounds since they fix the corresponding short lifts.

For any commuting pair $(g,h)$ in (1), drop it if $D=0$. Otherwise $g,h,gh$ are nonidentity and at least one is hyperbolic. They lie in the same quadratic field torus by [the single-label centralizer calculation](MATRIX-LOOPS.md#3-acyclic-pair-labels-and-the-parity-of-single-labels). Choose a nonidentity upper unipotent with constant entry in the frame of the indicated centre, transported from the triple for $b$. It fixes that centre and the square. No nonidentity element of the torus commutes projectively with this $c$, since the centralizer of a nonidentity unipotent consists projectively of unipotents and the identity. Use
$$
                D(g,h)=D(g,hc)+D(h,c)-D(gh,c).
$$
All three pairs are allowed. The first retains the displacement bounds and the others have bounds $(L,0,L)$ with $L\le32$.

Trace order is at most half displacement by the axis calculation. If the three trace orders are $\alpha,\beta,\gamma$, the [trace identity](LOW-COMMUTATORS.md#1-filling-pairs-and-keeping-the-residual) gives
$$
          -v_O(f)\le\max(2\alpha,2\beta,2\gamma,
                                      \alpha+\beta+\gamma).
$$
The largest upper bound in the table is $11+15+16=42$. This finishes the construction of $p_2$. Taking its horizontal boundary gives the asserted representative by the connecting map, since $D\partial p_2=\partial^2 b_3=0$.

## 6. Scope and replay

All choices on finite support can also be made by enumeration over the algebraic coefficients, using finite paths and local lattice comparisons. One can enumerate a common finite list of transporters and witnesses of graph cancellation. Existence above ensures termination on a given cycle. No decision procedure for a nonbounding input is inferred.

There is an additional useful restriction. With **this** $p_2$ as the initial square filling, the remaining equation for an actual $\mathcal K$ filling is
$$
                       \partial Dp_3=\partial b_3 .
$$
Indeed subtract $\partial p_3$ from $p_2$ in one direction and use $H_2(\mathcal P)=0$ in the other. The right side already uses orders at most 11. All other rows of a proposed solution still have to vanish. For primitive vanishing one can also use [the diagonal allowance](MATRIX-LOOPS.md#5-the-edge-equation). In that test [bounded relations](BOUNDED-RELATIONS.md) suffice, including on curves of higher genus with adjusted bounds.

Run the finite checks from the repository root with

~~~sh
python3 -IB roadmap/uniform_generation.py --engine ../Riemann-Encabulator-2
~~~

The replay checks the numerical bounds, the signed product identities in a free group with vertex stabilizers, and the vertex and edge cancellations on graph cycles. It tests a missing incidence and a wrong sign. It does not derive the height or bundle argument from a finite graph.
