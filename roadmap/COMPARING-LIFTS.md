# Comparing all the faces of a pole reduction

27 December 2026 · Research proof for review · [Group targets](SIMULTANEOUS-DESCENT.md) · [Plücker replay](plucker_reduction.py)

Keep the notation and hypotheses of [single-degree descent](SIMULTANEOUS-DESCENT.md). Work with the rank-$m$ projective symbols and discard deficient rows everywhere, using [the rank comparison](PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations). Put
$$
                      a=mg,\qquad B=(m+1)g .
$$
Call an evaluation of maximum order $d$ **balanced** if all entries have orders $d$ or $d-1$. Order refers to the pole of a function at $O$. A deletion is at one fixed determinant. Here “general” means on a nonempty Zariski open of the given parameter space over $k$, separately at each order and for each pattern of orders. For a finite certificate each of its moves must belong to the stated good loci. The moves need not vary independently.

**Theorem.** There is a consistent reduction of general rows in degrees $d>B$ to the quotient of rows through $B$ by **all** moves through $B$. General descending choices give the same answer there. Every general balanced evaluation above $B$ and every general deletion above $B$ reduces to zero.

**Genus one.** One can take as output just degree-$m$ arrays modulo their deletions and the [sharp relations](SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher) at $m+1$. The same conclusions hold for every $d>m$ in this formulation. Hence a sum at degree $m$ with a filling by general balanced evaluations and general deletions above $m$, plus arbitrary moves through $m$, already fills by the two indicated families. Every exterior row of the original filling is included in this argument.

