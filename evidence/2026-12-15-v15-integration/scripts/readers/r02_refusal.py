import dataclasses
from engine.season.decision import choose as CH
from engine.season.data.fixtures import REALM_FIXTURES
from engine.season.data.verbs import VERB_TABLE
from engine.season.state.carriers import Candidate, Claim, Person
fx = REALM_FIXTURES
FULL = fx.get("confidence_default")
p = Person("p_me", "me")
seat = "off_x"
p.ledger = [Claim("c1", "p_me", seat, "duty.refused", True, 0, "firsthand", FULL, "own", 0, chain=(), doer="p_me")]
c = Candidate("oblige", seat)
row = VERB_TABLE["oblige"]
print("oblige emits_on_refusal today:", row.emits_on_refusal)
print("admission_weight after one remembered `duty.refused` (refusal_memory=%s):" % fx.get("refusal_memory"), CH.admission_weight(p, c, fx, {}))
# what the card's S-R03.02 does to the reader: duty.refused leaves the row's refusal kinds
kept = tuple(k for k in row.emits_on_refusal if k != "duty.refused")
CH.VERB_TABLE = {**VERB_TABLE, "oblige": dataclasses.replace(row, emits_on_refusal=kept)}
print("same, with `duty.refused` removed from oblige's emits_on_refusal:", CH.admission_weight(p, c, fx, {}), "(kinds now", kept, ")")
# control: refusal_memory 0 -> exactly 1
CH.VERB_TABLE = VERB_TABLE
print("control refusal_memory=0:", CH.admission_weight(p, c, fx.sweep("refusal_memory", 0.0), {}))
