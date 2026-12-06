"""G1 probe H -- falsifiers for the two cheapest forms proposed (scratch monkeypatch of the in-memory VERB_TABLE row;
the repo is not edited): (a) `pardon` with `referent_class: Detainee` (the stamp `interrogate` already declares);
(b) `forgive` with `regard_sign: 0`. One season each on the hand-built world, real chooser, draws as shipped."""
import sys, dataclasses
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import a_custody as A, b_forms as B
from engine.season.data.verbs import VERB_TABLE
from engine.season.harness.aperture import instrumented_season
from engine.season.harness.corpus_run import attempts
from engine.season.state.carriers import subject_of, Question
from engine.season.decision import assemble, opening_set
from engine.season.decision.choose import score_terms, deliberation_memo, score_total

def season_rows(mk, verbs, prep=None, seasons=1):
    w, d = mk()
    if prep:
        prep(w)
    A.PIN["on"] = False
    r = instrumented_season(w, seasons)
    A.PIN["on"] = True
    formed = {pid: sorted(v for v in vs if v in verbs) for pid, vs in r["formed"].items() if set(vs) & set(verbs)}
    evs = {}
    for e in w.log:
        for c in (e.causes or ()):
            evs.setdefault(c, []).append(e.kind)
    acts = [(a.verb, a.actor, subject_of(a), evs.get(a.id, [])[:2]) for a, m, n in attempts(w, seasons) if a.verb in verbs]
    return formed, acts

orig_p = VERB_TABLE["pardon"]
for label in ("shipped", "referent_class=Detainee"):
    if label != "shipped":
        VERB_TABLE["pardon"] = dataclasses.replace(orig_p, referent_class="Detainee")
    for arm, mk in (("free", A.free_world), ("held", A.held_world)):
        f, a = season_rows(mk, ("pardon",))
        print(f"(a) pardon {label:24} {arm:5} formed={f} attempted={a}")
VERB_TABLE["pardon"] = orig_p

def grudges(w):
    for pid, tgt in (("p_mid", "p_low"), ("p_low", "p_mid"), ("p_other", "p_mid"), ("p_high", "p_king")):
        w.persons[pid].stance = [(tgt, -1.0, 1.0)]

orig_f = VERB_TABLE["forgive"]
for label in ("shipped", "regard_sign=0"):
    if label != "shipped":
        VERB_TABLE["forgive"] = dataclasses.replace(orig_f, regard_sign=0)
    w, d = A.world(); p = w.persons["p_mid"]; p.stance = [("p_low", -1.0, 1.0)]
    q = Question("q:g1", "claim_landed", ("p_low",), None)
    cands = opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)
    memo = deliberation_memo(p, w.fixtures)
    rows = sorted(((round(score_total(score_terms(p, c, w.fixtures, memo, None, q)), 3), c.verb) for c in cands), reverse=True)
    print(f"(b) forgive {label}: score {[r for r in rows if r[1]=='forgive']} rank {[i for i,r in enumerate(rows) if r[1]=='forgive']} of {len(rows)}; top {rows[:3]}")
    tot_f, tot_a = 0, 0
    for s in range(3):     # three single-season worlds; act ids differ by tick only, so this is ONE seed: an instance
        f, a = season_rows(A.world, ("forgive",), grudges)
        tot_f += sum(1 for v in f.values() if v); tot_a += len(a)
    print(f"    one season x3 identical worlds (determinism check, not n): formers {tot_f}, forgive attempted {tot_a}; last {a}")
VERB_TABLE["forgive"] = orig_f
