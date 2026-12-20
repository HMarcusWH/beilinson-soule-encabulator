# Campaign 12 · Tests outside the pilot

[The ten-pair argument](Ten.md) narrows a smallest height-three failure to **4–9 pairs**, subject to the earlier support results. It uses two new checks on the signed factor atlas.

The strongest new four-pair result here is a **full correction on a genus-three model with no active binomial in the Campaign 9 atlas**. Its five projected directions survive even after taking the span from each proper subset. The proof on this model is finite. We also obtain a family from finite projective orbits and account for the higher-index binomial components. None of the samples is an exhaustive classification of height three.

## 1. A direct construction

Let $\rho(z)=1/z$, and let $M$ be any projectivity sending $\infty$ to zero. Suppose a finite oriented four-chain $H$ satisfies $MH=H$. For example take a sum over a finite orbit. Put

$$
t=dH,\qquad c=t-\rho t,\qquad u=h_\infty h_0 H.
$$

Then $c$ is closed and anti-invariant. Since $\rho M$ fixes infinity it is affine, so $\rho t=\rho Mt$ has the same affine image as $t$. Also

$$
du=(h_0-h_\infty)H+h_\infty h_0t.
$$

The first term projects to zero because $Mh_\infty H=h_0H$. Inversion interchanges the anchors, so $\pi h_\infty h_0c=2\pi h_\infty h_0t$. Consequently

$$
w=h_\infty h_0 c-2du
$$

is the desired correction. This works over the input field, with arbitrary finite sums of such constructions. No motivic comparison or rank bound enters the proof.

[orbits.py](orbits.py) tests $M(z)=1/(B-B^2z/k)$ for $(n,k)=(3,1),(4,2),(6,3)$. In the coordinate $Bz$ the map is $v\mapsto k/(k-v)$, of order $n$ by iteration. The seeds prescribe the signed comparisons before computing the curve constraints. The 14 entries in [orbits.json](orbits.json) give order, seed type, $B$, pairs visible in the double cone, active binomial count and rank, counts of nonzero terms of $c$ and $u$, and number of surviving projected coordinates of the double cone. Only the 248 templates of Campaign 9 and their embeddings on four-subsets are counted. The ten-pair example has transcendence degree one, so it tests higher height. The separate minimality argument in [Ten.md](Ten.md) addresses that edge at height three.

## 2. Four complete support calculations

Use the labels $\infty,0,1,-1$ followed by each representative and its inverse. The assertions below hold at the generic point and in any extension with those same signed comparisons. At a specialization to algebraic coordinates the number-field result of Campaign 6 applies to arbitrary new inputs. Exclude all coincidences and undefined labels.

**Two three-cycles sharing two reciprocal pairs.** Take $B=y$, $k=1$, $a=x/y$, and the two orbits starting at $a$ and $1/a$. Impose $M(1/a)=1/M(a)$. Clearing the nonzero denominators gives the single equation

$$
g=(1-x)(y^4-xy^2)+x=0.
$$

Use the four representatives $a,M(a),M^2(a),M^2(1/a)$. The program checks the identified pair, distinctness of the remaining labels and irreducibility. As a quadratic in $x$ the discriminant of $g$ is

$$
(y^2-y-1)(y^2-y+1)(y^2+y-1)(y^2+y+1).
$$

The eight roots are distinct. The double cover over $y$ therefore has genus three by Riemann–Hurwitz. We use this as a model for the coordinates. Nonconstant $a$ implies their transcendence degree is one. All 248 binomial tests are negative. The two orbit examples in §1 give particular inputs. The following computation addresses all inputs on the same labels.

**Rank-one controls.** Use $x^2+xy^2-x-1=0$ and the four representatives $x,y,-x,2-x$ or $x,y,-x,2+x$. The first three labels come from a [Campaign 7 model](../campaign7/Examples.md). Both sets have active binomial rank one.

**Five-pair test.** On $x^2=y^3-y$ set $a=x$, $k=1$, $B=y+3$ and use $a,M(a),M^2(a),M(1/a),M^2(1/a)$. The first member of the second orbit is already the reciprocal of $a$. The four-subset binomial tests are negative.

