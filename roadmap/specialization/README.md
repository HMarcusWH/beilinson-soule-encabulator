# Track S: the specialization map on B₃ (KRS Remark 10.10)

25 December 2026 · [Plan, Phase 1](../PLAN.md#phase-1--track-s-the-specialization-map-ml-starts-now) · Computer-aided proof, characteristic 0 · Not refereed

**Result.** Specialization at a discrete valuation respects Goncharov's 22-term relation. KRS ([*The Goncharov Lie coalgebra of a field*](https://arxiv.org/abs/2606.23863), Remark 10.10, p. 104) state this as a belief. They call the check "possibly computer-aided" and plan to treat it themselves. This folder contains that check, done completely for residue characteristic 0.

## Statement

Let $K$ be a field with a discrete valuation $v$ whose residue field $F$ has characteristic 0. The main case is $K=F(t)$ with $v=\mathrm{ord}_{t}$. Define

$$
s_v:\mathbb Q[K^\times]\to B_3(F)_{\mathbb Q},\qquad s_v[f]=\begin{cases}\{\bar f\}_3 & v(f)=0,\\ 0 & \text{otherwise,}\end{cases}
$$

where $\bar f$ is the residue of $f$. When $K=F(t)$, this is $f\mapsto f(0)$ when $f(0)\ne0,\infty$, and $f(0)=1$ gives $\{1\}_3$.

**Theorem S.** $s_v$ vanishes on the relations (39), (40) and (41) of KRS Def. 7.20 over $K$. So it induces $s_v:B_3(K)_{\mathbb Q}\to B_3(F)_{\mathbb Q}$, which is the identity on $B_3(F)_{\mathbb Q}$ when $F\subset K$ (for example $K=F(t)$). More precisely, for all $a,b,c\in K^\times$ with $ca-a+1$, $ab-b+1$ and $bc-c+1$ nonzero, $s_v R_3(a,b,c)$ is, modulo the inversion relations (39), one of:

- $0$;
- $T_3(z)$ for some $z\in F^\times\smallsetminus\{1\}$;
- $T_3(z_1)+T_3(z_2)$;
- $R_3(\bar a,\bar b,\bar c)$, when $a,b,c$ and the three $U$'s all have valuation 0.

The relations (39) and (40) are a short hand check, as follows. Under inversion, $f$ and $1/f$ both have valuation zero or both have nonzero valuation. For $T_3(f)$, if $v(f)>0$ then $s_v$ leaves $[1-f]-[1]=[1]-[1]=0$; if $v(f)<0$ then $[1-f^{-1}]-[1]=0$; if $\bar f=1$ then $[f]-[1]=0$; otherwise the result is $T_3(\bar f)$. The work is in (41).

## How it is proved

1. **Reduce to tropical data.** Put $X=\{(a,b,c,U_1,U_2,U_3)\}\subset\mathbb G_m^6$ with $U_1=ca-a+1$, $U_2=ab-b+1$ and $U_3=bc-c+1$. The 22 arguments of (41) are signed monomials $s_jy^{e_j}$ in these six coordinates.
   - A $K$-point of $X$ has a valuation vector $w\in\mathbb Z^6$ and a leading-coefficient vector $y\in(F^\times)^6$, where $y$ holds the residues of $\pi^{-w_i}x_i$.
   - Every $g$ in the ideal $I$ of $X$ has rational coefficients, which are units since the residue characteristic is 0. So $\mathrm{in}_w(g)(y)=0$, that is, $y\in\mathrm{in}_w(X)(F)$.
   - The specialized relation depends only on $(w,y)$: it is $\sum_{j:\langle w,e_j\rangle=0}\varepsilon_j[s_jy^{e_j}]-3[1]$.
   - Torus points exist only if $\mathrm{in}_w(I)$ has no monomial, that is, only if $w$ lies in the tropical variety $\mathrm{trop}(X)$.
2. **Enumerate.** [`fan.txt`](fan.txt) is $\mathrm{trop}(X)$, computed by gfan 0.6.2 from [`ideal.txt`](ideal.txt). It is a simplicial fan with 23 rays, 84 two-dimensional cones and 73 maximal cones.
   - Inside each cone, [`strata.py`](strata.py) also splits by the zero set $Z=\{j:\langle w,e_j\rangle=0\}$, which changes on the hyperplanes $e_j^\perp$.
   - This gives **217 strata**, each with one initial ideal $\mathrm{in}_w(I)$.
3. **Parametrize.** [`analyze.py`](analyze.py) solves each $\mathrm{in}_w(I)$ for three coordinates in terms of the other three.
   - Each degeneration $\mathrm{in}_w(X)$ turns out to be a graph over an open subset of $\mathbb G_m^3$.
   - The script forms the specialized combination as a rational function of the free coordinates and reduces it modulo inversion.
   - Two necessary conditions are also tested. The symbol $\sum n\,((1-f)\wedge f)\otimes f$ is exactly zero on all 217 strata. Zagier's single-valued trilogarithm, summed at random complex points, is below $2\times10^{-39}$ on every stratum.
4. **Check rigorously.** [`rigour.py`](rigour.py) checks, for every stratum:
   - **G1.** $\mathrm{in}_w(I)$ is the same ideal at two further points of the region.
   - **G2.** The parametrization covers $\mathrm{in}_w(X)$ inside the torus. Each relation $\mathrm{den}\cdot\mathrm{dep}-\mathrm{num}$ lies in the saturation $\mathrm{in}_w(I):(abcU_1U_2U_3)^\infty$. Where a denominator is not a monomial (17 cases, each $a-1$ or $b-1$), the saturation plus that denominator is the unit ideal.
   - **G3.** The specialized combination is 0, $T_3(z)$ or $T_3(z_1)+T_3(z_2)$ modulo inversion, as an identity of rational functions. In each $T_3(z)$, the arguments $z$, $1-z$ and $1-1/z$ are torus monomials, so they are nonzero at every point of the stratum. The generic stratum is $R_3$ itself.
5. **Independent recheck with Encabulator 2.** [`certify.py`](certify.py) recomputes every specialized combination from the 22 monomials with python-flint rational functions, not SymPy.
   - **119 strata** cancel symbol for symbol.
   - **98 strata:** `encabulator-linear solve` writes the combination as an exact combination of the proposed $T_3$ columns and inversion columns $[f]-[1/f]$. All 98 verdicts are `solution`. The certificates in [`certificates/`](certificates) are replayed by the engine and again by its standard-library checker `verification/check_linear.py` (98 of 98).
6. **Check completeness without gfan's traversal.** [`completeness.py`](completeness.py) goes through every integer $w$ in a box.
   - For each $w$ it decides directly whether $\mathrm{in}_w(I)$ has torus points, using gfan's initial forms and a SymPy saturation.
   - It checks that this happens exactly when $w$ lies in the relative interior of one listed cone, with a listed zero set.
   - Box $\{-1,0,1\}^6$: 729 points, 57 in $\mathrm{trop}(X)$. Box $\{-2,\dots,2\}^6$: 15,625 points, 312 in $\mathrm{trop}(X)$. No mismatch in either ([`completeness-box1.json`](completeness-box1.json), [`completeness-box2.json`](completeness-box2.json)).

| Cone dimension | Strata | 0 | $T_3$ | $T_3+T_3$ | $R_3$ |
|---|---|---|---|---|---|
| 0 (no degeneration) | 1 | | | | 1 |
| 1 (23 rays) | 23 | 4 | 3 | 16 | |
| 2 | 96 | 45 | 51 | | |
| 3 | 97 | 97 | | | |
| **Total** | **217** | **146** | **54** | **16** | **1** |

Per-stratum data are in [`strata.json`](strata.json) (cone, $w$, $Z$, initial ideal), [`analysis.json`](analysis.json) (parametrization, reduced combination, symbol, numerical value) and [`rigour.json`](rigour.json) (G1–G3, and the $T_3$ arguments).

**Trust base.**

- gfan's traversal, for the fan. The tropical variety of a prime ideal is connected in codimension one (Bogart, Jensen, Speyer, Sturmfels, Thomas, *Computing tropical varieties*, 2007), so a traversal from one starting cone finds all of it. The box check in step 6 is independent of the traversal.
- SymPy 1.14.0 Gröbner bases, for G1 and G2.
- python-flint 0.9.0 and Encabulator 2 at d82dd20, for G3, each with its own replayed certificate.
- The numerical trilogarithm values are evidence only, not part of the proof.

## What it gives

- **KRS Remark 10.10 holds in characteristic 0.** $\mathrm{lc}_\pi$ is $f\mapsto\overline{\pi^{-v(f)}f}$ on $K^\times\otimes\mathbb Q$. With $\mathrm{lc}_\pi$, its wedge powers and the known specialization on $B_2$ (KRS cite [Gon08, §3.2]), $s$ commutes with the coproduct of $\Gamma_3$. Here is the check:
  - $\delta[f]_3=[f]_2\otimes f$. When $v(f)=0$ both sides give $[\bar f]_2\otimes\bar f$; otherwise $s_v[f]_2=0$.
  - On $B_2\otimes K^\times\to\Lambda^3K^\times$, $\mathrm{lc}(1-f)=1$ when $v(f)>0$, and $\mathrm{lc}(1-f)=-\mathrm{lc}(f)$ when $v(f)<0$. Both terms die rationally.
  So for $K=F(t)$ there is a chain map $s:\Gamma_3(F(t))\to\Gamma_3(F)$ with $s\circ\iota=\mathrm{id}$. Each $H^i(\Gamma_3(F))\to H^i(\Gamma_3(F(t)))$ is split injective, and
  $$H^1(\Gamma_3(F(t)))=H^1(\Gamma_3(F))\oplus\ker H^1(s),\qquad \ker H^1(s)\cong\bigoplus_{p}K_4^{(2)}(F[t]/p)\big/K_4^{(2)}(F),$$
  the second isomorphism by KRS Thm 10.9(i).
- **For the plan.** The new part of $A(F(t))$, which Track A must show is zero, is now an explicit kernel of an explicit map, not a quotient. This is the first rung of the [ladder](../PLAN.md#5-the-ladder). It does not by itself prove any new case of Beilinson–Soulé.
- **Method.** "Tropicalize, enumerate the strata, parametrize, certify the identities" is reusable. Purity and the moving lemma in Phase 4 involve the same kind of degenerations.

**Limits.**

- Residue characteristic 0 only. In characteristic $p$ the initial ideals must be recomputed over $\mathbb F_p$; in mixed characteristic, with valued coefficients.
- The result is new only in the sense that no written proof was found. KRS announce a systematic treatment. Your call, from the [plan, §8](../PLAN.md#8-what-i-need-from-you): tell them before anything is circulated.

## Reproduce

Needs gfan 0.6.2 (`apt-get install gfan`), the repository's `.venv` (SymPy, mpmath, python-flint) and `encabulator-linear` built from Riemann-Encabulator-2. Run from this folder:

```bash
gfan _tropicalstartingcone < ideal.txt | gfan _tropicaltraverse > fan.txt
```

```bash
../../.venv/bin/python -B strata.py && ../../.venv/bin/python -B analyze.py && ../../.venv/bin/python -B rigour.py
```

```bash
ENCABULATOR_LINEAR=/path/to/encabulator-linear ../../.venv/bin/python -B certify.py
```

```bash
../../.venv/bin/python -B completeness.py 2
```

`rigour.py` exits nonzero if any stratum fails. The first three commands take about 8 minutes; `completeness.py 2` takes about half an hour.
