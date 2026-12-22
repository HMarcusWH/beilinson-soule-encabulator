"""Build J and S for a symbol list as encabulator/sparse-matrix-v1 files (Riemann-Encabulator-2 issue 48, G4).

One command builds the matrices; one more certifies the gap, so no matrix passes through an agent.

    .venv/bin/python -B roadmap/build.py pilot LABEL --out DIR            Campaign 22 set: base, wide2,
                                                                          wide3, cyclic, wide4, extended
    .venv/bin/python -B roadmap/build.py arm ARM DEGREE [--encoder2] --out DIR    nonsplit.ARMS[ARM]
    encabulator-linear gap DIR/J.json DIR/S.json [--old-columns DIR/old.json] --out DIR/gap.json

Add --certify to run the second command here and compare its numbers with the research code's.
Add --factorizations to certify every factorization the encoder used: each polynomial goes to the
engine's polynomial_factor tool (through mcp_client.py), its factors must agree with the encoder's
divisor, and the replies are written to DIR/factorizations.json for the engine's standard-library
checker (verification/check_polynomial.py in Riemann-Encabulator-2), which this command also runs.

J is the coproduct (Theta) of every symbol restricted to the rows that involve the chosen variable
(x, or z for the cyclic set). S holds the relation columns (inversion, three-term and 22-term
instances that factor over the alphabet) and a unit column for each symbol free of that variable. The
gap is (columns of J - rank J) - rank S. For an arm, old.json lists the symbols that do not touch the
prime, which splits the gap into inherited and new parts.

The construction is the research code's own: campaign22/pilot/pilot.py (design, inspect) for the
pilot sets, roadmap/nonsplit.py (study) and roadmap/encoder2.py for the arms. Every relation column is
checked exactly: J S = 0. The command prints one line with the counts and file digests and writes
DIR/manifest.json, including the numbers the research code computes with SymPy or FLINT.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT / "campaign22/pilot")]
import pilot as P  # noqa: E402
import encabulator  # noqa: E402

FACTORED = {}      # polynomial text -> the encoder's divisor, filled while --factorizations is set
RECORD = False


def recording(divisor):
    """Wrap the encoder's divisor map so every polynomial it factors is kept with its answer."""
    def wrapped(p):
        d = divisor(p)
        if RECORD and not p.is_constant():
            FACTORED.setdefault(str(p), dict(d))
        return d
    return wrapped

PILOT = {"base": (2, P.basic), "wide2": (2, P.wide), "wide3": (3, P.wide), "cyclic": (4, P.cyclic),
         "wide4": (4, P.wide), "extended": (4, P.wide + [P.x * P.y + 1])}


def zero_product(J, S):
    """J S = 0 over the integers, column by column of S."""
    rows_of = [{j: v for j, v in enumerate(row) if v} for row in J]
    for c in range(len(S[0]) if S else 0):
        column = {i: S[i][c] for i in range(len(S)) if S[i][c]}
        if any(sum(v * column.get(j, 0) for j, v in row.items()) for row in rows_of):
            return False
    return True


def pilot(label):
    """Campaign 22 set: J = A restricted to rows with the variable, S = [B | base columns]."""
    depth, letters = PILOT[label]
    original = P.divisor
    P.divisor = recording(original)
    try:
        E, K, A, B, n, rel, rows = P.design(depth, letters)
    finally:
        P.divisor = original
    var = "z" if label == "cyclic" else "x"
    keep = [i for i, r in enumerate(rows) if any(var in u for u in r)]
    J = [[int(A[i, j]) for j in range(A.cols)] for i in keep]
    base = [j for j, k in enumerate(K) if var not in k]
    S = [[int(B[i, j]) for j in range(B.cols)] + [int(i == b) for b in base] for i in range(len(K))]
    evidence = next(c for c in json.loads((ROOT / "campaign22/pilot/evidence.json").read_text())["cases"]
                    if c["label"] == label)
    expected = {k: evidence[k] for k in ("symbols", "shape", "rank", "kernel", "relative_rank",
                                          "three_rank", "relation_rank", "relative_gap")}
    expected["symbols"] = len(expected["symbols"])
    built = {"symbols": len(K), "shape": [len(rows), len(K)], "relations": len(rel), "three_term": n,
             "oriented": len(E)}
    assert [len(K), [len(rows), len(K)], n] == [len(evidence["symbols"]), evidence["shape"], evidence["three_rank"]]
    assert K == evidence["symbols"], "the symbol list differs from campaign22/pilot/evidence.json"
    return J, len(K), S, None, {"family": "pilot", "label": label, "degree": depth, "variable": var,
                                "letters": [str(t) for t in letters], "built": built,
                                "research": expected, "research_gap": evidence["relative_gap"]}


