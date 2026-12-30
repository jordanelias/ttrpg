"""B12c.11 -- THE `distinct` COLUMN AND ITS LOADER CHECK (`14_VERBS_MATERIAL_B` §2 "Formation", §5 step 1).

A verb row may declare `distinct: [from, to]` (a column, CR-49's *read from a row column, never from the verb's name*): a bag whose two named operands are
equal forms no Candidate (`decision/options.py::opening_set`), and the loader refuses a `distinct` member that is not an operand the row binds
(`data/verbs.py`). No shipped row declares it yet, so the realm hash does not move; the tests rebind a row.

This is the batch's gate file for `14_VERBS_MATERIAL_B`: later items of B12c (`transfer`, `requisition`, `exchange`) add their tests to this module.
"""

from __future__ import annotations

import copy
from unittest import mock

import pytest
import yaml

from ._every_reason import every_reason
from ..data import verbs as V
from ..decision.options import opening_set
from ..harness import probes as P
from ..state.carriers import Rung, Question, View

_SRC = yaml.safe_load(V.VERB_TABLE_YAML.read_text())


def _loads(mutate):
    """`_load_verb_table` over the shipped table with `mutate` applied; the SystemExit text, or None when it loads."""
    doc = copy.deepcopy(_SRC)
    mutate(doc)
    with mock.patch.object(V, "VERB_TABLE_YAML") as fake:
        fake.exists.return_value = True
        fake.read_text.return_value = yaml.safe_dump(doc, allow_unicode=True)
        try:
            V._load_verb_table()
        except SystemExit as e:
            return str(e)
    return None


def _row(doc, verb):
    return next(r for r in doc["verbs"] if r["verb"] == verb)


def test_distinct_member_not_an_operand_is_refused_at_load():
    # CONTROL: the shipped table loads, and no shipped row declares the column (the hash-equal premise)
    assert _loads(lambda doc: None) is None
    assert sorted(n for n, r in V.VERB_TABLE.items() if r.distinct) == ["exchange", "transfer"], "B12c.12 and B12c.14 ship `distinct` on `transfer` and `exchange`"
    # the column is read, not an unknown key: `exchange`'s cell binds both `from` and `to`
    assert _loads(lambda doc: _row(doc, "exchange").update(distinct=["from", "to"])) is None
    # `transfer`'s cell binds `from` and (B12c.12's `existence` conjunct) `to`, so the shipped column loads; a member it does not bind is refused naming the row and the member
    assert _loads(lambda doc: _row(doc, "transfer").update(distinct=["from", "to"])) is None
    msg = _loads(lambda doc: _row(doc, "transfer").update(distinct=["from", "subject"]))
    assert msg and "'transfer'" in msg and "distinct" in msg and "'subject'" in msg, msg
    # a typo, and a column that is not a pair of two different names, are refused the same way
    assert "distinct" in (_loads(lambda doc: _row(doc, "exchange").update(distinct=["from", "tooo"])) or "")
    assert "distinct" in (_loads(lambda doc: _row(doc, "exchange").update(distinct=["from"])) or "")
    assert "distinct" in (_loads(lambda doc: _row(doc, "exchange").update(distinct=["from", "from"])) or "")


def _formed(w, pid, referents, verb):
    q = Question("q:b12c11", "need", tuple(referents))
    got = opening_set(w.persons[pid], View(pid, [], w.fixtures.get("view_k")), q, w.fixtures)
    return [c for c in got if c.verb == verb]


def test_distinct_equal_operands_form_no_candidate(monkeypatch):
    import dataclasses
    w = P.tiny_world()
    # B12c.14 made `exchange` a classed row that declares the column; the mechanism is tested on the row as it was (unclassed, no column), so the equal bag has a row to form on
    monkeypatch.setitem(V.VERB_TABLE, "exchange", dataclasses.replace(V.VERB_TABLE["exchange"], referent_class="", distinct=(), stock_sourced=()))
    # p_low's own rung is `Hh` (`from`); asked about `Hh`, `to` is `Hh` too: the bag's two operands are equal
    base = _formed(w, "p_low", ("Hh",), "exchange")
    assert base and all(c.operands["from"] == c.operands["to"] == "Hh" for c in base), "FALSIFIER's premise: the row without the column forms the equal bag"
    monkeypatch.setitem(V.VERB_TABLE, "exchange", dataclasses.replace(V.VERB_TABLE["exchange"], distinct=("from", "to")))
    assert _formed(w, "p_low", ("Hh",), "exchange") == []
    # CONTROL: a bag whose operands differ is still formed
    other = _formed(w, "p_low", ("S",), "exchange")
    assert other and all(c.operands["from"] != c.operands["to"] for c in other)


# ---------------------------------------------------------------------------------------------------------------------------------------------
# B12c.12 -- `transfer` TOWARD A PLACE IN NEED, DRAWN (`14_VERBS_MATERIAL_B` §2, §6 "transfer", "Conservation")
# ---------------------------------------------------------------------------------------------------------------------------------------------
# The row is offered to `Needy` (`world_q.places_in_need`), `distinct: [from, to]`, reads `kind` and `amount` off the newest shortfall claim about its `to`
# (`shortfall_sourced`). v19 TRANSFER: it rolls nothing; what may be sent arrives after the road's days.

from ..data.rosters import TASK_FRACTION
from ..harness import scarce as S
from ..loop.effects_shared import EFFECTS
from ..queries import world_q
from ..seam.contest import Resolution
from ..seam.wrappers.sigma import contest_input
from ..loop.driver import SeasonDriver
from ..data.matrix import WriteClass
from ..state.carriers import Act, Claim, Site, Tenure
from ..state.ids import ROOT
from ..loop.driver import mint_token
from ..state.gate import NO_CHANGE, Change, death_subjects
from .test_demand_delivery import X1
from .test_works_founding import _declare, _world as _works_world


def _total(w, kind):
    return sum((r.stores or {}).get(kind, 0) for r in w.rungs.values())


def _send(amount=15):
    """The steward's grain sent from the granary to the hungry town, folded through the loop: `(world, driver, the Events)`."""
    w = S.build(seed=0, fixtures=X1)
    d = SeasonDriver(w)
    act = Act(id="a_t", actor=S.STEWARD, verb="transfer", payload={"from": S.GRANARY, "to": S.HUNGRY, "kind": "grain", "amount": amount})
    w.acts.append(act)
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return w, d, out


def _grain(w, rung):
    return (w.rungs[rung].stores or {}).get("grain", 0)


def _a_season_on(w, d):
    w.tick += 1
    d.day = 1
    out = d.arrivals(mint_token(w, WriteClass.ACTS))
    w.log.extend(out)
    return out


