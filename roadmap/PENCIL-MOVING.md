# Moving complete triples to an open set of pencils

29 December 2026 · Research proof for review · [Quartic boundaries](QUARTIC-SWITCH.md) · [Signs](pencil_moving.py)

Let $X/\overline{\mathbb Q}$ be **any** elliptic curve. Use the alternating rational spaces of complete fibres modulo translations and odd for inversion. As in [SWITCHES §4](SWITCHES.md#4-the-remaining-group), let $K=\ker\partial\cap\ker\pi$ on triples. Write $R_5\subset K$ for the span of the projected [quartic boundaries](QUARTIC-SWITCH.md#3-signs-and-the-projected-boundary).

Normalize a pencil by translating its fibre sum to zero. Embed $X$ in $\mathbb P^2$ by $|3[0]|$. Normalized base-point-free cubic pencils are projections from centres in $\mathbb P^2\setminus X$. The choices of normalization differ by $X[3]$. That group and inversion act by projectivities since they preserve the embedding line bundle.

**Theorem.** Fix any nonempty Zariski open subset of the space of centres. Every class in $K/R_5$ has a representative in $K$ with **all** its normalized centres in that open, including all choices of normalization and inversion.

In particular quartics alone suffice to remove all cyclic terms from mixed inputs. Up to translation the cyclic pencil, if present, is unique by [the deck group argument](CYCLIC-EXTENSION.md#3-reduction-on-triples). The same moving assertion holds for any finite list of proper closed exceptional loci at once, with [linear cost](#4-a-linear-cost-for-moving) in the number of input triples. There is no assumption that the summands supported on the exceptional loci separately pass the switch test.

## 1. Two residual pairs

Shrink the prescribed open by intersecting its finitely many translates and inversions. Let $Z$ be the closure in the plane of its complement **among centres off $X$**. It is proper and has no component $X$, since all components come from the complement off $X$. Thus $B=Z\cap X$ is finite. Put
$$
          \Delta=\{h\in X: 2h=3(u-v)\text{ for some } u,v\in B\}.
$$
This finite set is symmetric. Call a pair exceptional if its difference is in $\Delta$. When $Z$ is finite and disjoint from $X$, $\Delta$ is empty.

Let $Y=[a]+[b]$ and $W$ be disjoint residual pairs with distinct sums $y,w$. The completions
$$
                   Y+[m-y],\quad W+[m-w]
$$
give a pencil for general $m$, since these linearly equivalent divisors are disjoint outside finitely many values. If either pair is nonexceptional, its pencil avoids $Z$ for all but finitely many $m$.

Indeed set $m=3c$, translate by $-c$ and intersect the two lines of these divisors. The lines vary algebraically in $c$ and are always distinct, since a line divisor cannot contain two disjoint pairs, counting multiplicity. The construction includes a tangent for a double pair. When $3c=w+a$ the intersection is $a-c\in X$. When $3c'=w+b$ it is $b-c'\in X$. If the whole image were in $Z$, both points would belong to $B$ and
$$
             3((a-c)-(b-c'))=2(a-b).
$$
Thus $Y$ would be exceptional, and likewise $W$. Otherwise the inverse image of $Z$ is finite. This proves the assertion.

We also use that on any fixed pencil the residual pair $F(t)-[t]$ in the fibre through $t$ is nonexceptional outside finitely many $t$. Double points occur only in ramified fibres. For a fixed nonzero difference $h$ an infinite set of coincidences would give $f(x+h)=f(x)$ identically for the pencil map $f$. A translation acting on every fibre must have finite order dividing three by its free action on a general fibre. For order three the quotient is elliptic by the unramified genus formula, and cannot map with degree one to the projective line.

## 2. Moving with a restriction on switches

A switch changes one point in each row by the same increment, leaving three residual pairs. A lift of $b$ is a finite sum of differences of switch ends representing $b$. Such lifts exist by $\pi b=0$. Discard zero increments. Call a lift admissible here if **each switch has at most one exceptional residual pair**.

**Lemma.** Given an admissible lift, the theorem holds for this input and $Z$.

For each switch from $G$ to $G'$ use the [extension by a fourth mark](QUARTIC-SWITCH.md#4-extending-a-switch-by-a-fresh-fourth-mark) with a fresh point $t$. Subtract the signed quartic boundary to remove that difference. The boundary consists of the alternating triple deletions of five quadruples.

- Two quadruples are $G,G'$ with the respective fibre through $t$ appended. Deleting the appended fibre produces the original difference up to overall sign.
- The other three pencils each complete two of the old residual pairs, of sums $y,w$, at $m=y+w-t$. All three are outside $Z$ by §1 for general $t$.
- On the first two pencils the remaining triples each retain two of the old rows and the fibre through $t$. Select the two original marks and $t$. Switching this triple gives one of the three pencils just described, by [the common three pairs](QUARTIC-SWITCH.md#3-signs-and-the-projected-boundary). All such switches have nonzero increment. The residual pair at $t$ is nonexceptional by §1. Thus the three selected residual pairs again have at most one exceptional member.

Restrict the resulting representative to the pencils in $Z$. It is a deletion cycle there because two distinct complete fibres determine their pencil. On each pencil orbit take a representative and average with signs over its finite translation and inversion stabilizer. This lifts the deletion cycle to a literal cycle at one pencil. Carry along the markings in the last bullet, retaining separate summands if their markings differ.

Append the fibre through a **common** fresh $s$ at this pencil to every term and mark it by $s$. In the alternating deletion of this cone the extra terms cancel literally and the original cycle occurs with a minus sign. For each quadruple its first three marks already switch to a pencil outside $Z$. Each other three marks switch to a pencil completing two of the selected residual pairs at their sum of sums minus $s$. These pencils avoid $Z$ by §1. Exclude the finitely many coincidences and zero increments for all the terms together. The [four-mark completion](QUINTIC.md#2-completing-a-marked-list-of-four-fibres) is then available for each term. The other four quadruples in its quartic lie outside $Z$. Subtracting these relations clears exactly the required cycle on the restricted pencils. This proves the lemma.

**Finite case.** For a finite invariant list of forbidden centres off $X$, every lift is admissible. Hence we can already avoid any finite list of pencils up to translations and inversion.

## 3. Obtaining the restricted lift

Call a fibre exceptional throughout if every pair in it is exceptional. Up to translation there are finitely many such fibres, since all differences belong to a fixed finite set. Upon normalization each shape has finitely many representatives of sum zero. Thus only finitely many normalized pencils contain two distinct such fibres. First avoid all these pencils by the finite case of §2. Use the resulting $b$ henceforth.

**Paths with literal intermediate triples.** Express $b$ as a sum of switch paths with both ends in its support, up to sign. Indeed the orbit quotient identifies basis elements with signs. In each component, transport to one supported vertex along paths. If a negative loop occurs use half the loop difference to account for the remainder. Otherwise the remaining coefficient is zero by $\pi b=0$. Equivalently do this before killing signed stabilizers, allowing zero-length identifications by row permutations, translations and inversion with their prescribed signs. Normalize a path successively by transporting its entire remaining tail whenever such an identification is encountered. Switches commute with the transports. The resulting consecutive triples match literally, with signs moved to the coefficients. Even for a negative loop the endpoints need only agree up to the signed transport. This does not impose a common normalization on different paths.

**One auxiliary point along a path.** For every switch on that path take the quartic extension with the same fresh $t$. Its ten differences consist of the original switch, six with two old residual pairs and one auxiliary pair, and three with one old pair and both auxiliary pairs. This is just the set of three-element subsets of the five pairs. The auxiliary pairs are the residuals at $t$ on the two endpoint pencils. They are nonexceptional for general $t$. Replace the original difference by the other nine modulo $R_5$. The last three already meet the restriction.

The six differences have their old ends at triples consisting of two retained fibres and the fibre through $t$, marked by the two retained choices and $t$. For each of the three omitted rows the two consecutive switches at an intermediate path vertex contribute this old end with **opposite** signs. Indeed the order in each old quadruple can be put in path order with $t$ last. Its coefficient is fixed by deletion of that last entry, so the three other deletion signs also match with opposite coefficients. There is no need for the marks on the two retained fibres to match.

**Changing a mark.** For the same triple of sum $m$ compare switches selecting $(a,d,t)$ and $(b,d,t)$, the first row being $[a]+[b]+[c]$. Their new ends are joined by a single switch. In the first row the new ends have respectively
$$
        [\sigma]+[b]+[c],\quad [a]+[\sigma]+[c],\qquad \sigma=m-d-t.
$$
Select $b$ at the first new end, together with the two changed entries in the other rows. The increment is $a-b$. The residual pairs of this joining switch are $[\sigma]+[c]$, the unchanged second residual pair, and the residual at $t$. The first and last are nonexceptional for general $t$. This works equally for a change in the second row. Identical choices require no move.

At each intermediate vertex cancel the two old ends and join their new ends by changing the first two marks one at a time. This uses only switches meeting the restriction. At a path endpoint at least one of the two retained fibres has a nonexceptional pair, by the preliminary finite move. Choose its mark to leave that pair. The resulting switch meets the restriction because the residual at $t$ is also nonexceptional. Join its new end to the original new end by the same change of marks. All auxiliary choices involve only finitely many exclusions on $t$, including exclusion of zero shifts in the intermediate choices.

These replacements are equalities of differences of ends. They give an admissible lift of a representative congruent to $b$ modulo quartics. It is still in $K$ since every quartic belongs to $K$. Apply §2 to finish the proof.

## 4. A linear cost for moving

Suppose $b$ has at most $n$ triples. A bound for the **number of quartics to move it** is
$$
     \left(2C+2(1+15C)(1+40C)\right)n,\qquad C=1+6\cdot18.
$$
This counts occurrences and is independent of the excluded set. It gives no cost for filling the moved class.

- In the [positive switch quotient](QUARTIC-SWITCH.md#5-an-explicit-projection-on-triples) the support of the projector on each vertex is its entire component. Its formula uses at most two switches. Hence every path needed in §3 can be taken to have length at most two, including a path to the opposite signed representative if a negative loop occurs. In a component with $r$ supported terms use $r-1$ paths to a base term and at most one more for the sign. Thus at most $2n$ switches suffice.
- For an admissible lift of length $h$, §2 first uses $h$ quartics. At most six old-end terms per switch require a second move. The pencil stabilizer has size at most $2|X[3]|=18$ after normalization. Averaging gives at most $6\cdot18 h$ summands and the common cone costs at most one quartic per summand. Thus the cost is at most $Ch$.
- The preliminary finite move therefore costs at most $2Cn$. A quartic has at most twenty triple terms from the five alternating deletions. The new input has at most $(1+40C)n$ terms. For each of its at most $2(1+40C)n$ path switches use one quartic in §3. Charge three switches for terms with both auxiliary pairs and at most two per each of the six other terms. At a path endpoint only one mark need change. At an interior vertex the two terms together require at most two changes. This bounds the new admissible lift by fifteen times the path length. Apply the previous bullet once more.

## 5. Checks and limits

Run from the root.

~~~sh
python3 -IB roadmap/pencil_moving.py
~~~

The [script](pencil_moving.py) checks the deletion signs, the distribution of old and auxiliary pairs, the change of marks in free additive coordinates and the cost arithmetic. The geometric exclusions and the passage to arbitrary finite paths are arguments for review.

The theorem moves the **whole** class at once, including cancellations across different pencils. It does not show that the contribution on one pencil is in $K$ by itself. Taking a succession of smaller opens does not produce a single finite filling. What is still needed for quartic generation is vanishing on some nonempty open for arbitrary mixed cycles supported there.
