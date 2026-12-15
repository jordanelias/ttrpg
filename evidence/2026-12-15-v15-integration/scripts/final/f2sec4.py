"""Second Fable: section 4 (orchestration, the trunk, what a closer is given with the measured price, the id blocks)."""
from f2sec3 import *
import json, os
from f2blocks import BLOCKS_ED, BLOCKS_H
PRICE = [json.loads(l) for l in open('price/price.jsonl')] if os.path.exists('price/price.jsonl') else []
PRICE_DONE = open('price/price_done.txt').read().strip() if os.path.exists('price/price_done.txt') else ''
def mmss(s): return f'{int(s // 60)} min {int(s % 60):02d} s' if s >= 60 else f'{s:.0f} s'
def price_para():
    if not PRICE: return '`[not measured]`'
    tot = sum(r['seconds'] for r in PRICE)
    dup = sum(r['seconds'] * (len(r['ids']) - 1) for r in PRICE)
    wall = float(re.search(r'wall ([\d.]+) s', PRICE_DONE).group(1)) if PRICE_DONE else None
    top = sorted(PRICE, key=lambda r: -r['seconds'])[:5]
    s = (f'One nine-row reading, each of the 28 distinct commands run once: **{mmss(wall)} of wall time** with three running at a time; the commands sum to {mmss(tot)} of command time. '
         f'Run as the rule\'s words say, once per conjunct (37 runs), it would sum to {mmss(tot + dup)}: the repeats are worth {mmss(dup)}. '
         f'The five heaviest are {", ".join("`" + r["argv"].replace("python -m engine.season.harness.", "").replace("python -m pytest ", "pytest ")[:60] + "` (" + mmss(r["seconds"]) + ")" for r in top)}; together they are {100 * sum(r["seconds"] for r in top) / tot:.0f}% of the command time. '
         f'The plan has nine slice closes and THE COUNT, so at most ten such readings, about {10 * wall / 3600:.0f} hours of wall time in all if no two closes share a sha, and each sits beside its close\'s own lane run and 4-season realm lines. '
         f'CI is separate and is not waited on: it runs every shard on every push (its heavy season shard took 22 min 40 s in the run the workflow file quotes).')
    return s
