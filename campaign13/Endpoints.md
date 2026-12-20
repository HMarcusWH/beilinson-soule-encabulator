# Two specializations and a quadratic obstruction

**Status on 20 December 2026.** This is a research argument for review. Sections 1–3 are chain calculations. Section 4 states the field-theoretic input separately. Section 5 uses it to give an existence proof for a family of the generation problem G with no bound on the number of terms. Section 6 gives an equivalent open test for the full correction problem. The explicit reduction to degree two does **not** make the remaining space finite dimensional.

## 1. Signs and specialization

Use the oriented projective chains $P_j(E)$ of [Campaign 6](../campaign6/Comparison.md), rational coefficients throughout, over a characteristic-zero field $E$. Use $z$ for an independent parameter. On chains over $E(z)$ write $s_0,s_\infty$ for good reduction at the indicated place, with zero for bad reduction. Normalize the first three labels before reducing. The [specialization lemma](../campaign6/Support.md#7-a-specialization-criterion-allowing-collisions-of-auxiliary-points) gives commutation with $d$ from sizes six and five. Let $J_j=\ker s_0\cap\ker s_\infty$ in size $j$. Membership allows cancellation. When a word itself has a collision in each normalized reduction we say it is bad at both places.

Write $[u]=[\infty,0,1,u]$ and $B(X,Y)=[\infty,0,1,X,Y]$. The signs of the six transforms permuting $0,1,\infty$ are their permutation signs. Alternating deletion gives

$$
dB(X,Y)=[X]-[Y]+[Y/X]-[(1-Y)/(1-X)]+[X(1-Y)/(Y(1-X))].
$$

Write $\partial[u]=u\wedge(1-u)$ in the exterior square of the rationalized multiplicative group. The formula respects the six signs, including odd stabilizers, and $\partial d=0$ on size five by expansion. Calling an endpoint singular for a function means that its value is one of $0,1,\infty$.

## 2. Linear terms and two classes of quadratic terms

**Linear elimination.** Suppose a sum $b$ of nonconstant linear fractional symbols, each singular at **at least one** endpoint, satisfies $\partial b=0$ and $s_\infty b=0$. Then $b$ is a sum of boundaries of words bad at both places.

Indeed write the symbol of a linear fractional function as $[i,j,k,z]$ using the inverse images of $\infty,0,1$. If $\infty$ occurs in the triple this equals up to sign

$$
L(r,s)=[\infty,r,s,z]=[(z-r)/(s-r)].
$$

Otherwise $0$ occurs, so subtract the boundary of $C(i,j,k)=[\infty,i,j,k,z]$, which is bad at both places. The result is a sum of $L$ terms and constants. Applying $s_\infty$ kills every $L$ and shows that the constants sum to zero already in $P_4(E)$, hence also upstairs. Project the exterior equation to the wedge of the finite valuations at $z=r$ for $r\in E$. Each $L(r,s)$ maps to the oriented basis vector $e_r\wedge e_s$. As $L(s,r)=-L(r,s)$, this forces the entire remaining sum to vanish. The proof uses at most one cone per original term.

**Quadratic elimination.** Suppose each symbol in a finite sum $b$ is singular at both endpoints. Allow degree one, and degree two in either of the following situations.

- The endpoint values agree.
- The endpoint values differ and at least one endpoint has local degree two.

Assume $\partial b=0$. After splitting the needed fibers by a finite extension, $b$ is the boundary of a sum of five-words bad at both places. The extension is unnecessary if the indicated factors already split. Here degree means the larger of the numerator and denominator degrees after cancellation.

For equal endpoints use a signed transform to make both values 1. Factor the function as

$$
f=xy,\qquad x=\frac{1-az}{1-cz},\quad y=\frac{1-bz}{1-dz},
\qquad ab=cd.
$$

All four constants are nonzero. The numerator and denominator have disjoint roots, with repetition within either allowed. Thus $\ell=c+d-a-b$ is nonzero, since equal sums and products would identify the two multisets. Set

$$
X=\frac{y-1}{f-1}=\frac{(d-b)(1-cz)}{\ell},\qquad Y=xX.
$$

Then $X,Y$ coincide at zero and both have poles at infinity. Their word is bad at both places. In the boundary formula the last three arguments are $x,1/y,1/f$. Hence

$$
[f]=[X]-[Y]+[x]+[y]-dB(X,Y).
$$

All four remaining functions are linear, each singular at an endpoint. This calculation also works for a double zero or double pole of $f$.

For different endpoints exchange $0,\infty$ on the source if necessary and permute the target anchors with sign to make the value at zero 1 and the value at infinity a double pole. Then $f=(1-az)(1-bz)$ with $ab\ne0$. Take $x=1-az$, $y=1-bz$, $X=b/(a+b-abz)$, $Y=xX$. At zero either $X=Y$ or both have poles. At infinity $X$ vanishes and $Y$ tends to 1. The identical boundary calculation again leaves only linear symbols singular at one or both places. This includes $a=b$ and $a=-b$. In both cases the five labels are distinct as functions, since $x,y,f$ are nonconstant and the displayed $X,Y$ are nonconstant and unequal.

Apply these replacements to the whole sum. The linear remainder still has exterior product zero and specializes to zero at infinity. Apply linear elimination. The construction uses at most five five-words per quadratic and one per linear term over the splitting field. No limit or induction on the number of variables occurs. [Symbolic tests](quadratic.py) recompute the boundary identities by determinants.

## 3. Distinct simple endpoints

For $r,s\in E\setminus\{0,1\}$ with $r\ne s$, define

$$
 A=\frac{1-s}{1-r},\quad q=Ar,\quad F=A\frac{z-r}{z-s},\qquad
 f_{r,s}=\frac zF=\frac{z(z-s)}{A(z-r)}.
$$

Both 0 and infinity are simple and map to themselves. All three fibers split, since $f-1=(z-1)(z-q)/(A(z-r))$. The possibility $q=1$ is allowed. Conversely normalize any degree-two function with split fibers and two distinct simple singular endpoints by a signed target permutation, followed by rescaling the source so a point over 1 is at 1. This gives the displayed family. **Individual source rescalings are not asserted to preserve a relation of functions.** The proof of coverage below constructs the functions directly from words, without making such rescalings on a given sum.

Put

$$
\begin{aligned}
H(r,s)={}&[f_{r,s}]-L(0,1)-L(s,q)+L(r,1)-L(s,1)\\
 &+L(s,r)+L(r,q)-L(0,q)+L(0,r),\\
W(r,s)={}&B(F,z)-C(s,r,1)-C(0,r,q).
\end{aligned}
$$

Then

$$
dW=H,\qquad s_\infty W=0,\qquad s_0 W=-[\infty,s,r,1,0].
$$

To see this, $[F]=[s,r,1,z]$, $(1-z)/(1-F)=(z-s)/(q-s)$ and $F(1-z)/(z(1-F))$ represents $[0,r,q,z]$. Expand the two cones. Their constant terms cancel since $[(1-s)/(r-s)]=[A/(A-1)]=-[A]$. Here $q\ne0,r,s$, so all terms exist. In $B(F,z)$ the moving label $z$ collides at both endpoints, and the second cone also vanishes at both. The first cone is good at zero. This proves all three assertions with the signs shown.

In particular $\partial H=0$ **individually**, even when $s_0 H\ne0$. The linear part is uniquely forced by the finite valuation wedge among sums of $L(r,s)$. The missing condition on combinations is $s_0\sum n_iH(r_i,s_i)=0$. This explains why a solver using only the exterior equations cannot finish this reduction.

## 4. Field input and audit boundary

Write $D(E)=H(P_6\to P_5\to P_4)$. The use of $D$ below requires the comparison in [Campaign 6 §§2–3](../campaign6/Comparison.md#2-a-projective-resolution) **compatible with field embeddings**. We spell out the dependence because abstract equality of dimensions would be insufficient.

- The rational oriented resolution maps under extension by sending each line to its extended line. On the augmentation kernel $M$ it sends $[a]-[b]$ to the same difference of extended lines. The quotient of $M\otimes M$ by the squares of all such differences is naturally $\bigwedge^2 M$ by polarization. Extension preserves the apartments and the decomposable squares. Comparison with group homology is compatible with these maps by comparison with the bar resolution.
- The remaining input is the rank spectral sequence comparison of [Kupers, Rudenko and Sierra, §§2, 9–10, Proposition 10.5(v)](https://arxiv.org/pdf/2606.23863#page=102). The map used is the surviving positive eigenspace in bidegree $(2,4)$. Extension of scalars on vector spaces preserves dimension, flags, direct sums and duality, so it acts on the filtered construction and commutes with the involution. On the rank-two piece it extends the lines, and on the abutment it is restriction in algebraic K-theory. Passing to the sole graded piece in that eigenspace uses no splitting of a multi-step filtration. This is the naturality argument used here. The cited proposition prints isomorphisms, without a separate assertion about our configuration specialization. Compatibility of the rank comparison is a specific point for mathematical review.
- Under this input $D(E)\simeq K_4^{(2)}(E)_{\mathbb Q}$. Inclusion $D(E)\to D(E(z))$ is onto, indeed an isomorphism, by the weight-two rational function field calculation in [Example 10.8](https://arxiv.org/pdf/2606.23863#page=103). Equivalently the residue term would be $K_3^{(1)}$, which vanishes. Both chain specializations are left inverses to inclusion. Thus they agree **on homology of closed chains**. We never apply this equality to a noncycle.
- Restriction to a finite extension is injective rationally. For a finite Galois extension $E/K$ its image is the invariant subspace. On rational K-theory the two transfer identities follow from restriction of scalars followed by scalar extension and conversely. One composite is multiplication by the degree, the other is the sum of the conjugates by the decomposition of $E\otimes_K E$. For the invariant assertion one may take the weight-two component of a preimage, since restriction respects the Adams decomposition. No assertion about a chain-level transfer on configurations is needed.

For clarity, the conclusions below that use this comparison can also be read as implications under these explicitly listed field inputs. The identities and the elimination over the splitting field in §§1–3 do not require it.

## 5. A family of G with no support bound

In the [notation of G](../campaign10/Plan.md#2-a-single-target-for-the-next-campaign), choose a variable $T$ in which $p$ has positive degree and let $K$ be the rational field in the other variables. Suppose every input unit has degree at most two in $T$ over $K$. **Under the field inputs, G holds for this entire family**, independently of the degrees of the coefficients in the other variables.

Regard $p$ as irreducible in $K[T]$ by primitivity. In degree one the residue field is rational and the reverse argument in §3.3 of the plan applies. In degree greater than two a numerator minus its denominator divisible by $p$ must be zero. In degree two write $k=K[T]/p$. The two roots $a,b$ lie in $k$ and are distinct.

For an exterior-zero sum $\beta$, take $V\in P_5(K(T))$ with $dV=\beta$ by the rational-field Bloch group argument in [§3.2 of the plan](../campaign10/Plan.md#32-move-failure-of-closure-down-one-degree). For an input already obtained as a corrected lifted boundary, $V$ is available directly. Extend to a finite Galois field $E/K$ containing $k$ and the necessary zero and pole fibers. The coordinate $z=(T-a)/(T-b)$ sends the roots to zero and infinity. Each unit takes value 1 at both. Section 2 gives $V'$ over $E(z)$ with the same boundary and both specializations zero. Apply §4 to the **closed** difference $V-V'$. The two specializations of $V$ give the same class in $D(E)$.

Those are the images of $s_p V$ under the two embeddings of $k$ in $E$. This follows by reducing normalized coordinates, including the collision cases. The common class is Galois invariant. It vanishes because $D(K)=0$ for the rational base. Injectivity gives $[s_p V]=0$ in $D(k)$. This uses the invariance of this particular class, not vanishing over an arbitrary quadratic extension.

Lift a six-chain bounding $s_p V$, subtract its boundary from $V$, and apply the finite conversion in [Plan §3.3](../campaign10/Plan.md#33-why-g-would-suffice-and-why-it-is-a-plausible-exact-target) to the resulting specialization-kernel chain. This produces the pure $R$ identity over the original rational field with the one auxiliary variable of G. The argument proves existence. No degree or runtime bound for that last descent from the extension is claimed.

The same conclusion holds for pullbacks through a common nonconstant rational parameter $T'=h(T)$ when the restricted valuation is a finite prime of $K(T')$ and the functions have degree at most two in $T'$. The map on exterior squares is injective by flatness over $\mathbb Q$ after rationalization. The new prime order is multiplied by a positive ramification index in the larger field. The auxiliary variable remains independent on the residue field, so the two-stage principal-unit identities pull back. This gives examples of arbitrarily high displayed degree.

## 6. Exact remaining condition and return to triangles

For each characteristic-zero field $E$ ask whether

$$
\boxed{\quad \sum_i n_i\,s_0 H(r_i,s_i)=0
  \quad\Longrightarrow\quad
  \sum_i n_i H(r_i,s_i)\in dJ_5.\quad}
$$

This is a statement about **finite** chains in $P_5(E(z))$. The allowed correction need only specialize to zero as a chain at each endpoint. Requiring every constituent to be bad at both places could strengthen the assertion.

If $D(E)=0$, sum the corresponding $W$'s. Its specialization at zero is a cycle, so it bounds some six-chain $U$. Lift $U$ to a chain with specialization $U$ at zero and zero at infinity. For each normalized six-word keep its first three labels and replace the fourth label $a$ by $a+z$. At zero all labels remain distinct and at infinity there is a collision. Subtract the boundary of this lifted chain from the sum of $W$'s. The result belongs to $J_5$ and has the required boundary.

Conversely, assuming endpoint equality on closed chains from §4, represent an arbitrary cycle as a sum of $-[\infty,s,r,1,0]$ by normalizing its first, fourth and fifth points. Form the sum of $W$'s. The premise holds because specialization commutes with deletion. A solution in $J_5$ leaves a closed difference with the given cycle at zero and zero at infinity. The classes agree by §4, so the cycle bounds. This proves the equivalence. Odd stabilizers create no ambiguity because the argument works for each chosen expression.

In the triangle problem use $Z=h_\infty h_0c$. The hypotheses make $\pi Z$ closed as in [Comparison §1](../campaign6/Comparison.md#1-the-obstruction). Once it bounds, lift a finite filling to an ordinary six-chain $u$ and take $w=Z-du$. Then $\pi w=0$ and $dw=(h_0-h_\infty)c$. The whole return path is finite. The boxed implication for arbitrary distinct simple endpoints is the missing step. An identity for equal endpoints alone cannot imply it by a change of target coordinate, since projective transformations are injective.
