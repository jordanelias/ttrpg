"""B27.12 -- A SITTING THAT CANNOT DECIDE LEAVES A `voided` STAGE (a mistrial); THE THREE BANDS RE-READ (VERD R-19-06, R-19-07, edits 1-3).

Asked of the real fold and the real effects. Two worlds: the hand-built `tiny_world` (`test_u7_remit.py`: the Duke `p_high` on `off_duke`, `p_mid` the party) for the bands and for the refusal path, where a Date is
planted at the Duke's venue `D`; and `build_hearing`'s, where the sitting is the real one (the accuser's `determine`, his seat the magistrate's) and the case file carries the filed items a forgery strikes.
"""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from ..loop import effects_information as EI
from ..queries import world_q
from ..queries.inputs import is_dismissed, is_failed, is_voided
from ..state.carriers import Act, Said
from .test_u7_remit import DUKE, JUDGE, OUTSIDER, PARTY, SEAT, TREASURY, _act, _determine, _fold, _kinds, _open, _ready, _world

pytestmark = pytest.mark.flat_fold


def _plant_sitting(w, date="d_sit"):
    """A sitting of the Duke's venue that has fired: a Date at `D`, due now, and the party's docket item filled into it (what CALENDAR and `open_case` leave, as `build_hearing` builds it)."""
    w.dates[date] = {"id": date, "venue": TREASURY, "holder": SEAT, "due_at": w.tick, "fired": True}
    (item,) = world_q.docketed(w, PARTY)
    item["date"] = date


def _voided(w, case):
    return [st for st in w.records[case].stages if is_voided(st)]


def test_planted_bands_open_partial_and_dismiss():
    """SC-P6's gate, re-run on the ladder: a planted `Success` opens the disposal (graded `Success`), a planted `Partial` opens it graded `Partial`, a planted `Failure` opens nothing and dismisses at the
    shipped `ballots` 1 (`matter.dismissed`, the matter off the docket). No band writes a `voided` stage: a sitting that could decide is not a mistrial."""
    failures = []
    for band, opens, degree in (("Success", True, "Success"), ("Partial", True, "Partial"), ("Failure", False, None)):
        w, d = _ready("determine", **JUDGE)
        EI._eff_determine(w, _determine("dt"), SimpleNamespace(degree=band, result={})).apply()
        edge = [t for t in w.tenures if t.kind == "oblige" and t.subject == PARTY and t.live]
        case = world_q.case_file_of(w, w.docket[0])
        stages = w.records[case].stages
        got = (bool(edge), edge[0].degree if edge else None, world_q.docketed(w, PARTY), any(is_dismissed(st) for st in stages), any(is_voided(st) for st in stages))
        if got != (opens, degree, [], not opens, False):
            failures.append((band, got))
    assert not failures, failures


def test_a_quorumless_sitting_is_voided_by_the_next_convene_and_the_matter_stays_docketed():
    """A bench with its quorum removed (`bench_quorum` 2, the bench one man): the `determine` is refused at `quorum` and WRITES NOTHING (no `voided` stage yet); the Duke's next `convene` of the venue
    appends ONE `(tick, "voided", "quorum", the refused act)` to the case file, earning `matter.voided` beside `date.scheduled`, and the matter is still docketed. A second convening marks it no
    more. Restoring the quorum lets the next sitting determine it, and a convening after a decided sitting writes no stage (the falsifier: a `voided` on a determined matter). CONTROLS: a refusal at the
    `docket` clause is no mistrial (`void_cause` answers nothing), one at the `bench` clause is."""
    w, d = _ready("determine", bench_quorum=2)
    _plant_sitting(w)
    case = world_q.case_file_for(w, PARTY)
    refused = _fold(w, d, _determine("dt"))
    assert _kinds(refused) == ["determine.refused"] and world_q.void_cause(refused[0]) == "quorum"
    assert _voided(w, case) == [] and len(world_q.docketed(w, PARTY)) == 1                    # a refused act writes nothing
    w.tick += 1          # v19 COURT: a court is called for what waits, and a matter waits again once its court's days are over
    out = _fold(w, d, _act("cv", "convene", subject=TREASURY, when=w.tick + 1))
    assert sorted(_kinds(out)) == ["date.scheduled", "matter.voided"], _kinds(out)
    assert _voided(w, case) == [(w.tick, "voided", "quorum", "dt")] and len(world_q.docketed(w, PARTY)) == 1
    assert [s for e in out if e.kind == "matter.voided" for s in (c.subject for c in e.changes)] == [case]
    assert _kinds(_fold(w, d, _act("cv2", "convene", subject=TREASURY, when=w.tick + 1))) == ["convene.refused"] and len(_voided(w, case)) == 1
    w.fixtures = w.fixtures.sweep("bench_quorum", 1)
    assert _kinds(_fold(w, d, _determine("dt2"))) == ["matter.determined"] and world_q.docketed(w, PARTY) == []
    _fold(w, d, _act("cv3", "convene", subject=TREASURY, when=w.tick + 2))
    assert len(_voided(w, case)) == 1                                                         # the decided sitting is not voided, by the next convening or by any
    nothing = _fold(*_world(), _determine("none"))
    assert _kinds(nothing) == ["determine.refused"] and world_q.void_cause(nothing[0]) is None
    w2, d2 = _world()
    w2.docket.append({"date": None, "matter": OUTSIDER})
    assert world_q.void_cause(_fold(w2, d2, _determine("far", subject=OUTSIDER))[0]) == "bench"


