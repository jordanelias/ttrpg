"""build_fields.py -- (2) THE STATE FIELD LEDGER -> fields.tsv, field_sites.tsv, matrix_xcheck.tsv

FIELDS. Every stored field of `World` (the `self.X =` assignments of `World.__init__`) and of every carrier in
`state/carriers.py` (dataclass fields; `Rung._DECLARED`; NamedTuple fields; `__slots__`), plus the three
dict-modelled matrix kinds (Date, DocketItem, ConveningCondition: string keys, HEURISTIC) and the properties
of those classes (marked derived=property: readers only).

ACCESS. Every `Attribute` whose attr is a tracked field name, in every scope file:
  WRITE  assign | aug | del | item (x.f[k] = / del x.f[k]) | mutate:<m> (x.f.append/extend/update/...) | setattr
  INIT   a construction `Cls(...)` of a tracked class passing the field (positional by field order, or keyword)
  REPLACE `dataclasses.replace(x, f=...)`
  READ   anything else (`getattr(x, "f")` included)
RECEIVER CLASS. Inferred per def, flow-insensitively, and the method recorded:
  TYPED   annotation, constructor, store subscript (`w.persons[..]`), store iteration (`for t in p.tenures`), `self`
  UNIQUE  the field name is declared by exactly one tracked class and by no other class in scope
  HINT    receiver variable name (w/p/t/e/c/a/rec/rung/site/office/q/sc...; table NAME_HINT)
  UNIQUE* declared by one tracked class AND by some untracked class in scope (may over-count)
  AMBIG   none of the above; every tracked class declaring the name is listed and the site counted for none
GATE STATUS of a WRITE: GATED (lexically inside a lambda/def handed to `.write(` or `Change(`), STORE (inside a
`World` method or another `state/` helper: the store primitives the gated closures call), BOOT (boot/, data/),
HARNESS, DECISION (decision/*: the chooser's own return values), CTOR (inside the class's own __init__/__post_init__),
UNGATED (anything else).
"""
from __future__ import annotations

import ast
import dataclasses
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402
import graph  # noqa: E402

T = lib.TRACE
CARRIER_MOD = "engine.season.state.carriers"
CARRIERS = ["Term", "Tenure", "StateChange", "Receipt", "Event", "Claim", "Said", "Question", "Candidate", "Scene",
            "Act", "Person", "PersonInterior", "Site", "Record", "Proposition", "Office", "Rung"]
DICT_KINDS = {"Date": ["id", "due_at", "fired", "venue", "holder", "convening_attached"],
              "DocketItem": ["date", "matter", "arrangement", "petition", "case", "arranger", "rig"],
              "ConveningCondition": ["attached"]}
MUTATORS = {"append", "extend", "insert", "remove", "pop", "clear", "update", "setdefault", "add", "discard", "sort",
            "reverse", "popitem", "__setitem__", "__delitem__"}
# positional construction order where it is not the declared field list
POSITIONAL = {"Rung": ["id", "kind"],
              "Receipt": ["subject", "mode", "driver", "field", "delta", "spec", "serial"]}
STORE_OF = {"persons": "Person", "rungs": "Rung", "offices": "Office", "sites": "Site", "records": "Record",
            "propositions": "Proposition"}
ELEM_OF = {"tenures": "Tenure", "ledger": "Claim", "log": "Event", "acts": None, "_unowned": "Tenure", "changes": "StateChange"}
NAME_HINT = {"w": "World", "world": "World", "p": "Person", "person": "Person", "t": "Tenure", "tenure": "Tenure",
             "e": "Event", "ev": "Event", "event": "Event", "c": "Claim", "claim": "Claim", "a": "Act", "act": "Act",
             "rec": "Record", "record": "Record", "rung": "Rung", "site": "Site", "off": "Office", "office": "Office",
             "q": "Question", "question": "Question", "cand": "Candidate", "sc": "Scene", "scene": "Scene",
             "prop": "Proposition", "interior": "PersonInterior", "term": "Term"}


def tracked_fields():
    import importlib
    cm = importlib.import_module(CARRIER_MOD)
    out = {}
    props = {}
    for name in CARRIERS:
        cls = getattr(cm, name)
        if hasattr(cls, "_DECLARED"):
            fs = sorted(cls._DECLARED)
        elif dataclasses.is_dataclass(cls):
            fs = [f.name for f in dataclasses.fields(cls)]
        elif hasattr(cls, "_fields"):
            fs = list(cls._fields)
        elif hasattr(cls, "__slots__"):
            fs = [s.lstrip("_") if s.startswith("_") and not s.startswith("__") else s for s in cls.__slots__]
        else:
            fs = []
        if name == "Receipt":
            fs = ["serial"]          # the rest are StateChange's (inherited); constructions credit StateChange
        out[name] = fs
        props[name] = sorted(k for k, v in vars(cls).items() if isinstance(v, property))
    # World: self.X assignments in __init__
    wf = lib.index("engine/season/state/world.py")
    wfields = []
    for node in ast.walk(wf.tree):
        if isinstance(node, ast.FunctionDef) and node.name == "__init__" and wf.qual_of(node.body[0]) == "World.__init__":
            for n in ast.walk(node):
                if isinstance(n, (ast.Assign, ast.AnnAssign)):
                    tg = n.targets if isinstance(n, ast.Assign) else [n.target]
                    for t in tg:
                        if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id == "self":
                            if t.attr not in wfields:
                                wfields.append(t.attr)
    import importlib
    W = importlib.import_module("engine.season.state.world").World
    out["World"] = wfields
    props["World"] = sorted(k for k, v in vars(W).items() if isinstance(v, property))
    return out, props


