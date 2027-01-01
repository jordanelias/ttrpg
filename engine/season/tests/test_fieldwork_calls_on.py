"""WHOEVER GOES TO SPEAK TO SOMEBODY IN THEIR TOWN FINDS THEM (`proposals/2027-01-01-fieldwork-visit/`, sections 3 and 5; ED-IN-0630: walking inside a town is free).

On `tiny_world`: `p_low`, `p_mid` and `p_other` stand in the hearth `Hh`, which is in the town `S`; `p_high` stands in the town at large; `p_king` in `R`, in no town."""
from __future__ import annotations

import pytest

from ..data.matrix import Step, WriteClass
from ..data.rosters import PURSUITS
from ..data.verbs import VERB_TABLE
from ..decision.budget import Allowance
from ..decision.choose import Candidate, Ranked, pack_scenes
from ..harness import probes as P
from ..loop.deliberate import _settle_approaches
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..queries.person_q import said_of
from ..state.carriers import Act, Asked, Claim, Person, Proposition, Tenure
from ..seam import Resolution

pytestmark = pytest.mark.notice_off


def _world():
    w = P.tiny_world()
    w.persons["p_low"].ledger.append(Claim("c_held", "p_low", "Hh", "stores:grain", 8, 0, "firsthand", 37, "own"))
    return w, SeasonDriver(w)


def _tell(w, to):
    return Act(id=f"a_{to}", actor="p_low", verb="tell",
               payload={"subject": "Hh", "to": to, "said": said_of(w.persons["p_low"].ledger, "Hh", w.fixtures)})


def _told(w, pid):
    return [c for c in w.persons[pid].ledger if c.chain == ("p_low",) and c.predicate == "stores:grain"]


def test_a_caller_finds_whoever_is_elsewhere_in_the_town_and_is_heard_there():
    """The hearer, and who else is where the hearer is, hear it; who was left behind does not; the caller stands where they stood. Nobody is found outside the town."""
    w, d = _world()
    w.step = Step.RESOLVE
    for t in w.tenures:                      # one more stands with the hearer, and two stay where the caller set out from
        if t.subject == "p_other" and t.kind == "contain":
            t.until = 0
    w.add_tenure(Tenure("t_by", "p_other", "S", "contain", since=0))
    a = _tell(w, "p_high")
    ok, kinds, _ = d._admits(w, a, VERB_TABLE["tell"])
    assert ok, f"turned away with {kinds}"
    w.acts.append(a)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), a, Resolution("Success", {}))
    w.log.extend(out)
    d.act_of.update({e.id: a for e in out})
    assert [world_q.event_place(w, e) for e in out] == ["S"]
    w.add_tenure(Tenure("t_since", "p_low", "off_duke", "detain", since=0))      # taken before the stretch is witnessed: where it was said does not move
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert (len(_told(w, "p_high")), len(_told(w, "p_other")), len(_told(w, "p_mid"))) == (1, 1, 0)
    assert world_q.place_of(w, "p_low") == "Hh"


@pytest.mark.parametrize("why", ["another town", "kept in custody"])
def test_a_caller_who_cannot_get_there_is_turned_away(why):
    w, d = _world()
    to = "p_king"
    if why == "kept in custody":
        to = "p_high"
        w.add_tenure(Tenure("t_held", "p_low", "off_duke", "detain", since=0))
    w.step = Step.RESOLVE
    out = d.resolve(mint_token(w, WriteClass.ACTS), [_tell(w, to)], contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out] == ["tell.refused"]


def test_force_needs_them_in_the_same_spot():
    """Only a word is carried across a town: who means to fight must stand where the other does."""
    w, _ = _world()
    assert world_q.calls_on(w, "tell", "p_low", "p_high") == "S"
    assert world_q.calls_on(w, "fight", "p_low", "p_high") is None


# ---- THE VISIT (ED-FI-0059): one day, the whole town, one of the five.
PEOPLE = ("p_mid", "p_other", "p_high", "p_a", "p_b")


