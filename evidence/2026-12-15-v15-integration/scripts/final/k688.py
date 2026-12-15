"""The 131 rows of PR #688 and the era, regime and strife file, clustered on (owner file::function, the observable that is wrong)."""
import csv, re
def rng(pre, spec):
    out = []
    for part in spec.split(','):
        part = part.strip()
        if '-' in part:
            a, b = part.split('-'); out += [f'{pre}-{n}' for n in range(int(a), int(b) + 1)]
        else: out.append(f'{pre}-{part}')
    return out
K = [
 ('K01', '`world_q.py::kit_of` and the H-350 row: kits were said to be all the default; four distinct kits ship (39, 4, 2, 1 over 46 persons); the row\'s text was wrong', rng('PC688', '1,6,26,38,39,40,48,56,61,67'), 'built', 'PR #682 corrected the row and the ranks; S-R04.c5.04 leaves the plan; the rank order and `kit_of`\'s holdings-before-residence order join §11\'s drafted-content list', 'R04.c5'),
 ('K02', 'the `fight` row: it never fires, and the break is at the choice (formed 6, attempted 0 at seed 0; formed 0 at seeds 1, 2), not at forming', rng('PC688', '2,13,33,52,60,70'), 'planned', 'R04.c5\'s realm line quotes the four funnel counts for `fight`, `accept`, `capture`, `challenge`; B28.07, B37.13 own the verb', 'R04.c5'),
 ('K03', 'combat outcomes already ruled or deliberate: heavy-armour stalemate, a yield under death terms, the self-fight refusal, the pool floor', rng('PC688', '3,10,12,14,15,34,35,36,37,43'), 'cut', 'ladder steps 1 and 3: ruled (Jordan, 2026-06-02) or deliberate; nothing to build', '—'),
 ('K04', 'reds on `main` that no row named, and their movers (the bisect table; four of five partition reds already red at PR #657; nine season-loop reds never bisected)', rng('PC688', '4,5,16-23,31,32,46,51,58,62,63,71-76'), 'planned', 'T0.05 (T0.in); the partition gate is re-run by T0.mb after the contact table\'s export and read by R09.mb', 'T0.in'),
 ('K05', 'stale and settled hole-register rows of the combat lane; the dedupe key for hole rows', rng('PC688', '7,53,55'), 'planned', 'T0.03 trims them; new rows come only from a track\'s block (§4.5)', 'T0.in'),
 ('K06', 'the `fight` row\'s refusal kind was named for `kill`, not for its verb', rng('PC688', '8,27,28,41,49,59,68'), 'built', 'PR #682 renamed it `fight.refused`; the realm hash did not move (seed 0, two seasons). Two of its named falsifiers sit in tests that already fail at `fight` formation: T0.05 re-arms them', 'R04.c5'),
 ('K07', 'reach decides fights: a reach weapon beats an arming sword unless the swordsman is armoured', rng('PC688', '9,44,45,77'), 'held for Jordan', '§11 C11; S-R04.c5.06 reads it at B37.18; no re-tune is built', 'R04.c5'),
 ('K08', 'flee and the unfilled `Surrender.accepted`', rng('PC688', '11'), 'planned', 'S-R04.c5.02, .03 (design first; does not gate S-R04\'s close)', 'R04.c5'),
 ('K09', 'three combat roster fixtures lacked the unarmed record', rng('PC688', '29,42,50,57,64,69'), 'built', 'PR #682 added it (two fixtures were computed by hand where no generator was found, a departure its own plan flagged); whether amended P15 reaches module-scale fixtures is §11 item 7', 'T0.in'),
 ('K10', 'the trunk\'s falsifier could not read lanes it did not run', rng('PC688', '30'), 'planned', 'T0.in\'s tests gain `combat`, `pc_season`, `fi_season`', 'T0.in'),
 ('K11', 'merge order of PR #682 against the register trim', rng('PC688', '54'), 'built', 'PR #682 merged first; T0.03 deletes the rewritten H-263 and H-350 rows', 'T0.in'),
 ('K12', 'no package touches P-01..P-15 or `architecture/`; the merge with `main` was clean', rng('PC688', '24,25'), 'reading', 'no build', '—'),
 ('K13', '`tools/export_season_registries.py` writes its artifact on any flag but `--check` (`--help` included)', rng('PC688', '47'), 'reading', '§1.4.9\'s generated-file rule names it; no row owns a fix `[UNVERIFIED: the PR\'s reading, not re-run]`', '—'),
 ('K14', 'what PR #688 did not verify (seeds of the 13 pins, generators not located, reach figures)', rng('PC688', '65,66'), 'reading', '§13', '—'),
 ('K15', '`sigma.py::proceeding_input`: proceedings do run today, all under `(plain, crown, peace)`; B51.06 is a MOVER and waits on no docket', rng('ERS', '1,2,11,26,27,39,40,49'), 'planned', 'B51.06 (R01.motion/1), read-gated on a B38.59 condition emitter', 'R01.motion'),
 ('K16', 'era and regime never turn in a realm: the head seat never changes hands; B38.59\'s war rows cannot see a declared war', rng('ERS', '3,10,12,13,32,41,50,51'), 'planned', 'B38.57 to .59 with the war-reader edit `[ASSUMPTION; Jordan to correct]`; B51.01\'s line is HAND until B51.52\'s Record route', 'R01.motion'),
 ('K17', 'strand conclusions: `covenant.offered` concludes nothing today (degree `None`); the list move of the resolution plan\'s BR-1 step 4 misread the roster', rng('ERS', '4,5,14,24,28,35,36,42,46'), 'planned', 'B38.60 as written, plus its covenant clause in R01.motion/2 after B28.09; S-R01.motion.02. To Jordan only if the clause cannot avoid touching `concludes` (§11)', 'R01.motion'),
 ('K18', 'a matured duty term\'s `tenure.closed` reads as a seat lost in the strife flow', rng('ERS', '6,22,23,30,43'), 'planned', 'S-R01.motion.04 (a `duty.*` kind in `never`) `[ASSUMPTION; Jordan to correct]`; B21s.04\'s instrument refinement', 'R01.motion'),
 ('K19', 'B21s.04 is not hash-EQUAL: eight emitted kinds must each be placed in a strife list', rng('ERS', '7,15,34,44'), 'planned', 'B21s.04 reclassed MOVER where a kind enters `opens` or `joins`; default placements drafted `[ASSUMPTION; Jordan to correct]`', 'R01.motion'),
 ('K20', 'v15 flipped B38.61\'s vacancy mark on, which `ED-WR-0024` R-25 struck', rng('ERS', '9,21,45'), 'cut', 'B38.61 and B98.77 are cut (ladder step 1); no code to delete: the setting does not exist', '—'),
 ('K21', 'the strife lists are independent of the planned work; two finding statuses were mis-stated', rng('ERS', '16,37,38'), 'reading', 'no build', '—'),
 ('K22', 'strand lapse, grievance, gathering and defiance are independent of these findings', rng('ERS', '17,18,48'), 'reading', 'their own realm lines (R01.motion)', 'R01.motion'),
 ('K23', 'the chronicle is independent of era, regime and strife; no brief overwrites ratified canon; the three switches are built on', rng('ERS', '8,19,20'), 'reading', 'no build', '—'),
 ('K24', '`turmoil_vassal_war_on` ships `False`, kept off by `ED-WR-0025` (3), and no plan names it', rng('ERS', '25'), 'held for Jordan', '§11 C12', 'R01.motion'),
 ('K25', 'eight-season readings of eras, strands and matured terms', rng('ERS', '29,31,54'), 'reading', '§13: `[UNVERIFIED]`, dumps not kept', '—'),
 ('K26', 'the famine the runs show is not B38.59\'s `dearth`: a MATTER shortfall emits nothing', rng('ERS', '33'), 'planned', 'S-R01\'s falsifier (2) control restated; a read-gate on R04.c6\'s B98.29', 'R01.motion'),
 ('K27', 'no realm line would show era, regime and strife moving play', rng('ERS', '47,52,53'), 'planned', 'S-R01\'s falsifier (4) `[ASSUMPTION; Jordan to correct]`; regime as a camp of shared opinion is untraced `[GAP]` (§11 C3)', 'R01.motion'),
]
if __name__ == '__main__':
    rows = [r[0] for r in csv.reader(open('/home/user/ttrpg/evidence/2026-12-15-v15-integration/harmonise/rows_688_intersection.tsv'), delimiter='\t') if r and re.match(r'(PC688|ERS)-\d+$', r[0])]
    cov = [x for k in K for x in k[2]]
    import collections
    print(len(rows), 'rows;', len(K), 'clusters; missing', sorted(set(rows) - set(cov)), 'dup', [x for x, n in collections.Counter(cov).items() if n > 1], 'unknown', sorted(set(cov) - set(rows)))
