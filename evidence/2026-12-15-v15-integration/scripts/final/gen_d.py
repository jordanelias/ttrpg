"""Section 4: orchestration, the trunk, the id blocks."""
from gen_c import *
BLOCKS_ED = {'T0.in': 'IN-0412..0421', 'R01.readers': 'WR-0026..0035', 'R01.motion': 'WR-0036..0045', 'R02.ch': 'IN-0422..0431', 'R03.in': 'IN-0432..0441',
 'R04.c1': 'GO-0011..0020', 'R04.c1g': 'GO-0021..0030', 'R04.c2': 'FA-0060..0069', 'R04.c2d': 'IN-0442..0451', 'R04.c3': 'SC-0057..0066', 'R04.c4': 'MB-0105..0114',
 'R09.mb': 'MB-0115..0124', 'R04.c4w': 'FA-0070..0079', 'R04.c5': 'PC-0074..0083', 'R04.c6': 'SE-0066..0075', 'R04.c7': 'FI-0016..0025', 'R05.thread': 'WR-0046..0055 (reserved, unused while HELD)',
 'R05.del': 'IN-0452..0461', 'R06.ch': 'IN-0462..0471', 'R07.ch': 'IN-0472..0481', 'R07.fi': 'FI-0026..0035', 'R08.in': 'IN-0482..0491, FA-0059', 'R09.engine': 'IN-0492..0501',
 'R09.kernel': 'GO-0031..0040', 'T0.mb': 'MB-0125..0134', 'T0.obs': 'WR-0056..0065'}
BLOCKS_H = {'T0.in': 'H-1101..1120', 'R01.readers': 'H-1121..1140', 'R01.motion': 'H-1141..1160', 'R02.ch': 'H-1161..1180', 'R03.in': 'H-1181..1200', 'R04.c1': 'H-1201..1220',
 'R04.c1g': 'none (other repository)', 'R04.c2': 'H-1221..1240', 'R04.c2d': 'H-1241..1260', 'R04.c3': 'H-1261..1280', 'R04.c4': 'H-1281..1300', 'R04.c4w': 'H-1301..1320',
 'R04.c5': 'H-1321..1340', 'R04.c6': 'H-1341..1360', 'R04.c7': 'H-1361..1380', 'R05.thread': 'H-1381..1400 (reserved)', 'R05.del': 'H-1401..1420', 'R06.ch': 'H-1421..1440',
 'R07.ch': 'H-1441..1460', 'R07.fi': 'H-1461..1480', 'R08.in': 'H-1481..1500', 'R09.engine': 'H-1501..1520', 'R09.mb': 'H-1521..1540', 'R09.kernel': 'none',
 'T0.mb': 'H-1541..1560', 'T0.obs': 'H-1561..1580'}
