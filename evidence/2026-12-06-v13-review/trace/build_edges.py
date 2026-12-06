"""build_edges.py -- (3) THE EDGE LIST -> edges.tsv

Five families, one table. Columns: edge_id | family | from (file:line name) | to (file:line name) | carried (value/type)
| scale (slice/subsystem/cross-subsystem) | subsystems | test_files (count; files that mention BOTH endpoint tokens) |
run (count from run_probe.json, the command in README) | status | evidence.

STATUS (mechanical):
  LIVE          both endpoints exist in production code (game files) and the link check holds
  ONE-WAY       the producer exists and nothing in production consumes what it carries
                (an emitted kind with no fold and no runtime reader; a written field with no runtime reader)
  ORPHAN-INPUT  the consumer exists and no production producer does (a field read and never written; a kind read and
                never emitted)
  DEAD          the chain cannot run: its verb is not in `resolvable_verbs()`, or an anchor does not resolve
  LINK-UNVERIFIED  both anchors exist but the token the consumer must name is not in its source (hand-check)

(a) VERB CHAINS -- per verb: row -> formation (decision/options.py `opening_set`) -> mint (decision/choose.py
    `pack_scenes`) -> precondition (`_admits` -> typed cell / REQUIRES_PREDICATES / none) -> resolver (contest provider ->
    module entry, graded route, or the flat fold) -> effect (EFFECTS) -> each `writes:` cell (matrix row) and each
    emitted kind (`_act_events` -> log -> WITNESS).
(b) LOOP STEPS -- driver order (loop/driver.py `SeasonDriver.season`); for each ordered pair the stored fields the earlier
    step writes and the later step reads (field_sites.tsv; a def counts for every step that reaches it -- over-approximate).
(c) QUERY -> CHOOSER -- every call from decision/ (and loop/deliberate.py) into queries/, epistemic.py, state/ledgers.py,
    with the chooser score terms (decision/choose.py `*_term`, `odds_weight`, `admission_weight`) that reach the caller.
(d) MODULE COMPOSITION -- references/module_contracts.yaml composition_roles: host (`needed_by`'s first code path) ->
    module target, the runtime signature as the carried type.
(e) CROSS-SUBSYSTEM -- six named chains, each hop an anchor pair with a mechanical link check (CHAINS below).
"""
from __future__ import annotations

import ast
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

T = lib.TRACE
SEASON = ["CALENDAR", "MATTER", "DELIBERATE", "RESOLVE", "ENCOUNTER", "WITNESS", "CENSUS"]
LAP = ["DELIBERATE", "RESOLVE", "ENCOUNTER", "WITNESS"]


def load():
    ros = json.load(open(T / "rosters.json"))
    cgj = json.load(open(T / "callgraph.json"))
    kinds = {r["kind"]: r for r in json.load(open(T / "kinds.json"))}
    fields = {f"{r['cls']}.{r['field']}": r for r in json.load(open(T / "fields.json"))}
    fsites = list(csv.DictReader(open(T / "field_sites.tsv"), delimiter="\t"))
    krefs = list(csv.DictReader(open(T / "kind_refs.tsv"), delimiter="\t"))
    run = json.load(open(T / "run_probe.json")) if (T / "run_probe.json").exists() else []
    return ros, cgj, kinds, fields, fsites, krefs, run


def def_line(rel, q):
    try:
        fi = lib.index(rel)
    except Exception:
        return None
    for node, qq in fi._qual.items():
        if qq == q:
            return node.lineno
    return None


def def_src(rel, q):
    fi = lib.index(rel)
    for node, qq in fi._qual.items():
        if qq == q:
            return ast.unparse(node)
    return ""


