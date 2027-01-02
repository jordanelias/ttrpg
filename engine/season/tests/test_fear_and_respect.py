"""ED-FA-0172 -- people like, fear and respect one another apart, and fear gets less, and later, than liking or respect.

Game state: the rulers and officers of the shipped realm, each judging from their own ledger what a deed they hear of shows, and answering an order."""
from __future__ import annotations

import copy

import pytest

from ..boot.realm import build_realm
from ..data.requires import ISSUER_SEAT_KEY
from ..data.matrix import WriteClass
from ..data.verbs import PURSUIT_PROJECTION
from ..decision import choose as CH
from ..decision.budget import Allowance
from ..data.days import OWN, Reach
from ..harness.play_surface import plan_key
from ..loop import predicates
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q, world_q
from ..state.carriers import GRUDGED, PUT_OFF, Act, Candidate, Claim, Question
from ._dispatch_realm import undrawn
from .test_in10_record_operands import _resolve

DUKE_SEAT = "off_duke_varfell"


@pytest.fixture(scope="module")
def realm():
    return build_realm(0)


def _sitter(w, seat):
    return next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat and t.subject in w.persons)


def _officer(w):
    """Somebody the Duke may dismiss."""
    duke = _sitter(w, DUKE_SEAT)
    return duke, next(p for i, p in sorted(w.persons.items()) if i != duke and not p.is_cohort and (DUKE_SEAT, "post") in world_q.seats_over_person(w, p) and person_q.thought_to_hold(p, DUKE_SEAT) == duke)


def _hears(p, *deeds):
    """`p`, having heard each `(kind, doer, whom it was done to)`."""
    q = copy.deepcopy(p)
    when = max((c.when for c in q.ledger), default=0)
    q.ledger = [*q.ledger, *(Claim(f"c_heard_{n}", q.id, doer, kind, True, when, "told_by", 90, "own", lap=n, chain=("p_teller",), touched=whom) for n, (kind, doer, whom) in enumerate(deeds))]
    return q


def test_what_one_fears_is_what_they_could_take_and_have_been_known_to(realm):
    w = realm
    duke, p = _officer(w)
    over = world_q.seats_over_person(w, p)
    fear = lambda q, fx=w.fixtures, o=over: person_q.fear(q, duke, fx, o)
    before = fear(p)
    assert before.of == "post" and before.worth > 0
    assert fear(_hears(p, ("tenure.revoked", duke, "p_other"))).worth > before.worth                       # he has dismissed somebody
    assert fear(_hears(p, ("revocation.resisted", duke, "p_other"))).worth < before.worth                  # and somebody has held out against him
    assert fear(_hears(p, ("site.built", duke, None))).worth == before.worth                                # what has nothing to do with it does not frighten
    bold = copy.deepcopy(p)
    bold.attributes = {**bold.attributes, "attr.spirit.will": 7}
    meek = copy.deepcopy(p)
    meek.attributes = {**meek.attributes, "attr.spirit.will": 1}
    assert fear(bold).worth < fear(meek).worth and fear(bold, w.fixtures.sweep("dread_gain", 0.0)).worth == fear(meek, w.fixtures.sweep("dread_gain", 0.0)).worth
    gone = _hears(p)
    gone.ledger.append(Claim("c_dead", p.id, duke, "exists:Person", False, max(c.when for c in gone.ledger) + 1, "told_by", 90, "own", lap=0, chain=("p_teller",)))
    assert person_q.believed_dead(gone, duke, w.fixtures) and fear(gone).worth == 0.0
    assert person_q.regard(gone, duke, w.fixtures) == person_q.regard(p, duke, w.fixtures)                 # CONTROL: to be thought dead moves fear alone


