"""B37p.02 -- harm to a man's kin weighs on him as harm to himself (CP-T10-09, AM-F-03).

`queries/person_q.py::_bond`'s kin arm (`Fixtures kin_bond`, H-942) reads a live `kin` Tenure of the judge's naming the deed's patient (B37p.01's
edge), beside the `bond:kin` claim it already read: one term. Game state: a real killing through the fold and WITNESS (`tiny_world`), the
bystander's ledger judged as a kinsman of the dead (a live `kin` edge) and as a stranger.
"""
from __future__ import annotations

import copy

import pytest

from ..data.rosters import FELLED, UNTOUCHED
from ..queries import person_q as PQ
from ..state.carriers import Tenure
from .test_cp_t03_02_band_ending_and_body import ACTOR, BYSTANDER, SUBJECT, _fight


def _with_kin(p, to, until=None):
    q = copy.deepcopy(p)
    q.tenures.append(Tenure(f"t_kin_{q.id}_{to}", q.id, to, "kin", since=0, until=until, payload="sibling"))
    return q


@pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this test reads what a bystander deposits
def test_killing_his_sibling_weighs_as_harm_to_him():
    w, out, _ = _fight(UNTOUCHED, FELLED)
    assert "person.died" in [e.kind for e in out] and SUBJECT not in w.persons
    seen = w.persons[BYSTANDER]
    seen.pursuits = {"justice": 3.0}
    assert PQ.stance_toward(seen, SUBJECT) == 0                       # setup: no stored stance, so only the kin term can move `a`
    b = _with_kin(seen, SUBJECT)                                      # B: the dead man's sibling
    c = copy.deepcopy(seen)                                           # C: same pursuits, no kin edge
    d = _with_kin(seen, "p_elsewhere")                                # D: kin, but not of the dead
    released = _with_kin(seen, SUBJECT, until=-1)                     # B after a `release` before the killing: the edge is closed

    def read(p, fx):
        return PQ.regard(p, ACTOR, fx), PQ.grievance_against(p, ACTOR, fx).deeds

    shipped, control = w.fixtures, w.fixtures.sweep("kin_bond", 0.0)
    assert shipped.get("kin_bond") > 0                                # drafted and on
    stranger = read(c, control)
    assert stranger[0] < 0 and stranger[1] > 0, stranger              # the stranger condemns the killer by the stance ratio
    assert read(b, control)[1] == stranger[1] and read(b, control)[0] < stranger[0] - 10      # ED-IN-0606: the edge weighs on what B FEELS whatever `kin_bond` is, which goes on moving the grievance alone
    assert read(c, shipped) == read(d, shipped) == stranger and read(released, shipped)[1] == stranger[1]   # C, a kinsman of another, a released edge: no greater grievance (one's kin once is mourned still, ED-IN-0606)
    r, g = read(b, shipped)
    assert r < stranger[0] and g > stranger[1], ((r, g), stranger)    # B's regard of his brother's killer falls further than a stranger's

    full = shipped.sweep("kin_bond", 1.0)                             # AM-F-03's `a = 1`: the deed weighs as one done to B himself
    checked = 0
    for lean in (-0.7, 0.7):
        assert PQ._bond(b, SUBJECT, lean, kin_bond=full.get("kin_bond")) == PQ._bond(b, b.id, lean), lean
        assert PQ._bond(c, SUBJECT, lean, kin_bond=full.get("kin_bond")) == PQ._bond(c, SUBJECT, lean), lean
        checked += 1
    assert checked == 2
    assert read(b, full)[0] < r                                       # and more so than at the shipped half
