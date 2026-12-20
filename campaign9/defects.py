"""Check whether adjoining labels was necessary on the restricted supports."""
from spaces import *
from examples import read
from multiprocessing import get_context
import os

def rank_test(job):
    (i,j),entries=job
    field=Curve(decode(entries[0]['points']),entries[0]['g'])
    five=list(combinations(range(12),5))
    six=list(combinations(range(12),6))
    Q,n=field.quotient(five)
    D=M(n,len(six))
    for k,w in enumerate(six):
        for l in range(6):
            a,s=Q[w[:l]+w[l+1:]]
            D[a,k]+=(-1)**l*s
    Y=M(n,len(entries))
    for k,e in enumerate(entries):
        for t,b in read(e['t'],3,2,12).items():
            a,s=Q[(0,1)+t]
            Y[a,k]+=s*b
    H=K.kernel(D.transpose())
    assert (D.transpose()*H).is_zero()
    value=Y.transpose()*H
    seen=sum(any(row) for row in value.tolist())
    return [i,j,n,n-H.ncols(),len(entries),seen,value.rank()]

if __name__=='__main__':
    data=defaultdict(list)
    for e in json.load(gzip.open(here/'witnesses.json.gz')):
        if e['aux']:
            data[e['chart'],e['curve']].append(e)
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        out=pool.map(rank_test,sorted(data.items()))
    print('original-support defects',len(out),Counter(tuple(row[4:]) for row in out),flush=True)
    file=here/'defects.json'
    if sys.argv[1:]==['--generate']:
        file.write_text(json.dumps(out,separators=(',',':'))+'\n')
    else:
        assert not sys.argv[1:] and json.loads(file.read_text())==out
