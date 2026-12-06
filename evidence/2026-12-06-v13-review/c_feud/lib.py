"""C-FEUD scratch helpers (no repo edits). Recipes copied from engine/season/tests/test_pc10b_challenge_record.py (_world/_run),
test_sc_hearing_admission.py (witness), test_b11a_duel_reach.py (_formed)."""
import sys
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act, Claim
from engine.season.queries import person_q as PQ, world_q as WQ
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
from engine.season.decision import choose as CH
from engine.substrate.descriptors import attribute_key

A, B, C, D = "p_mid", "p_low", "p_other", "p_high"   # A wrongdoer, B wronged, C co-located witness (hearth Hh), D elsewhere (settlement S)
END = attribute_key("Endurance"); STR = attribute_key("Strength")

def world():
    w = P.tiny_world()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d

def run(w, d, *acts, witness=True):
    depth = w.fixtures.get("contest_max_depth")
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), depth)
    out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    w.log.extend(out)
    if witness:
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out

def fxargs(w):
    fx = w.fixtures
    return (fx.get("scar_weight_shift"), fx.get("sworn_bond"), fx.get("deed_counterparty"), fx.get("scar_hold"), fx.get("scar_primary_mass"))

def disp(w, p, r):
    if p not in w.persons: return None
    return PQ.holds_dispute(w.persons[p], r, *fxargs(w))

def griev(w, p, r):
    if p not in w.persons: return None
    return PQ.grievance_against(w.persons[p], r, w.fixtures)

def reg(w, p, r):
    if p not in w.persons: return None
    rp = PQ.regard_parts(w.persons[p], r, w.fixtures)
    return tuple(round(x, 4) for x in rp)

def formed(w, pid, verbs=None):
    """every Candidate pid forms over all his questions, with score terms (pursuit, stance, fit, aim, risk, duty) and total."""
    p = w.persons[pid]
    fx = w.fixtures
    out = []
    memo = CH.deliberation_memo(p, fx)
    for q in WQ.questions_for(w, p):
        for c in opening_set(p, assemble(p, q, 12), q, fx):
            if verbs and c.verb not in verbs: continue
            t = CH.score_terms(p, c, fx, memo, None, q)
            out.append((c.verb, c.subject, getattr(c, 'payload', None), tuple(round(x, 3) for x in t), round(CH.score_total(t), 3), q.id))
    return out

def claims_of(w, pred, about=None):
    """holders of claims with predicate pred (optionally subject about): {holder: [(subject, source)]}"""
    h = {}
    for pid, p in w.persons.items():
        for c in p.ledger:
            if c.predicate == pred and (about is None or c.subject == about):
                h.setdefault(pid, []).append((c.subject, c.source, bool(c.chain)))
    return h
