"""A PLOT IS TOLD OF (`rosters.yaml: warning_kinds`; ED-IN-0634): whoever holds that somebody laid one says that first of them, to the one it is against above all, On `test_letters.py`'s
world: the Duke has heard that STAYS plots against WHO."""
from __future__ import annotations

from types import SimpleNamespace as NS

from ..data.rosters import WARNING_KINDS
from ..decision.choose import Candidate, _toward_arm
from ..decision.options import _warning_first
from ..queries import world_q
from ..queries.person_q import Said, warnings_held
from ..state.carriers import Claim, Tenure
from .test_letters import DUKE, _world
from .test_travel import HOME, STAYS, WHO

(LAID,) = WARNING_KINDS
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
    w = _knowing()
    me = w.persons[DUKE]
    assert [c.id for c in warnings_held(me, STAYS)] == ["c_plot"] and not warnings_held(me, WHO) and not warnings_held(NS(id=STAYS, ledger=me.ledger), STAYS)
    me.ledger.append(Claim("c_writ", DUKE, "rec:w", "content:dispensation", (("terms", WHO), ("warrant", True)), 0, "firsthand", 100, "own", 1))
    assert [c.id for c in warnings_held(me, WHO)] == ["c_writ"] == [c.id for c in warnings_held(me, "rec:w")]       # a warrant warns whom it names


def test_who_is_warned_and_how_gladly():
    """The one it is against is to be warned, never the plotter nor the teller; and it is the more wanted the better they think of the one threatened and the worse of who threatens."""
    w = _knowing()
    me = w.persons[DUKE]
    assert world_q._to_warn(me, STAYS)[0] == WHO and not {STAYS, DUKE} & set(world_q._to_warn(me, STAYS))
    say = Candidate("tell", STAYS, {"subject": STAYS, "to": WHO, "said": WARNING})
    worth = lambda **likes: (setattr(me, "stance", [(x, float(v), 1.0) for x, v in likes.items()]), _toward_arm(me, say, w.fixtures, {}))[1]
    even = worth()
    assert worth(**{WHO: 2}) > even > worth(**{STAYS: 2})
    other = Candidate("tell", STAYS, {"subject": STAYS, "to": WHO, "said": Said(STAYS, "body", 5, 100, (), None, None)})
    assert _toward_arm(me, other, w.fixtures, {}) == 0.0          # ordinary news is weighed as before


def test_one_who_hears_of_a_warrant_for_them_may_go_where_their_own_are():
    """Word of a warrant out for them gives somebody at large a reason to leave, for a place they believe one of theirs is, in another town. CONTROL: with no word of it, or a warrant for another, none."""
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
