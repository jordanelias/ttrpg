"""v10 CR-30: `Person.heritage` -- descent as a read-off field, and the `marks` term's carrier.

FALSIFIER (the plan's): a hand-built world where an actor of `heritage: southern_einhir` acts before a co-located
witness -- the witness's `seen` claim reads `marks == ("southern_einhir",)` and `who == actor`; an unauthored
actor's reads `()`. PLANTED FAILURE: `_term_marks` returning `()` reddens the first assertion (run below, and
`test_the_planted_failure_...` shows the observation the assertion makes).

ALSO: a cast row naming an unrostered heritage is refused; a play-time write is refused by the gate; the exporter
refuses an `engages:` value that is not a `concerns:` key; the authored values are canon's two descents and the
rows whose own text states a birthplace -- and silence is `None`.

THE CONTROL (a) and the mover (b) are measured with `build_realm(0)` twice over two seasons and recorded in the
CR-30 commit body, not asserted here: an event list is no pin (CLAUDE.md §0.1 pt 5).
"""
import pytest

from engine.season.data import cast
from engine.season.data.matrix import matrix_row
from engine.season.data.rosters import SEEN_PREDICATE
from engine.season.gaps import Unspecified
from engine.season.loop.driver import mint_token
from engine.season.state.gate import WriteClass
from engine.season.state.world import Step
from .test_in12_conceal import DUKE, WATCHER, _convene, _witness, _world

SOUTH = "southern_einhir"


def _seen_marks(heritage):
    """The `(marks, who)` of the one `seen` claim `WATCHER` holds after `DUKE` convenes at the place they share."""
    w, d = _world()
    w.persons[DUKE].heritage = heritage
    out, _e = _convene(w, d)
    _witness(w, d, out)
    seen = [c.value for c in w.persons[WATCHER].ledger if c.predicate == SEEN_PREDICATE]
    assert len(seen) == 1, f"the co-located witness holds {len(seen)} `seen` claims: the comparison is vacuous"
    return seen[0].marks, seen[0].who


# ======================================================================================
# THE FALSIFIER
# ======================================================================================

def test_a_co_located_witness_sees_the_actors_heritage_true_beside_who():
    # CR-32 (B21c.01): the heritage first, then the posts a witness sees on the actor; the probe Duke holds the title `Duke` through `off_duke`
    assert _seen_marks(SOUTH) == ((SOUTH, "Duke"), DUKE)
    assert _seen_marks("altonian") == (("altonian", "Duke"), DUKE)


def test_an_unauthored_actor_reads_nothing_describable():
    assert _seen_marks(None) == (("Duke",), DUKE), "no heritage: the posts alone (CR-32), `()` where he holds none"


# ======================================================================================
# THE ROSTER, THE READER AND THE GATE
# ======================================================================================

_CASES_THE_EXPORTER_REFUSES_AN_ENGAGEMENT_THAT_IS_NO_CONCERN_OR_NO_MEMBER = [{SOUTH: "narnia"}, {"martian": "einhir"}]


def _check_the_exporter_refuses_an_engagement_that_is_no_concern_or_no_member(monkeypatch, engages):
    import sys
    sys.path.insert(0, "tools")
    import export_descriptors as ed
    real = ed.ci_common.load_yaml

    def planted(path, default=None):
        reg = real(path, default=default)
        reg["heritage_roster"]["engages"] = engages
        return reg
    monkeypatch.setattr(ed.ci_common, "load_yaml", planted)
    with pytest.raises(SystemExit):
        ed.build()


_CASES_A_CAST_ROW_NAMING_AN_UNROSTERED_HERITAGE_IS_REFUSED = ["martian", "Southern_Einhir", "", 3, ["altonian"], True]


def _check_a_cast_row_naming_an_unrostered_heritage_is_refused(raw):
    with pytest.raises(Unspecified):
        cast.heritage_of({"id": "X", "heritage": raw})


def test_an_unrostered_heritage_is_refused_by_the_exporter_and_the_cast_reader(monkeypatch):
    """An unrostered heritage or engagement is refused by exporter and cast reader."""
    cases = []
    cases += [(f"the_exporter_refuses_an_engagement_that_is_no_concern_or_no_member {c!r}", lambda m, sub, c=c: _check_the_exporter_refuses_an_engagement_that_is_no_concern_or_no_member(monkeypatch=m, engages=c)) for c in _CASES_THE_EXPORTER_REFUSES_AN_ENGAGEMENT_THAT_IS_NO_CONCERN_OR_NO_MEMBER]
    cases += [(f"a_cast_row_naming_an_unrostered_heritage_is_refused {c!r}", lambda m, sub, c=c: _check_a_cast_row_naming_an_unrostered_heritage_is_refused(raw=c)) for c in _CASES_A_CAST_ROW_NAMING_AN_UNROSTERED_HERITAGE_IS_REFUSED]
    failures = []
    for n, (label, case) in enumerate(cases):
        try:
            sub = None
            with monkeypatch.context() as m:
                case(m, sub)
        except (Exception, SystemExit, pytest.fail.Exception) as e:
            failures.append(f"{label}: {type(e).__name__}: {e}")
    assert not failures, failures


def test_no_row_no_key_and_null_are_unauthored():
    assert cast.heritage_of({}) is None and cast.heritage_of({"id": "X"}) is None
    assert cast.heritage_of({"id": "X", "heritage": None}) is None
    assert cast.heritage_of({"id": "X", "heritage": "altonian"}) == "altonian"


def test_the_carrier_has_no_matrix_row_and_the_gate_refuses_a_write():
    with pytest.raises(Unspecified):
        matrix_row("Person", "heritage")
    w, _d = _world()
    w.persons[DUKE].heritage = SOUTH
    w.step = Step.RESOLVE
    with pytest.raises(Unspecified):
        w.write("heritage", mint_token(w, WriteClass.ACTS),
                lambda: setattr(w.persons[DUKE], "heritage", "altonian"),
                record_kind="Person", fieldname="heritage", driver="Act")
    assert w.persons[DUKE].heritage == SOUTH, "the refused write landed"


# ======================================================================================
# THE VALUES: canon first, then a row's own stated birthplace; silence is None
# ======================================================================================

#: `{case id: heritage}` -- the whole authored set, pinned so a value added without a ground reddens here.
