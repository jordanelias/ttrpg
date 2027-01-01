"""B37p.01 -- `kin`, a releasable Tenure kind and its authored edges (CP-T10-06, AM-F-01).

Each test observes game state: the realm's authored edges (the Princess and Doux's marriage, the royal family's, every tie mirrored), the cast loader's refusal of a `kin:` row naming an absent
id, and the one-sidedness of `release` on a spouse edge (`loop/effects_governance.py::_eff_release` closes only the actor's own edge).
"""
import pytest

from engine.season.boot.realm import build_realm
from engine.season.data import cast
from engine.season.data.matrix import WriteClass
from engine.season.data.rosters import RELEASABLE_KINDS
from engine.season.gaps import Unspecified
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.state.carriers import Act

PRINCESS, DOUX = "p_npc_030", "p_npc_011"
KING, PRINCE, QUEEN = "p_npc_020", "p_npc_031", "p_npc_032"
#: The royal family's edges beside her marriage (`references/npc_registry.yaml` `kin:`, H-1658, #737): `(subject, object, what the object is to the subject)`.
ROYAL = [(KING, PRINCESS, "child"), (KING, PRINCE, "child"), (KING, QUEEN, "spouse"), (QUEEN, KING, "spouse"), (QUEEN, PRINCESS, "child"),
         (QUEEN, PRINCE, "child"), (PRINCESS, KING, "parent"), (PRINCESS, QUEEN, "parent"), (PRINCESS, PRINCE, "sibling"),
         (PRINCE, KING, "parent"), (PRINCE, QUEEN, "parent"), (PRINCE, PRINCESS, "sibling")]


def _kin(w):
    return [(t.subject, t.object, t.payload) for p in w.persons.values() for t in p.tenures if t.kind == "kin" and t.live]


def test_princess_doux_two_kin_edges_at_build():
    w = build_realm(0)
    assert "kin" in RELEASABLE_KINDS
    married = [(DOUX, PRINCESS, "spouse"), (PRINCESS, DOUX, "spouse")]
    assert sorted(e for e in _kin(w) if {e[0], e[1]} == {DOUX, PRINCESS}) == married
    ours = {KING, QUEEN, PRINCESS, PRINCE, DOUX}
    assert sorted(e for e in _kin(w) if ours & {e[0], e[1]}) == sorted(married + ROYAL)     # no invented tie reaches the royal house or the Doux
    edges = set(_kin(w))
    back = {"spouse": "spouse", "sibling": "sibling", "parent": "child", "child": "parent"}
    assert edges == {(o, s, back[r]) for s, o, r in edges}, "a tie is authored on one side only"


def test_kin_row_naming_an_absent_id_raises(monkeypatch):
    rows = {k: dict(v) for k, v in cast.load().items()}
    rows["NPC-030"]["kin"] = [{"to": "NPC-999", "as": "spouse"}]
    monkeypatch.setattr(cast, "_CACHE", rows)
    with pytest.raises(Unspecified):
        cast.load()
    rows["NPC-030"]["kin"] = [{"to": "NPC-011", "as": "cousin"}]       # the role is a roster member too
    with pytest.raises(Unspecified):
        cast.load()


def test_release_of_a_spouse_edge_is_one_sided():
    w = build_realm(0)
    d = SeasonDriver(w)
    mine = next(t for t in w.persons[PRINCESS].tenures if t.kind == "kin" and t.object == DOUX)
    hers = next(t for t in w.persons[DOUX].tenures if t.kind == "kin" and t.object == PRINCESS)
    out = d.resolve(mint_token(w, WriteClass.ACTS),
                    [Act(id="rel", actor=PRINCESS, verb="release", payload={"subject": DOUX})],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert "tenure.closed" in {e.kind for e in out}, [e.kind for e in out]
    assert not mine.live and hers.live


def test_offer3_a_kin_tie_is_offered_for_release_only_over_a_wrong():
    """v17 OFFER/3: nobody disowns blood over nothing -- `release` forms on a kinsman only where the person holds a row against him (`held_against`)."""
    from ..decision import assemble
    from ..decision.options import opening_set
    from ..state.carriers import Question
    w = build_realm(0)
    p = w.persons[PRINCESS]
    q = Question("q_kin", "claim_landed", (DOUX,), None)

    def releases():
        return [c for c in opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "release" and c.subject == DOUX]

    assert releases() == [], "no wrong held: kin are not let go"
    p.stance.append((DOUX, -2, 1))
    assert releases()
