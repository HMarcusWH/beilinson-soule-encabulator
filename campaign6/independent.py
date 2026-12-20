"""Independent audit of symbolic families with FLINT. No imports from discovery."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations as choose, permutations
from flint import fmpz_mat as Mat, fmpq_mpoly_ctx
from pathlib import Path
import json
import hashlib


def parity(w):
    return (-1)**sum(a>b for i,a in enumerate(w) for b in w[i+1:])


def delta(rows,cols):
    return Mat([[(-1)**w.index(next(iter(set(w)-set(v)))) if set(v)<set(w) else 0
                 for w in cols] for v in rows])


def join(A,B):
    return Mat(A.tolist()+B.tolist())


def audit(r,curve=False):
    ctx=fmpq_mpoly_ctx.get(tuple('xyz'[:r]))
    one=ctx.constant(1)
    zero=ctx.constant(0)
    pts=[(one,zero),(zero,one),(one,one),(-one,one)]
    for v in ctx.gens():
        pts.extend([(v,one),(one,v)])
    if curve:
        x,y=ctx.gens()
        pts.extend([(x*y,one),(one,x*y)])
        poly=x*x*y-x*y*y-x*y+1
    n=len(pts)
    perm=[pts.index((b,a)) if i!=3 else 3 for i,(a,b) in enumerate(pts)]
    labels=range(n)
    pairs=list(choose(labels,2))
    triples=list(choose(labels,3))
    full=list(choose(labels,5))
    sextets=list(choose(labels,6))
    double=[w for w in full if w[0:2]==(0,1)]
    H=Mat([[int(w[2:]==t) for t in triples] for w in double])
    R=Mat(len(triples),len(triples))
    for j,w in enumerate(triples):
        v=tuple(perm[k] for k in w)
        R[j,j]+=1
        i=triples.index(tuple(sorted(v)))
        R[i,j]+=parity(v)
    # Impose d c = 0 and (1 + rho)c = 0 on all triples, including the anchors.
    G=join(delta(pairs,triples),R)
    U,nullity=G.nullspace()
    V=Mat([row[:nullity] for row in U.tolist()])
    assert V.rank()==nullity and (G*V).is_zero()
    symbolic=H*V

    @lru_cache(None)
    def det(i,j):
        a,b=pts[i]
        c,d=pts[j]
        return a*d-b*c

    def affine_value(w):
        a,b,c=w
        # (c-b)/(a-b). The image of b is zero and the image of a is one.
        return det(c,b)*pts[a][1],det(a,b)*pts[c][1]

    def factors(v):
        unit,fac=v.factor()
        t=one*unit
        for g,m in fac:
            t*=g**m
        assert t==v
        return [g/g.leading_coefficient() for g,m in fac]

    bad={str(q) for i,j in pairs for q in factors(det(i,j))}
    generic=[]
    special=defaultdict(list)
    polys={}
    active=[(i,w) for i,w in enumerate(triples) if 0 not in w]
    values={p:affine_value(p) for _,v in active for p in permutations(v)}
    # All comparisons are factored, even in the three-variable run.
    for i,w in active:
        a,b=values[w]
        for j,v in active:
            if j<i:
                continue
            for u in permutations(v):
                c,d=values[u]
                f=a*d-b*c
                edge=(i,j,parity(u))
                if not f or (curve and not f%poly):
                    generic.append(edge)
                elif curve:
                    continue
                else:
                    for p in factors(f):
                        if str(p) in bad or (r==3 and min(p.degrees())<2):
                            continue
                        polys[str(p)]=p
                        special[str(p)].append(edge)

    def aff_map(edges):
        # Every matching permutation contributes, including odd stabilizers.
        # This is a signed sum over the groupoid, not a component traversal.
        B=Mat(len(triples),len(triples))
        for i,j,s in edges:
            B[i,j]+=s
            if i!=j:
                B[j,i]+=s
        return B*V

    @lru_cache(None)
    def cross(a,b,c,d):
        return det(a,b)*det(c,d),det(a,c)*det(b,d)

    @lru_cache(None)
    def test(u,v):
        a,b=cross(*u)
        c,d=cross(*v)
        return a*d-b*c

    def projected(W,p):
        B=Mat(len(W),len(W))
        for i,w in enumerate(W):
            for j in range(i,len(W)):
                score=0
                for u in permutations(W[j]):
                    f=test(w[:4],u[:4])
                    if f and (p is None or f%p):
                        continue
                    g=test(w[1:],u[1:])
                    if not g or (p is not None and not g%p):
                        score+=parity(u)
                B[i,j]=B[j,i]=score
        return B

    base=aff_map(generic)
    rank=base.rank()
    if curve:
        P=projected(full,poly)
        D=P*delta(full,sextets)
        J=Mat([[int(w==v) for v in double] for w in full])
        L=P*J*symbolic
        left=Mat([s+[0]*D.ncols() for s in base.tolist()]+
                 [t+u for t,u in zip(L.tolist(),D.tolist())])
        assert left.rank()==rank+D.rank()
        result=[rank,nullity-rank,join(base,L).rank()-rank,D.rank()]
        print('curve affine rank, full kernel, projected rank, six-point rank', result,flush=True)
        assert result==[19,25,3,24]
        certificate=json.loads(Path(__file__).with_name('elliptic.json').read_text())
        def read(w,k):
            labels=list(choose(range(10),k))
            return Mat([[int(w.get(''.join(map(str,t)),0))] for t in labels])
        for item in certificate['witnesses']:
            c=read(item['c'],3)
            z=read(item['z'],5)
            w=read(item['w'],5)
            u=read(item['u'],6)
            assert (G*c).is_zero() and z==J*H*c
            # Verify affine vanishing without using the discovery coordinates.
            for i,_ in active:
                assert sum(s*c[j,0] for k,j,s in generic if k==i)+sum(
                    s*c[k,0] for k,j,s in generic if j==i and k!=j)==0
            assert (P*w).is_zero() and w+delta(full,sextets)*u==z
        return
    assert rank=={2:10,3:28}[r]
    assert join(base,projected(double,None)*symbolic).rank()==rank
    hist=Counter({str(rank):1})
    needs=[]
    for name,p in polys.items():
        A=aff_map(generic+special[name])
        k=A.rank()
        hist[str(k)]+=1
        assert join(A,base).rank()==rank
        if k==rank:
            continue
        if join(A,projected(double,p)*symbolic).rank()==k:
            continue
        P=projected(full,p)
        D=P*delta(full,sextets)
        J=Mat([[int(w==v) for v in double] for w in full])
        L=P*J*symbolic
        left=Mat([s+[0]*D.ncols() for s in A.tolist()]+
                 [t+u for t,u in zip(L.tolist(),D.tolist())])
        # Every vector in ker A maps under L into the column span of D.
        assert left.rank()==k+D.rank()
        if name=='x^2 - 2*x*y + 1':
            # Pruning §5. Expand the exterior product on the original labels.
            c=Mat(len(triples),1)
            for i,h in [(2,1),(3,-1)]:
                for j,l in [(4,1),(5,-1)]:
                    for m,z in [(2,1),(3,1),(6,-1),(7,-1)]:
                        if i!=m:
                            w=(i,j,m)
                            c[triples.index(tuple(sorted(w))),0]+=h*l*z*parity(w)
            assert (G*c).is_zero()
            edges=generic+special[name]
            for i,_ in active:
                assert sum(s*c[j,0] for k,j,s in edges if k==i)+sum(
                    s*c[k,0] for k,j,s in edges if j==i and k!=j)==0
            u=Mat([[2 if w in [(0,1,2,3,4,6),(0,1,2,3,4,7)] else 0] for w in sextets])
            target=P*J*H*c
            assert not target.is_zero() and target==D*u
            print('Quadratic deletion fails, explicit two-term filling passed',flush=True)
        needs.append(name)
    fp=sorted([sorted([list(map(int,powers)),str(c)] for powers,c in q.to_dict().items())
               for q in polys.values()])
    key=hashlib.sha256(json.dumps(fp,separators=(',',':')).encode()).hexdigest()
    return dict(hist),sorted(needs),key


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    source=json.loads(Path(__file__).with_name('symbolic.json').read_text())
    for i in [2,3]:
        hist,needs,key=audit(i)
        print(i,'pairs',hist,'six-point cases',needs,flush=True)
        assert hist==source[str(i)]['rank_counts']
        assert key==source[str(i)]['polynomials_digest']
        assert needs==sorted(k.replace('**','^') for k in source[str(i)]['exceptional_fillings'])
    audit(2,curve=True)
