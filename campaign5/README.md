# Campaign 5 · From projective face matches to corrected cones

**The full vanishing problem remains open.** [The proof note](Reduction.md) proposes a reduction covering every rational class in $CH^2(F,4)$ for characteristic-zero fields. It uses semilocal Milnor K-theory and Bloch groups. The argument needs mathematical review. No originality claim is made.

A lift of a closed projective chain can have a nonzero ordinary boundary $b$. The task is to express $b$ as the boundary of a combination of five-point identifications. Subtracting that combination restores the ordinary cancellation needed for the cone in [Campaign 4](../campaign4/Vanishing.md). The note reduces the remaining inputs further to closed triangle combinations which vanish modulo affine changes of coordinates and change sign under inversion. There is no proof yet that every such input admits a correction. The program accepts labeled point sets, with no converter from arbitrary cubical equations.

## What passed

The two largest elliptic tests use nine labels whose specified cross-ratio equalities force the underlying curve equation. Retaining those equalities prevents interpolation to constants along the rational line. Both tests admit corrections anyway.

| Support | Closed five-point dimension | Six-point boundary rank | Closed discrepancies | Correctable discrepancies |
|---|---:|---:|---:|---:|
| Seven rational points | 7 | 6 | 2 | 1 |
| The same points with −1 added | 15 | 15 | 14 | 14 |
| E32 incidence | 53 | 53 | 6 | 6 |
| E37 incidence | 54 | 54 | 5 | 5 |
| Square on each curve | 4 | 4 | 4 | 4 |
| Shift on each curve | 5 | 5 | 2 | 2 |
| Opposite on each curve | 5 | 5 | 3 | 3 |

Dimensions are in finite presentations. They do not count independent motivic classes. Each curve also has four controls with the two coordinate variables algebraically independent. They bring the total to 18 cases. The examples were selected during development.

- The seven-point example has a dual certificate excluding a correction on its original labels. Exactly seven rational additions work in one step. The proof of exhaustiveness and the one-term filling using −1 are in Sections 5–6 of the note.
- For each elliptic case the closed discrepancies strictly exceed those inherited from its free-variable control. Each incidence case has two extra dimensions. The result uses the complete kernels on these supports.
- RE2 returned 56 correction certificates and one obstruction, including a replay of the obstructed target after adding −1. Of the 56, 40 have nonempty six-point chains. The other 16 project to zero immediately. The sample target lifts depend on a cone point chosen after inspecting the initial projections. Their projected ranks for incidence, square, shift and opposite are 4, 2, 2, 3 on E32 and 3, 2, 2, 3 on E37. The full-space ranks above are independent of these choices.
- The triangle reduction was separately replayed on the obstructed input. It converted that representative into 100 signed triples. The output is a new presentation, with no guarantee of reduced size.
- Lean checks the abstract equivalence between a correction and a filling for finite integer combinations of words tested against functions. It imports the earlier deletion identity. Projective normalization, the semilocal argument and the geometric interpretation are outside this formalization.

## Evidence and tools

[configurations.py](configurations.py) computes every projective identification, including orientation-reversing stabilizers. It uses exact polynomial arithmetic modulo the curve equation. [discover.py](discover.py) selects spanning rows with SymPy and sends rational matrices to RE2 0.4.0 at [a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e4e3af860cc90af2eb2). The native worker computes kernels, pivot minors, consistency witnesses and corrections. It made 91 calls to core_linear and 91 calls to core_rank_check. The 24-column limit requires a checked pivot block and Schur complement in the larger cases. A preliminary Gram-matrix variant exceeded arithmetic capacity. The final implementation uses submatrices of the original systems, with every result checked on the full matrices.

[certificates.json](certificates.json) stores each argument, result, witness and sparse chain. Digits are zero-based point indices in the stored order. A target $z$, boundary $b$, correction $w$ and filling $u$ must satisfy $dz=b=dw$, $\pi_5w=0$ and $du=z-w$. A dual witness vanishes on all possible corrections after deletion and pairs nontrivially with $b$.

[verify.py](verify.py) reconstructs the orbits by specializing to an exact quadratic number field and verifying each resulting identification symbolically in the original ring. Specialization cannot remove an existing identification here because every pairwise determinant is checked to remain nonzero. It also recomputes full ranks, checks the native certificates and tests independence and spanning. [negative.py](negative.py) corrupts four separate records. [saturation.py](saturation.py) exhausts the rational one-point extensions and checks all seven successful results by full matrix reconstruction. [triangles.py](triangles.py) verifies the two-anchor decomposition. These scripts and the proof arguments were authored for this campaign. RE2 did the exact linear searches.

## Reproduction

Use Python 3.12 with SymPy 1.14.0, assertions enabled, Lean 4.35.0 and GNU coreutils. From the repository root run

~~~sh
sh campaign5/check.sh
~~~

This checks the stored records, repeats the extension and triangle calculations in a temporary directory, runs the Lean proofs and checks hashes. It needs no RE2 installation. To regenerate the engine records after the [Campaign 4 installation](../campaign4/README.md), use a clean checkout and run

~~~sh
ENC="$(realpath ../Riemann-Encabulator-2/.mcp-local)"
"$ENC/venv/bin/python" -IB campaign5/discover.py
sh campaign5/check.sh
~~~

The regeneration command overwrites certificates.json. The proof note cites the mathematical inputs separately from executable checks.
