"""Sections 5 (the nine), 6 (verb ledger), 8 (after the nine)."""
from gen_e import *
SEC7 = {'IN': '§7.1', 'WR': '§7.2', 'SC': '§7.3', 'FA': '§7.4', 'MB': '§7.5', 'PC': '§7.6', 'FI': '§7.7', 'SE': '§7.8', 'GO': '§7.9'}
def sec5():
    L = ['## 5. The nine acceptance cards', '',
         'One card per requirement: its row today, its outcome, its conjuncts, the tracks whose realm lines its closer reads, and what the close reading waits on. The realm lines themselves are on the track cards of §7, so that a lane can be read alone; a closer reads the union. Seeds are 0, 1, 2 throughout; "2 of 3" means at least two of them. **A close is a reading and then a small commit (§1.4.3):** the closer runs its slice\'s lanes, reads the slice\'s realm lines at 4 seasons, takes or quotes the nine-row reading for its sha (§1.3), and lands a commit that writes its own row, re-records the stored realm pins and deletes the slice from this plan. Close readings run side by side. **A close certifies the list its body carries:** each clause of the outcome below, marked read true, reverted or cut, or left unread behind a named read-gate (§1.2 pt 4).', '']
    for sl in SLICES:
        L += [f'### {sl}. {TITLE[sl]}', '']
        ro = para_all(sl, 'Row today:')
        L.append(ro)
        own = [t for t in TRACK_ORDER if SLICE.get(t) == sl]
        L.append('**Realm lines read at the close:** those on the cards of ' + ', '.join(f'`{t}` ({SEC7[LANE[t]]})' for t in own if t != 'R05.thread') + '.')
        also = []
        for t in TRACK_ORDER:
            if t in FEED[sl] and SLICE.get(t) != sl:
                also.append(f'{fmt_handles(sorted(FEED[sl][t]))} on `{t}` ({SEC7[LANE[t]]})')
        if also: L.append('**Also read here** (rows that serve this requirement on another track; this closer reads their lines): ' + '; '.join(also) + '.')
        for lab in ('R-04.a, a bar', 'Conjuncts.', 'Also moves:'):
            p = para_all(sl, lab)
            if p: L.append(p)
        if sl == 'S-R04':
            p = para_all(sl, 'Closer:')
            L.append(p[p.index('**Not gating the close:**'):])
        waits = ', '.join(q(n) for n in close_needs(sl))
        extra = {'S-R01': ' Its era-turn and strife lines are read-gates on `R04.c6/2` (the spell Event) and `R04.c4/2` (a war the realm fights), so the reading is taken once those are in.',
                 'S-R05': ' **Its close commit lands last**, after every other close commit; its reading may start as soon as every PR has merged, and is taken again for any verb a later close\'s repair round touched. S-R05.06 is taken at this close.',
                 'S-R07': ' It does not wait on S-R04\'s close; `R04.c3j/1` is on the list because B98.48 reads a pronounced sentence, and `R04.c4/2` because R-07.c reads a fought field.',
                 'S-R09': ' B98.92 (`ceiling_form`, on `R04.c3`) is read by S-R04\'s closer and does not gate this close. GO.04 (`R09.kernel`, in `valoria-game`) is outside this repository\'s merge order and exempt (`ED-GO-0010`).',
                 'S-R04': ' Neither GO.08 (`R04.c1g`) nor flee (S-R04.c5.02, .03) gates it. R-04.c1\'s `argv` (`chronicle --seed 0`) exits 2 on this tree, because `--seasons` is now a required argument: this closer corrects the `argv` when it reads the conjunct.'}.get(sl, '')
        L.append(f'**Closer:** {CLOSER[sl]}. **The close reading waits on:** {waits}.{extra} **Pin boundary:** the union at this close (§1.3 (b))' + ({'S-R04': ', field goldens included if they moved', 'S-R09': ', field goldens included if R09.mb moved them', 'S-R05': ', the deletion group\'s encoding move included', 'S-R08': '; the slate repair\'s own merge is a declared reading (its PR body quotes the seed-0 hash before and after and names its movers)'}.get(sl, '')) + '.')
        L.append('')
    return L
