from more import *

def morestatus():
    more=iter(get('extra.json.gz'))
    out=[(3,next(more)) if r[0]==2 else (i,r) for i,r in statuses()]
    assert next(more,None) is None
    return out

def alphabet(t):
    return {f for r,s,h in t for a,b in [(function(r),function(s))] for k in (a,b,a-b) for f in divisor(k)}

def extended(t,rounds):
    S=alphabet(t)
    keys=set(data(t))
    done=set()
    for _ in range(rounds):
        extra=set()
        L=package(sorted((r,s,0) for r,s in keys))
        for i,j in combinations(range(len(L)),2):
            a,b,c,d=pick(L,i,j)
            u,v=frac(a*d,b*c)
            p=coord(u,v)
            q=coord(v,u)
            name=min(p,q)
            if name in keys or name in done: continue
            done.add(name)
            if set(divisor(u-v))<=S and set(divisor(u))<=S and set(divisor(v))<=S:
                extra.add(name)
        if not extra:break
        keys.update(extra)
        if len(keys)>110:break
    return [[a,b,0] for a,b in sorted(keys)]
def job(args):
    t,g,rounds=args
    t0=extended(t,rounds)
    T=indexed(t)
    C=prune(list(candidates(package(t0),t0,g,cut=True)),T)
    ans=solve([r for p,r in C],T)
    return [1 if ans else 2,len(C),[[*C[i][0],str(v)] for i,v in (ans or {}).items()],t0]
def missing():
    return [(t,e['g']) for (e,t),(i,r) in zip(leftover(),morestatus(),strict=True) if r[0]==2]
if __name__=='__main__':
    args=missing()
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        out=[]
        for i,k in enumerate(pool.imap(job,[(t,g,2) for t,g in args]),1):
            out.append(k)
            print(i,k[:2],len(k[3]),Counter(r[0] for r in out),flush=True)
    save('sunit.json.gz',out)
    print(len(out),Counter(r[0] for r in out),Counter(len(r[2]) for r in out),max([r[1] for r in out]+[0]))
