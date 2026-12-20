"""Use --generate with the RE2 venv, or no arguments for an offline audit."""
from pathlib import Path
import json
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from classify import classify
from engine import Engine


def main():
    generate=sys.argv[1:]==['--generate']
    assert generate or not sys.argv[1:]
    file=here/'symbolic.json'
    saved={} if generate else json.loads(file.read_text())
    e=Engine(saved.get('native'))
    out={str(r):classify(r,e) for r in (2,3)}
    assert e.used==set(e.records)
    out['native']=e.records
    if generate:
        file.write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
    else:
        assert out==saved
    print(len(e.records),'verified distinct native systems')


if __name__=='__main__':
    main()
