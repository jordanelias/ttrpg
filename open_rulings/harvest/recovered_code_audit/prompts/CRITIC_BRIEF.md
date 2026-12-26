# CRITIC BRIEF — antagonist pass over lane-review findings (read fully first)

SCRATCH = /tmp/claude-0/s/030152068398/scratchpad ; REPO = /home/user/ttrpg
Your input: SCRATCH/critic/in/<GROUP>.md — finding blocks produced by Sonnet lane reviewers. You have NOT seen their reasoning and must not look at SCRATCH/reviews/ (independence). You attack the FINDINGS against the working tree, not the reviewers.
Your output: SCRATCH/critic/out/<GROUP>.md (the only file you may write). READ-ONLY on the repo: no edits, no git writes, no formatter, no test suite. Narrow read commands (rg, grep, python -I -c using ast, ruff check --isolated, wc) are allowed; running `python tools/<x>.py --check` that writes nothing is allowed. Do not spawn subagents.
Write the output file's head first (STATUS: STARTED, GROUP) then append as you go; set STATUS: COMPLETE at the end.

## For EACH finding block, do all that apply, and record what you ran
1. FIDELITY — open every cited `file:line`. Does that line say what the finding quotes? Are counts right? (Re-run the count with the exact command, scoped as the finding states; B6: a count's scope is part of the claim.) Wrong line numbers with the right content = PARTLY (give the corrected line).
2. DEAD/UNUSED/DUPLICATE claims — try to FIND a use: rg the name as an identifier AND as a string, in *.py, *.yaml, *.yml, *.json, *.md under engine/ modules/ systems/ tools/ references/ tests/ .github/ .claude/ skills/ (this repo resolves seams by string: composition rows, `references/module_contracts.yaml`, verb tables, registries, `getattr`). Check `engine/season/hole_register.yaml` (inert-by-decision features) and `references/restructure_ledger.md` FORK rows. Resolve hits to enclosing `def`; a test-only caller does not count as use (CLAUDE.md valoria-simplify C5), but say so. For a DUP-OWNER: decide copy-of-one-fact vs lookalike with different meaning (diff the bodies).
3. LOGIC-BUG / ASYMMETRY / ERROR-HANDLING — read the code path; construct the failing input in words (or a read-only python -I -c if safe); decide whether the described failure can occur given callers.
4. LAYER-1 ROW claims — open `architecture/meta/04_CODE_ARCHITECTURE.md` (or holonic) at the cited § and confirm the quoted row is VERBATIM and says what the finding needs; check the grade (STRUCTURAL = cannot be typed; MECHANICAL = typed, a test/scan sees it; CONVENTION = no scan sees it).
5. Was the finding already RULED OUT? (CLAUDE.md rulings; CLAUDE.md §0 "do not propose a correction a ruling has overruled"; `.designs/`, `.audit/`, proposals are out of scope.)
6. STREAMLINE estimate — is the stated lines-removable plausible? Is behaviour-risk understated (could removal move a seeded hash / a registered module's behaviour)?

## Verdict vocabulary (one per finding)
CONFIRMED — the claim holds and you failed to break it (say what you tried).
PARTLY — core holds; correct the specifics (give corrected line/count/estimate).
REFUTED — the claim is false (give the search/command and its output that shows it).
UNVERIFIABLE-WITHOUT-A-RUN — cannot be settled statically; say what run would settle it.
Never CONFIRM by re-reading the finding's own evidence; independently reproduce at least one datum per finding. A critic that finds nothing wrong must name the attacks that failed. Do not pad, do not invent defects in findings that hold.

## Output format
```
# Critic <GROUP>
STATUS: COMPLETE
SUMMARY: n findings -> CONFIRMED a / PARTLY b / REFUTED c / UNVERIFIABLE d
## Verdicts
### <FINDING-ID> — <VERDICT>
- attacked: <what you ran/opened — commands, file:line>
- result: <1-3 lines; corrected figures if PARTLY; refuting output if REFUTED>
- adjusted: <corrected lines-removable / behaviour-risk, only if different>
## Cross-finding notes   (patterns in WHY findings failed, e.g. one reviewer systematically missed string-resolved readers)
```
Final message to the orchestrator: ≤ 100 words — path, the verdict counts, the two most consequential REFUTED/PARTLY.
