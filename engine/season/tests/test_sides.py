"""v19 SIDES: whom a town backs, and a crowd that backs a newcomer standing with them -- read off the built realm. A side is an opinion, never a membership."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.rosters import faction_prop_id
from ..data.verbs import WISH_STEM
from ..queries import world_q
from ..seam.wrappers import mass_battle
from ..state.carriers import Claim

ALTONIA, CROWN = faction_prop_id("Altonia"), faction_prop_id("Valorsmark")


def _two_crowds():
    """The realm, `set_s_007` left with its own two crowds: the village folded into it counts for nothing here."""
    w = build_realm(0)
    w.persons["cohort_set_s_008"].weight = 0
    return w


def test_a_town_backs_its_holder_unless_its_people_outweigh_that_and_nobody_joins_a_house(monkeypatch):
    w = _two_crowds()
    town = "set_s_007"                                            # one Altonian crowd and one of the Crown's, equal weight: a tie goes to the holder
    assert world_q.holder_faction_of(w, town) == CROWN and world_q.backs(w, town) == CROWN
    altonian = w.persons["cohort_set_s_007_altonian"]
    altonian.weight += 1
    assert world_q.backs(w, town) == ALTONIA
    assert altonian.id not in world_q.members(w, ALTONIA)                                                          # an opinion: the crowd is no member of the house it backs
    reader = next(p for p in w.persons if world_q.home_settlement(w, p) == town)
    assert world_q.town_talk(w, reader) == "talk of the town: some here back Altonia"
    monkeypatch.setattr(world_q, "cohort_sides", lambda: {})       # CONTROL: the sides removed
    assert world_q.backs(w, town) == CROWN and world_q.town_talk(w, reader) is None


def test_a_crowd_that_backs_the_newcomer_is_not_counted_against_them(monkeypatch):
    w = _two_crowds()
    town = "set_s_007"
    seat = next(o for o in w.offices if world_q.seat_faction(w, o) == ALTONIA)
    newcomers = [p for p in world_q.members(w, ALTONIA) if not w.persons[p].is_cohort][:3]
    assert len(newcomers) == 3
    monkeypatch.setattr(world_q, "occupies", lambda _w, _r, _f: True)
    monkeypatch.setattr(world_q, "mustered", lambda _w, _at, faction: newcomers if faction == ALTONIA else [])
    monkeypatch.setattr(world_q, "seat_people_at", lambda _w, _via, _at: [])
    monkeypatch.setattr(world_q, "_soldiers_at", lambda _w, _at, _sworn, _mine: newcomers)
    assert world_q.occupying_faction(w, seat, town) == ALTONIA    # three against the one crowd of weight 2 that still stands with the Crown
    monkeypatch.setattr(world_q, "cohort_sides", lambda: {})
    assert world_q.occupying_faction(w, seat, town) is None        # CONTROL: both crowds, weight 4, outnumber them


def test_a_crowd_moves_only_on_what_it_has_heard_and_judges_it_by_its_own_creed():
    w = build_realm(0)
    church, restoration = faction_prop_id("Church of Solmund"), faction_prop_id("Restoration Movement")
    orthodox, old = w.persons["cohort_set_s_001"], w.persons["cohort_set_s_009_southern"]
    assert (world_q.crowd_side(w, orthodox), world_q.crowd_side(w, old)) == (None, None)          # CONTROL: they have heard nothing, so nothing moves them
    def hear(p, fid):                                                                              # the power's creed, argued and heard
        c = w.propositions[fid]
        p.ledger.append(Claim(f"c_{p.id}_{fid}", p.id, c.subject, f"{WISH_STEM}:{c.predicate}", c.value, 0, "told_by", 100, "p_npc_001"))

    altonian = w.persons["cohort_set_s_007_altonian"]
    for p in (orthodox, altonian):                                                                 # one power's words alone, against the crowd's creed: nobody moves
        hear(p, restoration)
    assert (world_q.crowd_side(w, orthodox), world_q.crowd_side(w, altonian)) == (None, ALTONIA)
    for p, fid in ((orthodox, church), (old, church), (old, restoration)):                         # both have now heard both
        hear(p, fid)
    assert (world_q.crowd_side(w, orthodox), world_q.crowd_side(w, old)) == (church, restoration)
    del w.propositions[faction_prop_id("Altonia")]                                                 # a world that did not seat a rostered power still answers
    assert world_q.crowd_side(w, old) == restoration


def test_a_crowd_that_sides_with_the_army_does_not_man_the_walls_against_it(monkeypatch):
    w = build_realm(0)
    town = "set_s_007"
    seat = next(o for o in w.offices if world_q.seat_faction(w, o) == ALTONIA)
    altonian = "cohort_set_s_007_altonian"
    assert altonian in mass_battle._defence(w, [], None, town, CROWN)                                  # CONTROL: nobody marching, the whole town holds its walls
    assert altonian not in mass_battle._defence(w, [], seat, town, CROWN)
    monkeypatch.setattr(world_q, "cohort_sides", lambda: {})
    assert altonian in mass_battle._defence(w, [], seat, town, CROWN)                                  # CONTROL: the side removed, it mans them


def test_backing_an_army_never_licenses_burning_the_town(monkeypatch):
    w = _two_crowds()
    town = "set_s_007"
    seat = next(o for o in w.offices if world_q.seat_faction(w, o) == ALTONIA)
    newcomers = [p for p in world_q.members(w, ALTONIA) if not w.persons[p].is_cohort][:3]
    monkeypatch.setattr(world_q, "occupies", lambda _w, _r, _f: True)
    monkeypatch.setattr(world_q, "mustered", lambda _w, _at, faction: newcomers if faction == ALTONIA else [])
    monkeypatch.setattr(world_q, "seat_people_at", lambda _w, _via, _at: [])
    monkeypatch.setattr(world_q, "_soldiers_at", lambda _w, _at, _sworn, _mine: newcomers)
    monkeypatch.setattr(world_q, "_marched_in", lambda _w: {p: (None, ALTONIA) for p in newcomers})
    assert world_q.occupying_faction(w, seat, town) == ALTONIA      # the crowd that backs them lets them in
    assert not world_q.may_ruin(w, seat, town)                      # and still counts against burning it: two crowds, weight 4, against three
    for p in world_q.townspeople(w, town):
        monkeypatch.setattr(p, "weight", 1)
    assert world_q.may_ruin(w, seat, town)                          # CONTROL: outnumbered crowds stop nobody


def test_a_marcher_is_not_offered_or_shown_a_side_he_has_not_heard():
    w = build_realm(0)
    town = "set_s_007"
    altonian = w.persons["cohort_set_s_007_altonian"]
    away = next(p for p in w.persons if not w.persons[p].is_cohort and world_q.home_settlement(w, p) not in (None, town))
    there = "cohort_set_s_007"                                    # the other crowd of the town
    assert world_q.side_heard(w, away)(altonian) is None and world_q.side_heard(w, there)(altonian) == ALTONIA
    seat = next(o for o in w.offices if world_q.seat_faction(w, o) == ALTONIA)
    assert altonian.id in mass_battle._defence(w, [], seat, town, CROWN, world_q.side_heard(w, away))
    assert altonian.id not in mass_battle._defence(w, [], seat, town, CROWN, world_q.side_heard(w, there))
