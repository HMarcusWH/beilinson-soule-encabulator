# Arbitrary torsion on the cyclic cubic pencil

26 December 2026 · Research proof for review · [Switch quotient](SWITCHES.md#4-the-remaining-group) · [Quartic completion](QUINTIC.md#2-completing-a-marked-list-of-four-fibres) · [Group and rank replay](elliptic_hessian.py)

Let $E/\overline{\mathbb Q}$ have an origin-preserving automorphism $z$ of order three. Its orbits $C(x)=\{x,zx,z^2x\}$ with multiplicities are the fibres of a cubic pencil. Indeed the quotient has genus zero by ramification and Riemann–Hurwitz. For §§1–5 put $H=E[N]$ with $N$ prime to three. Section 6 removes this restriction. As in [the torsion calculation](TORSION-REDUCTION.md), work on alternating lists of complete fibres in translation coinvariants with odd inversion. Use $K=\ker\partial\cap\ker\pi$ on triples and $R_5$ for the image of the five-term quartic boundaries.

**Theorem for arbitrary torsion.** Every $b\in K$ represented on this cyclic pencil by triples of torsion fibres belongs to $R_5$. This includes torsion of unbounded three-primary order across inputs. The finite groups used in §6 depend on the input. The assertion concerns a single cyclic pencil after translation and does not apply to arbitrary mixtures of pencils.

**Prime-to-three version.** Suppose $b\in K$ has representatives consisting of triples $C(x_1),C(x_2),C(x_3)$ with all $x_i\in H$. Then $b\in R_5$. By taking a common multiple this permits different orders prime to three. It does not impose an upper bound on the order. The prime-to-three argument uses the ring $\mathbb Z[z,1/3]$, where $1+z+z^2=0$. Division by $1-z$ is valid on $H$.

## 1. The triple action

Use columns $x=(x_1,x_2,x_3)^\mathsf T$, $s=\sum x_i$, $L=s/(1-z)$, and
$$
                  (Bx)_i=zx_i+z^2L .
$$
Let $U$ act by permutations (with sign), independent powers of $z$ (positive) and simultaneous negation (negative). The map to ordered complete fibres, followed by the signed projection, identifies the signed coinvariants of $\mathbb Q[H^3]$ under $U$ with the triple subspace in question. Repeated fibres vanish by alternation. A translation between representatives belongs to $H$ and is killed by three since every row has sum zero. Thus it is zero.

In this subspace the switch quotient is obtained by also imposing $B$ with positive sign. For the forward relation, select $x_i$ simultaneously, then $zx_i$ in the second switch. The new rows are
$$
                 (x_i-s,\quad zx_i+z^2s,\quad z^2x_i).
$$
Translation by $L$ gives $C((Bx)_i)$, in a different internal order. In particular $B$ preserves distinctness. It has order three, and interchanging $z,z^2$ gives $B^2$.

For the converse use the [two-switch description](QUARTIC-SWITCH.md#5-an-explicit-projection-on-triples). In the quotient with positive identifications the support of the projector on each vertex contains its entire connected component. Its formula uses at most two switches. Hence every identification between cyclic triples is obtained by a positive identification, a single switch or two switches selecting disjoint positions, up to the stated signs. For negative identifications apply the same argument to the oppositely signed representative. All intermediate labels can be kept in $H$. A single switch with two cyclic ends gives the same signed triple by [the cyclic argument](FIBRE-ENERGY.md#2-balanced-splitting-at-two-ends).

In a disjoint double switch write the original rows in selection order as $(x_i,y_i,w_i)$, with $y_i=z^{\pm1}x_i$ and $w_i$ the remaining entry. The result is
$$
         (x_i-s,\quad y_i+u,\quad w_i),\qquad u=\sum w_i.
$$
After translation by $t=(s-u)/3$ the rows are centered. If equivalent to another triple in this subspace, each is a $z$-orbit. Interchange $z,z^2$ if necessary so at least two rows have $y_i=zx_i$. On such a row $x_i-s+t$ equals $z(w_i+t)$ or $z^2(w_i+t)$. If the first choice fails for both, then $(1-z)x_i=s-(1-z^2)t$ on both, contradicting distinctness. Thus $s=(1-z)t$, giving $u=z^2s$. A remaining row of the other orientation must have $(z-z^2)x_i=0$, so $x_i=0$. We may take the same orientation throughout. This gives exactly the preceding $B$ or $B^2$ relation. This argument also treats coincidences producing a negative stabilizer.

The [replay](elliptic_hessian.py) enumerates $G=\langle U,B\rangle$ of order 1,296. The character $\chi$ on $U$ extends by $\chi(B)=1$, checked on every generator edge. Thus $\pi b=0$ says the signed $G$ average of the signed $U$ representative of $b$ is zero. Indeed the signed orbit quotient has just the identifications established above. Repeated triples cannot mix with distinct triples under $G$ since the latter form an invariant set.

## 2. Four marked fibres

For $q=(x_1,x_2,x_3,d)^\mathsf T\in H^4$ set
$$
             Aq=(Bx,d+L)^\mathsf T .
$$
Here and below the notation concatenates coordinates. This has order three. Let $F(q)$ be the ordered quartet of the four $C$-fibres, zero for repeated fibres. Define $J_4(q)$ by taking the three rows
$$
                 (x_i-s,\quad zx_i,\quad z^2x_i)
$$
in order and appending the fibre through $d$ in their cubic pencil. Use zero if the three rows are not disjoint or if $d$ lies on one. When the initial three fibres are distinct the switched rows are valid by the switch lemma. Otherwise the two retained pairs of some rows intersect, counting multiplicities. Similarly define $J_i$ by omitting the $i$th mark, keeping the others in order and appending the fibre through that mark after the switch.

We have $J_4(Aq)=J_4(q)$ in translation coinvariants. Indeed $\sum (Bx)_i=z^2s$, so the three entries after switching the transformed row are
$$
         zx_i+L,\quad z^2x_i+L,\quad x_i-s+L .
$$
The fourth mark is also translated by $L$. This includes the zero conventions.

For every $q$ we have
$$
       \partial\left(F(q)+\sum_{i=1}^4(-1)^{i-1}J_i(q)\right)\in R_5.
$$
For distinct fibres and no three marks summing to zero this is [the quartic completion](QUINTIC.md#2-completing-a-marked-list-of-four-fibres), with $p_i=-x_i$ and $M=-\sum x_i$, writing $x_4=d$. Check the other possibilities directly.

* If two marks are equal then $F=0$, the terms retaining both vanish and the two terms omitting one cancel by alternation.
* For distinct marks with a repeated fibre, the omitted mark in any potentially nonzero $J_i$ lies in the retained pair from its repeated fibre. Again all terms vanish.
* With distinct fibres at most one triple of marks sums to zero. If such a triple occurs, the term switching it has the omitted fibre moved to the end and cancels $F$. For every other term the switched entry in the row outside that triple is exactly the omitted mark. Thus that term vanishes.

Consequently any alternating, odd $h\in\mathbb C[H^4]$ with $(1+A+A^2)h=0$ satisfies $\partial F(h)\in R_5\otimes\mathbb C$. Indeed $J_4$ kills $h$ by its invariance and every other $J_i$ kills it by alternation.


## 3. Reduction on the dual group

Extend scalars to $\mathbb C$. Use row labels $\lambda$ in the character group $X^k=\widehat{H^k}$, written additively, with right matrix action by precomposition. The Fourier basis is
$$
          [\lambda]=|H|^{-k}\sum_{q\in H^k}\lambda(q)[q].
$$
Pushforward by $g$ takes $[\lambda]$ to $[\lambda g^{-1}]$. Deleting a mark kills this vector unless the corresponding entry of $\lambda$ is zero, in which case it deletes that entry. Forgetting the individual choices in the fibres is projection by averaging their phases.

Write $\{\lambda\}$ for the image of the Fourier vector in signed $U$ coinvariants, equivalently its normalized signed average. The analogous description holds on pairs by the translation argument of §1. On a signed $U$ representative all three deletion terms of $\partial$ give the same result after including their signs. The last deletion already has the required pair symmetries. Thus $\partial b=0$ precisely excludes all Fourier labels with a zero coordinate from the signed representative. Also a label having two entries equal up to powers of $z$ is killed by a signed transposition.

On each $G$-orbit of labels, the kernel of projection to signed $G$ coinvariants in the span of the surviving triples is generated by
$$
                 \{\lambda\}-\chi(g)\{\lambda g\},
$$
where both triples survive and have no zero entry. Indeed if the signed orbit is one-dimensional these are the pairwise identifications. If the orbit is killed by a negative stabilizer, take a negative stabilizer of each surviving label to get twice its class. The replay verifies
$$
       G\setminus U=\{\operatorname{diag}(z^a,z^b,z^c)B u : u\in U,\quad a,b,c\in\mathbb Z/3\}.
$$
Absorbing the phases on the left and the signed action on the right, we need only lift $\{\lambda\}-\{\lambda B\}$.

Let $D=\operatorname{diag}(1,z,z^2)$. We may replace $\lambda$ by $\lambda D^r$ since $B^{-1}DB$ belongs to $U$ with positive sign. Among conditions
$$
                \lambda_1+z^i\lambda_2+z^j\lambda_3=0
$$
with fixed $i+j\bmod 3$, at most one holds. Indeed subtracting the conditions at $(i,j)$ and $(i+1,j-1)$ gives $\lambda_2=z^{j-i-1}\lambda_3$, impossible for a surviving label. Here $1-z$ is invertible also on $X$. Choose $r$ so that any vanishing condition with $i+j=0\bmod 3$ has $i=j=0$ after replacement.

## 4. A lift on 576 matrices

Write $P=\langle S_4,A\rangle$, of order 576 by [exact enumeration](elliptic_hessian.py). Use rational coefficients $c_g$ on $P$ subject to
$$
 c_{g\sigma}=\operatorname{sgn}(\sigma)c_g,\qquad
 c_{-g}=-c_g,\qquad
 c_g+c_{gA}+c_{gA^2}=0.
$$
Then $h=\sum_{g\in P}c_g[(\lambda,0)g]$ meets §2's hypotheses, even if different matrices give the same specialized label.

A coordinate can be deleted precisely when the top three entries of its matrix column pair to zero with $\lambda$. Up to a common unit on $X$ these entries have the following forms, as checked on every column. Digits denote exponents of $z$, a dash denotes a zero entry, and “zero” denotes the zero vector. The common nonzero factor has the form $(a+bz)/3$ with $a^2-ab+b^2$ equal to 3 or 9. It acts invertibly by multiplication with its conjugate followed by division by its norm.

| Forms | Possibility of vanishing |
|---|---|
| 0--, -0-, --0 | Excluded by the entries of $\lambda$ |
| 011, 020, 002 | Excluded by the entries of $\lambda B$ |
| 012, 021 | Excluded by the choice of $r$ |
| 022, 010, 001 | At most one by the fixed sum argument |
| zero | Always |

Choose the one possible extra form from the penultimate row, arbitrarily if none vanishes. Impose $c_I=1,c_A=-1$. Except on the four right $S_4$ orbits of $I,-I,A,-A$, impose $c_g=0$ whenever any column has form “zero” or the chosen extra form. These systems are consistent. The replay sorts columns with permutation sign to obtain 24 unknowns, checks rank 20 for the homogeneous symmetry and cyclic relations, and checks equality of coefficient and augmented ranks for each of the three choices.

Thus only the four specified orbits contribute to deletion. For $I$ and $A$ the last coordinate is zero and the others are the entries of $\lambda$ and $\lambda B$, respectively. Each of the 24 permutations gives the same signed contribution, with last deletion carrying the minus sign. Negation contributes a second copy by odd inversion. Therefore
$$
           \partial F(h)=-48\bigl(\{\lambda\}-\{\lambda B\}\bigr).
$$
This proves the claim over $\mathbb C$. For rational input take the finite set of actual five-term boundaries used in the proof. Consistency over $\mathbb C$ of the resulting rational linear system implies consistency over $\mathbb Q$ by elimination.

## 5. Replay and scope

Run the following from the repository root.

```sh
.venv/bin/python -B roadmap/elliptic_hessian.py
```

This replays both the finite matrix identities above and the column checks for the extension below. The coefficient and augmented ranks in §4 are both 23 in each case.

## 6. Including all three-primary orders

Put $\tau=1-z$, so $\tau^2=-3z$. Write $D_0=\ker\tau$ of order three. Choose $N$ divisible by three killing every point of the input. In this section set
$$
     H=\ker(N\tau),\qquad H_0=E[N]=\tau H,\qquad
     W_k=\{x\in H^k:x_i-x_j\in H_0\ \forall i,j\}/\Delta D_0
                    \quad(k=2,3,4).
$$
All groups are finite. The equality $\tau H=H_0$ follows from surjectivity of the isogeny $\tau$. The use of $H$ provides exactly the extra division required by the formulas. The diagonal quotient records the ambiguity of that division.

### 6.1. The actions and the actual switch quotient

The signed permutation, negation and phase actions preserve these groups since $zx-x\in H_0$ and $z$ fixes $D_0$. Signed $U$ coinvariants on $W_3$ identify with their image on triples, and similarly for pairs. Indeed two distinct fibres determine the pencil. A translation matching two such lists must preserve the pencil, hence normalize its deck group. Conjugation of $z$ by that translation has linear part $z$, so it equals $z$ and the translation is in $D_0$. Conversely every such translation works. Repeated fibres are killed by a transposition with suitable phases.

For $B$ and $A$ use **any** $L\in H$ with $\tau L=s$. Here $s\in H_0$ since the first three coordinates have the same coset and $H/H_0$ has order three. The new coordinates have the same coset modulo $H_0$, since $z$ acts trivially there. The ambiguity in $L$ adds a common element of $D_0$, and changing a representative by diagonal $D_0$ shifts the output by that same diagonal. These are therefore well-defined additive maps on $W_k$.

All formal matrix identities still act on these groups. For a finite number of words, choose point lifts upstairs divisible to sufficient depth, more precisely a tuple $y$ with $\tau^r y=x$ for $r$ at least the maximum word length. Carry out each successive product on $\tau^r y$, cancelling denominators in $\mathbb Z[z]$ before evaluation. At each step the prescribed division is a solution of $\tau L=s$ and hence belongs to $H$. This computes the stated maps modulo $\Delta D_0$. Equal matrix products have equal integral evaluations. This proves the assertion even though division by three on $H$ is unavailable.

The forward switch calculation and the whole of §2 use only $\tau L=s$ and translation, so hold unchanged. For the converse in §1 a single switch between cyclic pencils gives equality in the signed quotient by the same reflection argument. For a disjoint double switch keep the notation there. Suppose translation by $t$ gives the cyclic endpoint, so $3t=s-u$. If all orientations agree the double switch is exactly the $B$ relation or its conjugate, using any allowed $L$. Otherwise write the orientations as $z,z,z^2$, exchanging the roles of the two generators if needed.

If $x_i-s+t=z(w_i+t)$ for either of the first two rows, then $s=\tau t$. Hence $u=z^2s$ and $(z-z^2)x_3=0$. The third row is fixed by $z$ and can use the majority orientation. In the other case both rows give $\tau x_i=s-(1-z^2)t$. Thus $\tau x_1=\tau x_2$ and
$$
    \tau^2x_i=u-zs=(z^2-z)(x_1+x_2)=-2z\tau x_i,\qquad i=1,2 .
$$
Since $1+z=-z^2$ is a unit, both rows are fixed by $z$. Now choose the minority orientation on all three. This proves that the signed orbit test by $G$ is still exact, including coincidences. No condition on the torsion of the intermediate switch pencil was used.

### 6.2. Fourier labels on the finite quotient

Write $X=\widehat H$ with the dual action by precomposition, and $D=\operatorname{ann}(H_0)=\ker(\tau:X\to X)$. Here $D$ has order three and is fixed by $z$. Characters of $W_k$ have the presentation
$$
     \widehat W_k=
     \{\lambda\in X^k:\ \sum_i\lambda_i\in\tau X\}
        /\{\eta\in D^k:\ \sum_i\eta_i=0\}.
$$
Indeed triviality on the diagonal $D_0$ is exactly the numerator condition since $\tau X$ is its annihilator in $X$. A character trivial on the equal-coset tuples vanishes on each copy of $H_0$ and on the entire diagonal, giving the denominator. Every character on a subgroup of a finite abelian group extends, by adjoining generators and taking roots in $\mathbb C^\times$.

Deleting one coordinate on $W_k$ is surjective, with kernel $H_0$ in that slot. Using the normalized Fourier vectors on $W_k$, deletion therefore survives exactly for $\lambda_i\in D$. In that case shift this entry to zero using the denominator, then delete it. Pullback on characters is injective, so distinct surviving characters have distinct outputs. As in §3, $\partial b=0$ excludes every such coordinate from the signed representative. If $\lambda_i=z^a\lambda_j$ modulo $D$, the transposition with opposite phases fixes the label. Indeed the two errors in $D$ are opposite since $z$ fixes $D$. This kills the signed class.

For any matrix $g$ of §4 and $\mu=(\lambda,0)g$, interpret the right action as precomposition on $W_4$. We have an exact identity in $X$
$$
        \tau\mu_i=\sum_{j=1}^3(\tau g_{ji})\lambda_j .            \tag{6}
$$
In fact every entry of $\tau g$ belongs to $\mathbb Z[z]$. For the top three rows this follows from the replay's column checks below. For the last row use left multiplication by a permutation in $P$. Evaluate the character on the tuple with $\tau x$ in position $i$ and zeros elsewhere, for arbitrary $x\in H$. The lift calculation of §6.1 gives column $i$ of $\tau g$ applied to $x$ modulo diagonal $D_0$, proving (6).

The replay checks that a column with a single nonzero top entry has numerator norm 9, so that entry is a unit in $\mathbb Z[z]$. Indeed divisibility of $a+bz$ by $\tau$ is $a+b\equiv0\bmod3$, and norm 9 implies divisibility twice by $\tau$. Each column with three nonzero top entries has common numerator norm 3. Thus multiplying its common scalar by $\tau$ gives a unit. Consequently a single-entry column survives deletion precisely if the corresponding $\lambda_j$ lies in $D$. For a three-entry column the exact condition is
$$
                  \lambda_1+z^i\lambda_2+z^j\lambda_3=0
                  \quad\text{in }X .
$$
This is independent of the chosen representative. Two such conditions with the same exponent sum would force phase equality of the last two entries modulo $D$ by subtraction, already excluded.

The orbit argument of §3 now applies on $\widehat W_3$ with the new test for survival. Both endpoints in a required difference have no coordinate in $D$. For the matrix $A$, pullback of a label with final entry zero is exactly pullback by $B$ on the first three entries, by definition of the point actions. Thus the same column table, phase adjustment and coefficient systems of §4 give precisely the same two terms after deletion. This supplies a finite rational quartic filling for each input by the descent in §4. The proof does not use a limit of fillings.

In particular $|W_4|=|H|\cdot |H_0|^3/3=N^8$. Each actual tuple contributes at most one quartic by §2. Tuples needing a quartic have four distinct marks in distinct fibres. Their permutation orbits in $W_4$ have size 24. Indeed a stabilizing permutation would translate the four-element mark set by an element of $D_0$, and a nonzero such translation has all orbits of size three. It must therefore be the zero translation, and the permutation fixes four distinct marks. Up to the permutation sign these quartics have the same projected boundary. Thus at most $\lfloor N^8/24\rfloor$ quartics suffice. One constructive option is to enumerate the admissible representatives and solve the resulting rational linear system on complete triples.

**Subsequent result, 29 December 2026.** [Quartic generation at arbitrary points](CYCLIC-QUARTICS.md) now treats the inputs in $K$ on this pencil, with a computable bound by input length. The finite difference identity below remains useful independently.

## 7. A finite difference identity for points of infinite order

There is a related statement without any torsion assumption on the points. It gives a finite family of quartic fillings on the cyclic pencil. It does not divide out the finite differences.

Use $T=E(\overline{\mathbb Q})$, $M_k=T^k/\Delta D_0$ and the rational group algebras $\mathbb Q[M_k]$. Write $[x]$ for a basis vector, $1=[0]$, and $d_i$ for deletion of coordinate $i$ **without** a sign. Convolution is denoted by multiplication. Deletions and group actions on tuples induce algebra homomorphisms. The actions of $G,P$ and all the switch and side identities in §§1–2 and 6.1 continue to hold. The proof in §6.1 used only the existence of solutions to $\tau L=s$, the ambiguity $\Delta D_0$ and equality after clearing denominators. These hold on $T$ directly, without the coset restriction. Finite signed averaging over $U$ still identifies the space of cyclic triples with its signed representatives in $\mathbb Q[M_3]$.

**Claim.** There is an explicit $G$-invariant element $m$ in $\mathbb Q[M_3]$ such that multiplication by $m$ is injective there and, for every signed representative $b$ with zero signed $G$ average, the cyclic triple sum represented by $mb$ belongs to $R_5$. In particular this applies to $b\in K$ supported on this pencil. We do not need $\partial b=0$ for the claim.

Fix any nontorsion point $p$ and let $e_i p$ be the tuple supported at slot $i$. Use the coefficients $c_g$ from §4, with any of the three extra forms. Only the four specified permutation orbits can have a zero top column with nonzero coefficient. For every $g\in P$ and slot $i$ whose column has nonzero top part put
$$
     v_{g,i}=g(e_i p)\in M_4,\qquad
     D=\prod_{g,i}(1-[v_{g,i}]),\qquad
     m=\prod_{h\in G} h(d_4D).
$$
All projected vectors $d_4v_{g,i}$ have infinite order. Indeed after clearing denominators a nonzero component is a nonzero endomorphism applied to $p$, up to finite torsion. Such an endomorphism has finite kernel. Multiplication by $1-[v]$ for an infinite-order $v$ is injective on finite chains, since an invariant coefficient function of finite support is zero. This proves injectivity and the product definition gives invariance.

**Extension with prescribed deletion.** For any $a\in\mathbb Q[M_3]$, take a finite linear lift $L$ through $d_4$ of
$$
                 a\prod_{h\in G,\ h\ne1} h(d_4D).
$$
Deletion on the point tuples is onto. Set $Z=DL$, so $d_4 Z=ma$. For every column in the product we have
$$
                 d_i(g^{-1}Z)=0.
$$
Indeed the corresponding factor maps to $1-[0]$. Now form $h_Z=\sum_{g\in P}c_g g^{-1}Z$. The same right permutation, negation and three-term relations as in §4 give all hypotheses of §2 on this finite rational chain. On deleting coordinates the only remaining terms come from the permutation orbits of $I,-I,A,-A$. In particular $d_4(A^{-1}Z)=B^{-1}d_4Z$ by the block formula. Write braces for signed $U$ projection. Counting the 24 permutations and two signs as in §4 gives
$$
             \partial F(h_Z)=-48\big(\{ma\}-\{m B^{-1}a\}\big)\in R_5.
$$
The identification of $\partial F$ with signed coordinate deletion remains true on repeated fibres by cancellation of the two opposite terms.

Finally $b$ is its own signed $U$ average. Subtract its zero signed $G$ average. Each difference $\{b\}-\chi(g)\{gb\}$ is a sum of the displayed differences before multiplication by $m$. In detail write $g$ as a word in $U$ and $B^{-1}$ and telescope the signed projections of successive actions. Steps in $U$ disappear. Since multiplication by $m$ commutes with the whole action, the displayed fillings give the claim.

Injectivity was proved on the **chain space**. It does not imply that membership of $mb$ in $R_5$ forces membership of $b$. Such a conclusion would require controlling the quotient by the quartic relations.
