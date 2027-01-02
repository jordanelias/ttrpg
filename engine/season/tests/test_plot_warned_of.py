"""A PLOT IS TOLD OF (`rosters.yaml: warning_kinds`; ED-IN-0634): whoever holds that somebody laid one says that first of them, to the one it is against above all, On `test_letters.py`'s
world: the Duke has heard that STAYS plots against WHO."""
from __future__ import annotations

from dataclasses import replace

import pytest

from ..data.rosters import WARNING_KINDS
from ..data.verbs import align_kind
from ..decision.choose import Candidate, _toward_arm, occasion_of
from ..decision.options import _warning_first, opening_set
from ..decision.questions import assemble
from ..epistemic import Seen
from ..queries import person_q, world_q
from ..queries.person_q import WARNING_GIVEN, Said, dispute_grounds, regard, to_warn, warns
from ..state.carriers import Act, Claim, Question, Tenure, interior_of
from ..data.matrix import WriteClass
from ..loop.driver import SeasonDriver, mint_token
from .test_in12_arrest import _fold_at
from .test_letters import DUKE, _world
from .test_travel import FAR, HOME, NEAR, STAYS, WHO

OTHER = "p_mid"

(LAID,) = WARNING_KINDS - {WARNING_GIVEN}
WARNING = Said(STAYS, LAID, True, 100, (), None, WHO)


def _knowing():
    w = _world(news=False, **{STAYS: HOME})
    w.persons[DUKE].ledger.append(Claim("c_plot", DUKE, STAYS, LAID, True, 0, "firsthand", 100, "own", 1, touched=WHO))
    return w


def test_the_warning_is_said_first():
    """As many choices as before, the warning first; and where there is none to give, what would have been said is said."""
    news, skill = Said(STAYS, "body", 5, 100, (), None, None), Said(STAYS, "capability:law", 5, 100, (), None, None)
    assert _warning_first((news, skill), (WARNING,)) == (WARNING, news)
    assert _warning_first((news, skill), ()) == (news, skill)


def test_a_warning_goes_to_whom_it_is_for_through_the_whole_offer():
    """What the offer itself holds (`opening_set`, a question about the one spoken of), and not its parts: of a plotter the plot is said first; a warrant is said to the one it names, and to nobody else.
    CONTROLS: a teller who has joined the plot, word two seasons old, a warrant known for forged, one whose quarry they have heard was taken, before or after: none is given."""
    def said(w, about, to):
        me = w.persons[DUKE]
        me.ledger.extend(Claim(f"c_by_{x}", DUKE, w.persons[DUKE].tenures[0].object, "seen", Seen("social", (), x, None), 0, "firsthand", 100, "own", 3) for x in (WHO, STAYS, OTHER))
        me = interior_of(me, w.tick, w.fixtures.claim_decay())
        q = Question("q_about", "claim_landed", (about,), None)
        v = assemble(me, q, w.fixtures.get("view_k"), questions=(q,))
        return [c.operands["said"].predicate for c in opening_set(me, v, q, w.fixtures) if c.verb == "tell" and c.subject == about and c.operands["to"] == to]
    here = {STAYS: HOME, WHO: HOME, OTHER: HOME}

    def world(*more):
        w = _world(news=False, **here)
        me = w.persons[DUKE]
        me.ledger[:] = [c for c in me.ledger if c.predicate != LAID]
        me.ledger.extend(more)
        me.ledger.extend(Claim(f"c_news_{x}", DUKE, x, "body", 5, 0, "firsthand", 100, "own", 9) for x in (STAYS, WHO))       # newer, and as sure: what would be said first
        return w
    plot = Claim("c_plot", DUKE, STAYS, LAID, True, 0, "firsthand", 100, "own", 1, touched=WHO)
    writ = Claim("c_writ", DUKE, "rec:w", "content:dispensation", (("terms", WHO), ("warrant", True)), 0, "firsthand", 100, "own", 1)
    assert said(world(plot), STAYS, WHO)[0] == said(world(plot), STAYS, OTHER)[0] == LAID
    assert said(world(writ), WHO, WHO)[0] == "content:dispensation" and "content:dispensation" not in said(world(writ), WHO, OTHER)[:1]
    joined = world(plot)
    joined.add_tenure(Tenure("t_in", DUKE, f"plot:{STAYS}:off_x:{WHO}", "commit", since=0))
    assert LAID not in said(joined, STAYS, WHO)[:1]
    old = world(plot, writ)
    old.tick = 2
    assert LAID not in said(old, STAYS, WHO)[:1] and "content:dispensation" not in said(old, WHO, WHO)[:1]
    for spent in (Claim("c_f", DUKE, "rec:w", "record.forged", True, 0, "firsthand", 100, "own", 1), Claim("c_t", DUKE, WHO, "person.taken", True, 0, "told_by", 100, "own", 2), Claim("c_t", DUKE, WHO, "person.taken", True, 0, "told_by", 100, "own", 0)):
        assert "content:dispensation" not in said(world(writ, spent), WHO, WHO)[:1], spent.predicate


