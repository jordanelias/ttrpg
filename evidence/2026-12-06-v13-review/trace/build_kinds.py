"""build_kinds.py -- (1) THE EVENT/CLAIM KIND LEDGER -> kinds.tsv, kind_refs.tsv, claim_sites.tsv, unrostered_kinds.tsv

EVENT KINDS. The universe is `data/verbs.py::EVENT_KINDS` (the engine's own derived roster: every verb row's
emission columns, write_matrix.yaml `emits:`, rosters.yaml `fold_kinds` and `logged_kinds`) plus
`harness/probes.py::PROBE_KINDS` (apparatus-only, flagged). A kind-shaped literal NOT in that universe that
sits in a kind context (`.kind`, `emits=`, `Event(`, `last_emission_of`) is listed in unrostered_kinds.tsv.

A REFERENCE to a kind is (a) a string literal equal to it (docstrings and bare string statements excluded), or
(b) a Name/Attribute that resolves, through the module's runtime namespace, to a module-level constant whose value
is the kind or holds it (rosters.json `kind_constants`). Each reference is classified by its syntactic context
(lib.classify_kind_ref). Function-local variables are NOT resolved; the emission columns of the verb table are
added as data-driven emitters instead (they reach the log through `loop/resolve.py::_act_events`).

EMITTER: an EMIT:* or EARN:* reference, or a verb-table emission column. FANNED: whether the Event reaches
WITNESS's `events` argument (act path: yes; gate write at CALENDAR/MATTER: yes; gate write at RESOLVE/ENCOUNTER/
WITNESS/CENSUS: log-only; a hand-built Event: yes only if the same def appends it to a non-log list or returns it).
FOLD: (i) the generic event-kind deposit `loop/witness.py` (Claim with predicate `e.kind`) for every FANNED kind
not in rosters.yaml `undeposited_kinds`; (ii) a kind-specific READ reference inside a def reachable from a
non-DELIBERATE step whose body (closures included) calls the gate (`.write(` with `record_kind=`) -- the
record_kind.fieldname pairs it writes are the fold's fields.
READER: every other non-DEF reference in a game file (harness and tests reported separately). A reference through
a constant of >= GENERIC_SIZE kinds (the derived all-kind rosters) is a GENERIC reader, counted, not listed.

CLAIM KINDS (predicate families). Every `Claim(...)` and `Observation(...)` construction in scope; the predicate
argument is resolved to a literal, a constant, a stem (`f"stem:{x}"`, `STEM + x`), the event-kind family (`e.kind`),
or DYNAMIC (the expression is recorded). Readers of a family are references to its literal/stem/constant.
"""
from __future__ import annotations

import ast
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402
import graph  # noqa: E402

GENERIC_SIZE = 90
FLAGS = ("emitted_never_folded", "folded_never_emitted", "read_never_emitted", "emitter_unreachable", "log_only",
         "log_only_unread", "field_written_never_read", "field_read_never_written", "test_only_reader",
         "harness_only_emitter", "never_in_run")
FLAG_HEADER = ["class", "kind", "subsystem", "roster_provenance", "n_emitters", "emitter_sites", "earn_sites",
               "fanned_to_witness", "fold_sites", "fold_fields", "n_readers", "reader_sites", "claim_predicate_readers",
               "generic_reader_refs", "loader_derive_refs", "harness_reader_sites", "n_test_files", "test_files",
               "n_yaml_mentions", "yaml_mentions", "run_emitted", "run_witnessed", "run_claims"] + list(FLAGS)
T = lib.TRACE


def load():
    ros = json.load(open(T / "rosters.json"))
    run = json.load(open(T / "run_probe.json")) if (T / "run_probe.json").exists() else []
    return ros, run


# ---------------------------------------------------------------------------------------------------
# subsystem assignment (documented rule; README §subsystems)
# ---------------------------------------------------------------------------------------------------
GOV_OVERRIDE = {"issue", "petition", "open_case", "declare", "determine", "surrender", "seize", "covenant", "commit",
                "challenge", "comply", "evade / defy", "tie / knot", "arrest", "pardon", "release"}
MASS_OVERRIDE = {"marshal"}
EFFECT_FILE_SUB = {"effects_governance.py": "governance/factions", "effects_army.py": "mass battle",
                   "effects_economy.py": "settlements/economy", "effects_founding.py": "settlements/economy",
                   "effects_migration.py": "settlements/economy", "effects_information.py": "epistemics",
                   "effects_combat.py": "personal combat"}
PROVIDER_SUB = {"personal_combat": "personal combat", "mass_battle": "mass battle", "social_contest": "social contest"}
NOUN_SUB = {
    "date": "world clock/occasions", "docket": "world clock/occasions", "term": "world clock/occasions",
    "condition": "settlements/economy", "stores": "settlements/economy", "yield": "settlements/economy",
    "site": "settlements/economy", "weight": "settlements/economy", "travel": "settlements/economy",
    "rung": "settlements/economy", "standing": "governance/factions", "claim": "epistemics",
    "person": "settlements/economy", "scar": "epistemics", "conviction": "epistemics", "coherence": "social contest",
    "stance": "social contest", "pursuit": "epistemics", "capability": "personal combat", "body": "personal combat",
    "act": "seams/write gate", "tenure": "governance/factions", "office": "governance/factions",
    "remit": "governance/factions", "record": "epistemics", "proposition": "epistemics", "matter": "governance/factions",
    "army": "mass battle", "field": "mass battle", "plague": "harness", "sitting": "harness", "dispensation": "governance/factions",
    "petition": "governance/factions", "faction": "governance/factions",
}


