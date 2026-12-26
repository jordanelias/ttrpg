"""B11.68 (`IS-B2-FI-07`, the event half) -- A DEED NOBODY SAW IS FOUND BY AN INQUIRY ON ITS TRACE, AND A COVER STANDS AGAINST THE FINDER'S ROLL.

The hand world is `tiny_world` at `notice_arm: on`: `p_other` walks to the duchy `D`, where a Site stands and nobody else does, and damages it
(`sabotage`, a covert kind, `rosters.yaml: covert_kinds`); `p_high`, who was never there, hears the Site exists (`harness/scenarios.py::hear`, the
`own_ledger` cell `reconstruct` asks) and `reconstruct`s it. The deed is folded flat (`task_draw_arm: off`, `harness/flat_fold.py`: the question is the
find, not the saboteur's own draw) and the arm is turned back `on` for the inquiry, which `reconstruct` is graded under (`armed_by: task_draw_arm`).
A draw is keyed `H(world_seed, tick, actor, "roll:reconstruct:<act id>")`, so the world seed is the sample and the tick must be equal across arms.
"""
from __future__ import annotations

import pytest

from unittest import mock

from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.loop import resolve as _resolve_mod
from engine.season.harness import probes as P
from engine.season.harness.scenarios import hear, step, walk
from engine.season.loop.driver import SeasonDriver
from engine.season.state.attribution import live_cover
from engine.season.boot.realm import place_person
from engine.season.state.carriers import Act, Rung, Site, Tenure
from engine.season.harness.flat_fold import flat_fold, journeys_arrive

DOER, FINDER, BYSTANDER = "p_other", "p_high", "p_low"
DEED, SITE, COVER = "site.damaged", "site_x", "rec:cv"
ON = DEFAULT_FIXTURES.sweep("notice_arm", "on")
OFF = DEFAULT_FIXTURES.sweep("notice_arm", "off")
SEEDS = range(200)
# [JUSTIFIED: a test-fixture search bound, not a game value -- the act ids tried for a band; asserted reached]
SWEEP = 60


def _deed(fixtures, seed: int = 1, cover=None, bystander: bool = False):
    """`(w, d)`: the Site at `D` damaged by the doer, alone unless `bystander` (then `p_low` walks there first and the room holds two).
    `cover` is `None` (the doer takes none), or the `forgery_quality` his live cover is set to (a `conceal`, then the Record's quality pinned: the band
    of the `conceal` itself is the doer's own draw, not this test's). A tick passes after the setup in every arm, so every arm's inquiry shares its draw key."""
    w = flat_fold(P.tiny_world(fixtures))
    w.world_seed = seed
    w.sites[SITE] = Site(SITE, "D", "ruin", condition=500)
    d = SeasonDriver(w)
    if cover is not None:
        assert [e.kind for e in step(w, d, Act(id="cv", actor=DOER, verb="conceal", payload={"subject": DOER}))] == ["cover.assumed"]
        assert live_cover(w, DOER) == COVER
        w.records[COVER].forgery_quality = cover
    with pytest.MonkeyPatch.context() as mp:                                           # B22.08: a journey is drawn (`a task`); the walk to the Site is planted to arrive, the question is the find
        journeys_arrive(mp)
        if bystander:
            assert [e.kind for e in walk(w, d, Act(id="by_mv", actor=BYSTANDER, verb="move", payload={"to": "D"}))] == ["travel.moved"]
        assert [e.kind for e in walk(w, d, Act(id="mv", actor=DOER, verb="move", payload={"to": "D"}))] == ["travel.moved"]
    with mock.patch.object(_resolve_mod, "degree_of", lambda *a, **k: "Success"):       # B12c.08: `sabotage` is drawn (`a task`); the deed is planted at Success, the question is the find
        assert [e.kind for e in step(w, d, Act(id="sab", actor=DOER, verb="sabotage", payload={"site": SITE}))] == [DEED]
    w.tick += 1
    return w, d


