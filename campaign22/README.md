# Campaign 22 · What changes when you allow one extra factor?

[Research overview](../README.md) · [Mathematical plan](PLAN.md) · [Encabulator runs](../ENCABULATOR.md) · [Prior campaign](../campaign21/README.md)

**Finite result.** A list of formal trilogarithm identities misses one direction in a two-variable test. Closing the original factors under changes of sign supplies one new factor. Four of the resulting columns suffice to detect that direction, and no subset of at most three does. This minimum applies to the 116 columns in the enlarged list. The universal formal generation problem remains open.

## Check the result

From the repository root with Python 3.12 and SymPy 1.14.0, run

~~~sh
python3 -B verify.py
~~~

For the six-set enumeration add python-flint 0.9.0 and run `python3 -B verify.py --enumerate`. Both modes work offline once the dependencies are installed. For fresh native certificates follow the [run instructions](../ENCABULATOR.md#regenerate-the-pilot).

## The experiment

Work over $\mathbb Q(y)(x)$ with the nine factors

$$
x,\ y,\ x-1,\ y-1,\ x-y,\ xy-1,\ x+1,\ y+1,\ x+y.
$$

Enumerate reduced nonconstant $f=A/B$ such that $A$, $B$ and $B-A$ are signed products of these factors, each of **total** degree at most four. Identify $f$ with $1/f$. Form the full tensor matrix $\Theta$ from the factorizations of $f$ and $1-f$ before searching for relations. The [plan](PLAN.md#3-a-proposed-exact-matrix-test) explains the separate relative test.

The candidate columns come from [Kupers–Rudenko–Sierra §7.3.1, equations (39)–(41)](https://arxiv.org/pdf/2606.23863#page=80). Use even inversion, the three-term and 22-term identities, modulo the constant $[1]$. Each individual argument must be in the set or equal to 1. Identities with additional terms that later cancel may fall outside these lists.

| Factor set | Symbols | Rank of $\Theta$ | Kernel dimension | Relation columns | Relation rank | Gap |
|---|---:|---:|---:|---:|---:|---:|
| Original | 102 | 53 | 49 | 61 | 48 | **1** |
| Closed under signs | 156 | 75 | 81 | 116 | 81 | **0** |

The initial gap persists when all nine symbols independent of $x$ are allowed as base terms and only relative tensor rows are tested. The sign search replaces $x,y$ independently by their negatives and normalizes polynomial signs. The only new factor is $xy+1$, coming from $xy-1$. This is a retrospective test on a known successful example. The [search code](search.py) regenerates both lists from the original factors before consulting the saved lists when run in generation mode.

## Two different certificates

**Recover the specified target.** The [pilot](pilot/README.md) records a 26-symbol target $b$ with $\Theta b=0$. Define $\ell$ as the coefficient of $[(x+y)/(xy+x)]$ minus the coefficient of $[(-x-y)/(xy-y)]$ in the inversion quotient. It vanishes on all 61 old columns and the nine base symbols, but $\ell(b)=1$. The stored solution uses 25 three-term and nine 22-term columns. It recovers $b$ with all 54 new coordinates zero. The [independent checker](pilot/check_lift.py) reconstructs the columns, verifies the ranks and rejects a deliberately broken solution.

**Detect the missing direction.** Let $C$ be the enlarged relation matrix. Let $S$ select the original symbol rows in their original order and $E$ the other rows. Write $D=C_E$ and $z=\ell C_S$. We seek a coefficient vector $v$ with $Dv=0$ and $zv\ne0$. Any such combination spans the old one-dimensional gap modulo old relations.

In zero-based column order in the extended case of [evidence.json](pilot/evidence.json), take

$$
v=-e_{54}+e_{56}-e_{78}+e_{86}.
$$

The result satisfies $Dv=0$ and $zv=2$. In particular $\tfrac12 C_S v$ is equal to $b$ modulo old relations. [search.json](search.json) records the 37 old-column coefficients that recover $b$ from it. The four columns alone give a representative of the missing direction. The 34-column pilot solution remains the shorter of the two recorded expressions for $b$ itself.

### Why four is minimal for detection

1. Columns with no exterior entries are already old columns and have zero pairing. Remove these 61 from consideration. At least one of the ten remaining columns with nonzero pairing must occur.
2. Enumerate supports among the 55 columns touching exterior rows. A row touched exactly once forces that coefficient to vanish. For all surviving supports compare the rank before and after appending $z$ on the selected columns. A rank increase is exactly the desired condition.
3. At sizes one, two and three the search tests 10, 495 and 12,045 supports meeting the pairing requirement. None succeeds. The search stops at its first successful support of size four.
4. On those four columns the three independent exterior rows numbered 0, 3 and 5 give a rank-three block. RE2 computes its Smith form and checks that the exhibited vector generates the integer kernel. The replay verifies the transforms, their inverses and all 54 original equations.

### An integer check

Row indices here are positions **within the 54 exterior rows**, ordered by their extended symbol indices. Entry by entry in all 116 columns,

$$
z\equiv D_{5,*}+D_{21,*}\pmod 2.
$$

Every integral combination cancelling the exterior rows therefore has even pairing. The displayed $v$ achieves 2, so the possible integer pairings are exactly $2\mathbb Z$. The rational problem allows division by two. This finite parity calculation says nothing about torsion in a motivic group.

## What remains

The next target is a symbolic derivation for the [two-parameter quadratic](PLAN.md#23--derive-a-formal-split-fibre-rule). It must include the exceptional parameter cases. The later induction has to handle irreducible factors over the starting field and prove a strict decrease after temporary terms cancel. No calculation on this page establishes either step.
