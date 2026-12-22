"""Certify with Encabulator 2 that every closed direction touching the elliptic prime x^2 - (y^3 - y)
is a sum of KRS relations and base symbols (finite list of nonsplit.py, elliptic arm).

Uses the Campaign 6 Engine bridge in generation mode: native core_linear + core_rank_check on reduced
blocks, then SymPy replay on the full matrices. When a reduced block exceeds the native 128-bit
capacity, it follows the registered MCP recovery route core_linear -> exact_matrix (rational_elimination)
and replays that result too. The summary separates native certificates from portable fallbacks.

Needs a full RE2 installation (MCP 0.4.0 or later) and python-flint on PYTHONPATH, e.g. from the repository root:
  deps=$(mktemp -d); ../Riemann-Encabulator-2/.mcp-local/venv/bin/python -m pip install --target "$deps" python-flint==0.9.0
  PYTHONPATH="$deps" ../Riemann-Encabulator-2/.mcp-local/venv/bin/python -B roadmap/certify_nonsplit.py 3
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "campaign22" / "pilot"))
sys.path.insert(0, str(ROOT / "campaign6"))
import pilot as P  # noqa: E402
from engine import Engine, pack  # noqa: E402
from sympy import Matrix, Rational as Q  # noqa: E402


class FallbackEngine(Engine):
    def __init__(self):
        super().__init__(None)
        from encabulator_mcp.exact import exact_matrix
        from encabulator_mcp.failures import ToolFailure
        self.exact, self.failure, self.portable = exact_matrix, ToolFailure, 0

    def call(self, M, rhs=None):
        try:
            return super().call(M, rhs)
        except self.failure as e:
            if "capacity" not in str(e) or rhs is None:
                raise
        r = self.exact(operation="solve", matrix=pack(M), rhs=[str(v) for v in rhs])
        self.portable += 1
        if "solution" in r:
            sol = Matrix(list(map(Q, r["solution"])))
            assert M * sol == rhs
            return {"verified": True, "portable": True, "solution": [str(v) for v in sol]}
        left = Matrix(list(map(Q, r["witness"])))
        assert (left.T * M).is_zero_matrix and left.dot(rhs) != 0
        return {"verified": True, "portable": True, "obstruction": [str(v) for v in left]}


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    depth = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    x, y = P.x, P.y
    prime = x**2 - y**3 + y
    E = P.build(depth, P.wide + [y**2 - y - 1, y**3 - y - 1, prime])
    K = sorted(set(P.key(t) for t in E.values()))
    T = {k: P.theta(E[k]) for k in K}
    J = [r for r in sorted(set().union(*T.values())) if any('x' in u for u in r)]
    A = Matrix([[T[k].get(r, 0) for k in K] for r in J])
    rel = [dict(c) for _, _, c in P.relations(E)]
    base = [k for k in K if 'x' not in k]
    S = Matrix([[c.get(k, 0) for c in rel] + [int(k == b) for b in base] for k in K])
    touch = [i for i, k in enumerate(K)
             if any(str(prime) in P.difference(a, E[k][1]) for a in (E[k][0], E[k][1] - E[k][0]))]
    targets = [v for v in A.nullspace() if any(v[i] for i in touch)]
    engine = FallbackEngine()
    print(f"degree {depth}: {len(K)} symbols, {len(J)} relative rows, {S.cols} span columns, "
          f"{len(targets)} kernel basis vectors touch the prime", flush=True)
    for n, b in enumerate(targets):
        v, dual = engine.solve(S, b)
        assert v is not None, f"target {n} is not spanned in this list"
        assert S * v == b and (A * b).is_zero_matrix
        print(f"  target {n}: {sum(1 for t in b if t)} symbols, "
              f"{sum(1 for t in v[:len(rel)] if t)} relations + {sum(1 for t in v[len(rel):] if t)} base")
    print(f"PASS {len(targets)}/{len(targets)}. Native RE2 records: {len(engine.records)}. "
          f"Portable exact_matrix fallbacks: {engine.portable}.")


if __name__ == "__main__":
    main()
