"""v10 CP-T05-03 (batch B10-13; home T05 §2 CP-T05-03, `-08` AM-D-04): A FAILED TELLING IS REALISED.

`tell`'s `emits_on_refusal` names `tell.refused`; the Failure band keeps `news.untold` on `emits:` alone. The loop
counts an act realised when none of its Events is on the row's `emits_on_refusal` (`loop/driver.py`), and
`loop/deliberate.py::_drop_what_was_already_done` drops a realised opportunity until the next season. So a LOST
telling (the contest ran and went against the teller) stops re-forming within the season, as a lost `argue` does,
and a REFUSED one (a prisoner's, to an absent hearer: LETTERS) stays closed until news (S-R03.01): `_refused`, `loop/deliberate.py::_closed_by_refusal`.

  * FALSIFIER: one teller, one claim, one present hearer, the roll forced to Failure: the telling is attempted once
    in the season. CONTROL: a prisoner's, to an absent hearer, is refused as `tell.refused`, the same Candidate is offered again every round, and the closure holds it to one refusal.
  * PLANTED FAILURE (run 2026-11-08, reverted): the row's refusal kind put back to `news.untold` (`revert_cp_t05_03`)
    -- the lost telling re-forms every round and the first test reds on its own count. That arm is also run in the
    suite, as the control that the count can see a re-formation.
  * THE CONSEQUENCE STATED: `news.untold` is no longer a refusal kind, so a claim of it is a deed (`is_deed`); since
    CR-27 a paired kind (two emitters), judged only for a `seen`-paired doer through its `deed:` cell (none
    authored); `tell.refused` is no deed.
"""
from __future__ import annotations

import dataclasses

from ..data.verbs import DEED_KINDS, KIND_VERB, REFUSAL_KINDS, VERB_TABLE
from ..harness import probes as P
from ..harness.play_surface import dispatching_chooser
from ..loop.driver import SeasonDriver
from ..queries import person_q as PQ
from ..queries.person_q import said_of
from ..state.carriers import Act, Claim, Scene, Tenure
from ..state.ids import H
from .test_cr27_lie import force_sitting

TELLER, SUBJECT = "p_low", "Hh"
PRESENT, ABSENT = "p_mid", "p_king"          # `p_mid` stands in `Hh` with the teller; `p_king` in `R`


def _season(monkeypatch, hearer, degree_net, jailed=False):
    """One season in which the teller is handed the SAME `tell` of his one claim to `hearer` every time he is
    asked, and nobody else chooses anything; the sitting's verdicts are forced to `degree_net` against obstacle 2. Returns
    the world and the `tell` Events in log order."""
    w = P.tiny_world()
    if jailed:
        w.add_tenure(Tenure("t_held", TELLER, "off_duke", "detain", since=0))
    d = SeasonDriver(w)                  # constructed first: the registrar fills the module table
    w.persons[TELLER].ledger.append(
        Claim("c_held", TELLER, SUBJECT, "stores:grain", 8, 0, "firsthand", 80, "own"))
    said = said_of(w.persons[TELLER].ledger, SUBJECT, w.fixtures)
    force_sitting(monkeypatch, degree_net)          # B24p.99: `tell` proceeds; the margin is planted on the sitting's verdicts
    asked: list = []

    def tell(p, v, s, ask_budget, auto):
        asked.append(1)
        aid = H(w.world_seed, w.tick, p.id, f"act:tell:{SUBJECT}:{hearer}")
        return [Scene(H(w.world_seed, w.tick, p.id, f"scene:cp_t05_03:{len(asked)}"), p.id,
                      [Act(aid, p.id, "tell", payload={"subject": SUBJECT, "to": hearer, "said": said})])]

    d.season(dispatching_chooser(P.NOCHOOSE, {TELLER: tell}), question=None,
             contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert len(asked) >= 2, f"the teller was asked {len(asked)} time(s): the control cannot see a re-formation"
    return w, [e for e in w.log if e.kind in ("news.told", "news.untold", "tell.refused")]


def test_a_lost_telling_is_not_formed_again_in_the_season(monkeypatch):
    w, evs = _season(monkeypatch, PRESENT, 0)
    assert [(e.kind, e.degree) for e in evs] == [("news.untold", "Failure")], [(e.kind, e.degree) for e in evs]


def test_a_refused_telling_to_an_absent_hearer_is_refused_once_and_stays_closed_until_news(monkeypatch):
    # S-R03.01: a precondition refusal (no degree) closes the opportunity for the season; the `absent` claim the refusal leaves is its reason, not news.
    # LETTERS: whoever is free writes to one who is not there, and that goes; a prisoner sends no letter, so theirs is still refused.
    w, evs = _season(monkeypatch, ABSENT, 0, jailed=True)
    assert [(e.kind, e.degree) for e in evs] == [("tell.refused", None)], [(e.kind, e.degree) for e in evs]


def test_a_won_telling_is_unchanged_and_realised(monkeypatch):
    w, evs = _season(monkeypatch, PRESENT, 3)
    assert [e.kind for e in evs] == ["news.told"], [(e.kind, e.degree) for e in evs]


def test_the_kinds_the_split_declares():
    row = VERB_TABLE["tell"]
    assert set(row.emits_on_refusal) == {"tell.refused"}, row.emits_on_refusal
    assert tuple(row.emits_by_degree["Failure"]) == ("news.untold", "lie.called", "warning.given"), row.emits_by_degree
    # v11 CR-27: `lie` emits `tell`'s kinds (and either may have its teller called a liar: `lie.called`), so each is emitted by two rows and names no one verb
    assert "tell.refused" not in KIND_VERB and "news.untold" not in KIND_VERB
    lie = VERB_TABLE["lie"]
    # B10.24: `lie` may be a line of somebody's, so its row also declares `scruple.overridden` (the person crossed it)
    assert set(lie.emits_on_refusal) == {"tell.refused"} and tuple(lie.emits_by_degree["Failure"]) == ("news.untold", "lie.called", "scruple.overridden")
    assert "tell.refused" in REFUSAL_KINDS and "news.untold" not in REFUSAL_KINDS
    assert "news.untold" in DEED_KINDS and "tell.refused" not in DEED_KINDS
    refused = Claim("c_ref", "p_other", TELLER, "tell.refused", True, 0, "firsthand", 100, "own")
    lost = dataclasses.replace(refused, id="c_lost", predicate="news.untold")
    assert not PQ.is_deed(refused) and PQ.is_deed(lost)