def sec4():
    L = ['## 4. Orchestration', '',
         '### 4.1 How the coordinator runs the lanes', '',
         'One session holds the coordinator\'s role. It builds nothing; it opens sessions, lands claims, merges PRs as they become ready, passes word between sessions, and reads status lines.', '',
         '1. **Adopt** (§12): the adopting commit lands the id blocks, retires v15 and the folded proposal files, and writes the ledger rows. Nothing below starts before it.',
         '2. **Claims.** Before a lane\'s first session starts, the coordinator lands **one claims commit on `main` for that lane**: one in-flight row per track of the lane in `registers/handoffs/HANDOFF_<LANE>.md`\'s Open table, keyed by the track\'s handle (`R04.c3`). A session finds its row on `main` and stops if the row names another session. A lane may hold several in-flight rows, one per track. A conflict with a sibling is `STOPPED` and reported, never a silent rebase.',
         f'3. **One session per track, all {NTRK} on day one** (§3.4), opened with `create_session` (not denied by `.claude/settings.json`; CLAUDE.md §11; each session runs in its own container on its own clone): prompt `/methodology-execute Lane <L> Track <t>`, with the lane, the base sha (`main`\'s tip), the track\'s id blocks (§4.5), its PRs and what each waits on (its card in §7). A session of a track with several PRs opens each from `main`\'s tip after its earlier PR has merged. The coordinator may correct a session with `send_message` and reads each status line (`NEXT`, `COMPLETE`, `STOPPED`).',
         '4. **Merging.** A PR is ready when the four conditions of §1.4.3 hold; its session says so in its status line, with the four quoted. The coordinator checks the arrows against §3.1 and merges with `gh pr merge --merge` only (never squash, never rebase). There is no queue: ready PRs merge in whatever order they are ready. `gh pr merge` is not on the settings allow list, so each merge may ask for a permission: that is the coordinator\'s one standing cost per PR `[UNVERIFIED: not tried in the coordinator\'s permission mode]`.',
         '5. **Passing word.** When a PR merges, the coordinator tells (`send_message`) each session that has an arrow or a read-gate on one of its rows, by handle. A session with an open read-gate reads its line then, and reports the reading.',
         '6. **Between merges** the coordinator ends its turn. It arms no timer, no check-in and no poll of an outside service (CLAUDE.md §11); it does not read CI (§1.4.7). The 20-minute `ScheduleWakeup` that §11 allows belongs to a `methodology-execute` run and is armed by each track session\'s own skill to checkpoint its own worktree; the coordinator runs no such run and arms none. Jordan brings a CI failure or a review back himself.',
         '7. **A `STOPPED` session** is answered by the coordinator from this plan: a clash §1.4.9 does not list gets an order; an exhausted id block gets a new disjoint block; a session running long gets a second seat on one of §3.10\'s components; a row that needs a Jordan answer waits with its §11 item and the track goes on without it.',
         '8. **Closes** (§1.4.3): as soon as every PR that feeds a slice has merged, the coordinator tells the slice\'s closer (§5). Several closers may be reading at once. Each runs one `methodology-close` on its slice\'s lanes, reads its realm lines at 4 seasons, takes or quotes the nine-row reading for its sha (§1.3), quotes the L and D delta against the base reading, and lands its close commit: its own row, the pin re-record, its slice deleted from this plan. S-R05\'s is told last.', '',
         '### 4.2 The trunk: what every lane needs in order to start', '',
         '**Outcome.** Nothing new happens in the realm. The readers later falsifiers count with can see what they count; the base reading every close quotes its delta against is recorded; every red on `main` has a name against it; the stored pins are re-recorded once, so the next movement of one means something; the contact table and field goldens are true to the engine; the ids are landed (by the adopting commit). **It is not a green CI and it is not a gate:** there is no trunk close, and the only PR others wait on because of the trunk as such is `T0.in/1`, for PRs that move a hash (§3.7).', '',
         '| part | lane | rows | what it leaves | who waits on it to merge |', '|---|---|---|---|---|',
         '| `T0.obs` | WR | B36.01, B36.02, B36.04, B36.16, T0.02, T0.04, B36.17, B38.01, B38.02 | the L and D reader (absent today), calling `read_arcs` with `on_thrust=ambition_thrusts(w)`; the regard reader (`RegardParts` per pair, season against season); the readers other tracks build on; each row of each reader shown to read once on a planted positive, quoted in the PR body; **the base reading** | `R01.readers`, `R01.era/1`, `R06.ch`, `R04.c1/1`, `R04.c2d/1` (rows of theirs build on its rows) |',
         '| `T0.in/1` | IN | T0.06, B52.01, B52.02 | the named-reds list; every realm literal behind the `shipped_pin` marker or made a control; the 13 stored pins and `results.json` re-recorded once, their stale movers named; the four duplicated hole ids renamed by line | every PR that moves a hash (the rule arrow); `R03.in` (S-R03.03 cites a renamed row) |',
         '| `T0.in/2` | IN | B52.04, T0.03, T0.05 | `test_cr37_deposition` repaired or its mover reverted; the register trimmed; every red the list marks unowned bisected to its mover, then repaired or the mover reverted | nothing |',
         '| `T0.mb` | MB | B52.05 with B19.71, B52.06 | the contact table and the duel grid re-measured and exported once (`export_mb_contact.py --check` refuses today); the field goldens\' mover bisected and the goldens re-recorded; the partition file re-run after the export | `R09.mb`, `R04.c5`, `R04.c5g` (one key each: the table, the field digests) |', '',
         '**The base reading** (`T0.obs`, on its own branch, after its rows and before it merges; the tree is the adopting commit plus EQUAL harness readers, so the realm read is the adopted realm): the L and D tables at 4 seasons × seeds 0, 1, 2 with each row\'s spread across seeds (the noise band\'s base); the arc base above 0; and the aperture reading at 4 seasons that §5 and §6 quote as "today", re-taken. It is written into the body of `T0.obs`\'s commit, so `git log` carries it, and is quoted from there. `T0.in/2`\'s reverts and `T0.mb`\'s re-measure are movers against this base like any other, declared in their own PR bodies.', '',
         '**The same reading on merged `main` today** (`e041d6b`, with no reader yet, so the aperture half only): at 4 seasons, seeds 0, 1, 2: acts 1,867, 1,889, 1,879; verbs executed 32, 29, 31 of 72; `war.declared` 2, 1, 2; `field.won + field.lost` 1, 0, 0; `field.unopposed` 1, 1, 2; `person.died` 0, 0, 0; `transfer.made` 0, 0, 0; `case.opened`, `matter.determined`, `petition.carried`, `succession.claimed`, `stance.moved`, `conviction.moved`, `army.recruited` 0 at every seed. The files are kept in the review folder until adoption.', '',
         '**The named reds on the branch tree today.** {{REDS}}', '']
    L += ['### 4.3 What a track session is given', '',
         'Its lane section of §7, which is written to be read alone: the track\'s card (tests, hash class, functions and keys, write set, PRs, what each PR waits on by handle, what waits on it, its read-gates, its conditions from the code audit, its realm lines with their controls) and its row table. With it: §1 (the rules), its requirement\'s card in §5, and the id blocks below. A row\'s full text is read at its pointer with `git show 81e389745:workplans/<file>`. The session\'s first commit names the functions and keys it will edit in each shared file (§1.4.9). **What it runs:** §1.2 pt 12.', '',
         '### 4.4 What a closer is given, and what a close runs', '',
         'Its requirement\'s card in §5 (the conjuncts, the lines to read with the tracks that own them, the *also read here* rows, the PRs the close reading waits on), §1.3, and the base reading. A close runs, **each command once, concurrently**:', '',
         '1. its slice\'s lanes: `python tools/tests_for_diff.py --base <the sha before the slice\'s first PR> --run`, read against the named-reds list;',
         '2. its slice\'s realm lines at 4 seasons, seeds 0, 1, 2 (one aperture run serves every line that reads the aperture);',
         '3. the nine-row reading for `main`\'s sha (§1.3), unless another close has already taken it at that sha;',
         '4. the L and D reader, for the delta against the base reading;',
         '5. `-m shipped_pin`, before the re-record, to list which pins moved.', '',
         '**The nine-row reading, measured** (2026-12-15, the branch tree at `8e3b90c`, `PYTHONHASHSEED=0`, four cores, three commands at a time; exit code as the command returned it, expectations not compared):', '',
         '| conjuncts | command | seconds | exit |', '|---|---|---|---|']
    for r in PRICE:
        L.append(f'| {", ".join(r["ids"])} | `{r["argv"].replace("python -m engine.season.harness.", "").replace("python -m pytest ", "pytest ")[:150]}` | {r["seconds"]:.0f} | {r["rc"]} |')
    L += ['', price_para() + ' Two commands do not exit 0 today: R-03.c (`test_scene_sequence.py`: 1 failed, 6 passed; B52.01 owns the stale pin) and R-04.c1 (`chronicle --seed 0` exits 2: `--seasons` is now a required argument, so the conjunct cannot be read as written; S-R04\'s closer corrects its `argv`).', '',
         '### 4.5 The id blocks', '',
         'Landed by the adopting commit (§12 item 1). ED blocks of ten from each lane\'s `next_free`; hole-register blocks of twenty from H-1101. **Checked on the branch tree, 2026-12-15:** `references/id_reservations.yaml` reads `next_free` MB 105, PC 74, FI 16, SC 57, FA 59, WR 26, IN 412, GO 11, SE 66 and holds no `track_blocks:` map; the highest id in each lane\'s ledgers is MB 104, PC 73, FI 9, SC 56, FA 58, WR 25, IN 411, GO 10, SE 65, so no id inside any block is taken; the hole register\'s highest id is H-951 and the highest any v14 file cites is H-1030. v15\'s blocks are kept as they were; the trunk tracks and the three tracks this version adds take new blocks at each lane\'s end. The adopting commit re-reads every `next_free`; if one has moved, it shifts that lane\'s blocks up past it before writing them.', '',
         '| track | lane | ED block | hole block | | track | lane | ED block | hole block |', '|---|---|---|---|---|---|---|---|---|']
    order = ['T0.in', 'T0.mb', 'T0.obs', 'R01.readers', 'R01.era', 'R01.motion', 'R02.ch', 'R03.in', 'R04.c1', 'R04.c1g', 'R04.c2', 'R04.c2d', 'R04.c3', 'R04.c3j', 'R04.c4', 'R04.c4w', 'R04.c5', 'R04.c5g', 'R04.c6', 'R04.c7', 'R05.thread', 'R05.del', 'R06.ch', 'R07.ch', 'R07.fi', 'R08.in', 'R09.engine', 'R09.mb', 'R09.kernel']
    assert set(order) == set(TRK), set(TRK) ^ set(order)
    half = (len(order) + 1) // 2
    for i in range(half):
        a = order[i]; b = order[i + half] if i + half < len(order) else None
        left = f'| {a} | {LANE[a]} | {BLOCKS_ED[a]} | {BLOCKS_H[a]} | |'
        right = f' {b} | {LANE[b]} | {BLOCKS_ED[b]} | {BLOCKS_H[b]} |' if b else ' | | | |'
        L.append(left + right)
    L += ['', '`next_free` after the blocks land (if unchanged at adoption): IN 502, WR 76, GO 41, FA 80, SC 77, MB 145, PC 84, SE 76, FI 36; hole register H-1641. Rows that take ids from these blocks: the writ row `ED-FA-0059` (R08.in), the warrant row `ED-SC-0057` and S-R04.c3.06\'s row after it (`R04.c3j`, which keeps v15\'s SC block because those two rows are its), S-R04.c3.07\'s row (`R04.c3`\'s new block), construe and interrogate `ED-FI-0016` (R04.c7); B41.13\'s freeze row and, at THE COUNT, B41.09\'s `halts` row (both from `R04.c1`\'s GO block); and **the adopting commit\'s own rows** (§12 item 4).', '', '---', '']
    return L
if __name__ == '__main__':
    t = '\n'.join(sec4()); print(len(t)); print(price_para())
