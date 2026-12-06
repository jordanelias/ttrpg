"""G4 R2: hand-built EXECUTES/FORMS on probes.tiny_world (a TEST FIXTURE, not canon), at a RESOLVE barrier."""
import sys; sys.path.insert(0, '/home/user/ttrpg')
from engine.season.data.matrix import Step, WriteClass
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.decision.options import opening_set
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.state.carriers import Act, Question, View

def at_resolve(hh=None, s=None, fx=None):
    w = P.tiny_world(fx) if fx else P.tiny_world()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.step = Step.RESOLVE
    if hh is not None: w.rungs["Hh"].stores = dict(hh)
    if s is not None: w.rungs["S"].stores = dict(s)
    return w, d
def fold(w, d, actor, verb, payload, via=None, aid="x"):
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id=aid, actor=actor, verb=verb, payload=payload, via=via))
    return [e.kind for e in out]
st = lambda w: {r: dict(w.rungs[r].stores or {}) for r in ("Hh", "S", "D", "R")}
def formed(w, pid, refs, verb):
    q = Question("q:g4", "need", tuple(refs))
    return [c for c in opening_set(w.persons[pid], View(pid, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == verb]

print("== E1 exchange EXECUTES (Hh grain -> S salt), control no-act")
w, d = at_resolve({"grain": 8}, {"grain": 40, "salt": 5}); b = st(w); h0 = w.content_hash()
k = fold(w, d, "p_low", "exchange", {"subject": "S", "from": "Hh", "to": "S", "kind": "grain", "amount": 1, "return_kind": "salt", "return_amount": 1})
print(" kinds", k, "before", b, "after", st(w), "hash moved", w.content_hash() != h0)
print("== E2 PRICE: formed exchange operands as the counterparty's salt and the actor's grain vary (scarcity sweep)")
for hh_g, s_salt in ((8, 1), (8, 5), (8, 1000), (1000, 1), (1, 1000)):
    w, d = at_resolve({"grain": hh_g}, {"grain": 40, "salt": s_salt})
    c = formed(w, "p_low", ("S",), "exchange")
    print(f"  Hh grain {hh_g:5d} S salt {s_salt:5d} -> formed {len(c)}:", [(x.operands.get('kind'), x.operands.get('amount'), x.operands.get('return_kind'), x.operands.get('return_amount')) for x in c])
print("== E3 transfer EXECUTES + conservation; self-transfer control; non-rung control")
w, d = at_resolve({"grain": 8}, {"grain": 40}); b = st(w)
print(" Hh->S", fold(w, d, "p_low", "transfer", {"subject": "S", "from": "Hh", "to": "S", "kind": "grain", "amount": 3}), b, '->', st(w))
w, d = at_resolve({"grain": 8}, {"grain": 40}); b = st(w)
print(" Hh->Hh (self)", fold(w, d, "p_low", "transfer", {"subject": "Hh", "from": "Hh", "to": "Hh", "kind": "grain", "amount": 1}), "moved?", st(w) != b)
w, d = at_resolve({"grain": 8}, {"grain": 40}); b = st(w)
print(" Hh->site (to no rung)", fold(w, d, "p_low", "transfer", {"subject": "site_harbour", "from": "Hh", "to": "site_harbour", "kind": "grain", "amount": 1}), "moved?", st(w) != b)
print(" FORMS: transfer for p_low on referents S / Hh / site_harbour / p_mid:")
w, d = at_resolve({"grain": 8}, {"grain": 40})
for ref in ("S", "Hh", "site_harbour", "p_mid", "D"):
    c = formed(w, "p_low", (ref,), "transfer")
    print(f"   ref {ref:12s} formed {len(c)}", [(x.operands.get('from'), x.operands.get('to'), x.operands.get('kind'), x.operands.get('amount')) for x in c])
print("== E4 requisition by p_high via off_duke (rung D) of S; controls: no seat; seat's own rung")
w, d = at_resolve({"grain": 8}, {"grain": 40}); b = st(w)
print(" grant of off_duke:", {k: v for k, v in vars(w.offices['off_duke']).items() if k in ('grant', 'grants', 'remit', 'rung')})
print(" p_high via off_duke takes 2 grain of S:", fold(w, d, "p_high", "requisition", {"subject": "S", "kind": "grain", "amount": 2}, via="off_duke"), b, '->', st(w))
w, d = at_resolve({"grain": 8}, {"grain": 40}); b = st(w)
print(" p_low (no seat):", fold(w, d, "p_low", "requisition", {"subject": "S", "kind": "grain", "amount": 2}), "moved?", st(w) != b)
w, d = at_resolve({"grain": 8}, {"grain": 40}); b = st(w)
print(" p_high via off_duke of R (outside purview?):", fold(w, d, "p_high", "requisition", {"subject": "R", "kind": "grain", "amount": 2}, via="off_duke"), "moved?", st(w) != b)
w, d = at_resolve({"grain": 8}, {"grain": 1}); b = st(w)
print(" p_high via off_duke of S short (1 < 2):", fold(w, d, "p_high", "requisition", {"subject": "S", "kind": "grain", "amount": 2}, via="off_duke"), "moved?", st(w) != b)
print(" FORMS requisition for p_high on referent S:", [(x.operands, x.__dict__.get('via')) for x in formed(at_resolve()[0], "p_high", ("S",), "requisition")][:2])
print("== E6 tend: p_low tends p_mid (same hearth) after a body cut; p_low tends p_high (at S); FORMS on p_high")
w, d = at_resolve()
w.persons["p_mid"].body = 400; w.persons["p_high"].body = 400
print(" p_low->p_mid", fold(w, d, "p_low", "tend", {"subject": "p_mid"}), "body", w.persons["p_mid"].body)
print(" p_low->p_high", fold(w, d, "p_low", "tend", {"subject": "p_high"}, aid="y"), "body", w.persons["p_high"].body)
print(" p_low->p_low (full body)", fold(w, d, "p_low", "tend", {"subject": "p_low"}, aid="z"))
w, d = at_resolve(); w.persons["p_high"].body = 400
print(" FORMS tend for p_low on referent p_high (not with him):", len(formed(w, "p_low", ("p_high",), "tend")), "; on p_mid (with him, full body):", len(formed(w, "p_low", ("p_mid",), "tend")))
