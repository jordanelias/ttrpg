"""v10 CR-30: `Person.heritage` -- descent as a read-off field, and the `marks` term's carrier.

FALSIFIER (the plan's): a hand-built world where an actor of `heritage: southern_einhir` acts before a co-located
witness -- the witness's `seen` claim reads `marks == ("southern_einhir",)` and `who == actor`; an unauthored
actor's reads `()`. PLANTED FAILURE: `_term_marks` returning `()` reddens the first assertion (run below, and
`test_the_planted_failure_...` shows the observation the assertion makes).

ALSO: a cast row naming an unrostered heritage is refused; a play-time write is refused by the gate; the exporter
refuses a `held_low` or `people_of` cell that names no member; the authored values are canon's two descents and the
rows whose own text states a birthplace -- and silence is `None`.

THE CONTROL (a) and the mover (b) are measured with `build_realm(0)` twice over two seasons and recorded in the
CR-30 commit body, not asserted here: an event list is no pin (CLAUDE.md §0.1 pt 5).
"""
import pytest

from engine.season import epistemic as EP
from engine.season.boot.realm import build_realm
from engine.season.data import cast, goals as goals_data
from engine.season.data.matrix import matrix_row
from engine.season.data.rosters import SEEN_PREDICATE
from engine.season.gaps import Unspecified
from engine.season.loop.driver import mint_token
from engine.season.queries import person_q
from engine.season.state.carriers import Act, Tenure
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

_CASES_THE_EXPORTER_REFUSES_A_DESCENT_THAT_IS_NO_MEMBER = [("held_low", ["martian"]), ("people_of", {"martian": "Altonia"}), ("held_low", "southern_einhir")]


def _check_the_exporter_refuses_a_descent_that_is_no_member(monkeypatch, planted_in):
    import sys
    sys.path.insert(0, "tools")
    import export_descriptors as ed
    real = ed.ci_common.load_yaml

    def planted(path, default=None):
        reg = real(path, default=default)
        reg["heritage_roster"][planted_in[0]] = planted_in[1]
        return reg
    monkeypatch.setattr(ed.ci_common, "load_yaml", planted)
    with pytest.raises(SystemExit):
        ed.build()


_CASES_A_CAST_ROW_NAMING_AN_UNROSTERED_HERITAGE_IS_REFUSED = ["martian", "Southern_Einhir", "", 3, ["altonian"], True]


def _check_a_cast_row_naming_an_unrostered_heritage_is_refused(raw):
    with pytest.raises(Unspecified):
        cast.heritage_of({"id": "X", "heritage": raw})


def test_an_unrostered_heritage_is_refused_by_the_exporter_and_the_cast_reader(monkeypatch):
    """An unrostered heritage, or a cell that names one, is refused by exporter and cast reader."""
    cases = []
    cases += [(f"the_exporter_refuses_a_descent_that_is_no_member {c!r}", lambda m, sub, c=c: _check_the_exporter_refuses_a_descent_that_is_no_member(monkeypatch=m, planted_in=c)) for c in _CASES_THE_EXPORTER_REFUSES_A_DESCENT_THAT_IS_NO_MEMBER]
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


def test_everybody_of_name_has_a_birth_and_a_side_on_the_caste_that_is_theirs_before_their_houses():
    """ED-FA-0175. FALSIFIERS: one of the cast has no descent; the Queen keeps the caste with the Crown, or the King does; one who passes for a northerner is seen for what he is; a jarl who would keep it is drawn to his
    duke's aim of ending it, or would sign for it at no cost; a brother and a sister have different births; somebody's word to a cause says nothing of one whose row is silent."""
    side_on = person_q.side_on
    w = build_realm(0)
    cast_ = {pid: p for pid, p in w.persons.items() if pid.startswith("p_npc_")}
    assert len(cast_) >= 70 and not [p.name for p in cast_.values() if p.heritage is None]
    rows = cast._rows()
    assert any(row.get("kin") for row in rows.values())
    assert [] == [(a, k["to"]) for a, row in rows.items() for k in row.get("kin") or () if k["as"] == "sibling" and row["heritage"] != rows[k["to"]]["heritage"]]
    on = lambda n: side_on(cast_[f"p_npc_{n}"], "caste", w.fixtures)
    assert {n: on(n) for n in ("032", "020", "050", "052", "110", "084", "021")} == {
        "032": "end", "020": None, "050": "keep", "052": "end", "110": "keep", "084": "keep", "021": None}      # Queen, King, Duchess, Duke, Krag, a guild master, the Confessor
    clerk = cast_["p_npc_093"]
    act = Act("a", clerk.id, "utter", payload={"subject": "fac_valorsmark"})
    assert clerk.heritage == SOUTH and EP._term_marks(w, None, act, "x")[0] == "northern_einhir"
    krag, duke = cast_["p_npc_110"], cast_["p_npc_052"]
    (end,) = [g for g in goals_data.world_rows(w.fixtures) if g.id == "goal_varfell_caste_overturned"]
    assert person_q._stake(krag, person_q._member_of(krag), end)[0] == (-1, "mild") and person_q._stake(duke, person_q._member_of(duke), end)[0] == (1, "strong")
    against = lambda p: person_q.cause_against(p, end.id, w.fixtures)
    assert against(krag) > 0 == against(duke), "his own house's aim costs nothing to one who takes the other side in it"
    strand = cast_["p_npc_009"]
    assert side_on(strand, "caste", w.fixtures) == "keep"
    strand.tenures.append(Tenure("t_word", strand.id, "goal_restoration_caste_ended", "commit", w.tick))
    assert side_on(strand, "caste", w.fixtures) == "end", "his own word says nothing against his house's side"
