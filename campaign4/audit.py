"""Small independent checks on persisted records. Does not launch Singular or the solver."""
import json, hashlib, sys
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import sympy as sp
root=Path(__file__).resolve().parent
def read(name):return json.loads((root/name).read_text())
def dot(A,v):return [sum(Q(c)*Q(t) for c,t in zip(row,v,strict=True)) for row in A]
def main():
    if not __debug__:raise SystemExit('Run without -O')
    inst=read('installation.json')
    assert inst['ready'] and not inst['unavailable'] and len(set(inst['passed']))==inst['tools']==121
    assert hashlib.sha256((root/'reconstruct.py').read_bytes()).hexdigest()==read('fresh.json')['solver_sha256']
    count=0
    for d in read('controls.json'):
        acc=Counter()
        def add(a,b,m):
            if a!=1 and b!=1:acc[a,b]+=m
        for record in d['chains']:
            m=record['coef'];args=list(map(Q,record['params']))
            if record['family']=='steinberg':
                a,=args
                add(a,1-a,m)
            elif record['family']=='bilinear1':
                p,q,b=args
                add(p,b,m);add(q,b,m);add(p*q,b,-m)
            else:
                assert record['family']=='bilinear2'
                a,p,q=args
                add(a,p,m);add(a,q,m);add(a,p*q,-m)
        assert {k:v for k,v in acc.items() if v}=={tuple(map(Q,d['target'])):d['m']}
        count+=1
    assert count==13 and len({tuple(d['target']) for d in read('controls.json')})==13
    rec=read('interpolation.json')
    assert len(rec['calls'])==len(rec['order'])==len(set(map(tuple,rec['order'])))==20
    for (name,j),call in zip(rec['order'],rec['calls'],strict=True):
        info=read('recovered/'+name+'.json')
        assert info['base']==read('faces/'+name+'.json')['base']
        faces=info['faces']
        assert len(faces)==242 and all(dim<0 or dim<=tag.count('x')-1 for tag,dim in faces.items())
        p=info['reconstruction']
        A=call['arguments']['matrix'];b=call['arguments']['rhs'];v=call['result']['solution']
        assert v==p['vector'][p['dependent'].index(j)] and dot(A,v)==b and sp.Matrix(A).rank()==12
    calls=read('certificates.json')['calls']
    for call in calls:
        inp=call['arguments'];out=call['result'];A=sp.Matrix(inp['matrix'])
        if 'rank' in out: assert A.rank()==out['rank']
        if inp['operation']=='solve' and out['kind']!='inconsistent':
            assert dot(inp['matrix'],out.get('point',out.get('solution')))==inp['rhs']
    print('PASS. 121 installed tools, 13 symbolic boundary sums, 20 interpolation systems,',len(calls),'RE2 family calls.')
if __name__=='__main__':main()
