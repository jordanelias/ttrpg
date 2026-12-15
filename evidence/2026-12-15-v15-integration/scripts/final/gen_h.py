"""Assemble the four parts, CHANGES, and write them."""
from gen_g import *
from vmap import VMAP
import os
OUTP = os.environ.get('V16OUT', '/tmp/claude-0/s/289966943522/scratchpad/fable2/out_repro/') + '2026-12-15-workplan-v16-definitive'
FIN = os.environ.get('V16FIN', '/tmp/claude-0/s/289966943522/scratchpad/fable2/out_repro/final/')
os.makedirs(FIN, exist_ok=True)
def sec13(plan_text):
    nu = plan_text.count('[UNVERIFIED'); na = plan_text.count('[ASSUMPTION'); ng = plan_text.count('[GAP'); ne = plan_text.count('[ENTRY'); nn = plan_text.count('[NOT REPRODUCED')
    return ['## 13. Unverified and uncertain', '',
     f'**Tags in this plan** (counted by script over the four parts): `[UNVERIFIED]` {nu}, `[NOT REPRODUCED]` {nn}, `[ASSUMPTION]` {na}, `[ENTRY]` {ne}, `[GAP]` {ng}. An `[UNVERIFIED]` figure gates nothing and is no control; the track or closer that needs it reads it itself.', '',
     '**What the eleven verifiers could not re-establish, by horizon.**',
     '- **Eight seasons, seeds 1 to 4** (PR #684\'s dumps, not kept): accepts and duels by seasons 2 to 5; 12 to 13 cohort deaths at seasons 5 to 7; the repeat-refusal table (16.2% and 12.5% of acts) and its per-verb counts; `covenant.offered` 181 to 192 and the content of Records; eras, strands and concluded strands; the matured-term share of strand moves; the draw split at seeds 1 and 2. THE COUNT\'s 8-season reading settles them; a track that needs one earlier reads it at 4 seasons.',
     '- **Three and six seasons** (PR #685\'s runs): the arc reader\'s 18 of 86, the persuasion rates, the scar counts over three seasons, `conviction.moved` over six.',
     '- **Stored readings not re-run on merged `main`:** R-01.a, .b, .c; R-02.b (stored 95; 550 on `a5271c2`); R-04.c2\'s `closed` and `responded`; the 99.8% of hearsay naming no teller (2026-12-06). R-05.a (`corpus_run --seasons 2`) is unread on every tree.',
     '- **PR #683:** the probes behind F-01, F-02, F-05 and F-12 are not in the tree; its revoke rates and its `confer` coverage figure did not reproduce and are not carried.',
     '- **PR #686:** seeds 3 and 4, the side-arm controls and the seed-0 four-season hash were not re-run; its parity control did not reproduce (S-R09.mb.02 carries that).',
     '- **PR #688 and PR #682:** the rank magnitudes and the module-scale yield split did not reproduce (the directions did); the bisect table names commits a shallow clone cannot open; `-m combat` was not run whole.',
     '- **One code reading:** that a loser\'s field write is labelled `body` (T0.04) needs a fielded battle.', '',
     '**What is uncertain in the plan itself.**',
     '- **The census is a regex** over v14\'s files: 657 rows. A missed open row is placed on a card by the first closer to find one.',
     '- **The edges** are the `DEPENDS ON` lines, read whole, and what cards state; §3.10 says what that cannot see. New rows\' edges are written by hand.',
     '- **Write sets** are the files `WHERE` lines name; owner files marked `[ENTRY]` are read by symbol at the track\'s open, and such a track names its functions in its first commit.',
     '- **No falsifier in this plan has been run.** Every count is a count above zero, not a balance claim (CLAUDE.md §7); the noise band is an assumption until a parent-against-parent spread is measured.',
     '- **Every "today"** was read on `e041d6b` before any trunk repair; the trunk\'s close re-takes the base (§4.2).',
     '- **Session lengths are unknown.** Layers count merges, not hours; the cap of §3.4 is an assumption.',
     '- **Drafted by this plan and marked for correction:** S-R01\'s falsifier (4); B38.59\'s war reader; B21s.04\'s kind placements; S-R01.motion.04\'s kind; the shape of B43.11\'s second edit; `argue`\'s pool owner; the homes of the two trunk readers; the session cap.',
     '- **The S-R09 field line\'s count** is `[GAP]`; R09.mb names it at its open, with a control.', '']
