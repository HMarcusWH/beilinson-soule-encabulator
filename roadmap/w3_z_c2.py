#!/usr/bin/env python3
"""Constructive (L) for Z x C2, with the conventions of W3.md sections 7.1 and 7.3.

Python 3.10+ and the standard library suffice for the reduction and its tests
without --repo or --engine.
A label is (integer, bit). Points are sorted pairs of labels, with repetition.
An edge is an ordered pair (X,Y) of distinct points of the same sum.
reduce_closed({edge: rational, ...}) returns {q: rational, ...} in W3 order
q = (p_infinity, p_0, p_1, q_5). expand(witness) reconstructs the input.

From the repository root, check the leading pivots against w3ring.py and
reduce a basis obtained independently by eliminating the boundary matrix.

  .venv/bin/python -B roadmap/w3_z_c2.py check 60 --repo .
  .venv/bin/python -B roadmap/w3_z_c2.py window 6 --repo .

To construct and verify a witness for an example cycle, run

  python3 -B roadmap/w3_z_c2.py sample > cycle.json
  python3 -B roadmap/w3_z_c2.py reduce cycle.json > witness.json
  python3 -B roadmap/w3_z_c2.py verify cycle.json witness.json

The window argument denotes the integer interval [0,width]. With a full
Riemann-Encabulator-2 install, compute and independently replay a gap
certificate. The optional --save keeps matrices, certificate and labels.

  .venv/bin/python -B roadmap/w3_z_c2.py window 10 --repo . --engine ../Riemann-Encabulator-2 --save /tmp/w3-z-c2
"""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from heapq import heappop, heappush
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def need(test, reason):
    if not test:
        raise ValueError(reason)


def axpy(dst, src, c=1):
    for k, v in src.items():
        w = dst.get(k, 0) + c*v
        if w:
            dst[k] = w
        else:
            dst.pop(k, None)


def add(a, b):
    return a[0]+b[0], a[1]^b[1]


def sub(a, b):
    return a[0]-b[0], a[1]^b[1]


def pt(a, b):
    return (a, b) if a <= b else (b, a)


def valid(q):
    g, u, v, w = q
    return (len({g, u, v}) == 3 and w != g
            and add(v, w) not in (add(g, g), add(g, u)))


def points(q):
    g, u, v, w = q
    return (*q, sub(add(v, w), g), sub(add(u, g), v),
            sub(add(u, u), v), sub(add(u, w), g))


def eps(q):
    """Expand a valid E directly from the eleven directed terms of Lemma C."""
    need(valid(q), ('invalid E', q))
    g,u,v,w,t,d,r,z = points(q)
    out = {}
    for c, a,b, i,j in (
        ( 1, u,z, t,r), ( 1, g,z, u,w), (-1, d,z, w,r),
        (-1, g,z, d,t), (-1, d,t, g,z), ( 1, g,u, v,d),
        ( 1, u,d, g,r), ( 1, u,t, v,z), (-1, u,u, v,r),
        ( 1, d,t, u,w), (-1, g,t, v,w)):
        x, y = pt(a,b), pt(i,j)
        if x != y:
            axpy(out, {(x,y): c})
    return out


def expand(witness):
    out = {}
    for q, c in witness.items():
        axpy(out, eps(q), c)
    return out


def check_edge(e):
    need(len(e) == 2 and all(len(X) == 2 for X in e), 'edge shape')
    need(all(type(i) is int and type(b) is int and b in (0,1)
             for X in e for i,b in X), 'invalid label')
    x,y = e
    need(x != y and x == pt(*x) and y == pt(*y) and add(*x) == add(*y),
         ('invalid edge', x, y))


def boundary(f):
    out = {}
    for (x,y), c in f.items():
        check_edge((x,y))
        for z, s in ((y, c), (x, -c)):
            for u, v in product(z, x):
                axpy(out, {(u, v): s})
    return out


def key(e):
    """Descending order. At (0,2) all A precede both B."""
    X, Y = e
    x, y = X[1][0]-X[0][0], Y[1][0]-Y[0][0]
    n = max(x,y)
    l = min(X[0][0], Y[0][0])
    h = X[0][1]^X[1][1]
    return n, x, y, l, int((x,y) == (0,2) and h == 0), X[0][1], Y[0][1], h