def test_a_transfer_takes_the_roads_days_and_arrives_whole_once():
    w, d, out = _send()
    assert [e.kind for e in out] == ["transfer.sent"] and world_q.road_days(w, S.GRANARY, S.HUNGRY) > 0
    assert (_grain(w, S.GRANARY), _grain(w, S.HUNGRY)) == (45, 5), "the grain left the granary and is on the road"
    assert [e.kind for e in _a_season_on(w, d)] == ["transfer.made"]
    assert (_grain(w, S.GRANARY), _grain(w, S.HUNGRY)) == (45, 20)
    assert _a_season_on(w, d) == [] and _grain(w, S.HUNGRY) == 20, "set down once"
    landed = next(e for e in w.log if e.kind == "transfer.made")
    assert world_q.causing_act(w, landed).actor == S.STEWARD, "what arrives still names who sent it"


def test_the_payer_reads_a_due_as_met_once_the_goods_set_out_and_owed_again_when_they_hear_they_were_taken(monkeypatch):
    w, d, out = _send()
    met = lambda: world_q._deed_done(w, S.STEWARD, "transfer.made", S.HUNGRY, w.tick - 3, None)
    assert met(), "they know they sent it"
    lair = "set_lair"
    w.rungs[lair] = Rung(id=lair, kind="settlement", stores={})
    monkeypatch.setattr(world_q, "route", lambda w, a, b: ((a, lair, b), 2.0))
    monkeypatch.setattr(world_q, "enemy_on_road", lambda w, pid, road, but, else_of=None: "p_foe")
    monkeypatch.setattr(world_q, "governing_hold", lambda w, r: Tenure(id="t_foe", subject="p_foe", kind="hold", object=r, since=0) if r == lair else None)
    taken = _a_season_on(w, d)
    assert [e.kind for e in taken] == ["transfer.taken"] and met(), "taken, and they have not heard"
    d.witness(mint_token(w, WriteClass.INTERIOR), taken)
    for _ in range(3):
        d.witness(mint_token(w, WriteClass.INTERIOR), _a_season_on(w, d))
    assert any(c.subject == lair and c.predicate == "transfer.taken" for c in w.persons[S.STEWARD].ledger), "word came by rider"
    assert not met(), "owed again"


def test_an_enemy_holding_a_town_on_the_road_keeps_the_goods(monkeypatch):
    w, d, _out = _send()
    lair = "set_lair"
    w.rungs[lair] = Rung(id=lair, kind="settlement", stores={})
    monkeypatch.setattr(world_q, "route", lambda w, a, b: ((a, lair, b), 2.0))
    monkeypatch.setattr(world_q, "enemy_on_road", lambda w, pid, road, but, else_of=None: "p_foe" if list(road) == [lair] else None)
    monkeypatch.setattr(world_q, "governing_hold", lambda w, r: Tenure(id="t_foe", subject="p_foe", kind="hold", object=r, since=0) if r == lair else None)
    assert [e.kind for e in _a_season_on(w, d)] == ["transfer.taken"]
    assert (_grain(w, lair), _grain(w, S.HUNGRY)) == (15, 5)


def test_goods_on_the_road_are_set_down_once_however_the_road_ends(monkeypatch):
    """The whole world's goods, before the sending and after it is over and two later delivery checks have run, are the same: sent back from a razed place or from a dead receiver, taken on the road,
    or sent by a man who dies while they travel (they arrive, or are taken)."""
    every = lambda w: {k: sum((r.stores or {}).get(k, 0) for r in w.rungs.values()) for k in sorted({k for r in w.rungs.values() for k in (r.stores or {})})}
    def die(w, pid):
        w.write("exists", mint_token(w, WriteClass.ACTS), None, record_kind="Person", fieldname="exists", driver="Event", emits="person.died", subject=pid,
                causes=[ROOT], change=Change(death_subjects(w, pid, ()), lambda: w.remove_person(pid)))
    for case, to, ends, kind, at in (("razed", S.HUNGRY, "razed", "transfer.returned", S.GRANARY), ("receiver dead", S.POPULACE, "receiver", "transfer.returned", S.GRANARY),
                                     ("taken", S.HUNGRY, "taken", "transfer.taken", "set_lair"), ("sender dead", S.HUNGRY, "sender", "transfer.made", S.HUNGRY),
                                     ("sender dead, taken", S.HUNGRY, "sender taken", "transfer.taken", "set_lair")):
        with monkeypatch.context() as m:
            w = S.build(seed=0, fixtures=X1)
            d = SeasonDriver(w)
            w.rungs.setdefault(S.POPULACE, Rung(S.POPULACE, "person"))
            for gone in (to, S.STEWARD):       # what a removed rung itself holds goes with it, and is not what is counted here
                if gone in w.rungs:
                    w.rungs[gone].stores = {}
            if "taken" in ends:
                w.rungs["set_lair"] = Rung(id="set_lair", kind="settlement", stores={})
                m.setattr(world_q, "route", lambda w, a, b: ((a, "set_lair", b), 2.0))
                m.setattr(world_q, "enemy_on_road", lambda w, pid, road, but, else_of=None: "p_foe")
                m.setattr(world_q, "governing_hold", lambda w, r: Tenure(id="t_foe", subject="p_foe", kind="hold", object=r, since=0) if r == "set_lair" else None)
            before, held = every(w), _grain(w, at) if at in w.rungs else 0
            act = Act(id="a_t", actor=S.STEWARD, verb="transfer", payload={"from": S.GRANARY, "to": to, "kind": "grain", "amount": 15})
            w.acts.append(act)
            w.log.extend(d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth")))
            assert every(w)["grain"] == before["grain"] - 15, (case, "premise: the goods are on the road")
            if ends == "razed":
                del w.rungs[to]
            elif ends == "receiver":
                die(w, to)
                assert to not in w.rungs, "premise: his own store left with him"
            elif ends.startswith("sender"):
                die(w, S.STEWARD)
            assert [e.kind for e in _a_season_on(w, d)] == [kind], case
            for _ in range(2):
                assert _a_season_on(w, d) == [], (case, "set down again")
            assert every(w) == before, (case, every(w), before)
            assert _grain(w, at) == (held if at == S.GRANARY else held + 15), (case, _grain(w, at), held)


def test_goods_sent_this_season_and_arriving_the_next_pay_this_season(monkeypatch):
    w, d, _out = _send()
    sent_in = w.tick
    _a_season_on(w, d)
    assert world_q._deed_done(w, S.STEWARD, "transfer.made", S.HUNGRY, sent_in, sent_in + 1)
    assert not world_q._deed_done(w, S.STEWARD, "transfer.made", S.HUNGRY, sent_in + 1, sent_in + 2)


def test_a_shut_road_holds_the_goods_until_it_opens_and_refuses_a_new_sending(monkeypatch):
    w, d, _out = _send()
    open_road = world_q.road_days
    monkeypatch.setattr(world_q, "road_days", lambda *a, **k: None)
    assert _a_season_on(w, d) == [] and _grain(w, S.HUNGRY) == 5
    act = Act(id="a_u", actor=S.STEWARD, verb="transfer", payload={"from": S.GRANARY, "to": S.HUNGRY, "kind": "grain", "amount": 5})
    assert [e.kind for e in d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))] == ["transfer.refused"]
    monkeypatch.setattr(world_q, "road_days", open_road)
    assert [e.kind for e in _a_season_on(w, d)] == ["transfer.made"] and _grain(w, S.HUNGRY) == 20


