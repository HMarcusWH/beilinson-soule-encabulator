"""Find new finite fillings by adjoining pairs on the same curve."""
from fill import *
from fractions import Fraction

def directions(C):
    seen=set()
    candidates=Counter()
    for a,b,c in C:
        seen.update([(a,b,c),(1/a,-b,-c)])
        candidates[-a,b,c]+=8
    for a,b,c in seen:
        for d,e,f in seen:
            candidates[a*d,b+e,c+f]+=1
            candidates[-a*d,b+e,c+f]+=1
    for i in range(-2,3):
        for j in range(-2,3):
            for h in (1,-1):
                candidates[Fraction(h),i,j]+=1
    for value in sorted(candidates,key=lambda v:(-candidates[v],abs(v[1])+abs(v[2]),v)):
        a,b,c=value
        if value in seen or (abs(a)==1 and b==c==0):continue
        seen.update([value,(1/a,-b,-c)])
        yield value

def system2(field,cols,k):
    six=[w for w in combinations(range(field.n),6) if w[:k]==tuple(range(k)) and w<=invert(w)[0]]
    return assemble(field,cols,six)

def problem(record,r):
    i,c,h,b,counts,extra=record
    j,d,n,m=r
    g,es,k=extra[j]
    C=decode(c)
    cols,A,V,U=split(edges(b),edges(es),h,k)
    return C,g,cols,primitive(V),primitive(U),n,m

def extended(problem,aux,level):
    C,g,cols,V,U,n,m=problem
    field=Curve(C+aux,g)
    D,Z,six=system2(field,cols,level)
    P,Y=Z*U,Z*V
    d=U.ncols()
    ids=[t-d for t in pivots(fl.fmpq_mat(glue(P,Y))) if t>=d]
    assert len(ids)==n-m
    T=M([[row[v] for v in ids] for row in Y.tolist()])
    B=glue(P,D)
    props=propose(B,T)
    if props is not None:
        return B,T,six,ids,props

def try_aux(record,r,engine):
    p=problem(record,r)
    C,g,cols,V,U,n,m=p
    for value in directions(C):
        aux=[value]
        L=points(C+aux)
        f=fl.fmpq_mpoly(g,R)
        if any(not (a*t-b*s)%f for (a,b),(s,t) in combinations(L,2)):
            continue
        v=extended(p,aux,2)
        if v is not None:
            return [encode(aux),2,certify(*v,U,engine),True]
    return None

def work(job):
    K.base={}
    i,j=job
    path=temp/f'aux{i}-{j}.gz'
    if path.exists():
        return i,j,json.load(gzip.open(path))[0]
    q=json.load(gzip.open(temp/f'curve{i}.gz'))
    residual=json.loads((temp/f'space{i}.json').read_text())[2]
    r=next(t for t in residual if t[0]==j)
    engine=Engine()
    try:
        sol=try_aux(q,r,engine)
    except Exception as exc:
        raise RuntimeError(i,j,str(exc)) from exc
    if sol is not None:
        path.write_bytes(gzip.compress(json.dumps([sol,engine.records],default=int).encode(),mtime=0))
    return i,j,sol

if __name__=='__main__':
    from multiprocessing import get_context
    import os
    temp=Path(sys.argv[1])
    jobs=[]
    for f in temp.glob('cert*.gz'):
        (i,L,*mode),rec=json.load(gzip.open(f))
        jobs.extend((i,j) for j,d,v in L if d==-1)
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for i,j,sol in pool.imap_unordered(work,jobs):
            print(i,j,sol[0] if sol else 'no monomial',flush=True)