def qrel(t, u,v,w, U,V,W, g=0):
    """Translate a normalized tuple by (t,g)."""
    return ((t,g), (t+u,g^U), (t+v,g^V), (t+w,g^W))


def small(j,k):
    s = 1 if j == k else -1
    return qrel(1, s,s,-s, j,1^j,j)


def unit():
    return {tuple(zip(t, map(int,b))): 1 for t,b in (
        ((2,1,2,1),'0111'), ((2,1,2,1),'0010'),
        ((1,0,0,2),'0010'), ((1,0,0,2),'0101'))}


def formula(n,x,y,a,b,h):
    """One leading pivot on [0,n]. Return None at dependent coordinates."""
    if n == 0:
        return None
    if n == 1:
        return unit() if (a,b,h) == (1,0,1) else None
    if x == n:
        if y == n:                                  # D
            return {qrel(n,1-n,1-n,-1,0,1,h): 1} if a else None
        g = a^h
        if y >= 2:                                  # J
            s, j = y-1, (n-y)//2
            return {qrel(n,-s-j,-s,-j-1,h,b^g,0,g): 1}
        if b and (y or not h):                      # H
            m = n//2
            W = b^g
            return {qrel(n,-m,0,m-n,h^W,1,W,g): 1}
        return None
    if n == 2:                                      # R, then B1-B0
        if not h:
            return {small(b,0): 1} if a else None
        return {small(0,1): 1, small(0,0): -1} if b else None
    if x < n-2:
        k = (n-x-2)//2
        if x == 0 and not h:                        # G
            return {qrel(n-1,-k,1,-k,a,b,1^b): 1}
        W = h^b                                     # F
        return {qrel(n-k,-x-k-1,-x-k,k,a^W,b,W): 1}
    if a:                                           # V
        g = b^h
        return {qrel(n,1-n,2-n,0,a^g,h,1,g): 1}
    if b:                                           # W
        g = a^h
        W = b^g
        return {qrel(n-1,0,1,1-n,1,h^W,W,g): 1}
    return None


def move(p, l, reflect=False):
    return tuple((l+1-i if reflect else l+i, b) for i,b in p)


@lru_cache(maxsize=16384)
def pivot(n,x,y,a,b,h,reflect):
    w = formula(n,x,y,a,b,h)
    if w is None:
        return None
    if reflect:
        w = {move(q,0,True): c for q,c in w.items()}
    f = expand(w)
    lead = max(f,key=key)
    need(key(lead) == (n,x,y,0,int((x,y)==(0,2) and not h),a,b,h), 'bad pivot')
    need(not boundary(f), 'invalid pivot boundary')
    for q in w:
        need(all((-1 if reflect else 0) <= t <= (1 if reflect else max(n,2))
                 for t,_ in points(q)), ('support',q))
    return w, f, f[lead]


def get_pivot(e, lo):
    n,x,y,l,_,a,b,h = key(e)
    entry = pivot(n,x,y,a,b,h,n == 1 and l > lo)
    if entry is None:
        return None
    w, f, lead = entry
    return ({move(q,l): v for q,v in w.items()},
            {(move(X,l),move(Y,l)): v for (X,Y),v in f.items()}, lead)


def reduce_closed(f, interval=None):
    """Return a checked finite witness. Optionally require support in [lo,hi], hi-lo >= 2."""
    src = {}
    for e,value in f.items():
        check_edge(e)
        need(type(value) in (str,int,Q),'use rational strings, integers or Fractions')
        v = Q(value)
        if v:
            src[e] = v
    if not src:
        return {}
    need(not boundary(src), 'input is not closed')
    start = min(key(e)[3] for e in src)
    end = max(key(e)[3]+key(e)[0] for e in src)
    lo,hi = interval if interval is not None else (start,max(end,start+2))
    need(type(lo) is int and type(hi) is int and
         lo <= start and hi >= end and hi-lo >= 2,'bad support interval')
    left, ans, heap = {}, {}, []

    def update(col, scale):
        for e,v in col.items():
            if e not in left:
                heappush(heap,(tuple(-i for i in key(e)), e))
            axpy(left, {e:v}, scale)

    update(src, 1)
    while left:
        _, e = heappop(heap)
        if e not in left:
            continue
        entry = get_pivot(e,lo)
        need(entry is not None, ('forbidden leading edge',e))
        w, col, k = entry
        need(col.get(e) == k and max(col,key=key) == e, 'misaligned pivot')
        c = left[e]/k
        axpy(ans, w, c)
        update(col, -c)
        need(e not in left, 'leading edge did not cancel')
    need(all(lo <= t <= hi for q in ans for t,b in points(q)), 'outside support bound')
    need(expand(ans) == src, 'witness replay failure')
    if all(c.denominator == 1 for c in src.values()):
        need(all(c.denominator <= 2 for c in ans.values()), 'denominator bound')
    return ans


