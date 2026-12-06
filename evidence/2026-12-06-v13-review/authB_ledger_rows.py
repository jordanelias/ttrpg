"""Author B: build the five ledger rows of the v14 adoption and append them (run once).

Usage: python authB_ledger_rows.py --dry   (print)   |   python authB_ledger_rows.py --append
"""
import json
import sys

ROOT = "/home/user/ttrpg/registers/"
EV = "evidence/2026-12-06-v13-review/"

IN_0407 = {
    "id": "ED-IN-0407",
    "date": "2026-12-06",
    "system": "infrastructure/cross-cutting (IN; the v14 adoption)",
    "status": "ratified",
    "needs_jordan": False,
    "confidence": "medium",
    "supersedes_row": False,
    "superseded_by": [],
    "description": (
        "WORKPLAN V14 ADOPTED AS THE ONE ACTIVE PLAN FOR ALL NINE LANES (Jordan, in session 2026-12-06, as relayed by the "
        "orchestrating session: the rebuilt plan is \"the newest workplan\" and replaces v13 as the one active plan per lane; "
        "merging PR #661 ratifies it, ED-1094). v14 is v13 amended: the head moves from workplans/valoria_master_workplan_v13.md "
        "to valoria_master_workplan_v14.md (chapter 16 holds what v14 changes and is read first); every body part keeps its name; "
        "two batches are added, B48-occasion-carrier and B49-chooser-movers (parts valoria_master_workplan_v14_part1 and _part2): "
        "one response-side term, `occasion`, owned by decision/choose.py::score_terms, carried on Question.occasions and the "
        "occasion_answers roster, shipped at occasion_steps 0 (hash equal) by B48 and valued by B49 together with the chooser "
        "settings it reads (B98.01, .09, .11, .13, .15 and .20 become POINTERs to B49). Retired positions, each named with its "
        "successor in the adopting commit: B47.07 (its reading exists at higher strength in the evidence tree), B44.04, B44.05 and "
        "B44w.99 (B44w-wr-motive is dissolved; B44.07 moves to the IN lane as B47.08), B11F1.06 (ED-IN-0352 (7)), B19.52 and "
        "B19.27 (duplicates of B20.08 and B20.23), and B43.04's branches (a), (b) and (d). "
        "workplans/valoria_master_workplan_v12_part10.md, which holds no batch, leaves with a FORK row (B47.06's work). The "
        "inserts into v12's and v13's remaining batches are applied in place. The ruling it rests on: ED-FA-0057 (Jordan licenses "
        "a new choice-score term; supersedes ED-FA-0056 (B) only). Rows filed with it for Jordan, each cited by a BLOCKED "
        "position: ED-FA-0058 (the defender's way out of a war), ED-SC-0056 (a pardon against a computed sentence), ED-MB-0103 "
        "(the ration's units and store-fed provisioning); ED-SC-0055 and ED-MB-0102 stay reserved as v13's plan text names them "
        "(J-10 at B45.04; B19.72's grid row). Held back from ratification (head chapter 16 and the PR body): every Layer 1 item "
        "(listed, none proposed as an edit), canon, every authored CONTENT value (the occasion's worth and its per-row steps among "
        "them), the design calls, the recall row rostered at the common worth against H-207 (A) and the horizon reading of A-114 "
        "(both taken, both listed for overrule), J-03, J-07 and J-10. No code, register row or test is changed by the adoption; "
        "the evidence tree " + EV + " is carried, and nothing outside it loads anything inside it."
    ),
    "citations": [
        "workplans/valoria_master_workplan_v14.md",
        "workplans/valoria_master_workplan_v14_part1.md",
        "workplans/valoria_master_workplan_v14_part2.md",
        "references/restructure_ledger.md -- the MOVED row (valoria_master_workplan_v13.md to _v14.md) and the FORK row (valoria_master_workplan_v12_part10.md)",
        "ED-IN-0406",
        "ED-IN-0362",
        "ED-FA-0057",
        "ED-FA-0058",
        "ED-SC-0056",
        "ED-MB-0103",
        "ED-1094",
        "CLAUDE.md §2",
    ],
    "source": (
        "Jordan's instruction of 2026-12-06 in the v13 review run (PR #661), as relayed by the orchestrating session; "
        "no verbatim adoption sentence is in the repository"
    ),
}

