"""lib.py -- the shared index every trace script reads. NO JUDGEMENT LIVES HERE: it parses, resolves
names, classifies a reference's syntactic context, and builds a name-resolved static call graph.

Scope (SCOPE_GLOBS): engine/season/**/*.py and modules/**/*.py, tests excluded from the production
scan; tests are scanned separately (TEST_DIRS) only to answer "does any test mention X".

File classes:
  game     -- engine/season/{state,loop,queries,decision,seam,data,boot,manifest}/, epistemic.py,
              gaps.py, trace_log.py, __init__.py, and modules/ (Layer 2)
  harness  -- engine/season/harness/ (apparatus; FLAGGED, never counted as a production reader)
  test     -- engine/season/tests/, tests/, modules/*/tests/

Determinism: every walk is sorted; no set is iterated unsorted into output.
"""
from __future__ import annotations

import ast
import importlib
import json
import os
import re
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

REPO = Path(os.environ.get("TTRPG_REPO", "/home/user/ttrpg"))
TRACE = Path(__file__).resolve().parent
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

KIND_RE = re.compile(r"^[a-z][a-z0-9_]*\.[a-z][a-z0-9_]*$")
TEST_DIRS = ["engine/season/tests", "tests", "modules"]   # modules: only its */tests/* files


def file_class(rel: str) -> str:
    if "/tests/" in rel or rel.startswith("tests/") or rel.split("/")[-1].startswith("test_"):
        return "test"
    if rel.startswith("engine/season/harness/"):
        return "harness"
    return "game"


def scope_files() -> list[str]:
    out = []
    for root in ("engine/season", "modules"):
        for p in sorted((REPO / root).rglob("*.py")):
            rel = p.relative_to(REPO).as_posix()
            if "__pycache__" in rel:
                continue
            if file_class(rel) == "test":
                continue
            out.append(rel)
    return sorted(out)


def test_files() -> list[str]:
    out = []
    for root in ("engine/season/tests", "tests"):
        for p in sorted((REPO / root).rglob("*.py")):
            rel = p.relative_to(REPO).as_posix()
            if "__pycache__" not in rel:
                out.append(rel)
    for p in sorted((REPO / "modules").rglob("*.py")):
        rel = p.relative_to(REPO).as_posix()
        if "/tests/" in rel and "__pycache__" not in rel:
            out.append(rel)
    return sorted(set(out))


def modname(rel: str) -> str:
    m = rel[:-3].replace("/", ".")
    if m.endswith(".__init__"):
        m = m[: -len(".__init__")]
    return m


