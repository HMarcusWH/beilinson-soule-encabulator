# A three-term complex for the elliptic sums

27 December 2026 · Research proof for review · [Small pole window](POLE-WINDOW.md) · [Replay](terminal_differential.py)

Let $C$ be an elliptic curve over an algebraically closed field $k$ of any characteristic, $O$ its origin, $A=k[C-O]$. Use rational coefficients and $m\ge5$. There is a three-term complex on suitable dense opens of square projective arrays
$$
                 T_{m+1}\xrightarrow{D_{m+1}}T_m
                            \xrightarrow{D_m} T_{m-1}.                \tag{1}
$$
In the degree-four application the two differentials have **thirty** and **twenty** signed outputs per generator before collecting. Each individual general middle generator has nonzero outgoing image. Section 6 proves exactness on each general incoming support and on certain overlapping unions.

**Result.** For *any* finite coloured group cycle of degree $m-1$ in rank $m$, the sufficiently large general preparations of [the pole-window test](POLE-WINDOW.md#1-the-test-and-its-quantifiers) give cycles in (1). When the class stabilizes to zero, these preparations give boundaries. In particular vanishing for the elliptic pure primitives in the test over $\overline{\mathbb Q}$ in weight two and degree four is equivalent to their prepared cycles representing zero in the middle homology. We have no proof of that last assertion. Nor do we require the complex to be exact on arbitrary cycles.

## 1. Generators and signs

At size $s$ use [the array space](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set) $X_{s,s}$. A generator consists of a degree-$s$ function $f$ with simple affine zeros and an invertible matrix with no zero entries, one row at each zero. Use the same signed projective identifications as in [the projective test](PROJECTIVE-SYMBOLS.md). Use dense opens as specified below. Given a prescribed open it suffices to have a representative there, and one can first intersect over all column orders. All constructions are in the vector spaces of **finite** chains.

- $T_{m-1}$ uses all such generators modulo all projected deletions at their determinant in size $m-1$. Dependent outputs of any such deletion count as zero.
- $T_m$ uses general generators. Impose only the following subdivision, including its transports by column order and the signed identifications, on a suitable dense open of the displayed data:
$$
         [a,b,U]=[a,b-a,U]+[b-a,b,U].                               \tag{2}
$$
  Here $U$ is the list of remaining columns and the determinant stays fixed. All differences must be units at every point. This is a genuine deletion with the dependent triple discarded.
- $T_{m+1}$ uses general generators with just the signed projective identifications.

For $s=m,m+1$ delete each column with its sign. For each of the $s$ faces use the unique common scaling, up to scalar, that puts all its columns in the evaluation image of $L_{s-1}=H^0(\mathcal O((s-1)O))$. Lift uniquely there. Replace the face by the **negative** of the other faces of the resulting evaluation starting with $f$. Sum. This is $D_s$.

More explicitly, number from zero and let $A_0,\ldots,A_{s-1}$ denote the columns of the matrix $M$. With $\lambda_P=(\eta/df)(P)$ for a fixed invariant differential, let the functions $t_{ji}\in L_{s-1}$ for $i\ne j$ have values
$$
                t_{ji}(P)=\lambda_P^{-1}(M^{-1})_{jP}M_{Pi}.
$$
Their existence, uniqueness, generality and independence from scalings are the [hyperplane computation](SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher). Each output at $t_{ji}$ has first column $f$ then the other $t_{jk}$ in increasing order of $k$ with $i,j$ omitted. Its sign is
$$
                         (-1)^{j+i-\mathbf 1_{i>j}} .
$$
This is the negative of the signed evaluation incidence following deletion of $j$. For any fixed $j$ its list of lifts is a general basis for general input, with $f$ also general. Every output position varies dominantly by [child dominance](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set). These statements also hold for size $m-1=4$ in that proof, which uses only $s\ge3$ in genus one.

## 2. Why subdivision is enough for the local comparison

We need a precise version of [the genus-one reduction](COMPARING-LIFTS.md#4-genus-one-and-the-last-order). In rank $s=m-1$ or $m$, give a general row at degree $s$ its value in the corresponding $T_s$. Use the negative exterior faces of a general descending evaluation at higher degrees. For $s=m$ **do not yet divide by $D_{m+1}$**.

This defines consistent values $V_s$ on general rows and kills every general balanced evaluation of maximum order greater than $s$. For this assertion only evaluations are used in [the two-choice induction](COMPARING-LIFTS.md#3-reduction-independent-of-general-choices). The initial comparison at $s+1$ uses only subdivisions (2). It is important that the subdivisions needed there can be taken in any fixed dense open of the input data.

Indeed at a low determinant of degree $s$ of a general balanced tuple at $s+1$, normalize the leading coefficients of the high functions to one. The ordered low-face array is still general in $X_{s,s}$. To see this, fix the determinant and let $\ell$ be the residue functional cutting out the hyperplane of values of $L_s$. Normalize $\ell$ so it gives the leading coefficient of order $s+1$ on values of $L_{s+1}$. This is possible since evaluation of $L_{s+1}$ is onto and its kernel is the determinant line. For $s$ given general columns $a_i$, the equations
$$
              \ell(u a_i)=\mathbf 1_{\text{slot }i\text{ high}}
$$
have a unique solution with every $u(P)\ne0$. Indeed the coefficient matrix is general invertible up to a fixed diagonal, and the right side is nonzero. The solutions lift in the respective slots. This proves dominance, since imposing the nonempty open of simple disjoint exact orders preserves it. In the induction proving [(4) of the genus-one comparison](COMPARING-LIFTS.md#4-genus-one-and-the-last-order), each new basis is obtained from the old columns by a fixed invertible matrix of constants. Every required subdivision input therefore varies dominantly as well. This permits simultaneous restriction to the prescribed opens.

After quotienting $T_m$ by the image of $D_{m+1}$, the values $V_m$ also kill general deletions above degree $m$. At $m+1$ this is precisely the definition of $D_{m+1}$. Higher up use [simultaneous lifting of the deletion](COMPARING-LIFTS.md#3-reduction-independent-of-general-choices). Here the upper generators can be restricted to any fixed dense open needed at $m+1$. The argument uses only general instances of those deletions.

## 3. The second boundary and the first boundary

**Well-definedness on (2).** Apply signed deletion $\delta_m$ to the difference of the two sides. The terms deleting one of the first two slots cancel. For each omitted entry of $U$, the remaining combination is the same subdivision in size $m-1$ at the original degree $m$. The three bases span the same hyperplane at the original determinant. Use the same scaling to lift them. Thus the lifts of the relevant pair and difference are $v,w,w-v$. The signed exterior faces at these three functions cancel in pairs by proportionality on their respective divisors. At each other lifted determinant the remaining terms are precisely the lower subdivision with the retained $f$ column. They vanish in $T_{m-1}$. Generality for all required choices follows by projecting off one column, using the general hyperplane lifts of §1 and intersecting the finitely many open conditions. This proves that $D_m$ descends to $T_m$.

**Compatibility with higher rows.** For a general size-$m$ array $y$ at any degree $d\ge m$,
$$
                     D_m V_m(y)= V_{m-1}(\delta_m y).                \tag{3}
$$
The values on the right are taken on every face before summing. The formula at $m$ is the definition. For larger $d$ choose a general descending evaluation. Each tuple obtained by omitting one entry is a general balanced evaluation in size $m-1$. Use the [two orders of omission](DETERMINANT-SYMBOLS.md#1-rows-and-moves),
$$
          \delta_m \overline R_m(t)
                   =-\sum_i(-1)^i\overline R_{m-1}(t_{\widehat i}).
$$
By §2 the right side has zero $V_{m-1}$ value. Induction on the general children gives (3). All lifts and omission identities here are taken before dropping rows. The required faces are general by dominance and projection.

**Composition.** For a general size-$(m+1)$ array $z$ at degree $m+1$, the definition says $D_{m+1}z=V_m(\delta_{m+1}z)$. Apply (3) on each general face. Every secondary face is also general, so
$$
                 D_m D_{m+1}z
                      =V_{m-1}(\delta_m\delta_{m+1}z)=0 .
$$
In particular this identity holds in the lower space **without** quotienting by the image of $D_m$.

The open conditions can be chosen in this order. Start with the unrestricted lower quotient. Restrict size-$m$ generators for their outgoing map and subdivisions for its well-definedness. Form $V_m$ through degree $m+1$ using only evaluations and prove (3) there. Restrict the top generators for the composition. At every further finite degree impose the finitely many good choices by the dominance and fibre arguments in [COMPARING-LIFTS](COMPARING-LIFTS.md). This requires no intersection of infinitely many dense opens on a fixed parameter space.

## 4. Every prepared group input is a cycle

Here use sufficiently large twists and general preparations, with the opens just specified. Let $z$ be the original signed determinant sum of a finite coloured group cycle, before adjoining any columns. Its single deletions are general by [the projection lemma](SIMULTANEOUS-DESCENT.md#2-forgetting-one-column-of-a-group-simplex). We claim
$$
                           V_{m-1}(\delta_m z)=0.                     \tag{4}
$$
Mark each ordinary vertex in turn and project its link to the quotient by its chosen vector. The link is a cycle after transport to that vertex, since the free coloured model has trivial vertex stabilizers. Cone it with an extra general vector lifted from the marked bundle, as in [the link comparison](POLE-WINDOW.md#5-applying-the-comparison-to-a-genuine-group-boundary). This time we work in rank $m$ on the original cycle. There is no assumption of a bounding chain in rank $m+1$. The evaluation functions in each projected cone are the maximal minors in rank $m$ with just the marked minor omitted. By [maximal-minor dominance](POLE-WINDOW.md#3-all-but-one-maximal-minor-vary-freely) they give general balanced evaluations of size $m-1$. These have value zero by §2. Summing the links with their vertex signs proves (4).

Adjoin general columns as in [the terminal preparation](POLE-WINDOW.md#1-the-test-and-its-quantifiers). The resulting replacement $z'$ consists of general rows, with $\delta_m z'=\delta_m z$ before rank projection, by two deletions. In particular all surviving terms used on both sides are in the domain of $V_{m-1}$. Its terminal value $T=V_m(z')$ therefore satisfies
$$
                         D_m T=0
$$
by (3) and (4). This proves the cycle assertion for arbitrary group inputs.

If the stable class is zero, the [group-boundary proof](POLE-WINDOW.md#5-applying-the-comparison-to-a-genuine-group-boundary) gives $T=0$ in $T_m/\operatorname{im}D_{m+1}$. Indeed §2 supplies the comparison used there. The extension to one higher pole in that proof uses only balanced evaluations, induction and the signed identity. The special deletions with general faces use general deletions at high orders. Both arguments therefore still apply. Conversely a terminal expression by these boundaries and subdivisions is a genuine solution in the projected presentation. For the pure first-failure inputs this suffices by [detection](PROJECTIVE-SYMBOLS.md#3-restoring-deletions-and-checking-both-directions). This proves the asserted equivalence in the elliptic application using the vanishing of the constants there.

## 5. Why filling rows separately cannot work here

By [the sharp family proof](SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher) with lower size $m-1$, the $m(m-1)$ outgoing terms of a general generator have distinct determinants and each is detected at that determinant by a [flag functional](SIMULTANEOUS-DESCENT.md#5-a-lower-bound-in-genus-one). These functionals kill all deletions in the lower space. Thus $D_m$ of a single general generator is nonzero. In fact no nonzero combination of generators with mutually disjoint sets of outgoing determinants can be a cycle.

This obstruction applies to the complex (1), including its indicated open conditions. It is not a counterexample to vanishing. Group inputs pass precisely this necessary cycle check by §4. The open question is whether the specific primitive cycles in the kernel are generated by the incoming boundaries. It is insufficient to exhibit a boundary whose support meets each individual generator.

## 6. Exactness on every general incoming support

**Theorem.** For a general incoming generator of size $m+1$ the kernel on the free coefficient space of its $m(m+1)$ middle terms is exactly one line, generated by its signed output vector. Here the outgoing map takes values modulo **all** lower deletions as in §1. The conclusion persists on the image of this coordinate space in $T_m$, in the sense that all cycles there are boundaries.

Write $h$ for the top determinant and $M$ for the matrix. Let $t_{ji}$ be the size-$m$ lifts of §1, and write $c(v)$ for the leading coefficient at order $m$. In what follows proportional functions count as the same determinant. Define $[u,v]_0=c(u)v-c(v)u$. Middle terms have labels $(j,i)$, $j\ne i$, with determinant $t_{ji}$. They are distinct by [the sharp family argument](SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher).

Apply $D_m$ to the term at $s=t_{ji}$ with columns $h,(t_{jl})_{l\ne i,j}$. If omitting $h$, lift the remaining columns by $[s,t_{jl}]_0$. If omitting $t_{jk}$ instead, lift $h$ by $[s,t_{ki}]_0$ and lift each remaining $t_{jl}$ by $(t_{jl}t_{ki}-t_{ji}t_{kl})/h$. These last numerators vanish on $D_h$ by the entry formula. The common scaling on $D_s$ in this second case is $t_{ki}/h$ up to column constants. It is a unit. All lifts have order at most $m-1$, hence are the unique lifts up to the allowed constants. All needed open conditions hold together since each middle position is dominant. In particular every outgoing row is detected by its first two flag layers as in §5.

This gives the following three possibilities for an outgoing determinant. In each row $R,S$ are disjoint sets of indices. An order within a two-element set affects at most a sign.

| Kind | $R$ | $S$ | Function |
|---|---|---|---|
| A | $\{j\}$ | $\{i,l\}$ | $[t_{ji},t_{jl}]_0$ |
| B | $\{j,k\}$ | $\{i\}$ | $[t_{ji},t_{ki}]_0$ |
| C | $\{j,k\}$ | $\{i,l\}$ | $(t_{jl}t_{ki}-t_{ji}t_{kl})/h$ |

**Separation.** A or B is generically distinct from any other entry of the table with different $(R,S)$. We give the details because an extra term at the same determinant could invalidate a two-term test.

At fixed $h$ let $u_j$ be row $j$ of $M^{-1}$ divided entrywise by $\lambda$. At $D_h$, $t_{ji}$ is the pointwise product $u_j M_i$. Evaluation on $L_m$ is injective. For a fixed $j$, the $t_{ji}$ form a basis as $i$ varies. The analogous statement holds for fixed $i$ by exchanging rows and columns via $M\mapsto\operatorname{diag}(\lambda)^{-1}M^{-t}$, which transposes the $t$ array. All leading coefficients are generally nonzero.

For four distinct labels $j,k,i,l$ the four functions with rows $j,k$ and columns $i,l$ are generally independent. To see the required open rank, specialize using two disjoint triples of points, possible since $m+1\ge6$. Choose $M_i,M_l$ independent on each triple with all two-point minors nonzero there. Take ordinary dual rows of indices $j,k$ supported on the respective triples annihilating both columns. Their entries on their own triples are nonzero. These independent rows and columns extend to a matrix and its dual. Indeed complete the columns in the common kernel and then lift the two coordinate vectors of the quotient by that kernel. The four products are independent on the two triples. This specialization is only a rank test, so zeros in the specialized matrix or its inverse cause no restriction.

Now fix A or B with sets $(R,S)$, and compare with $(R',S')$.

- If $i\in S\setminus S'$, add a variable multiple of column $v$ to column $i$, with $v$ outside $R\cup S\cup R'$. Such a $v$ exists since the union has at most five indices. Only dual row $v$ changes. The other entry is fixed. For kind A the change adds a multiple of the bracket with $v$ replacing $i$. It is independent of the original bracket by the fixed-row basis and the nonzero leading coefficient of the column not replaced. For kind B the quadratic coefficient is the bracket for column $v$ instead of $i$. It is independent of the original bracket by the four-function calculation. Thus the original entry varies projectively.
- If $R\setminus R'$ is nonempty, use the same argument after transposition. Transposition exchanges A with B and preserves kind C up to sign.
- The remaining different case has $R\subseteq R'$, $S\subseteq S'$ and the other entry of kind C. For kind A, say $R=\{j\}$ and $R'=\{j,k\}$, mix dual row $k$ into dual row $j$. This keeps the columns in $S=S'$ fixed. The two-row determinant in C is unchanged, whereas the quadratic coefficient in A is the bracket with row $k$ instead of row $j$, independent by the same four-function calculation. Kind B follows by transposition.

A projective equality on a dense open would persist under the indicated changes with a general parameter, contradicting the variation. Intersect the finitely many resulting opens. No separation between two entries of kind C is needed.

**Coefficient test.** At an A determinant the only contributions are from $(j,i),(j,l)$. At a B determinant they are from $(j,i),(k,i)$. Orient each middle term by its incoming sign. Apply a flag functional detecting the first of a pair. It gives the opposite value on the second because the full incoming sum is a cycle by §3. Hence the two coefficients of any cycle are equal. The graph on off-diagonal ordered pairs obtained by keeping either coordinate fixed is connected. For example to change both coordinates one can use an intermediate second coordinate avoiding both first coordinates. Thus all coefficients agree, and §3 proves sufficiency. This proves the theorem.

**Overlapping supports.** The same proof gives a terminating sufficient test on a finite union of such supports. At any stage select a support with nonempty set $U$ of middle generators belonging only to it among the remaining supports. Retain the A and B edges between members of $U$ for which no generator of the other remaining supports contributes at that determinant. If this graph on $U$ is connected, subtract the common coefficient times the selected incoming vector, in its orientations. This removes $U$ and introduces no generator outside the remaining union. The remainder is still a cycle. If such removals exhaust the union, every cycle represented on it is a boundary. This includes unions with mutually disjoint sets of outgoing determinants. It is open here whether arbitrary prepared primitive cycles admit such a cover or some other expression by incoming vectors.

For [a common pool of columns](COLUMN-POOL.md), the simplex construction also treats overlaps with no private terms.

## 7. Exact replay on thirty terms

Run

~~~sh
python3 -IB roadmap/terminal_differential.py --engine ../Riemann-Encabulator-2
~~~

Take the [integer elliptic example](SIMULTANEOUS-DESCENT.md#exact-example), with $h=(x+2)(x-2)(x-4)$ and the same matrix. Denote the thirty order-five lifts by $t_{ji}$ as in §1. Orient each five-point term by its incoming sign. We check the entire composition over $\overline{\mathbb Q}$ and prove uniqueness of the cycle coefficients on this support. This computation uses the displayed differential rules wherever the individual lists are admissible. It does not require membership of a fixed example in every possible further shrinking of a dense open.

**Second lifts.** At $s=t_{ji}$ the columns are $h$ and the remaining $t_{jl}$. Let $c(v)$ denote the order-five coefficient in the basis ending in $xy$. Write $[s,v]_0=c(s)v-c(v)s$. When omitting $h$, lift the remaining columns by $[s,t_{jl}]_0$. When omitting $t_{jk}$ instead, lift $h$ by $[s,t_{ki}]_0$ and lift each remaining $t_{jl}$ by
$$
                         \frac{t_{jl}t_{ki}-s t_{kl}}{h}.
$$
These are functions of order at most four. The numerator is zero on $D_h$ by the entry formula of §1, and division is checked in the integer coordinate ring. On $D_s$ the common scaling in the second case is $t_{ki}/h$, up to independent constants. It is a unit by the pairwise disjointness already checked. The script clears constant factors throughout. It verifies all degree-four zero algebras and flag tests by good reduction modulo $1000003$. Matches of projective arrays are checked **over the rationals** by cross multiplication and polynomial division in the degree-four algebra. Nonzero modular minors and unit determinants certify the nonvanishings used over characteristic zero.

| Group of outputs | Determinants | Signed terms | Subdivisions |
|---|---:|---:|---:|
| Equal arrays with opposite signs | 120 | 240 | 0 |
| Two subdivisions with a common intermediate array | 90 | 360 | 180 |
| Total | 210 | 600 | 180 |

In a four-term group the script combines each signed pair by (2), and checks that the two resulting arrays agree with opposite signs. Thus the incoming vector is in the actual kernel. The local RE2 check for the two subdivisions retains the common intermediate as an exterior row.

**Uniqueness.** At each of the 120 two-term determinants take the flag functional of §5, using the matching ordered array. It evaluates to one on that array. Since the determinants are distinct, the other 28 input generators have no contribution there. In the chosen orientations each of these tests is a difference of two coefficients up to overall sign. The resulting rational matrix on thirty columns has rank 29. RE2 checks that its one-dimensional kernel is covered by the incoming vector and rejects a single sign reversal. Therefore on the free span of those thirty inputs the kernel of the actual outgoing test modulo lower deletions is **exactly** the line generated by the incoming relation. This uses all 600 outputs for sufficiency and the 120 functionals for necessity. It gives no independence assertion between the supports of different incoming relations.

### Two supports sharing five generators

The same command repeats the calculation after changing the top left entry of the input matrix from 18 to 2. Only column zero changes. Its dual row stays proportional to the original dual row, so the five generators labelled $(0,i)$ coincide in order and orientation. The script compares the actual normalized functions and verifies that the other fifty determinants in the union are distinct. It checks all 600 outputs of the second vector as well. The two sets of 210 lower determinants have 60 in common.

Keep the second vector's two-term determinants missing from the first support. There are 90 such tests on its 25 private coordinates. Their rank is 24. Thus in any cycle all 25 coefficients agree in the incoming orientations. Subtract this multiple of the second incoming vector, taking the coefficient at $(1,0)$ in its private part. The residual is supported on the first thirty terms, where the 120 tests apply. Composing these with the subtraction and adjoining the 90 tests gives a matrix of rank 53 on the 55 coordinates. Both incoming vectors are in the actual kernel by the two full calculations. RE2 verifies coverage of the two-dimensional test kernel and loss of coverage on removing either vector. Thus every cycle on this particular overlapping union fills by those two relations. General intersections need not supply the same private tests.
