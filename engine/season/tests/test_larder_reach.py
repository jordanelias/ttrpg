"""B12c.30 (A-116, J-02) -- a seat's larder reach is a data key: `larder_reach: report | residence`, read through
`world_q.larder_reach_of`, the one owner. B12c.32-.34 extend this file: the later tests observe the larders a seat is offered by its reach
and by the stock it reads.
"""
from __future__ import annotations

import re

import pytest

from ..data import rosters
from ..data.rosters import SEAT_ROW_BY_ID, _larder_reach_refusals, roster
from ..gaps import Unspecified
from ..queries import world_q
from ..state.carriers import Office
from ..state.world import World


def test_an_unknown_larder_reach_is_refused_naming_the_row():
    with pytest.raises(Unspecified) as e:
        _larder_reach_refusals([{"id": "off_x", "larder_reach": "granary"}])
    assert "off_x" in str(e.value) and "granary" in str(e.value)
    # a lawful value, an absent key and a non-row pass: the refusal is the key's, not the row's
    _larder_reach_refusals([{"id": "off_a", "larder_reach": "residence"}, {"id": "off_b", "larder_reach": "report"}, {"id": "off_c"}])


def test_the_load_refuses_a_row_that_misspells_the_key(monkeypatch, tmp_path):
    """The falsifier: `larder_reach: residnce` must not load. Through `_load_offices` itself, over the shipped file with its first seat row bent."""
    bent, n = re.subn(r"(?m)^(  - id:\s+(\S+)\n)", r"\1    larder_reach: residnce\n", rosters.OFFICES_YAML.read_text(), count=1)
    assert n == 1, "the shipped file's first row is not spelled `  - id: <id>`; the control would not bend it"
    first = re.search(r"(?m)^  - id:\s+(\S+)\n    larder_reach", bent).group(1)
    path = tmp_path / "offices.yaml"
    path.write_text(bent)
    monkeypatch.setattr(rosters, "OFFICES_YAML", path)
    with pytest.raises(Unspecified) as e:
        rosters._load_offices()
    assert first in str(e.value) and "residnce" in str(e.value)


def test_an_absent_larder_reach_reads_report():
    w = World(0)
    w.offices["off_unrowed"] = Office("off_unrowed", "Steward", None, [], faction="Crown")
    assert "off_unrowed" not in SEAT_ROW_BY_ID
    assert world_q.larder_reach_of(w, w.offices["off_unrowed"]) == "report"


# ======================================================================================================================================
# B12c.32 (A-116, J-02 option A) -- a requisition is aimed at the stock the seat-holder was told of: `Fixtures.larder_stock_read`
# ======================================================================================================================================
# The world is `harness/scarce.governed`: the reeve's seat (`off_march_reeve`, unrowed, so its reach reads `report`) holds the march and the two settlements under it.
# THE WORLD'S STOCK is the granary's 60 grain and the hungry town's 5; what the reeve was told is planted in his own ledger in the shape the IN-22 deposit leaves (`inferred`,
# a `stores:grain` claim about the rung), so each test says which stock he holds a claim on and which the World holds.
from ..data.fixtures import DEFAULT_FIXTURES, X1_FIXTURES
from ..data.matrix import WriteClass
from ..decision import assemble as _assemble
from ..decision import options as _options
from ..decision.choose import pack_scenes as _pack
from ..harness import scarce as S
from ..loop.driver import SeasonDriver, mint_token
from ..loop.effects_shared import EFFECTS
from ..seam.contest import Resolution
from ..state.carriers import Act, Claim
from ..state.gate import NO_CHANGE
from ..state.ids import H as _H

_BELIEVED = X1_FIXTURES.sweep("larder_stock_read", "believed")


def _reeve_world(fixtures=_BELIEVED):
    w = S.governed(fixtures=fixtures, steward_holds=False)
    assert S.REEVE_SEAT not in SEAT_ROW_BY_ID and world_q.larder_reach_of(w, w.offices[S.REEVE_SEAT]) == "report"
    return w


