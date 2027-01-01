"""A PLOT IS TOLD OF (`rosters.yaml: warning_kinds`; ED-IN-0634): whoever holds that somebody laid one says that first of them, to the one it is against above all, On `test_letters.py`'s
world: the Duke has heard that STAYS plots against WHO."""
from __future__ import annotations

from types import SimpleNamespace as NS

from ..data.rosters import WARNING_KINDS
from ..decision.choose import Candidate, _toward_arm
from ..decision.options import _warning_first, _warnings
from ..queries import world_q
from ..queries.person_q import Said
from ..state.carriers import Claim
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
    assert [c.id for c in _warnings(w.persons[DUKE], STAYS)] == ["c_plot"] and not _warnings(w.persons[DUKE], WHO) and not _warnings(NS(id=STAYS, ledger=w.persons[DUKE].ledger), STAYS)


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
