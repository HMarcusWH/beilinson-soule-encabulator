# Reducing the marked-pair obstruction to companion pairs

26 December 2026 · Research proof for review · [Switch equations](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair) · [Two tests](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) · [Reconstruction](elliptic_marked.py)

Use the elliptic group $T=E(\overline{\mathbb Q})$, finite chains over $\mathbb Q$, simultaneous translation coinvariants and odd inversion. A pair $U$ is an effective divisor of degree two, possibly double. Write $s(U)$ for its group sum. Use braces for multisets. All pencils are base-point-free cubic pencils.

**Result.** For the first test of [PAIR-COMPLEX (3)](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) we give a presentation by changes of a single marking. There are two parts.

- **All changes of switch lift.** One can restrict to triangles of switches changing the choice in just one row at the starting triple. Their marked-pair outputs are exactly the generators exchanging two companion pairs in §2.
- **An arbitrary input.** Its marked-pair error can be written as a sum of the individual three-term expressions in §2. This takes a finite construction using rectangles and auxiliary points. The permitted corrections are differences of two such expressions.

The remaining question is whether every error from an actual switch sum can be removed by those differences. We give neither a universal affirmative answer nor a counterexample. The second test in [PAIR-COMPLEX](PAIR-COMPLEX.md) would still be needed for quartic generation.

## 1. Two projections of a marked pair

Use the signed switch space $S$ and maps $\delta:S\to A_3$ and $\rho:S\to C$ of [QUARTIC-SWITCH §6](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair), identifying opposite orientations up to minus sign. A basis symbol in $C$ is an ordered pair of distinct complete fibres, each with a point selected. It can equivalently be written
$$
      (U,V;t),\qquad U+[s(V)-t],\quad V+[s(U)-t],
$$
with the added points selected. Exchange of the two rows gives a minus sign. The residual pairs $U,V$ are disjoint and have distinct sums. Define

- $q:C\to A_2$ by keeping just the complete fibres,
- $\sigma:C\to N$ by keeping just the residual pairs, where $N$ uses all ordered disjoint pairs of divisors of degree two with distinct sums and the same signs.

Every edge in $N$ occurs by choosing $t$ outside finitely many values. We have $q\rho=\partial\delta$ and $\sigma\rho=0$, since the two completions have identical residual pairs. Thus for $b\in\ker\partial\cap\operatorname{im}\delta$ any lift $\delta h=b$ gives an error $w=\rho h$ in $\ker q\cap\ker\sigma$.

## 2. One-row changes and companions

For $p=s(U)$ let
$$
 B_U(a,b;c)=(U,\{b,c\};p-a)-(U,\{a,c\};p-b).
$$
This changes the mark in the second row $\{a,b,c\}$ from $b$ to $a$ while keeping the first row $U+[a+b+c-p]$ with its added point marked. Require $a,b,c$ outside $U$ and no two positions summing to $p$. These are exactly the conditions for disjoint complete rows, and disjoint equal-sum rows determine a pencil. The formula is antisymmetric in $a,b$. The cyclic sum in $a,b,c$ is zero.

Write
$$
 E_U(a,b,d;c)=B_U(a,b;c)+B_U(b,d;c)+B_U(d,a;c).                    \tag{1}
$$
Call this a star at $c$, since the three residual pairs in the second row share $c$. Require all four entries of $Z=\{a,b,c,d\}$ outside $U$ and no two positions summing to $p$. Thus $qE_U=\sigma E_U=0$. Repetition among $a,b,d$ gives zero. The point $c$ may coincide with another entry. In forming the span of stars we may require
$$
                         s(Z)\ne 2p .
$$
Indeed the ordinary triangle identity replaces a star at $(a,b,d)$ by the sum at $(a,b,e),(b,d,e),(d,a,e)$ with the same $U,c$ for one fresh $e$. All new exclusions are finite.

