"""A LORD SHUTS THEIR STORES TO THEIR NEIGHBOURS (ED-SE-0117): whoever holds a town or its land may; a shut store feeds only the people beneath it, until the next harvest or until it is opened; those it leaves
hungry know who shut it, hold it against them and may plead with them; and nobody is offered it who has no reason."""
from __future__ import annotations

from dataclasses import replace

from ..boot.realm import build_realm
from ..data.rosters import HARM_GRADES
from ..loop.driver import SeasonDriver
from ..queries import person_q, trouble_q
from ..queries import world_q as q
from ..state.carriers import Act
from .test_v19_plea import _answers, _plead, _run

SHUT, OPENED = q.STORES_SHUT_KIND, q.STORES_OPENED_KIND


def _world(seasons=3):
    w = build_realm(0)
    d = SeasonDriver(w)
    for _ in range(seasons):
        _season(w, d)
    return w, d


def _season(w, d, *acts):
    """One season in which only `acts` happen, each in its doer's first stretch. The kinds it logged."""
    left, seen = list(acts), len(w.log)

    def choose(p, *_a):
        mine = [a for a in left if a.actor == p.id]
        for a in mine:
            left.remove(a)
        return mine
    d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.discard_caches()
    assert not left, "an act was never taken"
    return [e.kind for e in list(w.log)[seen:]]


def _kept(w):
    return [(p, r) for p in sorted(w.persons) for r in q._stores_kept(w, p)]


def _neighbour(w, store):
    """A town that draws on `store` and is not beneath it, with no grain of its own."""
    return next(t for t, lands in sorted(q._beyond_towns(w).items()) if lands and store in lands and store not in q.ancestry(w, t) and not (w.rungs[t].stores or {}).get("grain"))


def test_a_shut_store_feeds_only_its_own_until_the_harvest_and_only_its_keeper_shuts_or_opens_it():
    w, d = _world()
    lord, store = next((p, r) for p, r in _kept(w) if w.rungs[r].kind == q.HUNGER_KIND and w.rungs[r].stores["grain"] > 200)
    town = _neighbour(w, store)
    stranger = next(p for p in sorted(w.persons) if not w.persons[p].is_cohort and not q.may_shut(w, p, store))
    assert SHUT not in _season(w, d, Act("s0", stranger, "shut_stores", payload={"subject": store})) and not q.stores_shut(w)
    w, d = _world()
    assert SHUT in _season(w, d, Act("s1", lord, "shut_stores", payload={"subject": store}))
    assert q.stores_shut(w) == {store: lord} and store not in q._beyond_towns(w)[town]
    before = w.rungs[store].stores["grain"]
    assert OPENED not in _season(w, d, Act("s4", stranger, "open_stores", payload={"subject": store})) and q.stores_shut(w) == {store: lord}          # the meal of summer: its own people's, and nobody else's
    own = q.demanded(w, store).get("grain", 0)
    spoiled = before - own - w.rungs[store].stores["grain"]
    assert 0 <= spoiled <= before // 4 + 1, (before, own, w.rungs[store].stores)
    assert OPENED in _season(w, d, Act("s2", lord, "open_stores", payload={"subject": store})) and not q.stores_shut(w)
    assert SHUT in _season(w, d, Act("s3", lord, "shut_stores", payload={"subject": store}))
    for _ in range(4):
        if not q.stores_shut(w):
            break
        _season(w, d)
    assert not q.stores_shut(w) and store in q._beyond_towns(w)[town], "it outlasted the harvest"


def test_the_hungry_know_who_shut_the_stores_hold_it_against_them_and_plead_with_them():
    w, d = _world()
    kept = _kept(w)
    _season(w, d, *(Act(f"s{i}", p, "shut_stores", payload={"subject": r}) for i, (p, r) in enumerate(kept)))
    shutters = {p for p, _r in kept}
    for _ in range(4):
        _season(w, d)
        hungry = [p for p in w.persons.values() if p.is_cohort and q.short_here(w, p)]
        if hungry:
            break
    crowd = next(p for p in hungry if q.hunger_cause(w, q.settlement_at(w, person_q.containing_rung_of(p)), q.subsistence_draw(w)) == q.STORES_SHUT)
    home = person_q.containing_rung_of(crowd)
    who = q.governors_named(w, crowd)
    assert who and set(who) <= shutters
    assert all(q.petition_asks(w, home, x, crowd) == (q.STORES_SHUT, ("open_stores",)) for x in who)
    assert all(sum(person_q._harms(crowd, x)) <= -HARM_GRADES[SHUT] * person_q.OWN_WORTH["home"] for x in who)
    town = q.settlement_at(w, home)
    began = q._standing_hunger(w, town)      # hungry of something else before the stores were shut: it still names the shutting, and the lord who did it
    was = began.observed
    began.observed = tuple(replace(o, value=q.HARVEST_FAILED) if o.predicate == q.HUNGER_CAUSE else o for o in was)
    w.discard_caches()
    assert q._recorded_cause(w, town) == q.HARVEST_FAILED and q._standing_cause(w, town) == q.STORES_SHUT and set(q.governors_named(w, crowd)) == set(who)
    lord = _plead(w, d, crowd.id, "pet")
    assert lord in shutters
    grant = _answers(w, lord, "pet")["open_stores"]
    opened = grant.subject
    kinds = _run(w, d, Act("grant", lord, "open_stores", payload=dict(grant.operands)))
    assert OPENED in kinds and "plea.granted" in kinds and opened not in q.stores_shut(w) and opened in q._beyond_towns(w)[q.settlement_at(w, home)]
    fed = next(p for p in w.persons.values() if not p.is_cohort and p.id not in shutters and q.settlement_at(w, q.lives_in(p) or "") is None)      # somebody of no town at all holds no such wrong
    assert sum(person_q._harms(fed, who[0])) == 0


