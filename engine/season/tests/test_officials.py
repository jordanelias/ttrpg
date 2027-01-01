"""v19 OFFICIALS (ED-FA-0106/0107): a territory's lord's office judges local matters, so a village's plea stops there before it climbs. Observed on the realm as built."""
from __future__ import annotations

from ..boot import realm
from ..boot.realm import build_realm
from ..queries import person_q, world_q
from ..queries.person_q import SEEN_PREDICATE
from ..epistemic import Seen
from ..data.rosters import FACTION_BY_PROP
from ..data.verbs import VERB_TABLE
from ..state.gate import BENCH_BASIS
from ..state.carriers import Act, Claim, Question, Tenure, View
from ..decision.options import opening_set
from ..loop.witness import content_value
from ..loop.driver import SeasonDriver
from .test_in45_carry import _fold, _kinds


def _held_territories(w):
    """Each territory rung someone holds -- the units an office judges for."""
    return sorted({t.object for t in w.tenures if t.kind == "hold" and t.live and t.object in w.rungs and w.rungs[t.object].kind == "territory"})


def _benches(w):
    return {w.offices[t.object].scope_rung for t in w.tenures if t.kind == "hold" and t.live and BENCH_BASIS in t.granted_acts and t.object in w.offices}


#: v19 PROVINCES: Königsbrück, Goldenfurt, Saltbrück and Sundfjord start with no lord of their own.  ED-SE-0119: and Halvardshelm.
_NO_LORD = ["terr_T11", "terr_T18", "terr_T19", "terr_T20", "terr_T21"]


def test_every_held_territory_has_a_bench_of_its_own():
    w = build_realm(0)
    held = _held_territories(w)
    assert len(held) >= 12
    assert [r for r in held if r not in _benches(w)] == _NO_LORD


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
    assert climbed is not None and climbed[0] in world_q.ancestry(w, terr)[1:], climbed     # it is heard above the territory, not lost


def test_the_kings_household_and_the_cardinals_are_sworn():
    w = build_realm(0)
    for seat, offices in (("off_king", ("off_royal_marshal", "off_spymaster", "off_parliamentary_clerk")),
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


def test_a_petition_about_a_man_forms_no_commit_on_him():
    """`commit`'s referent is a Proposition; a petition he is addressed by may name a man as its matter (an accusation), and the delivery must not form `commit` on him (the fold
    refused every such act). CONTROL, in the same world: the same petition naming a Proposition still forms it."""
    w = build_realm(0)
    holder, accused = "p_npc_020", "p_npc_021"
    p = w.persons[holder]
    prop = next(i for i in sorted(w.propositions) if i not in FACTION_BY_PROP and not any(      # v19 JOINING: a house's is formed only where they know whom to ask
        t.kind == "commit" and t.live and t.subject == holder and t.object == i for t in w.tenures))
    formed = {}
    for rid, terms in (("pet_man", accused), ("pet_prop", prop)):
        w.add_tenure(Tenure(f"t_{rid}", holder, rid, "hold", 0))
        p.ledger.append(Claim(f"c_{rid}", holder, rid, "content:petition", content_value({"terms": terms, "to": (holder,), "from": "r_valoria"}), 0, "firsthand", 100, "own"))
        q = Question(f"q:{rid}", "need", (rid,), rid, classes=((rid, "Record"), (terms, w.class_of(terms))))     # as `questions_for` stamps the matter of a held petition
        formed[terms] = {c.subject for c in opening_set(p, View(holder, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "commit"}
    assert accused not in formed[accused], formed
    assert prop in formed[prop], formed


def test_half_of_each_territorys_starting_reserve_stays_with_its_duchy(monkeypatch):
    """A duke's army eats from his seat's rung, which is the duchy. CONTROL: at share 0 the territories hold it all; the realm's grain and salt are the same either way."""
    def held(w):
        return [{k: sum((r.stores or {}).get(k, 0) for r in w.rungs.values() if r.kind in kinds) for k in ("grain", "salt")}
                for kinds in ({"duchy"}, {"duchy", "territory", "settlement"})]

    duchies, realm_total = held(build_realm(0))
    monkeypatch.setattr(realm, "DUCHY_RESERVE_SHARE", 0.0)
    duchies0, realm_total0 = held(build_realm(0))
    # at share 0 the duchy still keeps the whole reserve of the towns with no lord of their own, which it governs
    assert all(duchies0[k] < duchies[k] for k in duchies), (duchies0, duchies)
    assert realm_total == realm_total0, (realm_total, realm_total0)


def test_a_wrong_is_what_touched_him_or_his():
    """Part 11 §2 step 6: a challenge needs a wrong done to the challenger or his. A man whose brother was killed has one against the killer; the same killing of a stranger gives none, though he still
    holds it against the killer (every other reader takes any wrong)."""
    w = build_realm(0)
    p, striker, struck = w.persons["p_npc_036"], "p_npc_052", "p_npc_083"
    stratum = VERB_TABLE["fight"].stratum
    p.ledger.extend((Claim("c_blow", p.id, struck, "person.died", True, 0, "firsthand", 100, "own"),
                     Claim("c_hand", p.id, struck, SEEN_PREDICATE, Seen(stratum=stratum, marks=(), who=striker), 0, "firsthand", 100, "own")))
    holds = lambda: person_q.holds_dispute(p, striker, own=True)
    assert person_q.holds_dispute(p, striker) and not holds(), "a stranger's death is held against the killer and is no ground for a challenge"
    w.add_tenure(Tenure("t_brother", p.id, struck, "kin", 0))
    assert holds(), person_q.dispute_grounds(p, striker)