def _reconstruct(w, d, act_id: str):
    """The finder hears the Site exists and reconstructs it, the task draw on: the Event it reports (B11.73: a winning band is `conclusion.reached`, which `rosters.yaml:
    inquiry_modules` still claims, so it uncovers the trail as the finding did)."""
    hear(w, FINDER, SITE)
    w.fixtures = w.fixtures.sweep("task_draw_arm", "on")
    (e,) = step(w, d, Act(id=act_id, actor=FINDER, verb="reconstruct", payload={"subject": SITE}))
    assert e.kind in ("conclusion.reached", "finding.none"), e.kind
    return e


def _holders(w, predicate: str = DEED) -> set:
    return {pid for pid, p in w.persons.items() if any(c.predicate == predicate for c in p.ledger)}


def test_an_unnoticed_deed_is_found_only_by_inquiry_on_its_trace():
    """A deed done where nobody stood, at `notice_arm: on`: no ledger but the doer's holds it (the control beside it: with a bystander in the room, at the
    arm `off`, the same deed IS held by him, so the count reads deposits). A `reconstruct` that draws Failure leaves the finder holding nothing; one that
    draws a band showing the hand leaves him holding the deed under the Site and the doer, inferred, and no other ledger moved."""
    w, d = _deed(ON)
    assert _holders(w) == {DOER}, _holders(w)
    w_by, _ = _deed(OFF, bystander=True)
    assert _holders(w_by) == {DOER, BYSTANDER}, _holders(w_by)                                                  # control: the instrument sees a bystander's deposit
    seen = set()
    for n in range(SWEEP):
        w, d = _deed(ON)
        e = _reconstruct(w, d, f"rc_{n}")
        held = {c.subject for c in w.persons[FINDER].ledger if c.predicate == DEED}
        if e.kind == "finding.none":
            assert held == set() and _holders(w) == {DOER}, n
            seen.add("none")
        elif e.degree in ("Success", "Overwhelming"):
            assert held == {DOER, SITE} and _holders(w) == {DOER, FINDER}, (n, held)
            assert {c.source for c in w.persons[FINDER].ledger if c.predicate == DEED} == {"inferred"}
            seen.add("found")
    assert seen == {"none", "found"}, seen


def _share(cover, quality_fixtures=ON) -> list:
    """The finder's find (a `conclusion.reached`) at each world seed, the doer holding a cover at `cover` quality or none."""
    out = []
    for s in SEEDS:
        w, d = _deed(quality_fixtures, seed=s, cover=cover)
        out.append(_reconstruct(w, d, "rc").kind == "conclusion.reached")
    return out


def test_a_concealed_deed_is_found_less_often():
    """The doer's cover (a Success `conceal`: `forgery_quality` 1) stands against the finder's roll: over 200 world seeds the same inquiry on the same trail finds
    the deed less often than where the doer holds none, and at no seed MORE often. The control: a cover at Partial's quality (0) gives the finder exactly
    what no cover gives, at every seed."""
    none, good, partial = _share(None), _share(1), _share(0)
    checked = len(none)
    assert checked >= 200 and len(good) == len(partial) == checked
    assert partial == none, "a cover at quality 0 moved a draw"
    assert all(n or not g for g, n in zip(good, none)), "a seed found the deed through the cover and not without it"
    assert 0 < sum(good) < sum(none) < checked, (sum(good), sum(none), checked)


# ======================================================================================
# B12c.10 (`IS-B3-SE-06`, the place half) -- A HIDDEN PLACE IS A WITHHELD CLAIM, FOUND BY A `surveil` ON THE PLACE AROUND IT.
# ======================================================================================
# The hand world is `tiny_world` with one more hearth, `HID`, under the settlement `S`: `p_high` stands at `S` (the searcher), `p_other` is the keeper. The place is hidden by
# the one datum (`World.hidden_places`, read by `world_q.is_hidden`); a keeper's cover on it is the `cover` Record `conceal` mints, its `terms` pointed at the rung (the second
# verb row that mints one lands with the content item, so a test plants the pointing). `surveil` is graded by the same inquiry draw as `reconstruct`: a keyed draw
# `H(world_seed, tick, actor, "roll:surveil:<act id>")`, so the world seed is the sample and the tick and act id are equal across arms.
SEARCHER, KEEPER, SETTLEMENT, HID, WATCHER = "p_high", "p_other", "S", "Hid", "p_low"
EFFORTS = (0, 1, 2)