def main():
    ros, cgj, kinds, fields, fsites, krefs, run = load()
    tests = {t: (lib.REPO / t).read_text() for t in lib.test_files()}
    resolvable = set(ros["resolvable"])
    run_verbs = defaultdict(int)
    run_kinds = defaultdict(int)
    run_writes = defaultdict(int)
    run_preds = defaultdict(int)
    for r in run:
        for k, n in r["verbs_resolved"].items():
            run_verbs[k] += n
        for k, n in r["kinds"].items():
            run_kinds[k] += n
        for k, n in r["writes"].items():
            run_writes[k.split("@")[0]] += n
        for k, n in r["predicates"].items():
            run_preds[k] += n

    def tests_both(a, b):
        return sum(1 for s in tests.values() if a in s and b in s)

    rows = []

    def add(fam, frm, to, carried, scale, subs, tf, runv, status, evidence):
        rows.append(dict(edge_id=f"{fam}{len([r for r in rows if r['family'] == fam]) + 1:04d}", family=fam, frm=frm, to=to,
                         carried=carried, scale=scale, subsystems=subs, test_files=tf, run=runv, status=status, evidence=evidence))

    sys.path.insert(0, str(T))
    import build_kinds as BK
    opening = f"engine/season/decision/options.py:{def_line('engine/season/decision/options.py', 'opening_set')} opening_set"
    pack = f"engine/season/decision/choose.py:{def_line('engine/season/decision/choose.py', 'pack_scenes')} pack_scenes"
    admits = f"engine/season/loop/resolve.py:{def_line('engine/season/loop/resolve.py', '_admits')} _admits"
    fold = f"engine/season/loop/resolve.py:{def_line('engine/season/loop/resolve.py', '_fold')} _fold"
    contest = f"engine/season/loop/resolve.py:{def_line('engine/season/loop/resolve.py', '_contest')} _contest"
    applyw = f"engine/season/loop/resolve.py:{def_line('engine/season/loop/resolve.py', '_apply_write')} _apply_write"
    actev = f"engine/season/loop/resolve.py:{def_line('engine/season/loop/resolve.py', '_act_events')} _act_events"
    comp_by_entry = {}
    for role, c in ros["composition"].items():
        comp_by_entry[role] = c
    # ---------------- (a) verb chains
    for v, r in sorted(ros["verbs"].items()):
        sub = BK.verb_subsystem(v, ros)
        row = f"engine/season/verb_table.yaml:{r['line']} verb={v}"
        live = v in resolvable
        st = "LIVE" if live else "DEAD"
        tv = sum(1 for s in tests.values() if f'"{v}"' in s or f"'{v}'" in s)
        add("A", row, opening, f"Candidate(verb={v}, operands per requires_typed names {r['requires_named']})", "slice", sub, tv,
            run_verbs.get(v, 0), st, "opening_set computes from VERB_TABLE (no roster)" + ("" if live else "; verb NOT in resolvable_verbs()"))
        add("A", opening, pack, f"Candidate -> Act(id=mint, actor, verb={v}, payload=operands, via=seat)", "slice", "chooser", tv, run_verbs.get(v, 0), st, "")
        if v in ros["predicates"]:
            pre = ros["predicates"][v]
            add("A", admits, pre, f"Act({v}) -> Verdict (registered predicate)", "slice", sub, tv, run_verbs.get(v, 0), st, "REQUIRES_PREDICATES")
        elif r["requires_typed"]:
            add("A", admits, "engine/season/data/requires.py (typed cell)", f"Act({v}) -> Verdict({r['requires_typed'][:80]})", "slice", sub, tv, run_verbs.get(v, 0), st, "requires_typed")
        else:
            add("A", admits, "(no precondition)", f"Act({v})", "slice", sub, tv, run_verbs.get(v, 0), st, "requires: none/untyped")
        if r["contests"]:
            pz = ros["prizes"].get(r["contests"], {})
            prov = pz.get("provider")
            psrc = ros["providers"].get(f"contest/{prov}", "?")
            add("A", contest, psrc, f"Act({v}) contests {r['contests']!r} -> Resolution(degree)", "subsystem", sub, tv, run_verbs.get(v, 0), st,
                f"prize provider {prov}, module_entry {pz.get('module_entry')}")
            ent = pz.get("module_entry")
            if ent and ent in comp_by_entry:
                add("A", psrc, comp_by_entry[ent]["target_src"] or comp_by_entry[ent]["target"], f"typed input -> {comp_by_entry[ent]['signature'][:90]}",
                    "subsystem", sub, tv, run_verbs.get(v, 0), st, f"composition role {ent}")
        eff = ros["effects"].get(v)
        if r["writes"]:
            if eff:
                add("A", fold if not r["contests"] else contest, eff, f"Act({v}) [+Resolution] -> Change(subjects, apply)", "slice", sub, tv, run_verbs.get(v, 0), st, "EFFECTS")
            else:
                add("A", fold, "(no effect)", f"Act({v}) writes {r['writes']} with no EFFECTS entry", "slice", sub, tv, 0, "DEAD" if not r["effect_decline_note"] else "LIVE",
                    "effect_decline_note" if r["effect_decline_note"] else "writes without effect")
            for wpair in r["writes"]:
                m = ros["matrix"].get(wpair, {})
                fr = fields.get(wpair) or fields.get("Person.ledger" if wpair == "Person.claim_ledger" else "")
                nread = fr["n_readers"] if fr else None
                s2 = "DEAD" if not live else ("ONE-WAY" if fr is not None and nread == 0 and fr["kind"] != "property" else "LIVE")
                add("A", eff or applyw, f"engine/season/write_matrix.yaml:{m.get('line')} {wpair}", f"{wpair} via World.write (gate)", "slice", sub,
                    tests_both(f'"{v}"', wpair.split(".")[1]), run_writes.get(wpair, 0), s2,
                    f"field runtime readers={nread if nread is not None else '? (dict/exists row)'}")
        allk = sorted(set(r["emits"]) | set(r["emits_on_refusal"]) | set(r["draw_kinds"]) | {x for ks in r["emits_by_degree"].values() for x in ks})
        for k in allk:
            kr = kinds.get(k, {})
            folded = bool(kr.get("fold_sites"))
            nread = kr.get("n_readers", 0)
            s2 = "DEAD" if not live else ("LIVE" if folded or nread else "ONE-WAY")
            add("A", actev, f"(log) kind {k}", f"Event(kind={k}, causes=[act, occasion])", "slice", sub,
                tests_both(f'"{v}"', k), run_kinds.get(k, 0), s2, f"fold_sites={len(kr.get('fold_sites', []))} runtime_readers={nread}")
    # ---------------- (b) loop steps
    W = defaultdict(set)
    R = defaultdict(set)
    for s in fsites:
        if s["fcls"] != "game" or not s["cls"] or s["tier"] != "runtime":
            continue
        for st in (s["steps"] or "").split("/"):
            if not st:
                continue
            fq = f"{s['cls']}.{s['field']}"
            if s["mode"] == "WRITE" and not s["cls"].startswith(("Scene", "Candidate", "Question")):
                W[st].add(fq)
            elif s["mode"] == "READ":
                R[st].add(fq)
    order = [("CALENDAR", "MATTER")] + [("MATTER", x) for x in LAP] + [("CALENDAR", x) for x in LAP] + \
            [(LAP[i], LAP[j]) for i in range(len(LAP)) for j in range(i + 1, len(LAP))] + \
            [("WITNESS", "DELIBERATE"), ("RESOLVE", "DELIBERATE"), ("ENCOUNTER", "DELIBERATE")] + \
            [(x, "CENSUS") for x in ["CALENDAR", "MATTER"] + LAP] + [("CENSUS", "CALENDAR"), ("CENSUS", "MATTER"), ("CENSUS", "DELIBERATE")]
    entry = {s: f"{p.split(':')[0]}:{def_line(p.split(':')[0], p.split(':')[1])} {p.split(':')[1]}"
             for s, p in [("CALENDAR", "engine/season/loop/calendar.py:calendar"), ("MATTER", "engine/season/loop/matter.py:matter"),
                          ("DELIBERATE", "engine/season/loop/deliberate.py:deliberate"), ("RESOLVE", "engine/season/loop/resolve.py:resolve"),
                          ("ENCOUNTER", "engine/season/loop/encounter.py:encounter"), ("WITNESS", "engine/season/loop/witness.py:witness"),
                          ("CENSUS", "engine/season/loop/census.py:census")]}
    for a, b in order:
        shared = sorted(W[a] & R[b])
        when = "same season, same lap" if a in LAP and b in LAP and SEASON.index(a) < SEASON.index(b) else \
            ("next lap" if b == "DELIBERATE" and a in LAP else ("next season" if a == "CENSUS" else "same season"))
        add("B", f"{entry[a]} [{a}]", f"{entry[b]} [{b}]", f"{len(shared)} field(s): " + ", ".join(shared[:30]) + (" …" if len(shared) > 30 else ""),
            "slice", "seams/write gate", "", "", "LIVE" if shared else "ONE-WAY", f"order: {when}; driver loop/driver.py season()")
    # ---------------- (c) query -> chooser
    edges = cgj["edges_by_def"]
    score_roots = [k for k in cgj["reach"] if k.startswith("engine/season/decision/choose.py:") and
                   re.search(r":(\w+_term|odds_weight|admission_weight|score_terms|goal_lean|band_pursuit_gain|band_stance|nerve|temper)$", k)]
    reach_of = defaultdict(set)
    for root in score_roots:
        seen, stack = {root}, [root]
        while stack:
            k = stack.pop()
            reach_of[k].add(root.split(":")[1])
            for t in edges.get(k, []):
                if t not in seen:
                    seen.add(t)
                    stack.append(t)
    for src, dsts in sorted(edges.items()):
        if not (src.startswith("engine/season/decision/") or src.startswith("engine/season/loop/deliberate.py")):
            continue
        for d in dsts:
            if not d.startswith(("engine/season/queries/", "engine/season/epistemic.py", "engine/season/state/ledgers.py")):
                continue
            srel, sq = src.split(":", 1)
            drel, dq = d.split(":", 1)
            terms = sorted(reach_of.get(src, ()))
            add("C", f"{drel}:{def_line(drel, dq)} {dq}", f"{srel}:{def_line(srel, sq)} {sq}", "query result -> chooser input",
                "subsystem", "chooser", tests_both(dq.split(".")[-1], sq.split(".")[-1]), "",
                "LIVE" if cgj["reach"].get(src) else "LIVE (caller not reached from DELIBERATE in the static graph)",
                "score terms reaching caller: " + (", ".join(terms) if terms else "-"))
    # ---------------- (d) module composition
    for role, c in sorted(ros["composition"].items()):
        m = re.search(r"(engine/season/[\w/]+\.py)", c["needed_by"] or "")
        host = m.group(1) if m else "(needed_by names no code path)"
        tgt = c["target_src"] or c["target"]
        const = "is not a callable object" in str(c["signature"])
        ok = not str(c["signature"]).startswith("?") or const
        add("D", f"{host} (host)", f"{tgt} [{role}, entry={c['entry']}]", f"{c['signature'][:160]}", "subsystem",
            BK.file_subsystem(tgt.split(':')[0]) if ok else "", tests_both(role.split(".")[-1], c["target"].split(":")[-1]) if c["target"] else 0,
            run_verbs.get(c["verb"], "") if c.get("verb") else "", "LIVE" if ok and m else ("DEAD" if not ok else "LINK-UNVERIFIED"),
            f"module_contracts.yaml:{c['line']}; verb={c.get('verb')}" + ("; target is a DATA CONSTANT, not a callable" if const else "")
            + ("" if m else "; needed_by names no engine/season path (reached by role via composition.require)"))
    # ---------------- (e) cross-subsystem chains
    for chain, hops in CHAINS.items():
        for h in hops:
            frm, to, carried, ok, ev, runv, tf = check_hop(h, ros, fsites, krefs, kinds, fields, run_kinds, run_writes, run_preds, run_verbs, tests)
            status = "LIVE" if ok is True else ("LINK-UNVERIFIED" if ok == "unverified" else ("ONE-WAY" if ok == "one-way" else ("ORPHAN-INPUT" if ok == "orphan" else "DEAD")))
            add("E", frm, to, carried, "cross-subsystem", chain, tf, runv, status, ev)
    header = ["edge_id", "family", "frm", "to", "carried", "scale", "subsystems", "test_files", "run", "status", "evidence"]
    lib.write_tsv(T / "edges.tsv", header, rows)
    lib.dump(T / "edges.json", rows)
    from collections import Counter
    print(f"edges {len(rows)}: " + ", ".join(f"{f}={n}" for f, n in sorted(Counter(r['family'] for r in rows).items())) +
          "; status " + str(dict(Counter(r["status"].split(" ")[0] for r in rows))))
    for f in "ABCDE":
        print(f"  {f}: " + str(dict(Counter(r["status"].split(" ")[0] for r in rows if r["family"] == f))))


