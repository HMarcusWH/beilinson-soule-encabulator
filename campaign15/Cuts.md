# A strict reduction at three boundary rows

This is a research proof for review. The classification of short exterior relations below is separate from the five-column computation. All chains and vector spaces use rational coefficients. Write $k$ for the algebraic constants in a characteristic-zero field $E$ and put

$$
 V=(E^\times/k^\times)\otimes_{\mathbb Z}\mathbb Q,\qquad
 \delta[f]=\bar f\wedge\overline{1-f}\in\bigwedge^2V.
$$

The map respects the six signs of a four-class and vanishes on algebraic rows. It kills every five-word boundary by the [five-term calculation](../campaign13/Endpoints.md#1-signs-and-specialization).

**Claim.** A nonzero sum of at most three distinct transcendental four-classes in $\ker\delta$ has exactly three terms. It is a multiple of the boundary of one of
$$
 [\infty,0,1,x,1-x],\qquad [\infty,0,1,x,1/(1-x)]
$$
for a transcendental $x$ in the original field. In particular no extension of the input field is needed to split a cycle at such a boundary.

## 1. A common multiplicative function

The plane of $f$ is spanned by $\bar f,\overline{1-f}$. It has dimension two by transcendence. Two equal planes give the same four-class up to sign. Here are details. In the equal-plane case choose a nonzero common vector and clear denominators to represent it by $u$, a nonconstant monomial in $f,1-f$ and also in $g,1-g$ up to algebraic factors. The rationalization causes no problem, since an element of $E$ with a power in $k$ is algebraic. Each function is algebraic over $k(u)$. Take the derivation $D=u\,d/du$ on this finite separable extension.

In either plane choose one of the two generators independent of $\bar u$. For $u=c f^r(1-f)^s$ with $s\ne0$ use
$$
 D\log f=\frac{1-f}{r-(r+s)f}.
$$
For $s=0$ use $D\log(1-f)=-f/(r(1-f))$. Here $D\log v$ means $D(v)/v$. These expressions are nonconstant Möbius functions. Equality of planes says the two chosen logarithmic derivatives differ by an invertible affine change, since $D\log u=1$. Hence $g$ is a Möbius function of $f$. Both $g$ and $1-g$ have divisors supported at $0,1,\infty$ in $k(f)$, as seen by clearing powers in the plane equality. The transformation permutes the anchors. This proves the assertion and excludes relations of length one or two.

For three different rows the three bivectors have a relation with all coefficients nonzero. Wedge the expression for the third with itself. The first and second bivectors have wedge zero, so their planes meet in a line. As the third bivector is a linear combination of those two, it also contains this line as a factor. Clear denominators in that common line to obtain the **same** nonconstant $u$ for all three planes. The three chosen logarithmic derivatives thus have a linear combination with all coefficients nonzero equal to a constant. Indeed write each bivector as a nonzero multiple of $\bar u\wedge\bar v_i$ and then apply $D\log$ to the resulting linear relation modulo $\bar u$.

Permuting the anchors of each $f$ gives exactly two possible forms for $u$ according as its orders on the three anchors have support two or three:
$$
 u=c f^m,\quad m>0,\qquad\text{or}\qquad
 u=c\big(f^a(1-f)^b\big)^{\epsilon m},
 \quad a,b,m>0,\quad\gcd(a,b)=1,\quad \epsilon=\pm1.
$$
In the second form move the unique anchor of opposite sign to infinity, and take $v=f$. In the first take $v=1-f$.

## 2. Three power maps

Pass temporarily to algebraically closed constants and put $t^N=u$ for $N$ divisible by all $m$. In the first form $f_i=c_i t^{h_i}$ with $h_i=N/m_i>0$. If all three are in this form, the relation modulo $\bar u$ gives a nontrivial product of powers of $1-f_i$ equal to a constant times a power of $t$. All three exponents are nonzero after clearing denominators. At zero each factor has value 1, so that product is 1.

The three sets of roots of $1-f_i$ are distinct cosets of finite root-of-unity groups. The sum of the three weighted indicator functions is zero by divisors. No point can belong to just one set. A triple point and a double point together would force some coefficient zero. Triple points alone would give identical sets. All three kinds of double point cannot occur, since the three pairwise sums of coefficients cannot all vanish. Hence one coset is the disjoint union of the other two. Each smaller coset has size at most half the large one, by divisibility. Both therefore have half the size. The functions are $r,-r,r^2$ in some order, by comparing the roots and the value of $1-f_i$ at zero.

For $x=r/(1+r)$ the first displayed word has boundary $[r^2]-2[r]-2[-r]$. This is a relation with precisely those three rows. The kernel on them is one-dimensional by §1, so it gives the required multiple. Here $r$ was one of the transformed input functions.

## 3. Comparing the other covers

For clarity, we detail the monodromy step. Only a finite function field over $k(u)$ is involved. Embed the algebraic constants in $\mathbb C$ and realize these finitely many functions simultaneously as germs of algebraic functions of $u$ away from branch values. This is possible by choosing a branch of a primitive element and using its rational expressions for the functions. Identities of germs pull back under this field embedding. The finite permutation action by continuing branches around loops is the usual [monodromy of covers](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/pierre_debes/A29b-Hurwitz_english.pdf#page=3). In particular local degree $e$ gives an $e$-cycle by the local power coordinate.

Consider $p(s)=s^a(1-s)^b$, with $n=a+b$. The only finite nonzero critical value is $p(a/n)$, from a simple critical point. Its permutation is a transposition. Over zero the two cycles have lengths $a,b$, and over infinity there is one $n$-cycle. The transposition joins the two sets of sheets at zero. Indeed over a real value between zero and the critical value the two real roots in $(0,1)$ approach 0 and 1 at the lower end and meet at the upper end.

The same full symmetric group acts on the $n$ branches after replacing the argument of $p^{-1}$ by $\lambda t^{q}$ for any nonzero integer $q$. Conjugate the critical loop by arbitrary powers of the loop about zero. Each conjugated loop has zero winding about zero, hence lifts to a closed loop for the power map. Coprimality of $a,b$ makes the resulting transpositions join **every** pair across the two sets. These transpositions generate $S_n$. Removing additional finitely many branch values for other functions does not change this image, since loops can avoid those points.

Work first over $t^N=u$ as in §2. For each second-form function take all branches of $D\log f$. On them this derivative is the same invertible Möbius function of the corresponding root, so the $n$ values are distinct. Center each by subtracting the mean over the branches. Their complex span is the standard $(n-1)$-dimensional representation of $S_n$ pulled back to the simultaneous finite monodromy group. Indeed sending the centered permutation vectors to these functions is nonzero and equivariant. The sum-zero representation is irreducible, since subtracting a transposed vector from a vector with unequal entries produces a nonzero coordinate difference. Its orbit spans the space. The only relation among all $n$ centered values is their sum.

Apply the identity minus the finite group average to the derivative relation from §1. Power-map terms disappear over $t$. Every second-form term contributes a nonzero centered value. Thus there cannot be just one such term. With two or three, the representations must all be isomorphic. Over $\mathbb C$ one obtains invariant complements by averaging a Hermitian form, and a type occurring just once could not cancel. This argument uses only the finite-dimensional span of the finitely many branches.

In particular the nonzero finite branch sets over $t$ coincide. A small loop there acts nontrivially on the centered representation exactly at a critical preimage, as a transposition. For $p(f)=\lambda t^{\epsilon N/m}$ there are $N/m$ such points. Consequently the second-form terms have the same $m$.

There cannot be exactly two second-form terms. Their centered values would be proportional. Their means are constants, since the product of the $n$ roots is a constant times $t^{\epsilon N/m}$ and we use $D=u\,d/du$. Thus the original derivatives are affinely related, so the two functions are Möbius transforms of one another. The zeros and poles of the common $u$ recover all three anchors for both. They would represent the same row. This also excludes a mixed triple without assuming the power-map term descends to a smaller base.

We are left with three second-form terms. Repeat the averaging argument **over $w$ with $w^m=u$**, now the same for all three. The primitive covers take the form $p(f)=\lambda w^{\epsilon}$. The standard representations are again isomorphic. Their characters on powers of a loop determine the cycle lengths of that loop on the sheets. Add 1 to the trace to get the number of fixed points and recover the number of cycles of length $j$ in increasing order from the counts for the $j$-th powers. The permutations at zero and infinity therefore determine $\epsilon$ and $\{a,b\}$, since one end has one cycle and the other has two, including cycles of length 1. After interchanging 0 and 1 we have the same polynomial $p$. The common nonzero critical preimage fixes $\lambda$ as well.

The three functions are now distinct roots of the **same** equation, and the same formula computes their derivatives. By the unique relation among the centered values, three distinct branches can be dependent only for $n=3$. Take $a=2,b=1$ after swapping anchors if necessary. Write the three roots of $s^2(1-s)=\lambda w^\epsilon$ as $s_1,s_2,s_3$. Setting $x=s_2/(s_1+s_2)$ gives

$$
 (s_1,s_2,s_3)=\frac{(1-x,\ x,\ x(x-1))}{x^2-x+1}.
$$

Indeed their sum is 1 and their second elementary symmetric function is zero. The sum $s_1+s_2$ cannot vanish since the roots are nonzero. Deletion of $[\infty,0,1,x,1/(1-x)]$ gives $[s_1]+[s_2]+[s_3]$ with the signed transformations. Again the kernel is one-dimensional. The only choices used to get $x$ from the original terms are permutations of anchors and rational operations on roots **already present**. This returns the correction over $E$ and proves the claim.

## 4. Strict descent

Partition the nonalgebraic words of a cycle $Z$ into sides of sizes $a,b\ge2$ and allocate its algebraic words arbitrarily. Call the two chains $U,V$. Count the transcendental rows in $dU=-dV$ **after** internal cancellation. If there are at most three, the claim gives a single word with coefficient $W$ matching these rows, or zero. Then $dU-dW$ is algebraic and bounds over $E$. By [injectivity of the rational five-term quotient](../campaign14/Descent.md#1-gluing-along-subfields) it is $dP$ for some algebraic five-chain $P$. Thus
$$
 Z=(U-W-P)+(V+W+P)
$$
is the sum of two closed chains with at most $a+1,b+1$ nonalgebraic classes respectively. Both sizes are strictly below $a+b$. This proves termination on any family where such cuts keep existing until the [five-class result](Five.md) or another solved case applies. A minimum failure has at least six nonalgebraic classes and at least **four** residual rows on every such cut. [Descent.lean](Descent.lean) checks the arithmetic and the conditional induction only.

**A consequence without a length bound.** Let $k\subset F\subset E$ with $D(F)=0$. Suppose all but at most three words are defined over $F$. Move any remaining word with two different rows over $F$ to the known side by two-row recovery. Each of the remaining at most three words contributes at most one different row over $F$. Hence the remaining boundary on the known side has at most three transcendental rows. The preceding construction works over $F$ for $W$ since it uses only the ratios in that boundary. The known side bounds over $F$, and the other has at most four nonalgebraic words and bounds over $E$ by Campaign 14. This argument also works if one of the parts has fewer than two terms because it uses the two separate vanishing results directly.

If there are four exceptions and $F=k(t)$, the same reasoning works when every nonalgebraic word on the known side has an algebraic face and each of its transcendental rows generates $F$. Indeed if any exception can be moved to the known side, use the just-proved result. Otherwise at most four transcendental rows remain, all linear in $t$. If there are four, their valuation triangles form a tetrahedron boundary by the [triangle description](../campaign14/Descent.md#2-arbitrarily-many-words-with-an-algebraic-face). To see this, each edge of one triangle needs a different other triangle. The three added vertices opposite those edges must be the same to pair up the six remaining edges. The coefficients agree up to orientation. The word on those four constants and $t$ gives the required four rows, up to scale and an algebraic remainder. This time the other side has at most five nonalgebraic words, so Campaign 15 applies.

## 5. Checks and limit

[cuts.py](cuts.py) checks both formulas by homogeneous polynomial identities and the transposition and character calculations for all 90 unordered coprime shapes through degree 24. It reconstructs a missing word from each possible pair of the three rows in two ten-word examples over $y^2=x^3-x$. Each example glues two six-boundaries along the displayed word. The proof for arbitrary degree uses §3, independently of the test limit.

For a real limit of this induction, [controls.py](controls.py) verifies the six-word boundary on $\infty,0,1,x,y,x+y+1$ on that elliptic curve. Its 15 different rows are the edges of the complete graph on six columns. The minimum over cuts with both sides of size at least two is eight. This example already bounds by construction. It disproves the hypothesis that short cuts must always exist, without disproving universal correction.