def sec4():
    L = ['## 4. Orchestration', '',
         '### 4.1 How the coordinator runs the lanes', '',
         'One session holds the coordinator\'s role. It builds nothing; it opens sessions, lands claims, merges, and reads status lines.', '',
         '1. **Adopt** (§12): the adopting commit lands the id blocks, retires v15 and the folded proposal files, and writes the ledger rows. Nothing below starts before it.',
         '2. **Claims.** Before a lane\'s first session starts, the coordinator lands **one claims commit on `main` for that lane**: one in-flight row per track of the lane in `registers/handoffs/HANDOFF_<LANE>.md`\'s Open table, keyed by the track\'s handle (`R04.c3`). A session finds its row on `main` and stops if the row names another session. A lane may hold several in-flight rows, one per track. A conflict with a sibling is `STOPPED` and reported, never a silent rebase.',
         '3. **One session per track**, opened with `create_session` (not denied by `.claude/settings.json`; CLAUDE.md §11): prompt `/methodology-execute Lane <L> Track <t>`, with the lane, `isolation: worktree`, the base sha (`main`\'s tip), the track\'s id blocks (§4.5), its PRs and what each waits on (its card in §7). A session of a track with several PRs opens each from `main`\'s tip after its earlier PR has merged. The coordinator may correct a session with `send_message` and reads each status line (`NEXT`, `COMPLETE`, `STOPPED`).',
         '4. **Start order:** §3.4. **Merge order:** §1.4.3 and §3.8. The coordinator merges with `gh pr merge --merge` only (never squash, never rebase), one PR at a time, each after the track has merged `main` into its branch and read on the merged tree.',
         '5. **Between merges** the coordinator ends its turn. It arms no check-in and polls no outside service (CLAUDE.md §11). The one timer allowed is the 20-minute `ScheduleWakeup` while a `methodology-execute` run is in flight, whose wake checkpoints every producer worktree and the working branch and re-arms; it is not re-armed once the run\'s row is expunged. Jordan brings a CI failure or a review back himself.',
         '6. **A `STOPPED` session** is answered by the coordinator from this plan: a clash §1.4.9 does not list gets an order; an exhausted id block gets a new disjoint block; a row that needs a Jordan answer waits with its §11 item and the track goes on without it.',
         '7. **Closes** (§1.4.3 pt 5): the coordinator names the closer\'s session, which runs one `methodology-close` on the union of lanes that feed the slice, re-records the union of pins, re-runs every conjunct of all nine rows, flips its own row, deletes its slice from this plan, and quotes the L and D delta against the trunk\'s base.', '',
         '### 4.2 The trunk: what it must contain so every lane starts on a green base it can read', '',
         '**Outcome.** Nothing new happens in the realm. The tree is green, the shipped pins are watched again, the contact table and field goldens are true to the engine, the readers later falsifiers count with can see what they count, and the base reading every close quotes its delta against is recorded.', '',
         '| part | lane | rows | what it leaves |', '|---|---|---|---|',
         '| `T0.in` | IN | B52.01, B52.02, B52.03, B52.04, T0.01, T0.03, T0.05 (and B52.99, the close) | every realm literal reads `_realm_goldens.py` or is a control; the four duplicated hole ids renamed by line; the register trimmed; `test_cr27_lie`, `test_cr37_deposition`, `test_scene_sequence` repaired; every other red bisected to its mover and repaired or the mover reverted; the report-only `shipped_pin` CI job |',
         '| `T0.mb` | MB | B52.05 with B19.71, B52.06 | the contact table and the duel grid re-measured and exported once (`export_mb_contact.py --check` refuses today); the field goldens\' mover bisected and the goldens re-recorded; the partition gate re-run after the export (five tests red today) |',
         '| `T0.obs` | WR | T0.02, T0.04 | the L and D reader (absent today), calling `read_arcs` with `on_thrust=ambition_thrusts(w)`; the regard reader (`RegardParts` per pair, season against season); each row of each reader shown to read once on a planted positive, quoted in the PR body |',
         '| **the close** | IN (`T0.in`\'s session) | — | on `main` with all three merged: the 13 shipped pins and the field goldens re-recorded **once**; `-m shipped_pin` green and running in the report-only job (control: its first run on the parent sha reads the stale pins red); `register --check` R0 = 0, CITATIONS = 0; **the base reading**: the L and D tables at 4 seasons × seeds 0, 1, 2 with each row\'s spread across seeds (the noise band\'s base), the arc base above 0, and the aperture reading at 4 seasons that §5 and §6 quote as "today" re-taken on the green tree |', '',
         '**Falsifier (FIRES).** No red but the named clause of `test_cr17_odds_weighting.py` (carried to S-R08: it is red at every grid value until the slate is repaired); the four lines of the close row above. **Pin boundary:** the field goldens, `engine/engine_params/mb_contact.json`, `references/mb_contact/duel_grid.json` and the stored realm pins, re-recorded once at the close; from then the report-only job watches them. The three tracks\' cards are in §7.1 (IN), §7.2 (WR) and §7.5 (MB).', '',
         '**The base reading on merged `main` today** (`e041d6b`, before any trunk repair, so it is a reading and not the base): at 4 seasons, seeds 0, 1, 2: acts 1,867, 1,889, 1,879; verbs executed 32, 29, 31 of 72; `war.declared` 2, 1, 2; `field.won + field.lost` 1, 0, 0; `field.unopposed` 1, 1, 2; `person.died` 0, 0, 0; `transfer.made` 0, 0, 0; `case.opened`, `matter.determined`, `petition.carried`, `succession.claimed`, `stance.moved`, `conviction.moved`, `army.recruited` 0 at every seed. The files are kept in the review folder until adoption.', '',
         '### 4.3 What a track session is given', '',
         'Its lane section of §7, which is written to be read alone: the track\'s card (tests, hash class, functions and keys, write set, PRs, what each PR waits on by handle, what waits on it, its realm lines with their controls) and its row table. With it: §1 (the rules), its requirement\'s card in §5, and the id blocks below. A row\'s full text is read at its pointer with `git show 81e389745:workplans/<file>`. The session\'s first commit names the functions and keys it will edit in each shared file (§1.4.9).', '',
         '### 4.4 What a closer is given', '',
         'Its requirement\'s card in §5 (the conjuncts, the lines to read with the tracks that own them, the *also read here* rows, the PRs the close waits on), §1.3, and the trunk\'s base reading.', '',
         '### 4.5 The id blocks', '',
         'Landed by the adopting commit (§12 item 1). ED blocks of ten from each lane\'s `next_free`; hole-register blocks of twenty from H-1101. **Checked on merged `main`, 2026-12-15:** `references/id_reservations.yaml` reads `next_free` MB 105, PC 74, FI 16, SC 57, FA 59, WR 26, IN 412, GO 11, SE 66 and holds no `track_blocks:` map; the highest id in each lane\'s ledgers is MB 104, PC 73, FI 9, SC 56, FA 58, WR 25, IN 411, GO 10, SE 65, so no id inside any block is taken; the hole register\'s highest id is H-951 and the highest any v14 file cites is H-1030. v15\'s blocks are kept as they were; the two new trunk tracks take new blocks at each lane\'s end. The adopting commit re-reads every `next_free`; if one has moved, it shifts that lane\'s blocks up past it before writing them.', '',
         '| track | lane | ED block | hole block | | track | lane | ED block | hole block |', '|---|---|---|---|---|---|---|---|---|']
    order = ['T0.in', 'T0.mb', 'T0.obs', 'R01.readers', 'R01.motion', 'R02.ch', 'R03.in', 'R04.c1', 'R04.c1g', 'R04.c2', 'R04.c2d', 'R04.c3', 'R04.c4', 'R04.c4w', 'R04.c5', 'R04.c6', 'R04.c7', 'R05.thread', 'R05.del', 'R06.ch', 'R07.ch', 'R07.fi', 'R08.in', 'R09.engine', 'R09.mb', 'R09.kernel']
    half = (len(order) + 1) // 2
    for i in range(half):
        a = order[i]; b = order[i + half] if i + half < len(order) else None
        left = f'| {a} | {LANE[a]} | {BLOCKS_ED[a]} | {BLOCKS_H[a]} | |'
        right = f' {b} | {LANE[b]} | {BLOCKS_ED[b]} | {BLOCKS_H[b]} |' if b else ' | | | |'
        L.append(left + right)
    L += ['', '`next_free` after the blocks land (if unchanged at adoption): IN 502, WR 66, GO 41, FA 80, SC 67, MB 135, PC 84, SE 76, FI 36; hole register H-1581. Rows that take ids from these blocks: the writ row `ED-FA-0059` (R08.in), the warrant row `ED-SC-0057` (R04.c3) and S-R04.c3.06, .07\'s rows after it, construe and interrogate `ED-FI-0016` (R04.c7); and **the adopting commit\'s own rows** (§12 item 4).', '', '---', '']
    return L
if __name__ == '__main__':
    t = '\n'.join(sec2() + sec3() + sec4())
    print(len(t), t.count('\n'))
    import re
    i = t.index('### 3.8'); print(t[i:i+3800])
