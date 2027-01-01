"""REFUSE/1 (v17, `12_verbs.md` W1): AN IMPOSSIBLE ACT IS REFUSED, NEVER REPORTED AS LOST. On a lost roll the fold asks the effect what every other band would have done
(`loop/resolve.py::_no_band_carries`), so the effects must be safe to compute and not perform: the first test is that safety case, the rest the rule on a
hand-built world at a planted band (`test_in12_seize.py` holds the contested row whose Partial is a loss too)."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..data.verbs import VERB_TABLE
from ..gaps import Forbidden, InstrumentDefect
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..loop.effects import EFFECTS
from ..seam.contest import Resolution
from ..state.carriers import Act
from ..state.gate import NO_CHANGE
from .test_in12_raze import ACTOR, SEAT, TOWN, _occupy
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)

pytestmark = pytest.mark.usefixtures("before_the_walls")

FOUGHT = {"fight", "accept", "capture", "march"}      # they leave for a scene before the fold and land on bands of their own, so the rule never asks them
BANDS = ("Overwhelming", "Success", "Partial", "Failure")


def _fold(w, act, band):
    w.step = Step.RESOLVE
    out = SeasonDriver(w)._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution(band, {}))
    kinds = [e.kind for e in out]
    # an act nothing could have carried is a precondition failed: with no band, the driver closes it until news of its subject, where a lost contest is spent
    assert all((e.degree is None) == (e.kind in VERB_TABLE[act.verb].emits_on_refusal and e.kind not in VERB_TABLE[act.verb].draw_kinds) for e in out), [(e.kind, e.degree) for e in out]
    return kinds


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
                    "subject": x, "to": seats[0][0], "from": x, "at": x, "site": x, "amount": 1, "kind": "grain", "cites": []})
                for band in BANDS:
                    try:
                        change = EFFECTS[verb](w, act, Resolution(band, {}))
                    except (Forbidden, InstrumentDefect):      # this act's operands are not the verb's
                        continue
                    except KeyError as e:                      # nor is `x` the kind of thing it names (`covenant` on a person): admission refuses that before the effect
                        assert e.args[0] == x, (verb, e)
                        continue
                    computed.add(verb)
                    if change.subjects:
                        wrote.add(verb)
    assert reading() == before, "an effect wrote while it was being computed"
    assert len(computed) >= 40 and {"confer", "conspire", "covenant", "requisition", "retain", "revoke", "tend", "transfer"} <= wrote, (sorted(computed), sorted(wrote))


@pytest.mark.parametrize("verb,kind", [("form_unit", "form_unit.refused"), ("assign_troops", "assign.balked")])
def test_a_drawn_task_with_nothing_to_do_is_refused_on_a_lost_draw(verb, kind):
    """A commander with no unit to form is refused at Failure, admission having passed; CONTROL: the same man, army and lost draw, with waiting men to assign, fails."""
    w = build_realm(0)
    army = next(t for t in w.tenures if t.kind == "hold" and t.live and t.object in w.records and w.records[t.object].kind == "army")
    rec = w.records[army.object]                      # plant men waiting on paper: ten more of the first unit's kind, from one of its cohorts
    unit = rec.subject_matter["units"][0]
    rec.subject_matter = {**rec.subject_matter, "trained": ((unit["assigned"][0][0], unit["troop_type"], 10),)}
    assert _fold(w, Act(id="f", actor=army.subject, verb=verb, payload={"subject": army.object}), "Failure") == [kind]


def test_an_act_a_lesser_success_could_have_carried_is_lost_and_not_refused(monkeypatch):
    """An act no Success could have carried and a Partial could is LOST at Failure, not refused. Asked of `raze` with its effect planted so (v19 A TOWN CAN FALL: `seize_place`, whose own Partial was the case, is no
    longer rolled). CONTROL, one change: no band could carry it, and the same Failure is refused."""
    real, act = EFFECTS["raze"], Act(id="rz", actor=ACTOR, verb="raze", payload={"subject": TOWN}, via=SEAT)
    lost, refused = VERB_TABLE["raze"].emits_at("Failure")[0], VERB_TABLE["raze"].emits_on_refusal[0]
    assert lost != refused
    for partial, kind in ((True, lost), (False, refused)):
        w = _occupy(build_realm(0))
        assert real(w, act, Resolution("Partial", {})).subjects
        monkeypatch.setitem(EFFECTS, "raze", lambda w_, a, res=None, partial=partial: real(w_, a, res) if partial and res is not None and res.degree == "Partial" else NO_CHANGE)
        assert _fold(w, act, "Failure") == [kind]
