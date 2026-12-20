"""Finite presentation of the triangle conditions over Q."""
from functools import lru_cache
from itertools import combinations, permutations
from sympy import Matrix, zeros

if not __debug__:
    raise RuntimeError('Assertions are required for certificate checks')


@lru_cache(None)
def words(n,k):
    return tuple(combinations(range(n),k))


def sign(w):
    return (-1)**sum(a>b for i,a in enumerate(w) for b in w[i+1:])


@lru_cache(None)
def perm(k):
    return tuple((p,sign(p)) for p in permutations(range(k)))


@lru_cache(None)
def boundary(n,k):
    ids={w:i for i,w in enumerate(words(n,k-1))}
    col=words(n,k)
    M=zeros(len(ids),len(col))
    for j,w in enumerate(col):
        for i in range(k):
            M[ids[w[:i]+w[i+1:]],j]=(-1)**i
    return M


@lru_cache(None)
def h(n,k,p):
    ids={w:i for i,w in enumerate(words(n,k+1))}
    M=zeros(len(ids),len(words(n,k)))
    for j,w in enumerate(words(n,k)):
        if p not in w:
            M[ids[tuple(sorted((p,)+w))],j]=sign((p,)+w)
    return M


@lru_cache(None)
def inversion(inv,k):
    ws=words(len(inv),k)
    ids={w:i for i,w in enumerate(ws)}
    M=zeros(len(ws))
    for j,w in enumerate(ws):
        t=tuple(inv[i] for i in w)
        M[ids[tuple(sorted(t))],j]=sign(t)
    return M


@lru_cache(None)
def components(inv):
    """Labels 0,1 denote infinity, zero. T has one column per anti-orbit.
    C is twice the canonical closed extension. Z is half its double cone."""
    n=len(inv)
    assert inv[:2]==(1,0) and all(inv[j]==i for i,j in enumerate(inv))
    ws=words(n,3)
    ids={w:i for i,w in enumerate(ws)}
    cols=[]
    for j,w in enumerate(ws):
        if w[0]<2:
            continue
        v=tuple(inv[i] for i in w)
        k=ids[tuple(sorted(v))]
        if j<k or (j==k and sign(v)==-1):
            t=zeros(len(ws),1)
            t[j]=1
            if j<k:
                t[k]=-sign(v)
            cols.append(t)
    T=Matrix.hstack(*cols)
    C=2*T-(h(n,2,0)+h(n,2,1))*boundary(n,3)*T
    Z=h(n,4,0)*h(n,3,1)*T
    assert (boundary(n,3)*C).is_zero_matrix
    assert inversion(inv,3)*C==-C
    assert 2*boundary(n,5)*Z==(h(n,3,1)-h(n,3,0))*C
    return T,C,Z


def quotient(size,edges):
    """Edges (i,j,s) impose [i]=s[j]. An inconsistent sign kills a component."""
    adj=[[] for _ in range(size)]
    for i,j,s in edges:
        adj[i].append((j,s))
        adj[j].append((i,s))
    rows=[]
    used=set()
    for i in range(size):
        if i in used:
            continue
        row=[0]*size
        row[i]=1
        stack=[i]
        odd=False
        while stack:
            a=stack.pop()
            used.add(a)
            for b,s in adj[a]:
                if row[b]:
                    odd |= row[b]!=s*row[a]
                else:
                    row[b]=s*row[a]
                    stack.append(b)
        if not odd:
            rows.append(row)
    return Matrix(rows) if rows else zeros(0,size)


def affine_slots(n):
    return tuple((i,w) for i,w in enumerate(words(n,3)) if w[0]!=0)


def affine(n,edges):
    slots=affine_slots(n)
    out=zeros(len(slots),len(words(n,3)))
    for j,(i,w) in enumerate(slots):
        out[j,i]=1
    return quotient(len(slots),edges)*out
