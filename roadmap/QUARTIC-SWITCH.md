# A defect-four boundary for switching cubic pencils

26 December 2026 · Research argument for review · [Defect](DEFECT.md#1-defect-and-a-distinguished-orientation) · [Descent](DESCENT.md) · [Switches](SWITCHES.md)

Work over $k=\overline{\mathbb Q}$ in the rational [signed cubical complex](TREES.md#1-the-chains-and-signs). Use translation coinvariants and the odd part for inversion. Thus reflecting an entire configuration by $j_p(x)=p-x$ changes its sign. This convention is for the quotient of chains used below.

For a cubic pencil without base points, write $[G_1,G_2,G_3,G_4]$ for the projected symbol with one mark in each of four distinct fibres, in this order. A fibre is its effective degree-three divisor. The point chosen in a fibre is forgotten in this projection. Keep the permutation sign. Discard evaluation cells and cells supported on fewer than four fibres. This is the projection to $A_4$ of [SWITCHES §4](SWITCHES.md#4-the-remaining-group). Our projected boundaries give elements of the kernel in (5) there, and these elements are zero on passing to the full complex relative to $D_2$.

**Result.** For each member of a family of aligned five-cubes of defect four the boundary lies in $D_3$. Its projection has five terms with the signs of ordinary alternating deletion. The entries being deleted are **pairs of points**. We do not assume that the individual terms are cycles. Section 4 gives a construction for every nontrivial switch of three fibres with a fresh fourth mark. Generation of the entire kernel remains open.

## 1. Data for the five-cube

Write $s(X)$ for the group sum of an effective divisor $X$ on $E$. Use $X+[z]$ for adjoining one point with multiplicity. For a degree-two divisor $U$ write $P=\mathcal O(U)$, $p=s(U)$, and likewise $V,Q,q$. Impose the following conditions.

- **Pairs.** $U,V$ have disjoint support and $p\ne q$. Either divisor may be double.
- **Extra marks.** $a,b,c$ are distinct and outside both supports. No two sum to $p$ or $q$.
- **Line condition.** In $D=P\oplus Q$, no degree-one subline agrees at all three extra marks with the line $L$ given by the section $(s_U,s_V)$.

Here $s_U,s_V$ cut out $U,V$. Their disjoint zeros make $L$ a subbundle isomorphic to $\mathcal O$. Choose one point $u$ of $U$ and one point $v$ of $V$. Take the five-cube $N$ on $D$ with ordered marks
$$
                       (u,v,a,b,c)
$$
all aligned to $L$. Its extension is nonsplit since a degree-four quotient cannot be a subline of $D$. It is simple by [DEFECT §1](DEFECT.md#1-defect-and-a-distinguished-orientation). Its defect is four. Indeed $P,Q$ are the only degree-two sublines, and each meets just one marked flag. For a degree-one subline the map to $D/L$ has degree-three zero divisor. Hence it meets at most three marks and has defect at least four. Lines of degree at most zero give the same lower bound.

For $t$ among $a,b,c$, write $D^t$ for modification at $t$ and similarly for several marks. The bundle $D^t$ is stable of degree three. Indeed neither degree-two subline of $D$ passes through the flag at $t$. Its aligned extension gives a cubic pencil with fibre $F_t(x)$ at a point $x$. Two fibres are
$$
               U+[q-t],\qquad V+[p-t].                         \tag{1}
$$
In fact the lines $Q(-t)$ and $P(-t)$ lift and the two displayed divisors give the kernel sections by [the cubic lift criterion](DESCENT.md#2-a-restricted-descent-in-defect-three). This works for a double divisor as well. The two fibres determine the pencil.

For distinct $t,z$ among the extra marks the modified degree-two extension has roots
$$
 R_{tz}=F_t(z)-[z]=F_z(t)-[t].
$$
The equality holds because the modifications commute and the functional restricts in both orders. It stays nonsplit since the cubic pencil has no base point. Put
$$
 A=R_{bc},\qquad B=R_{ac},\qquad W=R_{ab},\qquad
 X=(U,V,A,B,W),\qquad M=2(p+q)-a-b-c .
$$
For $p_i=s(X_i)$ one has
$$
 (p_1,\ldots,p_5)=(p,q,p+q-b-c,p+q-a-c,p+q-a-b),\qquad
 \sum_i p_i=2M .
$$

## 2. Five lists of four fibres

For each $i$ put $m_i=M-p_i$. Use the ordered list
$$
             H_i=\big[\, X_j+[m_i-p_j]\ \big]_{j\ne i}            \tag{2}
$$
in increasing order of $j$. Every list consists of four distinct fibres in a cubic pencil of sum $m_i$.

**Modification at an extra mark.** For example $m_3=p+q-a$. The two fibres in (1) and the two fibres $W+[b],B+[c]$ at $b,c$ are those of (2) for $i=3$. Neither $b$ nor $c$ belongs to the first two fibres by the pair-sum exclusion. If they belonged to one common fibre, the lift of its residual point in $D^a$ would give a degree-one subline of $D$ through all three extra marks. Indeed its saturation in $D$ cannot have degree two, since neither summand agrees at $b$. The other two modifications work with the same argument. Conversely a degree-one subline through $a,b,c$ survives at $a$ and supplies such a lift through $b,c$. This gives a test for the line condition.

**Deletion of $u$.** Orient along $P$, which agrees at $v$, by reversing $a,b,c$. The resulting bundle $D^{abc}$ has degree one and is stable. A destabilizing subline would come from a degree-two summand losing all three marks, or a degree-one subline surviving all three. Neither is possible. The new distinguished line is $P(-a-b-c)$. Twist by its inverse. The cubic sum is $q-p+a+b+c$.

The old distinguished line survives and becomes a degree-one line of sum $a+b+c-p$. Its intersection divisor with the new distinguished line is $V$, so the fibre through $v$ is $V+[a+b+c-p]$. For the fibre through $a$, take a root $r$ of $A$ and write $A=[r]+[r']$. There is a lifted degree-one line of sum $r$ in $D^{bc}$ by the degree-two root description of [DEFECT §2](DEFECT.md#2-defects-one-and-two). Its saturation in $D$ has degree one. Otherwise a summand of $D$ would lose at most one mark among $b,c$. It misses the flag at $a$ by the line condition, hence loses $a$ and meets the new flag there. After twisting it has degree one and sum
$$
                       r+b+c-p=q-r'.
$$
The cubic lift criterion and the sum of the fibre give the residual pair $j_q(A)$ at $a$. One lift suffices even for a double root. The other residual pairs are $j_q(B)$ at $b$ and $j_q(W)$ at $c$.

The fibre through $v$ misses all three extra marks by the pair-sum exclusion. Also no two extra marks lie in the same fibre. For example $b\in j_q(A)$ would give the root $q-b$ in $A$. Its lift just constructed in $D$ agrees with $L$ at $b$, but the map to $Q$ from this line has its only zero at $b$, contradicting $s_V(b)\ne0$. Indeed this component cannot be identically zero by saturation in $D$. The same test applies to all ordered pairs of extra marks.

Reflect by $j_q$. The ordered fibres become
$$
         V+[p+q-a-b-c],\quad A+[q-a],\quad B+[q-b],\quad W+[q-c],
$$
precisely $H_1$. Deleting $v$ instead, orient along $Q$ and reflect by $j_p$ to obtain $H_2$.

## 3. Signs and the projected boundary

Modification at $u$ or $v$ gives an evaluation cell. The aligned extension has a surviving degree-two summand. It is nonsplit by degrees. Thus both terms drop out of the projection. Every one of the ten faces lies in $D_3$ or is discarded. For the other faces the signs are as follows.

| Face | Sign in $dN$ | Extra sign | Projected term |
|---|---:|---:|---:|
| Delete $u$ | $-1$ | Three reversals and reflection give $+1$ | $-H_1$ |
| Delete $v$ | $+1$ | Three reversals and reflection give $+1$ | $+H_2$ |
| Modify $a$ | $+1$ | Rows $U,V,W,B$ give $-1$ | $-H_3$ |
| Modify $b$ | $-1$ | Rows $U,V,W,A$ give $-1$ | $+H_4$ |
| Modify $c$ | $+1$ | Rows $U,V,B,A$ give $-1$ | $-H_5$ |

Thus the projected boundary is
$$
                       -\sum_{i=1}^5(-1)^{i-1}H_i .              \tag{3}
$$
For any two omitted indices $i,j$, the common three pairs have sum of their three pair sums equal to $m_i+m_j$. Their two lists of completed fibres therefore differ by precisely the simultaneous replacement in §4. This checks cancellation on the three-fibre rows.

## 4. Extending a switch by a fresh fourth mark

Use new indices for the three pairs in this section. Let $G_i=X_i+[r_i]$ for $1\le i\le3$ be three distinct ordered fibres of a cubic pencil of sum $m$. Put $p_i=s(X_i)$ and
$$
       m'=p_1+p_2+p_3-m,\qquad r_i'=m'-p_i,\qquad G_i'=X_i+[r_i'] .
$$
This replaces the chosen point in every fibre by its translate through $m-\sum_i r_i$. Suppose $m'\ne m$. Set
$$
 U=X_1,\quad V=X_2,\quad a=p_1+p_2-m,\quad b=r_3 .
$$
Then $p_1\ne p_2$ since $r_1\ne r_2$. The point $a$ is outside $U,V$. For example if $a$ belonged to $U$, its other member would be $p_1-a=r_2$, impossible. The point $b$ lies in neither divisor. We have $a-b=m'-m$, and $a+b$ cannot equal $p_1$ or $p_2$ since $b$ differs from $r_1,r_2$.

By (1) the pencil of $D^a$ is the given pencil, since its first two fibres determine it. Hence $W=R_{ab}=X_3$, and the pencil of $D^b$ has fibres $G_i'$. Take $c=t$ fresh outside the displayed supports and extra marks, avoiding sums $p_1,p_2$ with $a,b$, and outside $G_3$. These are finitely many exclusions. The test in §2 proves the line condition. Thus (3) applies even if some of the given fibres are ramified.

Write $C_t(G)$ for the symbol obtained by appending the fibre through $t$ to a triple $G$. For two pairs $Y,Z$ of sums $y,z$, let $L_t(Y,Z;d,e)$ use the four fibres
$$
              Y+[z-t],\quad Z+[y-t],\quad F_t(d),\quad F_t(e)
$$
where $F_t$ is in the pencil determined by the first two. Substituting these parameters in (3) gives the following equality modulo projected five-boundaries.
$$
 C_t(G)-C_t(G')=
 \sum_{i=1}^3(-1)^{i-1} L_t(X_j,X_k;r_i,r_i'),
 \qquad j<k,\quad \{j,k\}=\{1,2,3\}\setminus\{i\}.             \tag{4}
$$
Indeed $H_3=-C_t(G)$ and $H_4=-C_t(G')$. In $H_1,H_2$ move $W$ from the last position to the second with two transpositions. The three remaining terms are the three $L_t$ symbols in (4). The right side need not vanish term by term. Any use of (4) on a sum must still account for these three terms and for the choice of the same extra mark on both sides of each switch.

## 5. An explicit projection on triples

The following calculation resolves the choice of a decomposition into switches. The three correction terms in (4) still have to be handled.

First take the free rational space on ordered triples of distinct cubic fibres modulo simultaneous translation, cyclic row permutation, and transposition of two rows combined with reflection of all labels. These identifications have positive sign in the alternating odd quotient. Write the three points in row $i$ as $(a_i,b_i,c_i)$. A transversal chooses one entry in each row. Count choices by position even at repeated points. The switch $s_r$ adds $m-\sum_i r_i$ to the three chosen entries $r_i$, leaving the other six entries unchanged. By §4 the result is another triple of distinct fibres. A zero increment gives the identity. Applying the same switch to the chosen positions again recovers the original data.

Let $\mathcal T$ sum the 27 switches. This is well-defined since changing the order within a row just permutes the choices. Then
$$
     (\mathcal T-27)(\mathcal T^2-9)=0,\qquad
     \Pi=\frac{\mathcal T^2-9}{720}                                       \tag{5}
$$
projects onto the quotient by all switch differences, realized as a subspace. The formulas descend to the alternating odd quotient.

**Two switches.** Put $d_a=m-\sum_i a_i$ and likewise $d_b,d_c$. Their sum is zero. After a first choice of column $a$ sort the second choices according to how many positions differ. Renaming columns within each row, the four possibilities are as follows. In these tables a word such as $baa$ chooses $b_1,a_2,a_3$ at their current positions.

| Second choice | Result compared with the original triple |
|---|---|
| $aaa$ | Original triple |
| $baa$ | Single switch $baa$, exchanging two entries of the first row |
| $bba$ | Single switch $cca$, after swapping rows one and two and reflecting by $j_{m-a_3}$ |
| $bbb$ | Rows $(a_i+d_a,b_i-d_c,c_i)$ |

These identities follow by adding the two increments. For example in the third row of the table the second increment is $m-b_1-b_2-a_3$. Reflection sends the changed first two entries of the first row to $a_2,b_2$.

Let $\mathcal B$ sum the last type over the $6^3$ independent row orderings. Each single switch occurs with multiplicity six from changes in one position and twelve from changes in two, by the choice of changed rows and the unused entries. Thus
$$
                       \mathcal T^2=27+18\mathcal T+\mathcal B .                            \tag{6}
$$

**Three switches.** Apply one further choice to $(a_i+d_a,b_i-d_c,c_i)$. Cyclically permuting the three columns of the original array produces the same intermediate rows up to a common translation and a cyclic column permutation. Hence it suffices to check these cases and their row permutations.

| Further choice | Number | Result compared with the original triple |
|---|---:|---|
| $aaa$ | 3 | Single switch $ccc$, translated by $-d_c$ |
| $aab$ | 9 | The last type in (6) with $a_3,b_3$ exchanged in the input |
| $aac$ | 9 | Single switch $bbc$ followed by swapping rows one and two and reflecting by $j_{m-c_3-d_c}$ |
| $abc$ | 6 | Single switch $bca$ with rows taken in order $(3,1,2)$ and translated by $c_2-a_1$ |

For verification the intermediate row sum is $m+d_a-d_c$. Subtract the sum of the three chosen entries from it and add the difference in the chosen positions. In the $aab$ case the difference is $a_3-b_3$. In the $aac$ case it is $a_3-c_3-d_c$. In the $abc$ case it is $m-a_1-b_2-c_3$. These give the displayed rows as unordered divisors.

The nine second-type choices permute the ordered arrays in the sum defining $\mathcal B$. Each of the other eighteen choices yields each single switch eight times over those arrays, by the two orders of the unused entries in each row. Therefore $\mathcal T\mathcal B=9\mathcal B+144\mathcal T$. Substitution in (6) proves (5).

**Why this gives precisely the quotient.** By (6), $\Pi$ is a nonnegative average on the space with only the positive identifications. It includes the starting triple with positive weight. Since $\mathcal T\Pi=27\Pi$, the finite support of the average of any triple is closed under all switches. Each switch can be undone. On this finite connected component any function equal to the average of its neighbouring values is constant, by taking a maximum. Apply this to each coefficient of the vector-valued function $G\mapsto\Pi G$, using $\Pi \mathcal T=27\Pi$. Thus $\Pi$ kills every switch difference. Conversely $1-\Pi=(27-\mathcal T)(27+\mathcal T)/720$ has image in their span. This proves the claim before imposing the remaining signs, and the operators commute with those signs.

**Application.** Let $b$ be the raw alternating deletion of a combination of four-fibre symbols. If its image on the three-fibre switch rows vanishes, then $\Pi b=0$. One explicit finite decomposition is
$$
                    b=(27-\mathcal T)\frac{(27+\mathcal T)b}{720}.
$$
Each summand in $27-\mathcal T$ is an elementary switch difference. Section 4 gives a quartic boundary for its extension by a fresh fourth mark. The projection formula alone does not give a contraction of the four-fibre complex.

The [independent operator check](elliptic_switch.py) builds the simultaneous replacements directly on formal fibre triples. It verifies (5) on the 40-dimensional odd part and checks that the projected rank there is one.

    .venv/bin/python -B roadmap/elliptic_switch.py

## 6. A test retaining the two choices in each fibre pair

The [remaining space in SWITCHES (5)](SWITCHES.md#4-the-remaining-group) uses $b\in A_3$ with $\partial b=0$ and $\pi b=0$. There is an intermediate test for generation by (3). It keeps track of which point in each fibre is singled out.

Let $S$ be free on the ordered switch data $(X_1,X_2,X_3,m)$ of §4, with both completions valid. Allow the trivial switch as well. Let $C$ have symbols $(Y,Z;t)$ for two degree-two divisors with completions $Y+[s(Z)-t],Z+[s(Y)-t]$ two distinct fibres of one cubic pencil. Impose alternation in $Y,Z$, translation coinvariants and odd inversion in $C$. Translation by $d$ adds $d$ to $t$ as well as to each point of $Y,Z$. Let $q:C\to A_2$ retain only the completed pair.

On a generator of $S$ put
$$
 \delta=G-G'\ \in A_3,\qquad
 \rho=\sum_i(-1)^{i-1}
 \big((X_j,X_k;r_i')-(X_j,X_k;r_i)\big)\ \in C,
$$
where $j<k$ omit $i$. Indeed $p_k-r_i'=m-p_j$ by $m+m'=\sum p_i$. Thus $q\rho=\partial\delta$. Since $\operatorname{im}\delta=\ker\pi$, choose $h\in S$ with $\delta h=b$, for instance by §5. The class
$$
                 [\rho h]\in \ker q\,/\,\rho(\ker\delta)            \tag{7}
$$
is independent of the lift. It vanishes exactly when one can choose a lift with $\rho h=0$.

**Every projected boundary (3) passes this test.** Expand its alternating deletion in triples. For each pair of omitted indices $i,j$, group the two contributions from $H_i,H_j$. They are the completions at $m_i,m_j$ of the common three pairs and have opposite signs. Lift their difference by that switch. In applying $\rho$, a further omission of $k$ keeps the two remaining pairs, say $Y,Z$. The term from the $H_i$ side has parameter
$$
             s(Y)+s(Z)-m_i=M-p_j-p_k .
$$
This is independent of the order of $j,k$. The term from $H_i$ omitting $k$ before $j$ has the opposite sign, so these cancel in $C$ itself. This proves $\rho h=0$ for the indicated lift. Linearity gives the assertion for the entire span. Neither a nonzero example of (7) nor sufficiency of this test for generation is asserted.

**Further results.** [Marked lists with the total retained](QUINTIC.md) give an exact compatibility criterion. Under the vanishing of (7), the [link argument](PAIR-LINK.md) fills at a chosen pair and permits moving away from a finite list. [Three- and four-torsion](QUARTIC-FOUR.md) admit direct quartic generation, with auxiliary fibres and full cancellation of the outside entries.

The [companion presentation](MARKED-PAIRS.md) computes all changes to (7). The [simplicial obstruction](PAIR-COMPLEX.md) describes the second test after (7) vanishes. The [height proof](BALANCED.md) gives simultaneous cancellation for regular terms at maximum height.

## 7. Why uniform markings cannot work

**Result.** In the odd translation quotient a switch lift with uniform two-row marginals at **each triple separately** has $\delta h=0$. Thus this method of forcing the pair cancellation in §6 cannot represent any nonzero input. There are [actual nonzero inputs](QUARTIC-FOUR.md#5-ranks-and-short-lifts) admitting nonuniform lifts. Here uniform means equal weight on the nine slot choices for each two rows, counting repeated slots. We give an exact reconstruction from the deviations.

First work on the [formal orbit](SWITCHES.md#3-exactness-at-the-incidence-space). Use the 40 signed odd representatives of complete triples $Q$. A flag $(Q,x)$ singles out one slot in each row. Group flags into switches by replacing the three selected points as in §4 and identifying the two orientations with opposite sign. Each switch has two ends, with the usual signs for row permutations and inversion. The [enumeration](elliptic_moments.py) checks that the 2,160 flags split into 540 sets of four, including inversion. Write $h_Q(x)$ for the signed weight at a flag. A switch of weight one contributes $+1$ at the chosen end and $-1$ at its replacement before sorting and odd projection.

Define $D$ by $(Dh)_Q=\sum_x h_Q(x)$. This is $\delta$ in these coordinates. For a slot $a$ of row $i$ put $l_{ia}(x)=3\,\mathbf 1_{x_i=a}-1$. Use two more matrices
$$
 (Lh)_{Q,i,a}=\sum_x l_{ia}(x) h_Q(x),\qquad
 (Ch)_{Q,i,a,j,b}=\sum_x l_{ia}(x)l_{jb}(x) h_Q(x),\quad i<j .
$$
For each fixed pair of rows the weight with choices $a,b$ is the sum of $(Dh)_Q$, the two indicated entries of $Lh$ and the entry of $Ch$, divided by nine. This follows by expanding $(1+l_{ia})(1+l_{jb})$. Uniformity is equivalent to $Lh=Ch=0$.

Let $T$ be the 27-replacement matrix $\mathcal T$ of §5 and put $D_\pm=(T\pm 3)D$. Transposes in the following identities use the formal signed bases. The generator constructs each column by the formulas above and verifies the integer identities
$$
 \begin{aligned}
 (T-3)D_+ &= 0,\\
 D_+L^{\mathsf t}L&=54D_+,& D_-L^{\mathsf t}&=0,\\
 D_-C^{\mathsf t}C&=162D_-,& D_+C^{\mathsf t}&=0 .
 \end{aligned}
$$
In particular
$$
        Dh=\frac{D_+L^{\mathsf t}}{324}\,Lh
                -\frac{D_-C^{\mathsf t}}{972}\,Ch .                 \tag{8}
$$
Indeed $D_+-D_-=6D$. Thus the one-row deviations recover the $+3$ part and the centred two-row correlations recover the $-3$ part. Over the rationals the ranks of $D,D_+,D_-,L,C$ and the stack of $L,C$ are respectively 39, 15, 24, 220, 400 and 496. These ranks describe the formal orbit only.

**Specialization.** Use the ordered-array torsor and right stabilizer of [SWITCHES §3](SWITCHES.md#3-exactness-at-the-incidence-space). The replacement is an operation on ordered arrays modulo translation, expressible by a chart change, slot permutations, row permutation and inversion as in [SWITCHES §4](SWITCHES.md#4-the-remaining-group). Hence a flag with its opposite end specializes along with the array. All the above spaces are formed by forgetting order or retaining specified slots with the row and inversion signs. The right stabilizer commutes with these operations and acts by signed permutations on the formal bases. All displayed maps are equivariant, including the transposes because signed permutations are orthogonal. Consequently (8) descends to stabilizer coinvariants. Descend the displayed maps themselves before applying them. Taking plain transposes after identifications can give different factors.

Concretely, the outputs for slots with the same point are added. In $L,C$ this replaces each $l_{ia}$ by $3\,\mathbf 1_{x_i=a}-n_i(a)$ for a point $a$ of multiplicity $n_i(a)$. The uniform pair weights in these coordinates are $n_i(a)n_j(b)(Dh)_Q/9$. This interpretation also works at triples with extra symmetries by signed averaging. A trivial switch contributes zero. The result holds on every orbit and hence on arbitrary finite sums.

**What cancellation requires.** Given $Dh=b$ with $\partial b=0$, the uniform contributions to $\rho h$ already cancel by deletion. Indeed they depend only on the two retained rows and their point multiplicities. The other contributions must cancel **after adding across triples**. One may search in the image of the stack of $L,C$, require (8) to recover $b$ and test those remaining signed sums on the pairs. This is equivalent to the lift test in §6. The kernel of the stack contributes to neither map. The identity gives no reason for the required cancellations to hold automatically.

    .venv/bin/python -B roadmap/elliptic_moments.py --engine
