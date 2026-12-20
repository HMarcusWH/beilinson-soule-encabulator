"""Recompute the failed spaces and test the pure moves on retained and fresh rows."""
from convert import P,home
import check_moves as V
import flint as fl
from collections import Counter
import gzip,json,sys,os
from multiprocessing import get_context

def project(u):
    a,b=map(V.f,u)
    # Use the same signed projective naming as the original separating functional.
    n,z=P.normal(a,b)
    assert z
    return n,z

def row_names(C):
    return sorted(set().union(*(set(x) for x in C)))

def rank(C):
    K=row_names(C)
    return fl.fmpz_mat([[q.get(k,0) for q in C] for k in K]).rank()

def primes(a):
    unit,fac=a.factor()
    return {str(f/f.leading_coefficient()) for f,k in fac}

def extend(job):
    ((e,t),(stage,r)),neg,task=job
    moves,g,tail=task
    assert stage==5 and r[0]==2 and moves[:3]==neg[:3] and t==tail
    T=P.indexed(t)
    C=[col for tag,col in P.prune(list(P.candidates(P.package(r[3]),r[3],g,cut=True)),T)]
    K=row_names(C+[T])
    J,z=neg[-2:]
    H={K[i]:fl.fmpq(c) for i,c in zip(J,z,strict=True)}
    def dot(X):return sum(v*X.get(k,0) for k,v in H.items())
    assert dot(T)==1 and not any(dot(X) for X in C)
    first=None
    N=[]
    for j,m in enumerate(moves[-1]):
        Y=V.column(m,V.f(g))
        out=Counter()
        for u,h in Y.items():
            n,s=project(u)
            out[n]+=s*h
        N.append(out)
        if first is None and dot(out):
            old=set().union(*(primes(V.f(a))|primes(V.f(b))|primes(V.f(a)-V.f(b)) for a,b,h in r[3]))
            new=set().union(*(primes(V.f(a))|primes(V.f(b))|primes(V.f(a)-V.f(b)) for a,b in Y))
            first=[j,str(dot(out)),sorted(new-old)]
    assert first is not None
    h=rank(C)
    assert h==neg[-3] and rank(C+[T])==h+1
    Hnew=rank(C+N)
    assert rank(C+N+[T])==Hnew
    return [*neg[:3],h,Hnew,len(row_names(C+N))-len(K),first]

if __name__=='__main__':
    args=[(u,r) for u,r in zip(P.leftover(),P.final(),strict=True) if r[1][0]==2]
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        out=list(pool.imap(extend,zip(args,P.get('negative.json.gz'),[v for v in V.cases() if v[0][3]==6],strict=True)))
    assert len(out)==56
    print(len(out),'eliminated',Counter(x[4]-x[3] for x in out),sum(bool(x[-1][-1]) for x in out),'using new factors')
    path=home/'frontier.json'
    if sys.argv[1:]==['--generate']:path.write_text(json.dumps(out,separators=(',',':'))+'\n')
    else:assert json.loads(path.read_text())==out
