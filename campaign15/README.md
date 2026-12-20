# Campaign 15 · Five classes and four exceptions

**The universal correction problem remains open.** There are two new computer-assisted arguments for review. In characteristic zero with rational coefficients, each gives finite existence under the indicated inputs. Count signed projective five-classes after collecting coefficients. One may add arbitrarily many algebraic words.

| Argument | Scope | Main inputs |
|---|---|---|
| [Five](Five.md) | At most **five nonalgebraic classes**, starting with four without an algebraic face and one with such a face. Also all cycles on six fixed projective points. | [Campaign 14](../campaign14/README.md), including the rational-field and Bloch-group results, and the exhaustive computations below |
| [Grids](Grids.md) | At most **four classes without an algebraic face**, with no bound on total length | Five, the three-row classification, integral grid search, specialization and the [natural comparison and finite transfer](../campaign13/Endpoints.md#4-field-input-and-audit-boundary) |
| [Cuts](Cuts.md) | Any cut leaving at most three transcendental rows after internal cancellation splits using at most one new nonalgebraic word per side. Also any number of words over a field containing the algebraic constants with known vanishing and at most three outside it. | Classification of short exterior relations by power maps and monodromy, injectivity on algebraic rows, small cases for the induction |
| [Marked cubics](Cubic.md) | Arbitrary length on elliptic curves when exceptional ratios have degree two and their anchor fibres satisfy the stated rank-eight condition | Integral relations on fibre points, plane cubic interpolation, specialization and finite injectivity |
| [Transport](Transport.md) | Arbitrary length if the face matching projectivities lie over a field with known vanishing, or generate a discrete group under some complex embedding | Group homology of point and pair stabilizers |

Here a face counts even if its odd symmetry kills it. These are counts of five-classes, distinct from the reciprocal-pair count. For the triangle problem use the [double cone and its reverse](../campaign6/Comparison.md#1-the-obstruction). For split quadratics use [Motion](../campaign14/Motion.md). Given a six-chain, both passages are finite. The arguments do not give a practical general size bound for that chain.

## What remains

Under the stated inputs a smallest failure would have at least **six** nonalgebraic classes and at least **five** without an algebraic face. Every partition having at least two nonalgebraic classes on each side must leave at least four distinct transcendental boundary rows after cancellation. A six-boundary with minimum eight in [controls.py](controls.py) demonstrates why a short cut cannot simply be assumed. That example already bounds. The unresolved step is a reduction or direct filling for arbitrary remaining cycles. No claim has been promoted in the registry.

The [plan](PLAN.md) began with the five classes. The further four-exception argument replaces groups with algebraic faces by tetrahedra, reduces the outstanding case to bidegree $(2,2)$, and varies the elliptic curve in four families. Specializing a filling from the total family is essential. There is no assumption of universal vanishing over fixed elliptic function fields.

## Evidence and limits

Two enumerators agree on 69,477 labelled diagrams before propagation. The coefficient tests leave 14 diagrams with an algebraic face and 39 with none. Of 48,383 possible signed matrices, 174 admit a kernel vector with five nonzero entries. The geometry checks all 53 diagrams independently of this stronger sign test. None of the 57,252 candidate evaluations completes one of the remaining supports. Earlier cases and supports reached by propagation are handled separately. Positive controls recover 18 four-word descriptions, a five-word boundary with a doubled coefficient and two six-word boundaries. The grid calculation reduces 162 lists of permutations to five orbits meeting the fibre bounds, then four terminal lattices. All four families have direct cross-ratio checks.

[RE2](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) supplied 863 distinct core_linear calls and 863 core_rank_check calls in the archived runs. The [replay engine](../campaign6/engine.py) checks the rational certificates independently. The eight record counts in replay order are 174, 260, 98, 16, 185, 118, 3 and 9. Native certificates cover linear algebra. The classification, polynomial and integral computations, field comparison and geometric reasoning require separate review. [Descent.lean](Descent.lean) checks the arithmetic, recombination and conditional induction. It assumes the base cases and the existence of a reducing step on its domain.

## Replay

From the repository root on Linux, use Python 3.12 with assertions enabled, python-flint 0.9.0, SymPy 1.14.0, a C++17 compiler (g++), GNU coreutils and Lean 4.35.0. No network or installed Encabulator is needed for replay.

~~~sh
python3 -IB tests/audit_claims.py
python3 -IB tests/test_workspace.py
JOBS=8 sh campaign15/check.sh
~~~

This checks manifests for Campaigns 10–15, compiles the independent enumeration, recomputes all Campaign 15 evidence and checks Lean. The [previous full replay](../campaign14/check.sh) has its own entry point.

To regenerate in a disposable checkout, set ENC to the installed RE2 .mcp-local directory and expose the same Python dependencies to its interpreter. The following overwrites evidence.

~~~sh
tmp=$(mktemp -d)
g++ -std=c++17 -O3 campaign15/columns.cpp -o "$tmp/columns"
"$tmp/columns" >"$tmp/rows"
python3 -B campaign15/incidence.py "$tmp/rows" --generate
for name in signs realize anchored controls cuts grids lift cubic; do
    JOBS=8 "$ENC/venv/bin/python" -B "campaign15/$name.py" --generate
done
~~~

The gzip files contain JSON. The pattern list records degrees, row subsets and reconstruction orders. The other eight files begin with a dictionary of native certificates by request digest. The remaining entries store sign counts, defining polynomials and search totals, positive controls, cut matrices, integral lattices, dimensions for the lifted examples or interpolation checks. The replay compares decoded records and checks that every stored native request was consumed.