def verb_subsystem(v, ros) -> str:
    r = ros["verbs"][v]
    if v in GOV_OVERRIDE:
        return "governance/factions"
    if v in MASS_OVERRIDE:
        return "mass battle"
    if r["capability"] == "inquiry":
        return "fieldwork"
    if r["contests"]:
        prov = (ros["prizes"].get(r["contests"]) or {}).get("provider")
        if r["contests"] == "a seat":
            return "governance/factions"
        if prov in PROVIDER_SUB:
            return PROVIDER_SUB[prov]
    eff = ros["effects"].get(v, "")
    f = eff.split(":")[0].rsplit("/", 1)[-1]
    if f in EFFECT_FILE_SUB:
        return EFFECT_FILE_SUB[f]
    return "epistemics"


def file_subsystem(rel: str) -> str:
    r = rel.replace("engine/season/", "")
    if r.startswith("loop/effects_"):
        return EFFECT_FILE_SUB.get(r.split("/")[-1], "seams/write gate")
    if r.startswith("decision/"):
        return "chooser"
    if r.startswith("state/") or r.startswith("seam/contest") or r.startswith("seam/ladder") or r.startswith("manifest/"):
        return "seams/write gate"
    if "wrappers/combat" in r or rel.startswith("modules/combat"):
        return "personal combat"
    if "wrappers/mass_battle" in r or rel.startswith("modules/mass_battle"):
        return "mass battle"
    if "wrappers/fieldwork" in r or rel.startswith("modules/fieldwork"):
        return "fieldwork"
    if "wrappers/sigma" in r or rel.startswith("modules/social_contest"):
        return "social contest"
    if rel.startswith("modules/settlements"):
        return "settlements/economy"
    if r in ("loop/witness.py", "epistemic.py") or r.startswith("queries/person_q"):
        return "epistemics"
    if r in ("loop/calendar.py",):
        return "world clock/occasions"
    if r in ("loop/matter.py", "loop/census.py"):
        return "settlements/economy"
    return "seams/write gate" if r.startswith("loop/") else "other"


# ---------------------------------------------------------------------------------------------------
def build_const_map(ros):
    """object identity / str value -> [(definer, name, kinds)]"""
    by_id = {}
    by_val = defaultdict(list)
    for c in ros["kind_constants"]:
        mod = lib.runtime_module(lib.modname(c["definer"]))
        v = getattr(mod, c["name"], None)
        entry = (c["definer"], c["name"], tuple(c["kinds"]))
        if isinstance(v, str):
            by_val[v].append(entry)
        else:
            by_id[id(v)] = entry
    return by_id, by_val


def write_pairs_in(fi, defnode):
    """record_kind.fieldname pairs of every `.write(` call lexically inside `defnode` (closures included)."""
    out = []
    for n in ast.walk(defnode):
        if isinstance(n, ast.Call) and lib.call_name(n) == "write":
            kw = {k.arg: k.value for k in n.keywords if k.arg}
            rk, fl = kw.get("record_kind"), kw.get("fieldname")
            if rk is None and len(n.args) >= 5:
                rk, fl = n.args[3], n.args[4]
            if rk is None:
                continue
            rks = lit(fi, rk)
            fls = lit(fi, fl) if fl is not None else "?"
            out.append(f"{rks}.{fls}")
    return sorted(set(out))


def gate_emits_in(fi, defnode) -> bool:
    """Does `defnode`'s OUTERMOST enclosing def contain a `.write(...)` carrying `emits=`?"""
    top = defnode
    while True:
        up = fi.enclosing_def(top)
        if up is None:
            break
        top = up
    for n in ast.walk(top):
        if isinstance(n, ast.Call) and lib.call_name(n) == "write" and any(k.arg == "emits" for k in n.keywords):
            return True
    return False


def _in_effect(rf, effect_quals) -> bool:
    for rel, q in effect_quals:
        if rf["rel"] == rel and (rf["qual"] == q or rf["qual"].startswith(q + ".")):
            return True
    return False


def reader_tier(rf) -> str:
    """runtime | loader | derive | boot -- where a non-emitting reference sits."""
    if rf["qual"] == "<module>":
        return "derive"
    r = rf["rel"]
    if r.startswith(("engine/season/data/", "engine/season/manifest/")):
        return "loader"
    if r.startswith("engine/season/boot/"):
        return "boot"
    return "runtime"


def lit(fi, node):
    if isinstance(node, ast.Constant):
        return str(node.value)
    v = lib.resolve_name(fi, node) if isinstance(node, (ast.Name, ast.Attribute)) else None
    if isinstance(v, str):
        return v
    return "<" + fi.snippet(node, 40) + ">"