| Representatives | All triangles | Admissible dimension | Projected rank | From omitting pairs | Six-boundary rank |
|---|---:|---:|---:|---:|---:|
| Four on the genus-three model | 220 | 32 | 5 | 0 | 96 |
| Four ending in $2-x$ | 220 | 35 | 3 | 3 | 93 |
| Four ending in $2+x$ | 220 | 35 | 3 | 3 | 93 |
| Five on the elliptic model | 364 | 40 | 4 | 0 | 239 |

[alltri.py](alltri.py) takes **all** ordered-by-index triples. It imposes ordinary deletion, the affine quotient and $1+\rho$ simultaneously. Triangles containing infinity vanish in the affine quotient by the odd symmetry exchanging their finite points. The finite triples are identified by their signed affine ratios with odd stabilizers set to zero. A valid modular specialization filters comparisons. Every accepted comparison is checked by clearing denominators modulo the irreducible equation. An exact identity necessarily passes the filter, because all pairwise determinants remain nonzero. The same procedure, with two projective ratios, constructs the projected five-space.

The full nullspace is verified by multiplication and rank. Apply the double cone and project. For each pair, set all triangle coefficients involving the pair **and neither anchor** to zero in that nullspace. The rank of the sum of those projected subspaces gives the penultimate column. This even permits terms killed by the double cone. A zero there excludes generation by such omissions on this support. It says nothing about representations using other labels.

The last column uses only six-words containing both anchors. Adjoining the entire projected nullspace does not increase that rank in any case. For a basis of each projected image RE2 solves after exact elimination. Each solution is checked against the full matrix. [triangles.json.gz](triangles.json.gz) contains the native records and 15 pairs of sparse triangle and six-chains. [direct_tri.py](direct_tri.py) independently verifies all three original conditions and the five-point correction by every permutation with no modular filter, and rejects one deleted six-word per case. Thus any admissible chain on the indicated labels is covered by linearity, even if its projection is zero.

## 3. Higher-index equations

[smith.py](smith.py) processes all 108 remaining higher-index equation-pair orbits from Campaign 9, representing 6,948 equation pairs. If $UMV=D$ for the exponent matrix, row operations transform the two right sides to $a,b$ and the column change gives the two constant equations $\alpha^{d_1}=a,\ \beta^{d_2}=b$. Two further independent characters are free. The change of basis is checked unimodular, including after shortening the free basis.

For $d_1=1$ factor $Z^{d_2}-b$ over $\mathbb Q$. Otherwise the only case here is $(2,2)$. Use $Z=\alpha+2\beta$ with

$$
(Z^2-a-4b)^2=16ab,\qquad
\alpha=\frac{Z^2+a-4b}{2Z},\quad
\beta=\frac{Z^2-a+4b}{4Z}.
$$

The program checks $a\ne4b$, squarefreeness, factorization and both inverse equations on each component. [components.json](components.json) records the orbit, multiplicity, index, minimal polynomials and the four Laurent coordinates over each explicit number field, including the active equation indices when the labels are distinct.

| Disposition before a third relation | Components counted across charts |
|---|---:|
| Forced label collision | 50 |
| Some other active pair has index one | 8 |
| Still to analyze | 89 |

The 89 have constant-field degrees 2, 3, 4 and 6 with counts 66, 3, 17 and 3. They are **not 89 counterexamples**. The components describe two constraints, before one imposes further relations. A full third-relation analysis over those number fields and a census with fewer binomial equations remain open.

## 4. Independent principal-unit tests

[probe.py](probe.py) forms products with repetition and groups them by proportional nonzero residue modulo the chosen prime. [blind.py](blind.py) uses 18 deterministic lists, including changed coordinates, a nonmonic prime, powers, the Gaussian residue field, mixed-variable coefficients, a cubic model and eight seeded perturbed grids. The generator does not read the previous triangle fillings. The perturbed grids contain a deliberate additive coincidence and are not an unbiased sample.

Across these lists 459 columns give 79 independent exterior-kernel directions, counting separately by list. One cubic list has zero kernel. The other directions use 1,577 pure moves in total. Every generated combination is expanded with the independent verifier. The 102 payloads and the solutions are in [blind.json.gz](blind.json.gz). These tests extend the evidence beyond the original charts. They do not prove termination on an arbitrary new list.
