# Campaign 6 · Finite corrections for triangle chains

**Partial result.** The universal claim remains open. The [comparison](Comparison.md) identifies its exact obstruction with rational weight-two, degree-zero motivic cohomology, using Kupers–Rudenko–Sierra (2026). The [support theorem](Support.md) gives a sufficient criterion for a finite correction inside any characteristic-zero field. Both arguments are offered for mathematical review. No priority claim is made.

Start with a finite triangle combination which is closed, zero in affine coinvariants, and negated by inversion. Discard its triangles containing zero or infinity. Ignore the fixed labels $1,-1$ and count each pair $x,1/x$ once. Call the count $r$ and the transcendence degree of their field over the rationals $s$.

- **All inputs with $s=0$ or $r-s\le1$ admit finite corrections.** This includes all inputs on at most two reciprocal pairs. The argument for that small-support statement does not require the 2026 preprint.
- [The stronger pruning lemma](Pruning.md) also eliminates any pair of degree at least four over the remaining labels, and any cubic pair transcendental over the rationals. Apply the criterion to what remains. This allows arbitrarily many independent relations in the original input.
- The possible obstruction after pruning requires at least three pairs, positive transcendence degree and at least two independent equations. One explicit genus-one test in that range passes.
- In a separate direction, any projected filling over rational parameters specializes when the target labels stay distinct. Auxiliary labels may collide. Section 7 of the support note proves this criterion.

## What was computed

[The plan](PLAN.md) separates the conjecture, the exact tests and the release checks. The symbolic experiment factors every relevant cross-ratio comparison. Each row of the next table is a family of entire function fields. The three-pair row is restricted to irreducible factors involving all three variables with degree at least two in each, as required by the proof.

| Symbolic supports | Prime divisors | Generic case | Cases requiring explicit six-point fillings |
|---|---:|---:|---:|
| Two pairs | 936 | 1 | 4 |
| Three pairs, specified factors | 148 | 1 | 0 |

The four exceptional divisors have two nonzero projected basis images apiece. They are solved on the given labels. Rank counts, normalized polynomial digests, exceptional fillings and reusable RE2 native results are in [symbolic.json](symbolic.json). The first enumeration ignored pure even self-permutations as they leave oriented rows unchanged. An independent comparison counted 18 more divisors in two variables and eight more in three. The final tables include those factors. The two implementations agree on the exact polynomial lists, ranks and exceptional cases.

### A test beyond the support theorem

Use the ten labels
$$
(\infty,0,1,-1,x,1/x,y,1/y,xy,1/(xy))
$$
on the curve $x^2y-xy^2-xy+1=0$. With $X=1/x$ and $v=y/x$ this is birational to $v^2+(X-1)v=X^3$, a Weierstrass equation with discriminant $-28$. Thus $r=3$ and $s=1$. The curve was selected during exploratory searches for a nonzero projected space. This is a development test.

| Quantity | Dimension |
|---|---:|
| Full triangle space satisfying all three conditions | 25 |
| After removing the ambiguity at the two anchors | 12 |
| Image in the projective five-point space | 3 |
| Six-point boundary space | 24 |
| Six-point boundaries plus the three projected targets | 24 |

All three independent projected targets have [explicit certificates](elliptic.json). Each records the triangle $c$, the double cone $z$, the correction $w$ and the six-point chain $u$. In particular $dw=(h_0-h_\infty)c$, $\pi_5w=0$ and $z-w=du$. The solutions for the three projected basis images imply existence for all 25 dimensions on this support. They do not prove vanishing over the entire function field.

[elliptic.py](elliptic.py) uses a good reduction at $(2,75)$ modulo 1009 only to filter impossible equalities. Every accepted equality is checked modulo the defining equation over the rationals. [independent.py](independent.py) computes the same dimensions using all permutations directly over the curve, without that filter, and verifies the stored sparse corrections.

### Why the support can have to grow

For the nine labels $(\infty,0,1,2,1/2,-3,-1/3,6,1/6)$ the three conditions have a ten-dimensional solution space with one nonzero projected dimension. A dual witness excludes all corrections using these labels alone. Adding $-1$ gives the filling $4[012359]$ with indices in the displayed order and the added point last. Another nine-label input is repaired by adding $1$. See [examples.json](examples.json). Both negatives are support-relative. No claim is made that adding fixed points always suffices.

## Reproduction and evidence boundaries

Use Python 3.12 with SymPy 1.14.0, python-flint 0.9.0, GNU coreutils and Lean 4.35.0. Run the following from the research checkout.

~~~sh
sh campaign6/check.sh
~~~

This replays exact certificates without the native engine, verifies all hashes, repeats the polynomial classification independently with FLINT, tests damaged records and runs Lean. The offline checks reconstruct native inputs and verify the corresponding recorded results by their content keys. For full regeneration use the [Campaign 4 installation](../campaign4/README.md) of [RE2 a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) and a clean copy. The generation commands overwrite the three JSON records.

~~~sh
ENC="$(realpath ../Riemann-Encabulator-2/.mcp-local)"
for job in research examples elliptic
do
    "$ENC/venv/bin/python" -IB "campaign6/$job.py" --generate
done
sh campaign6/check.sh
~~~

[engine.py](engine.py) invokes RE2 core_linear and core_rank_check for 360 distinct systems, including 347 in the symbolic proof, eight on rational controls and five on the genus-one test. Repeated inputs are cached. SymPy selects independent rows, pivots or a block elimination when the native dimension limit is exceeded. The resulting vectors are checked against the full matrix. The 360 systems are subproblems and do not count independent conjectures.

[model.py](model.py) implements the anchor elimination. [scan.py](scan.py) and [classify.py](classify.py) generate the symbolic cases. [examples.py](examples.py) solves rational examples. [witnesses.py](witnesses.py) checks their sparse identities from scratch and rejects mutations. [Triangle.lean](Triangle.lean) checks four word-level identities including the double-cone boundary and closed extension, building on Campaigns 4–5. It does not formalize the classification, the comparison theorem or the universal conjecture.
