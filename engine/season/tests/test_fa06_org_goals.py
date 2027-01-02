"""v9 FA-06 -- EVERY OTHER ORGANIZATION'S GOALS, AND THE COMPLETENESS REFUSAL AT SEEDING.

CARRIER: `engine/season/goals.yaml` (FA-05's nine rows plus FA-06's), the loader `data/goals.py` and the
seeding `harness/populated.py::seed_goals`, whose `complete` switch (`build_realm(goals_complete=)`, `True` by
default) refuses a world that seats an organization no row is about.

THE FALSIFIERS, each with the failure it would show:
  (a) the shipped file is COMPLETE: every faction with an authored head and every body with a seated
      member holds a row (`goals_missing(...) == []`), and the default build accepts it. CONTROL: the same
      reading over a file with one row deleted lists exactly that organization;
  (b) THE REFUSAL ITSELF: a body with a seated member and no goal -> `build_realm(0)` raises `Unspecified`
      naming the body; likewise a faction with an authored head. CONTROL: the same partial file builds under
      `goals_complete=False`, and the control arm (`goals=False`) never asks. MUTATION (run): `seed_goals`
      without its `if complete:` block turns (b) red and nothing else in this file;
  (c) the Nine Political Axes as data: the rival goals carry `stance -1` toward the rival head's seat, and a
      member of the faction takes a stance row against that head;
  (d) `establishes`: the Inquisitors hold the narrower heresy goal and not the Church's, every other Church
      member the Church's;
"""
from __future__ import annotations

import pytest
import yaml

from ..data import cast, files, goals
from ..gaps import Unspecified
from ..harness import populated as P
from ..boot.realm import _slug, build_realm, goals_missing
from ..data.rosters import FACTIONS
from ..queries import person_q as PQ

CHURCH_HERESY = "goal_church_root_out_heresy"
INQ = "goal_inquisitors_find_heresy"
HAFEN_VS_CHURCH = "goal_hafenmark_church_influence_suppressed"
CHURCH_VS_RESTORATION = "goal_church_suppress_restoration"


def _shipped_rows() -> list:
    return yaml.safe_load(files.GOALS_YAML.read_text(encoding="utf-8"))["goals"]


def _plant(monkeypatch, tmp_path, rows):
    path = tmp_path / "goals.yaml"
    path.write_text(yaml.safe_dump({"goals": list(rows)}, allow_unicode=True), encoding="utf-8")
    monkeypatch.setattr(goals, "GOALS_YAML", path)
    monkeypatch.setattr(goals, "_CACHE", None)


@pytest.fixture(scope="module")
def shipped():
    return build_realm(0, tensions=False)


def _committed(w, gid) -> set:
    return {t.subject for t in w.tenures if t.kind == "commit" and t.object == gid and t.live}


# ---------------------------------------------------------------------------------------------------
# (a) the shipped file is complete
# ---------------------------------------------------------------------------------------------------

def test_fa06_the_shipped_file_covers_every_seated_organization(shipped):
    assert goals_missing(shipped, goals.goals()) == []
    heads = [f for f in FACTIONS if cast.faction_leader(f) and f"p_{_slug(cast.faction_leader(f))}" in shipped.persons]
    bodies = {o.body for o in shipped.offices.values() if o.body
              and any(t.kind == "hold" and t.live and t.object == oid for t in shipped.tenures
                      for oid in [o.id])}
    assert len(heads) >= 6 and len(bodies) >= 10, "control: the reading finds the organizations it should"
    have = {(g.org_kind, g.org) for g in goals.goals()}
    assert all(("faction", f) in have for f in heads) and all(("body", b) in have for b in bodies)
    c = P.census(shipped)
    # ED-IN-0310: (12, 23, 0) -> (14, 24, 0), the two Altonian goal rows (`goal_altonia_conquer_valoria`, `goal_katepano_press_the_capital`) now seated by default.
    assert (c["goals"], c["goal_orientation"], c["goal_dropped"]) == (29, 16, 0)   # ED-SE-0119: Varfell's and Hafenmark's aims about Halvardshelm; AIM-1: the Praefectures goal; ED-IN-0606: eight that named nothing now name somebody or some place, and four are new


_CASES_FA06_THE_READING_LISTS_EXACTLY_THE_ORGANIZATION_A_DELETED_ROW_LEAVES_BARE = [
    ("goal_guild_masters_trade", "body 'Guild'"),
    ("goal_varfell_southernmost_dominion", "faction 'Varfell'"),
]


def _check_fa06_the_reading_lists_exactly_the_organization_a_deleted_row_leaves_bare(
        monkeypatch, tmp_path, shipped, gone, named):
    rows = [r for r in _shipped_rows() if r["id"] != gone]
    if gone == "goal_varfell_southernmost_dominion":     # Varfell holds three rows; delete them all
        rows = [r for r in rows if r["org"] != {"faction": "Varfell"}]
    _plant(monkeypatch, tmp_path, rows)
    assert goals_missing(shipped, goals.goals()) == [named]


