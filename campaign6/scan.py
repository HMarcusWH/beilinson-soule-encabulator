"""Enumerate the possible extra signed affine matches at a prime divisor."""
from collections import defaultdict
from itertools import combinations
from functools import lru_cache

from sympy import QQ
from sympy.polys.rings import ring

from model import affine, affine_slots, components, perm, quotient, words


class Atlas:
    def __init__(self,r):
        self.r=r
        self.R,*self.v=ring("x,y,z" if r==3 else "x,y", QQ)
        one=self.R.one
        self.points=[(one,self.R.zero),(self.R.zero,one),(one,one),(-one,one)]
        for t in self.v:
            self.points.extend(((t,one),(one,t)))
        self.n=len(self.points)
        self.inv=(1,0,2,3)+tuple(i^1 for i in range(4,self.n))
        self.slots=[w for i,w in affine_slots(self.n)]
        self.T,self.C,self.Z=components(self.inv)
        self.quints=[w for w in words(self.n,5) if w[:2]==(0,1)]
        self.z=self.Z[[i for i,w in enumerate(words(self.n,5)) if w[:2]==(0,1)],:]

    @lru_cache(None)
    def det(self,i,j):
        a,b=self.points[i]
        c,d=self.points[j]
        return a*d-b*c

    @lru_cache(None)
    def cr(self,i,j,k,l):
        return self.det(i,k)*self.det(j,l),self.det(i,l)*self.det(j,k)

    @staticmethod
    def diff(u,v):
        a,b=u
        c,d=v
        return a*d-b*c

    def factors(self,p):
        c,fac=p.factor_list()
        t=self.R(c)
        for q,m in fac:
            t*=q**m
        assert t==p
        return {q.monic() for q,m in fac}

    def strata(self):
        invalid=set()
        for i,j in combinations(range(self.n),2):
            invalid.update(self.factors(self.det(i,j)))
        fibers=defaultdict(set)
        base=set()
        for j,t in enumerate(self.slots):
            for i,w in enumerate(self.slots[:j+1]):
                u=self.cr(0,*w)
                for p,s in perm(3):
                    if i==j and p==(0,1,2):
                        continue
                    v=self.cr(0,*(t[r] for r in p))
                    f=self.diff(u,v)
                    if not f:
                        base.add((i,j,s))
                    elif self.r==2 or min(f.degree(v) for v in self.v)>=2:
                        for q in self.factors(f)-invalid:
                            if self.r==2 or min(q.degree(v) for v in self.v)>=2:
                                fibers[q].add((i,j,s))
        return base,fibers

    def system(self,edges):
        return affine(self.n,edges)*self.C

    def compare(self,q,first,second):
        for h in range(3,len(first)):
            f=self.diff(self.cr(*first[:3],first[h]), self.cr(*second[:3],second[h]))
            if f and (q is None or f.rem(q)):
                return False
        return True

    def five(self,q,indices):
        # Only the indicated nonzero columns of the projected target matter.
        edges=set()
        for j,k in enumerate(indices):
            t=self.quints[k]
            for i,m in enumerate(indices[:j+1]):
                w=self.quints[m]
                for p,s in perm(5):
                    if i==j and s==1:
                        continue
                    if self.compare(q,w,tuple(t[r] for r in p)):
                        edges.add((i,j,s))
                        break
        return quotient(len(indices),edges)
