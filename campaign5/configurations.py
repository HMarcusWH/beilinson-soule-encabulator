"""Oriented projective configurations over Q, Q(x,y), and two elliptic fields."""
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd

from sympy import ZZ, zeros
from sympy.polys.rings import ring

if not __debug__:
    raise RuntimeError('Replay needs Python assertions enabled')

R, y, x = ring('y,x', ZZ, order='lex')
one = R.one


def cases():
    yield 'rational', [None, 0, 1, -8, -5, -2, 3], None
    yield 'extended', [None, 0, 1, -8, -5, -2, 3, -1], None
    for a in (0, 1):
        p = x**3 - x - a*y
        E = y*y - p
        h=x*(x-1)
        marked=[0,1,x,y,x-1,x+1,h]
        # Multiply all finite E32 labels by h to clear y/h.
        locked=[None]+([t*h for t in marked]+[y] if a==0 else marked+[y+1])
        for tag, labels in [
            ('incidence',locked),
            ('square', [None, 0, 1, x, y, p, x*y]),
            ('shift', [None, 0, 1, x, y, p, y+1]),
            ('opposite', [None, 0, 1, x, y, p, -y]),
        ]:
            for field, eq in [('free', None), ('E32' if a == 0 else 'E37', E)]:
                yield f'{field}-{a}-{tag}', labels, eq


@lru_cache(None)
def words(n, k):
    return tuple(combinations(range(n), k))


@lru_cache(None)
def boundary(n, k):
    cols = words(n, k)
    ids = {w:i for i,w in enumerate(words(n, k-1))}
    D = zeros(len(ids),len(cols))
    for j,w in enumerate(cols):
        for i in range(k):
            D[ids[w[:i]+w[i+1:]],j] = (-1)**i
    return D


def cone(n, k, v, apex=0):
    """Exterior multiplication, including zero on repeated labels."""
    ids = {w:i for i,w in enumerate(words(n, k+1))}
    ans = zeros(len(ids),1)
    for w,c in zip(words(n,k), v):
        if c and apex not in w:
            ans[ids[tuple(sorted(w+(apex,)))]] += (-1)**sum(t<apex for t in w)*c
    return ans


def parity(p):
    return (-1)**sum(u>v for i,u in enumerate(p) for v in p[i+1:])


class Charts:
    """Group oriented orbits by all normalizations. No evaluation at sample points."""
    def __init__(self, pts, eq):
        n = len(pts)
        pts = [(one,R.zero) if p is None else (R(p),one) for p in pts]
        self.n = n
        self.eq = eq
        self.det = {(i,j):self.red(a*d-b*c) for i,(a,b) in enumerate(pts)
                    for j,(c,d) in enumerate(pts) if i!=j}
        assert all(self.det.values()), "coincident labels"
        self.pool = {}
        self.ids = {}
        self.normal = {}

    def red(self,f):
        return f if self.eq is None else f.rem(self.eq)

    def ratio(self,i,j,k,l):
        key = (i,j,k,l)
        if key in self.normal:
            return self.normal[key]
        d = self.det
        a = self.red(d[l,j]*d[k,i])
        b = self.red(d[l,i]*d[k,j])
        assert a and b and a != b
        # Bucket by leading terms only in a polynomial ring. On a curve use
        # the norm denominator to rationalize in the basis (1,y) first.
        if self.eq is not None:
            conj = b.compose(y, -y - self.eq.get((1,0),0))
            a,b = self.red(a*conj), self.red(b*conj)
            assert b.degree(y)==0
        g = gcd(a.LC,b.LC)*(1 if b.LC>0 else -1)
        bucket = (tuple(u-v for u,v in zip(a.LM,b.LM)),a.LC//g,b.LC//g)
        values = self.pool.setdefault(bucket, [])
        for c,h,index in values:
            if a*h==b*c:
                break
        else:
            index = len(self.ids)
            values.append((a,b,index))
            self.ids[index]=(a,b)
        self.normal[key]=index
        return index

    def quotient(self,k):
        """Q identifies projectively equivalent subsets with permutation sign.
        J is a basis for its kernel, including every odd-stabilizer column."""
        ws = words(self.n,k)
        choices = [(p,parity(p)) for p in permutations(range(k))]
        classes = {}
        for j,w in enumerate(ws):
            best,sign = None,0
            for p,s in choices:
                a,b,c,*rest = (w[t] for t in p)
                chart = tuple(self.ratio(a,b,c,t) for t in rest)
                if best is None or chart < best:
                    best,sign = chart,s
                elif chart==best and sign!=s:
                    sign=0
            classes.setdefault(best,[]).append((j,sign))
        cols,rows=[],[]
        for group in classes.values():
            i,si=group[0]
            if not si:
                assert all(s==0 for _,s in group)
                cols.extend({j:1} for j,_ in group)
            else:
                assert all(s!=0 for _,s in group)
                rows.append({j:si*s for j,s in group})
                for j,s in group[1:]:
                    cols.append({j:1,i:-si*s})
        Q=zeros(len(rows),len(ws))
        J=zeros(len(ws),len(cols))
        for i,row in enumerate(rows):
            for j,c in row.items():
                Q[i,j]=c
        for j,col in enumerate(cols):
            for i,c in col.items():
                J[i,j]=c
        assert (Q*J).is_zero_matrix and Q.rows+J.cols==len(ws)
        return Q,J


def build(pts, eq):
    n=len(pts)
    charts=Charts(pts, eq)
    Q4,J4=charts.quotient(4)
    Q5,J5=charts.quotient(5)
    A=boundary(n,4)*J4
    B=boundary(n,5)*J5
    assert (Q4*B).is_zero_matrix and (boundary(n,4)*B).is_zero_matrix
    return Q4,J4,Q5,J5,A,B


if __name__=='__main__':
    for name,pts,eq in cases():
        q,j,r,k,a,b=build(pts,eq)
        print(name,j.cols,k.cols,a.rank(),b.rank(),j.cols-a.rank()-b.rank(),flush=True)
