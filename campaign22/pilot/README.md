# Encabulator trilogarithm pilot

A finite experiment for [Campaigns 22–26](../PLAN.md). See the [follow-up search](../README.md) for the four-column witness. The output shows why keeping the alphabet fixed can lose a formal identity. No claim is made for all rational functions.

## Fast independent check

With Python 3.12 and SymPy 1.14.0, run the following in this directory with assertions enabled.

~~~sh
python3 -B check_lift.py
~~~

This path needs neither GitHub nor Encabulator. It parses the stored rational expressions, rebuilds both matrices from the 177 parameter lists using SymPy's rational function field, forms the full antisymmetric tensor by factorization, recomputes the ranks and checks the dual, the recovered target and all 54 exterior rows. Deleting a specified used term must break cancellation. It verifies the recorded lists. It does not enumerate the search space.

## Full replay

The replay uses the [Campaign 6 engine](../../campaign6/engine.py) in this checkout. Use Python 3.12, SymPy 1.14.0 and python-flint 0.9.0.

~~~sh
sha256sum -c SHA256SUMS
python3 -B pilot.py ../..
~~~

The full replay independently recomputes the sets of arguments, identifies inverses, enumerates permitted relations, rebuilds tensors, solves the lifted systems and checks all frozen native records. It needs no network and no RE2 installation. The last line should report 115 distinct native requests. Output columns after the label are the number of symbols, full tensor rank, full kernel dimension, three-term rank, combined relation rank, relative tensor rank and full gap.

To generate fresh records, work in a disposable copy. Follow the [Campaign 21 native setup](https://github.com/HMarcusWH/beilinson-soule-encabulator/blob/3688f64e4113795bfa770a93630d110b594e26ab/campaign21/README.md) with [RE2 at a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2). Expose SymPy and python-flint to the interpreter and set ENC to its .mcp-local directory. Generation replaces evidence.json.

~~~sh
"$ENC/venv/bin/python" -B pilot.py ../.. --generate
~~~

## What to inspect

* evidence.json uses zero-based row and column numbers. A sparse vector is a list of index and exact rational coefficient pairs. The symbols and relations arrays give the row order and the generating parameters of each column.
* In the wide4 case, checks[0] gives the 26-symbol target and the two-coordinate functional dual_relative. It annihilates all listed columns and all available x-independent symbols. The lift object uses the extended row order and records a 34-column solution.
* The generator uses only primitive signed products of the listed factors with bounded total degree for numerator, denominator and difference. It works modulo the constant [1] and even inversion. The full tensor is computed before removing rows for the separate relative test. The scope excludes general rational content. In particular every new argument of a listed relation must lie in the test set or equal 1, even if a more general identity would cancel unlisted terms internally.
* The columns implement [Kupers–Rudenko–Sierra §7.3.1, formulas (39)–(41)](https://arxiv.org/pdf/2606.23863#page=80). See the [plan](../PLAN.md) for the proof obligations beyond these finite checks.
