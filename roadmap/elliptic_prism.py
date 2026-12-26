"""Finite exact replay of PRISM-DESCENT §§2–4.

    .venv/bin/python -B roadmap/elliptic_prism.py

Use a formal graph with positions (4*x, tag, parity) and steps (4*grade, tag).
The auxiliary integer tag keeps equal grades distinct. No elliptic data are
created. Replay the signed graph filling and all six remaining heights.
"""
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")


def move(z, step):
    return z[0]+step[0], z[1]+step[1], 1-z[2]


def neg(step):
    return -step[0], -step[1]


def reflect(z):
    return -z[0], -z[1], 1-z[2]


def edge(chain, z, step, sign):
    y = move(z, step)
    if z < y:
        chain[z, y] += sign
    else:
        chain[y, z] -= sign
    return y


def square(chain, z, a, c):
    for step in (a, c, neg(a), neg(c)):
        z = edge(chain, z, step, 1)


def check_heights(z, a, c, p, B, K):
    # B = 2*lambda. At each position take the even endpoint.
    corners = [z, move(z, a), move(z, c), move(move(z, a), c)]
    P = [p]
    for x, _, parity in corners:
        q = x + (B if parity else -B)
        assert abs(x) <= 24*K and q % 4 == 0
        P.append(p+q//4)
    assert sum(P) % 2 == 0
    M = sum(P)//2
    for i, j in combinations(range(5), 2):
        if i and i+j != 5:  # mixed signs, already in the graph boundary
            continue
        triple = [v for k, v in enumerate(P) if k not in (i, j)]
        m, n = M-P[i], M-P[j]
        s = sum(triple)
        assert s == m+n
        H = 30*(sum(v*v for v in triple)+m*m+n*n)-25*s*s+min(s%6, -s%6)**2
        assert 4*H < 30*B*B


def check_walk(p, B, z, walk):
    # A common upper bound for both |A| and |C| in the input.
    K = 9
    assert B >= 120*K
    start = z
    reflected = reflect(z)
    target = Counter()
    for a in walk:
        assert abs(a[0]) <= 4*K and abs(z[0]) <= 6*K
        edge(target, reflect(z), neg(a), 1)
        z = edge(target, z, a, 1)
    assert start == z

    # Seven steps to the reflected basepoint, with short intermediate x.
    first = 2*(p%2)
    positions = [start, move(z, (first, 101))]
    for j in range(2, 7):
        parity = (z[2]+j)%2
        x = (B+2*p*parity+2)%4-2
        positions.append((x, 101*j*j, parity))
    positions.append(reflected)
    assert all(abs(v[0]) <= 8*K for v in positions)

    squares = []
    for u, v in zip(positions, positions[1:]):
        step = v[0]-u[0], v[1]-u[1]
        assert move(u, step) == v
        for a in walk:
            squares.append((u, step, neg(a)))
            u = move(u, neg(a))

    # Commute each inverse back through the remaining suffix.
    for j, a in enumerate(walk):
        u = move(z, a)
        for c in walk[j+1:]:
            squares.append((u, c, neg(a)))
            u = move(u, c)

    # Move the whole filling one step, then correct its boundary.
    shift = first, 99999
    result = Counter()
    count = 0
    for u, a, c in squares:
        if c in (a, neg(a)):
            continue
        v = move(u, shift)
        square(result, v, a, c)
        check_heights(v, a, c, p, B, K)
        count += 1
    for a in walk:
        for u, c in ((z, a), (reflect(z), neg(a))):
            square(result, u, c, shift)
            check_heights(u, c, shift, p, B, K)
            count += 1
        z = move(z, a)
    assert result == target
    return count


def run():
    assert 30*4**2+5*7**2+9 == 734 < 20*7**2
    assert 30*480**2+734 == 6912734
    assert 5*60-2*13*6 == 2*72 and 120*6**2+9 < 72**2
    count = 0
    for p, parity, offset, sign in product(range(6), range(2), range(-3, 4), (-1, 1)):
        B = 1080+p%2
        z = ((B+2*p*parity)%4+4*offset, 3, parity)
        f = 2*(p%2)
        a, b = (sign*(4+f), 1), (-sign*(8+f), 4)
        walk = [a, b, neg(a), neg(b), a, neg(a), (f, 9), (4-f, 7),
                (f, -2), (-4-f, -14)]
        count += check_walk(p, B, z, walk)
    assert count == 21504
    print(f"{count} graph squares checked, {6*count} remaining switch heights")
    return count


if __name__ == "__main__":
    run()
