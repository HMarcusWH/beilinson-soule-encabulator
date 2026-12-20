"""Checker independent of RE2. Work in the cubical coordinates v=1-2*u over Q(E)."""
import itertools as it, json, hashlib, subprocess
from collections import Counter
from pathlib import Path
import sympy as sp
from math import gcd
from functools import reduce
from fractions import Fraction as Q
root=Path(__file__).resolve().parent
def read(s):return json.loads((root/s).read_text())
def labels(n):return list(it.combinations(range(6),n))
def column(d,n):return sp.Matrix([d.get(''.join(map(str,S)),0) for S in labels(n)])
def signed(d,integral=False):
    a=Counter()
    for word,c in d.items():
        w=tuple(int(k) for k in word)
        for e,h in it.product([1,-1],repeat=2):
            if integral and e<0:continue
            a[w,e,h]+=c*e
    return a
def d(a):
    result=Counter()
    for (w,e,h),c in a.items():
        for i,k in enumerate(w):
            rest=w[:i]+w[i+1:]
            result[rest,e,h]+=(-1)**i*c
            result[rest,-e,(-1)**k*h]-=(-1)**i*c
    return Counter({w:c for w,c in result.items() if c})
def geometry(a):
    # f=2y+a, g=x+2. Verify simple, disjoint zeros in the affine curve
    # and direct substitution into every partial face of every signed pair.
    x,y=sp.symbols('x y')
    f=2*y+a; g=x+2; P=4*x**3-4*x+a*a
    assert sp.degree(sp.gcd(P,sp.diff(P,x)),x)==0 and P.subs(x,-2)!=0
    assert sp.expand(f**2-P-4*(y**2+a*y-x**3+x))==0
    checked=0;empty=0;positive=0
    for n in (3,4,5):
        v=sp.symbols('v0:'+str(n))
        for w in labels(n):
            for mask in it.product((0,1,-1),repeat=n):
                # zero is the unfixed marker, never an endpoint
                idx=[i for i,t in enumerate(mask) if not t]
                ks=[w[i] for i in idx]
                # Literal substitution into the products, prior to orienting.
                z=[v[i] if not t else t for i,t in enumerate(mask)]
                lhs1=sp.prod(z);lhs2=sp.prod(z[i]**w[i] for i in range(n))
                r=sp.prod(t for t in mask if t)
                s=sp.prod(t**k for t,k in zip(mask,w) if t)
                assert lhs1==r*sp.prod(v[i] for i in idx)
                assert lhs2==s*sp.prod(v[i]**w[i] for i in idx)
                if len(idx)<2:
                    # f is nonconstant, and g/f^k has order 1 over x=-2.
                    empty+=4
                else:
                    # Smith index m, residual equation T^m=+/-g/f^k.
                    # Its simple zero over x=-2 implies irreducibility by Eisenstein.
                    m=reduce(gcd,[k-ks[0] for k in ks])
                    assert m>=1 and all((k-ks[0])%m==0 for k in ks)
                    positive+=4
                checked+=4
    return dict(model=f'y^2+{a}*y=x^3-x',faces_including_whole=checked,empty=empty,rank_two=positive)
def singular():
    # Check the curve calculations separately using polynomial ideals.
    commands=['ring R=0,(x,y),dp;']
    for a in (0,1):
        eq=f'y^2+{a}*y-x^3+x'
        f=f'2*y+{a}'
        for eqs in ([eq,f,'3*x^2-1'],[eq,f,'x+2']):
            commands.append('print("UNIT "+string(reduce(1,std(ideal('+','.join(eqs)+')))==0));')
    run=subprocess.run(['Singular','-q','--no-warn'],input='\n'.join(commands+['quit;']),text=True,capture_output=True,check=True)
    assert run.stdout.count('UNIT 1')==4 and '? ' not in run.stdout,run.stdout
def main():
    data=read('certificates.json'); frozen=read('targets.json')
    assert hashlib.sha256((root/'targets.json').read_bytes()).hexdigest()==data['target_sha256']
    A=sp.Matrix(frozen['D4']);B=sp.Matrix(data['D5'])
    assert A.rank()==10 and B.rank()==5 and (A*B).is_zero_matrix
    assert [s['z'] for s in data['solutions']]==frozen['kernel']
    assert sp.Matrix.hstack(*(column(s['z'],4) for s in data['solutions'])).rank()==5
    for M,n in ((A,4),(B,5)):
        for j,w in enumerate(labels(n)):
            z={''.join(map(str,w)):1}
            expected={''.join(map(str,t)):int(M[k,j]) for k,t in enumerate(labels(n-1)) if M[k,j]}
            assert d(signed(z))==signed(expected)
    certs=[]
    for sol in data['solutions']:
        z=signed(sol['z']); bulk=signed(sol['B']); integral=signed(sol['B'],True)
        assert len(z)==20 and len(integral)==2 and not d(z)
        assert d(bulk)==Counter({k:2*c for k,c in z.items()})
        assert d(integral)==z
        assert d(Counter({next(iter(integral)):1}))!=z
        certs.append({'z':sol['z'],'integral_filler':[[list(w),e,h,c] for (w,e,h),c in integral.items()]})
    neg=data['calls'][-1]
    l=sp.Matrix([Q(x) for x in neg['result']['left']])
    assert (l.T*B).is_zero_matrix and l.dot(sp.Matrix(neg['arguments']['rhs']))!=0
    singular()
    result={'curves':[geometry(0),geometry(1)],'integral_certificates':certs}
    (root/'geometry.json').write_text(json.dumps(result,indent=1)+'\n')
    print(result['curves']);print('all five integral fillings verified, both curves')
if __name__=='__main__':main()
