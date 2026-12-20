"""Complete exterior kernels on the pilot supports, including unseen directions."""
from pathlib import Path
import sys, gzip, json, os
from collections import Counter
from multiprocessing import get_context
from math import gcd,lcm
from fractions import Fraction
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home.parent/'campaign10'))
from convert import P, reduce_edges,parse,poly,solved
import check_moves as V

def additional(t):
    M=P.test(t)[1]
    cols=[P.Matrix([c for a,b,c in t])]
    for v in M.nullspace():
        if P.Matrix.hstack(*cols,v).rank()>len(cols):
            k=lcm(*[b.q for b in v])
            cols.append(v*k)
    assert len(cols)==M.cols-M.rows
    return [[(a,b,int(c)) for (a,b,_),c in zip(t,v)] for v in cols[1:]]

def extra_moves(t,g,t0,C,init):
    T=P.indexed([(a,b,h) for a,b,h in t if h])
    cols=[r for p,r in C]+[P.indexed(init)]
    ans=P.solve(cols,T)
    if not ans:return None
    scale=str(ans.pop(len(C),0))
    tri=[[C[k][0][0],C[k][0][1],str(c)] for k,c in ans.items()]
    grouped=Counter()
    for a,b,h in reduce_edges(solved(t0,None,1,[None,None,tri]),poly(g)):
        grouped[tuple(sorted([a.key(),b.key()]))]+=h
    return [scale,[[str(h),a,b] for (a,b),h in sorted(grouped.items()) if h]]

def seek(task):
    rec,g,t=task
    ext=additional(t)
    slots=[[q,None] for q in ext]
    if not ext:return []
    for case in range(4):
        t0=t if case<2 else P.extended(t,2)
        if case==3 and len(t0)>44:continue
        C=P.prune(list(P.candidates(P.package(t0),t0,g,cut=case%2==0)),P.indexed(t))
        for j,(q,sol) in enumerate(slots):
            if sol:continue
            val=extra_moves(q,g,t0,C,t)
            if val:slots[j][1]=[case,*val]
        if all(r for q,r in slots):break
    return slots

def verify(args):
    task,slots=args
    rec,g,t=task
    assert [q for q,sol in slots]==[[list(k) for k in q] for q in additional(t)]
    for q,sol in slots:
        if sol:
            level,b,moves=sol
            data=moves+[[str(Fraction(b)*Fraction(a)),u,v] for a,u,v in rec[-1] if Fraction(b)]
            V.verify((rec[:-1]+[data],g,q))
    return len(slots)
def source():
    return [v for v in V.cases() if len(v[2])!=1]
if __name__=='__main__':
    args=source()
    path=home/'additional.json.gz'
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        if sys.argv[1:]==['--generate']:
            out=[]
            for j,row in enumerate(pool.imap(seek,args),1):
                out.append(row)
                if j%40==0:print(j,Counter(s[0] if s else 'miss' for r in out for q,s in r),flush=True)
            path.write_bytes(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0))
        out=json.load(gzip.open(path))
        print('checked dimensions',sum(pool.imap(verify,zip(args,out,strict=True))))
        print('status',Counter(s[0] if s else 'miss' for r in out for q,s in r))
