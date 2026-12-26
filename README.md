# Beilinson–Soulé vanishing

**Open problem** · Rational coefficients · Characteristic zero · Weight two, degree zero

[Local proof](roadmap/L-Z-C2.md) · [Split quadratics](roadmap/SPLIT.md) · [Single-centre obstruction](roadmap/SPLIT-OBSTRUCTION.md) · [Plan for the full conjecture](roadmap/VANISHING.md) · [**Plan to prove weight two**](roadmap/PLAN.md) · [**Handover: status and next steps**](HANDOVER.md) · [Research plan](campaign22/PLAN.md) · [Encabulator runs](ENCABULATOR.md) · [All campaigns](CAMPAIGNS.md) · [**Main research document**](final-report.md) · [Roadmap](roadmap/README.md) · [Status paper](paper/weight-two.pdf)

Can every closed configuration of points in this problem be filled by finitely many larger configurations over the **same field**?

This repository studies that question with explicit algebraic identities, exact computation and selected Lean proofs. Under the [field comparison](campaign6/Comparison.md), a positive answer for every characteristic-zero field would establish

$$
H^0(F,\mathbb Q(2))\cong K_4^{(2)}(F)_{\mathbb Q}=0.
$$

The [full Beilinson–Soulé conjecture](target.md) covers more degrees, weights and fields. **Universal correction and the full conjecture remain open.**

## Local closure for $\mathbb Z\times\mathbb Z/2$

**Proved on 26 December 2026.** In the [local edge model](roadmap/W3.md#71-the-edge-model), every finite rational cycle for $A=\mathbb Z\times\mathbb Z/2$ is a rational linear combination of local parts of valid instances of the 22-term relation $E$. The [proof of (L)](roadmap/L-Z-C2.md) uses the boundary to identify which coefficients can occur at maximum edge span. The [algorithm](roadmap/w3_z_c2.py) removes them in a fixed order and returns a witness that reconstructs the input.

This resolves the local step for this group. Higher free rank and additional local torsion remain open.

## Split quadratics over any field

**Proved on 26 December 2026.** Every quadratic map whose zero, pole and one fibres split over the field reduces to constants and degree-one symbols. This includes repeated points. The [proof of (S)](roadmap/SPLIT.md) uses one unrestricted 22-term relation and even inversion.

The [single-centre proposal (S$_T$)](roadmap/SPLIT-OBSTRUCTION.md) is **false** on $\mathbb Z$ and $\mathbb Z^r\times\mathbb Z/2$ for every $r\ge1$. It restricts the allowed relations to three-term relations and the family $E$ at one centre. Whether the translates of $E$ in Conjecture W3₂ suffice remains open. The local proof above is unaffected.

## The Campaign 22 experiment

Start with nine polynomial factors and form a list of rational functions. Their tensor equations have 49 independent solutions. The formal identities confined to that list explain only 48. A change of sign in one variable suggests adding a single factor, $xy+1$.

| Campaign 22 · degree at most four | Symbols | Kernel dimension | Rank of known identities | Missing directions |
|---|---:|---:|---:|---:|
| Original nine factors | 102 | 49 | 48 | **1** |
| With $xy+1$ | 156 | 81 | 81 | **0** |

[One certificate](campaign22/pilot/README.md) recovers the original 26-symbol target using 34 relations. All 54 added symbol coordinates cancel. A [second search](campaign22/README.md#why-four-is-minimal-for-detection) proves that four columns are necessary and sufficient to detect the missing direction **within this list**.

The example explains why a fixed search can fail even when a finite identity exists. The open question is how to choose extra symbols and prove that the process always terminates.

## Verify it locally

The local reduction runs with the Python standard library. To compare it with the original edge model, follow the [environment setup](HANDOVER.md#5-set-up-and-check-everything) and run these commands from the repository root.

~~~sh
.venv/bin/python -B roadmap/w3_z_c2.py check 60 --repo .
.venv/bin/python -B roadmap/w3_z_c2.py window 10 --repo .
~~~

The second command independently computes the boundary kernel on $[0,10]\times\mathbb Z/2$ and reduces all 1,241 basis vectors. The [proof](roadmap/L-Z-C2.md) covers arbitrary finite support.

Check the [split identity](roadmap/w3_split.py) and the [single-centre obstruction](roadmap/w3_obstruction.py) separately.

~~~sh
.venv/bin/python -B roadmap/w3_split.py
.venv/bin/python -B roadmap/w3_obstruction.py
~~~

### Campaign 22 pilot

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
| What has the [December 2026 plan](roadmap/PLAN.md) added? | The plan proves KRS Remark 10.10 in residue characteristic zero and treats formal weight two at t-degree ≤ 2 in characteristic other than two. Track C gives rank ≥ 3 for a nonzero class in $K_4^{(2)}(\mathbb Q(E))_{\mathbb Q}$. Rank alone cannot finish the argument. | [Specialization](roadmap/specialization/README.md) · [W2](roadmap/W2.md#degree-two-a-proof-by-five-term-relations) · [Track C](roadmap/trackC.md) |
| What is proved at weight 3, t-degree ≤ 2? | One family of 22-term relations suffices over F₃ and F₅. In the torus model, (L) is proved for $\mathbb Z$ and $\mathbb Z\times\mathbb Z/2$. Unrestricted (S) holds over every field. The single-centre statement (S$_T$) fails. These results are unrefereed. | [W3](roadmap/W3.md) · [Local proof](roadmap/L-Z-C2.md) · [Split proof](roadmap/SPLIT.md) · [Obstruction](roadmap/SPLIT-OBSTRUCTION.md) · [Main research document §25](final-report.md#25-the-december-2026-plan-tracks-s-c-and-rungs-w2-and-w3) |
| What does the linear route still need? | Given KRS, the weight-2 case is equivalent to one generation statement (G3). Step 2 of its reduction is now machine-checked in Lean with Mathlib. At a genus-one prime, the first 22-term relations close every direction tested, but no uniform rule is known. | [Main research document §24](final-report.md#24-roadmap-and-phase-2--the-first-open-prime-branch-claudedetermined-bardeen-nrol2a) · [Roadmap](roadmap/README.md) · [Paper](paper/weight-two.pdf) |

## For reviewers

- **Check the mathematics** in the [mixed-tensor argument](campaign22/PLAN.md#3-a-proposed-exact-matrix-test) and the [field assumptions](campaign13/Endpoints.md#4-field-input-and-audit-boundary).
- **Check a computation** with the [independent SymPy verifier](campaign22/pilot/check_lift.py) or inspect the [Encabulator 2](https://github.com/HMarcusWH/Riemann-Encabulator-2) [search certificates](campaign22/search.json).
- **Trace the history** through the [campaign index](CAMPAIGNS.md), including corrected claims, formalization scope and reproduction commands. [Review guidance](CONTRIBUTING.md) explains how to report a gap or supply a witness.
- **Continue the research** from the [handover](HANDOVER.md). It lists what is proved, what is open and the next steps. Coding agents should also read [AGENTS.md](AGENTS.md).

The next proof targets are in the [plan's ladder](roadmap/PLAN.md#5-the-ladder) and [W3.md §8](roadmap/W3.md#8-next-steps).

- **Local closure.** Extend (L) to higher free rank and account for additional torsion in the local groups.
- **Degree reduction.** Test t-degree 3, including the [split cubic problem](campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule), then address higher degrees.
- **Full conjecture.** Test the translation identity on higher Chow cycles in the [full plan](roadmap/VANISHING.md).