def all_class_attr_names(indexes):
    """{attr: {class names in scope declaring it}} -- for the collision test."""
    out = defaultdict(set)
    for fi in indexes:
        for node in ast.walk(fi.tree):
            if not isinstance(node, ast.ClassDef):
                continue
            for b in node.body:
                if isinstance(b, ast.AnnAssign) and isinstance(b.target, ast.Name):
                    out[b.target.id].add(node.name)
                if isinstance(b, ast.Assign):
                    for t in b.targets:
                        if isinstance(t, ast.Name) and t.id == "__slots__" and isinstance(b.value, (ast.Tuple, ast.List)):
                            for e in b.value.elts:
                                if isinstance(e, ast.Constant):
                                    out[str(e.value)].add(node.name)
                if isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if any(isinstance(d, ast.Name) and d.id == "property" for d in b.decorator_list):
                        out[b.name].add(node.name)
                    for n in ast.walk(b):
                        if isinstance(n, ast.Attribute) and isinstance(n.ctx, ast.Store) and isinstance(n.value, ast.Name) and n.value.id == "self":
                            out[n.attr].add(node.name)
    return out


def ann_class(ann, tracked):
    """Class name from an annotation node, or element class of a list[...]/tuple[...] annotation (prefixed '[]')."""
    if ann is None:
        return None
    s = ast.unparse(ann).strip("'\"")
    m = re.match(r"^(?:list|tuple|Sequence|Iterable|frozenset|set)\[(\w+)", s)
    if m and m.group(1) in tracked:
        return "[]" + m.group(1)
    for name in sorted(tracked, key=len, reverse=True):
        if re.search(rf"\b{name}\b", s):
            return name
    return None


class Typer:
    """Flow-insensitive receiver typing for one def."""

    def __init__(self, fi, d, tracked, cls_name):
        self.fi, self.tracked = fi, tracked
        self.env = {}
        if cls_name:
            self.env["self"] = cls_name
        if d is None:
            return
        args = d.args if isinstance(d, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)) else None
        if args is not None:
            for a in args.args + args.kwonlyargs + args.posonlyargs:
                c = ann_class(getattr(a, "annotation", None), tracked)
                if c:
                    self.env[a.arg] = c
        for n in ast.walk(d):
            if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
                c = self.expr_class(n.value)
                if c and not c.startswith("[]"):
                    self.env.setdefault(n.targets[0].id, c)
                elif c:
                    self.env.setdefault(n.targets[0].id, c)
            elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
                c = ann_class(n.annotation, tracked)
                if c:
                    self.env.setdefault(n.target.id, c)
            elif isinstance(n, (ast.For, ast.comprehension)):
                it = n.iter
                c = self.iter_elem(it)
                tgt = n.target
                if c:
                    if isinstance(tgt, ast.Name):
                        self.env.setdefault(tgt.id, c)
                    elif isinstance(tgt, ast.Tuple) and len(tgt.elts) == 2 and isinstance(tgt.elts[1], ast.Name) and \
                            isinstance(it, ast.Call) and isinstance(it.func, ast.Attribute) and it.func.attr == "items":
                        self.env.setdefault(tgt.elts[1].id, c)

    def expr_class(self, v):
        if isinstance(v, ast.Call):
            cn = lib.call_name(v)
            if cn in self.tracked:
                return cn
            if cn == "interior_of":
                return "PersonInterior"
            if cn == "get" and isinstance(v.func, ast.Attribute):
                return self.store_of(v.func.value)
            if cn == "replace" and v.args:
                return self.recv_class(v.args[0])
        if isinstance(v, ast.Subscript):
            return self.store_of(v.value) or (self.recv_class(v.value)[2:] if (self.recv_class(v.value) or "").startswith("[]") else None)
        if isinstance(v, ast.Name):
            return self.env.get(v.id)
        if isinstance(v, ast.Attribute) and v.attr == "w":
            return "World"
        return None

    def store_of(self, node):
        if isinstance(node, ast.Attribute) and node.attr in STORE_OF and self.recv_class(node.value) in ("World", None):
            return STORE_OF[node.attr]
        return None

    def iter_elem(self, it):
        if isinstance(it, ast.Call) and isinstance(it.func, ast.Attribute) and it.func.attr in ("values", "items"):
            return self.store_of(it.func.value)
        if isinstance(it, ast.Call) and lib.call_name(it) in ("sorted", "list", "reversed", "tuple") and it.args:
            return self.iter_elem(it.args[0])
        if isinstance(it, ast.Attribute) and it.attr in ELEM_OF and ELEM_OF[it.attr]:
            return ELEM_OF[it.attr]
        if isinstance(it, ast.Name):
            c = self.env.get(it.id)
            if c and c.startswith("[]"):
                return c[2:]
        return None

    def recv_class(self, node):
        if isinstance(node, ast.Name):
            return self.env.get(node.id)
        if isinstance(node, ast.Subscript):
            s = self.store_of(node.value)
            if s:
                return s
        if isinstance(node, ast.Attribute):
            if node.attr == "w":
                return "World"
            if isinstance(node.value, ast.Name) and node.value.id == "self" and node.attr == "w":
                return "World"
        if isinstance(node, ast.Call):
            return self.expr_class(node)
        return None


