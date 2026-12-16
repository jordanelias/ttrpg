"""v12 B26.14 (`14_VERBS_PHYSICAL_C` C1): `examine` FORMS WHERE THE PERSON STANDS.

`queries/world_q.py::sites_here` stamps the Sites at his own rung as `Site` on a question he already has, so `examine` (a Site inquiry) forms on the place he stands in; the
trail the executed look uncovers (`site.damaged`, `covert_kinds`) is `test_deed_trail_at_place.py`'s."""
from __future__ import annotations

from ..decision.options import opening_set
from ..queries import world_q
from ..state.carriers import View
from .test_fi03_trail import INVESTIGATOR, sabotaged_site

import pytest

pytestmark = pytest.mark.flat_fold


def _examines(w):
    p = w.persons[INVESTIGATOR]
    view = View(p.id, [], w.fixtures.get("view_k"))
    return [c.subject for q in world_q.questions_for(w, p) for c in opening_set(p, view, q, w.fixtures) if c.verb == "examine"]


def test_examine_forms_on_the_site_where_he_stands(monkeypatch):
    """After a sabotage at `D` the investigator stands at `D`, where `site_x` lies: through the real formation `examine` forms on it, and the Site sits among `sites_here`. CONTROLS: with
    `sites_here` emptied he forms no `examine`; a man standing elsewhere (the saboteur's rung after he moves away) is stamped no Site."""
    w, _ = sabotaged_site()
    assert world_q.sites_here(w, w.persons[INVESTIGATOR]) == ("site_x",)
    assert "site_x" in _examines(w)
    monkeypatch.setattr(world_q, "sites_here", lambda w, p: ())
    assert _examines(w) == [], "control: the term is what forms it"
    monkeypatch.undo()
    other = next(pid for pid, q in w.persons.items() if world_q.place_of(w, pid) != "D")
    assert world_q.sites_here(w, w.persons[other]) == (), "control: another rung, no Site"
