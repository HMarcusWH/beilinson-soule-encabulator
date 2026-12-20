"""Recheck the sparse witnesses with all permutations and no modular filtering."""
from alltri import families,here
from fractions import Fraction
from itertools import permutations
from collections import Counter
import json,gzip

def parity(w):return (-1)**sum(a>b for i,a in enumerate(w) for b in w[i+1:])
def add(C,w,q):
    if len(set(w))==len(w):
        C[tuple(sorted(w))]+=q*parity(w)
def boundary(C):
    H=Counter()
    for w,q in C.items():
        for i in range(len(w)):
            add(H,w[:i]+w[i+1:],(-1)**i*q)
    return H
def read(data,n,m):
    C=Counter()
    for w,q in data:
        assert len(w)==n and len(set(w))==n and min(w)>=0 and max(w)<m
        add(C,tuple(w),Fraction(q))
    return C
def verify(P,g,t,u):
    c=read(t,3,len(P))
    U=read(u,6,len(P))
    assert not any(boundary(c).values())
    opp=c.copy()
    for v,b in c.items():add(opp,tuple(j if j in (2,3) else j^1 for j in v),b)
    assert not any(opp.values())
    w=Counter()
    for v,b in c.items():add(w,(0,1)+v,b)
    for v,b in boundary(U).items():w[v]-=b
    D=[[(a*v-b*u)%g for u,v in P] for a,b in P]
    def cross(a,b,c,d):
        return (D[a][b]*D[c][d])%g,(D[a][c]*D[b][d])%g
    def coords(v):
        if len(v)==3:return [cross(0,*v)]
        return [cross(*v[:4]),cross(*v[1:])]
    for chain in [c,w]:
        T={a:b for a,b in chain.items() if b and (len(a)!=3 or 0 not in a)}
        # For each ordered representative compute the signed total that matches it.
        left={v:coords(v) for v in T}
        matches=Counter()
        for v,b in T.items():
            for p in permutations(v):
                Y=coords(p)
                for a,X in left.items():
                    if all(not (d*h-e*k)%g for (d,e),(k,h) in zip(X,Y,strict=True)):
                        matches[a]+=parity(p)*b
        assert not any(matches.values())
    return True

if __name__=='__main__':
    data=json.load(gzip.open(here/'triangles.json.gz'))[1]
    passed=0
    for (name,L,g),rec in zip(families(),data,strict=True):
        assert name==rec[0]
        for j,t,u in rec[-1]:passed+=verify(L,g,t,u)
        try:verify(L,g,t,u[:-1])
        except AssertionError:pass
        else:raise AssertionError('missing six-word accepted')
        print(name,passed,'cumulative checks',flush=True)
    assert passed==15
