"""Generate and checkpoint the census and span calculations by chart."""
from spaces import *
from multiprocessing import get_context
import os

def pack(data):
    return json.dumps(data,default=int,sort_keys=True,separators=(',',':')).encode()

def worker(job):
    K.base={}
    i,C=job
    path=temp/f'curve{i}.gz'
    if not path.exists():
        path.write_bytes(gzip.compress(pack(analyze(job)),mtime=0))
    record=json.load(gzip.open(path))
    assert record[:2]==[i,encode(C)]
    spath=temp/f'space{i}.json'
    if not spath.exists():
        spath.write_bytes(pack(solve_chart(record)))
    return i,record[4],json.loads(spath.read_text())[1]

if __name__=='__main__':
    temp=Path(sys.argv[1])
    temp.mkdir(parents=True,exist_ok=True)
    table,jobs=census()
    c,s=Counter(),Counter()
    print(len(jobs),'charts',flush=True)
    with get_context('fork').Pool(int(os.getenv('JOBS',4))) as pool:
        for j,(i,a,b) in enumerate(pool.imap_unordered(worker,reversed(jobs)),1):
            c.update(a)
            s.update(b)
            print(j,i,c,s,flush=True)
    records=[json.load(gzip.open(temp/f'curve{i}.gz')) for i,C in jobs]
    spaces=[json.loads((temp/f'space{i}.json').read_text()) for i,C in jobs]
    (here/'curves.json.gz').write_bytes(gzip.compress(pack([table,records]),mtime=0))
    (here/'spaces.json').write_bytes(pack(spaces)+b'\n')
