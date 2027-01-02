"""v19 HOLY PLACES with PARISH: the church put to use and the old faith's shrines. Every test reads the built realm and drives the real fold.

What it observes: the shrines and the empty priest posts at the build; the head raising a LOCAL to one; a priest's sermon moving one crowd of a two-crowd town one step, never
past a shrine that stands open and never a town of one crowd; a town's crowd tended only by the Church's man; a shrine shut and pulled down by whoever holds the ground, with the
old faith's people there holding it against them.
"""

from __future__ import annotations

from types import SimpleNamespace

from ..boot.realm import build_realm
from ..data.geography import area_of
from ..data.matrix import WriteClass
from ..data.rosters import TITHE_PROP, TORN_PROP, church_creed, church_faction, old_faith
from ..data.verbs import VERB_TABLE
from ..decision.options import _admitted_through, opening_set
from ..decision.questions import assemble
from ..loop import money as M
from ..loop.resolve import _eligible
from ..loop.driver import SeasonDriver, mint_token
from ..state.world import Step
from ..queries import world_q as q
from ..queries.person_q import commanded_read
from ..state.carriers import Act, Claim

_HEAD = "off_confessor"


def _world():
    w = build_realm(0)
    d = SeasonDriver(w)
    return w, d


def _fold(w, d, *acts):
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return out


def _holder(w, office):
    return next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == office)


def _move(w, who, rung):
    for t in w.tenures:
        if t.kind == "contain" and t.live and t.subject == who:
            t.object = rung
    w.discard_caches()


def _towns(w, crowds):
    return [t for t in sorted(w.rungs) if w.rungs[t].kind == "settlement" and q.church_in(w, t) and len(q.townspeople(w, t)) >= crowds]


RAISED = "off_priest_terr_T11"      # Halvardshelm's priest, in the post when the game begins (ED-SE-0119)


def test_the_build_stands_shrines_where_the_old_faith_stands_and_leaves_the_priest_posts_empty():
    w = build_realm(0)
    shrines = [s for s in w.sites.values() if s.kind == "shrine"]
    assert len(shrines) >= 3
    old = old_faith()
    towns = [q.settlement_at(w, s.rung) for s in shrines]
    assert len(set(towns)) == len(towns), "one shrine a town, the Shore Shrine being Oastad's"
    assert any(s.rung != t for s, t in zip(shrines, towns))
    assert all(any(old in q.stands_for(p, "stands") for p in q.townspeople(w, t)) for t in towns)
    lands = {r for s in w.sites.values() if s.kind == "worship" for r in q.ancestry(w, s.rung) if w.rungs[r].kind == "territory"}
    posts = [o for o in w.offices if o.startswith("off_priest_")]
    seats = {w.offices[o].rung for o in posts}      # one an old map area with a church, seated on its chief town's land (v19 PROVINCES cut the land finer)
    assert seats <= lands and {area_of(r) for r in seats} == {area_of(r) for r in lands} and len(posts) == len(seats) >= 10
    assert {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in posts} == {RAISED: f"p_of_{RAISED}"}, "none appears unraised, and one was raised before the game (ED-SE-0119)"


def test_the_head_raises_only_a_local_to_a_priest_post():
    w, d = _world()
    head = _holder(w, _HEAD)
    posts = sorted(o for o in w.offices if o.startswith("off_priest_") and o != RAISED)
    assert RAISED not in q.vacancies(w, w.persons[head]) and set(q.vacancies(w, w.persons[head])) >= set(posts)
    homes = q.residence_of(w)
    post, local = next((p, x) for p in posts for x in sorted(w.persons) if not w.persons[x].is_cohort and x != head
                       and x in homes and q.area_rung(w, homes[x]) == q.area_rung(w, w.offices[p].rung))
    stranger = next(x for x in sorted(w.persons) if not w.persons[x].is_cohort and x in homes and q.area_rung(w, homes[x]) != q.area_rung(w, w.offices[post].rung))
    out = _fold(w, d, Act("c0", head, "confer", payload={"subject": post, "to": stranger}, via=_HEAD))
    assert [e.kind for e in out] == ["confer.bad_conferee"]
    _fold(w, d, Act("c1", head, "confer", payload={"subject": post, "to": local}, via=_HEAD))
    assert _holder(w, post) == local
    # and somebody raised for a post is of its place: they live nowhere of record, and are let in to that post and no other
    empty, other = [p for p in posts if p != post][:2]
    raised = f"p_of_{empty}"
    assert [e.kind for e in _fold(w, d, Act("c2", head, "confer", payload={"subject": empty, "to": raised}, via=_HEAD))].count("person.demanded") == 1
    d.census(mint_token(w, WriteClass.MATTER))
    assert raised in w.persons and not q.may_hold(w, raised, w.offices[other])
    _fold(w, d, Act("c3", head, "confer", payload={"subject": empty, "to": raised}, via=_HEAD))
    assert _holder(w, empty) == raised


