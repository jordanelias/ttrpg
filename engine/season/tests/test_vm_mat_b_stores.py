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

from ..data import verbs as V
from ..decision.options import opening_set
from ..harness import probes as P
from ..state.carriers import Question, View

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
    assert [n for n, r in V.VERB_TABLE.items() if r.distinct] == ["transfer"], "B12c.12 ships `distinct` on `transfer` alone"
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
    # p_low's own rung is `Hh` (`from`); asked about `Hh`, `to` is `Hh` too: the bag's two operands are equal
    base = _formed(w, "p_low", ("Hh",), "exchange")
    assert base and all(c.operands["from"] == c.operands["to"] == "Hh" for c in base), "FALSIFIER's premise: the shipped row forms the equal bag"
    monkeypatch.setitem(V.VERB_TABLE, "exchange", dataclasses.replace(V.VERB_TABLE["exchange"], distinct=("from", "to")))
    assert _formed(w, "p_low", ("Hh",), "exchange") == []
    # CONTROL: a bag whose operands differ is still formed
    other = _formed(w, "p_low", ("S",), "exchange")
    assert other and all(c.operands["from"] != c.operands["to"] for c in other)


# ---------------------------------------------------------------------------------------------------------------------------------------------
# B12c.12 -- `transfer` TOWARD A PLACE IN NEED, DRAWN (`14_VERBS_MATERIAL_B` §2, §6 "transfer", "Conservation")
# ---------------------------------------------------------------------------------------------------------------------------------------------
# The row is offered to `Needy` (`world_q.places_in_need`), `distinct: [from, to]`, reads `kind` and `amount` off the newest shortfall claim about its `to`
# (`shortfall_sourced`), and is a drawn task: `_eff_transfer` moves `_scaled(amount, res)`, so what does not arrive never left.

from ..data.rosters import TASK_FRACTION
from ..harness import scarce as S
from ..loop.effects_shared import EFFECTS
from ..queries import world_q
from ..seam.contest import Resolution
from ..seam.wrappers.sigma import contest_input
from ..state.carriers import Act, Claim, Site, Tenure
from ..state.gate import NO_CHANGE
from .test_demand_delivery import X1
from .test_works_founding import _declare, _world as _works_world


def _total(w, kind):
    return sum((r.stores or {}).get(kind, 0) for r in w.rungs.values())


def test_transfer_delivers_and_varies_over_seeds(monkeypatch):
    """`scarce`'s named arm over seeds 0 to 19, three seasons each: grain arrives at the hungry town (a claim-sourced `transfer.made` of grain, `to`'s stores up by what arrived), claim-sourced
    `transfer.made` happens at more than one seed, and what arrives takes more than one value (the band's share of the shortfall: Partial lands half). Before B12c.12 the steward sent salt (8) once
    and grain never (F-SE-04). The arrival is observed at the receiving rung around the effect's own write, never read off the operand."""
    arrived: list = []                                       # (seed, kind, asked, arrived) of each transfer that executed
    real = EFFECTS["transfer"]

    def spy(w, a, res=None):
        ch = real(w, a, res)
        if ch is NO_CHANGE:
            return ch
        inner, kind, to = ch.apply, a.payload["kind"], a.payload["to"]

        def apply():
            before = w.rungs[to].stores.get(kind, 0)
            inner()
            arrived.append((w.world_seed, kind, a.payload["amount"], w.rungs[to].stores.get(kind, 0) - before))
        return type(ch)(ch.subjects, apply)
    monkeypatch.setitem(EFFECTS, "transfer", spy)
    checked = claimed_seeds = 0
    for seed in range(20):
        r = S.run(3, w=S.build(seed=seed, fixtures=X1))
        checked += 1
        claimed_seeds += any(t["claim_sourced"] and t["outcome"] == "transfer.made" for s in r["seasons"] for t in s["transfers"])
    assert checked == 20 and arrived
    grain = [x for x in arrived if x[1] == "grain" and x[3] > 0]
    assert grain, "no grain arrived at the hungry town at any of 20 seeds"
    assert claimed_seeds >= 2, claimed_seeds
    assert len({x[3] for x in arrived}) > 1, sorted({x[3] for x in arrived})
    assert all(0 < got <= asked for _s, _k, asked, got in arrived)
    assert any(got < asked for _s, _k, asked, got in arrived), "no band short of the full share landed less than was asked"


@pytest.mark.parametrize("band", ["Overwhelming", "Success", "Partial", "Failure"])
def test_transfer_conserves_at_every_band(band):
    """Total stores of each kind over all rungs are equal before and after an act at each band (the W3 audit's weighing), and what arrives is the band's share, floored: the whole at
    Overwhelming and Success, half at Partial, nothing at Failure (which refuses and moves nothing). The shipped `task_fraction` table, a hand-built act and `Resolution`."""
    w = S.build(seed=0, fixtures=X1)
    act = Act(id="a_t", actor=S.STEWARD, verb="transfer", payload={"from": S.GRANARY, "to": S.HUNGRY, "kind": "grain", "amount": 15})
    before = {k: _total(w, k) for k in ("grain", "salt")}
    granary, hungry = w.rungs[S.GRANARY].stores["grain"], w.rungs[S.HUNGRY].stores["grain"]
    ch = EFFECTS["transfer"](w, act, Resolution(band, {}))
    want = 15 * TASK_FRACTION[band].numerator // TASK_FRACTION[band].denominator
    if ch is not NO_CHANGE:
        ch.apply()
    assert {k: _total(w, k) for k in before} == before
    assert (granary - w.rungs[S.GRANARY].stores["grain"], w.rungs[S.HUNGRY].stores["grain"] - hungry) == (want, want)
    assert (ch is NO_CHANGE) == (want == 0)
    assert want == {"Overwhelming": 15, "Success": 15, "Partial": 7, "Failure": 0}[band]


