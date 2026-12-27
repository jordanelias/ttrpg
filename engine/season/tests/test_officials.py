"""v19 OFFICIALS (ED-FA-0106/0107): a territory's lord's office judges local matters, so a village's plea stops there before it climbs. Observed on the realm as built."""
from __future__ import annotations

from ..boot import realm
from ..boot.realm import build_realm
from ..queries import world_q
from ..state.gate import BENCH_BASIS
from ..state.carriers import Act
from ..loop.driver import SeasonDriver
from .test_in45_carry import _fold, _kinds


def _held_territories(w):
    """Each territory rung someone holds -- the units an office judges for."""
    return sorted({t.object for t in w.tenures if t.kind == "hold" and t.live and t.object in w.rungs and w.rungs[t.object].kind == "territory"} - {"terr_ALT"})


def _benches(w):
    return {w.offices[t.object].scope_rung for t in w.tenures if t.kind == "hold" and t.live and BENCH_BASIS in t.granted_acts and t.object in w.offices}


def test_every_held_territory_has_a_bench_of_its_own():
    w = build_realm(0)
    held = _held_territories(w)
    assert len(held) >= 12
    assert not [r for r in held if r not in _benches(w)]


def test_a_duke_hears_his_own_ground_and_takes_no_lord_there():
    w = build_realm(0)
    holders = {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live}
    for duke_seat, territory in (("off_duke_valorsmark", "terr_T1"), ("off_duchess_hafenmark", "terr_T8"), ("off_duke_varfell", "terr_T12")):
        duke = holders[duke_seat]
        assert holders[f"off_lord_{territory}"] == duke
        assert territory in world_q.ancestry(w, world_q.home_of(w)[duke])


def _plea(w):
    """The first village (cohort) of a lord's-office territory files about a neighbour to the lord `governors_named` gives, and the venue it would be carried to."""
    for pid in sorted(w.persons):
        p = w.persons[pid]
        here = world_q.containing_rung_of(p)
        lords = world_q.governors_named(w, p) if p.is_cohort and here else ()
        terr = next((r for r in world_q.ancestry(w, here) if r.startswith("terr_")), None) if here else None
        if not lords or f"off_lord_{terr}" not in w.offices:
            continue
        other = next(o for o in sorted(w.persons) if o != lords[0] and o != pid and terr in world_q.ancestry(w, world_q.home_of(w).get(o) or here))
        d = SeasonDriver(w)
        out = _fold(w, d, Act(id="f", actor=pid, verb="petition", payload={"record": "pet_off", "subject": other, "to": lords[0], "from": here}))
        assert _kinds(out) == ["petition.filed"], _kinds(out)
        return terr, lords[0], world_q.petition_venue(w, pid, "pet_off")
    raise AssertionError("no village of a lord's-office territory can plead")


def test_a_villages_plea_is_heard_at_its_territory_and_climbs_when_the_office_cannot_judge(monkeypatch):
    w = build_realm(0)
    terr, lord, venue = _plea(w)
    holders = {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live}
    assert holders[f"off_lord_{terr}"] == lord
    assert venue is not None and venue[0] == terr, venue
    # CONTROL: the territory offices' power to judge removed.
    monkeypatch.setattr(realm, "OFFICES_SEATS", tuple(dict(r, remit_acts=[a for a in r["remit_acts"] if a != BENCH_BASIS]) if r["id"].startswith("off_lord_terr") else r
                                                     for r in realm.OFFICES_SEATS))
    w = build_realm(0)
    _, _, climbed = _plea(w)
    assert climbed is None or climbed[0] != terr, climbed


def test_the_kings_household_and_the_cardinals_are_sworn():
    w = build_realm(0)
    for seat, offices in (("off_king", ("off_lord_steward", "off_royal_marshal", "off_lord_treasurer", "off_spymaster", "off_parliamentary_clerk")),
                          ("off_confessor", ("off_cardinal_justice", "off_cardinal_prudence", "off_cardinal_fortitude", "off_cardinal_temperance"))):
        holders = {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live}
        assert {holders[o] for o in offices} <= set(world_q.establishment_of(w, seat)), seat


def test_a_lord_of_two_territories_hears_a_plea_at_the_one_it_rose_from(monkeypatch):
    # nobody holds two as shipped, so the Legal Advisor is given T17 as well
    monkeypatch.setattr(realm, "OFFICES_SEATS", tuple(dict(r, holder="NPC-071") if r["id"] == "off_lord_terr_T17" else r for r in realm.OFFICES_SEATS))
    w = build_realm(0)
    holds = {}
    for t in w.tenures:
        if t.kind == "hold" and t.live and t.object.startswith("off_lord_terr"):
            holds.setdefault(t.subject, []).append(w.offices[t.object].rung)
    lord, lands = next((l, r) for l, r in sorted(holds.items()) if len(r) > 1)
    heard = []
    for terr in lands:
        pid = next(i for i in sorted(w.persons) if w.persons[i].is_cohort and terr in world_q.ancestry(w, world_q.containing_rung_of(w.persons[i])))
        other = next(o for o in sorted(w.persons) if o not in (lord, pid) and terr in world_q.ancestry(w, world_q.home_of(w).get(o) or "r_valoria"))
        d = SeasonDriver(w)
        out = _fold(w, d, Act(id=f"f_{terr}", actor=pid, verb="petition", payload={"record": f"pet_{terr}", "subject": other, "to": lord,
                                                                                 "from": world_q.containing_rung_of(w.persons[pid])}))
        assert _kinds(out) == ["petition.filed"], _kinds(out)
        heard.append((terr, world_q.petition_venue(w, pid, f"pet_{terr}")))
        heard.append((terr, world_q.petition_venue(w, lord, f"pet_{terr}")))     # carried by another man (here the lord, who `give` may hand it to), it is heard where it rose
    assert len(heard) > 1 and all(v is not None and v[0] == t for t, v in heard), heard
