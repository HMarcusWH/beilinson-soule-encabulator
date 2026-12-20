"""Symbolic rank tests on the generic supports and all required prime divisors."""
from collections import Counter
from model import boundary, quotient, words
from engine import digest, pack
from scan import Atlas
from itertools import permutations
from sympy import Matrix


def special(a,q,V,engine):
    # For the four divisors surviving the first projection, compute all
    # five-point orbits, including identifications with no anchors.
    reps=[]
    edges=set()
    ws=words(a.n,5)
    for j,w in enumerate(ws):
        for i in reps+[j]:
            matches=set()
            for u in permutations(w):
                if a.compare(q,ws[i],u):
                    matches.add((-1)**sum(t>s for k,t in enumerate(u) for s in u[k+1:]))
            if matches:
                if i==j:
                    reps.append(i)
                for s in matches:
                    edges.add((i,j,s))
                break
    P=quotient(len(ws),edges)
    D=P*boundary(a.n,6)
    Z=P*a.Z*V
    solutions=[]
    for j in range(Z.cols):
        if Z[:,j].is_zero_matrix:
            continue
        u,left=engine.solve(D,Z[:,j])
        assert left is None
        w=a.Z*V[:,j]-boundary(a.n,6)*u
        assert (P*w).is_zero_matrix and boundary(a.n,5)*w==boundary(a.n,5)*a.Z*V[:,j]
        solutions.append([j,{''.join(map(str,k)):str(c) for k,c in zip(words(a.n,6),u) if c}])
    return dict(rank=Z.rank(),six_point_rank=D.rank(),fillings=solutions)


def classify(r,engine):
    a=Atlas(r)
    base,fibers=a.strata()
    hist=Counter()
    ledger=[]
    exceptions={}
    common=None
    for q in [None]+sorted(fibers,key=str):
        extra=fibers.get(q,set())
        A=a.system(base|extra)
        V=engine.kernel(A)
        rank=A.cols-V.cols
        if q is None:
            common=V
        else:
            assert (A*common).is_zero_matrix
        hist[str(rank)]+=1
        ledger.append([str(q),sorted(extra),rank,digest(pack(V))])
        if q is None or V.cols>common.cols:
            L=a.z*V
            ids=[i for i,row in enumerate(L.tolist()) if any(row)]
            P=a.five(q,ids)
            if not (P*L[ids,:]).is_zero_matrix:
                assert r==2 and q is not None
                exceptions[str(q)]=special(a,q,V,engine)
        if len(ledger)%200==0:
            print('checked',len(ledger),'strata, native records',len(engine.records),flush=True)
    if r==2:
        assert hist=={'10':857,'9':56,'8':22,'4':2} and len(exceptions)==4
    else:
        assert hist=={'28':149} and not exceptions
    print(r,'pairs',hist,'six-point cases',list(exceptions),flush=True)
    polys=sorted([sorted([list(powers),str(c)] for powers,c in q.items()) for q in fibers])
    return dict(polynomials_digest=digest(polys),rank_counts=hist,base=sorted(map(list,base)),strata_digest=digest(ledger),
                exceptional_fillings=exceptions)