def _hidden_world(fixtures=ON, seed: int = 1, cover=None, hidden: bool = True):
    """`(w, d)`: `tiny_world` with a hearth `HID` under `S`, marked hidden unless `hidden` is False (the control: the same hearth, nobody hiding it). `cover` is `None` (the keeper holds
    none) or the `forgery_quality` his cover on `HID` is set to (a `conceal`, its Record pointed at the place, its quality pinned: the band of the `conceal` is not this test's)."""
    w = P.tiny_world(fixtures)
    w.world_seed = seed
    w.rungs[HID] = Rung(HID, "hearth")
    w.add_tenure(Tenure("t_hid", HID, SETTLEMENT, "contain", since=0))
    if hidden:
        w.hidden_places = frozenset({HID})
    d = SeasonDriver(w)
    if cover is not None:
        with mock.patch.object(_resolve_mod, "degree_of", lambda *a, **k: "Success"):
            assert [e.kind for e in step(w, d, Act(id="cv", actor=KEEPER, verb="conceal", payload={"subject": KEEPER}))] == ["cover.assumed"]
        w.records[COVER].subject_matter["terms"] = HID
        w.records[COVER].forgery_quality = cover
    w.tick += 1
    return w, d


def _surveil(w, d, act_id: str = "sv", planted: str = None, effort: int = 0, actor: str = SEARCHER):
    """The searcher surveils the settlement, drawn (or, with `planted`, at that band). Returns the one finding Event (B26.15: a failed watch, and no other, also shows the watcher)."""
    payload = {"subject": SETTLEMENT, **({"effort": effort} if effort else {})}
    act = Act(id=act_id, actor=actor, verb="surveil", payload=payload)
    if planted is None:
        events = step(w, d, act)
    else:
        with mock.patch.object(_resolve_mod, "degree_of", lambda *a, **k: planted):
            events = step(w, d, act)
    (e,) = [e for e in events if e.kind != "watcher.seen"]
    assert (len(events) == 2) == (e.kind == "finding.none"), [x.kind for x in events]
    return e


def _names(w, pid: str, rung: str = HID) -> bool:
    from engine.season.queries.person_q import ledger_names
    return rung in ledger_names(w.persons[pid].ledger)


def _forms_a_move_to(w, pid: str, rung: str = HID) -> bool:
    """Does the real formation (`questions_for`, `opening_set`) form a `migrate` whose `to` is `rung` for `pid`, over every question he is asked since the last lap?"""
    from engine.season.decision import assemble
    from engine.season.decision import options
    from engine.season.queries import world_q
    p = w.persons[pid]
    asked = world_q.questions_for(w, p, since=(w.tick, 0))
    assert asked, "the instrument must be able to see a question: nothing was asked of him"
    return any(c.verb == "migrate" and c.operands.get("to") == rung
               for q in asked for c in options.opening_set(p, assemble(p, q, 12), q, w.fixtures))