# --------------------------------------------------------------------------------------------
# per-file index
# --------------------------------------------------------------------------------------------
class FileIndex:
    def __init__(self, rel: str):
        self.rel = rel
        self.cls = file_class(rel)
        self.mod = modname(rel)
        self.src = (REPO / rel).read_text()
        self.lines = self.src.splitlines()
        self.tree = ast.parse(self.src, filename=rel)
        self.parent: dict = {}
        for node in ast.walk(self.tree):
            for ch in ast.iter_child_nodes(node):
                self.parent[ch] = node
        self.docstrings = set()
        for node in ast.walk(self.tree):
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                b = node.body
                if b and isinstance(b[0], ast.Expr) and isinstance(b[0].value, ast.Constant) and isinstance(b[0].value.value, str):
                    self.docstrings.add(b[0].value)
            # bare string expressions (comment-strings) anywhere are not code either
            if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                self.docstrings.add(node.value)
        self.imports = self._imports()
        self.module_level_defs = self._module_level_defs()
        self._qual = {}
        self._build_qual()

    # local name -> (module, attr|None)
    def _imports(self) -> dict:
        out = {}
        pkg = self.mod if self.rel.endswith("__init__.py") else self.mod.rsplit(".", 1)[0]
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    out[a.asname or a.name.split(".")[0]] = (a.name if a.asname else a.name.split(".")[0], None)
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    base = pkg.split(".")
                    if node.level > 1:
                        base = base[: -(node.level - 1)]
                    m = ".".join(base + ([node.module] if node.module else []))
                else:
                    m = node.module or ""
                for a in node.names:
                    if a.name == "*":
                        continue
                    out[a.asname or a.name] = (m, a.name)
        return out

    def _module_level_defs(self) -> dict:
        out = {}
        for node in self.tree.body:
            tgts = []
            if isinstance(node, ast.Assign):
                tgts = node.targets
            elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
                tgts = [node.target]
            for t in tgts:
                for n in ast.walk(t):
                    if isinstance(n, ast.Name):
                        out.setdefault(n.id, node.lineno)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                out.setdefault(node.name, node.lineno)
        return out

    def _build_qual(self):
        def walk(node, prefix):
            for ch in ast.iter_child_nodes(node):
                if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    q = f"{prefix}.{ch.name}" if prefix else ch.name
                    self._qual[ch] = q
                    walk(ch, q)
                elif isinstance(ch, ast.Lambda):
                    q = f"{prefix}.<lambda@{ch.lineno}>" if prefix else f"<lambda@{ch.lineno}>"
                    self._qual[ch] = q
                    walk(ch, q)
                else:
                    walk(ch, prefix)
        walk(self.tree, "")

    def enclosing_def(self, node, lambdas=False):
        n = self.parent.get(node)
        while n is not None:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                return n
            if lambdas and isinstance(n, ast.Lambda):
                return n
            n = self.parent.get(n)
        return None

    def qual_of(self, node) -> str:
        d = self.enclosing_def(node)
        return self._qual.get(d, "<module>") if d is not None else "<module>"

    def chain(self, node):
        n = self.parent.get(node)
        while n is not None:
            yield n
            n = self.parent.get(n)

    def stmt_of(self, node):
        n = node
        while n is not None and not isinstance(n, ast.stmt):
            n = self.parent.get(n)
        return n

    def snippet(self, node, width=150) -> str:
        try:
            s = ast.unparse(node)
        except Exception:
            s = self.lines[node.lineno - 1].strip()
        s = " ".join(s.split())
        return s if len(s) <= width else s[: width - 1] + "…"


@lru_cache(maxsize=None)
def index(rel: str) -> FileIndex:
    return FileIndex(rel)


def all_indexes(include_tests=False):
    files = scope_files() + (test_files() if include_tests else [])
    return [index(f) for f in files]


# --------------------------------------------------------------------------------------------
# runtime name resolution (module namespaces)
# --------------------------------------------------------------------------------------------
@lru_cache(maxsize=None)
def runtime_module(mod: str):
    try:
        return importlib.import_module(mod)
    except Exception as exc:  # recorded by callers
        return exc


def resolve_name(fi: FileIndex, node):
    """The runtime object a Name/Attribute refers to at module scope of `fi`, or None.
    Function-local names are NOT resolved (returns None) unless they are module-level names."""
    if isinstance(node, ast.Name):
        d = fi.enclosing_def(node, lambdas=True)
        # a name assigned locally in the function shadows the module name
        if d is not None and _assigned_in(d, node.id):
            return None
        m = runtime_module(fi.mod)
        if isinstance(m, Exception):
            return None
        return getattr(m, node.id, None) if hasattr(m, node.id) else None
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
        base = node.value.id
        imp = fi.imports.get(base)
        if imp is None:
            return None
        modn, attr = imp
        target = modn if attr is None else f"{modn}.{attr}"
        m = runtime_module(target)
        if isinstance(m, Exception):
            return None
        return getattr(m, node.attr, None)
    return None


@lru_cache(maxsize=None)
def _assigned_names(defnode_id):
    return None


_ASSIGN_CACHE: dict = {}


