"""Look for combinations of five-point words with bad reduction."""
from wedge import *
def as_matrix(cols,target):
    names=sorted({k for r in cols+[target] for k in r})
    return fl.fmpz_mat([[r.get(k,0) for r in cols+[target]] for k in names])
def solve(cols,target):
    if not cols:return None
    M=as_matrix(cols,target)
    A,d,n=M.rref()
    rows=A.tolist()[:n]
    J=[next(i for i,v in enumerate(row) if v) for row in rows]
    if J and J[-1]==len(cols):return None
    ans={j:fl.fmpq(row[-1],d) for j,row in zip(J,rows) if row[-1]}
    assert M*fl.fmpq_mat([[ans.get(i,0)] for i in range(len(cols))]+[[-1]])==fl.fmpq_mat(M.nrows(),1)
    return ans
def strong(r):return frozenset((k,int(v)) for k,v in r.items() if v)

def package(t):
    return [(function(a),function(b)) for r,s,h in t for a,b in [(r,s),(s,r)]]
def residues(target):
    return {k for a,b in target for k in [(a,b),(b,a)]}
def data(t):
    return {(r,s):h for r,s,h in t}
def pick(G,i,j):
    a,b=G[i]
    c,d=G[j]
    return (a,b,c,d)
def candidate(G,i,j,g):
    a,b,c,d=pick(G,i,j)
    # x=(1-v)/(u-v), y=ux, u=a/b, v=c/d
    X=b*(d-c)
    H=a*d-b*c
    Y=a*(d-c)
    assert H and X and Y and X!=H and Y!=H and X!=Y
    # Normalize all five face symbols under signed permutations.
    terms=[(X,H,1),(Y,H,-1),(a,b,1),(c,d,-1),(c*b,d*a,1)]
    delta=Counter()
    for v,w,q in terms:
        n,s=normal(v,w)
        if s:delta[n]+=s*q
    return clean(delta)
def indexed(t):
    T=Counter()
    for (a,b),c in data(t).items():
        n,s=normal(function(a),function(b))
        assert s
        T[n]+=c*s
    assert len(T)==len(t)
    return T
def candidates(G,t,g,cut=True):
    seen=set()
    support=residues(data(t))
    for i,j in combinations(range(len(G)),2):
        a,b,c,d=pick(G,i,j)
        if cut and coord(c*b,d*a) not in support:continue
        X=candidate(G,i,j,g)
        if not X or strong(X) in seen:continue
        seen.update((strong(X),strong({k:-v for k,v in X.items()})))
        yield (i,j),X
def prune(C,T):
    while C:
        n=Counter(k for pair,r in C for k in r if k not in T)
        single={k for k,v in n.items() if v<2}
        if not single:break
        C=[(pair,r) for pair,r in C if single.isdisjoint(r)]
    return C
def work(args):
    t,g,full=args
    G=package(t)
    T=indexed(t)
    C=prune(list(candidates(G,t,g,cut=not full)),T)
    for h in [0,1]:
        C0=[(p,r) for p,r in C if h or T.keys()>=r.keys()]
        ans=solve([r for p,r in C0],T)
        if ans:
            return [h,len(C0),[[*C0[i][0],str(v)] for i,v in ans.items()]]
    return [2,len(C),[]]

def inputs():
    E=json.load(gzip.open('campaign9/witnesses.json.gz'))
    R=get('tails.json.gz')
    assert all([e['chart'],e['curve'],e['column']]==r[:3] for e,r in zip(E,R,strict=True))
    return [(r[-1],e['g']) for e,r in zip(E,R) if r[-1]]
if __name__=='__main__':
    args=inputs()
    full=sys.argv[1:]==['--expand']
    if full:
        base=get('narrow.json.gz')
        args=[a for a,r in zip(args,base) if r[0]==2]
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        out=[]
        for i,k in enumerate(pool.imap(work,[(t,g,full) for t,g in args],chunksize=2),1):
            out.append(k)
            if i%50==0:print(i,Counter(r[0] for r in out),flush=True)
    save('wide.json.gz' if full else 'narrow.json.gz',out)
    print(len(out),Counter(r[0] for r in out),Counter(len(r[2]) for r in out),max([r[1] for r in out]+[0]))
