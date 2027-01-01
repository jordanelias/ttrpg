"""B26.01 (`19_LACUNA_questioning_has_an_approach_and_a_cost` R-19-10, R-19-11): THE QUESTIONED LEARN THEY WERE ASKED.

Lane: `fi_season` (game-state: each test folds an `interview` on `harness/scenarios.py::inquiry_world` and reads the roll, the questioned man's ledger and his stance).

  * `test_the_questioned_learn_they_were_asked` -- after an admitted `interview` the man questioned holds `(questioner, questioned_about, <the topic>)` firsthand, at the act's tick; a
    refused interview (nobody asked) leaves none, and `observation_deposit_mode: none` (the control) leaves none for an admitted one.
Nobody rolls to ask (FIELDWORK, ED-IN-0615), so an `interview` presses nobody; what a press costs is read on `interrogate` (`test_in12_interrogate.py`).
"""
from __future__ import annotations

from ..harness import scenarios as S
from ..loop.driver import SeasonDriver
from ..state.carriers import Act, Tenure, Rung

SEEDS = range(10)
WHO, ASKER = "p_forger", "p_investigator"


def _built(seed, who=WHO, deposit=True, at_town=True):
    """`inquiry_world(seed)` with the man to be questioned stood in the investigator's settlement (`at_town`: he is `present` to be asked, as a hand-built world seats the pair), and the sheet's id."""
    w = S.inquiry_world(seed)
    if not deposit:
        w.fixtures = w.fixtures.sweep("observation_deposit_mode", "none")
    if at_town:
        for t in w.tenures:
            if t.subject == who and t.kind == "contain" and t.until is None:
                t.until = w.tick
        w.add_tenure(Tenure(f"t_{who}_town", who, S.TOWN, "contain", w.tick))
    (rid,) = [c.subject for e in w.log if e.kind == "record.forged" for c in e.changes]
    return w, SeasonDriver(w), rid


def _interview(rid, who=WHO):
    return Act("iv", ASKER, "interview", payload={"subject": who, "on": rid})


def test_the_questioned_learn_they_were_asked():
    checked = 0
    for seed in SEEDS:
        w, d, rid = _built(seed)
        kinds = [e.kind for e in S.step(w, d, _interview(rid))]
        assert kinds[0] == "interview.asked" and len(kinds) == 2, kinds                 # asked, and what he did about it
        held = [c for c in w.persons[WHO].ledger if (c.subject, c.predicate) == (ASKER, "questioned_about")]
        assert [(c.value, c.when, c.source, c.chain) for c in held] == [(rid, w.tick, "firsthand", ())], (seed, held)
        checked += 1
        # CONTROL: the deposit off leaves him no such claim of the same admitted act
        w0, d0, rid0 = _built(seed, deposit=False)
        S.step(w0, d0, _interview(rid0))
        assert not [c for c in w0.persons[WHO].ledger if c.predicate == "questioned_about"], seed
    assert checked >= len(SEEDS)
    # a refused interview (he is in no town the investigator is in: in it, they would call on him) asked nobody and deposits nothing
    w, d, rid = _built(0, at_town=False)
    for t in w.tenures:
        if t.subject == WHO and t.kind == "contain" and t.until is None:
            t.until = w.tick
    w.rungs["elsewhere"] = Rung("elsewhere", "settlement")
    w.add_tenure(Tenure("t_away", WHO, "elsewhere", "contain", w.tick))
    assert [e.kind for e in S.step(w, d, _interview(rid))] == ["interview.refused"]
    assert not [c for c in w.persons[WHO].ledger if c.predicate == "questioned_about"]
    # a refused interview with the man CO-PRESENT (he witnesses the refusal; the asker is a cohort, refused at `individual`) still asked nobody: the deposit's refusal guard
    w, d, rid = _built(0)
    w.persons[ASKER].weight = 2
    assert [e.kind for e in S.step(w, d, _interview(rid))] == ["interview.refused"]
    assert any(c.predicate == "seen" and c.value.who == ASKER and c.when == w.tick for c in w.persons[WHO].ledger), "he must witness the refusal, or the guard is not reached"
    assert not [c for c in w.persons[WHO].ledger if c.predicate == "questioned_about"]
