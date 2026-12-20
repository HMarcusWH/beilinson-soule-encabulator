# Research log (chronological, including errors)

1. **Install.** Ran the full installer: 121/121 self-tests. The MCP server attached to this session
   is the repo's base build (native and Lean backends off). The full install's Lean 4.35.0 binary
   was used directly.
2. **First reply (error).** Called Q(t) "unproven". This is corrected in P0 / C-CORR-1.
3. **Literature.** Fetched Kahn, Déglise and Levine; extracted text with pdftotext; quoted the key
   statements in literature.md. Kahn's 1996 Bass ⇒ BS preprint was not read.
4. **Theorem A**, from the observation that weight-2 residues have weight 1.
5. **Theorem H** (curve reduction), then the Lean skeleton. The first compile failed because core
   Lean has no `Nat.iterate`; fixed by defining a local iterate. Lean then printed only the axioms
   `propext` and `Quot.sound`.
6. **Countermodels** in Lean (`trivialModel`, `fakeModel`).
7. **Engine exclusion queries** E1–E4. E3 initially returned BUSY and was resubmitted unchanged.
8. **Dévissage engine.** The first run truncated the degree window: CURVE steps read degree p−2 one
   level down, so FG3 stayed "open" even under full assumptions. The explanation function also
   recursed into δ ≤ 0. Both are fixed: window widened by 2·DMAX, and base cases are checked at any
   degree. The rerun results are the ones recorded.
9. **Exclusion principles** X1–X5. Route C notes.
10. **Claim registry and audit.** 41 claims; listing which "unconditional" claims rest on unverified
    citations (I-GY, I-HI, I-DEC, I-CAN, I-TR).
11. **P2 draft error.** It contained a false sentence claiming Lean had caught an indexing error in
    an earlier draft. That did not happen; the sentence was replaced with the actual history (item 8).
12. **Round 7 (stacked engine campaign).** Ran S0–S2b with discover_quotient, feeding each verdict back as the next layer; derived Lemma R and X6; recognized S2 forced verdicts as circular; stack reached a fixed point (OB-8).
13. **Round 8 (campaign 2).**
    - Replayed S0–S2b with identical hashes.
    - Built the typed operator library and the quotient families Q0–Q5, and ran the exhaustive word
      search, the strategy grid (6 modes × 5 policies), the word-sum identities, the Campaign A–F
      controls and the adaptive exclusion loop.
    - New results: Prop SA, Prop K (with the Mordell–Weil control), Prop F, X7, X8, D1/D2, A-CORR and
      C-B1. The fixed point is unchanged; OB-9 and OB-10 were added.
    - Discrepancies found and handled:
      - knowledge written from a short-word run is rejected on reuse; only long-word quotient-auto
        knowledge is admitted;
      - the `research` policy refuses observables;
      - a loop status was relabelled from REFUTED to CIRCULAR, because "weight separation" is circular
        as a hypothesis, not refuted;
      - two word-sum weight vectors were wrong in the first draft (the Frobenius middle words were
        double-counted, and a comment on the res∘cor word order was wrong). They were caught before
        any run was recorded as final.

## Campaign 3 (2026-12-20)

- SA-2 correction (user's swap counterexample), classify_word, SA*, Lean BSLinear.lean (axiom-free); Encabulator discover/check records.
- Relation generator: controls close with justified minimal sets; OB-1 fixed point, closing sets need CIRCULAR injectivity.
- Cycle engine (Singular): conventions fixed (tau = t/(t-1)); bugs fixed on the way: empty faces (dim -1) flagged inadmissible, integer division in point generators, double library loading.
- K2 lab: blind 0/13; lambda-guided 7/8 B and 3/5 C with verified certificates; stage-2 escalation did not resolve (3,3), (6,7), (2/3,5); symbolic Totaro formulas.
- E lab: bare-parameter families inadmissible (face s=u=infinity); fractional-linear parametrisation admissible; single-coordinate parameters degenerate; E32 30+15 cycles, dd=0, ker D4 = 0.
- Prop K and novelty audit (campaign3/literature-audit.md).
