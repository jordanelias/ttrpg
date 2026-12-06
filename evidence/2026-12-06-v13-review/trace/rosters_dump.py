"""rosters_dump.py -- the RUNTIME half of the trace: what the engine's own loaders derive, read by import.

Writes rosters.json:
  event_kinds      {kind: [provenance, ...]}      -- data/verbs.py::EVENT_KINDS and the column each member came from
  probe_kinds      [kind]                         -- harness/probes.py::PROBE_KINDS (apparatus-only kinds)
  verbs            {verb: {...}}                  -- every VerbRow column the trace reads, + verb_table.yaml line
  matrix           {"Kind.field": {...}}          -- data/matrix.py::MATRIX rows, + write_matrix.yaml line
  kind_constants   [{definer, name, line, kinds}] -- every module-level constant in scope whose value is, or holds, a
                                                     roster kind (found by walking each module's namespace and keeping
                                                     the module whose AST assigns the name)
  effects          {verb: "file:line qualname"}   -- loop/effects.py::EFFECTS
  predicates       {verb: "file:line qualname"}   -- loop/predicates.py::REQUIRES_PREDICATES
  resolvable       [verb]                         -- loop/driver.py::resolvable_verbs()
  composition      {role: {...}}                  -- references/module_contracts.yaml composition_roles + runtime signature
  query_entries    [...]                          -- the `require_entries` list SeasonDriver checks
  import_errors    {module: error}
"""
from __future__ import annotations

import ast
import inspect
import sys
from dataclasses import fields
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yaml  # noqa: E402

import lib  # noqa: E402

REPO = lib.REPO


def yaml_lines(path: Path, top: str, keyfield: str | None) -> dict:
    """{key: line} for the entries of `top` in a YAML file (line = 1-based line of the entry)."""
    node = yaml.compose(path.read_text())
    out = {}
    for k, v in node.value:
        if k.value != top:
            continue
        if isinstance(v, yaml.SequenceNode):
            for item in v.value:
                key = None
                for kk, vv in item.value:
                    if kk.value == keyfield:
                        key = vv.value
                if key is not None:
                    out[key] = item.start_mark.line + 1
        elif isinstance(v, yaml.MappingNode):
            for kk, vv in v.value:
                out[kk.value] = kk.start_mark.line + 1
    return out


def matrix_lines(path: Path) -> dict:
    node = yaml.compose(path.read_text())
    out = {}
    for k, v in node.value:
        if k.value != "rows":
            continue
        for item in v.value:
            d = {kk.value: vv for kk, vv in item.value}
            kind = d["kind"].value
            fld = d["field"].value
            out[f"{kind}.{fld}"] = item.start_mark.line + 1
    return out


def src_of(fn) -> str:
    try:
        f = inspect.getsourcefile(fn)
        line = inspect.getsourcelines(fn)[1]
        rel = Path(f).resolve().relative_to(REPO).as_posix()
        return f"{rel}:{line} {fn.__qualname__}"
    except Exception as exc:
        return f"?:{exc}"


