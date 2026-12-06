"""graph.py -- the static call graph over the scope, with the engine's DYNAMIC DISPATCH made explicit, and
the step each def is reachable from. Writes callgraph.json (and is imported by the builders).

Dynamic dispatch the AST cannot follow, and how it is closed here (each a SYNTHETIC edge, tagged):
  EFFECTS      loop/resolve.py `_fold` / `_apply_write` -> every `@effect_for` body   (rosters.json: effects)
  PREDICATES   loop/resolve.py `_admits`                  -> every `@requires_predicate` body (rosters.json: predicates)
  PROVIDERS    loop/resolve.py `_contest` / `_grade` and seam/contest.py's callers -> every `@provider` body
  MODULES      seam/wrappers/_entry.py and loop/matter.py (MODULE_ENTRIES.get) -> every composition-role target
  STEPS        loop/driver.py `SeasonDriver.season` -> the seven bound steps (lib.CallGraph.DRIVER_BOUND)
Anything else reached through a dict, getattr or a callback is NOT followed; the count of unresolved
attribute calls per def is kept (`unresolved`), so a reader can see where the graph is blind.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

STEP_ROOTS = {
    "CALENDAR": "engine/season/loop/calendar.py:calendar",
    "MATTER": "engine/season/loop/matter.py:matter",
    "DELIBERATE": "engine/season/loop/deliberate.py:deliberate",
    "RESOLVE": "engine/season/loop/resolve.py:resolve",
    "ENCOUNTER": "engine/season/loop/encounter.py:encounter",
    "WITNESS": "engine/season/loop/witness.py:witness",
    "CENSUS": "engine/season/loop/census.py:census",
    "BOOT": "engine/season/boot/realm.py:build_realm",
    "SEASON_END": "engine/season/loop/driver.py:SeasonDriver.season",
}
STEP_ORDER = ["BOOT", "CALENDAR", "MATTER", "DELIBERATE", "RESOLVE", "ENCOUNTER", "WITNESS", "CENSUS", "SEASON_END"]


def _key_of_src(src: str):
    # "engine/season/loop/effects_combat.py:123 _eff_kill" -> "engine/season/loop/effects_combat.py:_eff_kill"
    if not src or src.startswith("?"):
        return None
    loc, _, q = src.partition(" ")
    rel = loc.rsplit(":", 1)[0]
    return f"{rel}:{q}"


def build():
    ros = json.load(open(lib.TRACE / "rosters.json"))
    idx = lib.all_indexes()
    cg = lib.CallGraph(idx)
    synth = []

    def add(src, dst, tag):
        if src in cg.defs and dst in cg.defs:
            cg.edges[src].add(dst)
            synth.append((src, dst, tag))

    eff = [k for k in (_key_of_src(s) for s in ros["effects"].values()) if k]
    for k in sorted(set(eff)):
        add("engine/season/loop/resolve.py:_fold", k, "EFFECTS")
        add("engine/season/loop/resolve.py:_apply_write", k, "EFFECTS")
    for k in sorted({_key_of_src(s) for s in ros["predicates"].values()} - {None}):
        add("engine/season/loop/resolve.py:_admits", k, "PREDICATES")
    prov = sorted({_key_of_src(s) for s in ros["providers"].values()} - {None})
    for k in prov:
        for src in ("engine/season/loop/resolve.py:_contest", "engine/season/loop/resolve.py:_grade"):
            add(src, k, "PROVIDERS")
    for fi in idx:
        if fi.rel.startswith("engine/season/seam/") or fi.rel.startswith("engine/season/manifest/"):
            for q, key in fi_defs(cg, fi):
                fnode = cg.defs[key][1]
                txt = lib.ast.unparse(fnode)
                if "PROVIDERS.get" in txt or "PROVIDERS[" in txt:
                    for k in prov:
                        add(key, k, "PROVIDERS")
    targets = []
    for role, row in sorted(ros["composition"].items()):
        k = _key_of_src(row.get("target_src") or "")
        if k:
            targets.append(k)
    for fi in idx:
        for q, key in fi_defs(cg, fi):
            txt = lib.ast.unparse(cg.defs[key][1])
            if "MODULE_ENTRIES.get" in txt or "MODULE_ENTRIES[" in txt:
                for k in targets:
                    add(key, k, "MODULES")
    for name, k in sorted(lib.CallGraph.DRIVER_BOUND.items()):
        add("engine/season/loop/driver.py:SeasonDriver.season", k, "STEPS")
    # CHOOSER: `season(choose, ...)` hands DELIBERATE the shipped chooser as a callback
    # (`boot/chooser.py::chooser` -> `decision/choose.py::make_chooser`'s inner `choose`).
    add("engine/season/loop/deliberate.py:deliberate", "engine/season/decision/choose.py:make_chooser.choose", "CHOOSER")
    add("engine/season/loop/deliberate.py:deliberate", "engine/season/boot/chooser.py:chooser.choose", "CHOOSER")
    # `make_chooser` binds `rank = make_ranker(...)` and its inner `choose` calls `rank(p, v)` (a local name).
    add("engine/season/decision/choose.py:make_chooser.choose", "engine/season/decision/choose.py:make_ranker.rank", "CHOOSER")

    reach = cg.reach(STEP_ROOTS)
    return cg, reach, synth


def fi_defs(cg, fi):
    for q, key in sorted(cg.by_file_name[fi.rel].items()):
        yield q, key


def steps_of(reach, key) -> list:
    labs = reach.get(key, set())
    return [s for s in STEP_ORDER if s in labs]


def main():
    cg, reach, synth = build()
    out = dict(
        defs=len(cg.defs), edges=sum(len(v) for v in cg.edges.values()), synthetic=len(synth),
        unresolved_total=sum(cg.unresolved.values()),
        reach={k: steps_of(reach, k) for k in sorted(cg.defs)},
        edges_by_def={k: sorted(v) for k, v in sorted(cg.edges.items())},
        synthetic_edges=sorted(synth),
        unresolved={k: v for k, v in sorted(cg.unresolved.items())},
    )
    lib.dump(lib.TRACE / "callgraph.json", out)
    reached = sum(1 for k in cg.defs if reach.get(k))
    print(f"defs {out['defs']}, edges {out['edges']} (synthetic {out['synthetic']}), unresolved calls {out['unresolved_total']}, "
          f"defs reachable from a step/boot root {reached}")


if __name__ == "__main__":
    main()
