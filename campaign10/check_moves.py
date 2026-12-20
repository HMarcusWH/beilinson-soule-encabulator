"""Standalone FLINT verifier. Does not import the converter or search code."""
from pathlib import Path
from fractions import Fraction
from collections import Counter
import gzip, json, os, copy
from multiprocessing import get_context
import flint as fl
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
A=fl.fmpq_mpoly_ctx.get(('x','y','s'))
def f(v):return fl.fmpq_mpoly(v,A)
def prim(a,b):
    assert a and b
    c=a.gcd(b)
    return a//c,b//c
def order_s(a):return min((int(w[2]) for w in a.to_dict()),default=float('inf'))
def unit(a,b,p,reverse=False):
    a,b=prim(a,b)
    if reverse:
        x=a.subs({'s':0})
        y=b.subs({'s':0})
        assert x and y
        x,y=prim(x,y)
        assert y%p and not (x-y)%p
    else:
        assert b%p and order_s((a-b)%p)>order_s(b%p)
def add(V,a,b,c):
    a,b=prim(a,b)
    if a==b:return
    def key(u,v):
        t=v.leading_coefficient()
        return str(u/t),str(v/t)
    k,j=key(a,b),key(b,a)
    V[min(k,j)]+=c if k<j else -c
def column(m,p,reverse=False):
    q,(r,t),(u,v)=m
    a,b,c,d=map(f,(r,t,u,v))
    unit(a,b,p,reverse)
    unit(c,d,p,reverse)
    h=a*d+b*c-b*d
    out=Counter()
    for x,y,z in [(a,b,1),(c,d,1),(h,a*d,-1),(h,b*c,-1),(h,a*c,1)]:
        add(out,x,y,z)
    return Counter({k:v for k,v in out.items() if v})

def verify(task,reverse=False):
    rec,g,tail=task
    p=f(g)
    assert p.degrees()[2]==0 and tail and rec[-1]
    out=Counter()
    for a,b,n in tail:
        unit(f(a),f(b),p)
        add(out,f(a),f(b),-n)
    for m in rec[-1]:
        q=Fraction(m[0])
        assert q
        for key,z in column(m,p,reverse).items():out[key]+=q*z
    assert not any(out.values()),rec[:3]
    return len(rec[-1])

def cases():
    moves=json.load(gzip.open(here/'moves.json.gz'))
    E=json.load(gzip.open(here.parent/'campaign9/witnesses.json.gz'))
    L=json.load(gzip.open(here/'pilot/tails.json.gz'))
    assert len(E)==len(L)==7599 and len(moves)==512
    it=iter(moves)
    for e,r in zip(E,L,strict=True):
        assert [e['chart'],e['curve'],e['column']]==r[:3]
        if r[:3]==[239,431,3]:assert not r[-1]
        if r[-1]:
            m=next(it)
            assert m[:3]==r[:3]
            yield m,e['g'],r[-1]
    assert next(it,None) is None

def damage(seed,i):
    v=copy.deepcopy(seed)
    m=v[0][-1]
    if i==0:m[0][0]=str(-Fraction(m[0][0]))
    elif i==1:m.pop()
    elif i==2:m[0][1][1]='0'
    try:verify(v,i==3)
    except AssertionError:return True
    return False

if __name__=='__main__':
    data=list(cases())
    for k in ([248,336,21],[244,22,6],[244,207,6]):
        item=next(z for z in data if z[0][:3]==k)
        print(k,verify(item),'relations',flush=True)
    for i in range(4):assert any(damage(x,i) for x in data)
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        out=list(pool.imap(verify,data))
    print(len(out),'vectors',sum(out),'moves, 4 mutations rejected')
