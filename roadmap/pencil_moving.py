"""Run python3 -IB roadmap/pencil_moving.py.

Check signs for replacing a switch along a path and changing its marks.
The geometric avoidance steps in PENCIL-MOVING.md are separate.
"""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

CC = runpy.run_path(str(Path(__file__).with_name("cubic_circuits.py")))
sign = CC["SF"]["parity"]
add, sub, switch = CC["add"], CC["sub"], CC["switch"]


def deletion():
    # Pair labels 0,1,2 old, 3,4 auxiliary. Allow every order of the five.
    for order in permutations(range(5)):
        faces = {}
        for i, a in enumerate(order):
            quad = order[:i] + order[i+1:]
            for j, b in enumerate(quad):
                triple = quad[:j] + quad[j+1:]
                faces[a, b] = (-1)**(i+j)*sign(triple)
        assert all(faces[a, b] == -faces[b, a] for a, b in faces)
        counts = Counter(len({0, 1, 2} - {a, b}) for a, b in combinations(order, 2))
        assert counts == {3: 1, 2: 6, 1: 3}
        for a, b in [(3, 4), (4, 3)]:
            # At the old endpoint, put the appended fibre last.
            for j in range(3):
                assert faces[a, j] == -(-1)**j * faces[a, b]


def changes():
    # Free m,a,b,d,e,t,u. All rows have sum m.
    m, a, b, d, e, t, u = (tuple(int(i == j) for j in range(7)) for i in range(7))
    c = sub(sub(m, a), b)
    rows = ((a, b, c), (d, e, sub(sub(m, d), e)), (t, u, sub(sub(m, t), u)))
    for p in permutations(range(3)):
        for r in permutations(range(3)):
            for j in range(3):
                g = tuple(rows[i] for i in p)
                i = p.index(0)
                left = tuple((r[0], j, 0)[k] for k in p)
                right = tuple((r[1], j, 0)[k] for k in p)
                x, y = switch(g, left), switch(g, right)
                sigma = sub(sub(m, rows[1][j]), t)
                assert x[i][r[0]] == y[i][r[1]] == sigma
                assert sigma[-2] == -1 and x[i][r[2]][-2] == 0
                assert sub(rows[2][1], rows[2][2])[-2] == 1
                joined = switch(x, right)
                assert all(sorted(v) == sorted(w) for v, w in zip(joined, y, strict=True))
                assert sub(joined[i][r[1]], x[i][r[1]]) == sub(g[i][r[0]], g[i][r[1]])


def cost(n):
    # Count the two moves and the preliminary change to admissible paths.
    def moving(h):
        return h + 6*18*h

    first = moving(2*n)
    path = 2*(n + 20*first)
    total = first + path + moving((3+6*2)*path)
    c = 1+6*18
    assert total == (2*c + 2*(1+15*c)*(1+40*c))*n
    return total


def check():
    assert cost(0) == 0 and cost(2) == 2*cost(1)
    deletion()
    changes()


if __name__ == "__main__":
    check()
    print("ok pencil moving")
