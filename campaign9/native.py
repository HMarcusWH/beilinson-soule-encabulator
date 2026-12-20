"""Generate exact RE2 certificates with chart-level checkpoints."""
from fill import *
from generate import pack
from multiprocessing import get_context
import os

def solve_one(i):
    try:
        return generate_chart(i)
    except Exception as exc:
        # Some backend exceptions contain structured data that cannot be
        # unpickled by multiprocessing. Preserve their chart and message.
        raise RuntimeError(i,str(exc)) from exc

def generate_chart(i):
    K.base={}
    path=temp/f'cert{i}.gz'
    if not path.exists():
        record=json.load(gzip.open(temp/f'curve{i}.gz'))
        residual=json.loads((temp/f'space{i}.json').read_text())[2]
        engine=Engine()
        try:
            solved=solve_group(record,residual,engine)
        except ValueError as exc:
            if "capacity" not in str(exc) and "fit in target type" not in str(exc):
                raise
            engine=Engine()
            solved=solve_group(record,residual,engine,scale=True)
        assert engine.used==set(engine.records)
        output=pack([solved,engine.records])
        pending=path.with_suffix(f'.{os.getpid()}.tmp')
        pending.write_bytes(gzip.compress(output,mtime=0))
        pending.replace(path)
    (j,L,*mode),native=json.load(gzip.open(path))
    assert j==i
    return i,Counter(d for _,d,v in L),len(native)

if __name__=='__main__':
    temp=Path(sys.argv[1])
    ids=[int(p.stem[5:]) for p in temp.glob('space*.json')]
    ids.sort(key=lambda i:-(temp/f'space{i}.json').stat().st_size)
    stats=Counter()
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for i,s,n in pool.imap_unordered(solve_one,ids):
            stats.update(s)
            print(i,s,n,'total',stats,flush=True)
