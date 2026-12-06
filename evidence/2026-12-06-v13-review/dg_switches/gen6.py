# part 6: Part B uncharacterised keys, B98 block rollups, cross-group gaps
S("wounded_above","combat_wounded_above None [uncharacterised]: shipped = the engine's own edge (any wound); no run of any source swept it",
  "UNREACHED","combat",["IO-B.ships-0/off","H-184"],["N"],"GREP",
  ["engine/season/data/fixtures.py:885-895 (reopened: None means rosters.yaml combat_band_edges' value, swept 0 (=None, SHIPPED) / 1 / max_wounds; only the Wounded edge is swept, Felled is the engine's verdict)",
   "engine/season/seam/ladder.py:109-126,224-245 (reopened: read only on the scene branch via fixtures.get('combat_wounded_above'))",
   "io_sites.md:K8f.88 (ships-0/off, G4); grep over x1..x5, o8.md and workplans/: no characterisation, no B98 row"],None,None,False,["io_sites.md:B.ships-0/off K8f.88"],[],FX,"NONE",
  "Characterise by sweeping 0/1/max_wounds on a scene-reaching run; no B98 position names it.",None,[],[],False,"One of the 14 of 59 keys in no O8 group (HYGIENE-066).",nv=True)
S("ending_draw","ending_draw False with ending_draw_pool_step/_ob None [uncharacterised]: arm REFUSES with Unspecified while either row is unset; B98.24 sweeps them",
  "UNREACHED","worldclock",["IO-B.ships-0/off","H-524","B98.24","F-03"],["R"],"GREP",
  ["engine/season/data/fixtures.py:770-778 (reopened: 'The two [CALIBRATE] rows ship None (E-14; B98 sets them): the arm REFUSES with Unspecified naming the row')",
   "engine/season/queries/world_q.py:3558-3559 (reopened: reads ending_draw_pool_step and ending_draw_ob)",
   "workplans/valoria_master_workplan_v12_part44_cont.md:20-27 (reopened: B98.24 EQUAL flip; pool step {0.5,1,2}, ob {E..E+1.5} on the planted world, 200 seeds)",
   "g8.md:215 (cited by grep: resolution-diagnostic on the ending draw not run)"],None,None,False,["io_sites.md:B.ships-0/off K8f.69-.71","o8.md:F-03","g8.md:resolution-diagnostic note"],[],FX,"NONE",
  "Calibration is B98.24's (sweep on the planted world); no x-run touched it. Whether any ending is reached in the shipped realm is unmeasured.",None,co("B98.24"),[],False,"Covers io_sites K8f.69, .70, .71. A hash-EQUAL flip by B98.24's own text.",nv=True)
S("b98_absent_flips","B98 BUILD flips on settings that do not exist at HEAD: 12 of 71 (B98.33/.35/.36/.47/.54/.55/.56/.60/.61/.77/.84/.85); plan says 'one-value edits'",
  "CONFLICT","plan",["B98.33","B98.35","B98.36","B98.47","B98.54","B98.55","B98.56","B98.60","B98.61","B98.77","B98.84","B98.85"],["N"],"GREP",
  ["x2.md:TABLE absent settings; x3.md:VERDICT TABLE rows .54/.55/.56/.61; x4.md:MAIN TABLE rows 18,25,27; x5.md:tie_gain row: each key has 0 non-hole_register hits (reopened: tie_gain, era_mandatory_vacancy, birth_rate, fertile_ages, majority_age, presumption_gain, carry_laps, standing_ration -> 0)",
   "p3a2.md:136 and t5.md:191 (reopened): '71 flips are one-value edits', '71 flips, 0 code: confirmed'"],None,None,False,["x2.md:TABLE","x3.md:VERDICT TABLE","x4.md:MAIN TABLE","x5.md:THE TABLE","p3a2.md:136","t5.md:191"],[],A,"NONE",
  "Both readings can hold if each flip waits on the earlier position that builds its key (B25.20, B22, B38.61, B39.24-28, B32.07, B12c); the plan does not mark these 12 as waiting. Not adjudicated here.",None,
  co("B98.47","B98.54","B98.55","B98.56","B98.61","B98.77","B98.84","B98.85"),[],False,"Count of 12 is mine: BUILD ids of the table whose key x2-x5 report absent (x4 names B98.33/.35/.36 as unbuildable).",
  conflicts=[{"source":"p3a2.md:136; t5.md:191","claim":"the 71 B98 flips are one-value edits needing no new code (14 dials spot-checked at control)","evidence":"read-only spot check of dials at control; no run"},
             {"source":"x2.md, x3.md, x4.md, x5.md","claim":"flips B98.47/.54/.55/.56/.60/.61/.77/.84/.85 and B98.33/.35/.36 target settings with no code or key at HEAD","evidence":"grep 0 hits per key (reopened for 8 keys); troops.yaml:149-150 holds only lull_recover"}],nv=True)
S("b98_unmeasured","34 of the 71 B98 BUILD flips are named by no x1-x5 activation row: no run shows whether their rules ship the right value or anything",
  "GAP","plan",["B98.02","B98.03","B98.04","B98.10","B98.24","B98.36","B98.38","B98.43","B98.46","B98.48"],["N"],"GREP",
  ["cmd: parse workplans/valoria_master_workplan_v12_part44*.md position table (72 BUILD rows incl. B98.99) and test each id against x1..x5.md text -> 38 named, 34 not (reopened)",
   "not named: B98.02 .03 .04 .10 .24 .36 .38 .43 .46 .48 .50 .51 .57 .58 .59 .62 .63 .65 .66 .67 .68 .70 .71 .72 .73 .74 .75 .76 .80 .82 .83 .86 .92 .99"],None,None,False,["x1.md:..x5.md (absence)","workplans/valoria_master_workplan_v12_part44.md:128-220 (position table)"],[],A,"NONE",
  "Some are covered by other digests' evaluations (combat, economy); a name in x1-x5 is not a measurement either: B98.17/.21/.33/.35/.47/.54-.56/.60/.61/.77/.84/.85 are named but not run.",None,[],[],False,"B98.99 is the re-pin, not a flip, so the flips unnamed are 33 of 71; the 34 counts it.",nv=True)
S("no_cross_group_set","No run combines the five groups' ship-sets: cross-group interactions (chooser x social x economy x governance) are unmeasured",
  "GAP","seams",["X1-X5.SHIP-SETS"],["S"],"GREP",
  ["x1.md:RECEIPT, x2.md:RECEIPT, x3.md:RECEIPT, x4.md:RECEIPT, x5.md:RECEIPT: each reports its own group only (REC2; tensions+illness+7 switches; revert REALM_SWEEP; hunger set micro/scarce; shipB/shipA)",
   "x5.md:2f INTERACTION: telling_hearers frees ~118 scenes a season at seed 0 and the chooser re-spends them on conspire (2.6x attempts), i.e. one group's switch exposes another's defect (D4)",
   "x4.md:E-4: the hunger set does nothing without a chooser term (0 of 11 transfers)"],None,None,False,["x1.md:SHIP-SET RECOMMENDATION","x2.md:SHIP-SET RECOMMENDATION","x3.md:SHIP-SET","x4.md:SHIP-SET RECOMMENDATION","x5.md:SHIP-SET RECOMMENDATION"],[],FX,"NONE",
  "A single realm run (seeds 0-2, 2+ seasons) of the union of the recommended sets would show whether the gains add; the chooser set is already seed-dependent (draw share -1.3/-11.6 pts).",None,[],[],False,"Absence read from five receipts; not a grep of all outputs.",scale=("cross",),nv=True)
