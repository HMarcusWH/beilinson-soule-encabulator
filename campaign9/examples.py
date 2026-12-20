"""Direct triangle checks for examples.json. Only python-flint required."""
from pathlib import Path
from collections import Counter
from itertools import permutations,combinations
from functools import lru_cache
import flint as fl
from copy import deepcopy
import json

if not __debug__:
    raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
R=fl.fmpq_mpoly_ctx.get(('x','y'))
x,y=R.gens()
one=R.constant(1)
zero=R.constant(0)

def sign(w):
    return (-1)**sum(i>j for a,i in enumerate(w) for j in w[a+1:])

def wedge(out,w,c):
    if len(set(w))==len(w):
        out[tuple(sorted(w))]+=c*sign(w)

def combine(*terms):
    out=Counter()
    for a,C in terms:
        for w,c in C.items():
            wedge(out,w,a*c)
    return Counter({w:c for w,c in out.items() if c})

def d(C):
    out=Counter()
    for w,c in C.items():
        for i in range(len(w)):
            wedge(out,w[:i]+w[i+1:],c*(-1)**i)
    return combine((1,out))

def h(i,C):
    out=Counter()
    for w,c in C.items():
        wedge(out,(i,)+w,c)
    return combine((1,out))

def read(entries,length,low,high):
    result=Counter()
    for w,c in entries:
        assert len(w)==length and sorted(set(w))==w and low<=w[0]<=w[-1]<high
        assert c and tuple(w) not in result
        result[tuple(w)]=c
    return result

def field(e):
    g=fl.fmpq_mpoly(e['g'],R)
    fac=g.factor()[1]
    assert len(fac)==1 and fac[0][1]==1 and min(g.degrees())>0
    P=[(one,zero),(zero,one),(one,one),(-one,one)]
    for k,i,j in e['points']+e['aux']:
        a=R.constant(fl.fmpq(k))*x**max(0,i)*y**max(0,j)
        b=x**max(0,-i)*y**max(0,-j)
        P.extend([(a,b),(b,a)])
    D=[[(u*s-v*r)%g for r,s in P] for u,v in P]
    assert all(D[i][j] for i,j in combinations(range(len(P)),2))
    return g,D

def check(e,accelerator=None):
    g,D=field(e)
    t=read(e['t'],3,2,12)
    u=read(e['u'],6,0,len(D))
    @lru_cache(None)
    def ratio(a,b,c,d):
        return (D[a][b]*D[c][d])%g,(D[a][c]*D[b][d])%g
    def coords(w):
        if len(w)==3:
            return [ratio(0,*w)]
        return [ratio(*w[:4]),ratio(*w[1:])]
    def zero_class(C):
        rows=[w for w in C if len(w)!=3 or 0 not in w]
        values=[(coords(v),sign(v)*C[w]) for w in rows for v in permutations(w)]
        for w in rows:
            left=coords(w)
            if sum(c for right,c in values if all(not (a*k-b*h)%g
                      for (a,b),(h,k) in zip(left,right))):
                return False
        return True
    if accelerator is not None:
        zero_class=accelerator(e,coords,g)
    c=combine((2,t),(-1,h(0,d(t))),(-1,h(1,d(t))))
    inv=Counter()
    for w,b in c.items():
        wedge(inv,tuple(i if i in (2,3) else i^1 for i in w),-b)
    assert c==inv and not d(c) and zero_class(c)
    z=h(0,h(1,c))
    w=combine((1,z),(-2,d(u)))
    assert not zero_class(z) and zero_class(w)
    assert d(w)==combine((1,h(1,c)),(-1,h(0,c)))

if __name__=='__main__':
    data=json.loads((here/'examples.json').read_text())
    for e in data:
        check(e)
        print('checked',e['chart'],e['curve'],flush=True)
    for i in range(3):
        e=deepcopy(data[0])
        if i==0:
            e['t'][0][1]*=-1
        elif i==1:
            e['u'].pop()
        else:
            e['aux'][0][0]='3'
        try:
            check(e)
        except AssertionError:
            continue
        raise AssertionError('damaged certificate accepted')
    print('3 corruptions rejected')
