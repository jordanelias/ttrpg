#!/usr/bin/env python3
import json, sys
OUT = "/tmp/claude-0/s/820534643000/scratchpad/digest/ECONOMY.jsonl"
W = "workplans/valoria_master_workplan_"
C = {  # carrier strings, each file:line opened/grepped in the current tree
 "B12c.02": f"B12c.02 ({W}v12_part28.md:113)",
 "B12c.06": f"B12c.06 ({W}v12_part28.md:172)",
 "B12c.11": f"B12c.11 ({W}v12_part28.md:322)",
 "B12c.12": f"B12c.12 ({W}v12_part28.md:336)",
 "B12c.13": f"B12c.13 ({W}v12_part28.md:375)",
 "B12c.14": f"B12c.14 ({W}v12_part28.md:393)",
 "B12c.15": f"B12c.15 ({W}v12_part28.md:414)",
 "B12c.16": f"B12c.16 ({W}v12_part28.md:428)",
 "B12c.17": f"B12c.17 ({W}v12_part28.md:446, HELD)",
 "B12c.18": f"B12c.18 ({W}v12_part28.md:450)",
 "B12c.19": f"B12c.19 ({W}v12_part28_cont.md:9)",
 "B12c.34": f"B12c.34 ({W}v12_part28_cont.md:235)",
 "B33.30": f"B33.30 ({W}v12_part38.md:99, HELD)",
 "B37.10": f"B37.10 ({W}v12_part32.md:255)",
 "B37p.05": f"B37p.05 ({W}v12_part34_cont.md:243)",
 "B43.04": f"B43.04 ({W}v13_part3.md:53)",
 "B44.04": f"B44.04 ({W}v13_part4.md:194)",
 "B44.05": f"B44.05 ({W}v13_part4.md:226)",
 "B98.21": f"B98.21 ({W}v12_part44.md:510)",
 "B98.23": f"B98.23 ({W}v12_part44_cont.md:9)",
 "B98.25": f"B98.25 ({W}v12_part44_cont.md:31)",
 "B98.27": f"B98.27 ({W}v12_part44_cont.md:50)",
 "B98.28": f"B98.28 ({W}v12_part44_cont.md:61)",
 "B98.29": f"B98.29 ({W}v12_part44_cont.md:72)",
 "B98.30": f"B98.30 ({W}v12_part44_cont.md:84, BLOCKED content)",
 "B98.31": f"B98.31 ({W}v12_part44_cont.md:91)",
 "B98.33": f"B98.33 ({W}v12_part44_cont.md:113)",
 "B98.34": f"B98.34 ({W}v12_part44_cont.md:124, BLOCKED)",
 "B98.36": f"B98.36 ({W}v12_part44_cont.md:143)",
 "B98.43": f"B98.43 ({W}v12_part44_cont.md:212)",
 "B98.81": f"B98.81 ({W}v12_part44_cont2.md:221)",
 "B98.95": f"B98.95 ({W}v12_part44_cont2.md:368, BLOCKED)",
}
rows = []
def R(title, kind, subsystem, owner, ev, fix, *, scale=("subsystem",), premise=(), ners=None, sources=(),
      verified_by=(), status="OPEN", layer="2", carrier=(), deps=(), saliency="n/a", nj=False, notes=None,
      conflicts=None, nv=None):
    grade, cites = ev[0], list(ev[1])
    seeds = ev[2] if len(ev) > 2 else None
    seasons = ev[3] if len(ev) > 3 else None
    control = ev[4] if len(ev) > 4 else False
    ff, ft, fl, fg = fix
    o = {
        "id": "ECONOMY-%03d" % (len(rows) + 1), "cat": "ECONOMY", "title": title[:120], "kind": kind,
        "subsystem": subsystem, "scale": list(scale), "premise": list(premise), "ners": list(ners) if ners else None,
        "evidence": {"grade": grade, "cites": cites, "seeds": seeds, "seasons": seasons, "control": control},
        "sources": list(sources), "verified_by": list(verified_by), "status": status, "owner": owner, "layer": layer,
        "fix": {"form": ff, "text": ft[:400], "est_lines": fl, "grounded": fg},
        "carrier": [C.get(c, c) for c in carrier], "dependencies": list(deps), "saliency": saliency,
        "needs_jordan": nj, "notes": (notes[:300] if notes else None),
    }
    if grade in ("GREP", "CLAIM") or nv:
        o["needs_verification"] = True
    if conflicts is not None:
        o["conflicts"] = conflicts
        o["adjudicated"] = None
    rows.append(o)

# ---------------------------------------------------------------- A. the countdown, treasuries, horizon
R("The realm economy is a one-shot countdown: treasuries seeded once, nothing refills them, 0 at season 3, 9 cohorts dead at season 5",
  "DEFECT", "settlements", "engine/season/loop/effects_governance.py",
  ("RAN", ["o7/realm_famine_0.txt (reopened): short 0,0,0,3,27,28 for seasons 0-5; died 0..0,9 at season 5 (cohorts 40->31); realm grain 2484->4456; requisition.taken 0, exchange.made 0 every season",
           "g4/r6_0_8.txt s3-s7 (reopened): duchy and territory treasuries (0,0) from s3; 12 of 40 cohorts dead by s6 (cohorts 31, then 28) while settlements hold 4.4x build grain",
           "engine/season/data/fixtures.py:804 (reopened: granary_seasons=4, seed once at build; engine/season/boot/realm.py::seed_stores cited by o7, not reopened)",
           "o7.md E1 / p_treasury_clock.py: 23 of 38 settlements run a structural deficit; every treasury above them holds exactly 4.0 seasons of it"],
   "0", 8, True),
  ("NEW", "A verb flow refills the treasury: requisition's amount read from the seat's believed stock/shortfall (not default_transfer_amount 1), valued by the need term (CHOOSER-033); or lateral exchange (B12c.14/.15). A MATTER-side tax is barred by 04 F.18. g4 ranks B12c.34 (vertical, same duchy) or B12c.14+.15 (lateral, cross-duchy) as cheapest.", 15, False),
  scale=("subsystem", "cross"), premise=["A4.S9", "A5.G3", "R-04.c6", "E1(o7)", "E7b(g4)"], ners=["R", "S", "N"],
  sources=["o7.md:E1,TOP10 #1,F3", "g4.md:E7b,R6,R7,REPAIRS 0,RECEIPT 2", "p1_A4.md:S9 RUN C (superseded)", "x4.md:main table row 12", "c_famine.md:STEP 0 (header only; chain run not landed)"],
  layer="2; 04 F.18 (a verb, not a MATTER clock)", carrier=["B12c.34", "B12c.13", "B12c.14", "B12c.15"],
  deps=["CHOOSER-033"], saliency="IMPROVE",
  notes="One seed (0). R6 is a no-actor run; with the chooser the famine is measured only to season 1 (equal stores) so 'chooser does not rescue seam towns s3-6' is inference (g4). Even if built, requisition/exchange are attempted 0 today (CHOOSER-001).")

R("A4 S9 / A5 G3 'scarcity does not arise in the realm' (3 seasons, grain +42%, 0 short) is a horizon artefact",
  "STALE", "settlements", "workplans/valoria_master_workplan_v13_part4.md",
  ("RAN", ["p1_A4.md:S9 RUN C (3 seasons, seed 0: grain 2160->3066, 0 eaters short)",
           "o7/realm_famine_0.txt (reopened): first shortfall in season 3, 27 of 40 cohorts short in season 4, deaths in season 5",
           "x_aperture_4_0.txt:211-216 (reopened: 4 seasons seed 0, settlements_empty 0, larder_draws_from_another_rung 6: consistent with the countdown, not a contradiction)"],
   "0", 8),
  ("CLOSE", "Where a plan row or gate relies on 'no realm scarcity' (B44.04 (3) supply at two seasons, B98.25/.27/.29/.31 two-season rules) it must name the horizon at which scarcity arises (season 3-5) instead of reading two seasons.", None, False),
  scale=("subsystem", "cross"), premise=["A4.S9", "A5.G3"], ners=["R"],
  sources=["g4.md:E7b,RECEIPT 2", "o7.md:TOP10 #1", "p1_A4.md:S9", "p1_A5.md:G3 line 88", "k5.md:D-34", "s6.md:S5 row", "x4.md:RECEIPT 7"],
  verified_by=["G4:NARROWED (A4/A5 reading holds for its 3-4 season horizon)", "K5:CONFIRMED (D-34 support: 4-season aperture reading exists, one seed)"],
  status="SUPERSEDED", carrier=["B44.04"], deps=["ECONOMY-001"], saliency="n/a",
  notes="Horizon effect. B44.04 (3) already says: if supply is ~0 name the horizon at which it is not (part4.md:194-196). CHOOSER-060 reasons 'supply ~0' from the 3-season +42%.")

R("D-34 closes ED-SE-0065(2) (granary seed vs larder walk) as content plus a four-season reading; deaths fall in season 5",
  "PLAN-DEFECT", "plan", "workplans/valoria_master_workplan_v13.md",
  ("PARTIAL", ["f4.md:114 (reopened: D-34 closes call (2); 'what is left is a measurement, B99's four-season reading'; REOPEN if a settlement reads empty while a seated rung above holds stock, or the duchy pool is short at season 4)",
               "o7/realm_famine_0.txt (reopened): treasuries 0 at season 3, short 27 at season 4, 9 died at season 5",
               "workplans/valoria_master_workplan_v13.md:605 (reopened: ED-SE-0065 (2),(4),(5) answered by the ladder, disposed at B47.03)"],
   "0", 8),
  ("CLOSE", "State at D-34 that granary_seasons x deficit sets the date of the first famine (season 3-5) and that a four-season reading ends before the deaths; widen B99's larder reading or quote the countdown, rather than closing on 'two settings with reverts'.", 4, False),
  premise=["ED-SE-0065(2)", "H-527", "H-528"], ners=["R"],
  sources=["f4.md:D-34", "k5.md:D-34", "ledger_claims.md:D-34", "g4.md:E7b", "o7.md:E1,F3"],
  verified_by=["K5:CONFIRMED (code encodes option A; closure support misstated, four-season reading exists)"],
  carrier=["B47.03 (workplans/valoria_master_workplan_v13.md:605)"], deps=["ECONOMY-001"], saliency="EDIT",
  notes="Whether the closure stands is Fable's call; the facts: closure rests on settings having owners and reverts, the cliff is at season 5.")

R("H-527's own control arm (granary_seasons 0) cannot run on the shipped realm: SeasonDriver raises Unspecified (H-241)",
  "DEFECT", "settlements", "engine/season/loop/driver.py",
  ("RAN", ["x4/r_gs0_0.log (x4 E-2: build_realm(0, fixtures=REALM_FIXTURES.sweep('granary_seasons', 0)) builds, SeasonDriver(w) raises)",
           "engine/season/loop/driver.py:193-200 (reopened: raise Unspecified('`field_provisioning` is on and no treasury the field reads holds one ration', 'H-241'))",
           "engine/season/data/fixtures.py:2094 (reopened: REALM_SWEEP = ('field_provisioning', True))",
           "engine/season/data/fixtures.py:804 (reopened: granary_seasons swept 0 (control) / 4 (SHIPPED) / 8)"],
   "0", 0),
  ("CLOSE", "An order/interaction effect between two shipped settings: the swept 0 point of granary_seasons is unrunnable because the realm's one override (field_provisioning True) needs a stocked treasury. Either run the 0 arm with field_provisioning off, or have the driver not require a ration when granary_seasons is 0.", 3, False),
  premise=["H-527", "H-241"], ners=["R"],
  sources=["x4.md:E-2,row 12"], carrier=[], saliency="EDIT",
  notes="x4 used granary_seasons 1 for its scarce-realm arm instead. Not run by anyone else; reasoned cause is the driver's own message (reopened).")

