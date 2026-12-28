# Exact flag equations for the elliptic terminal image

28 December 2026 · Research proof for review · [Grid comparison](TERMINAL-GRIDS.md) · [Terminal differential](TERMINAL-DIFFERENTIAL.md) · [Replay](terminal_flags.py)

Use the [five-column quotient](TERMINAL-GRIDS.md) in the signed elliptic test. The defining relations involve **all** deficient arrays and all deletion cycles, potentially using columns outside any finite list. On general inputs there is an exact way to eliminate these relations before solving for the incoming coefficients. It works separately at each determinant, and the incoming coefficients are then solved for **jointly** across determinants.

**Result.** Replace every five-column basis by 120 signed flags. Replace every candidate $D_6$ by the signed images of its 720 source flags, each with five insertions. Equality on the resulting ordinary flag coordinates is necessary and sufficient for equality in the quotient on the indicated inputs. This tests any finite candidate family even when different determinants share rows and no compatible column representatives have been chosen. Section 4 checks a filling with three different order-six determinants and 600 shared flag rows.

[Representative transfers](FLAG-TRANSFERS.md) give an alternative test directly on the collected deletion of a stopped group preparation. [Translated gluing](TRANSLATED-GLUING.md) solves a family with incompatible lifts.

**Open.** We have not proved existence of a sufficient finite family of incoming columns for every prescribed target. Exhausting candidate lists gives a positive search. A negative result on one list excludes only that list.

## 1. When flags detect the entire quotient

Fix an $s$-point zero set $Z$ and put $V=k^Z$, with $k$ algebraically closed. Use rational oriented chains. Take the full simplex $X$ on lines with no vanishing coordinate, the subcomplex $K$ on lists failing to span $V$, and simultaneous translation by $G=(k^\times)^Z/k^\times$. Let $C_j$ be the oriented chains of length $j+1$ and $\delta$ be signed omission. Thus the relevant quotient is
$$
 Q_s=C_{s-1}(X)_G\ \big/\!
       \left(C_{s-1}(K)_G+\ker(\delta:C_{s-1}(X)_G\to C_{s-2}(X)_G)\right).
$$
The rank convention is important. The kernel is formed before discarding anything.

For an ordered basis $v$ take
$$
 \mathcal F(v)=
 \sum_{\pi\in S_s}\operatorname{sgn}(\pi)
    [\langle v_{\pi(1)}\rangle\subset
      \langle v_{\pi(1)},v_{\pi(2)}\rangle\subset\cdots\subset
      \langle v_{\pi(1)},\ldots,v_{\pi(s-1)}\rangle]_G .              \tag{1}
$$
Collect complete flags by their $G$-orbits, without further relations. A basis is good here if the span of every nonempty proper sublist has trivial stabilizer in $G$. For example, nonvanishing of every square minor suffices. For a subspace of dimension $j$ the nonzero Plücker coordinates force all products of $j$ coordinate multipliers to be equal, so comparison of subsets differing in one place forces all multipliers equal.

**Lemma.** On finite sums of good bases, two sums agree in $Q_s$ if and only if their full flag coefficients in (1) agree. In the necessary direction extend (1) by zero on deficient lists. It then vanishes on the full defining relations, with no goodness restriction on those relations.

**Proof of necessity.** On an oriented list of length $s-1$ sum over all orders with permutation signs, sending a nested sequence of initial sublists to the sequence of their spans. Assign zero for a repeated span. This is the usual subdivision followed by the span map. Applied after $\delta$ to a basis it gives (1) up to the single sign $(-1)^{s-1}$ of moving the omitted entry to the end. On a deficient list of length $s$, all spans including that of the whole list are proper. Subdivision and taking spans commute with boundary. Every length-$s$ flag of these spans has a repetition since the positive dimensions are bounded by $s-1$. Its boundary is zero in normalized chains. Thus the construction after $\delta$ kills all deficient lists as well as all deletion cycles. It respects translation.

