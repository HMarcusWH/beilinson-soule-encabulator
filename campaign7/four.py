"""Larger supports over a quadratic genus-one function field."""
from itertools import permutations, combinations
import flint as fl
from sympy import Matrix
from census import here
import sys,json
from census import x,y,one,zero,sign,words,points
from project import Field,project,kernel,roots,evalmod,primes,signed
from model import components,affine_slots,affine

from engine import Engine

M=fl.fmpz_mat
anchor=[w for w in words(12,5) if w[:2]==(0,1)]
inv=(1,0,2,3,5,4,7,6,9,8,11,10)
T,C,Z=components(inv)
A3=[w for i,w in affine_slots(12)]
B=words(12,3)
slots=[i for i,w in enumerate(B) if w[0]>1]
TC=M([[int(v) for v in T[i,:]] for i in slots])
signed.update({w:[(v,sign(v)) for v in permutations(w)] for w in anchor if w not in signed})
g=y*y+2*x*x*y+1

def specialize(L):
    for p in primes():
        for k in range(2,100):
            for h in roots(g,1,[k,0,0],p):
                vals=[(evalmod(a,[k,h,0],p),evalmod(b,[k,h,0],p)) for a,b in L]
                if all((a*t-b*s)%p for (a,b),(s,t) in combinations(vals,2)):
                    return p,vals
    raise ValueError('no point')

class Curve(Field):
    def __init__(self,a,b):
        self.g=g
        self.L=points[:8]+[(a,one),(one,a),(b,one),(one,b)]
        self.D=[[(u*s-v*r)%g for r,s in self.L] for u,v in self.L]
        assert all(self.D[i][j] for i,j in combinations(range(12),2))
        from functools import lru_cache
        self.cr=lru_cache(None)(self.cross)
    def sample(self):
        return specialize(self.L)
    def system(self):
        ratios=[]
        for w in A3:
            ratios.append([(self.cr(0,*p),sign(p)) for p in permutations(w)])
        edges=set()
        for i,v in enumerate(ratios):
            (a,b),s=v[0]
            for j in range(i,len(ratios)):
                for (u,h),t in ratios[j]:
                    if not (a*h-b*u)%g:
                        edges.add((i,j,t))
        return M([[int(x) for x in row] for row in (affine(12,edges)*C).tolist()])

def spread(A,engine):
    # A row with a single surviving entry forces the corresponding
    # coefficient to zero. Reinsert the zeros after the native solve.
    active=set(range(A.ncols()))
    sparse=[{i for i,v in enumerate(row) if v} for row in A.tolist()]
    while True:
        singles=[row&active for row in sparse if len(row&active)==1]
        if not singles:
            break
        active.difference_update(*singles)
    ids=sorted(active)
    G=Matrix([[int(row[i]) for i in ids] for row in A.tolist()])
    if G.rank():
        N=engine.kernel(G)
    else:
        N=Matrix.eye(len(ids))
    V=M(A.ncols(),N.cols)
    for i,k in enumerate(ids):
        for j in range(N.cols):
            assert N[i,j].is_Integer
            V[k,j]=int(N[i,j])
    assert (A*V).is_zero() and V.rank()==A.ncols()-A.rank()
    parts=[]
    for j in range(4,12,2):
        cut=[row for i,row in zip(slots,TC.tolist()) if j in B[i] or j+1 in B[i]]
        parts.extend(kernel(M(A.tolist()+cut)).transpose().tolist())
    W=M(parts).transpose()
    assert (A*W).is_zero()
    return V,W

def glue(X,Y):
    return M([u+v for u,v in zip(X.tolist(),Y.tolist())])

def experiment(a,b,e,action):
    f=Curve(a,b)
    A=f.system()
    V,W=spread(A,e)
    Q,n=f.quotient(anchor)
    P=project(Q,n,TC)
    L=P*W
    Y=P*V
    H=TC*V
    # Conjugation of the quadratic extension exchanges y with 1/y.
    counts=[A.rank(),V.rank(),W.rank(),Y.rank(),L.rank()]
    assert Y.rank()==L.rank()
    if action is not None:
        # Check the permutation against the actual field involution.
        def bar(t):
            return t.compose(x,-2*x*x-y,zero)%g
        for i,j in enumerate(action):
            a0,b0=f.L[i]
            a1,b1=f.L[j]
            assert not (bar(a0)*b1-bar(b0)*a1)%g
        table=H.tolist()
        new=[]
        for w in anchor:
            v=tuple(action[i] for i in w)
            new.append([sign(v)*a for a in table[anchor.index(tuple(sorted(v)))]])
        sigma=project(Q,n,M(new))
        assert glue(Y,sigma).rank()==Y.rank()
        counts.extend([(Y+sigma).rank(),(Y-sigma).rank()])
        assert counts[3]==counts[5]+counts[6]
    print(a,b,counts,flush=True)
    return counts

def main(generate):
    path=here/'four.json'
    data={} if generate else json.loads(path.read_text())
    e=Engine(data.get('native'))
    fixed=(0,1,2,3,4,5,7,6,8,9,10,11)
    tests=[(-x*x,-x,fixed),
           (-x*x,-y,fixed[:10]+(11,10)),
           (x*y,x*(-2*x*x-y),fixed[:8]+(10,11,8,9)),
           (-x*x,x*x*y,None)]
    counts=[experiment(a,b,e,action) for a,b,action in tests]
    assert set(e.records)==e.used
    out=dict(counts=counts,native=e.records)
    if generate:
        path.write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
    else:
        assert out==data
    print(len(e.records),'RE2 systems for four pairs')

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--generate'])
    main(bool(sys.argv[1:]))