# ---------------------------------------------------------------- B. hunger consequence, scale and the plan's two-season rules
R("hunger_loss per_cohort inverts scale: a weight-40 town dies in 1 season, weight 2 in 2-4 (per_head: 4-6 at every weight)",
  "DEFECT", "settlements", "engine/season/data/fixtures.py",
  ("RAN", ["o7/p_hunger_edge.py seeds 0-4 (o7 S2): seasons-to-death per_cohort w2 [2,2,3,3,4] w5 [1,1,2,2,3] w10 [1,1,2,1,2] w40 [1,1,1,1,1]; per_head arm [4,4,5,4,6] at every weight",
           "engine/season/data/fixtures.py:722 (reopened: hunger_loss='per_cohort', swept per_cohort/per_head)",
           "x4.md E-1/E-3 (micro, 12 seeds x 16 seasons: per_head W3 0 deaths vs 1/12 shipped; per_head (10,12) still dies later: 11/12)"],
   "0-4", 7, True),
  ("DATA", "Flip hunger_loss to per_head (one owner, fixtures.py); the arm exists and B98.31 row 38 already decides it by ladder step 3. Unlike famine_loss it does not need body_mend to be safe, but a never-feedable town still dies later.", 1, True),
  scale=("subsystem",), premise=["A4.S1", "S2(o7)", "H-304", "H-305"], ners=["S", "R"],
  sources=["o7.md:S2,TOP10 #4", "x4.md:main table row 2,E-1,E-3", "p1_A4.md:S1 (H-304/H-305 not re-run)", "c_famine.md:STEP 2 L7 (header only)"],
  carrier=["B98.31"], saliency="EDIT",
  notes="Evidence also reasons from a response window: relief lands one MATTER behind the drain, so cohorts dying within 2 seasons cannot be saved (ECONOMY-031).")

R("B98.31 (per_head, famine_loss) rule 'summed hunger loss differs at some seed, seeds 0-2, two seasons' cannot fire: no cohort is short before season 3",
  "PLAN-DEFECT", "plan", "workplans/valoria_master_workplan_v12_part44_cont.md",
  ("PARTIAL", ["workplans/valoria_master_workplan_v12_part44_cont.md:91-95 (reopened: INSTRUCTION (1)(a) differs at some seed, seeds 0 to 2, two seasons; (2)(a) weight.changed above 0 at some seed)",
               "o7/realm_famine_0.txt (reopened): short 0,0,0 for seasons 0-2",
               "engine/season/data/fixtures.py:804 (reopened: granary_seasons=4)"],
   "0", 2),
  ("CLOSE", "Rule (U4) says 'none: that setting ships nothing and its reading is B99's', so the flip ships nothing at two seasons. Judge per_head/famine_loss on a scarce fixture (as x4 did) or at the horizon where cohorts go short, not on the shipped realm at two seasons.", 3, False),
  premise=["B98.31", "A-114"], ners=["R"],
  sources=["x4.md:main table rows 2,3,5,RECEIPT 7", "o7.md:S2,M-b"], carrier=["B98.31"], deps=["ECONOMY-002"], saliency="EDIT",
  notes="Derived: rule text reopened plus o7's short counts; the B98 probe itself was not run.", )

R("B98.29 gate (4) (a territory short two consecutive seasons, three seeds) cannot fire inside two seasons on the shipped realm",
  "PLAN-DEFECT", "plan", "workplans/valoria_master_workplan_v12_part44_cont.md",
  ("PARTIAL", ["workplans/valoria_master_workplan_v12_part44_cont.md:72-80 (reopened: gate (4) 'at least one territory reads shortfall in two consecutive seasons'; STOPS IF two seasons fall in one year)",
               "o7/realm_famine_0.txt (reopened): no shortfall before season 3"],
   "0", 2),
  ("CLOSE", "Read gate (4) on the scarce fixture or at a horizon past season 3; the mean-harvest-factor half is independent of horizon and can still run at two seasons.", 3, False),
  premise=["B98.29", "H-26"], ners=["R"],
  sources=["x4.md:main table row 15,RECEIPT 7"], carrier=["B98.29"], deps=["ECONOMY-002"], saliency="EDIT",
  notes="Derived from rule text plus o7 counts; B98.29's probe not run.")

R("B98.25 (arrival_report on) needs an arrival Observation in two seasons: the realm completes no journey, so it ships nothing",
  "PLAN-DEFECT", "plan", "workplans/valoria_master_workplan_v12_part44_cont.md",
  ("PARTIAL", ["workplans/valoria_master_workplan_v12_part44_cont.md:31-36 (reopened: rule (a) count of travel.ended holding an arrival Observation above 0 at some seed, else ship nothing)",
               "x_aperture_4_0.txt:130-131 (reopened: migrate att 1 refused, move att 0, 4 seasons)"],
   "0", 4),
  ("CLOSE", "arrival_report is free and is the destination knowledge ECONOMY-025 needs; flip it with the travel motive (B44.05) or judge it on a fixture that completes journeys.", 2, False),
  premise=["B98.25", "H-525"], ners=["R"],
  sources=["x4.md:main table row 11,RECEIPT 7", "s5.md:B98.25 (reach P, SAL weak)"], carrier=["B98.25", "B44.05"],
  saliency="EDIT", notes="x4: scarce fixture has 1-2 travel.ended in 6 seasons; realm ~0 (o7 S4/H-545).")

R("B98.27 (route_pricing on) rule needs executed moves to FALL; the realm executes none, so 0 vs 0 cannot fall",
  "PLAN-DEFECT", "plan", "workplans/valoria_master_workplan_v12_part44_cont.md",
  ("PARTIAL", ["workplans/valoria_master_workplan_v12_part44_cont.md:50-56 (reopened: rule 'on the on arm executed moves to another place fall and acts per acting person do not rise, at every seed')",
               "x_aperture_4_0.txt:131 (reopened: move formed 50 offered 50 att 0)"],
   "0", 4),
  ("CLOSE", "Flip route_pricing only after a journey exists (B44.05) and read the rule on a world with moves.", 2, False),
  premise=["B98.27", "H-541"], ners=["R"],
  sources=["x4.md:main table row 10,RECEIPT 7", "s5.md:B98.27 (SAL, P A4.S5)", "ks_c.md:A4.S5 row"],
  carrier=["B98.27", "B44.05"], saliency="EDIT", notes="Derived: rule text + aperture 0 attempts.")

R("famine_loss ships 0: a starving cohort dies whole at one stroke; at 250 it thins to what its harbour feeds (needs body_mend)",
  "DEAD", "settlements", "engine/season/data/fixtures.py",
  ("RAN", ["engine/season/data/fixtures.py:729 (reopened: famine_loss=0, swept 0/250/500)",
           "x4.md E-3 (micro W10 D12, 12 seeds x 16 seasons: famine 250 -> 1 death, 58 weight.changed, town 10->8->6->5->4; per_head+famine 250 -> 0 deaths, weights 3-8; famine 250 without mend leaves the fed town alive at body 0 for 8+ seasons)",
           "o7.md M-b (loop/matter.py:787-794: block skipped at 0)"],
   "0-11", 16, True),
  ("DATA", "Switch famine_loss to 250 together with body_mend True and per_head; alone it leaves a fed, thinned town at body 0. per_head masks famine_loss at weights <= 3.", 1, True),
  premise=["H-49", "A4.S6", "R-04.c6"], ners=["R", "S"],
  sources=["x4.md:main table row 3,E-1,E-3", "o7.md:M-b", "p1_A4.md:S1 (a)", "p1_A5.md:LP-B"],
  carrier=["B98.31"], deps=["ECONOMY-011", "ECONOMY-005"], saliency="EDIT",
  notes="Micro-world evidence only (realm runs killed under load 56-75).")

R("body_mend ships False: hunger is a one-way ratchet; 6 of 12 micro towns sit at body 100 for 15 seasons with a full larder",
  "DEAD", "settlements", "engine/season/data/fixtures.py",
  ("RAN", ["engine/season/data/fixtures.py:715 (reopened: body_mend=False, swept False/True, H-211)",
           "x4.md E-1 (micro seeds 0-11, 16 seasons: mend True -> 165 body.changed rises; per_head+famine 250+mend: bodies 788-1000)",
           "o7.md M-c (loop/matter.py:808-821)"],
   "0-11", 16, True),
  ("DATA", "Switch body_mend on with the hunger set. B37p.05 already sets it True for the named-person arm (recovery_step 50), and the same dial mends cohorts.", 1, True),
  premise=["H-211", "A-15"], ners=["R"],
  sources=["x4.md:main table row 4,E-1", "o7.md:M-c", "s2.md:B37p.05 (flips body_mend True)"],
  carrier=["B37p.05"], saliency="EDIT",
  notes="x4 says 'no B98 row'; the plan carries the flip at B37p.05 (part34_cont.md:243 reopened), not at B98.")

R("regrow_seasons ships 0: no births, population only falls and nothing recovers from any loss",
  "DEAD", "settlements", "engine/season/data/fixtures.py",
  ("RAN", ["engine/season/data/fixtures.py:736 (reopened: regrow_seasons=0, swept 0/1/2)",
           "o7/realm_margin.txt: 40 cohorts, weights 2 x39 + 4, total 82; p1_A4.md S6: weight 82 steady 3 seasons, 40-season fed cohort weight 2 throughout",
           "engine/season/loop/census.py:1-12 (cited by o7 K1: 'NO CLOCK GENERATES ANYTHING')"],
   "0", 40),
  ("DATA", "Value is Jordan's content: x4 says only a realm-scale value (4 or 8) is safe, with body_mend, famine_loss and per_head on; 1 and 2 are runaway (ECONOMY-013).", 1, True),
  premise=["H-49", "A4.S6", "R-04.c6"], ners=["R"],
  sources=["x4.md:main table row 5,E-5", "o7.md:M-d,K1", "p1_A4.md:S6"], carrier=["B98.31"], deps=["ECONOMY-013"],
  nj=True, saliency="EDIT", notes="B98.31 row 39 BLOCKED (A-114) by the two-season horizon (part44_cont.md:95).")

R("regrow at 1 or 2 is runaway at realm scale: +38% population in one season; at micro it overshoots the harbour and starves",
  "DEFECT", "settlements", "engine/season/loop/matter.py",
  ("PARTIAL", ["x4/partial_gs1need_0.json (x4 E-5: realm run gs1need season 0 only, run then killed): 31 weight.changed, cohort weight 82->113",
               "x4.md E-3 micro (W3 D6, regrow 1: seed 0 grows 3->5, outgrows 40-grain harbour, whole town dead at tick 11; regrow 2: 3->4, survives at body 10)",
               "engine/season/loop/matter.py:829-847 (cited by o7 M-d: full body, housed, fed, quiet >= regrow_seasons, population < capacity -> weight += 1)"],
   "0-1", 1),
  ("CLOSE", "Regrowth reads 'fed this season plus room', not surplus, and a realm cohort is two heads, so +1 head is +50% per town per season bounded by dwellings, never by food. Choose a slower value (x4: 4 or 8) and keep it with famine_loss/per_head/mend; or read stock surplus.", 5, False),
  premise=["H-49", "B98.31 row 39"], ners=["R", "S"],
  sources=["x4.md:E-5,E-3,main table row 5"], carrier=["B98.31"], deps=["ECONOMY-011", "ECONOMY-053"], saliency="IMPROVE",
  notes="Realm figure is one season of a killed run (season 0 only); micro arms completed.")

