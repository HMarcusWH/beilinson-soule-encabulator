"""Rescaling and orientation controls. Compare all presentations to one good lift."""
from collections import Counter
from fractions import Fraction as Q
from motion import at, compress, const, emit, groups, initial, mob, orbit, terms
import verify


def path(pair, scale):
    s, r = pair
    return (const(None), const(s), const(r), const(1), (Q(0), scale, Q(1), Q(0)))


def scaled(C, pair, scale, c):
    out = Counter()
    initial(out, pair, c)
    for w, h in out.items():
        emit(C, tuple(((a, scale * b, d, scale * t) for a, b, d, t in w)), h)
    return compress(C, path(pair, scale), -c)


def control(pair):
    v = tuple((at(p, 0) for p in path(pair, 1)))
    k, _ = orbit(v)
    total = 0
    for j, (p, sign) in enumerate(groups[5]):
        a, b, c, d, e = [v[i] for i in p]
        t = (mob(a, e, d, b), mob(a, e, d, c))
        scale = Q((-1) ** j * (j + 2), j + 3)
        C = Counter()
        key, h = scaled(C, t, scale, 1)
        key2, l = scaled(C, pair, Q(1), -sign)
        assert k == key == key2 and h + l == 0
        goal = [[str(t[0]), str(t[1]), '1', str(scale)], [str(pair[0]), str(pair[1]), str(-sign)]]
        assert len(C) <= 68
        total += verify.check(goal, terms(C))
    return total

if __name__ == '__main__':
    # The first choice gives a double point over 1. The second has a harmonic face.
    print('240 independent scale and ordering comparisons,', sum((control(w) for w in [(Q(3, 2), Q(2)), (Q(-1), Q(5))])), 'terms')