def _sermons(w, d, priest, crowd, n, key):
    """`n` sermons at one crowd, each in a season of its own; the won ones."""
    won = 0
    for i in range(n):
        w.tick += 1
        out = _fold(w, d, Act(f"{key}{i}", priest, "argue", payload={"subject": church_faction(), "to": crowd}))
        won += any(e.kind == "argument.won" for e in out)
    return won


def test_a_sermon_moves_one_crowd_one_step_never_a_whole_town():
    w, d = _world()
    town = next(t for t in _towns(w, 2) if q.shrine_open(w, t))
    priest = _holder(w, "off_cardinal_fortitude")
    _move(w, priest, town)
    old, faith = old_faith(), church_creed()
    crowd = next(p for p in q.townspeople(w, town) if old in q.stands_for(p, "stands"))
    other = [p for p in q.townspeople(w, town) if p is not crowd]
    crowd.conviction = {**crowd.conviction, faith: 1, old: 4}
    others = [dict(p.conviction) for p in other]
    first = None
    for i in range(30):
        w.tick += 1
        before = dict(crowd.conviction)
        _fold(w, d, Act(f"s{i}", priest, "argue", payload={"subject": church_faction(), "to": crowd.id}))
        step = {a: crowd.conviction[a] - before.get(a, 0) for a in crowd.conviction if crowd.conviction[a] != before.get(a, 0)}
        assert step in ({}, {faith: 1}), step        # the shrine stands open: the old faith is not worn down
        first = first or step
    assert first == {faith: 1}
    second = other[0]                                # one crowd of a town a season: after this season's sermon moved one, none moves the other
    second.conviction = {**second.conviction, faith: 1}
    crowd.conviction = {**crowd.conviction, faith: 1}
    w.tick += 1
    for i in range(30):
        _fold(w, d, Act(f"u{i}", priest, "argue", payload={"subject": church_faction(), "to": crowd.id}))
        if crowd.conviction[faith] == 2:
            break
    for i in range(30):
        _fold(w, d, Act(f"v{i}", priest, "argue", payload={"subject": church_faction(), "to": second.id}))
    assert crowd.conviction[faith] == 2 and second.conviction[faith] == 1
    second.conviction = others[0]
    crowd.conviction = {**crowd.conviction, faith: 2}
    assert crowd.conviction[old] == 4
    assert [dict(p.conviction) for p in other] == others
    for s in w.sites.values():                       # the shrine pulled down, the next won sermons wear the old faith down, one point each
        if s.kind == "shrine" and s.rung == town:
            s.condition = 0
    for i in range(30):
        w.tick += 1
        before = dict(crowd.conviction)
        _fold(w, d, Act(f"t{i}", priest, "argue", payload={"subject": church_faction(), "to": crowd.id}))
        assert sum(abs(crowd.conviction[a] - before[a]) for a in before) in (0, 1)
    assert crowd.conviction[old] < 4