R("regrow sweep: the fixture comment and H-49 say 0/1/2; B98.31 row 39 quotes the source's 0/4/8",
  "CONFLICT", "plan", "workplans/valoria_master_workplan_v12_part44_cont.md",
  ("FULL", ["engine/season/data/fixtures.py:735-736 (reopened: 'swept 0 / 1 / 2' H-49)",
            "workplans/valoria_master_workplan_v12_part44_cont.md:95 (reopened: 'The source's sweep is 0 / 4 / 8 ... cannot reach 4 inside two seasons')"],),
  ("CLOSE", "One dial, two sweeps. Pick one at the owner (fixtures.py) and make B98.31's A-114 reason match it (at 1 the arm fires in season 0).", 2, False),
  premise=["H-49", "A-114"], ners=["S"],
  sources=["x4.md:E-5,main table row 5", "o7.md:M-d"], carrier=["B98.31"], deps=[], saliency="EDIT",
  conflicts=[{"source": "engine/season/data/fixtures.py:735-736", "claim": "regrow_seasons is swept 0 / 1 / 2 (H-49)", "evidence": "reopened"},
             {"source": "workplans/valoria_master_workplan_v12_part44_cont.md:95", "claim": "the source's regrow sweep is 0 / 4 / 8, so a target past two seasons (A-114) blocks the flip", "evidence": "reopened"}],
  notes="x4: at 1 the arm fires in season 0, so the plan's 'cannot reach 4 inside two seasons' rests on the plan's sweep, not the register's.")

R("season_terms ship 1.0 on every multiplier: winter == summer (200 seeds x 4 seasons); the year is a label",
  "DEAD", "worldclock", "engine/season/rosters.yaml",
  ("RAN", ["engine/season/rosters.yaml:2430-2447 (reopened: season_terms values yield 1.0 want 1.0 illness 1.0 hardship 0 in all four seasons; 'the calendar runs and moves nothing')",
           "p1_A4.md:S2 RUN (season_factor_of 200 seeds x 4 seasons: spring 1.012 summer .987 autumn 1.032 winter 1.008)",
           "x4.md E-3 (swept winter arm yield .25 want 1.5 illness 2.0: 9 of 12 thin-margin towns dead in 16 seasons vs 1 of 12 shipped; with per_head+famine+mend+spell+regrow 1: 0 of 12, 83 shortfalls)"],
   "0-11", 16, True),
  ("DATA", "Values are Jordan's (B98.30 BLOCKED on content). Evidence for the choice: winter alone is a massacre at a thin margin and survivable only with per_head + body_mend on, so ship winter only together with that set.", 4, False),
  scale=("subsystem", "engine"), premise=["A4.S2", "CP-T10-03", "R-04.c6"], ners=["E", "R", "N"],
  sources=["p1_A4.md:S2,cut table", "o7.md:C2,TOP10 #7", "x4.md:main table row 1,E-3", "s6.md:S2", "ks_c.md:A4 S2"],
  verified_by=["KS-C:CONFIRMED (S2 year is flat; B98.30 BLOCKED p44c:84-89)"],
  carrier=["B98.30"], deps=["ECONOMY-005", "ECONOMY-011"], nj=True, saliency="IMPROVE",
  notes="Winter result is micro-world only; the realm winter run was killed. world clock cut would also kill age_of/season_spell keys (A4).")

R("season_terms 'illness' is a required key read by nobody: no season_term( caller passes it; body_hazard reads illness_rate only",
  "DEAD", "worldclock", "engine/season/queries/world_q.py",
  ("GREP", ["grep (reopened): season_term( callers in engine/ non-test = world_q.py:1622 (hardship), :1660 (yield), :1918 (want); none passes 'illness'",
            "engine/season/data/rosters.py:1001 (reopened: loader requires keys yield, want, illness, hardship)",
            "engine/season/rosters.yaml:2437 (reopened: 'illness is read by CP-T10-05'; o7 cites world_q.py:2538: CP-T10-05 illness_by_hunger not landed)"],),
  ("CUT", "Delete the key from the roster and the loader's required set, or wire it into body_hazard (multiply illness_rate by season_term(w, 'illness')): one line at the one owner.", 2, True),
  premise=["CP-T10-05"], ners=["E"],
  sources=["o7.md:C2", "x4.md:main table row 1b"], carrier=[], saliency="EDIT",
  notes="Wiring matters only if illness_rate leaves 0 (B37.10).")

R("season_spell_draw ships (): no regional multi-season drought, the one weather mechanism with memory",
  "DEAD", "worldclock", "engine/season/data/fixtures.py",
  ("RAN", ["engine/season/data/fixtures.py:562 (reopened: season_spell_draw=(), swept () / (-1, 0, 1))",
           "x4.md E-3 (micro W3 D3: spell (-1,0,1) -> 2 deaths of 12 vs 1, 32 shortfalls vs 27; invariants 0)",
           "o7.md C4 (world_q.season_spell :1598 returns 0 when ())"],
   "0-11", 16, True),
  ("DATA", "Switch on (-1, 0, +1) as part of the set; mean harvest stays inside the control spread per B98.29's reading.", 1, True),
  premise=["H-26", "A4.S9"], ners=["R"],
  sources=["o7.md:C4", "x4.md:main table row 15,E-3", "p1_A4.md:S2 (spell shipped ())"], carrier=["B98.29"], deps=["ECONOMY-007"], saliency="EDIT")

R("Natural death is off: age_step and illness_rate ship 0, cohorts have no age hazard, named people are immortal; no no-act vacancy source",
  "DEAD", "worldclock", "engine/season/data/fixtures.py",
  ("RAN", ["engine/season/data/fixtures.py:748-749 (reopened: age_step=0.0, illness_rate=0.0)",
           "p1_A5.md:158 (TESTED illness_rate .05, 2 seasons: 5 deaths, 3 seats vacated incl. a faction leader, 0 refills)",
           "p1_A4.md:S6 (named person 40 seasons immortal; a cohort has no age hazard by design, world_q.py:1712-1716)"],
   "0", 2, True),
  ("DATA", "B37.10 chooses values by a two-season calibration (A-15). Order: refill path before vacate (K1-3); the plan adds a B37.99 'life' reading instead of a gate.", 4, False),
  scale=("subsystem", "cross"), premise=["A4.S6", "G7", "A-15", "K1-3"], ners=["R"],
  sources=["o7.md:M-e,F1", "p1_A4.md:S6", "p1_A5.md:LP-B", "s2.md:B37.10", "t2.md:B37.10 (KEEP DATA)", "s5.md:F6", "s6.md:P2"],
  verified_by=["V4:CONFIRMED (age/illness dials ship 0, v4.md:46)"],
  carrier=["B37.10"], deps=["CHOOSER-059"], saliency="IMPROVE",
  notes="Whether B37.10 gates on the motive build is CHOOSER-059 (t2/s6 vs K1 #3 disagree). A-15 'natural death on' is Jordan's ruling; values come from the calibration.")

R("wear_draw ships False: fabric decline is a fixed rate with no variance; x4 turns it on at (pool 6, step 0.12)",
  "DEAD", "settlements", "engine/season/data/fixtures.py",
  ("RAN", ["engine/season/data/fixtures.py:766-768 (reopened: wear_draw=False; pool/step None; swept False / True (pool 4, step 0.12) / True (pool 6, step 0.08))",
           "x4.md E-3 (micro, reads 16: harbour 820/845 after 16 seasons vs 840 fixed, mean kept)",
           "o7.md M-g (loop/matter.py:268-291 returns before reading a Site when off)"],
   "0-11", 16, True),
  ("DATA", "Switch on; B98.23's probe picks the step from {0.06..0.24}: 0.12 is a member, not shown to be the pick.", 1, True),
  premise=["H-523"], ners=["R"],
  sources=["o7.md:M-g", "x4.md:main table row 7,E-3"], carrier=["B98.23"], saliency="EDIT")

R("lattice_coupling 0 and wound False: calamity pull/rupture code returns before reading a Site; not measured in any run",
  "DEAD", "settlements", "engine/season/data/fixtures.py",
  ("GREP", ["engine/season/data/fixtures.py:758 (reopened: lattice_coupling=0, swept 0/250/500, H-235)",
            "o7.md M-g (loop/matter.py:205-259, :302-341 return early at lines 245/271/308; not reopened)"],),
  ("DATA", "Needs wound=True at build (no Site starts broken so the pull has nothing to pull toward); B98.21 flips both. x4 did not measure (realm run killed).", 2, False),
  premise=["H-235"], ners=["R"],
  sources=["o7.md:M-g,F1", "x4.md:main table row 8"], carrier=["B98.21"], saliency="EDIT",
  notes="Not measured; x4 verdict NOT TESTED.")

R("Dwelling and garrison wear ship 0: houses and walls last forever; nothing reads a dwelling's condition so wear has no consequence",
  "DEAD", "settlements", "engine/season/rosters.yaml",
  ("RAN", ["p1_A4.md:S3 (dwelling 1000,1000,1000 over 6 seasons; garrison wear 0; production sites wear 10/season: MW 8 seasons -> 920; realm 3 seasons 129 condition.worn)",
           "x4.md E-3 (wear 10 on dwelling + garrison: conditions 840 after 16 seasons, nothing observable: no repair is ever chosen)",
           "o7.md M-f (loop/matter.py:1036-1072; rosters wear_per_season)"],
   "0", 16, True),
  ("DATA", "Non-zero dwelling/garrison wear is Jordan's value; switch on only after a repair motive exists (ECONOMY-047) and housing counts condition (ECONOMY-022), else it is a silent monotone decline. Flipping it would also block B98.21 (STOPS IF a wear-0 kind differs, per x4).", 2, False),
  premise=["A4.S3", "H-307"], ners=["R", "S"],
  sources=["o7.md:M-f,S7", "x4.md:main table row 6", "p1_A4.md:S3,S4"], carrier=[], deps=["ECONOMY-022", "ECONOMY-047"],
  nj=True, saliency="EDIT", notes="B98.43 (Church buildings only) is not a carrier for dwellings or garrisons; H-307 uncarried (grep -w workplans/: 0).")

R("Housing capacity counts dwellings, not their condition (H-307): condition 0 and 1000 both give capacity 3; overcrowding has no consequence",
  "DEFECT", "settlements", "modules/settlements/housing.py",
  ("RAN", ["p1_A4.md:S3 (3 dwellings at condition 0 and 1000 both capacity 3; overcrowded fed cohort pop 9 vs capacity 3, 6 seasons: body 1000)",
           "engine/season/hole_register.yaml:5933 (reopened: H-307 'HOUSING CAPACITY IGNORES THE CONDITION OF THE DWELLINGS', measured)",
           "o7.md S5 (core callers: boot/realm.py seat cohorts, matter.py:842 regrow ships 0, effects_migration.py:240/:275, world_q.py:6733)"],
   "0", 6, True),
  ("REUSE", "Capacity = floor(sum(condition)//scale) as fortification does for walls (one line at housing.py, plus the world_q projection handing HousingInput the dwellings' conditions). Two ladders for one quantity is an S defect (0.06).", 6, True),
  premise=["H-307", "A4.S3"], ners=["S", "R"],
  sources=["o7.md:S5,TOP10 #9", "p1_A4.md:S3", "p2_C3.md (housing conditions not read)"],
  verified_by=["K1:KILLED (cull of migrate+housing: B44.04 'cut - no: move is the only person-scale relocation')"],
  carrier=[], saliency="EDIT",
  notes="H-307 is cited by no workplan position (grep -w H-307 workplans/: 0). Capacity is also the migration throttle and regrowth bound, both dark.")

