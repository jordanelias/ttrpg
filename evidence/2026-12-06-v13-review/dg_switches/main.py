import re,json,sys; sys.path.insert(0,"/tmp/claude-0/s/820534643000/scratchpad/dg_switches")
ns={}
base="/tmp/claude-0/s/820534643000/scratchpad/dg_switches/"
code="".join(open(base+f).read()+"\n" for f in ["gen1.py","gen2.py","gen3.py","gen4.py","gen5.py","gen6.py"])
exec(compile(code,"gen","exec"),ns)
print(ns["PROBS"]);ROWS=ns["ROWS"]; TAGS=ns["TAGS"]; S=ns["S"]; FX=ns["FX"]
def rid(t): return f"SWITCHES-{TAGS[t]:03d}"
# coverage row
MAP={
"telling_privacy":"told_inputs_absent","rank_step":"rank_step","cross_chain_step":"cross_faction_steps","faction_power_step":"cross_faction_steps","connection_chance":"connection_chance","self_told_floor":"told_inputs_absent","notice_arm":"notice_arm","fault_step":"hearing_settings","ci_mu_shift_on":"ci_switches",
"scar_season_cap":"scar_group","scar_lean_floor":"scar_group","scar_vindication":"scar_group","crisis_obstacle":"crisis_arm","body_mend":"body_mend","combat_wounded_above":"wounded_above","scar_excludes_actor":"small_keeps","scar_weight_shift":"scar_weight_shift",
"field_morale_loyalty_gain":"morale_loyalty_gain",
"season_spell_draw":"season_spell_draw","season_endurance":"endurance_yieldscale","territory_yield_scale":"endurance_yieldscale","famine_loss":"famine_loss","regrow_seasons":"regrow_seasons","wear_draw":"wear_draw","wear_draw_pool":"wear_draw","wear_draw_ob_step":"wear_draw","ending_draw":"ending_draw","ending_draw_pool_step":"ending_draw","ending_draw_ob":"ending_draw",
"ci_theocratic_occasion_on":"ci_switches","ci_church_decline_on":"ci_switches","turmoil_vassal_war_on":"turmoil_switches","age_at_build":"age_at_build","field_provisioning":"field_provisioning",
"confliction_weight":"confliction_weight","refusal_axis":"scruple","scruple_temperature":"scruple","displayed_anger_extracts_concessions":None,"rival_gain":"rival_gain","intent_disclosure":"intent_disclosure","record_concluders":"told_inputs_absent","competence_gain":"competence_gain","confer_fit_weight":"confer_fit_weight","sworn_bond":"sworn_bond","stance_clamp":"stance_clamp","temper_gain":"temper_gain","aim_gain":"aim_gain","risk_gain":"risk_gain","nerve_gain":"nerve_gain","npc_decider_roles":"npc_decider_proceeding","route_pricing":"route_pricing","road_hazard":"road_hazard","ci_pursuit_gain_on":"ci_switches","turmoil_violence_relief_on":"turmoil_switches","nation_functions_on":"turmoil_switches","age_step":"age_step","illness_rate":"illness_rate","lattice_coupling":"lattice_coupling","arrival_report":"arrival_report"}
# verify against io_sites Part B
txt=open("/tmp/claude-0/s/820534643000/scratchpad/io_sites.md").read()
sec=txt.split("### B.ships-0/off  (59 sites)")[1].split("### B.test-only-caller")[0]
keys=re.findall(r"Fixtures\.(\w+) \|",sec)
assert len(keys)==59 and set(keys)==set(MAP),(len(keys),set(keys)^set(MAP))
parts={"G2":[],"G4":[],"G5":[],"G6":[],"G7":[],"G9":[]}
grp=None; bygrp={}
for line in sec.splitlines():
    m=re.match(r"\*\*(G\d) ",line)
    if m: grp=m.group(1); bygrp[grp]=[]
    m=re.search(r"Fixtures\.(\w+) \|",line)
    if m and grp: bygrp[grp].append(m.group(1))
cites=[]
for g,ks in bygrp.items():
    cites.append(f"io_sites.md:B.ships-0/off {g} ({len(ks)}): "+"; ".join(f"{k}->"+(rid(MAP[k]) if MAP[k] else "HYGIENE-041") for k in ks))
cites.append("o8.md:R1 and F-01..F-07: 45 of 59 grouped (20 decision dials, 7 realm switches, 11 occasion dials, 1 withheld list, 1 NPC-decider list, 1 draw-tie, 5 travel/notice)")
S("part_b_coverage","io_sites Part B ships-0/off (59 K8f keys): every key maps to a verdict row; 4 keys were characterised by no run",
  "HOLDS","seams",["IO-B.ships-0/off","O8-F-01..F-07"],["N"],"RAN",cites,"0",1,True,["io_sites.md:B.ships-0/off (59 sites)","o8.md:F-01..F-07","v4.md:O8 first row","x1.md..x5.md"],
  ["V4:PARTIAL (O8's mechanism wording; counts CONFIRMED)"],FX,"NONE",
  "Reconciliation only: a key maps to one SWITCHES row (families grouped where the verdict is identical). Not characterised by any run: combat_wounded_above, ending_draw trio, lattice_coupling (x4 not tested); displayed_anger_extracts_concessions is HYGIENE-041.",None,[],[],False,
  "HYGIENE-066 holds the 59-count reconciliation and hands the verdicts to SWITCHES; this row is the key-by-key map.")
from titles import T
for r in ROWS:
    if r["_tag"] in T: r["title"]=T[r["_tag"]]
    if len(r["title"])>120: print("LONG",r["_tag"],len(r["title"]),r["title"])
# resolve dependency tags
for r in ROWS:
    r["dependencies"]=[rid(d[len("SWITCHES_"):]) if d.startswith("SWITCHES_") else d for d in r["dependencies"]]
for i,r in enumerate(ROWS,1):
    r["id"]=f"SWITCHES-{i:03d}"; r.pop("_tag",None)
out="/tmp/claude-0/s/820534643000/scratchpad/digest/SWITCHES.jsonl"
with open(out,"w",encoding="utf-8") as f:
    for r in ROWS: f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(ROWS),"rows")
