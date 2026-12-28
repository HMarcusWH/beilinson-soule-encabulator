# Simultaneous generation at several elliptic determinants

27 December 2026 · Research proof for review · [Torus comparison](TORUS-CYCLES.md) · [Terminal complex](TERMINAL-DIFFERENTIAL.md) · [Replay](shared_faces.py)

Let $k$ be algebraically closed of any characteristic, $C$ an elliptic curve with origin $O$, and $L_s=H^0(C,\mathcal O(sO))$. Use the [three-term complex](TERMINAL-DIFFERENTIAL.md#1-generators-and-signs), rational coefficients and $m\ge5$. Take any finite ordered set of $N\ge m+1$ general monic functions $H_i$ of pole order $m+1$ at $O$. Here monic refers to one fixed leading coefficient convention. For an ordered subset $F$ use $\epsilon(F,i)=(-1)^{\operatorname{pos}_F(i)}$, starting at zero. Write $F-i$ for deletion.

For $|F|=m$ and $i\in F$ let
$$
          E_{F,i}=\epsilon(F,i)[H_i\,;\,(H_j)_{j\in F-i}].
$$
Values are taken on $D_{H_i}$. These are signed projective rows with $m-1$ columns. In particular $\sum_{i\in F}E_{F,i}=R_{m-1}(H_F)$. Write $V_s$ for the [value of a general row](TERMINAL-DIFFERENTIAL.md#2-why-subdivision-is-enough-for-the-local-comparison).

**Shared-face theorem.** On the free space on the $E_{F,i}$, the joint kernel of
$$
                         c\longmapsto(\delta_{m-1}c,\ V_{m-1}(c))
                                                                    \tag{1}
$$
is exactly the span of
$$
      R_{m-1}\partial(H_U)=
               \sum_{j\in U}\epsilon(U,j)\sum_{i\in U-j}E_{U-j,i},
                    \qquad |U|=m+1 .                                \tag{2}
$$
Its dimension is $\binom{N-1}{m}$. One may use just the sets $U$ containing any chosen apex. The first map in (1) takes values in the actual projective rows **before** rank projection. The second takes values in $T_{m-1}$ modulo all lower projected deletions. The maps descend to the displayed span since the rows in it are distinct up to sign.

**Application.** Let $b$ be a sum of general $m$-column rows at order $m+1$, using any representatives, with $D_m V_m(b)=0$. Suppose only its **collected deletion** $\delta_m b$ is supported on the shared faces. Then
$$
                       b=R_m a + b_0,\qquad \delta_m b_0=0          \tag{3}
$$
in the untruncated projective space, with $a$ given explicitly in §3. There is no global choice of representatives required for $b$ or $b_0$. The summands of $b$ may come from different lists and the terms of $b_0$ may have arbitrary translation around loops of matched faces. If $b$ represents a prescribed primitive input up to the allowed moves, the [torus theorem](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations) kills its generic primitive projection modulo constants under the stated lower-weight hypothesis. This includes the elliptic weight-two, degree-four case over $\overline{\mathbb Q}$ with this support hypothesis. Section 4 allows additional faces.

Every sufficiently general [preparation](POLE-WINDOW.md#1-the-test-and-its-quantifiers) in genus one can be stopped at order $m+1$ to give $b$, and the terminal cycle condition holds by [the group calculation](TERMINAL-DIFFERENTIAL.md#4-every-prepared-group-input-is-a-cycle). We have **not** shown that its collected deletion always has the required support. Generality of each row separately does not imply joint generality of a whole list of functions realizing its identifications.

## 1. A common intermediate determinant

For $i,j\in F$ distinct put $s=H_j-H_i$. At $H_i$, lift the columns of $E_{F,i}$ by the differences $H_j-H_i$ in $L_m$. In computing $V_{m-1}$ the term at $s$ has columns
$$
                    H_i,\quad (H_l-H_i)_{l\in F-\{i,j\}} .          \tag{4}
$$
Its coefficient is $\epsilon(F,i)\epsilon(F-i,j)$. These are the negatives of the exterior faces when the parent comes first. The term from the other center $H_j$ has the opposite sign, determinant $-s$, and identical column values there. In particular the entire second descent from (4) cancels between these two occurrences for equal coefficients on the signed faces.

For fixed $F,i$ the function $H_i$ and its $m-1$ differences are independent general parameters in the monic affine space and $L_m^{m-1}$. These are general single-high lifts as used in [the comparison](COMPARING-LIFTS.md#1-a-common-comparison-for-two-lifts). For fixed $s$ the images of $H_i$ and the remaining differences are also general up to column scaling. The differences range over the evaluation hyperplane, and a monic $H_i$ ranges over the affine slice of the complementary leading coefficient one. After the common scaling this is the usual general situation. In detail the $m-2$ general columns can be translated to the hyperplane by the simultaneous lift equations, leaving the other column general and off that hyperplane. This also follows from [child dominance](SIMULTANEOUS-DESCENT.md#1-simultaneous-descent-on-an-open-set). The final $m-1$ outputs have the required flag tests by the same dominance in the last step. All uses here are on a finite intersection of dense opens.

Put $W=\langle H_l:l\in F\rangle$, a hyperplane in $L_{m+1}$. Evaluation on $D_s$ induces an isomorphism $L_{m+1}/ks\to k^{D_s}$ since the kernel is $s L_1=ks$. The columns of (4) span $W/ks$. The unique common scaling taking this hyperplane to the image of $L_{m-1}$ gives a linear map up to scalar
$$
               p_{s,W}:W\longrightarrow L_{m-1},\qquad
                   \ker p_{s,W}=ks.
$$
It is evaluation, pointwise multiplication by a unit, then unique lifting. It only uses the line $ks$ and $W$. Write the resulting lower determinants as
$$
 B_{F,ij}=p_{s,W}(H_i),\qquad C_{F,ij,l}=p_{s,W}(H_l-H_i).
$$
They do not change projectively when the pair is reversed. We need separation for B only.

## 2. Why a pair can be detected

**Claim.** For general functions the B determinants are distinct by $F$ and unordered pair, and none coincides with any C determinant.

First keep $F$ fixed. Translate all its functions by the same $t\in W\cap L_m$. For general $t$ the span $W$ and all differences remain unchanged. The C functions are fixed. Every B function varies projectively since $p_{s,W}$ restricted to $W\cap L_m$ has rank $m-2$. For two different pairs with differences $s,s'$ the restrictions have distinct kernel lines. If their B values agreed projectively throughout the translation family, the highest homogeneous part of their exterior product would imply
$$
                        p_{s,W}(t)\wedge p_{s',W}(t)=0
$$
for every $t$ in that space. Two linear maps of rank at least two with this property are proportional. Indeed compare two arguments with independent first images and their sum, then compare any other argument to one of these, using both for a kernel vector. This contradicts the kernel lines.

A B function also varies projectively with **each** label in $F$, holding the other functions fixed.

- For $x\notin\{i,j\}$ fix $s$ and vary $H_x$. The possible hyperplanes $W/ks$ contain the fixed $(m-2)$-dimensional span of the other images. They vary through a dense subset of the pencil of hyperplanes through it. Indeed monic functions fill an affine slice with full linear span, and the fixed span contains the image of $H_i$ on that slice. Distinct hyperplanes give distinct projective scaling vectors. This follows by dividing their normal rows by the fixed full-support normal of the lower evaluation hyperplane. Multiplication by $H_i$ on $D_s$ is invertible. Hence the B determinant varies.
- To vary $H_j$, keep $H_i$ and the other labels fixed and move $H_j$ within the monic slice of the original $W$. The span stays $W$ on a dense open. If the B value were constant, specialize $H_j$ along the line toward an existing $H_l$, $l\in F-\{i,j\}$. With $W$ held fixed the formula for $p_{s,W}(H_i)$ is regular projectively at that endpoint. Evaluation modulo the limiting difference is still surjective with one-dimensional kernel, the hyperplane normal still has full support, and the lifted value is nonzero. These are precisely the good conditions for the original pair $i,l$. The resulting equality of the B determinants for $ij$ and $il$ contradicts the fixed-$F$ comparison. Interchanging $i,j$ handles the other endpoint.

For different indexing sets vary a label of the B set absent from the other set. The other entry is fixed. This proves the claim without any assumption about coincidences among C determinants. It works in positive characteristic as well. The translations above are changes of functions over $k$, while orientations are taken over $\mathbb Q$.

## 3. Solving both equations

Write $c=\sum y_{F,i}E_{F,i}$. At $B_{F,ij}$ precisely two terms occur. Their signed columns agree with opposite signs by §1. The [flag functional](SIMULTANEOUS-DESCENT.md#5-a-lower-bound-in-genus-one) detects either one and kills all lower deletions. Thus $V_{m-1}(c)=0$ forces $y_{F,i}=y_{F,j}$. Conversely equal coefficients for a fixed $F$ cancel everything by §1, including all C outputs. Denote the common coefficient by $d_F$.

To read $\delta_{m-1} c$ at $H_i$, consider the ordered restrictions of $H_j$ for $j\ne i$. Generally their ratios for distinct ordered pairs are projectively distinct. Indeed one can vary a label appearing only on one side in the evaluation hyperplane. For reversed pairs the square of a general ratio is nonconstant across the points, as is seen by prescribing values at two points using the full-support hyperplane equation. Thus every ordered sublist here of length at least two has unique labels up to the prescribed reordering and has no negative stabilizer. This proves the distinctness used in the theorem, including for the secondary faces.

For $G=F-j$ containing $i$ the coefficient at the secondary face with columns $G-i$ has sign
$$
             \epsilon(F,i)\epsilon(F-i,j)=-\epsilon(G,i)\epsilon(F,j).
$$
Consequently the remaining equations, one copy for every $i\in G$, are
$$
                  \sum_{j\notin G}\epsilon(G\cup\{j\},j)
                                  d_{G\cup\{j\}}=0.
$$
This says $\partial d=0$ on the ordinary simplex of functions, where $d=\sum_F d_F(H_F)$. We already have $R_{m-1}d=c$. Cone to any one apex $p$, assigning coefficient $d_F$ to $(H_p,H_F)$ for $F$ omitting $p$. Then $\partial(p*d)=d$. This proves (2). The vectors containing $p$ have distinct opposite faces missing $p$, proving the dimension. Every vector in (2) satisfies both equations by $\partial^2=0$ and §1.

For the application put $c=\delta_m b$. The two hypotheses in (1) follow from $\delta^2=0$ and [compatibility of the differential](TERMINAL-DIFFERENTIAL.md#3-the-second-boundary-and-the-first-boundary). Set $a=-p*d$. Then $\delta_m R_m a=R_{m-1}d=c$, proving (3). Each function tuple uses only the chosen determinants. The rank of the resulting $b_0$ rows is unrestricted. In particular one must use the torus comparison before drawing a conclusion for a primitive.

## 4. A finite extension test

One can include other determinants and unrelated lists of representatives in this argument. Keep the shared faces of §§1–3. For each additional distinct signed face in the collected deletion compute its full $V_{m-1}$ value by good lifts. Choose any finite collection of lower flag functionals and form the rational matrix on **all** the faces. For each $F$ omit one shared face column and retain all the additional ones. If the retained matrix has full column rank then every additional coefficient is zero and the shared coefficients are constant on each $F$. Indeed the omitted column is the negative sum of its companions by §1. Now apply §3. This test permits overlapping lower determinants, provided the actual signed flag matrix has the indicated rank. For several lists with independent secondary faces one may omit one column per relation and cone separately in each list. No assertion of necessity of this rank test is made.

In particular the case of an empty shared list treats arbitrary deletion cycles and also cases where the extra columns are independently detected. The test only uses the collected faces. One may add a cycle such as [the one with nonzero wedge](TORUS-CYCLES.md#5-a-nonzero-wedge-with-incompatible-representatives) at any stage without changing (1). The theorem concerns detection of a prescribed primitive after the actual relations. It does not assert that every such cycle is a sum of top deletions at a single determinant.

## 5. Exact computation with seven determinants

Run

~~~sh
python3 -IB roadmap/shared_faces.py --engine ../Riemann-Encabulator-2
~~~

Use $m=5$ on $y^2=x^3+17$ over $\overline{\mathbb Q}$ and the [seven monic functions](shared_faces.py). The first is $(x+2)(x-2)(x-4)$. For the others the script uses the norm polynomial and $y=-a/b$ at a zero of $a+by$. It verifies simple disjoint divisors and the ratio tests. In the five-point algebra modulo $s$ use the basis $1,x,x^2,y,x^3$. The image of $L_4$ is cut out by the last coefficient. Requiring all four products of a scaling vector with (4) to have zero last coefficient gives the cofactor formula in the script. Pseudo-division multiplies every entry by the same nonzero integer. The scalar vector and the four lifted functions are computed over $\mathbb Q$. Good reduction at $1000003$ proves the required nonvanishings, unit tests and lower B flag conditions. Reversal of the pair gives the same inputs modulo $s$ by the function identities of §1.

| Quantity | Value |
|---|---:|
| Five-element sets and signed face coordinates | 21 and 105 |
| B determinants and signed occurrences | 210 and 420 |
| Other determinants and signed occurrences | 210 and 1,260 |
| Rank of the B comparisons | 84 |
| Additional independent deletion equations | 15 |
| Full matrix shape and rank | $350\times105$ and 99 |
| Joint kernel and incoming dimension | 6 |

The [RE2 rank checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/b4e60896ac063cd25b1fb6cc3028c845956969f4/verification/check_linear.py) verifies a unit minor on the 84 comparisons and a rank-99 certificate including all six kernel vectors. It rejects a sign reversal. The [relative image checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/b4e60896ac063cd25b1fb6cc3028c845956969f4/verification/check_relative_image.py) also checks the target opposite the first apex. It has 30 coordinates. The six other vectors must cancel on 75 exterior coordinates. Omitting any of them loses this target. These numbers happen to agree with some ranks in [the common-determinant replay](COLUMN-POOL.md#4-a-fully-overlapping-example), but the coordinates here are **four-column faces at seven determinants** and both sets of equations are checked.

The [rank-two test](RANK-TWO.md#5-shared-rank-two-configurations-in-any-genus) has a related shared family in every genus, with whole functions in the rows.

[Translated gluing](TRANSLATED-GLUING.md) extends the construction to repeated central rows given by different lifts. [Representative transfers](FLAG-TRANSFERS.md) treat changes of lifts in the flag equations.

**Open.** For arbitrary inputs, overlaps after evaluation may come from different lifts of a face, with no known representation by this family or its extension test. The general [closed chain condition](TORUS-CYCLES.md#4-consequence-for-simultaneous-equations) remains to be proved for every prescribed primitive, even in genus one.
