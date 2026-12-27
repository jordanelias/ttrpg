"""B37.16: the realm's four heads live on their seat's ground (R04.c2d/2). A game-state read of `build_realm(0)`:
for each live `hold` of an office, whether the holder's home lies under the seat's rung
(`state/gate.py::purview_reaches` over `world_q.home_of`)."""
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.state.gate import purview_reaches

# Person ids of the four rows B37.16 re-homes (`npcs.yaml` `case` NPC-nnn is `p_npc_nnn`).
_KING, _QUEEN, _PRINCE, _PRINCESS = "p_npc_020", "p_npc_032", "p_npc_031", "p_npc_030"
_DUCHESS, _DUKE = "p_npc_050", "p_npc_052"
# The rows' homes before B37.16 (read at 2ae5e32), for the before-count.
_PRE_EDIT = {_KING: "b_s_002_cottage", _QUEEN: "b_s_004_inn", _DUCHESS: "b_s_001_court", _DUKE: "b_s_003_inn"}


def _off_ground(w, homes):
    holds = [t for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices]
    assert len(holds) >= 30, "the count reads a realm with its seat-holds"
    return sum(1 for t in holds if not purview_reaches(w, w.offices[t.object], homes.get(t.subject)))


def test_three_named_heads_read_true():
    w = build_realm(0)
    homes = world_q.home_of(w)
    for rid in ("b_s_001_court", "b_s_018_hall", "b_s_031_jarls_hall"):
        assert any(t.object == rid for t in w.tenures if t.kind == "contain") or rid in homes.values() or world_q.capacity(w, rid) >= 1
    assert homes[_KING] == "b_s_001_court" and homes[_QUEEN] == "b_s_001_court"
    assert homes[_DUCHESS] == "b_s_018_hall" and homes[_DUKE] == "b_s_031_jarls_hall"
    for pid, office in ((_DUCHESS, "off_duchess_hafenmark"), (_DUKE, "off_duke_varfell")):
        held = [w.offices[t.object] for t in w.tenures if t.kind == "hold" and t.live and t.subject == pid and t.object in w.offices]
        assert held and all(purview_reaches(w, o, homes[pid]) for o in held)


def test_off_ground_count_falls_by_the_two_ducal_homes():
    """The plan's "at least three" is refuted on this tree: the King's cottage and the Queen's inn already lay under
    their seats (the realm rung and `duchy_valorsmark`), so only the Duchess and the Duke were off ground (18 -> 16)."""
    w = build_realm(0)
    homes = world_q.home_of(w)
    pre = {**homes, **_PRE_EDIT}

    def off(pid, hm):
        return [t.object for t in w.tenures if t.kind == "hold" and t.live and t.subject == pid and t.object in w.offices
                and not purview_reaches(w, w.offices[t.object], hm.get(pid))]
    for pid in (_DUCHESS, _DUKE):
        assert off(pid, pre) and not off(pid, homes)
    assert _off_ground(w, pre) - _off_ground(w, homes) == 4     # v19 OFFICIALS: each duke holds a second seat, the lord's office of the ground he lives in


def test_royal_family_shares_a_building():
    homes = world_q.home_of(build_realm(0))
    assert {homes[p] for p in (_KING, _QUEEN, _PRINCE, _PRINCESS)} == {"b_s_001_court"}
