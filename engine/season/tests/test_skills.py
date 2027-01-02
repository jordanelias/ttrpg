"""WHAT PEOPLE ARE GOOD AT (ED-FA-0158): a lesson needs a better teacher, a rank comes of the work, people know and misjudge one another's skill, and a judge who knows the law makes more of the proof.
Each is played on a world or a sitting built by hand, beside the arm that turns it off."""
from __future__ import annotations

from dataclasses import replace

from engine.substrate.descriptors import CAPABILITIES

from ..data.verbs import VERB_CAPABILITY, VERB_TABLE, VOCATIONS
from ..loop.effects_combat import _eff_train
from ..loop.resolve import _learns_by_doing
from ..loop.witness import _skill_shown
from ..queries import world_q
from ..queries.person_q import CAPABILITY_CLAIM, believed_capability
from ..data.rosters import MOVE_SKILLS
from ..state.carriers import Act
from ..state.gate import NO_CHANGE
from .test_sc_proceeding_host import _world
from .test_sc_proceeding_module import P, _bench


def _lesson(teacher, pupil, *, to="p_mid", **fx):
    w = _world(**fx)
    w.persons["p_low"].capability, w.persons["p_mid"].capability = {"law": teacher}, {"law": pupil}
    return _eff_train(w, Act("a1", "p_low", "train", payload={"subject": to, "kind": "law"})) is not NO_CHANGE


def test_a_lesson_needs_somebody_better_and_goes_no_further_than_lessons_go():
    assert _lesson(3, 1) and _lesson(3, 2)
    assert not _lesson(2, 2) and not _lesson(0, 1)          # no better than the pupil
    assert not _lesson(5, 3)                                # past what can be taught
    assert not _lesson(5, 1, to="p_low")                    # nobody teaches themselves
    assert _lesson(5, 3, lesson_ceiling=7)                  # the control: any rank can be taught


def _worked(monkeypatch, credits, rank, degree="Success", *, lately=False, verb="warrant", **fx):
    """The rank in law after one act in it at `degree`, with `credits` good results in the closed year."""
    from ..data.matrix import Step
    from ..loop import resolve as R
    from ..loop.driver import mint_token
    from ..state.gate import WriteClass
    w = _world(**fx)
    w.step = Step.RESOLVE
    p = w.persons["p_low"]
    p.capability = {"law": rank}
    monkeypatch.setattr(world_q, "practice_index", lambda _w: {("p_low", "law"): set(range(credits))})
    monkeypatch.setattr(R, "rose_lately", lambda _w, _p: lately)
    act = Act("a1", "p_low", verb, payload={})
    w.acts.append(act)
    _learns_by_doing(w, mint_token(w, WriteClass.ACTS), act, degree)
    return p.capability["law"], [e.kind for e in w.log]


def test_a_rank_comes_of_good_work_and_once_a_year(monkeypatch):
    assert _worked(monkeypatch, 7, 3) == (4, ["capability.raised"])       # seven and this one: two for each rank of the fourth
    assert _worked(monkeypatch, 6, 3) == (3, [])
    assert _worked(monkeypatch, 6, 0) == (0, []) and _worked(monkeypatch, 7, 0) == (1, ["capability.raised"])      # alone, a first rank is as slow
    assert _worked(monkeypatch, 3, 3, rise_by_use=1) == (4, ["capability.raised"])
    assert _worked(monkeypatch, 7, 3, "Partial") == (3, [])
    assert _worked(monkeypatch, 20, 3, lately=True) == (3, [])
    assert _worked(monkeypatch, 20, 7) == (7, [])
    assert _worked(monkeypatch, 20, 3, rise_by_use=0) == (3, [])           # the control
    assert _worked(monkeypatch, 7, 3, "Failure", verb="determine") == (4, ["capability.raised"])      # a verdict given is practice, whichever way the matter went
    assert not world_q.done_well("tell", "Overwhelming") and world_q.done_well("argue", "Success")          # a word in passing is no practice


