# Research handover

25 December 2026 · For the next person or coding agent who picks up this repository · Conventions for agents: [AGENTS.md](AGENTS.md)

**Status in one paragraph.** The Beilinson–Soulé conjecture is **not** proved, and nothing here claims it. The work targets its first open case: weight 2, degree 0, rational coefficients, characteristic 0, that is $K_4^{(2)}(F)_{\mathbb Q}=0$.
- **Reformulation.** By Kupers–Rudenko–Sierra ([KRS, arXiv 2606.23863](https://arxiv.org/abs/2606.23863), Thm 10.9 and Cor. 10.13), the target is equivalent to a formal weight-3 homotopy-invariance statement (G3).
- **The approach.** The December 2026 plan ([roadmap/PLAN.md](roadmap/PLAN.md)) attacks (G3) degree by degree in $t$ with explicit relations, checked by exact computation.
- **Done so far:**
  - one side result, KRS Remark 10.10 in residue characteristic 0;
  - a formal proof of weight 2 at t-degree ≤ 2;
  - a reduction of weight 3 at t-degree ≤ 2 to two statements about abelian groups, (L) and (S$_T$).
- **Where it stands.** (L) is proved for $\mathbb Z$. The groups needed are $\mathbb Z/2\times\mathbb Z^r$, and for them both statements are open.
- **Not refereed.** None of these results has been refereed. All rest on [KRS](https://arxiv.org/abs/2606.23863), an unrefereed preprint.

## 1. Read these first, in order

1. [README.md](README.md): the question, local verification and the proof status table.
2. [roadmap/PLAN.md](roadmap/PLAN.md): the plan. Read the progress note, the table "Where the plan's work is", §3 (the three routes) and §5 (the ladder).
3. [roadmap/W3.md](roadmap/W3.md): the current frontier. Read §3 (the reduction), §6.1 (the torus model and the statements (L) and (S$_T$)), and §7 (the proof for $\mathbb Z$ and what remains).
4. [roadmap/W2.md](roadmap/W2.md#degree-two-a-proof-by-five-term-relations): the weight-2 proof. It is the template for the weight-3 method.
5. [final-report.md §25](final-report.md#25-the-december-2026-plan-tracks-s-c-and-rungs-w2-and-w3): the same results in the main research document. Earlier sections hold the history (Campaigns 1–22).
6. [research-log.md](research-log.md): a dated log. Read it when you need to know why something was done.

## 2. What is established

"Proved" means a written proof checked by computation, not refereed. "Evidence" means finite computations only.

| Result | Status | Write-up | Check |
|---|---|---|---|
| KRS Remark 10.10 (specialization at $t=0$ kills the relations), residue characteristic 0 | Proved, computer-aided: 217 strata, 98 Encabulator certificates | [specialization/README.md](roadmap/specialization/README.md) | `rigour.py` there; `tests/audit_evidence.py` |
| (G2), formal weight-2 homotopy invariance, at t-degree ≤ 2, characteristic ≠ 2 | Proved by four parametric families of five-term relations | [W2.md](roadmap/W2.md#degree-two-a-proof-by-five-term-relations) | `w2deg2_identities.py`, `w2deg2.py field 7`, in `tests/test_plan.py` |
| Track C: a nonzero class in $K_4^{(2)}(k(E))_{\mathbb Q}$ has rank ≥ 3 over $k[E\setminus O]$ | Deduction checked. Lemmas 1–2 are sketches. Rank alone does not force vanishing, as $K_2$ shows | [trackC.md](roadmap/trackC.md) | none (pure mathematics) |
| Weight 3 at t-degree ≤ 2 over $\mathbb F_3$, $\mathbb F_5$ | Exhaustive, with certificates. One family $E(a,u,w)$ of 22-term relations suffices | [W3.md §1–2](roadmap/W3.md#1-finite-fields-exhaustive-closure) | registry `w3-deg2-F3`, `w3-deg2-F5` |
| Step A: triangles with two irreducible vertices vanish in any kernel element | Proved, any field | [W3.md §3](roadmap/W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic) | `w3deg2.py stepA` |
| Reduction of weight 3 at t-degree ≤ 2 to (L) and (S$_T$) over Hilbertian fields | Proved (an argument in the write-up) | [W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j) | — |
| (L) for $A=\mathbb Z$ | **Proved** (Theorem 7.3) | [W3.md §7.3](roadmap/W3.md#73-theorem-l-holds-for-amathbb-z) | `w3z.py check 60`, `w3z.py window 11` |
| Edge model and invariant form of the local kernel $K(A)$ | Proved (Lemma 7.1, Prop. 7.2). The models are checked to agree on 11 finite groups | [W3.md §7.1–7.2](roadmap/W3.md#71-the-edge-model) | `w3ring.py` |
| (L) on finite groups and on windows of $\mathbb Z\times\mathbb Z/2$, $\mathbb Z^2$ | Evidence. Fails for $\mathbb Z/3$, which never occurs | [W3.md §4](roadmap/W3.md#4-the-local-obstruction-vanishes-on-every-group-tested), [§7.4](roadmap/W3.md#74-what-remains-for-l) | `w3tables.py`, `w3ring.py` |
| (S$_T$) on windows of $\mathbb Z$ and $\mathbb Z/2\times\mathbb Z$ | Evidence. **Fails on $\mathbb Z/4$, $\mathbb Z/6$, $\mathbb Z/8$**, which never occur | [W3.md §6.2](roadmap/W3.md#62-evidence-for-s_t) | `w3torus.py split` |
| t-degree 3 over $\mathbb F_3$ | Evidence. Closes, but needs relations of t-degree 4 when irreducible cubics occur | [W3.md §6.3](roadmap/W3.md#63-t-degree-3-over-mathbb-f_3) | registry `w3-deg3-F3-level2` |

## 3. Open work, in order

Each item gives the statement, what is known, a first step, and how to tell when it is done.

### 3.1 (L) for $\mathbb Z\times\mathbb Z/2$ (next, and the most tractable)

- **Statement.** $K(A)=\mathcal R(A)$ for $A=\mathbb Z\times\mathbb Z/2$, in the edge model of [W3.md §7.1](roadmap/W3.md#71-the-edge-model).
- **Known.**
  - Windows close with gap 0 ([W3.md §4](roadmap/W3.md#4-the-local-obstruction-vanishes-on-every-group-tested)).
  - Fourier analysis on the $(\mathbb Z/2)^3$ factor splits $K$ into five pieces, each free of rank one ([W3.md §7.4](roadmap/W3.md#74-what-remains-for-l)). **This decomposition has not been checked by a script.** Check it first.
- **Method.** Copy [`roadmap/w3z.py`](roadmap/w3z.py):
  - give each edge a type that also records the $\mathbb Z/2$ labels of its points;
  - prove that each basis element of each piece has a single top edge (Lemma B);
  - find one reducer per top type with `tops` (Lemma C);
  - find an identity for any type that no single instance covers with `lp` (Lemma D).
- **Done when** a `w3z.py`-style script checks every lemma, and reduces an independently computed window kernel basis to instances of $E$.

### 3.2 (L) for $\mathbb Z/2\times\mathbb Z^r$

- **Needs Conjecture 7.4.** $K(A)=\sum_{a,b}\Lambda_A\,\Delta(a,b)$, that is $(I_uI_c)^G=(I_u^2J_c)^G$ ([W3.md §7.4](roadmap/W3.md#74-what-remains-for-l)).
- **Known.**
  - The conjecture holds on all 11 finite groups in the §7.4 table (`w3ring.py`).
  - $K\subset I_u^2$ is proved.
  - The open part is the $c$-direction.
- **Then** run the top-edge method on $\omega\,\Delta(a,b)$, with $\omega$ running over a basis of $\Lambda_A$.
- **Scaling.** $K(\mathbb Z^r)$ is not free for $r\ge2$, so expect several generators per top type. Dense ranks stop at a few thousand columns, so larger windows need sparse elimination modulo a prime.

### 3.3 (S$_T$), the split part

- **Statement.** In the torus model of $\mathbb Z/2\times\mathbb Z^r$, every split triangle is congruent to symbols of t-degree 1, modulo three-term relations and instances of $E$ centred at $P$ ([W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j)).
- **Known.**
  - It holds on the windows tested (§6.2).
  - It fails on $\mathbb Z/4$, $\mathbb Z/6$ and $\mathbb Z/8$, so a proof must use the free part of the group.
  - Small relation windows leave a remainder on the line $L_e$, which large enough windows remove.
- **Method.**
  - Start from [`roadmap/w3torus.py`](roadmap/w3torus.py), which keeps the whole of $J$ and the degree-1 line $L_\infty$.
  - Give split triangles a well-ordered type, as for (L).
- **Done when** a checked reduction exists for $\mathbb Z$, then for $\mathbb Z/2\times\mathbb Z$.

### 3.4 After t-degree 2

- **Gen₂**, the degree reduction from t-degree 3 to 2.
  - This is where the difference between genus 0 and genus 1 must first appear, so an obstruction to the conjecture would show up here first.
  - At t-degree 3 the local model is not a functor of the torus. The additive identity in [W3.md §6.3](roadmap/W3.md#63-t-degree-3-over-mathbb-f_3) shows why.
- **W2 at t-degree 3.** This tests whether the weight-2 template survives a degree step.
- **Track C, rank 3.**
  - Decide whether the two non-product pieces of Wendt's $\mathrm{GL}_3$ spectral sequence have weight-2 image ([trackC.md](roadmap/trackC.md)).
  - Calibrate on $K_2$ first.
- **The Campaign 23 identity**, sought as an identity centred at one irreducible point ([W3.md §8](roadmap/W3.md#8-next-steps), item 2).

### 3.5 Housekeeping left from Phase 0 of the plan

- **0.1.** Record the KRS statements used, with page numbers, in `claims.json` as dependencies.
- **0.2.** Pin one Encabulator 2 commit for both the CI audit and the `encabulator-linear` build.
- **0.3.** Withdraw the novelty claim of Theorem A, which is KRS Ex. 10.8 ([PLAN.md §6](roadmap/PLAN.md#phase-0--foundations-s-now)). This changes a public claim, so it needs the owner's approval.

## 4. Decisions that belong to the owner

Do not act on these without the owner's explicit go-ahead:
- **Contacting authors.** Writing to Kupers, Rudenko and Sierra (they plan to treat Remark 10.10 themselves), or to Knudson or Wendt about Track C. Drafts are fine. Sending is not.
- **Public claims.** Withdrawing or adding a novelty claim, and adding the roadmap results to `claims.json`. Today `claims.json` (77 claims) holds no roadmap results; they live in the roadmap write-ups.
- **Publication.** Releasing a preprint or a new version of [paper/weight-two.pdf](paper/weight-two.pdf).

## 5. Set up and check everything

Python 3.12, as in CI (3.13 also works). The exact versions are pinned in [.github/workflows/research.yml](.github/workflows/research.yml).

```bash
python3 -m venv .venv
```

```bash
.venv/bin/python -m pip install sympy==1.14.0 mpmath==1.3.0 python-flint==0.9.0
```

SciPy is optional. Only `w3z.py lp` needs it.

```bash
.venv/bin/python -m pip install scipy
```

What CI runs on every push, in order (about 5 minutes):

```bash
python3 -IB tests/audit_claims.py && python3 -IB tests/test_workspace.py && python3 -IB tests/test_roadmap.py && python3 -IB tests/test_links.py
```

```bash
.venv/bin/python -B verify.py --enumerate
```

```bash
.venv/bin/python -B tests/test_plan.py
```

```bash
git diff --exit-code
```

The evidence audit needs the [Encabulator 2](https://github.com/HMarcusWH/Riemann-Encabulator-2) checkers at the commit pinned in CI:

```bash
git clone https://github.com/HMarcusWH/Riemann-Encabulator-2 engine && git -C engine checkout d05262c66bb6525f1c23d316ee22e18258df5a24
```

```bash
python3 -IB tests/audit_evidence.py --engine engine --python-only --require-recheck && python3 -IB tests/test_evidence.py engine
```

Longer checks that are not in CI:
- `.venv/bin/python -B roadmap/w3tables.py` recomputes every W3 table (about 90 minutes).
- `.venv/bin/python -B roadmap/w3z.py window 11` takes about 50 seconds.
- `.venv/bin/python -B roadmap/w3ring.py 3 4 5 6 7 8 2,2 2,4 3,3 2,2,2 2,6` takes a few minutes.
- Fresh certificates need the `encabulator-linear` binary; see [ENCABULATOR.md](ENCABULATOR.md#run-now).

## 6. Where things are

| Path | What |
|---|---|
| `roadmap/` | The December 2026 plan and its rungs. Each write-up ends with its reproduction commands |
| `roadmap/specialization/` | Track S: strata, certificates, completeness checks |
| `roadmap/w2*.py`, `weight2*.py` | Rung W2 |
| `roadmap/w3*.py` | Rung W3. `w3local.py` (local problem), `w3torus.py` (torus model with all of $J$), `w3ring.py` (edge and invariant models), `w3z.py` (the proof for $\mathbb Z$ and its search tools), `w3tables.py` (every table) |
| `roadmap/evidence/` | Stored evidence. `registry.json` lists certificates by digest; `w3-tables.json` holds the W3 tables |
| `campaign2/`–`campaign22/` | Earlier campaigns, kept as history. Campaign 22 is the pilot that the plan builds on |
| `claims.json`, `obstruction-registry.json`, `dependency-graph.md` | The audited claim graph, checked by `tests/audit_claims.py` |
| `lean/`, `proofs/` | Lean sources and written proofs from the campaigns |
| `final-report.md` | The main research document. §25 covers the plan's results |
| `paper/` | The status paper (PDF) |
| `tests/` | CI checks. `test_plan.py` covers the plan's scripts; `test_links.py` checks every relative link |

## 7. Lessons that cost time

- **Normalize square points.** A square point $\{a,a\}$ has $1_X=2e_a$. When you turn a function on $A^3$ back into edges, divide each coefficient by $\mathrm{mult}(X)\cdot\mathrm{mult}(Y)$. Missing this made $\tilde\Delta$ look outside the span of the relations ([`w3z.py`](roadmap/w3z.py) `fn_to_edges`).
- **Windows create false gaps.** A kernel element on a window may need relations whose points leave the window. Take relations from a wider window than the kernel, or test membership without restricting configurations to the window.
- **A modular rank can only overstate a gap.** A modular gap of 0 is exact once $JS=0$ has been checked exactly. A nonzero modular gap needs an exact recheck.
- **Restrict a statement to the groups that occur.** (L) fails for $\mathbb Z/3$ and (S$_T$) fails for $\mathbb Z/4$, $\mathbb Z/6$, $\mathbb Z/8$. Neither failure matters, because the torsion of $A_P$ is exactly $\mathbb Z/2$ for the fields in question. State each result for the groups that occur.
- **Searches find the lemmas; proofs need families.** Search with `tops` and `lp` over small boxes, read off parametric families by hand, then prove that each family has a single top edge. A long run of gap-0 results is not a proof ([PLAN.md §4](roadmap/PLAN.md#4-what-encabulator-2-can-and-cannot-do-here), "The rule").
- **Pin exact library versions.** python-flint 0.9.0 is required. The system Python may lack it, so run scripts with `.venv/bin/python`.

## 8. Sources

The literature is listed, with what was read and how, in [PLAN.md §1](roadmap/PLAN.md#1-what-i-checked-on-25-december-2026) and [§10](roadmap/PLAN.md#10-references). The essential ones:
- [KRS, arXiv 2606.23863](https://arxiv.org/abs/2606.23863): the reformulation and the relations (39)–(41).
- [Rudenko, arXiv 1511.00520](https://arxiv.org/abs/1511.00520): the degree filtration that the method imitates.
- [Knudson, arXiv math/9809173](https://arxiv.org/abs/math/9809173) and [Wendt, arXiv 1501.02613](https://arxiv.org/abs/1501.02613): Track C.

PDFs of papers are not stored in the repository, for copyright reasons. Fetch them from arXiv.