def test_two_sermons_won_the_same_day_move_one_crowd_of_a_town():
    w, d = _world()
    town = _towns(w, 2)[0]
    priest = _holder(w, "off_cardinal_fortitude")
    _move(w, priest, town)
    faith = church_creed()
    crowds = q.townspeople(w, town)[:2]
    for c in crowds:
        c.conviction = {**c.conviction, faith: 1}
    w.tick = 1
    out = _fold(w, d, *[Act(f"w{i}", priest, "argue", payload={"subject": church_faction(), "to": crowds[i % 2].id}) for i in range(40)])   # one RESOLVE: the log extends after all of them
    won = {c.subject for e in out if e.kind == "argument.won" for c in e.changes}
    assert won == {c.id for c in crowds}, "both crowds were won over that day"
    assert sorted(c.conviction[faith] for c in crowds) == [1, 2]


def test_the_churchs_head_and_the_cardinals_fill_a_priests_post_and_no_lord_does():
    w = build_realm(0)
    head, king = _holder(w, _HEAD), _holder(w, "off_king")
    posts = {o for o in w.offices if o.startswith("off_priest_")}
    from ..state.gate import may_admit, may_fill
    assert not posts & set(q.vacancies(w, w.persons[king])) and not any(may_fill(w, king, "off_king", w.offices[p]) for p in posts)
    cardinals = {o: _holder(w, o) for o in w.offices if o.startswith("off_cardinal_")}
    assert len(cardinals) == 4
    for seat, who in {_HEAD: head, **cardinals}.items():
        assert posts - {RAISED} <= set(q.vacancies(w, w.persons[who])) and all(may_fill(w, who, seat, w.offices[p]) for p in posts), who
    church = church_faction()
    assert not any(q.may_hold(w, who, w.offices[p]) for who in (head, *cardinals.values()) for p in posts), "one who names priests was made one"
    for seat, who in cardinals.items():      # and that is all it opens to a cardinal: no other post, and nobody taken into the Church
        assert [o for o in w.offices if may_fill(w, who, seat, w.offices[o])] == sorted(posts, key=list(w.offices).index), who
        assert not may_admit(w, who, church), who
        p = w.persons[who]
        assert seat in _admitted_through(p, VERB_TABLE["confer"], False)[1] and not any(_eligible(None, w, Act("x", who, v, payload={}, via=seat), VERB_TABLE[v]) for v in ("retain", "establish")), who
        assert not any(_admitted_through(p, VERB_TABLE[v], False)[0] for v in ("retain", "establish")), who
    assert may_admit(w, head, church)


def test_the_churchs_head_alone_dismisses_a_priest_whoever_named_them():
    w, d = _world()
    from ..state.gate import may_dismiss
    head, cardinal, post = _holder(w, _HEAD), _holder(w, "off_cardinal_justice"), next(o for o in sorted(w.offices) if o.startswith("off_priest_") and o != RAISED)
    for n in range(2):      # sent for, and then named
        _fold(w, d, Act(f"n{n}", cardinal, "confer", payload={"subject": post, "to": f"p_of_{post}"}, via="off_cardinal_justice"))
        d.census(mint_token(w, WriteClass.MATTER)) if n == 0 else None
    assert _holder(w, post) == f"p_of_{post}"
    assert [o for o in w.offices for t in w.seat_holds(cardinal) if may_dismiss(w, cardinal, t.object, w.offices[o])] == []
    priest, p = f"p_of_{post}", w.persons[head]
    assert priest not in commanded_read(p, _HEAD)
    p.ledger.append(Claim("c_named", head, post, "held_by", priest, 0, "told_by", 75, "own"))      # word that a cardinal named them
    assert priest in commanded_read(p, _HEAD) and priest not in commanded_read(w.persons[cardinal], "off_cardinal_justice"), "the head may order whom they may dismiss, once they hear who it is"
    assert may_dismiss(w, head, _HEAD, w.offices[post]) and not may_dismiss(w, _holder(w, "off_king"), "off_king", w.offices[post])
    other = next(x for x in sorted(w.persons) if x != w.persons[head].id and q.may_hold(w, x, w.offices[post]) and x != f"p_of_{post}" and not w.persons[x].is_cohort)
    assert "tenure.opened" not in [e.kind for e in _fold(w, d, Act("over", head, "confer", payload={"subject": post, "to": other}, via=_HEAD))], "a priest is dismissed and not merely replaced"
    for n in range(20):
        if any(e.kind == "tenure.revoked" for e in _fold(w, d, Act(f"r{n}", head, "revoke", payload={"subject": post}, via=_HEAD))):
            break
    assert not any(t.live and t.object == post and t.kind == "hold" for t in w.tenures)


