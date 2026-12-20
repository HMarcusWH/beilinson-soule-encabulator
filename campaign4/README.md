# Beilinson–Soulé • Campaign 4

**Partial result.** The full conjecture and the vanishing of the entire group $CH^2(E,4)_{\mathbb Q}$ remain unproved. [Vanishing.md](Vanishing.md) gives a uniform integral filling for a specific family over two elliptic function fields, and two broader rational arguments for review. The family has a particularly simple differential. That feature also limits the inference one can draw about the full cycle complex.

## Results

| Experiment | Outcome | Evidence |
|---|---|---|
| RE2 version 0.4.0, full Linux installation | 121 of 121 self-tests | installation.json |
| 13 earlier rational-symbol targets | All 13 verified with explicit multiples | controls.json |
| Six prior elliptic holdouts | All 6 recovered from signed face ideals | faces/, recovered/ |
| Additional elliptic tests | All 4 recovered with a frozen solver | fresh.json, faces/new-*, recovered/new-* |
| RE2 replay of the recovered implicit equations | 20 of 20 unique solutions matched | interpolation.json |
| New closed combinations | Five independent chains in the selected span, instantiated over each of two fields | targets.json, certificates.json |
| Integral fillings | All five patterns satisfy the exact boundary identity over each field | geometry.json |
| Formal identities | Five core Lean proofs, no placeholders or custom axioms | Cone.lean, lean-results.txt |

**What changed.** The original random graphs had disjoint boundary supports. The new family uses distinct exponent lists and two signed monomial equations. Fixing an endpoint deletes one exponent while preserving the form of both equations. This lets different generators have exactly the same faces. The matrix from 15 signed generators to 20 signed degree-three terms has rank 10. The next matrix has rank 5. The kernel targets were written before constructing that next matrix. Their construction was deliberately structured. This is a development exercise, with no sealed novelty or difficulty claim.

**What RE2 did.** The installed worker ran 15 exact matrix calls to find independent rows, solve normalized kernel equations, search for fillings, multiply the differentials and reject an altered target. It ran another 20 exact solves to recover the normalized interpolation coefficients selected by the graph search. The symbolic graph search, parameter selection, independent verification, proofs and sign expansion were implemented separately. The signed search returned $\partial B=2z$. Expanding only the two positive first-sign summands gives $\partial B'=z$. The explicit formula in the note works for an unbounded family.

**Graph search.** The reconstruction routine gets signed prime ideals without source-chain coordinates or face labels. It tries the two graph layouts allowed by the benchmark. For each pair of opposite candidate faces, it fits separate equations $P+u_j Q=0$ with $P,Q$ affine-linear in the three free coordinates and the curve coordinates. It reduces the twelve basis monomials modulo the input ideals with Singular, requires a one-dimensional coefficient kernel and checks incidence on all supplied terms. The final acceptance test constructs the prime graph closure, verifies dimension and nondegeneracy, checks all 242 proper faces and recomputes the signed boundary and its differential. Only exact agreement counts. It may fail for nonlinear graphs, ambiguous interpolations, or boundaries requiring several chains.

The previous holdouts were visible during design and are retrospective. The four fresh cases used the same generator, two fixed seeds and the first two eligible inputs per curve, after hashing reconstruct.py. They are internal controls. All ten targets were boundaries by construction. Exporting their unlabeled equations and reconstructing fillings are separate programs.

**Rational controls.** Campaign 3 passed fractional constants to Singular in an expression that could perform integer division. Here $c=p/q$ is encoded in the Steinberg curve using $(qs-p)/(qs)$. The solver expands both entries in primes, handles signs with twice a bilinear relation and derives a rank-16 Steinberg system for $2,3,5,7$. Singular rechecks every boundary from the curves. The three unresolved targets $(3,3)$, $(6,7)$ and $(2/3,5)$ all have certificates with multiplier 2. This changes the search method and uses the known structure of rational symbols. The controls do not establish elliptic vanishing.

## Reproduction

The directory is an overlay for [the research repository at cb1d7bc](https://github.com/HMarcusWH/beilinson-soule-encabulator/tree/cb1d7bc3c9c7e0c8e59fda89d15abec73288d132). Place campaign4/ alongside adapters/ in that checkout. [RE2 at a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) is a sibling checkout. No upstream change is required. The run used Python 3.12.16, Rust 1.85.1, Node 24.24.0, Lean 4.35.0, Singular 4.4.1, SymPy 1.14.0 and python-flint 0.9.0. Use Python with assertions enabled. Some scripts rewrite their own output JSON. Use a fresh copy for replay.

From campaign4/ the following checks on stored records work without the parent checkout. The first requires SymPy, the second also needs Singular, and the third requires Lean.

~~~bash
python3 -B audit.py
python3 -B verify.py
lean -DwarningAsError=true Cone.lean
~~~

For full replay, from the research checkout with the matching dependencies on PATH, run the following. Omit the installer if that checkout already has its private full environment.

~~~bash
(cd ../Riemann-Encabulator-2 && python3 -I companions/mcp/install.py --full)
ENC="$(realpath ../Riemann-Encabulator-2/.mcp-local)"
python3 -I tests/test_campaign3.py
cd campaign4
"$ENC/venv/bin/python" -IB discover.py
python3 -B verify.py
python3 -B controls.py
python3 -B reconstruct.py
"$ENC/venv/bin/python" -IB replay_interpolation.py
python3 -B audit.py
~~~

The supplied face files are the frozen benchmark. To regenerate them separately, run export_faces.py for the earlier inputs and fresh.py for the additional inputs. The latter uses python-flint and the existing random generator. Timeouts or different algebra-system versions can change its intake. Compare inputs before comparing results. The solver never needs either producer to read the stored test cases.

The main unresolved step is a reduction of arbitrary closed representatives to tractable families while preserving all cancellations. None of the passes measures the fraction of that problem solved.
