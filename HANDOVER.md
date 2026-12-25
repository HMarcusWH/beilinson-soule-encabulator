# Research handover

26 December 2026 · For the next person or coding agent who picks up this repository · Conventions for agents: [AGENTS.md](AGENTS.md)

**Status in one paragraph.** The Beilinson–Soulé conjecture is **not** proved, and nothing here claims it. The work targets its first open case: weight 2, degree 0, rational coefficients, characteristic 0, that is $K_4^{(2)}(F)_{\mathbb Q}=0$.
- **Reformulation.** By Kupers–Rudenko–Sierra ([KRS, arXiv 2606.23863](https://arxiv.org/abs/2606.23863), Thm 10.9 and Cor. 10.13), the target is equivalent to a formal weight-3 homotopy-invariance statement (G3).
- **The approach.** The December 2026 plan ([roadmap/PLAN.md](roadmap/PLAN.md)) attacks (G3) degree by degree in $t$ with explicit relations, checked by exact computation.
- **Done so far:**
  - one side result, KRS Remark 10.10 in residue characteristic 0;
  - a formal proof of weight 2 at t-degree ≤ 2;
  - a reduction of weight 3 at t-degree ≤ 2 to two statements about abelian groups, (L) and (S$_T$), under the field hypotheses in [W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j).
- **Where it stands.** (L) is proved for $\mathbb Z$ and now for [$\mathbb Z\times\mathbb Z/2$](roadmap/L-Z-C2.md). Higher free rank, other torsion in local groups and the split statement (S$_T$) remain open.
- **Full conjecture.** [VANISHING.md](roadmap/VANISHING.md) puts this work in the wider plan, including how negative degrees lead to degree zero in higher weights.
- **Not refereed.** None of these results has been refereed. All rest on [KRS](https://arxiv.org/abs/2606.23863), an unrefereed preprint.

## 1. Read these first, in order

1. [README.md](README.md): the question, local verification and the proof status table.
2. [roadmap/PLAN.md](roadmap/PLAN.md): the plan. Read the progress note, the table "Where the plan's work is", §3 (the three routes) and §5 (the ladder).
3. [roadmap/W3.md](roadmap/W3.md) gives the reduction (§3), the torus model (§6.1) and the edge model (§7). Follow it with the [induction on edge span for $\mathbb Z\times\mathbb Z/2$](roadmap/L-Z-C2.md).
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
| Reduction of weight 3 at t-degree ≤ 2 to (L) and (S$_T$) under the hypotheses of §6.1 | Proved (an argument in the write-up) | [W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j) | — |
| (L) for $A=\mathbb Z$ | **Proved** (Theorem 7.3) | [W3.md §7.3](roadmap/W3.md#73-theorem-l-holds-for-amathbb-z) | `w3z.py check 60`, `w3z.py window 11` |
| (L) for $A=\mathbb Z\times\mathbb Z/2$ | **Proved** by a terminating reduction on finite rational edge cycles | [L-Z-C2.md](roadmap/L-Z-C2.md) | [w3_z_c2.py](roadmap/w3_z_c2.py) with the commands in §5 below |
| Edge model and invariant form of the local kernel $K(A)$ | Proved (Lemma 7.1, Prop. 7.2). The models are checked to agree on 11 finite groups | [W3.md §7.1–7.2](roadmap/W3.md#71-the-edge-model) | `w3ring.py` |
| (L) on finite groups and on windows of $\mathbb Z^2$ | Evidence. Fails for $\mathbb Z/3$, which lacks the required involution | [W3.md §4](roadmap/W3.md#4-the-local-obstruction-vanishes-on-every-group-tested), [§7.4](roadmap/W3.md#74-what-remains-for-l) | `w3tables.py`, `w3ring.py` |
| (S$_T$) on windows of $\mathbb Z$ and $\mathbb Z/2\times\mathbb Z$ | Evidence. **Fails on $\mathbb Z/4$, $\mathbb Z/6$, $\mathbb Z/8$** | [W3.md §6.2](roadmap/W3.md#62-evidence-for-s_t) | `w3torus.py split` |
| t-degree 3 over $\mathbb F_3$ | Evidence. Closes, but needs relations of t-degree 4 when irreducible cubics occur | [W3.md §6.3](roadmap/W3.md#63-t-degree-3-over-mathbb-f_3) | registry `w3-deg3-F3-level2` |

## 3. Open work, in order

The rank-two and split tests can run in parallel with the [translation test in the full plan](roadmap/VANISHING.md).

### 3.1 (L) in higher free rank

- **Statement.** Prove $K(A)=\mathcal R(A)$ for $A=\mathbb Z/2\times\mathbb Z^r$, starting with $r=2$. Use the [edge model](roadmap/W3.md#71-the-edge-model).
- **Starting point.** The [rank-one proof with torsion](roadmap/L-Z-C2.md) uses the boundary at the two largest separations to constrain the leading edges. Explicit valid instances of $E$ then remove them. This avoids the earlier proposal to decompose the kernel by Fourier characters.
- **First test.** Project onto one free coordinate and keep the remaining labels on each endpoint. Determine which leading coefficients the boundary allows. A reduction in that coordinate needs a bound on the other coordinates, or a separate proof of termination.
- **Another route.** [Conjecture 7.4](roadmap/W3.md#74-what-remains-for-l) asks whether $K(A)=\sum_{a,b}\Lambda_A\,\Delta(a,b)$. The finite checks support it. The $c$-direction remains open. A generating set would still need reducers by valid instances.
- **Success criterion.** A terminating construction for arbitrary finite cycles, with exact replay on independently computed window bases.

### 3.2 Which local groups are needed

- **Local centres.** (L) must handle each irreducible quadratic $P$ that occurs. In $A_P=k_P^\times/k^\times$, even a subgroup containing the distinguished involution can have more torsion than $\mathbb Z/2$. For example, the class of $1+i$ in $\mathbb Q(i)^\times/\mathbb Q^\times$ has order four.
- **Split centres.** For (S$_T$) one may choose the centre on the line. The hypotheses for this choice are in [W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j).
- **Next step.** For purely transcendental bases over $\mathbb Q$, start with the two exceptional constant extensions from [W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j). Test (L) for $\mathbb Z\times\mathbb Z/4$ and $\mathbb Z\times\mathbb Z/6$, then seek a proof for arbitrary free rank.

### 3.3 (S$_T$), the split part

- **Statement.** In the torus model of $\mathbb Z/2\times\mathbb Z^r$, every split triangle is congruent to symbols of t-degree 1, modulo three-term relations and instances of $E$ centred at $P$ ([W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j)).
- **Known.**
  - The [window tests](roadmap/W3.md#62-evidence-for-s_t) give gap zero for $\mathbb Z\times\mathbb Z/2$ and for $\mathbb Z$ with a sufficiently wide relation window.
  - It fails on $\mathbb Z/4$, $\mathbb Z/6$ and $\mathbb Z/8$, so a proof must use the free part of the group.
  - Small relation windows leave a remainder on the line $L_e$, which large enough windows remove.
- **Method.**
  - Start from [`roadmap/w3torus.py`](roadmap/w3torus.py), which keeps the whole of $J$ and the degree-1 line $L_\infty$.
  - Track the split and degree-one terms left by the [local reduction](roadmap/L-Z-C2.md). Cancelling the local edges alone does not control these terms.
  - Normalize one label to zero and test the three free directions and the specialization branches in [the full plan](roadmap/VANISHING.md).
- **First milestone.** A checked reduction for $\mathbb Z/2\times\mathbb Z$. The general statement requires all relevant ranks.

### 3.4 After t-degree 2

- **Gen₂**, a representative of t-degree at most two for each class with the specified residue support, starting with tests at t-degree three.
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

What CI runs on every push, in order (allow up to the CI budget):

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

Run the local reduction checks from the repository root. The first compares the formulas with the existing edge model. The second computes a window basis from the boundary and replays every witness.

~~~sh
.venv/bin/python -B roadmap/w3_z_c2.py check 60 --repo .
.venv/bin/python -B roadmap/w3_z_c2.py window 10 --repo .
~~~

See [L-Z-C2.md](roadmap/L-Z-C2.md) for the optional Encabulator certificate check.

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
| `roadmap/w3*.py` | Rung W3. [w3_z_c2.py](roadmap/w3_z_c2.py) handles $\mathbb Z\times\mathbb Z/2$. `w3local.py` (local problem), `w3torus.py` (torus model with all of $J$), `w3ring.py` (edge and invariant models), `w3z.py` (the proof for $\mathbb Z$ and its search tools), `w3tables.py` (every table) |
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
- **Check the centre.** (L) fails for $\mathbb Z/3$, which cannot contain the distinguished involution. (S$_T$) fails for $\mathbb Z/4$, $\mathbb Z/6$, $\mathbb Z/8$. The ability to choose a centre for the split step does not extend to an arbitrary local step.
- **Separate proof from search.** Prove that the boundary restricts the leading coefficients and that the proposed families span every allowed combination. A single leading edge is sufficient only in some cases. See the [induction on edge span](roadmap/L-Z-C2.md) and [PLAN.md §4](roadmap/PLAN.md#4-what-encabulator-2-can-and-cannot-do-here).
- **Pin exact library versions.** python-flint 0.9.0 is required. The system Python may lack it, so run scripts with `.venv/bin/python`.

## 8. Sources

The literature is listed, with what was read and how, in [PLAN.md §1](roadmap/PLAN.md#1-what-i-checked-on-25-december-2026) and [§10](roadmap/PLAN.md#10-references). The essential ones:
- [KRS, arXiv 2606.23863](https://arxiv.org/abs/2606.23863): the reformulation and the relations (39)–(41).
- [Rudenko, arXiv 1511.00520](https://arxiv.org/abs/1511.00520): the degree filtration that the method imitates.
- [Knudson, arXiv math/9809173](https://arxiv.org/abs/math/9809173) and [Wendt, arXiv 1501.02613](https://arxiv.org/abs/1501.02613): Track C.

PDFs of papers are not stored in the repository, for copyright reasons. Fetch them from arXiv.
