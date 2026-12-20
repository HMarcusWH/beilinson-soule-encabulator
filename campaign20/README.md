# Campaign 20 · Six exceptional five-classes

**Universal correction is open.** This is a computer-assisted partial result in weight two for review. It uses rational coefficients in characteristic zero and inherits the [field comparison and transfer assumptions](../campaign13/Endpoints.md#4-field-input-and-audit-boundary) and the earlier small-support arguments. See the [campaign plan](PLAN.md).

A five-word is exceptional if none of its four-point faces has algebraic cross-ratio. An ordinary exception has five distinct signed row orbits after ignoring orientation. A short exception has three surviving rows after collection. An active field has a nonzero net triangle chain from the exceptional part, as in [Reduction](../campaign16/Reduction.md).

| Question | Result |
|---|---|
| Six exceptions, possibly with other terms | [Any failure lives over a curve](Six.md). Every three of its exceptional words generate the full field of the six. |
| Exceptional part closed by itself | [At least five ordinary words suffice](Matchings.md). This covers all six ordinary and also five ordinary with one short, with unrestricted rational coefficients. |
| No exception is defined over any active field | [Every pair of active fields generates the full field](Six.md#4-a-restriction-on-active-fields). At most seven are possible. At seven the curve is elliptic and all rows have degree two. |
| Arbitrarily many words | [A generation bound](Support.md) in terms of the number of words with two independent coordinates. This is a reduction in field dimension, with no vanishing assertion for general curves or surfaces. |

The outstanding six-word cases have transcendence degree one and either active fields or at least two short words. Even a complete solution at six would still require an argument at unbounded support. The [simultaneous system](../campaign18/Gluing.md) remains one formulation of that gap.

## Proof checks

The direct matching tests reconstruct ordered five-words and signs. Other cases use rational-field vanishing, finite transfer, or a decomposition into smaller closed chains. Those existence results do not give explicit numerical sizes for all fillings. The prose arguments and the coverage of the searches have not been formalized in Lean.

| Test | Archived native systems | What is checked |
|---|---:|---|
| [Simple graph](curves.py) | 9 | 162 twist profiles, signed controls, a polynomial identity from a 153 by 105 coefficient matrix |
| [Paired rows](multiple.py) | 33 | All 33 remaining ordinary multigraphs, including incidence ranks |
| [Triple matches](links.py) | 144 | 48 pairs of outgoing ratios with a defining equation and two inverse formulas each |
| [Four odd coefficients](odd.py) | 8 | Four-column parity completions |
| [Even multiplicities](even.py) | 512 | 940 nonbinary ordinary diagrams, 592 retained signed configurations |
| [One short word, paired](last.py) | 40 | 40 diagrams, 54 prefixes, including 18 quadratic symmetries |
| [One short word, nonbinary](residual.py) | 816 | 8,130 diagrams, 516 signed residuals, [direct recheck](recheck.py) |

There are 1,562 distinct archived requests to [Encabulator 2](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2), each with a native rank check. Repeated inputs reuse records. [The rational verifier](../campaign6/engine.py) checks the selected minors, dependencies, kernels and supplied solutions. Larger systems are reduced to smaller requests and the resulting polynomial or matrix identities are checked at full size. The polynomial factorization, resultant and orbit enumeration code uses FLINT and SymPy separately. The counts measure systems and search outputs, not independent proofs.

[previous.py](previous.py) also recomputes 16,904 residual vectors on the 2,113 archived Campaign 17 matrices, checking support and absolute sum by direct multiplication. Two runs of the nonbinary short calculation with different work splits returned the same 516 signed prefixes and identical counts at lengths two through five, respectively 1,304, 11,381, 73,030 and 2,932.

## Reproduction

Run from the repository root on Linux with Python 3.12, python-flint 0.9.0, SymPy 1.14.0, a C++17 compiler and GNU coreutils. Keep assertions enabled. The full search uses parallel processes and can take several minutes. Replay does not require network access or a native installation.

~~~sh
python3 -IB tests/audit_claims.py
python3 -IB tests/test_workspace.py
JOBS=8 sh campaign20/check.sh
~~~

For a quick check of just the stored 516 residuals and their signed reductions, run `python3 -B campaign20/recheck.py`. This skips the diagram census. For earlier campaigns including the conditional Lean checks use [the Campaign 19 instructions](../campaign19/README.md). Setting EXTENDED=1 on the Campaign 20 script includes the extended earlier checks.

To regenerate the native records in a disposable copy, expose the same Python packages to the installed Encabulator interpreter and set ENC to its .mcp-local directory. These commands overwrite evidence. Refresh checksums if the bytes change.

~~~sh
export JOBS=8
for name in curves multiple links odd even last residual; do
    "$ENC/venv/bin/python" -B "campaign20/$name.py" --generate
done
python3 -B campaign20/recheck.py
~~~