def test_a_town_of_one_crowd_and_a_layman_move_no_faith():
    w, d = _world()
    priest = _holder(w, "off_cardinal_fortitude")
    town = next(t for t in _towns(w, 1) if len(q.townspeople(w, t)) == 1)
    _move(w, priest, town)
    crowd = q.townspeople(w, town)[0]
    crowd.conviction = {**crowd.conviction, church_creed(): 1}
    assert _sermons(w, d, priest, crowd.id, 30, "o") > 0
    assert crowd.conviction[church_creed()] == 1
    town2 = _towns(w, 2)[0]
    layman = next(x for x in sorted(w.persons) if not w.persons[x].is_cohort and not q.serves_church(w, x))
    _move(w, layman, town2)
    crowd2 = q.townspeople(w, town2)[0]
    crowd2.conviction = {**crowd2.conviction, church_creed(): 1}
    assert _sermons(w, d, layman, crowd2.id, 30, "l") > 0, "the layman won, so it is who he is that moved nothing"
    assert crowd2.conviction[church_creed()] == 1


def test_only_the_church_tends_a_towns_crowd():
    w, d = _world()
    town = _towns(w, 1)[0]
    priest = _holder(w, "off_cardinal_fortitude")
    _move(w, priest, town)
    crowd = q.townspeople(w, town)[0]
    layman = next(x for x in sorted(w.persons) if not w.persons[x].is_cohort and not q.serves_church(w, x))
    _move(w, layman, q.place_of(w, crowd.id))
    crowd.body = 100
    outs = [_fold(w, d, Act(f"n{i}", layman, "tend", payload={"subject": crowd.id})) for i in range(6)]
    assert crowd.body == 100 and not any(e.kind == "body.tended" for o in outs for e in o)
    layman_p = w.persons[layman]
    layman_p.ledger.append(Claim("c_hurt", layman, crowd.id, "body", 100, 0, "firsthand", 100, "own"))
    assert crowd.id not in q.wounded_with(w, layman_p), "a layman is not offered a tend that would always be refused"
    assert crowd.id in q.wounded_with(w, w.persons[priest])
    for i in range(12):
        _fold(w, d, Act(f"p{i}", priest, "tend", payload={"subject": crowd.id}))
    assert crowd.body > 100
    for site in w.sites.values():                    # a church in ruins is no church
        if site.kind == "worship":
            site.condition = 0
    assert q.flock(w, priest) == ()


def test_the_holder_of_the_ground_shuts_and_pulls_down_a_shrine_and_answers_for_it():
    w, d = _world()
    shrine = next(s for s in w.sites.values() if s.kind == "shrine" and w.rungs[s.rung].kind == "settlement")
    town = shrine.rung
    holder = next(x for x in sorted(w.persons) if q.holds_town_or_land(w, x, town))
    other = next(x for x in sorted(w.persons) if not w.persons[x].is_cohort and not q.holds_town_or_land(w, x, town))
    faithful = [p for p in q.townspeople(w, town) if old_faith() in q.stands_for(p, "stands")]
    assert faithful and not any(s[0] == holder for p in faithful for s in p.stance)
    out = _fold(w, d, Act("h0", other, "pull_down", payload={"subject": shrine.id}))
    assert shrine.id in w.sites and [e.kind for e in out] == ["shrine.refused"]
    out = _fold(w, d, Act("h1", holder, "shut", payload={"subject": shrine.id}))
    assert "shrine.shut" in [e.kind for e in out]
    assert not q.shrine_open(w, town) and w.sites[shrine.id].condition > 0
    assert all(any(s[0] == holder and s[1] < 0 for s in p.stance) for p in faithful)
    out = _fold(w, d, Act("h2", holder, "pull_down", payload={"subject": shrine.id}))
    assert shrine.id not in w.sites and "shrine.pulled_down" in [e.kind for e in out]


