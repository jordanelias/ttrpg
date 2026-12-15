"""Second Fable: the fold of PR #692 (critic verdicts on the 2026-12-15 code audit). One row per finding id; the disposition map is hand-written."""
import json, collections, re
R692 = json.load(open('r692.json'))
BYID = {r['row_id'].replace('AUD-', ''): r for r in R692}
D = {}
def put(cls, where, ids):
    for i in ids.split():
        assert i in BYID, i
        assert i not in D, i
        D[i] = (cls, where)
# --- scheduled as rows
put('row', '`R04.c4` (row AUD-L09b-01)', 'L09b-01')
put('row', '`R04.c4` (row AUD-L09b-05)', 'L09b-05')
# --- conditions on a placed row or track (bind when the row edits that function)
put('condition', 'B52.01 (`T0.in/1`)', 'L13-01 L14c-03')
put('condition', 'B52.05 (`T0.mb`)', 'L13-02 L09c-01 L13-04')
put('condition', 'B38.01 (`T0.obs`)', 'L06b-10')
put('condition', 'B11F2.05 (`R01.era/2`)', 'L07a-01')
put('condition', 'B98.08 (`R02.ch`)', 'L06b-01')
put('condition', 'B41.02 (`R04.c1/1`)', 'L11b-12')
put('condition', '`R04.c2` (when it edits `data/cast.py`)', 'L05a-05')
put('condition', 'B37.14, B37.12 (`R04.c5`) and S-R04.c3.02 (`R04.c3j`)', 'L01a-03')
put('condition', '`R04.c5` (when it edits `combatant.py`, `wrapper.py`)', 'L08-06')
put('condition', 'B30.03 (`R04.c5g`)', 'L09b-09')
put('condition', '`R04.c4` (`effects_army.py`)', 'L01a-05')
put('condition', 'B22.22 (`R04.c4`)', 'L01a-10')
put('condition', '`R04.c4` (when it edits `orderofbattle.py`, `massbattle.py`)', 'L09b-06 L09a-02')
put('condition', '`R04.c4` (after AUD-L09b-05)', 'L09b-08')
put('condition', '`R04.c6` (when it edits `effects_economy.py`, `effects_founding.py`)', 'L01a-04')
put('condition', 'S-R04.c6.01 (`R04.c6`): the `_relocate` half only', 'L01a-06')
put('condition', 'B19.68 (`R09.mb`)', 'L09b-04')
put('condition', 'S-R09.mb.03 (`R09.mb`)', 'L09b-12')
put('condition', '`R09.mb` (when it edits `config.py`)', 'L09a-01')
put('condition', '`R09.mb` (when it edits `rally_check`)', 'L09b-10')
# --- an existing row already owns it (the audit adds no work)
put('owned', 'B37.14 (`R04.c5`) builds the branch', 'L01b-15')
put('owned', 'B98.08, B98.12, B98.25, B98.95 flip the named settings; what is still at control at S-R05\'s close goes to S-R05.06', 'L01b-08')
put('owned', 'B98.18 (`R07.fi`) switches `notice_arm` on; the delete option is not taken', 'L02-05')
put('owned', 'B98.14, B98.08, B98.27 own the settings; `intent_disclosure` is S-R05.01\'s; `risk_gain` goes with deferred B98.15', 'L03-03')
put('owned', 'B98.38 (`R04.c5`) sweeps `CARRY_CLOSE_K`: kept', 'L08-03')
# --- the deletion group
put('deletion', 'S-R05.01 (`R05.del/1`), listed for overrule: a Layer-1 file names `entrenchment`', 'L06b-06')
put('deletion', 'S-R05.03 (`R05.del/1`), corrected scope', 'L04-04 L05a-09 L06a-02 L04-08 L07a-02')
put('deletion', 'S-R05.03 (`R05.del/1`), listed for overrule: `ED-SC-0032`', 'L04-03')
put('deletion', 'S-R05.06 (the closing group), after B43.04\'s reading in `R04.c2`, which prints from it', 'L03-04')
put('deletion', 'S-R05.03 (`R05.del/1`), added', 'L05a-07 L13-08 L05a-08 L05b-08 L06b-07 L04-13 L04-12 L01a-08 L07b-08 L07b-02 L09a-15 L09c-11 L09c-06 L10-12 L15a-01 L13-10 L10-04')
put('deletion', 'S-R05.04 (`R05.del/1`)', 'L11a-02 L11a-05 L11a-03 L15a-02 L11b-02 L11b-03 L13-05 L12-02')
# --- CI-only: deferred to THE COUNT
put('deferred (CI)', '§1.4.7, the deferred CI list', 'L11a-04 L11a-08 L12-15 L12-11 L12-10')
# --- held with threadwork
put('held', 'with `R05.thread` (§11 C1)', 'L02-09 L10-05 L10-08')
# --- fixed / dropped / no action
put('fixed', 'PR #691 removed the entry; `.claude/settings.json` no longer names it', 'L12-01')
put('dropped', 'REFUTED: the three sibling tests scan different things for different rules', 'L15b-10')
put('dropped', 'REFUTED on `rebind` (`systems/mass_battle/sim/variant.py:82` calls it); the `combat.round` half was inconclusive and is not carried', 'L16-02')
put('no action', 'kept: `engine/reference/degree-sweep/` stays (§11, listed for overrule)', 'L04-05')
put('no action', 'the critic: the off branches ship on and tests read them; nothing to delete', 'L01a-11')
put('no action', 'the critic: disclosed in comments; note only', 'L01b-10 L03-13 L05a-15 L01b-14')
put('no action', 'the critic: the fix cannot work as stated (`edges_of` is keyed by subject); a new object-keyed index is not scheduled', 'L01b-05')
put('no action', 'the critic: `SystemExit` is the repository\'s loader convention (H-115) and tests assert it', 'L03-10 L05a-04 L05b-06')
put('no action', 'the critic: a kept guard (CLAUDE.md §0.1 pt 5); nothing to change', 'L11a-10')
put('no action', 'the critic: none proposed', 'L05b-12 L06b-12 L07b-13 L12-16 L16-10 L14c-11')
put('no action', 'B18.07 prescribes the two readers; no harm shown', 'L04-11')
put('no action', 'the critic: not recommended without a ruling (the lattice goldens pin it)', 'L09a-05')
put('no action', 'the critic: re-keys every seeded draw; `04` was amended (A-30, A-97) on this point', 'L09a-12')
put('no action', 'four files are enrolled as frozen parity oracles by a test (five, by the spot-check); kept like degree-sweep', 'L15a-10 L15a-11')
for i in BYID:
    if i not in D: D[i] = ('residue', '')
