"""Independent orbit classification and certificate audit. Requires only SymPy."""
from functools import lru_cache
from itertools import permutations
from math import gcd
from pathlib import Path
import json

from sympy import Matrix, Rational as Q, zeros
from configurations import R, x, y, cases, words


def orbits(pts, eq, a):
    """Specialization can only add matches. Check every retained generator
    symbolically to prove that none were added, including odd stabilizers."""
    X = 9349
    D = 4*(X**3-X)+a*a if eq is not None else 110016571
    n = len(pts)

    def red(v):
        return v if eq is None else v.rem(eq)

    def mul(z,t):
        u,v=z
        h,k=t
        return u*h+D*v*k,u*k+h*v

    def sample(f):
        p=q=0
        for (i,j),c in f.items():
            term=(int(c)*X**j,0)
            for _ in range(i):
                term=mul(term,(-a,1) if eq is not None else (0,2))
            p+=term[0]*2**(5-i)
            q+=term[1]*2**(5-i)
        return p,q

    delta={}
    for i,u in enumerate(pts):
        for j,v in enumerate(pts):
            if i!=j:
                delta[i,j]=R(1 if u is None else -1 if v is None else u-v)
    # Use a common affine scaling at all finite points. The factors from
    # determinants containing infinity are also common to both products.
    dots={key:sample(f) for key,f in delta.items()}

    @lru_cache(None)
    def ratio(i,j,k,l):
        num=mul(dots[i,k],dots[j,l])
        r,s=mul(dots[i,l],dots[j,k])
        p,q=mul(num,(r,-s))
        h=r*r-D*s*s
        assert h and (p,q) not in [(0,0),(h,0)]
        g=gcd(p,q,h)*(1 if h>0 else -1)
        return p//g,q//g,h//g

    def raw(i,j,k,l):
        return delta[i,k]*delta[j,l],delta[i,l]*delta[j,k]

    def equivalent(v,w):
        for i in range(3,len(v)):
            h,k=raw(*v[:3],v[i])
            r,s=raw(*w[:3],w[i])
            assert not red(h*s-k*r), (v,w)

    def relations(k):
        sets=words(n,k)
        seen={}
        cols=[]
        for i,w in enumerate(sets):
            key=tuple(ratio(*w[:3],t) for t in w[3:])
            if key in seen:
                j,p,s=seen[key]
                equivalent(w,p)
                cols.append({i:1,j:-s})
                continue
            odd=False
            for p in permutations(w):
                chart=tuple(ratio(*p[:3],t) for t in p[3:])
                s=(-1)**sum(b<c for h,b in enumerate(p) for c in p[:h])
                if chart==key and s==-1 and not odd:
                    equivalent(w,p)
                    cols.append({i:1})
                    odd=True
                seen[chart]=i,p,s
        ans=zeros(len(sets),len(cols))
        for j,v in enumerate(cols):
            for i,c in v.items():
                ans[i,j]=c
        return ans
    return relations(4),relations(5)


def diff(n,k):
    return Matrix([[(-1)**next(i for i,t in enumerate(w) if t not in v)
                    if set(v)<set(w) else 0 for w in words(n,k)] for v in words(n,k-1)])


def decode(n,k,record):
    names=[''.join(map(str,w)) for w in words(n,k)]
    assert set(record)<=set(names)
    return Matrix([Q(record.get(w,0)) for w in names])


def audit_call(item):
    args=item['arguments']
    result=item['result']
    M=Matrix(args['matrix']).applyfunc(Q)
    rank=result['rank']
    assert item['rank_check']==dict(verified=True,rank=rank) and result['verified']
    cert=result['certificate']
    rows=cert['row_indices']
    cols=cert['column_indices']
    free=[j for j in range(M.cols) if j not in cols]
    assert len(rows)==len(cols)==rank and M[rows,cols].det()!=0
    coeff=Matrix(rank,len(free),list(map(Q,cert['coefficients'])))
    assert M[:,cols]*coeff==M[:,free]
    V=Matrix(M.cols,len(free),[Q(x) for row in result['kernel'] for x in row])
    assert (M*V).is_zero_matrix and V.rank()==len(free)
    if 'rhs' in args:
        rhs=Matrix(list(map(Q,args['rhs'])))
        if 'solution' in result:
            assert M*Matrix(list(map(Q,result['solution'])))==rhs
        else:
            c=Matrix(list(map(Q,result['obstruction'])))
            assert (c.T*M).is_zero_matrix and c.dot(rhs)


def verify(records):
    assert set(records)=={name for name,_,_ in cases()}
    totals=[0,0,0]
    projected=[]
    for name,p,e in cases():
        n=len(p)
        item=records[name]
        assert item['points']==['inf' if t is None else str(t) for t in p]
        assert item['equation']==(str(e) if e is not None else None)
        for c in item['calls']:
            audit_call(c)
            totals[0]+=1
        J,K=orbits(p,e,int(name.startswith('E37')))
        d4,d5,d6=(diff(n,k) for k in (4,5,6))
        assert (d4*d5).is_zero_matrix and (d5*d6).is_zero_matrix
        B=d5*K
        closed=J.cols-(d4*J).rank()
        r=B.rank()
        defect=closed-r
        assert J.row_join(B).rank()==J.cols
        assert item['counts']==dict(J4=J.cols,J5=K.cols,closed=closed,correctable=r,defect=defect)
        assert defect==int(name=='rational')
        # Compute directly on the pentagon span as a second check.
        cycles=d5.cols-K.cols-d5.row_join(J).rank()+J.cols
        boundaries=d6.row_join(K).rank()-K.cols
        assert cycles-boundaries==defect
        vectors=zeros(J.rows,0)
        representatives=zeros(K.rows,0)
        for c in item['checks']:
            b=decode(n,4,c['boundary'])
            z=decode(n,5,c['target'])
            assert d5*z==b and (d4*b).is_zero_matrix and not b.is_zero_matrix
            if 'from' in c:
                assert name=='extended' and c['from']=='rational'
                assert (c['target'],c['boundary'])==unresolved
            else:
                vectors=vectors.row_join(b)
                apex=item['apex']
                assert 0<=apex<n and all(apex in w for w,c0 in zip(words(n,5),z) if c0)
                representatives=representatives.row_join(z)
            if 'dual' in c:
                assert name=='rational'
                left=decode(n,4,c['dual'])
                assert (left.T*B).is_zero_matrix and left.dot(b)
                unresolved=(c['target'],c['boundary'])
                totals[1]+=1
            else:
                w=decode(n,5,c['correction'])
                u=decode(n,6,c['six_point_filling'])
                assert K.row_join(w).rank()==K.cols and d5*w==b and d6*u==z-w
                totals[2]+=1
        assert vectors.cols==vectors.rank()==closed and J.row_join(vectors).rank()==J.cols
        if name.startswith('free'):
            generic=J
        elif name.startswith('E'):
            assert J.row_join(generic).rank()==J.cols
            assert generic.row_join(vectors).rank()>generic.cols
            projected.append(K.row_join(representatives).rank()-K.cols)
        print(name, 'cycles',cycles,'six-point rank',boundaries,'defect',defect,flush=True)
    assert totals==[91,1,56] and len(records['extended']['checks'])==15
    assert projected==[4,2,2,3,3,2,2,3],projected
    print('ranks of projected elliptic targets in case order',projected)
    print('native calls, dual witnesses, corrected targets',totals)


if __name__=='__main__':
    assert __debug__
    verify(json.loads(Path(__file__).with_name('certificates.json').read_text()))
