"""Enumerate every rational one-point extension that can fill the seven-point example."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import gcd,isqrt
from pathlib import Path
import json

from sympy import Matrix

from configurations import boundary, build, cases, parity, words
from verify import decode

here=Path(__file__).resolve().parent


def norm(*v):
    d=gcd(*v)
    if next(t for t in reversed(v) if t)<0:
        d=-d
    return tuple(t//d for t in v)


def chart(u,v,w):
    # Rows vanish at v and u respectively and agree at w.
    a,b=u
    c,d=v
    e,f=w
    r,s=e*b-f*a,e*d-f*c
    return norm(r*d,-r*c,s*b,-s*a)


def inverse(g):
    a,b,c,d=g
    return d,-b,-c,a


def compose(g,h):
    a,b,c,d=g
    j,k,r,s=h
    return norm(a*j+b*r,a*k+b*s,c*j+d*r,c*k+d*s)


def apply(g,p):
    a,b,c,d=g
    u,v=p
    return norm(a*u+b*v,c*u+d*v)


def fixed(g):
    a,b,c,d=g
    if c:
        D=(d-a)**2+4*b*c
        if D>=0 and isqrt(D)**2==D:
            return {norm(a-d+s*isqrt(D),2*c) for s in (-1,1)}
        return set()
    # Infinity is already present.
    return {norm(b,d-a)} if d!=a else set()


def relations(S):
    triples=[chart(*s) for s in combinations(S,3)]
    frames=[inverse(chart(*s)) for s in permutations(S,3)]
    maps={compose(h,g) for h in frames for g in triples}
    maps.remove((1,0,0,1))
    candidates=defaultdict(set)
    base=set(S)
    for g in maps:
        images={apply(g,s) for s in S}
        k=len(images & base)
        assert k>=3
        pre={apply(inverse(g),s) for s in S}
        new=(images & pre) if k==3 else (images | pre | fixed(g))
        for t in new-base:
            candidates[t].add(g)
    return len(maps), candidates


def additions(S,t,maps,ids):
    lookup={p:i for i,p in enumerate(S+[t])}
    result=set()
    for g in maps:
        image={i:lookup[apply(g,s)] for s,i in lookup.items() if apply(g,s) in lookup}
        for v in combinations(sorted(image),5):
            w=tuple(image[i] for i in v)
            if 7 not in v and 7 not in w:
                continue
            i,j=ids[v],ids[tuple(sorted(w))]
            sign=parity(w)
            if i!=j or sign==-1:
                result.add((min(i,j),max(i,j),sign))
    return result


def main():
    data=json.loads((here/'certificates.json').read_text())
    target,= [c for c in data['rational']['checks'] if 'dual' in c]
    b=decode(8,4,target['boundary'])
    pts=next(cases())[1]
    S=[(1,0) if v is None else (v,1) for v in pts]
    count,candidates=relations(S)
    ids={w:i for i,w in enumerate(words(8,5))}
    D=boundary(8,5)
    # The verified one-dimensional old correction space embeds by zero.
    old=decode(8,4,data['rational']['checks'][0]['boundary'])
    assert old.row_join(b).rank()==2
    successes=[]
    nonempty=0
    for t,gs in sorted(candidates.items()):
        rel=additions(S,t,gs,ids)
        if not rel:
            continue
        nonempty+=1
        H=Matrix.hstack(old,*(D[:,i]-s*D[:,j] for i,j,s in sorted(rel)))
        if H.rank()==H.row_join(b).rank():
            successes.append(Fraction(*t))
    assert sorted(successes)==[-14,-4,-3,-1,2,4,7]
    # Rebuild the entire quotient independently of the extension algorithm.
    for v in [int(t) for t in successes]+[5,6,11]:
        B=build(pts+[v],None)[-1]
        assert (B.rank()==B.row_join(b).rank()) == (v in successes)
    result=dict(nonidentity_maps=count,candidates=len(candidates),
                with_nonzero_generators=nonempty,
                successful_rational_points=[str(x) for x in sorted(successes)])
    print(result)
    (here/'extensions.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