def test_work_done_very_well_or_badly_shows_the_skill_it_draws_on():
    w = _world()
    act = Act("a1", "p_low", "issue", payload={})
    assert _skill_shown(w, act, "Overwhelming") == ("management", 1) and _skill_shown(w, act, "Failure") == ("management", -1)
    assert _skill_shown(w, act, "Success") is None and _skill_shown(w, Act("a2", "p_low", "move", payload={}), "Failure") is None
    assert _skill_shown(w, Act("a3", "p_low", "train", payload={"kind": "law"}), "Failure") == ("law", -1)
    assert _skill_shown(_world(skill_seen=None), act, "Failure") is None  # the control


def _seen(before, degree, verb="issue"):
    """What a witness in the room holds of the doer's skill after one act, WITNESS run over its Events."""
    from ..data.matrix import WriteClass
    from ..loop import witness as W
    from ..loop.driver import SeasonDriver, mint_token
    from ..state.carriers import Event
    w = _world()
    doer, onlooker = w.persons["p_low"], w.persons["p_mid"]
    if before is not None:
        onlooker.ledger.append(W.Claim("c_b", "p_mid", "p_low", CAPABILITY_CLAIM + "management", before, -1, "told_by", 80, "own", -1))
    d, act = SeasonDriver(w), Act("a1", doer.id, verb, payload={})
    w.acts.append(act)
    kinds = [k for k in VERB_TABLE[verb].emits_at("Success")][:1] * 2
    events = [Event(f"e{n}", k, [], [act.id], w.tick, degree=degree) for n, k in enumerate(kinds)]
    for e in events:
        w.log.append(e)
        d.act_of[e.id] = act
    d.witness(mint_token(w, WriteClass.INTERIOR), events)
    return [c.value for c in onlooker.ledger if c.predicate == CAPABILITY_CLAIM + "management" and c.id != "c_b"], [c for c in doer.ledger if c.predicate.startswith(CAPABILITY_CLAIM)]


def test_a_witness_moves_what_they_think_of_the_doer_by_one_and_once_an_act():
    assert _seen(3, "Overwhelming") == ([4], []) and _seen(3, "Failure") == ([2], [])         # two Events, one act, one claim; the doer learns nothing of themselves
    assert _seen(None, "Overwhelming") == ([4], []) and _seen(None, "Failure") == ([1], [])   # a stranger
    assert _seen(7, "Overwhelming") == ([], []) and _seen(3, "Success") == ([], [])
    assert _skill_shown(_world(), Act("a", "p_low", "determine", payload={}), "Failure") is None      # a matter that fails is no mark against its judge


def test_one_rise_a_year_is_read_off_the_log(monkeypatch):
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import mint_token
    w = _world()
    w.step, p = Step.RESOLVE, w.persons["p_low"]
    p.capability, ranks = {"law": 3}, []
    monkeypatch.setattr(world_q, "practice_index", lambda _w: {("p_low", "law"): set(range(20))})
    for n, tick in enumerate((0, 1, w.fixtures.get("practice_window"))):
        w.tick = tick
        act = Act(f"a{n}", "p_low", "warrant", payload={})
        w.acts.append(act)
        _learns_by_doing(w, mint_token(w, WriteClass.ACTS), act, "Success")
        ranks.append(p.capability["law"])
    assert ranks == [4, 4, 5]


def test_the_world_opens_with_people_knowing_and_misjudging_one_another():
    from ..boot.realm import build_realm
    w = build_realm(0)
    said = [(believed_capability(p, c.subject, c.predicate[len(CAPABILITY_CLAIM):]), w.persons[c.subject].capability[c.predicate[len(CAPABILITY_CLAIM):]], c)
            for p in w.persons.values() for c in p.ledger if c.predicate.startswith(CAPABILITY_CLAIM)]
    off = [b - true for b, true, _ in said]
    assert len(said) > 500 and {-1, 0, 1} == set(off) and .6 < off.count(0) / len(off) < .95
    king, torvi, strand = (w.persons[f"p_npc_{n}"] for n in ("020", "071", "009"))
    assert believed_capability(king, torvi.id, "law") == 5                # known across the realm
    assert believed_capability(torvi, king.id, "argue") is None           # of another house, and not known for it
    assert believed_capability(king, strand.id, "management") == 5
    assert not [c for _, _, c in said if CAPABILITIES[c.predicate[len(CAPABILITY_CLAIM):]].secret]      # nobody is known for a liar


