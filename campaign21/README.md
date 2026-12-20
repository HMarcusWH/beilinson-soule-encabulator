# Campaign 21 · Six exceptional classes

**Partial result for review.** Under the [field inputs](../campaign13/Endpoints.md#4-field-input-and-audit-boundary) and the earlier small-support arguments, every closed exceptional part with at most six words bounds. A **closed exceptional part** means the exceptional words themselves have zero boundary after collection. Closure of the entire chain alone allows the auxiliary terms to cancel a nonzero exceptional boundary. For a general closed chain at six exceptions the active fields matter.

Use [Reduction](../campaign16/Reduction.md) and [Six](../campaign20/Six.md). An exception is a signed five-point class with no algebraic four-face. A short exception has three surviving rows after collection. Active fields carry a nonzero net triangle chain from the exceptional part. All claims allow arbitrary auxiliary terms. See the [plan](PLAN.md).

| Case with six exceptions | Outcome |
|---|---|
| No active field | [All numbers of short words covered](Short.md). The last 80 records give 74 entire six-boundaries and six reductions to Campaign 20. |
| Seven active fields | [Covered including containment](Seven.md). The two remaining signed systems cancel under a translation of order seven. More than seven is impossible. |
| Six active fields | [All rows of degree two covered](SixFields.md). When no active field contains an exception, any failure must have six tetrahedra, three cancelling pairs, unit magnitudes after scaling and at least one nonquadratic row. |
| Arbitrary support | [Translation criterion and two-generator obstruction](Descent.md). On an elliptic curve, passing to translated words by a finite group and one extra translation preserves detection of nonzero classes. |

Universal correction is open. The remaining six-exception problem is on curves, with one through six active fields. Even a solution at six still needs an argument for larger circuits. These computations and written proofs are conditional and have not been formalized in Lean.

## Evidence

| Archive | Native requests within archive | Independent check |
|---|---:|---|
| [Signed supports](census.json.gz) | 2,550 | Integer kernel, all partial sums and cuts |
| [Six-point witnesses](faces.json.gz) | 76 | Rebuild all six words and signs over the curve, subtract the boundary and verify the remainder |
| [Seven fields](seven.json.gz) | 26 | Integral equations on 18 patterns and signed translation matches |
| [Six fields](six.json.gz) | 28 | Integral equations on 128 patterns and inclusion of the two-parameter relations |

There are 2,678 distinct request hashes across these four archives, with two repeated between archives. [Encabulator 2](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) supplied the linear certificates and native rank checks. [Engine](../campaign6/engine.py) checks minors and dependencies over the rationals. The integer lattice search and the geometric interpretation are separate from those ranks. [variation.py](variation.py) checks the parameter symmetries and the order-three example by exact group arithmetic. The specialization argument is in [SixFields §4](SixFields.md#4-a-family-with-two-free-points).

[seeds.json.gz](seeds.json.gz), [prefix.json.gz](prefix.json.gz) and [short.json.gz](short.json.gz) record the two reconstruction routes. The fast face verifier reads the last archive directly. The full script rebuilds the searches, including these intermediate outputs.

## Reproduction

Run from the root with assertions enabled, Python 3.12, SymPy 1.14.0, python-flint 0.9.0, C++17 with signed overflow trapping and GNU coreutils on Linux. No network or native installation is needed for replay. The full search takes several minutes.

~~~sh
python3 -IB tests/audit_claims.py
python3 -IB tests/test_workspace.py
python3 -B campaign21/recheck21.py
python3 -B campaign21/variation.py
JOBS=6 sh campaign21/check.sh
~~~

Set EXTENDED=1 to continue through [the previous checks](../campaign20/README.md#reproduction). To regenerate the evidence in a disposable copy, expose the packages to the installed Encabulator interpreter and set ENC to its .mcp-local directory. Generation overwrites the archives.

~~~sh
export JOBS=6
for name in census seeds prefix short recheck21 seven six; do
    "$ENC/venv/bin/python" -B "campaign21/$name.py" --generate
done
python3 -B campaign21/variation.py
~~~
