"""WHAT A PERSON WILL NOT DO (`ED-IN-0606` D): `Person.lines`, held nine times in ten on their own draw (`choose.strike_scruples`), told when crossed
(`scruple.overridden`), and never taken off a player's sheet. Lane: the season loop."""

from __future__ import annotations

import pytest

from ..boot.chooser import chooser
from ..boot.realm import _authored_lines, build_realm
from ..data import verbs as data_verbs
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import GRAVE_ACTS
from ..decision import choose as _choose
from ..decision.sheet import development_space, offer, take_ranked
from ..gaps import Forbidden, Unspecified
from ..harness import probes as P
from ..harness.play_surface import deliberation_lines
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..state.carriers import Act, Candidate, Claim, Person, Question, Record, Tenure, View, interior_of, subject_of
from ..queries.person_q import KIN_OF
from ..state.ids import draw_factory


def test_yrsa_vossen_mostly_will_not_fight_and_someone_else_will():
    """Over 400 worlds' draws she takes up a march, or setting a fire, about one time in ten and never none; a person with no line always may. No draw refuses. A fight is a grave act done to somebody: that one is not drawn for, but asks for
    more at stake (ED-IN-0656, `test_stake.py`)."""
    yrsa = build_realm(0).persons["p_npc_003"]
    yrsa.lines = (*yrsa.lines, "sabotage", "lie")
    other = Person("p_other", "one with no line")
    ways = [Candidate("sabotage", "b_x", {"to": "a"}), Candidate("sabotage", "b_x", {"to": "b"})]      # two ways of one act get one answer
    for cands in (ways, [Candidate("march", "set_s_001")], [Candidate("lie", "set_s_001", {"to": "a"})]):      # a lie that blames nobody is weighed by no stake, so it is drawn for
        crossed = 0
        for seed in range(400):
            draw = draw_factory(seed, lambda: 0)
            kept, marked = _choose.strike_scruples(yrsa, cands, DEFAULT_FIXTURES, draw, lambda c: 1.0)
            assert len(marked) == len(cands) and kept in ([], cands), seed
            crossed += bool(kept)
            assert _choose.strike_scruples(other, cands, DEFAULT_FIXTURES, draw, lambda c: 1.0) == (cands, [])
        assert 20 <= crossed <= 60, crossed
    with pytest.raises(Unspecified):
        _choose.strike_scruples(yrsa, ways, DEFAULT_FIXTURES, None, lambda c: 1.0)


def test_a_line_that_is_no_act_or_could_not_be_told_refuses_at_load():
    assert _authored_lines({"case": "x"}) == () and _authored_lines({"case": "x", "lines": ["forge", "lie"]}) == ("forge", "lie")
    for bad in (["no_such_act"], ["forge", "forge"], ["tell"], "forge", [3]):      # `tell` emits no `scruple.overridden`
        with pytest.raises(Forbidden, match="has lines"):
            _authored_lines({"case": "x", "lines": bad})


def test_a_player_may_cross_their_own_characters_line():
    """The seated person's sheet holds every act, whatever the draw, with the line marked; picking it carries the crossing to the fold; and the offer taken whole is what the person
    would do of themselves."""
    w = P.tiny_world()
    p = w.persons["p_mid"]
    p.pursuits = {"honour": 1.0}
    w.records["rec_writ"] = Record("rec_writ", "S", "text")
    w.add_tenure(Tenure("t_writ", p.id, "rec_writ", "hold", since=0))
    v = View(p.id, [], w.fixtures.get("view_k"), Question("q:line", "need", ("rec_writ",)))
    mint = lambda a, b, c: f"{a}:{b}:{c}"
    seen, held = [], 0

    def sheet_of(seed, pick):
        me = interior_of(p, w.tick, 0)
        return development_space(w.fixtures, mint, lambda sheet: (seen.append(sheet), pick(sheet))[1], draw=draw_factory(seed, lambda: 0))(me, v, None, lambda: 5)

    sheet_of(0, lambda sheet: [])
    every = {(c.verb, c.subject) for c in seen[-1].candidates}
    verb, subject = min(every)
    p.lines = (verb,)
    for seed in range(12):
        cross = lambda sheet: [next(i for i, c in enumerate(sheet.candidates) if (c.verb, c.subject) == (verb, subject))]
        scenes = sheet_of(seed, cross)
        sheet = seen[-1]
        assert {(c.verb, c.subject) for c in sheet.candidates} == every, seed
        assert all(any(t) for c, t in zip(sheet.candidates, sheet.terms) if c.verb == verb), seed
        assert {r.candidate.verb for r in offer(interior_of(p, w.tick, 0), sheet).rows if r.line} == {verb}
        assert [(a.verb, subject_of(a)) for sc in scenes for a in sc.acts] == [(verb, subject)] and (verb, subject, 1.0) in scenes[0].forgone, seed
        assert all((x.count("This is a line of theirs.") == 1) == x.split("] ")[1].startswith(verb) for x in deliberation_lines(w, sheet) if x.startswith("   ["))
        alone = _choose.make_chooser(w.fixtures, mint, draw=draw_factory(seed, lambda: 0))(interior_of(p, w.tick, 0), v, None, lambda: 5)
        assert [a.id for sc in sheet_of(seed, take_ranked) for a in sc.acts] == [a.id for sc in alone for a in sc.acts], seed
        held += verb not in {a.verb for sc in alone for a in sc.acts}
    assert held >= 8, held


