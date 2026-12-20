"""Re-enumerate the atlas without restricted-growth strings or sign normalization."""
import flint as fl
from collections import defaultdict
from itertools import permutations, combinations
from functools import lru_cache
import kernels as K
from atlas import R,X,one,zero

def parity(w):
    return (-1)**sum(a>b for j,a in enumerate(w) for b in w[j+1:])

def factor(f):
    unit,fac=f.factor()
    check=R.constant(unit)
    out=[]
    for q,n in fac:
        check*=q**n
        out.append(q/q.leading_coefficient())
    assert check==f
    return out

def audit(m):
    L=[(one,zero),(zero,one),(one,one),(-one,one)]
    for v in X[:m]:
        L.extend([(v,one),(one,v)])
    @lru_cache(None)
    def det(i,j):
        a,b=L[i]
        u,v=L[j]
        return a*v-b*u
    def val(i,j,k):
        return det(k,j)*L[i][1],det(i,j)*L[k][1]
    bad={str(h) for i,j in combinations(range(len(L)),2) for h in factor(det(i,j))}
    ws=list(combinations(range(1,len(L)),3))
    mask={w:sum(1<<j for j in {(v-4)//2 for v in w if v>3}) for w in ws}
    vals={w:[(val(*p),parity(p)) for p in permutations(w)] for w in ws}
    generic=set()
    chart=defaultdict(set)
    for i,w in enumerate(ws):
        a,b=vals[w][0][0]
        for t in ws[i:]:
            if mask[w]|mask[t]!=(1<<m)-1:
                continue
            for (u,v),s in vals[t]:
                f=a*v-b*u
                if not f:
                    if w!=t or s<0:
                        generic.add((w,t,s))
                    continue
                for q in factor(f):
                    k=str(q)
                    if k not in bad:
                        assert all(q.degrees()[:m])
                        chart[k].add((w,t,s))
    assert sorted(generic)==K.base.get(m,[])
    assert {k:sorted(v) for k,v in chart.items()}=={k:v for k,v in K.edges.items() if len(K.degree[k])==m}
    print(m,len(chart),'templates confirmed',flush=True)

def orbit_check():
    # Verify closure under generators of the symmetries, and transitivity.
    for i,(name,group) in enumerate(K.groups):
        n=len(K.degree[name])
        seen={name}
        todo=[name]
        while todo:
            k=todo.pop()
            f=K.template[k]
            transforms=[f.compose(*[-v for v in X])]
            if n>1:
                transforms.extend([f.compose(X[1],X[0],*X[2:]), f.compose(*X[1:n],X[0],*X[n:])])
            transforms.append(R.from_dict({(f.degrees()[0]-m[0],*m[1:]):a for m,a in f.to_dict().items()}))
            for u in transforms:
                t=str(u/u.leading_coefficient())
                assert K.order[t]==i
                if t not in seen:
                    todo.append(t)
                    seen.add(t)
        assert sorted(seen)==group
    print(len(K.groups),'symmetry orbits confirmed')

if __name__=='__main__':
    K.init()
    for i in range(7):
        audit(i)
    orbit_check()
