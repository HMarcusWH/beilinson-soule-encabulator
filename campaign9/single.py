"""Sharpen each original-support defect to a one-point repair."""
from examples import read
from fill import *
from generate import pack
from direct import accelerator,check

def fold(chain):
    out=Counter()
    for w,c in chain:
        w=tuple(w)
        assert not (12 in w and 13 in w)
        if 13 in w:
            w,s=invert(w)
            c*=s
        out[w]+=c
    return [[list(w),c] for w,c in sorted(out.items()) if c]

def repair(e,engine):
    # Re-solve only the six witnesses with simultaneous occurrences of
    # both auxiliary labels. Two need a change of the added point.
    aux=e['aux']
    if e['chart']==244 and e['curve'] in (22,207):
        aux=[['-1',1,0]]
    field=Curve(decode(e['points']+aux),e['g'])
    t=read(e['t'],3,2,12)
    cols=sorted(set(K.representative(w) for w in t))
    V=M([[t[w]] for w in cols])
    six=[(0,1)+q for q in combinations(range(2,14),4)
         if not (12 in q and 13 in q) and (0,1)+q<=invert((0,1)+q)[0]]
    D,Z,_=assemble(field,cols,six)
    T=Z*V
    props=propose(D,T)
    assert props is not None
    data=certify(D,T,six,[0],props,None,engine)[0][1]
    result=[]
    for j,c in data:
        assert Fraction(c).denominator==1
        result.append([six[j],int(Fraction(c))])
    return dict(e,aux=aux,u=fold(result))

def run(data,engine):
    out=[]
    count=0
    chosen=defaultdict(set)
    for e in data:
        if not e['aux']:
            continue
        if any(12 in w and 13 in w for w,c in e['u']):
            entry=repair(e,engine)
            count+=1
        else:
            entry=dict(e,u=fold(e['u']))
        assert max(i for w,c in entry['u'] for i in w)==12
        assert entry['t']==e['t']
        check(entry,accelerator)
        chosen[e['chart'],e['curve']].add(tuple(entry['aux'][0]))
        out.append(entry)
    assert len(out)==222 and len(chosen)==218 and count==6
    assert all(len(options)==1 for options in chosen.values())
    print(len(out),'one-point fillings on',len(chosen),'curve cases',
          Counter(len(v) for v in chosen.values()),flush=True)
    assert engine.used==set(engine.records)
    print(len(engine.records),'distinct RE2 inputs in the one-point search',flush=True)
    return pack([out,engine.records])

if __name__=='__main__':
    data=json.load(gzip.open(here/'witnesses.json.gz'))
    path=here/'single.json.gz'
    if sys.argv[1:]==['--generate']:
        path.write_bytes(gzip.compress(run(data,Engine()),mtime=0))
    else:
        assert not sys.argv[1:]
        raw=gzip.decompress(path.read_bytes())
        assert run(data,Engine(json.loads(raw)[1]))==raw
