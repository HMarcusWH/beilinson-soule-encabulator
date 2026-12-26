# Four directions with prescribed grades at the middle square

26 December 2026 · Research proof for review · [Link geometry](PAIR-LINK.md#1-divisors-with-a-condition-at-u) · [Six directions](FRESH-LABELS.md#1-statement) · [Good prisms](PAIR-LINK.md#3-quartics-at-the-fixed-pair)

Use an elliptic curve over $k=\overline{\mathbb Q}$ and the centered modulus $U=[y]+[-y]$ with $y\ne0$, possibly double. Use the generalized Jacobian $G$ of [PAIR-LINK §1](PAIR-LINK.md#1-divisors-with-a-condition-at-u), with ordinary sum $s:G\to E(k)$ and classes $e_x=[x]-[0]$ for $x$ off $U$. In $G\times\mathbb Z/2$ put $h_x=(e_x,1)$. In particular $h_{-x}=-h_x$.

## 1. Statement

Take a [good square](PAIR-LINK.md#2-the-graph-and-the-good-cubes) with even vertices $v=e(V)$ and $w=e(W)$, based at $v$. Here $v,w$ denote elements of $G$. Write $\nu=s(v),\ \omega=s(w)$. The three points $0,\nu,\omega$ are distinct. Fix a finite-dimensional rational subspace
$$
                 B\subset E(k)\otimes_{\mathbb Z}\mathbb Q
$$
containing the old point labels, including $\nu,\omega$. Allow any rational linear grading on $B$ with values in a rational vector space.

**Four-direction lemma.** Suppose $w\ne-v$ in $G$. One can translate the square successively by $h_a,h_b,h_c,h_d$ so that
$$
             v+e_a+e_b=z,\qquad z+e_c+e_d=-w .
$$
The final oriented square is the inversion of the starting square. Write $r=s(z)$. The two even vertices of the middle square are represented by pairs
$$
          e(Z)=z,\qquad e(Z')=z+w-v .
$$
One can prescribe grades on $a,b,c,d$ and on **both entries of each of $Z,Z'$** subject only to the ordinary sum equations
$$
 \begin{aligned}
   a+b&=r-\nu, & c+d&=-r-\omega,\\
   s(Z)&=r, & s(Z')&=r+\omega-\nu .
 \end{aligned}                                                    \tag{1}
$$
These are equations of points and hence of grades. The grade of $r$ may itself be prescribed. We choose the actual intermediate vertex, including its ordinary sum, in making the construction.

All four new axes are distinct up to sign and avoid the old axes up to sign. Every subset of the four translations takes the original four vertices to good vertices. For nonempty proper subsets the new even vertices can avoid any fixed finite list of translation classes of pairs. For each ordered choice of two of the four new directions one can impose finitely many nonempty Zariski open conditions in $E^2$, even for two directions from different steps of (1).

**Exception.** Translation by $(-v-w,0)$ gives the inverted square because reversing both inverted axes preserves orientation and shifts its base to $-w$, by [FRESH-LABELS §4](FRESH-LABELS.md#4-translating-a-link-square-to-its-inversion). If $w=-v$, this is the original square and it vanishes in the odd quotient. In that case the independence assertion would fail. For $r\ne\nu$ the unordered pairs $\{a,b\}$ and $\{-c,-d\}$ would have to coincide by uniqueness of the pair of class $z-v$. For $r=\nu$ one would have $a=-b$.

## 2. Four degree-two covers

Put $G_p=s^{-1}(p)$. For $p\ne0$, [restriction at $U$](PAIR-LINK.md#1-divisors-with-a-condition-at-u) identifies this fibre with the open subset of the ordinary degree-two system of sum $p$ consisting of pairs disjoint from $U$. Its completion is a projective line, with degree-two map
$$
                E\longrightarrow\overline G_p,\qquad
                x\longmapsto [x]+[p-x].
$$
Its involution is $x\mapsto p-x$. The preimage of the excluded set is the union of the support of $U$ and its image under this involution. This description uses supports also for double $U$.

Translation in $G$ between two such fibres extends to an isomorphism of their projective lines. Indeed restriction of degree-two sections to $U$ is an isomorphism of two-dimensional spaces. In a trivialization, the open part is the units of $\mathcal O_U$ modulo scalar. Translation by a fixed divisor class tensors the line bundles and multiplies restrictions by a fixed unit in the chosen frames. Equivalently compare divisors by a rational function off $U$ realizing their ordinary linear equivalence. Its restriction changes the frames by such a unit. This works also for the length-two local ring.

Vary $z$ in $G_r$. The four pairs to order have the following classes.

| Pair | Class | Ordinary sum |
|---|---|---|
| $Z$ | $z$ | $r$ |
| $Z'$ | $z+w-v$ | $r+\omega-\nu$ |
| $[a]+[b]$ | $z-v$ | $r-\nu$ |
| $[-c]+[-d]$ | $z+w$ | $r+\omega$ |

Avoid the finitely many $r$ making a sum $0$ or $\pm 2y$. By translation these four maps are quadratic covers of the same line $\overline G_r$.

**Distinctness.** For all but finitely many $r$ the four geometric quadratic extensions of its function field are pairwise distinct.

Indeed suppose two are equal. Write $p=r+p_0$ and $q=r+q_0$ for their sums. There is an isomorphism of the two copies of $E$ over the line, since a birational map of smooth projective curves is an isomorphism. It has form $x\mapsto ux+t$, where $u$ is a group automorphism fixing the origin, from a finite group. Conjugating the two involutions gives
$$
                            up+2t=q .                              \tag{2}
$$
The isomorphism carries the preimages of the omitted sets to each other. After composing with the target deck involution if necessary, it sends $y$ into the support of $U$. Thus $t$ lies in a fixed finite set independent of $r$. If $u\ne1$, (2) allows only finitely many $r$, since $u-1$ is a nonzero endomorphism. For $u=1$, outside a further finite set the entire support of $U$ must be sent into itself. Indeed the images of its points are fixed for fixed $t$, and membership in $q-\operatorname{supp}U$ excludes only finitely many more values of $r$.

It follows that translation by $t$ preserves $U$, so $2t=0$ and $p=q$. If $t\ne0$ it must exchange the two distinct points of $U$. But this acts by inversion on the differences of two classes in $G_p$. Such a difference belongs to $\ker s$, represented by the ratio of the two values at $U$ of a function giving the principal divisor difference. Exchanging the points inverts this ratio. These ratios range over $k^\times$ by the restriction isomorphism. Translation in $G$ leaves all such differences fixed, a contradiction. For double $U$ a nonzero $t$ cannot preserve its support at all.

Thus $t=0$ and the two maps from $G_r$ to $G_p$ must agree. Their translating elements in the table would be equal. The only possible equality between two ordinary offsets is $-\nu=\omega$, and even then $-v=w$ would be necessary. The latter was excluded. This proves distinctness. It does not require the four quadratic characters to be linearly independent over $\mathbb F_2$.

## 3. Open conditions on the new axes

First exclude finitely many additional values of $r$. For each remaining $r$ we will need to remove only finitely many $z$ of the line to satisfy all the open conditions. For $(a,b)$ or $(c,d)$ this follows from the addition map $E^2\to E$. A proper closed subset has dimension at most one. All but finitely many fibres meet it in a finite set. Each ordered pair in such a fibre determines $z$.

Here are details for a mixed pair, say $(a,c)$. For fixed $r$ the orderings of the last two pairs in the table give an irreducible curve over the open line with the branch points removed. Indeed two distinct quadratic extensions have compositum of degree four. In particular $a+c$ is nonconstant on this curve. The deck transformation interchanging $a,b$ and fixing $c$ would otherwise force $a=b$. Thus we can remove finitely many $z$ to assume
$$
                           -\nu-\omega-a-c\ne0 .
$$
Now allow $r$ to vary. On this locus the pair $(a,c)$ determines the unordered remaining pair, since $e_b+e_d=-v-w-e_a-e_c$ has nonzero ordinary sum. There are at most two ordered choices, and $r=\nu+a+b$ is then determined. The locus of quadruples off $U$ satisfying the total class equation is constructible, for instance by the [divisor restriction test](FRESH-LABELS.md#2-a-linear-system-and-the-avoidance-conditions) including its derivative test for a double point. Thus the quadruples above a forbidden closed subset of the mixed pair space have dimension at most one by finite fibres. All but finitely many fibres of their $r$ map are finite. This argument applies to every mixed choice, and uses no simultaneous independence of the four quadratic extensions.

These open conditions suffice for all the geometric requirements. Impose avoidance of old and coincident axes up to sign. For each ordering of one or two directions, translate the original vertices one step at a time. Starting at a good vertex, only finitely many choices of the next label fail goodness or the extra finite list of forbidden pair classes by [PAIR-LINK §5](PAIR-LINK.md#5-moving-away-from-bad-vertices). These tests are constructible as above. The first failure therefore lies in a set of dimension at most one in the two labels, whose closure we exclude. For translations by three directions, start at the final good square and undo the missing direction. This too gives just an open condition. The full translation is already fixed. All these conditions hold on a common open of the line for each $r$ outside the finite exceptions.

## 4. Specialization and independent grades

Choose a number field $K_0$ defining the old geometric data, the open conditions and points spanning $B$. Choose $r$ outside all the finite exceptions with image outside $B$. For instance use the degree-two map $E\to E/\{\pm1\}\simeq\mathbb P^1$ over $K_0$ and choose a rational value with irreducible fibre $\{r,-r\}$ and $r$ nontorsion. Hilbert irreducibility and the bounded-degree torsion argument below allow all finite exclusions. Since $B$ is fixed pointwise by Galois over $K_0$ and $r$ is conjugate to its negative, $r$ is independent of $B$. Put $B'=B+\mathbb Qr$ in the rationalized elliptic group.

Take $K=K_0(r)$. The table and the translations are defined over $K$, since the ordinary systems of sum $p$ use the bundles $\mathcal O([0]+[p])$ and the translating divisors are defined over $K_0$. Remove the branch sets of the four covers from the open of §3. By §2 every pair of covers has a geometrically irreducible fibre product over this open, finite étale of degree four. Use Hilbert irreducibility on these six covers simultaneously, as in [FRESH-LABELS §3](FRESH-LABELS.md#3-obtaining-the-rational-independence). The bad specializations lie in a finite union of thin sets, so there is a $K$-rational value $z$ at which every such fibre is irreducible, even after imposing the following further finite exclusions.

Only finitely many torsion points of $E$ have degree at most two over $K$, by reduction at two good primes of different residue characteristics as in that same argument. Remove the images of all orderings in each cover whose entry difference is one of those points. This removes finitely many geometric values of the parameter, since the difference in the cover of sum $p$ is $2x-p$. This set is Galois stable over the chosen $K$. At the resulting specialization all four entry differences are nontorsion, since each pair splits over a field of degree at most two.

The four specialized orderings give distinct nontrivial quadratic characters of the Galois group of the compositum over $K$, by the irreducible degree-four fibres. Each entry difference spans its character in $E(k)\otimes\mathbb Q$. Changing the sign of the last pair to obtain $c,d$ preserves that character. These four differences are independent modulo $B'$. Indeed the group fixes $B'$ pointwise, and projecting any relation to each nontrivial character by signed averaging isolates that difference. Equivalently one works in the finite Galois-stable span of the points and $B'$.

Consequently $r$ and the four differences are independent modulo $B$. Choose the grade of $r$ and the grade of each difference as desired. Formula (1) then determines the individual grades by half the sum plus or minus half the difference. This proves the claimed freedom and gives four good successive prisms. The construction permits extension of the grading on the old finite span. It does not prescribe grades under an already fixed map on the whole elliptic group.

**Finite tests.** For explicit algebraic data enumerate the rational values over $K_0$ in the first step, retaining irreducible fibres with $r$ nontorsion. For each such choice with the four sums allowed, enumerate rational values over $K$ on the system of sum $r$. Interleave the searches so that no exceptional $r$ blocks progress. Test the six degree-four fibres for irreducibility by number-field factorization, and test the open conditions and all required vertices directly. To test nontorsion use the two good reduction primes over $K_0$ as in [FRESH-LABELS §3](FRESH-LABELS.md#3-obtaining-the-rational-independence). All points to be tested have degree at most four over $K_0$, so a common multiple of the group orders over residue extensions of degrees one to four at both primes annihilates all possible torsion here. The existence argument proves termination of this search without a height bound.

**Scope.** The four prisms give whole quartics at the distinguished pair. Opposite square faces telescope. The lateral faces and the terms away from that pair still require a simultaneous argument. The lemma alone gives no vanishing statement.
