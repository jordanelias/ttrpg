"""R6 — PROTOTYPE of BS-1 + BS-2 as a runtime monkeypatch (labelled PROXY, NO repo edit), re-running R1b's world to see whether the
leanest forms restore L2: (BS-1) a write-nothing Event of a Declared-band kind (derived from verb_table `emits.Declared`) is deposited about
its ACTOR, not the act's referent; (BS-2) `seen_subject` prefers the witness himself when he is among the changed subjects.
Arms: ship (no patch, = R1b), bs1 only, bs1+bs2. Same 20 act ids as R1b."""
import sys, collections; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
import yaml
from engine.season import epistemic as EP
from engine.season.loop import witness as WI
from engine.season.state.attribution import anchor_of
DECL = set()
for v in yaml.safe_load(open('/home/user/ttrpg/engine/season/verb_table.yaml'))['verbs']:
    em = v.get('emits')
    if isinstance(em, dict) and 'Declared' in em: DECL |= set(em['Declared'])
print('Declared-band kinds:', sorted(DECL))
orig_cs, orig_ss = EP.claim_subjects, EP.seen_subject
def cs(w, e, rule, refs=None, anchor=None):
    if e.kind in DECL and not any(c.subject for c in e.changes):
        a = anchor if anchor is not None else anchor_of(w, e)
        return [a] if a is not None else []
    return orig_cs(w, e, rule, refs, anchor)
def ss(w, e, pid, mode):
    if mode != 'total' and any(c.subject == pid for c in e.changes):
        return pid
    return orig_ss(w, e, pid, mode)
def patch(bs1, bs2):
    WI.claim_subjects = EP.claim_subjects = (cs if bs1 else orig_cs)
    WI.seen_subject = EP.seen_subject = (ss if bs2 else orig_ss)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
for label, bs1, bs2 in (('ship', False, False), ('bs1', True, False), ('bs1+bs2', True, True)):
    patch(bs1, bs2)
    t = collections.Counter()
    for i in range(N):
        w, d = world()
        for pid in (A, B, C): w.persons[pid].pursuits = {'justice': 3.0}
        out = run(w, d, Act(id=f"bl{i}", actor=A, verb="fight", payload={"subject": B}))
        if A not in w.persons or B not in w.persons: t['someone died'] += 1; continue
        t['both alive'] += 1
        for x, y in ((B, A), (A, B), (C, A), (C, B)):
            if disp(w, x, y): t[f'{x}->{y}'] += 1
        if PQ.attackers_of(w.persons[B].ledger, B, __import__('engine.season.decision.options', fromlist=['x'])._OPPONENT_DEED_KINDS): t['B sees A as attacker (defence)'] += 1
    print(label, dict(t))
patch(False, False)
