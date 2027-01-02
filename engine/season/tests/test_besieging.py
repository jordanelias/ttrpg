"""Workplan v19 TOWN WALLS, besieging: an army that outnumbers the men on the walls shuts the town in, and the siege ends one of three ways.

Lane: the mass-battle suite (`references/season_test_suites.yaml`).
"""
from __future__ import annotations

import copy
import dataclasses
from unittest import mock

from engine.season.tests._seat_at_success import war_at_will  # noqa: F401  (v19 WAR AND PEACE: the war is the question here, not the road to it)
from engine.season.boot.chooser import chooser
from engine.season.boot.realm import build_realm
from engine.season.decision import assemble
from engine.season.decision import options as O
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q
from engine.season.queries.world_q import WAR_MOOD
from engine.season.state.carriers import Act, Claim, Event, Said, View, interior_of
from engine.season.data.matrix import WriteClass
from engine.season.data.requires import Observation
from engine.season.loop.driver import mint_token
from engine.season.state.gate import seat_faction
from engine.season.state.ids import H

KING, KING_SEAT, DUKE_SEAT, CROWN = "p_npc_020", "off_king", "off_duke_valorsmark", "fac_valorsmark"
DUCHESS, DUCHESS_SEAT, HAFENMARK = "p_npc_050", "off_duchess_hafenmark", "fac_hafenmark"
HAF_TOWN, CROWN_TOWN = "set_s_016", "set_s_014"


def _season(w, d, acts=None, holder=None):
    """One season in which only `acts` (`{person: act}`, taken in the first stretch) and `holder`'s own choice to surrender happen. The kinds it logged."""
    pick = chooser(w, only=holder, verbs=frozenset({"surrender"})) if holder else None

    def choose(p, v, s, ask):
        if d.lap == 0 and p.id in (acts or {}):
            return [acts[p.id]]
        return pick(p, v, s, ask) if p.id == holder else []
    seen = len(w.log)
    d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return [e.kind for e in list(w.log)[seen:]]


def _march(actor, seat, town, **payload):
    return Act(f"m_{actor}", actor, "march", payload={"subject": town, **payload}, via=seat)


def _world(seed=0):
    w = build_realm(seed)
    w.fixtures = w.fixtures.sweep("entry_draw", "off")          # a march onto another's land is never read as a visit
    return w, SeasonDriver(w)


def _besiege(w, d, actor, seat, town):
    return _season(w, d, {actor: _march(actor, seat, town, posture="besiege")})


def _field_factor(w, town):
    """What the harvest's projection passes on for `town`'s own rung of a factor of 1."""
    return dict(world_q.produce_input(w, w.fixtures.get("condition_scale"), ((town, 1.0),), ()).factor)[town]


def test_a_town_shut_in_goes_hungry_and_its_holder_may_yield_once_its_store_is_gone():
    """game-state. The army outnumbers the walls: the town is cut off, reaps nothing from the fields outside and the walls are not worn. While it has grain nothing is asked of its holder until a season has passed; hungry, she
    may give it up, and the siege is over."""
    w, d = _world()
    walls = [s.condition for s in world_q.garrison_sites(w, HAF_TOWN)]
    w.rungs[w.offices[DUKE_SEAT].rung].stores["grain"] = 100000          # the besiegers are fed throughout: a hungry army goes home
    assert _field_factor(w, HAF_TOWN) == 1.0
    assert "siege.pressed" in _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    assert _field_factor(w, HAF_TOWN) == 0
    assert world_q.cut_off_by(w, HAF_TOWN) == ((world_q.CUT_SIEGE, HAF_TOWN, CROWN),)
    assert world_q._beyond_towns(w)[HAF_TOWN] is None and [s.condition for s in world_q.garrison_sites(w, HAF_TOWN)] == walls
    assert world_q.hunger(w, HAF_TOWN)[0] == world_q.HUNGER_STARVING
    w.tick -= 1                                                    # still the season it was pressed in
    assert world_q.towns_to_yield(w, w.persons[DUCHESS]) == (HAF_TOWN,)      # v19 SIEGES: it has eaten its store, so it may yield inside the season
    w.rungs[HAF_TOWN].stores["grain"] = 1
    assert world_q.towns_to_yield(w, w.persons[DUCHESS]) == ()             # with grain left it holds out until the season turns
    w.rungs[HAF_TOWN].stores["grain"] = 0
    w.tick += 1
    lord = w.persons[DUCHESS]                                          # ED-WR-0124: away and told nothing they are not asked; standing inside they need no word of it
    told = [c for c in lord.ledger if c.predicate == "siege.pressed"]
    lord.ledger[:] = [c for c in lord.ledger if c not in told]
    assert told and world_q.towns_to_yield(w, lord) == ()
    real = world_q.place_of
    with mock.patch.object(world_q, "place_of", lambda w_, x, *a, **k: HAF_TOWN if x == DUCHESS else real(w_, x, *a, **k)):
        assert world_q.towns_to_yield(w, lord) == (HAF_TOWN,)
    lord.ledger.extend(told)
    assert "place.surrendered" in _season(w, d, holder=DUCHESS)
    assert world_q.holder_faction_of(w, HAF_TOWN) == CROWN and world_q.besiegers(w) == []


