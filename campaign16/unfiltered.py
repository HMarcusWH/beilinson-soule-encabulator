"""Additional replay of the five-column exclusions with all modular keys disabled."""
import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign15'))
import incidence
import complete
import realize
import anchored


def disabled(g, rows):
    return None

if __name__ == '__main__':
    complete.point = disabled
    assert complete.Partition(None, []).pt is None
    for module in (realize, anchored):
        print('exact replay', module.__name__, flush=True)
        module.main(False)
