"""Build valoria_workplan_v16_DRAFT.md and CHANGES_v15_to_v16.md. Read-only on the repo."""
import csv, json, re, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import TXT, LAND, FAIL, land
for m in ['edits_a.py', 'edits_b.py', 'edits_c.py', 'edits_d.py']:
    exec(compile(open(m).read(), m, 'exec'), {'__name__': m})
assert not FAIL, FAIL
OUT = '/tmp/claude-0/s/289966943522/scratchpad/harmonise/'

# ---------------- head, with §1.4.3 item 5 printed from order.json
head = open('head.md').read()
O = json.load(open('order.json'))
a = head.index('5. **Then the tracks, in this partial order**')
b = head.index('   - **Read-gates, not merge order:**')
layers = ' · '.join(f"{k}: " + ', '.join(f'`{t}`' for t in v) for k, v in sorted(O['layers'].items(), key=lambda x: int(x[0])))
red = '; '.join(f'`{x}` → `{y}`' for x, y in O['red'])
item5 = ("5. **Then the tracks, in this partial order** (an arrow is \"merges before\"; computed by script from every placed position's `DEPENDS ON` line at `81e389745` under this plan's track map, the same-file and same-function pairs of §1.4.9, and the decisions of §6.1; checked to hold no cycle). "
         f"**The {len(O['red'])} arrows, with none implied by the others:** {red}. "
         f"**Layers** (a track merges after every track of a lower layer it is joined to by an arrow; tracks on no arrow merge in any order after step 4): {layers}.\n"
         "   - `R08.in` is S-R08's slate repair (step 3); `T0` is step 2; R05.del's arrow is S-R05.06 only (`Date.fired`).\n"
         "   - R09.mb's own order: `S-R09.mb.02` (`_arc_of`) first, after T0's B52.05 and .06, then `.03`, `.04`, B19.67, .68, .69.\n")
head = head[:a] + item5 + head[b:]
head = head.replace("v16's are `S-R0n.<track>.<nn>` (S-R04's `S-R04.<track>.<nn>` already has that form),",
                    "v16's are `S-R0n.<track>.<nn>`, `<nn>` continuing the slice's own sequence (S-R04's `S-R04.<track>.<nn>` already has that form),")

# ---------------- body: v15 §1.4.9 .. end of §5, as edited
t = TXT['t']
body = t[t.index('**1.4.9 Conflict forecast'):t.index('## 6. Every v14 batch')]