def gate_status(fi, node, effect_quals):
    rel = fi.rel
    if fi.cls == "harness":
        return "HARNESS"
    if rel.startswith(("engine/season/boot/", "engine/season/data/")):
        return "BOOT"
    if rel.startswith("engine/season/decision/"):
        return "DECISION"
    # lexical gate: a lambda/def in the chain handed to write(...) or Change(...)
    names_handed = set()
    for anc in fi.chain(node):
        if isinstance(anc, ast.Lambda):
            for up in fi.chain(anc):
                if isinstance(up, ast.Call) and lib.call_name(up) in ("write", "Change", "effect_body_observed"):
                    return "GATED"
                if isinstance(up, ast.stmt):
                    break
        if isinstance(anc, (ast.FunctionDef, ast.AsyncFunctionDef)):
            scope = fi.enclosing_def(anc) or fi.tree
            for n in ast.walk(scope):
                if isinstance(n, ast.Call) and lib.call_name(n) in ("write", "Change"):
                    for a in list(n.args) + [k.value for k in n.keywords]:
                        if isinstance(a, ast.Name) and a.id == anc.name:
                            return "GATED"
            q = fi._qual.get(anc, "")
            if q.endswith(("__init__", "__post_init__", "__setattr__")):
                return "CTOR"
    if rel.startswith("engine/season/state/"):
        return "STORE"
    return "UNGATED"


def is_copy_receiver(fi, node) -> bool:
    """The written object was made by `copy.copy`/`copy.deepcopy`/`replace` in the same def (not world state)."""
    recv = node.value if isinstance(node, ast.Attribute) else (node.args[0] if isinstance(node, ast.Call) and node.args else None)
    while isinstance(recv, ast.Subscript):
        recv = recv.value
    if not isinstance(recv, ast.Name):
        return False
    d = fi.enclosing_def(node)
    if d is None:
        return False
    for n in ast.walk(d):
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == recv.id for t in n.targets) \
                and isinstance(n.value, ast.Call) and lib.call_name(n.value) in ("copy", "deepcopy", "replace"):
            return True
    return False


_VIA = {}
CALL_INDEX: dict = defaultdict(list)


def gated_via_callers(fi, node, idx, depth=0) -> str:
    """For an UNGATED write inside def D: if EVERY call site of D's name in scope is itself GATED (inside a closure handed
    to `.write(`/`Change(`) or recursively so (depth <= 3), the write runs under the gate: GATED-VIA-CALLER."""
    d = fi.enclosing_def(node)
    if d is None or depth > 3:
        return ""
    name = d.name
    key = (fi.rel, fi._qual.get(d), depth)
    if key in _VIA:
        return _VIA[key]
    _VIA[key] = ""
    if not CALL_INDEX:
        for f2 in idx:
            if f2.cls == "harness":
                continue
            for n in ast.walk(f2.tree):
                if isinstance(n, ast.Call):
                    cn = lib.call_name(n)
                    if cn:
                        CALL_INDEX[cn].append((f2, n))
    parent = fi.enclosing_def(d)

    def same_target(f2, n):
        if f2 is fi and fi.enclosing_def(n) is d:
            return False                       # recursion inside D itself
        if parent is not None:                 # a nested def is callable only inside its parent
            return f2 is fi and any(x is parent for x in fi.chain(n))
        if f2 is fi:
            return True
        fn = n.func
        if isinstance(fn, ast.Name):
            return f2.imports.get(name, (None, None))[0] == fi.mod
        if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name):
            imp = f2.imports.get(fn.value.id)
            return imp is not None and (imp[0] if imp[1] is None else f"{imp[0]}.{imp[1]}") == fi.mod
        return False
    calls = [(f2, n) for f2, n in CALL_INDEX.get(name, ()) if same_target(f2, n)]
    if not calls:
        return ""
    ok = True
    for f2, n in calls:
        g = gate_status(f2, n, None)
        if g in ("GATED", "STORE", "CTOR"):
            continue
        if g == "UNGATED" and gated_via_callers(f2, n, idx, depth + 1):
            continue
        ok = False
        break
    _VIA[key] = f"GATED-VIA-CALLER({len(calls)})" if ok else ""
    return _VIA[key]