def test_who_is_warned_and_how_gladly():
    """The one it is against is to be warned, never the plotter nor the teller; and it is the more wanted the better they think of the one threatened and the worse of who threatens."""
    w = _knowing()
    me = w.persons[DUKE]
    assert to_warn(me, STAYS)[0] == WHO and not {STAYS, DUKE} & set(to_warn(me, STAYS))
    say = Candidate("tell", STAYS, {"subject": STAYS, "to": WHO, "said": WARNING})
    worth = lambda **likes: (setattr(me, "stance", [(x, float(v), 1.0) for x, v in likes.items()]), _toward_arm(me, say, w.fixtures, {}))[1]
    even = worth()
    assert worth(**{WHO: 2}) > even > worth(**{STAYS: 2})
    other = Candidate("tell", STAYS, {"subject": STAYS, "to": WHO, "said": Said(STAYS, "body", 5, 100, (), None, None)})
    assert _toward_arm(me, other, w.fixtures, {}) == 0.0          # ordinary news is weighed as before


def test_one_who_hears_of_a_warrant_for_them_may_go_where_their_own_are():
    """Word of a warrant out for them gives somebody at large a reason to leave, for a place they believe one of theirs is, in another town, or else the last other town they had word of. CONTROL: with no word of it, or a warrant for another, none."""
    w = _knowing()
    man = w.persons[WHO]
    w.add_tenure(Tenure("t_kin", WHO, DUKE, "kin", since=0))
    card = lambda: world_q._card_wanted(w, man, {"ties": world_q._ties(w, man), "writs": (), "asking": (), "owed": ()})
    man.ledger.append(Claim("c_at", WHO, DUKE, "at", HOME, 0, "firsthand", 100, "own", 1))
    assert card() == []
    man.ledger.append(Claim("c_writ2", WHO, "rec:x", "content:dispensation", (("terms", STAYS), ("warrant", True)), 0, "told_by", 100, "own", 2, chain=(DUKE,)))
    assert card() == []
    man.ledger.append(Claim("c_writ3", WHO, "rec:w", "content:dispensation", (("terms", WHO), ("warrant", True)), 0, "told_by", 100, "own", 2, chain=(DUKE,)))
    ((tie, places, _classed),) = card()
    assert tie == "kin" and HOME in places
    man.ledger[:] = [c for c in man.ledger if c.id != "c_at"] + [Claim("c_near", WHO, NEAR, "stores:grain", 5, 0, "told_by", 100, "own", 1)]
    assert card()[0][1] == (NEAR,)       # with nobody elsewhere, the last other town they had word of
    man.ledger[-1] = replace(man.ledger[-1], subject=OTHER, predicate="exists:Person", value=1)
    for place in (NEAR, FAR):
        next(t for t in w.tenures if t.subject == OTHER and t.kind == "contain").object = place
        assert card() == [], "word that somebody lives says nothing of where"
    man.ledger[-1] = Claim("c_near", WHO, NEAR, "stores:grain", 5, 0, "told_by", 100, "own", 1)
    man.ledger.append(Claim("c_gone", WHO, WHO, "travel.moved", True, 0, "firsthand", 100, "own", 5, doer=WHO))
    assert card() == []                  # they have gone, and are not sent home again