# ---------------- §6, recomputed from v15's table
s6 = t[t.index('## 6. Every v14 batch'):t.index('## 7. For Jordan')]
ROWS = {
 'B41-go-port-gate': "| B41-go-port-gate | 15 | R04.c1 9 (contract half; B41.06 moved from THE COUNT); THE COUNT 4 (pins) | 0 | 2 (.01 P, .99 N) |",
 'B11F2-flow-in': "| B11F2-flow-in | 12 | R01.motion 7 | 2 (.10 needs closed B21s and B21b; .11 Jordan's AX-2 hunk) | 3 (.01 P, .04 P, .99 N) |",
 'B26-fi-inquiry': "| B26-fi-inquiry | 19 | R04.c7 12 (.05, .07, .09 re-entered: §6.1) | 6 (.02 to .04 doubted papers, .08 a refinement of a live verb, .16, .17 survey bounds: re-enter if R-07's imperfect-knowledge reading or R-04.c7 needs them) | 1 N |",
 'B32-inst-kit': "| B32-inst-kit | 34 | R04.c2 2; R04.c3 9 (.22 re-entered: §6.1); R07.ch 1 | 20 (.06, .08 to .13, .15 to .17, .19 to .21, .23, .27 to .32: dignities, Church benches, the warrant list, convening; .21 widens `revoke` and waits with .19; re-enter if R-04.a reads `convene` or `confer` at 0) | 2 (.18 P, .99 N) |",
 'B37p-wr-kin-and-life': "| B37p-wr-kin-and-life | 6 | R04.c2 2 (.01 moved from R07.ch); R04.c5 2; R07.ch 1 | 0 | 1 N |",
 'B28-social-verbs': "| B28-social-verbs | 39 | R04.c3 12 (.03 moved from R04.c2; .08, .13 re-entered: §6.1); R04.c5 4; R04.c6 1 | 20 (.01, .10 to .12, .16 to .30, .32: scene access and appointments, refinements of live verbs; re-enter through S-R03 if the lap needs access rules) | 2 (.15 P, .99 N) |",
 'B35-wr-thread': "| B35-wr-thread | 31 | R05.thread 29, **HELD** (§7 C1) | 0 | 2 (.21 P, .99 N) |",
 'B23-land': "| B23-land | 21 | R04.c4w 10 (.05 re-entered: §6.1); R07.ch 1 | 6 (.01, .06, .07 the entry draw; .16 treaties; .19 scenario rows; .20 the defender's way out: §7) | 4 (.03, .11, .15 P; .99 N) |",
 'B30-mb-nested': "| B30-mb-nested | 11 | R04.c5 5 (.01, .04 to .07: R-04.c5 (iii) needs the grid, v15's re-entry condition) | 5 (.02, .03, .08 to .10: squads and nested duels beyond the grid) | 1 N |",
 'B36-wr-story-instruments': "| B36-wr-story-instruments | 18 | R01.readers 13 (.13 re-entered: §6.1); R03 1; R04.c3 1; R05.thread 1, **HELD** (.10) | 1 (.12 noise floor: re-enters if B36.14's count needs one) | 1 N |",
 'B38-narrative-regimes': "| B38-narrative-regimes | 65 | R01 17 (.02 re-entered: §6.1; .71 moved to R01.motion); R04.c1 4; R06 4; R07.ch 1 (.07) | 33: 27 (opinion axes, accord, sway, caste tiers, stakes, LOOP rows: the \"shipped 0 / switch off\" half; re-enter only built on) and the closed-door chain .08 to .13 (each depends on B28.16 to .29's scene access or the missing `harness/access.py`; re-enters when a slice admits B28's scene-access items) | 6 (.06, .54, .69, .86, .87 P; .99 N) |",
 'B98-dials': "| B98-dials | 97 | spread: R01 3, R02 3 (.14 moved from R06), R04 31, R05 1 and 5 **HELD** (.21, .63 to .66), R06 2, R07 10, R09 1, THE COUNT 1 | 25 (.22, .34, .41, .45, .49, .52, .59, .62, .67 to .69, .72 to .76, .79 to .86: their holders are deferred; .32 `management_orders`: Jordan's content, §7 C10) | 15 (.01, .05, .09, .11, .13, .20, .70 P; .26 R; .37, .78, .90, .91, .96 D; .47 D (tie revert); .99 N) |",
 'B51-wr-context-inputs': "| B51-wr-context-inputs | 22 | R01 17 (.21 moved from R04.c3; .13, .14 now R01.motion); R04.c2 1; R04.c3 1; R08 1 | 0 | 2 (.19 R; .99 N) |",
}
lines = s6.split('\n')
done = set()
for i, ln in enumerate(lines):
    m = re.match(r'\| (B[\w-]+) \|', ln)
    if m and m.group(1) in ROWS:
        lines[i] = ROWS[m.group(1)]; done.add(m.group(1))