These statements are about a class of **relations**. [The projection lemma](SIMULTANEOUS-DESCENT.md#2-forgetting-one-column-of-a-group-simplex) applies to all group **targets**. It does not show that an arbitrary filling has general balanced moves. The existence of a filling for every resulting target remains open.

[The small pole window](POLE-WINDOW.md) treats the application to group inputs by choosing new representatives of genuine stabilized boundaries, with a separate argument for one higher pole. It does not assert a conversion of arbitrary array fillings.

## 1. A common comparison for two lifts

Write $L_d=L(dO)$. For now take $d\ge a+2$, $e=d-1$. First choose a general $f$ of degree $d$ and two lists $v_i,w_i\in L_e$ for $1\le i\le m$ inducing the **same** projective row at $f$, so $w_i(P)=u(P)v_i(P)$ for $P\in D_f$. Use nonzero values and common scalars $u(P)\ne0$. At a general parent both lists are independent choices in the same vector space of lifts, of dimension $d-a$ by [the annihilator equations](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set). This incidence over the full equation-rank locus is irreducible. Indeed after normalizing the first array column the lifts form an open in a vector bundle, and each lift is unique for fixed scaled values since $L_e$ evaluates injectively at $D_f$. One can equivalently start with general $(f,v)$ and vary $w$ in its fibre. A full-rank stack with a torus solution stays full rank on deleting any one point, by solving for that column of the stack.

Put
$$
                    b_{ij}=(v_iw_j-v_jw_i)/f .
$$
These are in $L_{e-1}$, since the numerator vanishes on the simple divisor. Set $b_{ji}=-b_{ij}$.

**Lemma.** For each $l$, the list
$$
                 (v_l,w_l,(b_{lj})_{j\ne l})                         \tag{1}
$$
varies dominantly in $L_e^2\times L_{e-1}^{m-1}$.

**Proof.** Write $v=v_l$, $z=w_l$ and prescribe a general tuple $(v,z,(s_j)_{j\ne l})$ in that product. At $D_v$ seek $p=f/z$ in values. Require that $zp$ lift in $L_{e+1}$ and $-s_jp$ in $L_e$ for all $j\ne l$. In fact the **stronger** stack using $L_e$ for every slot has rank $mg$. To see this, take
$$
 W=\operatorname{im}(L_e\to k^{D_v})
   =\operatorname{im}(L_{e-1}\to k^{D_v})
   =\left\{c:\sum_{P\in D_v} c(P)\,\frac{\eta}{dv}(P)=0
                   \text{ for all }\eta\in H^0(\omega)\right\}.
$$
The equality follows from the same annihilator calculation. Therefore $z,s_j$ supply $m$ general vectors in $W$. Every set of $g$ points of a general $D_v$ gives independent differential evaluations. Take $m$ disjoint blocks of $g$ points and one further point, possible since $e\ge mg+1$. In each slot specialize to the vector in $W$ supported on its block plus this same extra point, unique up to scalar and nonzero throughout that support. Restriction to the blocks shows rank $mg$, proving the open assertion.

The required weaker stack drops one independent equation, since for $zp$ one now uses $H^0(\omega(-O))$ in place of $H^0(\omega)$. Choose $p$ outside the stronger kernel and with no zero entries. The latter is possible because the vector of ones solves even the stronger system. A lift $f$ of $zp$ has exact order $e+1$. Vary it by a scalar multiple of $v$ to obtain simple zeros avoiding those of $z$. The quotient $f/v$ is separable, having simple poles at the zeros of $v$. This works in all characteristics.

For $j\ne l$ choose $v_j$ with values $-s_jp$ on $D_v$ and put
$$
                         w_j=(f s_j+v_j z)/v\in L_e.
$$
One may add constants times $v$ to $v_j$, adding the same multiples of $z$ to $w_j$. Thus all entries can be taken nonzero at $D_f$. To check membership in the main incidence we must check rank back at $D_f$. A dependence there would give
$$
             \sum_i v_i\eta_i=f\eta',\qquad
             \eta_i\in H^0(\omega),\quad\eta'\in H^0(\omega(-O)),
$$
by regularity off $O$ and the one-order difference at $O$. On $D_v$ this gives $\sum_{j\ne l}s_j\eta_j+z\eta'=0$. The full stack just proved independent forces all the indicated differentials to vanish. Then $\eta_l=0$ too. This proves dominance. In particular we may impose the required open conditions on *every* list (1) at once. ∎

## 2. The signed identity and mixed orders

Take $p_0=f$ and $p_i=v_i+c_i f$. The coefficients $c_i$ are independent general nonzero constants for the other high entries of a chosen pattern and zero for the low ones. This describes a general balanced tuple with its first entry high, by subtraction of the leading term. Set
$$
     b'_{0i}=w_i,\qquad
     b'_{ij}=\frac{p_iw_j-p_jw_i}{f}=b_{ij}+c_i w_j-c_jw_i
         \quad(i,j>0)
$$
and extend by antisymmetry. For each $i$ let $S_i$ be the evaluation on $(p_i,(b'_{ij})_{j\ne i})$ in increasing order of $j$ after the first slot.

- If $i=0$ this is a general single-high evaluation with the same first face as $\overline R_m(p)$.
- At a low $i>0$ the tuple of $S_i$ is general balanced of maximum $e$. Indeed it has $v_i,-w_i$ and $b_{ij}-c_j w_i$ for the remaining positive indices. Apply (1). Adding a free leading multiple of $w_i$ promotes an order-$e-1$ entry to a general order-$e$ one.
- At another high $i$ the tuple of $S_i$ is again general single-high of maximum $d$. To verify this, choose $p_i$ in place of $p_0$ as the initial high entry. For general $p$ its row there is general by subtraction of leading multiples and parent dominance. The possible second lists at either high entry form isomorphic vector spaces. The change sends $(w_j)_{j>0}$ to $(b'_{ij})_{j\ne i}$, with entries in $L_e$. On $D_{p_i}$ these are proportional to $(p_j)_{j\ne i}$ with multiplier $-w_i/f$. The inverse is the same change back, using
$$
                    p_i b'_{jk}-p_j b'_{ik}+p_k b'_{ij}=0.             \tag{2}
$$
  This is valid for zero components too before restricting to the open of good lists. Thus the new list is general in its fibre and the assertion follows.

All tuples can consequently be taken admissible at once. In the projective row space,
$$
                     \overline R_m(p)=\sum_{i=0}^m(-1)^i S_i.          \tag{3}
$$
Indeed the first face in each $S_i$ has precisely the desired row by (2). For $i<j$ the slots of $b'_{ij}$ and $b'_{ji}$ have signed coefficients $(-1)^{i+j}$ and $(-1)^{i+j+1}$. On their common divisor the two remaining arrays differ by a common scalar at each point, by (2). Thus every exterior row cancels. Equation (3) also holds after the rank projection. No matching of particular roots across different divisors is needed.

## 3. Reduction independent of general choices

Start with the quotient through $B$ of the theorem, and send every row of degree at most $B$ to its class there. Proceed upwards by degree $d>B$. We construct a value $\rho_d$ on general rows, compatible with the row identifications. It will annihilate balanced evaluations and deletions at that degree after all faces are assigned their values. The induction only needs finitely many dense opens at each step.

**Two choices.** For a general parent row choose a general list in $L_{d-1}$ inducing it and assign the negative of the sum of its signed exterior face values. These are defined by child dominance. Compare two choices by §2 with **all** $c_i=0$. In (3) their evaluations are the left side and $S_0$. Every other $S_i$ is general balanced through $d-1$, hence has value zero by induction or by the initial quotient. The first faces agree and the proposed two values coincide.

Here are the open-set details of this definition. In the incidence of §1 the pairwise comparison holds on a dense open by the dominance statements and induction. Over a dense open of parents this gives a nonempty open of pairs in each fibre, by openness of the vector bundle projection with its open restrictions. Within a fibre, restrict the first choices to the open projection of those pairs. Any two such first choices can be compared with the same third choice, since their partner opens intersect in the irreducible fibre. The value is therefore constant on an open of choices. It is intrinsic since any two such opens intersect. This gives agreement for general single-high evaluations. Column scalings and permutations transport general lifts and their signed outputs by the same rules, as does a change of the representative of the determinant. At the bottom the identifications already hold. At each step transport the open by those changes and compare on intersections by the same argument. Thus one can use the union of the transported opens, with signs. One may require full column rank throughout the upper row opens.

**Balanced evaluations.** For arbitrary patterns with maximum $d$, every high $S_i$ in (3) is a general single-high evaluation, now of value zero. Every other $S_i$ is killed at the preceding stage. This proves the assertion for a general balanced tuple. In particular every face used here lies in the domain of the reduction. For a low determinant this follows by its occurrence as the first face of its lower $S_i$. For a high one it follows from the single-high construction. Equivalently, on the low side with $e=d-1$ one may count the lift equations directly. Each high slot imposes $g-1$ conditions and each low slot $g$, at most $mg-1$ in all.

**Deletions.** At a general determinant of degree $d>B$ with $m+1$ general columns, lift all of them simultaneously to order $d-1$. This uses [the face dominance proof](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set) in size $m+1$, since $d>(m+1)g$. Choose the tuple generally, so every subtuple omitting one lifted column is a general single-high evaluation in size $m$. In their alternating sum the faces at the parent give the prescribed deletion. Grouping by any other determinant gives, up to sign, a deletion at degree $d-1$. These are general by child dominance in size $m+1$. Thus the parent deletion has value zero. This argument uses the full signed sums before projection. It does not define a deletion operator *on* a quotient by deficient rows.

This proves the induction. Every general row value is realized by a finite sequence of actual moves. In a finite relation use the same value at repeated rows. Linearity and (3) then remove the upper orders from any filling satisfying the hypotheses. When an effective search is desired on the promised inputs one may enumerate finite solutions through $B$. The proof bounds poles for those solutions, not their number of terms.

## 4. Genus one and the last order

Take the degree-$m$ quotient in the theorem, with the [sharp relations](SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher) for general $h,C$. At degree $m+1$ a general array has a unique common scaling into the image of $L_m$ up to scalar, since the image is a hyperplane and the array spans a hyperplane with full-support annihilator. The functions lifting those scaled columns are unique. Define its value by the negatives of the signed low faces. This respects identifications. It kills general deletions at $m+1$ precisely by the sharp relations.

It remains to check balanced evaluations of maximum $m+1$. Make each high function monic in its leading term by column scaling and write the high functions $p_i$ first. At a high face $i$, the lower lifts of the other high entries are $p_j-p_i$, while the low entries stay unchanged. These lifts agree with the given entries on $D_{p_i}$. They are general since one can choose $p_i$ and its lower differences independently, with the other leading terms fixed. We can impose simple disjoint zeros in every list at once. For two high indices the two occurrences of the determinant $p_j-p_i$ agree up to scalar and with opposite boundary signs. Indeed the high functions agree there. This is the same pair cancellation as in (3).

At a low determinant let $a_1,\ldots,a_s$ be the values of the high functions in their order, and $U$ the other low columns. The equality needed there, including the signs from moving the retained high column back to its original position, is
$$
 [a_1,\ldots,a_s,U]=
 \sum_{i=1}^{s}[a_1-a_i,\ldots,a_{i-1}-a_i,a_i,
                    a_{i+1}-a_i,\ldots,a_s-a_i,U].                 \tag{4}
$$
This holds modulo deletions and deficient rows. For two columns $a,b$ insert $b-a$ between them and delete. The additional terms contain the dependent triple and vanish. Thus
$$
                  [a,b,U]=[a,b-a,U]+[b-a,b,U].
$$
For $s>2$ apply this to the first two columns, and then induct on the remaining $s-1$ high columns, treating the difference as low. For a pivot $i>2$, the two terms combine by the same two-column identity since $(a_2-a_i)-(a_1-a_i)=a_2-a_1$. The other two pivots already have the required form. This proves (4). All entries and differences used are nonzero pointwise on the relevant general locus, and signs are rational even when $k$ has characteristic two.

To check the orientation explicitly, in the evaluation at a high $i$ and a low $j$ numbered from zero with $i<j$, the coefficient of the low face in the signed high expansion before solving for the high row is $(-1)^{i+j}$. Returning its first column to position $i$ contributes $(-1)^i$. The resulting sign is precisely the original low incidence $(-1)^j$. After solving it cancels by (4). This finishes the base at $m+1$. Apply §§1–3 from $m+2$ on.

In particular, for elliptic targets in degree four it suffices to find a sum of the thirty-row relations and five-point deletions. The theorem proves that these relations capture every filling of the general balanced kind. We have no proof that every primitive target admits such a filling or that an arbitrary filling can be converted to this kind.

## 5. Exact elliptic replays

Run

~~~sh
python3 -IB roadmap/plucker_reduction.py --engine ../Riemann-Encabulator-2
~~~

On $y^2=x^3+17$ use seven two-entry rows of functions, indexed $0,\ldots,6$, from the [integer input](plucker_reduction.py). Their pairwise determinants are the entries of a skew matrix $t$. Use row zero of this matrix for the six original functions and take the other six rows for the lists in (3), omitting the diagonal. In the second test add row one of the two-entry input to row two and twice row one to row three before forming determinants.

| Case | Degree five | Degree six | Degree seven | Rows outside the six prescribed |
|---|---:|---:|---:|---:|
| Two different lifts at one high entry | 10 | 10 | 1 | 15 |
| Three high entries | 3 | 15 | 3 | 15 |

The script verifies the four-index Plücker identities over the integers in the coordinate ring. Thus the two arrays at every omitted pair agree by pointwise scaling. It checks all pole orders on both sides of reduction modulo 1021, the simple disjoint zero divisors, rank five, and the [first two flag layers](SIMULTANEOUS-DESCENT.md#5-a-lower-bound-in-genus-one) to exclude negative stabilizers. The same layer argument works at more than five points by completing the flag above the initial spans and using its first two layers just for the stabilizer test. The good-reduction checks certify nonvanishings in characteristic zero as in [the pole-six example](SIMULTANEOUS-DESCENT.md#exact-example).

For both tests the rational column equation holds on all 21 rows. RE2 checks that the intersection with the six prescribed coordinates has dimension one, falling to zero when any of the six moves is removed. Reversing one exterior incidence loses the prescribed vector by exact rank. These are checks of (3) and its signs. The open-set and induction arguments are written proofs.
