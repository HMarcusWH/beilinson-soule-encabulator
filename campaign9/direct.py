"""Check all explicit witnesses directly, independently of the rank calculation."""
from spaces import Curve,decode,here
from examples import check,sign
from collections import defaultdict
from functools import lru_cache
from itertools import permutations
import json,gzip,os
from multiprocessing import get_context

@lru_cache(8192)
def reorder(w):
    return [(v,sign(v)) for v in permutations(w)]

def accelerator(e,coords,g):
    prime,D,H=Curve(decode(e['points']+e['aux']),e['g']).sample
    def key(w):
        if len(w)==3:
            a,b,c=w
            return D[0][a]*D[b][c]*H[0][b]*H[a][c]%prime
        a,b,c,d,h=w
        return (D[a][b]*D[c][d]*H[a][c]*H[b][d]%prime,
                D[b][c]*D[d][h]*H[b][d]*H[c][h]%prime)
    def vanishes(C):
        rows=[w for w in C if len(w)!=3 or 0 not in w]
        lookup=defaultdict(list)
        for w in rows:
            lookup[key(w)].append(w)
        sums=dict.fromkeys(rows,0)
        ref={w:coords(w) for w in rows}
        for t in rows:
            for v,s in reorder(t):
                matches=lookup.get(key(v))
                if not matches:
                    continue
                right=coords(v)
                for w in matches:
                    if all(not (a*k-b*h)%g for (a,b),(h,k) in zip(ref[w],right)):
                        sums[w]+=s*C[t]
        return not any(sums.values())
    return vanishes

def verify(e):
    check(e,accelerator)
    return 1

if __name__=='__main__':
    data=json.load(gzip.open(here/'witnesses.json.gz'))
    assert len(data)==7599 and all(e in data for e in json.loads((here/'examples.json').read_text()))
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for i,k in enumerate(pool.imap_unordered(verify,data,chunksize=20),1):
            if i%500==0:
                print(i,'checked',flush=True)
    assert i==len(data)
    print(i,'original-chain checks passed')
