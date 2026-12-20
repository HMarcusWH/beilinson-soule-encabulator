"""Recompute the 554 exceptional spans in coordinates on affine relations."""
import gzip
import json
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations
import flint as fl
from verify import sign,checker,here,read

M=fl.fmpz_mat

def kernel(A):
    V,h=A.nullspace()
    assert h==A.ncols()-A.rank() and (A*V).is_zero()
    return M([row[:h] for row in V.tolist()]) if h else M(A.ncols(),0)

def basis(rows):
    B,_,n=M(rows).rref()
    return B.tolist()[:n]

def relabel(edges,S):
    labels=[0,1,2,3]+[4+2*i+j for i in S for j in (0,1)]
    def lift(w):
        return tuple(labels[k] for k in w)
    return [(lift(w),lift(t),s) for w,t,s in edges]

@lru_cache(None)
def ambient(r):
    ws=list(combinations(range(2,2*r+4),3))
    E=[edge for m,L in generic.items() for S in combinations(range(r),int(m))
       for edge in relabel(L,S)]
    return ws,E

@lru_cache(1024)
def space(r,keys):
    ws,base=ambient(r)
    edges=list(base)
    for k,S in keys:
        edges.extend(relabel(atlas[k],S))
    # Write 2t-h_0 dt as a linear combination e of signed affine relations.
    # The unanchored part e' gives 2t. Check anti-invariance on e', and
    # impose 2e_anchored + h_0 d e' = 0 separately.
    constraints=defaultdict(lambda:[0]*len(edges))
    G=M(len(ws),len(edges))
    idx={w:i for i,w in enumerate(ws)}
    for j,(w,t,s) in enumerate(edges):
        for v,h in ((w,1),(t,-s)):
            if v[0]==1:
                constraints[v][j]+=2*h
                continue
            G[idx[v],j]+=h
            inv=tuple(a^1 if a>=4 else a for a in v)
            constraints[v][j]+=h
            constraints[tuple(sorted(inv))][j]+=sign(inv)*h
            for i in range(3):
                constraints[(1,)+v[:i]+v[i+1:]][j]+=(-1)**i*h
    V=G*kernel(M(list(constraints.values())))
    return basis(V.transpose().tolist())

def check(r,i,g,extras,h):
    p=groups[i][0]
    degrees=fl.fmpq_mpoly(p,ctx).degrees()
    S=tuple(j for j,d in enumerate(degrees) if d)
    keys=((p,S),)+tuple((t,tuple(T)) for t,T in extras)
    if degrees[0]>1:
        assert len(extras)==1
    V=space(r,keys)
    assert len(V)==r+h
    ws,_=ambient(r)
    L=basis([v for key in keys for v in space(r,(key,))])
    assert M(V+L).rank()==len(V)
    if len(L)==len(V):
        stats[r,'single span']+=1
        return
    W=L.copy()
    for j in range(r):
        rows=[row for w,row in zip(ws,M(V).transpose().tolist()) if 2*j+4 in w or 2*j+5 in w]
        W.extend((kernel(M(rows)).transpose()*M(V)).tolist())
    W=basis(W)
    if len(W)==len(V):
        stats[r,'smaller supports']+=1
        return
    assert r==4
    match,_=checker(p,g)
    active=[j for j,v in enumerate(zip(*V)) if any(v)]
    words=[(0,1)+ws[j] for j in active]
    Z=M([[match(w,t) for t in words] for w in words])
    def projected(rows):
        return (Z*M([[v[j] for j in active] for v in rows]).transpose()).rank()
    a,b=projected(V),projected(W)
    dims,answers=records.pop((r,i,g))
    assert dims==[len(V)-r,len(L)-r,len(W)-r,a,b]
    if a==b:
        stats[r,'projected span']+=1
        assert not answers
        return
    assert not b and len(answers)==a
    T=[]
    for col,u in answers:
        e=witnesses.pop((i,g,col))
        assert e['p']==p and e['u']==u
        t=read(e['t'],3)
        assert set(t)<=set(ws) and all(v.denominator==1 for v in t.values())
        T.append([int(t[w]) for w in ws])
    assert M(V+T).rank()==len(V) and projected(T)==a
    stats[r,'boundary']+=1
    stats[r,'fillings']+=len(T)

if __name__=='__main__':
    ctx=fl.fmpq_mpoly_ctx.get(tuple('abcdefgh'))
    generic,atlas,groups=json.load(gzip.open(here/'atlas.json.gz'))
    # Verify the priority order assumed in the joint support argument.
    assert len(groups)==241 and sum(len(g) for k,g in groups)==len(atlas)==35676
    for i,(p,G) in enumerate(groups):
        deg=fl.fmpq_mpoly(p,ctx).degrees()
        assert p in G and deg[0]==min(d for d in deg if d)
        assert (deg[0]==1)==(i<191) and sum(deg)<=6
    data=json.loads((here/'intersections.json').read_text())
    assert len(data)==667 and sum(len(x[3]) for x in data)==554
    assert sum(x[2].get('lift',0) for x in data)==1415124
    assert sum(x[2]['candidates'] for x in data)==1579540
    out=json.load(gzip.open(here/'solutions.json.gz'))
    records={(r,i,g):(d,ans) for r,i,g,d,ans in out['records']}
    entries=json.loads((here/'witnesses.json').read_text())
    witnesses={(e['chart'],e['g'],e['column']):e for e in entries}
    assert len(records)==len(out['records'])==36 and len(witnesses)==len(entries)==22
    stats=Counter()
    for r,i,counts,extra in data:
        assert len(extra)==counts.get('extra',0)
        for g,keys,h in extra:
            check(r,i,g,keys,h)
    assert not records and not witnesses
    assert sorted([r,t,n] for (r,t),n in stats.items())==out['summary']
    print('All exceptional spans confirmed',stats)
