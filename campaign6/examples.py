"""Generate natural examples satisfying all three conditions and solve them."""
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from sympy import Matrix, eye
from engine import Engine
from model import affine, affine_slots, boundary, components, h, inversion, perm, quotient, words


def pr(pts,aff=False):
    """Use ordered projective charts, or normalize two finite points in affine charts."""
    n=len(pts)
    U=[(1,0) if a is None else (a.numerator,a.denominator) for a in pts]
    D={(i,j):x*v-y*u for i,(x,y) in enumerate(U) for j,(u,v) in enumerate(U)}
    @lru_cache(None)
    def cr(a,b,c,d):
        return F(D[a,c]*D[b,d],D[a,d]*D[b,c])
    triples=[w for i,w in affine_slots(n)]
    W=triples if aff else words(n,5)
    first={}
    edges=[]
    for i,w in enumerate(W):
        for p,s in perm(len(w)):
            v=tuple(w[k] for k in p)
            key=cr(0,*v) if aff else (cr(*v[:4]),cr(*v[:3],v[4]))
            if key not in first:
                first[key]=(i,s)
            j,k=first[key]
            if j!=i or k!=s:
                edges.append((i,j,s*k))
    return affine(n,edges) if aff else quotient(len(W),edges)


def sparse(n,k,v):
    return {''.join(map(str,w)):str(a) for w,a in zip(words(n,k),v) if a}


def process(seeds,extra,e):
    pts=[None,F(0)]+list(dict.fromkeys(t for x in seeds for t in (F(x),1/F(x))))
    n=len(pts)
    inv=(1,0)+tuple(pts.index(1/x) for x in pts[2:])
    A=pr(pts,True)
    R=inversion(inv,3)
    direct=boundary(n,3).col_join(R+eye(R.cols)).col_join(A)
    T,C,Z=components(inv)
    V=e.kernel(A*C)
    # Invisible freedom in the discarded part is indexed by invariant
    # finite nonzero edges. Compare with all original equations.
    edges=[i for i,w in enumerate(words(n,2)) if w[0]>1]
    E=inversion(inv,2)[edges,edges]
    free=len(edges)-(E-eye(E.rows)).rank()
    assert direct.cols-direct.to_DM().rank()==V.cols+free
    assert (direct*C*V).is_zero_matrix
    out=dict(points=['inf' if a is None else str(a) for a in pts],
             full_kernel=V.cols+free,anchored_freedom=free,reduced_kernel=V.cols,steps=[])
    for addition in ([None,extra] if extra is not None else [None]):
        S=pts+([F(addition)] if addition is not None else [])
        N=len(S)
        P=pr(S)
        D=P*boundary(N,6)
        indices={w:i for i,w in enumerate(words(n,5))}
        def extend(u):
            return Matrix([u[indices[w]] if w in indices else 0 for w in words(N,5)])
        targets=Matrix.hstack(*(extend(2*Z*V[:,i]) for i in range(V.cols)))
        B=P*targets
        step=dict(extra=addition,projected_rank=B.rank(),
                  defect=D.row_join(B).to_DM().rank()-D.to_DM().rank(),witnesses=[])
        for j in B.rref()[1]:
            c=C*V[:,j]
            z=targets[:,j]
            b=(h(n,3,1)-h(n,3,0))*c
            assert not b.is_zero_matrix
            item={'c':sparse(n,3,c),'z':sparse(N,5,z)}
            u,l=e.solve(D,B[:,j])
            if l is not None:
                dual=l.T*P
                assert (dual*boundary(N,6)).is_zero_matrix and (dual*z)[0]!=0
                item['dual']=sparse(N,5,dual.T)
            else:
                w=z-boundary(N,6)*u
                assert (P*w).is_zero_matrix and boundary(N,5)*w==boundary(N,5)*z
                item.update(w=sparse(N,5,w),u=sparse(N,6,u))
            step['witnesses'].append(item)
        assert not step['defect'] or extra is not None and addition is None
        out['steps'].append(step)
        print(seeds,addition,'full',out['full_kernel'],'reduced',V.cols,
              'projected',step['projected_rank'],'unfilled',step['defect'],flush=True)
    return out


def main():
    generate=sys.argv[1:]==['--generate']
    file=here/'examples.json'
    saved={} if generate else json.loads(file.read_text())
    e=Engine(saved.get('native'))
    records=[process(seeds,t,e) for seeds,t in [
        ([1,-1,2,-4],None), ([1,2,-3,6],-1), ([-1,2,-3,5],1)]]
    obj=dict(cases=records,native=e.records)
    assert e.used==set(e.records)
    if generate:
        file.write_text(json.dumps(obj,sort_keys=True,indent=1)+'\n')
    else:
        assert saved==obj
    print(len(e.records),'verified distinct native systems')


if __name__=='__main__':
    main()