# ---------------- verb ledger
def vrow(v, base):
    r = []
    for s in ('0', '1', '2'):
        x = base[s]['verbs'].get(v)
        r.append(x)
    return r
def today_cell(v):
    a = vrow(v, BASE2); b = vrow(v, BASE4)
    if a[0] is None: return 'formed 86; offered 0; attempted 0; executed 0 (seed 0, two seasons: the aperture\'s PER VERB table lists it; the other seeds were not read into this table)'
    f = lambda rs, k: ', '.join(str(x[k]) for x in rs)
    return f'formed {f(a, 0)}; attempted {f(a, 2)}; executed {f(a, 3)} · at four: attempted {f(b, 2)}; executed {f(b, 3)}'
VFIX = {
 'arrest': ('R04.c3j', 'S-R04.c3.02 (warrant row); B37.11, .12 (the guard roster and the detention basis, R04.c5); B51.21 (its reach row, R01.motion)'),
 'exchange': ('R04.c3', 'B28.13, B28.14 (design first)'),
 'marshal': ('R04.c4', 'B22.34 (release from `withheld_verbs`), then B23.13 (formation on a front)'),
 'surrender': ('R04.c4', 'B22.34 (release), then B23.14 (on a besieged place)'),
 'tend': ('R04.c2d', 'B37p.04; S-R08.03\'s cell'),
 'succeed': ('R04.c2', 'deaths (R04.c2d: B37.10); B32.14; B37p.03; B32.33'),
 'fight': ('R04.c5', 'B28.07; B37.13 (enmity); the five `test_strife_execution.py` reds fail at its formation on the held party (T0.05)'),
 'pardon': ('R04.c3j', 'B32.25, .26 (its effect on a computed sentence is held: §11)'),
 'speak': ('R04.c3j, R04.c3', 'S-R04.c3.01 (the docket, R04.c3j); B28.34, .35 (R04.c3)'),
 'determine': ('R04.c3j', 'S-R04.c3.01 (a matter docketed for a judge); B32.24; B44.02 (the Cut A verb set)'),
 'revoke': ('R04.c2', 'B32.14; S-R04.c2.02 (formation narrowed to the seats the exercised seat\'s rule reaches); D-38\'s row'),
 'open_case': ('R04.c3j', 'S-R04.c3.06 (declined at formation outside the bench\'s scope: every attempt today is refused `case.unauthorized`); B28.36; B51.20'),
 'accept': ('R04.c5', 'S-R04.c5.01 (its price paid; the one owner of its effect); S-R08.03\'s `challenge → accept` row cross-references it'),
 'research': ('R04.c7', 'B26.12'), 'give': ('R04.c3', 'B28.02, .33; B23.17 (a place, R04.c4w)'),
 'restore': ('R04.c6', 'S-R04.c6.02 (B12c\'s failed gate has no other successor)'),
 'tie': ('R05.del, HELD', 'S-R05.05 HELD with threadwork (it would revert the `tie / knot` split the B35 rows build on, and names no separable commit); exempt from the test until §11 C1 is answered'),
 'knot': ('HELD (R05.thread)', 'B35.30, .28, .24 (HELD; exempt from the test)'),
 'thread_read': ('HELD (R05.thread)', 'B35.07, .17; B36.10 (HELD; exempt from the test)'),
}
def sec6():
    a = T.index('## 2. The verb ledger'); b = T.index('## 3. Trunk T0')
    old = T[a:b]
    rows_ = [ln for ln in old.split('\n') if ln.startswith('| `')]
    vs = sorted(BASE2['0']['verbs'])
    ex2 = {v: [BASE2[s]['verbs'][v][3] for s in '012'] for v in vs}; ex4 = {v: [BASE4[s]['verbs'][v][3] for s in '012'] for v in vs}
    table_verbs = [re.match(r'\| `([^`]+)`', r).group(1) for r in rows_]
    live = [v for v in vs if v not in table_verbs]
    live0 = [v for v in live if 0 in ex2[v]]
    below_ex = [v for v in table_verbs if v in ex2 and any(ex2[v])]
    keep4 = [v for v in table_verbs if v in ex4 and sum(1 for x in ex4[v] if x > 0) >= 2]
    live_low4 = [v for v in live if sum(1 for x in ex4[v] if x == 0) >= 2]
    L = ['## 6. The verb ledger', '',
         f'All 72 rows of `engine/season/verb_table.yaml`. **State today** is read from the aperture on merged `main` (`e041d6b`, `PYTHONHASHSEED=0`): formed, attempted and executed at seeds 0, 1, 2 at two seasons, then attempted and executed at four. Verbs executed: {", ".join(str(sum(1 for v in vs if ex2[v][i] > 0)) for i in range(3))} of 72 at two seasons and {", ".join(str(sum(1 for v in vs if ex4[v][i] > 0)) for i in range(3))} at four (the aperture lists 71 rows; `knot` is formed for all and offered to none).', '',
         f'**LIVE ({len(live)}):** the rows v15 listed as executing at seed 0, two seasons: ' + ', '.join(f'`{v}`' for v in live) + f'. The list is a seed-0 snapshot. At two seasons {len(live0)} of them execute 0 at one seed or more (executed at seeds 0, 1, 2: ' + '; '.join(f'`{v}` {", ".join(map(str, ex2[v]))}' for v in live0) + f'), and {len(below_ex)} rows below the line execute at some seed (' + ', '.join(f'`{v}`' for v in below_ex) + '). A LIVE row that reads 0 in 2 of 3 at a close (' + ', '.join(f'`{v}`' for v in live_low4) + ' do at four seasons today) is reported by that closer and owned by the track that last touched it; it is not deleted.', '',
         '**Flags on LIVE rows** (the track that changes each): `challenge` (its answer `accept`: R04.c5), `comply` and `evade / defy` (one answer per writ, B43.11: R08.in), `covenant` (in-force reading B28.09: R04.c3), `declare`, `march` (cells B45.01: R06.ch), `forge` (a false copy of a held paper, B26.09: R04.c7), `lie` (a spoken lie\'s false item reaches the sitting, S-R04.c3.07: R04.c3), `move` (R04.c6 reading), `oblige` (R08.in narrows it), `petition` (its consumer `carry`: R04.c3), `surveil` (R04.c7), `train` (B22.13: R04.c6), `argue` (its pool, B28.34: R04.c3).', '',
         f'**Deletion test, for every row neither LIVE nor HELD:** S-R05\'s closer reads each row at 4 seasons × seeds 0, 1, 2 (never on seed 0 alone); a row executed at 0 seeds in 2 of 3 is deleted in S-R05\'s closing deletion group (`ED-IN-0409` (5) as the R-05.b ruling), unless §11 holds its design for Jordan. Read on merged `main` today the test would keep only {", ".join("`"+v+"`" for v in keep4)} of the {len(table_verbs)} rows below: that is the size of the work the tracks own, and why the test is read last. **HELD rows** (`knot`, `thread_read`, and `tie` while S-R05.05 is held) are exempt until Jordan answers hold-or-delete (§11 C1); `thread_read` and `tie` do execute at some seeds today and are not to be read as dead. The test cannot see a verb that executes and whose product nothing reads (`conspire`, `covenant`, `create_record`): that is the consequence row\'s shape, not this ledger\'s. A `scale:` key on a verb row is refused by the loader by design (a scale is the scope of the seat exercised, `Act.via`): no row adds one.', '',
         '| verb | today: seeds 0, 1, 2 at two seasons · at four | starts in | rows |', '|---|---|---|---|']
    for r in rows_:
        c = [x.strip() for x in r.strip().strip('|').split('|')]
        v = c[0].strip('`')
        start, pos = clean(c[2]), clean(c[3])
        if v in VFIX: start, pos = VFIX[v]
        L.append(f'| `{v}` | {today_cell(v)} | {start} | {pos} |')
    L += ['', '**New rows** a track adds face the same test at S-R05\'s close: `riot` (B38.84, R01.motion), `seize_place` (B23.04, R04.c4w), and the warrant row (S-R04.c3.02, R04.c3j). `weave`, `lock` (B35.11), `mend` (B35.14), `ward` (B35.19) are HELD with R05.thread and are not added while held.', '',
          '`withheld_verbs` (`engine/season/data/fixtures.py`) holds ten verbs today (the six army verbs, `marshal`, `surrender`, `craft`, `destroy_record`); it is emptied by R04.c4\'s, R04.c6\'s and R04.c7\'s rows, then deleted by S-R05.06.', '', '---', '']
    return L
