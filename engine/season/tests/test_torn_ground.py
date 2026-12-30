"""Workplan v19 TORN GROUND: the strain spreading from the south, a sealed instruction and a failed harvest each put a person's question a prompt."""
from __future__ import annotations

from dataclasses import replace

from engine.season.boot.realm import build_realm
from engine.season.data import tensions
from engine.season.data.rosters import OCCASION_ANSWERS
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


def test_the_four_prompts_are_rostered():
    assert {"failing_together", "instructed", "dearth", "dearth_away"} <= set(OCCASION_ANSWERS)


def test_one_who_has_stood_in_two_failing_places_is_prompted_and_one_who_has_stood_in_one_is_not():
    """game-state."""
    w = build_realm(0)
    near = W.broken_near(w)[0]
    towns = {W.settlement_at(w, w.sites[s].rung): s for s in sorted(near) if W.settlement_at(w, w.sites[s].rung)}
    (first, a), (second, b) = sorted(towns.items())[:2]
    p = w.persons[sorted(w.persons)[0]]
    for t in [t for t in w.tenures if t.subject == p.id and t.kind == "contain"]:
        t.object = first
    seen = next(c for q in w.persons.values() for c in q.ledger)
    p.ledger.extend(replace(seen, id=f"c_{s}", subject=s, when=w.tick) for s in (a, b))
    w.discard_caches()
    assert W.places_strained(w, p) == ()
    w.add_tenure(Tenure("t_was", p.id, second, "contain", 0, until=0))
    w.discard_caches()
    assert set(W.places_strained(w, p)) == {a, b} == _occasions(w, p)["failing_together"]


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
    assert town not in W.ways_out(w, p, W.failed_towns(w, p))
    monkeypatch.setattr(W, "harvest_tick", lambda w_, t=None: w_.tick - 1)
    w.discard_caches()
    assert W.failed_towns(w, p) == ()
