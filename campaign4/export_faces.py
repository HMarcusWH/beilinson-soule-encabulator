"""Make the six benchmark inputs. Only the data producer reads the original chains."""
import json,sys,hashlib
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'adapters'))
import cycle_algebra as C
def produce(job):
    base,j,co=job
    c,dim=C.graph_cycle(base,5,2,['s','u','v'],co)
    assert dim==4 and not C.info(base,5,2,next(iter(c.terms)))['degenerate_in']
    z=C.boundary(c)
    assert C.boundary(z).is_zero() and not z.is_zero()
    data=z.to_json()
    print(base,j,len(data['terms']),flush=True)
    (root/f'faces/{base}-{j}.json').write_text(json.dumps(data,indent=1)+'\n')
if __name__=='__main__':
    (root/'faces').mkdir(exist_ok=True)
    jobs=[(base,j,e['holdout_chain']) for base in ['E32','E37'] for j,e in enumerate(json.loads((root.parent/f'campaign3/experiments/e-cycles-{base}.json').read_text())['datasetC_holdout'])]
    with ProcessPoolExecutor(4) as pool:list(pool.map(produce,jobs))
