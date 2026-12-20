# Arbitrary support and the remaining compatibility problem

Use [Campaign 16](../campaign16/Reduction.md) and its conventions. Sections 1–3 are chain arguments, with the indicated uses of field vanishing or earlier cases. Section 4 is finite evidence. The universal implication in §5 is open.

## 1. Edge weights need only one argument

Let $H=E^\times/k^\times$. Write $[u]$ for a **free** symbol indexed by the image of $u$ in $H$, subject only to $[1]=0$ and $[1/u]=-[u]$. Do not impose additivity in $H$. There is an isomorphism from the edge target of $R$ to this space. Send the edge $(a,b)$ in the chart $t$ to a function of $t$ with divisor $b-a$ on the parameter line. The function is unique up to a constant and has degree one. Its generated field and its ordered zero and pole recover the edge. Conversely any nonconstant $u$ gives the edge $(\infty,0)$ in the $u$ chart. Thus no distinct field labels have been lost. On $[\infty,0,1,r]$ the edge map becomes
$$
 L(r)=[r]+[(r-1)/r]+[1/(r-1)] .
$$
Changing anchors gives the prescribed sign. In a one-variable function field over the full field of constants, $d\log u$ is a faithful **key** for the index, since its kernel consists of constants in characteristic zero. Only equality up to sign of differentials is used. Adding the differentials themselves would make $L$ identically zero.

Let $\Phi$ be an arbitrary rational functional on exceptional classes annihilating $qdP_6$, extended by zero to the other words. No regularity is assumed. The desired conclusion is existence of a single odd function $p:H\to\mathbb Q$ (odd under inversion) such that, with $P(r)=p(L(r))$ extended linearly on symbols,
$$
 \Phi(W)=\sum_{i=0}^4(-1)^iP(r_i(W)).
$$
Necessity for universal vanishing follows by factoring through $\operatorname{im}R$ and extending a linear functional. Sufficiency follows because a nonzero quotient vector in $\ker R/qdP_6$ can be separated by a rational algebraic functional.

## 2. Local primitives and the first compatibility equations

For distinct moving $x,y$ and constants $a,b,c$, write $F_{xy}(a,b,c)=\Phi([a,b,c,x,y])$. Use zero on repeats. Define $f_{xy}(a,b)=F_{xy}(o,a,b)$ at a fixed constant $o$, and let $\delta$ be the alternating cochain differential on constants. Deleting on $[o,a,b,c,x,y]$ gives $F_{xy}=\delta f_{xy}$ since the other two faces vanish. In these coordinates the exact simultaneous system is
$$
 f_{xy}(a,b)=P([a,b,x,y])+p_x(a,b)-p_y(a,b)+g_{xy}(b)-g_{xy}(a).
$$
Here $P$ of a four-word uses its ordered cross-ratio and $p_x(a,b)$ means $p$ on the edge in the $x$ chart. Applying $\delta$ gives precisely the preceding five-word equation. The converse follows by coning the difference of the two primitives. This eliminates the free gradients, including on finite simplices containing $o$.

There are more constraints than the individual equations $\delta f=F$. Put $B_{xyz}(a,b)=\Phi([a,b,x,y,z])$ and $C_{xyzw}(a)=\Phi([a,x,y,z,w])$. Literal deletion gives
$$
 \delta B_{xyz}=F_{yz}-F_{xz}+F_{xy},\qquad
 \delta C_{xyzw}=-B_{yzw}+B_{xzw}-B_{xyw}+B_{xyz}.
$$
Thus $B_{xyz}-f_{yz}+f_{xz}-f_{xy}$ is a gradient. One constant and five movers express the all-moving five-word as the alternating sum of the $C$ terms. Six movers impose the final alternating identity. These follow also by normalizing **each** six-tuple to start with $\infty,0,1$. This can require new labels. The equations remain coupled by signed projective recharting. The calculations below demonstrate the failure of restricting to a single list of labels with three constants already visible. They give no proof of simultaneous solvability over arbitrary labels.

## 3. A sufficient condition at any length