def test_one_deed_is_thought_the_better_of_by_some_and_the_worse_of_by_others(realm):
    w = realm
    duke, p = _officer(w)
    moved = {}
    leans = lambda name: PURSUIT_PROJECTION[name]["deontological_instrumental"]
    for name in (min(sorted(PURSUIT_PROJECTION), key=leans), max(sorted(PURSUIT_PROJECTION), key=leans)):      # the two who differ most on rule against results
        q = copy.deepcopy(p)
        q.pursuits = {name: 0.3}
        moved[name] = person_q.respect(_hears(q, ("riot.put_down", duke, "p_other")), duke).shown - person_q.respect(q, duke).shown, person_q.projected_axes(q)["deontological_instrumental"]
    lo, hi = sorted(moved.values(), key=lambda v: v[1])
    assert lo[1] < 0 < hi[1] and lo[0] < 0 < hi[0], moved
    worse = _hears(p, *(("record.forged", "p_forger", f"p_{n}") for n in range(3)))
    assert sum(person_q.respect(p, "p_forger")) == 0 > sum(person_q.respect(worse, "p_forger"))               # contempt for somebody of no place
    assert person_q.respect(_hears(p, ("requisition.taken", duke, p.id)), duke) == person_q.respect(p, duke)   # a harm to oneself is weighed in liking alone


def _answers(w, p, weighed):
    """What `p` does with one order, of the answers they have, at the scores the rule gives them: first when it comes, then when it can wait no longer."""
    order = "rec:order"
    q = copy.deepcopy(p)
    q.ledger = [*q.ledger, Claim("c_order", q.id, order, "order.given", True, max(c.when for c in q.ledger), "firsthand", 100, "own")]
    asked = Question("q:order", "need", (order,), order, occasions=((order, "writ"),))
    memo = CH.deliberation_memo(q, w.fixtures)
    memo["order", order] = {"deed": 0.0, "trouble": 0.0, "liking": 0.0, "owed": 0.0, "respect": 0.0, "fear": 0.0, "why": {"fear": "post", "duty": "oath", "respect": "deeds"}, **weighed}
    cands = [Candidate(v, order, {ISSUER_SEAT_KEY: DUKE_SEAT}) for v in sorted(CH.ANSWER_VERBS)]
    score = lambda c: CH.score_total(CH.score_terms(q, c, w.fixtures, memo, None, asked))
    name = lambda c: "refuses" if c.verb in person_q.REFUSING_ANSWERS else "puts it off" if c.operands.get(PUT_OFF) == GRUDGED else "does it"
    return tuple(name(max(among, key=score)) for among in ([*cands, *CH.may_put_off(q, cands, w.fixtures, memo, asked)], cands))


@pytest.mark.parametrize("weighed, first, last", [
    ({"liking": 3.0, "trouble": -1.0}, "does it", "does it"),
    ({"respect": 3.0, "trouble": -1.0}, "does it", "does it"),
    ({"fear": 3.0, "trouble": -1.0}, "puts it off", "does it"),
    ({"trouble": -1.0}, "refuses", "refuses"),
    ({"fear": 3.0, "trouble": -1.0, "liking": -3.0}, "puts it off", "refuses"),
    ({"fear": 1.0, "trouble": -1.0, "liking": -5.0}, "refuses", "refuses"),
])
def test_three_lords_alike_but_for_the_feeling_get_different_answers(realm, weighed, first, last):
    """The same order from a lord who is liked, respected, feared, or none of these; then from one both hated and feared."""
    assert _answers(realm, _officer(realm)[1], weighed) == (first, last)