R("road_hazard and exposure.py are unreachable: no journey completes in computed play, so the road draw is never reached",
  "UNREACHED", "settlements", "modules/settlements/exposure.py",
  ("PARTIAL", ["engine/season/data/fixtures.py:1986 (reopened: road_hazard='off')",
               "x_aperture_4_0.txt:130-131 (reopened: migrate att 1 refused, move att 0)",
               "o7.md S4 (loop/matter.py:980 reads ROAD_HAZARD_ON; H-545)"],
   "0", 4),
  ("NONE", "Switch road_hazard on only after journeys exist (B44.05) and a journey completes in a seeded run; B98.95 is BLOCKED on that carrier. A4's cut-table calls it a FALSE N-line today.", None, False),
  premise=["A4.S3", "H-541", "H-545"], ners=["N"],
  sources=["o7.md:S4", "x4.md:main table row 9", "p1_A4.md:cut table"], carrier=["B98.95", "B44.05"], deps=["CHOOSER-060"], saliency="n/a")

R("arrival_report ships off: a traveller learns nothing of where he arrives (the pull side of migration)",
  "DEAD", "settlements", "engine/season/data/fixtures.py",
  ("PARTIAL", ["engine/season/data/fixtures.py:789 (reopened: arrival_report='off', swept off/on, H-525)",
               "o7.md M-i (loop/matter.py:96-109, :965-967)", "x4.md row 11 (fires only on travel.ended; scarce fixture 1-2 per 6 seasons)"],
   "0", 6),
  ("DATA", "Switch on (free); it is destination knowledge for the travel motive. x4 verdict SWITCH-ON.", 1, True),
  premise=["H-525", "A4.S5"], ners=["R"],
  sources=["o7.md:M-i", "x4.md:main table row 11,SHIP-SET"], carrier=["B98.25"], deps=["ECONOMY-008"], saliency="EDIT")

R("Cohorts never learn of a stocked place: migrate offers need a destination the cohort has been told of, so the starving get none",
  "DEFECT", "settlements", "engine/season/queries/world_q.py",
  ("RAN", ["x4.md E-4 (scarce fixture, seeds 0-1, 6 seasons, need prototype on: migrate.refused 3-4 per arm, 'no destination the cohort has been told of'; never a relocation by the hungry)",
           "o7.md M1 (o7/p_hunger_dec.py seed 0: populace weight 2 starving: 0 migrate/move candidates; world_q.places_named :5082 excludes the actor's residence and ancestry)",
           "o7.md SUBSYSTEM I/O row 'destination knowledge': the stock report reaches governors and those present, never a cohort elsewhere"],
   "0-1", 6, True),
  ("REUSE", "Give a cohort a destination larder in its own ledger beside the home dearth: reuse arrival/stock reports or adjacent-territory stock claims at WITNESS (data/arm first). The need term alone cannot supply a destination.", 10, False),
  scale=("subsystem", "cross"), premise=["A4.S5", "H-168", "H-545"], ners=["R", "S"],
  sources=["o7.md:M1,SUBSYSTEM I/O", "x4.md:E-4,main table row 20", "p1_A4.md:S5"],
  verified_by=["KS-C:CONFIRMED (S5 migrate: B47.07 -> B44.04/05)", "K1:KILLED (cull of migrate+housing)"],
  carrier=["B44.04", "B44.05"], deps=["CHOOSER-034"], saliency="IMPROVE",
  notes="Inverted formation (fed outsiders offered migration INTO the famine) is CHOOSER-034; this row is the supply of destination knowledge. B44.05 STOPS IF supply ~0 (CHOOSER-060); at season 3-5 supply is not 0.")

R("B98 flips one value at a time on two-season rules, but the hunger dials interact: winter alone kills 9/12, famine without mend leaves 'alive at body 0'",
  "PLAN-DEFECT", "plan", "workplans/valoria_master_workplan_v12_part44_cont.md",
  ("RAN", ["x4.md E-3 (22 micro arms, 12 seeds x 12-16 seasons, NOCHOOSE, invariants 0): winter alone 9/12 dead; with per_head+mend 0/12; famine 250 without mend: body 0 alive 8+ seasons; regrow 1 without famine overshoots and kills; per_head masks famine_loss at weights <= 3",
           "workplans/valoria_master_workplan_v12_part44_cont.md:91-95 (reopened: 'one value moved at a time, seeds 0 to 2, two seasons'; each row passes alone)"],
   "0-11", 16, True),
  ("CLOSE", "Order or bundle the flips (per_head, famine_loss, body_mend together; winter and regrow only with them) and read the bundle, not each value alone.", 6, False),
  premise=["B98.30", "B98.31", "H-49", "H-211"], ners=["S", "R"],
  sources=["x4.md:E-3 INTERACTIONS,SHIP-SET,RECEIPT 5"], carrier=["B98.31", "B98.30", "B37p.05"],
  deps=["ECONOMY-006"], saliency="EDIT", notes="Micro worlds only; realm combined set and its determinism were not measured (runs killed).")

R("Ship set measured at micro scale: per_head + famine 250 + body_mend + spell + wear_draw + arrival_report: 0 of 12 towns dead, pressure kept",
  "HOLDS", "settlements", None,
  ("PARTIAL", ["x4.md SHIP-SET RESULT (micro combo per_head+famine 250+mend+regrow 1+spell+winter, W3 D6, 12 seeds x 16 seasons: 0/12 dead vs 1/12 shipped and 9/12 winter alone; 83 shortfalls; 0 invariant violations)",
               "x4.md E-4 (scarce fixture, hunger set + need prototype: 16 relief transfers over 2 seeds vs 0; 0 violations)"],
   "0-11", 16, True),
  ("NONE", "Checked sound at micro/scarce scale; every realm run (combined set, determinism, effect on never-attempted verbs) was killed at load 56-75. Winter values and regrow value stay Jordan's.", None, False),
  premise=["B98.30", "B98.31"], ners=["R", "S"],
  sources=["x4.md:SHIP-SET,RECEIPT 4"], saliency="n/a",
  notes="GRADE PARTIAL: realm not measured. Excludes season_endurance 2 and territory_yield_scale by hand (ECONOMY-028).")

R("KEEP verdicts: larder_walk through, weather draw, granary_seasons 4 value, season_endurance 0, territory_yield_scale () by hand",
  "HOLDS", "settlements", None,
  ("RAN", ["x4.md E-3 (season_endurance 2: 25 vs 27 shortfalls, raises the MEAN against H-549's ruled mean of one at endurance 0; territory_yield_scale ('t', .75): 8/12 dead vs 1/12)",
           "engine/season/data/fixtures.py:813,:562-574 (reopened: larder_walk='through', season_endurance=0, territory_yield_scale=())",
           "p1_A4.md:S9 RUN A (12 seeds x 24 seasons weight 3: shipped weather 1/12 dead, control season_factor_draw=() 0 dead)"],
   "0-11", 16, True),
  ("NONE", "Leave off: season_endurance (a per-place endurance is unbuilt; a global 2 moves the ruled mean) and territory_yield_scale by hand (set by a tension card only). Keep on: the weather draw and larder_walk. Granary value 4 is Jordan's content.", None, False),
  premise=["H-26", "H-549", "H-528"], ners=["N"],
  sources=["x4.md:main table rows 12,13,14,16,17", "p1_A4.md:S9"], saliency="RETAIN")

# ---------------------------------------------------------------- C. hunger -> decision (need term itself is CHOOSER-033)
R("Hunger switches alone relieve nobody: 0 of 11 transfers reach the hungry town; with a person-side need term 16 relief transfers made over 2 seeds",
  "DEFECT", "chooser", "engine/season/decision/choose.py",
  ("RAN", ["x4.md E-4 (harness/scarce.governed cohort weight 4, hunger set on, real chooser, seeds 0-1, 6 seasons, x4/need.py scratch term): no term 0 transfers made (10 attempted, all refused); weight 5: 6 and 10 made; body 577 vs 353 after 6 seasons; invariants 0",
           "x4.md E-4 sensitivity: need 2, 5, 10 identical (6/10 made); shipped per_cohort loss with need 5: 9/11 made but the cohort still dies one season later"],
   "0-1", 6, True),
  ("NEW", "Evidence for CHOOSER-033's term, not a second term: the term saturates (weight 2-10 same result), so WHETHER the transfer is formed matters, not its weight; ship it together with per_head + body_mend; a destination for migrate still needs ECONOMY-025.", 40, False),
  scale=("subsystem", "cross"), premise=["R-04.c6", "D1(o7)"], ners=["R", "N"],
  sources=["x4.md:E-4,main table row 26,RECEIPT 9", "o7.md:D1"], carrier=["B44.05", "B44.04"],
  deps=["CHOOSER-033", "CHOOSER-002", "ECONOMY-005"], saliency="IMPROVE",
  notes="Measurement beside CHOOSER-033; the need-term fix itself is not re-stated. x4's term was a scratch prototype monkeypatched into score_terms.")

R("A claim-sourced transfer carries the grain claim's kind first, so a salt shortfall is not relieved",
  "DEFECT", "settlements", "engine/season/decision/options.py",
  ("RAN", ["x4.md E-4 ('The salt shortfall is not relieved (transfers carry the grain claim's kind first)', scarce fixture, seeds 0-1, 6 seasons)",
           "o7.md D1 (options.py::_from_shortfall_claim :1368, :1542: kind and amount from the newest claim)"],
   "0-1", 6),
  ("CLOSE", "Form one claim-sourced transfer per held shortfall kind (or order by the deepest gap) in the existing _from_shortfall_claim reader.", 8, False),
  premise=["H-160 limit 4"], ners=["R"],
  sources=["x4.md:E-4"], carrier=["B12c.12"], saliency="IMPROVE",
  notes="B12c.12 step 2 reads kind/amount from the newest shortfall claim about the bound `to`.")

R("A cohort that dies within two seasons cannot be saved by any decision: the claim lands one MATTER behind the drain",
  "DEFECT", "settlements", "engine/season/loop/matter.py",
  ("RAN", ["o7.md S2 (o7/p_hunger_dec.py seed 0: weight-2 populace dead at t1, before its first shortfall-sourced candidate could resolve; a claim lands at WITNESS after the MATTER that drained it)",
           "x4.md E-4 ('relief arrives after the claim lands, one MATTER behind'; at per_cohort a weight-4 cohort dies one season after relief)"],
   "0", 6),
  ("DATA", "per_head widens time-to-death to 4-6 seasons at every weight, enough for a response to land (ECONOMY-005); no loop change proposed.", 1, True),
  premise=["S2(o7)", "E8(g4)"], ners=["S", "R"],
  sources=["o7.md:S2", "x4.md:E-4"], carrier=["B98.31"], deps=["ECONOMY-005"], saliency="EDIT")