def _at_his_granary(w):
    """v17 M.D1: a ride is not lost on its throw any more, so in his season the steward may have gone to the hungry town himself; what is asked here is asked where he keeps his stores."""
    next(t for t in w.persons[S.STEWARD].tenures if t.kind == "contain" and t.live).object = S.GRANARY


def test_transfer_places_in_need_are_the_askers_own_reasons_and_never_where_he_gives_from():
    """(a) a shortfall claim in his OWN ledger, (b) the rung of an unmade works he holds, (c) where a man he knows to be obliged to a seat he holds stands: each stamps a rung, each beside a
    control that stamps nothing, and the rung he gives from (where he stands, or a held seat's rung) is never among them."""
    # (a) the steward stands at the granary and learns the hungry town ran short; before the season he knows nothing
    w = S.build(seed=0, fixtures=X1)
    assert world_q.places_in_need(w, w.persons[S.STEWARD]) == ()
    S.run(1, w=w)
    _at_his_granary(w)
    assert world_q.places_in_need(w, w.persons[S.STEWARD]) == (S.HUNGRY,)
    assert world_q.places_in_need(w, w.persons[S.POPULACE]) == ()          # who holds no claim of it, and stands there himself
    # a stores claim at 0 is a reason too, and a positive one is not; the rung he stands in is never one
    tick = w.tick
    mine = w.persons[S.STEWARD]
    mine.ledger = [c for c in mine.ledger if str(c.predicate).partition(":")[0] not in ("shortfall", "stores")]
    assert world_q.places_in_need(w, mine) == ()
    mine.ledger += [Claim("c0", "h", "terr_march", "stores:grain", 0, tick, "firsthand", 100, "own"),
                    Claim("c1", "h", S.GRANARY, "stores:grain", 0, tick, "firsthand", 100, "own"),
                    Claim("c2", "h", S.HUNGRY, "stores:grain", 4, tick, "firsthand", 100, "own")]
    assert world_q.places_in_need(w, mine) == ("terr_march",)
    # (b) a works he holds at a rung he does not stand in, until what it makes stands
    w, d = _works_world()
    _declare(w, d, "wk", "community", "S", actor="p_low")             # FIXTURE EDIT, NAMED (v19 MATERIALS): only a `found` works is paid for; a `build` takes no store
    low = w.persons["p_low"]
    assert world_q.places_in_need(w, low) == ("S",) and world_q.places_in_need(w, w.persons["p_mid"]) == ()
    w.rungs["community:wk"] = Rung("community:wk", "community")
    assert world_q.places_in_need(w, low) == ()
    w, d = _works_world()
    _declare(w, d, "wk", "harbour", "S", actor="p_low")
    assert world_q.places_in_need(w, w.persons["p_low"]) == ()        # CONTROL: nothing is sent to a works that takes nothing
    # (c) the duke holds `off_duke` (rung D) and stands in S; a man of Hh sworn to it is a reason once the duke knows him
    w = P.tiny_world()
    duke = w.persons["p_high"]
    w.add_tenure(Tenure("t_oath", "p_mid", "off_duke", "oblige", 0))
    assert world_q.places_in_need(w, duke) == ()
    duke.ledger.append(Claim("c_mid", "h", "p_mid", "seen", True, 0, "firsthand", 100, "own"))
    assert world_q.places_in_need(w, duke) == ("Hh",)


