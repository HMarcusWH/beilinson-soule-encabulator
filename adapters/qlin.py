"""Exact rational linear algebra for the campaign-2 diagnostics.

Everything is over Q with fractions.Fraction.  Vectors are lists; a matrix is a
list of rows.  Words follow the Encabulator observable convention:
word [i0, i1, ..., ik] means the row functional  t * A_{i0} * A_{i1} * ... * A_{ik}
(rightmost operator acts first on x).
"""
from fractions import Fraction as F
from itertools import product


def fr(v):
    return F(v)


def mat(m):
    return [[F(x) for x in row] for row in m]


def vec(v):
    return [F(x) for x in v]


def s(v):
    """Canonical Encabulator rational string."""
    v = F(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def svec(v):
    return [s(x) for x in v]


def smat(m):
    return [svec(r) for r in m]


def identity(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def vecmat(v, a):
    """row vector times matrix."""
    return [sum(v[k] * a[k][j] for k in range(len(v))) for j in range(len(a[0]))]


def matvec(a, v):
    return [sum(a[i][k] * v[k] for k in range(len(v))) for i in range(len(a))]


def sub(a, b):
    return [[x - y for x, y in zip(r, q)] for r, q in zip(a, b)]


def scal(c, a):
    return [[c * x for x in r] for r in a]


def rref(rows):
    m = [list(r) for r in rows]
    piv = []
    r = 0
    ncol = len(m[0]) if m else 0
    for c in range(ncol):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [x * inv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    return m[:r], piv


def rank(rows):
    return len(rref(rows)[0]) if rows else 0


def nullspace(rows, n):
    """Basis of {x : rows x = 0} (column-vector kernel)."""
    if not rows:
        return [[F(int(i == j)) for i in range(n)] for j in range(n)]
    red, piv = rref(rows)
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f_ in free:
        x = [F(0)] * n
        x[f_] = F(1)
        for i, c in enumerate(piv):
            x[c] = -red[i][f_]
        basis.append(x)
    return basis


def in_span(v, rows):
    if not rows:
        return all(x == 0 for x in v)
    return rank(rows + [v]) == rank(rows)


def span_basis(vs):
    vs = [v for v in vs if any(x != 0 for x in v)]
    return rref(vs)[0] if vs else []


def row_closure(t, ops):
    """Smallest subspace of row vectors containing t and stable under v -> v A for all A."""
    basis = span_basis([t])
    frontier = list(basis)
    while frontier:
        new = []
        for v in frontier:
            for a in ops:
                w = vecmat(v, a)
                if not in_span(w, basis):
                    basis = span_basis(basis + [w])
                    new.append(w)
        frontier = new
    return basis


def col_space_in(vs, basis_space):
    return all(in_span(v, basis_space) for v in vs)


def max_invariant_subspace(space, ops, n):
    """Largest subspace U of `space` (column vectors) with A U <= U for all A."""
    U = span_basis(space)
    while True:
        keep = []
        # U_{k+1} = {u in U : A u in U for all A}; computed as intersection of preimages
        if not U:
            return []
        # parametrise u = sum c_i U_i ; condition A u in span(U) -> linear in c
        k = len(U)
        # complement equations: rows annihilating span(U)
        ann = nullspace(U, n)  # vectors y with U_i . y = 0  -> y annihilates span(U)
        eqs = []
        for a in ops:
            AU = [matvec(a, u) for u in U]
            for y in ann:
                eqs.append([sum(y[j] * AU[i][j] for j in range(n)) for i in range(k)])
        if not eqs:
            return U
        cs = nullspace(eqs, k)
        newU = span_basis([[sum(c[i] * U[i][j] for i in range(k)) for j in range(n)] for c in cs])
        if len(newU) == len(U):
            return U
        U = newU


def preserves(a, space):
    return all(in_span(matvec(a, u), space) for u in space) if space else True


def is_eigvec(a, v):
    w = matvec(a, v)
    # w = c v ?
    idx = next((i for i, x in enumerate(v) if x != 0), None)
    if idx is None:
        return None
    c = w[idx] / v[idx]
    return c if all(w[i] == c * v[i] for i in range(len(v))) else None


def word_functional(t, ops, word):
    v = list(t)
    for i in word:
        v = vecmat(v, ops[i])
    return v


def forced(t, ops, word, rows):
    return in_span(word_functional(t, ops, word), rows)


def words(alphabet, maxlen):
    yield ()
    for L in range(1, maxlen + 1):
        for w in product(range(alphabet), repeat=L):
            yield w


def diagnostics(problem, alpha):
    """Exact layer diagnostics demanded by campaign 2, section 1."""
    n = problem["dimension"]
    ops = [mat(a) for a in problem["operators"]]
    R = [vec(r) for r in problem.get("rows", [])]
    t = vec(problem["target"])
    a = vec(alpha)
    rk = rank(R) if R else 0
    ker = nullspace(R, n)
    w = problem.get("word", [])
    tw = word_functional(t, ops, w)
    target_on_ker = [sum(x * y for x, y in zip(tw, k)) for k in ker]
    closure = row_closure(t, ops)
    inv = max_invariant_subspace(ker, ops, n)
    t_on_inv = [sum(x * y for x, y in zip(t, u)) for u in inv]
    pres = [preserves(A, ker) for A in ops]
    eig = [is_eigvec(A, a) for A in ops]
    common_line = all(e is not None for e in eig)
    alpha_in_ker = in_span(a, ker) if ker else False
    # rowspan(R) ∩ closure(t): dimension
    inter = rank(R) + len(closure) - rank(R + closure) if R else 0
    return {
        "dimension": n,
        "constraint_rank": rk,
        "nullspace_basis": [svec(k) for k in ker],
        "ambiguity_dimension": len(ker),
        "word_functional": svec(tw),
        "word_functional_on_ambiguity_basis": svec(target_on_ker),
        "word_forced": all(x == 0 for x in target_on_ker),
        "common_invariant_row_closure_dim": len(closure),
        "common_invariant_row_closure": [svec(c) for c in closure],
        "dim_closure_cap_rowspan": inter,
        "invisible_invariant_subspace": [svec(u) for u in inv],
        "target_on_invisible_invariant": svec(t_on_inv),
        "operators_preserving_ambiguity_space": pres,
        "alpha_in_ambiguity_space": alpha_in_ker,
        "alpha_common_invariant_line": common_line,
        "alpha_eigenvalues": [None if e is None else s(e) for e in eig],
        "scalar_action_on_alpha": common_line,
        "obstruction_theorem_applies": bool(inv) and any(x != 0 for x in t_on_inv)
        and all(_invertible_on(A, inv, n) for A in ops),
    }


def _invertible_on(a, U, n):
    if not U:
        return True
    imgs = [matvec(a, u) for u in U]
    return rank(imgs) == len(U)


def obstruction_certificate(problem):
    """Check the hypotheses of Proposition SA (scalar/invariant obstruction):
    U <= ker R, A_i U <= U, A_i|U invertible, t|U != 0  ==>  no word is forced."""
    n = problem["dimension"]
    ops = [mat(a) for a in problem["operators"]]
    R = [vec(r) for r in problem.get("rows", [])]
    t = vec(problem["target"])
    ker = nullspace(R, n)
    U = max_invariant_subspace(ker, ops, n)
    ok = bool(U) and all(_invertible_on(A, U, n) for A in ops) and \
        any(sum(x * y for x, y in zip(t, u)) != 0 for u in U)
    return {"U": [svec(u) for u in U], "applies": ok}


# ------------------------------------------------------------------ campaign 3: corrected SA
OUTCOMES = ("ORIGINAL_TARGET_FORCED", "DETECTING_CONTROL", "TRANSFERRED_CONTROL",
            "TRIVIALLY_FORCED", "UNFORCED")


def classify_word(t, ops, word, R, e_alpha):
    """Corrected classification (campaign 3, P6 §1').  Returns one label per word.
    ORIGINAL_TARGET_FORCED is reported for the empty word when t in rowspan(R)."""
    f = word_functional(t, ops, list(word))
    if all(x == 0 for x in f):
        return "TRIVIALLY_FORCED"
    if not in_span(f, R):
        return "UNFORCED"
    if len(word) == 0:
        return "ORIGINAL_TARGET_FORCED"
    if sum(x * y for x, y in zip(f, e_alpha)) != 0:
        return "DETECTING_CONTROL"
    return "TRANSFERRED_CONTROL"


def row_closure_rows(R, ops):
    """Closure of a space of universal relations under r -> r A (all words)."""
    basis = span_basis([list(r) for r in R])
    frontier = list(basis)
    while frontier:
        new = []
        for r in frontier:
            for a in ops:
                w = vecmat(r, a)
                if not in_span(w, basis):
                    basis = span_basis(basis + [w])
                    new.append(w)
        frontier = new
    return basis


def sa_star(t, ops, R, n):
    """SA*: if U <= ker R is invariant (A U <= U, no invertibility) and t|U != 0 then
    t is not in rowspan of the word-closure of R.  Returns the certificate data."""
    U = max_invariant_subspace(nullspace(R, n) if R else identity(n), ops, n)
    t_on_U = [sum(x * y for x, y in zip(t, u)) for u in U]
    closure = row_closure_rows(R, ops)
    return {"U": [svec(u) for u in U], "t_on_U_nonzero": any(x != 0 for x in t_on_U),
            "closure_rank": len(closure), "t_in_closure": in_span(t, closure) if closure else all(x == 0 for x in t),
            "closure_annihilates_U": all(sum(x * y for x, y in zip(r, u)) == 0 for r in closure for u in U)}


def identifiability(t, R, rhs=None):
    """Homogeneous criterion t in rowspan(R) <=> ker R <= ker t; affine: forced value lambda.b
    after a consistency check."""
    n = len(t)
    if not R:
        return {"identified": all(x == 0 for x in t), "value": "0" if all(x == 0 for x in t) else None}
    ok = in_span(t, R)
    out = {"identified": ok, "kerR_in_kert": all(sum(a * b for a, b in zip(t, k)) == 0 for k in nullspace(R, n))}
    if rhs is not None:
        aug = [list(r) + [F(b)] for r, b in zip(R, rhs)]
        out["consistent"] = rank(aug) == rank(R)
        if ok and out["consistent"]:
            lam = solve_left(t, R)
            out["value"] = s(sum(l * F(b) for l, b in zip(lam, rhs)))
            out["lambda"] = svec(lam)
    return out


def solve_left(t, R):
    """Find lambda with lambda R = t (exact), or None."""
    m = len(R)
    # columns: unknown lambda_j; equations: sum_j lambda_j R[j][k] = t[k]
    A = [[R[j][k] for j in range(m)] + [t[k]] for k in range(len(t))]
    red, piv = rref(A)
    if m in piv:
        return None
    lam = [F(0)] * m
    for i, c in enumerate(piv):
        lam[c] = red[i][m]
    return lam


def dual_witness(A_cols, z):
    """For A y = z: return ('solution', y) or ('witness', lam) with lam A = 0, lam z = 1."""
    nrow = len(z)
    ncol = len(A_cols)
    M = [[A_cols[j][i] for j in range(ncol)] + [z[i]] for i in range(nrow)]
    red, piv = rref(M)
    if ncol not in piv:
        y = [F(0)] * ncol
        for i, c in enumerate(piv):
            y[c] = red[i][ncol]
        return "solution", y
    # witness: left kernel of A not orthogonal to z
    At = [[A_cols[j][i] for i in range(nrow)] for j in range(ncol)]   # rows = columns of A
    K = nullspace(At, nrow) if At else [[F(int(i == j)) for i in range(nrow)] for j in range(nrow)]
    for k in K:
        v = sum(a * b for a, b in zip(k, z))
        if v != 0:
            return "witness", [a / v for a in k]
    raise AssertionError("inconsistent rref")


def dual_witness_fast(A_cols, z):
    """Same contract as dual_witness, using python-flint exact rational matrices (fmpq_mat).
    Solution: A y = z.  Witness: [A^T ; z^T] lam = e_last, i.e. lam A = 0 and lam z = 1."""
    try:
        import flint
    except ImportError:
        return dual_witness(A_cols, z)
    nrow, ncol = len(z), len(A_cols)
    fq = lambda x: flint.fmpq(F(x).numerator, F(x).denominator)
    A = flint.fmpq_mat(nrow, ncol, [fq(A_cols[j][i]) for i in range(nrow) for j in range(ncol)])
    aug = flint.fmpq_mat(nrow, ncol + 1, [fq(A_cols[j][i]) if j < ncol else fq(z[i])
                                           for i in range(nrow) for j in range(ncol + 1)])
    if A.rank() == aug.rank():
        R, rk = aug.rref()
        y = [F(0)] * ncol
        for i in range(rk):
            row = [R[i, j] for j in range(ncol + 1)]
            c = next(j for j in range(ncol) if row[j] != 0)
            y[c] = F(int(row[ncol].p), int(row[ncol].q))
        return "solution", y
    T = flint.fmpq_mat(ncol + 1, nrow + 1,
                       [(fq(A_cols[j][i]) if j < ncol else fq(z[i])) if i < nrow
                        else (flint.fmpq(1) if j == ncol else flint.fmpq(0))
                        for j in range(ncol + 1) for i in range(nrow + 1)])
    R, rk = T.rref()
    lam = [F(0)] * nrow
    for i in range(rk):
        row = [R[i, j] for j in range(nrow + 1)]
        c = next(j for j in range(nrow + 1) if row[j] != 0)
        assert c < nrow, "inconsistent witness system"
        lam[c] = F(int(row[nrow].p), int(row[nrow].q))
    # exact re-check
    assert all(sum(lam[i] * F(A_cols[j][i]) for i in range(nrow)) == 0 for j in range(ncol))
    assert sum(l * F(x) for l, x in zip(lam, z)) == 1
    return "witness", lam