CLS_ORDER = ['row', 'condition', 'owned', 'deletion', 'deferred (CI)', 'held', 'fixed', 'dropped', 'no action', 'residue']
GROUP_TITLE = {'L01a': 'loop effects (a)', 'L01b': 'loop steps (b)', 'L02': 'state', 'L03': 'decision and boot', 'L04': 'dice engine, seam, substrate', 'L05a': 'data (a)', 'L05b': 'data (b)',
               'L06a': 'queries: world', 'L06b': 'queries: person, faction', 'L07a': 'harness (a)', 'L07b': 'harness (b)', 'L08': 'modules: combat', 'L09a': 'modules: mass battle (a)', 'L09b': 'modules: mass battle (b)',
               'L09c': 'mass battle: sim and tables', 'L10': 'other modules and oracles', 'L11a': 'tools (a)', 'L11b': 'tools (b)', 'L12': 'skills, settings, workflows', 'L13': 'registries and artifacts',
               'L14a': 'season tests (a)', 'L14b': 'season tests (b)', 'L14c': 'season tests (c)', 'L15a': 'unit tests (a)', 'L15b': 'unit tests (b)', 'L16': 'cross-cutting'}
def esc(s):
    return re.sub(r'\s+', ' ', s or '').replace('|', '/').strip()
def sentence(r):
    """The finding as the critic leaves it: CONFIRMED -> the finding; PARTLY -> the critic's correction only."""
    v = r['critic_verdict'].upper()
    if v.startswith('PARTLY'): return 'Corrected: ' + esc(r['critic_corrections'])
    if v.startswith('REFUTED'): return 'Refuted: ' + esc(r['critic_corrections'])
    c = esc(r['critic_corrections'])
    return esc(r['observed']) + ((' Critic: ' + c) if c and c.lower() not in ('none', 'none.') else '')
def verdict(r):
    v = r['critic_verdict'].upper()
    return 'PARTLY' if v.startswith('PARTLY') else 'REFUTED' if v.startswith('REFUTED') else 'CONFIRMED'