def test_an_army_that_does_not_outnumber_the_walls_shuts_nothing_in():
    """game-state. The same march against more men on the walls than the army has is refused and no siege stands."""
    w, d = _world()
    for p in world_q.townsfolk(w, HAF_TOWN):
        w.persons[p].weight = 30
    got = _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    assert "march.refused" in got and "siege.pressed" not in got and world_q.besiegers(w) == []


def test_a_besieger_storms_from_his_camp_the_day_he_orders_it(monkeypatch):
    """v19 TIRED AND HUNGRY: an army before the walls needs no road to storm them. It storms on the day it is ordered and as rested as its days before the walls have left it, where the storm on arrival is tired by the
    road; and the siege is over with the storm. Falsifier: the storm made to march the whole road again (it was)."""
    from engine.season.data.matrix import Step, WriteClass
    from engine.season.loop.driver import mint_token
    from engine.season.seam.wrappers import mass_battle as MB
    w, d = _world()
    _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    assert world_q.sits_before(w, DUCHESS, CROWN_TOWN)
    entered, real = [], MB._entry_stamina
    monkeypatch.setattr(MB, "_entry_stamina", lambda *a, **k: entered.append(real(*a, **k)) or entered[-1])
    w.rungs[world_q.seat_treasury(w, DUCHESS_SEAT)].stores = {"grain": 10 ** 6}
    d.day = 30
    storm = w.acts.append(Act("m_storm", DUCHESS, "march", payload={"subject": CROWN_TOWN}, via=DUCHESS_SEAT, day=30))
    w.step, w.frozen = Step.RESOLVE, False
    declared = d.resolve(mint_token(w, WriteClass.ACTS), [storm], 2)
    kinds = {e.kind for e in declared + d.encounter(mint_token(w, WriteClass.ACTS), declared, 2)}
    assert kinds & {"field.won", "field.lost", "field.drawn"}, sorted(kinds)
    assert entered[-1][0] == 1.0, entered
    assert w.persons[DUCHESS].under_way is None, "the siege is over with the storm"
    assert ("field.won" in kinds) == (world_q.settlement_at(w, world_q.place_of(w, DUCHESS)) == CROWN_TOWN), "beaten off, she stands where her march began, and sits before no walls"


def test_a_colleagues_march_leaves_the_besieger_before_the_walls():
    """game-state. A man sitting before the walls is not in the host another seat at his home musters, and is offered neither the town he already presses nor long work that would lift it."""
    w, d = _world()
    _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    assert [p.id for p in world_q.besiegers(w)] == [KING]
    assert KING not in world_q.marching_host(w, "p_npc_036", "off_royal_marshal")
    assert world_q.fields_in_reach(w, w.persons[KING]) == ()      # v19 SIEGES: and no other place either, having no town of his own to relieve


def test_peace_ends_a_siege_once_the_besieger_has_heard_of_it(war_at_will):
    """game-state. The war ends by a peace: the besieger sits on until word of it reaches him, then lifts the siege, and the town keeps its holder."""
    w, d = _world()
    _season(w, d, {KING: Act("m_war", KING, "declare", payload={"subject": HAFENMARK}, via=KING_SEAT)})
    assert world_q.at_war(w, CROWN, HAFENMARK)
    w.rungs[w.offices[DUKE_SEAT].rung].stores["grain"] = 100000          # the besiegers are fed throughout: only the peace can send them home
    _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    war = next(x for x in w.propositions.values() if x.mood == WAR_MOOD and {x.subject, x.value} == {CROWN, HAFENMARK})
    given = [t for t in w.tenures if t.kind == "commit" and t.object == war.id and t.live]
    for t in given:
        t.until = w.tick
    assert not world_q.at_war(w, CROWN, HAFENMARK)
    _season(w, d)
    assert [p.id for p in world_q.besiegers(w)] == [KING], "no word has reached him"
    w.persons[KING].ledger.append(Claim("c_peace", KING, given[0].id, world_q.PEACE_ACCEPTED_KIND, True, w.tick, "told_by", 100, "own"))
    assert "travel.turned_back" in _season(w, d)
    assert world_q.besiegers(w) == [] and world_q.holder_faction_of(w, HAF_TOWN) == HAFENMARK