def changes_md():
    L = ['# CHANGES v15 to v16', '', 'Reference only (CLAUDE.md §0.05); feeds no tool; deleted with this folder. Written 2026-12-15 against merged `main` (`e041d6b`). It says where every harmonised cluster and every verified-wrong, changed or not-reproduced claim landed in `proposals/2026-12-15-workplan-v16-definitive.md` (four parts), and what changed in the plan\'s shape.', '',
         '## 1. The shape', '',
         '| v15 | v16 | why |', '|---|---|---|',
         '| cut by slice (nine cards), tracks listed under each | cut **by lane** (§7.1 to §7.9), each lane section readable alone; the nine acceptance cards kept as §5 | Jordan: by lane, interdependencies checked |',
         f'| one serial trunk `T0` | three trunk tracks (`T0.in`, `T0.mb`, `T0.obs`) and one close | parallel; the observer repairs (T0.02, T0.04) and the red triage (T0.05) are in it |',
         f'| a track is one PR | seven tracks land in two or three numbered PRs (`R08.in`, `R04.c3`, `R04.c4`, `R04.c6`, `R04.c2d`, `R01.motion`, `R04.c1`); {NPR} PRs in all | a dependant waits on a few rows |',
         f'| merge order: T0, slate repair, deletion group, then whole tracks in a partial order (no valid order as written: five two-track cycles and one loop of eight; a chain eight tracks long once the findings were folded) | arrows between PRs, computed, no cycle; the longest chain is {CP} PRs | §3 |',
         '| S-R07 closes after S-R04 closes; the deletion group merges third | S-R07\'s close waits on three PRs; the deletion group merges when ready | not load-bearing (§3.6) |',
         '| edges read from `DEPENDS ON` lines cut at the first `EXISTS-IN-TREE` clause (502 edges) | the whole line read; ' + str(HID) + ' more edges to open rows found, and the handful that are not orders named | the cut had hidden real edges (B37.13, .14 on B37.11, .12; B37.16 on B37.14) |', '',
         f'**Rows moved by v16** ({len(MOVES)}): ' + '; '.join(f'{h} to `{t}`' for h, t in MOVES.items()) + '.', '',
         f'**Rows moved by the first fold (r1) and kept** ({len(R1_MOVES)}): ' + '; '.join(f'{h} to `{t}`' for h, t in R1_MOVES.items()) + '. r1 placed B38.02 in R01.readers while B38.01 stayed in R06.ch, which made a two-track cycle; v16 moves B38.01.', '',
         '**Rows re-entered from deferred** (20), **deferred** (4), **cut** (2), **done on `main`** (2): listed under the table of §9.', '',
         '**New rows of v16:** T0.05 (red triage; PR #688 WP-4); S-R01.motion.04 (a `duty.*` kind for a matured term); S-R04.c2.06 (the plot terminal, design only); S-R04.c5.06 (the reach reading). New rows of the first fold, kept: T0.04; S-R01.readers.01; S-R01.motion.02, .03; S-R04.c2.04, .05; S-R04.c3.06, .07; S-R04.c4.05; S-R04.c6.03, .05; S-R04.c7.05; S-R06.ch.03, .04; S-R09.mb.02 to .04. Not carried from the PRs because already on `main`: PR #688\'s T0.04 (unarmed fixtures) and S-R04.c5.05 (`fight.refused`).', '',
         '## 2. The 247 harmonised clusters', '', '| cluster | disposition | owner in v16 | status |', '|---|---|---|---|']
    for r in H:
        line, tr = cluster_row(r)
        c = [x.strip() for x in line.strip().strip('|').split(' | ')]
        L.append(f'| {c[0]} | {r["disposition"]} | {c[2]} | {c[3]} |')
    L += ['', '## 3. The 27 clusters of PR #688 and the era, regime and strife file (131 rows)', '', '| cluster | rows | status | where it landed |', '|---|---|---|---|']
    for k, f, rs, s, wh, tr in K:
        L.append(f'| {k} | {rs[0].split("-")[0]}-' + ', '.join(x.split('-')[1] for x in rs) + f' | {s} | {wh} |')
    L += ['', '## 4. Every WRONG, CHANGED and NOT REPRODUCED verifier row', '', f'{len(VMAP)} rows of V01 to V11 (results that are not a plain CONFIRMED or UNVERIFIABLE, including "confirmed with a correction"). UNVERIFIABLE rows are carried only as `[UNVERIFIED]`; §13 of the plan lists them by horizon.', '',
          '| claim | verifier result | how v16 reflects it |', '|---|---|---|']
    res = {}
    for f in sorted(glob.glob(EV + 'verify/V*.tsv')):
        vid = f.split('/')[-1][:3]
        for r in csv.DictReader(open(f), delimiter='\t'):
            cid = r['claim_id'] if r['claim_id'].startswith('V') else f'{vid}-{r["claim_id"]}'
            res[cid] = (r['result'] or '').strip()
    for cid in sorted(VMAP): L.append(f'| {cid} | {res.get(cid, "?")} | {VMAP[cid]} |')
    L += ['', '## 5. v15 statements removed because they were false', '', '| v15 said | what is true (merged `main`) |', '|---|---|',
          '| c4 control: "the hostility rows removed, 0 wars, as today" | `war.declared` 2, 1, 2 at seeds 0, 1, 2, at two and four seasons |',
          '| c7 control for `research`: "parent sha, 0" | 0, 2, 4 at two seasons; 3, 3, 5 at four |',
          '| S-R03: "about one act in seven to eight" | 16.2% and 12.5% on dumps that were not kept (unverified) |',
          '| S-R08: "`oblige`: 48% of acts at a worth of 0.03" | 48.3%, 60.5%, 49.9%; median candidate worth 0.0255, median picked worth 0.47 |',
          '| S-R07: "`stance.moved` is 0 today, so the regard that leads four picks in five is fixed at build" | regard is computed when read; 769 of 7,310 pairs move (seed 0, two seasons) |',
          '| S-R06 hot key `scruple_temper` | the setting is `scruple_temperature` |',
          '| S-R04.c7.02 owner (as the reports read it): `[ENTRY]` | `proposal` |',
          '| "the retreat built in B22.29" | B22.29 holds no retreat: S-R04.c4.05 builds it |',
          '| `crossing_step` drafted against a BLOCKED row | B98.65 is a BUILD flip on a thread row, HELD |',
          '| B52.02 writes the id blocks | the adopting commit lands them; they start exactly at each lane\'s `next_free` |',
          '| "H-943 to H-946 become H-952 to H-955" (as if one row each) | each id is held by two rows; B25\'s four are renamed by line |',
          '| S-R05.01 deletes `rival_gain`; S-R05.02 deletes `Act.changes`; S-R05.03 deletes `engine/reference/degree-sweep/` | `rival_gain` is kept on by B98.16; `Act.changes` has two readers; the degree-sweep reference has 19 importers and is kept |',
          '| R-06.e "n of n" holds | 83 of 86 hold a vector |',
          '| R-03.c holds today | `test_scene_sequence.py` reads 6 passed, 1 failed |', '']
    return L
