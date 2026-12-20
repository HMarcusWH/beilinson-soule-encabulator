from edges import *

def statuses():
    narrow=get('narrow.json.gz')
    wide=iter(get('wide.json.gz'))
    out=[(1,r) if r[0]!=2 else (2,next(wide)) for r in narrow]
    assert next(wide,None) is None
    return out

def leftover():
    E=json.load(gzip.open('campaign9/witnesses.json.gz'))
    R=get('tails.json.gz')
    return [(e,r[-1]) for e,r in zip(E,R,strict=True) if r[-1]]

def more(args):
    e,t=args
    t0=before(e,True)[5]
    assert t==[q for q in t0 if q[2]]
    g=e['g']
    if t0==t:return [2,0,[]]
    T=indexed(t)
    G=package(t0)
    C=prune(list(candidates(G,t0,g,cut=False)),T)
    ans=solve([r for p,r in C],T)
    if ans:
        return [1,len(C),[[*C[i][0],str(v)] for i,v in ans.items()]]
    return [2,len(C),[]]

if __name__=='__main__':
    args=[a for a,(j,d) in zip(leftover(),statuses(),strict=True) if d[0]==2]
    print('pending',len(args),Counter((len(t),len(before(e,True)[5])) for e,t in args),flush=True)
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        out=[]
        for i,k in enumerate(pool.imap(more,args),1):
            out.append(k)
            if i%10==0:print(i,Counter(r[0] for r in out),flush=True)
    save('extra.json.gz',out)
    print(len(out),Counter(r[0] for r in out),Counter(len(r[2]) for r in out),max([r[1] for r in out]+[0]))
