"""Singular symbols from monomial lifts. Run from the Campaign 9 repository root."""
from collections import Counter, defaultdict
from functools import lru_cache
import sys,os,gzip,json,hashlib
from pathlib import Path
from multiprocessing import get_context
from itertools import combinations
if not __debug__: raise RuntimeError("Enable assertions")
root=Path.cwd()
sys.path.insert(0,str(root/'campaign9'))
from census import R,points
from spaces import decode
import flint as fl
from examples import d,h,read

def clean(A):
    return Counter({k:v for k,v in A.items() if v})

def frac(a,b):
    assert a and b
    c=a.gcd(b)
    a,b=a//c,b//c
    u=b.leading_coefficient()
    return a/u,b/u

def coord(a,b):
    a,b=frac(a,b)
    return (str(a),str(b))

def orbit(a,b):
    yield a,b,1
    yield b,a,-1
    yield b-a,b,-1
    yield b,b-a,1
    yield a,a-b,-1
    yield a-b,a,1

def normal(a,b):
    D={}
    for x,y,s in orbit(a,b):
        key=coord(x,y)
        if key in D and D[key]!=s: return None,0
        D[key]=s
    k=min(D)
    return k,D[k]

def singular(out,a,b,s,g):
    assert (a-b)%g==0 and a%g and b%g
    if a==b:return
    q=coord(a,b)
    r=coord(b,a)
    out[min(q,r)]+=s if q<r else -s

def reduce_symbol(raw,g,all_keys=False):
    # For residue class with an odd stabilizer use a harmonic constant as hub.
    groups=[]
    for key in sorted(raw):
        a,b=[fl.fmpq_mpoly(k,R) for k in key]
        assert a%g and b%g and (a-b)%g
        for r,t,row in groups:
            match=next(((x,y,s) for x,y,s in orbit(a,b) if not (x*t-y*r)%g),None)
            if match:
                x,y,s=match
                row.append((x,y,s*raw[key]))
                break
        else:
            groups.append((a,b,[(a,b,raw[key])]))
    small=Counter()
    n=0
    for A,B,row in groups:
        if sum(r[2] for r in row):
            A,B=next((x,y) for x,y,s in orbit(R.constant(2),R.constant(1)) if not (x*B-y*A)%g)
            assert normal(A,B)[1]==0
        for a,b,s in row:
            if a*B==b*A: continue
            n+=1
            # d[infty,0,1,x,y] = [x]-[y] + [y/x]-[(1-y)/(1-x)]+[x(1-y)/y(1-x)]
            singular(small,A*b,B*a,s,g)
            singular(small,(B-A)*b,B*(b-a),-s,g)
            singular(small,(B-A)*a,A*(b-a),s,g)
    return n,small if all_keys else clean(small)

def before(e,all_keys=False):
    P=points(decode(e['points']))
    g=fl.fmpq_mpoly(e['g'],R)
    D=[[a*t-b*s for s,t in P] for a,b in P]
    assert all(D[i][j]%g for i,j in combinations(range(len(P)),2))
    t=read(e['t'],3,2,12)
    z=h(0,h(1,t))
    raw=Counter()
    for (a,b,c,k),u in d(z).items():
        name,s=normal(D[a][c]*D[b][k],D[a][k]*D[b][c])
        raw[name]+=s*u
    raw=clean(raw)
    n,small=reduce_symbol(raw,g,all_keys)
    return [e['chart'],e['curve'],e['column'],len(raw),n,[[*a,s] for a,s in sorted(small.items())]]

def go(entries):
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        out=[]
        for i,k in enumerate(pool.imap(before,entries,chunksize=20),1):
            out.append(k)
            if i%1000==0:print(i,flush=True)
    print('raw',Counter(r[3] for r in out))
    print('small',Counter(len(r[5]) for r in out))
    print('summary',Counter((r[3]>0,len(r[5])>0) for r in out))
    return out

if __name__=='__main__':
    data=json.load(gzip.open('campaign9/witnesses.json.gz'))
    assert len(data)==7599
    out=go(data)
    for e,r in zip(data,out): assert r[:3]==[e['chart'],e['curve'],e['column']]
    print('original-support defects',Counter((r[3]>0,len(r[5])) for e,r in zip(data,out) if e['aux']))
    name=Path(__file__).with_name('tails.json.gz')
    b=json.dumps(out,separators=(',',':')).encode()
    if sys.argv[1:]==['--generate']:name.write_bytes(gzip.compress(b,mtime=0))
    else: assert not sys.argv[1:] and gzip.decompress(name.read_bytes())==b