def test_a_lord_has_reason_to_shut_a_store_only_when_bread_is_short():
    """Nobody short and no poor harvest: no reason. Then a neighbour's hunger heard of: another house's hungry are one; a store that lasts its own people to the harvest and not all who draw on it is another."""
    w, d = _world()
    lord, store = next((p, r) for p, r in _kept(w) if w.rungs[r].kind == q.HUNGER_KIND and not q.poor_harvest(w, r, q.harvest_tick(w))
                       and any(q.holder_faction_of(w, t) != q.holder_faction_of(w, r) for t, lands in q._beyond_towns(w).items() if lands and r in lands))
    p = w.persons[lord]
    assert q.reasons_to_shut(w, p, store) == ()
    old = _word(w, lord, next(t for t, lands in sorted(q._beyond_towns(w).items()) if lands and store in lands and q.holder_faction_of(w, t) != q.holder_faction_of(w, store)))
    p.ledger.append(replace(old, when=w.tick - 2))
    w.discard_caches()
    assert q.reasons_to_shut(w, p, store) == (), "news two seasons old is still taken for hunger"
    other = next(t for t, lands in sorted(q._beyond_towns(w).items()) if lands and store in lands and q.holder_faction_of(w, t) != q.holder_faction_of(w, store))
    p.ledger.append(_word(w, lord, other))
    w.discard_caches()
    assert q.reasons_to_shut(w, p, store) == (q.SHUT_FOR_OWN,)
    for r in w.rungs.values():
        if r.stores:
            r.stores = {**r.stores, "grain": 0}
    w.rungs[store].stores["grain"] = 5 * q.demanded(w, store)["grain"]
    w.discard_caches()
    assert q.reasons_to_shut(w, p, store) == (q.SHUT_FOR_HARVEST, q.SHUT_FOR_OWN)
    fed_by_it = [t for t in q.kept_from(w, store) if q.holder_faction_of(w, t) == q.holder_faction_of(w, store)]
    assert q.own_left_short(w, store) is bool(fed_by_it) is True, "towns of the same house live off this store alone"

    def offered():
        w.discard_caches()
        return (store, "store_to_shut") in {o for x in q.questions_for(w, p) for o in x.occasions}
    assert offered(), "the control: one reason is left"
    assert SHUT in _run(w, d, Act("s1", lord, "shut_stores", payload={"subject": store})) and not offered()
    assert OPENED in _run(w, d, Act("s2", lord, "open_stores", payload={"subject": store})) and not offered(), "one opened this season is shut again in it"


def test_a_lord_who_sends_grain_to_a_hungry_town_sends_what_it_lacks():
    """Cut off from every store but what is carried to it, a town's whole want is offered from a treasury that has it, and the whole of a treasury that has less."""
    w, _d = _world()
    lord, seat, treasury = next((p.id, t.object, t.seat_rung) for p in sorted(w.persons.values(), key=lambda p: p.id) for t in p.tenures
                                if t.kind == "hold" and t.live and t.object in w.offices and t.seat_rung in w.rungs and w.rungs[t.seat_rung].kind == "duchy" and q.NEEDY_REMIT_ACTS & set(t.granted_acts))
    town = next(t for t, r in sorted(w.rungs.items()) if r.kind == q.HUNGER_KIND and q.demanded(w, t).get("grain"))
    meal = {t: dict(q.demanded(w, t)) for t, r in w.rungs.items() if r.kind == q.HUNGER_KIND and t != town}
    for t, r in w.rungs.items():
        r.stores = meal.get(t, {})          # every other town has its own next meal and no more
    w.persons[lord].ledger.append(_word(w, lord, town))
    w.discard_caches()
    lacks = q.demanded(w, town)["grain"]
    assert q.relief(w, w.persons[lord]) == (), "nothing to send"
    for held in (lacks // 2, 3):
        w.rungs[treasury].stores = {"grain": held}
        w.discard_caches()
        got = dict(((t, s), n) for t, s, n in q.relief(w, w.persons[lord]))
        want = lacks - q.delivered(w, town).get("grain", 0)
        assert got.get((town, seat), 0) == min(max(want, 0), held) > 1


def _word(w, holder, town):
    from ..state.carriers import Claim
    return Claim("c_short", holder, town, "shortfall:grain", 9, w.tick, "told", 1.0, "own", 1)


def test_the_card_that_tells_of_hunger_is_the_one_a_lord_reads():
    kind = next(k for k in trouble_q.TROUBLE_KINDS if k == "hunger")
    assert q.HUNGER_CARD == f"{trouble_q.STRIFE_STEM}:{kind}:"
