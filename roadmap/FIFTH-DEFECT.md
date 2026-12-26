# Replacing one mark in defect five

26 December 2026 · Research proof for review · [Simple cubes](TREES.md#1-the-chains-and-signs) · [Defect](DEFECT.md#1-defect-and-a-distinguished-orientation) · [Remaining quotient](CLOSURE.md#2-what-would-close-the-elliptic-case)

Work on an elliptic curve over $\overline{\mathbb Q}$ in the rational signed cubical complex $\mathcal C$. Write $D_r$ for the subcomplex of defect at most $r$. The mark replacement below holds before translations and inversion. Section 4 gives its application in the odd translation quotient.

**Result.** In any five-cell of defect five choose an arbitrary mark and either of its two faces. A single six-boundary, modulo $D_4$, replaces the five-cell by at most **one** five-cell with the chosen mark changed and the other four marks unchanged. The new mark is outside all five original marks. The opposite four-face is shared, up to orientation. The proof includes double intersection divisors. There is no claim that repeated changes must eventually lower the defect.

## 1. Opposite even corners

An even corner means its bundle has even degree. In a $p$-cell of defect $p$, the bundle at every even corner is semistable. A line of greater than half its degree would have defect less than $p$. There is a line of half the degree by the [elliptic bundle argument](TREES.md#5-a-single-bundle-in-genus-one). Every such line is transverse to **all** marked flags, again by the defect bound. Call these lines maximal.

Each of the ten faces of a five-cell of defect five has defect four. Indeed each line's defect drops by at most one. A nonsimple four-face would have a nonscalar endomorphism with constant characteristic polynomial. Distinct eigenvalues give a splitting with the flags on the summands. The two line defects then sum to four. A repeated eigenvalue gives a nonzero nilpotent after scalar subtraction. The saturated kernel $L$ receives a nonzero map from the quotient vanishing at all flags transverse to $L$, so $\delta_L\le0$. Both contradict the lower bound of four. Now apply the [upper bound for simple cells](DEFECT.md#1-defect-and-a-distinguished-orientation).

Fix a four-face $F$ of defect four. Two opposite even corners differ by reversal at its four marks $x_1,\ldots,x_4$. Choose one maximal line at each corner and view both as generic lines in the same bundle at the first corner. Normalize that bundle to degree zero by a twist. The first line has degree zero. The second line is saturated of degree $-2$ here and agrees with all four flags. Indeed it was transverse at all four marks after reversal. Going back across a transverse flag preserves the line's degree as a subline of the original bundle, with the flag there now aligned. Locally the modified bundle has basis $e_1,\pi e_2$ with reversed flag $\pi e_2$. Transversality means the coefficient of $e_1$ is a unit. Thus there is no saturation correction on inclusion in the old bundle.

The determinant of the two inclusions has a zero divisor of degree two disjoint from the four marks. At each zero the lines give a common flag. We will need the following fact.

**Lemma.** The union of the supports of these divisors over opposite even corners and all choices of maximal lines has at least two distinct points.

## 2. Proof of the lemma

Suppose the union consists of one point $o$. Use it as origin. All the indicated divisors equal $2[o]$. At every even corner the maximal line is unique. Indeed two distinct maximal lines would have nonzero determinant of degree zero, so their fibres are distinct everywhere. They could not both match a fixed line at the opposite corner at $o$. Moreover the quotient by the unique maximal line is isomorphic to it. Otherwise the extension of the two degree-equal line bundles would split by Serre duality.

Normalize one even corner $D$ by its maximal line, so that
$$
                 0\longrightarrow\mathcal O\longrightarrow D
                    \longrightarrow\mathcal O\longrightarrow0 .
$$
Let $A=\{1,2,3,4\}$. For each even subset $I\subseteq A$ let $L_I$ denote the maximal line after modifying at $I$, included in $D$. As in §1 it is saturated, has degree $-|I|/2$ and agrees with the flags exactly at $I$. Consequently these are distinct generic lines. Write $d_{IJ}$ for the determinant of their inclusions, a section of $L_I^{-1}L_J^{-1}$. Write $0$ as an index for $\varnothing$.

For a two-element subset $I=\{i,j\}$ put $\operatorname{div}(d_{0I})=[z_I]$. Since the determinant after modification at $I$ is $L_I^2$, we have
$$
          2z_I=x_i+x_j,\qquad \operatorname{div}(d_{0A})=2[o].
$$
Throughout, sums of points outside divisors denote group sums. For $J=A\setminus I$, the determinant $d_{IJ}$ has divisor $2[o]$. Indeed the degree is two, and away from the four marks the inclusions are unchanged by modifications. Hence $z_J=-z_I$. The divisor of $d_{AI}$ contains $[x_i]+[x_j]$, has degree three and has group sum $z_I$. Its remaining point is $-z_I$.

**A restriction from determinants.** Write $z=z_I$ and $J=\{k,l\}$. The determinant identity on four lines expresses $d_{0I}d_{AJ}$ and $d_{0J}d_{AI}$, up to signs, as sections whose difference is $d_{0A}d_{IJ}$. The three divisors are respectively
$$
       2[z]+[x_k]+[x_l],\quad 2[-z]+[x_i]+[x_j],\quad 4[o].
$$
Divide the first two sections by the third. We get functions differing by a nonzero constant, with poles bounded by $4[o]$. If $z=-z\ne o$, both vanish at $z$, which is impossible.

Take a short Weierstrass equation $Y^2=X^3+uX+v$ with origin $o$. The space of functions with poles bounded by $4[o]$ has basis $1,X,Y,X^2$ by their distinct pole orders and Riemann–Roch. For $z\ne o$ the first function therefore has form
$$
                        \alpha X^2+\beta X+\gamma Y+\eta .
$$
It is critical at both $z,-z$ by the two double zeros and the constant difference. Also $\gamma\ne0$, since its values at $z,-z$ differ. We have $Y(z)\ne0$, so $X$ is a local coordinate there and at $-z$. Subtracting the two derivative equations gives
$$
                          3X(z)^2+u=0.                              \tag{1}
$$
In particular the tangent is horizontal.

The three points $z_{12},z_{13},z_{14}$ are distinct up to sign. Equality of two would imply equality of the other marks by doubling. Equality with the negative of another would give the same contradiction using the complementary pair. Equation (1) allows at most two nonzero choices up to sign, so after relabeling $z_{12}=z_{34}=o$. Write the four marks as $a,-a,b,-b$. The points $z=z_{13}$ and $w=z_{14}$ are nonzero and have distinct $X$ coordinates.

**A restriction from the affine bundle.** The complement of $L_0$ in the projective bundle of lines in $D$ is an affine line bundle with transition functions given by translations. Indeed use local splittings of the normalized extension above and write the other lines as $(f,1)$. Write $f_I$ for the resulting local rational coordinates of $L_I$ for $I\ne\varnothing$. Their differences are global rational functions. The pole divisor of $f_I$ in these charts is exactly the zero divisor of $d_{0I}$, by saturation.

For $\xi=z$ or $w$ define
$$
                 g_\xi=\frac{Y+Y(\xi)}{X-X(\xi)} .
$$
This has precisely simple poles at $o,\xi$, with the same principal part at $o$ for all choices of $\xi$ including their negatives. The apparent pole at $-\xi$ is removable. For $I=13,14,24,23$ we thus have
$$
                  f_I-f_{12}=c\,g_{z_I}+c_I .
$$
The nonzero coefficient $c$ is common because the pole at $o$ on the left always comes from $-f_{12}$. After this pole is removed the remaining function has at most one simple pole and is constant by Riemann–Roch.

Take $I=13$ or $14$ and $J$ its complement. At $o$ the two coordinates $f_I,f_J$ are regular and agree. Also $g_{z_I}-g_{-z_I}$ vanishes at $o$, so $c_I=c_J$. At $a$ the lines $L_I,L_{12}$ agree with the first flag, and at $-a$ the lines $L_J,L_{12}$ agree with the second flag. These flags are transverse to $L_0$. It follows that
$$
                g_{z_I}(a)=g_{-z_I}(-a)=-g_{z_I}(a).
$$
Hence $Y(a)=-Y(z_I)$, also if $a=-z_I$. In particular $Y(z)=Y(w)$. The polynomial $X^3+uX+v-Y(z)^2$ would have two distinct double roots by (1), a contradiction. This proves the lemma.

## 3. The single replacement

Reorder and orient the given five-cell $Q$ so that the chosen face $F$ is obtained by forgetting mark five. Use the ordering of §1 on $F$. The lemma supplies opposite even corners of $F$, maximal lines $L,M$ there and a common point $t$ outside all five marks. Use the first corner as starting corner of $Q$. Append $t$ as the sixth mark with the common flag to form $N$. This remains simple since the old five flags forced scalar endomorphisms.

Both lines still have defect five. At their respective even corners of $Q$ they are transverse to every old mark. On $N$ each is also aligned at $t$. Consequently

- at each of the first four positions, forgetting in its own corner lowers the defect of the corresponding line by one, covering **both** half-faces since their corners differ there,
- forgetting the fifth mark lowers the defect using either line,
- modifying at $t$ lowers the defect using the aligned line.

The only possibilities left are forgetting $t$, giving $Q$, and modifying at mark five and forgetting it, giving $Q'$. The latter has marks $x_1,\ldots,x_4,t$ and forgetting $t$ in it gives the original face opposite $F$. With the indicated order, [the signed differential](TREES.md#1-the-chains-and-signs) gives
$$
                     dN=Q+Q'\pmod{D_4}.                           \tag{2}
$$
Read $Q'$ as zero here if discarded or of lower defect. If $Q$ was first reordered or reversed, retain those signs on returning to the original conventions. Thus in relative degree five a selected mark can always be changed in one step. The construction uses only the finite corner list and divisors of degree two, except that a choice of one maximal line suffices at an opposite corner with several choices. At a corner with two or more maximal lines, one can take two of them and fix the line at its opposite. Their disjoint fibres already guarantee the needed choice.

## 4. Which extra relations this tests

Use odd translation coinvariants in this section and suppress them in the notation. Keep $K$, $R$ and $R_5$ of [CLOSURE §2](CLOSURE.md#2-what-would-close-the-elliptic-case). The subscript in $R_5$ refers to the **five terms** in a quartic relation. Write $R_{\le4}\subseteq R$ for the image using all five-chains of defect at most four whose boundary lies in $D_3$. Thus
$$
                         R_5\subseteq R_{\le4}\subseteq R .
$$

**Correcting a single generator.** For each signed four-cell of defect four use the [one-cell descent](DESCENT.md#1-every-four-cycle-reduces-to-defect-at-most-three) to choose a five-cell $h(c)$ with $c+dh(c)\in D_3$. This five-cell belongs to $D_4$ because the new flag is aligned with the distinguished line. Extend linearly on a basis in the quotient and put $h=0$ on $D_3$. Cells killed by signs need no correction. For a five-cell $Q$ set
$$
                Y_Q=Q+h(dQ),\qquad dY_Q=(1+dh)dQ\in D_3.
$$
Read $b_Q\in K$ from $dY_Q$ by [SWITCHES §1](SWITCHES.md#1-two-ends-of-each-incidence). At most ten corrections are needed. Each corrected face leaves at most nine four-cells because its own coefficient cancels in a ten-face boundary. Thus at most ninety four-cells contribute before collecting terms. These are counts per generator in the signed quotient.

The $b_Q$ span $R$. Indeed for any five-chain $Y$ with boundary in $D_3$ we have $h(dY)=0$. Taking just the generators of defect at most four similarly spans $R_{\le4}$. Different choices of $h$ give the same cosets modulo $R_{\le4}$. Moreover the construction vanishes on six-boundaries by $d^2=0$. Hence there is a surjection
$$
           H_5(\mathcal C/D_4)\ \longrightarrow\ R/R_{\le4},
           \qquad [Q]\longmapsto b_Q\bmod R_{\le4}.               \tag{3}
$$
There is no relative differential out of degree five since every four-cell is already in $D_4$.

**Signed graph.** Take one oriented representative per nonzero defect-five basis element. For (2) put an edge recording the resulting equality between the two generators up to sign. Mark a vertex zero when the second term drops out. A component containing a marked zero or a loop of negative sign contributes zero. Otherwise all vertices in a component give one generator up to sign. This is exact for the quotient by the displayed moves alone. Indeed in a surviving component the product of signs along a path from any fixed base vertex gives a well-defined signed functional taking value one at that vertex. Only finite paths and chains are used, even in infinite components.

For a spanning list modulo $R_{\le4}$ it therefore suffices to take one $b_Q$ per surviving component. For an exact presentation of the **source** of (3), impose also the signed boundaries of all remaining six-cells on these components. By the defect bound one need only consider defect five and six there. The target of (3) may have further identifications.

The [cap presentation](EXTRA-BOUNDARIES.md) further reduces the contribution through defect four to quartics and at most three differences per orbit of four-cells of defect four.

In particular, to prove generation by all higher boundaries it suffices to span $K$ by $R_{\le4}$ and those component representatives. The replacement lemma gives neither a decreasing order on the components nor a proof that their classes span the needed quotient. It does not show that the five-term quartics already suffice.
