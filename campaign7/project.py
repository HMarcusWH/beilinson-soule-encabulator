"""Solve the residual systems on ten labels, including quadratic extensions."""
from functools import lru_cache
from itertools import combinations, permutations
import flint as fl
import census as c
from census import z,R,sign,words

def polynomial(s):
    return fl.fmpq_mpoly(s,R)

def evalmod(poly,values,prime):
    u=0
    for m,h in poly.to_dict().items():
        v=int(h.p)*pow(int(h.q),-1,prime)
        for t,k in zip(values,m):
            v=v*pow(t,k,prime)%prime
        u+=v
    return u%prime

def roots(poly,i,values,prime):
    coeff=[0]*(poly.degrees()[i]+1)
    for m,h in poly.to_dict().items():
        v=int(h.p)*pow(int(h.q),-1,prime)
        for j,k in enumerate(m):
            if j!=i:
                v=v*pow(values[j],k,prime)%prime
        coeff[m[i]]+=v
    return [int(a) for a,b in fl.nmod_poly([v%prime for v in coeff],prime).roots()]

@lru_cache(None)
def primes():
    return [p for p in range(10007,14000,2) if fl.fmpz(p).is_prime()]

def sample(g,p,aux=None):
    # A finite point supplies only a filter for candidate matches.
    t=int(g.degrees()[1]>0)
    for prime in primes():
        for k in range(2,10):
            vals=[k,k,1]
            for a in roots(g,t,vals,prime):
                vals[t]=a
                for b in roots(p,2,vals,prime):
                    u=vals[:2]+[b]
                    if aux is not None:
                        den=evalmod(aux[1],u,prime)
                        if not den:
                            continue
                        u[1]=evalmod(aux[0],u,prime)*pow(den,-1,prime)%prime
                    if 0 in u:
                        continue
                    L=[0,1,-1%prime]+[h for w in u for h in (w,pow(w,-1,prime))]
                    if len(set(L))==len(L):
                        assert not evalmod(g,u,prime) and not evalmod(p,u,prime)
                        assert evalmod(p//z,u,prime)
                        return prime,[(1,0)]+[(r,1) for r in L]
    raise ValueError(('no sample',str(g),str(p)))

F=words(10,5)
S=words(10,6)
anch=[w for w in F if w[:2]==(0,1)]
signed={w:[(v,sign(v)) for v in permutations(w)] for w in F}
index5={w:i for i,w in enumerate(F)}
faces=[[(index5[w[:i]+w[i+1:]],(-1)**i) for i in range(6)] for w in S]
TC=fl.fmpz_mat([[int(v) for v in c.T[i,:]] for i,w in enumerate(words(10,3)) if w[0]>1])

def kernel(A):
    V,k=A.nullspace()
    return fl.fmpz_mat([r[:k] for r in V.tolist()])

class Field:
    def __init__(self,g,p,aux=None):
        self.g,self.p=g,p
        assert p.degrees()[2]==1
        b=p.subs({'z':0})
        a=(p-b)//z
        self.L=c.points[:8]+[(-b,a),(a,-b)]
        self.aux=aux
        if aux is not None:
            assert not g.degrees()[1] and not p.degrees()[1]
            self.L[6:8]=[aux,aux[::-1]]
            if any(not (a*d-b*h)%g for (a,b),(h,d) in combinations(self.L,2)):
                raise ValueError('collision')
        self.D=[[ (u*s-v*r)%g for r,s in self.L] for u,v in self.L]
        assert all(self.D[i][j] for i,j in combinations(range(10),2))
        self.cr=lru_cache(None)(self.cross)
    def cross(self,i,j,k,l):
        d=self.D
        return d[i][k]*d[j][l],d[i][l]*d[j][k]
    def agrees(self,w,t):
        for i in (3,4):
            a,b=self.cr(*w[:3],w[i])
            h,l=self.cr(*t[:3],t[i])
            if (a*l-b*h)%self.g:
                return False
        return True
    def sample(self):
        return sample(self.g,self.p,self.aux)
    def quotient(self,L):
        prime,ps=self.sample()
        d=[[(u*s-v*r)%prime for r,s in ps] for u,v in ps]
        inv=[[pow(a,-1,prime) if a else 0 for a in row] for row in d]
        keys={}
        # Gather matches with representatives. Check every positive symbolically.
        targets={}
        for i,(a,b,k,l,m) in enumerate(L):
            v=d[a][k]*inv[b][k]%prime
            h=v*d[b][l]*inv[a][l]%prime
            j=v*d[b][m]*inv[a][m]%prime
            keys.setdefault((h,j),[]).append(i)
        for i,w in enumerate(L):
            if i in targets:
                continue
            targets[i]=(i,1)
            for t,s in signed[w]:
                a,b,k,l,m=t
                v=d[a][k]*inv[b][k]%prime
                pair=v*d[b][l]*inv[a][l]%prime,v*d[b][m]*inv[a][m]%prime
                for j in keys.get(pair,()):
                    if j<i or targets.get(j)==(i,s) or targets.get(j)==(i,0):
                        continue
                    if self.agrees(L[j],t):
                        targets[j]=(i,s if j not in targets else 0)
        kept=[j for j in range(len(L)) if targets[j]==(j,1)]
        rows={j:i for i,j in enumerate(kept)}
        return [(rows[a],s) if a in rows and s else (0,0) for a,s in map(targets.get,range(len(L)))],len(rows)

def project(Q,n,Z):
    out=fl.fmpz_mat(n,Z.ncols())
    for i,(a,s) in enumerate(Q):
        if s:
            for j in range(Z.ncols()):
                out[a,j]+=s*Z[i,j]
    return out

def matrices(field,U):
    Q,n=field.quotient(F)
    D=fl.fmpz_mat(n,len(S))
    for j,w in enumerate(faces):
        for i,r in w:
            a,s=Q[i]
            D[a,j]+=s*r
    Z=project([Q[index5[w]] for w in anch],n,U)
    return D,Z
