"""Cross-check nullity gains from the unreduced closed anti-invariant space."""
from itertools import combinations
from functools import lru_cache
import flint as fl
from audit_atlas import parity
import kernels as K

def generator(t,idx):
    # Finite part of (1 - inversion) d [infinity, t].
    inv=(1,0,2,3)+tuple(j^1 for j in range(4,20))
    w=(0,)+t
    row=[0]*len(idx)
    for i in range(4):
        u=w[:i]+w[i+1:]
        v=tuple(inv[k] for k in u)
        if 0 not in u:
            row[idx[u]]+=(-1)**i
        if 0 not in v:
            row[idx[tuple(sorted(v))]]-=(-1)**i*parity(v)
    return row

def reduction(rows):
    a,d,n=fl.fmpz_mat(rows).rref()
    assert d
    out=[]
    piv={}
    for i,w in enumerate(a.tolist()[:n]):
        j=next(j for j,x in enumerate(w) if x)
        assert w[j]==d
        piv[j]={h:-int(v) for h,v in enumerate(w) if h!=j and v}
    for i in range(len(rows[0])):
        out.append(piv.get(i,{i:int(d)}))
    return n,out

def relation(e,idx):
    u,v,s=e
    w=[0]*len(idx)
    w[idx[u]]+=1
    w[idx[v]]-=s
    return w

@lru_cache(None)
def prepare(r):
    idx={w:i for i,w in enumerate(combinations(range(1,2*r+4),3))}
    rows=[relation(e,idx) for e in K.generic(r)]
    a,F=reduction(rows)
    rows.extend(generator(t,idx) for t in idx)
    b,G=reduction(rows)
    # The number of anti-invariant orbits of triples after dropping anchors.
    m=2*r+2
    assert b-a==(m*(m-1)*(m-2)//6+2*r)//2-r
    return idx,F,G

def minus(i,j,s):
    out=i.copy()
    for k,t in j.items():
        out[k]=out.get(k,0)-s*t
    return {k:x for k,x in out.items() if x}

@lru_cache(maxsize=60000)
def project(r,u,v,s):
    idx,F,G=prepare(r)
    i,j=idx[u],idx[v]
    return minus(F[i],F[j],s),minus(G[i],G[j],s)

def rank(L):
    cols=sorted(set().union(*L))
    if not cols:
        return 0
    return fl.fmpz_mat([[v.get(i,0) for i in cols] for v in L]).rank()

@lru_cache(maxsize=30000)
def gain(r,edges):
    if not edges:
        return 0
    A,B=zip(*(project(r,*e) for e in edges))
    return rank(A)-rank(B)

def check():
    for r in range(1,9):
        prepare(r)
        print('raw quotient',r,'verified',flush=True)

if __name__=='__main__':
    K.init()
    check()
