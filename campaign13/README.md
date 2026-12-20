# Campaigns 10–13 · What finite descent proves

**The universal correction theorem remains open.** The new argument in [Endpoints §§2–6](Endpoints.md) proves a support-independent elimination for equal endpoint values and for different values with a ramified endpoint in degree two. It gives a family of the [principal-unit generation assertion G](../campaign10/Plan.md#2-a-single-target-for-the-next-campaign) under the field comparison. An arbitrary projective cycle can be encoded by split quadratics with **different, simple** endpoint values and explicit linear terms. There is still no proof of finite descent on all combinations of these quadratics.

| Work | What is established or proposed for review |
|---|---|
| [10 · Conversion](../campaign10/README.md) | The original plan, replay and 9,786 explicit pure moves covering every nonzero pilot tail |
| [11 · Ordered elimination](../campaign11/README.md) | Complete finite descent for arbitrary coefficients on each of the 512 lists. The 636 rules cover all basis directions. |
| [12 · New tests](../campaign12/README.md) | A [4–9 pair bound](../campaign12/Ten.md) on a smallest height-three failure, four full triangle-space calculations, all 108 higher-index orbits decomposed and 79 independent off-pilot directions checked |
| [13 · Two specializations](Endpoints.md) | A quadratic elimination lemma, a consequence for G and an explicit equivalent open condition, with the comparison assumptions isolated |

## Small examples explaining the gap

[grid.py](grid.py) normalizes ordered five-words to $(\infty,s,r,1,0)$, keeping all permutation signs. The columns are distinct oriented classes up to sign on a finite set. For those classes the script computes the negative specialization at zero of the quadratic expression $H(r,s)$ from its linear terms alone. It independently checks equality with the alternating four-face boundary. Odd stabilizers vanish. It verifies every projected six-boundary is in that kernel.

Here nullity means the dimension of that kernel. Each old space has a one-dimensional defect. The new label in each row kills the defect and every newly created cycle is filled as well.

| Finite points in addition to infinity | Old nullity | Old boundary rank | Extra point | New nullity and boundary rank |
|---|---:|---:|---:|---:|
| $0,1,-1,3,5,-4$ | 6 | 5 | $2$ | 11 |
| $0,1,-1,2,3,6,16$ | 20 | 19 | $-2$ | 45 |
| $0,1,-1,2,-2,3,7,8$ | 36 | 35 | $4$ | 42 |

For example, on the first support the functional with value 1 at normalized $(s,r)=(-5,-2)$ and $(-4,-16/9)$ and zero elsewhere kills every old six-boundary. It evaluates to $-1$ on the recorded cycle. The enlarged solution consists of the negative of these three six-words, before deletion,

$$
[\infty,0,1,3,5,-4],\quad [\infty,0,1,3,5,2],\quad [\infty,1,-1,3,5,-4].
$$

[grid.json.gz](grid.json.gz) gives the systems, cycles, separating functionals and fillings. These deliberately selected examples show a failure of original-label six-chain filling. They **do not** exclude corrections by arbitrary two-endpoint five-words. The examples are over the rationals, where global existence is already known.

## Reproduction

Run from the root of this checkout on Linux with Python 3.12, python-flint 0.9.0, SymPy 1.14.0, GNU coreutils and Lean 4.35.0 on PATH. Use POSIX fork and enable Python assertions. No network or running Encabulator is needed for the archived replay.

~~~sh
python3 -IB tests/audit_claims.py
python3 -IB tests/test_workspace.py
JOBS=6 sh campaign13/check.sh
~~~

The script verifies the manifests, reruns the [archived pilot](../campaign10/pilot/README.md), checks the pure moves, the 56 enlarged spaces, the 124 new basis directions, the descending rules, the ten-pair shape exclusions, the component and holdout calculations, the triangle witnesses, the symbolic identities, the finite quadratic systems and the [Lean lemmas](Descent.lean). The pilot was copied from the preceding research plan. Its instructions for a standalone folder apply with P set to the absolute path of campaign10/pilot. Its historical statements about pending conversion refer to the stage before Campaign 10.

To regenerate only the new evidence use a **scratch checkout**. Set ENC to the .mcp-local directory of [RE2 at a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2). Its virtual environment needs the same two Python packages. Generation overwrites evidence. Compare decompressed JSON if gzip encoders differ.

~~~sh
set -eu
export JOBS=6
python3 -B campaign10/convert.py
python3 -B campaign10/frontier.py --generate
python3 -B campaign11/extend.py --generate
"$ENC/venv/bin/python" -B campaign11/descent.py --generate
python3 -B campaign12/smith.py --generate
"$ENC/venv/bin/python" -B campaign12/blind.py --generate
python3 -B campaign12/orbits.py --generate
"$ENC/venv/bin/python" -B campaign12/alltri.py --generate
"$ENC/venv/bin/python" -B campaign13/grid.py --generate
~~~

Fresh native calls for the retained runs total **20,866**. Ordered elimination accounts for 20,496. The new unit lists, full triangle spaces and grids add twice 102, 9 and 74 respectively, each miss using core_linear and core_rank_check. The four caches together have 3,634 distinct input digests. The 2,448 calls reported for the earlier pilot, exploratory retries, replay and Python computations are excluded. The [inherited adapter](../campaign6/engine.py) checks rank minors, nullspaces and primal or dual solutions after exact compression to at most 24 rows and columns. The scripts also verify lifted answers in the original systems.

Lean checks strict-decrease induction given a decreasing step, a pointwise sign identity and the logical use of equality on closed differences. It does not formalize the rank spectral sequence, the rational-function calculations, the search or the missing decreasing step. No universal claim has been added to the registry.

## What still needs proof

For $J_5=\ker s_0\cap\ker s_\infty$, construct a finite preimage in $J_5$ for every sum of the explicit $H(r,s)$ whose specialization at zero vanishes. The specialization at infinity and the exterior equation hold automatically. Each $H$ has one genuinely quadratic entry. The issue is cancellation across different pairs $(r,s)$. See [the precise condition and proof of equivalence](Endpoints.md#6-exact-remaining-condition-and-return-to-triangles). Recovering the same five-point cycle by taking its endpoint is a reformulation. It supplies no descent step.

A successful proof would settle degree zero in weight two in characteristic zero under the stated comparison. Other bidegrees and positive characteristic remain separate. The 89 higher-index component occurrences and the rank-zero and rank-one incidence families are not exhaustively solved. An unrestricted proof would bypass those enumerations.
