"""Restrict the affine calculation to columns not eliminated by an isolated row."""
import gzip
from atlas import *

def parse(t):
    return fl.fmpq_mpoly(t,R)

def init():
    global base,edges,groups,template,degree,order
    generic,E,groups=json.loads(gzip.decompress((here/'atlas.json.gz').read_bytes()))
    def convert(L):
        return [(tuple(a),tuple(b),s) for a,b,s in L]
    base={int(i):convert(v) for i,v in generic.items()}
    edges={k:convert(v) for k,v in E.items()}
    template={k:parse(k) for k in edges}
    degree={k:p.degrees()[:len(support(p))] for k,p in template.items()}
    order={k:i for i,(_,group) in enumerate(groups) for k in group}
    assert sorted(order)==sorted(template)

def expand(k,S):
    if S==tuple(range(len(S))):
        return template[k]
    return transformed(template[k],S,(0,)*len(S))

def relabel(L,S):
    perm=(0,1,2,3)+tuple(4+2*i+b for i in S for b in (0,1))
    return [(tuple(perm[j] for j in w),tuple(perm[j] for j in t),s) for w,t,s in L]

def links(key):
    k,S=key
    return relabel(edges[k],S)

@lru_cache(None)
def generic(r):
    return [e for n,L in base.items() for S in combinations(range(r),n) for e in relabel(L,S)]

def involution(w):
    return tuple(i^1 if i>=4 else i for i in w)

def representative(w):
    return min(w,tuple(sorted(involution(w))))

@lru_cache(None)
def column(w):
    t=involution(w)
    return [(w,1)] if tuple(sorted(t))==w else [(w,1),(tuple(sorted(t)),-sign(t))]

def columns(r,extra):
    touched={w for e in generic(r)+extra for w in e[:2]}
    candidates={representative(w) for w in touched if w[0]>1}
    return sorted(w for w in candidates if not (w[0]==3 and w[1]^1==w[2])
                  and all(t in touched for t,s in column(w)))

@lru_cache(None)
def raw(w):
    out=[]
    for t,s in column(w):
        out.append((t,2*s))
        for i in range(3):
            out.append(((1,)+t[:i]+t[i+1:],(-1)**(i+1)*s))
    return out

def matrix(r,extra,cols):
    adj=defaultdict(list)
    for i,j,s in generic(r)+extra:
        adj[i].append((j,s))
        adj[j].append((i,s))
    tag={}
    out=[]
    for i,w in enumerate(cols):
        for v,h in raw(w):
            if v not in tag:
                signs={v:1}
                todo=[v]
                odd=False
                while todo:
                    t=todo.pop()
                    for u,s in adj[t]:
                        value=signs[t]*s
                        if u in signs:
                            odd|=signs[u]!=value
                        else:
                            signs[u]=value
                            todo.append(u)
                j=len(out)
                out.append([0]*len(cols))
                tag.update({t:(j,0 if odd else s) for t,s in signs.items()})
            j,s=tag[v]
            out[j][i]+=s*h
    return fl.fmpz_mat([v for v in out if any(v)]) if any(any(v) for v in out) else fl.fmpz_mat(0,len(cols))

def kernel(A):
    V,n=A.nullspace()
    assert n==A.ncols()-A.rank()
    return fl.fmpz_mat([row[:n] for row in V.tolist()]) if n else fl.fmpz_mat(A.ncols(),0)

def system(r,keys):
    extra=[e for key in keys for e in links(key)]
    cols=columns(r,extra)
    return cols,matrix(r,extra,cols)

def levels():
    out=[]
    for k,_ in groups:
        r=len(degree[k])
        cols,M=system(r,[(k,tuple(range(r)))])
        out.append(len(cols)-M.rank())
    return out

if __name__=='__main__':
    init()
    for r in range(1,9):
        cols,M=system(r,[])
        print('base',r,len(cols),M.rank())
    print([(i,groups[i][0],h) for i,h in enumerate(levels()) if h])
