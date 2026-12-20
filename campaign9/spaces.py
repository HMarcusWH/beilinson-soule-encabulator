"""Find the residual projected directions after lifts and smaller supports."""
from census import *
import images
from atlas import pairs

M=fl.fmpz_mat

class Curve(images.Chart):
    def __init__(self,C,g):
        self.r=2
        self.n=4+2*len(C)
        self.g=fl.fmpq_mpoly(g,R)
        L=points(C)
        self.D=[[(a*t-b*s)%self.g for s,t in L] for a,b in L]
        assert all(self.D[j][k] for j,k in combinations(range(self.n),2))
        self.select(L)
        self.cross=lru_cache(None)(self._cross)

    def select(self,L):
        g=self.g
        j=1
        for p in images.primes():
            for seed in range(2,12):
                v=[seed,1]
                for t in images.roots(g,j,v,p):
                    v[j]=t
                    assert not images.ev(g,v,p)
                    u=[(images.ev(a,v,p),images.ev(b,v,p)) for a,b in L]
                    d=[[(a*k-b*h)%p for h,k in u] for a,b in u]
                    if all(d[i][h] for i,h in combinations(range(len(L)),2)):
                        self.sample=p,d,[[pow(a,-1,p) if a else 0 for a in row] for row in d]
                        return
        raise ValueError(str(g))

def edges(L):
    return [(tuple(a),tuple(b),s) for a,b,s in L]

def basis(V):
    A,d,n=V.transpose().rref()
    return M(A.tolist()[:n]).transpose() if n else M(V.nrows(),0)

def split(base,extra,h,k):
    total=base+extra
    cols=K.columns(4,total)
    A=K.matrix(4,total,cols)
    V=K.kernel(A)
    assert V.ncols()==h+k-4 and (A*V).is_zero()
    G=K.kernel(K.matrix(4,base,cols))
    assert G.ncols()==h-4
    L=G.transpose().tolist()
    vv=V.tolist()
    for j in range(4):
        rows=[v for w,v in zip(cols,vv) if j in pairs(w) and any(v)]
        if not rows:
            return cols,A,V,V
        L.extend((V*K.kernel(M(rows))).transpose().tolist())
    W=basis(M(L).transpose()) if L else M(len(cols),0)
    assert (A*W).is_zero()
    return cols,A,V,W

def projected(cols,field,V):
    kept=[j for j,row in enumerate(V.tolist()) if any(row)]
    slim=[cols[j] for j in kept]
    Q,n=field.quotient(sorted((0,1)+t for w in slim for t,s in K.column(w)))
    Z=M(n,len(cols))
    for j in kept:
        for t,h in K.column(cols[j]):
            i,s=Q[(0,1)+t]
            if s:
                Z[i,j]+=s*h
    return Z

def solve_chart(record):
    i,c,h,b,counts,extra=record
    C=decode(c)
    base=edges(b)
    stats=Counter()
    residual=[]
    for j,(g,es,k) in enumerate(extra):
        cols,A,V,U=split(base,edges(es),h,k)
        if V.ncols()==U.ncols():
            stats['span']+=1
            continue
        field=Curve(C,g)
        Z=projected(cols,field,V)
        n,m=(Z*V).rank(),(Z*U).rank()
        if n==m:
            stats['projection']+=1
        else:
            assert n>m
            stats['residual']+=1
            stats['directions']+=n-m
            residual.append([j,U.ncols(),n,m])
    return [i,dict(stats),residual]

def run(data):
    import os
    from multiprocessing import get_context
    # The input edge lists already include all generic comparisons.
    K.base={}
    results=[]
    stats=Counter()
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for record in pool.imap_unordered(solve_chart,sorted(data,key=lambda d:-len(d[-1]))):
            results.append(record)
            stats.update(record[1])
            print(len(results),record[0],record[1],stats,flush=True)
    return json.dumps(sorted(results),default=int,sort_keys=True,separators=(',',':'))+'\n'

if __name__=='__main__':
    data=json.load(gzip.open(here/'curves.json.gz'))[1]
    result=run(data)
    path=here/'spaces.json'
    if sys.argv[1:]==['--generate']:
        path.write_text(result)
    else:
        assert not sys.argv[1:] and path.read_text()==result
