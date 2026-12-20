"""Find sparse projected boundaries, allowing a contribution from the solved space."""
from spaces import *
from solve import pivots,take,sym
from engine import Engine

def invert(w):
    v=tuple(i^1 if i not in (2,3) else i for i in w)
    return tuple(sorted(v)),sign(v)

def rep(w):
    a,s=invert(w)
    return (a,s) if a<w else (w,1)

def words(k):
    return [w for w in combinations(range(12),6) if w[:k]==tuple(range(k)) and w<=invert(w)[0]]

def system(field,cols,k):
    six=words(k)
    return assemble(field,cols,six)

def assemble(field,cols,six):
    faces=[[(w[:i]+w[i+1:],(-1)**i) for i in range(6)] for w in six]
    words5=sorted({w for row in faces for w,s in row}|{(0,1)+t for w in cols for t,s in K.column(w)})
    Q,n=field.quotient(sorted({rep(w)[0] for w in words5}))
    def place(w):
        t,s=rep(w)
        i,z=Q[t]
        return i,z*s
    D=M(n,len(six))
    Z=M(n,len(cols))
    for j,row in enumerate(faces):
        for w,a in row:
            i,s=place(w)
            if s:
                D[i,j]+=s*a
    for j,w in enumerate(cols):
        for t,h in K.column(w):
            i,s=place((0,1)+t)
            if s:
                Z[i,j]+=h*s
    return D,Z,six

def glue(X,Y):
    return M([a+b for a,b in zip(X.tolist(),Y.tolist())])

def propose(B,T):
    # Work modulo a prime only to propose basis rows and columns.
    A=fl.nmod_mat(B.tolist(),65521)
    J=pivots(A)
    I=pivots(A.transpose())
    assert len(I)==len(J)
    if not I:
        return None
    sol=take(B,I,J).solve(take(T,I,range(T.ncols())))
    if take(B,range(B.nrows()),J)*sol!=fl.fmpq_mat(T):
        return None
    return [[h for h,z in zip(J,row) if z] for row in sol.transpose().tolist()]

def fill(field,cols,V,W,n,m):
    for k in (2,1,0):
        D,Z,six=system(field,cols,k)
        U,Y=Z*W,Z*V
        assert U.rank()==m and Y.rank()==n
        nb=U.ncols()
        ids=[t-nb for t in pivots(fl.fmpq_mat(glue(U,Y))) if t>=nb]
        assert len(ids)==n-m
        T=M([[row[i] for i in ids] for row in Y.tolist()])
        B=glue(U,D)
        props=propose(B,T)
        if props is not None:
            return B,T,six,ids,props,k
    return None

def native(A,b,engine):
    # For long supports eliminate a leading block with independent rows,
    # then solve both the Schur system and back substitution exactly.
    n=A.nrows()
    assert n==A.ncols() and b.nrows()==n
    if n<=24:
        rec=engine.call(sym(A),sym(b))
        ans=fl.fmpq_mat(n,1,[fl.fmpq(x) for x in rec['solution']])
    else:
        d=24
        front=pivots(take(A,range(n),range(d)).transpose())
        tail=[i for i in range(n) if i not in front]
        E=take(A,front,range(d))
        H=take(A,front,range(d,n))
        G=take(A,tail,range(d))*E.inv()
        u=take(b,front,[0])
        y=native(take(A,tail,range(d,n))-G*H,take(b,tail,[0])-G*u,engine)
        z=native(E,u-H*y,engine)
        ans=fl.fmpq_mat(z.tolist()+y.tolist())
    assert A*ans==b
    return ans

def certify(B,T,six,ids,props,W,engine):
    out=[]
    for j,(idx,J) in enumerate(zip(ids,props)):
        cols=take(B,range(B.nrows()),J)
        I=pivots(cols.transpose())
        assert len(J)==len(I)>0
        sol=native(take(B,I,J),take(T,I,[j]),engine)
        assert cols*sol==take(T,range(T.nrows()),[j])
        entries=[[l,str(v[0])] for l,v in zip(J,sol.tolist())]
        out.append([idx,entries])
    return out

def primitive(M0):
    from math import gcd
    rows=[]
    for row in M0.transpose().tolist():
        g=gcd(*map(int,row))
        assert g
        rows.append([v//g for v in row])
    return M(rows).transpose() if rows else M0

def solve_group(record,residual,engine,scale=False):
    i,c,h,b,counts,extra=record
    C=decode(c)
    base=edges(b)
    results=[]
    for j,d,n,m in residual:
        g,es,k=extra[j]
        cols,A,V,U=split(base,edges(es),h,k)
        if scale:
            V,U=primitive(V),primitive(U)
        assert d==U.ncols()
        field=Curve(C,g)
        v=fill(field,cols,V,U,n,m)
        if v is None:
            results.append([j,-1,[]])
            continue
        B,T,six,ids,props,level=v
        sols=certify(B,T,six,ids,props,U,engine)
        results.append([j,level,sols])
    return [i,results,scale]