def _town():
    """`p_low` among five others of the town `S`, in its hearth or at large, and with a word for each."""
    w, d = _world()
    for pid in ("p_a", "p_b"):
        w.persons[pid] = Person(pid, pid)
        w.add_tenure(Tenure(f"t_{pid}", pid, "S", "contain", since=0))
    w.offices.clear()                # nobody stands above anybody
    return w, d


def _packed(w, n, met=5, verb="tell"):
    p = w.persons["p_low"]
    words = [Candidate(verb, who, {}) if verb == "tie" else Candidate(verb, "Hh", {"to": who}) for who in PEOPLE[:n]]
    allow = Allowance(met, wrote=5, day=1, last=18, end=90, talks=5, reach=world_q.reach_query(w, p, {}))
    return pack_scenes(p, words, allow, w.fixtures, lambda pid, v, k: f"{v}:{k}")


def test_words_with_three_or_more_of_a_town_are_one_days_visit_and_cost_one_scene():
    w, _ = _town()
    (visit,) = _packed(w, 5)
    assert (visit.visit, visit.days, visit.met, visit.talk, {a.payload["to"] for a in visit.acts}) == (True, 1, 1, 0, set(PEOPLE))
    assert not any(sc.visit or sc.met for sc in _packed(w, 2)), "two people are not a visit"
    assert not any(sc.visit for sc in _packed(w, 5, met=0)), "with no scene left there is no visit"


def test_a_visit_presses_once_and_a_second_press_is_a_meeting_of_its_own():
    """ED-FI-0060. Nothing chosen is dropped for being on a visit."""
    w, _ = _town()
    visit, own = _packed(w, 3, verb="argue")[0], _packed(w, 3, verb="argue")[1:]
    assert VERB_TABLE["argue"].presses and visit.visit and len(visit.acts) == 1
    assert [(sc.visit, len(sc.acts)) for sc in own] == [(False, 1), (False, 1)]


def test_a_visit_holds_only_what_the_visitor_leans_to():
    w, _ = _town()
    p = w.persons["p_low"]
    words = Ranked([Candidate("tell", "Hh", {"to": who}) for who in PEOPLE])
    words.leans = lambda c: c.operands["to"] != "p_b"
    allow = Allowance(5, wrote=5, day=1, last=18, end=90, talks=5, reach=world_q.reach_query(w, p, {}))
    (visit,) = pack_scenes(p, words, allow, w.fixtures, lambda pid, v, k: f"{v}:{k}")
    assert visit.visit and {a.payload["to"] for a in visit.acts} == set(PEOPLE) - {"p_b"}


def test_one_who_will_not_see_a_visitor_does_not_end_the_visit():
    w, d = _town()
    d.day = 1
    (visit,) = _packed(w, 3, verb="tie")
    for a in visit.acts:
        a.scene, a.day, a.form = visit.id, 1, "met"
    visit.noes = {"p_mid": Asked("p_mid", "no", at="S")}
    d.w.frozen = False
    out = d.resolve(mint_token(w, WriteClass.ACTS), visit.acts, scenes={visit.id: visit})
    refused = {d.act_of[e.id].payload["subject"] for e in out if e.kind == "approach.refused"}
    assert refused == {"p_mid"}
    assert {d.act_of[e.id].payload["subject"] for e in out if e.kind != "approach.refused"} == {"p_other", "p_high"}


