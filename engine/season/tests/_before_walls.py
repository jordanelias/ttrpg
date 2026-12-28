"""The fixture for march tests written before v19 TOWN WALLS: their towns have no townspeople on the walls. Everything else the card rules (nobody without men marches, the peacetime entry is judged first) holds in them,
so the helpers beside it give a march its soldiers (`give_men`, `give_army`), or keep an army's cohorts to its own roll (`rest_away`), in the world's own carriers."""
import importlib

import pytest

from engine.season.harness.probes import plant_cohort
from engine.season.queries import world_q
from engine.season.state.carriers import Record, Tenure


@pytest.fixture
def before_the_walls(monkeypatch):
    """OFF THE WALLS ONLY: `world_q.defenders` reads no town's people. The licence of occupation still counts them."""
    defenders, townsfolk = world_q.defenders, world_q.townsfolk

    def unmanned(w, rung, faction):
        world_q.townsfolk = lambda w_, rid: []
        try:
            return defenders(w, rung, faction)
        finally:
            world_q.townsfolk = townsfolk

    monkeypatch.setattr(world_q, "defenders", unmanned)


def give_men(w, actor: str, via: str, weight: int = 2, at: str = None) -> str:
    """THE MARCHING HOST HAS MEN: a cohort of `weight` sworn to the seat `via`, standing where `actor` marches from (`at`: at that place instead, for a side that is marched on). Sworn and not committed, so `mustered` reads as it did (a host that
    sets out from a territory is read off its faction's members, so there he is committed too). Returns its id."""
    cid = f"cohort_men_{via}"
    if cid in w.persons:                    # one cohort a seat: a second call is the same men
        return cid
    origin = at or world_q.march_origin(w, actor)
    plant_cohort(w, cid, origin, weight=weight)
    w.add_tenure(Tenure(f"t_{cid}_sworn", cid, via, "oblige", w.tick))
    if w.rungs[origin].kind not in world_q.SUBTREE_OCCUPATION_KINDS:
        w.add_tenure(Tenure(f"t_{cid}_commit", cid, world_q.seat_faction(w, via), "commit", w.tick))
    return cid


def give_army(w, actor: str, via: str, weight: int = 2) -> str:
    """THE MARCHER COMMANDS AN ARMY WITH MEN IN ITS UNIT: a Record of the seat `via`'s faction that `actor` holds, its men all of one cohort of `weight` that stays at home. The host is the same persons."""
    army = importlib.import_module("modules.mass_battle.armyrecord")
    origin, cid, rid = world_q.march_origin(w, actor), f"cohort_army_{via}", f"army_{via}"
    plant_cohort(w, cid, origin, weight=weight)
    men = world_q.free_men(w, cid, {})
    record = army.form(army.raised(army.new(world_q.seat_faction(w, via)), cid, "heavy_infantry", men), "wall", "heavy_infantry")
    w.records[rid] = Record(rid, origin, "army", subject_matter=army.assign(record, "wall", cid, men))
    w.add_tenure(Tenure(f"t_{rid}_hold", actor, rid, "hold", w.tick))
    return rid


def rest_away(w, *cohorts: str) -> None:
    """NOBODY OF `cohorts` IS LEFT AT HOME: every man of theirs not already on an army's roll is put on a reserve roll that no one commands, so none stands beside an army on a field."""
    army = importlib.import_module("modules.mass_battle.armyrecord")      # by name, as `engine/` imports no module at call sites
    enrolled, reserve = world_q.enrolled_men(w), army.new("reserve")
    for cid in cohorts:
        reserve = army.raised(reserve, cid, "light_infantry", world_q.free_men(w, cid, enrolled))
    w.records["army_reserve"] = Record("army_reserve", world_q.residence_of(w)[cohorts[0]], "army", subject_matter=reserve)