def ledger_append_in(defnode) -> bool:
    for n in ast.walk(defnode):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ("append", "extend") \
                and isinstance(n.func.value, ast.Attribute) and n.func.value.attr == "ledger":
            return True
    return False


def emitted_event_fate(fi, node) -> str:
    """For an `Event(...)` construction: RETURNED (appended to a non-log list / returned / in a returned
    comprehension) or LOG-ONLY (only `.log.append`) or UNKNOWN."""
    call = node if isinstance(node, ast.Call) else None
    for anc in fi.chain(node):
        if isinstance(anc, ast.Call) and lib.call_name(anc) == "Event":
            call = anc
            break
    if call is None:
        return "UNKNOWN"
    st = fi.stmt_of(call)
    if isinstance(st, ast.Return):
        return "RETURNED"
    d = fi.enclosing_def(call)
    var = None
    if isinstance(st, (ast.Assign, ast.AnnAssign)):
        tgt = st.targets[0] if isinstance(st, ast.Assign) else st.target
        if isinstance(tgt, ast.Name):
            var = tgt.id
    # the Event built directly inside an append/extend call
    par = fi.parent.get(call)
    if isinstance(par, ast.Call) and lib.call_name(par) in ("append", "extend"):
        recv = par.func.value if isinstance(par.func, ast.Attribute) else None
        if recv is not None and not (isinstance(recv, ast.Attribute) and recv.attr == "log"):
            return "RETURNED"
    if var is None or d is None:
        return "UNKNOWN"
    log_only = True
    for n in ast.walk(d):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ("append", "extend"):
            args = n.args
            if any(isinstance(a, ast.Name) and a.id == var for a in args) or any(
                    isinstance(a, (ast.List, ast.Tuple)) and any(isinstance(e, ast.Name) and e.id == var for e in a.elts) for a in args):
                recv = n.func.value
                if not (isinstance(recv, ast.Attribute) and recv.attr == "log"):
                    log_only = False
        if isinstance(n, ast.Return) and n.value is not None and any(isinstance(x, ast.Name) and x.id == var for x in ast.walk(n.value)):
            log_only = False
    if log_only:
        return "LOG-ONLY"
    # RETURNED one level up is not enough: if every call site of this def discards its return value (a bare
    # expression statement, e.g. matter.py `_standing_crossings(w)`), the Event never reaches a list WITNESS reads.
    name = getattr(d, "name", None)
    if name and fi.enclosing_def(d) is None:
        sites = []
        for f2 in lib.all_indexes():
            if f2.cls == "harness":
                continue
            for n in ast.walk(f2.tree):
                if isinstance(n, ast.Call) and lib.call_name(n) == name and (f2 is fi or f2.imports.get(name, (None,))[0] == fi.mod):
                    sites.append(isinstance(f2.parent.get(n), ast.Expr))
        if sites and all(sites):
            return "LOG-ONLY(return discarded by every caller)"
    return "RETURNED"


