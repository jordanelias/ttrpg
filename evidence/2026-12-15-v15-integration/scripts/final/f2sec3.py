"""Second Fable: section 3, the parallelism analysis, rewritten on the final assignment."""
from gen_b import *
SERVES['B98.92'] = 'S-R04'; FEED['S-R09'].pop('R04.c3', None); FEED['S-R04']['R04.c3'].append('B98.92')
SERVES['B52.03'] = 'S-R04'; FEED['T0'].pop('R04.c3', None); FEED['S-R04']['R04.c3'].append('B52.03')
def q(n): return f'`{n}`'
NBATCH = len(json.load(open('batchdec.json'))) if __import__('os').path.exists('batchdec.json') else 0
def hot_counts():
    c = collections.Counter()
    for t, fs in WS.items():
        if t in ('R05.thread', 'COUNT', 'R04.closer'): continue
        for f in fs: c[f.replace('engine/season/', '')] += 1
    return c
COMPONENTS = {}
def comps(T, pr=None):
    rows = [h for h, t in TRACK.items() if t == T and (pr is None or LAND[h] == pr)]
    adj = collections.defaultdict(set)
    for a, d, k, w in EDGES:
        if a in rows and d in rows and k == 'HARD': adj[a].add(d); adj[d].add(a)
    seen = set(); out = []
    for h in sorted(rows):
        if h in seen: continue
        st = [h]; c = []
        while st:
            x = st.pop()
            if x in seen: continue
            seen.add(x); c.append(x); st += list(adj[x])
        out.append(sorted(c))
    return sorted(out, key=lambda c: (-len(c), c))
def rowcount(n):
    return len(handles_in_pr(n))