**Reduction to labels occurring in small polynomial relations.** Choose literal representatives of the exceptional terms of a reduced cycle and call the resulting chain $z$. Let $S$ be its distinct moving labels. Mark the moving labels of every mixed face of the literal boundary whose ratio is algebraic or which has an edge index in common up to inversion with a different literal face. Each marking has a nonidentity homogeneous polynomial witness over $k$ involving at most eight labels and of degree at most two in each. Let $S_0$ be the marked set. Then the reduced class comes from a reduced cycle defined over $k(S_0)$. In particular if this field has vanishing the class is zero.

Collect $B=dz$ first on **literal** unordered four-sets, keeping signs. Call a face mixed if it has at least two moving labels. For a surviving mixed face, either its cross-ratio is algebraic, or one of its three edge indices must agree up to inversion with an index on a different literal face. Indeed in a transcendental triangle the three unoriented edges are distinct, and $bB=0$. In the algebraic case cross multiply the equality to a constant. In the other case cross multiply the equality up to scaling or reciprocal scaling. Each side uses products of determinants with each label appearing at most once per face. These are relations of the indicated degrees.

**Nonidentity check.** Replace the moving labels by independent variables over $k$. Each edge index is a cross-ratio up to anchors and scales. Its numerator and denominator are two distinct matchings of the four labels. Factor them as products of differences, ignoring constant factors and treating infinity homogeneously. No nonconstant factor cancels. Every moving label occurs. Every finite constant in a mixed face occurs next to a moving label in at least one of the two matchings, because it has at most one other constant neighbour. Thus the factors recover all moving labels, all finite constants and, by the count of four, the presence of infinity. Distinct literal faces cannot have proportional or reciprocally proportional edge functions when one is mixed. A face with at most one mover cannot match the variables of a mixed one either. This proves nonidentity, and the homogeneous degree in each moving label of the mixed face is positive.

One can also take a single common change of affine coordinate over $k$ avoiding the finitely many labels and choose its pole generically before dehomogenizing. For a given variable the leading coefficient after changing coordinates is the evaluation at the new pole in that variable. This is a nonzero polynomial in the others for all but finitely many poles. This can be done for all occurring comparisons at once. The subfield generated by a marked list is invariant under that common change.

Now fix a constant $a$. The chain $z-h_a B=d h_a z$ is a literal six-boundary. Every face of $B$ with fewer than two movers contributes zero to $qh_a B$. The remaining terms use only marked labels. They give a reduced cycle over the smaller field since the edge indices embed under inclusion with the same constants. This proves the reduction.

For example, if all sublists of at most eight moving labels avoid these relations, the cone itself supplies the projected filling regardless of total length. With a single variable per label, the criterion permits high-degree dependence. For the family $t,t^3,t^9,\ldots,t^{3^n}$ the monomials with exponents at most two have distinct degrees by base three. One may also take eight or more independent variables and an additional one subject to a relation whose support cannot be detected on any eight of them.

**Other decreasing steps.** The same cone reduces the problem to the surviving mixed faces whenever the exceptional count drops. Split the new columns into components by shared edge indices. Each component is separately a reduced cycle. If each contains at most five classes, [Campaign 17](../campaign17/FiveExceptions.md) applies, even with arbitrarily many components. For a disjoint split $U+V$ of sizes $a,b$, any $W$ with $RW=RU$ on the full edge space and $s=|\operatorname{supp} W|<\min(a,b)$ gives smaller cycles $U-W,V+W$. One can likewise subtract any finite sum of projected six-boundaries if the collected support decreases. A tie can be accepted by fixing finite generators of the input field, coding normalized classes by least rational expression codes, and strictly decreasing the list sorted largest first at unchanged length. Keep one ordering throughout. No step may disregard temporary terms.

## 4. Finite tests