def test_transfer_at_the_control_arm_delivers_whole_at_every_winning_band(monkeypatch):
    """CONTROL (`task_fraction` at `1 / 1 / 1 / 0`, `distance_step` shipped at 0): a Partial lands the whole of what was asked, as Overwhelming and Success do, and a Failure none.
    The shipped table's Partial (half, floored) is the arm the test above reads."""
    from fractions import Fraction
    for band in ("Overwhelming", "Success", "Partial"):
        monkeypatch.setitem(TASK_FRACTION, band, Fraction(1))
    monkeypatch.setitem(TASK_FRACTION, "Failure", Fraction(0))
    assert S.build(seed=0, fixtures=X1).fixtures.get("distance_step") == 0.0
    arrived = {}
    for band in ("Overwhelming", "Success", "Partial", "Failure"):
        w = S.build(seed=0, fixtures=X1)
        act = Act(id="a_t", actor=S.STEWARD, verb="transfer", payload={"from": S.GRANARY, "to": S.HUNGRY, "kind": "grain", "amount": 15})
        before = w.rungs[S.HUNGRY].stores["grain"]
        ch = EFFECTS["transfer"](w, act, Resolution(band, {}))
        if ch is not NO_CHANGE:
            ch.apply()
        arrived[band] = w.rungs[S.HUNGRY].stores["grain"] - before
    assert arrived == {"Overwhelming": 15, "Success": 15, "Partial": 15, "Failure": 0}, arrived


def test_transfer_places_in_need_are_the_askers_own_reasons_and_never_where_he_gives_from():
    """(a) a shortfall claim in his OWN ledger, (b) the rung of an unmade works he holds, (c) where a man he knows to be obliged to a seat he holds stands: each stamps a rung, each beside a
    control that stamps nothing, and the rung he gives from (where he stands, or a held seat's rung) is never among them."""
    # (a) the steward stands at the granary and learns the hungry town ran short; before the season he knows nothing
    w = S.build(seed=0, fixtures=X1)
    assert world_q.places_in_need(w, w.persons[S.STEWARD]) == ()
    S.run(1, w=w)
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
    _declare(w, d, "wk", "harbour", "S", actor="p_low")
    low = w.persons["p_low"]
    assert world_q.places_in_need(w, low) == ("S",) and world_q.places_in_need(w, w.persons["p_mid"]) == ()
    w.sites["harbour:wk"] = Site("harbour:wk", "S", "harbour", condition=0)
    assert world_q.places_in_need(w, low) == ()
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
    st = w.persons[S.STEWARD]
    q = Question("q:b12c12", "need", (), classes=((S.GRANARY, "Needy"), (S.HUNGRY, "Needy")))
    form = lambda: [c for c in opening_set(st, View(st.id, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "transfer"]
    got = form()
    assert [(c.operands["from"], c.operands["to"], c.operands["kind"], c.operands["amount"]) for c in got] == [(S.GRANARY, S.HUNGRY, "grain", 15)]
    monkeypatch.setitem(V.VERB_TABLE, "transfer", dataclasses.replace(V.VERB_TABLE["transfer"], distinct=()))
    assert sorted((c.operands["from"], c.operands["to"]) for c in form()) == [(S.GRANARY, S.GRANARY), (S.GRANARY, S.HUNGRY)]


def test_transfer_distance_is_the_ladder_path_in_contain_edges_priced_by_distance_step():
    """OBS member 20: the raw is the count of `contain` edges between the giving rung and the receiving one (up to the lowest common rung and down), carried for the row offered to `Needy` and no other,
    and weighs `distance_step` apiece. CONTROL: at the shipped step 0 it is not listed, and the control path (same rung) is 0."""
    w = S.build(seed=0, fixtures=X1)
    assert [world_q.ladder_distance(w, S.GRANARY, S.HUNGRY), world_q.ladder_distance(w, S.GRANARY, "terr_march"), world_q.ladder_distance(w, S.GRANARY, S.GRANARY),
            world_q.ladder_distance(w, S.GRANARY, "r_realm"), world_q.ladder_distance(w, S.GRANARY, "nowhere")] == [2, 1, 0, 2, 0]
    raw = lambda w, verb="transfer": dict((n, v) for n, v, _s in contest_input(w, [S.STEWARD], verb=verb, subject=S.HUNGRY).obstacle_operands).get("distance", 0.0)
    ctl = S.build(seed=0, fixtures=X1)
    assert raw(ctl) == 0.0                                                    # `distance_step` 0.0 shipped: unlisted
    w.fixtures = w.fixtures.sweep("distance_step", 1.0)
    assert raw(w) == 2.0 and raw(w, verb="tend") == 0.0 and raw(w, verb="requisition") == 0.0   # and no other row reads it
