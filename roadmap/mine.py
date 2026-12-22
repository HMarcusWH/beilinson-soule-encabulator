"""Mine recurring sub-combinations of certified decompositions (Riemann-Encabulator-2 issue 48, G15).

The Campaign 22 pilot writes each kernel direction it can as a combination of relation columns
(campaign22/pilot/evidence.json, checks[*].solution). Some pairs of relations recur with the same
coefficient ratio across many decompositions. Each such pair is a rewrite candidate: one column
[A] + r [B] that shortens every decomposition containing the pair.

    .venv/bin/python -B roadmap/mine.py [--min N] [--top K]    propose, certify and write roadmap/mined.json
    .venv/bin/python -B roadmap/mine.py --reload               re-certify every stored candidate

A candidate is admitted only after encabulator-linear certifies, in every pilot set that contains both
relations, that appending the candidate column to S leaves dim ker J - rank S unchanged: the column
lies in ker J and in the span of S. Reload rebuilds each candidate from the pilot code and certifies it
again, so roadmap/mined.json is never trusted on its own (the admission and reload pattern of the
accumulation companion). A candidate is a convenience for decompositions, not a new relation.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
import json
from itertools import combinations
from math import lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import build  # noqa: E402
import encabulator  # noqa: E402

EVIDENCE = ROOT / "campaign22/pilot/evidence.json"
STORE = HERE / "mined.json"


def name(relation):
    return json.dumps(relation, separators=(",", ":"))


def propose(cases, minimum, top):
    """Pairs (A, B, ratio) used together in at least `minimum` decompositions."""
    counts, where = Counter(), defaultdict(set)
    for case in cases:
        for number, item in enumerate(case["checks"]):
            if "solution" not in item:
                continue
            terms = sorted((name(case["relations"][i]), Fraction(v)) for i, v in item["solution"])
            for (a, ca), (b, cb) in combinations(terms, 2):
                key = (a, b, str(cb / ca))
                counts[key] += 1
                where[key].add(case["label"])
    chosen = [k for k, n in counts.most_common() if n >= minimum][:top]
    return [{"relations": [json.loads(a), json.loads(b)], "ratio": r, "decompositions": counts[(a, b, r)],
             "sets": sorted(where[(a, b, r)])} for a, b, r in chosen]


def certify(candidate, matrices):
    """Certify the candidate column in every pilot set containing both relations."""
    a, b = (name(r) for r in candidate["relations"])
    ratio = Fraction(candidate["ratio"])
    scale = ratio.denominator
    results = []
    for label, (J, columns, S, relations) in matrices.items():
        index = {name(r): i for i, r in enumerate(relations)}
        if a not in index or b not in index:
            continue
        i, j = index[a], index[b]
        column = [scale * row[i] + ratio.numerator * row[j] for row in S]
        base = encabulator.gap(J, S, columns)
        extended = encabulator.gap(J, [row + [v] for row, v in zip(S, column)], columns)
        assert base["checked"] and extended["checked"]
        assert extended["gap"] == base["gap"] and extended["rank_S"] == base["rank_S"], (label, candidate)
        terms = sum(1 for v in column if v)
        results.append({"set": label, "gap": base["gap"], "column_nonzeros": terms,
                        "certificate_sha256": extended["certificate_sha256"]})
    return results


def pilot_matrices(labels):
    out = {}
    for label in labels:
        J, columns, S, _, info = build.pilot(label)
        depth, letters = build.PILOT[label]
        relations = [[kind, p] for kind, p, _ in build.P.relations(build.P.build(depth, letters))]
        out[label] = (J, columns, S, relations)
    return out


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--min", type=int, default=20)
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument("--reload", action="store_true")
    options = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions required")
    evidence = json.loads(EVIDENCE.read_text())
    cases = [c for c in evidence["cases"] if any("solution" in item for item in c["checks"])]
    if options.reload:
        store = json.loads(STORE.read_text())
        assert store["source"]["sha256"] == digest(EVIDENCE), "the pilot evidence changed since mining"
        fresh = propose(cases, store["minimum"], len(store["candidates"]))
        assert [c["relations"] for c in fresh] == [c["relations"] for c in store["candidates"]], "proposals differ"
        matrices = pilot_matrices(sorted({s for c in store["candidates"] for s in c["sets"]}))
        for stored in store["candidates"]:
            again = certify(stored, matrices)
            assert [r["set"] for r in again] == [r["set"] for r in stored["certified"]], stored["relations"]
            assert all(r["gap"] == s["gap"] for r, s in zip(again, stored["certified"])), stored["relations"]
        print(f"reload ok: {len(store['candidates'])} candidates re-certified in "
              f"{sum(len(c['certified']) for c in store['candidates'])} set certificates")
        return
    candidates = propose(cases, options.min, options.top)
    matrices = pilot_matrices(sorted({s for c in candidates for s in c["sets"]}))
    for candidate in candidates:
        candidate["certified"] = certify(candidate, matrices)
        assert candidate["certified"], candidate
        print(f"{candidate['decompositions']:3d} decompositions: [{candidate['relations'][0][0]}] + "
              f"{candidate['ratio']} [{candidate['relations'][1][0]}] certified in "
              f"{', '.join(r['set'] for r in candidate['certified'])}")
    store = {"format": "beilinson-soule/mined-rewrites-v1",
             "source": {"file": "campaign22/pilot/evidence.json", "sha256": digest(EVIDENCE),
                        "decompositions": sum("solution" in i for c in cases for i in c["checks"])},
             "minimum": options.min, "candidates": candidates,
             "scope": "rewrite candidates for decompositions in these pilot sets; each lies in the span of S"}
    STORE.write_text(json.dumps(store, indent=1) + "\n")
    print(f"wrote {len(candidates)} certified candidates to {STORE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
