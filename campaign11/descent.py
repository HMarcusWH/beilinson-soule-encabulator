"""Triangular rewriting on full finite support kernels using RE2 and rational replay."""
from extend import *
import flint as fl
from sympy import Matrix, Rational as QQ
from math import lcm,gcd

def order(t):
    # Primitive integral representative up to inversion and global sign.
    a,b=[P.function(q) for q in t[:2]]
    coeff=[x for f in (a,b) for x in f.coeffs()]
    m=lcm(*(int(x.q) for x in coeff))
    z=[int(x*m) for x in coeff]
    height=max(map(abs,z))//gcd(*z)
    return max(a.total_degree(),b.total_degree()),height,P.coord(a,b),P.coord(b,a)

def ordered(t):return sorted(range(len(t)),key=lambda i:order(t[i]))

def problem(X,idx,j):
    B=X[:,idx]
    y=X[:,j]
    rows=list(B.row_join(y).T.rref()[1])
    return B,y,rows

def run(item,native,check):
    rec,g,t=item[0]
    extra=item[1]
    cols=[P.vectors(u)[1] for u in t]
    X=P.matrix(cols)
    E=Matrix.hstack(Matrix([c for a,b,c in t]),*[Matrix([c for a,b,c in q]) for q,sol in extra])
    assert (X*E).is_zero_matrix and all(sol for q,sol in extra)
    # Checking the solutions of these basis vectors is the responsibility of
    # check_moves.py and extend.py, both called by check.sh.
    piv=list(E.T.rref()[1])
    inv=E[piv,:].inv()
    idx=[]
    count=Counter()
    rules=[]
    for j in ordered(t):
        if not idx:
            assert any(X[:,j])
            idx.append(j)
            continue
        B,y,I=problem(X,idx,j)
        A,b=B[I,:],y[I,:]
        ans=native.call(A,b)
        assert ans['rank']==len(idx)
        if 'solution' in ans:
            kind='solution'
            v=Matrix([QQ(z) for z in ans[kind]])
            assert B*v==y
            r=Matrix.zeros(X.cols,1)
            r[j]=1
            for k,c in zip(idx,v):r[k]=-c
            w=inv*r[piv,:]
            assert E*w==r
            rules.append([j,[[i,str(c)] for i,c in zip(idx,v) if c],list(map(str,w))])
        else:
            kind='obstruction'
            v=Matrix([QQ(z) for z in ans[kind]])
            assert (v.T*B[I,:]).is_zero_matrix and v.dot(y[I,:])
            idx.append(j)
        count[kind]+=1
        if check:
            opts=dict(matrix=P.pack(A),kind=kind,rhs=list(map(str,b)),witness=ans[kind])
            assert check(**opts)==dict(verified=True)
            opts['witness']=['0']*len(v)
            assert any(b) and check(**opts)==dict(verified=False)
    assert len(idx)+len(rules)==X.cols and len(rules)==E.cols
    return [*rec[:3],idx,rules],count

def group(job):
    batch,records=job
    native=P.Engine(records)
    check=None
    if records is None:
        from encabulator_mcp.core_ops import core_witness_check
        check=core_witness_check
    out=[]
    stats=Counter()
    for item in batch:
        v,c=run(item,native,check)
        out.append(v)
        stats+=c
    return out,stats,(native.records if check else list(native.used))

if __name__=='__main__':
    args=list(zip(source(),json.load(gzip.open(home/'additional.json.gz')),strict=True))
    make=sys.argv[1:]==['--generate']
    path=home/'systems.json.gz'
    co=home/'rules.json.gz'
    records=None if make else json.load(gzip.open(path))
    out=[]
    seen={}
    stats=Counter()
    calls=0
    used=set()
    # Deterministic cache per contiguous batch, regardless of parallel scheduling.
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for i,(r,h,R) in enumerate(pool.imap(group,[(args[i:i+32],records) for i in range(0,len(args),32)])):
            stats+=h
            out.extend(r)
            calls+=len(R)
            used.update(R)
            if make:
                for k,v in R.items():
                    assert seen.setdefault(k,v)==v
            print(i,stats,calls,len(used),flush=True)
    assert len(out)==512 and sum(len(r[-1]) for r in out)==636
    if make:
        for file,data in [(co,out),(path,seen)]:
            file.write_bytes(gzip.compress(json.dumps(data,sort_keys=True,separators=(',',':')).encode(),mtime=0))
    else:
        assert used==set(records) and json.load(gzip.open(co))==out
