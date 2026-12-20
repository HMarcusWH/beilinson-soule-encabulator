"""Compute exterior products over Q(x,y), compress independent rows for RE2."""
from lifts import *
from sympy import Matrix, Rational as Q
from engine import Engine, pack, digest
directory=Path(__file__).parent
def get(name):return json.load(gzip.open(directory/name))
def save(name,data):
    b=json.dumps(data,separators=(',',':'),sort_keys=True).encode()
    (directory/name).write_bytes(gzip.compress(b,mtime=0))
def function(s):return fl.fmpq_mpoly(s,R)
def divisor(a):
    unit,fac=a.factor()
    test=R.constant(unit)
    D=Counter()
    for f,m in fac:
        test*=f**m
        c=f.leading_coefficient()
        D['p'+str(f/c)]+=m
        unit*=c**m
    assert a==test
    for v,h in [(abs(unit.p),1),(unit.q,-1)]:
        check=1
        for p,m in v.factor():
            D['q'+str(p)]+=h*m
            check*=p**m
        assert check==v
    return D

def vectors(t):
    a,b=map(function,t[:2])
    A=divisor(a)
    B=divisor(b)
    U=divisor(b-a)
    U.subtract(B)
    A.subtract(B)
    wedge=Counter()
    for x,m in A.items():
        for y,n in U.items():
            if x<y:wedge[x,y]+=m*n
            if x>y:wedge[y,x]-=m*n
    return clean(A),clean(wedge)

def matrix(L):
    return Matrix([[r[key] for r in L] for key in sorted({k for r in L for k in r})])

def test(row):
    X,Y=map(matrix,zip(*(vectors(t) for t in row)))
    b=Matrix([t[2] for t in row])
    assert (X*b).is_zero_matrix and (Y*b).is_zero_matrix
    i=list(Y.T.rref()[1])
    B=Y[i,:]
    assert 0<min(B.shape) and max(B.shape)<=24
    return X.rank(),B

if __name__=='__main__':
    make=sys.argv[1:]==['--generate']
    path='rank.json.gz'
    native=Engine() if make else Engine(get(path))
    if make:from encabulator_mcp.core_ops import core_witness_check
    rows=[r[-1] for r in get('tails.json.gz') if r[-1]]
    hist=Counter()
    count=0
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        for t,(rank,B) in zip(rows,pool.imap(test,rows,chunksize=8),strict=True):
            r=native.call(B)
            assert r['rank']==B.rows
            b=Matrix([s[2] for s in t])
            if make:
                assert core_witness_check(matrix=pack(B),rhs=[0]*B.rows,kind='solution',witness=list(map(str,b)))=={'verified':True}
            assert (B*b).is_zero_matrix
            hist[B.cols-r['rank']]+=1
            count+=1
    assert count==512 and set(native.records)==native.used
    if make:save(path,native.records)
    print(count,'tails,',len(native.records),'distinct rank problems')
    print('nullity histogram',hist)
