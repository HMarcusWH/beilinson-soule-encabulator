# Exterior corrections, repeated lifts and local changes of tree

28 December 2026 · Research proofs for review · [Tree replay](exterior_exchange.py) · [Source replay](source_copies.py)

There are two different operations here. **Exterior corrections** are actual pointed chains away from a chosen determinant. The **exterior square** acts on the group that supplies the source. This note gives a test for the first operation and a local construction for the second. Section 7 states the missing comparison.

Use $A=k[C-O]$ for a smooth connected projective pointed curve over an algebraically closed field, $m=n+1$, $n\ge 2q\ge4$. Chains are rational. Matrices and their minors live over $A$. Its units are the nonzero constants. Use the [function presentation](SOURCE-FACTORIZATION.md#3-a-function-version-without-a-minor-hypothesis) and the [exterior recovery maps](COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant). Keep the [two auxiliary boundaries](SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) in $B$.

## 1. What repeated lifts can recover

Fix a finite source. Write $N=\ker B$. Make $r$ copies of its array occurrences in the [same interpolation](COMMON-SOURCE.md#2-simultaneous-construction-and-pole-bound), with fresh lifts in each copy and one common $h$. Write $Y_a$ for their pointed chains at $h$ and $U=\Pi T(\ker E)$. The following identity already holds **before** projection, on the whole source.

$$
                          (Y_a-Y_b)x\in T(\ker E).
$$

Indeed $-LY_a=R+CP_a$ by [transfer](COMMON-SOURCE.md#1-the-transfer-identity). All entries of $CP_a$ use corrections with first label either an original determinant or a new lift, always different from $h$. Subtract the formulas for two copies, using the same original lift. The resulting exterior chain $X$ satisfies $L(X+Y_a x-Y_b x)=0$. Hence $EX=0$ and $TX=Y_a x-Y_b x$ by uniqueness in the recovery lemma.

For the sum map $\sigma:N^r\to N$ one therefore has
$$
 \left\{(x_a):\sum_a\Pi Y_a x_a\in U\right\}
    =\sigma^{-1}\left\{x\in N:\Pi Y_1 x\in U\right\}.                 \tag{1}
$$
In particular, for a fixed $x$, recovering one combination of its copies with nonzero coefficient sum suffices. For a finite source, the sums of the recovered tuples must span $N$, allowing the known zero directions as well. A collection of differences alone always has sum zero. Increasing the number of copies can raise the fraction of directions filled arbitrarily close to one while leaving the question on $N$ unchanged.

### Three copies of the six-facet boundary

Use the [six facets and monomials](COMMON-SOURCE.md#4-an-elliptic-boundary-with-six-original-determinants). For $a=1,2,3$ set $u_{ija}=f_j+a v_{ij} f_i$. Use the Chinese remainder construction there on all 90 labels at once. The product of norms has degree $2025$, giving $h$ of order $4053$. As there, good reduction checks the rational interpolation. Disjointness and the degree inequality separate the length-four tails at $h$. Thus $\Pi$ is injective on the span of the pointed words at $h$ used here. Every such word consists of four of the new labels, including the recovered words.

Use the 90 transport differences in [equation (1)](COMMON-SOURCE.md#1-the-transfer-identity) and the 12 differences of lifts comparing copies 2 and 3 to copy 1 at each $f_i$. Then add selected original cofactor columns
$$
                  Q_{f_i}(f_{-i})-Q_{f_i}(u_{i,\cdot,1}).
$$
Use the alternating boundary of the six facets in each copy as the three targets.

| Cofactors added | Columns | Rank of $E$ | Rank of $T$ on $\ker E$ | Dimension recovered inside the three targets |
|---|---:|---:|---:|---:|
| None | 102 | 90 | 12 | 2 |
| Any five | 107 | 95 | 12 | 2 |
| All six | 108 | 95 | 13 | 3 |

**Evidence.** The script checks all six single omissions, the original first and last equations and exact ranks. The source is itself a boundary. The table concerns these particular corrections. It cannot certify failure for the full exterior space.

~~~sh
python3 -IB roadmap/source_copies.py --engine ../Riemann-Encabulator-2
~~~

## 2. A stable determinant map

Let $\bar W_m$ denote [projective determinant rows](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed). Set
$$
 \mathcal Q_m=\bar W_m/(\operatorname{im}\bar R_m+\ker\bar\delta_m).
$$
Here $\bar R_m$ denotes evaluation on $m+1$ functions. For $s\ge m$ and $G_s=\mathrm{GL}_s(A)$ use the [prefix construction](STAR-DUALITY.md#1-stable-maps-on-group-cycles) with projection denoted by $D_{\rm pr}$ to distinguish it from doubling. Write $\rho$ for taking the determinant and kernel line of a square array. Then
$$
            \Theta_s(X)=[\rho L_{s-m}(X)]\in\mathcal Q_m                  \tag{2}
$$
defines a map on $H_n(G_s;\mathbb Q)$ compatible with stabilization. At $s=m$ it is the original projected row map followed by the quotient. There is no multiplicity factor.

**Proof.** A prefix union is projected out and the next column of every slot retained. Take $a=s-m$. The identity
$$
                  L_a\partial=dL_a-D_{\rm pr}L_{a-1}
$$
on an $m$-chain has two types of output. The first is a boundary of $m+1$ columns in rank $m$. Its rows form an evaluation by [maximal minors](DETERMINANT-SYMBOLS.md#1-rows-and-moves). The second, absent for $a=0$, projects each of $m+1$ columns in rank $m+1$ in turn. The determinant is unchanged up to a unit and the projected kernel line omits just that entry. This is $\bar\delta_{m+1}$ of a single row and maps to zero. Both lists satisfy the required tests because adding the prefixes back gives prefix unions. The [collar and prism argument](STAR-DUALITY.md#1-stable-maps-on-group-cycles) now gives independence of choices. It applies to a finite cycle and to the comparison chain. No compatible choice on the whole group is needed.

For $j:G_s\to G_{s+1}$, use the unmarked first apex $e$ fixed by $j$ and the cone $P=e*jX$ on a cycle. Prefixes at the apex are forbidden. With $b=s+1-m$ the same separation of deletions gives
$$
          dL_b(P)=D_{\rm pr} L_{b-1}(P)-L_{b-1}(X)+L_b(jX).
$$
The subtracted term is projection at the apex, with sign $+1$ before subtraction. Projection restores the old flags. After taking rows, the two boundary types vanish in the quotient as above. This proves $\Theta_{s+1}(jX)=\Theta_s(X)$. To impose the tests, one can choose fresh flags upstairs and their projections downstairs simultaneously. The ordinary columns have arbitrary first jets before projection and their images have arbitrary first jets downstairs. Unions containing the apex reduce to downstairs tests. For two incident determinants with only one containing the apex, the shared columns lift a downstairs square matrix. At its finitely many determinant zeros choose the last coordinates for independence and the remaining ordinary column off their span. This imposes finitely many open conditions. General choices work on every simplex in the finite support, by the same incidence argument as for the prefix construction. This argument allows unrestricted poles.

**Relation to the source.** By [the simultaneous equation](SOURCE-FACTORIZATION.md#3-a-function-version-without-a-minor-hypothesis), $\Theta_m(X)=0$ is equivalent to exterior recovery for this cycle. In detail, apply $\bar\delta_m$ to a decomposition by evaluation and a deletion cycle. The result is an evaluation on a boundary of function lists, with sign reversed. Conversely any function cycle in that equation bounds by coning to $1$, so subtracting the appropriate evaluation leaves a deletion cycle. Use [the common determinant equivalence](COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant) to recover at $h$.

For an elliptic primitive of weight two and degree four, put $i(g)=g\oplus I_5$, $D(g)=g\oplus g$ and $W(g)=\bigwedge^2 g$. A tuple $(x,y,z)\in N$ satisfies
$$
             \Theta_{10}(ix)=\Theta_5(x),\qquad
             \Theta_{10}(Dx)=2\Theta_5(x),\qquad
             \Theta_{10}(Wx)=3\Theta_5(x).                                \tag{3}
$$
This uses the actual boundaries of $y,z$. It also shows why the two known relations by themselves never supply an independent direction. There are $\binom{9}{4}=126$ choices of five prefixes with sum five at rank ten, each counted once.

## 3. Cutting down the exterior square on one simplex

Take a square matrix $M=(v_1,\ldots,v_m)$ with nonconstant determinant $f$ having simple affine zeros. Require every $m-1$ columns independent at every affine point. Put $D_2=\binom m2$. At each $P\in Z_f$ the kernel is a line $kz$ with all entries nonzero. The full matrix $\bigwedge^2 M$ has determinant $f^{m-1}$ and rank $\binom{m-1}{2}$ there. Direct use as a square prefix union fails.

Index the exterior columns $v_i\wedge v_j$ by edges $ij$. Drop $m-2$ edges forming two trees on complementary nonempty vertex sets. Keep all other edges. Call edges joining the two parts cross edges.

**Local result.** The retained columns admit $m-2$ additional columns making a square matrix with determinant a unit times $f$. Choose any $m$ distinct cross edges if available. Project out every column except those marked edges. The quotient is free of rank $m$ and the remaining square matrix has the projective row
$$
                 [f\,;\,(z_i z_j)_{ij\ \mathrm{marked}}].                 \tag{4}
$$
This is independent of the trees and the completion, in the chosen marked order.

**Proof.** At $P$ the full kernel is $z\wedge k^m$. Its coordinates have the form $z_i z_j(c_j-c_i)$. A relation on retained edges extends by zero precisely when the $c_i$ are constant on each of the two trees. Modulo the common constant this gives one relation. Its support is exactly the cross edges. Edge signs can be absorbed in constant column scalings.

Here are the integral details. In the discrete valuation ring at $P$ a change of bases takes $M$ to a diagonal matrix with one uniformizer and all other entries $1$. Thus the full exterior matrix has elementary divisors dividing that uniformizer. Every sublist of its columns is independent over the fraction field and its span has the same bound on the index in its saturation. Indeed, pull an integral vector in the rational span back by the full inverse. Its coefficients off the sublist are zero and the remaining coefficients have at worst a simple pole. For the retained list, exactly one elementary divisor is nonunit by the rank calculation. Away from $Z_f$ the full exterior matrix is invertible. Therefore the saturated span has determinant line of class $[Z_f]=0$. It is a free direct summand with free quotient, by determinant classification over a Dedekind domain. Lift a quotient basis to get the completion.

At a zero of $f$ the only relation still has the cross support above. Removing even one marked column leaves an independent list at every affine point. Hence the columns projected out form a free direct summand with free quotient. The residual relation is the restriction to marked slots. This proves (4). For a single chosen tuple of prefix lengths with total $D_2-m$, distribute the projected-out columns among the prefixes and put a marked column last at every slot. Every proper subprefix union misses a marked column, so this one square union meets the prefix tests. Its dependence on all the original vertices matters in §6.

**Alternation.** Use parts of sizes $2,m-2$. In any choice of $m$ marked cross edges, at least two vertices on the larger side have both incident cross edges marked. Otherwise there would be at most $(m-2)+1$ marked edges. Swapping two such vertices is odd on the source labels and induces two swaps on the marked edges. Thus the full alternating sum over the source labels of this pattern in (4) vanishes. The statement concerns an alternating sum of projected lists. It does not evaluate (2) on the exterior square of a cycle.

## 4. A tree exchange in three column changes

Fix the two parts and the marks. Replace one dropped tree edge by another on the same part, keeping a tree. The retained lists differ by one internal column, say $u$ on the first list and $v$ on the second.

**Exchange lemma.** There exist completions connected by at most three single-column changes. Throughout, the common retained columns are fixed, the determinant is unchanged, and the marked output is (4). The unmarked columns may change. The construction works for $m\ge5$ on this two-part family.

**Proof.** Let $S$ be the saturation of the span of the common retained columns. This list has $D_2-m+1$ entries. Its unique relation at $P$ is still the cross relation, since deleting an internal entry retains that relation and cannot introduce another. By §3 the quotient $Q=A^{D_2}/S$ is free of rank $m-1$. Both $u$ and $v$ give unimodular vectors there. Indeed the common columns have fibre rank $D_2-m$ at $P$ and their saturation adds a direction outside the image of the full exterior matrix. To see the last assertion, divide a lift of the cross relation by the uniformizer after applying the exterior matrix. In the diagonal bases above, its reduction has a nonzero component in the uniformizer block, while the full image has zero component there. Each internal column increases the rank of the common list by one, so it remains nonzero modulo $S$ at $P$. Away from $Z_f$ use independence. At $P$ the two images are proportional in $Q(P)$, since the rank of the full image is $D_2-m+1$.

Choose a basis of $Q$ starting with $u$ and write $v=a u+\sum_{j=2}^{m-1}b_j e_j$ there. The function $a$ is nonzero at every point of $Z_f$, so its own affine zero set is finite. Choose the complementary basis by a constant change so that $b_2$ is nonzero at every zero of $a$. This is possible by unimodularity and infinitude of $k$. Since $(a,b_2)=A$, take $X,Y\in A$ with $aX+b_2Y=1-b_3$. Lift the basis with the original $u$. Keeping the common columns, do the following in order.

1. Replace $u$ by $u-Xe_3$.
2. Replace $e_2$ by $e_2-Ye_3$.
3. Replace $e_3$ by the actual column $v$.

In step 3 the new coefficient at $e_3$ is $b_3+aX+b_2Y=1$. Differences in $S$ contribute zero to the determinant by dependence over the fraction field. The first two changes are shears. Thus the determinant stays unchanged. Its zero fibres have just the cross relation throughout. The output follows from §3. Every two spanning trees on a given part are connected by such exchanges, by adding an edge of the destination tree and removing an edge outside it on the resulting circuit. The asserted bound is per exchange with freely chosen completions.

### Explicit rank-five formula and failure of a fixed triple

Write the two parts as $(d,e)$ and $(a,b,c)$, using vertex names for the corresponding columns. After naming the common endpoint $a$, compare $u=a\wedge b$ with $v=a\wedge c$. Complete $d,e,a,b$ by $w$ to a basis. Up to a constant in the determinant write
$$
                 c=r d+h e+t a+s b+f w.
$$
Here $h$ is a coefficient local to this formula. All four coefficients $r,h,t,s$ are units modulo $f$. Use the six cross columns, in the order $d,e$ each paired with $a,b,c$. For **any** three fixed additional columns the determinant with $v$ in place of $u$ is $s$ times the original determinant plus $f$ times the determinant with $a\wedge w$ in that slot. The latter determinant vanishes on $Z_f$ by the cross relation. Thus if both completions have determinant a unit times $f$, division by $f$ forces $s|_{Z_f}=-z_b/z_c$ to be constant. The example below violates that condition.

Put $p=a\wedge w$, $q'=b\wedge w$ and $\ell=d\wedge(\alpha e+\beta w)$, choosing $\alpha f-\beta h=1$ and $sX+fY=1$. Append
$$
 (u,p,q',\ell)
 \longrightarrow (u-X\ell,p,q',\ell)
 \longrightarrow (u-X\ell,p-Y\ell,q',\ell)
 \longrightarrow (u-X\ell,p-Y\ell,q',v).
$$
In the ordered wedge basis on $d,e,a,b,w$ the first three determinants are $-f(\alpha f-\beta h)$. The last is this times $sX+fY$. Indeed $v=s u+f p-r(d\wedge a)-h(e\wedge a)$. The exchange changes the auxiliary columns while keeping every cross column.

## 5. Exact rank-five checks

~~~sh
.venv/bin/python -IB roadmap/exterior_exchange.py --engine ../Riemann-Encabulator-2
~~~

Of the $\binom{10}{3}=120$ sets of omitted edges, ten are triangles. Those leave three components and two relations. Eighty forests split as $1+4$ and have only four live edges. The other thirty split as $2+3$. Choosing five of the six cross edges gives 180 patterns. In the following finite test, keep the omitted edges as an unordered tag and the marks as an oriented list.

- Forgetting the tag, all 180 alternating sums vanish. Keeping it, 60 vanish and 120 have support 120. The signed sums span one dimension in this finite space only.
- Each of the 60 possible marked sets has three tags. In a nonzero alternating sum two have opposite unit coefficients and the third has zero. The 60 differences so obtained reconstruct the sum. Omitting any of these differences breaks that particular reconstruction within the restricted list.
- On $y^2=x^3+17$ use $f=(x^2-4)(x-4)$ with the six points $(-2,\pm3),(2,\pm5),(4,\pm9)$ in that order, positive sign first. At point $i=0,\ldots,5$ prescribe $z_j=p_j^i$ for $(p_j)=(2,3,5,7,1)$. For each ordering lift $r,h,t,s$ by interpolation of $-z_j/z_c$ using $A(x)+yB(x)$ with degrees below three. This gives a matrix of the required form above. Lift inverses of $h,s$ in the same way, then use exact division by $f$ in the curve ring. Every one of the 30 ratio tests has six distinct values.
- The script checks the four formal determinants in independent variables. It then verifies all $60\cdot6\cdot4=1440$ fibre stages, including rank nine, the signed relation and independence on omitting each cross column.

These are isolated frames. The 60 differences belong to the space with a tree tag. They have not been identified with 60 columns of the exterior equations.

### At most eleven direct terms in one flag assignment

Fix one ordered simplex, its ten original wedge lines over $\operatorname{Frac} A$, and any admissible assignment of rank-ten flags. A position $k$ at a vertex, indexed from zero, is called direct here if its next column is an original wedge up to nonzero field scaling and addition of a combination of **that vertex's own** preceding columns. This allows more scalings than the projective row construction. Count a prefix choice only when all five next columns are direct. We impose no graph condition on them.

At most ten of the positions $0,\ldots,4$ across all vertices can be direct. Indeed the prefix span at each such step must gain an original wedge line. Two gains at the same vertex cannot use the same line. Two gains at different vertices cannot use it either, since the two prefixes have total size at most ten and are independent over the fraction field. This argument also rules out all terms being direct in every rank $m\ge5$. Take the first $\lfloor(m-1)/2\rfloor+1$ positions per vertex. Every one occurs in some prefix choice, two such prefixes fit in rank $D_2$, and the total number of positions exceeds $D_2$.

For rank five let $S_i\subseteq\{0,\ldots,4\}$ be the available direct positions at vertex $i$. Allow position five everywhere. If some $S_i$ is empty there is at most one choice. Otherwise take $b_i=\min S_i$. In choices avoiding five, a departure from a minimum has positive cost $k-b_i$ for $k\in S_i-\{b_i\}$. There are at most five such costs in all. Forget the restriction of one departure per vertex and pad to five positive costs. The number of choices is at most the coefficient of degree $5-\sum b_i$ in $\prod_{j=1}^5(1+X^{c_j})$. A negative degree gives zero.

Over the $\binom{8}{5}=56$ multisets of five costs from $1,\ldots,4$, the maxima for degrees zero through five are $(1,5,10,10,10,6)$. The function **prefix_bound** in the [same replay](exterior_exchange.py) multiplies the five factors truncated at degree five. If every minimum is zero this gives at most six choices plus five choices using position five. Otherwise there are at most ten plus one using position five. Thus at most **11 of the 126** choices can be direct. This counts prefix tuples before collecting rows. It gives no lower bound on the number of surviving rows after cancellation, and allows comparisons that use projections across different slots.

## 6. Prescribing one output and keeping every side face

There is a way to prescribe the output of one projection and still account for the whole sum in (2). It works for every $s>m$. Write $a=s-m$, and for an ordered simplex $\sigma$ of $m$ ordinary vertices put $b_s(\sigma)=\rho L_a(\sigma)$ before passage to the quotient. Use a first auxiliary vertex with a flag $U$ of length **exactly** $a$. In a sum denoted by $L_j^{<a}$ the prefix at this vertex has length strictly below $a$. Thus a next column always exists.

**Short apex identity.** On any finite list of simplices one can prescribe an arbitrary projective row $F_\sigma$ at each occurrence, including the zero row from a unit determinant. The ordinary flags are shared equivariantly. The auxiliary flags may depend on the occurrence. There are actual chains $P_\sigma,V_\sigma$ with
$$
 b_s(\sigma)-F_\sigma =
 \bar R_m P_\sigma-\bar\delta_{m+1} V_\sigma
         +\sum_{j=0}^{m-1}(-1)^j S(U_\sigma,\sigma-j),                       \tag{5}
$$
where $S(U,\tau)=\rho L_a^{<a}(U*\tau)$ for the ordered face $\tau$. The star here denotes adjoining the new first vertex. All signs are in the original slot order. No primitive assumption is needed.

**Choice of columns.** Start by choosing the ordinary first columns equivariantly, so that the $m$ columns $v_j$ on each simplex are independent everywhere. This is possible since $m<s$. They form a free summand with free complement of rank $a$. Choose a basis $w_1,\ldots,w_a$ of that complement. Represent $F_\sigma$ by a determinant $f$ and lift its ordered kernel coordinates to $z_j\in A$ by interpolation. Take
$$
             U_\sigma=(w_1,\ldots,w_{a-1},\, f w_a+\sum_j z_j v_j).
$$
For the unit determinant use $f=1$, $z_j=0$. The full union has determinant a unit times $f$. A proper subprefix omits the last auxiliary column or some $v_j$. In the second case the nonzero missing coordinate at each zero of $f$ gives independence. Thus we may project out all of $U_\sigma$, leaving the row $F_\sigma$ on the ordinary next columns.

Extend the ordinary flags **after** making these choices. Apply the [prefix incidence argument](STAR-DUALITY.md#1-stable-maps-on-group-cycles) to all the auxiliary cones and the ordinary simplices at once. In particular, when a newly appended column is shared by two incident determinants, removing it from their union leaves an already assigned square prefix union. Outside its finite zero set the two hyperplanes are distinct. At those zeros one avoids both. Every new variable is at a distinct ordinary colour inside each simplex. This also allows finitely many prescribed rows on separate cones over the same simplex. No compatibility of the auxiliary flags on faces has been assumed.

**Calculation.** In $dL_a^{<a}(U_\sigma*\sigma)$ the zero prefixes contribute $L_a(\sigma)$ at the apex and the negative of the signed side sum at ordinary slots. The positive prefixes are the terms of $D_{\rm pr} L_{a-1}(U_\sigma*\sigma)$ except for one. Projecting at the apex with its prefix already of length $a-1$ would require prefix $a$ on the deletion side. That projection gives $F_\sigma$ with a positive sign, so it must be subtracted. Take rows. The deletion boundary is a sum of evaluations by the ordered maximal minors of the $m+1$ remaining columns, giving $P_\sigma$. The full projection sum is deletion of the square rows $V_\sigma=\rho L_{a-1}(U_\sigma*\sigma)$. Rearrangement gives (5) with no scalar.

For $m=5,s=10$ the left boundary calculation has $251$ evaluation lists, each contributing six signed rows. It matches the signed contributions of $126$ square deletion lists with the one missing term removed, $126$ original terms, and $125$ terms for each of the five side faces. The [incidence replay](short_apex.py) checks all $1506$ signs and slot identities before collection. It also checks $(m,s)=(5,6),(6,12),(7,14)$.

~~~sh
python3 -IB roadmap/short_apex.py
~~~

**Averaging and gluing.** Take any finite rational mixture of auxiliary choices at each simplex with total coefficient one. To use the alternating cuts, prescribe their marked lists, swapping the first two output positions for each odd source permutation. Give all permutations equal positive weight. The output signs then occur in $F_\sigma$, leaving the coefficient of $b_s(\sigma)$ equal to one. The average of $F_\sigma$ is zero by §3. Choosing a unit determinant gives another way to achieve zero. The choice affects the side terms. These mixtures concern finite chains, so averaging uses rational coefficients in every characteristic.

When $\sum_\sigma c_\sigma\sigma$ is a cycle and the chosen outputs sum to zero, its image under (2) is exactly the class of
$$
           \sum_{\sigma,j} c_\sigma(-1)^j S(U_\sigma,\sigma-j),          \tag{6}
$$
using weighted $S$ for mixtures. For each oriented face one can subtract the same reference value at every transported incidence, since its total boundary coefficient is zero. Use the transported vertex order and its sign, including when a face occurs more than twice. Only differences of the side sums remain. In particular, agreement after transport in $\mathcal Q_m$ suffices for vanishing. More generally the differences can cancel jointly. Formula (6) does not show that they do. A choice of the ordinary flags alone gives no agreement between the auxiliary flags on adjacent simplices.

### Comparing two choices on a shared face

The calculation also applies when several vertices have flags of length $a$ and every other vertex has at least $a+1$ columns. On $m$ slots let $b^\circ$ denote the row sum with every short prefix strictly below $a$. On $m+1$ slots $\eta$ let $I$ be the short indices, numbered from zero in the full order. Put $F_i(\eta-i)$ equal to the single row obtained by projecting out the entire flag at $i$ and retaining the first columns at all other slots. Then in $\mathcal Q_m$,
$$
                   b^\circ(\partial\eta)
                   =\sum_{i\in I}(-1)^i F_i(\eta-i).
$$
Indeed the projection sum at total prefix $a-1$ loses exactly one term for each short slot, with every other prefix zero. The zero-prefix deletions constitute the left side, with the inherited short slots. Before passage to the quotient the same evaluation and deletion terms as in (5) remain, using all the allowed prefixes.

For an ordinary face $\tau$ of length $m-1$, take $\eta=(V,U,\tau)$ with two short slots. It follows that
$$
 S(U,\tau)-S(V,\tau)
    =F_V(U_1,\tau)-F_U(V_1,\tau)
      -\sum_j(-1)^j b^\circ(V,U,\tau-j)\qquad\text{in }\mathcal Q_m.
$$
Here $U_1,V_1$ denote the respective first columns. For example $F_V(U_1,\tau)$ uses all of $V$ and just the first column of $U$. Even if two chosen cones do not meet the tests together, a fresh reference flag $V$ can be assigned at the common face after transport. Extend by the prefix incidence argument on each cone with this extra vertex. The choices have to satisfy only finitely many tests at once. The same procedure allows further fresh flags at smaller faces.

The [replay](short_apex.py) checks every number of short slots from one through six at rank ten. In the two-slot case each of the four smaller faces carries 124 terms. Repeating the identity retains the two explicit rows and introduces further projected rows. Once only short slots remain the associated sums must also be accounted for. There is no automatic contraction.

## 7. The comparison still needed

**Update, 28 December 2026.** [The all-face comparison](FLAG-OVERLAPS.md#2-one-choice-on-every-transported-intersection) resolves the mixed incidences using a simultaneous choice after stabilization. Its [remaining endpoint](FLAG-OVERLAPS.md#4-which-terminal-sums-vanish) retains the full class. [The elliptic replay](FLAG-OVERLAPS.md#5-exact-elliptic-filling-and-a-change-of-endpoint) checks the three operations on a boundary. This leaves (7) for arbitrary primitives open.

**Open.** For every finite source with the prescribed primitive witnesses, prove $\Pi Y(\ker B)\subseteq\Pi T(\ker E)$. The following is one possible route. The short apex identity reduces the comparison with the alternating cuts to the signed side differences in (6).

1. **Compute the residual with all incidences.** On the exterior-square image of a rank-five source implement (5). Use separate runs with the unit row and the alternating cuts. Store the transported side terms before collecting. Use the two-flag formula on a common ordered face. Group the two projected rows and the lower faces separately, then repeat at the lower faces. Include every one of the 125 terms per incidence, including terms that coincide after projection. Use the other two group maps in (3) on the same input.
2. **Prove a comparison on chains.** Let $\mathcal A$ be the alternating cut sum of §3 for a fixed choice of marks, extended linearly, so $\mathcal A=0$ in projective rows. To kill (6), seek an explicit identity on the finite source
$$
     \rho L_5(Wx)-\mathcal A(x)
             =\bar R_5 U(x,y,z)+Z(x,y,z)+H B(x,y,z),
                      \qquad \bar\delta_5 Z=0.                          \tag{7}
$$
   The coefficients must also work on the two auxiliary types of columns. A construction must handle face transports, repeated faces, all lower intersections and all extra function labels. One can try [paired lift changes](FLAG-TRANSFERS.md#3-all-changes-of-representatives) and the [additional local generators](SOURCE-FACTORIZATION.md#2-local-generators-and-an-exterior-quotient), including translated cubes. Passing the permutations within one simplex tests only part of the compatibility. First replay the six-facet boundary. Use the [torus test](SOURCE-FACTORIZATION.md#7-exact-replays) as a control for rejecting a nonprimitive input.
3. **Demand an independent coefficient.** On $N$, (7) would kill the left side of (3) for $W$ and hence $3\Theta_5(x)$. More generally a recovered combination of $i,D,W$ suffices if its coefficients $a,b,c$ have $a+2b+3c\ne0$. Deriving $W-3i$ again achieves nothing. For repeated lifts the corresponding check is (1).
4. **Certify and lift.** For a finite exterior dictionary restrict $E,T$ to its columns. Write $N_0$ for a matrix whose columns form a basis of $\ker B$. Require equality of ranks for the two matrices
$$
       \begin{pmatrix} E\\ \Pi T\end{pmatrix},
       \qquad
       \begin{pmatrix}E&0\\ \Pi T&\Pi Y N_0\end{pmatrix}.
$$
   Retain preimages, recover the chain at $h$, undo the transfer, and reconstruct $R=CA+HB$ on the original rows. A finite separator can reject only the selected dictionary. A proof needs a finite construction for every finite source, or a terminating argument for producing one.
5. **Treat all first failures.** The [first-failure test](FIRST-ORBIT.md#4-a-universal-test) requires every $n\ge2q\ge4$ in each characteristic. For the exterior square the [primitive coefficient](EXTERIOR-MAPS.md#1-removing-products-before-testing-a-weight) is $m-2^{q-1}$. When it is zero, $m=2^{q-1}$, and the exterior cube has coefficient
$$
          \binom m2-m\,2^{q-1}+3^{q-1}=3^{q-1}-m(m+1)/2\ne0 .
$$
   Indeed $m$ is divisible by four. For example $m=16,q=5$ gives $-55$. A candidate local model fixes one vertex $v_0$ and uses $v_0\wedge v_i\wedge v_j$. Their span lies in a copy of the exterior square of the quotient by $v_0$. The two parts there have sizes $2,m-3$, with enough cross edges for $m$ marks. Extending such a model to the actual exterior-cube flag sum is a separate open problem. In either case one needs the analogue of (7) in the required ranks, then the lower-weight and least-transcendence-degree argument. Elliptic vanishing alone would leave these cases open.
