"""CR-107 (the loader), B11F1.03: a settlement may hold several cohorts, told apart by an optional `label:`, each with its own
`heritage:` and `conviction:`, and the ceiling is the SUM of a rung's cohort weights against `capacity`. This file asks of the real
loader (`cohort_rows`, `seat_cohorts`) and the real readers (`world_q.commensurate`, `witness._credit`) what a planted world reads.

(1) two cohorts of opposed creeds in one settlement: `commensurate` reads -1 and a telling between them lands discounted; the
    same teller to a cohort of his own creed is credited.
(2) a summed weight over `capacity` is refused at seating, each row alone fitting.
(3) two rows on one `(rung, label)` are refused; a row with no new key mints today's id and a world of the same hash; a label
    that is not one word, a heritage that is no member, a creed that is no affiliation and a `faction:` key (CR-107b, HELD) refuse.
(5) rename every label: the readings are the same (no label is branched on).
(4), "a `faction:` row mints exactly one `commit` Tenure", is CR-107b's and is not written while it is HELD.

B11F1.04, the shipped rows: the realm seats one cohort per `cohorts.yaml` row, each carrying its row's heritage and creeds, and no
rung's summed weight is over `capacity`. The counts are read from the file, never a literal.

B11F1.05, the Schoenland heritage engages Altonia (CR-107; v11 part 16 head item 4): `heritage_regard` reads a planted hearer who
believes a teller `schoenlander`, and the shipped S-037 cohort's own engaged creed still reads 1.
"""

from __future__ import annotations

import pytest

from ..boot.realm import COHORT_PREFIX, build_realm, cohort_rows, seat_cohorts
from ..gaps import Forbidden, Unspecified
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import SEEN_PREDICATE, STANCE_MAX
from ..epistemic import Seen
from ..harness import probes as P
from ..loop import witness as WIT
from ..queries import person_q, world_q
from ..state.carriers import Claim, Person, Site

ORTHODOX, REVIVAL = {"solmund_orthodoxy": 5}, {"einhir_restoration": 5}
GAIN, CEILING, TOLD = 0.5, 100, 50           # the telling lands below the ceiling, so a credit can raise it


def _housed(n: int):
    """`tiny_world` with `n` dwellings under `S`, so `capacity(w, "S")` is `n` (the floor is 1)."""
    w = P.tiny_world()
    for i in range(n):
        w.sites[f"s_dw_{i}"] = Site(f"s_dw_{i}", "S", world_q.DWELLING_KIND, condition=w.fixtures.get("condition_scale"))
    assert world_q.capacity(w, "S") == n
    return w


def _rows(a: str, b: str, c: str) -> list:
    """Three cohorts at `S`, weight 2 each: `a` orthodox, `b` revivalist, `c` orthodox again."""
    return [{"rung": "S", "weight": 2, "label": a, "conviction": ORTHODOX},
            {"rung": "S", "weight": 2, "label": b, "conviction": REVIVAL},
            {"rung": "S", "weight": 2, "label": c, "conviction": ORTHODOX}]


def _told_to(w, hearer: str, teller: str) -> int:
    claim = Claim("c_told", hearer, "Hh", "stores:grain", 8, 0, "told", TOLD, "own")
    return WIT._credit(w, claim, hearer, teller, GAIN, CEILING).confidence


def _readings(a: str, b: str, c: str) -> dict:
    w = _housed(6)
    before = world_q.population(w, "S")
    ia, ib, ic = seat_cohorts(w, cohort_rows_of(_rows(a, b, c)))
    return {"ids": (ia, ib, ic), "strain": world_q.commensurate(w, ia, ib), "kin": world_q.commensurate(w, ia, ic),
            "against": _told_to(w, ib, ia), "with": _told_to(w, ic, ia), "pop": world_q.population(w, "S") - before}


def cohort_rows_of(rows: list) -> list:
    """The loader's own reading of planted rows: `cohort_rows` takes text, so the rows go through YAML's flow form."""
    import json
    return cohort_rows("cohorts: " + json.dumps(rows))


def test_cr107_1_cohorts_of_opposed_creeds_discount_each_other_and_a_shared_creed_does_not():
    r = _readings("orthodox", "revival", "devout")
    assert r["strain"] == -1 and r["kin"] == 1, r
    assert r["against"] == TOLD * (1 - GAIN) and r["with"] > TOLD, r          # 25 against the opposed creed, 75 with the shared one
    assert r["pop"] == 6, "the three cohorts are one settlement's population, on top of whoever lived there"


def test_cr107_2_a_summed_weight_over_capacity_is_refused_though_each_row_fits():
    rows = [{"rung": "S", "weight": 2, "label": "a"}, {"rung": "S", "weight": 3, "label": "b"}]
    w = _housed(4)
    assert all(r["weight"] <= world_q.capacity(w, "S") for r in rows), "each row alone must fit, or this tests the old check"
    with pytest.raises(Forbidden):
        seat_cohorts(w, cohort_rows_of(rows))
    ok = _housed(5)
    assert len(seat_cohorts(ok, cohort_rows_of(rows))) == 2 # at capacity, not over


