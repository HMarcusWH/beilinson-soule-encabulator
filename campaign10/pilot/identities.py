"""Generic rational-function checks for the two identities in the plan."""
from sympy.polys.fields import field
from sympy import QQ
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
K,a,b,c,h=field("a,b,c,h",QQ)
def symbol(f):
    assert f and f!=1
    orbit=[(f,1),(1/f,-1),(1-f,-1),(1/(1-f),1),(f/(f-1),-1),((f-1)/f,1)]
    k=min(str(x) for x,s in orbit)
    signs={s for x,s in orbit if str(x)==k}
    return k,signs.pop() if len(signs)==1 else 0
def check(expr):
    out=Counter()
    for m,f in expr:
        k,s=symbol(f)
        out[k]+=m*s
    assert not any(out.values())
def scale(k,W):return [(k*m,f) for m,f in W]
def boundary(x,y):
    # Compute by deleting each letter in order.
    P=[(K.one,K.zero),(K.zero,K.one),(K.one,K.one),(x,K.one),(y,K.one)]
    d=[[i*t-j*s for s,t in P] for i,j in P]
    terms=[]
    for i in range(5):
        j,k,l,m=[t for t in range(5) if t!=i]
        terms.append(((-1)**i,d[j][l]*d[k][m]/(d[j][m]*d[k][l])))
    return terms
def tail(x,y):
    u=y/x
    v=(1-y)/(1-x)
    return [(1,u),(-1,v),(1,v/u)]
def patch(x,y,z):
    result=[]
    for s,f in [(1,lambda t:t),(-1,lambda t:1-t),(1,lambda t:(1-t)/t)]:
        result+=scale(s,boundary(f(y)/f(x),f(z)/f(x)))
    return result
C=a+b-1
check(boundary(1-a,b)+[(1,a),(1,b),(-1,C/b),(-1,C/a),(1,C/(a*b))])
check(boundary(a,b)+[(-1,a),(1,b)]+scale(-1,tail(a,b)))
check(tail(a,b)+tail(1-a,1-b))
check(tail(a,b)+tail(1/a,1/b))
triangle=tail(a,b)+tail(b,c)+tail(c,a)
check(triangle+scale(-1,patch(a,b,c)))
check(triangle+patch(a,h,b)+patch(b,h,c)+patch(c,h,a))
try:check(triangle+patch(a,h,b)+patch(b,h,c)+scale(-1,patch(c,h,a)))
except AssertionError:pass
else:raise AssertionError("corrupted identity passed")
print("Five-term, two symmetries, triangle, nine-term subdivision and negative control passed")