def arm(index, depth, second):
    """nonsplit.study's matrices: J on x-rows, S = relations + x-free symbols, old = p-free symbols."""
    import nonsplit as N
    original = (P.divisor, P.build)
    if second:
        import encoder2
        P.divisor, P.build = encoder2.divisor, encoder2.build2
    P.divisor = recording(P.divisor)
    try:
        label, letters, prime = N.ARMS[index]
        E = P.build(depth, letters)
        K = sorted({P.key(t) for t in E.values()})
        T = {k: P.theta(E[k]) for k in K}
        rows = [r for r in sorted(set().union(*T.values())) if any("x" in u for u in r)]
        rels = P.relations(E)
        cols = [dict(c) for _, _, c in rels] + [{k: 1} for k in K if "x" not in k]
        touch = {i for i, k in enumerate(K) if N.touches(E[k], prime)}
        J = [[T[k].get(r, 0) for k in K] for r in rows]
        S = [[c.get(k, 0) for c in cols] for k in K]
        old = [i for i in range(len(K)) if i not in touch]
        # The research code's own numbers (FLINT), recomputed for comparison.
        A = N.mat(len(rows), len(K), lambda i, j: J[i][j])
        kernel = len(K) - A.rank()
        span = N.mat(len(K), len(cols), lambda i, j: S[i][j]).rank()
        Zo, nul = N.mat(len(rows), len(old), lambda i, j: J[i][old[j]]).nullspace()
        SK = N.mat(len(K), len(cols) + nul, lambda i, j: S[i][j] if j < len(cols)
                   else (Zo[old.index(i), j - len(cols)] if i in old else 0))
        inherited = SK.rank() - span
        research = {"symbols": len(K), "p_symbols": len(touch), "kernel": kernel, "rank_S": span,
                    "gap": kernel - span, "inherited": inherited, "new": kernel - span - inherited}
        built = {"symbols": len(K), "rows": len(rows), "relations": len(rels),
                 "three_term": sum(kind == "three" for kind, _, _ in rels),
                 "twenty_two": sum(kind == "twenty-two" for kind, _, _ in rels), "oriented": len(E)}
        return J, len(K), S, old, {"family": "arm", "arm": label, "degree": depth,
                                    "encoder": 2 if second else 1, "prime": str(prime),
                                    "letters": [str(t) for t in letters], "built": built,
                                    "research": research, "research_gap": kernel - span}
    finally:
        P.divisor, P.build = original


def _expression(text):
    import sympy
    return sympy.expand(sympy.sympify(text.replace("^", "**")))