assert done == set(ROWS), set(ROWS) - done
s6 = '\n'.join(lines)
s6 = s6.replace("| **total** | **657** | **329** | **255** | **73** |", "| **total** | **657** | **339** (of which 35 HELD) | **245** | **73** |")
s6 = s6.replace("Placed by slice: T0 4 (plus 10 new), S-R01 62, S-R02 2 (plus 3 new), S-R03 1 (plus 3 new), S-R04 183 (plus 25 new), S-R05 36 (plus 6 new), S-R06 10 (plus 2 new), S-R07 18 (plus 2 new), S-R08 2 (plus 6 new), S-R09 4 (plus 4 new), THE COUNT 7.",
                "Placed by slice: T0 4 (plus 11 new), S-R01 63 (plus 3 new), S-R02 3 (plus 2 new), S-R03 1 (plus 3 new), S-R04 194 (plus 33 new), S-R05 36, 35 of them HELD (plus 6 new, S-R05.05 HELD), S-R06 9 (plus 4 new), S-R07 17 (plus 2 new), S-R08 2 (plus 6 new), S-R09 4 (plus 7 new), THE COUNT 6.")
s6 = s6.replace("Every census row is placed exactly once (checked by script: 657 of 657).",
                "Every census row is placed exactly once (checked by script against v15's table and this plan's moves: 657 of 657). **HELD** rows (§1.1) are placed but not scheduled.")
s6 = s6.replace('## 6. Every v14 batch\'s disposition', "## 6. Every v14 batch's disposition")
s6 = s6.rstrip().rstrip('-').rstrip() + '\n\n'

DEC = [
 ("B23.08, B23.10 → B23.05", "PLACE: B23.05 enters R04.c4w beside them"),
 ("B26.06 → B26.05; B26.10 → B26.09", "PLACE: B26.05 and .09 (with .07) enter R04.c7 [from H134]"),
 ("B28.09 → B28.08; B98.58 → B28.08", "PLACE: B28.08 enters R04.c3"),
 ("B28.14, B28.31 → B28.13", "PLACE: B28.13 enters R04.c3 (B28.14 in R04.c6 then waits on c3: §1.4.3)"),
 ("B32.24 → B32.22", "PLACE: B32.22 enters R04.c3"),
 ("B36.14 → B36.13", "PLACE: B36.13 enters R01.readers"),
 ("B38.03 → B38.02", "PLACE: B38.02 enters R01.readers (B38.03 in R06.ch then waits on it: §1.4.3)"),
 ("B28.34 → B28.10, .11; B28.35 → B28.10", "DROP the edge: the gate reads scene access the slice does not need [from H133]"),
 ("B32.14 → B32.13", "DROP the edge; B32.14 STOPS if it needs a symbol B32.13 would add"),
 ("B32.21 → B32.19", "DEFER B32.21 with B32.19: it widens `revoke`, and S-R04.c2.02 narrows formation instead [from H084]"),
 ("B38.88 → B38.85", "DROP the edge: B38.88 reads B38.85's term at its neutral 1.0"),
 ("B39.11 → B39.10", "DROP the edge: its own text says re-read, not wait"),
 ("B39.20 → B39.17", "DROP the edge: B39.20 appends to the existing `covert_kinds` roster"),
 ("B47.04 → B47.03", "DROP the edge: B47.03 is cut and `ED-IN-0405` (1) states the reason [from H220]"),
 ("B51.07 → B38.22, .23, .53; B51.51 → B38.23", "DROP the edges: the deferred B38 rows are the \"shipped 0\" half; B51.07 and .51 read without them"),
 ("B51.15 → B51.19", "DROP the edge: B51.19 is retired (R)"),
 ("B98.36 → B33.30", "DROP the edge: its text names the B33 reading as soft"),
 ("B98.60 → B39.32", "DROP the edge: the deferred procgen row is not read by B98.60's line"),
]
BENIGN = ("**Benign (no decision needed).** Eight edges point at B98.99, a `.99` close the slice close replaces (from B98.30, .32, .42, .44, .53, .64, .87, .95); "
          "five point at pointer rows with no work (B23.04 → B23.03; B98.07 → B98.09, .11; B98.61 → B98.09; B37.10 → B37.07).")