# -----------------------------------------------------------------------------------------------------------------
# (e) chains. Hop types:
#   ("verb_effect", verb)                        verb row -> its EFFECTS body
#   ("verb_emits", verb, kind)                   verb row declares kind in an emission column
#   ("def_writes", rel, def, "Cls.field")        a WRITE of the field attributed inside def (closures included)
#   ("field_read", "Cls.field", rel, def)        a READ of the field attributed inside def
#   ("kind_ref", kind, rel, def)                 a non-emitting reference to kind inside def (literal or constant)
#   ("token", rel_a, def_a, rel_b, def_b, tok)   def_b's source names `tok` (an identifier or string)
#   ("calls", rel_a, def_a, rel_b, def_b)        def_b's source calls def_a by name
# -----------------------------------------------------------------------------------------------------------------
P = "engine/season/"
CHAINS = {
    "fight->body/capability/regard": [
        ("verb_effect", "fight"),
        ("def_writes", P + "loop/effects_combat.py", "_eff_kill", "Person.body"),
        ("def_writes", P + "loop/effects_combat.py", "_eff_kill", "Person.body_ceiling"),
        ("def_writes", P + "loop/effects_combat.py", "_eff_kill", "Person.capability"),
        ("verb_emits", "fight", "body.changed"),
        ("verb_emits", "fight", "capability.raised"),
        ("kind_ref", "body.changed", P + "queries/person_q.py", "deed_term"),
        ("token", P + "queries/person_q.py", "deed_term", P + "queries/person_q.py", "regard_parts", "DEED_COUNTERPARTIES"),
        ("calls", P + "queries/person_q.py", "believed_capability", P + "decision/choose.py", "fit_term"),
        ("calls", P + "queries/person_q.py", "regard", P + "decision/choose.py", "fit_term"),
        ("calls", P + "decision/budget.py", "body_band_penalty", P + "decision/choose.py", "risk_term"),
        ("field_read", "Person.body", P + "decision/budget.py", "body_band_penalty"),
    ],
    "scarcity->shortfall claim->decision": [
        ("token", P + "queries/world_q.py", "subsistence_draw", P + "loop/matter.py", "matter", "shortfall"),
        ("def_writes", P + "loop/matter.py", "matter", "Rung.stores"),
        ("token", P + "loop/matter.py", "matter", P + "loop/witness.py", "witness", "observed"),
        ("token", P + "loop/witness.py", "witness", P + "decision/options.py", "_from_shortfall_claim", "SHORTFALL_PREDICATE"),
        ("calls", P + "decision/options.py", "_from_shortfall_claim", P + "decision/options.py", "_derive_operand"),
        ("field_read", "Rung.stores", P + "queries/world_q.py", "hunger"),
    ],
    "vacancy->succession": [
        ("calls", P + "state/world.py", "World.remove_person", P + "loop/matter.py", "_die"),
        ("token", P + "state/gate.py", "death_subjects", P + "loop/matter.py", "_die", "death_subjects"),
        ("verb_emits", "fight", "person.died"),
        ("token", P + "queries/world_q.py", "vacancies", P + "queries/world_q.py", "questions_for", "vacancies"),
        ("verb_effect", "succeed"),
        ("verb_emits", "succeed", "succession.claimed"),
        ("token", P + "state/world.py", "World.add_tenure", P + "loop/effects_governance.py", "_eff_succeed", "add_tenure"),
        ("verb_effect", "confer"),
    ],
    "hearsay->regard->decision": [
        ("verb_emits", "tell", "news.told"),
        ("kind_ref", "news.told", P + "loop/witness.py", "witness"),
        ("token", P + "loop/witness.py", "witness", P + "queries/person_q.py", "teller_weight", "chain"),
        ("calls", P + "queries/person_q.py", "regard", P + "queries/person_q.py", "teller_weight"),
        ("token", P + "queries/person_q.py", "teller_weight", P + "queries/person_q.py", "regard_parts", "told_valence_gain"),
        ("calls", P + "queries/person_q.py", "stance_toward", P + "queries/person_q.py", "regard_parts"),
        ("calls", P + "queries/person_q.py", "regard", P + "decision/choose.py", "fit_term"),
    ],
    "battle->levy/body->next field": [
        ("verb_effect", "march"),
        ("def_writes", P + "loop/effects_combat.py", "_eff_march", "Person.body"),
        ("def_writes", P + "loop/effects_combat.py", "_eff_march", "Person.weight"),
        ("def_writes", P + "loop/effects_combat.py", "_eff_march", "Person.stance"),
        ("verb_emits", "recruit", "army.recruited"),
        ("calls", P + "loop/effects_army.py", "_apply", P + "loop/effects_army.py", "_eff_recruit"),
        ("def_writes", P + "loop/effects_army.py", "_apply", "Record.subject_matter"),
        ("token", P + "loop/effects_army.py", "_eff_recruit", P + "seam/wrappers/mass_battle.py", "resolve", "mustered"),
        ("field_read", "Person.weight", P + "seam/wrappers/mass_battle.py", "_fed"),
        ("calls", P + "seam/wrappers/mass_battle.py", "provision_input", P + "seam/wrappers/mass_battle.py", "_fed"),
        ("token", P + "queries/world_q.py", "field_ration", P + "seam/wrappers/mass_battle.py", "provision_input", "field_ration"),
    ],
    "writ->answer->standing": [
        ("verb_effect", "issue"),
        ("token", P + "queries/world_q.py", "writs_addressed", P + "queries/world_q.py", "questions_for", "writs_addressed"),
        ("verb_emits", "comply", "compliance.given"),
        ("verb_emits", "evade / defy", "compliance.withheld"),
        ("kind_ref", "compliance.given", P + "queries/world_q.py", "writs_addressed"),
        ("kind_ref", "compliance.withheld", P + "queries/person_q.py", "suspicions"),
        ("token", P + "decision/options.py", "standing_of", P + "loop/matter.py", "_standing_crossings", "standing_of"),
        ("kind_ref", "standing.band_crossed", P + "queries/world_q.py", "occasioned_by"),
    ],
}


