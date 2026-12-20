"""Enumerate pairs of multiplicative affine equations on four reciprocal pairs."""
from collections import Counter
from itertools import combinations
from fractions import Fraction
from pathlib import Path
import gzip,json,sys
import sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp

if not __debug__:
    raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.extend(str(here.parent/f'campaign{i}') for i in (8,6))
import flint as fl

def normalize(m,k):
    if next(h for h in m if h)<0:
        return tuple(-h for h in m),1/k
    return tuple(m),k

def equations():
    ctx=fl.fmpq_mpoly_ctx.get(tuple('abcdefgh'))
    _,E,_=json.load(gzip.open(here.parent/'campaign8'/'atlas.json.gz'))
    eq=set()
    for f in E:
        if f.count(' + ')+f.count(' - ')!=1:
            continue
        p=fl.fmpq_mpoly(f,ctx)
        (a,u),(b,v)=p.to_dict().items()
        d=sum(t>0 for t in p.degrees())
        for I in combinations(range(4),d):
            m=[0]*4
            for j,h in enumerate(I):
                m[h]=a[j]-b[j]
            eq.add(normalize(m,Fraction(str(-v/u))))
    return sorted(eq)

def act(e,i):
    (a,b,c,d),k=e
    w=[(b,a,c,d),(b,c,d,a),(-a,b,c,d),(a,b,c,d)][i]
    return normalize(w,-k if i==3 and sum(w)%2 else k)

def index(e,f):
    from math import gcd
    a,b=e[0],f[0]
    return gcd(*(a[i]*b[j]-b[i]*a[j] for i,j in combinations(range(4),2)))

def orbits():
    E=equations()
    perms=[[E.index(act(e,j)) for e in E] for j in range(4)]
    seen=set()
    for i,j in combinations(range(len(E)),2):
        if (i,j) in seen or not index(E[i],E[j]):
            continue
        todo=[(i,j)]
        n=len(seen)
        while todo:
            u,v=todo.pop()
            if (u,v) in seen:
                continue
            seen.add((u,v))
            for p in perms:
                todo.append(tuple(sorted((p[u],p[v]))))
        yield E[i],E[j],len(seen)-n

def reduce_basis(B):
    # LLL on the columns, preserving the integral kernel.
    return B.T.lll().T

def chart(e,f):
    M=sp.Matrix([e[0],f[0]])
    D,U,V=smith_normal_decomp(M,domain=sp.ZZ)
    assert U*M*V==D and abs(U.det())==abs(V.det())==1
    assert D[0,0]==1 and int(D[1,1])==index(e,f)==1
    A=V[:,:2]*U
    B=reduce_basis(V[:,2:])
    assert M*A==sp.eye(2) and M*B==sp.zeros(2) and abs(A.row_join(B).det())==1
    return [(e[1]**int(A[i,0])*f[1]**int(A[i,1]),int(B[i,0]),int(B[i,1])) for i in range(4)]

def distinct(L):
    S={(Fraction(1),0,0),(Fraction(-1),0,0)}
    for k,i,j in L:
        S.update([(k,i,j),(1/k,-i,-j)])
    return len(S)==10

if __name__=='__main__':
    data=list(orbits())
    print('equations',len(equations()),'pairs',sum(n for e,f,n in data))
    print(Counter(index(e,f) for e,f,n in data))
    C=[chart(e,f) for e,f,n in data if index(e,f)==1]
    print('distinct',sum(map(distinct,C)),Counter(max(abs(i)+abs(j) for c,i,j in l) for l in C if distinct(l)))
    for i,(e,f,n) in enumerate(data):
        if index(e,f)==1:
            print(i,e,f,chart(e,f))