def test_a_needy_stamp_on_the_givers_own_rung_forms_no_transfer(monkeypatch):
    """The second wall: `distinct: [from, to]`. The steward is stamped `Needy` on the rung he stands in and on the hungry one: only the second forms, `kind` and `amount` read off the newest
    shortfall claim about it (the larger shortfall is the newer need: grain 15, not salt 8). CONTROL: with the column off the self-bag forms, which is what the 24 self-transfers of 43 were."""
    import dataclasses
    w = S.build(seed=0, fixtures=X1)
    S.run(1, w=w)
    _at_his_granary(w)
    st = w.persons[S.STEWARD]
    q = Question("q:b12c12", "need", (), classes=((S.GRANARY, "Needy"), (S.HUNGRY, "Needy")))
    form = lambda: [c for c in opening_set(st, View(st.id, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "transfer"]
    got = form()
    assert [(c.operands["from"], c.operands["to"], c.operands["kind"], c.operands["amount"]) for c in got] == [(S.GRANARY, S.HUNGRY, "grain", 15)]
    monkeypatch.setitem(V.VERB_TABLE, "transfer", dataclasses.replace(V.VERB_TABLE["transfer"], distinct=()))
    assert sorted((c.operands["from"], c.operands["to"]) for c in form()) == [(S.GRANARY, S.GRANARY), (S.GRANARY, S.HUNGRY)]


def test_a_computed_transfer_names_a_rung_recipient_and_a_stocked_source():
    """B11F1.09. FORMATION: the steward is stamped `Needy` on the hungry town; the rung he gives from must be one his OWN ledger holds a positive `stores:<kind>` claim of (`kind` read off the newest
    shortfall claim about the town), else no candidate. FALSIFIER: with his claims about the granary struck out the candidate still formed before the edit (an empty source the fold then refused, `transfer.refused`).
    CONTROL: with a positive claim planted, or a claim at 0 replaced by a positive one, it forms as before. THE GAME: every `transfer` the fold resolves over `scarce.governed` (X1), seeds 0 to 7, three seasons
    each, names a Rung `to` other than its `from`, and a `from` the actor's ledger holds a positive claim of the kind."""
    w = S.build(seed=0, fixtures=X1)
    S.run(1, w=w)
    _at_his_granary(w)
    st = w.persons[S.STEWARD]
    q = Question("q:b11f109", "need", (), classes=((S.HUNGRY, "Needy"),))
    form = lambda: [c for c in opening_set(st, View(st.id, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "transfer"]
    assert [(c.operands["from"], c.operands["to"]) for c in form()] == [(S.GRANARY, S.HUNGRY)]                              # CONTROL: a stocked source forms
    held = [c for c in st.ledger if c.subject == S.GRANARY and str(c.predicate).startswith("stores:")]
    assert held, "premise: the steward holds a stores claim about his granary after a season"
    st.ledger = [c for c in st.ledger if c not in held]
    assert form() == []                                                                                                    # FALSIFIER: no claim of his source, no candidate
    import dataclasses
    st.ledger += [dataclasses.replace(c, value=0) for c in held]
    assert form() == []                                                                                                    # a claim at 0 is not stock either
    st.ledger += [Claim("c_b11f109", "h", S.GRANARY, "stores:grain", 40, w.tick, "firsthand", 100, "own")]
    assert [(c.operands["from"], c.operands["to"]) for c in form()] == [(S.GRANARY, S.HUNGRY)]
    checked = 0
    for seed in range(8):
        w = S.governed(seed, X1)
        r = S.run(3, w=w)
        for s in r["seasons"]:
            for t in s["transfers"]:
                checked += 1
                assert w.rungs.get(t["to"]) is not None and t["from"] != t["to"], t
                assert any(c.subject == t["from"] and c.predicate == f"stores:{t['kind']}" and (c.value or 0) > 0 for c in w.persons[t["actor"]].ledger), t
    assert checked >= 1, "no transfer resolved at seeds 0 to 7: the loop asserted nothing"


from ..data.rosters import DOMINANCE_KINDS
from ..data.verbs import CHOICE_RANGES, LARDER_REMIT_ACTS
from ..queries import person_q as PQ
from ..state.carriers import Person
from .test_sc_consent import _count
from .test_u7_remit import DUKE, SEAT, STOCK, _computed_requisitions, _fold, _kinds, _larder_world


def _ask(amount, verb="requisition"):
    return Act(id="a_r", actor=DUKE, verb=verb, via=SEAT, payload={"subject": "S", "kind": "grain", "amount": amount})


def _terms(w, act=None, verb="requisition"):
    """`{term: (raw, step)}` of the obstacle operands the host builder reads for the Duke's act on `S`."""
    return {n: (v, s) for n, v, s in contest_input(w, [DUKE], verb=verb, subject="S", via=SEAT, act=act).obstacle_operands}


def test_requisition_forms_only_on_a_larder_a_seat_granting_its_own_act_reaches(monkeypatch):
    """The stamp, twice: a larder his seat reaches is `Rung` for every row that was offered it and `Larder` where the seat grants the act `requisition` is eligible by, read off the row.
    A seat granting `dispatch` and `convene` only still gets the `Rung` stamp (so `migrate`, `march` and `convene` do not move) and no `Larder` stamp, so no requisition forms for it
    (the measured need: four of ten computed requisitions at seed 2 were refused `requisition.unauthorized`, each formed for such a seat)."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w, _d = _larder_world()
    duke = w.persons[DUKE]
    assert LARDER_REMIT_ACTS == frozenset(a.partition(":")[2] for a in V.VERB_TABLE["requisition"].eligibility if a.startswith("remit:")) == {"issue"}
    stamped = lambda: {c for q in world_q.questions_for(w, duke, since=(w.tick, 0)) for c in q.classes if c[0] == "S"}
    assert world_q.larders_in_purview(w, duke) == world_q.larders_to_requisition(w, duke) == ("S",)
    assert {("S", "Rung"), ("S", "Larder")} <= stamped() and [a.payload["subject"] for a in _computed_requisitions(w)] == ["S"]
    (seat_hold,) = [t for t in duke.tenures if t.kind == "hold" and t.object == SEAT]
    w._grant_remit(seat_hold, force=True, acts=("dispatch", "convene"))
    assert world_q.larders_in_purview(w, duke) == ("S",) and world_q.larders_to_requisition(w, duke) == ()
    got = stamped()
    assert ("S", "Rung") in got and ("S", "Larder") not in got, got
    assert _computed_requisitions(w) == []


def test_requisition_amount_taken_varies_over_seeds(monkeypatch):
    """`tiny_world`'s duke and larder with `amount_shares: [250, 1000]`: the quarter-share candidate asks 10 of the 40 he knows `S` holds, and over seeds 0 to 19 the amount that leaves `S` takes more
    than one value, each the band's share of the ask (the whole at Overwhelming and Success, half at Partial, none at Failure, which is `requisition.resisted`), the same act at every seed.
    CONTROL: what left `S` is what reached the seat's treasury, at every seed."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    monkeypatch.setitem(CHOICE_RANGES, "amount_share", ("250", "1000"))
    moved, kinds = set(), set()
    for seed in range(20):
        w, d = _larder_world()
        w.world_seed = seed
        _count(w)                  # B24a.01 (CR-58): a requisition of a settlement is licensed by the council's count (`consent_acts`); the Duke holds one here, so the draw is what is read
        w.persons[DUKE].ledger.append(Claim("c_stock_s", DUKE, "S", "stores:grain", STOCK, w.tick, "firsthand", 100, "own"))
        (quarter,) = [a for a in _computed_requisitions(w) if a.payload.get("amount_share") == "250"]
        assert quarter.payload["amount"] == STOCK // 4 == 10
        s0, d0 = w.rungs["S"].stores["grain"], (w.rungs["D"].stores or {}).get("grain", 0)
        out = _kinds(_fold(w, d, quarter))
        took = s0 - w.rungs["S"].stores["grain"]
        assert w.rungs["D"].stores.get("grain", 0) - d0 == took and out in (["requisition.taken"], ["requisition.resisted"]), (seed, out)
        assert (took == 0) == (out == ["requisition.resisted"])
        moved.add(took)
        kinds.update(out)
    assert moved <= {0, 5, 10} and len(moved) > 1 and kinds == {"requisition.taken", "requisition.resisted"}, (moved, kinds)


def _check_requisition_conserves_at_every_band(band):
    """Total stores of each kind over all rungs are equal before and after, and what the seat's treasury gains is the band's share of the ask, rounded up (`_scaled(..., ceil=True)`, GOODS/2): 15 at Overwhelming and Success,
    8 at Partial, nothing at Failure (which moves nothing)."""
    w, _d = _larder_world()
    before = {k: _total(w, k) for k in ("grain", "salt")}
    s0, d0 = w.rungs["S"].stores["grain"], (w.rungs["D"].stores or {}).get("grain", 0)
    ch = EFFECTS["requisition"](w, _ask(15), Resolution(band, {}))
    if ch is not NO_CHANGE:
        ch.apply()
    want = {"Overwhelming": 15, "Success": 15, "Partial": 8, "Failure": 0}[band]
    assert {k: _total(w, k) for k in before} == before
    assert (s0 - w.rungs["S"].stores["grain"], w.rungs["D"].stores.get("grain", 0) - d0) == (want, want) and (ch is NO_CHANGE) == (want == 0)


_REQUISITION_CONSERVES_AT_EVERY_BAND_CASES = ["Overwhelming", "Success", "Partial", "Failure"]


def test_requisition_conserves_at_every_band():
    failures = []
    for band in _REQUISITION_CONSERVES_AT_EVERY_BAND_CASES:
        try:
            _check_requisition_conserves_at_every_band(band=band)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{(band,)!r}: {e}")
    assert not failures, "\n".join(failures)


def test_requisition_at_the_control_arm_takes_the_whole_at_a_planted_partial(monkeypatch):
    """CONTROL (`task_fraction` at `1 / 1 / 1 / 0`): a planted Partial takes the whole of the ask, as a Success does; the shipped table's Partial (half, rounded up) is the arm above."""
    from fractions import Fraction
    for band in ("Overwhelming", "Success", "Partial"):
        monkeypatch.setitem(TASK_FRACTION, band, Fraction(1))
    monkeypatch.setitem(TASK_FRACTION, "Failure", Fraction(0))
    took = {}
    for band in ("Success", "Partial"):
        w, _d = _larder_world()
        s0 = w.rungs["S"].stores["grain"]
        EFFECTS["requisition"](w, _ask(15), Resolution(band, {})).apply()
        took[band] = s0 - w.rungs["S"].stores["grain"]
    assert took == {"Success": 15, "Partial": 15}


def test_requisition_stakes_are_per_third_of_the_known_stock_asked():
    """`stakes_ob.requisition` (0.5) per third of the stock he KNOWS the larder holds that the act asks, rounded up, listed only for the row offered to `Larder`: 10 of 40 is one third, 20 two, 40 (or
    more) three; the stock he knows is his newest `stores:` claim, not what the rung holds (40 asked of a known 100 is two thirds). CONTROL: sized 0 the term is not listed, no act is no stake, and
    another verb carries none."""
    w, _d = _larder_world()
    assert [_terms(w, _ask(n)).get("stakes") for n in (10, 20, 40, 200)] == [(1.0, 0.5), (2.0, 0.5), (3.0, 0.5), (3.0, 0.5)]
    w.persons[DUKE].ledger.append(Claim("c_stock", DUKE, "S", "stores:grain", 100, w.tick, "firsthand", 100, "own"))
    assert _terms(w, _ask(40))["stakes"] == (2.0, 0.5)
    assert "stakes" not in _terms(w)
    free, _d = _larder_world()
    free.fixtures = free.fixtures.sweep("stakes_ob", {**free.fixtures.get("stakes_ob"), "requisition": 0})
    assert "stakes" not in _terms(free, _ask(40))


def test_requisition_regard_is_the_stance_of_the_one_cohort_that_lives_at_the_larder():
    """OBS member 7 for a requisition: the hostile half of the stance toward the actor of THE ONE COHORT whose `reside` edge is the larder, `regard_step` apiece. Absent where none lives there, where
    several do, and for a friendly cohort (its favourable half is leverage, never a lower obstacle)."""
    from ..harness.probes import plant_cohort
    w, _d = _larder_world()
    regard = lambda: _terms(w, _ask(10)).get("regard")
    assert regard() is None                                                          # no cohort lives at S: nothing to read
    plant_cohort(w, "p_crowd", "S")
    w.persons["p_crowd"].stance[:] = [(DUKE, 5, 5)]
    assert regard() is None                                                          # friendly: unlisted
    w.persons["p_crowd"].stance[:] = [(DUKE, -3, 2)]
    raw, step = regard()
    assert raw == pytest.approx(6 / PQ.STANCE_MAX) and step == w.fixtures.get("regard_step")
    w.persons["p_crowd"].stance[:] = [(DUKE, -5, 5)]
    assert regard()[0] == 1.0                                                        # clamped at 1
    plant_cohort(w, "p_crowd2", "S")
    w.persons["p_crowd2"].stance[:] = [(DUKE, -5, 5)]
    assert regard() is None                                                          # two cohorts: no one regard to read


def test_a_resisted_requisition_is_a_deed_stability_counts_as_it_counts_a_taking():
    """`requisition.resisted` is a member of the `dominance` roster beside `requisition.taken`, so the one reader of unrest (`person_q.stability`) counts a place that refused its lord.
    CONTROL: a refusal kind (`requisition.refused`) is no unrest."""
    assert {"requisition.taken", "requisition.resisted"} <= DOMINANCE_KINDS == PQ.UNREST_KINDS
    assert "requisition.resisted" in V.VERB_TABLE["requisition"].draw_kinds
    def seen(kind):
        p = Person(id="p", name="p")
        p.ledger = [Claim("c1", "h", "S", kind, True, 0, "firsthand", 100, "own")]
        return PQ.stability(p, "S", 20)
    assert seen("requisition.resisted") == seen("requisition.taken") == -1 and seen("requisition.refused") == 0


# ---------------------------------------------------------------------------------------------------------------------------------------------
# B12c.14 -- `exchange` NAMES ANOTHER PLACE, `migrate` A SETTLEMENT (`14_VERBS_MATERIAL_B` §3, §6 "exchange"; `U5d_SE_owed_edits` §2)
# ---------------------------------------------------------------------------------------------------------------------------------------------
# `exchange` is offered to `Market` (`world_q.markets_known`), `distinct: [from, to]`, reads `kind` and `return_kind` off his own `stores:` claims (`stock_sourced`) and is a drawn task whose
# return is `Fixtures exchange_terms[band]` of `return_amount`; `migrate` is offered to `Settlement` (`world_q.settlements_named`), the places he was told of at the settlement's scale or below.


def _not_his(w, who, rung):
    """FIXTURE EDIT, NAMED: `who`'s hold on `rung` ended, so the other side of a bargain has a keeper who is not the trader (v19 TRADE: no bargain with a place he holds)."""
    for t in w.persons[who].tenures:
        if t.kind == "hold" and t.live and t.object == rung:
            t.until = w.tick


def _exchanges_after(w, st):
    """The trade the news below would raise, asked while `st` still holds the hungry town."""
    for rung, kind, stock, need in ((S.GRANARY, "salt", 50, 10), (S.GRANARY, "grain", 10, 30), (S.HUNGRY, "grain", 40, 5)):
        _stock(st, rung, kind, stock)
        _need(st, rung, kind, need)
    return _exchanges(w, S.STEWARD, ((S.HUNGRY, "Market"),))


def _need(p, rung, kind, n):
    p.ledger.append(Claim(f"cn_{rung}_{kind}_{len(p.ledger)}", p.id, rung, f"need:{kind}", n, 0, "firsthand", 100, "own"))


def _stock(p, rung, kind, n, when=0):
    p.ledger.append(Claim(f"cs_{rung}_{kind}_{when}_{len(p.ledger)}", p.id, rung, f"stores:{kind}", n, when, "firsthand", 100, "own"))


# B38.88 ships `cohort_moves_on`, and a cohort forms no `exchange` (A-56's heavy moves); this file's subject is `exchange`'s operands, asked of the town's cohort, so its control arm reads them
_NO_COHORT_RESTRICTION = X1.sweep("cohort_moves_on", False)


def _exchanges(w, who, classes):
    q = Question("q:b12c14", "need", (), classes=classes)
    p = w.persons[who]
    return [c for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "exchange"]


def test_markets_are_the_stocked_places_he_has_heard_of_beside_his_own():
    """`markets_known`: a rung his OWN newest `stores:<kind>` claim puts positive for some kind, never the rung he stands in, never a rung whose newest claim for every kind is 0, and a rung a
    newer claim emptied is out. CONTROLS (each its own premise): another man's claim is not his; the rung he stands in is the one he gives from."""
    w = S.build(seed=0, fixtures=X1)
    st, other = w.persons[S.STEWARD], w.persons[S.POPULACE]
    _not_his(w, S.STEWARD, S.HUNGRY)                                    # v19 TRADE: a place he holds is no market of his
    assert world_q.markets_known(w, st) == ()
    _stock(st, S.HUNGRY, "salt", 4, when=1)
    _stock(st, S.GRANARY, "grain", 60, when=1)                         # where he stands: the one he gives from
    _stock(st, "terr_march", "grain", 0, when=1)                       # a place he knows to be bare
    assert world_q.markets_known(w, st) == (S.HUNGRY,)
    _stock(st, S.HUNGRY, "salt", 0, when=2)                            # a newer claim empties it
    assert world_q.markets_known(w, st) == ()
    _stock(st, S.HUNGRY, "grain", 2, when=2)                           # but some other kind there is stocked
    assert world_q.markets_known(w, st) == (S.HUNGRY,)
    assert world_q.markets_known(w, other) == ()                       # the populace holds none of his claims, and stands at the hungry town itself


def test_exchange_forms_on_a_market_and_reads_kinds_off_his_claims():
    """v19 TRADE (replaces B12c.14's stock-ranking): `exchange` is offered toward a `Market` only for a reason -- ask for what his own store is short of and theirs holds past its need,
    give what his holds past its need, the least of the two the amount. CONTROLS: no `Market` class, no other rung, and no need news."""
    w = S.build(seed=0, fixtures=X1)
    st = w.persons[S.STEWARD]
    assert _exchanges_after(w, st) == [], "control: a place he holds has no keeper to bargain with"
    _not_his(w, S.STEWARD, S.HUNGRY)
    st.ledger.clear()
    for rung, kind, stock, need in ((S.GRANARY, "salt", 50, 10), (S.GRANARY, "grain", 10, 30), (S.HUNGRY, "grain", 40, 5)):
        _stock(st, rung, kind, stock)
        _need(st, rung, kind, need)
    got = _exchanges(w, S.STEWARD, ((S.HUNGRY, "Market"),))
    assert [(c.operands["from"], c.operands["to"], c.operands["kind"], c.operands["return_kind"], c.operands["amount"]) for c in got] == [(S.GRANARY, S.HUNGRY, "salt", "grain", 20)]
    assert _exchanges(w, S.STEWARD, ((S.HUNGRY, "Needy"),)) == [] and _exchanges(w, S.STEWARD, ()) == []
    assert _exchanges(w, S.STEWARD, ((S.GRANARY, "Market"),)) == []     # `distinct`: a rung trading with itself
    fresh = S.build(seed=0, fixtures=X1)
    for rung, kind, stock in ((S.GRANARY, "salt", 50), (S.HUNGRY, "grain", 40)):
        _stock(fresh.persons[S.STEWARD], rung, kind, stock)
    assert _exchanges(fresh, S.STEWARD, ((S.HUNGRY, "Market"),)) == []      # stock alone is no reason: nothing is known to be wanted or spare


def test_a_trade_forms_only_where_one_side_wants_and_the_other_can_spare():
    """v19 TRADE: each missing half of the reason forms nothing (nothing wanted at home; nothing spare to give; theirs not past its need); with all three it forms once."""
    def offered(grain_home, salt_home, grain_there):
        w = S.build(seed=0, fixtures=X1)
        _not_his(w, S.STEWARD, S.HUNGRY)
        for rung, kind, stock, need in ((S.GRANARY, "grain", grain_home, 30), (S.GRANARY, "salt", salt_home, 10), (S.HUNGRY, "grain", grain_there, 5)):
            _stock(w.persons[S.STEWARD], rung, kind, stock)
            _need(w.persons[S.STEWARD], rung, kind, need)
        return len(_exchanges(w, S.STEWARD, ((S.HUNGRY, "Market"),)))
    assert offered(40, 50, 40) == 0, "home is not short: nothing is wanted"
    assert offered(10, 10, 40) == 0, "nothing spare to give for it"
    assert offered(10, 50, 5) == 0, "theirs holds nothing past its need"
    assert offered(10, 50, 40) == 1


def _trade(back_wanted=4, held=5, amount=3):
    w = S.build(seed=0, fixtures=X1.sweep("price_horizon", 0))      # these tests isolate `exchange_terms` from the price (`price_horizon` shipped 1; its own file is test_price.py)
    w.rungs[S.HUNGRY].stores = {"grain": 5, "salt": held}
    act = Act(id="a_x", actor=S.STEWARD, verb="exchange",
              payload={"from": S.GRANARY, "to": S.HUNGRY, "kind": "grain", "amount": amount, "return_kind": "salt", "return_amount": back_wanted})
    return w, act


def _check_exchange_conserves_at_every_band_and_returns_the_bands_terms(band):
    """Total stores of each kind over all rungs are equal before and after (the W3 audit's weighing), the actor's side is the whole of his `amount`, and what he receives is `exchange_terms[band]`
    per-mille of `return_amount`, rounded up, never more than the other side holds: 4 asked is 6 at Overwhelming, 4 at Success, 2 at Partial; Failure moves nothing."""
    w, act = _trade(back_wanted=4, held=9)
    before = {k: _total(w, k) for k in ("grain", "salt")}
    g0, s0 = w.rungs[S.GRANARY].stores.copy(), w.rungs[S.HUNGRY].stores.copy()
    ch = EFFECTS["exchange"](w, act, Resolution(band, {}))
    if ch is not NO_CHANGE:
        ch.apply()
    assert {k: _total(w, k) for k in before} == before
    want = {"Overwhelming": 6, "Success": 4, "Partial": 2, "Failure": 0}[band]
    assert (ch is NO_CHANGE) == (band == "Failure")
    assert w.rungs[S.GRANARY].stores["salt"] - g0["salt"] == want == s0["salt"] - w.rungs[S.HUNGRY].stores["salt"]
    assert g0["grain"] - w.rungs[S.GRANARY].stores["grain"] == (0 if band == "Failure" else 3)


_CASES_EXCHANGE_CONSERVES_AT_EVERY_BAND_AND_RET = ["Overwhelming", "Success", "Partial", "Failure"]


def test_exchange_conserves_at_every_band_and_returns_the_bands_terms():
    failures = []
    for band in _CASES_EXCHANGE_CONSERVES_AT_EVERY_BAND_AND_RET:
        try:
            _check_exchange_conserves_at_every_band_and_returns_the_bands_terms(band=band)
        except (AssertionError, pytest.fail.Exception) as e:
            failures.append(f"{(band,)!r}: {e}")
    assert not failures, "\n".join(failures)


def test_exchange_return_is_at_least_one_and_never_more_than_the_other_side_holds():
    """`max(1, ceil(...))` below and `min(held, ...)` above: a one-unit return at Partial is 1, not 0; and an Overwhelming return the other side cannot cover is what it holds."""
    w, act = _trade(back_wanted=1, held=5, amount=1)                      # B12c.16: par is the other side's prices (grain 5 against salt 5: equal), so one grain offered is one salt, and half of it rounds up to the one
    EFFECTS["exchange"](w, act, Resolution("Partial", {})).apply()
    assert w.rungs[S.HUNGRY].stores["salt"] == 4
    w, act = _trade(back_wanted=4, held=5)
    EFFECTS["exchange"](w, act, Resolution("Overwhelming", {})).apply()
    assert w.rungs[S.HUNGRY].stores.get("salt", 0) == 0 and w.rungs[S.GRANARY].stores["salt"] == 35


def test_exchange_terms_at_par_return_the_whole_at_every_winning_band():
    """CONTROL (`exchange_terms` at 1000 / 1000 / 1000): par at every winning band, so the shipped 1500 and 500 are the whole of the spread above."""
    par = {"Overwhelming": 1000, "Success": 1000, "Partial": 1000}
    got = {}
    for band in par:
        w, act = _trade(back_wanted=4, held=9)
        w.fixtures = w.fixtures.sweep("exchange_terms", par)
        EFFECTS["exchange"](w, act, Resolution(band, {})).apply()
        got[band] = 9 - w.rungs[S.HUNGRY].stores["salt"]
    assert got == {"Overwhelming": 4, "Success": 4, "Partial": 4}, got
    w, act = _trade(back_wanted=4, held=9)                               # and no band at all is par too
    EFFECTS["exchange"](w, act, None).apply()
    assert w.rungs[S.HUNGRY].stores["salt"] == 5


def test_no_migrate_candidate_names_a_rung_above_the_settlement():
    """U5d §2's gate, through the real formation: a man told of every rung of the governance spine is stamped `Settlement` on the places of the settlement's scale or below, and every `migrate`
    he forms is one of them (the duchy, province and territory are named by `places_named` and refused here). FALSIFIER: with `migrate` declaring `Rung` again, a duchy, province or territory forms."""
    import dataclasses
    from ..harness import governance_spine as G
    from . import test_migrate_capacity as M
    w, _d = M._world(lambda: G.build(0))
    M._told_of(w, M.WHO, *sorted(w.rungs))
    p = w.persons[M.WHO]
    named, settling = world_q.places_named(w, p), world_q.settlements_named(w, p)
    assert {w.rungs[r].kind for r in named} >= {"duchy", "province", "territory"}, "premise: the channel names rungs above the settlement"
    assert settling and {w.rungs[r].kind for r in settling} <= {"settlement", "community", "hearth"}
    kinds = lambda: {w.rungs[a.payload["to"]].kind for a in M._computed_migrations(w, M.WHO)}
    assert kinds() and kinds() <= {"settlement", "community", "hearth"}, kinds()
    V.VERB_TABLE["migrate"], real = dataclasses.replace(V.VERB_TABLE["migrate"], referent_class="Rung"), V.VERB_TABLE["migrate"]
    try:
        assert kinds() & {"duchy", "province", "territory"}, kinds()
    finally:
        V.VERB_TABLE["migrate"] = real


def test_a_loaded_stock_sourced_column_must_be_the_rosters_pair_on_a_classed_row():
    """The loader's check: `stock_sourced` names `[kind, return_kind]` exactly, on a classed row whose cell binds both. `exchange` ships it; a wrong pair, or an unclassed row, is refused at load."""
    assert V.VERB_TABLE["exchange"].stock_sourced == ("kind", "return_kind") and [n for n, r in V.VERB_TABLE.items() if r.stock_sourced] == ["exchange"]
    assert _loads(lambda doc: None) is None
    msg = _loads(lambda doc: _row(doc, "exchange").update(stock_sourced=["kind"]))
    assert msg and "'exchange'" in msg and "stock_sourced" in msg, msg
    assert "stock_sourced" in (_loads(lambda doc: _row(doc, "exchange").pop("referent_class")) or "")


def test_exchange_between_unlike_settlements():
    """A town short of salt and a granary rich in grain: the one trade both want goes through the real fold -- grain into the town, salt into the granary, each kind conserved."""
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import SeasonDriver, mint_token
    w = S.build(seed=0, fixtures=X1)
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])          # the draw has eaten the town's stock; the larders are set by hand AFTER it, so no yield or draw moves them under the act
    w.step = Step.RESOLVE
    w.rungs[S.GRANARY].stores = {"grain": 60, "salt": 5}
    w.rungs[S.HUNGRY].stores = {"grain": 9, "salt": 12}    # B12c.16: a town holding none of the grain offered prices it past all its salt (`price_of`), so it holds some
    _not_his(w, S.STEWARD, S.HUNGRY)
    st = w.persons[S.STEWARD]
    for rung, kind, stock, need in ((S.GRANARY, "grain", 60, 57), (S.GRANARY, "salt", 5, 20), (S.HUNGRY, "salt", 12, 2)):
        _stock(st, rung, kind, stock)
        _need(st, rung, kind, need)
    (cand,) = _exchanges(w, S.STEWARD, ((S.HUNGRY, "Market"),))
    ops = cand.operands
    assert (ops["from"], ops["to"], ops["kind"], ops["return_kind"], ops["amount"]) == (S.GRANARY, S.HUNGRY, "grain", "salt", 3)
    before = {r: dict(w.rungs[r].stores) for r in (S.GRANARY, S.HUNGRY)}
    tot = {k: _total(w, k) for k in ("grain", "salt")}
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id="ex_unlike", actor=S.STEWARD, verb="exchange", payload={**ops, "subject": ops["to"]}), Resolution("Success", {}))
    assert "exchange.made" in [e.kind for e in out], [e.kind for e in out]
    assert w.rungs[S.HUNGRY].stores["grain"] - before[S.HUNGRY].get("grain", 0) == ops["amount"] == before[S.GRANARY]["grain"] - w.rungs[S.GRANARY].stores["grain"]
    assert w.rungs[S.GRANARY].stores["salt"] - before[S.GRANARY]["salt"] == before[S.HUNGRY]["salt"] - w.rungs[S.HUNGRY].stores["salt"] > 0
    assert {k: _total(w, k) for k in tot} == tot


