"""Independently verify the multiplicative cover and its monomial parametrizations."""
from itertools import product,permutations,combinations
from math import gcd
from fractions import Fraction
from pathlib import Path
from collections import Counter
import flint as fl
import gzip,json

if not __debug__:
    raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent

def equations():
    ctx=fl.fmpq_mpoly_ctx.get(tuple('abcdefgh'))
    E=json.load(gzip.open(here.parent/'campaign8'/'atlas.json.gz'))[1]
    result=set()
    for key in E:
        f=fl.fmpq_mpoly(key,ctx)
        terms=sorted(f.to_dict().items(),reverse=True)
        if len(terms)!=2:
            continue
        (a,p),(b,q)=terms
        n=sum(bool(d) for d in f.degrees())
        assert all(f.degrees()[:n])
        for P in combinations(range(4),n):
            v=tuple(a[P.index(j)]-b[P.index(j)] if j in P else 0 for j in range(4))
            assert next(x for x in v if x)>0
            result.add((v,Fraction(str(-q))/Fraction(str(p))))
    return sorted(result)

def minor_gcd(a,b):
    return gcd(*(a[i]*b[j]-b[i]*a[j] for i,j in combinations(range(4),2)))

def orbit(a,b):
    for pi in permutations(range(4)):
        for signs in product([1,-1],repeat=4):
            for neg in [1,-1]:
                pair=[]
                for v,c in (a,b):
                    m=tuple(v[j]*s for j,s in zip(pi,signs))
                    q=c*(-1 if neg<0 and sum(m)%2 else 1)
                    if next(x for x in m if x)<0:
                        m=tuple(-x for x in m)
                        q=1/q
                    pair.append((m,q))
                yield tuple(sorted(pair))

def verify(C,a,b):
    L=[(Fraction(c),i,j) for c,i,j in C]
    # The columns generate the full integral null lattice if the minors
    # are coprime. Constant coordinates supply a section of this fibre.
    assert minor_gcd(*list(zip(*L))[1:])==1
    for v,c in (a,b):
        coeff=1
        for d,(u,_,_) in zip(v,L):
            coeff*=u**d
        assert coeff==c
        assert all(sum(d*x[k] for d,x in zip(v,L))==0 for k in (1,2))
    labels={(1,0,0),(-1,0,0)}
    for t,i,j in L:
        labels.update([(t,i,j),(1/t,-i,-j)])
    assert len(labels)==10

def collision(a,b):
    # A forbidden monomial x_i, x_i^2, x_i/x_j or x_i x_j identically
    # equals one as a product of the two equations to integer powers.
    u,v=a[0],b[0]
    for i,j in combinations(range(4),2):
        det=u[i]*v[j]-u[j]*v[i]
        if not det:
            continue
        for z in product(range(-2,3),repeat=4):
            if sum(map(abs,z)) not in (1,2):
                continue
            p,q=z[i]*v[j]-z[j]*v[i],u[i]*z[j]-u[j]*z[i]
            if p%det or q%det:
                continue
            p,q=p//det,q//det
            if all(p*x+q*y==t for x,y,t in zip(u,v,z)) and a[1]**p*b[1]**q==1:
                return True
        return False

if __name__=='__main__':
    E=equations()
    pairs={(a,b) for a,b in combinations(E,2) if minor_gcd(a[0],b[0])}
    assert (len(E),len(pairs))==(248,30240)
    table,records=json.load(gzip.open(here/'curves.json.gz'))
    charts={r[0]:r[1] for r in records}
    stats=Counter()
    assert len(charts)==len(records)==135
    for i,(u,c,v,d,n,h) in enumerate(table):
        a,b=(tuple(u),Fraction(c)),(tuple(v),Fraction(d))
        assert h==minor_gcd(u,v)
        group=set(orbit(a,b))
        assert len(group)==n and group<=pairs
        pairs-=group
        if i in charts:
            assert h==1
            verify(charts[i],a,b)
            stats['covered']+=n
        elif h==1:
            assert collision(a,b)
            stats['collision']+=n
        else:
            stats['higher index']+=n
    assert len(table)==263 and not pairs and stats=={'covered':21548,'collision':1744,'higher index':6948}
    print('All rank-two equation pairs accounted for',stats)