def _carried(law, board):
    """The chance a judge of that rank in law finds for the one the papers favour, off the close itself."""
    inp = _bench()
    inp = replace(inp, room=tuple(replace(p, law=law) if p.decides else p for p in inp.room))
    return P.card_odds(replace(inp, exhibits=board))


def test_a_judge_who_knows_the_law_makes_more_of_the_proof_and_nothing_of_none(monkeypatch):
    import importlib
    M = importlib.import_module("modules.social_contest.proceeding")      # by name: `engine/` names no module by import
    monkeypatch.setattr(M, "standing_levels", lambda items, side: (2, 0))
    none, some, much = (_carried(n, ()) for n in (0.0, 3.0, 5.0))
    assert none < some < much and abs(some - _carried(None, ())) < 1e-9
    monkeypatch.setattr(M, "standing_levels", lambda items, side: (0, 0))
    assert _carried(0.0, ()) == _carried(5.0, ())


def test_every_skill_is_drawn_on_somewhere():
    spoken = {skill for does in MOVE_SKILLS.values() for skill in does.values()}
    assert set(CAPABILITIES) == {*VERB_CAPABILITY.values(), *spoken} == VOCATIONS and "rebut" in spoken          # and every one of them can be taught
    rolled = {row.capability for row in VERB_TABLE.values() if row.governing}
    assert {"management", "law", "deceit", "argue", "command"} <= rolled


def _season_kept(rank, attribute, seasons=8, seeds=10):
    """For each of `seeds` worlds: how much of the town's grain the seasons spoil, in the thousand a season, and how much of its house's share arrives, per cent, under a lord of that skill and those attributes."""
    from ..boot.realm import build_realm
    from ..loop import keeping as K
    from ..state.gate import lord_seat
    w, out = build_realm(0, 15), []
    seat = next(o for o in w.offices.values() if lord_seat(w, o) and world_q.hold_force(w, o.id) is not None)
    town = next(t for t, g in w.rungs.items() if g.kind == "settlement" and world_q.enclosing_territory(w, t) == seat.rung)
    lord = w.persons[world_q.hold_force(w, seat.id).subject]
    lord.capability, lord.attributes = {"management": rank}, {**lord.attributes, "attr.mind.acuity": attribute, "attr.mind.focus": attribute}
    for w.world_seed in range(seeds):
        rows = []
        for w.tick in range(seasons):
            kept = K.keeping(w)
            assert kept[seat.rung].keeper == lord.id
            rows.append((K.share(w, kept, town, "rot"), K.share(w, kept, town, "dues")))
        out.append(tuple(sum(c) / seasons for c in zip(*rows)))
    return out


def test_the_same_town_keeps_more_under_an_able_lord_than_a_poor_one():
    able, poor = _season_kept(5, 4), _season_kept(0, 2)
    assert all(a[0] < p[0] and a[1] >= p[1] for a, p in zip(able, poor, strict=True))
    assert sum(p[0] for p in poor) > 1.5 * sum(a[0] for a in able)
    ordinary = _season_kept(0, 4)
    assert sum(o[0] for o in ordinary) / len(ordinary) < 115            # an ordinary lord, about as the flat rate was


def test_a_season_badly_kept_costs_grain_and_is_known(monkeypatch):
    from ..boot.realm import build_realm
    from ..harness import populated
    from ..loop import keeping as K, matter as M

    def played(band):
        real = K.keeping
        monkeypatch.setattr(M, "keeping", lambda w: {land: k._replace(band=band) for land, k in real(w).items()})
        w = build_realm(0, 15)
        populated.run(1, 0, w=w)
        monkeypatch.undo()
        return w, sum((r.stores or {}).get("grain", 0) for r in w.rungs.values())
    (w, grain), (_w, more), (quiet, _g) = played("Failure"), played("Overwhelming"), played("Success")
    assert grain < more
    assert not [e for e in quiet.log if e.kind.startswith("town.kept")]
    told = [(p, c) for p in w.persons.values() for c in p.ledger if c.predicate == "kept_badly"]
    assert told and all(c.value in w.persons for _p, c in told)
    assert any(believed_capability(p, c.value, "management", w.tick, w.fixtures.claim_decay()) is not None for p, c in told if p.id != c.value and not p.is_cohort)