def sec3():
    by = collections.defaultdict(list)
    for n, l in LAY.items(): by[l].append(n)
    wid = {l: len([n for n in v if n not in EXTERNAL]) for l, v in by.items()}
    chains = longest_pr_chains()
    nar = len([a for a in ARROWS if not a[2]])
    hc = hot_counts()
    L = ['## 3. The parallelism analysis', '',
         'The controlling objective (Jordan, 2026-12-15, relayed: *"plan needs to maximize parallelization"*) is the shortest elapsed time to a playable, NERS-compliant game. This section starts from one test, prints the graph it leaves, and accounts for every serial rule the first draft carried: deleted, or kept with its evidence. Every figure here is the output of a script over this plan\'s own track map; the outputs are kept verbatim in the review folder\'s `CHECKS.md` until adoption.', '',
         '### 3.1 The test, and the graph it leaves', '',
         '**Only three things may order two PRs** (§1.4.2): a row that needs another row\'s code; one function or key with two editors where one edit builds on the other; a reading that needs another track\'s output. The first two give arrows (B merges after A). The third gives a read-gate (§3.9) and never an arrow.', '',
         f'{NPR} PRs in this repository and 2 in `valoria-game`. One arrow is a rule: a PR that moves a hash merges after `T0.in/1` (three rows: the named-reds list, the pin marker with the one base re-record, the hole ids); it is not listed row by row below. The other arrows come from the rows: each is a `DEPENDS ON` of a v14 row (read from the whole line at `81e389745`, ranges expanded), a fixed order on one function (§1.4.9), or an order a new row\'s card states. **Checked: no cycle** (a strongly-connected-component search over all {sum(len(v) for v in G.values())} arrows, the rule arrows included).', '',
         f'**The {nar} arrows that no other path implies:**', '',
         '| from | to | because |', '|---|---|---|']
    for a, b, imp in ARROWS:
        if not imp: L.append(f'| {q(a)} | {q(b)} | {why_text(a, b)} |')
    L += ['', '**Layers** (a PR sits one layer below the deepest PR it waits on; PRs in a layer are independent of one another and merge in any order, each as soon as it is ready):', '',
          '| layer | PRs | width (this repository) | rows |', '|---|---|---|---|']
    for l in sorted(by):
        ns = sorted(by[l])
        L.append(f'| {l} | {", ".join(q(n) + (" (other repository)" if n in EXTERNAL else "") for n in ns)} | {wid[l]} | {sum(rowcount(n) for n in ns if n not in EXTERNAL)} |')
    L += ['', '### 3.2 The graph between rows', '',
          f'Over the {len(DEPTH)} scheduled rows (HELD and close-time rows left out) the longest chain of rows that need one another is **{len(CHAIN)} rows**, all inside one track: ' + ' → '.join(CHAIN) + f'. {DCNT[1]} rows need no other scheduled row; {sum(v for k, v in DCNT.items() if k <= 3)} sit within three steps of one. A chain inside a track costs no waiting on another session: one session builds it in order on its own branch. What costs waiting is a row that needs a row of another track, and those are the arrows of §3.1.', '',
          '### 3.3 The critical path, before and after', '',
          f'**{CP} PRs deep** (layers 0 to {CP - 1}). The first draft of this plan was 6 deep and counted 11 serial steps from the first trunk merge to THE COUNT: three trunk tracks, a trunk close, the slate repair, three more layers, then closes one at a time. v15 as written had no valid merge order at all (five two-track cycles and a loop of eight tracks). The longest chains now:', '']
    tails = sorted({' → '.join(q(x) + f' ({rowcount(x)})' for x in c) for c in chains})
    L += [f'- {t}' for t in tails]
    L += ['', '(The number after each PR is its rows.) Every chain starts at `T0.in/1` (3 rows) or `T0.obs` (9 rows), and the middle links are small by design; the long sessions sit at chain ends or off the chains altogether.', '',
          f'**Serial steps from adoption to THE COUNT: 7**, against the first draft\'s 11: the {CP} layers; the close readings, which run side by side and count as one step; S-R05\'s close commit; THE COUNT. Five of the nine closes can be read while later PRs are still in flight (S-R09 once `R09.engine` and `R09.mb` are in; S-R08, S-R02, S-R03 and S-R06 once their PRs are in), so the closes owed after the last layer are S-R01, S-R04 and S-R07, read at once, then S-R05.', '',
          '| | first draft of v16 | this version |', '|---|---|---|',
          f'| tracks in this repository (scheduled) | 23 | {NTRK} |',
          f'| PRs | 31 | {NPR} |',
          f'| longest chain of PRs that wait on one another | 6 | {CP} |',
          f'| widest layer | 12 | {max(wid.values())} |',
          f'| PRs that wait on a trunk close | all 28 non-trunk | none (there is no trunk close) |',
          f'| PRs that wait on the slate repair to merge | 22 | {len([n for n in NODES if "R08.in/1" in preds(n) and not n.startswith("R08.in")])} (the PRs with a row that needs its roster rows) |',
          f'| serial steps to THE COUNT | 11 | 7 |',
          f'| closes | one at a time | readings side by side; S-R05\'s commit last |',
          f'| longest single session (rows) | 49 (two of them) | {max(collections.Counter(TRACK[h] for h in TRACK if h not in HELD and TRACK[h] not in ("COUNT", "R04.closer")).values())} (`R04.c4`: §3.10) |', '',
          '### 3.4 The day-one start set, the width, and how many sessions can usefully run at once', '',
          f'- **Start on day one: all {NTRK} tracks** of this repository (and both in `valoria-game`, once their one arrow is met). A track builds on its own branch whatever it waits on to merge; nothing in the graph holds a session back.',
          f'- **Merge with no wait at all: {wid[0]} PRs** ({", ".join(q(n) for n in sorted(by[0]) if n not in EXTERNAL)}). **{wid.get(1, 0)} more wait only on those** (layer 1), and {len([n for n in by.get(1, []) if n not in EXTERNAL and preds(n) == ["T0.in/1"]])} of them wait on nothing but `T0.in/1`\'s three rows.',
          f'- **Widest layer: {max(wid.values())} PRs.**',
          f'- **Sessions that can usefully run at once: {NTRK}**, one per track, from day one `[ASSUMPTION; Jordan to correct, §11 C4; v15 assumed nine and the first draft twelve rising to twenty]`. The basis:',
          f'  - *Cost.* Sessions started with `create_session` run in their own containers, so this container\'s four cores do not bound them. The cost is tokens and the coordinator\'s attention, not machines.',
          f'  - *Merge-conflict risk.* The tracks are not file-disjoint. The `WHERE` lines of the carried rows name `{hc.most_common(1)[0][0]}` for {hc.most_common(1)[0][1]} tracks; ' + ', '.join(f'`{f}` for {n}' for f, n in hc.most_common(8)[1:]) + f' (rows with no `WHERE` line add more). The edits are by field, key and function (§1.4.9), so a conflict is textual and is settled when the later PR merges `main`. The {len(CLASH)} identifiers that two or more tracks name each have one owner or a named order (§1.4.9); a clash that table does not list is `STOPPED` to the coordinator.',
          '  - *What does not bound it.* The graph: no PR waits on a slot. Splitting a long session further is possible where §3.10 lists separable components.',
          '- **If fewer sessions are run** than tracks, start the longest first so the long poles never wait for a slot: `R04.c4`, `R04.c6`, `R01.motion`, `R04.c3`, `R04.c7`, `R04.c3j`, `R04.c1`, `R01.era`, `R04.c5`; the trunk tracks and `R08.in` are short and go first in any case, because other PRs wait on them.', '',
          '### 3.5 The bottlenecks, and what was done about each', '',
          '| bottleneck | device | effect |', '|---|---|---|',
          '| every PR waited on a trunk close, which waited on three tracks | **no trunk close.** Each thing the close stood for has its own home: the base reading is taken by `T0.obs` on its branch; the stale pins are re-recorded once by `T0.in/1`; the reds are named by T0.06; the contact table and field goldens are `T0.mb`\'s | no PR waits on a trunk close; EQUAL PRs wait on no trunk row they do not need |',
          '| 22 PRs waited on the slate repair to merge, and it had no fallback | **the slate repair is a read-gate**: it is five roster and fixture rows and edits no function another track edits, so it orders readings, not merges | PRs merge when their lanes are green; their lines are read once the slate is on `main` |',
          '| the two longest sessions held 49 rows each | **each split into two tracks along its batches**: `R01.motion` into `R01.era` and `R01.motion`; `R04.c3` into `R04.c3` (the social verbs) and `R04.c3j` (the courts); and `R04.c5`\'s squad grid into `R04.c5g` | the hand-offs between them are small PRs (`R01.era/1`, 9 rows; `R01.era/2`, 7; `R04.c3j/1`, 2); the rest run side by side |',
          '| R01.readers (18 rows) stood in front of four tracks, each of which needed a different row of it | **the seven reader rows other tracks wait on moved into `T0.obs`** (B36.01, .02, .04, .16, .17, B38.01, .02), beside T0.02 and T0.04 | `R06.ch`, `R01.era/1`, `R04.c1/1` and `R04.c2d/1` wait on a 9-row EQUAL PR; the base reading is taken with the close classifier it will be compared on |',
          '| closes were serial and each re-ran 37 conjunct commands | **a close is a reading and a small commit**; readings run side by side; each distinct command runs once; a nine-row reading is shared by sha (§1.3) | the close tail is one step wide, not nine |',
          '| every merge re-read its realm line on the merged tree | **a reading stands until a PR that edits the same function merges** (§1.4.2 (c)) | merges are not a queue |',
          '| `R01.motion/1` was "the track less two rows" (47 rows) in front of R07.ch and R04.c1/2 | `R01.era/1`: the nine rows those two need, and that `R01.motion/1` needs | they wait on 9 rows |',
          '| every track waited on the whole of another track (first draft, kept) | **a small first PR** holding only what others wait on: `R04.c3/1` (4 rows), `R04.c4/1` (4), `R04.c6/1` (7), `R08.in/1` (5), `T0.in/1` (3) | a dependant waits on a few rows, not on forty |',
          '| one function edited by two tracks (first draft, kept) | **one owner**: `_eff_succeed` to R04.c2, `matter()` to R04.c2d, the Won fold to R04.c4w | three fixed orders between tracks removed |',
          '| R04.c3/1 waited on T0.in for the `test_cr27_lie` repair | B52.03 moved to `R04.c3/1`, beside the row that needs it | one arrow removed |',
          '| a blind reader discovered at a close costs a repair round (first draft, kept) | **the observer repairs land in the trunk** (T0.02, T0.04), each shown to read on a planted positive | every close starts with readers that can see |', '',
          f'**Rows moved by this version** ({len(F2_MOVES)}; each keeps its handle and `FORK:` text): to `T0.obs`: ' + ', '.join(h for h, t in F2_MOVES.items() if t == 'T0.obs') + '; to `R04.c3`: B52.03; to the new track `R01.era`: ' + ', '.join(h for h, t in F2_MOVES.items() if t == 'R01.era') + '; to the new track `R04.c3j`: ' + ', '.join(h for h, t in F2_MOVES.items() if t == 'R04.c3j') + '; to the new track `R04.c5g`: ' + ', '.join(h for h, t in F2_MOVES.items() if t == 'R04.c5g') + f'. **Rows moved by the first draft and kept** ({len(MOVES)}): ' + '; '.join(f'{h} to `{TRACK[h]}`' for h in MOVES) + f'. **Rows moved by the first fold and kept** ({len(R1_MOVES)}): ' + '; '.join(f'{h} to `{TRACK[h]}`' for h in R1_MOVES) + '.', '',
          '### 3.6 Every serial rule, put to the test', '',
          '| rule (v15, or the first draft) | verdict | why |', '|---|---|---|',
          '| trunk first: no PR merges before the trunk closes | **deleted** | It is a rule of the plan, not of CI (`main` has no required check). What it protected has a narrower home: the base reading (`T0.obs`, on its own branch), the one base re-record of the stale pins (`T0.in/1`, before hash-moving PRs: kept below), the owner of each red (T0.06). An EQUAL PR harms none of them |',
          '| the slate repair merges second | **changed to a read-gate** | `oblige` is about half of all acts today (48.3%, 60.5%, 49.9% of attempted acts at seeds 0, 1, 2, two seasons), so a realm line read before the repair is read on a slate about to change: the READING waits. `R08.in/1` edits roster rows and one fixture value, no function of `choose.py` or `options.py`, so no merge needs to follow it except the rows that need its roster rows |',
          '| each PR merges `main` and re-reads its realm line before every merge | **deleted** | No row needs it. A reading names its tree and stands until the same function is edited; the closer\'s union reading is the integration test |',
          '| PRs merge one at a time | **deleted** | git merges are atomic; nothing else requires a queue once the re-read is gone |',
          '| closes one at a time | **changed** | The reason was that each re-records the pins. The reading is separate from the commit: readings run side by side; a close commit merges `main` and re-records again if another landed first (minutes) |',
          '| S-R05\'s deletion group merges third | **deleted** (first draft) | an economy, not a dependency. Three names other tracks\' rows read were moved out of it to the closing group, so "no other track names its fields" is now true (checked against the carried texts: `removal_arm`, `telling_privacy` with `confidence.broken`; `nerve_gain`\'s one reader row is deferred) |',
          '| S-R07 closes after S-R04 closes | **changed to the PRs it reads** | R-07.c needs a fought field and the loser\'s write (`R04.c2`, `R04.c4/2`, `R04.c4w`), and B98.48 a pronounced sentence (`R04.c3j/1`); not S-R04\'s re-record |',
          '| whole tracks merge in a partial order | **changed to arrows between PRs** (first draft) | §3.5 |',
          '| S-R05 closes last | **kept** | §3.7 |',
          '| THE COUNT after all nine closes | **kept** | §3.7 |',
          '| only closers re-record pins | **kept for pins no lane reads; changed for pins a lane reads** | §1.3 (b), (c). It orders no two tracks |', '',
          '### 3.7 Serial constraints kept, each with its evidence', '',
          '| constraint | kind (§1.4.2) | evidence |', '|---|---|---|',
          '| a PR that moves a hash merges after `T0.in/1` | 2 (one key: the stored realm pins) | 11 of the 13 stored realm pins read red on this tree (the full run of 2026-12-15, §4.2): they are stale. Re-recorded together with a new mover, the mover would be absorbed into the old drift unnamed, which is how the realm hash came to be re-pinned eight times in a week in November. B52.01 also finishes the marker (six realm literals still sit in `test_task_draw.py` and not beside `SHIPPED`, AUD-L14c-03), so that a later mover turns no lane test red outside it. `T0.in/1` is three rows |',
          f'| the {nar} arrows of §3.1 | 1 and 2 | each names the row that needs and the row needed; all read from `DEPENDS ON` lines or card statements, none inferred from a file alone |',
          '| `T0.obs` before `R01.readers`, `R01.era/1`, `R06.ch`, `R04.c1/1`, `R04.c2d/1` | 1 | their rows build on B36.01, .04, .16, .17 and B38.01, .02 |',
          '| `T0.mb` before `R09.mb`, `R04.c5`, `R04.c5g` | 2 (the contact table; the field digests) | both are stale today (`export_mb_contact.py --check` refuses: `32c4cee2531c` against `e3394cacb70c`; `ci_golden_modes_check.py` fails all three modes); a second track measuring on the stale base would absorb the old mover into its own |',
          '| `R08.in/1` before `R03.in`, `R04.c3/2`, `R04.c6/2`, `R01.motion/2`, `R08.in/2` | 1 | S-R03.01 is a design row that reads the repaired slate before it is written; B51.20, B11F1.08 and B51.15 need the `larder` row B51.17 |',
          '| a track\'s own PRs, in order | 1 | the later PR holds rows that need the earlier one\'s |',
          '| S-R05\'s close commit lands last | 3, and a deletion | its deletion test reads every verb row after every track and every repair round that could start one: read on merged `main` today it would delete 40 of the 43 rows below the LIVE line |',
          '| THE COUNT after the nine close commits | 3 | it is the one reading of the whole, the one full-suite run, and where CI is read again (§1.4.7) |',
          '| a close commit merges `main` before it re-records | 2 (the pin files) | two re-records made against different tips would each overwrite the other\'s movers (the eight re-pins of November) |', '',
          'Nothing else is ordered. Two tracks that edit one function with no need of each other\'s edit merge in either order (§1.4.9, *free*). Collapsed to whole tracks the graph still has no cycle. Collapsed to lanes it has one (IN, MB, PC, SC, SE and WR each wait on another at some PR): lanes are not merge units, and the check output lists every arrow that crosses a lane.', '',
          '### 3.8 The schedule', '',
          'A wave is the set of PRs that can merge once the wave before it has. Its PRs merge in any order, each as soon as what it waits on is in and its lanes are green; a PR does not wait for the rest of its wave. Sessions start on day one, not in their wave.', '',
          '| wave | PRs that merge | each waits on (the rule arrow from `T0.in/1` is marked *) | close readings that can then be taken |', '|---|---|---|---|']
    closes_after = {}
    for sl in SLICES:
        ns = close_needs(sl)
        closes_after[sl] = max(LAY[n] for n in ns)
    closes_after['S-R05'] = 99
    closes_after['S-R01'] = max(closes_after['S-R01'], LAY['R04.c6/2'], LAY['R04.c4/2'])
    for l in sorted(by):
        ns = sorted(n for n in by[l] if n not in EXTERNAL)
        parts = []
        for n in ns:
            ps = preds(n)
            red = [p for p in ps if not any(p in {a for a in NODES if x in RCH.get(a, ())} for x in ps if x != p)]
            nm = [q(p) + ('*' if all(w.startswith('rule') for w in WHY[(p, n)]) else '') for p in red]
            parts.append(f'{q(n)}: {", ".join(nm) if nm else "nothing"}')
        cl = ', '.join(sl for sl in SLICES if closes_after[sl] == l) or '—'
        L.append(f'| {l} | {", ".join(q(n) for n in ns)} | {"; ".join(parts)} | {cl} |')
    L.append(f'| after wave {max(by)} | — | — | S-R05\'s close commit (last), then THE COUNT |')
    L += ['', '`R04.c1g` and `R09.kernel` (in `valoria-game`) follow `R04.c1/1` and `R09.engine` and are outside this order. A close reading listed in a wave may also wait on a read-gate (§3.9); S-R01\'s waits on `R04.c6/2` and `R04.c4/2` for that reason.', '',
          '### 3.9 Read-gates', '',
          'These order a reading, not a merge (§1.1). **Every realm line in this plan is read-gated on the slate repair (`R08.in/1`)**; that one gate is not repeated row by row. The others:', '',
          '| the line of | is read once this is on `main` | why |', '|---|---|---|']
    seen = set()
    for t in TRACK_ORDER:
        for a, d, w in READS.get(t, []):
            if (a, d) in seen or w.startswith('read on the repaired slate'): continue
            seen.add((a, d)); L.append(f'| {a} (`{node(a)}`) | {d} (`{node(d)}`) | {w} |')
    L += ['| the era-turn line and the strife line (`R01.era`, `R01.motion`) | a spell Event (B98.29, `R04.c6/2`) and a war the realm fights (`R04.c4/2`) | the era and strife lines need an emitter |',
          '| R04.c3j\'s case line and "a verdict read by a later act" | B36.07 (`R01.readers`) | the case thread is the reader |',
          '| R04.c4w\'s lines ("the beaten side leaves", `seize_place`) | a Won field in the realm (`R04.c4`\'s `field.won` line) | a 0 cannot tell "no retreat" from "no Won field" |',
          '| S-R06\'s ARC-47 line; S-R07\'s rival, kin and loser lines | B39.37 (`R04.c1/1`); B32.33, B37p.02 (`R04.c2`); B23.18 (`R04.c4w`) | rows that serve one requirement on another\'s track (§2.1) |', '',
          '### 3.10 The long sessions: what was split, and what can still be', '',
          'A track was split only along a cut that leaves each part with its own rows\' edges inside it or pointing one way. The splits made:', '',
          '| was | now | the hand-off |', '|---|---|---|',
          f'| `R01.motion`, 49 rows | `R01.era` ({len([h for h in TRACK if TRACK[h] == "R01.era"])} rows: the era, strands, who holds a seat and who knows it, the flow instruments) and `R01.motion` ({len([h for h in TRACK if TRACK[h] == "R01.motion"])} rows: grievance, gathering, defiance, the constitution, the strife-supply rows) | `R01.era/1` (9 rows) merges first: B51.01, .04, .05, .06 and .51 need B38.57, .04, .64, .59 and .58; `R01.motion/2`\'s B51.05 needs B11F2.07 (`R01.era/2`). No row of `R01.era` needs a row of `R01.motion` |',
          f'| `R04.c3`, 49 rows | `R04.c3` ({len([h for h in TRACK if TRACK[h] == "R04.c3"])} rows: documents, petitions, covenants, the instruments registry, the negotiation) and `R04.c3j` ({len([h for h in TRACK if TRACK[h] == "R04.c3j"])} rows: the docket, proceedings, sentences, pardons) | none by merge: the two share files and no function. Three readings cross: B27.17 waits on the registry, B28.31 and B28.36 on the docket (read-gates) |',
          f'| `R04.c5`, 26 rows | `R04.c5` ({len([h for h in TRACK if TRACK[h] == "R04.c5"])} rows: the duel) and `R04.c5g` ({len([h for h in TRACK if TRACK[h] == "R04.c5g"])} rows: the squad grid, B30.01 to .07) | none: the grid\'s rows form a component of their own and edit `modules/mass_battle/`, which the duel does not |',
          '| `R01.readers`, 18 rows | `T0.obs` (9 rows) and `R01.readers` (11 rows) | `T0.obs` first: the later reader rows build on B36.01 and B36.04 |', '']
    c4 = comps('R04.c4', 2); c6 = comps('R04.c6', 2); c7 = comps('R04.c7')
    L += [f'**Still long, and why.** `R04.c4` holds {len([h for h in TRACK if TRACK[h] == "R04.c4"])} rows, and {len(c4[0])} of its second PR\'s {sum(len(c) for c in c4)} form one connected component (the levy, the organising verbs, the field and the siege, with the {len(CHAIN)}-row chain of §3.2 inside it): one session must build it in order. The other {sum(len(c) for c in c4[1:])} rows of that PR fall in {len(c4) - 1} small components (' + '; '.join(', '.join(c) for c in c4[1:4]) + '; the rest single rows) and could be a second seat. `R04.c6`\'s second PR is ' + f'{sum(len(c) for c in c6)} rows in {len(c6)} components, the largest of {len(c6[0])} ({", ".join(c6[0])}): it can be cut almost anywhere. `R04.c7` is {sum(len(c) for c in c7)} rows with one component of {len(c7[0])} (the inquiry verbs in order). **The device:** a session that is running long tells the coordinator, who opens a second session on one of these components with a new disjoint id block (§1.4.5); the cut is by component, so no arrow is added. No such split is made in advance, because row counts are a proxy for session length and nothing has been measured.', '',
          '### 3.11 No device used here breaks a rule of CLAUDE.md', '',
          '| device | the rule it could break | why it does not |', '|---|---|---|',
          '| the named-reds list | no guard whose subject is process (§0.1 pt 5); no standing document (§0) | it is a reading written into one commit\'s body, not a test, a tool or a file under `registers/`; nothing parses it; it dies with the trunk |',
          '| the base reading | no standing document | written into the body of `T0.obs`\'s commit; closers quote it; no file holds it |',
          '| read-gates; realm lines read after a merge | nothing ships inert or turned off (§0.2) | the mechanism ships on and its switch lands in the same row (§1.2 pt 1); what waits is the reading, and a 0 still gets one repair round and then the revert |',
          '| lane-scoped merges and closes | the suite is a close step, at most once (§0.4) | it is §0.4\'s own rule: run the lane where a lane owns the edit. The full gates run twice in the whole plan: T0.06 and THE COUNT |',
          '| CI advisory | CI is the authoritative tier (§8) | §8 also records that `main` has no required check; the plan edits no workflow and disables no job; the posture is listed for Jordan (§11 C14) |',
          '| the coordinator telling a session a row has landed | no self-scheduling, no polling of an outside service (§11) | `send_message` to our own sessions is permitted; the coordinator arms no timer and ends its turn between merges; each track session\'s `methodology-execute` arms the one 20-minute checkpoint timer §11 allows |',
          f'| {NTRK} tracks under one plan | one active plan per lane (§2) | this plan is, on adoption, the one plan of all nine lanes; a track is a position of it, not a plan |',
          '| a PR re-recording a pin its lane reads | a re-pin only after the covered code is shown to have moved (§7); re-pins by group (§2) | the PR that re-records is the PR that moved the code, and says so; the stored realm pins stay with the closers and their groups (§1.3 (e)) |',
          '| the two audit rows and the audit conditions | change only what was requested; no audit-of-fixes round (§0) | folded once, on Jordan\'s word; findings that sit on no row of this plan are listed, not scheduled (§14) |', '',
          '### 3.12 What maximal parallelism costs', '',
          'Three costs, each listed for Jordan with a recommendation (§11 C4, C14):', '',
          f'1. **More merge-conflict surface.** {NTRK} branches open at once over `data/fixtures.py` ({hc["data/fixtures.py"]} tracks by their `WHERE` lines), `rosters.yaml` ({hc["rosters.yaml"]}) and `queries/world_q.py` ({hc["queries/world_q.py"]}). Each conflict is textual and local, but each costs the later session a merge of `main`.',
          f'2. **More sessions at once.** {NTRK} against v15\'s nine: more to pay for and more status lines for one coordinator to read.',
          '3. **Later detection of a cross-lane regression.** A PR runs its own diff\'s lanes; a break it causes in a lane it does not run is seen at the next close whose union diff reaches that lane, or at THE COUNT. The first draft\'s serial re-reads would have seen it sooner, at the price of the queue.', '',
          '### 3.13 What these checks cannot see', '',
          f'- **Edges are read from `DEPENDS ON` lines and from what a card states.** The whole line is read: the first cross-check cut each line at its first `EXISTS-IN-TREE` clause and so missed {HID} edges to open rows. Reading the whole line also picks up handles named in passing; the ones that are not orders are listed with their reason in the check output. A range written with both ends in full ("B41.02 to B41.12") is now expanded; the first draft read only its ends, which hid B41.13\'s edges to rows at THE COUNT. `GATE:` lines are read as well and reported apart.',
          f'- **A clause that names a batch and no handle** ("V12 Batch B12c (`distance_step`)") is not an edge. §9.2 lists the {NBATCH} such clauses on scheduled rows whose batch still has open rows, with the symbols each names and whether they are in the tree.',
          '- **A clash on a function is seen only if a `WHERE` line names the function.** A row whose `WHERE` names a file alone can hide one; §1.4.9\'s first-commit rule is the backstop.',
          '- **New rows have no `WHERE` or `DEPENDS ON` text.** Their edges are the ones their cards state, written by hand.',
          '- **No session length is known.** Layers count merges, not hours; the long poles are named by row count, which is a proxy.', '']
    return L
if __name__ == '__main__':
    t = '\n'.join(sec3()); print(len(t)); print(t[:6000])