def build():
    head = open('txt/head1.md').read()
    head = head.replace('{{SEATS}}', seats_md()).replace('{{NPR}}', str(NPR)).replace('{{CP}}', str(CP))
    head = head.replace('fourteen rows moved to the track that needs them, and three of v15\'s serial items were relaxed (§3)', f'{len(MOVES)} more rows moved to the track that needs them, and four of v15\'s serial rules were relaxed (§3.6)')
    head = head.replace('eight merge two or three in a fixed order', 'seven merge two or three in a fixed order')
    head = head.replace('Cost: the three-seed aperture reading took about 40 minutes at two seasons and longer at four on a shared four-core container `[CONFIDENCE: low; one timing]`.', 'Cost: a season grows from about 26 s to about 185 s by season 7, so a 4-season, 3-seed close reading is minutes and THE COUNT\'s 8 × 3 is longer `[CONFIDENCE: low; one reader\'s timing]`.')
    head = head.replace('which hid 127 edges', f'which hid {HID} edges')
    p1 = head.rstrip('\n') + '\n\n' + '\n'.join(sec2() + sec3() + sec4())
    hdr = lambda n, what: f'# Valoria workplan v16, part {n} of 4: {what}\n\n## Status: PROPOSED; part of `proposals/2026-12-15-workplan-v16-definitive.md`, whose head (§1) governs. Reference only until adopted (CLAUDE.md §0.05).\n\n'
    p2 = hdr(2, 'the nine acceptance cards, the verb ledger, lanes IN and WR') + '\n'.join(sec5()) + '\n---\n\n' + '\n'.join(sec6()) + '\n## 7. The nine lanes\n\nOne section per lane, each written to be read alone by a session that opens it. Owner paths are under `engine/season/` unless they start with another root. A row\'s one line is a summary; its full text is at its source pointer. "Today" figures are from merged `main` (`e041d6b`, `PYTHONHASHSEED=0`, seeds 0, 1, 2) at the horizon stated.\n\n' + '\n'.join(sec7(['IN', 'WR']))
    p3 = hdr(3, 'lanes SC, FA, MB, PC, FI, SE and GO; after the nine') + '\n'.join(sec7(['SC', 'FA', 'MB', 'PC', 'FI', 'SE', 'GO'])) + '\n---\n\n' + '\n'.join(sec8())
    s10, st = sec10()
    body4 = '\n'.join(sec9()) + '\n' + '\n'.join(s10) + '\n' + open('txt/jordan.md').read() + '\n' + open('txt/adopt.md').read() + '\n'
    p4 = hdr(4, 'dispositions, findings, for Jordan, adoption, unverified') + body4
    p4 += '\n'.join(sec13(p1 + p2 + p3 + p4))
    return p1, p2, p3, p4
if __name__ == '__main__':
    parts = build()
    names = [OUTP + '.md', OUTP + '_part2.md', OUTP + '_part3.md', OUTP + '_part4.md']
    for n, p in zip(names, parts):
        open(n, 'w').write(p.rstrip('\n') + '\n'); print(n.split('/')[-1], len(p), p.count('\n'))
    open(FIN + 'CHANGES_v15_to_v16.md', 'w').write('\n'.join(changes_md()) + '\n')
    allt = '\n'.join(parts)
    print('leftover tags:', re.findall(r'\[(?:from )?(?:H\d{3}|V\d\d|ERS|PC688)[^\]]{0,40}\]', allt)[:10])
    print('placeholders:', re.findall(r'\{\{[A-Z]+\}\}', allt))
    print(sorted(collections.Counter(re.findall(r'§\d+(?:\.\d+)*', allt)).items(), key=lambda kv: [int(x) for x in kv[0][1:].split('.')]))
