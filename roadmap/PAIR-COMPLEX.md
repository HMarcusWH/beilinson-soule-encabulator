# A simplicial complex for the simultaneous switch equations

26 December 2026 · Research argument for review · [Marked switches](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair) · [Five pairs](QUINTIC.md#2-completing-a-marked-list-of-four-fibres) · [Local fillings](PAIR-LINK.md#6-what-remains-to-glue)

Let $E/\overline{\mathbb Q}$ be elliptic. Use finite chains with rational coefficients. Write $s(X)$ for the sum in the elliptic group of an effective divisor $X$. A pair has degree two and can be double. All pencils below are base-point-free cubic pencils.

**Result.** There is an ordinary simplicial complex $X$ on the pairs with a test on sets of at most four vertices. For a finite switch sum $h$ satisfying the full marked-pair equations $\rho h=0$, a finite three-cycle in $X$ represents exactly the obstruction to expressing $h$ as a sum of quartic lifts. All the fillings at different pencils and links can be tested using this one boundary map. In particular there is an exact sequence
$$
 0\longrightarrow H_4(X)\longrightarrow
 \mathbb Q\{\text{oriented pentads}\}
 \xrightarrow{\theta}\ker\rho
 \longrightarrow H_3(X)\longrightarrow 0 .                   \tag{1}
$$
Opposite orientations have opposite sign. This also holds with the **chain spaces** taken modulo translation and odd under inversion throughout, as specified below. In that case the homology in (1) is computed after taking those quotients.

It can be enough to change $h$ by a switch sum killed by both $\delta$ and $\rho$. Section 4 gives the resulting exact sequence for quartic generation. We do not prove that the resulting obstruction vanishes.

## 1. The four-vertex test

The vertices of $X$ are all pairs. Test a finite subset as follows.

- **Two vertices.** Require disjoint supports and distinct sums for each two.
- **Four vertices.** For every four require a parameter $m$ such that the four divisors $X_i+[m-p_i]$, with $p_i=s(X_i)$, are distinct fibres of a single pencil.

No other tests are needed in the definition. A triple satisfying the two-vertex test has two completions counted with multiplicity by [the determinant argument](QUINTIC.md#1-two-completions-of-three-pairs). A double completion has just one parameter. Each completion of a triple determines its pencil since two different rows suffice. A pair of vertices also occurs together in some pencil. Indeed choose $m$ outside the finite set where an added point meets the other divisor. The resulting disjoint linearly equivalent divisors span the pencil. A single vertex occurs by choosing a second vertex in general position.

Write $Y\subset X$ for the sets completed on one pencil. A tetrahedron in $X$ has a **unique** pencil. If there are parameters $m\ne n$, then each of its four triples gives $m+n=p_i+p_j+p_k$, impossible for distinct sums. For fixed parameter two rows suffice for uniqueness. The same holds for any larger simplex in $Y$.

**Five vertices.** A five-set in $X$ either belongs to $Y$ or is exactly a pentad of [QUINTIC (2)](QUINTIC.md#2-completing-a-marked-list-of-four-fibres). To see this take the parameter $m_i$ on deleting $X_i$. If $m_i=m_j$ the pencils coincide by the three common rows. This one pencil works on all five since no degree-three divisor contains two disjoint pairs. Otherwise all parameters are distinct, and for every $i\ne j$ we have
$$
                     m_i+m_j=\sum_{k\ne i,j}p_k .
$$
Thus the five values $m_i+p_i$ agree by subtraction and their common value $M$ satisfies $2M=\sum p_i$. The tetrahedra are exactly the five lists with sums $M-p_i$. Conversely each such pentad meets the defining tests.

**Larger simplices.** A pentad is maximal in $X$. Suppose it is extended by a sixth vertex. Pick any four of the original five vertices. They already have a unique pencil and a unique marking by their residual pairs. They admit at most one pentad completion by [the completion lemma](QUINTIC.md#2-completing-a-marked-list-of-four-fibres). Thus adjoining the sixth to those four must give a set in $Y$. It follows that the sixth pair is completed on all five original pencils. In particular two distinct pencils would complete their three common vertices and the sixth. This contradicts uniqueness for that tetrahedron. If a larger simplex contains no pentad, every five-subset lies on a single pencil. Adjacent tetrahedra then have the same pencil, and exchanging vertices connects all tetrahedra in the simplex. Hence it belongs to $Y$.

In particular the relative complex of $(X,Y)$ consists just of oriented pentads in simplicial degree four, with zero relative differential.

## 2. Resolving the marked equations

Use ordinary alternating deletion $d$ in all simplicial complexes, starting with sign $+1$. For a pencil $P$ let $Y_P$ be the simplicial complex of choices of one pair in each of finitely many distinct fibres of $P$. The fibres are recovered from the pairs and $P$. Repeated points impose no extra choice of occurrence. Write
$$
          D_*=\bigoplus_P C_*(Y_P),\qquad
          L_*=\ker(D_*\longrightarrow C_*(Y)),
$$
where the arrow forgets the pencil. This arrow is onto in each degree. Each $Y_P$ has zero positive homology. Cone a finite cycle at a pair in a fibre outside the finitely many fibres used. In degree at least three $L_*=0$ by uniqueness.

Define $S$ on ordered nontrivial switches with the sign of permutations and with the two orientations opposite. Equivalently a generator specifies an oriented three-vertex simplex $[X_1,X_2,X_3]$ and an ordering of its two distinct completion parameters $m,n$. It maps to the difference of those two marked triangles in $D_2$. This identifies $S$ with $L_2$, including the case of one double solution, where there is no difference. The marked-pair space $C$ of [QUARTIC-SWITCH §6](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair) before imposing translations and inversion is precisely $D_1$. For two vertices $Y_1,Y_2$ with sums $y_1,y_2$ on the pencil of sum $m$, the parameter in that notation is $y_1+y_2-m$. The two completed divisors determine the pencil.

Under these identifications the map $d:S\to D_1$ is $\rho$. Indeed deleting position $i$ on the $m$ side gives the parameter $n-p_i$ on the remaining pair, and the $n$ side gives $m-p_i$ with opposite coefficient. Forgetting the choices within the three fibres in $D_2$ gives $\delta$ on $S$. We have
$$
                 H_3(Y)\simeq H_2(L_*)=\ker\rho .              \tag{2}
$$
This is the connecting isomorphism since $H_2(D_*)=H_3(D_*)=0$. Also $H_j(Y)=0$ for $j\ge4$.

**Constructing the cycle.** Take $h\in\ker\rho$. As a difference of marked triangles it is a cycle in $D_2$. Cone at a fresh fibre separately on each pencil. This gives a finite $u\in D_3$ with $du=h$. Forget the pencils to obtain a three-cycle $z$ in $Y$. Any two choices differ by a boundary there. Conversely, lift any three-cycle $z$ uniquely to $D_3$ using the pencil of each tetrahedron and take its differential. This gives the inverse construction on classes in (2). It includes tetrahedra with a trivial switch on one or more faces.

**Quartics.** Send an oriented pentad to its simplicial boundary in $Y$. Apply (2). Each deleted pair of positions now contributes the difference of the two completions of the remaining three pairs. This defines $\theta$, with precisely the switch signs of [the quartic lift](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair) up to the overall choice of pentad orientation. The homology sequence of $(X,Y)$ gives (1). In particular $h=\theta w$ holds exactly when the corresponding $z$ bounds in $X$. From a filling one reads $w$ by retaining just the pentads. Conversely one can obtain a filling from $w$ by subtracting its boundary from $z$ and coning the resulting cycles on their individual pencils.

## 3. Translation and sign

Let $T=E(\overline{\mathbb Q})$ act by simultaneous translation. Write $F(B)=(B_T)^-$ for translation coinvariants followed by odd projection under inversion. Equivalently take coinvariants by the group generated by translations and inversion after twisting by the character that negates inversion. We claim (1) holds using $F$ on the generating chain spaces throughout, in particular with $H_j(F(C_*(X)))$ and $\ker(F(\rho))$.

The sequence $0\to L_*\to D_*\to C_*(Y)\to0$ admits equivariant degreewise sections. For each orbit of simplices pick a representative and one pencil. Average that choice over the stabilizer of the underlying unordered simplex, keeping the oriented simplex fixed in every term. The stabilizer is finite since it permutes a finite nonempty set of points and each element is determined by the image of one point and its linear sign. This average respects the orientation character, so it extends equivariantly to the orbit. Thus the sequence stays exact in every degree under $F$. The relative sequence of $(X,Y)$ is split degreewise by separating off pentads and also stays exact.

For $F(D_*)$, choose one representative from each orbit of pencils. In each summand take coinvariants by the pencil stabilizer with the indicated sign. That stabilizer is finite since its translation subgroup preserves a degree-three line bundle and lies in $E[3]$. Signed averaging gives a literal cycle at each representative, which can be coned there and the result projected back. This gives the same positive-degree vanishing as in §2. Both connecting arguments therefore work, and so do the finite constructions. This does not require the coinvariant functor to be exact on arbitrary translation modules.

## 4. The quotient relevant to generation

Work in the odd translation quotient of §3. Abbreviate $H=H_3(F(C_*(X)))$ and $N=\ker\rho\cap\ker\delta$. Denote the map of (1) by $a:\ker\rho\to H$. Write $q$ for forgetting the two marks in $C$, and take
$$
 K=\ker\partial\cap\operatorname{im}\delta,\qquad
 R_5=\operatorname{im}(\delta\theta).
$$
These are the [four-fibre test space](CLOSURE.md#2-what-would-close-the-elliptic-case) and its subspace from quartics. There is a short exact sequence
$$
 0\longrightarrow H/a(N)\longrightarrow K/R_5
 \longrightarrow
 \frac{\ker q\cap\operatorname{im}\rho}{\rho(\ker\delta)}
 \longrightarrow 0 .                                           \tag{3}
$$

For the right map choose $h$ with $\delta h=b$ and take $[\rho h]$. This is independent of the lift and of quartic terms by $\rho\theta=0$. The identity $q\rho=\partial\delta$ proves surjectivity onto the stated target. Its kernel is $\delta(\ker\rho)/R_5$. By (1) this is $H/a(N)$, with the left arrow given by $a(h)\mapsto[\delta h]$ for $h\in\ker\rho$.

This splits the proof obligation into two tests.

- **First test.** Obtain a lift of $b$ closed on the marked-pair rows. The last quotient in (3) measures the failure of this step.
- **Second test.** Use the tetrahedra of §2 on this lift. Bound their sum in $X$, allowing addition of the cycles arising from $N$. A solution to this ordinary simplicial problem supplies simultaneous quartic coefficients on every link.

The second test is unchanged if one replaces the lift by any other one passing the first test. The distinction between $H$ and $H/a(N)$ matters even though their representatives use the same simplices. No vanishing of either end of (3) is assumed.

**Update.** There are [locally finite solutions](COMPANIONS.md#4-all-equations-with-locally-finite-sums) of both tests. For finite lifts passing the first test, [the height argument](HIGH-SWITCHES.md) reduces the second to bounded grades, allowing changes in $N$. The finite sequence (3) still requires finite preimages.

## 5. A nonzero obstruction for a fixed choice of switch lift

**The distinction in (3) is necessary.** Write $V=E(\overline{\mathbb Q})\otimes_{\mathbb Z}\mathbb Q$. In the odd translation quotient there is a surjection
$$
              a(N)\longrightarrow \bigwedge^3 V                 \tag{4}
$$
induced by a volume map on $H$. Thus even a lift of the zero input can satisfy the full marked-pair conditions and fail to be a sum of quartic lifts. This obstruction disappears on passing to $H/a(N)$.

**Volume.** Write point labels also for their images in $V$. Evaluate a tetrahedron by
$$
       (p_2-p_1)\wedge(p_3-p_1)\wedge(p_4-p_1).
$$
This is alternating, unchanged by translation and odd under inversion. It kills every five-boundary by double deletion, since it is the ordinary deletion evaluated by the wedge of three pair sums before taking coinvariants. Denote the induced map on $H$ by $v$.

On a marked triangle with pencil sum $m$ put
$$
               B_m=\bigwedge_{i=1}^3(p_i-2m/3).
$$
This too is translation invariant and odd under inversion. Deletion on a marked tetrahedron followed by $B_m$ gives its volume, since shifting all four labels by $-2m/3$ leaves their differences unchanged. Hence $v(a(h))$ for $h\in\ker\rho$ is computed by evaluating $B_m$ on the marked triangles of §2. For the switch with first marks $r_i=m-p_i$ put
$$
                  x_i=r_i-m/3,\qquad w=x_1\wedge x_2\wedge x_3 .
$$
On this end $B_m=-w$. The other end has $n-m=-\sum_i x_i$. Thus the three new centred marks are $x_i-\frac23\sum_j x_j$. This linear transformation of three slots is the identity on the sum-zero plane and negation on the diagonal, so the new wedge is $-w$. The contribution from the difference of the two ends is therefore $-2w$. A trivial switch has $w=0$.

**A family of lifts.** Take any actual triple of fibres with the three slots in each row ordered, allowing repetitions. Close this array under all slot replacements of [QUARTIC-SWITCH §4](QUARTIC-SWITCH.md#4-extending-a-switch-by-a-fresh-fourth-mark), keeping the new points in their old slots and identifying simultaneous translations. The orbit is finite by [the finite switch argument](QUARTIC-SWITCH.md#5-an-explicit-projection-on-triples), since introducing orders adds only finitely many possibilities per vertex. Let $I$ index all arrays in this finite orbit, each with all choices of one slot in each row. The operation of switching the chosen slots and keeping their positions is an involution of $I$.

Let $W$ be the span of the resulting $w_i$ for $i\in I$. For $\lambda\in W^*$ form the finite sum
$$
           h_\lambda=\sum_{i\in I}\lambda(w_i)\,s_i ,
$$
where $s_i$ is the switch with the indicated first end, and a trivial switch denotes zero. In the marked-triangle expansion the sum of the second ends with their negative coefficients is identical to the first-end sum, by the involution and the sign change of $w_i$. Thus the full expansion is twice the first-end sum. For each fixed array and each fixed choice on two rows, the sum of the three possible centred marks on the remaining row is zero. Consequently the three weights sum to zero. This proves $\rho h_\lambda=0$ since deleting that row retains only the array's pencil and the two other choices. It also proves $\delta h_\lambda=0$ by forgetting the choices. These arguments apply before forgetting the slot orders in the indexing sum and still hold with coincident points.

Now
$$
           v(a(h_\lambda))=-2\sum_{i\in I}\lambda(w_i)w_i .
$$
The map from $W^*$ to $W$ on the right is onto. In fact applying $\lambda$ to its value gives $-2\sum_i\lambda(w_i)^2$, which vanishes over the rationals only for $\lambda=0$. The spaces have equal finite dimension.

To realize any nonzero elementary wedge of point labels, take these points as the marks on a plane cubic in $|3[0]|$. They are distinct. Project from a point outside the cubic and the lines through any two marks. This gives a pencil of sum zero with three distinct fibres at these points. Its orbit includes the required wedge. Such wedges span $\bigwedge^3 V$, proving (4). The argument gives a finite correction cancelling the volume of any given $h$ without changing its output. Indeed the volume is already a finite sum of $w_i$ from its switches. Use the displayed linear solve on their orbits. This normalization alone need not make $a(h)$ zero.

**Nontriviality.** Here $V$ has infinite dimension. For completeness choose a number field $L$ containing the coordinates of any previously chosen points and a model $y^2=f(x)$ with $f$ monic cubic split over $L$ and with simple roots. There are only finitely many torsion points of degree at most two over $L$. At two good primes of different residue characteristics, [Silverman VII.3.1](https://www.math.ens.psl.eu/~benoist/refs/Silverman.pdf#page=208) injects the respective prime-to-characteristic torsion under reduction. Residue field degrees over the two fixed residue fields are at most two, giving a uniform bound on the order by combining both reductions. The corresponding bounded-order torsion set is finite.

At an odd prime with the three roots integral and distinct modulo that prime, take $x$ differing from the first root by an element of valuation one. Infinitely many such $x$ exist and $f(x)$ has valuation one. Choose a nontorsion point among these quadratic points. The nontrivial automorphism of its quadratic extension negates it while fixing the previous points. Its image in $V$ therefore lies outside their span. This proves the assertion by iteration.

## 6. What remains after cancelling volume

Use $H_j(X)$ for homology **before** dividing by translations in this section. The following exact sequence distinguishes two possible sources of a remaining class.
$$
 0\longrightarrow
 \operatorname{coker}\!\left(
    d_2:H_2(T,H_2(X))^-\longrightarrow (H_3(X)_T)^-
 \right)
 \longrightarrow \ker v
 \longrightarrow H_1(T,H_2(X))^-\longrightarrow 0 .             \tag{5}
$$
In particular, once $v$ is zero, the right term detects precisely the obstruction to representing the class by a three-cycle already closed before translation. Equation (4) gives
$$
                 H/a(N)\simeq\ker v\,/\,(\ker v\cap a(N)).
$$
Thus the two terms in (5) need only be dealt with modulo the remaining changes of lift.

**Proof.** $X$ is connected and $H_1(X)=0$. Any finite set of vertices has a common neighbour by choosing a new pair disjoint from all of them and of a different sum from each. Each old edge in the set forms a triangle with that neighbour by §1, so a finite one-cycle can be coned. Each chain module is a sum of modules induced from the orientation characters of finite translation stabilizers, and is projective by averaging over these stabilizers. The bar filtration as in [COINVARIANTS §1](COINVARIANTS.md#1-the-action-on-derived-coinvariants) therefore gives
$$
 E^2_{p,q}=H_p(T,H_q(X))^-\Longrightarrow H_{p+q}(F(C_*(X))),
 \qquad d_r:(p,q)\longmapsto(p-r,q+r-1).
$$
Indeed computing first in bar degree leaves ordinary coinvariants in degree zero only, and the odd projection is exact. Computing first in simplicial degree gives the displayed page. This use of the bar filtration is independent of the cubical comparison there.

The edge to $H_3(T,\mathbb Q)^-=\bigwedge^3 V$ agrees with $v$ up to a nonzero scalar. To check this, include $X$ in the full simplex on the same vertex set. Its chain complex resolves the trivial module by projectives, and the inclusion induces the identity on the zero row of the displayed page. The full simplex has only that row, so the resulting map on homology gives the edge. For a fixed pair $U$, the usual map from the bar resolution to this simplex sends increments $b,c,d$ to the four vertices
$$
                   U,\quad U+b,\quad U+b+c,\quad U+b+c+d ,
$$
where addition translates both points of the pair. This map, with repeated vertices giving zero, commutes with deletion and lifts the identity on augmentations. On the antisymmetrization over the three increments the volume is $2^3\cdot 3!\, b\wedge c\wedge d$ in $V$. Such bar cycles represent the elementary exterior generators by passage to finitely generated subgroups. This verifies the identification. By (4) the edge is onto.

The kernel has filtration pieces at $(0,3)$ and $(1,2)$, since the row $q=1$ vanishes. At $(1,2)$ there is no outgoing differential. The only possible incoming arrows come from $(3,1)$ and $(4,0)$, both zero on the odd part since inversion on $\bigwedge^4 V$ is even. At $(0,3)$ only the indicated $d_2$ can enter for the same reasons. The zero-column edge is induced by closed simplicial chains projected to the quotient. This gives (5).
