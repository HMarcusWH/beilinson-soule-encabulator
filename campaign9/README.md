# Campaign 9 · Three independent algebraic constraints

**Two results for review.** Under the earlier field and support results, a smallest counterexample of height at most three would have **4–10 reciprocal pairs**, down from 4–18. At four pairs and transcendence degree one, a finite correction exists whenever two active binomial comparisons have exponent rows whose two-by-two minors have gcd one. The third relation is arbitrary. This covers, for example, the four pairs represented by $x,y,xy,x/y$ on any curve where the labels are distinct.

Read the [campaign plan](PLAN.md), [support bound](Bounds.md), [four-pair proof](FourPairs.md) and [genus-two example](FourPairs.md#a-genus-two-example). The results use the [Campaign 6 field comparison](../campaign6/Comparison.md), [three-pair result](../campaign7/ThreePairs.md) and [Campaign 8 classification](../campaign8/TwoConstraints.md). These are computer-assisted mathematical arguments for review. They have not been formalized in Lean. The full height-three case and the unrestricted conjecture remain open.

## What the search found

The 135 valid charts give 3,448,448 chart and polynomial combinations. Of these, 44,846 increase the affine kernel dimension after elementary field cases are removed. A second computation uses signed affine classes to reconstruct the exceptional spaces.

| Sufficient step | Cases |
|---|---:|
| Generic lifts and supports omitting a pair | 32,466 |
| Projection of that span | 5,071 |
| Explicit fillings on the original labels | 7,091 |
| Fillings with one extra point | 218 |

The last two rows required 7,599 spanning directions in all. On the 218 enlarged cases, exact left-kernel checks exclude a filling on the original twelve labels for each of the 222 recorded residual targets. All 222 have verified fillings using **exactly one extra point**. This minimum applies to these targets on these supports. The general existence arguments can use other points.

RE2 supplied 1,775 distinct linear systems for the first pass and four in the one-point refinement. Two of the latter were already present, for **1,777 distinct inputs overall**. Repeated systems are cached. The proof uses the native core_linear and core_rank_check operations together with exact rational reconstruction. The [example checks](examples.py) independently verify three original chains without the modular filter and reject three damaged inputs.

## Reproduce the results

The tested environment used Linux, Python 3.12, python-flint 0.9.0, SymPy 1.14.0, GNU coreutils and POSIX fork. Keep assertions enabled. Start at the repository root. The following short test uses only Python, python-flint and the two files examples.py and examples.json.

~~~sh
python3 -B campaign9/examples.py
~~~

For full offline replay use the following command. It checks manifests for Campaigns 6–9, reruns the new enumerations and exact rank tests, and checks all submitted systems and witnesses. Earlier campaigns have separate replay commands.

~~~sh
JOBS=6 sh campaign9/check.sh
~~~

For fresh generation, use a separate checkout with [RE2 at a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) installed as in [Campaign 4](../campaign4/README.md). Both Python packages must be available to its virtual environment. The following overwrites the result files. Start with a new checkpoint directory for each change of inputs or code.

~~~sh
set -eu
export JOBS=6
ENC="$(realpath ../Riemann-Encabulator-2/.mcp-local)"
work="$(mktemp -d)"
python3 -B campaign9/generate.py "$work"
"$ENC/venv/bin/python" -B campaign9/native.py "$work"
"$ENC/venv/bin/python" -B campaign9/augment.py "$work"
python3 -B campaign9/bundle.py "$work"
python3 -B campaign9/extract.py --generate
python3 -B campaign9/defects.py --generate
"$ENC/venv/bin/python" -B campaign9/single.py --generate
~~~

The Python replays compare decompressed content where applicable. Compressed byte hashes can depend on the gzip version. The native solver has a 24-column limit. The adapter uses exact elimination and back substitution for larger systems. Four charts (184, 195, 208 and 209) needed primitive basis columns to fit native arithmetic. Dividing by integer content leaves rational spans unchanged.

## Evidence map

- [private.py](private.py) checks the private-variable shapes, coefficient specializations, irreducibility tests and mixed triples used in [Bounds.md](Bounds.md). It reads the pinned Campaign 8 atlas.
- [charts.py](charts.py) builds the orbit and coordinate tables. [audit.py](audit.py) checks all signed permutations independently, the saturated parametrizations and the forced collisions. [census.py](census.py) generates the chart and curve table. [spaces.py](spaces.py) checks the smaller spans and projections. [generate.py](generate.py) checkpoints both by chart.
- [curves.json.gz](curves.json.gz) contains the equation-pair table and the 135 chart records. A chart record holds its index, four monomials, generic kernel dimension, generic signed edges, counts and exceptional curves. Each curve gives the irreducible equation, new edges and nullity gain. [spaces.json](spaces.json) stores the per-chart counts and residual records with curve index, solved-space dimension after generic differences are removed, and the two projected dimensions.
- [fill.py](fill.py), [native.py](native.py), [augment.py](augment.py) and [bundle.py](bundle.py) construct [fillings.json.gz](fillings.json.gz). For each residual case the proof records its curve index, required anchor count in the search, chosen basis columns and sparse solutions, added monomial if any, and basis normalization flag. Coefficient indices refer first to the solved subspace basis, then to the six-point words in the search. Native records are keyed by the digest of the input. [replay.py](replay.py) rebuilds the systems, checks every projected row, proves spanning and requires every recorded native result to be used.
- [extract.py](extract.py) decodes [witnesses.json.gz](witnesses.json.gz) as actual triples and six-point chains with primitive integral coefficients. Each monomial is a triple giving the rational coefficient and exponents of $x,y$. The labels start with $\infty,0,1,-1$ at indices 0 through 3, then each monomial followed by its inverse. [direct.py](direct.py) checks the three hypotheses and both correction identities by signed permutation sums. It shares the modular point selector and polynomial arithmetic with the solver. [examples.json](examples.json) gives three plain-text records.
- [defects.py](defects.py) computes [defects.json](defects.json) using all original six-point words. Columns give the chart, curve index, projective rows, boundary rank, target count, number detected by the dual, and rank of the detected images. [obstruction.py](obstruction.py) separately checks the three displayed ranks. [single.py](single.py) verifies the one-point refinements and their four native systems in [single.json.gz](single.json.gz). Only indices 0 through 12 occur in those fillings.

## Remaining work

At four pairs the scan does not settle configurations with no qualifying pair of binomial comparisons. In particular 108 equation-pair orbits have higher lattice index. These require additional analysis, except where another qualifying pair or the rank-three field argument already applies. The larger sizes through ten also remain to be classified. The bound concerns a minimum, so it does not place a size restriction on every unsolved input.
