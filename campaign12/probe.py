"""Generate principal units independently of the recorded corrections."""
from pathlib import Path
import sys
import flint as fl
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home.parent/'campaign11'))
from extend import *
from itertools import combinations,combinations_with_replacement
from math import prod
from collections import defaultdict
x,y=P.R.gens()
one=P.R.constant(1)
def pairs(L,g,k=2):
    # Congruent products of degree at most k in a fixed alphabet.
    groups=defaultdict(list)
    for indices in combinations_with_replacement(range(len(L)),k):
        A=prod((L[i] for i in indices),start=one)
        r=A%g
        if not r:continue
        groups[str(r/r.leading_coefficient())].append(A/r.leading_coefficient())
    names=set()
    for values in groups.values():
        for a,b in combinations(values,2):
            if a!=b:names.add(min(P.coord(a,b),P.coord(b,a)))
    return [[a,b,0] for a,b in sorted(names)]

def powers(g,z,n):
    A=one
    L=[A]
    for j in range(n):
        A=(A*z)%g
        L.append(A)
    return L

def measure(t):
    if not t:return 0,0
    Y=[P.vectors(u)[1] for u in t]
    M=fl.fmpz_mat([[r[k] for r in Y] for k in sorted(set().union(*Y))])
    return len(t),len(t)-M.rank()
def preview():
    for g in [x*x-y**3+y,x*x+one,x**3-y**4-y-one]:
        for n in [5,7,9,11]:
            t=pairs(powers(g,1+x,n),g)
            print(g,n,measure(t),flush=True)
    for g in [x*x-y**3+y]:
        L=[one+i*g for i in range(-2,3)]
        for k in [1,2]:print('grid',k,measure(pairs(L,g,k)))
if __name__=='__main__':preview()