[atlas.py](atlas.py) works over $y^2=x^3-x$. It enumerates all literal five-subsets, removes words with an algebraic face, and compares all 120 orderings using two ordered cross-ratios. This collects signs and discards odd stabilizers. The logarithmic derivative uses the tangent derivation $G_y\partial_x-G_x\partial_y$ on $G=0$. Comparisons are exact modulo $G$. A good modular point accelerates candidate selection only. An unfiltered replay gave the same results.

For each label set let $M$ have all reduced columns and let $B$ have the signed expansions of all six-deletions in those columns. [glue.py](glue.py) checks $MB=0$ and $\operatorname{rank}M+\operatorname{rank}B=\#\text{columns of }M$ on **all prefixes of sizes six through ten** of three lists in [systems](atlas.py). The ranks use exact minor certificates in blocks of at most 24 with Schur complements and independent FLINT ranks. For the size-ten lists the ranks on the right show deletion spans as the minimum required number of constant labels drops from four to zero.

| List | Exceptional columns | Edge rank | ≥4 | ≥3 | ≥2 | ≥1 | All |
|---|---:|---:|---:|---:|---:|---:|---:|
| plain | 246 | 120 | 15 | 75 | 120 | 126 | 126 |
| transforms | 204 | 93 | 11 | 62 | 105 | 111 | 111 |
| sums | 221 | 101 | 15 | 74 | 115 | 120 | 120 |

On the three size-eight lists take the first computed kernel vector outside the span from at least three constants. Restrict coordinates to independent rows of the complete deletion matrix. This restriction is injective on its column span, which contains that kernel vector. The RE2 discovery and strategy companions both give a separating functional in the restricted test and an exact combination in the unrestricted test. Each companion's verifier and a separate rational multiplication check the certificates. All three unrestricted tests succeed. One cannot infer a global obstruction from the restricted failures.

[external.py](external.py) normalizes every six-tuple on the three largest lists and checks all ordered-inherited four-faces. In each list 175 of 210 new charts require an outside label. The same script checks the two matrices over every set consisting of $\infty,0,1,x,y$ and three of the other fifteen listed labels. All 455 sets are exact on the reduced columns. Their deletion ranks range from 9 to 21. These overlap the prefix tests.

On the three largest lists there is no distinct triple of reduced columns even passing the necessary condition that every edge in its union occur at least twice. This prevents a disjoint one-word substitute for the two-term side of a two-against-three cut **within these columns**. For positive controls combine pairs of projected deletions cancelling their common entries. The solver recovers substitutes of size one for splits of sizes $(3,3),(3,5),(5,5)$ and of size two for $(4,4)$, with the latter occurring on both the transforms and sums lists. Every interface is checked against the entire matrix. These examples test the split rule on constructed sums. They do not prove existence of a cheap split on every circuit.

## 5. The precise outstanding statement

For a finite set of labels $S$ take **all** its exceptional classes and all its projected six-deletions as above. Write $M_S,B_S$ for the two matrices. It suffices and is necessary that for every $S$ there be some finite $T\supset S$ such that
$$
 \iota_{S,T}\ker M_S\ \subseteq\ \operatorname{im}B_T.
$$
Here $\iota$ includes the signed classes. In one direction take a finite basis of the kernel and the union of the labels in their finitely many fillings. In the other, apply the inclusion to a finite representative of the given cycle. This is equivalent to simultaneous linear consistency in §1. Indeed any relation against a finite list of columns must be respected by the proposed functional. Such relations generate all constraints on defining it on the image of $R$, after which linear extension suffices. Conversely if a vector lies outside the span of **all** projected deletions, extend a basis of that span by the vector to obtain a separating functional. This concerns the algebraic direct sum, so membership always supplies a finite expression.

A first unresolved general case is a six-column circuit with no certified reduction. More explicitly take six pairwise distinct exceptional classes $W_i$, compute their fifteen signed edge occurrences each by §1, and require a column rank of five and a kernel generator with six nonzero coordinates. Determine whether that vector is a combination of projected deletions allowing arbitrary extra labels. Individual circuits of this type already bound, including a literal six-boundary. There is no general proof here that the extra labels can always be found, that a smaller cut must exist, or that six is an upper bound on the size of circuits requiring new work.
