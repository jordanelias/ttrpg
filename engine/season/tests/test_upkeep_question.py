"""B12c.18 -- THE UPKEEP PAYMENT GETS A QUESTION (CP-T08-08 as AM-E-19 repairs it): `world_q.upkeep_due`, `Question.owed`, and `epistemic._ch_post_remit`'s widened deposit.

WHAT IS ASKED, on `harness/scarce.governed` (the reeve of the march holds `off_march_reeve`, granting `issue`, over `terr_march` and its stocked treasury): a vassal swears to the seat
(the real `oblige` act, folded and witnessed), and three seasons on -- with `upkeep_lead` set and the oath near its term's end -- the reeve's question carries a `transfer` through the seat,
out of the seat's rung, to the place the vassal stands, for what the seat pays him; executing it emits `term.renewed` and winds the term on. A treasury that holds less than the payment forms
nothing; a vassal at the seat's own rung forms nothing. CONTROL: with `upkeep_lead` None (shipped) no question forms and the oath's news reaches nobody through the widened clause.
The clause's widening: the holder of the seat an oath names is deposited the oath (`inferred`); a holder of another seat is not.

The oath's band is planted (`Success`) and the road at no days: what goods do on a road is `transfer`'s own test, not this file's.
"""

from __future__ import annotations

import pytest

from ..loop import resolve as _resolve_mod
from ..harness.flat_fold import goods_arrive_at_once
from ..boot.realm import place_person
from ..data import rosters
from ..data.matrix import WriteClass
from ..decision.options import opening_set
from ..harness import scarce as S
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Act, Claim, View
from .test_demand_delivery import X1

import pytest

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

VASSAL = "p_vassal"
SWORN_AT = 0                    # the season of the oath
NOW = 3                         # three seasons on: `oblige_term` 4 ends the next barrier


@pytest.fixture(autouse=True)
def _isolated(monkeypatch):
    """The oath takes (band planted `Success`), a payment arrives at once and grain does not spoil (`store_spoil`'s control), so the treasury is what the test set."""
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    goods_arrive_at_once(monkeypatch)
    monkeypatch.setitem(rosters._ROSTERS["store_spoil"]["rates"], "grain", 0)


def _fold(w, d, *acts):
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


UPKEEP = 3                      # what the seat pays a man per term: not `default_transfer_amount` (1), so the amount asked is the upkeep's and no fixture's


def _sworn(lead=1, stands=S.HUNGRY, lives=None, treasury=None, **fx):
    """The governed world with the vassal at `stands` (living at `lives`), the oath sworn and witnessed in season `SWORN_AT`, and the clock at `NOW` with one later claim in the reeve's ledger."""
    f = X1.sweep("notice_arm", "off").sweep("upkeep_lead", lead).sweep("default_upkeep", UPKEEP)      # R07.fi B98.18: `X1` is built at import, before the file mark sets the arm
    for name, value in fx.items():
        f = f.sweep(name, value)
    w = S.governed(0, f)
    place_person(w, VASSAL, "the vassal", stands, home=lives)
    if treasury is not None:
        w.rungs[S.MARCH].stores = dict(treasury)
    d = SeasonDriver(w)
    w.tick = SWORN_AT
    _fold(w, d, Act(id="oath", actor=VASSAL, verb="oblige", payload={"subject": S.REEVE_SEAT}))
    w.tick = NOW
    # the reeve's newest claim is the only clock he holds: one landing this season
    w.persons[S.REEVE].ledger.append(Claim("c_now", S.REEVE, S.REEVE_SEAT, "hold", S.REEVE, NOW, "firsthand", 1, "own"))
    # B11F1.09: a `transfer` gives only from a rung his own ledger holds a positive `stores:<kind>` claim of: the seat's treasury, told to him at the swearing
    w.persons[S.REEVE].ledger.append(Claim("c_stock", S.REEVE, S.MARCH, f"stores:{w.fixtures.get('default_store_kind')}", 500, SWORN_AT, "firsthand", 1, "own"))
    return w, d