def _tell(w, rung, value=None, *, when=None, source="inferred"):
    """The reeve holds a claim about `rung`: `stores:grain` = `value`, or, with none, only that the place exists (`exists:Rung`), which names it and says nothing of its stock."""
    predicate, v = ("exists:Rung", True) if value is None else ("stores:grain", value)
    ledger = w.persons[S.REEVE].ledger
    ledger.append(Claim(f"c_{rung}_{predicate}_{len(ledger)}", S.REEVE, rung, predicate, v, w.tick if when is None else when, source, 63, "own"))


def _offered(w):
    return world_q.larders_in_purview(w, w.persons[S.REEVE]), world_q.larders_to_requisition(w, w.persons[S.REEVE])


def _requisitions(w):
    """The `requisition` acts the reeve forms on the first question his ledger raises, through the real `opening_set`, packed by the real `pack_scenes`."""
    p = w.persons[S.REEVE]
    qs = world_q.questions_for(w, p, since=(w.tick, 0))
    if not qs:
        return []
    cands = [c for c in _options.opening_set(p, _assemble(p, qs[0], 12), qs[0], w.fixtures) if c.verb == "requisition"]
    mint = lambda who, verb, subj: _H(w.world_seed, w.tick, who, f"act:{verb}:{subj}")
    return [a for s in _pack(p, cands, 99, w.fixtures, mint) for a in s.acts]


def test_the_stock_read_arms_are_world_and_believed_and_the_shipped_arm_is_believed():
    assert roster("larder_stock_reads") == frozenset({"world", "believed"})
    assert DEFAULT_FIXTURES.get("larder_stock_read") == "believed"            # B12c.34's flip; `world` is the control
    w = S.governed(fixtures=X1_FIXTURES.sweep("larder_stock_read", "beleived"), steward_holds=False)
    with pytest.raises(Unspecified) as e:
        world_q.larders_in_purview(w, w.persons[S.REEVE])
    assert "beleived" in str(e.value)


def test_a_lord_with_no_report_is_offered_no_larder():
    """KEPT UNINFORMED: the reeve knows the granary EXISTS (it is named in his ledger) and holds no `stores:` claim on it. At `believed` nothing is offered; at `world`, the control, the granary is (the World's 60 grain). The falsifier of the item: the World leaking into the offer at `believed` fails the first assert."""
    believed = _reeve_world()
    _tell(believed, S.GRANARY)
    assert believed.rungs[S.GRANARY].stores["grain"] > 0                                   # the World holds the stock he was not told of
    assert _offered(believed) == ((), ())
    world = _reeve_world(X1_FIXTURES.sweep("larder_stock_read", "world"))                 # the control arm, swept (the shipped arm is `believed` since B12c.34)
    _tell(world, S.GRANARY)
    assert _offered(world) == ((S.GRANARY,), (S.GRANARY,))


def test_a_reported_larder_is_offered_on_the_reported_stock():
    """THE REPORT: the reeve holds `stores:grain` 60 about the granary and is offered it, to the stamp `requisition` forms on. The same claim at 0 (the report the IN-22 deposit left for a
    drained town) offers nothing even though the World holds stock: what he was told, not what is there."""
    w = _reeve_world()
    _tell(w, S.GRANARY, 60)
    assert _offered(w) == ((S.GRANARY,), (S.GRANARY,))
    assert [a for a in _requisitions(w) if a.payload.get("subject") == S.GRANARY], "an offered larder formed no requisition"
    dry = _reeve_world()
    _tell(dry, S.GRANARY, 0)
    assert dry.rungs[S.GRANARY].stores["grain"] > 0
    assert _offered(dry) == ((), ())


