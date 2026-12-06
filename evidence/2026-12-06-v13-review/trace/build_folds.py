"""build_folds.py -- (4) THE FOLD TABLE -> folds.tsv

A FOLD FUNCTION is a def that applies a state transition from an Event or an Act to the World:
  GATE      a runtime def (closures included) that calls `World.write(...)` with `record_kind=` (step bodies,
            MATTER's clocks, CALENDAR, WITNESS deposits, CENSUS, RESOLVE's scar/crisis/accumulator writes, `_apply_write`)
  EFFECT    an `@effect_for(verb)` body (loop/effects.py::EFFECTS): it returns the `Change` `_apply_write` hands the gate
  INDEX     `World._on_logged` / `_index_logged`: derived (unhashed) indexes folded from every logged Event
Inputs are the tables the other builders wrote (kind_refs.tsv, field_sites.tsv, rosters.json, callgraph.json); this
script parses nothing new except the `.write(` calls of each def.

Columns: fold id (file:def) | kind (GATE/EFFECT/INDEX) | steps (call graph) | event kinds consumed (READ refs in the def,
literal or constant) | acts consumed (EFFECT: its verbs) | kinds emitted (EMIT refs in the def; EFFECT: its verbs' rows)
| fields written (gate rows named in the def; EFFECT: its verbs' `writes:`; plus the field-write sites attributed inside
the def) | fields read (READ sites attributed inside the def) | same-step interference (MECHANICAL: fields this def
reads that ANOTHER fold reachable from the same step writes) | idempotence note (the write modes: assign/setattr are
replace-in-place; append/aug/mutate/item accumulate) | file:line.
"""
from __future__ import annotations

import ast
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

T = lib.TRACE
FOLD_STEPS = ("CALENDAR", "MATTER", "RESOLVE", "ENCOUNTER", "WITNESS", "CENSUS")


def top_qual(q: str, classes: set) -> str:
    parts = q.split(".")
    if len(parts) > 1 and parts[0] in classes:
        return ".".join(parts[:2])
    return parts[0]


