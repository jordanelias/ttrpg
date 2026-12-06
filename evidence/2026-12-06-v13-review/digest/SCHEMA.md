# FINDINGS REGISTER — schema (one JSON object per line, UTF-8, file digest/<category>.jsonl)
Required fields (strings unless noted; null only where stated):
- id: "<CAT>-<NNN>" unique across the register (CAT from the category list); stable once written.
- cat: one of CHOOSER, GOVERN, WAR, SOCIAL, EPISTEMIC, COMBAT, ECONOMY, SEAMS, PLAN, HYGIENE, SWITCHES, EMERGENCE
- title: <=120 chars, the finding as a claim.
- kind: one of DEFECT (something is broken/missing), DEAD (code/data nothing reads), ARBITRARY (a decision/outcome made on nothing), UNREACHED (no run reaches it), MISOWNED (second owner/wrong owner/layer), STALE (text/row out of date), PLAN-DEFECT (the plan's text/gate/edge is wrong), HOLDS (checked and sound — recorded so it is not re-raised), CONFLICT (two sources disagree; see conflicts), GAP (a premise/conjunct/chain with no carrier)
- subsystem: one of governance, social, epistemics, fieldwork, combat, massbattle, settlements, worldclock, chooser, seams, characters, plan, harness
- scale: list of slice|subsystem|cross|engine
- premise: premise/conjunct ids it touches (list; e.g. "A1.P2", "R-04.a", "K1-1", "NERS:R")
- ners: list of N|E|R|S criteria it breaks or (for HOLDS) satisfies; null if not applicable
- evidence: object {grade: RAN|FULL|PARTIAL|GREP|CLAIM, cites: [ "file:line" | "cmd: ..." ], seeds: "0-2"|null, seasons: int|null, control: bool}
- sources: list of "<scratch file>:<row id or heading>" that state it (all of them: dedupe merges sources)
- verified_by: list of critic/verifier rulings, each "KS-A:CONFIRMED" | "K2:KILLED" | "V1:WRONG" ... ([] if none)
- status: one of OPEN, KILLED (a critic overturned it with evidence — keep the row, with killed_by), NARROWED, SUPERSEDED
- owner: single repo file path that should own the fix or the fact (null for HOLDS)
- layer: 0|1|2 and the 04 row if known (e.g. "2; 04 §A.2 decision/"), "1-amend" if the fix needs a Layer-1 amendment (Jordan ratifies)
- fix: {form: CLOSE|DATA|CUT|REUSE|NEW|NONE, text: <=400 chars, est_lines: int|null, grounded: bool}
- carrier: plan positions that carry it today (list; [] = none) — verified by grep of workplans/ at HEAD of the PR branch
- dependencies: list of finding ids that must land first
- saliency: RETAIN|IMPROVE|EDIT|CULL|n/a
- needs_jordan: bool (only a live design choice or an overwrite of ratified canon; Layer-1 amendment; content values such as how often wars start)
- notes: <=300 chars (optional; null ok)
CONFLICT rows additionally: conflicts: list of {source, claim, evidence} (two or more); adjudicated: null until Fable rules.
Rules: one finding per row (atomic); dedupe by (owner, symbol/site, claim) — merge sources; never drop a KILLED row; evidence grade is the BEST grade any source achieved for the claim, and `verified_by` lists critic outcomes separately; HOLDS rows for what was checked and sound; a finding with grade GREP or CLAIM only must carry needs_verification: true (extra bool field, default false).