def test_the_record_names_what_lay_behind_an_answer(realm):
    """A liking with nothing known behind it is named only where nothing else spoke: what was owed, feared or respected is said first; and a liking that rests on a deed says so."""
    w, order = realm, "rec:order"
    duke, p = _officer(w)
    q = _with(p, Claim("c_order", p.id, order, "order.given", True, max(c.when for c in p.ledger), "firsthand", 100, "own"))
    asked = Question("q:order", "need", (order,), order, occasions=((order, "writ"),))
    yes = Candidate(CH.OBEYING, order, {ISSUER_SEAT_KEY: DUKE_SEAT})

    def reasons(**weighed):
        memo = CH.deliberation_memo(q, w.fixtures)
        memo["order", order] = {"deed": 0.0, "trouble": 0.0, "liking": 0.0, "owed": 0.0, "respect": 0.0, "fear": 0.0, "why": {"fear": "post", "duty": "oath", "respect": "deeds"}, **weighed}
        return CH.spoken_for(q, yes, CH.score_terms(q, yes, w.fixtures, memo, None, asked), asked, w.fixtures, memo)
    assert reasons(liking=5.0) == ["stance:house", "occasion:writ"]                                           # what the Duke has done for their house
    q.stance = [(duke, 3, 3)]
    assert reasons(liking=5.0) == ["stance", "occasion:writ"]                                                 # an old liking, and nothing behind it
    assert reasons(liking=5.0, owed=3.0) == ["duty:oath", "occasion:writ"]
    assert reasons(liking=5.0, fear=1.0) == ["fear:post", "occasion:writ"]


def test_an_order_not_yet_answered_is_not_forgotten(realm):
    """In a full memory an order somebody has put off outlasts an idle word of the same day, until they answer it."""
    w = realm
    _duke, p = _officer(w)
    when = max(c.when for c in p.ledger)
    paper = Claim("c_paper", p.id, "rec:order", "content:dispensation", (("to", (p.id,)), ("order", "mend")), when, "told_by", 90, "own")
    word, idle = (Claim(f"c_{k}", p.id, x, k, True, when, "told_by", 90, "own", chain=("p_teller",)) for x, k in (("rec:order", "compliance.deferred"), ("p_elsewhere", "news.told")))
    rank = lambda *more: person_q.held_longer(_with(p, paper, word, idle, *more), frozenset(), when + 1)
    assert rank()(paper) == rank()(word) > rank()(idle)
    done = Claim("c_done", p.id, "rec:order", "compliance.given", True, when, "firsthand", 100, "own", doer=p.id)
    assert rank(done)(paper) == rank()(idle)


def _with(p, *claims):
    q = copy.deepcopy(p)
    q.ledger = [*q.ledger, *claims]
    return q


ORDER = "rec:order"


def _sent(p, when=0, **says):
    """The paper of an order to `p`, as they read it."""
    return Claim("c_paper", p.id, ORDER, "content:dispensation", {"to": [p.id], **says}, max(c.when for c in p.ledger) + when, "told_by", 90, "own")


def test_the_largest_thing_owed_counts_alone_and_a_liking_only_so_far(realm):
    """An officer of the Duke's, sent on an errand: what they owe is the largest of their reasons, place among them where it is above their own, and the best of friends counts for no more than five steps."""
    w = realm
    duke, p = _officer(w)
    over = world_q.seats_over_person(w, p)
    weigh = lambda q, o=over: CH.order_weighed(q, ORDER, DUKE_SEAT, w.fixtures, CH.deliberation_memo(q, w.fixtures), o)
    q = _with(p, _sent(p, order="mend"))
    place = person_q.respect(q, duke).place
    free = copy.deepcopy(q)
    free.tenures = [t for t in q.tenures if t.kind == "reside"]
    assert place > CH.OWED_FOR["land"] and weigh(free, ())["owed"] == 0.0 and weigh(free, ())["respect"] >= place - 1e-9             # nothing but the Duke's place is owed
    sworn = copy.deepcopy(free)
    sworn.tenures = [*free.tenures, next(t for i in sorted(w.persons) for t in w.persons[i].tenures if t.live and t.sworn and t.object == DUKE_SEAT)]
    held = weigh(sworn, over)
    assert held["owed"] == max(CH.THEIRS_WORTH["sworn_lord"], CH.OWED_FOR["post"]) and held["why"]["duty"] == "oath" and held["respect"] == pytest.approx(weigh(free, ())["respect"] - place)
    friend = copy.deepcopy(q)
    friend.stance = [(duke, 9, 9)]
    assert person_q.regard(friend, duke, w.fixtures) > weigh(friend)["liking"] == CH.FEELING_WORTH["liking_most"]
    assert weigh(q)["deed"] == 0.0 > weigh(q)["trouble"]