def main():
    ros, run = load()
    kinds_roster = set(ros["event_kinds"])
    probe = set(ros["probe_kinds"])
    KINDS = kinds_roster | probe
    undeposited = set(next((c["kinds"] for c in ros["kind_constants"] if c["name"] == "UNDEPOSITED_KINDS"), []))
    resolvable = set(ros["resolvable"])
    cg, reach, _ = graph.build()
    by_id, by_val = build_const_map(ros)
    effect_quals = sorted({(src.split(":")[0], src.split(" ", 1)[1]) for src in ros["effects"].values() if " " in src})
    const_size = {(c["definer"], c["name"]): c["size"] for c in ros["kind_constants"]}

    refs = []          # every reference
    unrostered = []
    for fi in lib.all_indexes():
        for node in ast.walk(fi.tree):
            hit = None
            via = "literal"
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and node not in fi.docstrings:
                if node.value in KINDS:
                    hit = [node.value]
                elif lib.KIND_RE.match(node.value) and not node.value.endswith((".yaml", ".py", ".json", ".md", ".txt", ".tsv")):
                    ctx, snip = lib.classify_kind_ref(fi, node)
                    if ctx.startswith(("EMIT", "EARN", "READ:index")) or ".kind" in snip or "emits" in snip:
                        unrostered.append(dict(literal=node.value, site=lib.site(fi, node), cls=fi.cls,
                                               qual=fi.qual_of(node), ctx=ctx, snippet=snip))
            elif isinstance(node, (ast.Name, ast.Attribute)) and isinstance(getattr(node, "ctx", None), ast.Load):
                if isinstance(node, ast.Attribute) and not isinstance(node.value, ast.Name):
                    continue
                if isinstance(fi.parent.get(node), ast.Attribute) and fi.parent[node].value is node:
                    continue      # `NAME.attr` -- the attribute access is the reference, handled as Attribute
                v = lib.resolve_name(fi, node)
                if v is None:
                    continue
                entry = None
                if isinstance(v, str):
                    if v in KINDS and by_val.get(v):
                        nm = node.id if isinstance(node, ast.Name) else node.attr
                        ents = [e for e in by_val[v] if e[1] == nm] or by_val[v]
                        entry = ents[0]
                else:
                    entry = by_id.get(id(v))
                if entry is None:
                    continue
                definer, cname, ks = entry
                if fi.rel == definer and isinstance(fi.stmt_of(node), (ast.Assign, ast.AnnAssign)) and \
                        fi.parent.get(fi.stmt_of(node)) is fi.tree and _is_target_name(fi.stmt_of(node), cname):
                    continue
                hit = list(ks)
                via = f"{cname}({len(ks)})" + ("" if fi.rel == definer else f"@{definer.replace('engine/season/', '')}")
            if not hit:
                continue
            ctx, snip = lib.classify_kind_ref(fi, node)
            d = fi.enclosing_def(node)
            q = fi.qual_of(node)
            key = f"{fi.rel}:{q}"
            steps = graph.steps_of(reach, key)
            generic = via != "literal" and len(hit) >= GENERIC_SIZE
            for k in hit:
                refs.append(dict(kind=k, rel=fi.rel, line=node.lineno, qual=q, cls=fi.cls, ctx=ctx, via=via,
                                 steps=steps, generic=generic, snippet=snip,
                                 writes=write_pairs_in(fi, d) if d is not None else [],
                                 ledger=ledger_append_in(d) if d is not None else False,
                                 fate=emitted_event_fate(fi, node) if ctx == "EMIT:Event()" else "",
                                 gate_emits=gate_emits_in(fi, d) if d is not None else False))

    # ---- emitters per kind
    act_line = _act_events_line()
    emitters = defaultdict(list)
    fanned = defaultdict(set)      # kind -> {"yes","log-only"}
    earns = defaultdict(list)
    for v, r in sorted(ros["verbs"].items()):
        cols = [("emits", r["emits"])] + [(f"emits[{d}]", ks) for d, ks in r["emits_by_degree"].items()] + \
               [("emits_on_refusal", r["emits_on_refusal"])] + [(f"refusal[{c}]", ks) for c, ks in r["refusals_by_clause"].items()] + \
               [("draw", r["draw_kinds"])]
        seen = defaultdict(list)
        for col, ks in cols:
            for k in ks:
                seen[k].append(col)
        for k, cs in sorted(seen.items()):
            live = "resolvable" if v in resolvable else "NOT-resolvable"
            emitters[k].append(f"verb_table.yaml:{r['line']} verb={v} [{','.join(sorted(set(cs)))[:80]}] via {act_line} ({live})")
            fanned[k].add("yes" if v in resolvable else "unreachable")
    for rf in refs:
        if rf["generic"]:
            continue
        if rf["ctx"].startswith(("EMIT", "EARN")):
            steps = [s for s in rf["steps"] if s not in ("SEASON_END",)]
            if rf["ctx"] in ("EMIT:act",):
                fate = "yes"
            elif rf["ctx"] == "EMIT:Event()":
                fate = "yes" if rf["fate"] == "RETURNED" else ("log-only" if rf["fate"].startswith("LOG-ONLY") else "unknown")
            elif rf["ctx"] == "EARN:Subject":
                # An `earns=` is NOT an emission by itself. Inside an `@effect_for` body it narrows the verb row's own
                # act-path emission (the verb row is already listed as the emitter); inside a def whose gate write
                # carries `emits=`, it is an extra kind the GATE emits (World.write's `extra` loop); otherwise it
                # emits nothing (a `.write(change=...)` with no `emits=` -- e.g. resolve.py `_scar_witnesses`).
                if _in_effect(rf, effect_quals):
                    fate = "earn-on-act-path"
                elif rf.get("gate_emits"):
                    fate = "yes" if any(s in ("MATTER", "CALENDAR") for s in steps) else ("log-only" if steps else "unreached")
                else:
                    fate = "earn-without-emission"
            else:   # EMIT:write -- the gate's emission
                if any(s in ("CALENDAR", "MATTER") for s in steps):
                    fate = "yes"
                elif steps:
                    fate = "log-only"
                else:
                    fate = "unreached"
            if rf["cls"] == "harness":
                fate = "harness"
            if fate in ("earn-on-act-path", "earn-without-emission"):
                earns[rf["kind"]].append(f"{rf['rel']}:{rf['line']} {rf['qual']} [{fate}]")
                continue
            emitters[rf["kind"]].append(f"{rf['rel']}:{rf['line']} [{rf['ctx']}] {rf['qual']} steps={'/'.join(steps) or '-'} fanned={fate}"
                                        + (f" ({rf['fate']})" if rf["fate"] and rf["fate"] != "RETURNED" else "")
                                        + (" (via " + rf["via"] + ")" if rf["via"] != "literal" else ""))
            fanned[rf["kind"]].add(fate)

    # ---- folds and readers
    folds = defaultdict(list)
    fold_fields = defaultdict(set)
    readers = defaultdict(list)          # runtime tier only
    loader_refs = defaultdict(list)      # data/, manifest/, module-level derivations, boot/
    harness_readers = defaultdict(list)
    generic_readers = defaultdict(int)
    claim_readers = defaultdict(list)
    for rf in refs:
        if rf["ctx"].startswith(("EMIT", "EARN")) or rf["ctx"] == "DEF":
            continue
        if rf["generic"]:
            if rf["cls"] == "game":
                generic_readers[rf["kind"]] += 1
            continue
        loc = f"{rf['rel']}:{rf['line']}"
        if rf["cls"] == "harness":
            harness_readers[rf["kind"]].append(loc)
            continue
        tier = reader_tier(rf)
        tag = "claim" if "predicate" in rf["snippet"] else ("log" if ".kind" in rf["snippet"] or "last_emission_of" in rf["snippet"] or "w.log" in rf["snippet"] else "?")
        entry = f"{loc} {rf['qual']} [{rf['ctx']}|{tag}]" + (f" (via {rf['via']})" if rf["via"] != "literal" else "")
        if tier != "runtime":
            loader_refs[rf["kind"]].append(f"{entry} <{tier}>")
            continue
        fold_steps = [s for s in rf["steps"] if s in ("CALENDAR", "MATTER", "RESOLVE", "ENCOUNTER", "WITNESS", "CENSUS")]
        is_fold = bool(fold_steps) and (bool(rf["writes"]) or rf["ledger"])
        if is_fold:
            folds[rf["kind"]].append(entry + f" writes={','.join(rf['writes']) or ('Person.ledger(append)' if rf['ledger'] else '-')} steps={'/'.join(fold_steps)}")
            for wp in rf["writes"]:
                fold_fields[rf["kind"]].add(wp)
        if entry not in readers[rf["kind"]]:
            readers[rf["kind"]].append(entry)
        if tag == "claim":
            claim_readers[rf["kind"]].append(loc)

    # ---- tests
    tests_src = {t: (lib.REPO / t).read_text() for t in lib.test_files()}
    scalar_names = defaultdict(set)
    for c in ros["kind_constants"]:
        if c["scalar"]:
            scalar_names[c["kinds"][0]].add(c["name"])

    def test_hits(k):
        out = []
        pats = [f'"{k}"', f"'{k}'"]
        names = scalar_names.get(k, set())
        for t, s in tests_src.items():
            if any(p in s for p in pats) or any(re.search(rf"\b{re.escape(n)}\b", s) for n in names):
                out.append(t)
        return out

    # ---- yaml mentions
    ymentions = defaultdict(list)
    for y in sorted((lib.REPO / "engine/season").glob("*.yaml")):
        for i, line in enumerate(y.read_text().splitlines(), 1):
            for m in re.finditer(r"[\"'`]?([a-z][a-z0-9_]*\.[a-z][a-z0-9_]*)[\"'`]?", line.split("#")[0]):
                if m.group(1) in KINDS:
                    ymentions[m.group(1)].append(f"{y.relative_to(lib.REPO).as_posix()}:{i}")

    # ---- run evidence
    run_emitted = defaultdict(int)
    run_witnessed = defaultdict(int)
    run_pred = defaultdict(int)
    for r in run:
        for k, n in r["kinds"].items():
            run_emitted[k] += n
        for k, n in r["kinds_witnessed"].items():
            run_witnessed[k] += n
        for k, n in r["predicates"].items():
            run_pred[k] += n

    rows = []
    for k in sorted(KINDS):
        em = list(dict.fromkeys(emitters.get(k, [])))
        prod_em = [e for e in em if "fanned=harness" not in e]
        fan = fanned.get(k, set())
        is_fanned = "yes" in fan
        deposited = is_fanned and k not in undeposited
        fold_list = (["engine/season/loop/witness.py:912 witness [generic event-kind deposit: Claim(predicate=e.kind)] writes=Person.claim_ledger"]
                     if deposited else []) + list(dict.fromkeys(folds.get(k, [])))
        rd = readers.get(k, [])
        th = test_hits(k)
        rows.append(dict(
            **{"class": "event", "kind": k},
            subsystem=_kind_subsystem(k, ros),
            roster_provenance=ros["event_kinds"].get(k, ["harness:PROBE_KINDS"]),
            emitter_sites=em, n_emitters=len(em), earn_sites=earns.get(k, []),
            fanned_to_witness=",".join(sorted(fan)) or "-",
            fold_sites=fold_list,
            fold_fields=sorted((["Person.claim_ledger"] if deposited else []) + sorted(fold_fields.get(k, ()))),
            reader_sites=rd, n_readers=len(rd), claim_predicate_readers=claim_readers.get(k, []),
            generic_reader_refs=generic_readers.get(k, 0), loader_derive_refs=loader_refs.get(k, []),
            harness_reader_sites=harness_readers.get(k, []),
            test_files=th, n_test_files=len(th), yaml_mentions=ymentions.get(k, [])[:12], n_yaml_mentions=len(ymentions.get(k, [])),
            run_emitted=run_emitted.get(k, 0), run_witnessed=run_witnessed.get(k, 0), run_claims=run_pred.get(k, 0),
            emitted_never_folded="Y" if prod_em and not fold_list else "",
            folded_never_emitted="Y" if folds.get(k) and not prod_em else "",
            read_never_emitted="Y" if rd and not prod_em else "",
            emitter_unreachable="Y" if prod_em and fan <= {"unreachable", "unknown", "unreached", "harness"} else "",
            log_only="Y" if prod_em and not is_fanned and "log-only" in fan else "",
            log_only_unread="Y" if prod_em and not is_fanned and "log-only" in fan and not rd else "",
            field_written_never_read="Y" if deposited and not rd and not folds.get(k) else "",
            field_read_never_written="Y" if claim_readers.get(k) and not deposited else "",
            test_only_reader="Y" if not rd and th else "",
            harness_only_emitter="Y" if em and not prod_em else "",
            never_in_run="Y" if run and prod_em and not run_emitted.get(k) else "",
        ))

    # ---- claim kinds
    claim_rows, claim_sites = claim_kinds(ros, run, KINDS, by_id, by_val, tests_src)
    rows.extend(claim_rows)

    header = FLAG_HEADER
    lib.write_tsv(T / "kinds.tsv", header, rows)
    lib.write_tsv(T / "kind_refs.tsv", ["kind", "site", "qual", "cls", "ctx", "via", "steps", "generic", "fate", "writes", "snippet"],
                  [dict(r, site=f"{r['rel']}:{r['line']}") for r in sorted(refs, key=lambda r: (r["kind"], r["rel"], r["line"], r["ctx"]))])
    lib.write_tsv(T / "unrostered_kinds.tsv", ["literal", "site", "cls", "qual", "ctx", "snippet"],
                  sorted(unrostered, key=lambda r: (r["literal"], r["site"])))
    lib.write_tsv(T / "claim_sites.tsv", ["family", "site", "cls", "carrier", "qual", "steps", "resolution", "snippet"], claim_sites)
    lib.dump(T / "kinds.json", rows)
    ev = [r for r in rows if r["class"] == "event"]
    print(f"event kinds {len(ev)} (roster {len(kinds_roster)}, probe {len(probe)}); claim families {len(claim_rows)}; "
          f"refs {len(refs)}; unrostered kind-shaped literals in kind contexts {len(unrostered)}; claim/observation sites {len(claim_sites)}")
    for flag in FLAGS:
        print(f"  {flag}: event {sum(1 for r in ev if r[flag])}, claim {sum(1 for r in claim_rows if r.get(flag))}")


