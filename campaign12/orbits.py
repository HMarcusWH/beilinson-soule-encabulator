"""Finite projective orbit constructions on explicit curves."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'campaign9'))
from spaces import Curve, x, y, one,zero,fl,lru_cache,combinations,permutations
from examples import h, d, combine, wedge, sign
from charts import equations
from collections import Counter
import json
if not __debug__:raise RuntimeError('Assertions required')
def agree(v,w,g):return not (v[0]*w[1]-v[1]*w[0])%g

def run(n,mode,B):
    g=x*x-y**3+y
    v=(x,one)
    if mode.startswith("fold"):
        g=(1-x)*(y**4-x*y*y)+x
        v=(x,y)
        assert B==y and n==3
    assert len(g.factor()[1])==1 and g.factor()[1][0][1]==1
    def same(v,w):return agree(v,w,g)
    k={3:1,4:2,6:3}[n]
    def M(v):
        a,b=v
        return (k*b,(k*B*b-B*B*a)%g)
    def orbit(v):
        L=[]
        for i in range(n):
            assert not any(same(v,w) for w in L)
            L.append(v)
            v=M(v)
        assert same(v,L[0])
        return L
    base=[(one,zero),(zero,one),(one,one),(-one,one)]
    A=orbit(v)
    C=orbit(base[0])
    assert same(C[1],base[1])
    if mode.startswith("fold"):
        D=orbit(v[::-1])
        assert same(D[1],A[1][::-1]) and not same(D[2],A[2][::-1])
        seed=[A[0],A[1],A[2],D[0]] if mode=="fold" else [A[0],A[1],D[0],D[1]]
    elif mode=='anchor':seed=[C[0],A[0],A[1],A[2]]
    elif mode=='inverse':seed=[(one,x),A[0],A[1],A[2]]
    elif mode=='two':
        D=orbit((y,one))
        seed=[A[0],D[0],A[1],D[1]]
    elif mode=='link':
        D=orbit((2*x,one))
        seed=[A[0],D[0],A[1],D[1]]
    else:raise ValueError(mode)
    L=base[:]
    def label(v):
        for j,w in enumerate(L):
            if same(v,w):return j
        L.extend([v,v[::-1]])
        assert not same(*L[-2:])
        return len(L)-2
    H=Counter()
    for w in zip(*map(orbit,seed)):wedge(H,tuple(map(label,w)),1)
    H=combine((1,H))
    t=d(H)
    inv=Counter()
    for w,v in t.items():wedge(inv,tuple(i if i in (2,3) else i^1 for i in w),v)
    c=combine((1,t),(-1,inv))
    u=h(0,h(1,H))
    z=h(0,h(1,c))
    w=combine((1,z),(-2,d(u)))
    assert not d(c) and d(w)==combine((1,h(1,c)),(-1,h(0,c)))
    assert c and z
    # Compare exactly using the projective action. The modular sample only filters.
    F=Curve.__new__(Curve)
    F.g=g
    F.n=len(L)
    F.D=[[(a*v-b*u)%g for u,v in L] for a,b in L]
    assert all(F.D[i][j] for i,j in combinations(range(len(L)),2))
    F.select(L)
    F.cross=lru_cache(None)(F._cross)
    def projected(C):
        Q,_=F.quotient(sorted(C))
        out=Counter()
        for v,a in C.items():
            i,s=Q[v]
            out[i]+=a*s
        return sum(bool(k) for k in out.values())
    assert not projected(w)
    def affine(i,j,k):return F.D[k][i]*L[j][1],F.D[j][i]*L[k][1]
    for v in c:
        if 0 not in v:
            a=affine(*v)
            assert not sum(c[q]*sign(p) for q in c if 0 not in q for p in permutations(q) if same(a,affine(*p)))
    J=sorted({(j-4)//2 for v in z for j in v if j>=4})
    base=[L[4+2*i] for i in J]
    # Embed the 248 four-variable binomials on every four-subset.
    rows=set()
    for ids in combinations(range(len(J)),4):
        for m,q in equations_cached:
            U,V=one*q.denominator,one*q.numerator
            row=[0]*len(J)
            for i,j in zip(ids,m):
                a,b=base[i]
                if j<0:a,b=b,a
                U=(U*a**abs(j))%g
                V=(V*b**abs(j))%g
                row[i]=j
            if U==V:rows.add(tuple(row))
    return [n,mode,str(B),len(J),len(rows),fl.fmpz_mat(sorted(rows)).rank() if rows else 0,len(c),len(u),projected(z)]

equations_cached=equations()
def examples():
    yield 3,"fold",y
    yield 3,"fold-two",y
    for n,mode in [(3,'anchor'),(3,'inverse'),(3,'link'),(4,'anchor'),(6,'anchor'),(3,'two')]:
        for B in [y+3,one]:
            yield n,mode,B
if __name__=='__main__':
    out=[]
    for args in examples():
        r=run(*args)
        print(r,flush=True)
        out.append(r)
    path=here/'orbits.json'
    if sys.argv[1:]==['--generate']:path.write_text(json.dumps(out,indent=1)+'\n')
    else:assert json.loads(path.read_text())==out