def test_what_a_poor_lord_lets_go_astray_of_the_dues_is_lost_and_not_the_towns():
    from types import SimpleNamespace

    from ..data.matrix import Step, WriteClass
    from ..loop import keeping as K, money as M
    from ..loop.driver import mint_token
    from ..boot.realm import build_realm
    from ..state.gate import lord_seat

    def takings(band):
        w = build_realm(0)
        w.fixtures = w.fixtures.sweep("coin_per_mille_eaten", 1000).sweep("keep_per_hundred", 0)
        w.step = Step.MATTER
        seat = next(o for o in w.offices.values() if lord_seat(w, o))
        town = next(t for t, g in w.rungs.items() if g.kind == "settlement" and world_q.enclosing_territory(w, t) == seat.rung)
        places = (town, M.house_rung(w, world_q.holder_faction_of(w, town)))
        before = [(w.rungs[r].stores or {}).get(M.COIN, 0) for r in places]
        rows = SimpleNamespace(draw=SimpleNamespace(rows=(SimpleNamespace(home=town, cells=(("grain", 1000, 1000, town, ((town, 1000),)),)),)))
        M.money(w, mint_token(w, WriteClass.MATTER), rows, {seat.rung: K.Kept(None, band)})
        return [(w.rungs[r].stores or {}).get(M.COIN, 0) - b for r, b in zip(places, before)]
    (town_well, house_well), (town_badly, house_badly) = takings("Success"), takings("Failure")
    assert town_badly == town_well > 0 and house_badly == house_well * 75 // 100


def test_whoever_is_argued_with_and_gives_no_ground_practises_answering(monkeypatch):
    """ED-FA-0158: the skill they stood against it with. Not where they were moved, nor by a word in passing, nor where nothing was contested; and a crowd learns nothing."""
    from ..data.matrix import Step
    from ..loop import resolve as R
    from ..loop.driver import mint_token
    from ..state.gate import WriteClass

    def after(degree, verb="argue", crowd=False, knows=3, **payload):
        w = _world()
        w.step = Step.RESOLVE
        p = w.persons["p_mid"]
        p.capability = {"rebut": knows} if knows else {}
        if crowd:
            monkeypatch.setattr(type(p), "is_cohort", property(lambda _self: True))
        monkeypatch.setattr(world_q, "practice_index", lambda _w: {(x, "rebut"): set(range(7)) for x in ("p_low", "p_mid")})
        monkeypatch.setattr(R, "rose_lately", lambda _w, _p: False)
        act = Act("a1", "p_low", verb, payload={"to": "p_mid", "subject": "m1", **payload})
        w.acts.append(act)
        _learns_by_doing(w, mint_token(w, WriteClass.ACTS), act, degree)
        out = p.capability.get("rebut", 0), "rebut" in (w.persons["p_low"].capability or {})
        monkeypatch.undo()
        return out
    assert after("Failure") == (4, False)
    assert after("Failure", knows=1) == (2, False) and after("Failure", knows=0) == (0, False), "not to be moved taught somebody to answer who had never answered"
    assert after("Partial") == after("Success") == after("Failure", "tell") == after("Failure", crowd=True) == after("Failure", quiet=True) == (3, False)


def test_whoever_is_won_over_outside_a_sitting_resists_as_they_would_in_one():
    from ..seam.wrappers.sigma import _opposition_of
    w = _world()
    w.persons["p_mid"].capability = {"argue": 1, "rebut": 5, "management": 4}
    assert _opposition_of(w, "p_mid", "retain") == _opposition_of(w, "p_mid", "argue") == 5.0
    assert _opposition_of(w, "p_mid", "issue") == _opposition_of(w, "p_low", "issue")          # a good steward is no harder to command