def all_edges(width):
    data = defaultdict(list)
    for p in combinations_with_replacement(product(range(width+1),range(2)), 2):
        data[add(*p)].append(p)
    return sorted((X,Y) for line in data.values() for X,Y in product(line,repeat=2) if X != Y)


def dimension(n):
    return (0,1,7)[n] if n <= 2 else 8*n-8-4*(n%2)


def repository(path):
    if not path:
        return None
    sys.path.insert(0,str(Path(path).resolve()/'roadmap'))
    import w3ring as lib
    return lib, lib.Group([0,2])


def audit(w, repo):
    for q in w:
        f = eps(q)
        need(not boundary(f), ('boundary of E', q))
        if repo:
            lib,G = repo
            need(lib.valid(G,*q) and f == lib.eps(G,q), ('repository mismatch',q))
            need(all(boundary({e:1}) == lib.boundary(e) for e in f),'boundary mismatch')


def local_edges(n):
    """All edges whose smallest containing integer interval is [0,n]."""
    for h in range(2):
        P = []
        for j in range(n//2+1):
            for a in range(2):
                v = ((j,a),(n-j,h^a))
                if v == pt(*v):
                    P.append(v)
        for X in P[:2]:
            for Y in P:
                if X != Y:
                    yield X,Y
                    if Y not in P[:2]:
                        yield Y,X


def check(limit,repo):
    count = 0
    for n in range(1,limit+1):
        sq = set()
        for e in local_edges(n):
            col = get_pivot(e,0)
            if col:
                w,f,k = col
                need(max(f,key=key)==e and k==f[e], 'pivot')
                sq.add(e)
                audit(w, repo)
                count += len(w)
        need(len(sq)==dimension(n), ('wrong number of pivots',n,len(sq)))
    cycle = sample()
    for j,k in product(range(2),repeat=2):
        f = eps(small(j,k))
        need(all(c%2==0 for e,c in f.items() if key(e)[0]==1),'span-one parity')
    need(expand(reduce_closed(cycle))==cycle, 'unit')
    need(expand(reduce_closed(cycle,(-1,1)))==cycle, 'reflected unit')
    need(reduce_closed({})=={},'zero')
    print(f'widths 1..{limit} passed, {count} E terms checked, repository={bool(repo)}')


def cycles(columns):
    """Column elimination on boundary alone. Emit a basis of rational dependencies."""
    seen = {}
    for j,d in enumerate(columns):
        f, v = dict(d), {j:1}
        while f:
            k = min(f)
            if k not in seen:
                seen[k] = (f,v)
                break
            u,w = seen[k]
            c = -Q(f[k],u[k])
            axpy(f,u,c)
            axpy(v,w,c)
        if not f:
            yield v


def write_matrix(path, rows, cols):
    idx = {r:i for i,r in enumerate(rows)}
    a = sorted([idx[r],j,str(c)] for j,col in enumerate(cols) for r,c in col.items() if c)
    data = dict(format='encabulator/sparse-matrix-v1',rows=len(rows),columns=len(cols),entries=a)
    path.write_text(json.dumps(data,separators=(',',':'))+'\n')


def certify(engine, folder, edges, d, qs, dim):
    folder.mkdir(exist_ok=True,parents=True)
    root = Path(engine).resolve()
    cli = root/'.mcp-local/bin/encabulator-linear'
    checker = root/'verification/check_linear.py'
    J,S,C = (folder/n for n in ('J.json','S.json','gap.json'))
    write_matrix(J,sorted(set().union(*d)),d)
    write_matrix(S,edges,[eps(q) for q in qs])
    (folder/'labels.json').write_text(json.dumps(dict(edges=edges,instances=qs))+'\n')
    p = subprocess.run([cli,'gap',J,S,'--out',C],capture_output=True,text=True)
    need(p.returncode == 0,(p.stdout,p.stderr))
    report = json.loads(p.stdout.strip().splitlines()[-1])
    need(report['checked'] and report['gap']==0 and report['rank_S']==dim==report['kernel_J'],report)
    reply = subprocess.run([sys.executable,'-IB',checker,C,J,S],capture_output=True,text=True)
    need(reply.returncode == 0,(reply.stdout,reply.stderr))
    replay = json.loads(reply.stdout.strip().splitlines()[-1])
    need(replay['checked'] and replay['replay']['gap']==0,replay)
    print('Encabulator',json.dumps(report))
    print('independent replay',reply.stdout.strip())


def window(width,repo,engine,save):
    need(width>=2,'window width must be at least 2')
    edges = all_edges(width)
    d = [boundary({e:1}) for e in edges]
    dim = sum((width-n+1)*dimension(n) for n in range(1,width+1))
    qs = set()
    count = 0
    for v in cycles(d):
        f = {edges[i]:a for i,a in v.items()}
        w = reduce_closed(f,interval=(0,width))
        need(all(0 <= t <= width for q in w for t,b in points(q)), 'window escaped')
        qs.update(w)
        count += 1
    need(count==dim,(count,dim))
    qs = sorted(qs)
    audit(qs, repo)
    print(f'[0,{width}] edges={len(edges)} kernel={dim} basis vectors reduced={count} '
          f'distinct valid E={len(qs)} repository={bool(repo)}',flush=True)
    if engine:
        with tempfile.TemporaryDirectory() as tmp:
            certify(engine,Path(save or tmp),edges,d,qs,dim)
    else:
        need(not save,'--save requires --engine')


def sample():
    """A closed input built from edges, independently of E."""
    f = {}
    for a,h in product(range(2),repeat=2):
        X = ((0,a),(1,a^h))
        Y = ((0,1^a),(1,1^a^h))
        f[X,Y] = 2
    for i,a in product(range(2),repeat=2):
        f[((i,a),)*2,((i,1^a),)*2] = -1
    need(expand(unit())==f,'unit identity')
    return f


def read(path, witness=False):
    f = {}
    data = json.loads(Path(path).read_text())
    need(isinstance(data,list),'input must be a JSON list')
    for r in data:
        need(isinstance(r,list),'rows must be lists')
        if witness:
            v,q = r
            k = tuple(map(tuple,q))
            need(len(k) == 4 and all(type(i) is int and type(b) is int and b in (0,1)
                                    for i,b in k),'bad q')
            need(valid(k),'bad q')
        else:
            v,x,y = r
            k = tuple(sorted(map(tuple,x))), tuple(sorted(map(tuple,y)))
            check_edge(k)
        need(type(v) in (str,int),'use rational strings or integers')
        axpy(f,{k:Q(v)})
    return f


def main():
    parser = argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    action = parser.add_subparsers(dest='cmd',required=True)
    for cmd in ('check','window'):
        ap = action.add_parser(cmd)
        ap.add_argument('width',type=int)
        ap.add_argument('--repo',help='Beilinson-Soule repository')
        if cmd=='window':
            ap.add_argument('--engine',help='Riemann-Encabulator-2 repository')
            ap.add_argument('--save',help='directory for matrices and gap certificate')
    action.add_parser('sample')
    action.add_parser('reduce').add_argument('input')
    ap = action.add_parser('verify')
    ap.add_argument('input')
    ap.add_argument('proof')
    a = parser.parse_args()
    if a.cmd == 'check':
        need(a.width>=1,'need width >= 1')
        check(a.width,repository(a.repo))
    elif a.cmd == 'window':
        window(a.width,repository(a.repo),a.engine,a.save)
    elif a.cmd == 'sample':
        print(json.dumps([[str(c),x,y] for (x,y),c in sorted(sample().items())]))
    elif a.cmd == 'reduce':
        print(json.dumps([[str(c),q] for q,c in sorted(reduce_closed(read(a.input)).items())]))
    else:
        f = read(a.input)
        w = read(a.proof,True)
        need(not boundary(f) and expand(w)==f,'witness failed')
        print(f'checked {len(w)} relations, {len(f)} input edges, residual 0')


if __name__ == '__main__':
    try:
        main()
    except (TypeError, ValueError, ZeroDivisionError, OSError) as exc:
        sys.exit(f'error: {exc}')