**Companion.** Put $v=s(Z)-p\ne p$. The two fibres
$$
           U+[v-d],\qquad \{a,b,c\}
$$
are disjoint of sum $s(Z)-d$. In their pencil the point $p-d$ lies outside both. Indeed $d$ is outside $U$ and reflection in $p$ preserves $U$. The other exclusions follow from $v\ne p$ and the pair sums in $Z$. Write the fibre there as $V+[p-d]$. Then $s(V)=v$.

Choose $a$ in the third row of the ordered triple
$$
    Q_d=(U+[v-d],\ V+[p-d],\ \{a,b,c\})
$$
and the displayed added points in the first two. The [simultaneous replacement](QUARTIC-SWITCH.md#4-extending-a-switch-by-a-fresh-fourth-mark) adds $d-a$ to all three choices, giving $Q_a$ with the obvious relabelling. The same holds for $b,c$, with a zero increment allowed. Consequently $V$ misses $U$ and $Z$, and the same companion works whichever of the four positions is omitted. No two positions of $Z$ sum to $v$ since the complementary two would sum to $p$. The construction recovers $U$ from $V$ by exchanging the first two rows.

Take the three switches from $Q_d$ to $Q_a$, from $Q_a$ to $Q_b$ and from $Q_b$ to $Q_d$. Their sum $h_\triangle$ has
$$
                \delta h_\triangle=0,\qquad
                \rho h_\triangle=E_V(a,b,d;c)-E_U(a,b,d;c).        \tag{2}
$$
Indeed at $Q_d$ the outgoing and incoming choices in the third row are $a,b$ respectively. Deleting the third row gives zero, and deleting the first or second gives $B_V(a,b;c)-B_U(a,b;c)$ with the indicated signs. Sum cyclically.

## 3. The span of all changes of lift

**Theorem.** The image $\rho(\ker\delta)$ is exactly the span of (2) for the companions just described.

Use the [formal ordered arrays](SWITCHES.md#3-exactness-at-the-incidence-space). A flag consists of three complete fibres and one choice in each. Apply the simultaneous replacement at the chosen slots. Its opposite flag retains the slot choices after replacement. Reversal of this operation negates the switch. Starting from the free six-generator array, the [generator](elliptic_marked.py) enumerates the orbit, imposing translation, row permutation with its sign and inversion with sign $-1$. There are 80 unmarked triples before inversion and 40 afterwards. The 2,160 flags before inversion split into 540 switch coordinates under taking the opposite flag and inversion. The script checks the sizes, signs and involutivity.

Make the $40\times540$ signed incidence matrix $D$ of $\delta$. At each unmarked representative, choose a row, two distinct choices there and one choice in each other row. Place the changing row last by a cyclic permutation. These data give the triangle of §2. Explicitly $d$ is the replacement for $a$ on the first step, and $c$ is the unused point in the changing row. On the second step replace $b$ with $a$ and on the third replace $d$ with $b$. The reconstruction checks arrival at the original triple with $b$ singled out. It also checks (2) in the actual ordered pair labels of the formal array before normalization.

There are 1,080 triangle columns up to sign. All are killed by $D$. Choose 501 independent columns by reduction modulo 2147483647. Independence over this prime field implies independence over $\mathbb Q$. For the selected matrix $S_\triangle$ the exact results are
$$
     DS_\triangle=0,\qquad
     \operatorname{rank}D=39,\qquad
     \operatorname{rank}S_\triangle=501,\qquad
     39+501=540.
$$
This proves spanning on the formal orbit.

**Specialization.** Use the right stabilizer in [SWITCHES §3](SWITCHES.md#3-exactness-at-the-incidence-space). The ordered formula for simultaneous replacement acts through the finite group there by [SWITCHES §4](SWITCHES.md#4-the-remaining-group). Opposite flags and the three-step path are equivariant under the right action. Imposing the sign conventions and then the right stabilizer coinvariants gives the actual spaces on the orbit. A repeated point gives a single choice rather than different occurrences. A switch that becomes trivial is fixed by reversal and vanishes. The right stabilizer is finite, so this preserves the kernel calculation over $\mathbb Q$.

In every specialized triangle the first two residual pairs $U,V$ remain disjoint with distinct sums because they occur at the same triple. In particular $s(Z)=p+v\ne2p$. The first triple gives the disjointness and pair-sum conditions for $\{a,b,c\}$ with $U$. The remaining triples give them for the other positions, including any coincidence involving $d$. Thus the specialized columns still have (2). Conversely §2 constructs (2) directly. Distinct switch orbits have disjoint unmarked triple coordinates, so the result holds on arbitrary finite sums.

## 4. Splitting the error with zero residual totals

Temporarily use the space $C^o$ of ordered marked pairs **without** imposing the exchange sign. Keep translation coinvariants and odd inversion. Use $N^o$ similarly, and denote the maps by
$$
             j:C^o\to C,\qquad n:C^o\to N^o .
$$
Let $L\subset C^o$ be the span of the one-mark changes $B_U$ of §2, now interpreted as ordered pairs. Equivalently $L$ is the kernel of forgetting only the second choice.

**Claim.** $j(L\cap\ker n)=\ker q\cap\ker\sigma$.

First $j(L)=\ker q$ because two markings of a fixed complete pair differ by changes in one row at a time. Moreover the kernel of $j$ on $L$ is spanned by symmetric rectangles. For a fixed ordered pair of complete fibres $F,G$ write a marking as $(F_i,G_k)$. A rectangle is
$$
        (F_i,G_k)-(F_{i'},G_k)-(F_i,G_{k'})+(F_{i'},G_{k'}).
$$
Add its exchange to make it symmetric. Indeed the kernel of $j$ consists of symmetric elements. Symmetry and zero sums on forgetting the second choice give zero sums also on forgetting the first. A matrix with zero row and column sums is generated by rectangles by choosing a reference row and column. The argument works before taking translation and inversion quotients and continues to hold there. More explicitly, on each orbit of underlying unordered fibre pairs choose a representative and average with signs over the stabilizer, which is finite because the support is finite and nonempty. This gives literal matrices obeying the indicated equations.

Given $w\in\ker q\cap\ker\sigma$, choose $\ell\in L$ lifting it. Then $n\ell$ is symmetric in $N^o$. We show that the images under $n$ of symmetric rectangles span the entire symmetric part. This gives the claim by subtracting a sum of rectangles from $\ell$.

### 4.1. The symmetric rectangle calculation

Work in the quotient of symmetric residual pairs by those images. Denote the class of $(U,V)+(V,U)$ by $F(U,V)$. It is invariant under exchange and translation and odd under inversion. Keep the two points in each divisor unordered. Every generator has a presentation
$$
                e_t(a,b)=F(\{0,a\},\{t,t-b\})
$$
with $t\ne0$, $a,b\ne t$ and $a+b\notin\{t,2t\}$. These exclusions are exactly disjointness and distinct sums. Reflecting in $t$ and exchanging divisors gives $e_t(a,b)=-e_t(b,a)$.

Fix $t$. If $a+b+c+d=3t$ and every ordered pair of different positions is allowed, then
$$
            e_t(a,b)-e_t(a,d)-e_t(c,b)+e_t(c,d)=0 .
$$
Indeed use the rectangle at the two disjoint complete rows $\{0,a,c\}$ and $\{t,t-b,t-d\}$. Their common sum makes them fibres of a pencil. Repeated choices simply give zero rectangles. All permutations give the same four-cycle rule.

It follows that the sum of $e_t$ around every allowed triangle is zero. For $a,b,c$ put $d=3t-a-b-c$. If $d\ne t$ every pair of positions is allowed by complementarity of the sums $t,2t$. Each of the three Hamiltonian cycles on the four positions has zero sum by the rectangle rule. In terms of the triangle sums on $abc,acd,abd$, these give respectively the sum of the first two, the third minus the second and the third minus the first. Thus all three vanish over $\mathbb Q$. If $d=t$ cone the triangle from a fresh point avoiding the finitely many forbidden values for the three new triangles.

Thus **any** allowed triangle sum with fourth value different from $t$ is a linear combination of at most three symmetric rectangles. Indeed the three Hamiltonian sums are rectangles and the displayed three combinations are inverted using division by two.

### 4.2. Twelve rectangles suffice

We give a finite expression for each symmetric residual pair. All congruences here are modulo the images of symmetric rectangles. The identities from exchange or translation alone cost no rectangles.

For a fresh nonzero $u$ put $r=t-u$. The triangle rule at $t$ gives
$$
          e_t(a,b)\equiv e_t(a,r)-e_t(b,r).
$$
By skew symmetry and swapping the two entries of the first divisor followed by translation,
$$
          e_t(a,r)=-e_t(r,a)=-e_u(-r,a)=e_u(a,-r)
$$
and similarly for $b$. The triangle rule at $u$ now gives $e_t(a,b)\equiv e_u(a,b)$. This uses at most six rectangles. To check freshness, take $u$ so the pairs $a,b$ are allowed at $u$, the pairs $a,r$ and $b,r$ are allowed at $t$ and $u\ne a+b-t$ for the fourth values. Indeed $a+b+r\ne 2t$ and $a+b-r\ne2u$ are both that last inequality. The pairs with $-r$ at $u$ are then allowed by the exchange identities. These are finite exclusions, since multiplication by any nonzero integer on the elliptic group has finite kernel.

Now swap both divisors' entries internally and translate to obtain
$$
                    e_u(a,b)=e_{u-a-b}(-a,-b).
$$
Apply the same six-rectangle comparison to $e_{-t}(-a,-b)$ with fresh parameter $u-a-b$. All exclusions remain finite, so choose $u$ for both comparisons at once. Inversion gives $e_{-t}(-a,-b)=-e_t(a,b)$. Subtracting the comparisons and dividing by two expresses the original symmetric residual pair by at most twelve symmetric rectangles. This proves §4.

## 5. All remaining errors are sums of stars

**Claim.** $L\cap\ker n$ is generated by (1) interpreted in $C^o$.

Fix the first residual divisor $U$ and write $p=s(U)$. Use vertices $\{a,c\}$ with both entries off $U$ and $a+c\ne p$. The symbol $B_U(a,b;c)$ has $n$-image the difference of the vertices $\{b,c\}-\{a,c\}$, keeping $U$ understood. Regard it as a directed edge when $a\ne b$. The edge is allowed exactly when both vertices exist and $a+b\ne p$. This includes vertices with both entries equal. Edges reverse with a minus sign. Work with literal cycles here. This is possible by signed averaging over the finite stabilizer of the chosen $U$ in each orbit.

Choose a new $t$ outside $U$ and the finite set of labels and their reflections in $p$, with $2t\ne p$. Modulo stars the edge $B_U(a,b;c)$ equals
$$
                        B_U(a,t;c)-B_U(b,t;c).
$$
For each vertex $\{a,c\}$ the first terms of this kind have just two possible forms, $B_U(a,t;c)$ and $B_U(c,t;a)$. Their coefficients sum to zero by the vertex equation. Their difference is $B_U(a,c;t)$ by the cyclic identity of §2. For $a=c$ this gives zero, so double vertices cause no exception.

The remaining cycle now lies entirely on the vertices $\{a,t\}$. A second fresh label $s$ gives a cone vertex $\{s,t\}$, and the cone triangles are precisely stars $E_U(a,b,s;t)$. This proves the claim. Whenever needed the extra exclusion $s(Z)\ne2p$ is imposed by the triangle identity of §2.

## 6. The resulting test

In $L\cap\ker n$ put

- $R_0$ equal to the space of sums of symmetric rectangles whose **combined** $n$-image is zero,
- $R_1$ equal to the span of $E_V(a,b,d;c)-E_U(a,b,d;c)$ for companions as in §2.

Together §§3–5 give an isomorphism induced by $j$,
$$
          \frac{L\cap\ker n}{R_0+R_1}
        \ \simeq\
          \frac{\ker q\cap\ker\sigma}{\rho(\ker\delta)}.          \tag{3}
$$
In fact the image before quotienting is §4, the kernel of that map is $R_0$, and $jR_1=\rho(\ker\delta)$ by §3. The left numerator is generated by stars. The obstruction in [PAIR-COMPLEX (3)](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) is a subspace of the right side, with the extra requirement that the representative be in $\operatorname{im}\rho$.

For any $b\in K$, take a switch lift $h$ using [the projection formula](QUARTIC-SWITCH.md#5-an-explicit-projection-on-triples). Split $\rho h$ by §4 and reduce to stars by §5. Its class in (3) is independent of every choice, including the initial lift. It vanishes exactly when $b$ admits a switch lift closed on the marked-pair rows. A decomposition in $R_0+R_1$ gives the correction directly by (2).

**A bound on converting the error.** If the collected error $w$ has $m$ nonzero marked-pair terms, at most $6208m$ stars suffice before any companion reductions. Count terms with arbitrary rational weights.

- First replace each term by itself minus its average over the distinct point choices on the two fibres. This preserves $w$ because averaging is a section of $q$ and $qw=0$. Each difference from the average uses at most eight one-mark changes. Indeed first vary the second choice in at most two terms. For each of its at most three values, vary the first in at most two more terms, exchanging the rows with a sign. This gives at most $8m$ terms of $L$.
- Each such term gives at most two ordered residual totals. Since the total vector is symmetric, symmetrize each summand by averaging with its exchange. This gives at most $16m$ symmetric terms. Correct each with at most twelve symmetric rectangles from §4.2, each expressible by four one-mark changes. The cost including the original terms is at most $(8+16\cdot12\cdot4)m=776m$.
- At each first pair $U$, signed averaging in §5 multiplies the count by at most four. The image of one specified support point has at most two choices, and the linear sign has two. The first cone uses at most one star per edge. Each edge has two endpoints, and each remaining nonzero difference at a vertex needs at least two endpoint contributions. Thus the second cone also uses at most the original edge count. The two fresh points may avoid every extra exclusion $s(Z)=2p$ at the same time by choosing the first point and then the second. This gives the bound $776\cdot4\cdot2\,m$.

These finite choices terminate, for example by enumerating algebraic points until all listed inequalities hold. This bounds only the conversion to stars. Individual stars are not declared zero. One must still show that the particular sums arriving from $\rho h$ admit the required decomposition or find a genuine obstruction.

**Further reduction.** [Companions](COMPANIONS.md) removes errors on any finite list of pair classes and supplies solutions with locally finite sums. The [reflection argument](COMPANIONS.md#6-a-second-finite-reduction-by-reflection) restricts the surviving star labels. A global finite solution is still needed.

## 7. Reproduction

The default run checks the integer products, independence modulo the stated prime and the rank of the incidence map. The optional engine checks both rational ranks and the gap. To generate and replay a certificate in a fresh directory, run from the root with [Encabulator 2](../ENCABULATOR.md) installed alongside the checkout.

    .venv/bin/python -B roadmap/elliptic_marked.py
    .venv/bin/python -B roadmap/elliptic_marked.py --engine
    dest=$(mktemp -d)/marked-pairs
    .venv/bin/python -B roadmap/elliptic_marked.py --generate "$dest"
    python3 -IB ../Riemann-Encabulator-2/verification/check_linear.py "$dest"/{gap,J,S}.json

The certificate checks §3 on the formal orbit. The specialization, rectangle argument and conversion to stars use the proofs above.
