"""Cross-check the census by substitution and ranks on the original triangles."""
from collections import defaultdict, Counter
from itertools import combinations as choose, permutations
from functools import lru_cache
from multiprocessing import get_context
import json
import os
import flint as fl
import census as c

Mat=fl.fmpz_mat
R=c.R
x,y,z=R.gens()

def parity(w):
    return (-1)**sum(x>y for i,x in enumerate(w) for y in w[i+1:])

def factor(p):
    u,pairs=p.factor()
    q=R.constant(u)
    out=[]
    for f,m in pairs:
        q*=f**m
        out.append(f/f.leading_coefficient())
    assert q==p
    return out

def independent_matches():
    one=R.constant(1)
    pts=[(0*one,one),(one,one),(-one,one)]
    for v in x,y,z:
        pts.extend([(v,one),(one,v)])
    def det(i,j):
        a,b=pts[i]
        u,v=pts[j]
        return a*v-b*u
    def value(i,j,k):
        return det(k,j)*pts[i][1],det(i,j)*pts[k][1]
    bad={str(q) for i,j in choose(range(9),2) for q in factor(det(i,j))}
    base=set()
    extra=defaultdict(set)
    slots=list(choose(range(9),3))
    ratios={p:value(*p) for w in slots for p in permutations(w)}
    for i,w in enumerate(slots):
        a,b=ratios[w]
        for j in range(i,len(slots)):
            for v in permutations(slots[j]):
                if i==j and w==v:
                    continue
                u,h=ratios[v]
                f=a*h-b*u
                e=(i,j,parity(v))
                if not f:
                    base.add(e)
                else:
                    for q in factor(f):
                        if str(q) not in bad:
                            extra[str(q)].add(e)
    assert sorted(base)==c.base and {k:sorted(v) for k,v in extra.items()}==c.edges

def raw_space():
    triples=list(choose(range(10),3))
    pairs=list(choose(range(10),2))
    inv=(1,0,2,3,5,4,7,6,9,8)
    d=Mat(45+120,120)
    for j,w in enumerate(triples):
        d[45+j,j]+=1
        t=tuple(inv[k] for k in w)
        d[45+triples.index(tuple(sorted(t))),j]+=parity(t)
        for k in range(3):
            d[pairs.index(w[:k]+w[k+1:]),j]=(-1)**k
    M,n=d.nullspace()
    assert n==44 and (d*M).is_zero()
    return Mat([v[:n] for w,v in zip(triples,M.tolist()) if 0 not in w])

def relations(edges):
    out=[]
    for i,j,s in edges:
        v=[0]*84
        v[i]+=1
        v[j]-=s
        out.append(v)
    return out

def cokernel(rows):
    M=Mat(rows)
    V,n=M.nullspace()
    basis=Mat([v[:n] for v in V.tolist()])
    assert basis.rank()==n and (M*basis).is_zero()
    return basis.tolist()

@lru_cache(None)
def column(e):
    i,j,s=e
    return ([a-s*b for a,b in zip(N[i],N[j])],[a-s*b for a,b in zip(U[i],U[j])])

@lru_cache(maxsize=20000)
def rank(edges):
    if not edges:
        return 28
    a,b=zip(*(column(e) for e in edges))
    return 28+Mat(b).rank()-Mat(a).rank()

def coeffs(p):
    out=[{} for _ in range(p.degrees()[2]+1)]
    for (a,b,j),v in p.to_dict().items():
        out[j][a,b,0]=v
    return [R.from_dict(t) for t in out]

def eliminate(p,q):
    # Homogeneous substitution for linear charts. Nonlinear charts use
    # a Sylvester determinant computed over the polynomial ring.
    m,n=len(p)-1,len(q)-1
    if n==0:
        return q[0]
    if m==1:
        return sum(b*(-p[0])**i*p[1]**(n-i) for i,b in enumerate(q))
    rows=[]
    for coeff,k in [(p,n),(q,m)]:
        for i in range(k):
            rows.append([0]*i+coeff+[0]*(k-1-i))
    @lru_cache(None)
    def det(cols):
        if not cols:
            return c.one
        row=rows[len(rows)-len(cols)]
        return sum((-1)**i*row[j]*det(cols[:i]+cols[i+1:]) for i,j in enumerate(cols) if row[j])
    return det(tuple(range(m+n)))

def check_chart(i):
    idx,name,stats,expected=data[i]
    assert idx==i and name==c.charts[i]
    p=coeff[name]
    linear=len(p)==2
    pts=[(1,0),(0,1),(1,1),(-1,1),(x,1),(1,x),(y,1),(1,y)]
    if linear:
        pts.extend([(-p[0],p[1]),(p[1],-p[0])])
    bad=set()
    for (a,b),(d,e) in choose(pts,2):
        bracket=c.one*(a*e-b*d)
        bad.update(str(q) for q in factor(bracket))
    buckets=defaultdict(list)
    for q,C in coeff.items():
        if q==name or (not linear and i>c.order[q]):
            continue
        v=eliminate(p,C)
        assert v
        for g in factor(v):
            label=str(g)
            if i>c.order[q]:
                bad.add(label)
            else:
                buckets[label].append(q)
    result=[]
    hist=Counter(buckets=len(buckets))
    for label,keys in buckets.items():
        if label in bad:
            hist['skip']+=1
            continue
        if linear and 1 in fl.fmpq_mpoly(label,R).degrees():
            hist['rational']+=1
            continue
        limit=min(level[k] for k in [name]+keys) if linear else level[name]
        r=rank(tuple(sorted({e for k in [name]+keys for e in c.edges[k]})))
        assert r<=limit
        if r==limit:
            hist['lift']+=1
        else:
            hist['extra']+=1
            result.append([label,sorted(keys),r])
    assert sorted(result)==expected and hist==stats,(i,hist,stats)
    return i

if __name__=='__main__':
    c.setup()
    independent_matches()
    A=raw_space()
    E=relations(c.base)
    N=cokernel(E)
    U=cokernel(E+A.transpose().tolist())
    assert len(N[0])-len(U[0])==28
    data=json.loads((c.here/'charts.json').read_text())
    coeff={q:coeffs(p) for q,p in c.polys.items()}
    level={q:rank(tuple(c.edges[q])) for q in coeff}
    assert all(v==c.levels[c.order[k]] for k,v in level.items())
    print('Independent normalized ratios, full triangle space, 8440 divisor ranks passed',flush=True)
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for n,i in enumerate(pool.imap_unordered(check_chart,range(191)),1):
            if n%20==0 or n==191:
                print(n,'chart audits passed',flush=True)