FA_0057 = {
    "id": "ED-FA-0057",
    "date": "2026-12-06",
    "system": "factions (FA, with IN: the chooser's score, decision/choose.py::score_terms; supersedes ED-FA-0056 (B) only)",
    "status": "ratified",
    "needs_jordan": False,
    "confidence": "high",
    "supersedes_row": False,
    "superseded_by": [],
    "citations": [
        "ED-FA-0056 -- (B) superseded; (i) stands",
        "engine/season/decision/choose.py -- score_terms, TERM_NAMES, score_total",
        "engine/season/decision/score_parts.py -- ATTRIBUTED_TERMS",
        "workplans/valoria_master_workplan_v14.md -- chapter 16",
        "workplans/valoria_master_workplan_v14_part1.md -- B48-occasion-carrier",
        "workplans/valoria_master_workplan_v14_part2.md -- B49-chooser-movers",
        EV + "digest/MERGED.jsonl -- CHOOSER-002",
        EV + "o1.md -- the bound on pursuit and design X1",
        "ED-IN-0407",
    ],
    "source": (
        "Jordan, in session 2026-12-06: \"If the choices require a new score term, so be it--it sounds like required "
        "machinery for a crucial piece of game re decision making.\""
    ),
    "description": (
        "RULED. SUPERSEDES ED-FA-0056 (B) ONLY: where a choice runs on nothing, the chooser's score may gain a term. (B)'s "
        "\"the chooser's score is left as it is\" and the plan's C3-L10 (no new choice-score term for an act's matter; no "
        "seventh term) no longer bind. ED-FA-0056 (i) STANDS: B21b's R-05.b set is conspire and covenant, and declare, march "
        "and retain read BUILT OUT at the batches that own their links. What v14 builds on it (ED-IN-0407): one response-side "
        "term, `occasion`, a seventh element of decision/choose.py::score_terms appended after `duty`, named in TERM_NAMES and "
        "in score_parts.ATTRIBUTED_TERMS with the occasion's referent as its owner; it reads Question.occasions (the name the "
        "world's one stamp site already judges, kept rather than dropped) through the occasion_answers roster, on stance's "
        "ladder and scalers, and it adds nothing at occasion_steps 0 (the control). It replaces, unbuilt, the per-lane slot "
        "edits and chain-local terms (B43.04's branch (d), B44.04, B44.05, B47.07, and the war, seat, need and conditional "
        "accuse terms the premise chains proposed); a new verb class joins by one roster row, never by score code. Magnitudes "
        "(the worth and the per-row steps) are content, drafted for Jordan's correction. Layer 1 is not edited."
    ),
}