def test_a_player_may_cross_the_only_act_there_is():
    """Where a line struck everything, the offer is one marked act: left alone nothing is done, and picked it is done and carries the crossing."""
    w = P.tiny_world()
    p = w.persons["p_mid"]
    w.records["rec_writ"] = Record("rec_writ", "S", "text")
    w.add_tenure(Tenure("t_writ", p.id, "rec_writ", "hold", since=0))
    v = View(p.id, [], w.fixtures.get("view_k"), Question("q:line", "need", ("rec_writ",)))
    p.lines = ("release",)

    def took(seed, pick):
        seen = []
        scenes = development_space(w.fixtures, lambda a, b, c: f"{a}:{b}:{c}", lambda sheet: (seen.append(sheet), pick(sheet))[1], verbs=frozenset(p.lines),
                                   draw=draw_factory(seed, lambda: 0))(interior_of(p, w.tick, 0), v, None, lambda: 5)
        return seen[0], [(a.verb, sc.forgone) for sc in scenes for a in sc.acts]
    seed = next(s for s in range(40) if (sheet := took(s, take_ranked)[0]).held == len(sheet.candidates) == 1)
    assert took(seed, take_ranked)[1] == []
    assert took(seed, lambda sheet: [0])[1] == [("release", (("release", "rec_writ", 1.0),))]


def test_one_who_will_not_plot_is_drawn_into_anothers_only_when_enough_is_at_stake():
    """Asked by one they like into a plot for the crown they want: for her principle's sake the Duchess says no, however the draw falls; without it she says yes; and with it, where the King has killed one of her own
    as well, she may say yes too (ED-IN-0656: a principle is weighed in the sum, and is no longer a draw)."""
    w = build_realm(0)
    duchess, asker, target = w.persons["p_npc_050"], "p_npc_080", "p_npc_020"
    duchess.stance = [r for r in duchess.stance if r[0] not in (asker, target)] + [(asker, 1, 5), (target, -1, 5)]
    act = Act("a_ask", asker, "conspire", payload={"subject": target, "to": duchess.id})
    said = lambda s: _choose.answer_request(duchess, View(duchess.id, [], 1, None), act, w.fixtures, draw_factory(s, lambda: 0))
    assert "conspire" in duchess.lines and {said(s) for s in range(40)} == {_choose.NO}
    lines, duchess.lines = duchess.lines, ()
    assert {said(s) for s in range(20)} == {_choose.YES}
    duchess.lines = lines
    for n, kind in enumerate(("person.died", "person.captured")):
        duchess.ledger.append(Claim(f"c_wrong_{n}", duchess.id, target, kind, True, 0, "firsthand", 100, "own", doer=target, touched=f"{KIN_OF}{duchess.id}"))
    assert _choose.YES in {said(s) for s in range(40)}, "no wrong however great can break it"


