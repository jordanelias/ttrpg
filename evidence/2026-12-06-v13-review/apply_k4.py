import sys, re
from pathlib import Path
W = Path("/home/user/ttrpg/workplans")
P = lambda s: W / f"valoria_master_workplan_{s}.md"
B = "`"
fixes = [
 ("1", "v12_part43", "B40 waits for B39 (the old gate) and the finding is recorded.",
  "B40 waits for that batch (the old gate) and the finding is recorded; if it is B39, B39's `GATE: Batch B40-inst-scenarios` line is struck in the same commit and M5's all-nine re-read returns to B40's close (v12's placement), so no cycle forms."),
 ("2a", "v12_part43", "equal to B39's close (no case is built by `build_realm`)",
  "equal to the batch's open reading (no case is built by `build_realm`; v13: B39 closes after B40)"),
 ("2b", "v12_part43", "its hash equal to B39's reading", "its hash equal to the batch's open reading"),
 ("3a", "v12_part44", "(`reading @<B40 closing sha>`)", "(`reading @<B39 closing sha>`)"),
 ("3b", "v12_part44", "built out at B40's close", "built out at B39's close"),
 ("3c", "v12_part44", "equal to B40's close unless", "equal to B39's close unless"),
 ("3d", "v12_part44", "read against B40's close", "read against B39's close"),
 ("3e", "v12_part44", "on B40's closing tree", "on B39's closing tree (v13: B39 closes after B40, V13 §4 (6))"),
 ("3f", "v12_part44", "must equal B40.99's re-pinned", "must equal B39.99's re-pinned"),
 ("3g", "v12_part44_cont2", "against B40's close", "against B39's close"),
 ("4", "v12_part42", "U3 places the whole file in B39 — taken: B39 (U3's batch; §2.2 governs the order of batches, E-8), the combat goldens re-recorded at B39.99, and B15's calibration readings re-read at the close (`reading @<sha>` of B15) with any move reported.",
  "U3 places the whole file in B39 — v12 took B39; v13 moves §5 to the PC lane as B42.08 (`valoria_master_workplan_v13_part2.md`; its source says \"owed at PC's owner\"), where B15's calibration readings are re-read; the combat goldens' re-record is B99's (P15)."),
 ("5", "v13", "| the choices of chapter 15 V13 §6.4 to §6.8 | splitting B98 by owner readiness; relaxing the one-open-batch-per-lane rule for a batch waiting on compute; a re-measure after B31; the `B12c → B25` gate; `architecture/PLAN.md` |",
  "| the choices of chapter 15 V13 §6.4, §6.5 and §6.8 | splitting B98 by owner readiness; relaxing the one-open-batch-per-lane rule for a batch waiting on compute; `architecture/PLAN.md` (§6.6 and §6.7 are closed by v13's amendment: listed in the PR body for overrule, not held) |"),
 ("6", "v13", "(a) to (c) are the whole of their coupling.",
  "beyond (a) to (c) they share `harness/corpus_run.py` (B38.68, B40.01) and `verb_table.yaml`, `queries/person_q.py` (part 42's B39 head, \"with other batches\"), each at its own symbols; the second to merge rebases onto `main` before its first commit there."),
 ("7a", "v12_part28_cont", "the `valley` row of `SCENARIOS` is registered in this commit (B12c.29 (1))",
  "the `valley` row of `SCENARIOS` is registered in this commit (B12c.29 (1)) with an interim `ending` (`lambda w, pid, left: sheet(w)[\"ending\"]`) and `kinds = {\"lost\": \"lost\", \"held\": \"won\"}` (`harness/scenarios.py::Scenario` takes no row without an `ending`; `run` refuses a name `kinds` lacks); B12c.29 (3) replaces both"),
 ("7b", "v12_part28_cont", "(1) and (2): done in B12c.28's commit.",
  "(1) and (2): done in B12c.28's commit; (3) replaces the interim `ending` and `kinds` it registered."),
 ("8", "v12_part42", "EST: 19 h [estimate: `V12_STRUCTURE.md` §2.4's formula over this block's 37 positions (0.4 h × 37 + 2.5 h)",
  "EST: 17 h [estimate: `V12_STRUCTURE.md` §2.4's formula over this block's 31 live positions (0.4 h × 31 + 2.5 h; six moved by v13 to B39a and B42.08)"),
 ("9", "v12_part2", "38 (B27 P2 R2 H2 C4 DF1;", "32 (B23 P2 R2 H2 C2 DF1; v13's six POINTER rows not counted;"),
 ("10a", "v12_part42", "`person_q.py` B38 → B39 → B40", "`person_q.py` B38 and B40 (either order, V13 §4 (5)) → B39"),
 ("10b", "v12_part42", "`instruments.yaml` B33 → B39 → B40", "`instruments.yaml` B33 → B40 → B39"),
 ("10c", "v12_part2_cont", "B32 → B33 → B39 → B40", "B32 → B33 → B40 → B39 (v13: B39 gates on B40)"),
 ("11", "v12_part42", "its slack is 0 and every follower, B40 and B98, needs the whole). Carried whole at 37 positions; the review fan is sized by family (generation B39.01–.10, .15–.18; cases .11–.14; story edits .19–.23;",
  "its slack is 0 and its follower, B98, needs the whole). Carried at 31 positions (v13 moved B39.11–.14, .37 to B39a and B39.23 to B42.08); the review fan is sized by family (generation B39.01–.10, .15–.18; story edits .19–.22;"),
 ("12", "v12_part42", "three content drafts (B39.09, B39.13 and B39.14, B39.25)", "two content drafts (B39.09, B39.25; B39.13 and B39.14 are B39a's)"),
 ("13", "v13", "(on these hours it does, by about 1 h)", "(not simulated: the FA lane's B23 and B33 hours decide it)"),
 ("14a", "v12_part43", "(the M5 reading; ", "(a reading; M5's all-nine reading is B39's, V13 §4 (6); "),
 ("14b", "v12_part43_cont", "the M5 reading of all nine (`V12_STRUCTURE.md` §3)", "the nine read on its closing tree (M5's is B39's, V13 §4 (6))"),
 ("17a", "v13_part2", "two of its seven positions", "two of its eight positions"),
 ("17b", "v13_part2", "B42.01, B42.03 and B42.05 build alone", "B42.01, B42.03, B42.05 and B42.08 build alone (B42.08 before B42.04 and B42.05)"),
 ("18", "v12_part42", "before (`reading @<sha>` of B38's close) and after", "before (`reading @<sha>` of B38's or B40's close, whichever merged last) and after"),
]
apply = "--apply" in sys.argv
texts = {}
ok = True
for fid, f, old, new in fixes:
    p = P(f)
    t = texts.setdefault(p, p.read_text())
    n = t.count(old)
    print(fid, f, "count", n)
    if n != 1:
        ok = False
        continue
    texts[p] = t.replace(old, new)
# fix 15: LANDS IT lines for B39.11/.12/.13/.14/.37
p = P("v12_part42"); t = texts[p]; lines = t.split("\n"); c = 0
for i, l in enumerate(lines):
    if l.startswith("- LANDS IT: B39's producer") and re.search(r"`Item: B39\.(11|12|13|14|37)`", l):
        lines[i] = l.replace("B39's producer", "B39a's producer", 1); c += 1
assert lines[470] == "- NAMES: `build_realm` as B39.01.", lines[470]
lines[470] = "- NAMES: `build_realm` as the tree holds it at B39a's open (B39.01, in B39, lands later)."
print("16 line 471 ok")
print("15 count", c); ok = ok and c == 5
texts[p] = "\n".join(lines)
if apply:
    for p, t in texts.items():
        p.write_text(t)
    print("written")
print("ALL OK" if ok else "SOME MISSING")
