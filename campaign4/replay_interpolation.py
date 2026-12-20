"""RE2 re-solves the two implicit equations for every recovered filling."""
import sys,json
from pathlib import Path
import sympy as sp
from encabulator_mcp.backends import configure
sys.path.insert(0,str(Path(__file__).resolve().parent))
import reconstruct as R
import discover as D
def main():
    configure()
    done=[]
    for path in sorted((R.root/'recovered').glob('*.json')):
        record=json.loads(path.read_text())
        r=record['reconstruction']
        terms=json.loads((R.root/'faces'/path.name).read_text())['terms']
        N=[M.row_join(sp.zeros(M.rows,1)) for M in R.reductions(terms)]
        free=[i for i in range(5) if i+1 not in r['dependent']]
        for j,vec in zip(r['dependent'],r['vector'],strict=True):
            proj=R.projections(free,j-1)
            U,V=[R.select(N[r[name]],proj[r['slot']-1,e]) for e,name in enumerate(('zero','infty'))]
            M=U.col_join(V)
            rows=M.T.rref()[1]
            assert len(rows)==11
            B=M[list(rows),:]
            norm=next(k for k in range(11,-1,-1) if vec[k]=='1')
            arg=B.col_join(sp.eye(12)[norm,:])
            result=D.run('solve',[[str(c) for c in line] for line in arg.tolist()],rhs=[0]*11+[1])
            assert result['kind']=='unique' and result['solution']==vec
            assert (M*sp.Matrix(list(map(sp.Rational,result['solution'])))).is_zero_matrix
            done.append([path.stem,j])
        print(path.stem,'both equations matched',flush=True)
    (R.root/'interpolation.json').write_text(json.dumps({'order':done,'calls':D.calls},indent=1)+'\n')
if __name__=='__main__':main()