def _is_target_name(stmt, name):
    tg = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
    return any(isinstance(n, ast.Name) and n.id == name for t in tg for n in ast.walk(t))


def _act_events_line():
    fi = lib.index("engine/season/loop/resolve.py")
    for node in ast.walk(fi.tree):
        if isinstance(node, ast.FunctionDef) and node.name == "_act_events":
            for n in ast.walk(node):
                if isinstance(n, ast.Call) and lib.call_name(n) == "Event":
                    return f"engine/season/loop/resolve.py:{n.lineno} _act_events"
    return "engine/season/loop/resolve.py:? _act_events"


def _kind_subsystem(k, ros):
    subs = set()
    for v, r in ros["verbs"].items():
        allk = set(r["emits"]) | set(r["emits_on_refusal"]) | set(r["draw_kinds"]) | {x for ks in r["emits_by_degree"].values() for x in ks} \
            | {x for ks in r["refusals_by_clause"].values() for x in ks}
        if k in allk:
            subs.add(verb_subsystem(v, ros))
    if not subs:
        subs.add(NOUN_SUB.get(k.split(".")[0], "other"))
    return ",".join(sorted(subs))


# ---------------------------------------------------------------------------------------------------
# claim kinds
# ---------------------------------------------------------------------------------------------------
def claim_kinds(ros, run, KINDS, by_id, by_val, tests_src):
    sites = []
    fam_sites = defaultdict(list)
    fam_carriers = defaultdict(set)
    cg, reach, _ = graph.build()
    for fi in lib.all_indexes():
        for node in ast.walk(fi.tree):
            if not isinstance(node, ast.Call):
                continue
            cn = lib.call_name(node)
            if cn not in ("Claim", "Observation"):
                continue
            pos = 3 if cn == "Claim" else 1
            pred = None
            for k in node.keywords:
                if k.arg == "predicate":
                    pred = k.value
            if pred is None and len(node.args) > pos:
                pred = node.args[pos]
            if pred is None:
                continue
            fams, how = resolve_pred(fi, pred, KINDS)
            key = f"{fi.rel}:{fi.qual_of(node)}"
            steps = graph.steps_of(reach, key)
            for f in fams:
                loc = f"{fi.rel}:{node.lineno}"
                sites.append(dict(family=f, site=loc, cls=fi.cls, carrier=cn, qual=fi.qual_of(node), steps="/".join(steps),
                                  resolution=how, snippet=fi.snippet(node, 160)))
                fam_sites[f].append(f"{loc} [{cn}|{fi.cls}] {fi.qual_of(node)} steps={'/'.join(steps) or '-'}")
                fam_carriers[f].add(cn)
    # readers: literal/stem references in game code in a read context
    fam_readers = defaultdict(list)
    fam_harness = defaultdict(list)
    fam_loader = defaultdict(list)
    stems = {f[:-1] for f in fam_sites if f.endswith("*")}
    plain = {f for f in fam_sites if not f.endswith("*") and not f.startswith(("EVENT-KIND", "DYNAMIC", "OBSERVATION"))}
    stem_consts = {}
    for fi in lib.all_indexes():
        for node in ast.walk(fi.tree):
            val = None
            via = "literal"
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and node not in fi.docstrings:
                val = node.value
            elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                v = lib.resolve_name(fi, node)
                if isinstance(v, str):
                    val = v
                    via = node.id
                elif isinstance(v, (tuple, frozenset, set, list)) and v and all(isinstance(x, str) for x in v) and len(v) <= 20:
                    val = tuple(sorted(v))
                    via = node.id
            elif isinstance(node, ast.JoinedStr) and node.values and isinstance(node.values[0], ast.Constant):
                val = node.values[0].value
                via = "f-string"
            if val is None:
                continue
            matched = []
            for one in (val if isinstance(val, tuple) else (val,)):
                if one in plain:
                    matched.append(one)
                for s in stems:
                    if s and (one == s or one == s.rstrip(":") or (via == "f-string" and one.startswith(s))):
                        matched.append(s + "*")
            matched = list(dict.fromkeys(matched))
            if not matched:
                continue
            ctx, snip = lib.classify_kind_ref(fi, node)
            if ctx == "DEF" or isinstance(fi.parent.get(node), ast.Call) and lib.call_name(fi.parent[node]) in ("Claim", "Observation"):
                continue
            par = fi.parent.get(node)
            if isinstance(par, ast.JoinedStr):
                pp = fi.parent.get(par)
                if isinstance(pp, ast.Call) and lib.call_name(pp) in ("Claim", "Observation"):
                    continue
            tier = reader_tier(dict(rel=fi.rel, qual=fi.qual_of(node)))
            for m in matched:
                loc = f"{fi.rel}:{node.lineno} {fi.qual_of(node)} [{ctx}]" + ("" if via == "literal" else f" (via {via})")
                if fi.cls != "game":
                    fam_harness[m].append(loc)
                elif tier != "runtime":
                    fam_loader[m].append(f"{loc} <{tier}>")
                else:
                    fam_readers[m].append(loc)
    run_stems = defaultdict(int)
    run_pred = defaultdict(int)
    for r in run:
        for k, n in r["predicates"].items():
            run_pred[k] += n
            run_stems[k.split(":")[0]] += n
    rows = []
    for f in sorted(fam_sites):
        em = fam_sites[f]
        prod = [e for e in em if "|game]" in e]
        rd = list(fam_readers.get(f, []))
        if not f.endswith("*"):
            for st in stems:
                if st and f.startswith(st) and f != st:
                    rd += [x + f" (via stem {st}*)" for x in fam_readers.get(st + "*", [])]
        if f.endswith("*"):
            stem = f[:-1].rstrip(":")
            nrun = sum(n for k, n in run_pred.items() if k.startswith(f[:-1]))
        elif f.startswith("EVENT-KIND"):
            nrun = sum(n for k, n in run_pred.items() if k in KINDS)
        else:
            nrun = run_pred.get(f, 0)
        pats = [f'"{f.rstrip("*")}', f"'{f.rstrip('*')}"]
        tf = [t for t, s in tests_src.items() if any(p in s for p in pats)] if not f.startswith(("EVENT-KIND", "DYNAMIC", "OBSERVATION")) else []
        rows.append(dict(**{"class": "claim", "kind": f}, subsystem="epistemics", roster_provenance=sorted(fam_carriers[f]),
                         emitter_sites=em, n_emitters=len(em), earn_sites=[], fanned_to_witness="n/a",
                         fold_sites=[e for e in em if "WITNESS" in e or "BOOT" in e],
                         fold_fields=["Person.ledger"] if any("Claim|" in e for e in em) else ["Event.observed -> (witness W-B deposit) Person.ledger"],
                         reader_sites=rd, n_readers=len(rd), claim_predicate_readers=rd, generic_reader_refs=0,
                         loader_derive_refs=fam_loader.get(f, []),
                         harness_reader_sites=fam_harness.get(f, []), test_files=tf, n_test_files=len(tf), yaml_mentions=[], n_yaml_mentions=0,
                         run_emitted="", run_witnessed="", run_claims=nrun,
                         emitted_never_folded="", folded_never_emitted="Y" if rd and not prod else "",
                         read_never_emitted="Y" if rd and not prod else "", emitter_unreachable="",
                         log_only="", log_only_unread="", field_written_never_read="Y" if prod and not rd and not f.startswith(("EVENT-KIND", "DYNAMIC", "OBSERVATION")) else "",
                         field_read_never_written="Y" if rd and not prod else "",
                         test_only_reader="Y" if not rd and tf else "", harness_only_emitter="Y" if em and not prod else "",
                         never_in_run="Y" if run and prod and not nrun and not f.startswith("DYNAMIC") else ""))
    sites.sort(key=lambda r: (r["family"], r["site"]))
    return rows, sites


