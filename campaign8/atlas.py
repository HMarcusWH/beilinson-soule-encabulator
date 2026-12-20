"""Generate signed affine matches by normalizing the six label slots."""
from collections import defaultdict, Counter
from itertools import permutations, product, combinations
from functools import lru_cache
import flint as fl
from pathlib import Path
import sys
import json

if not __debug__:
    raise RuntimeError("Enable assertions for the certificate checks")

here=Path(__file__).resolve().parent
sys.path.append(str(here.parent/'campaign6'))
from model import sign

R=fl.fmpq_mpoly_ctx.get(tuple('abcdefgh'))
X=R.gens()
one=R.constant(1)
zero=R.constant(0)
points=[(one,zero),(zero,one),(one,one),(-one,one)]
for x in X:
    points.extend([(x,one),(one,x)])

def norm(p):
    return p/p.leading_coefficient()

def factors(p):
    unit,fac=p.factor()
    h=R.constant(unit)
    out=[]
    for f,m in fac:
        h*=f**m
        out.append(norm(f))
    assert h==p
    return out

@lru_cache(None)
def det(i,j):
    a,b=points[i]
    u,v=points[j]
    return a*v-b*u

@lru_cache(None)
def ratio(i,j,k):
    return det(k,i)*points[j][1],det(j,i)*points[k][1]

def pairs(w):
    return {(i-4)//2 for i in w if i>=4}

def support(p):
    return tuple(i for i,d in enumerate(p.degrees()) if d)

def canonical(w=(),m=0):
    if len(w)==6:
        yield w,m
        return
    for i in range(1,5+2*m):
        if i not in w[len(w)//3*3:]:
            yield from canonical(w+(i,),m+int(i==4+2*m))

def transformed(p,targets,flip,neg=0):
    src=support(p)
    degrees=p.degrees()
    out={}
    for powers,h in p.to_dict().items():
        v=[0]*8
        for i,j,b in zip(src,targets,flip):
            v[j]=degrees[i]-powers[i] if b else powers[i]
        out[tuple(v)]=(-h if neg and sum(powers)%2 else h)
    return norm(R.from_dict(out))

def maps(m):
    for pi in permutations(range(m)):
        for flip in product([0,1],repeat=m):
            image=(0,1,2,3)+tuple(4+2*pi[i]+(b^flip[i]) for i in range(m) for b in (0,1))
            yield pi,flip,image

def edge(w):
    a,b=w[:3],w[3:]
    u,v=sorted((tuple(sorted(a)),tuple(sorted(b))))
    return u,v,sign(a)*sign(b)

def templates():
    invalid={str(h) for i,j in combinations(range(16),2) for h in factors(det(i,j))}
    templ=defaultdict(set)
    polys={}
    n=0
    for w,m in canonical():
        n+=1
        a,b=ratio(*w[:3])
        u,v=ratio(*w[3:])
        f=a*v-b*u
        if not f:
            templ[(m,'')].add(w)
            continue
        for q in factors(f):
            k=str(q)
            if k in invalid:
                continue
            assert support(q)==tuple(range(m)),(w,k)
            templ[(m,k)].add(w)
            polys[k]=q
    generic=defaultdict(set)
    matches=defaultdict(set)
    for (m,k),ws in templ.items():
        for pi,flip,image in maps(m):
            if k:
                p=transformed(polys[k],pi,flip)
                group=matches[str(p)]
            else:
                group=generic[m]
            for w in ws:
                e=edge(tuple(image[i] for i in w))
                if e[0]!=e[1] or e[2]<0 or k:
                    group.add(e)
    return n,generic,matches

def generate():
    n,generic,edges=templates()
    seen=set()
    groups=[]
    for k in sorted(edges):
        if k in seen:
            continue
        p=fl.fmpq_mpoly(k,R)
        m=len(support(p))
        orbit={str(transformed(p,pi,flip,neg)) for pi,flip,_ in maps(m) for neg in (0,1)}
        assert orbit<=edges.keys()
        seen.update(orbit)
        def score(t):
            d=fl.fmpq_mpoly(t,R).degrees()[:m]
            return d[0],sum(d),len(t),t
        key=min(orbit,key=score)
        d=fl.fmpq_mpoly(key,R).degrees()[:m]
        groups.append(((d[0]!=1,m,-len(edges[key]),score(key)),key,sorted(orbit)))
    groups.sort()
    assert seen==edges.keys()
    print('normalized',n,'factors',len(edges),'orbits',len(groups),flush=True)
    print(Counter((len(support(fl.fmpq_mpoly(k,R))),1 in fl.fmpq_mpoly(k,R).degrees()) for _,k,o in groups))
    return generic,edges,groups

if __name__=='__main__':
    import gzip
    base,E,groups=generate()
    data=[{i:sorted(es) for i,es in base.items()}, {k:sorted(es) for k,es in E.items()},[[a,g] for _,a,g in groups]]
    raw=json.dumps(data,sort_keys=True,separators=(',',':')).encode()
    file=here/'atlas.json.gz'
    if sys.argv[1:]==['--generate']:
        file.write_bytes(gzip.compress(raw,mtime=0))
    else:
        assert not sys.argv[1:] and raw==gzip.decompress(file.read_bytes())
