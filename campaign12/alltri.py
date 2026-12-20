"""Full, unreduced triangle spaces. Solve all three conditions together, then compute the projected image."""
from orbits import *
from spaces import K
from engine import Engine
from sympy import Matrix
import gzip

def labels(reps):return [(one,zero),(zero,one),(one,one),(-one,one)]+[p for a in reps for p in (a,a[::-1])]
def matrix(L,g):
    assert len(g.factor()[1])==1 and g.factor()[1][0][1]==1
    F=Curve.__new__(Curve)
    F.g=g
    F.n=len(L)
    F.D=[[(a*v-b*u)%g for u,v in L] for a,b in L]
    assert all(F.D[i][j] for i,j in combinations(range(len(L)),2))
    F.select(L)
    F.cross=lru_cache(None)(F._cross)
    p,D,I=F.sample
    def key(w):
        i,j,k=w
        return D[k][i]*D[0][j]*I[j][i]*I[0][k]%p
    def ratio(w):
        i,j,k=w
        return F.D[k][i]*L[j][1],F.D[j][i]*L[k][1]
    dct={}
    n=0
    def affine(w):
        nonlocal n
        for v in permutations(w):
            for u,idx in dct.get(key(v),[]):
                if agree(ratio(u),ratio(v),g):return idx,sign(v)
        odd=any(sign(v)<0 and agree(ratio(w),ratio(v),g) for v in permutations(w))
        if not odd:n+=1
        dct.setdefault(key(w),[]).append((w,n if not odd else 0))
        return n if not odd else 0,1
    T=list(combinations(range(len(L)),3))
    rows={}
    def plus(k,j,v):
        if k not in rows:rows[k]=[0]*len(T)
        rows[k][j]+=v
    for j,w in enumerate(T):
        for i in range(3):plus(('edge',w[:i]+w[i+1:]),j,(-1)**i)
        inv=tuple(i if i in (2,3) else i^1 for i in w)
        plus(('inv',w),j,1)
        plus(('inv',tuple(sorted(inv))),j,sign(inv))
        if 0 not in w:
            i,h=affine(w)
            if i:plus(('aff',i),j,h)
    A=fl.fmpz_mat(list(rows.values()))
    X=K.kernel(A)
    assert (A*X).is_zero() and X.rank()==X.ncols()
    return F,T,X
def active(L,g):
    rows=[]
    for m,c in equations_cached:
        P,Q=one*c.denominator,one*c.numerator
        for i,j in enumerate(m):
            a,b=L[4+2*i]
            if j<0:a,b=b,a
            P=(P*a**abs(j))%g
            Q=(Q*b**abs(j))%g
        if P==Q:rows.append(m)
    return fl.fmpz_mat(rows).rank() if rows else 0

def project(F,T,X,six):
    rows=X.tolist()
    slots=[j for j,t in enumerate(T) if t[0]>1 and any(rows[j])]
    cols=[[(w[:i]+w[i+1:],(-1)**i) for i in range(6)] for w in six]
    words=sorted({w for col in cols for w,s in col}|{(0,1)+T[j] for j in slots})
    Q,n=F.quotient(words)
    Z=fl.fmpz_mat(n,len(T))
    for j in slots:
        a,b=Q[(0,1)+T[j]]
        if b:Z[a,j]=b
    A=fl.fmpz_mat(n,len(cols))
    for j,col in enumerate(cols):
        for w,s in col:
            a,b=Q[w]
            if b:A[a,j]+=b*s
    return Z*X,A

def fold():
    g=(1-x)*(y**4-x*y*y)+x
    def M(a,b):return b,(y*b-y*y*a)%g
    a=x,y
    b=M(*a)
    q=M(*b)
    r=M(*M(*a[::-1]))
    return labels([a,b,q,r]),g
def smaller(T,X,Z,n):
    # Larger subspace than requiring literal omission. Allow terms lost under the double cone.
    cols=[]
    rows=X.tolist()
    for i in range(n):
        U=fl.fmpz_mat([a for t,a in zip(T,rows) if t[0]>1 and any(j in t for j in (4+2*i,5+2*i))])
        cols.extend((Z*K.kernel(U)).transpose().tolist())
    return fl.fmpz_mat(cols).rank() if cols else 0
def families():
    yield 'fold',*fold()
    g=x*x+x*y*y-x-1
    for v in [2-x,x+2]:
        yield str(v),labels([(a,one) for a in [x,y,-x,v]]),g
    g=x*x-y**3+y
    b=y+3
    def M(a,r):return r,(b*r-b*b*a)%g
    a=x,one
    u=one,x
    yield 'five',labels([a,M(*a),M(*M(*a)),M(*u),M(*M(*u))]),g
def study(name,L,g,native):
    F,T,X=matrix(L,g)
    if len(L)==12:assert active(L,g)==(0 if name=='fold' else 1)
    W=[(0,1)+w for w in combinations(range(2,len(L)),4)]
    Z,D=project(F,T,X,W)
    prior=smaller(T,X,Z,(len(L)-4)//2)
    diff=fl.fmpz_mat([a+b for a,b in zip(D.tolist(),Z.tolist())]).rank()-D.rank()
    print(name,len(T),X.ncols(),Z.rank(),prior,D.rank(),diff,flush=True)
    if native is None:return
    assert diff==0
    Y=Matrix(Z.tolist())
    A=Matrix(D.tolist())
    piv=list(Y.rref()[1])
    assert len(piv)==Z.rank()
    solutions=[]
    for i in piv:
        v,_=native.solve(A,Y[:,i])
        assert A*v==Y[:,i]
        solutions.append([i,[[list(w),str(q)] for w,q in zip(T,X.transpose().tolist()[i]) if q],
                            [[list(w),str(q)] for w,q in zip(W,v) if q]])
    return [name,len(T),X.ncols(),Z.rank(),prior,D.rank(),solutions]
if __name__=='__main__':
    make=sys.argv[1:]==['--generate']
    path=here/'triangles.json.gz'
    native=Engine(None if make else json.load(gzip.open(path))[0])
    out=[study(*r,native) for r in families()]
    assert native.used==set(native.records)
    data=[native.records,out]
    print('triangle systems',len(native.records))
    if make:path.write_bytes(gzip.compress(json.dumps(data,sort_keys=True,separators=(',',':')).encode(),mtime=0))
    else:assert json.load(gzip.open(path))==data
