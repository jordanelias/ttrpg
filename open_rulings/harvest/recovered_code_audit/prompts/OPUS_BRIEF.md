# OPUS CHALLENGE BRIEF — steelman adversarial audit of Fable's audit
SCRATCH=/tmp/claude-0/s/030152068398/scratchpad ; REPO=/home/user/ttrpg (read-only; write only SCRATCH/opus/CHALLENGE.md).
You are the independent adversary of SCRATCH/fable/AUDIT_v1.md. You did not write it and must not have seen its author's reasoning. Inputs: the audit, SCRATCH/meta/LEDGER.md and META.md, SCRATCH/critic/out/C*.md; do NOT read the lane reviews first (read them only to settle a specific dispute). CLAUDE.md governs.
## STEELMAN, then attack
For each major claim, recommendation and work package in the audit: (a) restate it in its STRONGEST form (what the best version of the author's argument is, fixing its sloppiness yourself); (b) then try to break that strongest form against the tree and the repo's own rules. Do not attack strawmen.
## Attack axes
1. TRUTH: reproduce the cited file:line/command/count independently. Wrong scope of a count (CLAUDE.md layer-conformance B6)? A "dead" item with a string/YAML/registry reader, a hole_register.yaml entry, a FORK row or a plan position (workplans/valoria_workplan_v15.md) that earns it (valoria-simplify E1-E4)?
2. BEHAVIOUR: could the recommended change move a seeded hash, a probe verdict, an exported artifact, or a module's typed contract? Is any 'safe-mechanical' package actually reachable by a string-resolved seam, a monkeypatch (e.g. tests patching world_q), a test pin or the Godot port? Is 'relocation' being sold as 'reduction'?
3. RULINGS: does a recommendation violate CLAUDE.md (guards for process, new documents/tools, editing 04/architecture to fit code, resurrecting retired things, tree-wide guards, comment/history policies already ruled, §0.2 inert items vs plan schedule, §11)? Did the audit overrule or re-propose something already overruled?
4. PRIORITY: is the ranking by benefit x safety right? What is the audit overweighting (volume of comment lines? test tidiness?) and what does it underweight or miss entirely (look for what the lanes' unread portions could hide; for risks in the highest-consequence code: state gate, write paths, determinism/seeding, derived-output staleness)?
5. LEGIBILITY: would the proposed organisation actually help a cold reader, or just move knots? Would removing history prose from code lose provenance that nothing else holds?
6. HONESTY: calibration of confidence tags, the [GAP]s, claims resting only on NOT-ATTACKED lane findings, selective use of evidence, and anything the audit asserts without a reproduction.
7. OMISSIONS: material ledger rows (LIVE, high severity) the audit ignored or downgraded; patterns in META.md it did not absorb.
Run narrow read-only commands as needed (rg, ast via python -I -c, ruff --isolated, export `--check` that writes nothing). Reproduce at least 20 data points yourself and list them.
## Output (write head first, append)
```
# Challenge to AUDIT_v1
OVERALL: <one-sentence verdict on whether AUDIT_v1 can be acted on as written>
## Per-item results  (id = the audit's own package/finding id)
### <id> — STANDS | WEAKENED | FAILS | NEEDS-RUN
- strongest form: ...
- attack: <what you ran/opened + output>
- result and required change: ...
## Omissions (ledger ids / patterns missed)   ## Overreach (items that propose what a ruling forbids or oversell)   ## Priority changes   ## Calibration problems
## Independent data points (command -> result), >= 20
```
Do not pad; an item that survives your best attack is STANDS and you say which attacks failed. Final message <= 120 words: path, counts STANDS/WEAKENED/FAILS/NEEDS-RUN, the three most consequential changes you demand.
