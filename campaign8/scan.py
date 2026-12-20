"""Enumerate the two-constraint charts after the joint support tests."""
import kernels as K
from atlas import *

def init():
    global levels,specs
    K.init()
    levels=K.levels()
    specs=defaultdict(list)
    for k,d in K.degree.items():
        specs[d].append(k)

def pivot(i):
    k=K.groups[i][0]
    return k,tuple(range(len(K.degree[k])))

def possible(r,i):
    p,S=pivot(i)
    m=len(S)
    d=K.degree[p]
    outside=tuple(range(m,r))
    for D,keys in specs.items():
        n=len(D)
        if n<len(outside) or n>r:
            continue
        if d[0]>1 and 1 in D:
            continue
        if d[0]==1 and any(a==1 for a in D[n-len(outside):]):
            continue
        for shared in combinations(S,n-len(outside)):
            if 1 in D and any(b==1 and j not in shared for j,b in enumerate(d)):
                continue
            U=shared+outside
            for k in keys:
                if K.order[k]>=i and (k,U)!=(p,S):
                    yield k,U

def jobs():
    for r in range(4,9):
        for i in range(len(K.groups)):
            m=len(K.degree[K.groups[i][0]])
            if m<=r<=m+3 and next(possible(r,i),None):
                yield r,i

def compatible(r,u,v):
    a,U=u
    b,V=v
    if len(set(U)|set(V))!=r:
        return False
    A,B=K.degree[a],K.degree[b]
    if 1 in A and 1 in B:
        return (all(d>1 or j in V for j,d in zip(U,A)) and
                all(d>1 or j in U for j,d in zip(V,B)))
    return True

def ranktest(r,keys):
    cols,A=K.system(r,keys)
    return len(cols)-A.rank()

def analyze(job):
    r,i=job
    k,S=pivot(i)
    p=K.template[k]
    d=K.degree[k][0]
    stats=Counter()
    bins=defaultdict(list)
    forbidden=set()
    # Eliminate a. On a linear chart exclude zero denominators and collisions.
    n=2*r+4
    if d==1:
        b=p.subs({'a':0})
        a=p//X[0]
        pts=points[:4]+[(-b,a),(a,-b)]+points[6:n]
    else:
        pts=points[:4]+points[6:n]
    for (a0,b0),(a1,b1) in combinations(pts,2):
        forbidden.update(str(h) for h in factors(a0*b1-b0*a1))
    for key in possible(r,i):
        stats['candidates']+=1
        q=K.expand(*key)
        if q.degrees()[0]:
            f=p.resultant(q,'a')
            assert f
            gs=factors(f)
        else:
            gs=[q]
        for g in gs:
            t=str(g)
            if t in forbidden:
                stats['excluded']+=1
            elif d==1 and 1 in g.degrees():
                stats['linear']+=1
            elif d==1 and len(support(g))==1:
                stats['constant']+=1
            else:
                bins[t].append(key)
    extra=[]
    for t,keys in bins.items():
        if d==1 and any(not compatible(r,u,v) for u,v in combinations(keys,2)):
            stats['incompatible']+=1
            continue
        h=ranktest(r,[(k,S)]+keys)
        bound=levels[i] if d>1 else max([levels[i]]+[levels[K.order[q]] for q,_ in keys])
        assert h>=bound
        if h==bound:
            stats['lift']+=1
            continue
        stats['extra']+=1
        extra.append([t,sorted(keys),h])
    return r,i,dict(stats),sorted(extra)

if __name__=='__main__':
    from multiprocessing import get_context
    import os
    init()
    todo=list(jobs())
    print('nonempty charts',len(todo),Counter(r for r,i in todo),flush=True)
    records=[]
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for j,record in enumerate(pool.imap_unordered(analyze,todo),1):
            records.append(record)
            if j%50==0:
                print(j,'charts checked',flush=True)
    records.sort()
    body='[\n'+',\n'.join(json.dumps(a,sort_keys=True,separators=(',',':')) for a in records)+'\n]\n'
    path=here/'intersections.json'
    if sys.argv[1:]==['--generate']:
        path.write_text(body)
    else:
        assert not sys.argv[1:] and path.read_text()==body
    for r in range(4,9):
        print(r,'pairs',sum((Counter(t[2]) for t in records if t[0]==r),Counter()))
