"""Workplan v19 TORN GROUND: a sealed instruction and a failed harvest each put a person's question a prompt."""
from __future__ import annotations

from dataclasses import replace

from engine.season.boot.realm import build_realm
from engine.season.data import tensions
from engine.season.decision import options
from engine.season.harness import storybar
from engine.season.data.rosters import OCCASION_ANSWERS, OCCASION_COHORT_NARROWS, OCCASION_NARROWS
from engine.season.queries import world_q as W
from engine.season.state.carriers import Act, Record, Tenure


def _occasions(w, p) -> dict:
    out: dict = {}
    for q in W.questions_for(w, p):
        for oid, name in q.occasions:
            out.setdefault(name, set()).add(oid)
    return out


def _sealed_terms() -> str:
    return next(args["terms"][0] for c in tensions.deck() for kind, args in c.effects if kind == "paper_to")


def test_the_prompts_are_rostered():
    assert {"instructed", "dearth", "dearth_leave"} <= set(OCCASION_ANSWERS)
    assert "migrate" in OCCASION_COHORT_NARROWS and "convene" in OCCASION_NARROWS, "no prompt frees the common people to move, or a court to be called for nothing"


def test_a_sealed_instruction_prompts_its_holder_until_an_act_of_theirs_names_it():
    """game-state."""
    w = build_realm(0)
    p = w.persons[sorted(w.persons)[0]]
    w.records["rec:paper"] = Record("rec:paper", p.id, "dispensation", subject_matter={"terms": _sealed_terms(), "to": [], "at": None, "force": None})
    w.add_tenure(Tenure("t_paper", p.id, "rec:paper", "hold", 0))
    w.discard_caches()
    assert _occasions(w, p)["instructed"] == {"rec:paper"}
    w.acts.append(Act("told", p.id, "conceal", payload={"subject": "rec:paper"}))
    assert W.instructions_held(w, p) == ()


def test_a_failed_harvest_prompts_the_towns_people_in_that_season_alone(monkeypatch):
    """game-state."""
    w = build_realm(0)
    town = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and W.demanded(w, r))
    p = next(p for p in w.persons.values() if W.settlement_at(w, W.place_of(w, p.id)) == town)
    monkeypatch.setattr(W, "harvest_tick", lambda w_, t=None: w_.tick)
    monkeypatch.setattr(W, "season_band_of", lambda *a, **k: "bad")
    for r in W._subtree(w, town):
        if r in w.rungs and w.rungs[r].stores:
            w.rungs[r].stores = {}
    w.discard_caches()
    assert town in W.failed_towns(w, p) and town in _occasions(w, p)["dearth"]
    lord, asked = W.governors_named(w, p)[0], lambda: W.petition_asks(w, town, lord, p)[0]
    assert asked() in W.HUNGER_CAUSES, "a town whose harvest has just failed says why it asks"
    held = W.governing_hold(w, town)
    assert held is not None and town in W.failed_towns(w, w.persons[held.subject]), "whoever governs the town, wherever they live"
    monkeypatch.setattr(W, "harvest_tick", lambda w_, t=None: w_.tick - 1)
    w.discard_caches()
    assert W.failed_towns(w, p) == ()
    assert asked() is None, "nobody is hungry and no harvest has just failed"


def _offered(w, p, monkeypatch) -> set:
    """`(verb, subject)` of everything put before `p` over one season."""
    seen: set = set()
    real = options._opening_set

    def spy(who, *args, **kwargs):
        out = real(who, *args, **kwargs)
        if who.id == p.id:
            seen.update((c.verb, c.subject) for c in out)
        return out
    monkeypatch.setattr(options, "_opening_set", spy)
    storybar.drive(0, 1, "off", world=w)
    return seen


def test_the_holder_of_a_sealed_instruction_is_offered_concealing_it_the_season_it_arrives(monkeypatch):
    """game-state."""
    w = build_realm(0)
    p = next(p for p in w.persons.values() if not p.is_cohort and W.place_of(w, p.id))
    w.records["rec:paper"] = Record("rec:paper", p.id, "dispensation", subject_matter={"terms": _sealed_terms(), "to": [], "at": None, "force": None})
    w.add_tenure(Tenure("t_paper", p.id, "rec:paper", "hold", 0))
    seen = next(c for q in w.persons.values() for c in q.ledger)
    p.ledger.append(replace(seen, id="c_paper", subject="rec:paper", predicate="content:dispensation", value=(("terms", _sealed_terms()),), when=0))
    assert ("conceal", "rec:paper") in _offered(w, p, monkeypatch)


def test_a_failed_harvest_offers_a_petition_about_the_town(monkeypatch):
    """game-state."""
    w = build_realm(0)
    monkeypatch.setattr(W, "harvest_tick", lambda w_, t=None: w_.tick)
    monkeypatch.setattr(W, "season_band_of", lambda *a, **k: "bad")
    town = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and W.demanded(w, r))
    for r in W._subtree(w, town):
        if r in w.rungs and w.rungs[r].stores:
            w.rungs[r].stores = {}
    p = next(p for p in w.persons.values() if not p.is_cohort and W.settlement_at(w, W.lives_in(p)) == town and W.governors_named(w, p))
    assert ("petition", town) in _offered(w, p, monkeypatch)


def test_the_season_one_who_knows_the_place_first_learns_of_the_ruin_they_are_offered_looking_at_it_and_telling(monkeypatch):
    """game-state. Once: a season later the same knowledge asks nothing."""
    w = build_realm(0)
    near = W.broken_near(w)[0]
    sid = next(s for s in sorted(near) if W.settlement_at(w, w.sites[s].rung))
    p = next(p for p in w.persons.values() if not p.is_cohort and p.ledger)
    for t in w.tenures:
        if t.subject == p.id and t.kind == "contain" and t.live:
            t.object = w.sites[sid].rung
    p.ledger[:] = [c for c in p.ledger if c.subject not in near]
    p.ledger.append(replace(p.ledger[0], id="c_ruin", subject=sid, predicate="exists:Site", value=True, when=w.tick))
    w.discard_caches()
    assert W.ruin_learned(w, p) == (sid,)
    head = W.questions_for(w, p)[0]
    assert head.id == f"q:ruin:{sid}" and (sid, "ruin") in head.occasions
    offered = _offered(w, p, monkeypatch)
    assert ("examine", sid) in offered
    w.tick += 1
    assert W.ruin_learned(w, p) == ()