FA_0058 = {
    "id": "ED-FA-0058",
    "date": "2026-12-06",
    "system": "factions (FA; war: how a war ends, the defender's way out)",
    "status": "proposed",
    "needs_jordan": True,
    "confidence": "medium",
    "supersedes_row": False,
    "superseded_by": [],
    "citations": [
        "workplans/valoria_master_workplan_v12_part37.md -- B23.16 and the BLOCKED position v14 writes beside it",
        "engine/season/queries/world_q.py -- at_war, side_in",
        "engine/season/loop/effects_information.py -- _eff_covenant",
        "engine/season/verb_table.yaml -- give (requires: the receiver is present where the actor is)",
        EV + "c_war.md -- L13, BS-6",
        EV + "digest/MERGED.jsonl -- WAR-050",
        "ED-FA-0057",
        "ED-IN-0407",
    ],
    "source": (
        "the v14 adoption (ED-IN-0407), on the war chain's walk (c_war L13, seed 0, one season, with its control): the one "
        "call on the war chain the five-step ladder does not close."
    ),
    "description": (
        "ONE DESIGN CALL FOR JORDAN: by which route does a side end a war it did not declare? MEASURED (c_war L13, seed 0, "
        "one season): only the attacker's seated committers hold a war (world_q.at_war), so a defender's release is refused "
        "(he holds no commit); a peace offer exists, a covenant on the war handed over by give, after which the attacker's "
        "release ends the war (at_war False, executed), but give requires the receiver present where the actor is, so in play "
        "the offer reaches no distant enemy, and nothing values the release (best score -0.126, ranked about 1,560th). "
        "OPTIONS: (A) an envoy: the offer travels by give, carried in person; the route stands as built and needs only to be "
        "valued; (B) a covenant is delivered to its `to` as dispatch delivers an order (the witness proclaims it; side_in reads "
        "it held), about 5 lines in loop/effects_information.py::_eff_covenant [ASSUMPTION: c_war's estimate]. Either way the "
        "release is valued through the occasion term (ED-FA-0057), never by a war-local term. Not this row: tribute and "
        "capitulation, whose owners are B32.02 and B32.04. No default is taken: the two routes make materially different games "
        "(whether making peace needs a journey). BLOCKED until answered: the v14 position beside B23.16."
    ),
}

SC_0056 = {
    "id": "ED-SC-0056",
    "date": "2026-12-06",
    "system": "social_contest (SC; justice: a pardon against a computed sentence)",
    "status": "open",
    "needs_jordan": True,
    "confidence": "medium",
    "supersedes_row": False,
    "superseded_by": [],
    "citations": [
        "engine/season/loop/effects_governance.py -- _eff_pardon (never an oblige: D-5)",
        "engine/season/loop/predicates.py -- the release refusal: an imposed service ends by its term maturing (A-37, B21.07)",
        "engine/season/verb_table.yaml -- pardon",
        "workplans/valoria_master_workplan_v12_part31_cont.md -- the BLOCKED pardon position v14 writes after B27.28",
        EV + "c_justice.md -- J10, BS-7, BS-7b",
        EV + "digest/MERGED.jsonl -- SOCIAL-057",
        "ED-IN-0407",
    ],
    "source": (
        "the v14 adoption (ED-IN-0407), on the justice chain's walk (c_justice J10, walk3 (b), seed 1, one season, with its "
        "control): the one call on the justice chain the five-step ladder does not close, because the change would overwrite "
        "rulings the code records."
    ),
    "description": (
        "ONE DESIGN CALL FOR JORDAN: may a pardon lift a computed sentence? MEASURED (c_justice J10, walk3 (b), seed 1, one "
        "season): after a computed sentence (an imposed oblige), a pardon by the sentencing Duke and by the King is refused, "
        "and the convict's release is refused; the sentence edge is unchanged and ends only when its term matures. THE CODE "
        "STATES THE RULE: _eff_pardon closes only a restraint (detain, ban), never an oblige (D-5: no obligee-side closer of an "
        "obligation); a party does not release an edge a bench imposed, which ends by its term maturing at MATTER (A-37, "
        "B21.07). OPTIONS: (A) the rulings stand: a sentence runs its term, and pardon stays a closer of restraints; (B) "
        "pardon's domain gains the imposed oblige, with a kind for the remitted sentence in its emits (about 8 lines in "
        "_eff_pardon and 2 data lines in verb_table.yaml [ASSUMPTION: c_justice's estimate]), which overwrites D-5 and A-37 as "
        "the code records them. Until answered the code's rule stands and the v14 pardon position in B27 stays BLOCKED. Not "
        "this row: pardon forming on the restrained (BS-7b), B32.25's for detain and ban."
    ),
    "canonical_source": "registers/editorial_ledger_sc.jsonl",
}