def main():
    ros = json.load(open(T / "rosters.json"))
    cgj = json.load(open(T / "callgraph.json"))
    reach = cgj["reach"]
    idx = lib.all_indexes()
    classes = {n.name for fi in idx for n in ast.walk(fi.tree) if isinstance(n, ast.ClassDef)}
    folds = {}
    # GATE folds
    for fi in idx:
        if fi.cls != "game" or fi.rel.startswith(("engine/season/boot/", "engine/season/data/")):
            continue
        for n in ast.walk(fi.tree):
            if isinstance(n, ast.Call) and lib.call_name(n) == "write" and any(k.arg == "record_kind" for k in n.keywords):
                q = top_qual(fi.qual_of(n), classes)
                if q == "World.write":
                    continue
                key = f"{fi.rel}:{q}"
                f = folds.setdefault(key, dict(id=key, kind="GATE", rel=fi.rel, qual=q, writes=set(), emits=set(), verbs=[]))
                kw = {k.arg: k.value for k in n.keywords if k.arg}
                f["writes"].add(f"{_lit(fi, kw['record_kind'])}.{_lit(fi, kw.get('fieldname'))}@{n.lineno}")
                if "emits" in kw:
                    f["emits"].add(_lit(fi, kw["emits"]))
    # EFFECT folds
    by_src = defaultdict(list)
    for v, src in ros["effects"].items():
        if " " in src:
            by_src[src].append(v)
    for src, vs in sorted(by_src.items()):
        loc, q = src.split(" ", 1)
        rel = loc.rsplit(":", 1)[0]
        key = f"{rel}:{q}"
        f = folds.setdefault(key, dict(id=key, kind="EFFECT", rel=rel, qual=q, writes=set(), emits=set(), verbs=[]))
        f["kind"] = "EFFECT"
        f["verbs"] = sorted(vs)
        for v in vs:
            r = ros["verbs"][v]
            for w in r["writes"]:
                f["writes"].add(f"{w}@verb:{v}")
            for k in set(r["emits"]) | {x for ks in r["emits_by_degree"].values() for x in ks}:
                f["emits"].add(k)
    # INDEX folds
    for q in ("World._on_logged", "World._index_logged"):
        key = f"engine/season/state/world.py:{q}"
        folds.setdefault(key, dict(id=key, kind="INDEX", rel="engine/season/state/world.py", qual=q, writes=set(), emits=set(), verbs=[]))

    # attach kind refs and field sites
    kref = defaultdict(list)
    for r in csv.DictReader(open(T / "kind_refs.tsv"), delimiter="\t"):
        rel, line = r["site"].rsplit(":", 1)
        kref[(rel, top_qual(r["qual"], classes))].append(r)
    fsite = defaultdict(list)
    for r in csv.DictReader(open(T / "field_sites.tsv"), delimiter="\t"):
        rel, line = r["site"].rsplit(":", 1)
        fsite[(rel, top_qual(r["qual"], classes))].append(r)

    rows = []
    for key, f in sorted(folds.items()):
        rel, q = f["rel"], f["qual"]
        steps = [s for s in reach.get(key, []) if s in FOLD_STEPS or s == "BOOT"]
        refs = kref.get((rel, q), [])
        consumed = sorted({r["kind"] for r in refs if not r["ctx"].startswith(("EMIT", "EARN")) and r["ctx"] != "DEF" and r["generic"] != "True"})
        emitted = set(f["emits"]) | {r["kind"] for r in refs if r["ctx"].startswith("EMIT") and r["generic"] != "True"}
        fs = fsite.get((rel, q), [])
        w_sites = [r for r in fs if r["mode"] in ("WRITE",) and r["cls"]]
        r_sites = [r for r in fs if r["mode"] == "READ" and r["cls"]]
        writes_f = sorted({f"{r['cls']}.{r['field']}" for r in w_sites})
        reads_f = sorted({f"{r['cls']}.{r['field']}" for r in r_sites})
        modes = sorted({r["sub"].split("(")[0] for r in w_sites})
        accum = [m for m in modes if m.startswith(("mutate", "aug", "item"))]
        line = _def_line(rel, q)
        rows.append(dict(fold_id=key, kind=f["kind"], line=f"{rel}:{line}", steps="/".join(steps),
                         event_kinds_consumed=consumed, acts_consumed=f["verbs"], kinds_emitted=sorted(emitted),
                         gate_rows=sorted(f["writes"]), fields_written=writes_f, fields_read=reads_f,
                         write_modes=modes, idempotence=("accumulates (" + ",".join(accum) + ")") if accum else ("replace-in-place" if modes else "-")))
    # same-step interference: fields a fold reads that another fold of a shared step writes
    writers_by_step = defaultdict(lambda: defaultdict(set))
    for r in rows:
        written = set(r["fields_written"]) | {g.split("@")[0] for g in r["gate_rows"]}
        for s in r["steps"].split("/"):
            if s:
                for fld in written:
                    writers_by_step[s][fld].add(r["fold_id"])
    for r in rows:
        hits = []
        for s in r["steps"].split("/"):
            if not s:
                continue
            for fld in r["fields_read"]:
                others = writers_by_step[s].get(fld, set()) - {r["fold_id"]}
                if others:
                    hits.append(f"{s}:{fld}<-{len(others)} other fold(s)")
        r["same_step_reads_of_others_writes"] = sorted(set(hits))
        r["n_interference"] = len(set(hits))
    header = ["fold_id", "kind", "line", "steps", "event_kinds_consumed", "acts_consumed", "kinds_emitted", "gate_rows",
              "fields_written", "fields_read", "write_modes", "idempotence", "n_interference", "same_step_reads_of_others_writes"]
    lib.write_tsv(T / "folds.tsv", header, rows)
    lib.dump(T / "folds.json", rows)
    from collections import Counter
    print(f"folds {len(rows)} {dict(Counter(r['kind'] for r in rows))}; with same-step interference {sum(1 for r in rows if r['n_interference'])}; "
          f"accumulating {sum(1 for r in rows if r['idempotence'].startswith('accum'))}")


def _def_line(rel, q):
    fi = lib.index(rel)
    for node, qq in fi._qual.items():
        if qq == q:
            return node.lineno
    return "?"


def _lit(fi, node):
    if node is None:
        return "?"
    if isinstance(node, ast.Constant):
        return str(node.value)
    v = lib.resolve_name(fi, node) if isinstance(node, (ast.Name, ast.Attribute)) else None
    return v if isinstance(v, str) else f"<{fi.snippet(node, 30)}>"


if __name__ == "__main__":
    main()
