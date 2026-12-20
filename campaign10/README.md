# Campaign 10 · From a corrected lift to five-term certificates

[Original plan and pilot](Plan.md) · [Full replay](../campaign13/README.md) · [Current proof frontier](../campaign13/Endpoints.md)

**Result.** Starting with the 7,599 spanning directions studied in Campaign 9, matching congruent four-faces leaves 7,087 zero tails. The remaining 512 now have 9,786 explicit five-term moves in total. The input field for the tails is $\mathbb Q(x,y)$ with valuation at the recorded curve $g$. For moves the field is $\mathbb Q(x,y,s)$ with reduction at $g$ followed by $s=0$. These data concern the 7,599 specified inputs. The universal implication is proved separately in [Plan §3.3](Plan.md#33-why-g-would-suffice-and-why-it-is-a-plausible-exact-target).

## Which equality is checked

For a principal unit $u$, identify $e(1)=0$ and $e(1/u)=-e(u)$. For $c=a+b-1$ write

$$
R(a,b)=e(a)+e(b)-e(c/a)-e(c/b)+e(c/(ab)).
$$

A record in [moves.json.gz](moves.json.gz) gives the chart, curve, basis column, discovery stage, number of source edges before reduction and a list of triples consisting of a rational coefficient and two numerator/denominator pairs. Multiply each $R$ by its coefficient and add. This must give the **entire** corresponding nonempty list in [tails.json.gz](pilot/tails.json.gz). Verification works with reduced fractions up to inversion. It uses no further four-point identities. A denominator that reduces to a multiple of $s$ at the first place is legal. The order of the numerator minus denominator must be strictly higher than that of the denominator in the second residue computation.

[convert.py](convert.py) performs the two kinds of conversion. For 456 solutions on unit lists it recovers the colliding five-words. For the other 56 it takes a projective matching permutation and normalizes two good words to the same three anchors. Change one of the last two points at a time. Alternating deletion of the union six-word expresses the boundary difference by the other four bad faces. To change the penultimate label, swap the last two and negate. The same calculation with a factor of one half applies to an odd stabilizer. Combine these edges with the original residue matching.

When the remaining pair reduces to an anchor, enumerate the normalizations of the five-word and choose two different collisions as in the plan. For a regular pair, choose a representative of its residue orbit and average over **all** transforms taking the first endpoint there, with their signs. This is the signed sixfold average restricted and rescaled on one fiber. Signed boundary zero now means ordinary vertex balance, including the case of a nontrivial stabilizer. Check this balance.

Use the same hub $h=v+s$ for the whole fiber, where $v$ is its first representative. For an edge $x\to y$ use $C(x,y,h)=-C(x,h,y)$ in Plan §3.3. The extra edges to the hub cancel by vertex balance. For each of the three transforms in that identity put $X=f(h)/f(x)$, $Y=f(y)/f(x)$ and $\lambda=(1-Y)/(1-X)$. The ratio $\lambda$ reduces to zero after the first reduction. Both $X,Y$ reduce to 1 after the second. Reordering the labels by the even permutation $(3,2,0,4,1)$ in zero-based one-line notation, or direct substitution, gives

$$
d[\infty,0,1,X,Y]=-R(1/(1-\lambda),1/X).
$$

The two minus signs cancel. This is why the compiler requires just three moves per nonzero regular edge after combining coefficients. Reversed pairs are combined using symmetry in the two arguments of $R$.

[check_moves.py](check_moves.py) reads only the inputs, tails and certificates. It checks both reductions and all rational polynomial rows independently of the search and converter. A wrong sign, deletion, zero denominator and reversed valuation order are rejected. The separate [pilot replay](pilot/replay.sh) rebuilds the input tails and checks the original five-word witnesses.

## Where the old search failed

| Input | Pure moves |
|---|---:|
| 239/431/3 | 0 |
| 248/336/21 | 63 |
| 244/22/6 | 66 |
| 244/207/6 | 57 |

[frontier.py](frontier.py) reconstructs all 56 old separating functionals. In [frontier.json](frontier.json) each row gives the three input indices, old rank, enlarged rank, number of new rows, then the first zero-based move index detected by the old functional extended by zero, its value, and the new monic nonconstant factors in the numerators, denominators and differences of that move. This is the first detected move in certificate order. Earlier moves can already have introduced new rows.

For 248/336/21 the old rank is 23, or 24 with the target adjoined. Move 2 evaluates to $-1/4$. The enlarged rank is 83 both with and without the target, including 136 new rows. All 56 first detected moves use new factors. In each case the **full** augmented rank check and the independent move verification include the temporary rows. Enlarging the row set by itself would give no proof of span.

## Audit

The rank-two comparison uses the alternating quotient of two copies of the augmentation kernel because apartment squares span the symmetric tensors. The oriented simplex modules in sizes at least three are projective over the rational group algebra by the finite stabilizers. This gives degree two at size five. See [Comparison §§2–3](../campaign6/Comparison.md) and [the new field audit](../campaign13/Endpoints.md#4-field-input-and-audit-boundary).

For the forward implication of G one needs only $\partial d=0$, rational-field vanishing and the specialization lemma. A collision with just two good deletion faces makes them cancel with opposite signs in the reduced projective quotient. If no good face exists, every face reduces to zero. This applies at sizes five and six. Lifting a finite cycle uses only finitely many projective identifications defined by triples. Thus the finite-field-of-definition reduction and both specializations in the plan suffice. The rational Bloch-group input for the converse is separate. The algebraic comparisons remain research arguments subject to review.