def test_what_an_order_does_weighs_as_gravely_as_the_deed(realm):
    """To arrest a friend is twice what one feels for them; to raise men from one's own town is a third of what it is worth; from somebody else's, nothing."""
    w = realm
    _duke, p = _officer(w)
    home = next(t.places[-1] if t.places else t.object for t in p.tenures if t.live and t.kind == "reside")
    friend = next(i for i in sorted(w.persons) if i not in (p.id, _duke, *person_q.officers_named(p, person_q.office_factions(p))) and person_q.regard(p, i, w.fixtures) == 0 and not w.persons[i].is_cohort)
    q = copy.deepcopy(p)
    q.stance = [*q.stance, (friend, 4, 4)]
    q.ledger.append(Claim("c_met", p.id, friend, "exists:Person", True, max(c.when for c in p.ledger), "firsthand", 90, "own"))
    against = lambda **says: CH.done_against(_with(q, _sent(q, **says)), ORDER, _duke, w.fixtures, {})
    assert against(warrant=True, touches=[friend]) == pytest.approx(2 * person_q.regard(q, friend, w.fixtures)) != 0
    assert against(order="muster", touches=[home]) == pytest.approx(0.33 * person_q.how_dear(q, home)) != 0
    assert against(order="muster", touches=["set_nowhere"]) == 0.0


def test_a_refusal_let_go_is_somebody_elses_known_refusal_of_an_order(realm):
    """An officer hears that another refused the Duke and nothing came of it: the Duke is feared less. CONTROLS: the one who refused was dismissed since; what was turned down was a grant; it was this season's."""
    w = realm
    duke, p = _officer(w)
    over = world_q.seats_over_person(w, p)
    when = max(c.when for c in p.ledger)

    def feared(ago=1, struck=False, **says):
        q = copy.deepcopy(p)
        paper = Claim("c_theirs", p.id, "rec:theirs", "content:dispensation", {"to": ["p_other"], "by": duke, **says}, when, "told_by", 90, "own")
        no = Claim("c_no", p.id, "rec:theirs", "compliance.withheld", True, when, "told_by", 90, "own", chain=("p_teller",))
        since = [Claim("c_struck", p.id, duke, "tenure.revoked", True, when + 1, "told_by", 90, "own", chain=("p_teller",), touched="p_other")] if struck else []
        q.ledger = [*q.ledger, paper, no, *since, Claim("c_now", p.id, "p_elsewhere", "news.told", True, when + ago, "told_by", 90, "own")]
        return person_q.fear(q, duke, w.fixtures, over).worth
    before = person_q.fear(p, duke, w.fixtures, over).worth
    assert feared(order="mend") < before
    assert feared() == feared(ago=0, order="mend") == before < feared(struck=True, order="mend")


def _ordered(monkeypatch, **payload):
    """The King has ordered the Duke, who has heard; `(world, driver, the Duke, the order)`."""
    w = build_realm(0)
    king, duke = _sitter(w, "off_king"), w.persons[_sitter(w, DUKE_SEAT)]
    d = SeasonDriver(w)
    monkeypatch.setattr(predicates, "order_stands", lambda *_a: True)
    _acts(w, d, Act(id="o1", actor=king, verb="dispatch", via="off_king", payload={"subject": duke.id, **payload}))
    if not person_q.order_read(duke.ledger, "rec:o1"):
        duke.ledger.append(Claim("c_o1", duke.id, "rec:o1", "content:dispensation", dict(w.records["rec:o1"].subject_matter), w.tick, "told_by", 90, "own"))
    assert "rec:o1" in world_q.writs_addressed(w, duke)
    return w, d, duke, w.records["rec:o1"]


def _acts(w, d, act):
    with undrawn(w):
        out = _resolve(w, d, act)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return [e.kind for e in out]