# ---------------------------------------------------------------------------------------------------------------------------------------------
# B12c.15 -- THE KINDS A TRADE IS FORMED ON (`U5d_SE_owed_edits` §7): `return_kind` is what his own rung was SHORT of at the last MATTER
# ---------------------------------------------------------------------------------------------------------------------------------------------


def test_a_short_town_asks_for_what_it_lacks():
    """v19 TRADE (replaces B12c.15's shortfall-named `return_kind`): a town short of grain and holding salt past its need asks for grain and gives salt. CONTROL: the steward, holding the same news
    about the OTHER town and none about his own store's want, forms none."""
    w = S.build(seed=0, fixtures=_NO_COHORT_RESTRICTION)
    pop = w.persons[S.POPULACE]
    for rung, kind, stock, need in ((S.HUNGRY, "salt", 30, 5), (S.HUNGRY, "grain", 0, 20), (S.GRANARY, "grain", 6, 0)):
        _stock(pop, rung, kind, stock, when=5)
        _need(pop, rung, kind, need)
    got = _exchanges(w, S.POPULACE, ((S.GRANARY, "Market"),))
    assert [(c.operands["from"], c.operands["to"], c.operands["kind"], c.operands["return_kind"], c.operands["amount"]) for c in got] == [(S.HUNGRY, S.GRANARY, "salt", "grain", 6)]
    st = w.persons[S.STEWARD]
    for rung, kind, stock, need in ((S.HUNGRY, "salt", 30, 5), (S.HUNGRY, "grain", 0, 20)):
        _stock(st, rung, kind, stock, when=5)
        _need(st, rung, kind, need)
    assert _exchanges(w, S.STEWARD, ((S.HUNGRY, "Market"),)) == []


