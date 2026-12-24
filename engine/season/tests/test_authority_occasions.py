"""R08.in/1 (S-R08.02, S-R08.03, B51.17) -- WHAT A PERSON IS OFFERED, as occasion rows (`rosters.yaml: occasion_answers`).

Two behaviours the slate repair rests on, each read off the game and not off the roster:
  * `oblige` forms only on a seat of a faction he belongs to (the occasion `faction_seat`, `world_q.faction_seats`), not on every seat his ledger names (H-493);
  * a ruler told of a stocked larder in his purview carries the `larder` occasion, and his `requisition` on it answers it (B51.17).
"""
from __future__ import annotations

from ..decision import assemble as _assemble
from ..decision import options as _options
from ..decision.choose import occasion_of
from ..data.rosters import faction_prop_id
from ..harness import scarce as S
from ..queries import world_q
from ..state.carriers import Tenure
from .test_larder_reach import _reeve_world, _tell


def _formed(w, p, verb):
    return {c.subject for q in world_q.questions_for(w, p) for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures) if c.verb == verb}


def test_oblige_forms_only_on_a_seat_of_a_faction_he_is_in():
    from ..boot.realm import build_realm
    w = build_realm(0, None)
    checked = narrowed = 0
    for p in w.persons.values():
        told = set(world_q.seats_named(w, p, world_q.ledger_names(p.ledger)))
        mine = {t.object for t in p.tenures if t.kind == "commit" and t.live}      # his factions, read off his own commits, not through the function under test
        own = {s for s in told if faction_prop_id(w.offices[s].faction) in mine}
        formed = _formed(w, p, "oblige")
        assert formed <= own, f"{p.id}: oblige formed on {sorted(formed - own)}, seats of no faction of his"
        checked += bool(formed)
        narrowed += bool(told - own)
    assert checked >= 10, f"only {checked} persons formed an oblige: the narrowing left the verb dead, or the observer reads nothing"
    assert narrowed >= 40, "the control: most persons were told of seats outside their faction, so the narrowing is what removed them"


def test_a_ruler_told_of_a_stocked_larder_carries_the_larder_occasion_on_requisition():
    w = _reeve_world()
    p = w.persons[S.REEVE]
    _tell(w, S.GRANARY, 60)
    checked = 0
    for q in world_q.questions_for(w, p, since=(w.tick, 0)):
        if (S.GRANARY, "larder") not in q.occasions:
            continue
        for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures):
            if c.verb == "requisition" and c.subject == S.GRANARY:
                hit = occasion_of(p, c, q, w.fixtures)
                assert hit is not None and hit[1] == "larder"
                checked += 1
    assert checked >= 1, "no requisition on the told larder carried the `larder` occasion"
    unknown = _reeve_world()
    assert not any((S.GRANARY, "larder") in q.occasions for q in world_q.questions_for(unknown, unknown.persons[S.REEVE], since=(unknown.tick, 0))), "control: a larder he was not told of carries no occasion"


def test_without_its_row_the_larder_carries_no_occasion_on_requisition(monkeypatch):
    """The control the larder row needs: the term and its producer pre-date the row, so a told larder is named either way; what the ROW adds is that `requisition` answers it."""
    from ..decision import choose as CH
    w = _reeve_world()
    p = w.persons[S.REEVE]
    _tell(w, S.GRANARY, 60)
    monkeypatch.delitem(CH.OCCASION_ANSWERS, "larder")
    hits = 0
    for q in world_q.questions_for(w, p, since=(w.tick, 0)):
        for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures):
            if c.verb == "requisition" and c.subject == S.GRANARY:
                assert occasion_of(p, c, q, w.fixtures) is None
                hits += 1
    assert hits >= 1, "no requisition formed on the told larder: the control observed nothing"

def test_a_population_is_not_offered_a_seat():
    """ORDERS/2(a). A vacancy names the persons who may sit (`may_sit`), and `confer`'s conferee is one of them. FALSIFIER: a seat offered on a
    group. CONTROL: an individual he knows is offered it."""
    from ..state.carriers import Claim
    from .test_in53_vacancy_need import _heard_world, _know
    w, _ = _heard_world()
    _know(w, "p_king", "p_mid", "p_low")
    w.persons["p_low"].weight = 50
    assert w.persons["p_low"].is_cohort
    p = w.persons["p_king"]
    qs = world_q.questions_for(w, p)
    named = {i for q in qs for i, n in q.occasions if n == "vacancy"}
    assert "p_mid" in named and "p_low" not in named, named
    tos = {c.operands.get("to") for q in qs for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures) if c.verb == "confer"}
    assert "p_mid" in tos and "p_low" not in tos, tos


def test_an_empty_seat_does_not_resist_a_conferral():
    """ORDERS/2(b). `confer` on a seat nobody holds meets no opposition. FALSIFIER: the stand-in opposing it (`opposition` None). CONTROL: the same
    seat held is opposed."""
    from ..seam.wrappers import sigma
    from .test_g3_not_yours import _gov_world
    w, _ = _gov_world()
    read = lambda: sigma.contest_input(w, ["p_king"], verb="confer", seat="off_reeve", via="off_crown")
    assert read().opposition == 0.0
    w.add_tenure(Tenure("t_reeve", "p_mid", "off_reeve", "hold", since=0))
    assert sigma.contest_input(w, ["p_king", "p_mid"], verb="confer", subject="p_mid", seat="off_reeve", via="off_crown").opposition > 0      # as `sides_of` hands a held seat over
