"""Exact signed projective comparisons on a linear pivot chart."""
from atlas import *
import kernels as K
import scan
from spans import split
M=fl.fmpz_mat

def ev(f,t,p):
    return sum(int(c.p)*pow(int(c.q),-1,p)*product_mod(m,t,p)
               for m,c in f.to_dict().items())%p

def product_mod(m,t,p):
    a=1
    for i,k in enumerate(m):
        if k:
            a=a*pow(t[i],k,p)%p
    return a

@lru_cache(None)
def primes():
    return [p for p in range(10007,18000,2) if fl.fmpz(p).is_prime()]

def roots(f,j,t,p):
    coeff=[0]*(f.degrees()[j]+1)
    t=t[:]
    t[j]=1
    for m,c in f.to_dict().items():
        coeff[m[j]]+=int(c.p)*pow(int(c.q),-1,p)*product_mod(m,t,p)
    return [int(a) for a,b in fl.nmod_poly([v%p for v in coeff],p).roots()]

@lru_cache(1024)
def signed(w):
    return [(v,sign(v)) for v in permutations(w)]

class Chart:
    def __init__(self,r,i,g):
        p=K.expand(*scan.pivot(i))
        assert p.degrees()[0]==1
        self.r=r
        self.n=2*r+4
        self.g=K.parse(g)
        a=p//X[0]
        b=-p.subs({'a':0})
        L=points[:4]+[(b,a),(a,b)]+points[6:self.n]
        self.D=[[(u*s-v*w)%self.g for w,s in L] for u,v in L]
        assert all(self.D[j][k] for j,k in combinations(range(self.n),2))
        self.select(L)
        self.cross=lru_cache(None)(self._cross)

    def select(self,L):
        g=self.g
        j=support(g)[-1]
        for p in primes():
            for seed in range(2,12):
                v=[1]+[pow(seed+13*l,l+1,p) for l in range(1,self.r)]
                for t in roots(g,j,v,p):
                    v[j]=t
                    assert not ev(g,v,p)
                    u=[(ev(a,v,p),ev(b,v,p)) for a,b in L]
                    d=[[(a*k-b*h)%p for h,k in u] for a,b in u]
                    if all(d[i][h] for i,h in combinations(range(len(L)),2)):
                        self.sample=p,d,[[pow(a,-1,p) if a else 0 for a in row] for row in d]
                        return
        raise ValueError(str(g))

    def _cross(self,a,b,c,d):
        h=self.D
        return h[a][c]*h[b][d],h[a][d]*h[b][c]

    def agree(self,w,t):
        for i in [3,4]:
            a,b=self.cross(*w[:3],w[i])
            h,k=self.cross(*t[:3],t[i])
            if (a*k-b*h)%self.g:
                return False
        return True

    def quotient(self,words):
        p,d,inv=self.sample
        def key(w):
            a,b,c,e,f=w
            v=d[a][c]*inv[b][c]%p
            return v*d[b][e]*inv[a][e]%p,v*d[b][f]*inv[a][f]%p
        lookup=defaultdict(list)
        for j,w in enumerate(words):
            lookup[key(w)].append(j)
        out={}
        n=0
        for j,w in enumerate(words):
            if w in out:
                continue
            group={}
            odd=False
            for t,s in signed(w):
                for i in lookup.get(key(t),()):
                    if i<j or group.get(i)==s:
                        continue
                    if self.agree(words[i],t):
                        if i in group:
                            odd=True
                        group[i]=s
            assert j in group
            for i,s in group.items():
                assert words[i] not in out
                out[words[i]]=(0,0) if odd else (n,s)
            n+=int(not odd)
        return out,n

def glue(X,Y):
    assert X.nrows()==Y.nrows()
    return M([u+v for u,v in zip(X.tolist(),Y.tolist())])

def zmap(cols,projection):
    Q,n=projection
    Z=M(n,len(cols))
    for j,w in enumerate(cols):
        for t,h in K.column(w):
            a,s=Q[(0,1)+t]
            Z[a,j]+=s*h
    return Z

def projected(cols,field):
    anchors=sorted((0,1)+t for w in cols for t,s in K.column(w))
    return zmap(cols,field.quotient(anchors))

def boundary(field,cols):
    words=list(combinations(range(field.n),5))
    Q,n=field.quotient(words)
    six=list(combinations(range(field.n),6))
    D=M(n,len(six))
    for j,w in enumerate(six):
        for i in range(6):
            a,s=Q[w[:i]+w[i+1:]]
            D[a,j]+=(-1)**i*s
    return D,zmap(cols,(Q,n)),six
