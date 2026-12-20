"""Campaign 21 arithmetic and the signed reconstruction routines from Campaigns 14, 15, and 20."""
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'campaign20'))
from intersections import *
from shapes import masks, count, weight
from complete import Partition, vector
from finish import rational, ExactPartition
from collections import defaultdict