def test_a_sitting_with_nothing_left_standing_for_the_bearer_is_voided_and_the_matter_stays_docketed():
    """The host's write (VERD edit 3) on `build_hearing`'s real sitting: the accuser's `determine`, the case file carrying two filed `for` items of one forger's origin (a Record and a claim) and an `answered`
    stage naming the Record forged at a drawn band. Only an `Overwhelming` impeachment strikes the origin entire: at `Failure`, `Partial` and `Success` no `voided` stage is ever written. At `Overwhelming`
    the stage `(tick, "voided", "struck", the determining act)` is written on a share of seeds strictly between 0 and 1 (a sitting that enters an item of the bearer's own keeps one standing, so the side
    is not struck entire), and WHENEVER it is written no Tenure opens, no failed ballot is counted (the matter is not dismissed) and the matter is still docketed, at whatever band the sitting's draw fell.
    FALSIFIER: a `voided` stage on a matter the same sitting determined or dismissed."""
    from ..harness import governance_spine as G
    from .test_sc_hearing_admission import hearing, records_of
    from .test_sc_hearing_evidence import CELL

    seen, checked = {band: 0 for band in ("Failure", "Partial", "Success", "Overwhelming")}, 0
    for band, seeds in (("Failure", range(6)), ("Partial", range(6)), ("Success", range(6)), ("Overwhelming", range(20))):
        for seed in seeds:
            w, d, case = hearing(seed, "case_file")
            n = len(w.records[case].stages)
            w.records[case].stages.extend([(1, "filed", "for", "fact", records_of(w, G.ACCUSER)[0], 1.0, "o_forger", "a0"), (1, "filed", "for", "fact", Said(G.ACCUSER, CELL, 3, 100), 1.0, "o_forger", "a0"),
                                           (1, "answered", n, band, True, "a1")])
            held = len(w.tenures)
            out = _fold(w, d, Act(id="dt", actor=G.ACCUSER, verb="determine", via=G.ACCUSER_SEAT, payload={"subject": G.ACCUSED}))
            stages = w.records[case].stages[n + 3:]
            voided = any(is_voided(st) for st in stages)
            assert voided == ("matter.voided" in _kinds(out)), (band, seed, _kinds(out))
            if voided:
                assert [st for st in stages if is_voided(st)] == [(w.tick, "voided", "struck", "dt")] and band == "Overwhelming", (band, seed, stages)
                assert len(w.tenures) == held and not any(is_failed(st) or is_dismissed(st) for st in stages) and len(world_q.docketed(w, G.ACCUSED)) == 1, (band, seed, stages)
            seen[band] += voided
            checked += 1
    assert checked == 38 and seen["Failure"] == seen["Partial"] == seen["Success"] == 0 and 0 < seen["Overwhelming"] < 20, seen