def test_the_holders_relief_breaks_a_siege():
    """game-state. The holder is offered the march on his own town though no war is declared, meets the besiegers, and winning lifts the siege."""
    w, d = _world(seed=2)
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    assert CROWN_TOWN in world_q.fields_in_reach(w, w.persons[KING]) and world_q.field_defender(w, KING_SEAT, CROWN_TOWN) == HAFENMARK
    king = w.persons[KING]                                             # ED-WR-0124: a lord away who has heard of no siege is offered no relief of it
    told = [c for c in king.ledger if c.predicate == "siege.pressed"]
    king.ledger[:] = [c for c in king.ledger if c not in told]
    assert told and CROWN_TOWN not in world_q.fields_in_reach(w, king)
    king.ledger.extend(told)
    host = world_q.besiegers(w)[0]
    first = host.under_way
    host.under_way = dataclasses.replace(first, act=dataclasses.replace(first.act, id="m_later_siege"))       # a later siege of the same town
    w.discard_caches()
    late = [dataclasses.replace(c, when=w.tick) for c in told]                                                 # word of the first, landing only now
    king.ledger[:] = [c for c in king.ledger if c not in told] + late
    assert CROWN_TOWN not in world_q.fields_in_reach(w, king), "late word of the earlier siege was taken for word of this one"
    host.under_way = first
    king.ledger[:] = [c for c in king.ledger if c not in late] + told
    w.discard_caches()
    w.tick += 1                                                        # a telling of a siege lands on somebody who holds old first-hand word of the town
    teller = "p_npc_030"                                                # one the King will see
    assert world_q.place_of(w, teller) == world_q.place_of(w, KING)
    w.persons[teller].ledger.append(Claim("c_teller", teller, CROWN_TOWN, "siege.pressed", True, w.tick, "firsthand", 90, "own"))
    said = Said(CROWN_TOWN, "siege.pressed", True, 90, ())
    act = Act("a_word", teller, "tell", payload={"subject": CROWN_TOWN, "to": KING, "said": said})          # the telling lands: no draw is asked of it
    w.acts.append(act)
    ev = Event(H(w.world_seed, w.tick, teller, f"ev:news.told:{act.id}"), "news.told", [], [act.id], w.tick, "Success", ())
    w.log.append(ev)
    d.act_of[ev.id] = act
    d.witness(mint_token(w, WriteClass.INTERIOR), [ev])
    assert any(c.subject == CROWN_TOWN and c.predicate == "siege.pressed" and c.chain for c in king.ledger), "the old word stood for the new"
    w.tick -= 1
    assert "field.won" in _season(w, d, {KING: _march(KING, KING_SEAT, CROWN_TOWN)})
    assert world_q.besiegers(w) == [] and world_q.holder_faction_of(w, CROWN_TOWN) == CROWN


def test_a_besieger_is_fed_as_his_town_is_and_goes_home_when_it_has_nothing():
    """game-state (v19 A TOWN CAN FALL). The march's seat has an empty store: while his side's towns have grain past their people's own need the siege stands into the next season, and what the army ate is gone from them and
    from no enemy's. Control, one change: nothing to spare in those towns, and the siege is lifted at the season's accounts, the town keeping its holder. Falsifier: an army fed from the seat's store alone went home in both."""
    for bare in (False, True):
        w, d = _world()
        treasury = w.offices[DUKE_SEAT].rung
        w.rungs[treasury].stores["grain"] = 0
        assert "siege.pressed" in _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN) and world_q.besiegers(w)
        line = [r for r, _there in world_q.army_larder(w, treasury)]
        assert line[0] == treasury and line[1] == world_q.march_origin(w, KING) and HAF_TOWN not in line
        assert len(line) > 2 and {world_q.holder_faction_of(w, r) for r in line[1:]} == {CROWN}, "its own side's towns alone feed it"
        was = w.tick                                                            # no town gives its own people's bread before the next harvest, which is every fourth season's, from season 2
        for season, left, until in ((1, None, 1), (2, None, 4), (3, None, 3), (2, {}, 1)):      # the last: the barrier's own eating in autumn, the harvest not yet in
            w.tick = season
            w.discard_caches()
            for town, there in world_q.army_larder(w, treasury, left)[1:]:
                held, need = w.rungs[town].stores.get("grain", 0), world_q.demanded(w, town)["grain"]
                assert there["grain"] == max(0, held - until * need), (season, left, town, held, need)
        w.tick = was
        w.discard_caches()
        if bare:
            for r in line:
                w.rungs[r].stores["grain"] = 0
        assert world_q.unfed(w, KING) is bare
        kinds = _season(w, d)
        assert ("travel.turned_back" in kinds) is bare and bool(world_q.besiegers(w)) is not bare
        assert world_q.holder_faction_of(w, HAF_TOWN) == HAFENMARK


def test_an_army_with_a_town_taken_behind_it_is_cut_off(monkeypatch):
    """game-state. The road from the town the besieger set out from is closed by an enemy's town on it: his own towns feed him no longer, and only the store he brought does. Control: the same siege with the road open."""
    w, d = _world()
    treasury = w.offices[DUKE_SEAT].rung
    _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    assert len(world_q.army_larder(w, treasury)) > 1
    base, real = world_q.march_origin(w, KING), world_q.route
    with mock.patch.object(world_q, "_beyond_towns", lambda w_: {base: None}):      # his own town shut in turn: nothing comes out of it
        assert [r for r, _there in world_q.army_larder(w, treasury)] == [treasury]
    monkeypatch.setattr(world_q, "route", lambda w_, a, b, *x, **k: ([a, "set_s_018", b], 2) if (a, b) == (base, HAF_TOWN) else real(w_, a, b, *x, **k))      # FIXTURE EDIT, NAMED: the road goes by a Hafenmark town
    monkeypatch.setattr(world_q, "at_war", lambda w_, a, b: {a, b} == {CROWN, HAFENMARK})
    w.discard_caches()
    assert [r for r, _there in world_q.army_larder(w, treasury)] == [treasury]