def test_cr107_3_one_rung_and_label_once_and_a_row_with_no_new_key_is_todays_row():
    for text in ("cohorts:\n- {rung: S, weight: 2, label: a}\n- {rung: S, weight: 2, label: a}\n",
                 "cohorts:\n- {rung: S, weight: 2}\n- {rung: S, weight: 2}\n"):
        with pytest.raises(Unspecified):
            cohort_rows(text)
    assert len(cohort_rows("cohorts:\n- {rung: S, weight: 2}\n- {rung: S, weight: 2, label: a}\n- {rung: S, weight: 2, label: b}\n")) == 3
    # the old row: today's id, and nothing the new keys would add; null new keys are the same row
    old, nulls = _housed(2), _housed(2)
    (pid,) = seat_cohorts(old, cohort_rows("cohorts:\n- {rung: S, weight: 2}\n"))
    (pid2,) = seat_cohorts(nulls, cohort_rows("cohorts:\n- {rung: S, weight: 2, label: null, heritage: null, conviction: {}}\n"))
    assert pid == pid2 == f"{COHORT_PREFIX}S" and old.persons[pid].heritage is None and old.persons[pid].conviction == {}
    assert old.content_hash() == nulls.content_hash()
    # a labelled row's id carries the label, and heritage and conviction land on the Person
    w = _housed(2)
    (lid,) = seat_cohorts(w, cohort_rows("cohorts:\n- {rung: S, weight: 2, label: guild, heritage: altonian, conviction: {altonian_civics: 4}}\n"))
    assert lid == f"{COHORT_PREFIX}S_guild" and w.persons[lid].heritage == "altonian" and w.persons[lid].conviction == {"altonian_civics": 4}
    for bad in ("label: two words", "label: ''", "label: 7", "heritage: martian", "conviction: {no_such_creed: 3}",
                "conviction: {solmund_orthodoxy: 9}", "faction: Church of Solmund"):
        with pytest.raises((Unspecified, Forbidden)):
            cohort_rows("cohorts:\n- {rung: S, weight: 2, %s}\n" % bad)


def test_cr107_5_renaming_every_label_changes_no_reading():
    a, b = _readings("orthodox", "revival", "devout"), _readings("x1", "y2", "z3")
    assert a["ids"] != b["ids"] and all(i.startswith(COHORT_PREFIX + "S_") for i in a["ids"] + b["ids"])
    assert {k: v for k, v in a.items() if k != "ids"} == {k: v for k, v in b.items() if k != "ids"}


def test_cr107_the_shipped_rows_seat_one_cohort_per_row_and_none_over_capacity():
    rows = cohort_rows()
    assert len({r["rung"] for r in rows}) < len(rows), "no settlement holds more than one row: the shipped file is not several cohorts a settlement"
    assert all(r.get("heritage") and r.get("conviction") for r in rows), "a shipped row carries no descent or no creeds"
    assert not any("faction" in r for r in rows), "a shipped row carries `faction:` (CR-107b, HELD)"
    w = build_realm(0)
    seated = {pid: p for pid, p in w.persons.items() if p.is_cohort and not pid.startswith(COHORT_PREFIX + "guard_")}
    ids = [f"{COHORT_PREFIX}{r['rung']}" + (f"_{r['label']}" if r.get("label") else "") for r in rows]
    assert len(seated) == len(rows) and set(seated) == set(ids), "the realm's cohorts are not the file's rows"
    held = {}
    for r, pid in zip(rows, ids):
        assert (seated[pid].heritage, seated[pid].conviction, seated[pid].weight) == (r["heritage"], r["conviction"], r["weight"]), pid
        held[r["rung"]] = held.get(r["rung"], 0) + r["weight"]
    assert len(held) >= 1 and all(held[rung] <= world_q.capacity(w, rung) for rung in held), "a rung's summed cohort weight is over capacity"


def _regard_of_believed(heritage: str, civics: int, einhir: int) -> float:
    """`heritage_regard` of a hearer holding the given creeds who SAW a teller marked `heritage` (the reader's own input)."""
    p = Person("h", conviction={"altonian_civics": civics, "einhir_restoration": einhir})
    p.ledger.append(Claim("c_seen", "h", "Hh", SEEN_PREDICATE, Seen(stratum="speech", marks=(heritage,), who="x"), 1, "firsthand", 100, "own"))
    return person_q.heritage_regard(p, "x", DEFAULT_FIXTURES.sweep("heritage_gain", 1.0))


def test_cr107_the_schoenland_cohort_engages_altonian_civics():
    # a believed schoenlander colours regard through the hearer's altonian_civics, as an altonian does, and not through his einhir creed
    assert _regard_of_believed("schoenlander", 5, 0) == STANCE_MAX == _regard_of_believed("altonian", 5, 0)
    assert _regard_of_believed("schoenlander", 0, 5) == -STANCE_MAX
    # the control: the other four heritages read as they did (southern_einhir -> einhir, altonian -> altonia, northern and central none)
    assert _regard_of_believed("southern_einhir", 0, 5) == STANCE_MAX and _regard_of_believed("southern_einhir", 5, 0) == -STANCE_MAX
    assert _regard_of_believed("northern_einhir", 5, 5) == _regard_of_believed("central_einhir", 0, 0) == 0.0
    # the falsifier: the shipped S-037 cohort's engaged creed still reads 1 (the cohort holds the key the cell now engages)
    (row,) = [r for r in cohort_rows() if r["rung"] == "set_s_037"]
    assert row["heritage"] == "schoenlander" and row["conviction"]["altonian_civics"] == 1
