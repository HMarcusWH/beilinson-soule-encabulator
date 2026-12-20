"""Recompute the charts using direct substitution, determinants and raw chain ranks."""
import json,os
from collections import Counter,defaultdict
from itertools import combinations
from functools import lru_cache
from multiprocessing import get_context
from atlas import R,X,here,one,zero
from audit_atlas import factor
import kernels as K
import raw

def prepare():
    global groups,levels
    groups=defaultdict(list)
    for k,d in K.degree.items():
        linear=tuple(i for i,v in enumerate(d) if v==1)
        groups[len(d),linear].append(k)
    levels=[]
    for i,(name,_) in enumerate(K.groups):
        n=len(K.degree[name])
        h=raw.gain(n,tuple(K.edges[name]))
        levels.append(h)
        # Adding independent pairs does not change this gain.
        for r in range(max(n,4),9):
            assert h==raw.gain(r,tuple(K.edges[name]))

def candidates(r,i):
    p=K.groups[i][0]
    D=K.degree[p]
    P=set(range(len(D)))
    required={j for j,t in enumerate(D) if t==1}
    if len(P)>r:
        return
    for (n,linear),keys in groups.items():
        for S in combinations(range(r),n):
            if len(P.union(S))<r:
                continue
            if linear and required:
                if not required.issubset(S) or any(S[j] not in P for j in linear):
                    continue
            for k in keys:
                if i<=K.order[k] and (k!=p or set(S)!=P):
                    yield k,S

def allowed(r,s,t):
    a,U=s
    b,V=t
    if len(set(U).union(V))!=r:
        return False
    A={i for i,d in zip(U,K.degree[a]) if d==1}
    B={i for i,d in zip(V,K.degree[b]) if d==1}
    return not (A and B) or (A.issubset(V) and B.issubset(U))

def coeffs(p):
    rows=[{} for _ in range(p.degrees()[0]+1)]
    for m,h in p.to_dict().items():
        rows[m[0]][(0,)+m[1:]]=h
    return [R.from_dict(t) for t in rows]

def substitute(A,B):
    m=len(A)-1
    n=len(B)-1
    if not n:
        return B[0]
    if m==1:
        return sum(t*(-A[0])**j*A[1]**(n-j) for j,t in enumerate(B))
    rows=[]
    for f,k in ((A,n),(B,m)):
        for j in range(k):
            rows.append([0]*j+f+[0]*(k-j-1))
    @lru_cache(None)
    def det(cols):
        if not cols:
            return one
        w=rows[len(rows)-len(cols)]
        return sum((-1)**j*w[a]*det(cols[:j]+cols[j+1:]) for j,a in enumerate(cols) if w[a])
    return det(tuple(range(m+n)))

def check(task):
    r,i=task
    C=list(candidates(r,i))
    if not C:
        return None
    name=K.groups[i][0]
    P=coeffs(K.template[name])
    linear=len(P)==2
    pts=[(one,zero),(zero,one),(one,one),(-one,one)]
    for v in X[1:r]:
        pts.extend([(v,one),(one,v)])
    if linear:
        b,a=P
        pts.extend([(-b,a),(a,-b)])
    bad={str(h) for (a,b),(u,v) in combinations(pts,2) for h in factor(a*v-b*u)}
    bins=defaultdict(list)
    counts=Counter(candidates=len(C))
    for k,S in C:
        q=K.template[k].compose(*(tuple(X[j] for j in S)+X[len(S):]))
        B=coeffs(q)
        f=substitute(P,B)
        assert f
        for g in factor(f):
            label=str(g)
            if label in bad:
                counts['excluded']+=1
            elif linear and 1 in g.degrees():
                counts['linear']+=1
            elif linear and sum(bool(d) for d in g.degrees())==1:
                counts['constant']+=1
            else:
                bins[label].append((k,S))
    out=[]
    for t,keys in bins.items():
        if linear and not all(allowed(r,s,u) for s,u in combinations(keys,2)):
            counts['incompatible']+=1
            continue
        target=max([levels[i]]+[levels[K.order[k]] for k,_ in keys]) if linear else levels[i]
        edges=tuple(sorted(set(K.edges[name]+[e for key in keys for e in K.links(key)])))
        actual=raw.gain(r,edges)
        assert actual>=target
        if actual==target:
            counts['lift']+=1
        else:
            counts['extra']+=1
            out.append([t,sorted(keys),actual])
    assert json.loads(json.dumps([r,i,counts,sorted(out)]))==stored[r,i],(r,i,counts,stored[r,i][2])
    return r,i

if __name__=='__main__':
    K.init()
    raw.check()
    prepare()
    data=json.loads((here/'intersections.json').read_text())
    stored={(v[0],v[1]):v for v in data}
    tasks=[(r,i) for r in range(4,9) for i in range(len(K.groups))]
    passed=set()
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for j,res in enumerate(pool.imap_unordered(check,tasks),1):
            if res:
                passed.add(res)
            if j%100==0:
                print(j,'tasks checked',flush=True)
    assert passed==stored.keys() and len(passed)==len(data)
    print(len(passed),'nonempty charts verified')