def main() -> int:
    import importlib
    errors = {}
    # import every module in scope so every module-level constant exists
    for rel in lib.scope_files():
        m = lib.modname(rel)
        try:
            importlib.import_module(m)
        except Exception as exc:
            errors[m] = f"{type(exc).__name__}: {exc}"[:300]

    from engine.season.data import verbs as V
    from engine.season.data import matrix as M
    from engine.season.data import rosters as R
    from engine.season.loop.driver import resolvable_verbs
    from engine.season.loop.effects import EFFECTS
    from engine.season.loop.predicates import REQUIRES_PREDICATES
    try:
        from engine.season.harness.probes import PROBE_KINDS
    except Exception as exc:
        PROBE_KINDS = ()
        errors["probes.PROBE_KINDS"] = str(exc)

    vlines = yaml_lines(REPO / "engine/season/verb_table.yaml", "verbs", "verb")
    mlines = matrix_lines(REPO / "engine/season/write_matrix.yaml")

    prov: dict = {}
    for name, row in sorted(V.VERB_TABLE.items()):
        for k in row.emits:
            prov.setdefault(k, set()).add(f"verb:{name}:emits")
        for d, ks in row.emits_by_degree.items():
            for k in ks:
                prov.setdefault(k, set()).add(f"verb:{name}:emits[{d}]")
        for k in row.emits_on_refusal:
            prov.setdefault(k, set()).add(f"verb:{name}:emits_on_refusal")
        for c, ks in row.refusals_by_clause.items():
            for k in ks:
                prov.setdefault(k, set()).add(f"verb:{name}:emits_on_refusal[{c}]")
        for k in row.draw_kinds:
            prov.setdefault(k, set()).add(f"verb:{name}:draw")
    for (kind, fld), mrow in sorted(M.MATRIX.items()):
        for k in mrow.emits:
            prov.setdefault(k, set()).add(f"matrix:{kind}.{fld}")
    for key, k in sorted(R.FOLD_KINDS.items()):
        prov.setdefault(k, set()).add(f"rosters.fold_kinds:{key}")
    for key, k in sorted(R.LOGGED_KINDS.items()):
        prov.setdefault(k, set()).add(f"rosters.logged_kinds:{key}")
    assert set(prov) == set(V.EVENT_KINDS), (sorted(set(prov) ^ set(V.EVENT_KINDS)))

    verbs = {}
    for name, row in sorted(V.VERB_TABLE.items()):
        verbs[name] = dict(
            line=vlines.get(name),
            stratum=row.stratum, eligibility=list(row.eligibility), requires=row.requires,
            requires_typed=None if row.requires_typed is None else repr(row.requires_typed)[:400],
            requires_named=list(getattr(row.requires_typed, "names", ()) or ()) if row.requires_typed is not None else [],
            writes=list(row.writes), writes_by_degree={k: list(v) for k, v in row.writes_by_degree.items()},
            emits=list(row.emits), emits_by_degree={k: list(v) for k, v in row.emits_by_degree.items()},
            emits_on_refusal=list(row.emits_on_refusal),
            refusals_by_clause={k: list(v) for k, v in row.refusals_by_clause.items()},
            draw_kinds=list(row.draw_kinds), contests=row.contests, counterparty=row.counterparty,
            beneficiary=row.beneficiary, referent_class=row.referent_class, capability=row.capability,
            observes=[repr(o)[:120] for o in row.observes], proceeds=bool(row.proceeds),
            regard_sign=row.regard_sign, public=row.public, domain=list(row.domain) if row.domain else [],
            operation=row.operation, effect_decline_note=bool(row.effect_decline_note),
            requires_decline_note=bool(row.requires_decline_note),
            known_person_operands=list(row.known_person_operands()),
        )
    matrix = {}
    for (kind, fld), mrow in sorted(M.MATRIX.items()):
        matrix[f"{kind}.{fld}"] = dict(line=mlines.get(f"{kind}.{fld}"), steps=sorted(s.value for s in mrow.steps),
                                       emits=list(mrow.emits),
                                       unproduced=getattr(mrow, "unproduced", None))

    kinds = set(V.EVENT_KINDS) | set(PROBE_KINDS)
    # every module-level constant holding a kind
    consts = []
    for rel in lib.scope_files():
        fi = lib.index(rel)
        mod = lib.runtime_module(fi.mod)
        if isinstance(mod, Exception):
            continue
        for name, line in sorted(fi.module_level_defs.items()):
            if not hasattr(mod, name):
                continue
            v = getattr(mod, name)
            ks = kinds_in(v, kinds)
            if ks:
                consts.append(dict(definer=rel, name=name, line=line, kinds=sorted(ks),
                                   scalar=isinstance(v, str), size=len(ks)))

    effects = {v: src_of(fn) for v, fn in sorted(EFFECTS.items())}
    preds = {}
    for v, entry in sorted(REQUIRES_PREDICATES.items()):
        fn = entry if callable(entry) else getattr(entry, "fn", None) or getattr(entry, "predicate", None)
        preds[v] = src_of(fn) if fn else repr(entry)[:120]

    comp = {}
    cdoc = yaml.safe_load((REPO / "references/module_contracts.yaml").read_text())
    clines = yaml_lines(REPO / "references/module_contracts.yaml", "composition_roles", None)
    for role, row in sorted((cdoc.get("composition_roles") or {}).items()):
        tgt = row.get("target", "")
        sig = None
        tsrc = None
        try:
            mname, fname = tgt.split(":")
            fn = getattr(importlib.import_module(mname), fname)
            sig = str(inspect.signature(fn))
            tsrc = src_of(fn)
        except Exception as exc:
            sig = f"? {type(exc).__name__}: {exc}"[:200]
        comp[role] = dict(line=clines.get(role), target=tgt, entry=row.get("entry"), verb=row.get("verb"),
                          needed_by=(row.get("needed_by") or "")[:600], signature=sig, target_src=tsrc)

    qe = []
    try:
        from engine.season.queries import world_q
        from engine.season.seam.wrappers import sigma
        from engine.season.loop import effects_combat
        from engine.season.loop.matter import STEP_CALLS
        for src, lst in (("world_q.QUERY_ENTRIES", world_q.QUERY_ENTRIES), ("sigma.QUERY_ENTRIES", sigma.QUERY_ENTRIES),
                         ("effects_combat.QUERY_ENTRIES", effects_combat.QUERY_ENTRIES), ("matter.STEP_CALLS", STEP_CALLS)):
            for e in lst:
                qe.append(dict(source=src, entry=repr(e)[:200]))
    except Exception as exc:
        errors["query_entries"] = str(exc)

    providers = {}
    prizes = {}
    module_entries = {}
    try:
        from engine.season.manifest import PROVIDERS, resolve as _mres, MODULE_ENTRIES
        providers = {f"{r}/{m}": src_of(fn) for (r, m), fn in sorted(PROVIDERS.items())}
        for v, r in sorted(verbs.items()):
            if r["contests"] and r["contests"] not in prizes:
                row = _mres("contest", r["contests"]) or {}
                prizes[r["contests"]] = dict(provider=row.get("provider"), module_entry=row.get("module_entry"),
                                             heard_by=row.get("heard_by"), opposed_by=row.get("opposed_by"))
        for role, fn in sorted(MODULE_ENTRIES.items()):
            module_entries[role] = src_of(fn) if callable(fn) else repr(fn)[:120]
    except Exception as exc:
        errors["providers"] = f"{type(exc).__name__}: {exc}"

    lib.dump(lib.TRACE / "rosters.json", dict(
        providers=providers, prizes=prizes, module_entries=module_entries,
        event_kinds={k: sorted(v) for k, v in sorted(prov.items())},
        probe_kinds=sorted(PROBE_KINDS),
        verbs=verbs, matrix=matrix, kind_constants=consts, effects=effects, predicates=preds,
        resolvable=sorted(resolvable_verbs()), composition=comp, query_entries=qe,
        retired_matrix=[r if isinstance(r, str) else r.get("name") for r in
                        (yaml.safe_load((REPO / "engine/season/write_matrix.yaml").read_text()).get("retired") or [])],
        import_errors=errors))
    print(f"event kinds {len(prov)}, probe kinds {len(PROBE_KINDS)}, verbs {len(verbs)}, matrix rows {len(matrix)}, "
          f"kind constants {len(consts)}, effects {len(effects)}, predicates {len(preds)}, resolvable {len(resolvable_verbs())}, "
          f"composition roles {len(comp)}, import errors {len(errors)}")
    return 0


def kinds_in(v, kinds) -> set:
    try:
        if isinstance(v, str):
            return {v} if v in kinds else set()
        if isinstance(v, (frozenset, set, tuple, list)):
            out = set()
            for x in v:
                if isinstance(x, str) and x in kinds:
                    out.add(x)
                elif isinstance(x, (tuple, list, frozenset, set)):
                    out |= {y for y in x if isinstance(y, str) and y in kinds}
            return out
        if isinstance(v, dict) or hasattr(v, "items") and hasattr(v, "keys") and not isinstance(v, type):
            out = set()
            for k, x in list(v.items()):
                if isinstance(k, str) and k in kinds:
                    out.add(k)
                if isinstance(x, str) and x in kinds:
                    out.add(x)
                elif isinstance(x, (tuple, list, frozenset, set)):
                    out |= {y for y in x if isinstance(y, str) and y in kinds}
            return out
    except Exception:
        return set()
    return set()


if __name__ == "__main__":
    raise SystemExit(main())
