"""Reconstruct every claimed spanning set, projected boundary and native input."""
from augment import system2
from fill import *
from multiprocessing import get_context
import os

def replay_one(record,spans,proof,engine):
    K.base={}
    i,C,h,base,counts,extra=record
    assert spans[0]==proof[0]==i
    assert len(proof[1])==len(spans[2])==spans[1].get("residual",0)
    stats=Counter()
    for data,entry in zip(spans[2],proof[1]):
        j,d,n,m=data
        idx,level,sols,aux,scale=entry
        assert j==idx and level in (0,1,2) and len(aux)<=1
        g,es,k=extra[j]
        cols,A,V,U=split(edges(base),edges(es),h,k)
        if scale:
            V,U=primitive(V),primitive(U)
        assert U.ncols()==d
        field=Curve(decode(C)+decode(aux),g)
        D,Z,six=system2(field,cols,level)
        L,Y=Z*U,Z*V
        ids=[t for t,z in sols]
        assert len(ids)==len(set(ids))==n-m and all(0<=t<V.ncols() for t in ids)
        assert all(len(z)==len({l for l,a in z}) and all(0<=l<d+D.ncols() and fl.fmpq(a) for l,a in z) for t,z in sols)
        T=M([[row[v] for v in ids] for row in Y.tolist()])
        assert L.rank()==m and Y.rank()==glue(L,T).rank()==n
        proposals=[[l for l,a in z] for t,z in sols]
        assert certify(glue(L,D),T,six,ids,proposals,U,engine)==sols
        stats['directions']+=len(sols)
        stats['extra pair' if aux else f'{level} required anchors']+=1
    return stats

def worker(i):
    engine=Engine(native)
    stats=replay_one(charts[i],spans[i],answers[i],engine)
    return stats,engine.used

def load_all():
    global charts,spans,answers,native
    data=json.load(gzip.open(here/'curves.json.gz'))[1]
    spaces=json.loads((here/'spaces.json').read_text())
    solved,native=json.load(gzip.open(here/'fillings.json.gz'))
    charts,spans,answers=({row[0]:row for row in L} for L in (data,spaces,solved))
    assert len(data)==len(spaces)==len(solved)==len(answers)==135
    assert charts.keys()==spans.keys()==answers.keys()

if __name__=='__main__':
    load_all()
    used=set()
    stats=Counter()
    ids=sorted(charts,key=lambda i:-len(answers[i][1]))
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for j,(s,u) in enumerate(pool.imap_unordered(worker,ids),1):
            stats.update(s)
            used.update(u)
            if j%10==0:
                print(j,stats,flush=True)
    assert used==set(native) and stats['directions']==7599
    print(len(used),'distinct RE2 inputs verified',stats)