CLASSES_IN_SCOPE: set = set()
CALLERS: dict = defaultdict(set)
IDX: list = []


def main():
    ros = json.load(open(T / "rosters.json"))
    run = json.load(open(T / "run_probe.json")) if (T / "run_probe.json").exists() else []
    tracked, props = tracked_fields()
    idx = lib.all_indexes()
    IDX.extend(idx)
    owners = defaultdict(set)
    for c, fs in tracked.items():
        for f in fs:
            owners[f].add(c)
    for c, ps in props.items():
        for f in ps:
            owners[f].add(c)
    class_attrs = all_class_attr_names(idx)
    for fi in idx:
        for n in ast.walk(fi.tree):
            if isinstance(n, ast.ClassDef):
                CLASSES_IN_SCOPE.add(n.name)
    tracked_names = set(tracked) | {"World"}
    cg, reach, _ = graph.build()
    for src, dsts in cg.edges.items():
        for d in dsts:
            CALLERS[d].add(src)
    effect_quals = sorted({(src.split(":")[0], src.split(" ", 1)[1]) for src in ros["effects"].values() if " " in src})
    eff_verbs = defaultdict(list)
    for v, src in ros["effects"].items():
        if " " in src:
            eff_verbs[(src.split(":")[0], src.split(" ", 1)[1])].append(v)

    sites = []
    typers = {}
    for fi in idx:
        for node in ast.walk(fi.tree):
            if isinstance(node, ast.Attribute) and node.attr in owners:
                rec = classify_access(fi, node)
                if rec is None:
                    continue
                cls, method = attribute_class(fi, node, node.value, owners, class_attrs, tracked_names, typers)
                sites.append(make_site(fi, node, node.attr, cls, method, rec, owners, effect_quals, eff_verbs, reach))
            elif isinstance(node, ast.Call):
                cn = lib.call_name(node)
                # setattr / object.__setattr__ / getattr with literal names
                if cn in ("setattr", "__setattr__", "getattr") and len(node.args) >= 2 and isinstance(node.args[1], ast.Constant) \
                        and isinstance(node.args[1].value, str) and node.args[1].value in owners:
                    f = node.args[1].value
                    cls, method = attribute_class(fi, node, node.args[0], owners, class_attrs, tracked_names, typers)
                    mode = ("READ", "getattr") if cn == "getattr" else ("WRITE", "setattr")
                    sites.append(make_site(fi, node, f, cls, method, mode, owners, effect_quals, eff_verbs, reach))
                # constructions
                if cn in tracked and cn != "World":
                    order = POSITIONAL.get(cn, tracked[cn])
                    given = [order[i] for i in range(min(len(node.args), len(order)))] + [k.arg for k in node.keywords if k.arg in order or k.arg in tracked[cn]]
                    for f in given:
                        owner = "StateChange" if cn == "Receipt" and f != "serial" else cn
                        sites.append(make_site(fi, node, f, owner, "TYPED", ("INIT", f"{cn}()"), owners, effect_quals, eff_verbs, reach))
                if cn == "replace" and node.args:
                    for k in node.keywords:
                        if k.arg in owners:
                            cls, method = attribute_class(fi, node, node.args[0], owners, class_attrs, tracked_names, typers, f=k.arg)
                            sites.append(make_site(fi, node, k.arg, cls, method, ("REPLACE", "replace()"), owners, effect_quals, eff_verbs, reach))
    # dict-modelled kinds (HEURISTIC string keys, in defs whose source names dates/docket)
    for fi in idx:
        for d in [n for n in ast.walk(fi.tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]:
            src = ast.unparse(d)
            if "dates" not in src and "docket" not in src:
                continue
            for n in ast.walk(d):
                if fi.enclosing_def(n) is not d and not isinstance(n, ast.Lambda) and fi.enclosing_def(n, lambdas=True) is not d:
                    pass
                key = None
                mode = None
                keys_found = []

                def strkey(x):
                    if isinstance(x, ast.Constant) and isinstance(x.value, str):
                        return x.value
                    if isinstance(x, (ast.Name, ast.Attribute)):     # a constant naming the key (`DOCKET_ARRANGEMENT`)
                        v = lib.resolve_name(fi, x)
                        return v if isinstance(v, str) else None
                    return None
                if isinstance(n, ast.Subscript) and strkey(n.slice) is not None:
                    keys_found = [(strkey(n.slice), ("WRITE", "item") if isinstance(n.ctx, (ast.Store, ast.Del)) else ("READ", "item"))]
                elif isinstance(n, ast.Call) and lib.call_name(n) in ("get", "__setitem__") and n.args and strkey(n.args[0]) is not None:
                    keys_found = [(strkey(n.args[0]), ("WRITE", "setitem") if lib.call_name(n) == "__setitem__" else ("READ", "get"))]
                elif isinstance(n, ast.Dict):
                    keys_found = [(strkey(k), ("INIT", "dict-literal")) for k in n.keys if k is not None and strkey(k) is not None]
                elif isinstance(n, ast.Call) and lib.call_name(n) == "dict":
                    keys_found = [(k.arg, ("INIT", "dict(kw)")) for k in n.keywords if k.arg]
                for key, mode in keys_found:
                  for dk, keys in DICT_KINDS.items():
                      if key in keys and (("dates" in src and dk == "Date") or ("docket" in src and dk == "DocketItem")
                                          or (dk == "ConveningCondition" and "attached" in src)):
                          if fi.enclosing_def(n) is not d:
                              continue
                          sites.append(make_site(fi, n, key, dk, "HEURISTIC", mode, owners, effect_quals, eff_verbs, reach))

    # ---- aggregate
    run_writes = defaultdict(int)
    for r in run:
        for k, n in r["writes"].items():
            run_writes[k.split("@")[0]] += n
    matrix = ros["matrix"]
    allfields = [(c, f, "field") for c in sorted(tracked) for f in tracked[c]] + \
                [(c, f, "property") for c in sorted(props) for f in props[c]] + \
                [(c, f, "dict-key") for c in sorted(DICT_KINDS) for f in DICT_KINDS[c]]
    by = defaultdict(list)
    for s in sites:
        if s["cls"]:
            by[(s["cls"], s["field"])].append(s)
    ambig = defaultdict(list)
    for s in sites:
        if not s["cls"]:
            ambig[s["field"]].append(s)
    tests_src = {t: (lib.REPO / t).read_text() for t in lib.test_files()}
    gate_rows = gate_write_rows(idx)
    rows = []
    for c, f, kind in allfields:
        ss = by.get((c, f), [])
        w_ = [s for s in ss if s["mode"] in ("WRITE",) and s["fcls"] == "game"]
        init = [s for s in ss if s["mode"] in ("INIT", "REPLACE") and s["fcls"] == "game"]
        rd_rt = [s for s in ss if s["mode"] == "READ" and s["fcls"] == "game" and s["tier"] == "runtime"]
        if c == "PersonInterior":
            # decision/ annotates its person parameter `Person` and is handed a PersonInterior (carriers.interior_of):
            # a Person-typed read in decision/ (or loop/deliberate.py) is a read of the interior's copy.
            rd_rt += [s for s in by.get(("Person", f), []) if s["mode"] == "READ" and s["fcls"] == "game"
                      and s["site"].startswith(("engine/season/decision/", "engine/season/loop/deliberate.py"))]
        rd_other = [s for s in ss if s["mode"] == "READ" and s["fcls"] == "game" and s["tier"] != "runtime"]
        hw = [s for s in ss if s["fcls"] == "harness"]
        mrow = matrix.get(f"{c}.{f}") or (matrix.get(f"{c}.exists") if f == "exists" else None)
        mkey = f"{c}.{f}" if f"{c}.{f}" in matrix else ""
        gate_sites = gate_rows.get(f"{c}.{f}", [])
        verb_writers = sorted(v for v, r in ros["verbs"].items() if f"{c}.{f}" in r["writes"])
        am = ambig.get(f, [])
        amb_cands = sorted({x for s in am for x in s["cands"]}) if am else []
        tpat = re.compile(rf"\.{re.escape(f)}\b") if kind != "dict-key" else re.compile(rf"['\"]{re.escape(f)}['\"]")
        ntest = sum(1 for s in tests_src.values() if tpat.search(s))
        ungated = [s for s in w_ if s["gate"] == "UNGATED" and s["tier"] == "runtime"]
        rows.append(dict(
            cls=c, field=f, kind=kind, subsystem=field_subsystem(c, f),
            matrix_row=mkey, matrix_line=(matrix[mkey]["line"] if mkey else ""), matrix_steps=(",".join(matrix[mkey]["steps"]) if mkey else ""),
            matrix_emits=(",".join(matrix[mkey]["emits"]) if mkey else ""),
            gate_write_sites=gate_sites, verb_writers=verb_writers,
            n_writers=len(w_), writer_sites=[fmt(s) for s in w_], n_init=len(init), init_sites=[fmt(s) for s in init][:40],
            n_readers=len(rd_rt), reader_sites=[fmt(s) for s in rd_rt], loader_boot_readers=[fmt(s) for s in rd_other],
            harness_sites=len(hw), ambiguous_name_sites=len(am), ambiguous_candidates=amb_cands, test_files_mentioning=ntest,
            run_gate_writes=run_writes.get(f"{c}.{f}", 0) if mkey else "",
            written_never_read="Y" if (w_ or init) and not rd_rt and kind != "property" and not am else ("Y?" if (w_ or init) and not rd_rt and am else ""),
            read_never_written="Y" if rd_rt and not w_ and not init and kind not in ("property",) else "",
            only_default="Y" if not w_ and not init and kind == "field" else "",
            ungated_runtime_writes=len(ungated),
            matrix_row_unwritten="Y" if mkey and matrix[mkey]["steps"] and not gate_sites and not verb_writers and not w_ else "",
            writer_without_row="Y" if c in ("Person", "Rung", "Site", "Record", "Office", "Tenure", "Proposition") and kind == "field"
                                      and not mkey and any(s["tier"] == "runtime" and s["gate"].startswith(("GATED", "UNGATED")) for s in w_) else "",
        ))
    header = ["cls", "field", "kind", "subsystem", "matrix_row", "matrix_line", "matrix_steps", "matrix_emits", "gate_write_sites",
              "verb_writers", "n_writers", "writer_sites", "n_init", "init_sites", "n_readers", "reader_sites",
              "loader_boot_readers", "harness_sites", "ambiguous_name_sites", "ambiguous_candidates", "test_files_mentioning",
              "run_gate_writes", "written_never_read", "read_never_written", "only_default", "ungated_runtime_writes",
              "matrix_row_unwritten", "writer_without_row"]
    lib.write_tsv(T / "fields.tsv", header, rows)
    lib.write_tsv(T / "field_sites.tsv", ["cls", "field", "site", "mode", "sub", "method", "cands", "gate", "tier", "fcls", "qual", "steps", "row", "callers", "snippet"],
                  sorted(sites, key=lambda s: (s["cls"] or "~", s["field"], s["site"], s["mode"])))
    xrows = matrix_xcheck(ros, rows, gate_rows, idx, run_writes, tracked)
    lib.dump(T / "fields.json", rows)
    print(f"fields {len(rows)} ({sum(1 for r in rows if r['kind']=='field')} stored, {sum(1 for r in rows if r['kind']=='property')} properties, "
          f"{sum(1 for r in rows if r['kind']=='dict-key')} dict keys); access sites {len(sites)}; ambiguous-name sites {sum(len(v) for v in ambig.values())}; matrix rows {len(xrows)}")
    for flag in ("written_never_read", "read_never_written", "only_default", "matrix_row_unwritten", "writer_without_row"):
        print(f"  {flag}: {sum(1 for r in rows if r[flag])}")
    print(f"  fields with ungated runtime writes: {sum(1 for r in rows if r['ungated_runtime_writes'])}")


def fmt(s):
    return (f"{s['site']} [{s['mode']}:{s['sub']}|{s['gate']}|{s['method']}] {s['qual']}" + (f" row={s['row']}" if s["row"] else "")
            + (f" callers={s['callers']}" if s.get("callers") else ""))


def classify_access(fi, node):
    p = fi.parent.get(node)
    if isinstance(node.ctx, ast.Store):
        if isinstance(p, ast.AugAssign) and p.target is node:
            return ("WRITE", "aug")
        return ("WRITE", "assign")
    if isinstance(node.ctx, ast.Del):
        return ("WRITE", "del")
    # a conditional receiver: `(a.tenures if x else b).append(t)` writes `a.tenures`
    cur, up = node, p
    while isinstance(up, (ast.IfExp, ast.BoolOp)) and (getattr(up, "body", None) is cur or getattr(up, "orelse", None) is cur
                                                        or cur in getattr(up, "values", ())):
        cur, up = up, fi.parent.get(up)
    if cur is not node and isinstance(up, ast.Attribute) and up.value is cur:
        gp = fi.parent.get(up)
        if isinstance(gp, ast.Call) and gp.func is up and up.attr in MUTATORS:
            return ("WRITE", f"mutate:{up.attr}(conditional receiver)")
    if isinstance(p, ast.Attribute) and p.value is node:
        gp = fi.parent.get(p)
        if isinstance(gp, ast.Call) and gp.func is p and p.attr in MUTATORS:
            return ("WRITE", f"mutate:{p.attr}")
        return ("READ", "attr")
    if isinstance(p, ast.Subscript) and p.value is node:
        if isinstance(p.ctx, (ast.Store, ast.Del)):
            return ("WRITE", "item")
        gp = fi.parent.get(p)
        if isinstance(gp, ast.AugAssign) and gp.target is p:
            return ("WRITE", "item-aug")
    return ("READ", "load")


def attribute_class(fi, node, recv, owners, class_attrs, tracked_names, typers, f=None):
    if f is None:
        f = node.attr if isinstance(node, ast.Attribute) else node.args[1].value
    cands = owners.get(f, set())
    d = fi.enclosing_def(node, lambdas=False)
    key = id(d) if d is not None else id(fi)
    ty = typers.get(key)
    if ty is None:
        clsname = None
        if d is not None:
            q = fi._qual.get(d, "")
            top = q.split(".")[0]
            # `self` is typed to the enclosing class whatever it is: a tracked class gives TYPED, any other
            # class (SeasonDriver, _Believed, ...) gives TYPED-OTHER and the site is attributed to no carrier.
            clsname = top if (top in tracked_names or top in CLASSES_IN_SCOPE) else None
        ty = Typer(fi, d, tracked_names, clsname)
        typers[key] = ty
    c = ty.recv_class(recv)
    if c and c.startswith("[]"):
        c = None
    if c in cands:
        return c, "TYPED"
    if c and c not in cands:
        return None, f"TYPED-OTHER:{c}"
    if isinstance(recv, ast.Attribute) and isinstance(recv.value, ast.Name) and recv.value.id == "self" and recv.attr == "w":
        return ("World", "TYPED") if "World" in cands else (None, "TYPED-OTHER:World")
    if len(cands) == 1:
        only = next(iter(cands))
        others = class_attrs.get(f, set()) - tracked_names - {only}
        return only, ("UNIQUE" if not others else "UNIQUE*")
    if isinstance(recv, ast.Name) and NAME_HINT.get(recv.id) in cands:
        return NAME_HINT[recv.id], "HINT"
    return None, "AMBIG"


def make_site(fi, node, f, cls, method, mode, owners, effect_quals, eff_verbs, reach):
    m, sub = mode
    gate = gate_status(fi, node, effect_quals) if m == "WRITE" else ""
    if gate == "UNGATED" and is_copy_receiver(fi, node):
        gate = "COPY"
    if gate == "UNGATED":
        gate = gated_via_callers(fi, node, IDX) or gate
    row = ""
    if m == "WRITE" and gate == "GATED":
        row = enclosing_write_row(fi, node)
        if not row:
            for (rel, q), vs in eff_verbs.items():
                if rel == fi.rel and (fi.qual_of(node) == q or fi.qual_of(node).startswith(q + ".")):
                    row = "effect:" + ",".join(sorted(vs))
    q = fi.qual_of(node)
    tier = "runtime"
    if q == "<module>":
        tier = "derive"
    elif fi.rel.startswith(("engine/season/data/", "engine/season/manifest/")):
        tier = "loader"
    elif fi.rel.startswith("engine/season/boot/"):
        tier = "boot"
    steps = graph.steps_of(reach, f"{fi.rel}:{q}")
    callers = ""
    if gate == "UNGATED":
        cs = sorted(CALLERS.get(f"{fi.rel}:{q}", ()))
        callers = ";".join(c.replace("engine/season/", "") for c in cs[:6]) + (f";+{len(cs)-6}" if len(cs) > 6 else "")
    return dict(cls=cls, field=f, site=lib.site(fi, node), mode=m, sub=sub, method=method, callers=callers,
                cands=sorted(owners.get(f, ())) if not cls else [], gate=gate, tier=tier, fcls=fi.cls, qual=q,
                steps="/".join(s for s in steps if s != "SEASON_END"), row=row, snippet=fi.snippet(fi.stmt_of(node) or node, 120))


def enclosing_write_row(fi, node):
    for anc in fi.chain(node):
        if isinstance(anc, ast.Call) and lib.call_name(anc) == "write":
            kw = {k.arg: k.value for k in anc.keywords if k.arg}
            rk, fl = kw.get("record_kind"), kw.get("fieldname")
            if rk is not None and fl is not None:
                return f"{_lit(fi, rk)}.{_lit(fi, fl)}"
    # a named closure handed to a write: find the write that names it
    d = fi.enclosing_def(node, lambdas=True)
    while d is not None:
        name = getattr(d, "name", None)
        scope = fi.enclosing_def(d) or fi.tree
        if name:
            for n in ast.walk(scope):
                if isinstance(n, ast.Call) and lib.call_name(n) == "write":
                    names = [a for a in list(n.args) + [k.value for k in n.keywords]]
                    hit = any(isinstance(a, ast.Name) and a.id == name for a in names) or any(
                        isinstance(a, ast.Call) and lib.call_name(a) == "Change" and any(isinstance(x, ast.Name) and x.id == name for x in a.args)
                        for a in names)
                    if hit:
                        kw = {k.arg: k.value for k in n.keywords if k.arg}
                        if kw.get("record_kind") is not None:
                            return f"{_lit(fi, kw['record_kind'])}.{_lit(fi, kw.get('fieldname'))}"
        d = fi.enclosing_def(d, lambdas=True)
    return ""


def _lit(fi, node):
    if node is None:
        return "?"
    if isinstance(node, ast.Constant):
        return str(node.value)
    v = lib.resolve_name(fi, node) if isinstance(node, (ast.Name, ast.Attribute)) else None
    return v if isinstance(v, str) else f"<{fi.snippet(node, 30)}>"


def gate_write_rows(idx):
    """{"Kind.field": ["site qual [emits=...]"]} for every `.write(` call carrying record_kind/fieldname."""
    out = defaultdict(list)
    for fi in idx:
        for n in ast.walk(fi.tree):
            if isinstance(n, ast.Call) and lib.call_name(n) == "write":
                kw = {k.arg: k.value for k in n.keywords if k.arg}
                if "record_kind" not in kw:
                    continue
                key = f"{_lit(fi, kw['record_kind'])}.{_lit(fi, kw.get('fieldname'))}"
                em = _lit(fi, kw["emits"]) if "emits" in kw else "-"
                out[key].append(f"{lib.site(fi, n)} {fi.qual_of(n)} [{fi.cls}] emits={em}")
    return out


def field_subsystem(c, f):
    if c in ("World",):
        return "seams/write gate"
    if c in ("Claim", "Said"):
        return "epistemics"
    if c in ("Question", "Candidate", "Scene", "PersonInterior"):
        return "chooser"
    if c in ("Event", "StateChange", "Receipt", "Act", "Term"):
        return "seams/write gate"
    if c in ("Office", "Tenure"):
        return "governance/factions"
    if c in ("Rung", "Site", "Date", "DocketItem", "ConveningCondition"):
        return "settlements/economy" if c in ("Rung", "Site") else "world clock/occasions"
    if c == "Record":
        return "epistemics"
    if c == "Proposition":
        return "social contest"
    if c == "Person":
        return {"body": "personal combat", "body_ceiling": "personal combat", "capability": "personal combat",
                "stance": "social contest", "ledger": "epistemics", "scar": "epistemics", "conviction": "epistemics",
                "pursuits": "chooser", "weight": "settlements/economy", "travel_leg": "settlements/economy",
                "tenures": "governance/factions"}.get(f, "chooser")
    return "other"


def matrix_xcheck(ros, rows, gate_rows, idx, run_writes, tracked):
    out = []
    fieldrow = {(r["cls"], r["field"]): r for r in rows}
    for key, m in sorted(ros["matrix"].items()):
        c, f = key.split(".", 1)
        fr = fieldrow.get((c, f))
        verbs = sorted(v for v, r in ros["verbs"].items() if key in r["writes"])
        verbs_live = [v for v in verbs if v in set(ros["resolvable"])]
        gs = gate_rows.get(key, [])
        on_class = (c in tracked and (f in tracked[c] or f == "exists")) or c in DICT_KINDS
        out.append(dict(
            row=key, line=m["line"], steps=",".join(m["steps"]), emits=",".join(m["emits"]), unproduced=m.get("unproduced") or "",
            gate_write_sites=gs, n_gate_write_sites=len(gs), verb_writers=verbs, resolvable_verb_writers=verbs_live,
            field_on_class="Y" if on_class else "N",
            field_mutation_sites=(fr["writer_sites"] if fr else []), n_field_mutation_sites=(fr["n_writers"] if fr else 0),
            run_gate_writes=run_writes.get(key, 0),
            row_never_written="Y" if m["steps"] and not gs and not verbs and not (fr and fr["n_writers"]) else "",
            stepless_row="Y" if not m["steps"] else "",
        ))
    # writers with no row: gate writes naming a pair outside the matrix
    for key, gs in sorted(gate_rows.items()):
        if key not in ros["matrix"]:
            out.append(dict(row=key, line="", steps="", emits="", unproduced="", gate_write_sites=gs, n_gate_write_sites=len(gs),
                            verb_writers=[], resolvable_verb_writers=[], field_on_class="", field_mutation_sites=[],
                            n_field_mutation_sites=0, run_gate_writes=run_writes.get(key, 0), row_never_written="",
                            stepless_row="", writer_without_row="Y (gate write names a pair outside write_matrix.yaml)"))
    for r in rows:
        if r["writer_without_row"]:
            out.append(dict(row=f"{r['cls']}.{r['field']}", line="", steps="", emits="", unproduced="", gate_write_sites=[],
                            n_gate_write_sites=0, verb_writers=[], resolvable_verb_writers=[], field_on_class="Y",
                            field_mutation_sites=r["writer_sites"], n_field_mutation_sites=r["n_writers"], run_gate_writes="",
                            row_never_written="", stepless_row="", writer_without_row="Y (runtime field write, no matrix row)"))
    lib.write_tsv(T / "matrix_xcheck.tsv", ["row", "line", "steps", "emits", "unproduced", "n_gate_write_sites", "gate_write_sites",
                                             "verb_writers", "resolvable_verb_writers", "field_on_class", "n_field_mutation_sites",
                                             "field_mutation_sites", "run_gate_writes", "row_never_written", "stepless_row",
                                             "writer_without_row"], out)
    return out


if __name__ == "__main__":
    main()
