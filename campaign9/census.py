"""Classify every possible third relation on two-parameter charts."""
from charts import *
from collections import defaultdict
from functools import lru_cache
from itertools import permutations
import kernels as K
import raw
from model import sign

R=fl.fmpq_mpoly_ctx.get(('x','y'))
x,y=R.gens()
one,zero=R.constant(1),R.constant(0)
W=list(combinations(range(1,12),3))
perms={w:[(u,sign(u)) for u in permutations(w)] for w in W}
def points(C):
    L=[(one,zero),(zero,one),(one,one),(-one,one)]
    for k,i,j in C:
        a=k.numerator*x**max(i,0)*y**max(j,0)
        b=k.denominator*x**max(-i,0)*y**max(-j,0)
        L.extend([(a,b),(b,a)])
    return L

def norm(f):
    return f/f.leading_coefficient()

def factors(f):
    unit,fac=f.factor()
    check=R.constant(unit)
    out=[]
    for p,m in fac:
        check*=p**m
        out.append(norm(p))
    assert f==check
    return out

def compare(C):
    L=points(C)
    D=[[a*t-b*s for s,t in L] for a,b in L]
    bad={str(p) for i,j in combinations(range(12),2) for p in factors(D[i][j])}
    bad.update(['x','y'])
    def ratio(i,j,k):
        return D[k][i]*L[j][1],D[j][i]*L[k][1]
    vals={w:[(ratio(*v),s) for v,s in perms[w]] for w in W}
    def split(f):
        ans=[]
        for p in factors(f):
            k=str(p)
            if k not in bad:
                pol[k]=p
                ans.append(k)
        return ans
    base=set()
    edges=defaultdict(set)
    pol={}
    for i,w in enumerate(W):
        (a,b),_=vals[w][0]
        for t in W[i:]:
            for (h,k),s in vals[t]:
                if w==t and s==1:
                    continue
                f=a*k-b*h
                if f:
                    for key in split(f):
                        edges[key].add((w,t,s))
                else:
                    base.add((w,t,s))
    return sorted(base),{k:sorted(v) for k,v in edges.items()},pol

def reduce_edges(base):
    idx={w:i for i,w in enumerate(W)}
    rows=[raw.relation(e,idx) for e in base]
    u,F=raw.reduction(rows)
    v,G=raw.reduction(rows+[raw.generator(w,idx) for w in W])
    def gain(edges):
        def push(L):
            V=[raw.minus(L[idx[w]],L[idx[t]],s) for w,t,s in edges]
            return int(bool(V[0])) if len(V)==1 else raw.rank(V)
        return int(push(F)-push(G))
    return int(64+u-v),gain

def encode(C):
    return [[str(k),a,b] for k,a,b in C]

def decode(L):
    return [(Fraction(k),a,b) for k,a,b in L]

def analyze(job):
    i,C=job
    base,E,P=compare(C)
    old,gain=reduce_edges(base)
    stats=Counter()
    extra=[]
    for k,v in E.items():
        d=P[k].degrees()
        if 0 in d:
            stats['univariate']+=1
        elif 1 in d:
            stats['linear']+=1
        else:
            h=gain(v)
            assert h>=0
            if h:
                stats['extra']+=1
                extra.append([k,v,h])
            else:
                stats['lift']+=1
    return [i,encode(C),old,base,dict(stats),sorted(extra)]

def census():
    data=list(orbits())
    jobs=[]
    table=[]
    for i,(e,f,n) in enumerate(data):
        d=index(e,f)
        table.append([list(e[0]),str(e[1]),list(f[0]),str(f[1]),n,d])
        if d==1:
            C=chart(e,f)
            if distinct(C):
                jobs.append((i,C))
    return table,jobs

if __name__=='__main__':
    from multiprocessing import get_context
    import os
    table,jobs=census()
    print('independent pairs',sum(q[4] for q in table),'orbits',len(table),'charts',len(jobs),flush=True)
    records=[]
    totals=Counter()
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for record in pool.imap_unordered(analyze,reversed(jobs)):
            i,C,h,base,counts,extra=record
            records.append(record)
            totals.update(counts)
            print(len(records),i,h,counts,'total extras',totals['extra'],flush=True)
    print(totals)
    rawdata=json.dumps([table,sorted(records)],default=int,sort_keys=True,separators=(',',':')).encode()
    file=here/'curves.json.gz'
    if sys.argv[1:]==['--generate']:
        file.write_bytes(gzip.compress(rawdata,mtime=0))
    else:
        assert not sys.argv[1:] and rawdata==gzip.decompress(file.read_bytes())