def _offered(w, who, verb, sid):
    """Is `verb` on `sid` offered to `who` on any question of theirs."""
    p = w.persons[who]
    return any(c.verb == verb and c.operands.get("subject") == sid or c.verb == verb and c.operands.get("site") == sid
               for h in q.questions_for(w, p) for c in opening_set(p, assemble(p, h, w.fixtures.get("ledger_cap")), h, w.fixtures))


def test_a_shrine_is_shut_or_pulled_down_only_by_a_holder_against_it_and_mended_by_any_holder():
    w = build_realm(0)
    d = SeasonDriver(w)
    shrine = next(s for s in w.sites.values() if s.kind == "shrine" and w.rungs[s.rung].kind == "settlement")
    holder = next(x for x in sorted(w.persons) if q.holds_town_or_land(w, x, shrine.rung))
    stands = w.persons[holder]
    held = lambda: {s for s, _open in q.shrines_held(w, stands)}
    stands.conviction = {**stands.conviction, old_faith(): 0}
    assert shrine.id in held()
    _move(w, holder, shrine.rung)
    w.tick = 1
    assert _offered(w, holder, "shut", shrine.id) and not _offered(w, holder, "restore", shrine.id)
    stands.conviction = {**stands.conviction, old_faith(): 5}
    assert not _offered(w, holder, "shut", shrine.id)
    shrine.condition = 99
    assert _offered(w, holder, "restore", shrine.id), "any holder may mend a shut shrine"
    for i in range(12):
        _fold(w, d, Act(f"m{i}", holder, "restore", payload={"site": shrine.id, "subject": shrine.id}))
    assert q.shrine_open(w, shrine.rung), "a shut shrine reopens"

def _offer(w, d, head, lord):
    """The head draws up a tithe for `lord` until the drafting takes; the paper's id."""
    for i in range(20):
        out = _heard(w, d, Act(f"o{i}", head, "covenant", payload={"subject": TITHE_PROP, "to": lord, "form": "tithe"}, via=_HEAD))
        if any(e.kind == "covenant.offered" for e in out):
            return next(r for r, rec in w.records.items() if rec.subject_matter.get("form") == "tithe")
    raise AssertionError("the tithe was never drafted")


def _heard(w, d, act):
    out = _fold(w, d, act)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def _until(w, d, key, actor, verb, payload, kind):
    for i in range(20):
        out = _heard(w, d, Act(f"{key}{i}", actor, verb, payload=payload))
        if any(e.kind == kind for e in out):
            return out
    raise AssertionError(f"{kind} never came of {verb}")


def _lords(w, head):
    lords = q.tithe_lords(w, head)
    assert lords and all(not q.serves_church(w, x) for x in lords)
    return lords


def _takings(w, town):
    """What MONEY pays the Church and leaves the town and its house, off one season in which `town`'s people eat 1000."""
    w.fixtures = w.fixtures.sweep("coin_per_mille_eaten", 1000).sweep("keep_per_hundred", 0)
    w.step = Step.MATTER
    places = (M.house_rung(w, church_faction()), town, M.house_rung(w, q.holder_faction_of(w, town)))
    before = [(w.rungs[r].stores or {}).get(M.COIN, 0) for r in places]
    rows = SimpleNamespace(draw=SimpleNamespace(rows=(SimpleNamespace(home=town, cells=(("grain", 1000, 1000, town, ((town, 1000),)),)),)))
    M.money(w, mint_token(w, WriteClass.MATTER), rows, {})
    return [(w.rungs[r].stores or {}).get(M.COIN, 0) - b for r, b in zip(places, before)]


def _paying_town(w, lord):
    return next(r for r, g in sorted(w.rungs.items()) if g.kind == "settlement" and q.holds_town_or_land(w, lord, r)
                and q.creed_shares(w, r).get(church_creed()) and q.holder_faction_of(w, r) != church_faction())


