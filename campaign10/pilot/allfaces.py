"""Generate unit ratios from four-label words on the original lifts."""
from sunit import *
def feed(e,t):
    g=function(e['g'])
    P=points(decode(e['points']))
    D=[[a*t-b*s for s,t in P] for a,b in P]
    faces=set()
    for a,b,c,k in combinations(range(12),4):
        A,B=D[a][c]*D[b][k],D[a][k]*D[b][c]
        faces.update(coord(x,y) for x,y,s in orbit(A,B))
    L=[(function(a),function(b)) for a,b in sorted(faces)]
    unit=set(data(t))
    # If two face ratios agree after specialization, their quotient reduces to one.
    for (a,b),(c,d) in combinations(L,2):
        if not (a*d-b*c)%g:
            unit.add(min(coord(a*d,b*c),coord(b*c,a*d)))
    return [[a,b,0] for a,b in sorted(unit)]
def later():
    new=iter(get('sunit.json.gz'))
    out=[(4,next(new)) if r[0]==2 else (i,r) for i,r in morestatus()]
    assert next(new,None) is None
    return out
def task(args):
    e,t,old=args
    t0=feed(e,t)
    t0=sorted(t0+[v for v in old if v not in t0])
    T=indexed(t)
    C=prune(list(candidates(package(t0),t0,e['g'],cut=True)),T)
    ans=solve([r for p,r in C],T)
    return [1 if ans else 2,len(C),[[*C[i][0],str(v)] for i,v in (ans or {}).items()],t0]
if __name__=='__main__':
    args=[(e,t,r[3]) for (e,t),(i,r) in zip(leftover(),later(),strict=True) if r[0]==2]
    print('pending',len(args),flush=True)
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        out=[]
        for i,k in enumerate(pool.imap(task,args),1):
            out.append(k)
            print(i,k[:2],len(k[3]),Counter(r[0] for r in out),flush=True)
    save('face.json.gz',out)
    print(len(out),Counter(r[0] for r in out),Counter(len(r[2]) for r in out),max([r[1] for r in out]+[0]))
