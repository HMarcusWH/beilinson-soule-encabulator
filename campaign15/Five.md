# Five nonalgebraic words

**Computer-assisted argument for review.** Work in characteristic zero with finite rational chains. Under the [Campaign 14 results](../campaign14/README.md) and their stated field inputs, every projective five-cycle with at most **five** nonalgebraic five-classes bounds over its field of definition. Algebraic words are unrestricted. The test is on distinct signed projective classes after collecting coefficients. It is not a bound of five on reciprocal pairs.

Let $E$ be the field and $k$ its subfield algebraic over $\mathbb Q$. Keep $P_j,d$ and the signed cross-ratio orbits of [Four](../campaign14/Four.md). A **row** below always means a transcendental four-class with nonzero net coefficient. Delete the algebraic rows for this test only. We require cancellation on every remaining row, a necessary condition even if there is another chain over $k$.

## 1. Starting with four words without an algebraic face

[Four](../campaign14/Four.md) settles up to four nonalgebraic words. [Descent §2](../campaign14/Descent.md#2-arbitrarily-many-words-with-an-algebraic-face) settles cycles in which at most three words lack an algebraic face. So take exactly five nonalgebraic words. First suppose one has an algebraic face, then consider none. Use three types, indexed by the number of rows.

| Type | Normalization | Absolute nonzero row weights |
|---|---|---|
| 4 | Four labels in $k$ and a variable $t$ | $1,1,1,1$ |
| 3 | $[\infty,0,1,t,1-t]$ or $[\infty,0,1,t,1/(1-t)]$ | $1,2,2$ or $1,1,1$ |
| 5 | Five distinct transcendental faces | $1,1,1,1,1$ |

The list and the two-row recovery rule are proved in [Four §1](../campaign14/Four.md#1-rows-and-fields). Even a zero algebraic face counts for type 4. In type 3 the last two faces of the second form cancel. A type 3 or 4 word by itself is defined over $k(t)$. Starting with any such word, add a word whenever it sees two distinct rows already present. If this reaches all five, the cycle bounds by the [rational-field result](../campaign6/Comparison.md#5-other-consequences-and-limits).

For the remaining diagrams the number of shared rows of two words of sizes $a,b$ is at most $\max(a,b)-2$ by [Four §2](../campaign14/Four.md#2-a-two-word-estimate). **Three common rows force both sizes to be five.** Indeed the two common ratios $x,y$ put the pair into the forms

$$
 A=[\infty,0,1,x,y],\qquad B=[\infty,0,1,x,\phi(y)],
 \qquad \phi(y)=1-y\ \text{or}\ 1/(1-y).
$$

Independent $x,y$ give only two matches. A third match must lie on one of the exceptional factors in the same pair calculation. The check in [realize.job](realize.py) repeats the test on factors involving both variables. Both are transcendental, so univariate factors are impossible. A proportional pair with three common rows which is not of size five would have to violate the two-word estimate or be the same word. In the program the proportional case is also guarded by that earlier result.

## 2. Finite support and sign enumeration

Represent each row by the subset of the five columns containing it, with repetitions allowed. A row has at least two incidences. Its multiplicity is bounded by the pair caps above. [incidence.py](incidence.py) fills column degrees by adding whole rows, taking one representative under permutations preserving the type sizes. [columns.cpp](columns.cpp) constructs labelled columns from left to right, allowing temporary singletons. At the final column it covers every singleton and starts none. The Python check expands every orbit and compares the two **sets of labelled diagrams**, consuming every entry exactly once. There are 69,477 labelled diagrams before propagation.

Clear denominators and divide by the gcd of the five coefficients. Their residues mod 2 are not all zero. For each placement of the type 3 weights we test this necessary dependence over $\mathbb F_2$. Binary rows prescribe ratios of coefficient magnitudes. If their graph is connected, propagate those ratios and require that every row admits some signed cancellation. For a disconnected graph the initial test can leave extra candidates. No incompatible sign constraints between different rows are assumed.

| Words with an algebraic face | Number of type 3 words | After propagation | After coefficient tests |
|---:|---:|---:|---:|
| 1 | 0 | 15 | 6 |
| 1 | 1 | 5 | 2 |
| 1 | 2 | 4 | 4 |
| 1 | 3 | 0 | 0 |
| 1 | 4 | 2 | 2 |
| 0 | 0 | 467 | 32 |
| 0 | 1 | 49 | 3 |
| 0 | 2 | 10 | 1 |
| 0 | 3 | 3 | 2 |
| 0 | 4 | 0 | 0 |
| 0 | 5 | 1 | 1 |

[signs.py](signs.py) checks a stronger condition independently of the geometric search. Make binary signs opposite by column flips, possible for a full-support relation by making all coefficients positive. Remaining column flips on whole binary components and row flips normalize a spanning forest. Enumerate the free signs. Of 48,383 matrices, 47,175 have full rank. The other 1,208 have rank four, and 174 have a kernel vector with no zero entry. RE2 certifies each of the 174. Geometry below keeps **all 53 diagrams** from the weaker test. Even a matrix passing the sign test need not be realized by five point sets.

## 3. Recovering a diagram over a curve

For 47 diagrams the archived order starts with either two type 5 words sharing three rows, or two type 3 words sharing one. Each subsequent word has at least two distinct rows in the union of the earlier ones. This order is found by testing permutations.

In the first case use $A,B$ above. In the second normalize the two type 3 forms separately, with parameters $x,y$. The shared row gives a nonidentity comparison of nonconstant functions in separate variables. In either case the ideal of relations is generated by one irreducible $g\in\mathbb Q[x,y]$. Enumerate the factors as in [Four §2](../campaign14/Four.md#2-a-two-word-estimate), including both orders of the two different type 3 forms. The initial profiles give 68 and 197 factor cases respectively. A case refers to a family and factor, so the count allows isomorphic presentations.

For a prescribed column order, record for each known row the subset of columns so far containing it. Choose two required subsets for the new column, allowing a repeated subset but requiring two distinct rows. Try **every** pair of known rows with those subsets. Make one ratio the fourth label after $\infty,0,1$ and try the six transforms of the other as the fifth label. A simultaneous permutation of the anchors accounts for the first choice. Compute all five faces, drop algebraic and cancelled rows, and require equality of the complete multiset of restricted subsets. This permits accidental symmetries in a prefix without committing to a particular labelling of later faces. The cache may identify proportional columns since they have the same support and possible rational cancellation.

[realize.py](realize.py) uses the exact signed partition of [complete.py](../campaign14/complete.py). All equalities are polynomial congruences modulo $g$. The finite residue point only separates unequal ratios, with homogeneous coordinates checked to be defined there. Algebraicity is detected by the differential on the curve. There are 18,372 candidate evaluations on the 265 factor cases. **None completes the five-column support.** The 260 three-column rank certificates provide additional checks on the computed columns. The exhaustive exclusion uses the support calculation itself.

## 4. The remaining six diagrams

Every remaining case has a type 4 word $H$. In the table $A,B$ are type 5 and share two rows. All rows other than those displayed are absent. An exponent denotes distinct rows with the same incident columns. The identifiers are zero-based positions in patterns.json.gz.

| ID | Sizes of $C,D$ | Rows involving $H$ | Other rows |
|---:|---|---|---|
| 2 | 5,5 | $HA,HB,HC,HD$ | $AB,ABCD,AC,AD,BC,BD,CD$ |
| 4 | 5,5 | $HA,HB,HC,HD$ | $AB^2,AC^2,BD^2,CD^2$ |
| 5 | 5,5 | $HA,HB,HC,HD$ | $AB^2,AC,AD,BC,BD,CD^2$ |
| 6 | 5,3 | $HA,HB,HD^2$ | $AB^2,AC^2,BC^2,CD$ |
| 7 | 5,3 | $HA,HB,HC,HD$ | $AB^2,AC,BC^2,AD,CD$ |
| 11 | 3,3 | $HA,HB,HC,HD$ | $AB^2,AC,AD,BC,BD$ |

Normalize $A,B$ as in §1. Call the three rows in each outside their two shared rows private to that member of the pair. In every case except 2 the shared rows are both binary. Their contributions $[x]-[y]$ and $[x]-[\phi(y)]$ force $\phi$ even, hence the three-cycle. In case 2 keep both twists.

Here is why only a finite list of curves needs testing. Construct candidates from pairs of private rows by the same six twists as before. Discard a candidate generically projectively identical to $A$ or $B$, because the identifying permutation continues to work wherever all its points stay distinct. The following comparisons are made **before** imposing any relation on $x,y$.

* In 2 construct $C$ from its private matches with $A,B$. A third face must match one of the shared rows. No such comparison is an identity among the retained candidates.
* In 6 and 7 construct $C$ from two private matches. A third distinct private match is necessary. Again no retained comparison here is an identity.
* In 11 form $C$ from its two private matches. Its size three requires an orbit repetition among its five faces. Generically the five orbits are distinct for these cross-pair candidates.
* In 4 and 5 form $C,D$ from disjoint pairs covering two private rows of each of $A,B$. Each needs two further matches with the other, at distinct positions on both sides. For each matching of positions, take the intersection of the possible irreducible factors for the two comparisons. A generic identity leaves the other comparison unrestricted by that identity. The two matches never both hold generically.

These assertions, including the absence of the indicated generic matches, are checked by [anchored.py](anchored.py). Each case forces a nonzero polynomial equality. No independent-parameter solution was discarded. Discard factors making an original word degenerate and factors in only one variable. Now $H$ must be obtained from **one private row on each side**. Its two chosen ratios are transcendental, so one of the other three deleted faces must be algebraic. Test the differential criterion on every choice, then replay §3 in the order $A,B,H,C,D$.

| Twist | Factors before the univariate and algebraic-face tests | With an algebraic-face candidate | Correct initial pair sizes and overlap |
|---|---:|---:|---:|
| Transposition | 835 | 81 | 45 |
| Three-cycle | 3,267 | 564 | 543 |

Across these 588 initial cases there are 38,880 candidate evaluations. None completes a five-column support. As a cross-check, [controls.py](controls.py) reconstructs all 18 four-word descriptions from Campaign 14 with the modular filter disabled and recovers two known six-word dependencies on $y^2=x^3-x$, including one with two type 4 words.

## 5. Conclusion and a six-point consequence

The incidence and function-field computations leave only the earlier cases or those reached by propagation, all of which bound under the stated inputs. This proves finite existence for the five-class problem subject to those inputs and the computational audit. It does not bound the time to find the six-chain. With effective field arithmetic and equality one can enumerate over the finitely generated field of the data and solve successively larger finite systems. This terminates by existence applied over that field.

In particular **every cycle drawn from six fixed projective points** bounds. If there are six distinct nonalgebraic classes, subtract a multiple of the six-word boundary to remove one. Its other faces are already in the list. Otherwise at most five nonalgebraic classes were present to begin with. Auxiliary points in the final filling are allowed.

## 6. A five-word example with one algebraic face

Let $t$ be transcendental and take the ordered six-set
$$
 S=(\infty,0,1,-1,t,(t+1)/(1-t)).
$$
Write $V_i$ for its five-word after deleting position $i$ starting at zero. The transformation $z\mapsto(z+1)/(1-z)$ cycles the first four labels in the order $\infty,-1,0,1$ and takes the fifth to the sixth. This four-cycle is odd, so $V_5=-V_4$. In particular
$$
 dS=V_0-V_1+V_2-V_3+2V_4 .
$$
The first four columns have five different transcendental rows each. The last has four and its algebraic face is harmonic. [controls.py](controls.py) verifies the signed identity on deleting once more, rank four on these five columns, and propagation from column four. This example has a one-term filling.
