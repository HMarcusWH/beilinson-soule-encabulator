"""Polynomial checks for the cubic part of the pruning argument."""
from sympy import symbols, expand, cancel, groebner, sqrt, QQ, Poly

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

t,a,b,e,r,s,j,p,q=symbols('t a b e r s j p q')
f=t**3-a*t**2+b*t+e
num,den=t*(j-t),1-t*t
assert cancel(((a-e)*num-(t-e)*den).subs(j,(1+b)/(a-e))-f)==0
assert expand((e*den-(t-r)*num).subs(j,s)-f.subs({a:e+r+s,b:r*s}))==0
assert cancel(t**3*f.subs(t,1/t)/e-f.subs({a:-b/e,b:-a/e,e:1/e}, simultaneous=True))==0

# Check the consequences of the two orderings in II x II'.
for direct in [True,False]:
    eqs=[a-e-r-s,b-r*s,p+q+b+1,p*q+a*e]
    if direct:
        eqs += [r*p-e,(r+e)*(p+1)-e]
        conclusions=[p*p+p+1,r*r-1,f.subs(t,r)]
    else:
        eqs += [r*(p+1)-e,(r+e)*p-e]
        conclusions=[p*p+p-1,b-1+(p+1)*e**2]
    # Invert e to retain only nonzero constant terms.
    ideal=groebner(eqs+[t*e-1],t,q,s,a,b,r,e,p,order='grevlex',domain=QQ)
    for h in conclusions:
        assert ideal.reduce(h)[1]==0

# In I x II', e must be the first entry of the reciprocal pair.
ideal=groebner([p+q+b+1,p*q+a*e,p-1,a*(p+1)-e],q,p,a,b,e,domain=QQ)
assert all(ideal.reduce(h)[1]==0 for h in [2*a-e,2*b-e**2+4])

# For e transcendental check the exclusions on the required double.
field=QQ.algebraic_field(sqrt(5))
def nonzero(h):
    return not Poly(cancel(h).as_numer_denom()[0],e,domain=field).is_zero

families=[(e,e/2,2/e-e,e**2/2-2)]
for root in [(-1+sqrt(5))/2,(-1-sqrt(5))/2]:
    x=e/(root+1)
    y=x+e
    z=1-(root+1)*e**2
    families.append((x,y,z/x,z))
for i,(x,y,k,B) in enumerate(families):
    assert all(nonzero(k-h) for h in [0,1,-1,e,-e,x,y,1/x,1/y])
    assert nonzero(B+QQ(1,2))
    assert all(nonzero(B-J) for *_,J in families[:i])
    if i:
        assert nonzero(x-e) and nonzero(y-e)
    else:
        assert nonzero((x-y)**2-e**2)
print("Cubic identities, reciprocal matches and coefficient exclusions passed")