s61 = ("### 6.1 `DEPENDS ON` lines that name a row v15 did not place\n\n"
       "Forty edges at `81e389745` run from a placed row to an open row no slice scheduled (checked by script over the census). " + BENIGN +
       " The other 27, each decided (§1.2 pt 5):\n\n| edge (needs) | decision |\n|---|---|\n" +
       '\n'.join(f'| {e} | {d} |' for e, d in DEC) + "\n\n---\n\n")

tail = open('tail.md').read()
v16 = head.rstrip('\n') + '\n\n' + body.rstrip('\n') + '\n\n' + s6 + s61 + tail
import strip
v16 = strip.strip(v16)
open(OUT + 'valoria_workplan_v16_DRAFT.md', 'w').write(v16)
print('v16 lines', v16.count('\n'))

# ---------------- CHANGES
for tag in re.findall(r'\[from ([H0-9, ]+)\]', v16) + re.findall(r'\[(H\d{3}(?:, H\d{3})*)\]', v16):
    for c in tag.split(','):
        c = c.strip()
        if re.fullmatch(r'H\d{3}', c):
            land(c, 'tag in v16 text')
rows = list(csv.DictReader(open(OUT + 'HARMONISED.tsv'), delimiter='\t'))
WHY = {
 'H034': 'READING: carried by its member clusters (H084, H134, H066); nothing of its own',
 'H071': 'DROP (ladder 3): documented design D-21; nothing to build',
 'H073': 'READING (ladder 4): amended A-114 already has each closer re-run every conjunct',
 'H088': 'DROP (ladder 5): optional by its own text; no v16 position edits `_eff_requisition`',
 'H095': 'DROP (ladder 3): F-07c hand-built only; F-15 deliberate (H-346); F-17 one cause',
 'H104': 'landed in §1.4.9 (`matter()` row, c5 first)',
 'H031': 'landed in §1.4.9 (`strife_kinds.lists` row)',
 'H115': 'READING: no kind of wrong selects a case or judge; no outcome clause asks for it',
 'H120': 'landed in §1.3 (A-114: R-04.c3 named among conjuncts whose support differs)',
 'H128': 'DROP (ladder 3): lying is covered (record, contradicted tellers, caught)',
 'H129': 'DROP (ladder 1): ruled and built (A-79, A-80, H-695); the backstep size went to §7 item 8 (H130)',
 'H131': 'DROP (ladder 3): reachability not shown; ceiling deliberate (H-213); no guard (CLAUDE.md §0.1 pt 5)',
 'H132': 'DROP (ladder 4): one round, then stop (CLAUDE.md §0)',
 'H138': 'DROP (ladder 1): departs, as ruled (LF-3)',
 'H158': 'DROP (ladder 1): owned by S-R04.c5.02, .03 under the flee ruling',
 'H170': 'DROP (ladder 3): each named gap is owned by a placed row (S-R04.c2.01, S-R04.c3.01, B32.24, B23.*, B23.18)',
 'H176': 'READING (ladder 3): the verb-to-scale map stays in §2; no slice asks for a per-row key',
 'H188': 'READING: `ambitions()` vs goals; no slice line depends on the distinction',
 'H191': 'READING: `score_parts` has no non-test caller; R-06.a is a count; no line needs a recorded why',
 'H233': 'kept: S-R09\'s card already says "also moves R-04.c4, .c5"; its FIRES line landed via H231 as [GAP]',
 'H240': 'landed in §8 preamble (one [design] commit, no re-audit)',
 'H241': 'DROP: each overlap carried by its own cluster (S-R04.c3.06, .07, B26.07, .09)',
 'H242': 'DROP: procedure and extractor notes, carried by the clusters they name',
 'H243': 'DROP (ladder 3): scar saturation owned by B98.08\'s cap (§7 C6)',
 'H244': 'DROP (ladder 3): out of scope or not defects',
}
miss = []
out = ['# CHANGES v15 to v16 (reference only; not kept)\n', '## Clusters\n', '| cluster | disposition | where it landed in v16, or why not |', '|---|---|---|']
for r in rows:
    c = r['cluster_id']
    w = '; '.join(sorted(set(LAND.get(c, []))))
    if c in WHY:
        w = (w + '; ' if w and 'tag' not in w else '') + WHY[c]
    if not w:
        miss.append(c)
    out.append(f"| {c} | {r['disposition']} | {w} |")
