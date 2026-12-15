"""Section 3 (parallelism analysis) and section 4 (orchestration)."""
from gen_b import *
SERVES['B98.92'] = 'S-R04'; FEED['S-R09'].pop('R04.c3', None); FEED['S-R04']['R04.c3'].append('B98.92')
def q(n): return 'the trunk\'s close' if n == 'T0' else f'`{n}`'
def sec3():
    L = ['## 3. The parallelism analysis', '',
         'The aim is the shortest elapsed time to a playable, NERS-compliant game. Elapsed time is set by the longest chain of PRs that must wait on one another, and then by the longest single track. This section prints the graph, the chain, what was done to shorten it, and what stays serial. Every figure here is the output of a script over this plan\'s own track map; the outputs are kept verbatim in the review folder\'s `CHECKS.md` until adoption.', '',
         '### 3.1 The graph between PRs', '',
         f'{NPR} PRs in this repository, the trunk\'s close, and 2 PRs in `valoria-game`. An **arrow** `A → B` means B merges after A. Two rules give most arrows and are not listed one by one: every PR merges after the trunk\'s close; every PR that reads the realm merges after the slate repair `R08.in/1` (§1.4.3 pt 3). The other arrows come from the rows: each is a `DEPENDS ON` of a v14 row (read from the whole line at `81e389745`), a fixed order on one function (§1.4.9), or an order a new row\'s card states. **Checked: no cycle** (a strongly-connected-component search over all {sum(len(v) for v in G.values())} arrows).', '',
         f'**The {len([a for a in ARROWS if not a[2]])} arrows that no other path implies:**', '',
         '| from | to | because |', '|---|---|---|']
    for a, b, imp in ARROWS:
        if not imp: L.append(f'| {q(a)} | {q(b)} | {why_text(a, b)} |')
    L += ['', '**Layers** (a PR sits one layer below the deepest PR it waits on; PRs in a layer are independent of one another):', '',
          '| layer | PRs | width |', '|---|---|---|']
    by = collections.defaultdict(list)
    for n, l in LAY.items(): by[l].append(n)
    names = {0: 'trunk tracks', 1: 'the trunk\'s close'}
    for l in sorted(by):
        ns = sorted(by[l])
        L.append(f'| {l} | {", ".join(q(n) + (" (other repository)" if n in EXTERNAL else "") for n in ns)} | {len([n for n in ns if n not in EXTERNAL])} |')
    L += ['', '### 3.2 The graph between rows', '',
          f'Over the {len(DEPTH)} scheduled rows (HELD and close-time rows left out) the longest chain of rows that need one another is **{len(CHAIN)} rows**, all inside one track: ' + ' → '.join(CHAIN) + f'. {DCNT[1]} rows need no other scheduled row; {sum(v for k, v in DCNT.items() if k <= 3)} sit within three steps of one. A chain inside a track costs no waiting on another session: one session builds it in order on its own branch. What costs waiting is a row that needs a row of another track, and those are the arrows of §3.1.', '',
          '### 3.3 The critical path', '']
    chains = longest_pr_chains()
    tails = sorted({' → '.join(q(x) for x in c[1:]) for c in chains})
    L += [f'**{CP} PRs deep.** Every longest chain starts at a trunk track and runs through the trunk\'s close, the slate repair and `R04.c3/1`:', '']
    L += [f'- any trunk track → {t}' for t in tails]
    L += ['', 'On each of them the two middle links are small by design: the slate repair is four roster rows (S-R08.01 to .03, B51.17), and `R04.c3/1` is three rows (B28.02, B28.05, S-R04.c3.07). The long poles are not on the chain\'s middle but at its ends: `R04.c3` (49 rows), `R01.motion` (49), `R04.c4` (43) and `R04.c6` (32) are the longest sessions, and two of the four (R04.c3, R01.motion) finish in a last-layer PR. **v15 as written had no valid merge order at all:** its cross-track `DEPENDS ON` edges held five two-track cycles and one loop of eight tracks. The first fold of the findings cleared them with seven row moves, at the price of a chain eight whole tracks long (the trunk, the slate repair, R04.c3, R01.motion, R04.c6, R04.c4, R04.c4w, R07.ch; nine merges with the deletion group\'s fixed third place).', '',
          'After the last PR come the closes, one at a time (§1.4.3 pt 5). Five slices can close while later PRs are still in flight (S-R09 once layer 2 has merged; S-R08, S-R02, S-R03 and S-R06 once layer 3 has), so when layer 5 merges the closes still owed are S-R01, S-R07 and S-R04, then S-R05, then THE COUNT: five more serial steps, eleven in all from the first trunk merge to THE COUNT.', '',
          '### 3.4 Width, and how many sessions can usefully run at once', '',
          f'The widest layer holds {max(len([n for n in v if n not in EXTERNAL]) for v in by.values())} PRs of this repository; 23 tracks exist here and every one may start on day one, because a track builds on its own branch and waits only to merge and to read its realm line. Nothing in the graph holds a session back. The cap is set by two costs, not by structure:', '',
          '- **Merge-conflict cost.** `data/fixtures.py` is edited by twenty tracks, `rosters.yaml` and `queries/world_q.py` by a dozen or more. The edits are by field, key and function (§1.4.9), so conflicts are textual and each is settled when a track merges `main` (§1.4.2 (b)); every extra live track adds one such merge per hot file to every other.',
          '- **Money and attention.** Sessions started with `create_session` run in their own containers, so this container\'s four cores do not bound them; the coordinator reads every status line and merges every PR.', '',
          '**Recommended: twelve live at once to begin, rising to all twenty non-trunk tracks once the trunk has closed** `[ASSUMPTION; Jordan to correct, §11 C4; v15 assumed nine]`. Start order, longest first, so the long poles are never the ones waiting for a slot: the three trunk tracks; the five that merge straight after the trunk (`R08.in`, `R01.readers`, `R09.mb`, `R09.engine`, `R05.del`); and the four long poles (`R04.c3`, `R01.motion`, `R04.c4`, `R04.c6`). The trunk tracks are short; as each ends its slot goes to the next of `R04.c5`, `R04.c1`, `R04.c7`, `R04.c2`, `R04.c2d`, `R04.c4w`, `R06.ch`, `R07.ch`, `R07.fi`, `R02.ch`, `R03.in`. Local runs in one container stay at four.', '',
          '### 3.5 The bottlenecks, and what was done about each', '',
          '| bottleneck | device | effect |', '|---|---|---|',
          '| v15\'s trunk was one serial track holding ten rows of three lanes (pins and reds; the contact table and field goldens; the readers) | **three trunk tracks with disjoint write sets**, `T0.in`, `T0.mb`, `T0.obs`, and one close that re-records once (§4.2) | the trunk takes as long as its longest track, not the sum |',
          '| every track waited on the whole of another track | **a small first PR** holding only what others wait on: `R04.c3/1` (3 rows), `R04.c4/1` (4), `R04.c6/1` (7), `R08.in/1` (4), `R01.motion/1` (the track less two rows) | a dependant waits on a few rows, not on forty |',
          '| `R04.c3` → `R01.motion` → `R04.c6` → `R04.c4` → `R04.c4w` → `R07.ch` in series (v15 with its findings folded) | **rows moved to the track that needs them** (below), and R01.motion\'s two rows that truly need R04.c3 put in a second PR | the chain is cut to `R04.c3/1` → `R01.motion/1`; R04.c6 and R04.c4/1 no longer wait on either |',
          '| `R07.ch` merged last of all (after R04.c2, R04.c2d, R04.c3, R04.c4w, R06.ch) | B32.33 and B37p.02 moved to `R04.c2`, B23.18 to `R04.c4w`; their lines are read by S-R07\'s closer | `R07.ch` waits only on `R01.motion/1` |',
          '| one function edited by two tracks (`_eff_succeed`, `matter()`, the Won fold of `_eff_march`) | **one owner**: `_eff_succeed` to R04.c2, `matter()` to R04.c2d (B37p.04, .05 moved in), the Won fold to R04.c4w (B23.18 moved in) | three fixed orders between tracks removed |',
          '| `marshal` and `surrender` were released by R04.c4 and formed by R04.c4w, so R04.c4w waited on nearly all of R04.c4 | B23.13, .14 moved to `R04.c4` | `R04.c4w` waits on `R04.c4/1` only |',
          '| R04.c5 waited on R04.c3 for the guard roster and the detention basis; R04.c7 for the docket; R09.engine for two settings; R04.c6 for the negotiation | B37.11, .12 to `R04.c5`; B44.02, B98.92 and B28.14 to `R04.c3` | `R04.c7` and `R09.engine` wait on no track; `R04.c5` waits on `R04.c3/1` |',
          '| R04.c1 waited on R04.c6 (`train`) and R06.ch on R04.c1 (ARC-47); R04.c6 on R01.motion (one row) | B22.13 and B47.08 to `R04.c6`; B39.37 to `R04.c1` | three arrows removed |',
          '| R01.readers and R06.ch each needed a row of the other (B38.02 needs B38.01; B38.03 needs B38.02): a cycle in the first fold of the findings | B38.01 (EQUAL) moved to `R01.readers` beside B38.02 | no cycle; R06.ch waits on R01.readers |',
          '| R04.c3\'s case line needed a reader in `chronicle.py`, which R01.readers owns | B36.07 moved to `R01.readers` | R04.c3 does not wait on R01.readers; its case line is a read-gate |',
          '| the deletion group held the third place in the train, in front of every track | it merges when ready (its fields are named by no other track) | one serial step removed |',
          '| S-R07\'s close waited on S-R04\'s close, which waits on sixteen PRs | it waits on the three PRs R-07.c reads (`R04.c2`, `R04.c4/2`, `R04.c4w`) | S-R07 can close before R04.c3/3, R04.c1/2 and the rest |',
          '| a blind reader discovered at a close costs a repair round | **the observer repairs land in the trunk** (T0.02, T0.04), each shown to read on a planted positive | every close starts with readers that can see |', '',
          f'**Rows moved by v16** ({len(MOVES)}; each keeps its handle and `FORK:` text): ' + '; '.join(f'{h} to `{t}`' for h, t in MOVES.items()) + f'. **Rows moved by the first fold and kept** ({len(R1_MOVES)}): ' + '; '.join(f'{h} to `{t}`' for h, t in R1_MOVES.items()) + '. B38.71\'s move is not needed to break a cycle; it is kept because its `DEPENDS ON` names R01.motion\'s B38.57 and B38.64.', '',
          '### 3.6 v15\'s serial rules, re-examined', '',
          '| v15 rule | kept or relaxed | why |', '|---|---|---|',
          '| T0 first: no track merges before it | **kept**, as "before the trunk\'s close"; the trunk itself is three parallel tracks | a red on an unrepaired base has no owner (§1.4.2 (e)), and a mover merged before the one re-record would be absorbed into it unnamed |',
          '| S-R08\'s slate repair merges second | **kept** for every PR that reads the realm or edits the chooser; **relaxed** for five PRs that do neither (§1.4.3 pt 3) | `oblige` is about half of all acts today (48.3%, 60.5%, 49.9% at seeds 0, 1, 2): a realm line read before the repair is read on a slate about to change. It is load-bearing for readings, not for harness, vector or module-scale PRs |',
          '| S-R05\'s deletion group merges third | **relaxed**: when ready | it was an economy (a smaller tree), not a dependency; its fields are named by no other track, and its own reading compares tallies with its parent\'s |',
          '| S-R07 closes after S-R04 closes | **relaxed** to the three PRs R-07.c reads | R-07.c needs a fought field and the loser\'s write on `main`, not S-R04\'s re-record |',
          '| S-R05 closes last | **kept** | its deletion test reads every verb row after every track that could start one, and its closing group deletes what is still off |',
          '| closes one at a time | **kept** | each re-records the union of pins on `main`\'s tip; two at once would re-record against each other (the eight re-pins of November) |',
          '| THE COUNT after all nine closes | **kept** | it is the one reading of the whole |',
          '| whole tracks merge in a partial order | **relaxed** to arrows between PRs | §3.5 |', '',
          '### 3.7 What stays serial, and why', '',
          f'1. **The trunk\'s close** before everything else (one step, after three parallel tracks).\n2. **The slate repair** before the {len([n for n in NODES if "R08.in/1" in preds(n)])} PRs that read the realm.\n3. **`R04.c3/1` before `R01.motion/1` and `R04.c5`**: R01.motion edits `proceeding_input` after S-R04.c3.07 hands it the act; R04.c5\'s challenge rows need a served document and a forgiveness (B28.02, B28.05).\n4. **`R01.motion/1` before `R04.c1/2` and `R07.ch`**: the seat\'s era and recap surfaces read the era and strand rows; a lapsed due reads `believed_holder`.\n5. **`R04.c4/1` before `R04.c4w`**; **`R04.c6/1` and `R09.mb` before `R04.c4/2`**; **`R04.c5` before `R04.c2d/2`**; **`R01.readers` before** the four PRs that edit its harness files.\n6. **A track\'s own PRs**, in order.\n7. **The nine closes and THE COUNT.**\n\nNothing else is ordered. Two tracks that edit one function with no need of each other\'s edit merge in either order, one at a time (§1.4.9, *free*).', '',
          '### 3.8 The schedule', '',
          'A wave is the set of PRs that can merge once the wave before it has: its PRs merge in any order, each as soon as the PRs it waits on are in. Sessions start earlier than their wave (§3.4).', '',
          '| wave | PRs that merge | each waits on (beyond the trunk\'s close; "slate" is `R08.in/1`) | closes that can then be taken |', '|---|---|---|---|']
    closes_after = {}
    for sl in SLICES:
        ns = close_needs(sl)
        closes_after[sl] = max(LAY[n] for n in ns)
    closes_after['S-R05'] = 99; closes_after['S-R04'] = max(LAY[n] for n in NODES if n.startswith('R04.') and n not in EXTERNAL)
    closes_after['S-R01'] = max(closes_after['S-R01'], LAY['R04.c6/2'], LAY['R04.c4/2'])
    for l in sorted(by):
        ns = sorted(n for n in by[l] if n not in EXTERNAL)
        if l == 0: w = 'nothing (they start on `main`)'; cl = '—'
        elif l == 1: w = 'the three trunk tracks'; cl = 'the trunk\'s (it is the close)'
        else:
            parts = []
            for n in ns:
                ps = [p for p in preds(n) if p != 'T0' and LAY[p] >= 2]
                red = [p for p in ps if not any(p in preds(x) or p in {a for a in NODES if x in RCH.get(a, ())} for x in ps if x != p)]
                nm = ['slate' if p == 'R08.in/1' else q(p) for p in red]
                parts.append(f'{q(n)}: {", ".join(nm) if nm else "nothing more"}')
            w = '; '.join(parts)
            cl = ', '.join(sl for sl in SLICES if closes_after[sl] == l) or '—'
        L.append(f'| {l} | {", ".join(q(n) for n in ns) if l != 1 else "the trunk\'s close (the base reading, §4.2)"} | {w} | {cl} |')
    L.append(f'| after wave {max(by)} | — | — | S-R05 (last), then THE COUNT |')
    L += ['', '`R04.c1g` and `R09.kernel` (in `valoria-game`) follow `R04.c1/1` and `R09.engine` and are outside the train.', '',
          '### 3.9 Read-gates', '',
          'These order a reading, not a merge (§1.1). The reading is taken, and a 0 acted on, only once the named row is on `main`:', '',
          '| the line of | is read once this is on `main` | why |', '|---|---|---|']
    seen = set()
    for t in TRACK_ORDER:
        for a, d, w in READS.get(t, []):
            if (a, d) in seen: continue
            seen.add((a, d)); L.append(f'| {a} (`{node(a)}`) | {d} (`{node(d)}`) | {w} |')
    L += ['| S-R01\'s falsifier (4)(a), (b) (`R01.motion`) | a spell Event (B98.29, `R04.c6/2`) and a war the realm fights (`R04.c4/2`) | the era and strife lines need an emitter |',
          '| R04.c3\'s case line and \'a verdict read by a later act\' | B36.07 (`R01.readers`) | the case thread is the reader |',
          '| S-R04.c1.01\'s seat-impact reading (`R04.c1/1`) | the slate repair (`R08.in/1`) | a reading on the realm |',
          '| S-R06\'s ARC-47 line; S-R07\'s rival, kin and loser lines | B39.37 (`R04.c1/1`); B32.33, B37p.02 (`R04.c2`); B23.18 (`R04.c4w`) | rows that serve one requirement on another\'s track (§2.1) |', '',
          '### 3.10 What these checks cannot see', '',
          f'- **Edges are read from `DEPENDS ON` lines and from what a card states.** The whole line is read: the first cross-check cut each line at its first `EXISTS-IN-TREE` clause and so missed {HID} edges to open rows, among them B37.13 and B37.14 on B37.11 and B37.12, B37.16 on B37.14, and B38.76, .77 on the era rows. Reading the whole line also picks up handles named in passing; the {len(OVERRIDE)} that are not orders are listed with their reason in the check output. `GATE:` lines are read as well and reported apart: a gate that names another track\'s row is a read-gate candidate, not an arrow.',
          '- **A clash on a function is seen only if a `WHERE` line names the function.** A row whose `WHERE` names a file alone can hide one; §1.4.9\'s first-commit rule is the backstop.',
          '- **New rows have no `WHERE` or `DEPENDS ON` text.** Their edges are the ones their cards state, written by hand.',
          '- **No session length is known.** Layers count merges, not hours; the long poles are named by row count, which is a proxy.', '']
    return L
