"""Generate new lists without using the earlier triangle certificates. Check every kernel direction."""
from probe import *
from random import Random
from sympy import Matrix
here=Path(__file__).resolve().parent
def families():
    cubic=x**3-y**4-y-one
    ell=x*x-y**3+y
    yield 'elliptic',ell,powers(ell,x+1,6),2
    yield 'swapped',y*y-x**3+x,[P.R.from_dict({(j,i):q for (i,j),q in p.to_dict().items()}) for p in powers(ell,x+1,6)],2
    yield 'Gaussian',x*x+one,powers(x*x+one,1+x,5),2
    yield 'cubic',cubic,powers(cubic,x+1,5),3
    yield 'elliptic-3',ell,powers(ell,x+1,5),3
    for name,g,h in [('line',x+y,one),('cubic-grid',cubic,one),
        ('nonmonic',x*x*y-y**3-y-one,(x+y**2)**3),
        ('power',ell,ell**2),('extension',x*x+one,x+y)]:
        yield name,g,[one+i*g*h for i in [-1,0,1,2]],2
    rng=Random(13121110)
    for i in range(8):
        g=[ell,cubic][i%2]
        p,q=[rng.randrange(1,7)*x+rng.randrange(-4,7)*y+rng.randrange(1,9) for _ in range(2)]
        base=one if i%3==0 else x+y**2+i
        # A common residue with one forced additive coincidence.
        yield 'random'+str(i),g,[base,base+p*g,base+q*g,base+(p+q)*g],2

def make_moves(t,g,C,sol):
    tri=[[C[k][0][0],C[k][0][1],str(c)] for k,c in enumerate(sol) if c]
    out=Counter()
    for a,b,h in reduce_edges(solved(t,None,1,[None,None,tri]),poly(g)):
        out[tuple(sorted([a.key(),b.key()]))]+=h
    return [[str(h),a,b] for (a,b),h in sorted(out.items()) if h]

def run(args,native):
    name,g,L,k=args
    assert len(g.factor()[1])==1 and g.factor()[1][0][1]==1
    t=pairs(L,g,k)
    for a,b,n in t:V.unit(V.f(a),V.f(b),V.f(str(g)))
    M=P.matrix([P.vectors(u)[1] for u in t])
    N=native.kernel(M)
    C=P.prune(list(P.candidates(P.package(t),t,str(g),cut=True)),P.indexed(t)) if N.cols else []
    output=[]
    rank=0
    if C:
        A=P.as_matrix([w for tag,w in C],P.indexed(t))
        rank=A.rank()
    for j in range(N.cols):
        z=N[:,j]
        v=z*lcm(*(q.q for q in z))
        q=[[a,b,int(c)] for (a,b,n),c in zip(t,v) if c]
        T=P.indexed(q)
        T0=P.indexed(t)
        T0.update(T)
        X=Matrix(P.as_matrix([w for tag,w in C],T0).tolist())
        if C:
            sol,left=native.solve(X[:,:-1],X[:,-1])
        else:
            sol=None
            left=X[:,-1]
        if sol is not None:
            moves=make_moves(t,str(g),C,sol)
            V.verify(([name,0,j,moves],str(g),q))
            output.append(['moves',moves])
        else:
            assert (left.T*X[:,:-1]).is_zero_matrix and left.dot(X[:,-1])
            output.append(['miss',list(map(str,left))])
    print(name,len(t),N.cols,len(C),rank,Counter(r[0] for r in output),flush=True)
    return [name,str(g),len(t),N.cols,len(C),rank,output]
if __name__=='__main__':
    make=sys.argv[1:]==['--generate']
    path=here/'blind.json.gz'
    native=P.Engine(None if make else json.load(gzip.open(path))[0])
    out=[run(u,native) for u in families()]
    assert native.used==set(native.records)
    data=[native.records,out]
    print('systems',len(native.records),'columns',sum(v[2] for v in out),'kernel',sum(v[3] for v in out),Counter(k for v in out for k,w in v[-1]))
    if make:path.write_bytes(gzip.compress(json.dumps(data,sort_keys=True,separators=(',',':')).encode(),mtime=0))
    else:assert json.load(gzip.open(path))==json.loads(json.dumps(data))
