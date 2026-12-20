"""Run with the installed RE2 .mcp-local/venv/bin/python -IB. No network or remote edits."""
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import json, hashlib, asyncio
from fractions import Fraction as Q
from encabulator_mcp.backends import configure
from encabulator_mcp.worker import execute
out=Path(__file__).resolve().parent
calls=[]
def run(op,M,**kwargs):
    args=dict(operation=op,matrix=M,**kwargs)
    result=asyncio.run(execute('exact_matrix',args))
    calls.append(dict(tool='exact_matrix',arguments=args,result=result))
    return result
def faces(S):
    # signed sum eps [prod v = eps*f, prod v^k = eta*g], v=1-2*u
    r=Counter()
    for e,h in product([1,-1],repeat=2):
        for i,k in enumerate(S):
            for face in [1,-1]:
                r[(S[:i]+S[i+1:],e*face,h*face**k)]+=e*(-1)**i*face
    return r
def words(n):
    return list(combinations(range(6),n))
def matrix(n):
    cols=[]
    for w in words(n):
        d=faces(w)
        v=[d[x,1,1] for x in words(n-1)]
        assert all(d[x,e,h]==e*c for x,c in zip(words(n-1),v) for e,h in product([1,-1],repeat=2))
        cols.append(v)
    return list(map(list,zip(*cols)))
def mv(M,v):return [sum(a*b for a,b in zip(row,v)) for row in M]
def exact_int(v):
    assert all(Q(x).denominator==1 for x in v)
    return [int(Q(x)) for x in v]
def sparse(n,v):return {''.join(map(str,s)):a for s,a in zip(words(n),v) if a}
def build():
    A=matrix(4)
    rank=run('rank',A)
    free=[j for j in range(len(A[0])) if j not in rank['pivots']]
    row_ids=run('rank',list(map(list,zip(*A))))['pivots']
    Z=[]
    for j in free:
        rows=[A[t] for t in row_ids]+[[int(i==k) for i in range(len(A[0]))] for k in free]
        result=run('solve',rows,rhs=[0]*len(row_ids)+[int(j==k) for k in free])
        assert result['kind']=='unique'
        z=exact_int(result['solution'])
        assert any(z) and not any(mv(A,z))
        Z.append(z)
    frozen=dict(D4=A,words4=words(4),free=free,kernel=[sparse(4,v) for v in Z])
    raw=json.dumps(frozen,indent=1)+'\n'
    (out/'targets.json').write_text(raw)
    print('D4 rank',rank['rank'],'kernel dimension',len(Z),flush=True)
    # Construct the degree-five library only after writing the target list.
    B=matrix(5)
    rank5=run('rank',B)['rank']
    assert rank5==len(Z)==5
    assert all(Q(x)==0 for row in run('multiply',A,other=B)['matrix'] for x in row)
    solved=[]
    for z in Z:
        r=run('solve',B,rhs=[2*t for t in z])
        y=exact_int(r.get('point',r.get('solution')))
        assert mv(B,y)==[2*t for t in z]
        solved.append({'z':sparse(4,z),'B':sparse(5,y),'m':2})
        print(solved[-1],flush=True)
    # A target that isn't closed cannot be a boundary. Re-evaluate the left witness.
    bad=Z[0].copy();bad[0]+=1
    assert any(mv(A,bad))
    neg=run('solve',B,rhs=bad)
    assert neg['kind']=='inconsistent',neg
    print('negative',neg,flush=True)
    left=list(map(Q,neg['left']))
    assert len(left)==len(B) and not any(mv(list(zip(*B)),left)) and sum(a*b for a,b in zip(left,bad))!=0
    data={'target_sha256':hashlib.sha256(raw.encode()).hexdigest(),'D5':B,'words5':words(5),'solutions':solved,'calls':calls}
    (out/'certificates.json').write_text(json.dumps(data,indent=1)+'\n')
if __name__=='__main__':
    configure()
    build()
