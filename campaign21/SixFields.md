# Six active fields and elliptic variation

Assume [the same field inputs](Seven.md) including rational homotopy invariance, finite transfer and normalized specialization. This is a computer-assisted argument for review. Let $L$ be the field of the six exceptional words. As in [Six](../campaign20/Six.md), a failure has a nonrational curve field $L$ and the six reduced columns form a circuit.

**Results.** At six active fields, the chain bounds if every surviving exceptional row has index two in $L$. More generally, if no active field contains an exception, any failure must have six ordinary words of equal absolute coefficient, exactly four occurrences at each active field, and six further occurrences paired by literal cancellation. At least one row then has index greater than two.

## 1. Contributors and magnitudes

Suppose no exception is defined over an active field. Every word contributes at most once to each such field. A word meeting two of them generates $L$ and is ordinary by [Six §4](../campaign20/Six.md#4-a-restriction-on-active-fields).

There are at least 24 active occurrences. Two shorts would allow at most 22 since each short meets at most one group. With one short the other five supply at least 23. The short cannot have no active row since then at most one outside occurrence could cancel its three distinct rows. At least three ordinary words have five active rows each. They pairwise share at least four fields. By Six §§5–6 all their rows have degree two, since four quadratic rows force the fifth. Every active field meets at least one of the three. But a short word supplying a degree-two row would be defined over that row field, since it is defined over a proper rational subfield. This is excluded. Thus all words are ordinary. No word can have four inactive occurrences since these would require four more. Consequently each meets two groups, generates $L$ and has five distinct row fields.

Call a group of four occurrences a four, and similarly for five and six. Four forces equal magnitudes. Five must have a repeated triangle, three equal single magnitudes and a signed sum of the other two of that magnitude, by [Five exceptions §1](../campaign17/FiveExceptions.md#1-choices-and-cuts). In particular five equal magnitudes are impossible.

* If there is no four, all groups are fives and each word is missed once. Some magnitude occurs at least three times. If its multiplicity is three, omitting one of those three forces the other three magnitudes to be identical. In either direction two equal magnitudes would have to sum to the other magnitude up to signs, impossible in both directions. Multiplicity four forces the two other magnitudes individually to be twice the common one by omitting one at a time. Omitting a common one is then impossible. Multiplicity at least five also fails.
* Otherwise scale the four equal magnitudes to one. If there is only one nonunit, it cannot occur in a four. If it occurs in a five its magnitude is two. The six integral magnitudes must sum to an even integer, by reducing every reduced edge equation modulo two and summing, since each word has fifteen edge occurrences. This rules out that case. No five can omit the nonunit either. With only fours and sixes, write $c$ for the number of sixes. The nonunit then has $5-c$ inactive occurrences, impossible since the total is $6-2c$ and each needs its own partner.
* With two nonunits every four consists of the same four units. Each unit misses at least one active field. This must be a five missing it, and four different fives are required. In each, both nonunits must share the repeated triangle. This gives four shared rows, contradicting [Four §2](../campaign14/Four.md#2-a-two-word-estimate).

Thus all magnitudes equal one after scaling. Each field has an even number of contributors by parity. The inactive slots can be paired within each literal row with opposite signs.

## 2. A degree reduction

If there is a six, at most four inactive occurrences remain. Two words have five active rows and hence share four, so both have only quadratic rows. In particular at least four active fields are quadratic. Let $q$ count them.

* If $q=4$, every word with five active rows has only quadratic rows by comparison with another such word. This requires at least five quadratic fields, impossible.
* If $q=5$, four words must meet the nonquadratic field. Each must have an inactive row, so each has exactly one. Each therefore has three quadratic active rows. By the degree formula of Six §6 both remaining rows are cubic. Pair the four inactive cubic rows. Each pair of words shares the same two cubic fields, and the other three rows in each are quadratic. This is impossible by the $(3,3)$ argument of Six §6. Indeed the two cubic fields generate $L$ by recovery. Each of the two words requires three double cells on that product model. There are at most three singular points by the genus formula, and the same three cells determine the same word.
* If $q=6$, a word with any nonquadratic row must have at least two such rows, all inactive. Their cancellation requires another such word. Thus exactly two such words could occur and all four inactive slots are used. Both have three quadratic rows and the same two cubic rows, excluded as above.

It suffices, then, to prove the first result for all quadratic rows, even if there is no six. Under the all-quadratic hypothesis alone, a word in a rational subfield would have all its rows generating that very field. The short forms and the generator count in [Seven §1](Seven.md#1-containment) exclude this. Thus §1 applies. Any two distinct quadratic fields generate $L$, which has genus one by the smooth $(2,2)$ argument.

## 3. Integral search

Use the ordered slot labels and $\tau$ of [Seven §2](Seven.md#2-symmetric-coordinates-on-an-elliptic-curve). For $c$ sixes, there are $6-c$ fours and $3-c$ cancelling pairs. [six.py](six.py) enumerates missing pairs for the fours, then the cancelling pairs with prescribed vertex degrees, modulo the stabilizer of the first list. The 128 patterns split into 1, 3, 19 and 105 for $c=3,2,1,0$. Each cancelling pair gets a label. Different pair labels may have equal pencil sums unless they occur in a common word. These labels must differ from active fields.

Apply [the same integral fibre matching](Seven.md#3-incidences-and-integral-equations) at every four and pair. The 34 remaining presentations have the following outcomes after independently assembling the signed edges and checking the ranks.

* Twelve have rank six.
* Six have exactly the first six active labels of the seven-field translation case. The three pair labels are forced to be equal as sums. The same order-seven cancellation is verified on their actual slots.
* Sixteen give mask sequence $(60,58,57,39,23,15,9,18,36)$. All contain the following relations in the integer row lattice. One has precisely that lattice. Its edge check therefore verifies the signed cycle throughout the family below.

## 4. A family with two free points

Let the elliptic curve be $E/k$, with variable $t$ in $L=k(E)$. For a nonzero point $h$ of order three and indices $i=0,1,2$ taken modulo three put
$$
 A_i=ih,\quad B_i=B+ih,\quad C_i=C+ih,\qquad 2d=B+C.
$$
The three triples are disjoint since the labels for $A,B$ are distinct active fields and those for $C$ are inactive. With the ordering $A_0,A_1,A_2,B_0,B_1,B_2,C_1,C_2,C_0$, the first three words in the mask sequence have coefficient $-1$ and the last three $+1$. The signed chain is
$$
 \sum_i \bigl(V_i-U_i\bigr),\qquad
 U_i=(A_i,B_0,B_1,B_2,C_{-i}\,;\ d+B),\quad
 V_i=(A_0,A_1,A_2,B_i,C_{-i}\,;\ d)
$$
where the point after the five labels is $\tau$. The entries here specify **pencils**, not literal five-point configurations.

For any five distinct sums satisfying the double equation, the reconstruction in Seven works in reverse. For two last maps $x,y$ of sums $X,Y$, take the cells $p=\tau-D_q-D_r$ and its cyclic companions. They are distinct, and $p+q=X+Y-D_r$ differs from $X,Y$, so their projected triples are distinct on both lines. Align the targets using the three cells. This gives the five-word and realizes the stated fibres by the calculation in Seven. The construction works over the parameter field using degree-two linear systems, for example lines through the negative of a prescribed sum in the plane cubic, removing the fixed point.

Choose $r$ with $4r=B$, and write $s=d-3r$. Then $B=4r$, $C=2s+2r$, $d=s+3r$. Write $f(r,s)$ for the class in $D(L)$ of any closed lift on the open set of disjoint triples. It is well-defined by [Reduction](../campaign16/Reduction.md).

**Two symmetries.** Translating on the geometric curve by $-2r$ takes each pencil sum to its value minus $4r$ and each $\tau$ to its value minus $10r$. This interchanges $U_i,V_i$ at the parameters $(-r,s)$, with an odd permutation moving the single label across the three others. It preserves the signed sum, and translations act trivially on $D(L)$. Thus $f(-r,s)=f(r,s)$. Inverting the curve negates every label and $\tau$. Returning each triple to index order interchanges positions 1 and 2, once in each word, and replaces $i$ by $-i$. Thus inversion takes the signed sum to its negative at $(-r,-s)$. Since inversion acts by $-1$ on $D(L)$, we get $f(-r,-s)=f(r,s)$. In particular $f$ is even separately in each parameter.

**Why evenness suffices here.** Hold one parameter fixed and vary the other on $E$ with coordinate point $z$. There is a single closed chain over $L(E_z)$ specializing to the prescribed classes at all good $z$. Indeed first work over $k(E_z)$ with variable $t$. All fibre equalities and signed edge equations hold over that parameter field. For each sum use a degree-two map in $t$, and cone its triangle cycle in that target line exactly as in [Grids §6](../campaign15/Grids.md#6-lifting-the-chain-and-returning-it). Subtract these auxiliary terms. The remaining boundary is defined over $k(E_z)$, so subtract the normalized evaluation at $t=0_E$ to close it. At a good parameter the five original labels in each word specialize with distinct normalized points. One may choose target charts regular there by normalizing the three cell images. Equivalently the linear systems of the two degree-two divisors are free locally over the valuation ring and commute with reduction by Riemann–Roch in degree two. Each auxiliary word has a constant-in-$t$ four-face, which stays constant if the word survives normalized specialization. The evaluation terms are constant in $t$ as well. Hence the specialized class is exactly $f$.

Add the image of this closed chain under $z\mapsto-z$. Its homology class is invariant, so by finite transfer it comes from $D(L(E_z/\{\pm1\}))=D(L(u))$, hence from $D(L)$ by [Endpoints §4](../campaign13/Endpoints.md#4-field-input-and-audit-boundary). All normalized specializations fix that common class. They give twice $f$ by evenness, proving constancy along each slice. To connect two good parameter pairs, use an intermediate $r$ good for both fixed values of $s$. Only finitely many $r$ are forbidden at either value. This proves constancy on the whole open set.

**One value.** Take $B$ of order three outside the subgroup generated by $h$, $C=-B$ and $d=0$. Such $B$ exists over $k$ since the three-torsion has rank two. Translation by $2B$ adds $B$ to each label and $B$ to $\tau$. It takes $V_i$ to $U_{-i}$ by an even permutation, moving the last label to the front. The sum of the three translates cancels all exceptional terms. By [Seven §4](Seven.md#4-cancellation-by-translation) the class vanishes. This proves the family assertion and both results.

No step here turns an arbitrary set of nonquadratic maps into degree-two pencils. In particular the six fours with paired inactive rows remain a separate problem when the degree argument does not apply.