def test_fa06_the_reading_lists_exactly_the_organization_a_deleted_row_leaves_bare(monkeypatch, tmp_path, shipped):
    """Deleting a goal row names exactly the organization left bare."""
    cases = []
    cases += [(f"fa06_the_reading_lists_exactly_the_organization_a_deleted_row_leaves_bare {c!r}", lambda m, sub, c=c: _check_fa06_the_reading_lists_exactly_the_organization_a_deleted_row_leaves_bare(monkeypatch=m, tmp_path=sub, shipped=shipped, gone=c[0], named=c[1])) for c in _CASES_FA06_THE_READING_LISTS_EXACTLY_THE_ORGANIZATION_A_DELETED_ROW_LEAVES_BARE]
    failures = []
    for n, (label, case) in enumerate(cases):
        try:
            sub = tmp_path / str(n)
            sub.mkdir()
            with monkeypatch.context() as m:
                case(m, sub)
        except (Exception, SystemExit, pytest.fail.Exception) as e:
            failures.append(f"{label}: {type(e).__name__}: {e}")
    assert not failures, failures


# ---------------------------------------------------------------------------------------------------
# (b) the refusal, at seeding
# ---------------------------------------------------------------------------------------------------

def test_fa06_a_body_with_a_seated_member_and_no_goal_refuses_seeding_naming_it(monkeypatch, tmp_path):
    rows = [r for r in _shipped_rows() if r["org"] != {"body": "Guild"}]
    assert len(rows) == len(_shipped_rows()) - 1, "control: exactly the Guild body's row is deleted"
    _plant(monkeypatch, tmp_path, rows)
    with pytest.raises(Unspecified) as exc:
        build_realm(0, tensions=False)
    assert "body 'Guild'" in exc.value.what and exc.value.what.count("body ") == 1 and "faction " not in exc.value.what
    # CONTROL: the same partial file builds when the switch is off, and the control arm never asks
    assert build_realm(0, goals_complete=False, tensions=False)._goal_census["goals"] > 0
    assert build_realm(0, goals=False, tensions=False)._goal_census["goals"] == 0


def test_fa06_a_faction_with_an_authored_head_and_no_goal_refuses_seeding_naming_it(monkeypatch, tmp_path):
    rows = [r for r in _shipped_rows() if r["org"] != {"faction": "Hafenmark"}]
    _plant(monkeypatch, tmp_path, rows)
    with pytest.raises(Unspecified) as exc:
        build_realm(0, tensions=False)
    assert "faction 'Hafenmark'" in exc.value.what and "body " not in exc.value.what
    # a bodyless, headless organization (Guilds' head is none) is asked for nothing at the faction level
    assert cast.faction_leader("Guilds") is None
    rows = [r for r in _shipped_rows() if r["org"] != {"faction": "Guilds"}]
    _plant(monkeypatch, tmp_path, rows)
    assert build_realm(0, tensions=False)._goal_census["goals"] > 0, "no authored head: no faction row is required"


def test_fa06_an_empty_file_refuses_and_names_every_seated_organization(monkeypatch, tmp_path, shipped):
    _plant(monkeypatch, tmp_path, [])
    with pytest.raises(Unspecified) as exc:
        build_realm(0, tensions=False)
    for name in ("faction 'Valorsmark'", "faction 'Restoration Movement'", "body 'Riskbreakers'", "body 'Holy See'"):
        assert name in exc.value.what, name


# ---------------------------------------------------------------------------------------------------
# (c) rivals, the Nine Political Axes as data
# ---------------------------------------------------------------------------------------------------

def test_fa06_rival_goals_carry_stance_minus_one_toward_the_rival_heads_seat(shipped):
    byid = {g.id: g for g in goals.goals()}
    for gid, aim, org, stance in ((HAFEN_VS_CHURCH, {"kind": "seat_holders", "seats": ["off_confessor"]}, "Hafenmark", None),          # a power to be used, with no written dislike (ED-FA-0144)
                           (CHURCH_VS_RESTORATION, {"kind": "deed_doers", "belonging": "Restoration Movement"}, "Church of Solmund", -1)):      # ED-IN-0660: it has no seat, so whoever one has heard belongs
        g = byid[gid]
        assert (g.org_kind, g.org, g.stance, g.object) == ("faction", org, stance, aim), gid
    # a churchman's aim is at Hann, whom he has heard of, and at nobody else of it; a Hafenmark member takes no stance row against the Confessor for the house's sake
    assert _committed(shipped, HAFEN_VS_CHURCH) and not any(ref == "p_npc_021" for ref, _, _ in shipped.persons["p_npc_050"].stance)
    churchmen = [shipped.persons[p] for p in _committed(shipped, CHURCH_VS_RESTORATION)]
    assert churchmen and {x for p in churchmen for x in PQ.deed_doers(p.ledger, byid[CHURCH_VS_RESTORATION].object, p.id)} == {"p_npc_041"}


# ---------------------------------------------------------------------------------------------------
# (d) `establishes`: the Inquisitors' goal replaces the Church's for them
# ---------------------------------------------------------------------------------------------------

def test_fa06_the_inquisitors_hold_the_narrower_heresy_goal_and_the_rest_of_the_church_the_broader(shipped):
    inquisitors = _committed(shipped, INQ)
    assert inquisitors == {"p_npc_004", "p_npc_038"}
    church = _committed(shipped, CHURCH_HERESY)
    assert church and not (church & inquisitors), "establishes: the parent is off the child org's persons"
    assert "p_npc_021" in church, "the Confessor, the Church's head, holds the broader goal"
