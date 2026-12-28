"""Check the signed prefix identity with a short apex in EXTERIOR-EXCHANGE.md.

    python3 -IB roadmap/short_apex.py

Retain the original slots, their prefix lengths, and the slot deleted
or projected. The test precedes any identification of geometric rows.
"""
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def prefixes(total, slots):
    if slots == 1:
        yield (total,)
        return
    for first in range(total+1):
        for rest in prefixes(total-first, slots-1):
            yield (first,)+rest


def check(m, s, short=1):
    a = s-m
    assert a > 0 and 1 <= short <= m+1
    lhs, rhs = Counter(), Counter()
    # Ordinary deletion leaves no projected column at the omitted slot.
    # A positive prefix includes the projected column in its length.
    terms = [v for v in prefixes(a, m+1) if max(v[:short]) < a]
    for v in terms:
        for i in range(m+1):
            lhs[v, i] += (-1)**i

    # Project one next column. Each short slot loses exactly one term,
    # with its own sign and every other prefix zero.
    projected = list(prefixes(a-1, m+1))
    for v in projected:
        for i in range(m+1):
            u = v[:i]+(v[i]+1,)+v[i+1:]
            rhs[u, i] += (-1)**i
    for i in range(short):
        rhs[(0,)*i+(a,)+(0,)*(m-i), i] -= (-1)**i

    # Delete a slot of prefix zero. The surviving short slots must
    # allow a next column, in their inherited order.
    size = Counter()
    for u in prefixes(a, m):
        for i in range(m+1):
            remaining = short-int(i < short)
            if all(p < a for p in u[:remaining]):
                rhs[u[:i]+(0,)+u[i:], i] += (-1)**i
                size[i] += 1

    assert dict(lhs) == {k: v for k, v in rhs.items() if v}
    assert len(lhs) == (m+1)*len(terms)
    assert len(set(size[i] for i in range(short))) == 1
    assert len(set(size[i] for i in range(short, m+1))) <= 1
    return len(terms), len(projected), size[0], size[short], len(lhs)


if __name__ == "__main__":
    for sizes in [(5, 6), (5, 10), (6, 12), (7, 14)]:
        print(sizes, check(*sizes))
    for k in range(2, 7):
        print("rank ten, short slots", k, check(5, 10, k))
