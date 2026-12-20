"""Reconstruct the thirteen Campaign 3 control symbols with exact rational parameters."""
import json, sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from math import lcm
import sympy as sp
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'adapters'))
import cycle_generators as G, cycle_algebra as C
from campaign3 import TARGETS_B, TARGETS_C

def steinberg(c):
    p,q=F(c).as_integer_ratio()
    return ('steinberg',(c,),[G.S,G.ONE_MINUS_S,(f'{q}*s-({p})',f'{q}*s')])

def add(dic,key,v):
    dic[key]+=v
    if not dic[key]: del dic[key]
def parts(a):
    s=[F(-1)] if a<0 else []
    for m in [abs(a.numerator),a.denominator]:
        for p,k in sp.factorint(m).items():
            for _ in range(k):s.append(F(p) if m==abs(a.numerator) else F(1,p))
    return s
def reduce_symbol(a,b,w,out,chains):
    if a==1 or b==1:return
    def bil1(x,y,z,c):add(chains,('bilinear1',x,y,z),c)
    def bil2(x,y,z,c):add(chains,('bilinear2',x,y,z),c)
    # (a,b) = tensor expansion + boundary of chains.
    if a==-1:
        bil1(a,a,b,w/2)
    elif b==-1:
        bil2(a,b,b,w/2)
    elif len(parts(a))>1:
        x=parts(a)[0]
        bil1(x,a/x,b,-w)
        reduce_symbol(x,b,w,out,chains)
        reduce_symbol(a/x,b,w,out,chains)
    elif a.denominator>1:
        bil1(a,1/a,b,w)
        reduce_symbol(1/a,b,-w,out,chains)
    elif len(parts(b))>1:
        x=parts(b)[0]
        bil2(a,x,b/x,-w)
        reduce_symbol(a,x,w,out,chains)
        reduce_symbol(a,b/x,w,out,chains)
    elif b.denominator>1:
        bil2(a,b,1/b,w)
        reduce_symbol(a,1/b,-w,out,chains)
    else:add(out,(a,b),w)
def expansion(a,b):
    v,c=Counter(),Counter()
    reduce_symbol(F(a),F(b),F(1),v,c)
    return v,c

@lru_cache(None)
def geometry(spec):
    s=spec[0]
    family={'steinberg':steinberg,'bilinear1':G.bilinear1,'bilinear2':G.bilinear2}[s]
    z=G.realise(family(*spec[1:]))
    assert z is not None, spec
    bd=C.boundary(z)
    observed={G.point_t(k):v for k,v in bd.terms.items()}
    if s=='steinberg':
        a=spec[1]
        expect={(a,1-a):F(1)}
    else:
        x,y,b=spec[1:] if s=='bilinear1' else (spec[2],spec[3],spec[1])
        expect=Counter()
        for k,m in [(x,1),(y,1),(x*y,-1)]:
            if k!=1:add(expect,(k,b) if s=='bilinear1' else (b,k),F(m))
    assert observed==expect,(spec,observed,expect)
    return z

def main():
    for value in (F(-9,2),F(2,3),F(4,3)):geometry(('steinberg',value))
    primes=[2,3,5,7]
    dims=[(x,y) for x in primes for y in primes]
    def column(v):
        assert set(v)<=set(dims)
        return sp.Matrix([v[k] for k in dims])
    basis=[]; M=sp.zeros(len(dims),0)
    for h in range(2,101):
        for j in range(1,h):
            if sp.gcd(h,j)!=1:continue
            for c in [F(h,j),F(j,h)]:
                if set(p for a in (c,1-c) for v in parts(a) for p in (v.numerator,v.denominator)) - {-1,1,*primes}:continue
                v,d=expansion(c,1-c)
                trial=M.row_join(column(v))
                if trial.rank()>M.cols:
                    M=trial;basis.append((c,d))
            if M.cols==len(dims):break
        if M.cols==len(dims):break
    print('Steinberg tensor basis',M.shape,[str(t[0]) for t in basis],flush=True)
    records=[]
    for a,b in TARGETS_B+TARGETS_C:
        v,d=expansion(a,b)
        X=M.gauss_jordan_solve(column(v))[0]
        for x,(c,cs) in zip(X,basis):
            if x:
                add(d,('steinberg',c),F(x))
                for k,r in cs.items():add(d,k,-F(x)*r)
        m=lcm(*(x.denominator for x in d.values()))
        B=C.Cycle('pt',3,2)
        chains=[]
        for k,w in d.items():
            B=B.add(geometry(k),int(w*m))
            chains.append({'family':k[0],'params':list(map(str,k[1:])),'coef':int(w*m)})
        C._CACHE.clear()
        actual=C.boundary(B)
        expected=C.point_cycle(2,[a,b],m)
        assert actual.terms==expected.terms
        print(a,b,m,len(chains),'verified',flush=True)
        records.append(dict(target=[str(a),str(b)],m=m,chains=chains,ideal_chain=B.to_json(),boundary=actual.to_json()))
    assert len(records)==13
    (here/'controls.json').write_text(json.dumps(records,indent=1)+'\n')
if __name__=='__main__':main()
