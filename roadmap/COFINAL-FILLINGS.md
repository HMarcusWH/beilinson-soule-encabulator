# Cofinal filling tests over arbitrary fields

26 December 2026 · Research proof for review · [All-weight reduction](FIRST-ORBIT.md) · [Elliptic estimates](FILLINGS.md) · [Zeta source comparisons](CLOSURE.md#checking-both-bounds-on-the-same-input)

Let $k$ be algebraically closed of finite transcendence degree $d$ over its prime field. Fix a pointed curve $(C,O)$ of genus $g$ and a finite rational cellular $n$-cycle $z$ in the ordinary one-puncture building quotient $Y_r$ of [FIRST-ORBIT §3](FIRST-ORBIT.md#3-sharp-size-and-stabilization), $r=n+2$, $n\ge4$. Thus $z$ consists of panels and the potential fillers are chambers. The test will only require the stabilized primitive cycles of [§4](FIRST-ORBIT.md#4-a-universal-test).

**Result.** For a nonboundary, small fillings after specialization are confined to the zeros of a polynomial in the $d$ parameters. We give degree and height bounds, a counting consequence and a sequence avoiding every obstruction of a given complexity simultaneously. On that sequence the alternatives are bounded support or a logarithmic lower bound in the complexity parameter. The matching upper estimate for primitive cycles is open.

## 1. The model and finite fibres

Descend the curve, section, cells of $z$, flags, trivializations and finitely many isomorphisms witnessing the cycle condition to a finitely generated integral ring $R$ with $k$ algebraic over its fraction field. After localization take a finite surjection
$$
 \operatorname{Spec}R\longrightarrow\operatorname{Spec} B,\qquad
 B=D[t_1,\ldots,t_d,1/h],\quad D=\mathbb Z\ \text{or}\ \mathbb F_p,
$$
where $h\ne0$. Indeed include a transcendence basis and clear denominators in monic equations for the remaining generators, including any inverses. A further shrinking by a nonzero element upstairs can be achieved by shrinking downstairs, since the finite map sends a proper closed subset to a proper closed subset. Ensure good reduction, including a smooth proper curve with geometrically connected fibres.

For a geometric point $s$ over a closed point of $R$, let $b(s)$ be the minimum support of a rational chamber chain bounding $z_s$ over the algebraic closure of the finite residue field. The minimum exists. The argument of [FINITE-ORBIT §1](FINITE-ORBIT.md#1-existence-of-the-finite-characteristic-fillings) applies to any genus and degree $n$ at size $n+2$. Stabilizers are locally finite, so orbit homology agrees rationally with group homology. Stability, Harder–Soulé, localization with one rational puncture, and the rational Hopf algebra calculation give zero in degree $n$.

If $z$ bounds over $k$, one finite filling and the isomorphisms witnessing its boundary descend after finite extension of the generic field. Spread out over a finite surjective cover of an open of the base. Consequently $b(s)$ is bounded on **all** geometric fibres above a nonempty open downstairs. All minima and bounds here count distinct chambers after combining coefficients.

## 2. A fixed collection of charts

One twist makes each of the finitely many normalized boundary vertex bundles and their duals globally generated, also after shrinking the base. As in [HN §3](HN.md#3-one-finite-type-atlas) this gives a common bound $B_0$ on their widths. Put
$$
 a=\max(1,2g-1),\qquad W=(r-1)(1+\max(a,B_0)).
$$

All vertices of every finite filling have width at most $W$. In the [separation argument](HN.md#1-separated-bundles-and-flags), a gap $>a$ suffices for splitting and evaluation of the shear. Indeed
$$
 \operatorname{Ext}^1(V,U(-O))^\vee
    =\operatorname{Hom}(U,V\otimes\omega_C(O))=0
$$
for the high and low blocks $U,V$, and likewise without the twist. A width $>W$ gives a gap $>1+\max(a,B_0)$. At all vertices in the resulting split chamber the gap is still $>\max(a,B_0)$. The [two-refinement argument](HN.md#2-propagation-to-a-contradiction) then swaps adjacent high and low steps while increasing the sum of high degrees strictly, contradicting finite support. Its remaining slope inequalities and periodicity use no genus restriction.

Choose an integer $\ell>W+a$. A vertex bundle $V$ normalized to degree $e\in[0,r-1]$ in this range has $V(\ell O)$ globally generated with vanishing $H^1$, by duality also after subtracting one point for the vanishing. Its number of sections is $r(\ell+1-g)+e$. Thus fixed relative Quot schemes and flag varieties suffice as in [HN §3](HN.md#3-one-finite-type-atlas). The determinant condition $\det V\simeq\mathcal O(eO)$ gives triviality off $O$ over the geometric field by the Dedekind classification. Cellular faces and tests for isomorphism are constructible by elementary modifications and relative Isom schemes, as in [FINITE-ORBIT §2](FINITE-ORBIT.md#2-bounded-chains-specialize-in-both-directions). In particular all these relations admit a fixed finite collection of affine charts and finite disjunctions of polynomial conditions. We only need a family covering all relevant fillings.

## 3. Equations of a filling

For an integer $m\ge1$ consider $0\le j\le m$ chamber slots with unknown rational coefficients. Partition their $rj$ signed panel slots together with the fixed signed terms of $-z$ by the proposed identifications. Keep equal types together and require the sum of signed coefficients in each block to be zero. Solve these equations over $\mathbb Q$ once per partition and discard inconsistent cases. The coefficients do not enter the geometric equations. Require the panels in each block to be isomorphic to its first panel. Additional coincidences are harmless since balanced blocks may merge. Conversely any actual filling gives such a partition.

Take affine charts, choose one disjunct per condition and replace an inequation $u\ne0$ by $uv=1$ with a fresh variable. Include defining equations for $R$ over the parameter ring, including inverses. For each choice this gives a system in $D[t,x]$ with $O_z(m+1)$ unknowns $x$ and equations, uniformly bounded degrees in $t,x$ and uniformly bounded integer coefficients in characteristic zero. Only linearly many panel comparisons are needed. There are at most
$$
                 \exp(C_z m\log(m+2))
$$
systems altogether by counting partitions of $O_z(m+1)$ slots and the bounded choices at each slot or comparison. A solution over an algebraically closed fibre is exactly a witness of support at most $m$ for some lift to $R$ over those parameters, taking the union over systems. In particular constructibility shows that a bound on a Zariski dense set downstairs implies a generic filling.

## 4. The exceptional set

Assume $z$ does not bound over $k$. No system of §3 has a zero over the algebraic closure of $\operatorname{Frac}B$. Any embedding of the finite generic extension defined by $R$ into that closure is conjugate to the given one, also in the inseparable case.

**One system.** There is a nonzero polynomial $\alpha\in D[t]$ vanishing on all its specializations with a solution. Its degree and, over $\mathbb Z$, its logarithmic coefficient height satisfy
$$
          \deg\alpha,\ h_\infty(\alpha)\le \exp(C_z(m+1)).
                                                               \tag{1}
$$
Remove zero equations. A nonzero equation in $t$ alone already suffices. Otherwise apply D'Andrea–Krick–Sombra, [Theorem 4.11](https://www.maia.ub.edu/~sombra/publications/MixedHeightsAndNss/MixedHeightsAndNss.pdf#page=63) over $\mathbb F_p$ or [Theorem 4.28](https://www.maia.ub.edu/~sombra/publications/MixedHeightsAndNss/MixedHeightsAndNss.pdf#page=68) over $\mathbb Z$. Take the whole affine space in $x$ and one block of parameters $t$. Add unused $x$ variables until the number of equations is at most the dimension plus one. For no parameters one may introduce a dummy parameter and take a nonzero coefficient in the resulting identity. The identity expresses $\alpha$ in the ideal over $D[t,x]$, hence survives specialization. The degree products in these bounds involve $O_z(m+1)$ factors of bounded size. The remaining sums, ambient dimension terms and logarithms of support sizes grow at most polynomially in $m+1$. This gives (1).

**All systems.** Take $P_m$ to be the product of the polynomials from all choices with at most $m$ chambers, using the same factors as $m$ increases. The empty product is one. By §3 and (1),
$$
 \deg P_m,\ h_\infty(P_m) \le L(m)=\exp(C'_z m\log(m+2)).
                                                               \tag{2}
$$
For heights bound the coefficient supremum by the coefficient $\ell^1$ norm and use submultiplicativity. Each factor has at most $(1+\deg\alpha)^d$ monomials. Thus **every** $t$ admitting even one geometric lift $s$ with $b(s)\le m$ satisfies $P_m(t)=0$.

Let $Q$ be a power of the fixed prime in positive characteristic, or a varying rational prime in characteristic zero. In the latter case exclude primes dividing the content of $P_m$. There are at most $L(m)/\log 2$ of them. Among $t\in\mathbb F_Q^d$ there are at most
$$
                         L(m) Q^{d-1}
$$
points with such a lift, by the polynomial zero bound. For $d=0$ a nonzero constant gives no points.

In particular for some $c_z>0$ take $m_Q=\lfloor c_z\log Q/\log\log Q\rfloor$ for large $Q$. Choose $c_z$ so $L(m_Q)\le Q^{1/2}$. The count is at most $Q^{d-1/2}$ for every sufficiently large $Q$ in fixed characteristic, and outside a set of primes of counting function $O_z(\sqrt X)$ in characteristic zero. Indeed for primes at most $X$ the exceptional primes from all sufficiently large $Q\le X$ divide the content of $P_{m_X}$ by divisibility and eventual monotonicity.

**Density test.** It therefore suffices to attain $b(s)=o(\log Q/\log\log Q)$ uniformly for some lift at each of a fixed positive fraction of parameters along an unbounded sequence of $Q$ in fixed characteristic. In characteristic zero require a set of primes whose counting function is not $O(\sqrt X)$. Conversely a generic filling gives bounded support above a nonempty open, which has proportion tending to one by the same polynomial zero bound.

## 5. Selecting a single sequence without exceptional primes

The [Zeta comparison](CLOSURE.md#checking-both-bounds-on-the-same-input) suggests choosing the witness **after** the complexity threshold. Use (1) directly, avoiding the cost of multiplying polynomials.

For each sufficiently large positive integer $M$ use the fixed prime $p$ in characteristic $p$, or any prime $p>\exp M$ in characteristic zero. Choose $\theta$ of extension degree $(M+1)^d$ over $\mathbb F_p$. Set
$$
             t_j=\theta^{(M+1)^{j-1}}\quad(1\le j\le d).
$$
A nonzero polynomial of degree at most $M$ and, in characteristic zero, logarithmic height at most $M$ cannot vanish at this point. Its nonzero coefficients survive reduction, and base-$(M+1)$ expansion gives distinct exponents strictly less than the extension degree. This includes the fixed localization polynomial $h$ for large $M$, so geometric lifts exist. For $d=0$ simply use the empty tuple.

For a nonboundary choose $c>0$ small enough that $\exp(C_z(\lfloor c\log M\rfloor+1))\le M$ eventually. Every single-system obstruction in (1) for $m=\lfloor c\log M\rfloor$ stays nonzero at **the same** parameter point. Thus
$$
                    b(s)> \lfloor c\log M\rfloor
$$
for **every** lift. Conversely a generic filling spreads above a nonempty open downstairs. Its extra localization polynomial also survives on this sequence, so supports stay bounded for all lifts. The case $d=0$ in fixed characteristic has only the bounded alternative by §1.

**Equivalent all-field criterion.** For every primitive input of [test (T)](FIRST-ORBIT.md#4-a-universal-test), take a cellular representative $z$ of its stabilized orbit. It suffices to exhibit $b(s)=o(\log M)$ along any unbounded subsequence of the prescribed specializations, allowing the subsequence and lift to depend on the input. The converse follows from (T) and spreading. For the elliptic case over $\overline{\mathbb Q}$ the parameter tuple is empty, recovering the [single-sequence scale](FILLINGS.md) by taking $M$ comparable to $\log p$.

We have proved the lower estimate under nonvanishing. Existence of a finite filling at each specialization gives no upper estimate on this scale. Applying the test to all cycles would be false by [the product example](SQUARE.md).
