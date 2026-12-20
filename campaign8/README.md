# Campaign 8 · Two independent constraints

**Result for review.** Every admissible rational triangle combination in characteristic zero has a finite correction if the number of reciprocal pairs in its reduced support exceeds their transcendence degree by at most two. This includes arbitrarily many pairs. The proof reduces a minimum to four through eight pairs and treats that range exhaustively. The unrestricted problem remains open.

Read the [plan](PLAN.md), [computer-assisted argument](TwoConstraints.md) and [short example and limitation](TwoConstraints.md#6-a-short-formula-and-its-limit). The proof uses [Campaign 6](../campaign6/README.md) and [Campaign 7](../campaign7/README.md), including the [field comparison](../campaign6/Comparison.md). It has not been formalized in Lean or externally reviewed.

## Result of the computation

On 667 nonempty charts the scan considered 1,579,540 choices of a pivot and a second equation. After elimination, exclusions and grouping, 1,415,124 groups reduce immediately to a single kernel. The remaining 554 split as follows.

| Sufficient step | Groups |
|---|---:|
| Sum of kernels from single equations | 515 |
| Add kernels on smaller supports | 3 |
| Compare projected images | 16 |
| Construct explicit six-point fillings | 20 |

The final 20 groups all have four pairs. Their projected images require 22 basis vectors altogether. The [witnesses](witnesses.json) use one to four six-point terms each. A separate [rank test](anchors.py) explains why four of them need cancellation between the two kinds of faces of a double cone on the original labels.

## Reproduction

The checked environment used Linux, Python 3.12, SymPy 1.14.0, python-flint 0.9.0, POSIX fork and GNU coreutils. Keep Python assertions enabled. From the repository root, the short check needs only python-flint and the two files verify.py and witnesses.json.

~~~sh
python3 -B campaign8/verify.py
~~~

For full offline replay use the following command. The script checks the manifests of Campaigns 6–8, reconstructs the atlas and intersection table, verifies the recorded RE2 results, and runs the separate audits. Earlier campaign computations have their own replay scripts.

~~~sh
JOBS=6 sh campaign8/check.sh
~~~

For fresh generation use a separate checkout with [RE2 at a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) installed as in [Campaign 4](../campaign4/README.md). Make both Python packages available in the RE2 environment. These commands overwrite the four result files. Hashes of compressed files can depend on the gzip implementation, so the Python checks compare decompressed content.

~~~sh
ENC="$(realpath ../Riemann-Encabulator-2/.mcp-local)"
python3 -B campaign8/atlas.py --generate
JOBS=6 python3 -B campaign8/scan.py --generate
"$ENC/venv/bin/python" -B campaign8/solve.py --generate
~~~

## Evidence map

- [atlas.py](atlas.py) generates [atlas.json.gz](atlas.json.gz), storing generic signed edges by number of variables, signed edges by irreducible polynomial and the ordered orbit partition. [audit_atlas.py](audit_atlas.py) uses a second enumeration and checks each orbit by generator traversal.
- [scan.py](scan.py) and [kernels.py](kernels.py) produce [intersections.json](intersections.json). Each row stores the pair count, zero-based pivot orbit, counts and exceptional groups. A group stores the residual polynomial, list of possible additional factors with zero-based variable subsets, and dimension gain over the generic kernel. The excluded, linear and constant counters count factor occurrences before grouping. [audit_scan.py](audit_scan.py) and [raw.py](raw.py) recompute the groups and nullity gains, starting from all 1,205 combinations of size and orbit.
- [spans.py](spans.py), [images.py](images.py) and [solve.py](solve.py) test spans and construct boundaries. [The RE2 adapter](../campaign6/engine.py) selects independent rows and eliminates excess columns where necessary. Generation uses core_linear and core_rank_check. The 414 distinct native inputs comprise 403 homogeneous systems and 11 systems with right-hand sides. Repeated inputs are cached. A modular calculation only proposes sparse supports. Exact rational checks against all rows decide success.
- [solutions.json.gz](solutions.json.gz) contains the summary, native results keyed by digest of arguments, and 36 records reaching projection. Each record stores the pair count, pivot index, residual polynomial, five dimensions and selected column indices with their six-chains. Dimensions are those of $V,L,W,Z(V),Z(W)$ in [§5](TwoConstraints.md#5-ranks-spans-and-explicit-fillings), after removing the generic directions. Columns index the denominator-cleared native kernel basis. [witnesses.json](witnesses.json) also stores the actual reduced triples, coefficients and defining polynomials, so this basis convention is unnecessary for direct checks.
- [audit_spans.py](audit_spans.py) reconstructs all 554 exceptional spans in affine relation coordinates and checks the projected ranks and spanning witnesses. [verify.py](verify.py) checks original chain identities by signed permutation sums without a finite-field filter. It also rejects a damaged triangle coefficient, a flipped six-chain coefficient and a deleted term. These audits share python-flint arithmetic. They provide distinct checks of the algorithms, with no independent proof of the polynomial library.
