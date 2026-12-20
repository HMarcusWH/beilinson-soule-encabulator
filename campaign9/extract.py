"""Decode the residual proofs as explicit reduced triangles and six-chains."""
from replay import *
from generate import pack
from math import gcd,lcm
from fractions import Fraction

def six_words(n,level):
    return [w for w in combinations(range(n),6) if w[:level]==tuple(range(level)) and w<=invert(w)[0]]

def vectors(record,entry):
    K.base={}
    i,C,h,base,counts,extra=record
    j,level,solutions,aux,scale=entry
    g,E,k=extra[j]
    cols,A,V,U=split(edges(base),edges(E),h,k)
    if scale:
        V,U=primitive(V),primitive(U)
    six=six_words(12+2*len(aux),level)
    out=[]
    for idx,coeffs in solutions:
        t=[Fraction(int(v)) for v in V.transpose().tolist()[idx]]
        q={}
        for l,v in coeffs:
            a=Fraction(v)
            if l<U.ncols():
                t=[x-a*int(U[b,l]) for b,x in enumerate(t)]
            else:
                q[six[l-U.ncols()]]=a
        T={w:a*s for a,col in zip(t,cols) if a for w,s in K.column(col)}
        nums=list(T.values())+list(q.values())
        denom=lcm(*(x.denominator for x in nums))
        unit=Fraction(denom,gcd(*(int(x*denom) for x in nums)))
        def chain(data):
            return [[list(w),int(a*unit)] for w,a in sorted(data.items())]
        out.append(dict(chart=i,curve=j,column=idx,points=C,aux=aux,g=g,t=chain(T),u=chain(q)))
    return out

if __name__=='__main__':
    import replay
    replay.load_all()
    out=[]
    for i,proof in replay.answers.items():
        for entry in proof[1]:
            out.extend(vectors(replay.charts[i],entry))
    print(len(out),'explicit directions',Counter(len(e['aux']) for e in out))
    print('number of terms',Counter(len(e['u']) for e in out))
    assert len(out)==7599
    path=here/'witnesses.json.gz'
    if sys.argv[1:]==['--generate']:
        path.write_bytes(gzip.compress(pack(out),mtime=0))
    else:
        assert not sys.argv[1:] and pack(out)==gzip.decompress(path.read_bytes())
