"""Extra inverted-row exclusions for the ten-pair end of the height-three bound."""
from pathlib import Path
import sys
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home.parent/'campaign9'))
from private import R,fl,shape,defaultdict,json,gzip
from collections import Counter
if not __debug__:raise RuntimeError('Assertions required')
def invert(z):return tuple(sorted(i^1 for i in z))
def check():
    E=json.load(gzip.open(home.parent/'campaign8'/'atlas.json.gz'))[1]
    sub=defaultdict(set)
    mixed=[]
    for f,L in E.items():
        p=fl.fmpq_mpoly(f,R)
        if not p.degrees()[3]:continue
        S=shape(p,4)
        for a,b,h in L:
            for w,t in ((a,b),(b,a)):
                if w[0]==1:continue
                z=tuple(i for i in w if 4<=i<12)
                sub[S].add(z)
                if w[-1]>=12 and z:mixed.append((S,z,tuple(t)))
    hist=Counter()
    for S,z,t in mixed:
        if len(z)==1:
            assert len({i//2 for i in t})==3 and all(4<=i<12 for i in t)
            assert invert(z) not in sub[S] and invert(t) not in sub[S]
            hist['one']+=1
        elif len(z)==2 and z[0]^1!=z[1]:
            assert invert(z) not in sub[S]
            hist['two']+=1
    print(len(sub),'four-variable shapes',hist)
    assert len(sub)==12728 and hist['one']==3456 and hist['two']==16128
if __name__=='__main__':check()
