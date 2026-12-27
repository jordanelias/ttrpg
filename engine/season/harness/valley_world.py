"""THE VALLEY'S LOADER AND BUILDER (moved out of `harness/valley.py`, which re-binds `VALLEY_YAML`, `rows` and `build`). A TEST FIXTURE, NOT CANON.

A leaf: `harness/storybar.py` builds the valley world for `--world valley` and may not import `valley`, which plays through `scenarios`."""
from __future__ import annotations

from typing import Optional

from ..boot.realm import PLANNED_WORKS_FIELDS, place_person, seat_cohorts
from ..data import files
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import SITE_KINDS, WORKS_NEEDS, load_yaml
from ..gaps import Unspecified
from ..loop.effects import EFFECTS
from ..queries import world_q
from ..state.carriers import Act, Office, Rung, Site, Tenure, Term
from ..state.gate import NO_CHANGE
from ..state.ids import ROOT
from ..state.world import World
from .scarce import GOVERNING_FACTION

VALLEY_YAML = files.VALLEY_YAML

POST = "Steward of the valley"        # display only; the valley file names no post

# THE CLOSED KEY SET PER SECTION. `REQUIRED` is what a row must carry to build; the rest of a row's keys are `ADMITTED`.
# The story keys (`age_years`, `conferral`, `sworn_to`, `holders`) are admitted by the loader, as the item says.
_MAPPING = {"meta": ({"authority"}, {"authority"}),
            "territory": ({"id"}, {"id"}),
            "granary": ({"rung", "stores"}, {"rung", "stores"})}
_LISTS = {"settlements": ({"id", "sites", "dwellings", "stores"}, {"id", "sites", "dwellings", "stores"}),
          "cohorts": ({"rung", "weight"}, {"rung", "weight"}),
          "seats": ({"id", "rung", "remit", "holder", "holders", "lives", "obligees", "conferral", "sworn_to"}, {"id"}),
          "persons": ({"id", "lives", "holds", "age_years"}, {"id", "lives"}),
          "planned_works": (set(PLANNED_WORKS_FIELDS), set(PLANNED_WORKS_FIELDS))}
_WHERE = "engine/season/valley.yaml"


def _refuse(message: str, section: str, needs: str):
    raise Unspecified(message, f"{_WHERE} -- {section}", needs=needs, law="B12c.28 -- the valley loader holds a closed key set per section and refuses by name")


def _check_row(section: str, row, keys: set, required: set, n: Optional[int] = None) -> None:
    at = f"{section}" + ("" if n is None else f" row {n}")
    if not isinstance(row, dict):
        _refuse(f"`valley.yaml` {at} is {row!r}, not a mapping", section, f"a mapping of keys from {sorted(keys)}")
    for k in row:
        if k not in keys:
            _refuse(f"`valley.yaml` {at} carries the key {k!r}, which the section does not hold", section, f"only keys from {sorted(keys)}")
    for k in sorted(required - set(row)):
        _refuse(f"`valley.yaml` {at} lacks the key {k!r}", section, f"the key {k!r}")


def rows(text: Optional[str] = None) -> dict:
    """THE VALLEY FILE, SCHEMA-CHECKED, as the mapping `load_yaml` reads (`text` is the file's contents for a caller that plants rows; `None` reads
    `VALLEY_YAML`). Refused here, without a world, each by name: a section or key outside the closed set, a row missing a key it needs, and a site
    kind `rosters.yaml: site_kinds` does not hold. `age_years` is admitted HERE and refused at `build`."""
    doc = load_yaml(VALLEY_YAML.read_text(encoding="utf-8") if text is None else text) or {}
    allowed = set(_MAPPING) | set(_LISTS)
    for k in doc:
        if k not in allowed:
            _refuse(f"`valley.yaml` carries the section {k!r}, which the file does not hold", "top level", f"only sections from {sorted(allowed)}")
    for k in sorted(allowed - set(doc)):
        _refuse(f"`valley.yaml` lacks the section {k!r}", "top level", f"the section {k!r}")
    for name, (keys, required) in _MAPPING.items():
        _check_row(name, doc[name], keys, required)
    for name, (keys, required) in _LISTS.items():
        if not isinstance(doc[name], list) or not doc[name]:
            _refuse(f"`valley.yaml` {name} is {doc[name]!r}", name, "a non-empty list of rows")
        for n, row in enumerate(doc[name]):
            _check_row(name, row, keys, required, n)
    for n, row in enumerate(doc["settlements"]):
        if not isinstance(row["sites"], list):
            _refuse(f"`valley.yaml` settlements row {n} has sites {row['sites']!r}", "settlements", "a list of site kinds")
        for kind in row["sites"]:
            if kind not in SITE_KINDS:
                _refuse(f"`valley.yaml` settlements row {n} ({row['id']!r}) names the site kind {kind!r}, which `rosters.yaml: site_kinds` does not hold",
                        "settlements", "a `site_kinds` member")
    for n, row in enumerate(doc["seats"]):
        if "holder" in row and "holders" in row:
            _refuse(f"`valley.yaml` seats row {n} ({row['id']!r}) names both `holder` and `holders`", "seats", "one of the two")
    return doc


