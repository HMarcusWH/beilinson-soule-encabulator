"""Check the 22 corrections directly. Only witnesses.json and python-flint required."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, combinations
import json
from pathlib import Path
import flint as fl

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
R=fl.fmpq_mpoly_ctx.get(tuple('abcd'))
one=R.constant(1)
zero=R.constant(0)
bar=(1,0,2,3,5,4,7,6,9,8,11,10)

def sign(w):
    return (-1)**sum(j>i for k,i in enumerate(w) for j in w[:k])

def add(out,w,v):
    if len(set(w))==len(w):
        out[tuple(sorted(w))]+=sign(w)*v

def clean(C):
    return Counter({w:k for w,k in C.items() if k})

def read(entries,size):
    out=Counter()
    for w,k in entries:
        assert len(w)==size and sorted(set(w))==w and 0<=w[0] and w[-1]<12
        assert tuple(w) not in out and Fraction(k)
        add(out,tuple(w),Fraction(k))
    return out

def cone(i,C):
    out=Counter()
    for w,k in C.items():
        add(out,(i,)+w,k)
    return out

def boundary(C):
    out=Counter()
    for w,k in C.items():
        for j in range(len(w)):
            add(out,w[:j]+w[j+1:],(-1)**j*k)
    return clean(out)

def minus(C,*others):
    out=C.copy()
    for T in others:
        out.subtract(T)
    return clean(out)

def invert(C):
    out=Counter()
    for w,k in C.items():
        add(out,tuple(bar[i] for i in w),-k)
    return out

def twice(C):
    return Counter({w:2*k for w,k in C.items()})

def checker(name,equation):
    p,g=[fl.fmpq_mpoly(t,R) for t in (name,equation)]
    a,b,c,d=R.gens()
    assert p.degrees()[0]==1 and g.degrees()[0]==0
    factors=g.factor()[1]
    assert len(factors)==1 and factors[0][1]==1
    bottom=p.derivative(0)
    top=a*bottom-p
    points=[(one,zero),(zero,one),(one,one),(-one,one),(top,bottom),(bottom,top)]
    for v in (b,c,d):
        points.extend([(v,one),(one,v)])
    D=[[(x*t-y*z)%g for z,t in points] for x,y in points]
    assert all(D[i][j] for i,j in combinations(range(12),2))

    @lru_cache(None)
    def ratio(i,j,k,l):
        return (D[i][j]*D[k][l])%g,(D[i][k]*D[j][l])%g

    def coords(w):
        # Consecutive quadruples, with infinity fixed for affine comparisons.
        if len(w)==3:
            return (ratio(0,*w),)
        return ratio(*w[:4]),ratio(*w[1:])

    @lru_cache(None)
    def signed_matches(w,t):
        left=coords(w)
        return sum(sign(v) for v in permutations(t)
                   if all(not (a*k-b*h)%g for (a,b),(h,k) in zip(left,coords(v))))

    def vanishes(C):
        terms={w:v for w,v in C.items() if v and not (len(w)==3 and 0 in w)}
        return all(not sum(signed_matches(w,t)*k for t,k in terms.items()) for w in terms)

    return signed_matches,vanishes

def check(entry):
    _,vanishes=checker(entry['p'],entry['g'])
    t=read(entry['t'],3)
    u=read(entry['u'],6)
    assert t and all(w[0]>1 for w in t) and invert(t)==t
    assert 1<=len(u)<=4 and all(w[:2]==(0,1) for w in u)
    dt=boundary(t)
    C=minus(twice(t),cone(0,dt),cone(1,dt))
    assert not boundary(C) and invert(C)==C and vanishes(C)
    H=cone(0,cone(1,C))
    w=minus(H,twice(boundary(u)))
    assert not vanishes(H) and vanishes(w)
    assert boundary(w)==minus(cone(1,C),cone(0,C))

if __name__=='__main__':
    data=json.loads((here/'witnesses.json').read_text())
    assert len(data)==22 and len({(e['chart'],e['g'],e['column']) for e in data})==22
    for e in data:
        check(e)
    print('22 direct correction checks passed',flush=True)
    for j in range(3):
        e=deepcopy(data[0])
        if j==0:
            e['t'][0][1]*=-1
        elif j==1:
            e['u'][0][1]=str(-Fraction(e['u'][0][1]))
        else:
            e['u'].pop()
        try:
            check(e)
        except AssertionError:
            continue
        raise AssertionError('damaged witness accepted')
    print('3 damaged witnesses rejected')
