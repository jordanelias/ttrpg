"""C-JUSTICE hand-built walk: a crime, a witness, an accuser, a judge seat, the accused -- each link in turn.
World = G1's custody world (probes.tiny_world + off_king R + off_watch S; TEST FIXTURE, not canon) with the Crown's
faction Proposition planted (trail_world's shape) and every person given the same pursuits so deed-judging can act.
The CRIME: the clerk p_mid forges a sheet on the Crown at hearth Hh, where the copyist p_low and p_other stand; the
Duke p_high (off_duke: determine, purview D) has moved to Hh first, so he is a firsthand witness AND a judge.
CONTROL arm: identical, but the clerk makes an honest record (`create_record`) instead of the forgery.
Premise acts are folded with the task draw off (flat_fold_fixtures, as inquiry_world does). Read-only scratch."""
import sys, copy
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import a_custody as A
from collections import Counter
from engine.season.harness.scenarios import hear, FAC, step
from engine.season.harness.flat_fold import flat_fold_fixtures
from engine.season.state.carriers import Act, Proposition, Tenure, Question
from engine.season.queries import world_q, person_q
from engine.season.decision import assemble, opening_set
from engine.season.decision.choose import score_terms, deliberation_memo, score_total
from engine.season.loop import resolve as R
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import WriteClass, Step
from engine.season.seam import Resolution

DUKE, KING, WATCH, CLERK, COPYIST = "p_high", "p_king", "p_other", "p_mid", "p_low"
PURS = {"justice": 1.0, "stability": 0.5, "honour": 0.5}

def base(crime=True, duke_at_hh=True, seed=None):
    w, d = A.world()
    if seed is not None:
        w.world_seed = seed
    w.propositions[FAC] = Proposition(FAC, "HOLDS", "Valorsmark", "is a faction of this world", True, 0)
    for p in w.persons.values():
        p.pursuits = dict(PURS)
    hear(w, CLERK, FAC)
    played, w.fixtures = w.fixtures, flat_fold_fixtures(w.fixtures)
    try:
        if duke_at_hh:
            k = [e.kind for e in step(w, d, Act(id="dk_mv", actor=DUKE, verb="move", payload={"to": "Hh"}))]
            assert k == ["travel.moved"], k
        verb = "forge" if crime else "create_record"
        k = [e.kind for e in step(w, d, Act(id="crime", actor=CLERK, verb=verb, payload={"subject": FAC}))]
    finally:
        w.fixtures = played
    w.tick += 1
    return w, d, k

def deed_claims(w, kind):
    out = {}
    for pid, p in w.persons.items():
        cs = [(c.subject, c.source, getattr(c, "doer", None)) for c in p.ledger if c.predicate == kind]
        if cs:
            out[pid] = cs
    return out

def offers_on(w, pid, target):
    """Every Candidate the real formation path offers `pid` (questions_for -> opening_set) whose subject or `to` is `target`,
    with its score and its rank inside that question's candidate list."""
    p = w.persons[pid]
    memo = deliberation_memo(p, w.fixtures)
    rows, nq, ncands = [], 0, 0
    for q in world_q.questions_for(w, p):
        nq += 1
        cands = opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)
        ncands += len(cands)
        scored = sorted(((score_total(score_terms(p, c, w.fixtures, memo, None, q)), c) for c in cands), key=lambda x: -x[0])
        for rank, (s, c) in enumerate(scored):
            to = (c.operands or {}).get("to")
            if c.subject == target or to == target:
                rows.append((q.source, str(q.about)[:20], c.verb, round(s, 3), rank, len(scored)))
    return nq, ncands, sorted(set(rows))

def fold_at(w, d, band, a):
    w.step = Step.RESOLVE
    out = R._fold(d, w, mint_token(w, WriteClass.ACTS), a, Resolution(band, {}))
    w.log.extend(out)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return [e.kind for e in out]

def edges(w, who):
    return sorted((t.kind, t.object, t.since, t.until, getattr(t, "imposed", None)) for t in w.tenures
                  if t.subject == who and t.kind in ("oblige", "detain", "ban") and t.live)

def regard_row(w, holder, target):
    p = w.persons[holder]
    rp = person_q.regard_parts(p, target, w.fixtures)
    g = person_q.grievance_against(p, target, w.fixtures)
    return {"stored": round(rp[0], 3), "judged": round(rp[1], 4), "told": round(rp[2], 4), "grievance": round(sum(g) if isinstance(g, tuple) else float(getattr(g, "deeds", 0)), 4)}

if __name__ == "__main__":
    print("=== W1 THE CRIME (and the control's honest record)")
    for crime in (True, False):
        w, d, k = base(crime)
        print(f"  crime={crime}: events {k}; Duke at {world_q.home_of(w).get(DUKE)}/{[t.object for t in w.tenures if t.subject==DUKE and t.kind=='contain' and t.live]}")
        if crime:
            ev = next(e for e in w.log if e.kind == "record.forged")
            print("   record.forged causes:", ev.causes, "changes:", [c.subject for c in ev.changes])
    print("\n=== W2 THE KNOWLEDGE: who holds a claim of the deed, with the hand (doer) named?")
    w, d, _ = base(True)
    for pid, cs in deed_claims(w, "record.forged").items():
        print(f"  {pid}: {cs}")
    print("  persons holding NOTHING of it:", [p for p in w.persons if p not in deed_claims(w, 'record.forged')])
    print("\n=== W2b regard of the forger after witnessing (crime vs honest-record control), pursuits", PURS)
    for crime in (True, False):
        w, d, _ = base(crime)
        print(f"  crime={crime}:", {h: regard_row(w, h, CLERK) for h in (DUKE, COPYIST, WATCH, KING)})
    print("\n=== W3 REPORT/ACCUSE (FORMS): what the formation path offers each witness ON the forger, crime vs control")
    for crime in (True, False):
        w, d, _ = base(crime)
        for pid in (DUKE, COPYIST, WATCH, KING):
            nq, nc, rows = offers_on(w, pid, CLERK)
            agg = {}
            for src, about, verb, sc, rank, n in rows:
                b = agg.get(verb)
                if b is None or sc > b[0]:
                    agg[verb] = (sc, rank, n)
            JV = ("open_case", "petition", "carry", "determine", "arrest", "issue", "interrogate", "research", "examine",
                  "reconstruct", "surveil", "interview", "tell", "challenge", "fight", "speak", "argue")
            print(f"  crime={crime} {pid}: {nq} q, {nc} cands; on clerk {len(rows)} offers; justice-ish (best score, its rank/n): "
                  + str({v: agg[v] for v in JV if v in agg}) + " | not offered: " + str([v for v in ("open_case","petition","carry","determine","arrest","issue") if v not in agg]))
