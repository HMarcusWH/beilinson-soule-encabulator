"""A two-relation test on a genus-one curve over Q."""
from functools import lru_cache
import sys
import json
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from scan import Atlas
from engine import Engine
from model import affine, affine_slots, boundary, components, perm, quotient, words


class Curve(Atlas):
    def __init__(self):
        super().__init__(2)
        x,y=self.v
        self.points.extend([(x*y,self.R.one),(self.R.one,x*y)])
        self.n=10
        self.inv=(1,0,2,3,5,4,7,6,9,8)
        self.T,self.C,self.Z=components(self.inv)
        self.p=x*x*y-x*y*y-x*y+1
        self.sample=[(1,0),(0,1),(1,1),(-1,1),(2,1),(1,2),(75,1),
                     (1,75),(150,1),(1,150)]
        assert (2*2*75-2*75*75-2*75+1)%1009==0
        assert all(self.d(i,j) for i in range(10) for j in range(i))

    @lru_cache(None)
    def d(self,i,j):
        a,b=self.sample[i]
        c,g=self.sample[j]
        return (a*g-b*c)%1009

    @lru_cache(None)
    def key(self,a,b,c,d):
        return self.d(a,c)*self.d(b,d)*pow(self.d(a,d)*self.d(b,c),-1,1009)%1009

    def project(self,k):
        # The sample is solely a filter. All positive matches are proved over Q(E).
        W=words(10,5) if k==5 else [(0,)+w for j,w in affine_slots(10)]
        lookup={}
        edges=set()
        for i,w in enumerate(W):
            for p,s in perm(k):
                t=tuple(w[j] for j in p) if k==5 else (0,)+tuple(w[j+1] for j in p)
                key=tuple(self.key(*t[:3],u) for u in t[3:])
                if p==tuple(range(k)):
                    for j,v,r in lookup.get(key,[]):
                        if self.compare(self.p,t,v):
                            edges.add((i,j,s*r))
                elif s<0 and self.compare(self.p,w,t):
                    edges.add((i,i,-1))
                lookup.setdefault(key,[]).append((i,t,s))
        return affine(10,edges) if k==3 else quotient(len(W),edges)


def sparse(k,v):
    return {''.join(map(str,w)):str(a) for w,a in zip(words(10,k),v) if a}


def main():
    generate=sys.argv[1:]==['--generate']
    file=here/'elliptic.json'
    saved={} if generate else json.loads(file.read_text())
    e=Engine(saved.get('native'))
    a=Curve()
    A=a.project(3)*a.C
    V=e.kernel(A)
    P=a.project(5)
    D=P*boundary(10,6)
    Z=2*P*a.Z*V
    counts=[A.rank(),V.cols,Z.rank(),D.to_DM().rank(),D.row_join(Z).to_DM().rank()]
    print('elliptic',counts,flush=True)
    records=[]
    for j in Z.rref()[1]:
        c=a.C*V[:,j]
        z=2*a.Z*V[:,j]
        u,l=e.solve(D,P*z)
        assert l is None
        w=z-boundary(10,6)*u
        assert (P*w).is_zero_matrix and boundary(10,5)*w==boundary(10,5)*z
        records.append(dict(c=sparse(3,c),z=sparse(5,z),w=sparse(5,w),u=sparse(6,u)))
    assert e.used==set(e.records)
    out=dict(counts=counts,witnesses=records,native=e.records)
    if generate:
        file.write_text(json.dumps(out,sort_keys=True,indent=1)+'\n')
    else:
        assert out==saved
    print(len(records),'projected basis representatives,',len(e.records),'verified distinct systems')


if __name__=='__main__':
    main()
