"""Generate and replay RE2 solutions of the surviving nonzero projections."""
import sys
import json
import gzip
from collections import Counter
import flint as fl
from sympy import Matrix, Rational
import census as c
from census import here
from engine import Engine
from project import Field,polynomial,kernel,TC,project,anch,matrices,S

def piv(A):
    rref,_,r=A.rref()
    return [next(i for i,v in enumerate(row) if v) for row in rref.tolist()[:r]]

def take(M,I,J):
    return fl.fmpq_mat([[M[i,j] for j in J] for i in I])

def to_sym(A):
    return Matrix([[Rational(str(t)) for t in row] for row in A.tolist()])

def sparse(X,j):
    return {''.join(map(str,S[i])):str(X[i,j]) for i in range(len(S)) if X[i,j]}

def solve(D,B,engine):
    # Choose a full column basis, retaining an exact Schur complement for RE2.
    cols=piv(D)
    rows=piv(D.transpose())
    assert len(cols)==len(rows)
    rows.sort(key=lambda i:any(B[i,j] for j in range(B.ncols())))
    # The leading independent rows determine which columns can be eliminated.
    m=max(len(cols)-12,0)
    idx=list(range(B.ncols()))
    pivots=piv(fl.fmpz_mat([[D[i,j] for j in cols] for i in rows[:m]])) if m else []
    assert len(pivots)==m
    first=[cols[i] for i in pivots]
    last=[i for i in cols if i not in first]
    a,b=rows[:m],rows[m:]
    Q=take(D,b,last)
    R=take(B,b,idx)
    if m:
        H=take(D,a,first).inv()
        E=H*take(D,a,last)
        G=H*take(B,a,idx)
        P=take(D,b,first)
        Q-=P*E
        R-=P*G
    M=to_sym(Q)
    result=[]
    for j in idx:
        rec=engine.call(M,to_sym(take(R,range(R.nrows()),[j])))
        assert 'solution' in rec
        result.append([fl.fmpq(t) for t in rec['solution']])
    L=fl.fmpq_mat(result).transpose()
    X=fl.fmpq_mat(D.ncols(),len(idx))
    parts=[(last,L)]
    if m:
        parts.append((first,G-E*L))
    for ids,V in parts:
        for i,k in enumerate(ids):
            for j in idx:
                X[k,j]=V[i,j]
    assert fl.fmpq_mat(D)*X==fl.fmpq_mat(B)
    return [sparse(X,j) for j in idx]

def repair(i,g,field,U,D,Z):
    # The six failed supports have a free y pair. Prune those two labels
    # before reusing their slots for a different auxiliary reciprocal pair.
    dual=kernel(D.transpose())
    assert (dual.transpose()*D).is_zero()
    W=dual.transpose()*Z
    assert W.rank()==1
    j=next(i for i,row in enumerate(W.tolist()) if any(row))
    witness={str(h):str(row[j]) for h,row in enumerate(dual.tolist()) if row[j]}
    assert not field.p.degrees()[1] and not field.g.degrees()[1]
    a,b=field.L[8]
    aux={9:(-c.x,c.one),13:(-a,b) if g=='x^2 + 5*x + 8' else (-c.x,c.one),
         28:(-a,b),38:(-a*a,b*b),74:(-c.x,c.one)}[i]
    V=fl.fmpz_mat(U)
    for k,w in enumerate(anch):
        if 6 in w or 7 in w:
            for h in range(V.ncols()):
                V[k,h]=0
    assert project(*field.quotient(anch),V)==project(*field.quotient(anch),U)
    fixed=Field(field.g,field.p,aux)
    D2,Z2=matrices(fixed,V)
    assert Z2.rank()==1
    return D2,Z2,dict(aux=list(map(str,aux)),dual=witness)

def case(job,engine):
    i,name,g,keys,r=job
    A=fl.fmpz_mat(c.matrix(c.base+c.edges[name]+[v for k in keys for v in c.edges[k]]))
    assert A.rank()==r
    V=kernel(A)
    assert (A*V).is_zero() and V.rank()==31-r
    U=TC*V
    field=Field(polynomial(g),polynomial(name))
    B=project(*field.quotient(anch),U)
    if not B.rank():
        return [i,g,r,[],{}]
    D,Z=matrices(field,U)
    detail={}
    if not polynomial(g).degrees()[0] or not polynomial(g).degrees()[1]:
        if fl.fmpz_mat([a+b for a,b in zip(D.tolist(),Z.tolist())]).rank()>D.rank():
            D,Z,detail=repair(i,g,field,U,D,Z)
    ids=piv(Z)
    assert len(ids)==B.rank()
    B=fl.fmpz_mat([[Z[i,j] for j in ids] for i in range(Z.nrows())])
    solutions=solve(D,B,engine)
    return [i,g,r,list(zip(ids,solutions)),detail]

def jobs(data):
    for i,name,stats,extra in data:
        if c.polys[name].degrees()[2]!=1:
            continue
        for g,keys,r in extra:
            yield i,name,g,keys,r

def main(generate):
    data=json.loads((here/'charts.json').read_text())
    path=here/'corrections.json.gz'
    native={} if generate else json.loads(gzip.decompress(path.read_bytes()))
    e=Engine(native.get('native'))
    c.setup()
    out=[]
    for job in jobs(data):
        out.append(case(job,e))
        if len(out)%100==0:
            print(len(out),'checked,',len(e.records),'RE2 systems',flush=True)
    assert len(out)==1434 and sum(bool(v[4]) for v in out)==6
    assert len(e.records)==667 and sum(len(v[3]) for v in out)==778
    assert e.used==set(e.records)
    result={'cases':out,'native':e.records}
    raw=json.dumps(result,sort_keys=True,separators=(',',':')).encode()
    if generate:
        path.write_bytes(gzip.compress(raw,mtime=0))
    else:
        assert raw==gzip.decompress(path.read_bytes())
    print('Projected dimensions',Counter(len(v[3]) for v in out))
    print(sum(len(v[3]) for v in out),'fillings,',len(e.records),'distinct RE2 systems')

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--generate'])
    main(bool(sys.argv[1:]))
