"""THE VALLEY: THREE TOWNS, ONE GRANARY, ONE SEAT -- the settlement layer as a scenario (B12c.28, `07_SE_valley_scenario`).

⚠⚠ A TEST FIXTURE, NOT CANON. `engine/season/valley.yaml` declares the world; this module reads it (§0.05: the file is the
owner), builds it, prints it and plays it. It adds no rule and no loop: the run is the unmodified `SeasonDriver`, the registered
entries and the shipped chooser, and a PLAYED seat is `play_surface.dispatching_chooser`'s existing single-player hook, so the
played and the automated valley are one code path.

    python -m engine.season.harness.valley [--seasons N] [--seed S] [--policy hoard|relieve|auto]

`--policy` is the headless player-proxy for the steward (`off_steward`'s holder). `auto` is the shipped chooser, the CONTROL. The
other two are `development_space` callbacks: each takes the candidates the chooser already FORMED and ranked (`sheet.candidates`;
the space ranks and selects, it never forms) and picks among them. A candidate RELIEVES when it is a `transfer` or `requisition`
whose DESTINATION is the granary or a settlement in a hunger band below `fed`. `relieve` takes the relieving candidates first and the
rest in the shipped order; `hoard` refuses every relieving candidate and takes the rest in the shipped order. ⚠ THE DESTINATION IS WHERE THE STORES
GO (`_destination`): a `transfer`'s `to`; for a `requisition` the rung of the seat it is exercised through, since it moves the requisitioned rung's stores
INTO the seat's treasury and its `to` operand only repeats the rung taken FROM.

THE VALLEY IS A ROW OF `scenarios.SCENARIOS` (B12c.29, `IS-B3-SE-01`): `scenarios.py` registers `valley` with this module's `build`, `ending`,
`KINDS` and `UNREACHED`, and `run` here is `scenarios.run` with the steward seated, a policy's pick handed to it and the sheet kept once a season
in which the steward is asked. THE ENDINGS ARE THIS SCENARIO'S READING, `ending(w)` (`sheet(w)["ending"]` reads the same function; a reading in
`world_q.endings_reached`'s manner, not a win rule): `emptied` when any settlement reads `empty` (`world_q.hunger`: nobody lives there to be fed,
which is what a cohort that has died out leaves), `unseated` when the steward's `hold` on `off_steward` has closed, `held` when `HELD_SEASONS`
seasons have been played with neither. `KINDS`: `emptied` and `unseated` are `lost`, `held` is `won`.

WHAT DIFFERS FROM THE ITEM'S TEXT, MEASURED AT THE SITE (B12c.28):
  * the works are minted through `EFFECTS["create_record"]` and `Change.apply`, `boot/realm.py::mint_planned_works`' own two steps, and
    not through `mint_planned_works`: that function names a works' master by an `offices.yaml` SEAT row and the first live `hold` on it,
    and the miller holds no seat. Its row keys (`PLANNED_WORKS_FIELDS`) and its refusals of a plan neither `works_cost` nor `works_needs` names and of a
    second works on one target are the ones reused here; the master is a person.
  * (B12c.29 reverses this) the row is registered and `run` plays through `scenarios.run`; each season's acts are read back from the log (`acts_by_season`),
    since the loop is no longer this module's.
  * `age_years` is admitted by the loader and REFUSED at build naming B37, the writer (`Person.born`) it is read through.
  * the item's `prehistory` petition `to:` has no section in this file to attach to, so the loader admits no such key.
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from typing import Callable, Optional

from ..decision.options import seat_of
from ..decision.sheet import take_ranked
from ..queries import world_q
from ..state.gate import sworn_to
from ..state.world import World
from .valley_world import VALLEY_YAML, build, rows   # noqa: F401  (moved; re-bound for their readers)

# [JUSTIFIED: a run length, not a game value -- UNDECIDED (4) of `07_SE_valley_scenario`: how many seasons with no settlement empty count as holding the valley]
HELD_SEASONS = 12
# The three endings and their kinds, the scenario's own reading (`scenarios.ENDING_KINDS` names the closed tuple).
KINDS = {"emptied": "lost", "unseated": "lost", "held": "won", "time": "drawn"}
# THE ROLES THE VALLEY NEVER ENTERS: the composition roles whose entry count (`scenarios.run`'s `entries`) read 0 at each of seeds 0, 1, 2 over two seasons (A-114: two, not the
# source's twelve), as B12c.29 read them. Beyond the source's expectation (the fight, the mass battle's roles and provision; fortification too: a riot is held down by soldiers and not by walls since v19 RISING, so only a battle reads it): `combat.resolve`, `combat.round`,
# a sixth `mass_battle` role, and `social_contest.bench_read`. `test_valley_unreached_roles_match_the_entry_counts` re-reads them.
UNREACHED: frozenset = frozenset({
    "combat.fight", "combat.resolve", "combat.round", "mass_battle.army", "mass_battle.army_options", "mass_battle.army_order", "mass_battle.army_preset",
    "mass_battle.resolve_field", "mass_battle.resolve_squad", "mass_battle.terrain_type_at", "mass_battle.under_arms",
    "settlements.fortification", "settlements.provision", "social_contest.bench_read"})
# The people whose acts a season's report names, in report order: the steward (the seat), the reeve and the miller (the residents).
STEWARD, REEVE, MILLER = "p_steward", "p_reeve", "p_miller"
# The verbs whose candidate RELIEVES a hungry place (`transfer` and `requisition` move stores; the item's two).
RELIEF_VERBS = ("transfer", "requisition")
SEAT = "off_steward"

# ---------------------------------------------------------------------------------------------------------------------
# THE SHEET
# ---------------------------------------------------------------------------------------------------------------------

def _settlements(w: World) -> list:
    return sorted(r.id for r in w.rungs.values() if r.kind == world_q.HUNGER_KIND)


def held_seat(w: World) -> bool:
    """Does the steward still hold `SEAT`? A live `hold` tenure of his on it (`Tenure.live`: `until` is open); `release` closes it, as `revoke` does."""
    return any(t.kind == "hold" and t.live and t.subject == STEWARD and t.object == SEAT for t in w.tenures)


def reading(w: World) -> Optional[str]:
    """THE VALLEY'S OWN ENDING, a reader of the world (it writes nothing, no chooser reads it), the first true of: `emptied` -- a settlement reads `empty`
    (`world_q.hunger`); `unseated` -- the steward's `hold` on `SEAT` has closed (`held_seat`); `held` -- `HELD_SEASONS` seasons have been played (`w.tick`);
    else `None`. The order puts the loss before the holding: a valley that is empty or whose steward has gone has not been held."""
    draw = world_q.subsistence_draw(w)
    if any(world_q.hunger(w, sid, draw)[0] == world_q.HUNGER_EMPTY for sid in _settlements(w)):
        return "emptied"
    if STEWARD in w.persons and not held_seat(w):      # a death unseats nobody: it ends neither the world nor the game (ED-WR-0137)
        return "unseated"
    return "held" if w.tick >= HELD_SEASONS else None


def ending(w: World, pid: Optional[str] = None, seasons_left: Optional[int] = None) -> Optional[str]:
    """THE ROW'S `ending` (`scenarios.Scenario.ending`'s shape): `reading(w)`'s name, else `time` once the run has no season left (`seasons_left`, the count the
    caller asked for, as the `season` row ends on `time`), else `None`. `pid` is unread: the seat is the steward's by name (`STEWARD`); once they have died the
    valley plays on to `emptied`, `held` or `time`. `sheet(w)["ending"]` is `reading(w)`, since the sheet knows no count."""
    named = reading(w)
    if named is not None:
        return named
    return "time" if seasons_left is not None and seasons_left <= 0 else None


def sheet(w: World) -> dict:
    """WHAT THE VALLEY SAYS NOW, a reader (it writes nothing): per settlement its hunger band and cover (`world_q.hunger`, the next draw), stores, the cohort
    standing for its people (weight and body) and its population over its capacity; the granary's stores; the steward's live sworn terms; and `ending`:
    `reading(w)` (`emptied`, `unseated`, `held` or `None`; the run's `time` is `ending`'s alone, the sheet holding no count)."""
    draw = world_q.subsistence_draw(w)
    towns, home = {}, world_q.home_of(w)
    for sid in _settlements(w):
        band, cover, unmet = world_q.hunger(w, sid, draw)
        people = [p for p in w.persons.values() if p.is_cohort and sid in world_q.ancestry(w, home.get(p.id, sid))]
        towns[sid] = {"band": band, "cover": str(cover), "unmet": unmet, "stores": dict(sorted((w.rungs[sid].stores or {}).items())),
                      "cohort": [(p.id, p.weight, p.body) for p in sorted(people, key=lambda q: q.id)],
                      "population": world_q.population(w, sid), "capacity": world_q.capacity(w, sid)}
    granary = next((o.rung for o in w.offices.values() if o.id == SEAT), None)
    sworn = [(t.subject, None if t.term is None else t.term.matures_at) for t in sworn_to(w, SEAT)]
    return {"tick": w.tick, "towns": towns, "granary": None if granary is None else dict(sorted((w.rungs[granary].stores or {}).items())),
            "sworn": sworn, "ending": reading(w)}


# ---------------------------------------------------------------------------------------------------------------------
# THE PLAYER-PROXY POLICIES AND THE RUN
# ---------------------------------------------------------------------------------------------------------------------

def _destination(w: World, person, c) -> Optional[str]:
    """WHERE A CANDIDATE'S STORES GO: a `transfer`'s `to`; a `requisition`'s is the rung of the seat the act is exercised through (`seat_of`, the `Act.via`
    `pack_scenes` will put on it), since a requisition moves the requisitioned rung's stores INTO the seat's treasury and its `to` operand only repeats the
    subject, the rung it is taken FROM. `None` for any other verb or a seat with no rung."""
    if c.verb == "transfer":
        return (c.operands or {}).get("to")
    if c.verb == "requisition":
        seat = seat_of(person, c)
        return w.offices[seat].rung if seat in w.offices else None
    return None


def _relieves(w: World, person, c) -> bool:
    """Does the candidate `c` move stores TO the granary (the steward's seat rung) or to a settlement in a hunger band below `fed`? Keyed on where the stores
    GO (`_destination`), so a requisition from a hungry town does not count, and one into the granary does."""
    to = _destination(w, person, c)
    if to is None:
        return False
    if SEAT in w.offices and to == w.offices[SEAT].rung:
        return True
    r = w.rungs.get(to)
    if r is None or r.kind != world_q.HUNGER_KIND:
        return False
    bands = world_q.HUNGER_BANDS
    return bands.index(world_q.hunger(w, to)[0]) < bands.index(world_q.HUNGER_FED)


def policy(name: str, world: Callable[[], World]) -> Callable:
    """The `pick` of a named policy for the steward, the callback `scenarios.run` takes (`world()` is the built World, which `run`'s `on_build` hands the caller): `take_ranked`
    for `auto` (the shipped ranking whole, the CONTROL), else a function from the sheet the chooser already FORMED and ranked to the indices it takes, in the order it takes them."""
    if name == "auto":
        return take_ranked
    if name not in ("hoard", "relieve"):
        raise ValueError(f"no policy {name!r}; one of hoard, relieve, auto")

    def pick(sheet_):
        w = world()
        who = w.persons[sheet_.person_id]
        marked = [i for i, c in enumerate(sheet_.candidates) if _relieves(w, who, c)]
        rest = [i for i in range(len(sheet_.candidates)) if i not in set(marked)]
        return marked + rest if name == "relieve" else rest
    return pick


def _formed_from(w: World, a) -> Optional[dict]:
    """THE OBSERVATION AN ACT WAS FORMED FROM: the question the act's Scene was occasioned by (`w.acts.scene_of`), its source and what it is about, and,
    where `about` is a claim the actor holds, that claim's `(subject, predicate, value)` -- the triple an `Observation` is. `None` for an act with no scene."""
    sc = w.acts.scene_of(a.id)
    q = getattr(sc, "occasion", None)
    if q is None:
        return None
    held = next((c for c in w.persons[a.actor].ledger if c.id == q.about), None) if a.actor in w.persons else None
    return {"source": q.source, "about": q.about, "observation": None if held is None else (held.subject, held.predicate, str(held.value))}


def acts_by_season(w: World) -> dict:
    """`{season: [act, ...]}` read back from the log: each act of the steward, the reeve or the miller that left an Event, in the season its first Event was emitted
    (`Event.emitted_at`), with every Event kind it made, their `observed` and the Observation it was formed from (`_formed_from`). A reader: the loop is
    `scenarios.run`'s and keeps no per-season list."""
    first: dict = {}
    for e in w.log:
        a = world_q.causing_act(w, e)      # a delivery's first cause is the sending, not the act
        if a is not None and a.actor in (STEWARD, REEVE, MILLER):
            first.setdefault(a.id, (e.emitted_at, a, []))[2].append(e)
    out: dict = {}
    for tick, a, mine in first.values():
        out.setdefault(tick, []).append(
            {"actor": a.actor, "verb": a.verb, "operands": dict(sorted((a.payload or {}).items())) if isinstance(a.payload, dict) else {},
             "kinds": [e.kind for e in mine], "observed": [(o.subject, o.predicate, str(o.value)) for e in mine for o in e.observed],
             "formed_from": _formed_from(w, a)})
    return out


def run(seasons: int = HELD_SEASONS, seed: int = 0, pick: Optional[Callable] = None, on_build: Optional[Callable[[World], None]] = None) -> dict:
    """`scenarios.run("valley", seed, seasons, pick=...)`: THE ONE LOOP, the steward seated (`SCENARIOS["valley"].seat`) on `pick` (`None` is `take_ranked`, the control; `policy`
    makes the two others), which is wrapped only to keep `sheet(w)` the first time in a season the steward is asked. `on_build(w)` is `scenarios.run`'s, called after this
    run's own. Returns `scenarios.run`'s dict and `series`: per season played `{tick, sheet, acts}`, the `sheet` `None` for a season in which the steward was not asked
    (`acts_by_season`'s are read from the log, so they are there regardless)."""
    from . import scenarios                               # lazy: `scenarios` registers this module's row
    built: list = []
    sheets: dict = {}
    choose = take_ranked if pick is None else pick

    def seen(sheet_):
        sheets.setdefault(built[0].tick, sheet(built[0]))
        return choose(sheet_)

    def kept(w: World) -> None:
        built.append(w)
        if on_build is not None:
            on_build(w)
    out = scenarios.run("valley", seed, seasons, pick=seen, on_build=kept)
    by = acts_by_season(out["world"])
    out["series"] = [{"tick": t, "sheet": sheets.get(t), "acts": by.get(t, [])} for t in range(out["seasons"])]
    return out


def main(argv=None) -> int:  # pragma: no cover -- a printer over `run`
    ap = argparse.ArgumentParser(prog="python -m engine.season.harness.valley", description=__doc__.split("\n\n")[0])
    ap.add_argument("--seasons", type=int, default=HELD_SEASONS)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--policy", choices=("hoard", "relieve", "auto"), default="auto")
    a = ap.parse_args(sys.argv[1:] if argv is None else argv)
    kept: list = []                                       # the World `run`'s `on_build` hands us: the policy reads it and the sheets are of it
    out = run(a.seasons, a.seed, policy(a.policy, lambda: kept[0]), on_build=kept.append)
    for s in out["series"]:
        sh = s["sheet"]
        if sh is None:
            print(f"== season {s['tick']} · the steward was not asked; no sheet")
        else:
            print(f"== season {s['tick']} (at its start) · granary {sh['granary']} · sworn {sh['sworn']}")
            for sid, t in sh["towns"].items():
                print(f"   {sid:<11} {t['band']:<8} cover {t['cover']:<6} unmet {t['unmet']:<3} stores {t['stores']} cohort {t['cohort']} pop {t['population']}/{t['capacity']}")
        for x in s["acts"]:
            print(f"   act {x['actor']} {x['verb']} {x['operands']} -> {x['kinds']} observed {x['observed']}")
            print(f"       formed from {x['formed_from']}")
    kinds = Counter(e.kind for e in out["world"].log)
    print(f"valley · seed {a.seed} · policy {a.policy} · {out['seasons']} season(s) · events {sum(kinds.values())}")
    print(f"content_hash {out['hash']}")
    if out["ending"] is not None:
        print(f"ENDING {out['ending']} {out['kind']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
