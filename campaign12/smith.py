"""Decompose all higher-index binomial pairs over their actual constant fields."""
from pathlib import Path
import sys,json
from collections import Counter
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'campaign9'))
from charts import orbits, equations, index, reduce_basis, smith_normal_decomp, sp, combinations
if not __debug__:raise RuntimeError('Assertions required')
z=sp.Symbol('z')

def classify(e,f,E):
    M=sp.Matrix([e[0],f[0]])
    D,U,V=smith_normal_decomp(M,domain=sp.ZZ)
    n=index(e,f)
    assert U*M*V==D and abs(U.det())==abs(V.det())==1 and D[0,0]*D[1,1]==n
    a,b=(e[1]**int(U[i,0])*f[1]**int(U[i,1]) for i in [0,1])
    B=reduce_basis(V[:,2:])
    assert M*B==sp.zeros(2) and abs(V[:,:2].row_join(B).det())==1
    m1,m2=int(D[0,0]),int(D[1,1])
    if m1==1:
        G=sp.Poly(z**n-sp.Rational(b),z,domain=sp.QQ)
    else:
        assert (m1,m2)==(2,2) and a!=4*b
        G=sp.Poly((z*z-a-4*b)**2-16*a*b,z,domain=sp.QQ)
    assert G.is_sqf
    unit,fac=G.factor_list()
    assert unit*sp.prod(h**m for h,m in fac)==G and all(m==1 for h,m in fac)
    result=[]
    for h,m in fac:
        # A saturated character is represented by (coefficient, z exponent, x power, y power).
        if m1==1:
            alpha=sp.Poly(a,z,domain=sp.QQ)
            beta=sp.Poly(z,z,domain=sp.QQ)
        else:
            iz=sp.invert(sp.Poly(z,z,domain=sp.QQ),h)
            alpha=(sp.Poly((z*z+a-4*b)/2,z,domain=sp.QQ)*iz).rem(h)
            beta=(sp.Poly((z*z-a+4*b)/4,z,domain=sp.QQ)*iz).rem(h)
        assert (alpha**m1).rem(h).as_expr()==a and (beta**m2).rem(h).as_expr()==b
        W=V[:,:2].row_join(B).tolist()
        def element(w):
            i,j,r,t=[sum(int(w[l])*int(W[l][k]) for l in range(4)) for k in range(4)]
            if r or t:return (None,r,t) if not producing else coeff(i,j,r,t)
            return coeff(i,j,r,t)
        def coeff(i,j,r,t):
            p,i=divmod(i,m1)
            q,j=divmod(j,m2)
            c=(sp.Rational(a**p*b**q)*(alpha**i)*(beta**j)).rem(h)
            return c.as_expr(),r,t
        producing=True
        assert all(element(v)==(sp.Rational(c),0,0) for v,c in (e,f))
        base=[element(tuple(int(j==i) for j in range(4))) for i in range(4)]
        labels=[(sp.Integer(1),0,0),(sp.Integer(-1),0,0)]+base+[
            element(tuple(-int(j==i) for j in range(4))) for i in range(4)]
        kind='collision'
        active=[]
        if len(set(labels))==10:
            producing=False
            for j,(w,c) in enumerate(E):
                if element(w)==(sp.Rational(c),0,0):active.append(j)
            assert len(active)>=2
            kind='covered' if any(index(E[j],E[k])==1 for j,k in combinations(active,2)) else 'residual'
        result.append([str(h.as_expr()),h.degree(),kind,[[str(c),r,t] for c,r,t in base],active])
    return result

def run():
    E=equations()
    out=[]
    for i,(e,f,n) in enumerate(orbits()):
        d=index(e,f)
        if d==1:continue
        out.append([i,n,d,classify(e,f,E)])
    assert len(out)==108 and sum(v[1] for v in out)==6948
    print('components',Counter(w[2] for v in out for w in v[3]))
    print('degrees',Counter(w[1] for v in out for w in v[3] if w[2]=='residual'))
    print('orbit types',Counter(tuple(sorted(set(w[2] for w in v[3]))) for v in out))
    return out

if __name__=='__main__':
    result=run()
    path=here/'components.json'
    if sys.argv[1:]==['--generate']:path.write_text(json.dumps(result,separators=(',',':'))+'\n')
    else:assert json.loads(path.read_text())==result