R("world_q.hunger and Fixtures hunger_band_floors are read by harness only: the game never reads a settlement's hunger band",
  "DEAD", "settlements", "engine/season/queries/world_q.py",
  ("FULL", ["grep (reopened): non-test callers of hunger( are engine/season/harness/populated.py:109,137 only",
            "o7.md D2 (fixtures.py:528 'Read ONLY by world_q.hunger, a report the loop never reads')"],),
  ("NONE", "A reporting Query; no code change. The plan text that points at 'world_q.hunger's Event' is CHOOSER-054; a decision/ reader could not call world_q anyway (AX-2).", None, False),
  premise=["D2(o7)"], ners=["N"],
  sources=["o7.md:D2", "x4.md:main table row 26"], carrier=[], deps=["CHOOSER-054"], saliency="n/a")

R("person_q.stability (hunger -> unrest) has one caller, harness/storybar.py: famine reaches no unrest, revolt or legitimacy reader",
  "DEAD", "settlements", "engine/season/queries/person_q.py",
  ("FULL", ["grep (reopened): non-test callers of stability( are engine/season/harness/storybar.py:422 only",
            "o7.md D3 (person_q.py:1219-1250 counts deed claims of UNREST_KINDS and shortfall claims about a rung; H-234 'no unrest sign reaches a settlement')"],),
  ("REUSE", "Feed stability into the strife/revolt occasion (revolt query world_q.py ~3393) as its unrest input: an owner edit in the strife lane, no new reader (~10 lines). Or cut it from person_q (o2).", 10, False),
  scale=("subsystem", "cross"), premise=["D3(o7)", "H-234"], ners=["R"],
  sources=["o7.md:D3,TOP10 #8", "o2.md:O2-A6", "x4.md:main table row 26"], carrier=[], saliency="IMPROVE",
  notes="Strife lane's call; no strife flow names it (CURRENT.md row 20 per o7). Also GOVERN/SOCIAL.")

R("Under scarcity the realm attempts FEWER economic acts: budget.py subtracts a body-band penalty, nothing pulls scenes to the shortage",
  "DEFECT", "settlements", "engine/season/decision/budget.py",
  ("RAN", ["g4/r4_0_2_SHIPPED.txt vs r4_0_2_SCARCE.txt (reopened): season 0 acts 457 vs 360, transfer attempts 30 vs 15, exchange 18 vs 10; shortfall_obs 0 vs 49, hunger_bands 0 vs 37",
           "g4.md E8 (season 0: exchange -44%, transfer -50%, petition -62% vs -21% for all acts; season 1: person.died 3 in SCARCE, 0 shipped)",
           "g4/r8_tend.txt (reopened: 60 tend admissions, 38 a starving cohort's self-tend refused)"],
   "0", 2, True),
  ("NONE", "The penalty is correct as coded (decision/budget.py:54, body falls -> fewer scenes); the fix is a term that values relief (CHOOSER-033). The extra fall beyond the budget effect is unattributed (candidate: self-tend refusals, ECONOMY-049).", None, False),
  premise=["E8(g4)", "R-04.c6"], ners=["R"],
  sources=["g4.md:E8,RECEIPT 8", "o7.md:D4"], deps=["CHOOSER-033"], saliency="n/a",
  notes="SCARCE arm = every store x0.05 (also zeroes weapons stocks, a stated confound for fights; 0 fights either arm). One seed.")

# ---------------------------------------------------------------- D. trade, transfer, requisition, price
R("transfer formation offers a settlement its own store: 40 of 53 transfers and 22 of 33 exchanges target the same rung (H-136)",
  "ARBITRARY", "settlements", "engine/season/decision/options.py",
  ("RAN", ["g4/r1_0_2.txt (reopened): transfer#shape from=rung:settlement to=rung:settlement self=True 40 (of 53); exchange#shape settlement->own 21 + hearth->own hearth 1 (of 33)",
           "g4/r5_0_1.txt (reopened): with the decline, season 0 transfer attempts 30->12, transfer.refused 28->7, transfer.made 2->5, total acts 457 = 457, exchange 18->11 (0 made either way); hash moved (declared trajectory mover)",
           "engine/season/decision/options.py:1832-1842 (reopened: the like-for-like decline `return_kind == kind` returns None, the precedent for the 3-line edit)",
           "engine/season/hole_register.yaml:1725 (reopened: H-136, 628 of 900 corpus transfer calls from == to)"],
   "0", 2, True),
  ("CLOSE", "Three lines in decision/options.py::_operands beside the like-for-like decline: if out.get('from') is not None and out.get('from') == out.get('to'): return None (the person derives both operands, so it reads no World). B12c.11's `distinct: [from, to]` column does it by data later.", 3, True),
  premise=["H-136", "E9(g4)"], ners=["E", "R"],
  sources=["g4.md:E9,N-2,SALIENCY tags,REPAIRS 3,R5", "o7.md:E2,TOP10 #5"],
  carrier=["B12c.11", "B12c.12", "B12c.14"], saliency="EDIT",
  notes="One seed, one season for the fix measurement. The same self-transfer was retried 7x in 2 seasons. H-136 itself is cited by no workplan position (grep -w: 0); B12c.11/.12/.14 carry the substance (self-transfer attempts -> 0 at aperture 2 0).")

R("transfer `from` binds the actor's hearth, which holds nothing (H-160 limit 1): 73 of 75 realm transfer refusals read an empty store",
  "DEFECT", "settlements", "engine/season/decision/options.py",
  ("RAN", ["x_aperture_4_0.txt:158,322 (reopened: transfer att 84 ex 9 ref 75; last-read stores:grain=>0 60, stores:grain=0 13, stores:salt=>0 1, no-read 1)",
           "o7.md E2 (scarce.py:6-20: all 27 computed transfers named a `from` that is an empty hearth)"],
   "0", 4),
  ("CLOSE", "Bind `from` to a stocked rung the actor holds or governs, not his hearth (the seat's rung through a remit:issue seat); reuse the person-side derivation in options.py.", 8, False),
  premise=["H-160"], ners=["R", "E"],
  sources=["o7.md:E2", "g4.md:E9", "s1.md:B12c.12 (transfer 84/75)"], carrier=[], saliency="EDIT",
  notes="H-160 uncarried (grep -w H-160 workplans/: 0); B12c.12 reads kind/amount from claims and retargets `to`, not `from`. Cite reads 'stores:grain=>0' verbatim from the aperture file; o7 reads it as empty at the giver.")

R("transfer `to` binds a Proposition id or a non-rung referent: refused at the effect; a typed Rung conjunct is missing from the row",
  "DEFECT", "settlements", "engine/season/verb_table.yaml",
  ("RAN", ["o7.md E2 (o7/p_hunger_dec.py: 13 transfers resolved, `to` bound to prop:... 5, self set_granary->set_granary 6, reeve's own hearth 1, all refused)",
           "g4/r1_0_2.txt (reopened): transfer#shape from=rung:hearth to=prop ... 2; 1 declined at the effect (to a Proposition)",
           "g4.md E3 (formation offers transfer on every referent kind: S, self, a Site, a person, D)"],
   "0", 6),
  ("DATA", "Add a typed `existence of to, kind Rung` conjunct to the transfer row (found/build's precedent: the refusal read is deposited and clause 4 decays the referent).", 3, True),
  premise=["E9(g4)"], ners=["R", "E"],
  sources=["o7.md:E2", "g4.md:E3,E9"], carrier=["B12c.12"], saliency="EDIT",
  notes="B12c.12 retargets `to` via a Needy class for the claim-sourced transfer only; other referents still form.")

R("exchange never pairs two places: 0 of 33 realm attempts are between two settlements; 52 of 52 aperture exchanges refused",
  "DEFECT", "settlements", "engine/season/decision/options.py",
  ("RAN", ["x_aperture_4_0.txt:117 (reopened: exchange formed 86 att 52 ex 0 ref 52); :303 (last-read stores:salt=>0 32, stores:grain=0 11, stores:salt=0 7)",
           "g4/r1_0_2.txt (reopened): exchange#shape settlement->own 21, settlement->person-rung 6, hearth->person-rung 5, hearth->own hearth 1",
           "g4.md E1 (g4/r2_hand.py tiny_world: exchange EXECUTES between two stocked rungs, conserved each kind, hash moved)"],
   "0", 4, True),
  ("CLOSE", "`to` is the question's single referent, so no settlement is offered another settlement. B12c.14: class Market via markets_known (his own ledger), `distinct: [from, to]`, and stock_sourced operands. Do not cull: nothing else carries lateral two-sided trade.", 25, False),
  premise=["E1(g4)", "H-58", "R-05.a", "CR-49"], ners=["N", "R"],
  sources=["g4.md:E1,N-1,E9", "o7.md:E3", "s4.md:CORRECTION (exchange att 52 ex 0)", "t1.md:B12c.14", "v3.md:S4 correction"],
  carrier=["B12c.14", "B12c.15"], saliency="IMPROVE",
  notes="H-58 records the same limit at v10 (no attempt paired a stocked `from` with another rung). exchange IS attempted (52 at aperture); the failure is admission and formation, not the score.")

R("A computed exchange offers grain for salt at 1:1; a seam town holds neither kind it is asked to give, so the offer is refused at admission",
  "DEFECT", "settlements", "engine/season/decision/options.py",
  ("RAN", ["engine/season/decision/options.py:1565-1575 (reopened: return_kind = default_return_kind 'salt', return_amount = default_transfer_amount)",
           "g4.md R7 (all 12 dead cohorts lived where the only Sites are garrison+seam: ore/timber towns; realm ore 750->2235, timber 150->435 in 2 seasons; default_store_kind grain)",
           "x_aperture_4_0.txt:303 (reopened: stores:grain=0 at the giver 11)"],
   "0", 7),
  ("CLOSE", "Bind kind from the actor's held stores: claims about `from` and return_kind from claims about `to`, falling back to the fixtures (B12c.14 step 2 / B12c.15); the seam towns' trade good (ore, timber) is then offerable.", 10, False),
  premise=["H-58", "H-121"], ners=["R"],
  sources=["g4.md:R7,E2", "o7.md:E3"], carrier=["B12c.15", "B12c.14"], saliency="IMPROVE")

R("No price exists: exchange is 1:1 at every stock level (grain 1/8/1000 x salt 1/5/1000 all form (grain,1,salt,1)); price_of has no code",
  "GAP", "settlements", "engine/season/queries/world_q.py",
  ("GREP", ["g4.md E2 (g4/r2_hand.py tiny_world sweep: EVERY arm forms ('grain',1,'salt',1))",
            "grep (reopened): price_of, price_base in engine/ and modules/ .py/.yaml: 0 files",
            "workplans/valoria_master_workplan_v12_part28.md:428 (reopened: B12c.16 price_of ships price_base equal, price_horizon 0 = par barter)"],
   "0", 0, True),
  ("NEW", "B12c.16 builds price_of = price_base*(need+1)//(stock+1) (~40-60 lines) but ships at par (inert) and its flip B98.34 is BLOCKED on B12c.17 (offer Record, HELD). Order-gated: build after B12c.14 makes exchange fire (g4); t1 recommends HOLD-DEFER until B12c.17's trigger.", 50, False),
  premise=["E2(g4)", "R-04.c6", "H-58"], ners=["R", "S"],
  sources=["g4.md:E2,N-6", "o7.md:E3", "x4.md:main table row 18", "t1.md:B12c.16", "s1.md:B12c.16"],
  carrier=["B12c.16", "B12c.17", "B98.34"], deps=["ECONOMY-038"], saliency="RETAIN", nj=False,
  notes="Saliency sources differ (g4 RETAIN order-gated; t1 HOLD-DEFER; s1 UNANCHORED-in-effect). g4: B12c.16 instruction 3 needs no offer Record, the B98.34 block couples price to consent.")