def _pay(w, ops):
    """The reeve's `transfer`, exercised through his seat with the operands the Candidate carried."""
    return [e.kind for e in _fold(w, SeasonDriver(w), Act(id="pay", actor=S.REEVE, verb="transfer", via=S.REEVE_SEAT, payload=dict(ops)))]


def _candidate(w):
    reeve = w.persons[S.REEVE]
    (q,) = world_q.questions_for(w, reeve)[:1]
    return q, [c for c in opening_set(reeve, View(reeve.id, [], 99, q), q, w.fixtures) if c.verb == "transfer" and c.operands.get("amount") == UPKEEP and c.operands.get("to") == S.HUNGRY]


def _edge(w):
    (t,) = [t for t in w.tenures if t.kind == "oblige" and t.subject == VASSAL]
    return t


def test_upkeep_question_forms_a_transfer_to_the_obligees_place():
    """THE ITEM'S FALSIFIER. The oath is three seasons old: the reeve's question carries the upkeep owed at the vassal's place through the seat, the Candidate is `from` the seat's rung and `to` that place
    for the seat's upkeep, and executing it emits `term.renewed` and winds the term on one `oblige_term`. The vassal stands at `set_hungry` and LIVES at `set_granary`: the payment goes to where he is
    (`home_of`, the place `_renewals` renews at), not to his residence -- the other reading renews nothing."""
    w, _ = _sworn(lives=S.GRANARY)
    q, cands = _candidate(w)
    assert q.owed == ((S.HUNGRY, S.REEVE_SEAT, UPKEEP),), q.owed
    (cand,) = cands
    assert cand.operands["from"] == S.MARCH and cand.operands["kind"] == "grain", cand.operands
    before = _edge(w).term.matures_at
    kinds = _pay(w, cand.operands)
    assert "term.renewed" in kinds and "transfer.made" in kinds, kinds
    assert _edge(w).term.matures_at == before + w.fixtures.get("oblige_term")
    # paid: the reeve holds the renewal, so the same oath asks nothing more this term
    assert world_q.upkeep_due(w, w.persons[S.REEVE]) == ()


def test_the_residence_is_not_where_he_is_paid():
    """THE MUTATION'S OTHER ARM: a payment to the vassal's residence reaches nobody present there and renews nothing (`_renewals` clause 4)."""
    w, _ = _sworn(lives=S.GRANARY)
    kinds = _pay(w, {"from": S.MARCH, "to": S.GRANARY, "kind": "grain", "amount": UPKEEP})
    assert "term.renewed" not in kinds, kinds


def test_no_candidate_from_a_bare_treasury():
    w, _ = _sworn(treasury={})
    reeve = w.persons[S.REEVE]
    assert world_q.upkeep_due(w, reeve) == ()
    q, cands = _candidate(w)
    assert q.owed == () and cands == [], (q.owed, cands)


def test_no_group_at_the_seats_own_rung():
    """A vassal standing at the seat's rung is paid nothing: a transfer from a rung to itself renews no term (`_renewals` clause 3)."""
    w, _ = _sworn(stands=S.MARCH)
    assert world_q.upkeep_due(w, w.persons[S.REEVE]) == ()


def test_with_the_dial_off_the_source_forms_nothing():
    """THE CONTROL (`upkeep_lead` None, shipped): the same oath, the same clock, and no question; that the oath was sworn is known all the same."""
    w, _ = _sworn(lead=None)
    reeve = w.persons[S.REEVE]
    assert world_q.upkeep_due(w, reeve) == ()
    assert [c for c in reeve.ledger if c.predicate == "duty.taken"], "an oath sworn to his post reaches him whatever the dial says"


def test_the_widened_deposit_reaches_the_holder_of_the_seat_the_oath_names():
    """THE CHANNEL CLAUSE: the reeve of the march, holder of the seat sworn to, is deposited the oath `inferred`; the far reeve, holder of another seat, is not."""
    w, _ = _sworn()
    oaths = [c for c in w.persons[S.REEVE].ledger if c.predicate == "duty.taken"]
    assert oaths and {c.source for c in oaths} == {"inferred"}, [(c.subject, c.source) for c in oaths]
    assert [c for c in w.persons[S.FAR_REEVE].ledger if c.predicate == "duty.taken"] == []
