"""Compare the intersection space with one-equation and smaller-support kernels."""
from itertools import combinations
import flint as fl
import scan
import kernels as K
from atlas import pairs

M=fl.fmpz_mat

def rows_kernel(A):
    return K.kernel(A).transpose().tolist()

def split(r,keys,solver=K.kernel):
    cols,A=K.system(r,keys)
    V=solver(A)
    assert (A*V).is_zero() and V.rank()==A.ncols()-A.rank()
    L=[]
    for key in keys:
        B=K.matrix(r,K.links(key),cols)
        H=rows_kernel(B)
        assert len(H)==scan.levels[K.order[key[0]]]
        L.extend(H)
    dim=M(L).rank() if L else 0
    d=V.ncols()
    if dim<d:
        vv=V.tolist()
        for i in range(r):
            constraints=[v for w,v in zip(cols,vv) if i in pairs(w)]
            if not constraints:
                L.extend(V.transpose().tolist())
                break
            L.extend((V*K.kernel(M(constraints))).transpose().tolist())
    W=M(L).transpose() if L else M(len(cols),0)
    assert (A*W).is_zero()
    return cols,V,W,dim

def jobs(data):
    for r,i,counts,extra in data:
        pivot=scan.pivot(i)
        linear=K.degree[pivot[0]][0]==1
        for g,raw,h in extra:
            keys=[(k,tuple(S)) for k,S in raw]
            if linear:
                yield r,i,g,[pivot]+keys,h
            else:
                for n in range(1,len(keys)+1):
                    for subset in combinations(keys,n):
                        L=[pivot,*subset]
                        if all(scan.compatible(r,u,v) for u,v in combinations(L,2)):
                            yield r,i,g,L,None