def build(seed: int = 0, fixtures=DEFAULT_FIXTURES, *, text: Optional[str] = None) -> World:
    """THE VALLEY WORLD: the territory, its three settlements (each its Sites and its dwellings), the granary's stores, the cohorts, the seat with its
    holder and sworn men, the two residents and the planned works -- through the constructors the other builders use (`place_person`,
    `seat_cohorts`, `EFFECTS["create_record"]`). `text` is `rows`'s. A person's `age_years` REFUSES here: B37's writer reads it, and this loader writes no `born`."""
    doc = rows(text)
    w = World(seed, fixtures)
    scale = w.fixtures.get("condition_scale")
    terr = doc["territory"]["id"]
    w.rungs[terr] = Rung(terr, "territory")
    for row in doc["settlements"]:
        sid = row["id"]
        w.rungs[sid] = Rung(sid, "settlement", stores=dict(row["stores"]))
        w.add_tenure(Tenure(f"t_in_{sid}", sid, terr, "contain", 0))
        for i, kind in enumerate(row["sites"]):
            w.sites[f"s_{sid}_{kind}_{i}"] = Site(f"s_{sid}_{kind}_{i}", sid, kind, condition=scale)
        for i in range(row["dwellings"]):
            w.sites[f"s_{sid}_dwelling_{i}"] = Site(f"s_{sid}_dwelling_{i}", sid, "dwelling", condition=scale)
    gr = doc["granary"]
    if gr["rung"] not in w.rungs or w.rungs[gr["rung"]].kind not in ("territory", "settlement"):
        _refuse(f"`valley.yaml` granary names the rung {gr['rung']!r}, which is no territory or settlement of the file", "granary", "a rung the file builds")
    w.rungs[gr["rung"]].stores = dict(gr["stores"])
    seat_cohorts(w, [dict(r) for r in doc["cohorts"]])
    term_n = w.fixtures.get("oblige_term")
    for row in doc["persons"]:
        if "age_years" in row:
            _refuse(f"`valley.yaml` person {row['id']!r} carries `age_years`, which B37's writer reads and this loader does not (it writes no `born`)",
                    "persons", "no `age_years` until B37 lands")
        _live(w, row["id"], row["lives"])
        if "holds" in row:
            _held(w, row["id"], row["holds"], "holds")
    holders_of: dict = {}
    for row in doc["seats"]:
        _seat(w, row, term_n, holders_of)
    for row in doc["seats"]:                      # after every seat exists: a seat sworn to another one
        if "sworn_to" in row:
            above = row["sworn_to"]
            if above not in w.offices:
                _refuse(f"`valley.yaml` seat {row['id']!r} is sworn to {above!r}, which the file does not seat", "seats", "a seat of the file")
            for pid in holders_of[row["id"]]:
                w.add_tenure(Tenure(f"t_{pid}_sworn_{above}", pid, above, "oblige", 0, term=None if term_n is None else Term(w.tick + term_n, ROOT)))
    _works(w, doc["planned_works"], doc["persons"])
    return w


def _name(pid: str) -> str:
    return pid[2:].replace("_", " ") if pid.startswith("p_") else pid


def _live(w: World, pid: str, rung: str) -> None:
    """Place a person who lives, and stands, at the rung `rung` (`place_person`: a refusal of a rung the file did not build reads as the world's own)."""
    if rung not in w.rungs:
        _refuse(f"`valley.yaml` person {pid!r} lives at {rung!r}, which the file does not build", "persons", "a rung the file builds")
    if pid not in w.persons:
        place_person(w, pid, _name(pid), rung)


