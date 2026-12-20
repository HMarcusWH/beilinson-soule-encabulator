"""Reconstruct five-chains from signed four-dimensional cube face ideals.
Only the faces/ inputs are read. The campaign's source parameters are absent.
"""
import json,sys,itertools as it,math
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sympy as sp
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'adapters'))
import cycle_algebra as C
x,y=sp.symbols('x y')
u=list(sp.symbols('u1:6'))
vars4=[x,y]+u[:4]
mon=[sp.Integer(1)]+vars4+[a*b for a,b in it.combinations_with_replacement(vars4,2)]
def reductions(terms):
    lines=[C.ring_decl('T',list(map(str,vars4)))]
    for j,(gs,_) in enumerate(terms):
        lines.append(f'ideal P{j}=std(ideal({",".join(gs)}));')
        for m in mon:lines.append(f'print("R "+string(reduce({str(m).replace("**","^")},P{j})));')
    t=C.sing('\n'.join(lines))
    polys=[sp.Poly(sp.sympify(s[2:].replace('^','**')),*vars4).as_dict() for s in t.splitlines() if s.startswith('R ')]
    assert len(polys)==len(terms)*len(mon)
    for i in range(len(terms)):
        sl=polys[i*len(mon):(i+1)*len(mon)]
        support=sorted(set().union(*sl))
        yield sp.Matrix([[p.get(g,0) for p in sl] for g in support])
def projections(free,j):
    ans={}
    for i,e in it.product(range(5),range(2)):
        L=u[:4];L.insert(i,sp.Integer(e))
        v=[sp.Integer(1),x,y]+[L[k] for k in free]
        ans[i,e]=[mon.index(m) if m!=0 else -1 for m in v+[L[j]*m for m in v]]
    return ans
def select(M,idx):
    return M[:,idx]
def linforms(vec,free):
    v=[sp.Integer(1),x,y]+[u[k] for k in free]
    P,Q=[sp.expand(sum(a*b for a,b in zip(v,z))) for z in [vec[:6],vec[6:]]]
    if not P or not Q or P+Q==0 or sp.gcd(P,Q).is_number is False:return None
    r=sp.lcm([s.q for s in vec])
    return sp.expand(r*P),sp.expand(r*Q)
def candidates(terms):
    normals=[M.row_join(sp.zeros(M.rows,1)) for M in reductions(terms)]
    for dep in [(3,4),(0,4)]:
        free=[j for j in range(5) if j not in dep]
        proj=[projections(free,j) for j in dep]
        R={(a,i,e,t):select(M,proj[a][i,e]) for a in range(2) for i in range(5) for e in range(2) for t,M in enumerate(normals)}
        seen=set()
        for i in free:
            plus=[t for t,(_,m) in enumerate(terms) if int(m)==(-1)**i]
            minus=[t for t,(_,m) in enumerate(terms) if int(m)==-(-1)**i]
            for t0,t1 in it.product(plus,minus):
                vs=[]
                for a in range(2):
                    ns=R[a,i,0,t0].col_join(R[a,i,1,t1]).nullspace()
                    if len(ns)!=1:break
                    vs.append(ns[0])
                if len(vs)!=2:continue
                key=tuple(tuple(v) for v in vs)
                if key in seen:continue
                seen.add(key)
                if not all(any(all((R[a,j,e,t]*vs[a]).is_zero_matrix for a in range(2))
                               for j in range(5) for e in range(2) if (-1)**(j+e)==int(m)) for t,(_,m) in enumerate(terms)): continue
                forms=[linforms(v,free) for v in vs]
                if not all(forms):continue
                # P + Q*u = 0, so u = -P/Q and t = P/(P+Q).
                names=sp.symbols('s u v')
                subs={u[i]:s for i,s in zip(free,names)}
                co=[None]*5
                for j,s in zip(free,names):co[j]=(str(s),str(s-1))
                for j,(p,q) in zip(dep,forms):co[j]=tuple(str(poly.subs(subs)).replace(' ','') for poly in (p,p+q))
                yield co,dict(slot=i+1,zero=t0,infty=t1,dependent=[j+1 for j in dep],vector=[list(map(str,v)) for v in vs])
def solve(path):
    out=root/'recovered'/path.name
    target=C.Cycle.from_json(json.loads(path.read_text()))
    print('start',path.stem,flush=True)
    for n,(co,how) in enumerate(candidates(target.to_json()['terms']),1):
        print('candidate',path.stem,n,co,flush=True)
        try:
            chain,dim=C.graph_cycle(target.base,5,2,['s','u','v'],co)
            info=C.info(target.base,5,2,next(iter(chain.terms)))
            if dim!=4 or not info['admissible'] or info['degenerate_in']:continue
            if len(info['face_dims'])!=242:raise ValueError('incomplete face list')
            z=C.boundary(chain)
        except (ValueError,C.SingularError) as err:
            print('rejected',path.stem,str(err)[:160],flush=True);continue
        if z.terms!=target.terms:continue
        assert C.boundary(z).is_zero()
        record=dict(base=target.base,coords=co,reconstruction=how,chain=chain.to_json(),faces=info['face_dims'],verified=True)
        out.write_text(json.dumps(record,indent=1)+'\n')
        print('solved',path.stem,flush=True)
        return True
    print('unresolved',path.stem,flush=True)
    return False
if __name__=='__main__':
    (root/'recovered').mkdir(exist_ok=True)
    paths=sorted((root/'faces').glob('*.json'))
    with ProcessPoolExecutor(4) as pool:r=list(pool.map(solve,paths))
    print(sum(r),'/',len(paths))
