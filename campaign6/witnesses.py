"""Audit sparse rational witnesses from scratch, including four negative controls."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import json


def add(*terms):
    out=defaultdict(Q)
    for sign,table in terms:
        for t,x in table.items():
            out[t]+=sign*x
    return {t:x for t,x in out.items() if x}


def orientation(w):
    return (-1)**sum(a>b for i,a in enumerate(w) for b in w[i+1:])


def delta(c):
    terms=[]
    for t,x in c.items():
        terms.extend(((-1)**i,{t[:i]+t[i+1:]:x}) for i in range(len(t)))
    return add(*terms)


def prepend(a,c):
    return {tuple(sorted((a,)+t)):orientation((a,)+t)*x for t,x in c.items() if a not in t}


def decode(n,k,raw):
    ans={}
    for w,c in raw.items():
        t=tuple(map(int,w))
        assert len(t)==k and t==tuple(sorted(set(t))) and max(t)<n
        ans[t]=Q(c)
    return ans


@lru_cache(None)
def orbits(pts,k):
    def gap(i,j):
        if i==0:
            return Q(1)
        if j==0:
            return Q(-1)
        return pts[i]-pts[j]
    table={}
    for u in combinations(range(len(pts)),k):
        if k==3 and 0 in u:
            continue
        keys=[]
        for t in permutations(u):
            a,b,c=t[:3]
            if k==3:
                shape=gap(c,b)/gap(a,b)
            else:
                shape=tuple(gap(j,a)*gap(c,b)/(gap(j,b)*gap(c,a)) for j in t[3:])
            keys.append((shape,orientation(t)))
        label=min(x for x,s in keys)
        signs={s for x,s in keys if x==label}
        table[u]=(label,0 if len(signs)==2 else signs.pop())
    return table


def vanishes(pts,k,v):
    tab=orbits(pts,k)
    acc=defaultdict(Q)
    for w,c in v.items():
        if k==3 and 0 in w:
            continue
        label,s=tab[w]
        acc[label]+=s*c
    return not any(acc.values())


def verify(pts,step,item):
    n=len(pts)
    c=decode(n,3,item['c'])
    assert c and not delta(c) and vanishes(pts,3,c)
    rho=[1,0]+[pts.index(1/x) for x in pts[2:]]
    for t,x in c.items():
        u=tuple(rho[i] for i in t)
        assert c.get(tuple(sorted(u)),0)==-orientation(u)*x
    if step['extra'] is not None:
        pts=pts+(Q(step['extra']),)
    n=len(pts)
    z=decode(n,5,item['z'])
    b=add((1,prepend(1,c)),(-1,prepend(0,c)))
    assert z==prepend(0,prepend(1,c)) and delta(z)==b and b
    assert not vanishes(pts,5,z)
    if 'dual' in item:
        ell=decode(n,5,item['dual'])
        # The functional has to descend to the quotient even on inputs
        # on which the sparse record is zero.
        value={}
        for w,(key,s) in orbits(pts,5).items():
            d=ell.get(w,0)
            if s:
                assert value.setdefault(key,d*s)==d*s
            else:
                assert not d
        assert sum(ell.get(w,0)*x for w,x in z.items())
        for t in combinations(range(n),6):
            assert not sum((-1)**i*ell.get(t[:i]+t[i+1:],0) for i in range(6))
    else:
        w=decode(n,5,item['w'])
        u=decode(n,6,item['u'])
        assert delta(w)==b and vanishes(pts,5,w)
        assert add((1,delta(u)),(1,w))==z


def main():
    data=json.loads(Path(__file__).with_name('examples.json').read_text())
    seen=[]
    for case in data['cases']:
        pts=tuple(None if t=='inf' else Q(t) for t in case['points'])
        for step in case['steps']:
            for item in step['witnesses']:
                verify(pts,step,item)
                seen.append((pts,step,item))
    assert len(seen)==5
    for i,k in ((0,'c'),(1,'dual'),(2,'w'),(4,'u')):
        pts,step,item=seen[i]
        bad=deepcopy(item)
        bad[k].pop(next(iter(bad[k])))
        try:
            verify(pts,step,bad)
        except AssertionError:
            continue
        raise RuntimeError('Accepted tampered '+k)
    print('Five witnesses verified. Four damaged records rejected.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