def test_a_stale_report_sends_a_requisition_to_an_emptied_store():
    """THE STALE REPORT: told 60 grain, the granary is emptied afterwards by a `transfer` (the real effect, at Overwhelming). He is still offered it, the act forms, and the fold refuses it
    on `stores` -- the World's stock, which the offer never read."""
    w = _reeve_world()
    _tell(w, S.GRANARY, 60)
    gone = Act(id="a_t", actor=S.STEWARD, verb="transfer", payload={"from": S.GRANARY, "to": S.HUNGRY, "kind": "grain", "amount": w.rungs[S.GRANARY].stores["grain"]})
    ch = EFFECTS["transfer"](w, gone, Resolution("Overwhelming", {}))
    assert ch is not NO_CHANGE
    ch.apply()
    assert w.rungs[S.GRANARY].stores.get("grain", 0) == 0
    assert _offered(w) == ((S.GRANARY,), (S.GRANARY,))
    acts = [a for a in _requisitions(w) if a.payload.get("subject") == S.GRANARY]
    assert acts, "the stale report formed no requisition"
    d = SeasonDriver(w)
    out = d.resolve(mint_token(w, WriteClass.ACTS), acts, contest_max_depth=w.fixtures.get("contest_max_depth"))
    refused = [e for e in out if e.kind == "requisition.refused"]
    assert refused and not [e for e in out if e.kind == "requisition.taken"], [e.kind for e in out]
    assert any("stores" in str(e) for e in refused), refused


def test_a_told_false_stock_is_what_the_lord_aims_at():
    """A TOLD VALUE (CR-27's channel, `told_by`) ranks by the one comparator, newest first: a newer false 0 withholds a granary a true older report offered, and a newer false 60 offers a
    granary whose true older report said 0. Each arm is paired with its control (the older claim alone)."""
    w = _reeve_world()
    _tell(w, S.GRANARY, 60, when=0)
    assert _offered(w)[0] == (S.GRANARY,)                                                  # the control: the true report alone
    w.tick = 1
    _tell(w, S.GRANARY, 0, when=1, source="told_by")
    assert _offered(w) == ((), ())                                                         # the lie withholds it
    v = _reeve_world()
    _tell(v, S.GRANARY, 0, when=0)
    assert _offered(v) == ((), ())
    v.tick = 1
    _tell(v, S.GRANARY, 60, when=1, source="told_by")
    assert v.rungs[S.GRANARY].stores["grain"] > 0 and _offered(v)[0] == (S.GRANARY,)


# ======================================================================================================================================
# B12c.33 (A-116, J-02 option B) -- a seat set to `residence` reaches the larders under the place it holds, named or not
# ======================================================================================================================================
# The reeve's seat is set to `residence` by `SEAT_LARDER_REACH` (no shipped row authors it). He holds the march: the granary (60 grain) and the hungry town (5) are under it, the march's own
# treasury (60) is his seat's rung, and a far granary under the sibling territory is outside it. His ledger holds NO claim on any of them.
from ..data import rosters as _rosters
from ..state.carriers import Rung

_FAR_GRANARY = "set_far_granary"


def _residence_world(monkeypatch, reach="residence"):
    w = _reeve_world()
    w.rungs[_FAR_GRANARY] = Rung(_FAR_GRANARY, "settlement", stores=dict(S.GRANARY_STOCK))
    w.add_tenure(S.Tenure("t_in_far_granary", _FAR_GRANARY, S.FAR_TERRITORY, "contain", 0))
    monkeypatch.setitem(_rosters.SEAT_LARDER_REACH, S.REEVE_SEAT, reach)
    return w


def test_a_residence_seat_is_offered_a_larder_under_its_rung_with_no_report(monkeypatch):
    w = _residence_world(monkeypatch)
    assert world_q.larder_reach_of(w, w.offices[S.REEVE_SEAT]) == "residence" and not w.persons[S.REEVE].ledger
    both = _offered(w)
    assert both[0] == both[1] == (S.GRANARY, S.HUNGRY), both                   # not the treasury (his own rung), not the far granary (stocked, outside the subtree)
    assert [a for a in _requisitions(w) if a.payload.get("subject") == S.GRANARY], "the offered larder raised and formed no requisition on a ledger with no claim"


def test_a_report_seat_is_not(monkeypatch):
    w = _residence_world(monkeypatch, "report")
    assert _offered(w) == ((), ())
    assert not [a for a in _requisitions(w) if a.payload.get("subject") == S.GRANARY]


