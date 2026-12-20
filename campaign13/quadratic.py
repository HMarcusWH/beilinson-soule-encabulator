"""Two-endpoint formulae. Compute boundaries by determinants, including their signs."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'campaign10'/'pilot'))
from identities import a,b,c,h as t, K,check,scale,boundary
Z,U=K.zero,K.one
def word(L):
    P=[(x,U) if x is not None else (U,Z) for x in L]
    d=[[i*t-j*s for s,t in P] for i,j in P]
    assert all(d[i][j] for i in range(len(P)) for j in range(i))
    terms=[]
    for i in range(5):
        j,k,l,m=[t for t in range(5) if t!=i]
        terms.append(((-1)**i,d[j][l]*d[k][m]/(d[j][m]*d[k][l])))
    return terms

def linear(r,s):
    assert r!=s
    return (t-r)/(s-r)
def residual(r,s):
    A=(1-s)/(1-r)
    F=A*(t-r)/(t-s)
    f=t/F
    q=A*r
    assert (1-t)/(1-F)==linear(s,q)
    assert F*linear(s,q)/t==A*(t-r)/(t*(A-1))
    assert f-1==(t-1)*(t-q)/(A*(t-r))
    W=word([None,Z,U,F,t])+scale(-1,word([None,s,r,U,t]))+scale(-1,word([None,Z,r,q,t]))
    edges=[(1,Z,U),(1,s,q),(-1,r,U),(1,s,U),(-1,s,r),(-1,r,q),(1,Z,q),(-1,Z,r)]
    check(W+[(-1,f)]+[(m,linear(i,j)) for m,i,j in edges])
    # Each finite divisor wedge coefficient equals its section coefficient.
    from collections import Counter
    D=Counter()
    for i,m in [(Z,1),(s,1),(r,-1)]:
        for j,n in [(U,1),(q,1),(r,-1)]:
            if i!=j:
                D[i,j]+=m*n
                D[j,i]-=m*n
    for m,i,j in edges:
        D[i,j]-=m
        D[j,i]+=m
    assert not any(D.values())
    return W,f

def equal(u,v,w):
    d=u*v/w
    l=w+d-u-v
    x=(1-u*t)/(1-w*t)
    y=(1-v*t)/(1-d*t)
    X=(d-v)*(1-w*t)/l
    Y=(d-v)*(1-u*t)/l
    assert X==(y-1)/(x*y-1) and Y==x*X
    check(boundary(X,Y)+[(-1,X),(1,Y),(-1,x),(-1,y),(1,x*y)])
def ramified(u,v):
    x=1-u*t
    y=1-v*t
    X=v/(u+v-u*v*t)
    Y=x*X
    assert X==(y-1)/(x*y-1)
    check(boundary(X,Y)+[(-1,X),(1,Y),(-1,x),(-1,y),(1,x*y)])

if __name__=='__main__':
    equal(a,b,c)
    equal(a,a,c)
    equal(a,c*c/a,c)
    equal(a,a,-a)
    ramified(a,b)
    ramified(a,a)
    ramified(a,-a)
    W,f=residual(a,b)
    residual(K(2),K(3)/2)  # q = 1, repeated point over 1
    for r,s in [(2,-1),(2,3),(-1,2),(3,2),(2,4),(3,-3)]:
        residual(K(r),K(s))
    for corrupt in [W+[(1,f)],[(1,f),(-1,1/f)]]:
        try:check(corrupt)
        except AssertionError:pass
        else:raise AssertionError('sign mutation accepted')
    print('Equal, ramified, distinct endpoint and divisor formulas passed, two sign controls rejected')