def _eval_simple(fi, expr, use):
    """Evaluate `CONST.get('k')`, `CONST['k']`, or a local name whose nearest preceding assignment is one of those,
    against the module's runtime namespace. None if anything else."""
    if isinstance(expr, ast.Name):
        d = fi.enclosing_def(expr)
        if d is None:
            return None
        cands = [n for n in ast.walk(d) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == expr.id for t in n.targets)
                 and n.lineno <= use.lineno]
        if not cands:
            return None
        return _eval_simple(fi, max(cands, key=lambda n: n.lineno).value, use)
    if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr == "get" and expr.args \
            and isinstance(expr.args[0], ast.Constant):
        base = lib.resolve_name(fi, expr.func.value) if isinstance(expr.func.value, (ast.Name, ast.Attribute)) else None
        if hasattr(base, "get"):
            v = base.get(expr.args[0].value)
            return v if isinstance(v, str) else None
    if isinstance(expr, ast.Subscript) and isinstance(expr.slice, ast.Constant):
        base = lib.resolve_name(fi, expr.value) if isinstance(expr.value, (ast.Name, ast.Attribute)) else None
        if isinstance(base, dict):
            v = base.get(expr.slice.value)
            return v if isinstance(v, str) else None
    return None


def resolve_pred(fi, node, KINDS):
    """-> ([family], how)."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value], "literal"
    if isinstance(node, ast.Attribute) and node.attr == "kind" and isinstance(node.value, ast.Name) and node.value.id in ("e", "ev", "o"):
        return ["EVENT-KIND (every deposited Event kind)"], "e.kind"
    if isinstance(node, (ast.Name, ast.Attribute)):
        v = lib.resolve_name(fi, node)
        if isinstance(v, str):
            return [v], f"const {fi.snippet(node, 40)}"
        if isinstance(node, ast.Name):
            # local single assignment in the enclosing def
            d = fi.enclosing_def(node)
            if d is not None:
                vals = []
                assigns = [n for n in ast.walk(d) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == node.id for t in n.targets)]
                before = [n for n in assigns if n.lineno <= node.lineno]
                if before:      # the NEAREST preceding assignment (flow-insensitive otherwise)
                    assigns = [max(before, key=lambda n: n.lineno)]
                for n in assigns:
                    f, h = resolve_pred(fi, n.value, KINDS)
                    vals.extend(f)
                for n in ast.walk(d):
                    if isinstance(n, ast.For) and isinstance(n.target, ast.Tuple) and any(isinstance(e, ast.Name) and e.id == node.id for e in n.target.elts):
                        vals.append(f"DYNAMIC loop-var {node.id} over {fi.snippet(n.iter, 50)}")
                    if isinstance(n, ast.For) and isinstance(n.target, ast.Name) and n.target.id == node.id:
                        vals.append(f"DYNAMIC loop-var {node.id} over {fi.snippet(n.iter, 50)}")
                if vals:
                    return sorted(set(vals)), f"local {node.id}"
        if isinstance(node, ast.Attribute) and node.attr in ("predicate",):
            return [f"OBSERVATION/CLAIM predicate passed through ({fi.snippet(node, 40)})"], "passthrough"
        if isinstance(node, ast.Attribute) and node.attr == "kind":
            return [f"DYNAMIC {fi.snippet(node, 40)}"], "attribute"
        return [f"DYNAMIC {fi.snippet(node, 50)}"], "unresolved"
    if isinstance(node, ast.JoinedStr):
        head = ""
        for part in node.values:
            if isinstance(part, ast.Constant):
                head += str(part.value)
            elif isinstance(part, ast.FormattedValue):
                v = lib.resolve_name(fi, part.value) if isinstance(part.value, (ast.Name, ast.Attribute)) else None
                if v is None:
                    v = _eval_simple(fi, part.value, node)
                if isinstance(v, str) and not head.endswith(":") and head == "":
                    head += v
                    continue
                break
        return [(head or "<f>") + "*"], "f-string stem"
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        f, h = resolve_pred(fi, node.left, KINDS)
        return [x.rstrip("*") + "*" for x in f], "stem + suffix"
    if isinstance(node, ast.Subscript):
        v = lib.resolve_name(fi, node.value) if isinstance(node.value, (ast.Name, ast.Attribute)) else None
        if isinstance(v, dict) and isinstance(node.slice, ast.Constant) and node.slice.value in v and isinstance(v[node.slice.value], str):
            return [v[node.slice.value]], f"const map key {fi.snippet(node, 40)}"
        if isinstance(v, dict):
            return sorted({str(x) for x in v.values() if isinstance(x, str)}), f"const map {fi.snippet(node.value, 30)}"
        return [f"DYNAMIC {fi.snippet(node, 50)}"], "subscript"
    if isinstance(node, ast.IfExp):
        a, _ = resolve_pred(fi, node.body, KINDS)
        b, _ = resolve_pred(fi, node.orelse, KINDS)
        return sorted(set(a + b)), "ifexp"
    if isinstance(node, ast.Call):
        return [f"DYNAMIC {fi.snippet(node, 50)}"], "call"
    return [f"DYNAMIC {fi.snippet(node, 50)}"], "other"


if __name__ == "__main__":
    main()