@pytest.mark.notice_off
@pytest.mark.parametrize("deed, same_season", [("drill", False), ("attend", True)])
def test_an_order_put_off_is_asked_again_the_next_season_and_never_in_its_last(monkeypatch, deed, same_season):
    """Put off out of fear, it is asked again when the next season opens, and a call to a sitting in the same season; the question says who may take what from them; and in the last season it can be answered there is no putting it off."""
    w, d, duke, rec = _ordered(monkeypatch, deed=deed, dest="set_s_026")
    asked = lambda: next(q for q in world_q.questions_for(w, duke) if rec.id in q.referents or rec.id in {i for i, _ in q.classes})
    assert ("off_king", "post") in asked().over or ("off_king", "freedom") in asked().over
    assert asked().closing == ()
    answer = [Candidate(CH.OBEYING, rec.id, {ISSUER_SEAT_KEY: "off_king"})]
    memo = {("order", rec.id): {"deed": 0.0, "trouble": -1.0, "liking": 0.0, "owed": 0.0, "respect": 0.0, "fear": 3.0, "why": {}}}
    assert len(CH.may_put_off(duke, answer, w.fixtures, memo, asked())) == 1
    now, due = w.tick, max(st[0] for st in rec.stages)
    w.tick = due - 1
    assert rec.id in asked().closing and CH.may_put_off(duke, answer, w.fixtures, memo, asked()) == []
    w.tick = now
    assert _acts(w, d, Act(id="u1", actor=duke.id, verb=CH.OBEYING, payload={"subject": rec.id, PUT_OFF: GRUDGED})) == [person_q.COMPLIANCE_DEFERRED]
    assert (rec.id in world_q.writs_addressed(w, duke)) is same_season
    w.tick = now + 1
    assert rec.id in world_q.writs_addressed(w, duke)


def test_sending_word_is_an_answer_of_its_own(realm):
    """Chosen, it goes as word and nothing else of that order is done; it is not the same pick as obeying; and from the road nothing is sent and nothing refused in its place."""
    w = realm
    _duke, p = _officer(w)
    off, yes, no = (Candidate(v, ORDER, {ISSUER_SEAT_KEY: DUKE_SEAT, **more}) for v, more in ((CH.OBEYING, {PUT_OFF: GRUDGED}), (CH.OBEYING, {}), (next(iter(person_q.REFUSING_ANSWERS)), {})))
    assert len({plan_key(c.verb, c.subject, c.operands) for c in (off, yes, no)}) == 3
    allow = lambda **kw: Allowance(5, wrote=5, day=1, last=18, end=90, reach=lambda *_a: Reach(OWN, 1, None, True), **kw)

    def does(**kw):
        ranked = CH.Ranked([off, yes, no])
        ranked.leans, ranked.decide, ranked.score = lambda c: True, lambda c: "", lambda c: 1.0
        ranked = CH.road_to_court(ranked, None, p, allow(**kw), w.fixtures)
        return [(c.verb, bool(c.operands.get(PUT_OFF)), ranked.leans(c)) for c in ranked], [a.payload.get(PUT_OFF) for sc in CH.pack_scenes(p, CH.settle_answers(ranked), allow(**kw), w.fixtures, lambda *a: ":".join(a)) for a in sc.acts]
    assert does() == ([(off.verb, True, True), (yes.verb, False, True), (no.verb, False, True)], [GRUDGED])
    assert does(away=True)[0] == [(yes.verb, False, False), (no.verb, False, False)]


def test_a_priest_of_a_parish_is_due_less_than_a_lord():
    assert 0 < person_q.place_due("off_priest_terr_T2") < person_q.place_due("off_lord_terr_T2") < person_q.place_due(DUKE_SEAT) < person_q.place_due("off_king")


def _of(w, p, kind, subject, n=0, value=True, chain=("p_teller",), source="told_by", ago=0, **more):
    return Claim(f"c_{kind}_{subject}_{n}", p.id, subject, kind, value, max(c.when for c in p.ledger) + ago, source, 90, "own", lap=n, chain=chain, **more)