def _held(w: World, pid: str, rung: str, key: str) -> None:
    if rung not in w.rungs:
        _refuse(f"`valley.yaml` person {pid!r} {key} {rung!r}, which the file does not build", "persons", "a rung the file builds")
    w.add_tenure(Tenure(f"t_{pid}_holds_{rung}", pid, rung, "hold", 0))


def _seat(w: World, row: dict, term_n, holders_of: dict) -> None:
    sid = row["id"]
    for k in ("rung", "remit", "lives"):
        if k not in row:
            _refuse(f"`valley.yaml` seat {sid!r} lacks the key {k!r}, which a seat needs to build", "seats", f"the key {k!r}")
    holders = list(row["holders"]) if "holders" in row else [row["holder"]] if "holder" in row else []
    if not holders:
        _refuse(f"`valley.yaml` seat {sid!r} names no `holder` or `holders`", "seats", "one holder or several")
    if row["rung"] not in w.rungs:
        _refuse(f"`valley.yaml` seat {sid!r} sits at {row['rung']!r}, which the file does not build", "seats", "a rung the file builds")
    w.offices[sid] = Office(sid, POST, row["rung"], list(row["remit"]), scope_rung=row["rung"], faction=GOVERNING_FACTION,
                            conferral=row.get("conferral"))
    for pid in holders:
        _live(w, pid, row["lives"])
        w.add_tenure(Tenure(f"t_{pid}_seat_{sid}", pid, sid, "hold", 0))
    holders_of[sid] = holders
    # THE SEAT'S SWORN MEN (`obligees: N`): N persons at the holder's home, each `oblige`d to the seat as `_eff_oblige` opens an edge (with `oblige_term`'s
    # term where the fixture has one; `ROOT` winds it, as `mint_planned_works` winds a works' terms: the setting opened it).
    for n in range(1, int(row.get("obligees", 0)) + 1):
        pid = f"p_{sid}_sworn_{n}"
        if pid in w.persons:
            _refuse(f"`valley.yaml` seat {sid!r} would mint the sworn man {pid!r}, which the file already holds", "seats", "ids the file does not use")
        _live(w, pid, row["lives"])
        w.add_tenure(Tenure(f"t_{sid}_oblige_{n}", pid, sid, "oblige", 0, term=None if term_n is None else Term(w.tick + term_n, ROOT)))


def _works(w: World, planned: list, persons: list) -> None:
    """Mint each planned works as ONE `create_record` effect run at tick 0 and applied (`boot/realm.py::mint_planned_works`' two steps; its master is
    a person here, not a seat's holder, so it is not called). Refused: a plan neither `works_cost` nor `works_needs` names, an id a Record already carries, terms that are
    not a positive integer, a place or master the file does not build, a second live works on one target."""
    priced = {*(w.fixtures.get("works_cost") or {}), *WORKS_NEEDS}
    term = w.fixtures.get("record_stage_term")
    for row in planned:
        rid, plan, terms = row["id"], row["plan"], row["terms"]
        if rid in w.records or plan not in priced or isinstance(terms, bool) or not isinstance(terms, int) or terms < 1:
            _refuse(f"`valley.yaml` planned work {rid!r} is a duplicate id, plans {plan!r} that neither `works_cost` nor `works_needs` names, or has terms {terms!r}", "planned_works",
                    "a unique id, a `works_cost` or `works_needs` plan and a positive whole number of terms")
        for k in ("at", "rung"):
            if row[k] not in w.rungs:
                _refuse(f"`valley.yaml` planned work {rid!r} names {k} {row[k]!r}, which the file does not build", "planned_works", "a rung the file builds")
        if row["master"] not in w.persons:
            _refuse(f"`valley.yaml` planned work {rid!r} names the master {row['master']!r}, who is not a person of the file", "planned_works",
                    "a person of the file")
        act = Act(id=rid, actor=row["master"], verb="create_record", payload={
            "record": rid, "kind": row["kind"],
            "subject_matter": {"plan": plan, "at": row["at"]} if row["kind"] == world_q.WORKS_KIND else None,
            "rung": row["rung"],
            "stages": [(w.tick + (i + 1) * term, f"term{i + 1}", ROOT) for i in range(terms)]})
        change = EFFECTS["create_record"](w, act)
        if change is NO_CHANGE:
            _refuse(f"`valley.yaml` planned work {rid!r} plans {plan!r} at {row['at']!r}, where a live works already does", "planned_works",
                    "one live works per (plan, at)")
        change.apply()
