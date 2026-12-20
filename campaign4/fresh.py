"""Development challenge. Freeze reconstruct.py, sample the first two eligible inputs per curve,
no selection on reconstruction success. This is an internal check, not a sealed study.
"""
from pathlib import Path
import sys,hashlib,random,json
from concurrent.futures import ProcessPoolExecutor
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'adapters'))
import e_cycles as E
import cycle_algebra as C
def produce(base):
    rng=random.Random(632114 if base=='E32' else 632115)
    C.TIMEOUT=120
    accepted=0
    history=[]
    for i in range(50):
        co,(c,msg)=E.gen5(rng,base)
        if c is None:
            history.append(msg);continue
        try:
            z=C.boundary(c)
            if z.is_zero():
                history.append('zero');continue
            if not C.boundary(z).is_zero():raise AssertionError('dd')
        except (ValueError,C.SingularError,TimeoutError,C.subprocess.TimeoutExpired) as err:
            history.append(type(err).__name__);continue
        history.append('admitted')
        name=f'new-{base}-{accepted}'
        (root/f'faces/{name}.json').write_text(json.dumps(z.to_json(),indent=1)+'\n')
        print(name,len(z.terms),flush=True)
        accepted+=1
        if accepted==2:break
    return base,history
if __name__=='__main__':
    digest=hashlib.sha256((root/'reconstruct.py').read_bytes()).hexdigest()
    print('frozen solver',digest,flush=True)
    with ProcessPoolExecutor(2) as pool:
        result=dict(pool.map(produce,['E32','E37']))
    (root/'fresh.json').write_text(json.dumps(dict(solver_sha256=digest,history=result),indent=1)+'\n')