@pytest.mark.stretches(2)
def test_a_season_keeps_what_a_line_cost_and_tells_what_crossed_it(monkeypatch):
    """Everyone in a seed-0 season is given every act a line may name. What a Scene forgoes is the struck candidates that out-scored its first act and the crossings it carries; the
    oracle is the score the chooser computed and the draw asked again. What was crossed and came off is told."""
    w = build_realm(0)
    lines = tuple(v for v, r in data_verbs.VERB_TABLE.items() if "scruple.overridden" in r.emits)
    for p in w.persons.values():
        p.lines = lines
    ask = draw_factory(w.world_seed, lambda: w.tick)
    stands = lambda p, v, s: ask(p.id, f"scruple:{v}:{s or '-'}").random() >= w.fixtures.get("line_holds")
    scored: list = []                     # (candidate, score), held here so no id is reused, cleared at each release
    inner_terms, inner_release = _choose.score_terms, _choose.release
    seen = {"scenes": 0, "cost": 0, "crossed": 0}

    def spy_terms(p, c, fx, memo, odds=None, q=None):
        t = inner_terms(p, c, fx, memo, odds, q)
        scored.append((c, _choose.score_total(t)))
        return t

    def spy_release(p, ranked, n_scenes, fx, mint, q):
        leads, asked = [], ranked.forgone_of
        ranked.forgone_of = lambda lead, chunk: (leads.append(lead), asked(lead, chunk))[1]
        scenes = inner_release(p, ranked, n_scenes, fx, mint, q)
        score = {id(c): x for c, x in scored}
        assert len(leads) == len(scenes)
        for sc, lead in zip(scenes, leads):
            did = {(a.verb, subject_of(a) or "") for a in sc.acts if data_verbs.leans_as(a.verb, a.payload) in lines}      # a no to one who could not have ordered it is no defiance
            assert all(v in GRAVE_ACTS or stands(p, v, s) for v, s in did), (p.id, did)      # a grave act is weighed against the principle and not drawn for (ED-IN-0656)
            if id(lead) in score:           # not the road to a promised court, which is packed before anything is weighed
                forgone = {(v, s) for v, s, _ in sc.forgone}
                assert did <= forgone and all(score[id(lead)] < max(x for c, x in scored if (c.verb, c.subject or "") == (v, s)) and not stands(p, v, s)
                                              for v, s in forgone - did), (p.id, sc.forgone)
                seen["scenes"], seen["cost"], seen["crossed"] = seen["scenes"] + 1, seen["cost"] + len(forgone - did), seen["crossed"] + len(did)
        scored.clear()
        return scenes

    monkeypatch.setattr(_choose, "score_terms", spy_terms)
    monkeypatch.setattr(_choose, "release", spy_release)
    driver, choose = SeasonDriver(w), chooser(w, verbs=resolvable_verbs())
    for _ in range(3):      # until somebody has crossed one: with every such act a principle of everybody's, some seasons none is
        driver.season(choose, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        if any(e.kind == "scruple.overridden" for e in w.log):
            break
    assert seen["scenes"] >= 10 and seen["cost"] >= 1 and seen["crossed"] >= 1, seen
    assert any(e.kind == "scruple.overridden" for e in w.log)


def test_giving_way_to_a_scruple_is_an_event_the_fold_emits():
    """B10.24: where the Scene's `forgone` names the act's own candidate and the act resolves, the fold
    emits `scruple.overridden` beside the act's own kinds, caused by the act and graded by no band. An entry for another
    candidate, or at margin 0.0, or no entry, emits nothing."""
    from ..data.matrix import WriteClass
    from ..loop.driver import mint_token
    from ..state.carriers import Act, Scene
    from .test_in09_dispensation_answer import HOLDER, WRIT, _read_terms, _with_writ

    verb = "evade / defy"
    assert "scruple.overridden" in data_verbs.VERB_TABLE[verb].emits

    def fold(forgone, key):
        w, d = _with_writ()
        _read_terms(w, HOLDER)
        a = Act(id=key, actor=HOLDER, verb=verb, payload={"subject": WRIT})
        a.scene = f"sc_{key}"
        w.acts.add_scene(Scene(a.scene, HOLDER, [a], forgone=forgone))
        return a, d._fold(w, mint_token(w, WriteClass.ACTS), a)

    a, out = fold(((verb, WRIT, 0.4),), "gives_way")
    assert [e.kind for e in out] == ["compliance.withheld", "scruple.overridden"]
    assert out[1].degree is None and a.id in out[1].causes
    for forgone, key in (((), "no_entry"), (((verb, WRIT, 0.0),), "zero_margin"),
                         ((("construe", WRIT, 0.4),), "other_verb"), (((verb, "p_mid", 0.4),), "other_subject")):
        assert [e.kind for e in fold(forgone, key)[1]] == ["compliance.withheld"], key
