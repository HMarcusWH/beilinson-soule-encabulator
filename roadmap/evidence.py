"""Evidence files for the anti-invariant lists (main research document §26-27), and their exact replay.

An evidence file (gzipped JSON) holds a list of symbols and certificates for prefixes of it:
  curve, prime, command   the curve, the prime x^2 - f, and the command that made the file;
  symbols                 the symbols t = [numerator, denominator], polynomials in (x, y, z) as exponent lists,
                          in the order they were added (so a list and its later completions share a prefix);
  stages                  one certificate per prefix: {label, symbols: prefix length, gap, vectors, functionals,
                          pairing}. Vectors and functionals are sparse over swapped pairs {a, sigma a}: lists of
                          [key a, key sigma a, "p/q"] with key a < key sigma a.

`check` rebuilds every prefix and verifies over Q that each vector is closed (J^- v = 0), that each functional
kills every relation row, and that the pairing matrix is the stored one with nonzero determinant. That proves
gap >= len(vectors) with no modular arithmetic. The matching upper bound comes from modular ranks (modular rank
<= rational rank); --full recomputes it with odd_certify.certify (minutes and several GB for the large files).

Run from the repository root:
  .venv/bin/python -B roadmap/evidence.py check roadmap/evidence/*.json.gz [--full] [--max-symbols N]
  .venv/bin/python -B roadmap/evidence.py info roadmap/evidence/*.json.gz
"""
from fractions import Fraction
from pathlib import Path
import gzip
import json
import random
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import odd_certify as OC  # noqa: E402

G, P = OC.G, OC.G.P


def enc(q):
    return [[[int(e) for e in m], int(c)] for m, c in q.to_dict().items()]


def dec(q):
    return P.ctx.from_dict({tuple(m): c for m, c in q})


def sparse(pairs, v):
    return [[a, b, str(c)] for (a, b), c in zip(pairs, v) if c]


def dense(pidx, n, s):
    v = [Fraction(0)] * n
    for a, b, c in s:
        v[pidx[(a, b)]] = Fraction(c)
    return v


def stage(label, n_symbols, res):
    """A stage from the result of odd_certify.certify on the first n_symbols symbols of a list."""
    return {"label": label, "symbols": n_symbols, "gap": res["gap"],
            "vectors": [sparse(res["pairs"], v) for v in res["vectors"]],
            "functionals": [sparse(res["pairs"], w) for w in res["functionals"]],
            "pairing": [[str(x) for x in row] for row in res["pairing"]]}


def save(path, curve, prime, E, stages, command):
    data = json.dumps({"curve": curve, "prime": enc(prime), "command": command,
                       "stages": stages, "symbols": [[enc(t[0]), enc(t[1])] for t in E.values()]},
                      separators=(",", ":")).encode()
    Path(path).write_bytes(gzip.compress(data, 9, mtime=0) if str(path).endswith(".gz") else data)


def read(path):
    raw = Path(path).read_bytes()
    d = json.loads(gzip.decompress(raw) if str(path).endswith(".gz") else raw)
    return d, dec(d["prime"]), [(dec(a), dec(b)) for a, b in d["symbols"]]


def as_list(symbols):
    return {P.name(t): t for t in symbols}


def setup(prime):
    """The global state odd_grow.grow leaves behind for this prime (admissibility and divisors)."""
    G.M.PRIME = prime
    G.B.over = G.RF.Admissible(prime, False, True, set()).over
    G.B._known.clear()
    P.divisor, G.B.CONTENT = G.encoder2.divisor, True


def command():
    """This process's command line, with file arguments reduced to their names."""
    return " ".join([Path(sys.argv[0]).name] + [Path(a).name if a.endswith((".json", ".gz")) else a
                                                for a in sys.argv[1:]])


def check(path, full=False, max_symbols=None, log=print):
    d, prime, symbols = read(path)
    setup(prime)
    ok = True
    for st in d["stages"]:
        if max_symbols and st["symbols"] > max_symbols:
            log(f"{Path(path).name} | {st['label']}: skipped ({st['symbols']} symbols)")
            continue
        if not st["vectors"] and not full:
            log(f"PASS {Path(path).name} | {st['label']}: {st['symbols']} symbols, gap 0 stored; "
                f"nothing to check without --full (the bound gap <= 0 is modular)")
            continue
        t0 = time.time()
        E = as_list(symbols[:st["symbols"]])
        s = OC.system(E, prime)
        n = len(s["pairs"])
        V = [dense(s["pidx"], n, v) for v in st["vectors"]]
        W = [dense(s["pidx"], n, w) for w in st["functionals"]]
        closed = all(sum(c * v[j] for j, c in r.items()) == 0 for v in V for r in s["rowsJ"])
        killed = all(sum(c * w[j] for j, c in r.items()) == 0 for w in W for r in s["rowsS"])
        pairing = [[sum(a * b for a, b in zip(w, v)) for v in V] for w in W]
        same = pairing == [[Fraction(x) for x in row] for row in st["pairing"]]
        det = OC.determinant(pairing) if V else Fraction(1)
        good = closed and killed and same and det != 0 and len(V) == len(W) == st["gap"]
        msg = (f"{Path(path).name} | {st['label']}: {st['symbols']} symbols, {n} pairs, "
               f"{len(s['rowsS'])} relation rows; gap >= {len(V)} verified over Q "
               f"(closed {closed}, relations killed {killed}, pairing {same}, det {det})")
        if full:
            res = OC.certify(E, prime, d["curve"])
            good = good and res["gap"] == st["gap"]
            msg += f"; recomputed gap {res['gap']}, stored {st['gap']}"
        log(("PASS " if good else "FAIL ") + msg + f" ({time.time() - t0:.0f} s)")
        ok = ok and good
    return ok


def main():
    random.seed(20261222)
    files = [a for a in sys.argv[2:] if a.endswith((".json", ".gz"))]
    if sys.argv[1] == "info":
        for f in files:
            d, _, symbols = read(f)
            print(f"{Path(f).name}: {d['curve']}, {len(symbols)} symbols; made by: {d['command']}")
            for st in d["stages"]:
                print(f"  {st['label']}: {st['symbols']} symbols, gap {st['gap']}")
        return
    mx = int(sys.argv[sys.argv.index("--max-symbols") + 1]) if "--max-symbols" in sys.argv else None
    results = [check(f, "--full" in sys.argv, mx) for f in files]
    print("evidence: all checks passed" if all(results) else "evidence: FAILED")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
