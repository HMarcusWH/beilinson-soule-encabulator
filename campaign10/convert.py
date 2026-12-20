"""Compile the pilot into pure five-term relations over a composite valuation."""
from pathlib import Path
import sys, os, gzip, json
from fractions import Fraction as Q
from collections import Counter, defaultdict
from itertools import permutations
from multiprocessing import get_context
import flint as fl
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home/'pilot'))
import transport as P
from examples import sign

R=fl.fmpq_mpoly_ctx.get(('x','y','s'))
def poly(x):return fl.fmpq_mpoly(str(x),R)
one=R.constant(1)
zero=R.constant(0)
class F:
    def __init__(self,a,b=one):
        assert b
        if not b.is_one():
            g=a.gcd(b)
            if not g.is_one():a,b=a//g,b//g
            t=b.leading_coefficient()
            a,b=a/t,b/t
        self.n,self.d=a,b
    def __sub__(x,y):return F(x.n*y.d-y.n*x.d,x.d*y.d)
    def __add__(x,y):return F(x.n*y.d+y.n*x.d,x.d*y.d)
    def __mul__(x,y):return F(x.n*y.n,x.d*y.d)
    def __truediv__(x,y):return F(x.n*y.d,x.d*y.n)
    def __eq__(x,y):return x.n==y.n and x.d==y.d
    def key(x):return (str(x.n),str(x.d))
    def regular(x,p):return bool(x.n%p and x.d%p and (x.n-x.d)%p)
    def same(x,y,p):return not (x.n*y.d-y.n*x.d)%p
    def orbit(x):return [F(a,b) for a,b,h in P.orbit(x.n,x.d)]
def parse(row):return F(poly(row[0]),poly(row[1]))
O,S=F(one),F(R.gens()[2])
def cr(w):
    a,b,c,d=w
    def det(x,y):return x[0]*y[1]-x[1]*y[0]
    return F(det(a,c)*det(b,d),det(a,d)*det(b,c))
def point(x):return (x.n,x.d)
anchors=[(one,zero),(zero,one),(one,one)]
def coords(W):return [cr(W[:3]+[w]) for w in W[3:]]

def star(raw,g):
    # Same deterministic order as the initial matching, preserving the actual edges.
    groups=[]
    for key in sorted(raw):
        a,b=[P.function(k) for k in key]
        for r,t,row in groups:
            match=next(((x,y,s) for x,y,s in P.orbit(a,b) if not (x*t-y*r)%g),None)
            if match:
                x,y,s=match
                row.append((x,y,s*int(raw[key])))
                break
        else:groups.append((a,b,[(a,b,int(raw[key]))]))
    for A,B,row in groups:
        if sum(v for a,b,v in row):
            A,B=next((x,y) for x,y,s in P.orbit(P.R.constant(2),P.R.constant(1)) if not (x*B-y*A)%g)
        for a,b,v in row:
            if a*B!=b*A:yield parse((a,b)),parse((A,B)),Q(v)

def change(fixed,x,y,k):
    if x==y:return
    W=anchors+[point(fixed)]
    for i in range(4):
        T=W[:i]+W[i+1:]+[point(x),point(y)]
        a,b=coords(T)
        yield a,b,(-1)**i*k

def translated(e,sol):
    row=[e['chart'],e['curve'],e['column'],e['points'],e['g'],e['t']]
    _,_,_,raw=P.setup(row)
    yield from star(raw,P.function(e['g']))
    L=[(poly(a),poly(b)) for a,b in P.points(P.decode(e['points']))]
    for w,v,p,c in sol[5]:
        a,b=coords([L[i] for i in w])
        A,B=coords([L[v[i]] for i in p])
        # Subtract dH from the star boundary. Swapping the final letters costs a sign.
        yield from change(b,a,A,Q(c))
        yield from change(A,b,B,-Q(c))

def solved(t,e,stage,r):
    base=t if stage<=2 else P.before(e,True)[5] if stage==3 else r[3]
    G=P.package(base)
    for i,j,c in r[2]:
        u,v=parse(G[i]),parse(G[j])
        x=(O-v)/(u-v)
        yield x,u*x,Q(c)

def allbad(x,y,p):
    L=anchors+[point(x),point(y)]
    for h in permutations(range(5)):
        V=[L[j] for j in h]
        z=cr(V[:4])
        if z.n%p:continue
        w=cr(V[:3]+V[4:])
        if not (w.n-w.d)%p:
            return O-z,w,-sign(h)
    raise AssertionError("all-bad normalization")

def reduce_edges(edges,p):
    # Align regular edges within one residue orbit and average over its stabilizer.
    groups=[]
    for x,y,c in edges:
        assert x.same(y,p)
        if not x.regular(p):
            a,b,h=allbad(x,y,p)
            yield a,b,h*c
            continue
        X,Y=x.orbit(),y.orbit()
        for v,H in groups:
            if any(v.same(z,p) for z in X):break
        else:
            H=Counter()
            v=x
            groups.append((v,H))
        J=[i for i in range(6) if X[i].same(v,p)]
        for i in J:
            a,b=X[i].key(),Y[i].key()
            q=(1,-1,-1,1,-1,1)[i]*c/len(J)
            if a>b:a,b,q=b,a,-q
            H[a,b]+=q
    for v,H in groups:
        deg=Counter()
        h=v+S
        for (u,w),k in sorted(H.items()):
            if not k:continue
            deg[u]+=k
            deg[w]-=k
            x,y=parse(u),parse(w)
            # Cone x -> y to the same point h for this entire component.
            for f,m in [(lambda t:t,1),(lambda t:O-t,-1),(lambda t:(O-t)/t,1)]:
                X=f(h)/f(x)
                Y=f(y)/f(x)
                lam=(O-Y)/(O-X)
                yield O/(O-lam),O/X,k*m
        assert not any(deg.values()),deg

def compile_one(task):
    (e,t),stage,r=task
    edges=list(translated(e,r) if stage==6 else solved(t,e,stage,r))
    out=Counter()
    for a,b,k in reduce_edges(edges,poly(e['g'])):
        out[tuple(sorted([a.key(),b.key()]))]+=k
    moves=[[str(k),a,b] for (a,b),k in sorted(out.items()) if k]
    return [e['chart'],e['curve'],e['column'],stage,len(edges),moves]

def tasks():
    more=iter(P.get('transport.json.gz'))
    for inp,(s,r) in zip(P.leftover(),P.final(),strict=True):
        if r[0]==2:s,r=6,next(more)
        yield inp,s,r
    assert next(more,None) is None
def write(data):
    raw=json.dumps(data,separators=(',',':')).encode()
    (home/'moves.json.gz').write_bytes(gzip.compress(raw,mtime=0))
if __name__=='__main__':
    args=list(tasks())
    out=[]
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for i,rec in enumerate(pool.imap(compile_one,args),1):
            out.append(rec)
            if i%50==0:print(i,flush=True)
    assert len(out)==512
    print(len(out),sum(len(r[-1]) for r in out),Counter(len(r[-1]) for r in out))
    write(out)
