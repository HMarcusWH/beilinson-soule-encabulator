"""Enumerate the affine match divisors and chart intersections over Q."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
import json
import sys
import flint as fl

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'campaign6'))
from model import components, words, sign, affine_slots

if not __debug__:
    raise RuntimeError("Enable assertions for the certificate checks")

R=fl.fmpq_mpoly_ctx.get(('x','y','z'))
x,y,z=R.gens()
one=R.constant(1)
zero=R.constant(0)
points=[(one,zero),(zero,one),(one,one),(-one,one),(x,one),(one,x),(y,one),(one,y),(z,one),(one,z)]
inv=(1,0,2,3,5,4,7,6,9,8)
slots=[w for i,w in affine_slots(10)]
T,C,Z=components(inv)
rows=[[int(v) for v in C[i,:]] for i,w in affine_slots(10)]
inv3=list(permutations(range(3)))

def norm(q):
    return q/q.leading_coefficient()

def factors(f):
    unit,fac=f.factor()
    check=R.constant(unit)
    for g,m in fac:
        check*=g**m
    assert check==f
    return [norm(g) for g,m in fac]

@lru_cache(None)
def det(i,j):
    a,b=points[i]
    c,d=points[j]
    return a*d-b*c

def ratio(i,j,k):
    return det(k,i)*points[j][1],det(j,i)*points[k][1]

def matches():
    invalid={str(g) for i,j in combinations(range(10),2) for g in factors(det(i,j))}
    vals=[[(ratio(*p),sign(p)) for p in permutations(w)] for w in slots]
    generic=set()
    polys={}
    E=defaultdict(set)
    for j,lst in enumerate(vals):
        for i in range(j+1):
            a,b=vals[i][0][0]
            for (c,d),s in lst:
                if i==j and s==1 and (c,d)==(a,b):
                    continue
                f=a*d-b*c
                if not f:
                    generic.add((i,j,s))
                    continue
                for q in factors(f):
                    k=str(q)
                    if k not in invalid:
                        polys[k]=q
                        E[k].add((i,j,s))
    return sorted(generic),polys,{k:sorted(v) for k,v in E.items()}

def orbit(p):
    D=p.degrees()
    coeffs=list(p.to_dict().items())
    for pi in inv3:
        for flip in product([0,1],repeat=3):
            for s in [1,-1]:
                new={tuple(D[i]-m[i] if flip[i] else m[i] for i in pi):c*s**sum(m) for m,c in coeffs}
                yield norm(R.from_dict(new))

def matrix(edges):
    # Signed equivalence classes in the 84 affine rows.
    parent=list(range(84))
    sgn=[1]*84
    def top(i):
        s=1
        while parent[i]!=i:
            s*=sgn[i]
            i=parent[i]
        return i,s*sgn[i]
    for i,j,s in edges:
        a,u=top(i)
        b,v=top(j)
        if a==b:
            if u!=s*v:
                sgn[a]=0
        else:
            if not u or not v:
                sgn[b]=0
            parent[a]=b
            sgn[a]=s*u*v
    out={}
    for i,row in enumerate(rows):
        a,u=top(i)
        if not u:
            continue
        if a not in out:
            out[a]=row if u==1 else [-x for x in row]
        else:
            out[a]=[x+u*y for x,y in zip(out[a],row)]
    return [v for v in out.values() if any(v)]

def rank(edges):
    return fl.fmpz_mat(matrix(edges)).rank()

def setup():
    global base,polys,edges,charts,order,levels
    base,polys,edges=matches()
    assert len(polys)==8440
    groups=[]
    seen=set()
    for k in sorted(polys):
        if k in seen:
            continue
        group={str(q) for q in orbit(polys[k])}
        assert group<=polys.keys()
        seen.update(group)
        def score(t):
            f=polys[t]
            d=f.degrees()
            return (d[2] if d[2] else 100,sum(d),len(t),t)
        rep=min(group,key=score)
        d=polys[rep].degrees()
        groups.append(((d[2]!=1,-len(edges[rep]),sum(d),score(rep)),rep,sorted(group)))
    groups.sort()
    charts=[k for score,k,g in groups]
    order={k:i for i,(_,_,g) in enumerate(groups) for k in g}
    assert len(charts)==191 and seen==polys.keys()
    levels=[rank(base+edges[k]) for k in charts]

def analyze(i):
    name=charts[i]
    p=polys[name]
    d=p.degrees()[2]
    stats=Counter()
    # If a lower chart is forced, its analysis already applies.
    buckets=defaultdict(list)
    reject=set()
    primes={}
    for k,q in polys.items():
        if k==name or (d>1 and order[k]<i):
            continue
        f=p.resultant(q,'z') if q.degrees()[2] else q
        assert f
        for g in factors(f):
            t=str(g)
            if d==1 and order[k]<i:
                reject.add(t)
            else:
                buckets[t].append(k)
                primes[t]=g
    stats["buckets"]=len(buckets)
    if d==1:
        b=p.subs({'z':0})
        a=(p-b)//z
        for m in [a,b,a-b,a+b,x*a+b,y*a+b,x*b+a,y*b+a,x,y,x-y,x*y-1,x-1,x+1,y-1,y+1]:
            reject.update(str(g) for g in factors(m))
    else:
        for m in [x,y,x-y,x*y-1,x-1,x+1,y-1,y+1]:
            reject.update(str(g) for g in factors(m))
    extra=[]
    for t,keys in buckets.items():
        if t in reject:
            stats['skip']+=1
            continue
        g=primes[t]
        if d==1 and 1 in g.degrees():
            stats['rational']+=1
            continue
        limit=levels[i] if d>1 else min([levels[i]]+[levels[order[k]] for k in keys])
        rr=rank(base+edges[name]+[e for k in keys for e in edges[k]])
        assert rr<=limit
        if rr==limit:
            stats['lift']+=1
            continue
        stats['extra']+=1
        extra.append([t,sorted(keys),rr])
    return i,name,dict(stats),sorted(extra)

if __name__=='__main__':
    from multiprocessing import get_context
    import os
    setup()
    assert rank(base)==28
    assert all(1 in polys[name].degrees() or levels[i]==28 or
               (i==141 and name=='z^2 + 1') or (i==145 and name=='x^2 - x*z + z^2 - 1')
               for i,name in enumerate(charts))
    print(len(base),len(polys),len(charts),Counter(levels),flush=True)
    data=[]
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for i,v in enumerate(pool.imap(analyze,range(len(charts))),1):
            data.append(v)
            if i%20==0 or i==191:
                print(i,'charts checked',flush=True)
    path=here/'charts.json'
    body='[\n'+',\n'.join(json.dumps(a,sort_keys=True,separators=(',',':')) for a in data)+'\n]\n'
    if sys.argv[1:]==['--generate']:
        path.write_text(body)
    else:
        assert not sys.argv[1:] and path.read_text()==body
    for degree in (1,2):
        select=[Counter(v[2]) for v in data if min(2,polys[v[1]].degrees()[2])==degree]
        print('degree group',degree,'charts',len(select),sum(select,Counter()))
