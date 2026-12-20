"""Test whether the two kinds of faces of a double cone can be treated separately."""
from itertools import combinations
from collections import Counter,defaultdict
import json
import flint as fl
from verify import here,checker,read,cone,minus,boundary

M=fl.fmpz_mat

def split_test(e):
    _,zero=checker(e['p'],e['g'])
    if e["chart"]==180:
        assert read(e["t"],3)==minus(boundary({(4,6,9,10):1}),boundary({(5,7,8,11):1}))
        assert read(e["u"],6)=={(0,1,4,6,9,10):2}
    t=read(e['t'],3)
    q=Counter({w[2:]:k for w,k in read(e['u'],6).items()})
    single=minus(cone(1,q),cone(0,q))
    double=cone(0,cone(1,minus(t,boundary(q))))
    assert zero(minus(double,single))
    a,b=zero(single),zero(double)
    assert a==b
    return a

def obstruct(entries):
    # Test every possible q on the same labels, using only double-anchor words.
    p,g=entries[0]['p'],entries[0]['g']
    match,_=checker(p,g)
    W=list(combinations(range(2,12),3))
    four=list(combinations(range(2,12),4))
    D=M([[int(boundary({q:1})[w]) for q in four] for w in W])
    assert len(entries)==2
    T=M([[int(read(e['t'],3)[w]) for e in entries] for w in W])
    Z=M([[match((0,1)+w,(0,1)+t) for t in W] for w in W])
    B=Z*D
    Y=Z*T
    full=M([a+b for a,b in zip(B.tolist(),Y.tolist())])
    A,k=B.transpose().nullspace()
    assert k==B.nrows()-B.rank() and (B.transpose()*A).is_zero()
    H=A.transpose()*Y
    assert all(any(v) for v in H.transpose().tolist())
    print('Chart 142',g,'ranks',B.rank(),full.rank(),'dual rank',H.rank(),flush=True)
    assert H.rank()==full.rank()-B.rank()
    assert (B.rank(),full.rank(),H.rank())==(44,45,1)

if __name__=='__main__':
    data=json.loads((here/'witnesses.json').read_text())
    bad=defaultdict(list)
    for e in data:
        if not split_test(e):
            bad[e['chart'],e['g']].append(e)
    assert len(bad)==2 and all(i==142 for i,g in bad) and len(data)==22
    print('18 separated fillings, 4 requiring a further check',flush=True)
    for entries in bad.values():
        obstruct(entries)