# ---------------------------------------------------------------------------------------------------------------------------------------------
# REFUSE/3 (v17) -- WHOSE STORE IT IS: `transfer`'s `keeps` conjunct (`world_q.keeps_store`)
# ---------------------------------------------------------------------------------------------------------------------------------------------

def _gives(w, who, frm, to, via=None):
    """One grain given from `frm` to `to`, folded: the kinds, the last read, and whether it left the giving store (v19 TRANSFER: it lands at once inside one town, else after the road)."""
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import SeasonDriver, mint_token
    w.rungs[frm].stores["grain"] = 5
    w.rungs[to].stores.setdefault("grain", 0)
    was = (w.rungs[frm].stores["grain"], w.rungs[to].stores["grain"])
    w.step = Step.RESOLVE
    act = Act(id=f"g_{who}_{frm}_{to}_{via}", actor=who, verb="transfer", via=via, payload={"from": frm, "to": to, "kind": "grain", "amount": 1})
    out = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    moved = (w.rungs[frm].stores["grain"], w.rungs[to].stores["grain"])
    assert moved in (was, (was[0] - 1, was[1] + 1), (was[0] - 1, was[1])), (was, moved)
    return [e.kind for e in out], str(out[0].observed[-1].predicate), moved != was


def _dwells(w, who, rung, kind):
    for t in w.persons[who].tenures:
        if t.kind == kind and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(f"t_{kind}_{who}", who, rung, kind, since=w.tick))


