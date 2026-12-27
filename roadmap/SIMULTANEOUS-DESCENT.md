# Reducing every group target to one degree

27 December 2026 · Research proof for review · [Projective symbols](PROJECTIVE-SYMBOLS.md) · [Sharp elliptic example](pole_descent.py)

Let $C/k$ be a smooth connected projective pointed curve with point $O$, over an algebraically closed field of arbitrary characteristic. Let $g\ge1$, $A=k[C-O]$, $n\ge 2q\ge4$ and $m=n+1$. Use rational chains in [the projective presentation](PROJECTIVE-SYMBOLS.md#1-which-test-is-changed). The degree of a determinant is its pole order at $O$. In that presentation an array has one entry of $k^\times$ per point and column, with independent point and column scalings and a sign for permuting columns.

**Theorem.** For every $x\in H_n(\mathrm{GL}_m(A))$, its determinant target can be replaced modulo evaluations and deletions by a finite sum supported entirely in degree
$$
                              d_*=mg.
$$
One can require the output arrays to lie in **any preassigned dense open** of the array space in §1. The replacement respects all exterior rows. Section 4 bounds the poles used for a bounded input. The output is still a sum, with no bound here on support in terms of just $g,m$.

In genus one these are square, invertible arrays on $m$ points. For degree-four homology they are five-point arrays. We give an example of a sum of thirty such arrays over $\overline{\mathbb Q}$ which needs pole order six and fills at six. **Open.** We do not know that every sum coming from a first-failure primitive fills.

The key is the order of the quantifiers. General tuples permit descent. Group cycles need not give general tuples. We prove dominance after forgetting *each single column*, then choose one extra column that works for all the resulting faces. The [fixed-witness comparison](https://github.com/HMarcusWH/zeta-23-lean/blob/6ae569d77d64a856cc566f701532713685737a36/research/NativeTensorStep4/NativeTensor/Compare.lean) suggested keeping all conditions on a common choice. No assertion about zeta functions is used.

## 1. Simultaneous descent on an open set

Let $X_{d,s}$ parametrize a simple divisor $D$ in $|dO|$ avoiding $O$ and, at each point, a projective vector of $s$ nonzero entries. Equivalently take $[f]$ up to constant, and normalize the first column to ones. We have **not** yet divided by column scalings or permutations. For $d\ge mg$, this is smooth irreducible of dimension $sd-g$. Indeed the simple divisors form a nonempty open in a projective space of dimension $d-g$. The arrays are a unit open in $s-1$ copies of the vector bundle of functions on the finite étale universal divisor. Write $X_d=X_{d,m}$. In prescribing opens for signed rows one can intersect over the finitely many column orders and allow the existence of a representative with the desired property. Full column rank is open dense.

**Step.** If $d>mg$, take $Y_d$ consisting of tuples $(f,t_1,\ldots,t_m)$ of exact orders $(d,d-1,\ldots,d-1)$ with all affine zeros simple and pairwise disjoint. It is a nonempty open in a product of vector spaces, by first-jet separation. The face at $f$ maps dominantly to $X_d$ and **each** face at $t_j$ maps dominantly to $X_{d-1}$.

Here is a proof with the common row scalings included. Fix a general omitted function $h$ of degree $e$ and write $D=D_h$. If the retained function is required to lie in $L(bO)=H^0(C,\mathcal O(bO))$, the annihilator of its possible values at $D$ consists of
$$
            \left(\frac{\eta}{dh}(P)\right)_{P\in D},
            \qquad \eta\in H^0(C,\omega((e-b)O)),
$$
where $\omega$ is the canonical line bundle. Sum the residues of $t\eta/h$ for the inclusion. Evaluation on $D$ is injective on the indicated differentials since $b>2g-2$. Riemann–Roch gives equality. For $b=e-1,e,e+1$ the dimensions are respectively $g,g,g-1$. The last equality uses $h^0(\mathcal O(O))=1$.

For either space of differentials of dimension $l=g$ or $g-1$, every subset of $l$ points of a general $D$ imposes independent conditions. For $l>0$ the exceptional effective $l$-tuples have dimension at most $l-1$ since one can choose points successively reducing the space of differentials. After fixing them, the residual linear system has dimension $e-l-g$ by Riemann–Roch. Their incidence therefore misses general $D$. The empty subset costs no conditions.

For given representatives $a_i$ on $D$ seek a common scaling $u\in k^D$ so that $u a_i$ lifts in slot $i$. Stack the annihilator equations with each block multiplied pointwise by $a_i$. At the parent their number is $mg$. At a child it is $(m-1)g+(g-1)=mg-1$, since one slot can have order $e+1$. In **both** cases the total is at most $e-1$. Even after dropping any one point a general stack has full row rank. Use disjoint point sets of the block sizes and specialize each $a_i$ to the indicator of its set to see a nonzero minor. This polynomial test implies the assertion on the dense torus. Common row scaling preserves the ranks, so normalization causes no restriction.

The kernel consequently meets the torus, since it is contained in no coordinate hyperplane. This proves dominance first for lifts of **at most** the stated orders, only requiring nonvanishing at $D$. For fixed general $h$ this source is an open in a product of vector spaces, and the good simple, disjoint, exact-order lifts form another nonempty open there. Restricting a dominant map to such an open preserves dominance. This proves the step for every face.

Start with the prescribed dense open $U_{mg}\subset X_{mg}$. At stage $d$ intersect in $Y_d$ the inverse images of $U_{d-1}$ under **all** child maps. The intersection is dense open by irreducibility. Its parent image contains a dense open $U_d$ by constructibility. The evaluation relation now expresses every row in $U_d$ as a signed sum of $m$ rows in $U_{d-1}$. The depth is $d-mg$ and at most
$$
                       \frac{m^{d-mg}-1}{m-1}
$$
evaluations suffice. One may require full rank at every node. In particular signs and scalings at a parent are fixed before cancelling its children.

This step alone cannot handle arbitrary arrays. For example take two columns equal except at one point. A regular differential nonvanishing there forces $u$ to be zero at that point by subtracting the two annihilator equations. The remaining columns can still complete these to full rank. The next two sections explain why group inputs admit a way around this problem.

## 2. Forgetting one column of a group simplex

Use the [bounded coloured construction](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves) of the target. For a fixed top simplex, in a common affine frame the $m$ vertex bundles are $B_i$. After normalization they satisfy
$$
                  B(-O)\subset B_i\subset B
$$
for the largest one $B$. The degrees are in $[0,m-1]$ and the adjacent slope gaps at $B$ are at most $b$ as in §4 below. The $m$ inputs are independent variables $v_i\in H^0(B_i(NO))$. The twists and all frames here are fixed before varying the sections. Put $B'=B(NO)$ and let $M$ have columns $v_i$.

**Projection lemma.** For $N$ as in §4, the general determinant has some fixed degree $d\ge mg$, and for each $a$ the map
$$
        (v_1,\ldots,v_m)\longmapsto
          (D_{\det M},\ \text{kernel lines with coordinate }a\text{ omitted})
             \quad\text{to }X_{d,m-1}
$$
is dominant. The argument proves surjectivity on tangent spaces at a general tuple, also in positive characteristic.

The sections have arbitrary first jets separately at every point by the slope bound and Serre duality. Thus the usual [vector conditions](DETERMINANT-SYMBOLS.md#1-rows-and-moves) hold generally on the affine curve. At $O$ let $E$ be the bundle equal to $B'$ away from $O$ and with lattice generated by the $v_i$ at $O$. Generally
$$
                       B'(-O)\subset E\subset B'.
$$
Indeed maximize the rank $r$ of the allowed values in the fibre of $B'$. Holding them fixed, the coefficients of order one are arbitrary, because each allowed lattice contains the first power of the uniformizer times the largest lattice, and one has arbitrary jets in the allowed lattices. The resulting map from the $m-r$ relations to the cokernel of the values is generally invertible. This gives colength $m-r$ and the two inclusions. In particular $d=mN+\deg B-(m-r)$, and $M:\mathcal O^m\to E$ is an isomorphism at $O$.

For the differential calculation it suffices to vary the columns in the smaller spaces of sections of $A_i=B_i(NO)\cap E$. Such variations keep $E$ fixed locally around the chosen tuple, since the columns still give a basis of its lattice at $O$. Set $\mathcal S\subset\operatorname{End} E$ equal to the full endomorphism bundle off $O$, with condition $S v_i\in A_i$ at $O$. There is an exact sequence of sheaves
$$
 0\longrightarrow\mathcal S\xrightarrow{S\mapsto SM}
    \bigoplus_i A_i\longrightarrow
     \bigoplus_{P\in D}\operatorname{Hom}_k(\ker M(P),E|_P)
       \longrightarrow0.                                           \tag{1}
$$
The last map restricts a variation to the kernel at each point. At a simple zero this follows from a local diagonal form with one uniformizer and all other entries one. At $O$ use the basis just chosen.

Temporarily let $D$ move in the **whole** symmetric power, and retain every kernel coordinate. The right side in (1) identifies with the tangent data at the points. In local frames, for $c$ spanning the kernel, the equation is
$$
       \dot M(P)c + M'(P)c\,\dot P + M(P)\dot c=0.
$$
The second coefficient projects to a nonzero vector in the cokernel by simplicity. Hence the last two terms determine arbitrary data bijectively, with $\dot c$ taken modulo $c$. Forgetting coordinate $a$ further quotients these data by the direction $v_a(P)$ at each $P$, since all coordinates of $c$ are nonzero.

By (1) and Serre duality, covectors annihilating the variations come from
$$
                      \Phi\in H^0(\mathcal S^\vee\otimes\omega).
$$
Here the trace pairing represents $\Phi$ by a rational matrix differential. More explicitly the connecting map uses the principal parts of $\dot M M^{-1}$ and pairs them by the sum of residues of $\operatorname{tr}(\Phi\dot M M^{-1})$. To annihilate the forgotten directions too requires
$$
                  \beta=M^{-1}\Phi v_a
                  \quad\text{regular at every }P\in D.                \tag{2}
$$
Indeed the residue of $M^{-1}$ there has rank one, with image the kernel. Pairing with a variation carrying its generator to $v_a(P)$ gives precisely the scalar testing the possible simple pole in (2). There are no other affine poles.

At $O$, $\mathcal S$ contains $(\operatorname{End} E)(-O)$, because $E(-O)\subset B'(-O)\subset A_i$. Thus $\Phi$ has at worst a simple pole in the $E$ frame. In the $B'$ frame at worst a double pole is possible. As $M$ is an $E$ basis at $O$, (2) implies
$$
 \Phi\in H^0(\operatorname{End} B\otimes\omega(2O)),\qquad
 \beta_i\in H^0(\omega(O))=H^0(\omega),\qquad
                  \Phi v_a=\sum_i\beta_i v_i .                       \tag{3}
$$
The equality of differential spaces follows also from the residue theorem.

We show below that for general columns the only solutions of (3) have $\Phi=\beta_a I$ and $\beta_i=0$ for $i\ne a$. Hence the annihilator after forgetting has dimension at most $g$. The tangent space allowing arbitrary divisors has dimension $(m-1)d$. The image is already confined to $X_{d,m-1}$ of dimension $(m-1)d-g$ because the divisor is linearly equivalent to $dO$. The differential therefore surjects onto its tangent space. These spaces and the source are smooth on the stated opens, which proves dominance.

## 3. Excluding extra solutions of (3)

Here is a finite interpolation argument for the generality used above. Write $\mu_1\ge\cdots\ge\mu_m$ for the repeated slopes of $B$. Take a saturated filtration $0=B^0\subset B^1\subset\cdots\subset B^m=B$ with line quotients $L_i$ of degrees $\ell_i\ge\mu_i-g$. To construct it, the maximum slope of $B/B^{i-1}$ is at least $\mu_i$. Indeed the Harder–Narasimhan prefix of $B$ through the slope $\mu_i$ has rank at least $i$ and maps nontrivially to this quotient. In the highest slope subbundle of the quotient, twisting down by $\lfloor\mu_{\max}\rfloor-g$ points leaves positive Euler characteristic. Saturate a section after undoing the twist. This gives the next line.

Specialize the columns at disjoint affine points as follows, for fixed $a$.

- At $2g-1$ points set $v_a=0$ and take all other columns independent. Then every $\beta_j$ except $\beta_a$ vanishes there and hence identically.
- For each $i$ take $s_i=\max(1,\lfloor\mu_1-\ell_i+2g\rfloor+1)$ points. At those points take $v_a$ in $B^i(NO)$ with nonzero image in $L_i(NO)$.

If $\Psi=\Phi-\beta_a I$ vanishes on $B^{i-1}$ then it induces a map on $L_i$ into $B\otimes\omega(2O)$. The prescribed values force this map to vanish at those points. After subtracting them the maximum target slope is $\mu_1+2g-s_i<\ell_i$, so the map is zero. Induction proves $\Psi=0$. This specialization is used only to compute a matrix rank. The condition that the solution space of (3) has its minimum dimension $g$ is open, since the equation is linear in $(\Phi,\beta)$ and scalar solutions always exist. Thus one may impose it together with the original vector and jet conditions, for all $a$.

## 4. Pole bound and application to every group target

Put
$$
 \begin{aligned}
 b &= \max(1,2g-1)+2+m(2m+1),\\
 N &= \left\lceil (m^2-1)b/2\right\rceil +m(3g+1)+4g,\\
 L'&=\max(L,mN+m-1),
 \end{aligned}
$$
where $L$ is the [original bound](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves). By the [bounded representative theorem](BOUNDED-BAR.md) choose the coloured cycle through gap $b$. With this gap and nonnegative mean,
$$
 \mu_m\ge -(m-1)b/2,\qquad
 \sum_i(\mu_1-\mu_i)\le m(m-1)b/2 .
$$
Each $s_i\le\mu_1-\mu_i+3g+1$, so §3 uses at most
$$
                 J=2g-1+m(m-1)b/2+m(3g+1)
$$
points. Since $N-(m-1)b/2-J>2g-2$, one has arbitrary simultaneous values there for sections of each $B_i(NO)$, by the same minimum slope bound for its normalized bundle. This also supplies the individual jets used in §2. The determinant degree lies between $mN-m$ and $mN+m-1$.

Choose the $U_d$ of §1 through the largest possible degree. For each omission, the partial arrays admitting a completion to $U_d$ contain a dense open in $X_{d,m-1}$, since omission on the array spaces is dominant. A column can be inserted in any specified position. By §2 these conditions hold simultaneously for a general section assignment to the entire finite coloured cycle. In fact each top simplex uses distinct colours, so projection of the assignment space onto the variables of that simplex is onto after the given changes of frame. Intersect the finitely many dense opens. This reasoning does not impose independence between simplices sharing a vertex.

At one resulting array $[f;a_1,\ldots,a_m]$ append a new column $w$. In the deletion of the enlarged array the final face is the original row up to sign. Each other face has the form $[f;a_1,\ldots,\widehat a_i,\ldots,a_m,w]$. For each $i$ the good choices of $w$ contain a nonempty open in $(k^\times)^{D_f}$. Indeed the surviving representatives are fixed, so normalization at every point makes $w$ range over the whole fibre of the omission map. Take **one** $w$ in their intersection. Solve the deletion equation for the original row, then apply §1 to every other face. This uses one deletion and at most $m(m^{d-mg}-1)/(m-1)$ evaluations per input simplex of degree $d$. It works even before dropping deficient rows.

For a previously assigned bounded target on the same coloured cycle, the [prism comparison](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves) changes the assignments by evaluations. In rank $m$ the old and new columns lie in twists through $\max(D,N)$ where $D$ is the old twist, so the prism fits $L'$. Thus a solution for the new target converts to a solution for the old one and conversely, at this enlarged bound. For $g=1,m=5$ one has $b=58$, $N=720$, $mN+m-1=3604$ and $L'=L=4109$. These are pole bounds for moves. Only the **target** now has degree five.

On the countable fields of [the first-failure test](FIRST-ORBIT.md#4-a-universal-test) with effective presentations, no oracle for being general is needed. For a finite cycle enumerate assignments and the finite trees of choices together, with the displayed depth cap. Check simple zeros, nonzero entries, every signed move and the leaf requirements. Interleave the searches, since some individual assignments have no tree. For a specified effective dense open the existence proof guarantees termination. The resulting trees can be very large.

**Equivalence.** In [the projective test](PROJECTIVE-SYMBOLS.md#3-restoring-deletions-and-checking-both-directions) it suffices to fill the resulting degree-$mg$ sums with poles through $L'$, including all full-rank exterior rows. Necessity follows from the original bounded test and the replacement just proved. For sufficiency, undo the replacement and use that same comparison. The first-failure argument ranges over $q\ge2$ and $n\ge2q$ in either characteristic. Genus zero is covered by [the single pencil argument](PROJECTIVE-SYMBOLS.md#5-a-degree-descent-for-one-pencil) with a degree-one coordinate. This does **not** make every individual array a group target.

## 5. A lower bound in genus one

In genus one let $d=m$. Every evaluation all of whose functions have order at most $m$ is zero after projection to rank $m$. At a determinant of degree $m$ the retained values are in the image of $L(mO)$ modulo that determinant. This has dimension $m-1$. Smaller determinants have too few points. We give a functional which also kills arbitrary deletions, so this observation yields an actual lower bound in the projected presentation.

Fix a determinant $f$ of degree $m$ and put $V=k^{D_f}$. For a complete flag $0=F_0\subset F_1\subset\cdots\subset F_m=V$ whose first line has all coordinates nonzero, assign each column $v$ the unit vector $e_i$ for the layer $v\in F_i\setminus F_{i-1}$. On an ordered array take the determinant of these unit vectors over $\mathbb Q$. This sign is zero on dependent arrays. It kills deletion by expanding a determinant with an extra row of ones, which is the sum of the layer rows. Sum this functional over the orbit of the flag under the diagonal torus of $V$ modulo scalar. Only flags with first line among the input columns can contribute. There are at most $m$ of these since the torus acts simply transitively on the lines with no zero entry. The sum respects the row and column scalings. Extend it by zero at other determinants.

For a basis $a_1,\ldots,a_m$ take the flag of its initial spans. A useful sufficient test for the orbit sum to be $+1$ is
$$
  \operatorname{rank}(a_1 a_j,\ a_2 a_j,\ a_1 a_k)=3
          \quad(j\ne k,\ (j,k)\ne(1,2)),                             \tag{4}
$$
with pointwise products. Indeed if the first two layers are occupied by $a_j,a_k$, translating the first line back sends the second column to $a_1 a_k/a_j$ up to scalar. Thus (4) forces the original ordered pair. All further layers are then fixed by independence. This proves an obstruction at order $m$ applying to all deletions, even those through deficient arrays. It gives no obstruction against moves of larger pole order.

## 6. Sharp fillings one order higher

**Proposition.** On any elliptic curve in the setting of §1, there is a family of sums of $m(m+1)$ distinct degree-$m$ rows for which the least pole bound is exactly $m+1$. The rows can all be required to lie in any prescribed dense open of $X_m$. Each position in the family ranges over a dense set of $X_m$.

Use a general $h$ of order $m+1$ and an invertible $(m+1)$-square matrix $C$ of nonzero entries on $D_h$, also with every entry of $C^{-1}$ nonzero. Write $\lambda_P=(\eta/dh)(P)$ for a nonzero invariant differential $\eta$. For $j=0,\ldots,m$ put
$$
     u_j(P)=(C^{-1})_{jP}/\lambda_P,\qquad
     s_{ji}(P)=u_j(P) C_{Pi}\quad(i\ne j).
$$
The values in each slot lift uniquely to $s_{ji}\in L(mO)$ by §1. Indeed the only annihilator equation is row $j$ of $C^{-1}$ applied to column $i$, and the evaluation is injective. For each fixed $j$, the resulting list ranges over general bases of $L(mO)$ up to a common scalar. One can start with the evaluation vectors of any such general basis in the surviving slots, and complete them to an invertible matrix. The dual row is then proportional to $\lambda$, and rescaling column $j$ realizes any common scalar on the lifted basis. The nonzero entry conditions are open and hold generally.

Consequently the evaluations
$$
                 R_j=\overline R_m(h,(s_{ji})_{i\ne j})
$$
are admissible generally. By the child dominance of §1 every low face varies dominantly in $X_m$. In particular (4) holds generally. To see its open locus is nonempty, use columns $(1,b_i,\ldots,b_i^{m-1})^t$ on the $m$ points with distinct nonzero $b_i$ and all ordered ratios of distinct entries different. Every test in (4) is a Vandermonde test on three distinct parameters.

The low determinants are generally distinct up to scalar. Within one list this follows by independence. For two lists $j\ne k$ compare slots $i\ne j$ and $l\ne k$. If $l=j$, add a multiple of column $r$ to column $j$ for $r\ne j,k$. Both dual rows stay fixed and only the second of the two products changes, in an independent direction. If $l\ne j$, add a multiple of column $k$ to column $j$. Dual row $j$ stays fixed while row $k$ changes by the opposite multiple of row $j$. Again the second product varies projectively and the first stays fixed. All these conditions are simultaneous by irreducibility.

Write $H_j$ for the face at $h$ and $T_j=R_j-H_j$. The high rows have no negative stabilizer and are pairwise inequivalent. Indeed for any of these bases of a hyperplane the scaling into the evaluation hyperplane is unique up to scalar, since the annihilator has dimension one with no zero entries. Thus an equivalence after row scaling, column scaling and permutation would identify the two lists of low functions projectively, contradicting distinctness or independence. With columns ordered by their original indices the full equation is
$$
       \sum_j(-1)^j T_j
           = \sum_j(-1)^j R_j-\bar\delta_{m+1}[h;C_0,\ldots,C_m].
$$
Every exterior row cancels. The functional at **any one** low determinant in §5 proves that the left side cannot fill at order $m$. This proves the proposition. In particular a general individual row can occur in a sharp relation, but the other terms of that relation cannot be dropped.

### Exact example

Run

~~~sh
python3 -IB roadmap/pole_descent.py --engine ../Riemann-Encabulator-2
~~~

Take $y^2=x^3+17$, $h=(x+2)(x-2)(x-4)$ with the ordered points $(-2,\pm3),(2,\pm5),(4,\pm9)$, positive sign first, and the integer matrix [C in the replay](pole_descent.py). Use $\eta=dx/(2y)$, so $\lambda_P=1/(2y h'(x))$. The construction defines the lifts over $\mathbb Q$. In the basis $1,x,x^2,y,xy$ solve with the first five points. The sixth value is forced by the relation proved above.

The script certifies the required nonvanishings modulo 1021, including all denominators and maximal ranks. For $s=a(x)+yb(x)$ it checks degree, separability and pairwise coprimality of $a^2-(x^3+17)b^2$, and invertibility of $b$ there. Thus the five roots give all five distinct points by $y=-a/b$. The column and product ranks in §5 are tested in this quotient after clearing the common unit. Nonzero minors and resultants after good reduction imply nonzero ones in characteristic zero. The equations defining the lifts hold there by interpolation and the residue identity, independently of these modular tests.

There are thirty degree-five rows, six exterior rows and seven moves. The script checks $30\cdot19$ exclusions in (4) and multiplies back over the integers. With the high rows retained, RE2 checks that the rational intersection of the move span with the low support has dimension one. It drops to zero on removing **each** move. Changing one high sign loses the target by exact rank. The removal tests concern this list. The pole-five lower bound uses the flag functional against the entire lower presentation.

[Comparing lifts](COMPARING-LIFTS.md) gives a consistent reduction of general balanced fillings, including an explicit genus-one description of their residual relations.

[The group-boundary comparison](POLE-WINDOW.md) bounds residual poles through $(m+1)g$ in an equivalent test with large preparatory twists.

**Remaining problem.** For the group sums of §4 find enough relations to cancel all terminal coefficients together. Even in genus one §6 gives relations with many linked outputs and no decreasing measure on the remaining sum. Neither density of each position nor the existence of the sharp fillings proves this spanning assertion.
