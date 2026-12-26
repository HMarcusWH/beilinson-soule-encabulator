# Cancelling the mixed tensor and reducing to cubic functions

26 December 2026 · Research proof for review · [Label complex](FINITE-COMPANIONS.md) · [Marked pairs](MARKED-PAIRS.md) · [Exact replay](elliptic_lift.py)

Work over $k=\overline{\mathbb Q}$ with $T=E(k)$ and the signed rational chain spaces in [the finite companion calculation](FINITE-COMPANIONS.md#1-labelled-lists). Put $T_{\mathbb Q}=T\otimes_{\mathbb Z}\mathbb Q$ and write $[c]$ additively for a multiplicative class in $k^\times_{\mathbb Q}$ or $\mathbb C^\times_{\mathbb Q}$. All sums are finite.

**Theorem.** For the mixed tensor $\Phi$ and the symmetric rectangle subspace $H_0$ of [§§3–6](FINITE-COMPANIONS.md#3-the-finite-first-test),
$$
               \Phi(H_0)=T_{\mathbb Q}\otimes_{\mathbb Q} k^\times_{\mathbb Q}.
                                                               \tag{1}
$$
In particular $\Phi(H')/\Phi(H_0)=0$. Every first-test input has an unrestricted labelled filling after rectangle corrections. Its residual class is a sum of boundaries of lists with one distinguished double point, interpolated by degree-three functions in a **common** degree-three linear system. The first test requires replacing the sum by degree-two fillings modulo rectangles. Equation (1) settles the tensor part of that test.

## 1. A loop with arbitrary evaluation points

Use the comparison construction of [MARKED-PAIRS §4.2](MARKED-PAIRS.md#42-twelve-rectangles-suffice). Take points $t,u,v,a,b$. For a step $p\to q$ in the loop $t,u,v,t$ use the triangle at $p$ on $a,b,p-q$ minus the triangle at $q$ on $a,b,q-p$. Complete the first with $2p+q-a-b$ and the second with $2q+p-a-b$. Each triangle uses half the sum of the three rectangular circuits
$$
          (x,y,z,d),\quad (y,z,x,d),\quad (z,x,y,d).
$$
Here a circuit uses the four successive edges including the return. The edges through $d$ cancel by skew symmetry. Include the exchanged rectangle each time. This gives 18 symmetric rectangles with coefficients $\pm1/2$. Their total residual image is zero by the comparison identity and telescoping. Thus the sum belongs to $R_0$ and its class to $H_0$.

Embed $k$ in $\mathbb C$. Use additive lifts of the five points to the covering plane and form all other arguments as the specified linear combinations upstairs. Put
$$
                         L(z)=[\sigma(z)] .
$$
In this section the second factor is $\mathbb C^\times_{\mathbb Q}$. In particular $L(-z)=L(z)$, since $[-1]=0$. We never treat $L$ as periodic.

The calculation of [FINITE-COMPANIONS §7](FINITE-COMPANIONS.md#7-a-nonzero-rectangle-tensor) works with this $L$. Here are details of the change of coefficients. Normalize the functions on two simple poles with residues $1,-1$ in the uniformizing differential, and on a double pole by the leading coefficient. The values of
$$
                \Omega=\sum_{y=b,c}(y-a)\otimes[f_U(y)-f_U(a)]
$$
on the ordered markings there omit terms with $y=a$. They are well-defined since translation and inversion change the normalizations by at most sign and additive constant. On stars the normalization cancels by the sum of the three differences of points. Hence $\Omega/6$ on the cycle computes the scalar extension of $\Phi$. In the rectangle with rows $\{0,a,c\}$ and $\{p,p-b,p-d\}$ use the difference formula of that section. Its sign disappears in $[\cdot]$. The equality $a+b+c+d=3p$ holds upstairs, so replacing complementary arguments by negatives introduces no period. In particular the quotient of the two differences on the second row has class
$$
 C=L(a)-L(c)+\sum_{z=p,p-b,p-d}\big(L(z-c)-L(z-a)\big).
$$
The exchanged expression $C'$ swaps $(a,c)$ with $(b,d)$. The contribution to $\Omega/6$ is $((d-b)\otimes C+(a-c)\otimes C')/2$.

Equivalently it is $-1/2$ times the circuit sum of
$$
 D_p(x,y)=y\otimes(L(x)-L(p-x))-x\otimes(L(y)-L(p-y))
              +(y-x)\otimes(L(2p-x-y)-L(p-x-y)).
$$
The four-term expansion uses only the evenness just checked. Form the difference $\Delta(p,q;x)=D_p(x,p-q)-D_q(x,q-p)$. For **arbitrary** $x$, expansion gives
$$
\begin{aligned}
 \Delta(p,q;x)={}&2(p-q)\otimes
     \big(L(x)+L(p+q-x)-L(p-x)-L(q-x)\big)\\
       &+x\otimes\big(L(q)-L(p)+L(q-x)-L(p-x)\big).
\end{aligned}
$$
The second line telescopes over the three steps. The terms $D_p(a,b)-D_q(a,b)$ telescope as well. The full answer is
$$
          \tfrac12\sum_{p\to q}\big(\Delta(p,q;a)-\Delta(p,q;b)\big).
$$

Now take only $u,v$ torsion. The formula becomes
$$
                    t\otimes[F(a)/F(b)],\qquad
 F(z)=\frac{\sigma(t+u-z)\sigma(v-z)}
           {\sigma(t+v-z)\sigma(u-z)}.                           \tag{2}
$$
In particular, making $a,b$ torsion is unnecessary. The unrestricted choice of $a,b$ will supply the full multiplicative factor.

## 2. Prescribing a scalar

Fix any nontorsion $t$. Choose distinct torsion points $u,v$ so that all the genericity requirements independent of $a,b$ hold. The exclusions in §1 are the disjointness and distinctness conditions on the rows, unequal residual sums and nonvanishing of sigma arguments. They are nonzero integral linear forms in the five points. This follows by substitution in the two displayed four-tuples of the comparison, or by the replay below. Forms in $t$ alone cannot vanish. Each other condition independent of $a,b$ removes a proper closed subset of $E^2$ for $(u,v)$, and torsion pairs are Zariski dense. Next choose $b$ avoiding the finite exclusions independent of $a$, including the support of the divisor below. Only finitely many $a$ are excluded since a nonzero multiplication map has finite kernel.

The sums of the shifts in the numerator and denominator of (2) agree upstairs. Thus $F$ is elliptic by the [sigma transformation law, DLMF 23.2.15](https://dlmf.nist.gov/23.2.E15). Its divisor on $E$ is
$$
                    [t+u]+[v]-[t+v]-[u].
$$
In this divisor brackets denote points. The divisor is nonzero and principal over $k$ by the elliptic sum criterion. Take a rational function over $k$ with that divisor and divide it by its value at $b$. On the complex torus it equals $F(z)/F(b)$ because their quotient has trivial divisor and takes value one at $b$.

This nonconstant morphism to $\mathbb P^1$ is surjective, and the points over any $k$-value are algebraic. Excluding the finite bad set of arguments therefore still realizes all but finitely many scalars in $k^\times$. For any $c\in k^\times$ take $s$ so that both $cs$ and $s$ are realized. Subtract the loop for $s$ from the loop for $cs$. It realizes $t\otimes[c]$ using at most **36 symmetric rectangles**. The equality descends unchanged from the complex multiplicative group, since rationalizing the inclusion and tensoring with $T_{\mathbb Q}$ are exact. These tensors span, proving (1).

This is a finite construction over algebraic numbers. For instance one can enumerate torsion points and algebraic inputs avoiding the finite exclusions, then solve the two fibre equations for the normalized rational function. One can try successive $s$ and test for allowed points in each fibre. No decision procedure for the full multiplicative group modulo torsion is needed to cancel a tensor given as a sum of pure tensors.

## 3. Every four-list is interpolable

We prove $C^{(2)}_4=C^{\rm all}_4$. Consider a nonzero generator before taking the signed quotient. Its length-four divisor $Z$ is reduced or has one double point. The labels on every subscheme of length two are nonconstant, by the distinct values and nonzero derivatives. Use the residue functional $\phi$ on $H^0(\mathcal O(Z))$ of [FINITE-COMPANIONS §2](FINITE-COMPANIONS.md#2-pencils-and-companions-from-labels). Its projective point $P$ lies on the hyperplane of the section $1$, which cuts out $Z$ in the embedding by $|\mathcal O(Z)|$ in $\mathbb P^3$. Riemann–Roch gives separation of length-two subschemes.

For $D\le Z$ of length one or two the restriction of $\phi$ to $H^0(\mathcal O(Z-D))$ is the residue functional for the remaining labels on $Z-D$, hence nonzero. Thus $P$ cannot lie in the span of $D$. In particular it lies off the curve.

Some secant or tangent line through $P$ spans a length-two divisor $U$ on $E$. Otherwise projection from $P$ would separate points and tangent vectors, giving a [closed immersion](https://stacks.math.columbia.edu/tag/0E8R) as a smooth plane quartic. Its [genus would be three](https://stacks.math.columbia.edu/tag/0BYA), impossible. If $U$ met $Z$, its line would contain $P$ and a point of $Z$, hence be contained in the hyperplane of $1$. Then $U\le Z$ scheme-theoretically, contrary to the span exclusion. Thus $U$ misses $Z$.

Now $\phi$ annihilates $H^0(\mathcal O(Z-U))$ since $P$ lies on that line. The same is true of the residue functional of any degree-two function $f_U$ with poles $U$, by the residue theorem applied after multiplying a section by $f_U$. Both functionals annihilate $1$ as well. The section subspace plus $k\cdot1$ has dimension three in dimension four. Its annihilator is a line. The functional from $f_U$ is nonzero since no fibre contains $Z$. It is proportional to $\phi$, proving affine agreement, derivatives included.

There are at most two such pole divisors. For distinct realizations $U,V$, their sums satisfy $s(U)+s(V)=s(Z)$ and $s(U)\ne s(V)$ by [the four-entry argument](FINITE-COMPANIONS.md#2-pencils-and-companions-from-labels). A third realization would have the same sum as the second, impossible for two distinct ones. This also gives a finite interpolation test by solving the secant equations.

## 4. A single varying derivative

Let $\gamma$ represent a first-test class in $H'$. Use (1) to subtract an element of $H_0$ with the same tensor, leaving the marked error $j\ell$ unchanged when using representatives in $R_0$. By [the mixed homology calculation](FINITE-COMPANIONS.md#5-computing-the-mixed-tensor) the corrected cycle bounds a finite chain $D$ in $C^{\rm all}_5$. Existence also gives a terminating search for $D$ by enumerating finite rational chains. Equality in the signed list spaces can be tested orbit by orbit. There are finitely many candidate permutations and signs, and translation and affine changes are determined on matching the entries. Impose the diagonal relation by finite linear algebra.

By §3 every term of $dD$ separately comes from a degree-two function, even before collecting terms. Write $\beta(S)$ for the class in $H_4(C^{(2)})$ of the boundary of a single unrestricted five-list $S$. A list which itself interpolates by a degree-two function gives zero. We now reduce to a family with fixed positions and just one possibly incorrect first derivative relative to its interpolant.

**Duplicate the distinguished point.** If the five points are distinct, insert a copy of the distinguished point immediately after it, with the same label and any nonzero derivative. In the boundary of this six-list deletion of the distinguished entry contributes zero. Deletion of its copy restores the original list with a sign. All four other deletions have a distinguished double point. Applying $d$ again expresses the original $\beta$ as the signed sum of the four double terms. A nonzero list already having a repetition must distinguish one copy by alternation. Move that copy to the first place with its sign.

Translate the double point to $0$, set its label to zero and normalize its derivative to a fixed nonzero covector $\omega_0$ by scalar multiplication. Write the three other labelled points as $x,y,z$, suppressing their scalar labels. By §3 there is a degree-two function $f$ with the specified values on $0,x,y,z$. Affine adjustment makes the values literal. Only its derivative at $0$ may be wrong.

**Fix one more point simultaneously.** For the whole finite family choose a common torsion point $w$ off all supports and pole sets, with $f(w)$ distinct from all four values for each chosen $f$. These exclude finitely many points. Use $w$ as the sixth entry with label $f(w)$. In the second boundary of the list $[0,0,x,y,z,w\mid 1]$ the term from deleting the second zero bounds already in $C^{(2)}$, since $f$ supplies all five values. Thus, writing $\beta_f$ for the double list with the imposed derivative and values from $f$,
$$
 \beta_f(x,y,z)=\beta_f(y,z,w)-\beta_f(x,z,w)+\beta_f(x,y,w).
                                                               \tag{3}
$$
This step would fail for a free sixth label. The face deleting the copy of the distinguished point must be accounted for.

We may ensure that each new ordinary four-tuple has an interpolant unramified at $0$. If $f$ is ramified there its pole sum is zero. Choose $w$ also to make the sum of each new four-tuple nonzero. The [companion construction](MARKED-PAIRS.md#2-one-row-changes-and-companions) then gives the other realization with nonzero pole sum. Adjust it affinely to the same values. Its derivative at $0$ is nonzero. Hence each surviving generator is represented by the difference of the boundaries for two nonzero choices of derivative, one of them the actual derivative of this interpolant. The ordinary face cancels literally in this difference.

In particular each original summand of $D$ costs at most twelve generators with the same three point positions $0,0,w$. The label of $w$ may vary. Each generator lies in $\ker\Phi$, but only the **total** is required to meet the extra input constraint of $H'$. Individual generators need not satisfy that constraint.

## 5. A common cubic system and the limit of termwise interpolation

For any finite collection of these five-lists that do not already interpolate in degree two, one degree-three line bundle $M$ can serve all of them. For each divisor $Z$ of length five and each point $P$ of it, exclude
$$
                       M\simeq \mathcal O(U+[P])
$$
for the at most two realizations $U$ of the remaining length-four data in §3. Choose $M$ off that finite set in $\operatorname{Pic}^3(E)$.

For the label function $\lambda$ on $Z$ solve
$$
         (g,h)\in H^0(M)^2,\qquad g|_Z=\lambda h|_Z .
$$
Riemann–Roch gives six variables and five equations. For a nonzero solution $h$ cannot vanish identically, by degree. Proportional sections would make the labels constant on the residual scheme after removing the zeros of $h$ on $Z$. Its length is at least two, impossible. Independent sections have common divisor of degree at most one since degree-one line bundles have just one independent section. A common point outside $Z$ would give degree-two interpolation of all five entries. A common point $P$ on $Z$ would give degree-two interpolation of $Z-[P]$ with bundle $M(-P)$, which was excluded. The latter cancellation works also in a double jet by dividing the local congruence by one uniformizer. Thus $h$ is nonzero everywhere on $Z$ and $g/h$ is a degree-three function with the prescribed data.

Degree two really can fail on a single list. Fix distinct $0,x,y,w$ and distinct labels with value zero at $0$. There are at most two degree-two functions taking these exact values by §3 and affine normalization. Pick a nonzero derivative at $0$ different from both candidates. This double list cannot interpolate in degree two. This observation does **not** show its boundary class is nonzero.

**Remaining condition.** In [the exact sequence](FINITE-COMPANIONS.md#6-what-remains-with-finite-support) only
$$
                (H'\cap\ker\Phi)/(H_0\cap\ker\Phi)
$$
remains for the first test. We have given representatives as sums of the derivative differences of §4 with the cubic realizations above. A finite decomposition into degree-two boundaries and rectangle corrections for those sums would complete the first test. The [second test](PAIR-COMPLEX.md#4-the-quotient-relevant-to-generation) is independent of this calculation.

## 6. Reproduction

From the repository root run

    .venv/bin/python -B roadmap/elliptic_lift.py
    .venv/bin/python -B roadmap/elliptic_lift.py --engine

The [replay](elliptic_lift.py) expands the original ordered markings in both orders. It checks zero residual total, failure on deleting any one rectangle and the complete formal sigma identity before and after the torsion projection. The residual matrix on 18 columns has rank 17. Appending the formal sigma rows raises it to 18. The optional Encabulator calculation checks both ranks over the rationals. These ranks concern formal arguments modulo sign. The geometric conclusions use the proofs in §§1–5.