R("requisition moves default_transfer_amount = 1 grain against granaries of thousands, and is formed 14 attempted 0",
  "DEFECT", "settlements", "engine/season/loop/effects_governance.py",
  ("RAN", ["x_aperture_4_0.txt:141 (reopened: requisition formed 14 offered 14 att 0)",
           "engine/season/data/fixtures.py:658 (reopened: default_transfer_amount=1, swept 0/1/3)",
           "g4.md E4 (g4/r2_hand.py: requisition EXECUTES with 3 negative controls: no seat unauthorized, outside purview unauthorized, S short refused; conserved 40->38, 0->2)",
           "o7.md E5 (amount = fixtures default 1; realm grain ~2500-2800)"],
   "0", 4, True),
  ("CLOSE", "Take the amount from the seat's believed need (the treasury's shortfall claims or stock report), at the one owner (effects_governance requisition operand), instead of the fixture 1. The claim-sourced transfer already carries the claim's amount (x4: 35), so the dial binds only non-claim moves.", 15, False),
  premise=["E4(g4)", "R-04.a", "H-94", "H-163"], ners=["S", "R"],
  sources=["o7.md:E5,E1", "g4.md:E4,N-3,N-8", "x4.md:main table rows 19,21"],
  carrier=["B12c.34", "B12c.13"], deps=["ECONOMY-001", "CHOOSER-033"], saliency="IMPROVE",
  notes="requisition formed-never-chosen is CHOOSER-001 (att 0); here the magnitude. B12c.34 reads the report; no position changes the amount.")

R("B12c.34's gate quotes requisition.taken with no threshold, so the only planned treasury refill can pass with 0 taken",
  "PLAN-DEFECT", "plan", "workplans/valoria_master_workplan_v12_part28_cont.md",
  ("FULL", ["workplans/valoria_master_workplan_v12_part28_cont.md:235-248 (reopened: GATE 'requisition.taken executed from a computed act ... count per seed quoted (a draw since B12c.13: no threshold asserted)'; fixes the information half: stock_report crossing->season)",
            "x_aperture_4_0.txt:141 (reopened: requisition att 0)"],),
  ("CLOSE", "Add a threshold, or state that B12c.34 ships the information half only and that the refill waits on the response side (CHOOSER-001) and an amount (ECONOMY-041).", 3, False),
  premise=["R-04.a", "A-116"], ners=["R"],
  sources=["s1.md:B12c.34 row", "s1.md:line 171 (B12c.34 gate 'quoted, no threshold')", "g4.md:REPAIRS 0"],
  carrier=["B12c.34"], deps=["ECONOMY-001"], saliency="EDIT")

R("Tax, tribute and the taxed's resistance have no owner: no verb row, no clock; requisition is the only upward move",
  "GAP", "settlements", "workplans/valoria_master_workplan_v12_part38.md",
  ("GREP", ["g4.md STEP 0 (grep of verb_table `- verb:` keys: no tax, tribute, craft, trade, buy, sell; grep engine/season+modules for tax|tribute|tithe|price: no code owner)",
            "workplans/valoria_master_workplan_v12_part38.md:99 (reopened: B33.30 the `tax` edict, HELD, trigger B12c.34 merged with its gate met)",
            "workplans/valoria_master_workplan_v12_part38.md:191 (reopened: B33.04 requisition.resisted, the place's people hold it as a deed of the collector's)"],),
  ("NEW", "Planned and held: B33.04 (requisition resistance, shape (b)) and B33.30 (tax edict). They matter only if requisition is chosen at all (CHOOSER-001).", None, False),
  premise=["E4(g4)", "CP-T08-07"], ners=["R", "N"],
  sources=["g4.md:E4,N-3,NERS limits", "o7.md:E1,E5", "s4.md:B33.30,B33.04", "t4.md:B33.04"],
  carrier=["B33.30", "B12c.34"], deps=["ECONOMY-001"], saliency="RETAIN",
  notes="N-3: requisition is the only refill a treasury has. s4/t4 rate the dependent B33 rows HOLD-DEFER/UNANCHORED because requisition att 0.")

R("transfer.refused and exchange.refused are flat keys: self-trade, empty purse and stockless partner read alike, so remembered refusal cannot tell them apart",
  "DEFECT", "settlements", "engine/season/verb_table.yaml",
  ("RAN", ["g4.md E9 (verb_table: 'one flat exchange.refused, as transfer's'; aperture needed last-read inference; same self-transfer retried 7 times in 2 seasons, 46 distinct store-move attempts, 16 repeated)",
           "x_aperture_4_0.txt:303,322 (reopened: refused cause only as 'last-read ...', not clause:)"],
   "0", 2),
  ("DATA", "Key the refusal by clause in verb_table.yaml (requisition's keyed row is the precedent); refusal_memory (CHOOSER-020) multiplies pursuit only, so a refused self-trade is retried at nearly the same score.", 6, False),
  premise=["E9(g4)", "H-456"], ners=["E", "R"],
  sources=["g4.md:E9,REPAIRS 5"], carrier=[], deps=["CHOOSER-020"], saliency="EDIT",
  notes="B12c.14's row text keys emits_on_refusal by derived clause for exchange only; transfer has no carrier.")

R("Upkeep payment by transfer through a seat (renewing oblige terms) never fires: term.renewed 0 in 4 seasons while oblige executes 374",
  "UNREACHED", "settlements", "engine/season/loop/effects_economy.py",
  ("RAN", ["g4.md E5 (aperture 4 0: term.renewed in DECLARED KINDS NEVER EMITTED; pytest test_works_founding + test_term_upkeep + test_demand_delivery 114 passed in 13.74 s)",
           "grep (reopened): upkeep_lead in engine/ and modules/: 0 files",
           "o7.md E4 (effects_economy.py:312-378; B98.36 needs upkeep_lead)"],
   "0", 4, True),
  ("NONE", "Planned: B12c.18 (upkeep question, ships upkeep_lead none = EQUAL) and B98.36 (flip, reads term.renewed > 0). 'no computed oblige exists to renew' is the plan's own stated risk.", None, False),
  premise=["R-04", "H-174", "F.18"], ners=["R"],
  sources=["g4.md:E5", "o7.md:E4", "s1.md:B12c.18", "t1.md:B12c.18"], carrier=["B12c.18", "B98.36"], saliency="RETAIN",
  notes="Effect and tests hold at EXECUTES (ECONOMY-063).")

R("found and build never form from a computed act: found 20 formed attempted 0, build 20 formed attempted 2, both refused clause:exists",
  "UNREACHED", "settlements", "engine/season/loop/effects_founding.py",
  ("RAN", ["x_aperture_4_0.txt:95,122,297 (reopened: build att 2 ref 2 clause:exists 2; found att 0)",
           "g4.md E6 (build INERT at FIRES: formed on held Records that are not works)"],
   "0", 4),
  ("NONE", "Carried by B12c.19 (found/build form only on their own works) and B12c.20; until a person can declare a works no settlement grows, so housing capacity and regrowth never get room.", None, False),
  premise=["H-165", "H-166", "R-04.c6"], ners=["R"],
  sources=["o7.md:E6", "g4.md:E6", "s1.md:B12c.19"], carrier=["B12c.19"], saliency="RETAIN")

R("Nobody keeps up the fabric: restore, work, sabotage formed 1, attempted 0 in 4 seasons; a worn harbour falls 300 to 220 in 8 seasons",
  "UNREACHED", "settlements", "engine/season/decision/choose.py",
  ("RAN", ["x_aperture_4_0.txt:143,146,160 (reopened: restore, sabotage, work each formed 1 offered 1 att 0)",
           "p1_A4.md:S3 (SC 8 seasons, harbour 300 vs 1000: steward and populace attempt 0 work/restore; harbour 300->220 monotone; realm 3 seasons 0 restore/work events)",
           "o7.md M2 (no score term reads a Site's condition or the actor's dependence on it)"],
   "0", 8, True),
  ("NEW", "Same need term, a second reading ('my fabric is failing', a held condition.band_crossed at the actor's own rung); else B12c's labour model. Not a separate term.", 10, False),
  premise=["A4.S3", "R-05.b", "H-165", "H-171"], ners=["R"],
  sources=["o7.md:M2,TOP10", "p1_A4.md:S3", "x4.md:main table row 6", "s6.md:gap 3", "ks_c.md:A4 S3"],
  verified_by=["KS-C:SHARPENED (B12c REQUIREMENT treats any of restore, work, sabotage, requisition, found, build not built out as a failed gate)"],
  carrier=["B12c.07 (workplans/valoria_master_workplan_v12_part28.md:65)"], deps=["CHOOSER-053", "CHOOSER-033"], saliency="IMPROVE",
  notes="Part 1 H-165/H-171 'restore executes 0->9 in the realm' was UNVERIFIED-STALE (0 seen in 3 seasons). B12c.07 offers restore at a known-worn fabric (part28.md:65).")

R("`work` raises a works' fabric toward its ceiling and yields no goods: the yield has no labour term",
  "DEFECT", "settlements", "modules/settlements/produce.py",
  ("GREP", ["g4.md C2/E6 (produce signature takes sites, condition, factor, no persons; effects_economy.py:24-105 _eff_work advances only a works)",
            "grep (reopened): labour_mode in engine/ and modules/: 0 files"],),
  ("NONE", "A WORD gap (a verb named for labour that does not make goods): carried by B12c.02 (labour makes the yield, labour_mode off) and B98.33 (flip). B98.33 DEPENDS ON B12c.02/.03 (reopened).", None, False),
  premise=["E6(g4)", "R-04.c6"], ners=["R", "E"],
  sources=["g4.md:E6", "o7.md:S3", "x4.md:main table row 27"], carrier=["B12c.02", "B98.33"], saliency="RETAIN")

R("tend is refused at the gate: a hungry cohort self-tends and the `fed` clause refuses it; a starving cohort has no human remedy",
  "DEFECT", "settlements", "engine/season/queries/world_q.py",
  ("PARTIAL", ["g4/r8_tend.txt (reopened): 60 tend admissions: 38 REFUSE self/patient-cohort/hurt, 12 ADMIT self, 6 REFUSE elsewhere/whole individual, 4 ADMIT; clause key not printed",
               "x_aperture_4_0.txt:154,320 (reopened: tend att 310 ex 1 ref 303; clause:with 300, clause:write 3)",
               "o7.md N1 (a starving cohort can never be tended: `fed` conjunct)"],
   "0", 1),
  ("CLOSE", "world_q.wounded_with stamps `p` himself when his own body is below his ceiling regardless of cause: exclude a hunger fall (read the person's own ration) in one clause; B12c.06 moves wounded_with into a classed tuple (Wounded). The 'fed' clause itself is ruled (B12b.42).", 3, False),
  premise=["E6(g4)", "H-304"], ners=["R", "E"],
  sources=["g4.md:E6,R8,N-7", "o7.md:N1"], carrier=["B12c.06"], saliency="EDIT",
  notes="PARTIAL: the refusing clause (fed) for the 38 is inferred by elimination, not read. Whether the cohort knows its ration person-side was not checked. Candidate cause of the scarcity dip in ECONOMY-034.")