def test_a_hidden_place_is_named_by_no_option_until_found():
    """A hidden hearth under the settlement: nobody who does not hold a claim naming it forms an act on it, and a deed done AT it (the keeper's own `surveil` there) names it to nobody
    else (the fan withholds it). A planted Failure `surveil` on the settlement deposits nothing (the control). After a planted Success one the searcher holds a claim naming the hearth
    and the next lap forms a `migrate` on it; the same world with the hearth NOT hidden is named to him by the channel that deposits (the control: the instrument sees the leak)."""
    from engine.season.queries import world_q
    # the leak, through the fan swept to `total` (every person is credited every Event): the keeper stands at the hearth and watches it; no other person's ledger may name the hearth
    total = ON.sweep("fan_out_mode", "total")
    w, d = _hidden_world(total)
    place_person(w, "p_keep", "the keeper", HID)
    keeper_act = Act(id="kv", actor="p_keep", verb="surveil", payload={"subject": HID})
    with mock.patch.object(_resolve_mod, "degree_of", lambda *a, **k: "Success"):
        step(w, d, keeper_act)
    assert not any(_names(w, pid) for pid in (SEARCHER, KEEPER, WATCHER)), "the fan told the realm of a hidden hearth"
    w_open, d_open = _hidden_world(total, hidden=False)
    place_person(w_open, "p_keep", "the keeper", HID)
    with mock.patch.object(_resolve_mod, "degree_of", lambda *a, **k: "Success"):
        step(w_open, d_open, keeper_act)
    assert _names(w_open, SEARCHER), "control: with the hearth not hidden the same watch names it (else the instrument cannot see a leak)"
    # the search
    w, d = _hidden_world()
    assert world_q.is_hidden(w, HID) and not world_q.is_hidden(w, SETTLEMENT)
    assert world_q.places_named(w, w.persons[SEARCHER]) == () and not _names(w, SEARCHER)
    assert _surveil(w, d, "sv_f", "Failure").kind == "finding.none"
    assert not _names(w, SEARCHER), "a Failure search deposited the hidden place"
    w.tick += 1
    assert _surveil(w, d, "sv_s", planted="Success").kind == "finding.made"
    assert _names(w, SEARCHER) and HID in world_q.places_named(w, w.persons[SEARCHER])
    assert not any(_names(w, pid) for pid in (KEEPER, WATCHER)), "the finding told someone but the finder"
    w.tick += 1
    assert _forms_a_move_to(w, SEARCHER), "the finder forms no act on the place he found"


def _found(cover, effort_fixtures=ON) -> list:
    """Whether the searcher holds a claim naming the hearth after his drawn `surveil`, at each world seed."""
    out = []
    for s in SEEDS:
        w, d = _hidden_world(effort_fixtures, seed=s, cover=cover)
        _surveil(w, d)
        out.append(_names(w, SEARCHER))
    return out


def test_a_kept_place_is_found_less_often():
    """The keeper's cover on the hearth (a Success `conceal`: `forgery_quality` 1) stands against the search: over 200 world seeds the same `surveil` finds the hearth less often than
    where nobody keeps it, and at no seed more often. The control: a cover at Partial's quality (0) gives exactly what an unkept hearth gives, at every seed. The unkept arm's share moves
    when the `surveil` row's difficulty level is swept and with nothing else."""
    none, good, partial = _found(None), _found(1), _found(0)
    checked = len(none)
    assert checked >= 200 and len(good) == len(partial) == checked
    assert partial == none, "a cover at quality 0 moved a draw"
    assert all(n or not g for g, n in zip(good, none)), "a seed found the place through the cover and not without it"
    assert 0 < sum(good) < sum(none) < checked, (sum(good), sum(none), checked)
    harder = DEFAULT_FIXTURES.sweep("difficulty_ob", {**DEFAULT_FIXTURES.get("difficulty_ob"), "routine": 2.4})
    assert sum(_found(None, ON.sweep("difficulty_ob", harder.get("difficulty_ob")))) < sum(none), "the row's own difficulty did not move the unkept find"


def test_a_deep_search_is_noticed_more_often():
    """A co-located watcher's notice of the search (the notice draw, `notice.notice`) rises with the act's `effort`: over 200 world seeds the share of draws that SAW it
    (any band above Failure) is strictly ordered across effort 0, 1, 2, and at no seed does a deeper search go unseen that a shallower one was seen."""
    from engine.season.data.rosters import WITNESS_CHANNELS
    from engine.season import notice as N
    seen = {}
    for effort in EFFORTS:
        row = []
        for s in SEEDS:
            w, d = _hidden_world(ON, seed=s)
            w.add_tenure(Tenure("t_watch", WATCHER, SETTLEMENT, "contain", since=0))
            e = _surveil(w, d, planted="Success", effort=effort)
            row.append(N.notice(w, WATCHER, e, WITNESS_CHANNELS[0]) not in (None, "Failure"))
        seen[effort] = row
    checked = len(seen[0])
    assert checked >= 200 and all(len(r) == checked for r in seen.values())
    assert sum(seen[0]) < sum(seen[1]) < sum(seen[2]) < checked, {k: sum(v) for k, v in seen.items()}
    assert all(b or not a for a, b in zip(seen[0], seen[1])), "a deeper search was missed where a shallower one was seen"