def check_hop(h, ros, fsites, krefs, kinds, fields, run_kinds, run_writes, run_preds, run_verbs, tests):
    t = h[0]
    if t == "verb_effect":
        v = h[1]
        eff = ros["effects"].get(v)
        live = v in ros["resolvable"]
        r = ros["verbs"].get(v)
        frm = f"engine/season/verb_table.yaml:{r['line'] if r else '?'} verb={v}"
        if not eff:
            return frm, "(no effect)", f"Act({v})", ("unverified" if r else "dead"), "no EFFECTS entry (tell/lie route through the seam only)", run_verbs.get(v, 0), 0
        return frm, eff, f"Act({v}) -> Change", True if live else "dead", "EFFECTS[verb]" + ("" if live else "; NOT resolvable"), run_verbs.get(v, 0), \
            sum(1 for s in tests.values() if f'"{v}"' in s)
    if t == "verb_emits":
        v, k = h[1], h[2]
        r = ros["verbs"].get(v)
        allk = set(r["emits"]) | {x for ks in r["emits_by_degree"].values() for x in ks} | set(r["emits_on_refusal"]) if r else set()
        kr = kinds.get(k, {})
        ok = k in allk
        cons = bool(kr.get("fold_sites")) or kr.get("n_readers", 0) > 0
        status = (True if cons else "one-way") if ok else "dead"
        return (f"engine/season/verb_table.yaml:{r['line'] if r else '?'} verb={v}", f"(log/WITNESS) kind {k}", f"Event({k})", status,
                f"declared={ok}; folds={len(kr.get('fold_sites', []))}; runtime readers={kr.get('n_readers', 0)}; fanned={kr.get('fanned_to_witness')}",
                run_kinds.get(k, 0), sum(1 for s in tests.values() if f'"{k}"' in s))
    if t == "def_writes":
        rel, d, fq = h[1], h[2], h[3]
        c, f = fq.split(".")
        hits = [s for s in fsites if s["site"].startswith(rel + ":") and (s["qual"] == d or s["qual"].startswith(d + "."))
                and s["cls"] == c and s["field"] == f and s["mode"] == "WRITE"]
        fr = fields.get(fq, {})
        frm = f"{rel}:{def_line(rel, d)} {d}"
        to = f"{fq} (" + (f"write_matrix row {fr.get('matrix_row')}" if fr.get("matrix_row") else "no matrix row") + ")"
        if not hits:
            return frm, to, fq, "unverified", "no WRITE site of the field attributed inside the def (may be in a helper/store method)", run_writes.get(fq, 0), 0
        status = True if fr.get("n_readers", 0) else "one-way"
        return frm, to, fq, status, f"write sites {[s['site'] for s in hits][:3]}; field runtime readers={fr.get('n_readers', 0)}", run_writes.get(fq, 0), \
            sum(1 for s in tests.values() if d in s)
    if t == "field_read":
        fq, rel, d = h[1], h[2], h[3]
        c, f = fq.split(".")
        hits = [s for s in fsites if s["site"].startswith(rel + ":") and (s["qual"] == d or s["qual"].startswith(d + "."))
                and s["cls"] == c and s["field"] == f and s["mode"] == "READ"]
        fr = fields.get(fq, {})
        to = f"{rel}:{def_line(rel, d)} {d}"
        written = fr.get("n_writers", 0) or fr.get("n_init", 0)
        status = (True if written else "orphan") if hits else "unverified"
        return fq, to, fq, status, f"read sites {[s['site'] for s in hits][:3]}; field writers={fr.get('n_writers', 0)} init={fr.get('n_init', 0)}", \
            run_writes.get(fq, 0), sum(1 for s in tests.values() if d in s)
    if t == "kind_ref":
        k, rel, d = h[1], h[2], h[3]
        hits = [r for r in krefs if r["kind"] == k and r["site"].startswith(rel + ":") and (r["qual"] == d or r["qual"].startswith(d + "."))
                and not r["ctx"].startswith(("EMIT", "EARN"))]
        kr = kinds.get(k, {})
        prod = [e for e in kr.get("emitter_sites", []) if "fanned=harness" not in e]
        status = (True if prod else "orphan") if hits else "unverified"
        return (f"(log/ledger) kind {k}", f"{rel}:{def_line(rel, d)} {d}", f"{k} claims/Events", status,
                f"refs {[r['site'] + ' ' + r['ctx'] + ' via ' + r['via'] for r in hits][:3]}; producers={len(prod)}; fanned={kr.get('fanned_to_witness')}",
                run_kinds.get(k, 0), sum(1 for s in tests.values() if f'"{k}"' in s and d in s))
    if t in ("token", "calls"):
        if t == "token":
            ra, da, rb, db, tok = h[1:]
        else:
            ra, da, rb, db = h[1:]
            tok = da.split(".")[-1]
        la, lb = def_line(ra, da), def_line(rb, db)
        frm, to = f"{ra}:{la} {da}", f"{rb}:{lb} {db}"
        if la is None or lb is None:
            return frm, to, tok, "dead", "anchor does not resolve", "", 0
        src = def_src(rb, db)
        if t == "calls":
            ok = re.search(rf"\b{re.escape(tok)}\s*\(", src) is not None
        else:
            ok = tok in src
        return frm, to, f"`{tok}`", True if ok else "unverified", f"{'names' if ok else 'does NOT name'} `{tok}` in {db}", "", \
            sum(1 for s in tests.values() if da in s and db in s)
    return "?", "?", "?", "dead", f"unknown hop type {t}", "", 0


if __name__ == "__main__":
    main()
