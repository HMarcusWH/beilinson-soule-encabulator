"""Use native RE2 to find exceptional kernels and six-point fillings."""
import gzip
from collections import Counter
import json
import sys
import flint as fl
from sympy import Matrix, Rational
from images import Chart, projected, boundary
from atlas import here
import kernels as K
import scan
from spans import split,jobs
from engine import Engine

def native_kernel(A,engine):
    if not A.nrows() or not A.ncols():
        return K.kernel(A)
    V=engine.kernel(Matrix([[int(v) for v in row] for row in A.tolist()]))
    den=1
    from math import lcm
    for v in V:
        den=lcm(den,int(v.q))
    return fl.fmpz_mat(V.rows,V.cols,[int(t*den) for t in V])

def pivots(M):
    A,r=M.rref()
    return [next(i for i,v in enumerate(row) if v) for row in A.tolist()[:r]]

def take(M,I,J):
    return fl.fmpq_mat([[M[i,j] for j in J] for i in I])

def sym(M):
    return Matrix([[Rational(str(t)) for t in row] for row in M.tolist()])

def certify(D,T,words,engine):
    # A finite-field pivot search proposes a sparse support. RE2 solves
    # for its rational coefficients. Check against every original row.
    Dmod=fl.nmod_mat(D.tolist(),65521)
    J=pivots(Dmod)
    I=pivots(Dmod.transpose())
    assert len(I)==len(J)
    initial=take(D,I,J).solve(take(T,I,range(T.ncols())))
    answers=[]
    for j in range(T.ncols()):
        keep=[a for i,a in enumerate(J) if initial[i,j]]
        rows=pivots(fl.nmod_mat([[D[i,h] for i in I] for h in keep],65521))
        inds=[I[t] for t in rows]
        assert len(keep)==len(inds)
        M=take(D,inds,keep)
        B=take(T,inds,[j])
        assert len(keep)<=24,(len(keep),keep)
        res=engine.call(sym(M),sym(B))
        vals=list(map(fl.fmpq,res['solution']))
        assert take(D,range(D.nrows()),keep)*fl.fmpq_mat(len(keep),1,vals)==take(T,range(D.nrows()),[j])
        answers.append([[list(words[h]),str(a)] for h,a in zip(keep,vals)])
    return answers

def run(data,e):
    solver=lambda A:native_kernel(A,e)
    # Check the one-equation nullities used to allow direct lifts.
    for i,level in enumerate(scan.levels):
        r=len(scan.pivot(i)[1])
        _,A=K.system(r,[scan.pivot(i)])
        V=solver(A)
        assert V.ncols()==V.rank()==level and (A*V).is_zero()
    print('single factors checked',len(e.records),flush=True)
    stats=Counter()
    records=[]
    witnesses=[]
    for r,i,g,keys,h in jobs(data):
        cols,V,W,v=split(r,keys,solver)
        assert h is None or h==V.ncols()
        dims=[V.ncols(),v,W.rank()]
        if v==V.ncols():
            stats[r,'single span']+=1
        elif W.rank()==V.ncols():
            stats[r,'smaller supports']+=1
        else:
            assert h is not None
            field=Chart(r,i,g)
            Z=projected(cols,field)
            Y=Z*V
            L=Z*W
            dims.extend([Y.rank(),L.rank()])
            ans=[]
            if Y.rank()==L.rank():
                stats[r,'projected span']+=1
            else:
                assert not L.rank()
                D,Z,six=boundary(field,cols)
                target=Z*V
                ids=pivots(fl.nmod_mat(target.tolist(),65521))
                assert len(ids)==Y.rank()==target.rank()
                U=fl.fmpz_mat([[row[j] for j in ids] for row in target.tolist()])
                sol=certify(D,U,six,e)
                ans=[[j,q] for j,q in zip(ids,sol)]
                for j,u in ans:
                    t=sorted([[list(w),int(V[l,j])*coeff] for l,col in enumerate(cols)
                              if V[l,j] for w,coeff in K.column(col)])
                    assert len(u)<=4 and all(w[:2]==[0,1] for w,v in u)
                    witnesses.append(dict(chart=i,p=keys[0][0],g=g,column=j,t=t,u=u))
                stats[r,'boundary']+=1
                stats[r,'fillings']+=len(ids)
            records.append([r,i,g,dims,ans])
            print(r,i,dims,[len(t[1]) for t in ans],flush=True)
    return dict(records=records,witnesses=witnesses,summary=sorted([r,t,n] for (r,t),n in stats.items()))

def main(data,generate):
    scan.init()
    path=here/'solutions.json.gz'
    native=None if generate else json.loads(gzip.decompress(path.read_bytes()))['native']
    engine=Engine(native)
    result=run(data,engine)
    assert engine.used==set(engine.records)
    print(result['summary'])
    print(len(engine.records),'distinct RE2 systems')
    witnesses=result.pop('witnesses')
    path2=here/'witnesses.json'
    body='[\n'+',\n'.join(json.dumps(a,separators=(',',':')) for a in witnesses)+'\n]\n'
    if generate:
        path2.write_text(body)
    else:
        assert path2.read_text()==body
    result['native']=engine.records
    raw=json.dumps(result,sort_keys=True,separators=(',',':')).encode()
    if generate:
        path.write_bytes(gzip.compress(raw,mtime=0))
    else:
        assert raw==gzip.decompress(path.read_bytes())

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--generate'])
    main(json.loads((here/'intersections.json').read_text()),bool(sys.argv[1:]))
