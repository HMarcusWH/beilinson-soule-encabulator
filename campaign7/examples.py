"""Small independent check of both displayed examples. SymPy only."""
from collections import Counter
from itertools import permutations
from sympy import QQ
from sympy.polys.rings import ring

if not __debug__:
    raise RuntimeError('Assertions required')
R,x,y=ring("x,y",QQ)
one=R.one
zero=R.zero

def add(out,w,a):
    if len(set(w))==len(w):
        s=(-1)**sum(v>u for i,v in enumerate(w) for u in w[i+1:])
        out[tuple(sorted(w))]+=s*a

def read(spec):
    result=Counter()
    for part in spec.split():
        result[tuple(map(int,part[1:]))]=1 if part[0]=='+' else -1
    return result

def d(chain):
    out=Counter()
    for w,a in chain.items():
        for i in range(len(w)):
            add(out,w[:i]+w[i+1:],(-1)**i*a)
    return out

def cone(i,A):
    out=Counter()
    for w,a in A.items():
        add(out,(i,)+w,a)
    return out

def scale(k,A):
    return Counter({w:k*a for w,a in A.items()})

def diff(A,*others):
    out=A.copy()
    for B in others:
        out.subtract(B)
    return Counter({w:v for w,v in out.items() if v})

def check(g,z,t,u):
    points=[(one,zero),(zero,one),(one,one),(-one,one),(x,one),(one,x),
            (y,one),(one,y),z,z[::-1]]
    def det(i,j):
        a,b=points[i]
        h,k=points[j]
        return a*k-b*h
    assert all(det(i,j).rem(g) for i in range(10) for j in range(i))
    def coordinates(w):
        i,j,k=w[:3]
        return [(det(i,k)*det(j,l),det(j,k)*det(i,l)) for l in w[3:]]
    def vanishes(chain,affine=False):
        items=[(w,a) for w,a in chain.items() if a and not (affine and 0 in w)]
        def chart(w):
            return coordinates((0,)+w if affine else w)
        values=[]
        for w,a in items:
            for v in permutations(w):
                s=(-1)**sum(r>q for j,r in enumerate(v) for q in v[j+1:])
                values.append((chart(v),a*s))
        for w,_ in items:
            left=chart(w)
            if sum(v for right,v in values if all(not (a*k-b*h).rem(g)
                     for (a,b),(h,k) in zip(left,right))):
                return False
        return True
    c=diff(scale(2,t),cone(0,d(t)),cone(1,d(t)))
    bar=(1,0,2,3,5,4,7,6,9,8)
    inverted=Counter()
    for w,a in c.items():
        add(inverted,tuple(bar[i] for i in w),a)
    assert not diff(d(c)) and not diff(c,scale(-1,inverted)) and vanishes(c,True)
    target=cone(0,cone(1,c))
    w=diff(target,scale(2,d(u)))
    assert not vanishes(target) and vanishes(w)
    assert not diff(d(w),diff(cone(1,c),cone(0,c)))
    print('Verified triangle hypotheses, nonzero projection and correction on',g)

if __name__=='__main__':
    check(x**2+x*y**2-x-1,(-x,one),
          read('+247 -256 -268 +279 -346 +357 -369 +378 +467 +567 -678 -679'),
          scale(2,read('-012479 +013469 -014679')))
    check(2*x**2+x*y**2+x*y-y**2+y,(-x,y),
          read('+234 -235 +236 -237 +249 -258 +268 -279 +489 +589 -689 -789'),
          scale(-2,read('+012349 +012368 +014689')))