def risk(r):
    return esc(r['behaviour_or_hash_risk']) or 'none'
def counts():
    return collections.Counter(D[i][0] for i in D)
def sec103():
    c = counts(); vc = collections.Counter(verdict(r) for r in R692)
    L = ['## 14. The code audit of 2026-12-15 (PR #692): where each of its 215 attacked findings went', '',
         '**What it is.** A find-only audit of `engine/season`, `modules`, `tools`, `tests` and the registries, run in 26 **audit groups** (coded L01a to L16; these are groups of files the audit read, NOT the nine lanes MB, PC, FI, SC, FA, WR, IN, GO, SE). PR #692 holds only its critic stage: the findings attacked (`evidence/2026-12-15-code-audit/critics/in/C1.md` to `C6.md`) and the critic\'s verdict on each (`critics/out/C1.md` to `C6.md`). Only findings tagged dead or inert, duplicate owner, logic bug, hard-coded fact, asymmetry, layering, error handling or scripting drift (or quoting an architecture row) were attacked: 215, of which the critic left ' + f'{vc["CONFIRMED"]} CONFIRMED, {vc["PARTLY"]} PARTLY (with corrected figures) and {vc["REFUTED"]} REFUTED; none was unverifiable.', '',
         '**The rules of this fold** (Jordan, 2026-12-15, relayed: *"Final Fable to fold in PR#692 into workplan"*):', '',
         '1. The critic\'s corrected figure and adjusted fix govern, never the audit group\'s original. A PARTLY finding is carried in the critic\'s words only; a REFUTED one is dropped, with the reason.',
         '2. The dedupe key is the earlier work\'s: owner file and function, and the observable that is wrong. A finding an existing row already owns adds no work (**owned**). A finding in a FUNCTION a track\'s row edits becomes a **condition** on that row: it binds when the row edits that function, in the same commit, and not otherwise. Sharing a hot file is not enough: `world_q.py`, `fixtures.py`, `rosters.yaml`, `person_q.py`, `choose.py` and `options.py` are each edited by many tracks, and a cleanup hung on a file would land on whichever track came first.',
         '3. Dead code and unearned settings go to lane IN\'s **deletion** group (S-R05.01, .03, .04), inside the held thread rows and the degree-sweep item of §11.',
         '4. A logic bug, an inert branch or an asymmetry that breaks a premise of one of the nine is a **row** of the track that owns the function. Two findings qualify (both in `modules/mass_battle/`, both on R-04.c4\'s premise sentences).',
         '5. A cleanup that sits on no broken link, changes no observable behaviour and names no function a row edits is **residue**: listed below by owner with its verdict, NOT scheduled (CLAUDE.md §0: change only what was requested; report the rest). Three kinds of residue are named because they are tempting: splitting or re-housing a hot file (`world_q.py`, `gate.py`, `sigma.py`, `pool.py` and `edge.py`, `options.py::_opening_set`) is not done while ' + 'tracks are open on it; a fix whose hash risk the critic marks HIGH is not made without a ruling; a process tool\'s tidy-up is not game work.',
         '6. Every fix that could move a hash or a byte-identical id carries the critic\'s risk note in the last column. No fix is scheduled that the critic says cannot work as stated.', '',
         f'**Counts.** {c["row"]} rows; {c["condition"]} conditions on placed rows; {c["owned"]} already owned; {c["deletion"]} into the deletion group; {c["deferred (CI)"]} deferred with the CI-only items; {c["held"]} held with threadwork; {c["fixed"]} fixed since; {c["dropped"]} dropped as refuted; {c["no action"]} with no action on the critic\'s own word or a standing ruling; {c["residue"]} residue. Total {sum(c.values())}.', '',
         '**What this fold added to the critical path: nothing.** The two rows sit in `R04.c4`, whose second PR already holds a 27-row connected component; the conditions add no arrow; the deletions sit in `R05.del/1`, on which nothing waits. The check is the PR graph of §3.1, recomputed with the two rows in it: same depth, same layers.', '',
         '**Spot-check** (36 rows read against the files and lines they cite, 2026-12-15, on the branch tree): 31 held as written. Five differ in a detail: AUD-L15a-10 (`test_degree_ladder_single_owner.py` enrols five frozen oracles at :360-364, not four); AUD-L06a-01 (`world_q.py` is 8,758 lines, not 8,759); AUD-L06b-06 (`holonic_ARCHITECTURE.md` names `entrenchment` at :558, not :556); AUD-L10-04 (`rendering.py` is under `systems/threadwork/sim/`, a held subtree, so only `ms_track.py` joins the deletion group); AUD-L09a-09 (`build_army` was read, not re-run). AUD-L09b-01 was reproduced (`NameError`), AUD-L11a-01 was reproduced ("Checked 0 files" from another directory), AUD-L13-02 and AUD-L07a-01 were re-run (refused; exit 1).', '',
         '### Scheduled, conditioned, owned, deleted, deferred, held, fixed, dropped', '',
         '| finding | audit group | kind | critic | the finding, as the critic leaves it | adjusted fix | where it lands | hash class and caution |', '|---|---|---|---|---|---|---|---|']
    def key(i): return (CLS_ORDER.index(D[i][0]), i)
    for i in sorted(D, key=key):
        cls, where = D[i]
        if cls in ('residue', 'no action'): continue
        r = BYID[i]
        L.append(f'| AUD-{i} | {r["audit_lane"]} | {esc(r["kind"]).lower()} | {verdict(r)} | {sentence(r)} | {esc(r["adjusted_fix"])} | **{cls}**: {where} | {risk(r)} |')
    L += ['', '### No action, on the critic\'s own word or a standing ruling', '',
          '| finding | audit group | kind | critic | the finding, as the critic leaves it | why nothing is done |', '|---|---|---|---|---|---|']
    for i in sorted(D, key=key):
        cls, where = D[i]
        if cls != 'no action': continue
        r = BYID[i]
        L.append(f'| AUD-{i} | {r["audit_lane"]} | {esc(r["kind"]).lower()} | {verdict(r)} | {sentence(r)} | {where} |')
    L += ['', '### Audit residue: listed, not scheduled', '',
          'By owner. Each is a cleanup the critic confirmed in whole or part. None is on a row of this plan, and none is to be picked up by a track because it happens to open the file. A later plan may take them; THE COUNT lists them as open.', '',
          '| finding | audit group | owner | kind | critic | the finding, as the critic leaves it | adjusted fix | hash class and caution |', '|---|---|---|---|---|---|---|---|']
    for i in sorted((i for i in D if D[i][0] == 'residue'), key=lambda i: (BYID[i]['audit_lane'], i)):
        r = BYID[i]
        L.append(f'| AUD-{i} | {r["audit_lane"]} ({GROUP_TITLE.get(r["audit_lane"], "")}) | {esc(r["owner"])} | {esc(r["kind"]).lower()} | {verdict(r)} | {sentence(r)} | {esc(r["adjusted_fix"])} | {risk(r)} |')
    L += ['', '**Collisions the critic named, counted once each above:** the private `World` flags poked by three loop steps (AUD-L01a-12, AUD-L01b-06, AUD-L02-04: one finding, latent only); live holders of an object (AUD-L01a-06, AUD-L01b-05); the test files used as a helper library (AUD-L14a-07, AUD-L14b-01, AUD-L14c-06); the five `field_path` fixtures (AUD-L15a-04, AUD-L15b-03); the unused-import sweeps (AUD-L14a-11, AUD-L14b-07, AUD-L14c-10, AUD-L15a-08); the unit defaults (AUD-L09a-02, AUD-L09b-06); the restructure-ledger parsers, now four copies (AUD-L11a-06, AUD-L12-06, and CLAUDE.md §8). Each id keeps its own row so that every id can be found.', '',
          '**Cautions the critic set on whole families, which any later pick-up must carry:** a comment-only fix is not risk-free, because the blocking `tools/ci_sim_fabrication_check.py` parses the `[JUSTIFIED: …]` family of tags (AUD-L02-02, AUD-L03-02); a helper that reproduces a float sum or a draw key must do it byte for byte (AUD-L03-07, AUD-L09b-12, AUD-L01a-03, AUD-L03-05\'s duchy order); a "dead" name must be searched under `systems/*/sim/` before it is called dead (AUD-L16-02 was refuted on exactly that); deleting `TRACE.query` calls moves the tracked `results.json` (AUD-L06a-03, AUD-L06b-12); streamline estimates for table and helper fixes ran 1.5 to 2 times high.', '']
    return L
if __name__ == '__main__':
    t = '\n'.join(sec103()); print(len(t), t.count('\n')); print(counts())