# ---- THE ANSWER (ED-IN-0615): given there and then, and chosen.
def _asked(asker="p_high", on="Hh", reply=None, stance=0):
    """`asker`, elsewhere in the town, asks `p_low` about `on`; the sitting's Events, witnessed."""
    w, d = _town()
    w.persons["p_low"].stance.extend([(asker, 1 if stance > 0 else -1, abs(stance))] if stance else ())
    w.persons["p_low"].ledger += [Claim(f"c_seat_{x}", "p_low", x, "tenure.opened", True, 0, "told_by", 90, "own") for x in ("off_king", asker)]      # LIES: the asker holds a higher office, so a store said to be less is worth saying
    d.day, d._reply = 1, reply
    a = Act("a_ask", asker, "interview", payload={"subject": "p_low", "on": on}, day=1, form="met")
    out = d.resolve(mint_token(w, WriteClass.ACTS), [a], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return w, d, out


def _says(verb):
    return lambda p, asked, options: next(o for o in options if getattr(o, "verb", o) == verb)


@pytest.mark.parametrize("verb, true", [("tell", True), ("lie", False)])
def test_one_who_is_asked_answers_in_the_same_sitting(verb, true):
    """What they say is their own act, done once chosen; the asker holds it with its teller; it is heard where the question was put."""
    w, d, out = _asked(reply=_says(verb))
    assert [e.kind for e in out] == ["interview.asked", "news.told"]
    said = d.act_of[out[1].id]
    assert (said.actor, said.verb, said.prompt) == ("p_low", verb, "a_ask")
    (told,) = _told(w, "p_high")
    assert (told.value == 8) is true
    assert {world_q.event_place(w, e) for e in out} == {"Hh"}
    assert _told(w, "p_mid") and not _told(w, "p_a"), "those in the room hear it and those elsewhere do not"


def test_one_who_will_not_say_or_does_not_know_says_so():
    assert [e.kind for e in _asked(reply=_says("refused"))[2]] == ["interview.asked", "interview.declined"]
    assert [e.kind for e in _asked(on="D")[2]] == ["interview.asked", "interview.unknown"]


def test_who_is_liked_is_told_the_truth_and_who_is_not_never_is():
    """Nobody rolls for it: what they feel about the asker decides, and a lie is no kindness."""
    told = {}
    for stance in (25, -25):
        w, d, out = _asked(stance=stance)
        told[stance] = (out[1].kind, d.act_of[out[1].id].verb)
    assert told[25] == ("news.told", "tell")
    assert told[-25] in (("news.told", "lie"), ("interview.declined", "interview"))
    assert VERB_TABLE["lie"].false_word and not VERB_TABLE["tell"].false_word


def test_talk_of_somebody_is_not_a_call_on_them():
    """`utter` names whom it is OF and is said to whoever is by: the speaker does not go to the one spoken of. Control: telling them something is a call on them."""
    w = P.tiny_world()
    assert world_q.calls_on(w, "tell", "p_low", "p_high") == "S"
    assert world_q.calls_on(w, "utter", "p_low", "p_high") is None


@pytest.mark.parametrize("say, kinds", [("refused", ["interview.asked", "interview.declined"]), ("tell", ["interview.asked", "news.told"])])
def test_a_played_person_answers_over_the_players_line(monkeypatch, say, kinds):
    """`serve` puts the question to whoever plays them, with what they could say, and what is picked is what is done. The season is one sitting: the asking alone."""
    from ..harness import play_surface as PS
    from .test_play_surface import _piped
    w, _ = _town()
    out = []

    def season(d, choose, question, contest_max_depth=None, host=None):
        d.day, d._reply, d.w.step = 1, choose.reply, Step.RESOLVE
        out.extend(d.resolve(mint_token(d.w, WriteClass.ACTS), [Act("a_ask", "p_high", "interview", payload={"subject": "p_low", "on": "Hh"}, day=1, form="met")], contest_max_depth=contest_max_depth))

    def reply(m):
        says = m["asked"]["says"]
        return {"say": next(n for n, o in enumerate(says) if say in (o, o["verb"] if isinstance(o, dict) else None))}
    monkeypatch.setattr(PS.SeasonDriver, "season", season)
    said = _piped(monkeypatch, w, "p_low", reply)
    assert [(m["asked"]["from"], m["asked"]["about"]) for m in said if "asked" in m] == [("p_high", "Hh")]
    assert [e.kind for e in out] == kinds


def test_one_who_asks_a_visitor_to_come_another_day_is_met_then():
    """Another day is not a no: it is written down with what was wanted of them, and the rest of the visit goes on."""
    w, d = _town()
    d.day = 1
    (visit,) = _packed(w, 3, verb="tie")
    for a in visit.acts:
        a.scene, a.day, a.form = visit.id, 1, "met"
    for a in visit.acts:
        w.acts.append(a)
    says = {"p_mid": "later", "p_other": "no"}
    deciders = {who: (w.persons[who], None) for who in PEOPLE}
    _settle_approaches(d, {visit.id: visit}, {visit.id: (1,)}, set(), deciders, {}, 18, lambda p, v, act: says.get(p.id, "yes"))
    assert {who: (x.said, x.when is not None, len(x.acts)) for who, x in visit.noes.items()} == {"p_mid": ("later", True, 1), "p_other": ("no", False, 0)}
    w.step = Step.RESOLVE
    out = d.resolve(mint_token(w, WriteClass.ACTS), visit.acts, scenes={visit.id: visit})
    assert sorted((e.kind, d.act_of[e.id].payload["subject"]) for e in out if e.kind.startswith("approach.")) == [("approach.deferred", "p_mid"), ("approach.refused", "p_other")]
    assert [b["asked"] for b in w.booked] == ["p_mid"]


@pytest.mark.parametrize("argued, news, back, answered", [(True, False, 2, 0), (True, True, 2, 1), (False, False, 2, 1), (True, False, 0, 0), (False, False, 0, 1)])
def test_a_matter_two_people_argued_out_rests_until_there_is_news_of_it(argued, news, back, answered):
    """The one argued with does not open it again on the one who argued, until they hear something new of it; nor where both had meant to in one stretch (`back` 0). CONTROL: where nobody argued, they do."""
    w, d = _world()
    w.propositions["pr"] = Proposition("pr", "OUGHT", "Hh", "it should stand", True, 0)
    one, other = sorted(PURSUITS)[:2]
    w.persons["p_low"].pursuits, w.persons["p_mid"].pursuits = {one: 0.9, other: 0.1}, {one: 0.1, other: 0.9}

    def choose(p, v, s, ask_budget):
        if p.id == "p_low" and d.lap == 0 and argued:
            return [P.Act_(w, p, "argue", payload={"subject": "pr", "to": "p_mid"})]
        if p.id == "p_mid" and d.lap == back:
            return [P.Act_(w, p, "argue", payload={"subject": "pr", "to": "p_low"})]
        if p.id == "p_other" and d.lap == 1 and news:
            return [P.Act_(w, p, "tell", payload={"subject": "pr", "to": "p_mid", "said": said_of([Claim("c_n", "p_other", "pr", "seen", True, 0, "firsthand", 90, "own")], "pr", w.fixtures)})]
        return []
    d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    had = {a.actor for e in w.log if e.kind in ("argument.won", "argument.held", "argument.lost") and (a := d.act_of[e.id])}
    assert ("p_low" in had, "p_mid" in had) == (argued, bool(answered))


@pytest.mark.parametrize("knower, called", [("p_mid", True), ("p_a", False)])
def test_a_lie_told_in_answer_is_called_out_by_whoever_is_in_the_room(monkeypatch, knower, called):
    """Each has seen the store for themselves: `p_mid` is where the question was put; `p_a` is where the asker stands before and after, and heard nothing."""
    from ..loop import resolve as R
    monkeypatch.setattr(R, "reads_as_lying", lambda w, who, act, lying: lying)
    w, d = _town()
    w.persons["p_low"].ledger += [Claim(f"c_seat_{x}", "p_low", x, "tenure.opened", True, 0, "told_by", 90, "own") for x in ("off_king", "p_high")]
    w.persons[knower].ledger.append(Claim("c_k", knower, "Hh", "stores:grain", 8, 0, "firsthand", 90, "own"))
    d.day, d._reply = 1, _says("lie")
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act("a_ask", "p_high", "interview", payload={"subject": "p_low", "on": "Hh"}, day=1, form="met")], contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out][:2] == ["interview.asked", "news.told"] and ("lie.called" in [e.kind for e in out]) is called