def test_a_stranger_empties_no_hearth():
    """He stands in the hearth, holds no seat and lives elsewhere: refused at `keeps`, nothing moves. CONTROL: the same man, the same act, living there, gives."""
    w = P.tiny_world()
    _dwells(w, "p_other", "Hh", "contain")
    _dwells(w, "p_other", "S", "reside")
    assert _gives(w, "p_other", "Hh", "S") == (["transfer.refused"], "keeps:p_other", False)
    _dwells(w, "p_other", "Hh", "reside")
    kinds, _, moved = _gives(w, "p_other", "Hh", "S")
    assert kinds == ["transfer.made"] and moved


def test_a_householder_gives_from_his_home_when_he_is_away():
    w = P.tiny_world()
    _dwells(w, "p_other", "Hh", "reside")
    _dwells(w, "p_other", "S", "contain")
    assert _gives(w, "p_other", "Hh", "S")[2]


def test_the_holder_of_a_place_gives_from_it():
    w = P.tiny_world()
    _dwells(w, "p_other", "S", "reside")
    assert not _gives(w, "p_other", "Hh", "S")[2]
    w.add_tenure(Tenure("t_hold_Hh", "p_other", "Hh", "hold", since=0))
    assert _gives(w, "p_other", "Hh", "S")[2]


