"""X21 (v17 M.C; R13, after A-104) -- AN ORDER COSTS ITS GIVER NOTHING, AND WHAT MAKES IT ONE IS WHO IT GOES TO. There is no list of order verbs: the same `dispatch` is an order to a
man sworn to the Duke's seat and a written piece to one who is not (`world_q.under`, read through `world_q.reach_query`). The world is `test_dispatch_sends.py`'s."""

from __future__ import annotations

import pytest

from ..data.days import ORDER, WROTE
from ..decision import choose as CH
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..state.carriers import Act, Scene, Tenure
from ._dispatch_realm import mend_order
from . import test_dispatch_sends as DS
from .test_in53_vacancy_need import _formed

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits


def _mint(*a):
    return "|".join(a)


def _swear(w, pid=DS.MAN):
    w.add_tenure(Tenure(f"t_sworn_{pid}", pid, DS.SEAT, "oblige", since=0))
    return w


def _order(n, man):
    return Scene(f"s{n}", DS.DUKE, [Act(f"o{n}", DS.DUKE, "dispatch", via=DS.SEAT, payload={"subject": man, "dest": "D", "deed": "mend", "for": f"r{n}"})])


def _released(sworn, spent, men=(DS.MAN,)):
    w = DS.P.tiny_world()
    for man in men if sworn else ():
        _swear(w, man)
    for man in men:
        mend_order(w, DS.DUKE, man, "D")
    w.frozen = True
    d = SeasonDriver(w)
    d._spent = {(pid, form): spent for pid in w.persons for form in ("met", "wrote")}
    left = {}

    def choose(p, v, s, ask):
        if p.id != DS.DUKE:
            return []
        left["wrote"] = ask().wrote
        return [_order(i, man) for i, man in enumerate(men)]
    out = d.deliberate(choose, None, d._questions_at_barrier())
    return left["wrote"], [a.form for sc in out.values() for a in sc.acts], d._spent[DS.DUKE, "wrote"] - spent


def test_the_same_verb_is_an_order_to_a_sworn_man_and_a_written_piece_to_another():
    assert _released(False, 0) == (5, [WROTE], 1), "CONTROL: he is not the seat's man"
    assert _released(True, 0) == (5, [ORDER], 0)


def test_a_person_with_nothing_left_to_spend_may_still_order_every_man_he_has():
    men = [p for p in sorted(DS.P.tiny_world().persons) if p != DS.DUKE]
    left, forms, spent = _released(True, 10_000, men)
    assert left == 0 and forms == [ORDER] * len(men) and len(men) >= 3 and spent == 0, (left, forms, spent)
    with pytest.raises(Exception, match="against a budget of"):
        _released(False, 10_000)


def test_an_order_is_answered_by_the_man_on_a_day_of_his_own():
    """The fold and WITNESS leave the clerk holding the order, and the scene he forms on it, `comply`, is his own business for a day."""
    w, d = DS._world()
    DS._dispatch(w, d, dest=DS.TO)
    rid = "rec:d1"
    comply = [c for q in world_q.questions_for(w, w.persons[DS.MAN]) for c in _formed(w, DS.MAN, q) if c.verb == "comply" and c.subject == rid]
    assert comply, "the order opened a scene for its recipient"
    sc, = CH.pack_scenes(w.persons[DS.MAN], comply[:1], 5, w.fixtures, _mint)
    assert ([a.verb for a in sc.acts], sc.days, sc.met, sc.wrote) == (["comply"], 1, 0, 0)