def sec8():
    a = T.index('## 5. After the nine'); b = T.index('## 6. Every v14 batch')
    old = clean(T[a:b])
    old = old.replace('## 5. After the nine', '## 8. After the nine')
    old = old.replace("8 seasons × seeds 0, 1, 2 all-on against T0's base (HZ-C)", "8 seasons × seeds 0, 1, 2 all-on against the trunk's base (HZ-C)")
    old = old.replace("the L and D tables against T0's;", "the L and D tables against the trunk's;")
    old = old.replace("every §2 row started or deleted", "every §6 row started or deleted")
    old = old.replace("the open items (an unfinished flee; the HELD threadwork rows) listed.", "the open items (an unfinished flee; the HELD threadwork rows; every `[UNVERIFIED]` figure of §13 that its 8-season reading settles) listed.")
    old = old.replace("(§1.3 (a)) and the full gates run once", "(§1.3 (a)), the full gates run once")
    old = old.replace("B41's behaviour pins (B41.08 to .10, .14; B41.06's export is R04.c1's)", "B41's behaviour pins (B41.08 to .10, .14; B41.06's export is R04.c1's, so they wait on `R04.c1/1`)")
    a2 = '`FORK:81e389745:workplans/valoria_master_workplan_v12_part29.md#B41.08` … `_part29_cont.md#B41.14`'
    assert a2 in old
    old = old.replace(a2, '`FORK:81e389745:workplans/valoria_master_workplan_v12_part29_cont.md#B41.08`, `#B41.09`, `#B41.10`, `#B41.14`')
    for a_, b_ in (("against the trunk's base (HZ-C)", "against the base reading (HZ-C)"), ("the L and D tables against the trunk's;", "the L and D tables against the base reading;"),
                   ("Then the 13 `shipped_pin` tests become blocking in CI (§1.3 (a)), the full gates run once", "Then the 13 `shipped_pin` tests are re-selected (§1.3 (a)), the full gates run once"),
                   ("a red is owned by the last close (union rule (e)).", "a red is owned by the last close (§1.4.2 (e)).")):
        assert old.count(a_) == 1, a_
        old = old.replace(a_, b_)
    i_ = old.index('\n\n| handle | one line | owner | source pointer |')
    add_ = ('\n\n**Pass rule.** THE COUNT passes when all nine rows read `met` on its tree. A row that reads `partial` or `no` is listed with the conjunct that fails, the track that owns it and where it goes: back to that track for one repair round, or to Jordan with the reading. THE COUNT is not done on a list alone: the engine port below opens on a pass, or on Jordan\'s word.'
            '\n\n**What it certifies.** An engine that carries the nine requirements, each read on the shipped realm. Not the game: §11 C3 lists what no requirement names (an ending, saving, onboarding, character creation, the passage between scales), and nothing here builds them.'
            '\n\n**CI is read again here** (§1.4.7): THE COUNT\'s commit is the first whose CI result the plan waits on, and the deferred CI list is built on it (the `shipped_pin` job, the `export_mb_contact.py --check` line, and the audit items that need a workflow line changed), each as Jordan rules. B41.09\'s `halts` roster, a contract item, writes its own `ED-GO-` row from `R04.c1`\'s block under B41.13\'s rule; B41.08 and .10 re-run `--build` in their own commits and write none.')
    old = old[:i_] + add_ + old[i_:]
    return old.rstrip().rstrip('-').rstrip().split('\n') + ['', '---', '']
if __name__ == '__main__':
    t5 = '\n'.join(sec5()); t6 = '\n'.join(sec6()); t8 = '\n'.join(sec8())
    print(len(t5), len(t6), len(t8))
    print(t5[:3500]); print(t6[:2600]); print(t8[:900])
