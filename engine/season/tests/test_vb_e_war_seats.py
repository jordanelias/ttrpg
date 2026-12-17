"""B23.13 (BIND-E commit E1, `14_VERBS_BINDING_E_war_seats`): `marshal` FORMS ONLY ON A `Front` -- a place a `march.declared` claim in the asker's own ledger names where his side may fight
(`world_q.fronts_known`), within the purview of a seat he holds granting `dispatch`.

Real formation (`questions_for`, `opening_set`) on `test_march`'s built realm. CONTROLS: before any claim no one is offered a `marshal` (a place the question merely carries is no front), and the same
claim about a place his seat's purview does not reach, or a march of another faction on ground that is not his, names none.
"""
from __future__ import annotations

from engine.season.queries import world_q as Q
from engine.season.state.world import Claim

from .test_in53_vacancy_need import _formed
from .test_march import build_realm

KING, MARSHAL, HAFEN_MAN = "p_npc_020", "p_npc_036", "p_npc_072"
OWN_TOWN, HAFEN_TOWN = "set_s_001", "set_s_016"      # held by the Crown / by Hafenmark; both within the King's purview (36 settlements)


def _marshals(w, pid):
    return {c.subject for q in Q.questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == "marshal"}


def _heard(w, pid, place, doer=None):
    w.persons[pid].ledger.append(Claim(f"c_march_{pid}_{place}_{doer}", pid, place, "march.declared", True, w.tick, "firsthand", 100, "own", 0, doer=doer))


def test_marshal_forms_only_on_a_front_his_ledger_names():
    w = build_realm(0)
    checked = 0
    for pid in sorted(w.persons):
        if w.persons[pid].tenures:
            checked += 1
            assert not _marshals(w, pid), f"{pid}: marshal formed with no march heard of"
    assert checked >= 30
    assert Q.holder_faction_of(w, OWN_TOWN) == "fac_valorsmark" and Q.holder_faction_of(w, HAFEN_TOWN) == "fac_hafenmark"
    assert Q.faction_holding(w, MARSHAL) == "fac_valorsmark" and Q.faction_holding(w, HAFEN_MAN) == "fac_hafenmark"

    _heard(w, KING, OWN_TOWN)                        # a march on ground his faction holds: his front
    _heard(w, KING, HAFEN_TOWN)                      # a march on a rival's ground, no marcher named: not
    assert Q.fronts_known(w, w.persons[KING]) == (OWN_TOWN,)
    assert _marshals(w, KING) == {OWN_TOWN}

    _heard(w, KING, HAFEN_TOWN, doer=HAFEN_MAN)      # the rival's own man marching on the rival's own ground: not his side
    assert _marshals(w, KING) == {OWN_TOWN}
    _heard(w, KING, HAFEN_TOWN, doer=MARSHAL)        # his own side marching on the rival's ground: a front
    assert _marshals(w, KING) == {OWN_TOWN, HAFEN_TOWN}

    _heard(w, MARSHAL, "set_s_004")                  # a Crown-held town outside the royal marshal's purview (set_s_001..003): his faction's, and still no front of his
    _heard(w, MARSHAL, "set_s_002")                  # the same claim within it: his front
    assert Q.holder_faction_of(w, "set_s_004") == "fac_valorsmark"
    assert Q.fronts_known(w, w.persons[MARSHAL]) == ("set_s_002",) and _marshals(w, MARSHAL) == {"set_s_002"}
