"""Test affine comparisons on a relative circuit of at least four pairs."""
from charts import *
from collections import defaultdict
from functools import lru_cache

R=fl.fmpq_mpoly_ctx.get(tuple('abcdefgh'))
X=R.gens()

@lru_cache(None)
def indecomposable(S):
    n=len(S[0])
    for mask in range(1,1<<(n-1)):
        left={tuple(m[i] for i in range(n) if mask>>i&1) for m in S}
        right={tuple(m[i] for i in range(n) if not mask>>i&1) for m in S}
        if len(left)*len(right)==len(S):
            return False
    return True

def primitive(polys,j):
    # A common nonzero root would annihilate every pair resultant.
    h=R.constant(0)
    for u,v in combinations(polys,2):
        h=h.gcd(u.resultant(v,j))
    assert h and all(q/q.leading_coefficient() in (X[4],X[4]-1,X[4]+1) for q,n in h.factor()[1]),h

def shape(p,k):
    degree=p.degrees()
    n=sum(bool(d) for d in degree)
    I=[i for i in range(k) if degree[i]==1]
    assert I
    if n==k:
        return tuple(sorted(p.to_dict()))
    assert n-k<=2
    # Every coefficient stays nonzero when the outside pairs are distinct.
    coeff=defaultdict(list)
    for m,h in p.to_dict().items():
        coeff[m[:k]].append((m[k:],int(h)))
        assert h in (-1,1)
    for C in coeff.values():
        if len(C)==1:
            continue
        assert len(C)==2
        (a,u),(b,v)=C
        assert sorted(abs(i-j) for i,j in zip(a,b) if i!=j) in [[1],[1,1],[2]]
        if sum(abs(i-j) for i,j in zip(a,b))==2:
            assert u==-v
    # Multiaffine in I. A factorization splitting I would split the support.
    reduced=defaultdict(list)
    for m in coeff:
        reduced[tuple(m[i] for i in I)].append(m)
    assert indecomposable(tuple(sorted(reduced))),p
    if min(map(len,reduced.values()))>1:
        assert len(I)==k-1 and k==4 and n==5
        j=next(i for i in range(k) if i not in I)
        polys=[]
        for terms in reduced.values():
            d={}
            for m in terms:
                for t,h in coeff[m]:
                    v=[0]*k
                    v[j]=m[j]
                    d[tuple(v)+t]=h
            polys.append(R.from_dict(d))
        primitive(polys,j)
    return tuple(sorted(coeff))

def check(k,templates):
    shadows=defaultdict(set)
    mixed=[]
    for p,L in templates:
        if not p.degrees()[k-1]:
            continue
        S=shape(p,k)
        for a,b,s in L:
            for w,t in ((a,b),(b,a)):
                if w[0]==1:
                    continue
                z=tuple(i for i in w if 4<=i<4+2*k)
                shadows[S].add(z)
                if w[-1]>=4+2*k:
                    mixed.append((S,z,t))
    def possible(S,z):
        return tuple(sorted(i^1 for i in z)) in shadows[S]
    if k>=5:
        assert not any(possible(S,z) for S,words in shadows.items() for z in words)
    survivors=0
    for S,z,t in mixed:
        if not possible(S,z):
            continue
        assert len(z)==2 and z[0]^1==z[1]
        assert all(4<=i<4+2*k for i in t) and not possible(S,t)
        survivors+=1
    print(k,'private pairs',len(shadows),'supports',len(mixed),'mixed occurrences',survivors,'forced by partner row')

if __name__=='__main__':
    E=json.load(gzip.open(here.parent/'campaign8'/'atlas.json.gz'))[1]
    templates=[(fl.fmpq_mpoly(f,R),[(tuple(a),tuple(b),s) for a,b,s in L])
               for f,L in E.items() if 'd' in f]
    for k in (6,5,4):
        check(k,templates)
