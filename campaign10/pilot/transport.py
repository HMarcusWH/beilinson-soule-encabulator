"""Final recovery. Allow differences of congruent five-words. No six-chain used."""
from verify import *
from spaces import Curve
from itertools import permutations
from examples import sign

def residual():
    return [(e['chart'],e['curve'],e['column'],e['points'],e['g'],e['t'])
            for (e,t),(_,r) in zip(leftover(),final(),strict=True) if r[0]==2]
def setup(row):
    i,j,k,points0,g,t=row
    C=decode(points0)
    P=points(C)
    D=[[a*t-b*s for s,t in P] for a,b in P]
    @lru_cache(None)
    def four(w):
        a,b,c,d=w
        return normal(D[a][c]*D[b][d],D[a][d]*D[b][c])
    @lru_cache(None)
    def face(w):
        out=Counter()
        for i in range(5):
            n,s=four(w[:i]+w[i+1:])
            if s:out[n]+=(-1)**i*s
        return clean(out)
    z=h(0,h(1,read(t,3,2,12)))
    raw=Counter()
    for w,s in z.items():
        raw.update({n:s*a for n,a in face(w).items()})
    return Curve(C,g),face,z,clean(raw)

def attempt(row):
    F,face,z,raw=setup(row)
    words=list(combinations(range(12),5))
    levels={}
    for w in words:
        levels[w]=5-max(len(set(w)&set(t)) for t in z)
    Q,n=F.quotient(words)
    groups={}
    C=[]
    for w in sorted(words,key=lambda w:(levels[w],w)):
        i,s=Q[w]
        if s and i not in groups:
            groups[i]=(w,s)
            continue
        v,b=groups[i] if s else (w,0)
        A=face(w).copy()
        A.subtract({r:s*b*x for r,x in face(v).items()})
        if not clean(A):continue
        C.append(((w,v,s*b),clean(A)))
    for level in sorted(set(levels.values())):
        E=prune([(q,r) for q,r in C if levels[q[0]]<=level],raw)
        ans=solve([r for q,r in E],raw)
        if ans:
            proof=[]
            for l,c in ans.items():
                (w,v,s),_=E[l]
                # Provide the actual matching permutation, including odd stabilizers.
                p=next(t for t in permutations(range(5)) if sign(t)==(s or -1)
                       and F.agree(w,tuple(v[h] for h in t)))
                proof.append([w,v,p,str(c if s else c/2)])
            return [*row[:3],level,len(E),proof]
    raise ValueError(row[:3])

def attest(pair):
    row,entry=pair
    F,face,z,raw=setup(row)
    assert list(row[:3])==entry[:3] and raw
    # Compare both normalized coordinates by cross multiplication modulo g.
    # This check is independent of the sampling and partition used above.
    col=[]
    for w,v,p,c in entry[5]:
        w,v=tuple(w),tuple(v)
        assert tuple(sorted(set(w)))==w and tuple(sorted(set(v)))==v
        assert len(w)==len(v)==5 and min(w+v)>=0 and max(w+v)<12
        assert sorted(p)==list(range(5)) and Q(c)
        assert max(5-max(len(set(a)&set(t)) for t in z) for a in (w,v))<=entry[3]
        ordered=tuple(v[h] for h in p)
        def ratio(q,m):
            a,b,c=q[:3]
            d=q[m]
            return F.D[a][c]*F.D[b][d],F.D[a][d]*F.D[b][c]
        for j in (3,4):
            a,b=ratio(w,j)
            u,h0=ratio(ordered,j)
            assert not (a*h0-b*u)%F.g
        r=face(w).copy()
        r.subtract({k:sign(p)*x for k,x in face(v).items()})
        col.append(clean(r))
    M=Matrix(as_matrix(col,raw).tolist())
    y=M[:,-1]
    A=M[:,:-1]
    sol=Matrix([Q(v[-1]) for v in entry[5]])
    assert A*sol==y and A*Matrix([0]+list(sol[1:,:]))!=y
    I=list(A.T.rref()[1])
    assert len(I)==A.cols
    return A[I,:],y[I,:],sol

if __name__=='__main__':
    args=residual()
    assert len(args)==56
    make=sys.argv[1:]==['--generate']
    path='transport.json.gz'
    if make:
        with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
            rows=[]
            for j,k in enumerate(pool.imap(attempt,args),1):
                rows.append(k)
                if j%8==0:print(j,Counter(v[3] for v in rows),flush=True)
        save(path,rows)
    rows=get(path)
    print('levels',Counter(v[3] for v in rows),'lengths',Counter(len(v[5]) for v in rows),flush=True)
    target='transport-rank.json.gz'
    native=Engine() if make else Engine(get(target))
    if make:from encabulator_mcp.core_ops import core_witness_check
    count=0
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        for B,y,sol in pool.imap(attest,zip(args,rows,strict=True)):
            if B.rows<=24:
                ans=native.call(B,y)
                assert Matrix(list(map(Q,ans['solution'])))==sol
                if make:
                    assert core_witness_check(matrix=pack(B),rhs=list(map(str,y)),kind='solution',witness=list(map(str,sol)))=={'verified':True}
                count+=1
    assert native.used==set(native.records)
    print(len(rows),'five-point lift checks,',count,'native witnesses,',len(native.records),'distinct systems')
    if make:save(target,native.records)
