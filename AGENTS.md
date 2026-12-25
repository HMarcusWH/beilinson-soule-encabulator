# Working on this repository

For coding agents and new contributors. Start with [HANDOVER.md](HANDOVER.md): it says what is proved, what is open, and what to do next. Review guidance for outside readers is in [CONTRIBUTING.md](CONTRIBUTING.md).

## Run things this way

- **Python.** Use `.venv/bin/python -B`. It needs SymPy 1.14.0, mpmath 1.3.0 and python-flint 0.9.0, pinned in [.github/workflows/research.yml](.github/workflows/research.yml). The standard-library tests run with `python3 -IB`.
- **Before every commit**, run what CI runs:
  - `python3 -IB tests/audit_claims.py`, `tests/test_workspace.py`, `tests/test_roadmap.py` and `tests/test_links.py`;
  - `.venv/bin/python -B verify.py --enumerate`;
  - `.venv/bin/python -B tests/test_plan.py`;
  - `git diff --exit-code`, to confirm that no replay rewrote stored evidence.
- **Timing.** The CI job has a 12-minute limit. A new quick check in `tests/test_plan.py` should take seconds. Put long runs in a script's full mode and document them.

## Rules for results

- **Use the status words.**
  - *Proved*: a written proof, with its finite parts checked by computation.
  - *Evidence*: finite computations only.
  - *Open*: neither.

  Nothing here is refereed. Never write that the conjecture, or a rung of the plan, is proved when only evidence exists.
- **Make every number reproducible.** Each number in a write-up has a command next to it, or is stored with its command in `roadmap/evidence/`. Each script states in its docstring what it checks and how to run it.
- **Never rewrite stored evidence silently.** If a recomputation changes a stored file, find out why. If the change is intended, explain it in [research-log.md](research-log.md) and in the write-up.
- **Keep negative results.** When a test fails or a claim is corrected, record it where the claim was made, with the corrected numbers.
- **Report each new result in all of its places.** A new result goes into:
  - its write-up, such as `roadmap/W3.md`;
  - the progress note and Phase status in [roadmap/PLAN.md](roadmap/PLAN.md);
  - [final-report.md §25](final-report.md#25-the-december-2026-plan-tracks-s-c-and-rungs-w2-and-w3);
  - a dated entry in [research-log.md](research-log.md);
  - [README.md](README.md) and [CAMPAIGNS.md](CAMPAIGNS.md) if the headline changes;
  - [HANDOVER.md](HANDOVER.md) §2–3.
- **Links must resolve.** `tests/test_links.py` checks every relative link and heading anchor.

## Ask the owner first

- Before contacting any author, editor or outside person.
- Before changing `claims.json` or a novelty claim, or publishing a paper version.
- Before committing literature PDFs. These are never committed, for copyright reasons; link to arXiv instead.
- Before pushing to `main` directly. Work on a branch and merge through a pull request with green CI.

## Writing style

Follow the existing write-ups:
- short sentences;
- bulleted lists with a bold lead-in;
- tables for data;
- absolute dates;
- links to the exact section, theorem or page of every source used.

State the scope of every claim, such as which groups, fields or windows it covers.
