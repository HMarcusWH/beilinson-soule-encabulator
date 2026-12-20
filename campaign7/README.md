# Campaign 7 · Relative degrees one and two

**Result for review.** Every admissible rational triangle combination over a characteristic-zero field with **at most three reciprocal pairs** in its reduced support admits a finite correction in the same field. This includes all patterns of relative degree one and two on that support. The universal claim remains open.

Read the [campaign plan](PLAN.md), [computer-assisted argument](ThreePairs.md), [explicit examples](Examples.md) and [bounds on a minimal counterexample](Bounds.md). Campaign 6 supplies the [field comparison](../campaign6/Comparison.md) and [chain reduction](../campaign6/Support.md). The new argument uses the preprint cited there. It has not been formally verified or externally reviewed.

## What changed

Count the pairs $x,1/x$ after discarding triangles meeting zero or infinity and ignoring the two fixed points of inversion. A smallest counterexample would require at least four pairs. With $d$ independent algebraic constraints, at most $6d$ pairs are needed in such a minimum. For exactly two constraints, the remaining range is four through eight. No bound independent of $d$ is claimed.

The classification covers 8,440 irreducible factors of affine comparisons, grouped into 191 charts. It examines 689,760 chart and resultant-factor combinations. These counts include repetitions and possible matches that cannot occur simultaneously. The nonlinear part explicitly handles the latter ambiguity.

RE2 solved 667 distinct linear systems for 778 basis fillings, plus eight distinct systems on larger supports. The latter are four selected genus-one configurations. They show that generation after projection can succeed where generation of the original triangle kernel fails.

## Reproduction

The checked environment used Linux, Python 3.12, SymPy 1.14.0, python-flint 0.9.0, GNU coreutils and the [pinned RE2 checkout](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2). The offline replay reads recorded native results and requires no engine installation. It verifies both manifests, reconstructs every chart and native input, checks the nonlinear cases, and runs the separate audits. The multiprocessing code uses POSIX fork. From the repository root run

~~~sh
JOBS=6 sh campaign7/check.sh
~~~

For just the two worked examples, run the following with SymPy alone.

~~~sh
python3 -B campaign7/examples.py
~~~

For fresh generation use a clean copy. The commands overwrite the three data files. Use the RE2 virtual environment with the above Python packages available and the native backend built as in [Campaign 4](../campaign4/README.md).

~~~sh
ENC="$(realpath ../Riemann-Encabulator-2/.mcp-local)"
JOBS=6 python3 -B campaign7/census.py --generate
"$ENC/venv/bin/python" -B campaign7/solve.py --generate
"$ENC/venv/bin/python" -B campaign7/four.py --generate
JOBS=6 sh campaign7/check.sh
~~~

## Evidence and checks

- [census.py](census.py) implements the signed affine identifications and resultant grouping. Each row of [charts.json](charts.json) gives the zero-based chart index, representative, counts and unresolved groups for the next step. Each group records the projected polynomial, other possible active factors and the rank after all those identifications. [nonlinear.py](nonlinear.py) resolves the 125 nonlinear groups.
- [audit.py](audit.py) starts with closure and inversion on all 120 triangles. It uses a different normalized ratio, substitution or Sylvester determinants, and ranks of relation vectors modulo two fixed spaces. For a matrix $M$ and relation span $E$ the projected rank is $\operatorname{rank}[M\ E]-\dim E$. This avoids the signed component traversal. The audit shares FLINT, the orbit ordering and the polynomial conventions with the main run.
- [project.py](project.py) tests projective coincidences. [solve.py](solve.py) selects independent rows and columns over the rationals. It eliminates a leading block with FLINT and submits the remaining 12-dimensional system to RE2 through [engine.py](../campaign6/engine.py). Every native rank certificate is checked by core_rank_check at generation. Exact reconstruction against the entire matrix is mandatory. The distinct-system count is by input content, with repeated systems cached.
- [corrections.json.gz](corrections.json.gz) is gzip-compressed JSON. The cases array records chart, curve polynomial, reduced affine rank, pairs of projected basis indices and sparse six-chains, and any auxiliary repair. An index refers to a column of the FLINT integer nullspace of the ordered reduced matrix, restricted to its first nullity columns. A digit string indexes the ten labels in [ThreePairs](ThreePairs.md). The native object is keyed by the SHA-256 digest of normalized engine arguments. The six dual vectors use rows of the original projective boundary matrix. After pruning a free pair the auxiliary points occupy slots 6 and 7 only in the filling.
- [verify.py](verify.py) reconstructs the closed extension and ordinary boundaries, checks the hypotheses and the span of the selected targets, and verifies all fillings with signed permutation sums. It shares the finite-point filter, reduced basis ordering and FLINT arithmetic. It rejects four deliberately corrupted records. [examples.py](examples.py) checks two examples without this filter or FLINT.
- [four.py](four.py) and [four.json](four.json) contain the larger tests. Counts are affine rank, reduced kernel dimension, smaller-support span dimension, the corresponding projected dimensions and, where defined, the two eigenspace dimensions. The full kernel is checked after forced zero coordinates are restored.

The computation addresses one support theorem. It does not prove Beilinson–Soulé vanishing for the curve fields used in the tests or for arbitrary fields.
