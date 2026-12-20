"""Recompute the signed boundaries by deletion and verify positive relations."""
from allfaces import *
def final():
    new=iter(get('face.json.gz'))
    out=[(5,next(new)) if r[0]==2 else (i,r) for i,r in later()]
    assert next(new,None) is None
    return out

def boundary(G,i,j,g):
    a,b,c,d=pick(G,i,j)
    assert a!=b and c!=d and b%g and d%g and not (a-b)%g and not (c-d)%g
    one=R.constant(1)
    zero=R.constant(0)
    P=[(one,zero),(zero,one),(one,one),frac((d-c)*b,a*d-b*c),frac((d-c)*a,a*d-b*c)]
    # The normalized reductions must collide.
    D=[[x*q-y*p for p,q in P] for x,y in P]
    assert all(D[x][y] for x,y in combinations(range(5),2))
    assert not D[3][4]%g
    C=Counter()
    for j in range(5):
        h,k,l,m=[t for t in range(5) if t!=j]
        f,s=normal(D[h][l]*D[k][m],D[h][m]*D[k][l])
        if s:C[f]+=(-1)**j*s
    return clean(C)

def check(args):
    (e,t),(stage,r)=args
    if r[0]==2:
        assert not r[2]
        return None
    assert r[2]
    base=t if stage<=2 else before(e,True)[5] if stage==3 else r[3]
    assert len(base)==len(data(base))
    G=package(base)
    g=function(e['g'])
    cols=[]
    for i,j,c in r[2]:
        assert 0<=i<j<len(G) and Q(c)
        cols.append(boundary(G,i,j,g))
    M=as_matrix(cols,indexed(t))
    B=Matrix(M.tolist())
    sol=Matrix([Q(v[2]) for v in r[2]])
    A,y=B[:,:-1],B[:,-1]
    assert A*sol==y and A*Matrix([0]+list(sol[1:,:]))!=y
    I=list(A.T.rref()[1])
    assert len(I)==A.cols<=24
    return A[I,:],y[I,:],sol

if __name__=='__main__':
    make=sys.argv[1:]==['--generate']
    path='proof.json.gz'
    native=Engine() if make else Engine(get(path))
    if make:from encabulator_mcp.core_ops import core_witness_check
    stats=Counter()
    failed=[]
    tasks=list(zip(leftover(),final(),strict=True))
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        for ((e,t),(stage,r)),item in zip(tasks,pool.imap(check,tasks,chunksize=4),strict=True):
            if item is None:
                failed.append([len(t),e['chart'],e['curve'],e['column']])
                assert not e['aux']
                continue
            B,y,sol=item
            ans=native.call(B,y)
            assert Matrix(list(map(Q,ans['solution'])))==sol
            if make:
                assert core_witness_check(matrix=pack(B),rhs=list(map(str,y)),kind='solution',witness=list(map(str,sol)))=={'verified':True}
            stats[stage,bool(e['aux'])]+=1
    print(len(native.used),'distinct reduced systems')
    print(stats,'unresolved',len(failed),'first by tail size',sorted(failed)[:3])
    assert sum(stats.values())+len(failed)==512 and set(native.records)==native.used
    if make:
        save(path,native.records)
        (directory/'misses.json').write_text(json.dumps(sorted(failed))+'\n')
    else:
        assert sorted(failed)==json.loads((directory/'misses.json').read_text())
