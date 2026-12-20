"""Generate exact RE2 rank, obstruction, and cone-lifting certificates."""
import asyncio
import json
from pathlib import Path
import sys

from encabulator_mcp.backends import configure
from encabulator_mcp.worker import execute
from sympy import Matrix, Rational, zeros

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from configurations import boundary, build, cases, cone, words

calls=[]


def linear(M, rhs=None):
    assert 0<max(M.shape)<=24 and min(M.shape)>0
    args={'matrix':[[str(s) for s in row] for row in M.tolist()]}
    if rhs is not None:
        args['rhs']=[str(c) for c in rhs]
    r=asyncio.run(execute('core_linear',args))
    assert r['verified'],r
    check={'matrix':args['matrix'],**r['certificate']}
    checked=asyncio.run(execute('core_rank_check', check))
    assert checked['verified'],checked
    calls.append(dict(arguments=args,result=r,rank_check=checked))
    return r


def kernel(A):
    G=A
    if A.rows>24:
        # Select spanning rows. Full kernel substitution below proves sufficiency.
        G=A[list(A.T.rref()[1]),:]
    # The 40-column instance exceeds the native dimension limit. Use a
    # checked invertible pivot block and lift the Schur kernel exactly.
    n=G.cols
    m=max(0,n-24)
    if m:
        rows=list(G[:,:m].T.rref()[1])
        G=G[rows+[i for i in range(G.rows) if i not in rows],:]
        H=G[:m,:m]
        assert linear(H)['rank']==m
        T=H.inv()*G[:m,m:]
        G=G[m:,m:]-G[m:,:m]*T
    r=linear(G)
    k=n-m-r['rank']
    V=Matrix(n-m,k,[Rational(c) for row in r['kernel'] for c in row])
    if m:
        V=(-T*V).col_join(V)
    assert (A*V).is_zero_matrix
    return V


def sparse(n,k,v):
    return {''.join(map(str,w)):str(c) for w,c in zip(words(n,k),v) if c}


def solve(n,J5,B,b,z):
    # A row obstruction extends by zero. Every solution is checked on all rows.
    idx=list(B.row_join(b).T.rref()[1])
    r=linear(B[idx,:],b[idx,:])
    if 'obstruction' in r:
        left=zeros(B.rows,1)
        for i,c in zip(idx,r['obstruction']):
            left[i]=Rational(c)
        assert (left.T*B).is_zero_matrix and left.dot(b)
        return {'dual':sparse(n,4,left)}
    w=J5*Matrix(list(map(Rational,r['solution'])))
    assert boundary(n,5)*w==b
    u=cone(n,5,z-w)
    assert boundary(n,6)*u==z-w
    return {'correction':sparse(n,5,w),'six_point_filling':sparse(n,6,u)}


def run():
    data={}
    for name,p,e in cases():
        n=len(p)
        start=len(calls)
        Q4,J4,Q5,J5,A,B=build(p,e)
        V=kernel(A)
        rB=linear(B[list(B.T.rref()[1]),:])['rank'] if B.cols else 0
        defect=V.cols-rB
        assert defect>=0
        checks=[]
        # Diagnostic choice after inspecting the infinity-cone projection.
        # It changes representatives only. The discrepancy basis is unchanged.
        apex={'incidence':5,'square':2,'shift':3,'opposite':3}.get(name.split('-')[-1],0)
        for i in range(V.cols):
            b=J4*V[:,i]
            z=cone(n,4,b,apex)
            assert boundary(n,5)*z==b and (Q4*b).is_zero_matrix
            item={'boundary':sparse(n,4,b),'target':sparse(n,5,z),**solve(n,J5,B,b,z)}
            checks.append(item)
            if 'dual' in item:
                assert name=='rational'
                seed=b,z
        if name=='extended':
            def extend(k,v):
                lookup=dict(zip(words(n-1,k),v))
                return Matrix([lookup.get(w,0) for w in words(n,k)])
            b,z=extend(4,seed[0]),extend(5,seed[1])
            checks.append({'from':'rational','boundary':sparse(n,4,b),
                           'target':sparse(n,5,z),**solve(n,J5,B,b,z)})
        data[name]=dict(apex=apex,points=['inf' if t is None else str(t) for t in p],
                        equation=str(e) if e is not None else None,
                        counts=dict(J4=J4.cols,J5=J5.cols,closed=V.cols,correctable=rB,defect=defect),
                        checks=checks,calls=calls[start:])
        print(name,data[name]['counts'],len(checks),'targets',flush=True)
    (here/'certificates.json').write_text(json.dumps(data,sort_keys=True,indent=1)+'\n')
    print(len(calls),'native core_linear calls, each replayed with core_rank_check')


if __name__=='__main__':
    configure()
    run()