def test_a_refused_tithe_is_held_back_from_the_church_and_the_head_may_petition_a_seat_over_the_lord():
    w, d = _world()
    head = _holder(w, _HEAD)
    w.tick = 1
    lord = next(x for x in _lords(w, head) if q.seat_over(w, w.persons[head], x))
    heard = q.questions_for(w, w.persons[head])
    first = opening_set(w.persons[head], assemble(w.persons[head], heard[0], w.fixtures.get("ledger_cap")), heard[0], w.fixtures)
    assert {c.operands["to"] for c in first if c.operands.get("form") == "tithe"} == set(q.tithe_lords(w, head)), "a tithe is asked of the lords and nobody else"
    town = _paying_town(w, lord)
    asked = _takings(w, town)
    assert asked[0] > 0, "never asked: MONEY's tithe is taken"
    rid = _offer(w, d, head, lord)
    p = w.persons[head]
    assert q.tithe_refusers(w, p) == () and lord not in q.tithe_withheld(w)
    _until(w, d, "r", lord, "evade / defy", {"subject": rid}, "terms.declined")
    held = _takings(w, town)
    assert held[0] == 0 and held[2] == asked[2] and held[1] == asked[1] + asked[0], "the town keeps the Church's coin; its house's share is what it was"
    over = q.seat_over(w, p, lord)
    assert q.tithe_refusers(w, p) == ((lord, over),) and not q.serves_church(w, over)
    w.tick = 2
    cands = [c for h in q.questions_for(w, p) for c in opening_set(p, assemble(p, h, w.fixtures.get("ledger_cap")), h, w.fixtures)]
    assert {c.operands["to"] for c in cands if c.verb == "petition" and c.operands.get("subject") == lord} == {over}
    _until(w, d, "y", lord, "commit", {"subject": TITHE_PROP}, "commitment.made")
    assert lord not in q.tithe_withheld(w) and _takings(w, town)[0] == asked[0], "agreeing changes nothing"
    _until(w, d, "g", lord, "release", {"subject": TITHE_PROP}, "tenure.closed")
    assert lord in q.tithe_withheld(w), "giving up their word is a refusal"


def test_a_church_man_beside_torn_ground_has_that_to_speak_on_too():
    w, d = _world()
    priest = _holder(w, "off_cardinal_fortitude")
    towns = _towns(w, 1)
    beside, away = (next(t for t in towns if q.borders_torn_ground(w, q.enclosing_territory(w, t)) is torn) for torn in (True, False))
    for town, torn in ((beside, True), (away, False)):
        _move(w, priest, town)
        asked = {a for a, _whom, _spoken in q.pulpit(w, priest)}
        assert church_faction() in asked and (TORN_PROP in asked) is torn, town


def test_a_cardinal_is_made_of_a_churchman_and_changing_the_posts_row_changes_who(monkeypatch):
    """ED-FA-0178, ED-IN-0645: an empty cardinal's seat goes to somebody who already holds a lesser Church post, and not to a lord, a cardinal or a stranger sent for; with the row's `from:` gone, a lord may have it."""
    from ..data import rosters
    from ..loop.predicates import _req_confer
    w, _d = _world()
    seat, head = "off_cardinal_prudence", _holder(w, _HEAD)
    linder, lord, cardinal = _holder(w, "off_archbishops_rep"), _holder(w, "off_lord_terr_T14"), _holder(w, "off_cardinal_justice")
    next(t for t in w.tenures if t.kind == "hold" and t.live and t.object == seat).until = w.tick      # the seat falls empty
    w.discard_caches()
    asked = lambda to: _req_confer(w, Act("x", head, "confer", payload={"subject": seat, "to": to}, via=_HEAD))
    assert asked(linder).ok
    assert [asked(x).clause for x in (lord, cardinal)] == ["conferee", "conferee"]
    assert q.demanded_person(w, Act("y", head, "confer", payload={"subject": seat, "to": f"p_of_{seat}"}, via=_HEAD)) is None, "no stranger is sent for to be a cardinal"
    monkeypatch.setitem(rosters._POST_RULE, seat, {})
    assert q.may_hold(w, lord, w.offices[seat]) and q.demanded_person(w, Act("z", head, "confer", payload={"subject": seat, "to": f"p_of_{seat}"}, via=_HEAD)) == f"p_of_{seat}"