@pytest.mark.parametrize("band, kind", [("Success", "news.told"), ("Failure", "news.untold")])
def test_whoever_is_known_to_have_warned_somebody_is_held_to_it_by_whoever_laid_the_plot(band, kind):
    """Believed or not, a warning is the teller's deed, told to whoever hears of it, and the plotter who does thinks the worse of them for it; the one warned does not.
    CONTROLS: ordinary news of the plotter, and word of the plot to somebody it is not against and who could not stop it, are no such deed."""
    def after(said, to, circle="own"):
        w = _world(news=False, **{STAYS: HOME, WHO: HOME, OTHER: HOME})
        w.persons[DUKE].ledger.append(Claim("c_plot", DUKE, STAYS, LAID, True, 0, "firsthand", 100, circle, 1, touched=WHO))
        d = SeasonDriver(w)
        act = Act("a_say", DUKE, "tell", payload={"subject": STAYS, "to": to, "said": said})
        out = _fold_at(w, d, band, act)
        d.act_of.update({e.id: act for e in out})
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        return w, [e.kind for e in out]
    news = Said(STAYS, "body", 5, 100, (), None, None)
    w, kinds = after(WARNING, WHO)
    assert kinds[:2] == [kind, WARNING_GIVEN]
    told = [c for c in w.persons[WHO].ledger if c.predicate == WARNING_GIVEN]
    assert [(c.subject, c.touched) for c in told] == [(DUKE, STAYS)]
    plotter, warned = w.persons[STAYS], w.persons[WHO]
    plotter.ledger[:] = [c for c in plotter.ledger if c.predicate != WARNING_GIVEN]
    before = regard(plotter, DUKE, w.fixtures), regard(warned, DUKE, w.fixtures)
    plotter.ledger.append(replace(told[0], id="c_heard", holder=STAYS, chain=(WHO,)))      # the word of it, as it reaches the plotter
    assert regard(plotter, DUKE, w.fixtures) < before[0] and regard(warned, DUKE, w.fixtures) >= 0
    assert not {c.id for c in told} & set(dispute_grounds(warned, DUKE)) and align_kind(WARNING_GIVEN, "grandiose_humble") == 0      # the one warned, and whoever it is nothing to, hold nothing against them
    for said, to in ((news, WHO), (WARNING, OTHER)):
        assert WARNING_GIVEN not in after(said, to)[1], (said, to)
    confided = after(WARNING, WHO, (STAYS, DUKE))[1]      # told them in confidence by the plotter: the breach of it is the wrong, and the warning is not a second where it was heard
    assert ("confidence.broken" in confided) is (band == "Success") is (WARNING_GIVEN not in confided), confided


def test_a_friend_of_whoever_was_crossed_may_tell_them_who_gave_them_away():
    """Word that somebody warned another against one they think better of than of the warner is a reason to tell that one, and saying it is a warning. CONTROL: thinking better of the warner, there is none."""
    w = _world(news=False, **{STAYS: HOME, WHO: HOME, OTHER: HOME})
    me = w.persons[DUKE]
    me.ledger.append(Claim("c_gave", DUKE, OTHER, WARNING_GIVEN, True, 0, "firsthand", 100, "own", 3, doer=OTHER, touched=STAYS))
    card = lambda: world_q._card_given_away(w, me, {"ties": world_q._ties(w, me), "writs": (), "asking": (), "owed": ()})
    me.stance = [(STAYS, 2.0, 1.0)]
    ((_tie, ids, _classed, _since, hearers),) = card()
    assert (ids, hearers) == ((OTHER,), (STAYS,)) and warns(me, Said(OTHER, WARNING_GIVEN, True, 100, (), None, STAYS), STAYS) == (STAYS, OTHER)
    for likes in ([(OTHER, 2.0, 1.0)], [(OTHER, -3.0, 1.0), (STAYS, -2.0, 1.0)]):
        me.stance = likes
        assert card() == [], "nor of two they think ill of"
    # weighed as any warning is, by what they feel for the two and by nothing else: nobody is a spy by nature
    told = Said(OTHER, WARNING_GIVEN, True, 100, (), None, STAYS)
    def worth(by, whom, said, **likes):
        me.stance = [(x, float(v), 1.0) for x, v in likes.items()]
        return _toward_arm(me, Candidate("tell", by, {"subject": by, "to": whom, "said": said}), w.fixtures, {})
    gave = [worth(OTHER, STAYS, told, **likes) for likes in ({}, {STAYS: 2}, {OTHER: 2})]
    assert gave == [worth(OTHER, STAYS, Said(OTHER, LAID, True, 100, (), None, STAYS), **likes) for likes in ({}, {STAYS: 2}, {OTHER: 2})] and gave[1] > gave[0] > gave[2]
    # and it is a warning to the one crossed alone
    assert warns(me, told, WHO) is None and not person_q.warnings_for(me, OTHER, WHO, w.tick, w.fixtures) and person_q.warnings_for(me, OTHER, STAYS, w.tick, w.fixtures)


def test_word_of_a_plot_is_a_reason_to_tell_whom_it_is_for_and_nobody_else():
    """Who hears of a plot is moved to tell the one it is against, or whoever could stop it. Said to anybody else it is ordinary talk, weighed by the rest: so a confidence is not broken for the sake of talking."""
    w = _knowing()
    me = w.persons[DUKE]
    hearers = to_warn(me, STAYS)
    q = Question("q", "need", (STAYS,), None, occasions=((STAYS, "plot_heard"),), told_to=((("plot_heard", STAYS), hearers),))
    say = lambda to: occasion_of(me, Candidate("tell", STAYS, {"subject": STAYS, "to": to, "said": WARNING}), q, w.fixtures)
    assert WHO in hearers and OTHER not in hearers
    assert say(WHO)[1] == "plot_heard" and (say(OTHER) is None or say(OTHER)[1] != "plot_heard")