def _assigned_in(defnode, name: str) -> bool:
    key = id(defnode)
    s = _ASSIGN_CACHE.get(key)
    if s is None:
        s = set()
        if isinstance(defnode, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            args = defnode.args
            for a in args.args + args.kwonlyargs + args.posonlyargs:
                s.add(a.arg)
            if args.vararg:
                s.add(args.vararg.arg)
            if args.kwarg:
                s.add(args.kwarg.arg)
        for n in ast.walk(defnode):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
                s.add(n.id)
        _ASSIGN_CACHE[key] = s
    return name in s


# --------------------------------------------------------------------------------------------
# context classification of a reference to a KIND (literal or constant)
# --------------------------------------------------------------------------------------------
EMIT_CALLS = {"Event": "EMIT:Event()", "_act_events": "EMIT:act", "refuse": "EMIT:act", "ev": "EMIT:act",
              "Ev": "EMIT:Event()"}   # `Ev`: harness/probes.py's Event builder
EARN_CALLS = {"entity": "EARN:Subject", "Subject": "EARN:Subject", "death_subjects": "EARN:Subject", "edge": "EARN:Subject"}


def call_name(call: ast.Call) -> str:
    f = call.func
    if isinstance(f, ast.Name):
        return f.id
    if isinstance(f, ast.Attribute):
        return f.attr
    return ""


def classify_kind_ref(fi: FileIndex, node) -> tuple[str, str]:
    """(context, snippet) for a reference `node` to an Event kind / predicate value.

    context is one of:
      EMIT:Event()   -- inside an `Event(...)` construction (its kind argument or anywhere in it)
      EMIT:write     -- the `emits=` keyword of a `.write(...)` call (World.write: the gate's emission)
      EMIT:act       -- an argument of `_act_events(...)`, `refuse(...)` or `ev(...)` (loop/resolve.py's act path)
      EARN:Subject   -- the `earns` of a `Subject(...)`/`Subject.entity(...)`/`death_subjects(...)` (an extra kind a gate write emits)
      READ:index     -- first argument of `last_emission_of(...)`
      READ:compare   -- an operand of a comparison (`==`, `!=`, `in`, `not in`)
      READ:startswith-- argument of `.startswith(...)`
      DEF            -- the value of a module-level assignment (a constant's definition)
      ARG:<callee>   -- an argument of another call (dispatch or lookup; read the snippet)
      OTHER          -- anything else (read the snippet)
    """
    stmt = fi.stmt_of(node)
    # PASS 1 -- an emitting construct ANYWHERE between the reference and its statement wins (a kind used inside
    # the id hash `H(... f"{KIND}:...")` of an `Event(...)` is part of that emission, not a separate read).
    prev = node
    for anc in fi.chain(node):
        if isinstance(anc, ast.keyword):
            call = fi.parent.get(anc)
            if anc.arg == "emits" and isinstance(call, ast.Call) and call_name(call) == "write":
                return "EMIT:write", fi.snippet(call)
            if anc.arg == "earns":
                return "EARN:Subject", fi.snippet(call)
        if isinstance(anc, ast.Call) and prev is not anc.func:
            cn = call_name(anc)
            if cn in EMIT_CALLS:
                return EMIT_CALLS[cn], fi.snippet(anc)
            if cn in EARN_CALLS:
                return EARN_CALLS[cn], fi.snippet(anc)
        if isinstance(anc, ast.stmt):
            break
        prev = anc
    # PASS 2 -- the nearest enclosing construct
    prev = node
    for anc in fi.chain(node):
        if isinstance(anc, ast.Call):
            cn = call_name(anc)
            if cn == "last_emission_of" and anc.args and (prev is anc.args[0] or _contains(anc.args[0], node)):
                return "READ:index", fi.snippet(anc)
            if cn == "startswith" and prev is not anc.func:
                return "READ:startswith", fi.snippet(anc)
            if prev is not anc.func:
                return f"ARG:{cn or '?'}", fi.snippet(anc)
        if isinstance(anc, ast.Compare):
            return "READ:compare", fi.snippet(anc)
        if isinstance(anc, (ast.comprehension,)) and prev is anc.iter:
            return "READ:iterate", fi.snippet(fi.parent.get(anc) or anc)
        if isinstance(anc, ast.stmt):
            break
        prev = anc
    if isinstance(stmt, (ast.Assign, ast.AnnAssign)) and fi.parent.get(stmt) is fi.tree:
        return "DEF", fi.snippet(stmt)
    if isinstance(stmt, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
        return "ASSIGN", fi.snippet(stmt)
    if isinstance(stmt, ast.Return):
        return "RETURN", fi.snippet(stmt)
    return "OTHER", fi.snippet(stmt if stmt is not None else node)


def _contains(tree, node) -> bool:
    return any(n is node for n in ast.walk(tree))


def site(fi: FileIndex, node) -> str:
    return f"{fi.rel}:{node.lineno}"


# --------------------------------------------------------------------------------------------
# static call graph (name-resolved; over-approximation stated in README)
# --------------------------------------------------------------------------------------------
class CallGraph:
    """Nodes are `(rel, qualname)` of every def in scope. Edges resolve:
      * `f(...)` where `f` is a module-level def of the same file, or an imported name whose target module
        is in scope and defines it;
      * `mod.f(...)` where `mod` is an imported module alias in scope;
      * `self.f(...)` -> a method `f` of the enclosing class, or, in a loop/ module, a SeasonDriver-bound step
        function (loop/driver.py's binding list), or a World method when the enclosing class is World;
      * `w.f(...)` / `self.w.f(...)` / `world.f(...)` -> `World.f` if World defines `f`;
      * a nested def called by name inside its parent.
    Every other attribute call is UNRESOLVED and counted, never guessed."""

    DRIVER_BOUND = {"calendar": "engine/season/loop/calendar.py:calendar",
                    "matter": "engine/season/loop/matter.py:matter",
                    "deliberate": "engine/season/loop/deliberate.py:deliberate",
                    "resolve": "engine/season/loop/resolve.py:resolve",
                    "encounter": "engine/season/loop/encounter.py:encounter",
                    "witness": "engine/season/loop/witness.py:witness",
                    "census": "engine/season/loop/census.py:census",
                    "_eligible": "engine/season/loop/resolve.py:_eligible",
                    "_admits": "engine/season/loop/resolve.py:_admits",
                    "_occasion_ids": "engine/season/loop/resolve.py:_occasion_ids",
                    "_fold": "engine/season/loop/resolve.py:_fold",
                    "_apply_write": "engine/season/loop/resolve.py:_apply_write",
                    "_survives": "engine/season/loop/resolve.py:_survives",
                    "_contest": "engine/season/loop/resolve.py:_contest",
                    "_grade": "engine/season/loop/resolve.py:_grade"}

    def __init__(self, indexes):
        self.defs = {}          # key -> (fi, node)
        self.by_file_name = defaultdict(dict)   # rel -> {qual: key}
        self.edges = defaultdict(set)
        self.unresolved = defaultdict(int)
        self.world_methods = set()
        for fi in indexes:
            for node, q in fi._qual.items():
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    key = f"{fi.rel}:{q}"
                    self.defs[key] = (fi, node)
                    self.by_file_name[fi.rel][q] = key
                    if fi.rel == "engine/season/state/world.py" and q.startswith("World."):
                        self.world_methods.add(q.split(".", 1)[1])
        self.rel_of_mod = {fi.mod: fi.rel for fi in indexes}
        for key, (fi, node) in sorted(self.defs.items()):
            self._edges_of(key, fi, node)

    def _target(self, modn, name):
        rel = self.rel_of_mod.get(modn)
        if rel is None:
            return None
        return self.by_file_name[rel].get(name)

    def _edges_of(self, key, fi, node):
        q = key.split(":", 1)[1]
        cls = q.split(".")[0] if "." in q else None
        for n in ast.walk(node):
            if not isinstance(n, ast.Call):
                continue
            # skip calls inside nested defs: they belong to the nested def (also walked)
            encl = fi.enclosing_def(n)
            if encl is not node:
                continue
            f = n.func
            tgt = None
            if isinstance(f, ast.Name):
                # nested def in this def?
                nested = f"{q}.{f.id}"
                if nested in self.by_file_name[fi.rel]:
                    tgt = self.by_file_name[fi.rel][nested]
                elif f.id in fi.module_level_defs and f.id in self.by_file_name[fi.rel]:
                    tgt = self.by_file_name[fi.rel][f.id]
                elif f.id in fi.imports:
                    m, a = fi.imports[f.id]
                    if a is not None:
                        tgt = self._target(m, a)
                    # class construction: map to __init__/__post_init__ if present
                    if tgt is None and a is not None:
                        tgt = self._target(m, f"{a}.__init__") or self._target(m, f"{a}.__post_init__")
                if tgt is None and f.id in fi.module_level_defs:
                    tgt = self.by_file_name[fi.rel].get(f"{f.id}.__init__") or self.by_file_name[fi.rel].get(f"{f.id}.__post_init__")
            elif isinstance(f, ast.Attribute):
                v = f.value
                if isinstance(v, ast.Name) and v.id in fi.imports and fi.imports[v.id][1] is None:
                    tgt = self._target(fi.imports[v.id][0], f.attr)
                elif isinstance(v, ast.Name) and v.id in fi.imports:
                    m, a = fi.imports[v.id]
                    tgt = self._target(f"{m}.{a}", f.attr) or self._target(m, f"{a}.{f.attr}")
                elif isinstance(v, ast.Name) and v.id == "self":
                    if cls and f"{cls}.{f.attr}" in self.by_file_name[fi.rel]:
                        tgt = self.by_file_name[fi.rel][f"{cls}.{f.attr}"]
                    elif f.attr in self.DRIVER_BOUND and fi.rel.startswith("engine/season/loop/"):
                        tgt = self.DRIVER_BOUND[f.attr]
                    elif f.attr in self.world_methods and fi.rel == "engine/season/state/world.py":
                        tgt = f"engine/season/state/world.py:World.{f.attr}"
                elif (isinstance(v, ast.Name) and v.id in ("w", "world")) or (
                        isinstance(v, ast.Attribute) and v.attr == "w"):
                    if f.attr in self.world_methods:
                        tgt = f"engine/season/state/world.py:World.{f.attr}"
            if tgt and tgt in self.defs:
                self.edges[key].add(tgt)
            else:
                self.unresolved[key] += 1

    def reach(self, roots) -> dict:
        """{key: frozenset(root labels)} for every def reachable from each labelled root."""
        out = defaultdict(set)
        for label, root in roots.items():
            seen = {root}
            stack = [root]
            while stack:
                k = stack.pop()
                out[k].add(label)
                for t in self.edges.get(k, ()):
                    if t not in seen:
                        seen.add(t)
                        stack.append(t)
        return out


def nested_defs(fi: FileIndex, node):
    """Every def/lambda lexically inside `node` (closures belong to their parent for write purposes)."""
    for n in ast.walk(node):
        if n is not node and isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            yield n


def dump(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True, default=str)


def write_tsv(path, header, rows):
    def cell(v):
        if isinstance(v, (list, tuple, set, frozenset)):
            v = " ; ".join(str(x) for x in v)
        s = "" if v is None else str(v)
        return s.replace("\t", " ").replace("\n", " ")
    with open(path, "w") as f:
        f.write("\t".join(header) + "\n")
        for r in rows:
            f.write("\t".join(cell(r.get(h)) for h in header) + "\n")
