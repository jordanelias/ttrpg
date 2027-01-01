"""WHAT SOMEBODY LOOKS INTO: of the deeds whose doer they do not know, the ones anybody would want to know of, and the ones that touch what they are about (`queries/world_q.py::leads_named`)."""
from __future__ import annotations

from ..harness import probes as P
from ..queries.person_q import leads_held
from ..queries import world_q
from ..state.carriers import Claim, Proposition, Tenure

HURT, HARMLESS, AIM = "p_high", "p_king", "p_mid"


def _heard(aims=()):
    w = P.tiny_world()
    p = w.persons["p_low"]
    p.ledger += [Claim(f"c_{x}", p.id, x, kind, True, 0, "told_by", 90, "own", chain=("p_other",)) for x, kind in ((HURT, "person.died"), (HARMLESS, "news.told"), (AIM, "travel.set_out"))]
    for a in aims:
        w.propositions["prop_aim"] = Proposition("prop_aim", "OUGHT", a, "hold", True, 0)
        w.add_tenure(Tenure("t_aim", p.id, "prop_aim", "commit", since=0))
    return w, p


def test_harm_is_looked_into_and_gossip_is_not():
    """All three are deeds whose doer they do not know. CONTROL: with an aim about one of the harmless two, that one is worth looking into as well."""
    w, p = _heard()
    assert {c.subject for c in leads_held(p.ledger, p.id)} == {HURT, HARMLESS, AIM}
    assert world_q.leads_named(w, p) == (HURT,)
    w, p = _heard(aims=[AIM])
    assert world_q.leads_named(w, p) == (HURT, AIM)
