"""R04.c2d B37p.04 / B37p.05 (CP-T10-04): the wounded mend. `tend` heals a SHARE of the headroom to the person's own ceiling; the bodies pass mends a named person
a `recovery_step` a season, to his ceiling and no further. Each is asked of the real fold and the real MATTER barrier."""
from __future__ import annotations

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from .test_cp_t03_07_body_ceiling import _tended


@pytest.mark.flat_fold
def test_tend_heals_a_share_of_the_headroom_to_the_ceiling_never_past_it():
    assert _tended(DEFAULT_FIXTURES.get("condition_scale")).body == 625           # 250 + 0.5 x 750
    marked = _tended(799)
    assert marked.body == 524 and marked.body < 799, "a marked man is healed a share of HIS headroom (250 + 0.5 x 549), not toward `condition_scale`"


# R04.c2d B37p.05: the named person's mend.
def _mended(body, ceiling, seasons=1, **sweeps):
    from ..boot.realm import build_realm
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import SeasonDriver, mint_token
    w = build_realm(0)
    w.fixtures = w.fixtures.sweep("illness_rate", 0.0).sweep("age_step", 0.0)      # the mend alone: no spell strikes (B37.10 ships natural death on)
    for key, value in sweeps.items():
        w.fixtures = w.fixtures.sweep(key, value)
    pid = next(p for p, q in sorted(w.persons.items()) if not q.is_cohort)
    w.persons[pid].body_ceiling, w.persons[pid].body = ceiling, body
    evs = []
    for _ in range(seasons):
        d = SeasonDriver(w)
        w.step = Step.MATTER
        evs += d.matter(mint_token(w, WriteClass.MATTER), [])
        w.tick += 1
    return w, pid, evs


def test_a_named_person_mends_a_recovery_step_a_season_to_his_own_ceiling():
    w, pid, evs = _mended(450, 1000)
    step = w.fixtures.get("recovery_step")
    assert w.persons[pid].body == 450 + step, "a wounded named person gained no recovery_step"
    # the rise crosses `limited` (500) upward once, and the crossing cites the mend's own write
    mend = next(e for e in evs if e.kind == "body.changed" and any(c.subject == pid for c in e.changes))
    assert [e for e in evs if e.kind == "condition.band_crossed" and e.causes == [mend.id]], "the mend across a floor is silent"
    w2, pid2, _ = _mended(790, 799, seasons=3)
    assert w2.persons[pid2].body == 799, "a marked man healed past his mark"
    w3, pid3, _ = _mended(450, 1000, body_mend=False)
    assert w3.persons[pid3].body == 450, "body_mend False is the control: no one mends"


def test_the_mend_is_news_a_witnessed_claim_of_the_wound_is_superseded():
    w, pid, evs = _mended(450, 1000)
    wrote = [e for e in evs if e.kind == "body.changed" and any(c.subject == pid for c in e.changes)]
    assert wrote and any((o.subject, o.predicate, o.value) == (pid, "body", 500) for e in wrote for o in e.observed), \
        "the rising write carries no (pid, 'body', v) Observation"


@pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this test reads what a bystander deposits
def test_a_witnessed_mend_at_matter_clears_a_believed_wound():
    """The tender believes a man fifty short of whole (a (B, "body", 950) claim); MATTER's mend takes him to 1000, WITNESS deposits the write's Observation, and the tender no
    longer believes him wounded. Control: with `body_mend` off the belief stands."""
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import mint_token
    from ..queries import world_q
    from .test_cp_t03_08_tend_on_the_wounded import A, B, _believe
    from .test_in12_step9 import _world
    for mend, believes in ((True, False), (False, True)):
        w, d = _world()
        w.fixtures = w.fixtures.sweep("illness_rate", 0.0).sweep("age_step", 0.0).sweep("body_mend", mend)
        scale = w.fixtures.get("condition_scale")
        w.persons[B].body = scale - 50
        _believe(w, A, B, scale - 50)
        assert B in world_q.wounded_with(w, w.persons[A]), "setup: the tender believes him wounded"
        w.step = Step.MATTER
        out = d.matter(mint_token(w, WriteClass.MATTER), [])
        w.step = Step.WITNESS
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        assert (B in world_q.wounded_with(w, w.persons[A])) is believes, (mend, w.persons[B].body)
