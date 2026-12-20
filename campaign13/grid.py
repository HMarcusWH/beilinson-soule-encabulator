"""Finite two-endpoint descent. All distinct quadratic classes from labeled five-subsets."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations,permutations
from pathlib import Path
from collections import Counter
import gzip,sys,json
from sympy import Matrix
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'campaign6'))
from engine import Engine
if not __debug__:raise RuntimeError('Assertions required')
inf=None
def sign(p):return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
def det(x,y):
    if x is None:return 1
    if y is None:return -1
    return x-y
def ratio(a,b,c,d):return Q(det(a,c)*det(b,d),det(a,d)*det(b,c))
@lru_cache(None)
def norm(w):
    # For five points first send positions 0,3,4 to infinity,1,0.
    keys={}
    for p in permutations(range(len(w))):
        v=[w[i] for i in p]
        if len(v)==4:k=(ratio(*v),)
        else:
            a,b,c,d,e=v
            k=ratio(a,e,d,b),ratio(a,e,d,c)
        if k in keys and keys[k]!=sign(p):return None,0
        keys[k]=sign(p)
    k=min(keys)
    return k,keys[k]
def add(H,w,m):
    k,h=norm(w)
    if h:H[k]+=m*h
def faces(w):
    H=Counter()
    for i in range(len(w)):add(H,w[:i]+w[i+1:],(-1)**i)
    return {k:v for k,v in H.items() if v}
def residual(pair):
    s,r=pair
    q=r*(1-s)/(1-r)
    H=Counter()
    # -sp_0 of the residual = boundary of the normalized 5-word.
    for m,i,j in [(1,0,1),(1,s,q),(-1,r,1),(1,s,1),(-1,s,r),(-1,r,q),(1,0,q),(-1,0,r)]:
        assert i!=j
        if i and j:add(H,(inf,i,j,0),m)
    H={k:v for k,v in H.items() if v}
    assert H==faces((inf,s,r,1,0))
    return H
def grid(S):
    U=sorted({k for w in combinations(S,5) for k,h in [norm(w)] if h})
    C=[residual(k) for k in U]
    V=sorted(set().union(*C))
    D=Matrix([[col.get(i,0) for col in C] for i in V])
    B=[faces(w) for w in combinations(S,6)]
    A=Matrix([[col.get(i,0) for col in B] for i in U])
    assert (D*A).is_zero_matrix
    return U,D,A

def study(S,extra,native):
    U,D,A=grid(S)
    V,DD,B=grid(S+(extra,))
    assert set(U)<=set(V)
    # Kernel basis by independent pivot columns. Replay every lift in original coordinates.
    idx=list(D.rref()[1])
    other=[j for j in range(len(U)) if j not in idx]
    P=D[:,idx]
    assert len(idx)==P.rank()
    def solve(A,b):
        if not any(b):return Matrix.zeros(A.cols,1),None
        return native.solve(A,b)
    K=Matrix.zeros(len(U),len(other))
    for k,j in enumerate(other):
        z,_=solve(P,D[:,j])
        K[j,k]=1
        for i,v in zip(idx,z,strict=True):K[i,k]=-v
    assert (D*K).is_zero_matrix and K.rank()==len(other)==A.rank()+1
    assert DD.rank()+B.rank()==len(V)
    # Isolate a single circuit outside the old boundary image.
    E=Matrix.zeros(len(V),len(U))
    for i,v in enumerate(U):E[V.index(v),i]=1
    for j in range(K.cols):
        z=K[:,j]
        _,left=solve(A,z)
        if left is not None:break
    else:raise AssertionError('missing defect')
    assert (left.T*A).is_zero_matrix and left.dot(z)
    v=E*z
    assert (DD*v).is_zero_matrix
    u,_=solve(B,v)
    assert B*u==v
    six=list(combinations(S+(extra,),6))
    assert any(k and extra in w for k,w in zip(u,six))
    print(S,extra,'old',len(U),D.rank(),A.rank(),'new',len(V),DD.rank(),B.rank(),'terms',sum(map(bool,z)),sum(map(bool,u)),flush=True)
    return dict(points=list(S),extra=extra,old=[len(U),D.rank(),A.rank()],
        new=[len(V),DD.rank(),B.rank()],cycle=[[str(s),str(r),str(a)] for (s,r),a in zip(U,z) if a],
        dual=[[str(s),str(r),str(a)] for (s,r),a in zip(U,left) if a],
        filling=[[list(w),str(a)] for w,a in zip(six,u) if a])

if __name__=='__main__':
    make=sys.argv[1:]==['--generate']
    path=here/'grid.json.gz'
    native=Engine(None if make else json.load(gzip.open(path))[0])
    cases=[((inf,0,1,-1,3,5,-4),2),((inf,0,1,-1,2,3,6,16),-2),((inf,0,1,-1,2,-2,3,7,8),4)]
    results=[study(S,a,native) for S,a in cases]
    assert native.used==set(native.records)
    print('grid systems',len(native.records))
    data=[native.records,results]
    if make:path.write_bytes(gzip.compress(json.dumps(data,sort_keys=True,separators=(',',':')).encode(),mtime=0))
    else:assert json.load(gzip.open(path))==data
