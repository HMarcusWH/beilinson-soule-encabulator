"""Verify the stored fillings on unreduced triangles by signed orbit sums."""
from itertools import combinations as choose, permutations
from functools import lru_cache
from multiprocessing import get_context
from collections import defaultdict
import os,json,gzip
import flint as fl
import census as c
from census import x,y,z,one,zero
from project import sample,polynomial
from audit import parity,relations

M=fl.fmpq_mat
W={k:list(choose(range(10),k)) for k in range(2,7)}
J={k:{w:i for i,w in enumerate(W[k])} for k in W}
P={w:[(v,parity(v)) for v in permutations(w)] for w in W[5]}
finite=[i for i,w in enumerate(W[3]) if w[0]!=0]

def boundary(k):
    D=M(len(W[k-1]),len(W[k]))
    for j,w in enumerate(W[k]):
        for i in range(k):
            D[J[k-1][w[:i]+w[i+1:]],j]=(-1)**i
    return D

def cone(a,k):
    H=M(len(W[k+1]),len(W[k]))
    for j,w in enumerate(W[k]):
        if a not in w:
            H[J[k+1][tuple(sorted((a,)+w))],j]=parity((a,)+w)
    return H

d3,d5,d6=map(boundary,(3,5,6))
h=cone(1,3)-cone(0,3)
hh=cone(0,4)*cone(1,3)
rho=M(120,120)
for j,w in enumerate(W[3]):
    v=tuple((1,0,2,3,5,4,7,6,9,8)[a] for a in w)
    rho[J[3][tuple(sorted(v))],j]=parity(v)
C=M([[int(a) for a in row] for row in c.C.tolist()])

def select(A,ids):
    return M([r for j,r in enumerate(A.tolist()) if j in ids])

def orbits(f,p,aux,values):
    # The sample is solely a speedup. Each pair is tested in the function
    # field using two consecutive cross ratios, including all stabilizers.
    u=-p.subs({'z':0})
    v=p.subs({'z':1})+u
    L=[(one,zero),(zero,one),(one,one),(-one,one),(x,one),(one,x),
       (y,one),(one,y),(u,v),(v,u)]
    if aux:
        L[6:8]=[aux,aux[::-1]]
    prime,points=sample(f,p,aux)
    D=[[a*t-b*s for s,t in L] for a,b in L]
    assert all(D[i][j]%f for i,j in choose(range(10),2))
    E=[[(a*t-b*s)%prime for s,t in points] for a,b in points]
    @lru_cache(None)
    def key(a,b,d,e):
        return E[a][b]*E[d][e]*pow(E[a][d]*E[b][e],-1,prime)%prime
    @lru_cache(None)
    def exact(a,b,d,e):
        return D[a][b]*D[d][e],D[a][d]*D[b][e]
    @lru_cache(None)
    def same(i,j):
        a,b=exact(*i)
        s,t=exact(*j)
        return not (a*t-b*s)%f
    lookup=defaultdict(list)
    for i,w in enumerate(values):
        lookup[key(*w[:4]),key(*w[1:])].append(i)
    G=M(len(values),len(values))
    for j,w in enumerate(values):
        for v,s in P[w]:
            for i in lookup.get((key(*v[:4]),key(*v[1:])),()):
                t=values[i]
                if same(t[:4],v[:4]) and same(t[1:],v[1:]):
                    G[i,j]+=s
    return G

def active(*matrices):
    return [i for i,L in enumerate(zip(*(a.tolist() for a in matrices))) if any(any(r) for r in L)]

def verify(record):
    i,g,r,solutions,details=record
    f=polynomial(g)
    name,ks,k=jobs[i,g]
    assert k==r
    p=c.polys[name]
    edges=c.base+[e for t in [name]+ks for e in c.edges[t]]
    A=fl.fmpz_mat(c.matrix(edges))
    V,n=A.nullspace()
    assert n==31-r
    B=C*M([row[:n] for row in V.tolist()])/2
    assert (d3*B).rank()==0 and rho*B==-B and B.rank()==n
    affine=relations(edges)
    assert M(affine+select(B,finite).transpose().tolist()).rank()==M(affine).rank()
    U=hh*B
    assert d5*U==h*B
    aux=None
    if details:
        aux=tuple(map(polynomial,details['aux']))
        assert not f.degrees()[1] and not p.degrees()[1]
        cut=M(U)
        for j,w in enumerate(W[5]):
            if 6 in w or 7 in w:
                for q in range(n):
                    cut[j,q]=0
        lost=U-cut
        ids=active(lost)
        assert (orbits(f,p,None,[W[5][i] for i in ids])*select(lost,ids)).rank()==0
        U=cut
    ids=active(U)
    target=orbits(f,p,aux,[W[5][i] for i in ids])*select(U,ids)
    assert target.rank()==len(solutions)
    if not solutions:
        return 0
    K=[j for j,v in solutions]
    assert K==sorted(set(K)) and K[-1]<n
    assert select(target.transpose(),K).rank()==len(K)
    Six=M(len(W[6]),len(K))
    for j,(idx,raw) in enumerate(solutions):
        for digits,a in raw.items():
            Six[J[6][tuple(map(int,digits))],j]=fl.fmpq(a)
    w=select(U.transpose(),K).transpose()-d6*Six
    assert d5*w==select((d5*U).transpose(),K).transpose()
    ids=active(w)
    if ids:
        assert (orbits(f,p,aux,[W[5][i] for i in ids])*select(w,ids)).rank()==0
    return len(K)

def mutations(data):
    from copy import deepcopy
    ex=next(v for v in data if v[3] and not v[4])
    for i in range(4):
        item=deepcopy(ex)
        if i==0:
            item[2]+=1
        elif i==1:
            item[3].pop()
        elif i==2:
            item[3][0][0]=200
        else:
            for _,u in item[3]:
                for k,v in u.items():
                    u[k]=str(-fl.fmpq(v))
        try:
            verify(item)
        except AssertionError:
            continue
        raise AssertionError('mutated solution accepted')
    print('Four mutations rejected')

if __name__=='__main__':
    c.setup()
    charts=json.loads((c.here/'charts.json').read_text())
    jobs={(i,g):(p,ks,r) for i,p,_,items in charts if c.polys[p].degrees()[2]==1 for g,ks,r in items}
    data=json.loads(gzip.decompress((c.here/'corrections.json.gz').read_bytes()))['cases']
    assert len(data)==len(jobs)==1434 and set(jobs)=={(i,g) for i,g,*_ in data}
    mutations(data)
    total=0
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for j,n in enumerate(pool.imap_unordered(verify,data),1):
            total+=n
            if j%200==0 or j==len(data):
                print(j,'cases,',total,'fillings checked',flush=True)
    assert total==778
