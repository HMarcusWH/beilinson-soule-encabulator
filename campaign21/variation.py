"""Integral checks on the two elliptic parameters and the order-three specialization."""
from six import family, words, parity
from seven import add

# Elements of Z r + Z s + (Z/3) h, or (Z/3) B + (Z/3) h at the test point.
O = (0, 0, 0)
R = (1, 0, 0)
S = (0, 1, 0)
H = (0, 0, 1)
MASKS = (60, 58, 57, 39, 23, 15, 9, 18, 36)
WEIGHTS = (-1, -1, -1, 1, 1, 1)


def model(special=False):
    def reduce(p):
        x, y, h = p
        return (x % 3 if special else x, y, h % 3)

    def scale(n, p):
        return reduce(tuple(n * k for k in p))

    def diagram(r, s):
        # At the test point B=r of order three and d=0.
        b = scale(4, r)
        c = scale(2, add(r, s))
        d = reduce(add(s, scale(3, r)))
        t = [reduce(add(d, b))] * 3 + [d] * 3
        labels = [reduce(add(z, scale(i, H))) for z in [O, b, c] for i in range(3)]
        labels = labels[:6] + labels[7:] + [labels[6]]
        assert len(set(labels)) == 9
        basis = t + labels[1:]
        for row in family():
            val = O
            for n, z in zip(row, basis):
                val = add(val, scale(n, z))
            assert reduce(val) == O
        return [([labels[j] for j in w], u) for w, u in zip(words(MASKS), t)]

    def check(source, target, eps, shift, sign, indices):
        def act(z, n):
            return reduce(add(scale(eps, z), scale(n, shift)))
        for i in indices:
            w, t = source[i]
            z = [act(a, 2) for a in w]
            u = act(t, 5)
            j, = [j for j, (row, v) in enumerate(target) if v == u and set(z) == set(row)]
            p = [target[j][0].index(a) for a in z]
            assert parity(p) * WEIGHTS[i] == sign * WEIGHTS[j]

    if special:
        base = diagram(R, O)
        check(base, base, 1, scale(2, R), -1, range(3, 6))
    else:
        source = diagram(R, S)
        check(source, diagram(scale(-1, R), S), 1, scale(-2, R), 1, range(6))
        check(source, diagram(scale(-1, R), scale(-1, S)), -1, O, -1, range(6))


if __name__ == '__main__':
    model()
    model(True)
    print('two signed symmetries and three order-three matches verified')
