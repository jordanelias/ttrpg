# Common brief — premise-check of one slice of Valoria workplan v15

You are one reader in a nine-slice premise check of `/home/user/ttrpg/workplans/valoria_workplan_v15.md`
(660 lines; a PLAN, grade `paper`; no falsifier in it has been run). Your slice and line range are in your
prompt. Method: `/home/user/ttrpg/skills/premise-check/SKILL.md` — READ IT IN FULL FIRST, then follow it.
Project rules: `/home/user/ttrpg/CLAUDE.md` (0.05 prose is not a mechanism; 0.1 pt 2-3 an assertion must be
able to observe the failure it excludes, an absence is a claim that needs a run; 0.2 done means it runs).

## Scope and prohibitions (hard)
- READ-ONLY on the repository. No edit, no commit, no `git add`, no hole-register row, no new file anywhere
  under /home/user/ttrpg. The user's CLAUDE.md bans audit directories. Your only writes: scratch scripts and
  your report, both under /tmp/claude-0/s/289966943522/scratchpad/ (use the scratch/ subfolder for scripts,
  put your report at the path in your prompt). I will run `git status` afterwards.
- Scope is SLICE (skill table): the boundary is your slice's card. Do not widen to other slices; one line
  "outside this slice" per stray finding, no more. One round: do not audit your own findings in a second pass.
- NO MANUFACTURED FINDINGS. A finding is a thing you observed (file:line, or a command and its output). If a
  slice or batch holds, say "holds" and what you checked. Do not propose what a ruling already overruled
  (plan §7 and §1.5 list rulings; CLAUDE.md names Jordan's). Tuned values are Jordan's; "too strong" is not a finding.
- Tag your own assumptions `[ASSUMPTION: ...]`; say which numbers you re-ran yourself and which you only read.

## Machine
4 cores shared by ~11 concurrent readers. `cd /home/user/ttrpg`; `PYTHONHASHSEED=0`; prefix long runs with `nice`.
Prefer fast fixtures (`engine/season/harness/probes.tiny_world`, `governance_spine.build`, hand-built acts; recipes
in the skill's STEP 4). A shipped-realm run (`build_realm`/`aperture`) takes 1-2 minutes per seed under load: use
the SHARED BASELINE first, `/tmp/claude-0/s/289966943522/scratchpad/baseline/` (aperture 2 and 4 seasons, seeds
0 1 2; may still be filling in: check the file ends with its summary). Do not re-run it. If you need one more
realm run, make it ONE seed, two seasons, in the background (`run_in_background`), own output file in
scratchpad/baseline_<yourslice>_*.txt. Never run the whole pytest suite; run single test files only when a
test is itself your evidence. The repo clone is shallow but `81e389745` is present: a plan pointer
`FORK:81e389745:workplans/<file>#<handle>` is read with `git show 81e389745:workplans/<file>` (grep the handle).

## What to produce — two layers
LAYER A, the slice as a premise (skill STEPS 0-7, SLICE scope).
 - PREMISE = Jordan's `statement:` for the requirement (verbatim; `engine/season/requirements.yaml`, read the
   statement lines and your row's conjunct texts ONLY after O is written) and the plan's slice Outcome sentence
   (given in your prompt, verbatim). They are two claims: the requirement, and the plan's account of delivering it.
 - ORDER (this is the skill's blind-prediction rule): (1) from your prompt's premise sentences ALONE, write the
   link chain (STEP 1) and the ordinary account O (STEP 2, classes E1-E12 where they apply) into your report file
   BEFORE you open the plan's card, any evidence/ file, a HANDOFF, the hole register or any code. (2) Only then read the
   card, plan §1 and §2, the evidence/2026-12-14-state-of-the-union/ premise_*.md files for your subsystem, HANDOFF
   lanes, hole_register rows the card cites: that is N (STEP 2b). (3) Locate owners (STEP 3) at call sites. (4) Run (STEP 4).
 - Verdict per link with depth EXECUTES / FORMS / FIRES, cause class, `file:line`, the reproducing command.
   The thing under test is TODAY'S CODE against the premise: which links already hold, where is the FIRST BREAK on each chain
   and each independent branch (links behind a break are UNREACHED).
LAYER B, does the plan's slice reach the break (this is what the user asked: "premise check each slice, then specific batches").
 B1. For each first break (and each INERT/ASSERTED link): name the plan position (handle) that owns the repair, or write
     `NO POSITION OWNS IT`. Also list any position of the slice whose subject is not on any broken link (idle work for this premise).
 B2. For each realm falsifier and control arm on the card: (i) does the thing it reads exist and print what the plan says
     (command runs; setting/field exists in `engine/season/data/fixtures.py`; instrument prints that column)? (ii) can it observe
     the failure it excludes (CLAUDE 0.1 pt 2), is the control arm a real control (identical by construction? then a fake control, CLAUDE 7)?
     (iii) re-run or re-read the plan's "today" numbers that you can (e.g. 48% oblige, 0 strands, stance.moved 0): state confirmed/different/not reproducible.
 B3. BATCHES: for each handle group (table row) in your card's position table, read its text (`git show 81e389745:...`) and check,
     one table row each: handle | plain premise of the batch | owner file/function exists at its call site? | its GATE/DEPENDS resolves
     to something still placed (not deferred or cut in plan §6; not `[ENTRY]`-undefined) | would it, as written, move your slice's realm
     line (or a conjunct)? | verdict (holds / departs / inert / unreachable / cannot-tell) + one reason. Read-only reading is enough for
     most rows: say the depth ("read only" or "ran X"). Run where a small run decides. Do not skip rows silently: if too many, group them and say so.
 B4. Plan-internal defects you can SHOW: a handle cited but absent in FORK:81e389745; an owner function that does not exist; two positions that
     edit one function; a falsifier whose control arm setting does not exist; a gate that depends on a deferred item; a count that does not add up.
     Each with the grep that shows it.
 Closing line of the report: a one-sentence verdict for the slice: "the premise holds / holds to link k then breaks / does not hold" at its depth, and
 whether v15's card would, if built as written, repair the break (reaches / partly / does not reach / cannot tell).

## Report format and final message
Report file: markdown, <= ~300 lines, sections: Verdict (first sentence) · Frame (premise, links, scope) · O (written first) · N (short) ·
Link table (Layer A) · Reach table (B1) · Falsifier check (B2) · Batch table (B3) · Plan-internal defects (B4) · Play-back (3-6 plain sentences
of what the running code does for this premise) · Tags ([ASSUMPTION]/[GAP]/[CONFIDENCE]/[NULL]) · Ran/not-ran list.
Your FINAL MESSAGE (what I read): <= 35 lines: the verdict sentence, the 3-6 worst findings (file:line + command), reach verdict,
the report path, anything you could not do and why. Canadian English; plain words; no flattery.

## Orientation added by Jordan (mid-session): what the nine are for
The nine slices correspond one to one to the nine requirements (THE NINE), and the nine requirements exist to
create a fully NERS-compliant emergent narrative videogame (definitions: CLAUDE.md 0.06; method: skills/ners/SKILL.md;
NERS is the cut test, not your task). So a premise that "holds" on a mechanical count but does nothing a player or the
narrative could see is not a pass. Add ONE column to your Layer A link table, "bears on": for each first break or
INERT/ASSERTED link, which of N / E / R / S (0.06's own wording, e.g. "emergent narrative without player involvement",
"calculations consistent in methodology") it bears on, or "none". Do not run a NERS pass; do not score E on its own.
