import pickle, collections
O="/tmp/claude-0/s/289966943522/scratchpad/verify/"
C=pickle.loads(open(O+"scratch/V01/claims.pkl","rb").read())
def cat(r):
    for k in ("NOT REPRODUCED","UNVERIFIABLE","CONFIRMED","CHANGED","WRONG"):
        if r.startswith(k): return k
t=collections.Counter(cat(c[4]) for c in C)
ran=sum(1 for c in C if "RAN" in c[6]); 
out=[]
out.append("# V01 verification: S-R01 report, its rows, and the PR claims on its area\n")
out.append("Tree: /home/user/ttrpg HEAD cc03f6a (main e041d6b plus later commits; PR #682 present). One realm run only: seed 0, 2 seasons, `PYTHONHASHSEED=0`, `nice`, instrumented (`scratch/V01/probe.py`, output `scratch/V01/out_s0_2.txt`), plus the 4-second `scarce.run` fixture. The baseline_main files were still empty when I read them, so the only baseline figures I used are the a5271c2 ones (marked READ).\n")
out.append("## Verdict\n")
out.append(f"{len(C)} claims checked: **{t['CONFIRMED']} CONFIRMED, {t['CHANGED']} CHANGED, {t['WRONG']} WRONG, {t['NOT REPRODUCED']} NOT REPRODUCED, {t['UNVERIFIABLE']} UNVERIFIABLE.** Every headline number of the S-R01 report reproduces on HEAD (the seed-0 2-season hash is still `bdd3f783...`, so PR #682 did not move it). The non-confirmed results are small: line numbers shifted by PR #682, two H-card controls that read above 0 at seed 0, the report's falsifier claim now out of date because PR #684 folded H9 into v15, and the resolution plan's BR-1 step 4 and BR-2 premise (already corrected by the intersection file, and re-confirmed here). What I could not check is every 4-season and 8-season dump figure (the previous session's dumps are gone and the baseline_main files were empty).\n")
out.append("## Table\n")
out.append("claim_id | source row ids | claim | method | result | current value | ran/read | evidence | note")
out.append("---|---|---|---|---|---|---|---|---")
def esc(s): return str(s).replace("|","/").replace("\n"," ")
for c in C:
    out.append(" | ".join([c[0],esc(c[1]),esc(c[2]),esc(c[3]),"**"+esc(c[4])+"**",esc(c[5]),esc(c[6]),esc(c[7]),esc(c[8])]))
out.append("\n## Corrections the plan must carry\n")
corr=[
"**Line numbers into rosters.yaml are +6 on HEAD** (PR #682 added six comment lines at rosters.yaml:2391): `occasion_answers` is :5220-5230 (the report and rows cite :5214-5226), `strife_kinds` starts :4917 and its lists run ~:4959-4969 (the resolution plan cites :4953-4963, :4956-4962), the `confer ... narrows` precedent is :5221 (plan :5215). verb_table.yaml cites did not move. (V01-10, V01-35)",
"**S-R01's falsifier statement is out of date**: v15 :299 now carries falsifier (4) (era, regime, strife moving play), folded by PR #684. Journal, petition-from-a-wrong and defiance are still read by no falsifier. H9 is done; H1 to H6 are not folded (v15 :267, :299 (2), :383, :384, :385, :400 read as the plan quotes them). (V01-24, V01-48, V01-60)",
"**H1 is wrong at seed 0.** At seed 0, 2 seasons, `war.declared` is 2, `field.lost` 1, `field.won` 0, `field.unopposed` 0. So v15 :383's 'control: 0 wars, as today' is false, and H1's replacement 'control reads `field.won + field.lost` 0 and `field.unopposed` above 0, as today' is false too (a realm strand `march.declared`, `field.lost` already stands at 2 seasons). Hash unchanged by #682, so false on a5271c2 as well. (V01-54, V01-55)",
"**BR-1 step 4 must not be dispatched as written.** `covenant.offered` is already in `joins`; `concludes` is derived by the ED-IN-0316 rule (`tests/test_strife_kinds.py:42-53,100`) and the roster note says it reverts by a code edit. The intersection file's correction (extend B38.60's eligibility clause once B28.09 lands) is the live one. (V01-44, V01-45)",
"**BR-1's 'rosters.yaml already places every duty.* kind under never' is overstated**: 3 of 8 duty.* Event kinds (probation, refused, taken) are listed; the other 5 are in no strife list because they are not in the registry. (V01-51)",
"**BR-2's premise 'no proceeding runs in a realm today' is false, and the plan body still says it** (the correction sits in a banner and the intersection file). Observed: 1,012 `proceeding_input` calls at seed 0, 2 seasons, all `(plain, crown, peace)`; 914 of them from `believed_proceeding`'s nested `read()` (the chooser's believed-odds build) and only 98 from `_resolve_proceeding`. The intersection file's 148 (seed 1, one season) was not reproduced for that seed; carry 'one in ten calls is a resolution' only as a seed-0 reading. (V01-37, V01-38)",
"**S-R01 report details to fix before the row is reused**: (a) R-S-R01-3's '15 act-emitted events' is 15 cell WRITES by at most 13 events (6 of 15 writes, 6 of 13 events carry an opening's name); (b) the 'concluded' reader cited as `strife.py:390` is `opened_on`; the print is `strife.py:396-400`; (c) the open gap 'person vs other share of act subjects' is now measured: 250 of 1,139 subjects (22%) are person ids, so about 4 in 5 lines would still print a raw id. (V01-03, V01-05, V01-17)",
"**F2's 'conspire is the second most frequent verb'** holds as a share (8.5% of acts at seed 0 vs 8-10% in the plan) but not as a rank at seed 0, 2 seasons (third, behind oblige 513 and argue 148). (V01-62)",
"**Intersection rec 6 ('delete era_mandatory_vacancy at S-R05's deletion group')** names a symbol that is nowhere in the tree today; B38.61 would create it, so the correct move is to strike B38.61/B98.77's flip in v15 :319-320, not to delete code. The R-25 conflict itself is real. (V01-71)",
"**Small cites**: B51.51/.52 are in v15 row :315, not :316; `tools/dump_motive.py` (narrative §6) does not exist in the repository; the `accept` row begins at verb_table.yaml:1248 (narrative says :1247). (V01-69, V01-75, V01-56)",
"**Still to be re-read at the line's own horizon before any 'N today' is written into a card**: every 4-season and 8-season figure in the plan and intersection file (matured-term share 14%/36%/38%, concluded strands, accept/duel, hunger deaths, draw split, repeat-refusal counts, record content at seed 1). I had no data and no run budget; see the UNVERIFIABLE rows. (V01-38, V01-41, V01-42, V01-47, V01-67, V01-77)",
]
for i,c in enumerate(corr,1): out.append(f"{i}. {c}")
open(O+"V01.md","w").write("\n".join(out)+"\n")
print(t)
