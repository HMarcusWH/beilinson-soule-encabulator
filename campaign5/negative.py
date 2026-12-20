"""Small mutation checks on copies of the saved records."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
from verify import verify


def main():
    data=json.loads(Path(__file__).with_name('certificates.json').read_text())
    for name in ('rank','boundary','dual','filling'):
        bad=deepcopy(data)
        old=bad['rational']
        if name=='rank':
            old['calls'][0]['result']['rank']-=1
        elif name=='boundary':
            old['checks'][0]['boundary']['0134']='-1'
        elif name=='dual':
            old['checks'][1]['dual']={'0134':'1'}
        else:
            bad['extended']['checks'][-1]['six_point_filling']['012467']='1'
        try:
            with redirect_stdout(StringIO()):
                verify(bad)
        except AssertionError:
            print('rejected corrupted',name)
        else:
            raise RuntimeError('accepted corrupted '+name)


if __name__=='__main__':
    main()