R("Labour_mode, store_spoil, upkeep_lead and effect_rate_gain are named by B98.33/.36 but have no code at HEAD",
  "DEAD", "settlements", "workplans/valoria_master_workplan_v12_part44_cont.md",
  ("GREP", ["grep (reopened): labour_mode, store_spoil, upkeep_lead, effect_rate_gain, price_of in engine/ and modules/ .py/.yaml: 0 files each",
            "workplans/valoria_master_workplan_v12_part44_cont.md:113-122 (reopened: B98.33 DEPENDS ON V12 Batch B12c, B12c.02, B12c.03)"],),
  ("NONE", "Ordering, not a defect: B98 depends on B12c, which builds them; x4's 'cannot land' is true of HEAD only. B98.35 (craft) likewise rests on the unbuilt B12c.25.", None, False),
  premise=["B98.33", "B98.36"], ners=["R"],
  sources=["x4.md:main table rows 18,25,27", "s1.md:B12c.02/.03", "g4.md:E10"], carrier=["B12c.02", "B98.33", "B98.36"],
  status="NARROWED", saliency="n/a")

R("The prologue (a world with history before tick 0) is absent: B39.10 unbuilt and B98.81 keeps it off, its target twenty seasons",
  "GAP", "worldclock", "workplans/valoria_master_workplan_v12_part44_cont2.md",
  ("GREP", ["grep (x4 row 23): prologue code absent",
            "workplans/valoria_master_workplan_v12_part44_cont2.md:221 (reopened: B98.81 'the prologue stays off: its target is twenty seasons', B39.10)",
            "workplans/valoria_master_workplan_v12_part42.md:134 (reopened: B39.10 a past by simulation, BUILD)"],),
  ("NONE", "Carried: B39.10 builds, B98.81 holds it off.", None, False),
  premise=["B39.10", "A-51"], ners=["R"],
  sources=["x4.md:main table row 23"], carrier=["B98.81"], status="NARROWED", saliency="n/a",
  notes="x4's 'DEAD' reads HEAD only; the plan carries it. EMERGENCE overlap.")

R("The Feldmark famine card (yield_scale x0.75 for the world's life) has no end and moves 0 of 511 acts in one season",
  "DEFECT", "worldclock", "engine/season/tensions.yaml",
  ("RAN", ["g3.md E6 (g3/famine.py 15 1, seed 15, 1 season: acts 511 vs 511, 0 differing keys; events 9970 vs 9970; content_hash differs; 0 of 291 sites differ)",
           "g3.md:188 (the famine moves only terr_T5's factor 0.40 -> 0.30; T1/T4 0.8 both arms)",
           "p1_A1.md tensions deck TDIFF: 1 of 972 and 0 of 995 acts differ (2 seasons, seeds 0, 1)"],
   "15", 1, True),
  ("DATA", "Give the famine its own end in data (read by the one season-factor owner, world_q.season_factor_of) or move it to the weather spell (season_spell_draw, which varies by year); g3 withdrew a duration field as a new datum on a card schema that refuses dates.", 6, False),
  premise=["P1(g3)", "A1.P3"], ners=["R"],
  sources=["g3.md:A' feldmark,E6,R-COMPLETE", "x4.md:main table row 24", "p1_A1.md:P3"], carrier=["B98.28"], saliency="IMPROVE",
  notes="Feldmark appears only at seeds 15,18,29,30,32,37,38 (x4); 1-season read, 4-season run killed by its own timeout (g3). Mostly EMERGENCE.")

R("A realm settlement's whole population is two heads (cohort weights 2 x39 + 4 = 82 for 38 settlements): a famine kills '2'; capacity never binds",
  "DEFECT", "settlements", "engine/season/cohorts.yaml",
  ("RAN", ["o7/realm_margin.txt (reopened): 38 settlements, 40 cohorts, 23 with a structural deficit; o7 F2 weights 2 x39 + 4, 211 dwellings counted (floor of 1 each)",
           "x4.md E-5 (a realm cohort is two heads, so +1 per quiet fed season is +50%)"],
   "0", 0),
  ("DATA", "Cohort weights are Jordan's content (ED-WR-0011 'N is a fixture'); only meaningful after the per_head flip, else a bigger N dies faster.", 0, False),
  scale=("subsystem", "cross"), premise=["F2(o7)", "ED-WR-0011"], ners=["S", "R"],
  sources=["o7.md:F2", "x4.md:E-5"], carrier=[], deps=["ECONOMY-005"], nj=True, saliency="n/a",
  notes="The settlement scale is drawn at person scale; R: migration room never binds.")

R("A kind held by no rung on the ladder is reported only when a body falls: three silent seasons of no salt",
  "DEFECT", "settlements", "engine/season/loop/matter.py",
  ("RAN", ["g4.md E7 (g4/r3_chain.py, hand-built 4-rung ladder, 1 season: (C) all empty: no event in season 1, dearth reported at season 2 on body.changed 1000->850; (A') salt held nowhere, grain plentiful: 3 seasons of no salt report, body 1000->950 at season 4; (E) control all plentiful: body 1000 x4)",
           "engine/season/loop/matter.py:700-711 (reopened: 'WHAT THIS DOES NOT REPORT ... A LARDER THAT WAS NEVER STOCKED ... registered (H-160)')"],
   "0", 4, True),
  ("NONE", "Documented known limit (matter.py:705-711, B12b.40/D-69: once reported the next short season is silent, like a band crossed once). g4 recommends RETAIN; recorded so it is not re-raised as new.", None, False),
  premise=["E7(g4)", "H-160"], ners=["R"],
  sources=["g4.md:E7,N-5", "p1_A4.md:S1 (silent middle season, deliberate)"], carrier=[], saliency="RETAIN",
  notes="x4 realm: 23 of 38 settlements hold no salt at build, 13 no grain (g4).")

R("module_contracts.yaml `settlement_layer` row: stale design pointer or false 'zero code'? Sources disagree",
  "CONFLICT", "settlements", "references/module_contracts.yaml",
  ("FULL", ["references/module_contracts.yaml:598-611 (reopened: module settlement_layer, sim_module none, doc .designs/systems/settlements/reference/settlement_layer_v30.md, state Prosperity/Defense/Order, Legitimacy/Popular Support)"],),
  ("CLOSE", "Either rename/re-point the row to the live modules/settlements (9 composition rows settlements.*) or leave it as the design pointer for the old objects (Prosperity/Defense/Order tracks), which is true of zero code.", 5, False),
  premise=["C3-12"], ners=["S"],
  sources=["p1_A4.md:N-notes,cut table,SLICE SUMMARY 7", "p2_C3.md:C3-12", "k1.md:KEPT small", "k2.md:NARROWED C3-12", "o7.md:K2"],
  verified_by=["K1:KEPT small", "K2:NARROWED (C3-12: the row correctly says design/zero code, no fix)"],
  carrier=[], saliency="EDIT", layer="0/2 boundary; references/ registry read at boot for composition_roles (not for this row)",
  conflicts=[{"source": "p2_C3.md:C3-12", "claim": "FALSE: a live, tested module (modules/settlements, 9 composition rows) has no row; the row for its design name says zero code; re-point or rename to the live module", "evidence": "p2_C3.md:15 (reopened)"},
             {"source": "k2.md:NARROWED + o7.md:K2", "claim": "the row correctly says design/zero code for the old objects (Prosperity/Defense/Order, Accord, Mandate); no fix; K2 is later and checked the row's own `build: design`", "evidence": "k2.md:3, o7.md K2 row"},
             {"source": "p1_A4.md + k1.md", "claim": "same noun, two objects: a WORD hazard, EDIT (retire/rename the stale row at its owner); K1 KEPT small", "evidence": "p1_A4.md:29,123; k1.md:12"}],
  notes="Two objects under one noun. Also HYGIENE.")

R("A4 S4 'the season wrapper passes field_walls_dr=None so graded fortification collapses to a switch' is stale: field_walls_dr ships 3 and grades by condition",
  "STALE", "settlements", "modules/settlements/fortification.py",
  ("FULL", ["engine/season/data/fixtures.py:938 (reopened: field_walls_dr=3, 'A.9's Walls DR scaled by the garrison's condition ... H-308 graded as shipped')",
            "p1_A4.md:S4 (reopened: 'season wrapper passes field_walls_dr=None'; cover full WALLS at 0.001 garrison)",
            "x4.md:main table row 22 (A4's 'None' reading is stale; seam/wrappers/mass_battle.py:328 graded int(3 x fort), cover 3/2/1/0 in code)"],
   "0", 0),
  ("NONE", "Keep field_walls_dr ON (already graded). Whether a leftover terrain.py:190 `if fort_level > 0: return WALLS` row survives when DR floors to 0 belongs to the mass-battle lane (o7 S7, not re-run).", None, False),
  premise=["A4.S4", "H-308", "H-150"], ners=["R"],
  sources=["x4.md:main table row 22", "o7.md:S7 (K1: field_walls_dr 3 ships)", "p1_A4.md:S4"],
  verified_by=["K1:CONFIRMED (field_walls_dr 3 ships)"], status="SUPERSEDED", carrier=[], saliency="n/a",
  notes="Fortification module itself HOLDS (ECONOMY-063). Fields fought: 0 in aperture 4 0, so the graded value is UNREACHED at FIRES.")

R("Famine is deliberately no Turmoil-clock feeder: a famine death (MATTER) never counts, because an Event no act caused is not counted",
  "HOLDS", "worldclock", None,
  ("FULL", ["g8.md PS2 (rosters.yaml clocks note: 'An Event no act caused is NOT COUNTED'; feeders are rung.seized, field.won, field.lost, rung.razed, person.died, ...; no hunger/famine kind)",
            "g8.md:156 Turmoil clock row: 0 feeder hits in 2 seasons at seeds 0 and 1"],),
  ("NONE", "Ruled discipline; recorded so it is not re-raised. The orphaned unrest reader is ECONOMY-033.", None, False),
  premise=["PS2(g8)"], ners=["N"], sources=["g8.md:PS2,row 6"], saliency="n/a",
  notes="g8 grades it NARROWED with a [GENRE] note: a 9-cohort famine raises no strain.")

# ---------------------------------------------------------------- E. HOLDS (checked and sound)
R("The season clock holds: one writer, 9 seasons spring..spring, same seed same hash, different seed differs",
  "HOLDS", "worldclock", None,
  ("RAN", ["p1_A4.md:S8 (MW 9 seasons: ticks 0..8, content_hash 6636f2fab137 equal on same seed; different seed differs; only driver.py:406 increments tick)",
           "o7.md C1 (loop/driver.py:406; world_q.season_of_year :1585)"],
   "0", 9, True),
  ("NONE", "Retain. The calendar of the year is nearly decorative at shipped values (ECONOMY-015); `loop/calendar.py::calendar` fires court Dates and docket slots, not seasons (a WORD note).", None, False),
  premise=["A4.S8", "C1(o7)"], ners=["N", "S"], sources=["p1_A4.md:S8", "o7.md:C1"], saliency="RETAIN")

