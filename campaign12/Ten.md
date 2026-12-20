# Excluding ten pairs from a smallest height-three counterexample

**Claim for review.** Under the results of Campaigns 6–9, if there is a failure of finite correction of height at most three in characteristic zero, a smallest such failure has **4–9** reciprocal pairs. This is a minimal-support bound. It does not assert that every ten-pair input can be filled independently of the smaller cases.

Use the reduced anti-invariant triangle $t$ with $A(t)=\pi_{\rm aff}(2t-h_0dt)=0$ and target $Z(t)$ of [Campaign 8 §1](../campaign8/TwoConstraints.md#1-statement). Assume there is a minimal failure with ten pairs. The representative field has transcendence degree seven. We use the following conclusions of [Campaign 9, Bounds §§1–3](../campaign9/Bounds.md).

- No representative is free over all the others. Each proper subset has height at most two and is covered. Every subset of height at least two has at least seven pairs.
- A smallest active comparison factor is supported on a set $S$ of size two or three. It gives the only irreducible relation on $S$, up to associates. Write $K=\mathbb Q(S)$ and $T$ for the remaining representatives, so $|T|=8$ or 7. Then $\operatorname{trdeg}_{\mathbb Q}K=|S|-1$ and the relation prime on $T$ over $K$ has height two.
- Every other active factor uses at least $|T|-3$ representatives of $T$, by the union bound on two factors. It uses at most six slots. By the [complete comparison atlas](../campaign8/TwoConstraints.md#4-covering-the-intersections) every noncollision factor of a nonidentity comparison uses all its pair variables. After putting the $T$ positions first, the [private-variable tests](../campaign9/private.py) show irreducibility over $K$ and preservation of the monomial support in these positions for four, five or six such variables. This concerns these particular factors, even when the remaining labels are dependent.

Two such irreducible polynomials over $K$ which are not associates must together use **all** of $T$. Indeed the relative prime of height two is minimal over them. If a variable is missing, extension of the contraction to the ring on the others would give the same prime, making that variable free. In particular with $|T|=7$ any two nonassociate four-variable factors have exactly one common position. Factors supported on the same four positions must be associates and have the same polynomial shape there.

Call an unanchored triple in $t$ mixed when it uses a label from each of $S,T$. A mixed triple with nonzero coefficient needs a match in the affine rows, as does its inverse. Relations on $S$ alone cannot supply such a match. Treating the $T$ variables as independent isolates the row by the [independent-pair argument](../campaign6/Support.md#3-removing-independent-pairs). When one $T$ pair occurs twice its third label is in $S$, outside the exceptional fixed points. Thus the comparison is among the factors just described. Here and below a matching partner with nonzero contribution exists unless the class is killed by an odd self-identification. Whenever the triple uses fewer than the required number of $T$ pairs, such a self-identification is impossible. The same observations apply to a triple from three distinct $T$ pairs.

## 1. Two representatives in S

There are eight $T$ pairs. A mixed comparison has to use five distinct $T$ pairs and a single $S$ label $\lambda$ in six slots. Thus every mixed triple uses two different $T$ pairs. Solving this comparison for $\lambda$ gives $\lambda\in\mathbb Q(T)$, since the ratio of a triple is fractional linear in a label occurring once, with the other two labels distinct.

If there is a mixed triple, use its comparison and that of its inverse. The two five-variable factors are nonassociate by the five-position inversion check in [Campaign 9 §1](../campaign9/Bounds.md). They cover $T$ and meet in two positions. Solve each for a private $T$ position. The six remaining values $P$ generate $K(T)$ over $K$ and are independent over $K$ by transcendence degree. Both equations use only $\lambda$ or its inverse from $S$, giving

$$
\mathbb Q(T)\subseteq \mathbb Q(\lambda,P).
$$

If both representatives occur in mixed triples then both belong to $\mathbb Q(T)$, so $K(T)=\mathbb Q(\lambda,P)$. This is a rational field on seven generators of transcendence degree seven, contrary to minimal failure by [Comparison §5](../campaign6/Comparison.md). The other possibility is handled by §4 below. In this argument the second representative can be algebraic over the first. Independence of those two is never required.

## 2. Three representatives in S and only one T label in a mixed triple

Now $|T|=7$. We first exclude a nonzero mixed triple $w=(a,b,t_0)$ with a single $T$ label $t_0$. Here $a,b$ are distinct nonzero labels from $S$ or the fixed points, at least one from $S$. The ratio $a/b$ is transcendental. In fact any two representatives in $S$ are independent because the single relation uses all three. For opposite members of one pair use the transcendence of the square of its representative.

We use two additional finite checks in [ten.py](ten.py). For a factor with four $T$ positions, put those positions first. Group all the noncollision polynomials by the set of monomial exponents restricted to those positions. For each shape record the subwords made of $T$ labels of every unanchored triple in its edge lists, even from different specializations.

- In 3,456 mixed occurrences with just one $T$ label, the other triple uses three distinct further $T$ pairs. **Neither** the inverted one-label subword **nor** the inversion of the entire partner triple occurs among the recorded subwords of that shape.
- In 16,128 mixed occurrences with two labels from distinct $T$ pairs, the inverted two-label subword is absent as well.

The checks span 12,728 shapes. They allow all outside variables compatible with six slots, so equality of shapes is a necessary test even if the labels of $S$ satisfy other comparisons. Generic identities and collision factors were addressed above. These exclusions make no assertion about inverting a pair of labels from the same $T$ representative.

The comparison for $w$ must match an unanchored triple $v$ on three fresh $T$ pairs with nonzero coefficient. Four $T$ positions are required and only three partner slots are available. The comparison for $\rho w$ similarly gives $v'$. The first exclusion makes these two factors nonassociate over $K$. Their supports have only the pair of $t_0$ in common. Thus the pairs of $v$ and $v'$ exhaust the other six.

Choose the orders of $v,v'$ to give the respective affine ratios

$$
 R=\frac{t_0-a}{b-a},\qquad R'=\frac{1/t_0-1/a}{1/b-1/a}=\frac b{t_0}R.
$$

Solving for one entry of each partner shows that $t_0$ and the other four partner entries generate the field over $K$. These five quantities are independent over $K$ by its relative transcendence degree five. In particular $a/b$ and $t_0/b$ are independent over $\mathbb Q$. Both are rational in $R,R'$, because $b/t_0=R'/R$ and $a/t_0=(1-R')/(1-R)$. It follows that $R,R'$ are independent over $\mathbb Q$. The four retained partner entries are independent over $K(t_0)$, so together with $R,R'$ they give six independent elements in the field of the six partner entries. **All six partner representatives are therefore independent over $\mathbb Q$.**

Now $\rho v$ has nonzero coefficient. A comparison for it cannot be associated over $K$ to the factor for $w$, by the exclusion for the inverted partner. It cannot be associated to the factor for $\rho w$ either, which omits all three pairs of $v$. Its support must therefore cover $T$ together with each of the two previous supports. This forces it to contain every pair of $v$ and $v'$. Six slots leave no room for any other variable, contradicting independence of those six representatives. This excludes $w$.

## 3. Three representatives in S and two T labels in a mixed triple

Write $\lambda$ for the sole $S$ label. If the two $T$ labels are reciprocal, the partner must use three more distinct $T$ pairs. The comparison is linear fractional in $\lambda$, giving $\lambda\in\mathbb Q(T)$.

If the two $T$ labels are from different pairs, the comparisons for the triple and its inverse each involve four or five distinct $T$ positions. If both had four, their two shared positions would force association over $K$ by the union rule. The second finite check excludes this. Consequently one comparison uses five $T$ positions and just one $S$ label in six slots. Solve it for $\lambda$ or its inverse. Again $\lambda\in\mathbb Q(T)$.

Thus if all three members of $S$ occur in mixed triples then $K(T)=\mathbb Q(T)$, generated by seven representatives with transcendence degree seven. Rational-field vanishing again gives a contradiction.

## 4. Separation

It remains possible that only a proper subset of $S$ occurs in mixed triples, including the empty subset. Separate the terms of $t$ containing a $T$ label from all other terms. Both parts are anti-invariant. Every mixed triple on the first side has two $T$ labels, so its anchored faces still contain one. A triple without $S$ can have just one $T$ label only when the others are the two fixed points. In this last case deleting that label and adjoining zero produces $[0,1,-1]$, killed by its odd symmetry. After discarding such zero rows, every first-side row contains a $T$ label.

No surviving row can match the other side. Such a comparison would use at most three $T$ pairs. With independent $T$ variables the ratio of a row involving $T$ varies with those variables, and every new nonidentity comparison involving them requires at least four. Thus $A$ vanishes separately on both parts, which have proper supports. Each is fillable by minimality and the reduction to $t$. Adding the fillings finishes the contradiction.
