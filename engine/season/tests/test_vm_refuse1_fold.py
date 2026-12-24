"""REFUSE/1 (v17, `12_verbs.md` W1): AN IMPOSSIBLE ACT IS REFUSED, NEVER REPORTED AS LOST. On a lost roll the fold asks the effect what a won one would have done
(`loop/resolve.py::_declines_when_won`), so the effects must be safe to compute and not perform: the first test is that safety case, the rest the rule on a
hand-built world at a planted band (`test_in12_seize.py` holds the contested row whose Partial is a loss too)."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..gaps import Forbidden, InstrumentDefect
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..loop.effects import EFFECTS
from ..seam.contest import Resolution
from ..state.carriers import Act

FOUGHT = {"fight", "accept", "capture", "march"}      # they leave for a scene before the fold and land on bands of their own, so the rule never asks them
BANDS = ("Overwhelming", "Success", "Partial", "Failure")


def _fold(w, act, band):
    w.step = Step.RESOLVE
    return [e.kind for e in SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution(band, {}))]


def test_computing_every_effect_without_performing_it_moves_nothing():
    w = build_realm(0)
    seats = [(t.subject, t.object) for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices][::4]
    stores = (w.persons, w.rungs, w.sites, w.records, w.offices, w.propositions)
    subjects = [x for s in stores for x in list(s)[::max(1, len(s) // 5)][:5]]

    def reading():
        return w.content_hash(), len(w.log), len(w.acts), len(w.docket), repr(w.dates), len(w.tenures), w.take_staged()
    before = reading()
    wrote, computed = set(), set()
    for verb in sorted(set(EFFECTS) - FOUGHT):
        for n, (actor, via) in enumerate(seats):
            for x in (*subjects, actor, via):
                act = Act(id=f"{verb}:{n}", actor=actor, verb=verb, via=via, payload={
                    "subject": x, "to": seats[0][0], "from": x, "at": x, "site": x, "amount": 1, "kind": "grain", "return_kind": "timber", "cites": []})
                for band in BANDS:
                    try:
                        change = EFFECTS[verb](w, act, Resolution(band, {}))
                    except (Forbidden, InstrumentDefect):      # this act's operands are not the verb's
                        continue
                    computed.add(verb)
                    if change.subjects:
                        wrote.add(verb)
    assert reading() == before, "an effect wrote while it was being computed"
    assert len(computed) >= 40 and len(wrote) >= 20, (sorted(computed), sorted(wrote))


@pytest.mark.parametrize("wronged,kind", [(False, "forgive.refused"), (True, "forgive.failed")])
def test_a_drawn_task_with_nothing_to_do_is_refused_on_a_lost_draw(wronged, kind):
    """`forgive` where nothing is held against the man is refused at Failure; CONTROL, one change: with a wrong to forgive the same lost draw fails."""
    w = P.tiny_world()
    if wronged:
        w.persons["p_high"].stance = [("p_other", -1.0, 1.0)]
    was = list(w.persons["p_high"].stance)
    assert _fold(w, Act(id="f", actor="p_high", verb="forgive", payload={"subject": "p_other"}), "Failure") == [kind]
    assert w.persons["p_high"].stance == was
