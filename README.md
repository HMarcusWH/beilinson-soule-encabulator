# Beilinson–Soulé vanishing

**Open problem** · Rational coefficients · Characteristic zero · Weight two, degree zero

[Latest result](campaign22/README.md) · [Research plan](campaign22/PLAN.md) · [Encabulator runs](ENCABULATOR.md) · [All campaigns](CAMPAIGNS.md) · [**Main research document**](final-report.md) · [Roadmap](roadmap/README.md) · [Status paper](paper/weight-two.pdf)

Can every closed configuration of points in this problem be filled by finitely many larger configurations over the **same field**?

This repository studies that question with explicit algebraic identities, exact computation and selected Lean proofs. Under the [field comparison](campaign6/Comparison.md), a positive answer for every characteristic-zero field would establish

$$
H^0(F,\mathbb Q(2))\cong K_4^{(2)}(F)_{\mathbb Q}=0.
$$

The [full Beilinson–Soulé conjecture](target.md) covers more degrees, weights and fields. **Universal correction and the full conjecture remain open.**

## The latest experiment

Start with nine polynomial factors and form a list of rational functions. Their tensor equations have 49 independent solutions. The formal identities confined to that list explain only 48. A change of sign in one variable suggests adding a single factor, $xy+1$.

| Campaign 22 · degree at most four | Symbols | Kernel dimension | Rank of known identities | Missing directions |
|---|---:|---:|---:|---:|
| Original nine factors | 102 | 49 | 48 | **1** |
| With $xy+1$ | 156 | 81 | 81 | **0** |

[One certificate](campaign22/pilot/README.md) recovers the original 26-symbol target using 34 relations. All 54 added symbol coordinates cancel. A [second search](campaign22/README.md#why-four-is-minimal-for-detection) proves that four columns are necessary and sufficient to detect the missing direction **within this list**.

The example explains why a fixed search can fail even when a finite identity exists. The open question is how to choose extra symbols and prove that the process always terminates.

## Verify it locally

From the repository root with Python 3.12, run

~~~sh
python3 -m venv .venv
.venv/bin/python -m pip install sympy==1.14.0
.venv/bin/python -B verify.py
~~~

This checks the archived manifests, rebuilds both critical matrices, verifies the two certificates and rejects a deliberately damaged solution. It needs no native installation. [Full enumeration and fresh Encabulator generation](ENCABULATOR.md#run-now) are separate options.

## Where the proof stands

| Question | Current answer | Evidence |
|---|---|---|
| What exactly must vanish? | A projective homology group measures the obstruction to a finite correction. | [Triangle reduction](campaign5/Reduction.md) · [Comparison](campaign6/Comparison.md) |
| How far does the direct approach go? | The arguments cover up to five exceptional classes and several cases at six, under stated field inputs. General six-class configurations remain open. | [Reduction](campaign16/Reduction.md) · [Five classes](campaign17/FiveExceptions.md) · [Six classes](campaign21/README.md) |
| Can we avoid counting classes one at a time? | The new route uses formal trilogarithm identities over rational function fields. The proposed reduction and degree-one argument are ready for review. | [Mathematical plan](campaign22/PLAN.md) · [Next experiments](ENCABULATOR.md#execution-queue) |
| What does the linear route still need? | Given KRS, the weight-2 case is equivalent to one generation statement (G3). Step 2 of its reduction is now machine-checked in Lean with Mathlib. The Phase 2 lists at a genus-one prime turned out to be σ-fixed, so they test a split prime of $\mathbb Q(y)(x^2)$ (σ-descent, also checked in Lean). Anti-invariant lists, the only kind that can see the genus-one field, grow to 13,653 symbols. In them 22-term relations become essential, and every gap found is an artefact that also appears at genus 0. Lists that are generic in $f$ cannot see the curve. On curve-specific lists at a genus-one prime, certified gaps survive iterated near-instance completion, while a matched genus-0 control keeps gap 0 under the same procedure. This is the first genus-dependent behaviour, but not an obstruction. No uniform rule is known. | [Main research document §27](final-report.md#27-curve-specific-anti-invariant-lists), [§26](final-report.md#26-growing-the-anti-invariant-lists), [§25](final-report.md#25-the-rank-free-test-and-σ-descent), [§24](final-report.md#24-roadmap-and-phase-2--the-first-open-prime-branch-claudedetermined-bardeen-nrol2a) · [Roadmap](roadmap/README.md) · [Paper](paper/weight-two.pdf) |

## For reviewers

- **Check the mathematics** in the [mixed-tensor argument](campaign22/PLAN.md#3-a-proposed-exact-matrix-test) and the [field assumptions](campaign13/Endpoints.md#4-field-input-and-audit-boundary).
- **Check a computation** with the [independent SymPy verifier](campaign22/pilot/check_lift.py) or inspect the [Encabulator 2](https://github.com/HMarcusWH/Riemann-Encabulator-2) [search certificates](campaign22/search.json).
- **Trace the history** through the [campaign index](CAMPAIGNS.md), including corrected claims, formalization scope and reproduction commands. [Review guidance](CONTRIBUTING.md) explains how to report a gap or supply a witness.

The next proof target is a symbolic identity for a [two-parameter family of split quadratics](campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule), including exceptional parameter values.
