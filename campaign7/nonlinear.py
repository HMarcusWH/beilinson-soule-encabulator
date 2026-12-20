"""Resolve overestimates from nonlinear resultants by checking all subsets."""
from itertools import combinations
from collections import Counter
import json
import flint as fl
import census as c
from project import kernel,polynomial
from census import x,y,z

def system(ks):
    return fl.fmpz_mat(c.matrix(c.base+[v for k in ks for v in c.edges[k]]))

def excess(ks):
    # Check that all single-divisor kernels together span the actual kernel.
    A=system(ks)
    vectors=[]
    for k in ks:
        V=kernel(system([k]))
        assert (A*V).is_zero() and V.rank()==31-c.levels[c.order[k]]
        vectors.extend(V.transpose().tolist())
    return 31-A.rank()-fl.fmpz_mat(vectors).rank()

def remainder(p,q,g):
    # Pseudodivision by the quadratic in z modulo g(x,y).
    assert p.degrees()[2]==2
    lead=(p//(z*z))%g
    assert lead
    for j in range(q.degrees()[2],1,-1):
        u=(q//(z**j)).subs({'z':0})
        q=(q*lead-u*p*(z**(j-2)))%g
    return q%g

def check(data):
    counts=Counter()
    for i,name,stats,extra in data:
        p=c.polys[name]
        if p.degrees()[2]==1:
            continue
        for t,keys,r in extra:
            g=polynomial(t)
            if any(not p.degrees()[j] and not g.degrees()[j] for j in (0,1)):
                counts['free']+=1
                continue
            counts['mixed']+=1
            for n in range(1,len(keys)+1):
                for L in combinations(keys,n):
                    k=excess([name,*L])
                    if k==0:
                        counts['span']+=1
                        continue
                    assert k==1
                    red=[remainder(p,c.polys[key],g) for key in L]
                    u=next(q for q in red if q)
                    assert u.degrees()[2]==1 and (u//z)%g
                    if i==166:
                        assert any(not (u.resultant(h,'z')%g) and c.order[str(h)]==2
                                   for h in [x+y*z,x*y+z])
                        counts['earlier']+=1
                    else:
                        assert i==181 and g in [x*x-x*y+y*y+s*(x+y)+1 for s in (1,-1)]
                        assert g.discriminant('x') in [-3*(y+s)**2 for s in (1,-1)]
                        counts['rational over constants']+=1
    print('Nonlinear charts',counts)
    assert counts['span']==166
    assert counts['mixed']==32 and counts['free']==93
    assert counts['earlier']==8 and counts['rational over constants']==2

if __name__=='__main__':
    c.setup()
    check(json.loads((c.here/'charts.json').read_text()))
