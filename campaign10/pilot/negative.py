"""Finite obstruction on the final candidate lists, using exact left witnesses."""
from verify import *

def rebuild(args):
    (e,t),(stage,r)=args
    assert stage==5 and r[0]==2
    G=package(r[3])
    g=function(e['g'])
    T=indexed(t)
    C=prune(list(candidates(G,r[3],g,cut=True)),T)
    assert len(C)==r[1]
    M=as_matrix([col for k,col in C],T)
    R0,d,n=M.transpose().rref()
    rows=R0.tolist()[:n]
    J=[next(j for j,x in enumerate(row) if x) for row in rows]
    B=Matrix([[int(a) for a in row] for row in M.tolist()])
    # Find a rational functional annihilating the displayed columns
    # and evaluating to one on the target.
    W=B[J,:].T
    target=Matrix([0]*(B.cols-1)+[1])
    I=list(W.T.rref()[1])
    h=W[I,:].inv()*target[I,:]
    assert W*h==target
    return [e['chart'],e['curve'],e['column'],len(G)//2,len(C),n-1,J,list(map(str,h))]

if __name__=='__main__':
    tasks=[(u,r) for u,r in zip(leftover(),final(),strict=True) if r[1][0]==2]
    with get_context('fork').Pool(int(os.getenv('JOBS',6))) as pool:
        out=list(pool.imap(rebuild,tasks))
    assert len(out)==56
    print(len(out),'last-list obstructions, first',out[0][:6])
    if sys.argv[1:]==['--generate']:save('negative.json.gz',out)
    else:assert not sys.argv[1:] and get('negative.json.gz')==out