def test_a_lord_gives_through_the_seat_he_names_and_only_over_its_ground():
    """The duke, whose seat is over `D`, gives out of `D` and of a hearth in it through the seat; the same act as himself, or by a man who does not sit there, is refused."""
    w = P.tiny_world()
    lord = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_duke")
    assert "Hh" in world_q.descendants(w, "D")
    _dwells(w, lord, "D", "contain")
    _dwells(w, lord, "S", "reside")
    assert _gives(w, lord, "D", "S", via="off_duke")[2] and _gives(w, lord, "Hh", "S", via="off_duke")[2]
    assert _gives(w, lord, "Hh", "S") == (["transfer.refused"], f"keeps:{lord}", False)
    assert _gives(w, "p_other", "D", "S", via="off_duke") == (["transfer.refused"], "keeps:p_other", False)
    w.offices["off_duke"].rung = "S"
    assert not _gives(w, lord, "D", "S", via="off_duke")[2], "a seat over other ground lends nothing here"


def test_a_lord_in_custody_spends_no_treasury():
    """A holder detained acts through no seat (`gate._seat_grants`, A-23): a transfer that names his seat is refused while he is held, and goes through the day he is released. Nor does holding the
    ground his treasury stands on let him spend it; his own household's store and his own person's stay his."""
    w = P.tiny_world()
    lord = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_duke")
    held = Tenure("t_held", lord, "off_dicastery", "detain", since=0)
    w.add_tenure(held)
    assert _gives(w, lord, "D", "S", via="off_duke") == (["transfer.refused"], f"keeps:{lord}", False)
    w.add_tenure(Tenure("t_ground", lord, "D", "hold", since=0))
    assert _gives(w, lord, "D", "S", via="off_duke")[0] == _gives(w, lord, "D", "S")[0] == ["transfer.refused"]
    _dwells(w, lord, "Hh", "reside")
    assert _gives(w, lord, "Hh", "S")[2] and _gives(w, lord, lord, "S")[2]
    held.until = w.tick
    assert _gives(w, lord, "D", "Hh", via="off_duke")[2]


def test_every_giver_in_the_realm_gives_from_his_own_home_and_no_stranger_does():
    """`build_realm(0)`, the card's sentence over forty people: each may give out of the place he lives in, and none, as himself, out of a hearth that is neither his home nor his holding."""
    from ..boot.realm import build_realm
    from ..state.containment import lives_in
    w = build_realm(0)
    hearths = sorted(r for r, x in w.rungs.items() if x.kind == "hearth")
    checked = 0
    for pid in sorted(w.persons)[:40]:
        home = lives_in(w.persons[pid])
        assert home is not None and world_q.keeps_store(w, pid, None, home), pid
        for h in hearths:
            held = world_q.hold_force(w, h)
            if h != home and not (held and held.subject == pid):
                assert not world_q.keeps_store(w, pid, None, h), (pid, h)
                checked += 1
    assert checked > 100