def factorizations(out, second):
    """Certify every recorded factorization with the engine and compare it with the encoder's."""
    import mcp_client
    texts = sorted(FACTORED)
    replies = mcp_client.call([["polynomial_factor", {"polynomial": t.replace("**", "^")}] for t in texts])
    bad = [t for t, r in zip(texts, replies) if r.get("isError") or not r.get("product_checked")
           or not r.get("complete")]
    assert not bad, f"engine refused or did not finish {len(bad)} factorizations, e.g. {bad[:2]}"
    for text, reply in zip(texts, replies):
        encoder = Counter({str(_expression(k)): v for k, v in FACTORED[text].items()})
        engine = Counter()
        for item in reply["factors"]:
            f = _expression(item["factor"])
            key = str(f) if str(f) in encoder else str(-f)
            engine[key] += int(item["exponent"])
        content = abs(int(reply["content"].split("/")[0]))
        if second:
            from flint import fmpz
            for q, e in fmpz(content).factor():
                engine[str(q)] += int(e)
        else:
            assert content == 1, (text, reply["content"])
        assert engine == encoder, f"engine and encoder disagree on {text}: {dict(engine)} vs {dict(encoder)}"
    unchecked = sum(item.get("irreducible") != "certified" for r in replies for item in r["factors"])
    for reply in replies:
        reply.pop("isError", None)
    body = json.dumps({"replies": replies}, separators=(",", ":"), sort_keys=True).encode()
    (out / "factorizations.json").write_bytes(body + b"\n")
    checker = Path(os.environ.get("ENCABULATOR_POLYNOMIAL_CHECKER", ROOT.parent /
                                  "Riemann-Encabulator-2/verification/check_polynomial.py"))
    done = subprocess.run([sys.executable, "-I", str(checker), str(out / "factorizations.json")],
                          capture_output=True, text=True, check=True)
    summary = json.loads(done.stdout.strip().splitlines()[-1])
    assert summary["status"] == "checked" and summary["replies"] == len(texts), summary
    return {"file": "factorizations.json", "polynomials": len(texts),
            "factors": sum(len(r["factors"]) for r in replies), "irreducible_unchecked": unchecked,
            "sha256": hashlib.sha256(body).hexdigest(), "checker": summary}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("family", choices=["pilot", "arm"])
    parser.add_argument("args", nargs="+")
    parser.add_argument("--encoder2", action="store_true")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--certify", action="store_true")
    parser.add_argument("--factorizations", action="store_true")
    options = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions required")
    global RECORD
    RECORD = options.factorizations
    if options.family == "pilot":
        J, columns, S, old, info = pilot(options.args[0])
    else:
        J, columns, S, old, info = arm(int(options.args[0]), int(options.args[1]), options.encoder2)
    assert zero_product(J, S), "a relation column is not annihilated by Theta"
    out = options.out
    out.mkdir(parents=True, exist_ok=True)
    files = {"J": encabulator.write(out / "J.json", J, columns),
             "S": encabulator.write(out / "S.json", S, len(S[0]) if S else 0)}
    if old is not None:
        (out / "old.json").write_text(json.dumps(old, separators=(",", ":")) + "\n")
        files["old_columns"] = {"file": "old.json", "count": len(old)}
    manifest = {"format": "beilinson-soule/symbol-build-v1", **info, "files": files}
    if options.factorizations:
        files["factorizations"] = factorizations(out, options.encoder2)
    if options.certify:
        extra = ["--old-columns", out / "old.json"] if old is not None else []
        reply = encabulator.run("gap", out / "J.json", out / "S.json", *extra, "--out", out / "gap.json")
        manifest["certified"] = {k: reply[k] for k in ("gap", "inherited", "new", "rank_J", "kernel_J",
                                                        "rank_S", "certificate_sha256") if k in reply}
        research = info["research"]
        assert reply["gap"] == info["research_gap"], (reply["gap"], info["research_gap"])
        if old is None:     # pilot: rank of the variable rows and the symbol count, as pilot.inspect asserts
            assert reply["rank_J"] == research["relative_rank"] and columns == research["symbols"], research
        else:
            assert reply["kernel_J"] == research["kernel"] and reply["rank_S"] == research["rank_S"], research
            assert (reply["inherited"], reply["new"]) == (research["inherited"], research["new"]), research
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    name = info.get("label") or f"arm{options.args[0]}-d{options.args[1]}-e{info['encoder']}"
    summary = " ".join(f"{k}={v}" for k, v in info["built"].items())
    gap = f" gap={manifest['certified']['gap']} (certified)" if options.certify else f" gap={info['research_gap']}"
    if options.factorizations:
        f = files["factorizations"]
        gap += f" factorizations={f['polynomials']} checked"
    print(f"{name}: {summary}{gap} J={files['J']['rows']}x{files['J']['columns']}:{files['J']['sha256'][:12]} "
          f"S={files['S']['rows']}x{files['S']['columns']}:{files['S']['sha256'][:12]}")


if __name__ == "__main__":
    main()
