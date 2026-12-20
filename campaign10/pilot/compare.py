"""Diagnostic only. Test a much smaller candidate list on all nonzero tails."""
from transport import *
def try_one(row):
    F,face,z,raw=setup(row)
    active=set(z)
    W=sorted((w for w in combinations(range(12),5) if w in active or
              any(len(set(w)&set(t))>=4 for t in z)),key=lambda w:w not in active)
    H,n=F.quotient(W)
    groups={}
    C=[]
    for w in W:
        i,s=H[w]
        if s and i not in groups:
            groups[i]=(w,s)
            continue
        v,b=groups[i] if s else (w,0)
        A=face(w).copy()
        A.subtract({r:s*b*x for r,x in face(v).items()})
        if clean(A):C.append((w,clean(A)))
    E=prune(C,raw)
    return int(bool(solve([r for w,r in E],raw)))
if __name__=='__main__':
    args=[(e['chart'],e['curve'],e['column'],e['points'],e['g'],e['t']) for e,t in leftover()]
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        out=[]
        for i,k in enumerate(pool.imap(try_one,args),1):
            out.append(k)
            if i%100==0:print(i,Counter(out),flush=True)
    print(Counter((s if r[0]!=2 else 6,bool(e['aux']),k) for (e,t),(s,r),k in zip(leftover(),final(),out,strict=True)))
    print('total',Counter(out))
    if sys.argv[1:]==['--generate']:save('compare.json.gz',out)
    else:assert not sys.argv[1:] and get('compare.json.gz')==out
