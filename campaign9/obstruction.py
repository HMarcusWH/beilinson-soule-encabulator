"""Exact original-support rank and dual checks for three enlarged fillings."""
from spaces import *
from examples import read

def ranks(e):
    field=Curve(decode(e['points']),e['g'])
    five=list(combinations(range(12),5))
    six=list(combinations(range(12),6))
    Q,n=field.quotient(five)
    D=M(n,len(six))
    for j,w in enumerate(six):
        for i in range(6):
            a,s=Q[w[:i]+w[i+1:]]
            D[a,j]+=(-1)**i*s
    z=M(n,1)
    for t,b in read(e['t'],3,2,12).items():
        a,s=Q[(0,1)+t]
        z[a,0]+=s*b
    H=K.kernel(D.transpose())
    assert (D.transpose()*H).is_zero() and not (z.transpose()*H).is_zero()
    d=D.rank()
    assert images.glue(D,z).rank()==d+1
    print(e['chart'],e['curve'],n,d,d+1,flush=True)

if __name__=='__main__':
    for e in json.loads((here/'examples.json').read_text()):
        ranks(e)
