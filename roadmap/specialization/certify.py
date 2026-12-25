"""Second, independent check of identity G3, with Encabulator 2 certifying the linear algebra.

For each stratum this recomputes, with python-flint rational functions in the free coordinates
(not SymPy), the specialised combination  x = sum_{j in Z} eps_j [s_j y^{e_j}] - 3[1]  from the 22
monomials and the parametrisation, writes the columns
    T3(z) = [z] + [1 - z] + [1 - 1/z] - [1]        for the z proposed in rigour.json,
    [f] - [1/f]                                    for every symbol f that occurs,
    R3(y) itself                                   for the generic stratum,
over the basis of distinct symbols, and asks `encabulator-linear solve A x = b`.  The engine replays its
own certificate (an exact solution, or a vector y with yA = 0, y.b != 0 that would refute the claim).
Certificates go to certificates/<index>/.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

from flint import fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
ENGINE = sys.argv[1] if len(sys.argv) > 1 else os.environ["ENCABULATOR_LINEAR"]
OUT = HERE / "certificates"
NAMES = ["a", "b", "c", "u", "v", "w"]


class Frac:
    def __init__(self, n, d=None):
        self.n, self.d = n, (d if d is not None else n.context().from_dict({(0,) * n.context().nvars(): 1}))
        self._norm()

    def _norm(self):
        if self.d == 0:
            raise ZeroDivisionError
        g = self.n.gcd(self.d)
        self.n, self.d = self.n / g, self.d / g
        lc = self.d.leading_coefficient()
        self.n, self.d = self.n / lc, self.d / lc

    def __mul__(self, o):
        o = lift(o, self)
        return Frac(self.n * o.n, self.d * o.d)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = lift(o, self)
        return Frac(self.n * o.d, self.d * o.n)

    def __rtruediv__(self, o):
        return lift(o, self) / self

    def __add__(self, o):
        o = lift(o, self)
        return Frac(self.n * o.d + o.n * self.d, self.d * o.d)

    __radd__ = __add__

    def __sub__(self, o):
        return self + (-1) * lift(o, self)

    def __rsub__(self, o):
        return lift(o, self) - self

    def __neg__(self):
        return (-1) * self

    def __pow__(self, k):
        if k < 0:
            return Frac(self.d ** (-k), self.n ** (-k))
        return Frac(self.n ** k, self.d ** k)

    def key(self):
        return f"({self.n})/({self.d})"

    def is_zero(self):
        return self.n == 0


def lift(o, like):
    if isinstance(o, Frac):
        return o
    ctx = like.n.context()
    return Frac(ctx.from_dict({(0,) * ctx.nvars(): o}))


def evaluate(text, env):
    return eval(text.replace("^", "**"), {"__builtins__": {}}, env)


def main():
    strata = json.loads((HERE / "strata.json").read_text())
    analysis = json.loads((HERE / "analysis.json").read_text())
    rigour = json.loads((HERE / "rigour.json").read_text())["strata"]
    args = strata["args"]
    OUT.mkdir(exist_ok=True)
    summary = []
    for st, an, rg in zip(strata["strata"], analysis, rigour):
        idx = an["index"]
        comp = an["components"][0]
        ctx = fmpq_mpoly_ctx.get(tuple(comp["free"]), "lex")
        gens = ctx.gens()
        one = Frac(ctx.from_dict({(0,) * 3: 1}))
        env = {name: Frac(g) for name, g in zip(comp["free"], gens)}
        for dep, expr in comp["solution"].items():
            env[dep] = lift(evaluate(expr, dict(env)), one)
        y = [env[n] for n in NAMES]

        def mono(sign, e):
            f = one * sign
            for k in range(6):
                if e[k]:
                    f = f * (y[k] ** e[k])
            return f

        target = {}

        def add(vec, f, n):
            k = f.key()
            vec[k] = vec.get(k, 0) + n
            return f

        for j in st["Z"]:
            coef, sign, e = args[j]
            add(target, mono(sign, e), coef)
        add(target, one, -3)
        columns = []
        if rg["kind"] in ("T3", "T3+T3"):
            for z_text in rg["T3_arguments"]:
                z = lift(evaluate(z_text, {n: env[n] for n in comp["free"]}), one)
                col = {}
                for f, n in ((z, 1), (1 - z, 1), (1 - 1 / z, 1), (one, -1)):
                    add(col, f, n)
                columns.append(col)
        elif rg["kind"] == "R3":
            columns.append(dict(target))
        # inversion columns for every symbol in sight
        fracs = {}
        for j in st["Z"]:
            coef, sign, e = args[j]
            f = mono(sign, e)
            fracs[f.key()] = f
        if rg["kind"] in ("T3", "T3+T3"):
            for z_text in rg["T3_arguments"]:
                z = lift(evaluate(z_text, {n: env[n] for n in comp["free"]}), one)
                for f in (z, 1 - z, 1 - 1 / z):
                    fracs[f.key()] = f
        for k, f in list(fracs.items()):
            inv = one / f
            if inv.key() != k:
                columns.append({k: 1, inv.key(): -1})
        keys = sorted(set(target) | {k for col in columns for k in col})
        pos = {k: i for i, k in enumerate(keys)}
        entries = sorted([pos[k], j, str(n)] for j, col in enumerate(columns) for k, n in col.items() if n)
        folder = OUT / f"{idx:03d}"
        folder.mkdir(exist_ok=True)
        A = {"format": "encabulator/sparse-matrix-v1", "rows": len(keys), "columns": len(columns),
             "entries": entries}
        b = [str(target.get(k, 0)) for k in keys]
        (folder / "A.json").write_text(json.dumps(A))
        (folder / "b.json").write_text(json.dumps(b))
        (folder / "symbols.json").write_text(json.dumps(keys))
        if not any(int(v) for v in b):
            summary.append({"index": idx, "kind": rg["kind"], "target": "zero after collecting symbols",
                            "consistent": True})
            print(idx, rg["kind"], "target vanishes identically", flush=True)
            continue
        done = subprocess.run([ENGINE, "solve", folder / "A.json", folder / "b.json", "--out", folder / "solve.json"],
                              capture_output=True, text=True)
        reply = json.loads(done.stdout.strip().splitlines()[-1])
        consistent = reply.get("checked") and reply.get("consistent", reply.get("solvable", None))
        summary.append({"index": idx, "kind": rg["kind"], "symbols": len(keys), "columns": len(columns),
                        "reply": {k: v for k, v in reply.items() if k in ("checked", "consistent", "solvable", "outcome", "result")}})
        print(idx, rg["kind"], len(keys), len(columns), {k: v for k, v in reply.items() if not isinstance(v, (list, dict))}, flush=True)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
