exec(open('/tmp/claude-0/s/820534643000/scratchpad/digest_gov/build3.py').read())
r(65,"The tension deck loads six cards and one world seed draws one card deterministically: same seed, same card (seeds 0-23)","HOLDS","governance",["subsystem"],
  ["A1.P3","E12","NERS:N"],["N"],"RAN",
  ["p1_A1.md P3 RUN (draw_tension(s) for seeds 0..7, same seed re-drawn 2x: royal_crisis 0,4,7; einhir_incident 1,6; guild_fracture 2,3; cardinal_independence 5)","g3.md P1 rows 1-3 (draw_tension over seeds 0-23 returns all six: royal_crisis, einhir_incident, guild_fracture, cardinal_independence, ministry_crisis, feldmark_famine; distribution 6/4/4/6/2/2)","engine/season/boot/realm.py:1376 (reopened: def draw_tension(world_seed, cards))"],
  ["p1_A1.md:P3 links 1-3,6","g3.md:P1","s6.md:A1 P3 HOLDS 1-3,6","ks_c.md:P3 holds"],["KS-C:CONFIRMED (B44.07 v13_part4.md:210-220)"],"OPEN",None,None,"NONE","None: checked and sound for the draw. Whether a card binds anyone (B39.15's bindings) is unbuilt; cards name orgs by id and are drawn regardless of binding (g3 row 4).",None,False,[],[],"RETAIN",False,"The default game never calls it (GOVERN-035).",seeds="0-23",seasons=0,control=True)
r(66,"Standing occasions are single-owner, ledger-gated formation: vacancies, recalls, writs_addressed, plot_targets, grievance_creeds, seats_named each read a person's own ledger","HOLDS","governance",["subsystem"],
  ["A1.P7","A5.G5","NERS:N","NERS:S"],["N","S"],"FULL",
  ["engine/season/queries/world_q.py:4671,4710,4740,4844,5803 (reopened: def vacancies, recalls, seats_named, writs_addressed, plot_targets)","o2.md O2-C3,C4 (code read: recalls threshold 3 command basis; writs_addressed paper or proclaimed+commanded, answered netted; plot_targets legitimacy < 0)","p1_A1.md P7 (formation, fold, witness and question-return are one pipeline for decree, vacancy, tension)"],
  ["o2.md:O2-C3,C4","p1_A1.md:P7","p1_A5.md:G5 (hearsay -> decision most exercised joint)"],["V4:CONFIRMED (no term reads vacancies/writs_addressed/recalls/legitimacy: formation only)"],"OPEN",None,None,"NONE","None: sound at formation; what stops each premise is the score (CHOOSER-001) and the single head-question channel (CHOOSER-031).",None,False,[],[],"RETAIN",False,"vacancies is the conferrer's view only (IN-53); a mandatory vacancy question is plan-only (c_succ N).",seeds="0",seasons=4,control=True)
import sys
OUT.sort(key=lambda o:o["id"])
with open('/tmp/claude-0/s/820534643000/scratchpad/digest/GOVERN.jsonl','w') as f:
    for o in OUT: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print(len(OUT))
