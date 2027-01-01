"""B26.01 (`19_LACUNA_questioning_has_an_approach_and_a_cost` R-19-10, R-19-11): QUESTIONING HAS AN APPROACH AND A COST; THE QUESTIONED LEARN THEY WERE ASKED.

Lane: `fi_season` (game-state: each test folds an `interview` on `harness/scenarios.py::inquiry_world` and reads the roll, the questioned man's ledger and his stance).

  * `test_press_lowers_no_obstacle` -- `questioning: press` brings the questioner ONE level in his engagement draw (`advantage_sources: approach`) and the roll's obstacle terms are
    the terms of a calm one (A-25: nothing lowers an obstacle); the share it raises is a share, not a lock. CONTROL: `press_level` `None` reads the calm record exactly.
  * `test_the_questioned_learn_they_were_asked` -- after an admitted `interview` the man questioned holds `(questioner, questioned_about, <the topic>)` firsthand, at the act's tick; a
    refused interview (nobody asked) leaves none, and `observation_deposit_mode: none` (the control) leaves none for an admitted one.
  * `test_press_lowers_regard_one_step_and_calm_does_not` -- where the man engaged, a `press` leaves one stance row of -1 against the questioner and a `calm` none.

NOT HERE (not built, see the commit body): the level against the questioned man's answering `lie` (a `lie` proceeds; no advantage source reaches a proceeding's draw) and the
guilty-react / innocent-do-not reading (the deposit alone did not separate the two shares).
"""
from __future__ import annotations

import dataclasses

from ..harness import scenarios as S
from ..loop.driver import SeasonDriver
from ..queries.person_q import stance_toward
from ..seam.wrappers import sigma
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


def _interview(rid, questioning, who=WHO):
    return Act("iv", ASKER, "interview", payload={"subject": who, "on": rid, "questioning": questioning})


def test_press_lowers_no_obstacle():
    w, _d, rid = _built(0)
    calm, press = _interview(rid, "calm"), _interview(rid, "press")
    c_in = sigma.contest_input(w, [ASKER], verb="interview", subject=WHO, act=calm)
    p_in = sigma.contest_input(w, [ASKER], verb="interview", subject=WHO, act=press)
    # the terms are equal; only the levels (the leverage, a mu-shift) differ: nothing lowers an obstacle
    assert dataclasses.replace(p_in, leverage=c_in.leverage) == c_in
    assert p_in.leverage > c_in.leverage
    assert [x for x in sigma._read_social_roll(w, [ASKER], verb="interview", subject=WHO, act=press)[2] if x[0] == sigma.APPROACH] == [(sigma.APPROACH, 1, 0)]
    assert not [x for x in sigma._read_social_roll(w, [ASKER], verb="interview", subject=WHO, act=calm)[2] if x[0] == sigma.APPROACH]
    # a share, not a lock: the press raises the chance he engages (Failure falls) and leaves it a chance
    f_calm, f_press = sigma.odds_of(w, calm)[0], sigma.odds_of(w, press)[0]
    assert 0 < f_press < f_calm < 1, (f_calm, f_press)
    # CONTROL: `press_level` None reads the calm record exactly
    w.fixtures = w.fixtures.sweep("press_level", None)
    assert sigma.contest_input(w, [ASKER], verb="interview", subject=WHO, act=press) == c_in


def test_the_questioned_learn_they_were_asked():
    checked = 0
    for seed in SEEDS:
        w, d, rid = _built(seed)
        kinds = [e.kind for e in S.step(w, d, _interview(rid, "calm"))]
        assert kinds[0] in ("interview.asked", "interview.declined"), kinds                 # admitted: he engaged or he declined
        held = [c for c in w.persons[WHO].ledger if (c.subject, c.predicate) == (ASKER, "questioned_about")]
        assert [(c.value, c.when, c.source, c.chain) for c in held] == [(rid, w.tick, "firsthand", ())], (seed, held)
        checked += 1
        # CONTROL: the deposit off leaves him no such claim of the same admitted act
        w0, d0, rid0 = _built(seed, deposit=False)
        S.step(w0, d0, _interview(rid0, "calm"))
        assert not [c for c in w0.persons[WHO].ledger if c.predicate == "questioned_about"], seed
    assert checked >= len(SEEDS)
    # a refused interview (he is in no town the investigator is in: in it, they would call on him) asked nobody and deposits nothing
    w, d, rid = _built(0, at_town=False)
    for t in w.tenures:
        if t.subject == WHO and t.kind == "contain" and t.until is None:
            t.until = w.tick
    w.rungs["elsewhere"] = Rung("elsewhere", "settlement")
    w.add_tenure(Tenure("t_away", WHO, "elsewhere", "contain", w.tick))
    assert [e.kind for e in S.step(w, d, _interview(rid, "calm"))] == ["interview.refused"]
    assert not [c for c in w.persons[WHO].ledger if c.predicate == "questioned_about"]
    # a refused interview with the man CO-PRESENT (he witnesses the refusal; the asker is a cohort, refused at `individual`) still asked nobody: the deposit's refusal guard
    w, d, rid = _built(0)
    w.persons[ASKER].weight = 2
    assert [e.kind for e in S.step(w, d, _interview(rid, "calm"))] == ["interview.refused"]
    assert any(c.predicate == "seen" and c.value.who == ASKER and c.when == w.tick for c in w.persons[WHO].ledger), "he must witness the refusal, or the guard is not reached"
    assert not [c for c in w.persons[WHO].ledger if c.predicate == "questioned_about"]


def test_press_lowers_regard_one_step_and_calm_does_not():
    engaged = {"calm": 0, "press": 0}
    declined_press = 0
    for seed in SEEDS:
        for q in ("calm", "press"):
            w, d, rid = _built(seed)
            before = stance_toward(w.persons[WHO], ASKER)
            kinds = [e.kind for e in S.step(w, d, _interview(rid, q))]
            after = stance_toward(w.persons[WHO], ASKER)
            if kinds[0] == "interview.declined":                   # he engaged no one: nothing is written either way
                assert after == before, (seed, q)
                declined_press += q == "press"
                continue
            engaged[q] += 1
            assert after == before - (1.0 if q == "press" else 0.0), (seed, q, before, after)
    assert engaged["calm"] >= 1 and engaged["press"] >= 1, (engaged, declined_press)
