# The link at one pair of points

26 December 2026 · Research argument for review · [Switches](SWITCHES.md#4-the-remaining-group) · [Quartic boundaries](QUARTIC-SWITCH.md#3-signs-and-the-projected-boundary) · [Marked pairs](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair)

Let $E/k$ be elliptic with $k=\overline{\mathbb Q}$. Use rational coefficients. Fix an effective divisor $U$ of degree two. Its **link** records the switches containing $U$, with that occurrence distinguished. Take coordinates with $s(U)=0$, where $s$ denotes group sum. Choose the origin outside the support of $U$. This is possible even for a double point since there are four choices of a half of the sum. Thus $U=[y]+[-y]$ with $y\ne0$, possibly $y=-y$.

**Local result.** At this fixed pair every odd cycle of marked switches is a sum of the link parts of the quartic relations. More precisely the cycle condition here is vanishing on the marked-pair rows containing $U$. The conclusion still holds after forbidding any finite list of translation classes for the **other** pairs, provided the input avoids them. We include ramification. The proof uses a graph and its squares and cubes.

**Scope.** This computes a separate filling at each distinguished pair. The coefficients in these fillings need not match across the five pairs in one quartic relation. Section 6 describes this remaining condition. The result also assumes a lift passing [the marked-pair test](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair).

## 1. Divisors with a condition at $U$

Use the generalized Jacobian $G$ of modulus $U$ in the following elementary form. Take degree-zero divisors supported off $U$ modulo divisors of rational functions regular and invertible on $U$ whose restriction there is a constant. For a double point this includes vanishing of the first derivative. Write
$$
 e_x=[x]-[0]\in G,\qquad
 e(V)=\sum_{x\in V}e_x,\qquad s:G\longrightarrow E(k)
$$
for $x$ off $U$, summing with multiplicities and using the ordinary elliptic sum for $s$. We have $e_{-x}=-e_x$. Indeed the sections cutting out $[x]+[-x]$ and $2[0]$ in the same degree-two bundle have proportional restrictions to $U$. The kernel of restriction contains the section cutting out $U$, and has dimension one. Neither section is zero on $U$.

We use two descriptions of elements of $G$. For $g$ represented by a divisor $D$ write $r=s(g)$. In degree $j$ the line bundle $\mathcal O(D+j[0])$ has a specified trivialization on $U$ from the divisor. A section cutting out a divisor $F$ off $U$ represents $e(F)=g$ precisely when its restriction in that trivialization is a nonzero constant. The condition is independent of the chosen representative.

- **Pairs.** For $r\ne0$ there is exactly one effective pair $V$ off $U$ with $e(V)=g$. Indeed restriction in degree two is an isomorphism by Riemann–Roch. Its kernel would otherwise give a section of a nontrivial degree-zero bundle of sum $r$. For $r=0$ every such pair represents zero by the preceding reflection identity.
- **Pencils.** In degree three restriction is onto by Riemann–Roch. The preimage of the line of constant restrictions is two-dimensional. Its kernel section for restriction cuts out $U+[r]$. The pencil has a base point precisely when $r$ is off $U$ and $g=e_r$. Indeed the only possible common zero is $r$ outside $U$. If a second independent section vanishes there its remaining two points have sum zero. Conversely when $g=e_r$, the divisor $[r]+2[0]$ gives such a section. Thus the elements $g$ excluding all $e_x$ correspond exactly to pencils without base points containing the fibre $U+[s(g)]$. Every other fibre represents $g$ and is disjoint from that fibre.

The second correspondence is bijective. Given a pencil, take the class of any other fibre. The restrictions of all such sections are proportional because the section cutting out $U+[r]$ restricts to zero. The same argument applies scheme-theoretically for double $U$.

## 2. The graph and the good cubes

Put $H=G\times\mathbb Z/2$ and $h_a=(e_a,1)$ for each $a$ outside $U$. Use vertices $H$ and directed edges from $z$ to $z+h_a$, with the reverse edge labelled $-a$. Call vertices **even** or **odd** by their last coordinate. This parity is separate from the sign of inversion. A full $j$-cube has a base vertex and $j$ ordered directions $a_i$, distinct up to sign. Its vertices are the base plus all subset sums of the $h_{a_i}$. Keep the sign of reordering and negate on reversing an axis, with base shifted by that edge. Use the usual alternating sum of opposite face minus initial face. In particular a square based at an even vertex with axes $a,b$ starts by going along $a$ and then along $b$. These conventions include $a=-a$, in particular $a=0$. The parity coordinate makes even this last edge nontrivial.

Keep the following **good** vertices.

- An even vertex $g$ has $s(g)\ne0$. It is a pair $V$ as in §1.
- An odd vertex $g$ is outside $\{e_x:x\notin\operatorname{supp}U\}$. It is a pencil as in §1.

Use only cubes with every vertex good. An edge from $V$ labelled $a$ goes to a pencil with fibres $U+[v+a]$ and $V+[a]$, where $v=s(V)$. This is precisely the marked pair $(U,V;-a)$ of [QUARTIC-SWITCH §6](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair). The two sections determine the pencil.

**Squares.** Start at $V$ with axes $a,b$. The other even vertex is $W$ with
$$
 e(W)=e(V)+e_a+e_b,\qquad w=s(W)=v+a+b .
$$
The two odd vertices have sums $m=v+a$, $m'=v+b$. In the first pencil the fibres are
$$
             U+[m],\qquad V+[a],\qquad W+[-b].
$$
The last two are distinct. Equality would give $V=[z]+[-b]$ for some $z$, since $a\ne-b$. Then $e(V)+e_b=e_z$ would make the second odd vertex bad. The same reasoning applies to the second pencil. Thus $V,W$ are disjoint, $0,v,w$ are distinct and the square gives a nontrivial switch at $(U,V,W)$, since $m+m'=v+w$. Conversely any such switch determines the good square with $a=m-v$, $b=m'-v$. Neither point belongs to $U$ by disjointness. The two axes are distinct up to sign by $m\ne m'$ and $v\ne w$.

Orient the switch by the difference of the completion at $m$ and the completion at $m'$. Interchanging them negates the square. Exchanging $V,W$ with $m,m'$ fixed changes the axes to $-b,-a$ based at $W$, again negating it. These are all choices with even base. Its boundary in the graph is
$$
 (U,V;-a)-(U,V;-b)-(U,W;b)+(U,W;a).
$$
This is exactly the part of $\rho$ containing $U$. Trivial switches contribute zero and can be dropped.

## 3. Quartics at the fixed pair

A good three-cube with even base $V$ has directions $a,b,c$. Its even vertices are $V$ and the three pairs $W_{ij}$ with classes $e(V)+e_i+e_j$ for $\{i,j\}\subset\{a,b,c\}$. All four are pairwise disjoint with distinct sums because each pair of even vertices belongs to a square. Use the [quartic construction](QUARTIC-SWITCH.md#1-data-for-the-five-cube) with $U,V$ and extra marks $-a,-b,-c$.

- **Mark exclusions.** The marks are distinct and off $U$. If $-a$ belonged to $V$, then $e(V)+e_a$ would be a bad odd vertex. The other cases are the same. No two marks sum to zero by the axis condition. None sum to $v$ because all other even vertices have nonzero sum.
- **Line condition.** The pencil after modification at $-a$ has fibres $U+[v+a]$ and $V+[a]$. It is the odd vertex $e(V)+e_a$. Its fibres through $-b,-c$ are distinct by the square with even vertices $W_{ab},W_{ac}$. This is the [test for the line condition](QUARTIC-SWITCH.md#2-five-lists-of-four-fibres). The remaining pair of roots after modifying at $-a,-b$ is $W_{ab}$, and likewise for the other two pairs.

Thus the five pairs in that construction are exactly $U$ and the four even vertices. Conversely a quartic with the indicated distinguished pair and extra marks gives this cube. The three odd vertices adjacent to $V$ are its modification pencils. The fourth has sum $v+a+b+c$ and is the reflected deletion pencil whose four fibres include the completion of $U$ and those of all three $W_{ij}$. Indeed [the five sums](QUARTIC-SWITCH.md#2-five-lists-of-four-fibres) are $2v+a+b+c$ on omitting $U$, $v+a+b+c$ on omitting $V$, and $v+a,v+b,v+c$ on omitting one of the other pairs. The fourth odd vertex has class $e(V)+e_a+e_b+e_c$ by the fibre $W_{ab}+[c]$.

Take the switch lift of the quartic boundary given in [QUARTIC-SWITCH §6](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair). Its six terms containing $U$ correspond exactly to the six square faces. Indeed each pair of even vertices has the two common neighbouring odd vertices as its two completions. Their signed sum is closed on graph edges by the telescoping in that section. All eight vertices are distinct, since vertices of equal parity differ by two axes and the axes are distinct up to sign. On the boundary of a three-cube each edge belongs to two faces and the face adjacency graph is connected. Thus the six coefficients are the ordinary boundary signs up to one overall sign. The same identification works with any one of the five pairs distinguished, using the five lists of complete fibres and their sums.

## 4. Homology of the full cubes

Let $\Lambda$ have one generator $l_a$ for each allowed point $a$ and relations $l_{-a}=-l_a$ in the category of abelian groups. The map to $H$ taking $l_a$ to $h_a$ is onto. Indeed $h_0$ supplies the parity coordinate and the $e_a$ generate $G$ by the divisor definition. Write $N$ for its kernel.

The homology in degree $j$ of the full cubes is
$$
                    H_j(N,\mathbb Q)=\bigwedge^j(N\otimes\mathbb Q).       \tag{1}
$$
Here are details including the short axes. On $\Lambda$ itself use the product of integer lines for generators of infinite order and intervals for the order-two generators, with the direct limit over finite sets of axes. Integer translation acts on the lines and the order-two element interchanges the endpoints of its interval. The resulting cellular complex is an augmented rational projective resolution of the trivial module. It is exact by contractibility on each finite product. Every oriented cell module is induced from a finite stabilizer with its orientation sign and hence projective by averaging. This is the usual cubical Koszul calculation on the free directions. On an order-two direction use the interval with endpoint exchange, so there is only one edge up to reversal.

Restrict to $N$ and take $N$-coinvariants. Projectivity persists by freeness of the group ring over the subgroup ring. The remaining vertices are exactly $H$. A cell is specified by its base vertex and oriented axes modulo precisely the reorientations in §2. This gives (1), with the exterior formula following by passage from finitely generated abelian subgroups. The inversion on labels acts by negation on $\Lambda$ and $N$, hence by $(-1)^j$ in (1). In particular full degree-two homology has zero odd part.

## 5. Moving away from bad vertices

The inclusion of the good subcomplex induces an isomorphism on rational homology. We may also forbid finitely many translation classes of the even pairs. Such a class is specified by the difference of the two points up to sign, including zero for a double point.

First consider an arbitrary finite collection of vertices. For all but finitely many $t$, translation by $h_t$ sends every one of them to a good vertex, with one possible exception, the even origin.

- **Even to odd.** For an even vertex $g$ with $s(g)=r$, the new vertex is bad only if $g=e_{r+t}-e_t$, where both points are off $U$. For $r=0$ this requires $g=0$. For $r\ne0$ there are at most two solutions. Indeed two distinct solutions $t,t'$ give equal classes of $[r+t]+[t']$ and $[r+t']+[t]$. Their divisors differ, so by §1 their common sum $r+t+t'$ must be zero.
- **Odd to even.** The sum is nonzero outside one value. The finite list of additional forbidden differences also excludes only finitely many values, as proved below.

For the last assertion fix a difference $d$ and an odd vertex $g$ of sum $r$. An excluded pair has the form $[x]+[x+d]$, with $t=2x+d-r$. We show that
$$
                   e_x+e_{x+d}-e_{2x+d-r}=g                         \tag{2}
$$
has only finitely many solutions, wherever defined. Represent $g$ by $D$ as in §1. The divisor in the variable $z$ on $E$ given by
$$
                  [x]+[x+d]-[2x+d-r]-[0]-D
$$
is principal by its elliptic sum. Choose a rational function with this divisor varying rationally with $x$. For instance divide the chord through $x,x+d$ by the chord through $2x+d-r,r$ in the plane cubic with origin a flex, using tangents for repeated points. The common third intersection cancels. Multiply by a fixed function of divisor $[r]-[0]-D$. Restriction to $U$ being an invertible constant is exactly (2).

Choose $x_0$ with $2x_0+d-r=y$ and both $x_0,x_0+d$ off $U$, allowing $y$ to be either point of its support. For reduced $U$ there are eight candidates before excluding at most four, and for double $U$ four candidates before excluding at most two. The moving pole at $z=2x+d-r$ passes simply through $y$ at $x_0$ by étaleness of doubling. No zero or other pole meets the support of $U$ there. More explicitly, on the product of the parameter and target curves the divisor of the chosen function differs from the indicated graphs and constant divisors by vertical fibres. A scalar depending on $x$ removes the vertical multiplicity at $x_0$ without changing the restriction test.

For reduced $U$, the ratio of the two values on $U$ thus has a zero or pole, so is not identically one. For double $U$, the logarithmic derivative in a local parameter at $y$ has a pole as a function of $x$, since the local expression is a unit divided by the simple moving factor. It is not identically zero. Both tests give only finitely many solutions, proving the assertion.

**The two translations.** Choose $t$ as above for all vertices of a finite chain, avoiding its axes up to sign. The even origin goes to a bad odd vertex. A second such generic translation by $h_s$ sends the entire translated chain into the good complex, since the first translation produced no bad even vertex. Translations are chain homotopic to the identity on the lists in question by the prisms with one extra axis. Explicitly prepending $t$ as an axis gives boundary equal to the translated cell minus the original minus the prism on its boundary. On a chain already good, both prisms are good by the same choices. Thus every full cycle moves to a good cycle, and if a good cycle bounds in the full complex, move its full filling twice and correct the moved boundary by the two good prisms. This proves the isomorphism, also with the optional finite exclusions. The inclusion commutes with inversion. Equations (1) and (2) therefore give the local result in degree two. Finite additional translation stabilizers of $U$ can be imposed by averaging.

## 6. What remains to glue

Take the signed switch space with the two orientations of a switch identified up to minus sign, and with row alternation, translation coinvariants and odd inversion. Use the maps $\delta,\rho$ of [QUARTIC-SWITCH §6](QUARTIC-SWITCH.md#6-a-test-retaining-the-two-choices-in-each-fibre-pair), which factor through these conventions.

For each switch distinguish each of its three pairs in turn, permuting it to the first position with sign. This defines a map $j_2$ to the sum of the square spaces just described, one per translation orbit of distinguished pair, with the stabilizer and inversion signs imposed. Use any centered coordinates at each representative. These spaces include all three occurrences even if some pairs are translates of one another. Forgetting the distinction and adding the outputs recovers three times the switch, so $j_2$ is injective. The same construction on a marked pair distinguishes its two entries and is injective by the factor two. Section 2 identifies the square boundary of $j_2(h)$ with that map applied to $\rho h$.

Let $\theta$ send a formal quartic relation to its switch lift. Let $j_3$ record the five distinguished occurrences of that quartic, orienting each cube by §3. With the direct sum of link differentials denoted by $d$, we have
$$
                         d j_3=j_2\theta .
$$
If $\rho h=0$, the preceding sections give a finite sum $w$ of link cubes with $dw=j_2h$. To generate $\delta h$ by quartics it suffices to find such a $w$ in the image of $j_3$. Equivalently for this fixed lift one must arrange $w$ in $\operatorname{im} j_3+\ker d$. For generation after allowing changes of lift, one can also change $h$ by $\ker\delta\cap\ker\rho$.

Thus a solution at one distinguished pair can avoid a prescribed finite set of other pair classes when its input does. A correction at that pair can introduce terms at other pairs, including new ones. The moving argument supplies no decreasing order for these corrections. It also does not establish that every $b$ in [SWITCHES (5)](SWITCHES.md#4-the-remaining-group) admits a lift with $\rho h=0$.

**Update, 26 December 2026.** [Fixed-lift gluing can fail](PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift) even with zero output. The obstruction exhibited there is removed by a change of lift. [Six prescribed directions](FRESH-LABELS.md) and [the height argument](BALANCED.md) control the other terms in a class of simultaneous reductions.

## 7. Eliminating a finite list of pair classes

**Moving lemma for the whole sum.** Let $h$ be a finite signed switch sum with $\rho h=0$ in §6. Given a finite list of translation classes of pairs, one can add quartic lifts to $h$ until no pair from the list occurs. The new sum is still killed by $\rho$. This includes inputs with repeated occurrences of one translation class.

Call pairs in those classes old. Count old **occurrences** among the three pairs of a switch. Translation and reflection preserve the count.

- **Three old pairs.** At each such switch distinguish one pair $U$ and use its square in §2. Add a third generic axis to obtain a good cube. The two new even vertices come from the old odd vertices by translation along this axis. By §5 they can both avoid the old classes. Use the quartic lift with sign cancelling the original switch. Every other switch in it has at most two old pairs.
- **Two old pairs.** Group these terms by the orbit of the unordered pair of old divisors under translation and inversion. Choose a representative $(U,V)$ and center $U$ as in §1. Put $v=s(V)$. Arrange the two old divisors first with the permutation sign. Each term now gives an oriented edge $a\to b$, with $a=m-v$, $b=m'-v$. Its contribution on the rows with both old divisors is $(U,V;-a)-(U,V;-b)$. These are all the contributions on these rows. Thus the edges form a cycle after imposing stabilizer signs. The stabilizer is finite, since each of its elements maps a fixed point of the finite support into that support and has linear part $1$ or $-1$. Average with the signs, including the sign for interchanging $U,V$, to get a literal cycle before taking the quotient.

  Each oriented edge determines the switch, since the fourth vertex of the corresponding square is $e(V)+e_a+e_b$. Cone this finite edge cycle at a single fresh label $c$. For each edge, the cube at $V$ with axes $a,b,c$ is good by the same generic choice as above. Make all new even vertices avoid the old classes. In its quartic lift the three switches containing $U,V$ give precisely the three edges of the triangle on $a,b,c$. Indeed the faces through the base $V$ have axis pairs $(a,b),(b,c),(c,a)$ with coherent cyclic signs up to overall sign. Summing with the chosen signs cancels all edges to $c$ by the cycle condition. Every other switch in these lifts has at most one old pair.
- **One old pair.** Group by its class and distinguish the unique old occurrence. In each such link the sum of squares is closed. Indeed all the marked rows containing this old pair now come from this group. Apply §§4–5 with the old classes forbidden for all other even vertices, averaging over the finite stabilizer and taking the odd part. The filling gives quartic lifts whose only old pair is the distinguished one. Subtract them and no old occurrence remains.

Every stage uses finite sums. In the last step one may enumerate finite good fillings over the algebraic points and solve over the rationals. The link theorem ensures termination on a closed input.

**Limitation.** The count strictly decreases for a fixed list. Taking the list to contain the entire input can still leave a sum supported on new pairs. The lemma does not prove that the new sum is zero.