def test_duty_done_adds_up_slowly_and_one_grave_neglect_dents_it(realm):
    """A lord whose town is kept well earns a little each season; a town kept ill costs more than one good season gave. Orders carried out and refused are laid to whoever they were sent to. CONTROL: the same said of somebody else."""
    w = realm
    duke, p = _officer(w)
    shown = lambda *claims, of=duke: person_q.respect(_with(p, *claims), of).shown - person_q.respect(p, of).shown
    well = [_of(w, p, "kept_well", "set_s_026", n, duke, ago=n) for n in range(4)]
    grew = [shown(*well[:n]) for n in range(5)]
    steps = [b - a for a, b in zip(grew, grew[1:])]
    assert all(s > 0 for s in steps) and steps == sorted(steps, reverse=True) and grew[1] < 0.3 * person_q.FEELING_WORTH["shown_most"]
    ill = _of(w, p, "kept_badly", "set_s_026", 9, duke, ago=4)
    assert shown(ill) < -grew[1] and 0 < shown(*well, ill) < grew[4]
    assert shown(*well, of=next(i for i in sorted(w.persons) if i not in (p.id, duke))) == 0.0
    told = [_of(w, p, "kept_badly", "set_s_026", n, duke, ago=n, as_of=(0, 1)) for n in (5, 6)]
    assert shown(*told) == shown(told[0]), "one bad season heard of twice is one"
    paper = lambda **says: _of(w, p, "content:dispensation", "rec:o", value={"to": [duke], **says})
    done, refused = (shown(paper(order="mend"), _of(w, p, kind, "rec:o", 1)) for kind in ("compliance.given", "compliance.withheld"))
    assert done > 0 > refused
    both = [_of(w, p, kind, "rec:o", n) for n, kind in enumerate(("compliance.given", "compliance.withheld"), 1)]
    assert shown(paper(order="hold"), *both) == refused, "promised and left undone"
    assert shown(*(_of(w, p, "petition.ignored", duke, n, ago=n) for n in range(2))) < shown(_of(w, p, "petition.ignored", duke)) < 0, "each season's neglect is a new one"
    assert shown(paper(), _of(w, p, "compliance.withheld", "rec:o", 1)) == 0.0, "CONTROL: a grant turned down is no duty left undone"


def test_a_dismissal_shows_whether_it_was_deserved(realm):
    """To dismiss somebody known to have kept their town ill speaks for a ruler, and to dismiss one of whom nothing is known speaks against them; either way they are feared more. The public news of it shows somebody far off nothing."""
    w = realm
    duke, p = _officer(w)
    over = world_q.seats_over_person(w, p)
    sacked = _of(w, p, "tenure.revoked", duke, touched="p_other")
    idle = _of(w, p, "kept_badly", "set_s_026", 1, "p_other")
    shown = lambda q: person_q.respect(q, duke).shown
    assert shown(_with(p, sacked, idle)) > shown(_with(p, idle)) == shown(p) > shown(_with(p, sacked))
    assert person_q.fear(_with(p, sacked), duke, w.fixtures, over).worth > person_q.fear(p, duke, w.fixtures, over).worth
    assert [c.id for c in person_q.rests_on(_with(p, sacked), duke, w.fixtures, over)["respect"] if c.id == sacked.id] == [c.id for c in person_q.rests_on(_with(p, sacked), duke, w.fixtures, over)["fear"] if c.id == sacked.id] == [sacked.id]
    builder = [_of(w, p, "site.built", "p_other", n, touched=f"set_{n}") for n in range(2)]
    assert shown(_with(p, sacked, idle, *builder)) > shown(p), "what else they did does not undo the neglect"
    duels = _of(w, p, "challenge.declined", "p_other", 2)
    assert shown(_with(p, sacked, duels)) < shown(p), "CONTROL: a duel declined is no duty left undone"
    far = next(q for i, q in sorted(w.persons.items()) if not q.is_cohort and i != duke and duke not in person_q.officers_named(q, person_q._houses(q)))
    heard, news = (_with(far, _of(w, far, "tenure.revoked", duke, touched="p_other", chain=chain)) for chain in (("p_teller",), ()))
    assert shown(news) == shown(far) > shown(heard)