def test_a_residence_seat_reads_the_larder_as_it_stands(monkeypatch):
    w = _residence_world(monkeypatch)
    _tell(w, S.GRANARY, 0)                                                # a false report of an empty larder: the World holds 60
    assert _offered(w)[0] == (S.GRANARY, S.HUNGRY)
    w.rungs[S.GRANARY].stores["grain"] = 0                                # the larder as it stands is empty, whatever he was told
    _tell(w, S.GRANARY, 60)
    assert _offered(w)[0] == (S.HUNGRY,)


# ======================================================================================================================================
# B12c.34 (A-116, J-02 option A; H-163 limit 3(a)) -- the report goes up every season and the lord aims at it: `stock_report: season`, `larder_stock_read: believed`
# ======================================================================================================================================
# Both run the BUILT realm, not a hand-built world: the question the item answers is whether a real issuing seat's holder is ever offered a larder in computed play.
from ..boot.realm import build_realm
from ..harness import populated as _populated


def _issuing_asks(monkeypatch, swept):
    """`populated.run`, two seasons at seed 0, with `larders_in_purview` wrapped to record every call whose asker holds a LIVE `hold` on a seat granting `issue`: ([(asker, return)], the world)."""
    calls = []
    real = world_q.larders_in_purview

    def recording(w, p, named=None):
        out = real(w, p, named)
        if any(t.kind == "hold" and t.live and "issue" in t.granted_acts for t in p.tenures):
            calls.append((p.id, out))
        return out

    monkeypatch.setattr(world_q, "larders_in_purview", recording)
    w = build_realm(0)
    for dial, arm in swept:
        w.fixtures = w.fixtures.sweep(dial, arm)
    _populated.run(2, 0, w=w)
    return calls, w


def _settlements(calls, w):
    return {r for _, out in calls for r in out if w.rungs[r].kind == "settlement"}


def test_an_issuing_seat_is_offered_a_larder_in_the_built_realm(monkeypatch):
    """THE ITEM'S OBSERVABLE (A-116): at the shipped arms (`season`, `believed`) the built realm's `larders_in_purview` offers an `issue` seat's holder a SETTLEMENT's larder. Its falsifier is the
    twin below: at the control arms no recorded call returned one, until the `works` row made the king a founder: the twin now asserts the control offers a proper subset of the shipped arms' settlements."""
    assert DEFAULT_FIXTURES.get("stock_report") == "season" and DEFAULT_FIXTURES.get("larder_stock_read") == "believed"
    calls, w = _issuing_asks(monkeypatch, [])
    assert len(calls) >= 1, "no issuing seat's holder was asked: the recorder observed nothing"
    assert any(out for _, out in calls) and _settlements(calls, w), f"{len(calls)} calls, none offered a settlement's larder"


def test_at_the_control_arms_the_query_offers_fewer_settlements_than_the_shipped_arms(monkeypatch):
    """THE CONTROL (`stock_report: crossing`, `larder_stock_read: world`, the tree before this item). AM-E-21's 766-of-766 `()` did not survive CR-23: at the control one holder (the king's
    seat, `terr_T1`, a territory) is offered a larder in 9 of 170 recorded calls. The claim now read: the settlements the control offers are a PROPER SUBSET of the shipped arms' (two runs, each its own trajectory; R08.in/1: the king founds the works he holds at `set_s_002`, so his own ledger names it and the `world` read offers it at the control too). It was `none at all` until the `works` row made a holder a founder."""
    with monkeypatch.context() as mp:
        calls, w = _issuing_asks(mp, [("stock_report", "crossing"), ("larder_stock_read", "world")])
    assert len(calls) >= 1, "no issuing seat's holder was asked: the control observed nothing"
    # R08.in/1 (H-1481): the king now FOUNDS the works he holds at `set_s_002` (the `works` occasion row), so his own ledger names that settlement and the `world` read offers its stock at
    # the control too. The control's claim is that it offers less than the shipped arms, not that it offers a settlement to no one: the settlements it offers are a proper subset of the shipped's.
    with monkeypatch.context() as mp:
        shipped_calls, shipped_w = _issuing_asks(mp, [])
    assert _settlements(calls, w) < _settlements(shipped_calls, shipped_w), (_settlements(calls, w), _settlements(shipped_calls, shipped_w))
