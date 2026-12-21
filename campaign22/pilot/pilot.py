"""Plan validation. Full kernels on bounded polynomial alphabets in weight three.

Invoke with the existing Beilinson-Soule workspace root as the first argument.
The only native dependency for --generate is the RE2 setup used by Campaign 21.
"""
from pathlib import Path
from collections import Counter
from itertools import product, combinations
import sys
import json
from flint import fmpz_mpoly_ctx
from sympy import Matrix, zeros

ctx = fmpz_mpoly_ctx.get(('x', 'y', 'z'), 'lex')
x, y, z = ctx.gens()
one = x**0
unit = (one, one)


def factors(depth, letters, i=0, p=one):
    # All products with total polynomial degree <= depth, each exactly once.
    yield p
    for j in range(i, len(letters)):
        d = letters[j].total_degree()
        if d <= depth:
            yield from factors(depth-d, letters, j, p*letters[j])


def norm(p, q):
    assert q
    a = p.gcd(q)
    if q.leading_coefficient() < 0:
        a = -a
    return (p//a, q//a)


def name(t):
    p, q = t
    return f'({p})/({q})'


def inverse(t):
    return norm(t[1], t[0])


def key(t):
    assert t[0]
    return min(name(t), name(inverse(t)))


def build(depth, letters):
    M = list(factors(depth, letters))
    D = {str(s*p) for s in (-1, 1) for p in M}
    assert len(D) == 2*len(M)
    entries = {}
    for q, r, sign in product(M, M, (-1, 1)):
        p = sign*r
        if str(q-p) in D and p.gcd(q)==one:
            entries[name((p,q))] = (p,q)
    assert all(name(inverse(t)) in entries for t in entries.values())
    return entries


def mul(*pairs):
    p, q = unit
    for a,b in pairs:
        p *= a
        q *= b
    return norm(p,q)


def turn(t):
    p,q = t
    return norm(q-p,q)


def other(a,b):
    # 1+(a-1)b
    p,q = a
    r,s = b
    return norm(q*s+(p-q)*r,q*s)


def rel22(a,b,c):
    # KRS (41), x_i = a,b,c and U_i = 1 + x_i (x_{i-1}-1).
    # Inversion is factored out separately. Keep [1] until projection.
    v = [a,b,c]
    u = [other(v[i-1],v[i]) for i in range(3)]
    assert all(t[0] for t in u)
    for i in range(3):
        A, B, C = v[i], v[(i+1)%3], v[i-1]
        U, W = u[i], u[i-1]
        yield 1,U
        yield 1,mul(U,inverse(C),inverse(A))
        yield 1,mul(W,inverse(U),inverse(B))
        yield -1,mul(U,inverse(C))
        yield 1,mul((-one,one),W,A,inverse(U))
        yield -1,mul(W,inverse(U),inverse(B),inverse(C))
        yield 1,A
    yield 1,mul((-one,one),a,b,c)
    yield -3,unit


def relations(E):
    result = {}
    for k,t in E.items():
        w = [t,turn(t),turn(inverse(t))]
        assert all(name(v) in E for v in w)
        k3 = tuple(sorted(key(v) for v in w))
        result[k3] = ('three', [k], Counter(k3))
    # Enumerate instances whose individual nonconstant arguments are in E.
    seq = dict(E)
    seq[name(unit)] = unit
    G = {k:set() for k in seq}
    for i,j in product(seq,repeat=2):
        u = other(seq[i],seq[j])
        if u[0] and name(u) in seq:
            G[i].add(j)
    for i in sorted(seq):
        for j in sorted(G[i]):
            if j < i: continue
            for k in sorted(G[j]):
                if k < i or i not in G[k]:continue
                V = Counter()
                for s,t in rel22(seq[i],seq[j],seq[k]):
                    if t == unit:continue
                    if name(t) not in E:break
                    V[key(t)] += s
                else:
                    K = tuple(sorted((u,n) for u,n in V.items() if n))
                    if K and K not in result:
                        result[K] = ('twenty-two',[i,j,k],Counter(dict(K)))
    return list(result.values())


def divisor(p):
    u,L = p.factor()
    # Chosen inputs are primitive up to sign, so no rational prime is lost.
    assert abs(u)==1
    return Counter({str(a):int(n) for a,n in L})


def difference(p,q):
    a=divisor(p)
    a.subtract(divisor(q))
    return {k:v for k,v in a.items() if v}


def theta(t):
    p,q = t
    f = difference(p,q)
    g = difference(q-p,q)
    v = Counter()
    for a,b in combinations(sorted(set(f)|set(g)),2):
        d = f.get(a,0)*g.get(b,0)-f.get(b,0)*g.get(a,0)
        if d:
            for c,n in f.items():
                v[a,b,c] = d*n
    return v


def columns(L,keys):
    return Matrix([[v.get(a,0) for v in L] for a in keys])


def design(depth,letters):
    E=build(depth,letters)
    K=sorted(set(key(t) for t in E.values()))
    T=[theta(E[k]) for k in K]
    rows=sorted(set().union(*T))
    A=columns(T,rows)
    for k in K: assert theta(inverse(E[k]))==theta(E[k])
    rel=relations(E)
    n=sum(t[0]=='three' for t in rel)
    B=columns([r for t,p,r in rel],K)
    assert (A*B).is_zero_matrix
    return E,K,A,B,n,rel,rows


basic=[x,y,x-1,y-1,x-y]
wide=basic+[x*y-1,x+1,y+1,x+y]
three=basic+[z,z-1,x-z,y-z]
cyclic=[x,y,z,x-1,y-1,z-1,1+x*(z-1),1+y*(x-1),1+z*(y-1),1+x*y*z]


def piv(M):
    return M.rref()[1]


def sparse(v):
    return [[i,str(t)] for i,t in enumerate(v) if t]


def inspect(label,d,L,native):
    E,K,A,B,n,rel,rows=design(d,L)
    assert all(len(p.factor()[1])==1 and p.factor()[1][0][1]==1 for p in L)
    # Choose the last variable for the cyclic test, x for the others.
    var='z' if label=='cyclic' else 'x'
    I=[i for i,r in enumerate(rows) if all(var in u for u in r)]
    J=[i for i,r in enumerate(rows) if any(var in u for u in r)]
    rank=len(piv(A))
    r=len(piv(A[I,:]))
    assert r==len(piv(A[J,:]))
    # Eliminate dependent rows with exact arithmetic. Certify the residual
    # directions by independent native solves and lift to the full matrices.
    N=Matrix.hstack(*A.nullspace())
    assert N.cols==len(K)-rank==len(piv(N)) and (A*N).is_zero_matrix
    C=B[:,:n]
    rb=len(piv(B))
    assert len(piv(C))==n
    data=dict(label=label,degree=d,letters=[str(t) for t in L],
              oriented=len(E),symbols=K,shape=list(A.shape),rank=rank,
              kernel=N.cols,variable=var,relative_rank=r,three_rank=n,
              relation_rank=rb,relations=[[kind,p] for kind,p,col in rel],
              checks=[],miss=[])
    # Add all symbols independent of the chosen variable as base columns.
    # This compares the actual relative problem, including the mixed rows.
    base_indices=[j for j,k in enumerate(K) if var not in k]
    base_cols=zeros(len(K),len(base_indices))
    for j,k in enumerate(base_indices):
        base_cols[k,j]=1
    relative=B.row_join(base_cols)
    assert (A[J,:]*relative).is_zero_matrix
    data['base_indices']=base_indices
    data['relative_gap']=len(K)-r-len(piv(relative))
    if label in ('wide4','extended'):
        assert data['relative_gap']==int(label=='wide4')
    # Start with a basis of the chosen relation span, extend within the kernel.
    order=[j-B.cols for j in piv(B.row_join(N)) if j>=B.cols]
    idx=list(piv(C.row_join(N[:,order]).row_join(N)))
    vec=[N[:,j] for j in order]
    vec.extend(N[:,j-n-len(order)] for j in idx if j>=n+len(order))
    assert len(vec)+n==N.cols
    # Several initial basis vectors can represent the same missed direction.
    # Subtract its pivot until the other tests lie in the relation span.
    assert len(order)<=1
    if order:
        _,ell=native.solve(B,vec[0])
        for j in range(1,len(vec)):
            vec[j]=vec[j]-vec[0]*(ell.dot(vec[j])/ell.dot(vec[0]))
    if vec:
        assert len(piv(C.row_join(Matrix.hstack(*vec))))==N.cols
    for b in vec:
        _,w=native.solve(C,b)
        assert w is not None
        v,l=native.solve(B,b)
        item=dict(target=sparse(b),dual_three=sparse(w))
        if l is None:
            item['solution']=sparse(v)
        else:
            item['dual_all']=sparse(l)
            _,lr=native.solve(relative,b)
            assert lr is not None
            item['dual_relative']=sparse(lr)
            data['miss'].append(len(data['checks']))
        data['checks'].append(item)
    assert len(data['miss'])==N.cols-rb
    print(label,len(K),rank,N.cols,n,rb,r,len(data['miss']),flush=True)
    return data,(K,A,B,vec)


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'campaign6'))
    from engine import Engine
    save=Path(__file__).with_name('evidence.json')
    generate='--generate' in sys.argv
    prior=None if generate else json.loads(save.read_text())
    native=Engine(None if generate else prior['native'])
    cases=[]
    for label,d,L in [('base',2,basic),('wide2',2,wide),('wide3',3,wide),
                      ('cyclic',4,cyclic),('wide4',4,wide),('extended',4,wide+[x*y+1])]:
        data,info=inspect(label,d,L,native)
        cases.append(data)
        if label=='wide4':
            K,A,B,vec=info
            assert data['miss']==[0]
        if label=='extended':
            H,T,C,_=info
            assert not data['miss'] and set(K)<set(H)
            b=zeros(len(H),1)
            for i,k in enumerate(K):
                b[H.index(k)]=vec[0][i]
            assert (T*b).is_zero_matrix
            v,l=native.solve(C,b)
            outside=[i for i,k in enumerate(H) if k not in K]
            assert v is not None and (C[outside,:]*v).is_zero_matrix
            assert any(v[j] and any(C[outside,j]) for j in range(C.cols))
            j=next(j for j in range(C.cols) if v[j] and any(C[outside,j]))
            broken=v.copy()
            broken[j]=0
            assert not (C[outside,:]*broken).is_zero_matrix
            lift=dict(target=sparse(b),solution=sparse(v),removed_index=j,
                      exterior_rows=outside)
            print('lift',len(sparse(b)),len(sparse(v)),len(outside))
    assert native.used==set(native.records)
    out=dict(cases=cases,lift=lift,native=native.records)
    if generate:
        save.write_text(json.dumps(out,sort_keys=True,indent=1)+'\n')
    else:
        assert out==prior
    print('PASS. Distinct native requests:',len(native.used))


if __name__=='__main__':
    main()