def test_a_besieger_may_choose_to_storm_from_his_camp(war_at_will):
    """game-state (v19 A TOWN CAN FALL). Sitting before the walls in a war, the commander is offered one march on the town, the storm, and no second siege of it. Falsifier: he was offered no march on his own siege at all."""
    w, d = _world()
    w.rungs[w.offices[DUKE_SEAT].rung].stores["grain"] = 100000
    _season(w, d, {KING: Act("m_war", KING, "declare", payload={"subject": HAFENMARK}, via=KING_SEAT)})
    _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    king = w.persons[KING]
    assert world_q.sits_before(w, KING, HAF_TOWN) and world_q.held_by_his_siege(w, king) and HAF_TOWN not in world_q.fields_in_reach(w, king)

    def postures():
        w.discard_caches()
        me = interior_of(king, w.tick, w.fixtures.claim_decay())                     # what the chooser is handed
        return {c.operands.get("posture") for q in world_q.questions_for(w, king) for c in O.opening_set(me, assemble(king, q, 12), q, w.fixtures) if c.verb == "march" and c.subject == HAF_TOWN}
    assert postures() == {"storm"}
    w.tick -= 1                                     # still the season he sat down in: he has marched on it once already
    assert postures() == set()


def test_the_townsfolk_beside_an_army_at_home_are_cut_by_their_whole_loss(monkeypatch):
    """game-state (TOWN WALLS). The holder's army is at home, raised elsewhere, and the town's people stand beside it with no unit row: their body is cut by their whole share of the loss, dead, hurt
    and fled, as when they stand alone. THE FALSIFIER: cut by the dead alone, the hurt and fled are written nowhere."""
    from engine.season.data.fixtures import REALM_FIXTURES
    from engine.season.loop import effects_combat as EC
    from engine.season.state.carriers import Tenure
    w = build_realm(0, fixtures=REALM_FIXTURES.sweep("armies_at_build", "empty"))
    w.fixtures, d = w.fixtures.sweep("entry_draw", "off"), SeasonDriver(w)
    army = world_q._module_of_role(world_q.ARMY_ORDER)
    for faction, cohorts, men in ((CROWN, ("cohort_set_s_001", "cohort_set_s_002"), 1900), (HAFENMARK, ("cohort_set_s_019", "cohort_set_s_020"), 500)):
        rec = w.records[world_q.army_of(w, faction)]
        new = army.form(rec.subject_matter, "l", "levy")
        for c in cohorts:
            new = army.assign(army.raised(new, c, "levy", men), "l", c, men)
        rec.subject_matter = new
    for t in w.persons[DUCHESS].tenures:
        if t.kind == "contain" and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_home", DUCHESS, HAF_TOWN, "contain", w.tick))
    seen, real = [], EC._army_aftermath
    monkeypatch.setattr(EC, "_army_aftermath", lambda *a: seen.append(a[2]) or real(*a))
    town = world_q.townsfolk(w, HAF_TOWN)
    before = {p: w.persons[p].body for p in town}
    _season(w, d, {KING: _march(KING, DUKE_SEAT, HAF_TOWN)})
    (outcome,) = seen
    shares = {part.id: part.share for part in outcome.defender.parts}
    scale = w.fixtures.get("condition_scale")
    assert town and all(shares[p] < scale for p in town), "vacuous unless the townsfolk lost men"
    assert {p: w.persons[p].body for p in town} == {p: max(1, before[p] * shares[p] // scale) for p in town}


def test_who_commands_inside_a_starving_town_may_yield_it_and_answers_for_it(monkeypatch):
    """ED-SE-0123, game-state. The captain of the guard, whose seat reaches no town, may yield the one they stand in, knowing of the siege by being in it; elsewhere they may not. Every season without bread, the dead, a beaten relief or no
    army to send each weigh once more; their lord's order to hold weighs against and bars nothing, and having said yes to it they have still broken it by yielding."""
    from .test_dispatch_sends import _resolve, _witnessed
    from .test_order_faults import _reached, _stand
    from ..harness import probes as P
    captain, real = "p_npc_035", world_q.place_of
    w, d = _world()
    w.rungs[w.offices[DUCHESS_SEAT].rung].stores["grain"] = 100000
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    p, rungs = w.persons[captain], [w.rungs[r] for r in (CROWN_TOWN, *world_q.common_stores(w, world_q.home_of(w)).get(CROWN_TOWN, ()))]
    for r in rungs:
        r.stores = {"grain": 0, "salt": 0}
    _stand(w, captain, CROWN_TOWN)
    p.ledger[:] = [c for c in p.ledger if c.predicate not in world_q.BESIEGED_KINDS]
    assert world_q.towns_to_yield(w, p) == (CROWN_TOWN,)
    _stand(w, captain, "set_s_003")
    p.ledger.append(dataclasses.replace(w.persons[DUCHESS].ledger[0], id="c_word", holder=captain, subject=CROWN_TOWN, predicate="siege.pressed", when=w.tick))
    assert list(world_q.sieges_known(w, p)) and world_q.towns_to_yield(w, p) == (), "who is not inside has no say by it"
    _stand(w, captain, CROWN_TOWN)

    weigh = lambda: world_q.reasons_to_yield(w, p, CROWN_TOWN)
    monkeypatch.setattr(world_q, "hunger_since", lambda w_, t: w_.tick - 1)
    assert weigh() == 1
    with monkeypatch.context() as m:
        m.setattr(world_q, "hunger_since", lambda w_, t: w_.tick - 3)
        assert weigh() == 3, "each season weighs"
    with monkeypatch.context() as m:
        m.setattr(world_q, "_armies_held", lambda w_: [])
        assert weigh() == 2, "no army to send"
    with monkeypatch.context() as m:
        m.setattr(world_q, "has_men", lambda w_, rid: False)
        assert weigh() == 2, "nor one with no men in it"
    with monkeypatch.context() as m:
        m.setattr(world_q, "place_of", lambda w_, x, *a, **k: None if x != captain else real(w_, x, *a, **k))
        assert weigh() == 1, "an army on the road is coming"
    w.acts.append(Act("relief", KING, "march", payload={"subject": CROWN_TOWN}, via=DUKE_SEAT))
    sad = copy.deepcopy(w)
    weighed = lambda: world_q.reasons_to_yield(sad, sad.persons[captain], CROWN_TOWN)
    sad.log.append(Event("e_thin", "weight.changed", [P.apparatus_receipt(sad, world_q.townsfolk(sad, CROWN_TOWN)[0], "set", "Event", "exists")], ["ROOT"], sad.tick))
    assert weighed() == 2, "its dead"
    sad.log.append(Event("e_beaten", "field.lost", [P.apparatus_receipt(sad, KING, "set", "Event", "exists")], ["relief"], sad.tick))
    assert weighed() == 3, "a relief beaten under its walls"
    asked = lambda: next(q for q in world_q.questions_for(w, p) if (CROWN_TOWN, "siege") in q.occasions)
    from ..decision.choose import occasion_of
    give = next(c for c in O.opening_set(p, View(captain, [], w.fixtures.get("view_k"), asked()), asked(), w.fixtures) if c.verb == "surrender" and c.subject == CROWN_TOWN)
    one = occasion_of(p, give, asked(), w.fixtures)[2]
    monkeypatch.setattr(world_q, "_armies_held", lambda w_: [])
    assert occasion_of(p, give, asked(), w.fixtures)[2] == 2 * one > 0

    rec = "rec:ho1"
    _witnessed(w, d, _resolve(w, d, Act(id="ho1", actor=KING, verb="dispatch", via=DUKE_SEAT, payload={"subject": captain, "dest": CROWN_TOWN, "deed": "hold"})))
    assert w.records[rec].subject_matter["order"] == "hold"
    _reached(w, captain, rec)
    assert weigh() == 1 and world_q.towns_to_yield(w, p) == (CROWN_TOWN,), "an order weighs and does not bar"
    p.ledger.append(Claim("c_yes", captain, rec, "compliance.given", "yes", w.tick, "firsthand", 100, "own", doer=captain))
    with monkeypatch.context() as m:
        m.setattr(world_q, "a_stage_unmatured", lambda _w, _rec: False)
        assert world_q.order_ignored_by(w, rec) is None
        assert "place.surrendered" in [e.kind for e in _resolve(w, d, Act(id="give1", actor=captain, verb="surrender", via="off_guard_captain", payload={"subject": CROWN_TOWN}))]
        assert world_q.holder_faction_of(w, CROWN_TOWN) == HAFENMARK
        assert world_q.order_ignored_by(w, rec) == (KING, captain)
    w.tick, d.lap = w.tick + 1, 0
    d.witness(mint_token(w, WriteClass.INTERIOR), [])
    assert world_q.place_of(w, captain) == CROWN_TOWN and not any(c.subject == rec and c.predicate == "order.held" for c in w.persons[KING].ledger), "standing in a town they yielded is not holding it"


def test_who_sees_a_town_knows_about_how_many_would_defend_it():
    """ED-SE-0124, game-state. Nobody knows at the start. Who comes to a town, watches it, or is turned back from its walls holds about how many men would defend it, to one figure, and not the true number;
    somebody who has seen nothing and been told nothing holds nothing."""
    from ..queries.person_q import STRENGTH_CLAIM, believed_strength
    from ..loop.effects_migration import arrived
    from .test_order_faults import _stand
    from .test_playable_inquiry import _look
    w, d = _world()
    knows = lambda p, town: believed_strength(w.persons[p], town, w.tick, w.fixtures.claim_decay())
    true = world_q.host_men(w, world_q.defenders(w, HAF_TOWN, HAFENMARK), HAFENMARK)
    shown, = world_q.numbers_shown(w, HAF_TOWN)
    assert (shown.subject, shown.predicate) == (HAF_TOWN, STRENGTH_CLAIM) and shown.value != true and abs(shown.value - true) <= 10 ** (len(str(true)) - 1) / 2
    assert not any(c.predicate == STRENGTH_CLAIM for p in w.persons.values() for c in p.ledger)
    assert shown in arrived(w, KING, HAF_TOWN)
    watcher = "p_npc_052"
    _stand(w, watcher, HAF_TOWN)
    _look(w, d, Act(id="a_watch", actor=watcher, verb="surveil", payload={"subject": HAF_TOWN}), "Success")
    assert knows(watcher, HAF_TOWN) == shown.value, "who watches it learns"
    with mock.patch.object(world_q, "defenders", lambda *_a: []):
        assert [o.value for o in world_q.numbers_shown(w, HAF_TOWN)] == [0], "a town nobody would defend is seen to be so"
    bare = {p: w.persons[p].weight for p in world_q.townsfolk(w, HAF_TOWN)}
    for p in bare:
        w.persons[p].weight = 30                                    # more men on the walls than he has
    told, = world_q.numbers_shown(w, HAF_TOWN)
    w.rungs[w.offices[DUKE_SEAT].rung].stores["grain"] = 100000
    assert "march.refused" in _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    assert knows(KING, HAF_TOWN) == told.value > shown.value, "turned back from the walls, he has seen how many"
    assert knows("p_npc_036", HAF_TOWN) is None, "who has neither seen it nor been told knows nothing"


def test_an_army_at_drill_leaves_it_to_relieve_a_town_of_its_own():
    """ED-SE-0124, game-state. At drill an army goes nowhere that season, unless a town of its own side is shut in and its commander knows."""
    from ..loop.sides import sides_of
    w, d = _world()
    w.rungs[w.offices[DUCHESS_SEAT].rung].stores["grain"] = 100000
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    king, army = w.persons[KING], w.records[world_q.army_of(w, CROWN)].subject_matter
    goes = lambda town: bool(sides_of(w, _march(KING, DUKE_SEAT, town), town, "a field")[0])
    assert goes(CROWN_TOWN) and goes(HAF_TOWN) and CROWN_TOWN in world_q.fields_in_reach(w, king)
    army["units"][0]["drilled"] = w.tick
    w.discard_caches()
    assert world_q.army_at_drill(w, king)
    assert goes(CROWN_TOWN) and not goes(HAF_TOWN) and world_q.march_reasons(w, king) == {CROWN_TOWN: "relief"}


def test_a_commander_marches_by_what_they_believe_of_the_enemys_numbers(monkeypatch):
    """ED-SE-0128, game-state. With no word a commander supposes what is usual in a town of that size and a quarter more; told a number they go by it, true or not, and it drifts back as the word ages. Half as many men again or more leaves
    nearly all of the reasons for a march, about even half of them, fewer hardly any; what speaks against it is untouched. A relief is not weighed so."""
    from ..decision import choose as C
    from ..queries.person_q import STRENGTH_CLAIM
    w, d = _world()
    king = w.persons[KING]
    men = world_q.host_men(w, world_q.marching_host(w, KING, DUKE_SEAT), CROWN)
    hope = lambda: world_q.march_hope(w, king, DUKE_SEAT, HAF_TOWN)
    supposed = world_q.believed_defenders(w, king, HAF_TOWN)
    for p in world_q.townsfolk(w, HAF_TOWN):
        w.persons[p].weight = 30
    assert world_q.believed_defenders(w, king, HAF_TOWN) == supposed > 0, "nobody supposes the number that is there"
    sure = w.fixtures.get("confidence_default")

    def told(n, when=None):
        king.ledger[:] = [c for c in king.ledger if c.predicate != STRENGTH_CLAIM]
        king.ledger.append(Claim("c_n", KING, HAF_TOWN, STRENGTH_CLAIM, n, w.tick if when is None else when, "told", sure, "own"))
    got = []
    for n in (men // 3, men - 1, 3 * men):
        told(n)
        got.append(hope())
    assert got == [0.95, 0.5, 0.05]
    told(3 * men, when=w.tick - 1000)
    assert world_q.believed_defenders(w, king, HAF_TOWN) == supposed, "word too old to go by"

    march = next(O.Candidate(v, HAF_TOWN, {}) for v in ("march",))
    memo = lambda: C.deliberation_memo(king, w.fixtures)
    at = lambda share: C.score_terms(king, march, w.fixtures, memo(), (lambda _act, _bands: share))
    monkeypatch.setattr(C, "stance_term", lambda *_a: 8.0)
    monkeypatch.setattr(C, "fit_term", lambda *_a: -3.0)
    whole, little = at(1.0), at(0.05)
    assert all(b == (a * 0.05 if a > 0 else a) for a, b in zip(whole, little)) and whole[1] == 8.0 and little[2] == -3.0, (whole, little)

    w.rungs[w.offices[DUCHESS_SEAT].rung].stores["grain"] = 100000
    assert "siege.pressed" in _besiege(w, d, DUCHESS, DUCHESS_SEAT, CROWN_TOWN)
    assert world_q.march_hope(w, king, DUKE_SEAT, CROWN_TOWN) is None
    with monkeypatch.context() as m:      # the Duchess stands in a town of his that she won and has not kept: who is there is her army, whose number nobody has told him
        m.setattr(world_q, "relief_of", lambda *_a: None)
        m.setattr(world_q, "field_defender", lambda *_a: HAFENMARK)
        assert world_q.march_hope(w, king, DUKE_SEAT, CROWN_TOWN) is None
    from ..seam.wrappers.sigma import believed_chance
    told(men // 3)
    ask = lambda: believed_chance(w, king, _march(KING, DUKE_SEAT, HAF_TOWN), ("Won", "Invested"))
    assert ask() == 0.95
    monkeypatch.setattr("engine.season.loop.sides.may_march", lambda *_a: False)
    assert ask() == 0.05, "through a seat with no men to send, a march is a hopeless one"


def test_the_head_of_the_house_may_yield_a_town_it_won_on_anothers_land():
    """ED-SE-0130, game-state. A town held on land no post of the house reaches is its head's to give up once they know of the siege, and no other lord's from afar; and the head of one house has no say over another's town."""
    from ..state.gate import commands_within, purview_reaches
    w, d = _world()
    jarl, seat = "p_npc_052", "off_duke_varfell"
    w.rungs[w.offices[DUKE_SEAT].rung].stores["grain"] = 100000
    assert "siege.pressed" in _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    assert not purview_reaches(w, w.offices[seat], HAF_TOWN)
    for r in (HAF_TOWN, *world_q.common_stores(w, world_q.home_of(w)).get(HAF_TOWN, ())):
        w.rungs[r].stores = {"grain": 0, "salt": 0}
    word = next(c for c in w.persons[DUCHESS].ledger if c.predicate == "siege.pressed")
    for who in (jarl, "p_npc_082"):
        w.persons[who].ledger.append(dataclasses.replace(word, id=f"c_word_{who}", holder=who))
    asked = lambda who: world_q.towns_to_yield(w, w.persons[who])
    assert asked(jarl) == (), "it is not his house's"
    real = world_q.holder_faction_of
    with mock.patch.object(world_q, "holder_faction_of", lambda w_, r, *a, **k: "fac_varfell" if r == HAF_TOWN else real(w_, r, *a, **k)):
        assert asked(jarl) == (HAF_TOWN,) and asked("p_npc_082") == () == asked(DUCHESS)
    assert commands_within(w, jarl, w.offices[seat], HAF_TOWN) and not commands_within(w, "p_npc_082", w.offices["off_military_jarl"], HAF_TOWN)


def test_starved_townspeople_may_open_the_gates_and_their_lord_holds_it_against_them(monkeypatch):
    """ED-SE-0126, game-state (Jordan). After a whole season without bread, with nobody of their lord's side and of rank inside, the town's own people may let the besieger in; hunger weighs for it and what they fear of whoever stands outside
    against it, and it is done against their lord, who holds it against them. Falsifiers: asked when they ate last season, with a captain inside, of a guard or people of another town, or while they
    dread the besieger or love their lord more than they hunger."""
    from .test_dispatch_sends import _resolve, _witnessed
    from .test_order_faults import _stand
    from ..decision.choose import stance_referent
    w, d = _world()
    w.rungs[w.offices[DUKE_SEAT].rung].stores["grain"] = 100000
    assert "siege.pressed" in _besiege(w, d, KING, DUKE_SEAT, HAF_TOWN)
    for r in (HAF_TOWN, *world_q.common_stores(w, world_q.home_of(w)).get(HAF_TOWN, ())):
        w.rungs[r].stores = {"grain": 0, "salt": 0}
    w.discard_caches()
    folk = w.persons[next(p for p in world_q.townsfolk(w, HAF_TOWN) if w.persons[p].is_cohort)]
    far = next(p for p in w.persons.values() if p.is_cohort and world_q.settlement_at(w, world_q.place_of(w, p.id)) != HAF_TOWN)
    since = [w.tick]
    monkeypatch.setattr(world_q, "hunger_since", lambda w_, t: since[0] if t == HAF_TOWN else None)
    w._subsistence_shortfall.pop(folk.id, None)
    assert world_q.towns_to_yield(w, folk) == (), "they ate last season"
    since[0] = w.tick - 1
    w._subsistence_shortfall[folk.id] = {"grain": 3}
    w.discard_caches()
    asked = lambda who: world_q.towns_to_yield(w, who)
    assert asked(folk) == (HAF_TOWN,) and asked(far) == ()
    new = copy.deepcopy(w)
    new.log.append(Event("e_short", "stores.changed", [], ["ROOT"], new.tick, observed=(Observation(HAF_TOWN, "shortfall:grain", 40),)))
    assert world_q.towns_to_yield(new, new.persons[folk.id]) == (), "the first season they go without is not over"
    descent, folk.heritage = folk.heritage, None
    assert asked(folk) == (), "the lord's guard is not the town"
    folk.heritage = descent
    for who, feels in ((KING, -25.0), (DUCHESS, 25.0)):
        with monkeypatch.context() as m:
            m.setattr(world_q, "regard", lambda p, x, fx=None, who=who, feels=feels: feels if x == who else 0.0)
            assert asked(folk) == (), "hunger has not yet outweighed what they feel"
    officer = next(p for p in w.persons.values() if not p.is_cohort and p.id != DUCHESS and any(seat_faction(w, t.object) == HAFENMARK for t in w.seat_holds(p.id)))
    _stand(w, officer.id, HAF_TOWN)
    assert asked(folk) == (), "who commands inside is asked instead"
    _stand(w, officer.id, CROWN_TOWN)
    weigh = lambda: world_q.reasons_to_yield(w, folk, HAF_TOWN)
    calm = weigh()
    since[0] = w.tick - 2
    assert weigh() == calm + 1, "another season without bread"
    with monkeypatch.context() as m:
        m.setattr(world_q, "regard", lambda p, who, fx=None: -10.0 if who == KING else 0.0)
        assert weigh() == calm - 1, "they fear him"
    folk.ledger.append(Claim("c_lord", folk.id, HAF_TOWN, f"held_by:{DUCHESS}", True, w.tick, "firsthand", 90, "own"))
    put = next(q for q in world_q.questions_for(w, folk) if (HAF_TOWN, "siege") in q.occasions)
    give = next(c for c in O.opening_set(folk, View(folk.id, [], w.fixtures.get("view_k"), put), put, w.fixtures) if c.verb == "surrender" and c.subject == HAF_TOWN)
    assert stance_referent(folk, give, w.fixtures) == DUCHESS
    before = world_q.regard(w.persons[DUCHESS], folk.id, w.fixtures)
    w.persons[DUCHESS].ledger[:] = [c for c in w.persons[DUCHESS].ledger if c.subject != folk.id]
    events = _resolve(w, d, Act(id="gates", actor=folk.id, verb="surrender", payload={"subject": HAF_TOWN}))
    assert "place.surrendered" in [e.kind for e in events] and world_q.holder_faction_of(w, HAF_TOWN) == CROWN
    _witnessed(w, d, events)
    held = [c for c in w.persons[DUCHESS].ledger if c.predicate == "place.surrendered" and c.subject == folk.id]
    assert held and held[0].touched == DUCHESS, [(c.subject, c.predicate) for c in w.persons[DUCHESS].ledger if "surr" in c.predicate]
    assert world_q.regard(w.persons[DUCHESS], folk.id, w.fixtures) < before


def test_a_lord_who_raises_an_army_does_not_leave_his_town_with_nobody():
    """ED-SE-0130, game-state. At war the Jarl may raise every man of his towns but those who hold them: a guard sworn to a post gives no more than in peace; a town whose guard cannot hold it (away, or in custody) keeps the smallest body
    that counts as one; where he has word of an enemy on the move beside a town, its people too give no more than in peace. A lord with no army yet and no other men may take them all. What he is offered is what he may raise, and the men
    raised are those left. Falsifier: a town of his with nobody in it."""
    from ._before_walls import give_men
    from .test_dispatch_sends import _resolve
    jarl, hall, army = "p_npc_052", "off_duke_varfell", world_q._module_of_role(world_q.ARMY_ORDER)
    w, d = _world()
    town = next(t for t in sorted(w.rungs) if w.rungs[t].kind == "settlement" and world_q.holder_faction_of(w, t) == "fac_varfell" and t != world_q.settlement_at(w, world_q.place_of(w, jarl)))
    give_men(w, jarl, "off_skald_chief", at=town)
    guard, folk = "cohort_men_off_skald_chief", [c for c, home in world_q.residence_of(w).items() if world_q.is_townspeople(w, c) and world_q.settlement_at(w, home) == town]
    free = lambda c: world_q.free_men(w, c, world_q.enrolled_men(w))
    kept = lambda: {c: n for army_ in world_q.kept_on_the_walls(w, jarl, "fac_varfell") for c, _t, n in army_["trained"]}
    whole = {c: army.under_arms_cap(w.persons[c].weight) for c in (guard, *folk)}
    assert folk and kept()[guard] == whole[guard] - whole[guard] // 4 and not any(c in kept() for c in folk), "the people may be raised, their guard may not"
    with mock.patch.object(world_q, "held_in_place", lambda _w, pid: pid == guard):
        assert guard not in kept() and sum(kept()[c] for c in folk if c in kept()) == army.UNIT_ROUT_FLOOR
    with mock.patch.object(world_q, "army_floor", lambda: 10 ** 9), mock.patch.object(world_q, "footing_wanted", lambda *_a: "war"), \
            mock.patch.object(world_q, "levy_cohorts", lambda _w, _p, real=world_q.levy_cohorts(w, jarl): tuple(c for c in real if c[0] in whole)):
        assert not kept(), "he has nobody else and a war to fight"
    lands = lambda: world_q.lands_in_danger(w, w.persons[jarl])
    with mock.patch.object(world_q, "at_war", lambda _w, a, b: {a, b} == {"fac_varfell", CROWN}):      # the two things heard of one march: where it goes, and who leads it against whom
        w.persons[jarl].ledger.append(Claim("c_where", jarl, town, "march.declared", True, w.tick, "firsthand", 90, "own", lap=5))
        assert not lands(), "a march on his town, and not whose"
        w.persons[jarl].ledger.append(Claim("c_whose", jarl, KING, "march.declared", True, w.tick, "firsthand", 90, "own", lap=5, touched=jarl))
        assert world_q.enclosing_territory(w, town) in lands() and sum(kept().get(c, 0) for c in (guard, *folk)) >= 0.75 * sum(whole.values()) - 1
        del w.persons[jarl].ledger[-2:]
        w.persons[jarl].ledger.append(Claim("c_seen", jarl, KING, "army.arrived", True, w.tick, "firsthand", 90, "own", lap=6, touched=town))
        assert world_q.enclosing_territory(w, town) in lands()
        w.persons[jarl].ledger.pop()
    rid = world_q.army_of(w, "fac_varfell")
    with mock.patch.object(world_q, "footing_wanted", lambda *_a: "war"):
        w.records[rid].subject_matter["footing"] = "war"
        from engine.season.harness import military_menu
        assert max(n for c, _t, n in military_menu.menu(w, jarl).raise_ if c == guard) == whole[guard] // 4, "he is offered men he may not take"
        assert "army.recruited" in [e.kind for e in _resolve(w, d, Act(id="raise", actor=jarl, verb="recruit", via=hall, payload={"subject": rid}))]
    assert free(guard) == whole[guard] - whole[guard] // 4 and all(free(c) + free(guard) > 0 for c in folk), "his own town was left with nobody"
