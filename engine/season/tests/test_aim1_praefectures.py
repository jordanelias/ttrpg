"""AIM-1 (workplan v17 part 4): the body SEA-1 will seat has an aim, so a world that seats a Praefect builds.

FALSIFIER: with a live holder on a `Praefectures` seat the organisation reading still names the body as having no aim.
The control is the same world read against the rows without this body's.
"""
from __future__ import annotations

from ..boot.realm import build_realm, goals_missing, seed_goals
from ..data import goals
from ..state.carriers import Office, Tenure


def test_a_seated_praefect_finds_an_aim_and_without_the_row_the_body_is_named_bare():
    w = build_realm(0, tensions=False)
    holder = "p_npc_083"
    w.offices["off_probe_praefect"] = Office("off_probe_praefect", "praefect", "T14", [], body="Praefectures")
    w.add_tenure(Tenure("t_probe_praefect", holder, "off_probe_praefect", "hold", 0))
    row = next(g for g in goals.goals() if g.id == "goal_crown_praefectures_order")
    del w.propositions[row.id]   # the build minted it with no holder; re-seed it now that the seat has one
    seed_goals(w, (row,), {}, {}, complete=False)
    assert [t.subject for t in w.tenures if t.kind == "commit" and t.object == row.id and t.live] == [holder]   # so his attention reads it
    rows = goals.goals()
    assert goals_missing(w, rows) == []
    without = tuple(g for g in rows if not (g.org_kind == "body" and g.org == "Praefectures"))
    assert len(without) == len(rows) - 1 and goals_missing(w, without) == ["body 'Praefectures'"]