**Proof of sufficiency.** Only finitely many orbits of proper spans of the given bases are needed. For each such subspace $H$ choose a unit line $a_H\subset H$ equivariantly. This is possible by the stabilizer hypothesis and the presence of the old lines. For a nonempty proper face $S$ of an input basis put
$$
      b(S)=a_{\langle S\rangle}* b(\delta S)
$$
using the augmentation at the empty face. The cone prepends the chosen line, with repeated entries zero. The same choice for every occurrence of $H$ ensures that $b$ factors through the oriented flags of spans. More explicitly its expansion gives the subdivided chains with each vertex $H$ sent to $a_H$. This follows by induction from the cone formula, since putting the largest face first accounts for the deletion sign. It commutes with $\delta$.

Construct a homotopy on these same faces by $h(\varnothing)=0$ and
$$
      h(S)=a_{\langle S\rangle}*
                  \big(S-b(S)-h(\delta S)\big).
$$
The parenthesis is a cycle by induction. Hence $\delta h+h\delta=1-b$, and every term stays in the span of $S$. The operations are alternating and equivariant on the required faces. For an input sum $x$ with zero flag coefficients in coinvariants, $b(\delta x)=0$ there. Consequently $\delta x=\delta h(\delta x)$. Every length-$s$ term of $h(\delta x)$ is deficient. This exhibits $x$ as a deficient chain plus a deletion cycle, proving the lemma. The construction needs no common lifts of translated face identifications.

## 2. Canonical flags without ordering the roots

For the elliptic application use $s=5,6$ and a determinant $f$ of exact order $s$ with simple affine zeros $Z$. Write $L_j=H^0(E,\mathcal O(jO))$. For each flag occurring in (1), the penultimate space has a full-support annihilator, since its stabilizer is trivial. There is a unique translation in $G$ taking it to
$$
                \{x:\ \textstyle\sum_{P\in Z}\lambda_P x(P)=0\},
                \qquad \lambda_P=(\omega/df)(P).
