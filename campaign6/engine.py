"""RE2 core_linear certificates with a stand-alone rational replay path."""
import hashlib
import json
from sympy import Matrix, Rational as Q, zeros


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def pack(M):
    return [[str(a) for a in row] for row in M.tolist()]


class Engine:
    def __init__(self,records=None):
        self.replay=records is not None
        self.records=records if self.replay else {}
        self.used=set()
        if not self.replay:
            from encabulator_mcp.backends import configure
            configure()
            from encabulator_mcp.core_ops import core_linear, core_rank_check
            self.linear,self.check=core_linear,core_rank_check

    def call(self,M,rhs=None):
        assert min(M.shape)>0 and max(M.shape)<=24
        args=dict(matrix=pack(M))
        if rhs is not None:
            args['rhs']=[str(x) for x in rhs]
        key=digest(args)
        if key not in self.records and not self.replay:
            r=self.linear(**args)
            rank=self.check(matrix=args['matrix'],**r['certificate'])
            assert rank==dict(rank=r['rank'],verified=True)
            self.records[key]=r
        r=self.records[key]
        if key not in self.used:
            cert=r['certificate']
            rows,cols=cert['row_indices'],cert['column_indices']
            free=[j for j in range(M.cols) if j not in cols]
            rank=r['rank']
            assert r['verified'] and rank==len(rows)==len(cols)
            assert M[rows,cols].det()!=0
            coeff=Matrix(rank,len(free),list(map(Q,cert['coefficients'])))
            assert M[:,cols]*coeff==M[:,free]
            N=Matrix(M.cols,len(free),[Q(x) for row in r['kernel'] for x in row])
            assert (M*N).is_zero_matrix and N.rank()==len(free)
            if rhs is not None:
                if 'solution' in r:
                    assert M*Matrix(list(map(Q,r['solution'])))==rhs
                else:
                    l=Matrix(list(map(Q,r['obstruction'])))
                    assert (l.T*M).is_zero_matrix and l.dot(rhs)
            self.used.add(key)
        return r

    def kernel(self,A):
        # Drop dependent rows, then pivot only enough independent columns to
        # fit the remaining block into the native 24-column interface.
        ids=list(A.T.rref()[1])
        G=A[ids,:]
        n=G.cols
        m=max(n-24,0)
        if m:
            piv=list(G.rref()[1][:m])
            assert len(piv)==m<=24
            rows=list(G[:,piv].T.rref()[1])
            perm=piv+[j for j in range(n) if j not in piv]
            G=G[rows+[j for j in range(G.rows) if j not in rows],perm]
            H=G[:m,:m]
            assert self.call(H)['rank']==m
            T=H.inv()*G[:m,m:]
            G=G[m:,m:]-G[m:,:m]*T
        r=self.call(G)
        k=n-m-r['rank']
        V=Matrix(n-m,k,[Q(x) for row in r['kernel'] for x in row])
        if m:
            V=(-T*V).col_join(V)[[perm.index(i) for i in range(n)],:]
        assert (A*V).is_zero_matrix and V.rank()==k==n-len(ids)
        return V

    def solve(self,D,b):
        # Choose a column basis and independent augmented rows. If necessary
        # eliminate a prefix and retain the row operation for dual witnesses.
        cols=list(D.rref()[1])
        rows=list(D.row_join(b).T.rref()[1])
        G=D[rows,cols]
        y=b[rows,:]
        m=max(G.rows-24,0)
        if m:
            first=list(G[:,:m].T.rref()[1])
            order=first+[i for i in range(len(rows)) if i not in first]
            rows=[rows[i] for i in order]
            G,y=D[rows,cols],b[rows,:]
            H=G[:m,:m].inv()
            P=G[m:,:m]*H
            M=G[m:,m:]-P*G[:m,m:]
            rhs=y[m:,:]-P*y[:m,:]
        else:
            M,rhs=G,y
        r=self.call(M,rhs)
        if 'solution' in r:
            v=Matrix(list(map(Q,r['solution'])))
            if m:
                v=(H*(y[:m,:]-G[:m,m:]*v)).col_join(v)
            full=zeros(D.cols,1)
            for i,c in zip(cols,v):
                full[i]=c
            assert D*full==b
            return full,None
        left=Matrix(list(map(Q,r['obstruction'])))
        if m:
            left=(-P.T*left).col_join(left)
        full=zeros(D.rows,1)
        for i,c in zip(rows,left):
            full[i]=c
        assert (full.T*D).is_zero_matrix and full.dot(b)
        return None,full
