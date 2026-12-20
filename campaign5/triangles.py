"""Exact rational replay of the two-anchor reduction on the obstructed input."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations
import json
from pathlib import Path

here=Path(__file__).resolve().parent
inf=None


def order(u):
    return u is not None, u


def sign(t):
    return (-1)**sum(order(u)>order(v) for i,u in enumerate(t) for v in t[i+1:])


def chain(pairs):
    out=defaultdict(Q)
    for t,c in pairs:
        if len(set(t))==len(t):
            out[tuple(sorted(t,key=order))]+=sign(t)*c
    return {t:c for t,c in out.items() if c}


def mix(*terms):
    return chain((t,c*s) for s,v in terms for t,c in v.items())


def d(v):
    return chain((t[:i]+t[i+1:],(-1)**i*c) for t,c in v.items() for i in range(len(t)))


def h(a,v):
    return chain(((a,)+t,c) for t,c in v.items())


def inv(a):
    return Q(0) if a is inf else inf if not a else 1/a


def r(v):
    return chain((tuple(map(inv,t)),c) for t,c in v.items())


def shift(u,a):
    return u if u is inf else u-a


def affine_zero(v):
    # Signed average over every ordered choice of two finite anchors.
    # Normalize those anchors to 0 and 1 and retain all the other entries.
    image=chain((tuple(shift(ti,a)/(b-a) if ti is not inf else inf for ti in t),c)
                for t,c in v.items() for a,b in permutations([u for u in t if u is not inf],2))
    return not image


def emit(v):
    return {','.join('inf' if x is inf else str(x) for x in t):str(c) for t,c in v.items()}


def main():
    if not __debug__:
        raise RuntimeError("Replay needs Python assertions enabled")
    data=json.loads((here/'certificates.json').read_text())
    case=data['rational']
    inp,=[c for c in case['checks'] if 'dual' in c]
    pts=[inf if x=='inf' else Q(x) for x in case['points']]
    z=chain((tuple(pts[int(i)] for i in w),Q(c)) for w,c in inp['target'].items())
    b=d(z)
    assert b and not d(b)
    m=chain((tuple(shift(ti,a) for ti in t),c/4)
            for t,c in b.items() for a in t if a is not inf)
    e=mix((1,m),(-1,r(m)))
    A=mix((1,b),(-1,e))
    assert affine_zero(A) and not mix((1,r(e)),(1,e))
    c=mix((Q(1,2),d(e)))
    assert c and not d(c) and affine_zero(c) and not mix((1,r(c)),(1,c))
    a5=h(inf,A)
    e5=mix((Q(1,2),h(inf,e)),(Q(1,2),h(Q(0),e)))
    assert affine_zero(a5) and not mix((1,r(e5)),(1,e5))
    w=mix((1,a5),(1,e5))
    reduced=h(inf,h(Q(0),c))
    residual=mix((1,z),(-1,w),(-1,reduced))
    assert not d(residual)
    u=h(inf,residual)
    assert d(u)==residual and mix((1,d(u)),(1,w),(1,reduced))==z
    out={k:emit(v) for k,v in [('triangles',c),('two_anchor',reduced),
                                ('affine',a5),('anti',e5),('six_points',u)]}
    print('nonzero coefficients', {k:len(v) for k,v in out.items()})
    (here/'triangles.json').write_text(json.dumps(out,indent=1,sort_keys=True)+'\n')


if __name__=='__main__':
    main()