print('clusters', len(rows), 'accounted', len(rows) - len(miss), 'missing', miss)
open(OUT + 'CHANGES_body.md', 'w').write('\n'.join(out) + '\n')

# ---------------- CHANGES file: clusters + removed text
OTHER = [
 ("§1.4.3", "v15's hand-written merge-order list", "replaced by the 24 computed arrows and layers (Jordan's row moves; H106 unenforced edges)"),
 ("§1.5 / §1.2", "wave 0 and the 'one open batch per lane; waves' carry", "Jordan: wave 0 is not a wave"),
 ("§2", "the LIVE set as a standing set; 'deleted at close' for every non-executing row", "LIVE is a seed-0 snapshot (nine rows cross at seed 1); HELD rows exempt (H178, H179)"),
 ("§3 B52.02", "'the id blocks below written into id_reservations.yaml' by B52.02", "the adopting commit lands the blocks (X-22, H009)"),
 ("§3 B52.02", "'B25's H-943 to H-946 become H-952 to H-955'", "each id is held by two rows; rename by line (X-21, H008)"),
 ("S-R02.01", "the `aim_gain` row", "absorbed into B98.14, moved to R02.ch (H053)"),
 ("R04.c1", "GO.07 handle", "renamed GO.07e: GO-07 names a landed digest (H079)"),
 ("R04.c1 / §5", "B41.06 in THE COUNT", "moved to R04.c1 (Jordan's row move)"),
 ("R04.c2", "B32.21 and S-R04.c2.02's 'composing B32.21'", "B32.21 widens revoke; deferred with B32.19 (H084)"),
 ("R01.motion", "B11F2.10, .11", "deferred: .10 needs closed B21s, B21b; .11 Jordan's AX-2 hunk (H047)"),
 ("S-R05.01", "`rival_gain` among the settings to delete", "B98.16 keeps it on (H187)"),
 ("S-R05.02", "`Act.changes` among the fields to delete", "it is read at resolve.py:925, effects_economy.py:91 (H185)"),
 ("S-R05.05", "the revert of B25.19, .20, .28 as a scheduled position", "HELD with threadwork (H180)"),
 ("S-R05 also moves", "'R-06, R-07 (B35.08, .09, .13, .25 make thread claims witnessable)'", "threadwork HELD"),
 ("S-R06", "B98.14 in R06.ch; `npcs.yaml` as the manner owner", "moved to R02.ch (H053); owner is npc_registry.yaml (H198)"),
 ("S-R07", "B37p.01 in R07.ch; the `stance.moved` falsifier", "B37p.01 to R04.c2 (row move); regard read through T0.04 (H200)"),
 ("§7", "management_orders and legibility_curve in the drafted-content list; item 7's cap; item 10", "C10, C1, C4 and C8"),
 ("§8", "v15's step 0 items 1 to 6 (done 2026-12-14)", "done; 4a and 4c carried"),
 ("§6", "v15's counts 329 / 255 / 73", "recomputed: 339 (35 HELD) / 245 / 73"),
]
ch = open(OUT + 'CHANGES_body.md').read()
rem = ['\n## v15 text removed, and why\n', '| where | v15 said | why removed |', '|---|---|---|']
rem += [f'| {a} | {b} | {c} |' for a, b, c in strip.REMOVED + OTHER]
open(OUT + 'CHANGES_v15_to_v16.md', 'w').write(ch + '\n'.join(rem) + '\n')
os.remove(OUT + 'CHANGES_body.md')
print('CHANGES rows', ch.count('\n| H'), 'removed', len(strip.REMOVED) + len(OTHER))