$$
Indeed a diagonal scaling acts on the annihilator by inverse scaling. Use the [evaluation isomorphism](STRICT-GRIDS.md#1-the-extension-spaces) to lift this space to $L_{s-1}$. The proper initial spans now give an ordinary complete flag there. Two translated flags agree exactly when these lifted flags agree. The determinant itself stays part of the key.

Concretely if column $i$ is last, the lifted functions before it are the $t_{ij}$ of [the terminal formula](TERMINAL-DIFFERENTIAL.md#1-generators-and-signs), in the order of the preceding columns. The proof uses the $i$-th inverse row divided by $\lambda$. This rule can be implemented by the weighted trace pairing in the finite algebra of the divisor. It requires no simultaneous ordering of roots of different determinants. The flag is recorded by the projective Plücker coordinates of each initial span.

## 3. Five insertions compute the incoming map

Take a six-column input $(f,V)$ in [the comparison theorem](TERMINAL-GRIDS.md). Use a basis with good flags and good children. This holds generally by [child dominance](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set). In a source flag write $j$ for the first index, $i$ for the last, and $K$ for the ordered list between them. The canonical flag in $L_5$ starts with $g=t_{ij}$ followed by the four $t_{ik}$ for $k$ in $K$.

Take the remaining four functions in that order, restrict them to $Z_g$ and insert $f$ in each position $p=0,\ldots,4$. Use the sign $(-1)^{5+p}$ times the original flag coefficient. Take the flag of each resulting list, in the coordinates of §2 at $g$. This construction depends only on the source flag and $f$. An upper triangular change preserving the successive spans adds multiples of $g$ and earlier vectors to later vectors and rescales them. At $Z_g$ this does not change any of the flags after insertion. A different scale of $f$ has no effect.

The resulting map $\mathcal B$ on flags satisfies
$$
                  \mathcal F D_6(f,V)=\mathcal B\mathcal F(f,V).      \tag{2}
$$
In fact the sign of the order $(i,j,K)$ is the coefficient $(-1)^{i+j-\mathbf1_{j>i}}$ of that child multiplied by the sign of $K$ relative to increasing order, with indices numbered from zero. Changing to $(j,K,i)$ reverses this sign. Inserting $f$ at position $p$ contributes $(-1)^p$ on the child side. All permutations of every child occur exactly once.

For the prescribed elliptic test take the general five-column sum $T(z)$ of [the one-label calculation](FIVE-SYMBOLS.md). Use the general representatives in its basis decomposition. For each candidate $(f_i,V_i)$ build the column on the right of (2). The equation is
$$
                 \mathcal F T(z)=\sum_i c_i \mathcal B\mathcal F(f_i,V_i)
                         \quad\text{on all flag keys}.              \tag{3}
$$
For any fixed finite list this is ordinary rational elimination. The lemma gives a finite deficient correction whenever (3) holds. The [terminal comparison](TERMINAL-GRIDS.md#5-necessity-and-sufficiency) then gives vanishing of the prescribed class. Conversely if the class vanishes, sufficiently large general preparations admit a finite solution by the same comparison. In this direction the twenty-grid sources are general bases over their determinant data, so all needed goodness conditions hold. One can specialize a finite identity preserving nonzero minors and identities of flags before running the ground-field sufficient test. There is no need to test transcendence degree on the ground field.

## 4. A filling across three different determinants

Run

~~~sh
python3 -IB roadmap/terminal_flags.py --engine ../Riemann-Encabulator-2
~~~

Use $y^2=x^3+17$, $h_0=(x^2-4)(x-4)$, $p=4+x+3x^2+(2+x)y$ and $h_t=h_0+tp$ for $t=1,2,3$. Use the same six functions listed in [the replay](terminal_flags.py) for the columns on each divisor. The five trailing functions start with $p$ and span $L_5$. The first has a nonzero $x^2y$ coefficient. Reduce $x^3$ using $h_t$ after multiplication. The coefficient of $x^2y$ on the resulting representative of order at most seven gives the residue functional up to a common scalar. Indeed this coefficient cuts out the evaluation image of $L_5$ and the six displayed monomials $1,x,x^2,y,xy,x^2y$ give a basis. Reduction lowers pole order and a function of order at most seven vanishing on the divisor is a constant multiple of $h_t$.

The script computes the paired dual and all lifts in characteristic zero. It checks openness by good reduction. At size five it tests the unit entries of the child basis and its dual using [the second pairing](TERMINAL-GRIDS.md#4-twenty-grids-give-the-terminal-differential). It verifies that $a^2,ab,b^2$ are independent for every pair on each side. This ensures trivial stabilizer of every two-dimensional span. Indeed its five projective coordinate evaluations include at least three distinct points of the projective line, forcing a projectivity fixing them to be the identity. The unit entries then force scalar multiplication. Pass to the dual for dimension three. The line and hyperplane tests use the unit entries directly. For computing (2) it suffices to normalize the source flags by their full-support hyperplane annihilators. The quotient lemma is needed on the children.

The two computations of (2) agree for all three inputs. Each contributes 3,600 distinct flags. Together they reach 72 order-five determinants and 9,600 flags. Exactly 600 flags are common to each pair and to all three, with the same signs. One determinant contributes 120 of these, eight contribute 60 each. Take coefficients $(1,-3,2)$. The shared flags cancel, leaving 9,000 flags. [RE2 exact elimination](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/d6bd63f748196c6728807f4a00d954a2ed86b5ff/verification/check_relative_image.py) reconstructs the coefficients. The full rank is three and the rank on the 600 exterior flags is one. Removing any column prevents this solution within the remaining list. This constructed terminal image is taken before either sign. Equation (3) for arbitrary group inputs remains open.