MB_0103 = {
    "id": "ED-MB-0103",
    "date": "2026-12-06",
    "system": "mass_battle (MB, with SE: a field's ration and its provisioning)",
    "status": "open",
    "needs_jordan": True,
    "confidence": "medium",
    "supersedes_row": False,
    "superseded_by": [],
    "citations": [
        "modules/settlements/provision.py -- provision",
        "modules/mass_battle/troop_types/recruitment.py -- TROOPS_PER_WEIGHT, MUSTER_FRACTION",
        "engine/season/seam/wrappers/mass_battle.py -- provision_input, _seat_treasury, _defender_treasury",
        "engine/season/data/fixtures.py -- field_provisioning, REALM_SWEEP (the documented revert)",
        "workplans/valoria_master_workplan_v12_part33_cont.md -- B22.33 and the B22 positions v14 adds",
        EV + "x3.md -- the field_provisioning row; ship-set item 1",
        EV + "g7.md -- SU (the units)",
        EV + "o6.md -- S1, S6, S7; O6-01 (2)",
        EV + "digest/MERGED.jsonl -- WAR-014",
        "ED-MB-0101",
        "ED-IN-0407",
    ],
    "source": (
        "the v14 adoption (ED-IN-0407), on the mass-battle inputs reading (x3, g7, o6): two calls the five-step ladder does "
        "not close, one content and one a delegated-ruled ASSUMPTION (LF-2)."
    ),
    "description": (
        "TWO CALLS FOR JORDAN. (1) THE RATION'S UNITS: a field's ration is bound in population weights (one weight is "
        "TROOPS_PER_WEIGHT people, of whom a tenth bear arms, MUSTER_FRACTION), so 1,000 men eat 10 grain, the ration of "
        "10,000 people: a field eats ten times its soldiers' share and one field can empty a granary (g7, read at the owners, "
        "not run end to end; intent undetermined). OPTIONS: bound and debit in troops (one expression in provision or "
        "provision_input: the ration times MUSTER_FRACTION per weight, about 1 line [ASSUMPTION: g7's estimate]), or keep the "
        "weight's ration as intended. (2) STORE-FED PROVISIONING (LF-2): with field_provisioning on (REALM_SWEEP, the shipped "
        "realm), a side's size is its seat rung's authored grain over the ration, not its levy; 33 of 38 settlements' "
        "treasuries hold no grain, so their defences sit at the crash floor, and one field empties both treasuries (o6 S1, S6, "
        "S7). v14 takes the documented revert now, as a drafted content value in B22 (field_provisioning False in the realm; "
        "hash-identical today because no field is fought, x3), so the levy sizes a field. OPTIONS for the store-fed arm: each "
        "side eats from the stores the economy writes (the defender from the target settlement's own, the attacker from its "
        "seat rung if that holds the ration, else from its march origin's settlement; about 8 lines in the seam's treasury "
        "walk, provision untouched [ASSUMPTION: o6's estimate]), or the treasury walk stays as delegated. Until answered the "
        "store-fed arm stays off."
    ),
    "canonical_source": "registers/editorial_ledger_mb.jsonl",
}

TARGETS = [
    ("editorial_ledger_in.jsonl", [IN_0407]),
    ("editorial_ledger_fa.jsonl", [FA_0057, FA_0058]),
    ("editorial_ledger_sc.jsonl", [SC_0056]),
    ("editorial_ledger_mb.jsonl", [MB_0103]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "--dry"
    for fname, rows in TARGETS:
        lines = [json.dumps(r, ensure_ascii=False) for r in rows]
        for ln in lines:
            json.loads(ln)
        if mode == "--append":
            path = ROOT + fname
            existing = open(path, encoding="utf-8").read()
            ids = {json.loads(l)["id"] for l in existing.splitlines() if l.strip()}
            for r in rows:
                assert r["id"] not in ids, r["id"] + " already in " + fname
            assert existing.endswith("\n")
            with open(path, "a", encoding="utf-8") as fh:
                for ln in lines:
                    fh.write(ln + "\n")
            print("appended", [r["id"] for r in rows], "to", fname)
        else:
            for r in rows:
                print(fname, r["id"], len(json.dumps(r)))
