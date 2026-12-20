"""Join the chart checkpoints and their extensions in a deterministic order."""
from generate import pack
from charts import *

def collect(temp,i):
    (j,L,*mode),recs=json.load(gzip.open(temp/f'cert{i}.gz'))
    assert i==j
    out=[]
    for v,k,sol in L:
        if k>=0:
            out.append([v,k,sol,[],bool(mode and mode[0])])
        else:
            (aux,lev,new,*scale),more=json.load(gzip.open(temp/f'aux{i}-{v}.gz'))
            for key,entry in more.items():
                assert recs.setdefault(key,entry)==entry
            out.append([v,lev,new,aux,bool(scale and scale[0])])
    return [i,out],recs

if __name__=='__main__':
    temp=Path(sys.argv[1])
    proofs=[]
    native={}
    for i,_,_ in json.loads((here/'spaces.json').read_text()):
        proof,recs=collect(temp,i)
        proofs.append(proof)
        for k,r in recs.items():
            assert native.setdefault(k,r)==r
    print(len(proofs),'charts',len(native),'distinct native systems')
    (here/'fillings.json.gz').write_bytes(gzip.compress(pack([proofs,native]),mtime=0))