R("Larder draw and subsistence hold at micro scale: draw-before-yield conservation, first dearth reported once, fall then death with causes",
  "HOLDS", "settlements", None,
  ("RAN", ["p1_A4.md:S1 (MW seed 0 stock 30/15 want 20/10: t1 short, t3 body 400, t4 death; plentiful stock 3000/1500 falls exactly 20/10 a season over 7 seasons; body_step 0 -> body 1000 all 7 seasons)",
           "o7.md S1,F5 (larder_draw/drawn_under WORKS; hunger severity draw a legitimate draw: p_hunger_edge seeds 0-4 spread)",
           "o7.md S3 (produce conservation: debit 20 + credit 40 x factor; control draw off climbs +20)"],
   "0-4", 7, True),
  ("NONE", "Retain larder.py/subsist.py/produce.py: the one settlement chain that FIRES with no player (A4 cut table: N holds from every direction). Oddities noted: a cohort is one body so it dies at once and nothing says the rung is empty; two seasons of zero food are silent (D-69, deliberate).", None, False),
  premise=["A4.S1", "S1(o7)", "S3(o7)"], ners=["N", "S"],
  sources=["p1_A4.md:S1,S2,S9,cut table", "o7.md:S1,S3,F5", "p1_A5.md:famine row"], saliency="RETAIN")

R("The weather draw holds as the only shipped source of settlement scarcity: control season_factor_draw=() gives 0 dead, 0 reports",
  "HOLDS", "worldclock", None,
  ("RAN", ["p1_A4.md:S9 RUN A (12 seeds x 24 seasons, harbour thin margin: weight 3 shipped 1 of 12 dead + 5 shortfall reports; control 0/0; weight 2: 0 deaths, 2 reports)",
           "o7.md C3 (band factors 1.25/1.0/.8/.4, mean ~1, H-549)"],
   "0-11", 24, True),
  ("NONE", "Retain; mean ruled (H-549). The weather is season-blind (all four seasons share the band mix) until season_terms are filled (ECONOMY-015).", None, False),
  premise=["A4.S9", "C3(o7)", "H-549"], ners=["N"], sources=["p1_A4.md:S9,S2", "o7.md:C3,F4"], saliency="RETAIN")

R("Every store move conserves and every refusal names a real unmet condition: transfer, exchange, requisition with no-act and negative controls",
  "HOLDS", "settlements", None,
  ("RAN", ["g4/r2_hand.py (g4.md E1,E3,E4): tiny_world transfer Hh->S 3 grain conserved; self and Site refuse visibly with nothing moved; requisition no seat/outside purview unauthorized, S short refused; exchange conserved each kind",
           "g4.md E9 (R1: every refusal classified: self, empty from, stockless far side, non-rung to; none arbitrary at the gate); grep: every move routes _shift (4 callers)"],
   "0", 1, True),
  ("NONE", "Gate and effects sound; the defect is at formation (ECONOMY-035..039).", None, False),
  premise=["E3(g4)", "E4(g4)", "E9(g4)"], ners=["S"], sources=["g4.md:E1,E3,E4,E9,NERS may be claimed", "o7.md:E2,E3"], saliency="RETAIN")

R("The larder walk relieves a short town from the treasury above and a shortfall becomes a claim at the rung and its governors",
  "HOLDS", "settlements", None,
  ("RAN", ["g4/r3_chain.py (g4.md E7): territory 15->0 AND realm 100->95 under `through`; control `first`: realm untouched, territory reports shortfall:grain 5 held by the lord standing there",
           "o7.md M-a (o7/p_hunger_dec.py seed 0: steward, populace, reeve hold set_hungry shortfall claims; control p_far_reeve holds none)",
           "x_aperture_4_0.txt:214 (reopened: larder_draws_from_another_rung 6)"],
   "0", 4, True),
  ("NONE", "Retain larder_walk through and the shortfall Observation. Borderline against 'every arrow is a person's act' (g4): relief is automatic, licensed narrowly as eating (H-528); it is also a one-shot buffer (ECONOMY-001).", None, False),
  premise=["E7(g4)", "M-a(o7)", "H-528"], ners=["N", "S"], sources=["g4.md:E7,N-4,N-5,self-audit", "o7.md:M-a,F5"], saliency="RETAIN")

R("Works, upkeep and fabric hold at EXECUTES; fortification and housing modules are monotone and bounded",
  "HOLDS", "settlements", None,
  ("RAN", ["g4.md E5 (pytest engine/season/tests/test_works_founding.py test_term_upkeep.py test_demand_delivery.py: 114 passed in 13.74 s)",
           "p1_A4.md:S3 (test_works_founding -k restore/found/build: 37 passed incl. presence refusal; harbour 500->1000 by one restore); S4 (fortification module sweep [] 0, [500] .5, [500,500] .75, [1000] 1: monotone bounded)"],
   "0", 1, True),
  ("NONE", "Effects sound; not observed at FORMS/FIRES (ECONOMY-045..047). Fortification module retained (29 lines, ruled ED-IN-0279).", None, False),
  premise=["E5(g4)", "A4.S3", "A4.S4"], ners=["N"], sources=["g4.md:E5", "p1_A4.md:S3,S4", "o7.md:S6,S7"], saliency="RETAIN")

R("modules/settlements conform to Layer 1: typed record in, typed outcome out, no token, no World read; census generates no population by design",
  "HOLDS", "settlements", None,
  ("FULL", ["o7.md Layer-conformance notes (larder.py:151-153, subsist.py:365-370, produce.py:268-273; require_entries refuses a missing row at driver construction)",
            "o7.md K1 census (loop/census.py:1-12 'NO CLOCK GENERATES ANYTHING'; individuates only on a dispatch's person.demanded refusal)"],),
  ("NONE", "No STRUCTURAL or MECHANICAL defect in the slice. One CONVENTION: Person.weight is written at MATTER (famine_loss, regrow, matter.py:784-786) where 04 §A.2 lists weight under loop/census; named at the site, picked, no amendment.", None, False),
  premise=["04 §A.2", "holonic §43"], ners=["S"], sources=["o7.md:Layer notes,K1"], saliency="RETAIN")

R("A stand-in lateral flow prevents every death: ~270 units a season settlement to settlement gives 0 deaths over 7 seasons (base: 12 of 40 die)",
  "HOLDS", "settlements", None,
  ("RAN", ["g4/r7_0_7_PROXY.txt (reopened): PROXY s6 died=0 cohorts=40 short_bodies=0 bands=0 proxy_moved grain 1883 salt 1547; settlements still hold 3047 grain / 645 salt",
           "g4/r6_0_8.txt (reopened): BASE died 9 at s5, 3 at s6, cohorts 28; all 12 dead lived in garrison+seam towns (g4.md R7)"],
   "0", 7, True),
  ("NONE", "A labelled proxy, not a proposal: it shows the missing sideways flow is SUFFICIENT for the famine (one seed). No-actor run, MATTER only; season-1 stores equal the chooser run's (440/420 duchy), so the proxy is valid for stores.", None, False),
  premise=["E7b(g4)", "N-1(g4)"], ners=["N", "R"], sources=["g4.md:R7,E7b,NERS N-1"], saliency="RETAIN",
  notes="Control for ECONOMY-001: BASE reproduces R6 season for season (determinism holds). One seed.")

OVER={1: 'The realm economy is a countdown: treasuries seeded once, never refilled, empty at season 3, 9 cohorts dead at season 5', 6: "B98.31's rule (summed hunger loss differs at some seed, 2 seasons) cannot fire: no cohort is short before season 3", 7: 'B98.29 gate (4) (a territory short two consecutive seasons) cannot fire inside two seasons on the shipped realm', 8: 'B98.25 (arrival_report on) needs an arrival Observation in two seasons; the realm completes no journey: ships nothing', 10: 'famine_loss ships 0: a starving cohort dies whole at one stroke; at 250 it thins to what its harbour feeds', 11: 'body_mend ships False: hunger is a one-way ratchet; 6 of 12 micro towns sit at body 100 for 15 seasons, larder full', 13: 'regrow at 1 or 2 is runaway at realm scale (+38% population in one season) and overshoots the harbour at micro scale', 16: "season_terms 'illness' is a required key read by nobody: no season_term( caller passes it", 18: 'Natural death is off: age_step and illness_rate ship 0, named people are immortal, no no-act vacancy source', 21: "Dwelling and garrison wear ship 0: houses and walls last forever; nothing reads a dwelling's condition", 22: 'Housing capacity counts dwellings, not their condition (H-307): condition 0 and 1000 both give capacity 3', 25: 'Cohorts never learn of a stocked place: migrate needs a destination the cohort was told of, so the starving get none', 26: 'B98 flips one value at a time on two-season rules, but the hunger dials interact (winter alone kills 9/12)', 27: 'Ship set measured at micro scale (per_head, famine 250, mend, spell, wear_draw, arrival_report): 0 of 12 dead', 28: 'KEEP verdicts: larder_walk through, weather draw, granary_seasons 4, season_endurance 0, territory_yield_scale ()', 29: 'Hunger switches alone relieve nobody (0 of 11 transfers reach the hungry town); with a need term 16 are made', 30: 'A claim-sourced transfer carries the grain claim kind first, so a salt shortfall is not relieved', 33: 'person_q.stability (hunger to unrest) has one caller, harness/storybar.py: famine reaches no unrest or revolt reader', 34: 'Under scarcity the realm attempts FEWER economic acts: a body-band penalty cuts scenes, nothing pulls them to need', 35: 'transfer formation offers a settlement its own store: 40 of 53 realm transfers and 22 of 33 exchanges (H-136)', 36: "transfer `from` binds the actor's hearth, which holds nothing (H-160): most realm transfer refusals are an empty store", 37: 'transfer `to` binds a Proposition id or non-rung referent and is refused at the effect: the row has no Rung conjunct', 39: 'A computed exchange offers grain for salt 1:1; a seam town holds neither as asked, so it is refused at admission', 40: 'No price exists: exchange is 1:1 at every stock level (grain 1/8/1000 x salt 1/5/1000); price_of has no code', 44: 'transfer.refused and exchange.refused are flat keys: self-trade, empty purse and stockless partner read alike', 45: 'Upkeep payment by transfer (renewing oblige terms) never fires: term.renewed 0 in 4 seasons while oblige executes 374', 46: 'found and build never form from a computed act: found 20 formed attempted 0, build 20 formed attempted 2 refused', 47: 'Nobody keeps up the fabric: restore, work, sabotage formed 1, attempted 0; a worn harbour falls 300 to 220 in 8 seasons', 49: "tend is refused at the gate: a hungry cohort's self-tend meets the `fed` clause, a starving cohort has no human remedy", 51: 'The prologue (history before tick 0) is absent: B39.10 unbuilt, B98.81 keeps it off (target twenty seasons)', 53: "A realm settlement's whole population is two heads (weights 2 x39 + 4 = 82 for 38 settlements): a famine kills '2'", 56: "A4 S4 'field_walls_dr=None collapses fortification to a switch' is stale: field_walls_dr ships 3 and grades by condition", 57: 'Famine is deliberately no Turmoil-clock feeder: an Event no act caused is not counted (ruled discipline)', 59: 'Larder draw and subsistence hold at micro scale: draw-before-yield conservation, dearth reported once, fall then death', 60: 'The weather draw holds as the only shipped source of settlement scarcity: control draw=() gives 0 dead, 0 reports', 61: 'Every store move conserves and every refusal names a real unmet condition (transfer, exchange, requisition)', 62: 'The larder walk relieves a short town from the treasury above; a shortfall becomes a claim at the rung and its governors', 64: 'modules/settlements conform to Layer 1 (typed in, typed out, no token, no World read); census generates no population', 65: 'A stand-in lateral flow prevents every death: ~270 units a season gives 0 deaths over 7 seasons (base: 12 of 40 die)'}
for i,t in OVER.items():
    rows[i-1]['title']=t
# ---------------------------------------------------------------- write
with open(OUT, "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows))
