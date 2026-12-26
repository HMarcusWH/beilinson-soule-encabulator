# An isolated alternating moment on a unit interval

Work in $\mathbb Z\oplus B$. For a unit edge $D_i(a,b,h)$ with transverse source $(a,b)$ and target $(a+h,b-h)$ on $[i,i+1]$, give its coefficient the weight $a\wedge b\wedge h$. Let $\Omega_i$ be the resulting sum in $\bigwedge_{\mathbb Q}^3(B\otimes_{\mathbb Z}\mathbb Q)$. Completing with loops has no effect because $h=0$ on a loop.

**Lemma.** For any $e,f,g\in B$ independent over $\mathbb Q$ after tensoring, there is a finite rational combination of valid columns, supported after summation in spans zero and one, with alternating moment $2e\wedge f\wedge g$ on the chosen interval and zero on every other interval.

## Hand proof with a triangle

First work in the free group on $e,f,g$. In any edge combination, read $\Omega_i$ only from rows of widths $(1,1)$, even before eliminating higher spans.

**Incoming span-two moves preserve these moments.** The six columns of [the general rectangle identity](SKEW.md) have labels in a subspace of rank at most two for each application. The other columns used there are those in [the fixed-endpoint moves](TWO.md#moves-with-one-endpoint-fixed). It suffices to check their reflected version since reflection swaps the two source labels and negates the increment. For integer tuple $(1,1,2,0)$ and transverse tuple $(G,U,L,T+G-L)$ write
$$
 z=U+T-L,\qquad d=U+G-L,\qquad r=2U-L,\qquad w=T+G-L.
$$
Write $[a,b,c]=a\wedge b\wedge c$. For a unit edge the target's left label can replace the increment in this bracket. Rows 1, 6, 2, 4a, 9 and 4b give the only unit terms, all on the same interval. Their summed moment is
$$
 [z,U,r]+[d,U,r]+[z,G,w-d]+[d,T,w-z]=0.
$$
Indeed the first two sum to $-[T+G,U,L]$ and the last two sum to its negative. This holds for arbitrary auxiliary labels.

**Twelve columns.** Take $(a,b)$ in succession equal to $(0,f),(f,e),(e,0)$. For these pairs use the following two tuples, also using $R(a,a)$.

| Column | Integer entries | Transverse entries |
|---|---|---|
| $V(a,b;c)$ | $(3,1,2,3)$ | $(a,a,2a-c,b)$ |
| $R(a,b)$ | $(3,2,3,2)$ | $(a,a+b-g,a-g,g)$ |

The first is $V_0(a,b;c)$ of [the upper calculation](RANK.md), admissible since $a\ne b$. For the second, $g\ne0$ and $a+b-g\ne0$ guarantee admissibility, including when $b=a$. Form
$$
 F=\sum_{(a,b)}\bigl(V(a,b;g)-V(a,b;0)+R(a,b)-R(a,a)\bigr).
$$

For fixed $c$, the span-three part of $V$ is $E_0(a,c)-E_0(b,c)$ and telescopes over the triangle. Its span-two diagonal, row 2, is independent of $c$ and cancels in the difference. To check the outgoing terms on $[1,3]$ let $O(a,b;c)$ have source $(b,a)$ there and middle target $\{c,a+b-c\}$. In $V$ the two outgoing terms of widths $(2,0)$ are $-O(a,b;c)+O(a,a;c)$ by rows 4a and 5. In $R$ they are $O(a,b;g)-O(a,b;0)$ by rows 2 and 4a. They cancel in the displayed sum. The only possible remaining span-two terms are incoming.

**Alternating moment.** The table gives all unit terms with nonzero possible weight, with the sign of the row included.

| Column | Moment on $[1,2]$ | Moment on $[2,3]$ |
|---|---|---|
| $V(a,b;c)$ | row 7, $[a,b,c]$ | row 10, $-[a,b,c]$ |
| $R(a,b)$ | row 3, $-[a,b,g]$ | row 5, $-[a,b,g]$ |

For $V$ the brackets are $[a,a+b-c,b]$ and $-[a+b-c,a,2a-c]$. For $R$ they are $-[b,a+b,a+2b-g]$ and $[a+b-g,a,a+b]$. The other unit rows in $R$ have zero weight, since row 1 has bracket $[b,a+b-g,a+2b-g]$ and row 10 has a zero first label.

It follows that $\Omega_1(F)=0$ and $\Omega_2(F)=-2[f,e,g]=2[e,f,g]$, with no other intervals contributing. Eliminate the remaining incoming span-two edges by [the general reduction](SKEW.md). The first calculation in this section shows that this leaves every alternating moment unchanged. This proves the claimed identity on the free group. The function **triangle_witness** in [the checker](w3_wedge.py) verifies the twelve rows of this construction individually and checks that every cleanup column has zero moment.

## Independent universal computation

Use $B=\mathbb Z e\oplus\mathbb Z f\oplus\mathbb Z g$, ordered by the displayed basis. Start with the single admissible tuple

$$
q=((1,e),(1,f),(0,0),(3,g)).
$$

Perform [the upper reduction](RANK.md) on $\varepsilon(q)$, obtaining $F_1$ and a tuple combination $W_1$. Perform [the general incoming span-two reduction](SKEW.md) on $F_1$, obtaining $F_2$ and $W_2$. With $\varepsilon$ extended linearly, this defines a finite certificate

$$
W=[q]-W_1-W_2,\qquad \varepsilon(W)=F_2.
$$

The symbol $[q]$ here means a single tuple with coefficient one. This construction records every lower-span term. For deterministic replay, use the reference choices in [w3_rank.py](w3_rank.py) and [w3_skew.py](w3_skew.py), including the first available third label in lexicographic order in $\{-1,0,1\}^3$ for the square moves.

The exact [checker](w3_wedge.py) constructs $W$, rechecks admissibility, and re-expands its $278$ nonzero tuples in the edge model. All eight integer entries of each tuple lie in $[0,3]$. It checks equality with $F_2$, closedness and the absence of all terms of span at least two. The complete support counts and alternating moments are

| Integer support | Nonzero edges | Coefficient of $e\wedge f\wedge g$ |
|---|---:|---:|
| $\{1\}$ | 78 | — |
| $[1,2]$ | 289 | 0 |
| $\{2\}$ | 48 | — |
| $[2,3]$ | 282 | 2 |
| $\{3\}$ | 112 | — |

The alternating coefficients are computed by summing the edge coefficients times $\det(a,b,h)$ over each unit interval. The checker compares the entire dictionary of nonzero values with $\{2\mapsto 2\}$. Reproduce from the repository root with

    .venv/bin/python -B roadmap/w3_wedge.py

## Transport and use

Map the three free generators to the chosen elements of $B$. Independence makes this map injective, so **every** transported tuple remains admissible. All edge formulas commute with this injection. Translate the integer coordinate by $i-2$ to select $[i,i+1]$. This proves the lemma.

If the displacement total $\mu$ must vanish as well, first clear the alternating moment and then clear $\mu$ by the two product families in the unit argument. For a product $H(s)H(k)$ one may take every transverse label in the subgroup generated by $s,k$ whenever that subgroup has at least three elements. Otherwise choose a third label arbitrarily. In the latter case the original subgroup is finite, so the enlarged subgroup still has rational rank at most one. All these corrections therefore have alternating moment zero. Equivalently, one can clear $\mu$ on the universal certificate before transport.

A finite alternating moment is a rational linear combination of wedges of independent triples, since a dependent triple already has zero wedge. Thus the construction clears all such moments by finitely many column subtractions, without introducing any terms of larger span.
