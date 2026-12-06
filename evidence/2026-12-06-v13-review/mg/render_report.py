import json,glob,collections,sys
S='/tmp/claude-0/s/820534643000/scratchpad'
orig=[]
for f in sorted(glob.glob(S+'/digest/*.jsonl')):
    if f.endswith('MERGED.jsonl'): continue
    orig+=[json.loads(l) for l in open(f) if l.strip()]
mer=[json.loads(l) for l in open(S+'/digest/MERGED.jsonl')]
M={o['id']:o for o in mer}
CATS=["CHOOSER","GOVERN","WAR","SOCIAL","EPISTEMIC","COMBAT","ECONOMY","SEAMS","PLAN","HYGIENE","SWITCHES","EMERGENCE"]
KINDS=["DEFECT","HOLDS","UNREACHED","DEAD","PLAN-DEFECT","GAP","STALE","CONFLICT","MISOWNED","ARBITRARY"]
ST=["OPEN","NARROWED","SUPERSEDED","KILLED"]
def tab(key,keys):
    a=collections.Counter(o[key] for o in orig); b=collections.Counter(o[key] for o in mer)
    L=[f"| {key} | before | after |","|---|---|---|"]+[f"| {k} | {a.get(k,0)} | {b.get(k,0)} |" for k in keys]+[f"| total | {len(orig)} | {len(mer)} |"]
    return "\n".join(L)
out=["# MERGE REPORT — cross-category findings register (merge agent)","",
"Inputs: the 12 category files in digest/ (937 rows, all validator-clean at start). Output: digest/MERGED.jsonl (841 rows). Validator: digest/validate_merged.py -> 0 problems; COVERAGE 937 of 937 original ids each in exactly one merged row's merged_from. Repo HEAD read for adjudication: 260675b59 (no repo edits). No realm runs (machine load).","",
"Merge rule: rows collapsed only where owner/site and claim match (80 clusters, 176 member rows -> 80 rows); 218 related-but-different pairs kept separate and cross-referenced (`xref`). A merged row keeps the primary's id, the union of sources, cites, verdicts and carriers, the best grade, `member_status`/`member_kind`, `owner_alternatives`, `fix_alternatives`, `member_notes`, and flags (KILLED_MEMBER, STATUS_SPLIT, KIND_SPLIT, OWNER_SPLIT, HOLDS_CONTRADICTED_BY/QUALIFIED_BY, SEE_CONFLICTS:D-nn). No KILLED row is hidden: all 26 KILLED originals sit in the 24 merged rows whose status is KILLED (two pairs of KILLED rows stating the same kill collapsed: CHOOSER-046+HYGIENE-013, HYGIENE-007+PLAN-133).","",
"## 1. Counts before / after","",tab('cat',CATS),"",tab('kind',KINDS),"",tab('status',ST),""]
fl=collections.Counter(f.split(':')[0] for o in mer for f in o['flags'])
out+=[f"Merged-row flags: {dict(fl)}.",f"needs_verification rows: before {sum(1 for o in orig if o.get('needs_verification'))}, after {sum(1 for o in mer if o.get('needs_verification'))}; needs_jordan rows: before {sum(1 for o in orig if o['needs_jordan'])}, after {sum(1 for o in mer if o['needs_jordan'])}.",""]
TOP=[
("CHOOSER-001","R (no-player half; impact), N, S","R-04.a, R-04.c2, R-05.b; K1-1","NEW: one person-side term valuing what a candidate's fold achieves for a stake the person holds (Question classed referents, own ledger), on stance's scale; no Layer-1 amendment by 04's text (CONFLICTS CHOOSER-003); licence is Jordan's (CHOOSER-002)"),
("CHOOSER-033","R, S, N","R-04.c6; K1-1 (G3 response side)","NEW: the outcome term's need gate (shortfall in the actor's own ledger); measured: 0 -> 16 relief transfers with a need term"),
("GOVERN-016","R, S","R-04.c2; K1-3","no separate edit: CHOOSER-001's term plus a person-side vacancy reading (vacant_named, not world_q.vacancies: AX-2)"),
("CHOOSER-006","E (intuit outcomes), S, R","R-06.d (reads yes on a different quantity: PLAN-048); K1-2","upstream: fewer ties once CHOOSER-001 supplies a valued input; do not fix at the draw"),
("CHOOSER-004","S (calculations consistent), R","R-08.a; K1-2","DATA: retune stance_scale only beside the outcome term (B98.07 has no collapse bound: CHOOSER-047)"),
("EMERGENCE-031","R (impact), N","K1-6; G9-P7","same root as CHOOSER-001 (after 2 seasons the played world equals the nobody-acts world)"),
("ECONOMY-001","R, S, N","R-04.c6; G3","NEW: a verb flow refills the treasury (requisition amount from believed need, valued by the need term); a MATTER tax is barred by 04 F.18"),
("COMBAT-016","R, S, N","feud L2 (premise R-04 per row); no carrier","CLOSE: a violent row's Declared-band deposit names its actor (BS-1)"),
("WAR-004","R, N","R-04.c4; K1-1 (G4)","NEW: one war term beside duty_term (BS-4); start-state hostility is Jordan's content (WAR-001)"),
("EMERGENCE-021","S, R","K1-5 (R-07.c field reach)","DATA: revert REALM_SWEEP (1 line) or each side eats from economy stores (~8; LF-2 is Jordan's); the King fields 0 (WAR-010)"),
("WAR-016","S, R","K1-4a","REUSE: weights = weight x clamp(body/scale) through the helper _order_of_battle already uses"),
("COMBAT-022","R, N","K1-4b","CLOSE: _eff_kill writes the Record's spent stage (B28.07 as planned)"),
("EPISTEMIC-001","R, S, E","G5; P-03 (no R conjunct named)","NEW: reach deposits a teller (Claim.chain) or cut the teller apparatus built on 0.2% (PLAN-054)"),
("GOVERN-001","R","A1.P1 (no R conjunct named)","NEW: writ term types as data rows naming the act compliance performs; three plan routes, none chosen (GOVERN-040)"),
("GOVERN-011","R, E","A1.P4, G10 (petition churn 109 of 151 strand moves)","DATA: a petition's terms bind a matter the petitioner holds a claim of; with GOVERN-012's answer occasion (NEW ~25)"),
("SOCIAL-048","R, S, E","R-04.c7; K1-1 (justice J3)","REUSE: SOCIAL-047's sibling stamp over holds_dispute (~20) + SOCIAL-049's polarity cells"),
("SOCIAL-053","R, N, S","R-04.a (justice)","REUSE: _eff_open_case files the opener's held cites as case-file stages"),
("EPISTEMIC-022","R, S, E","A2.S1 (no R conjunct named)","CLOSE: argued_pursuits moves only the pursuits the topic bears on"),
("CHOOSER-009","R, E","G9-P6 (no R conjunct named)","CLOSE: read regard toward the seat's believed holder (holders_named) and ship holder_gain > 0"),
("ECONOMY-018","R","K1-3; G7","DATA (values Jordan's): mortality on only after a refill path exists (order: refill before vacate)"),
("CHOOSER-034","R","G3 (no R conjunct named)","CLOSE: a destination the person believes in (destination larder in his ledger beside the home dearth); with ECONOMY-025"),
("EMERGENCE-067","R, S","c_famine L8a/L8b","REUSE: deposit a cohort's person.died to governors_of its settlement (the shortfall route)"),
("COMBAT-023","N, R, S","ED-IN-0336 (feud L10)","REUSE: on Wounded/Felled bands append B28.05's forgiveness mark for both parties"),
("GOVERN-048","R, S","G5.XA/OW (strife)","CLOSE: drop the purview conjunct for the parties' muster seats in war_fields"),
("GOVERN-047","R","G5.SZ (strife); ED-IN-0316","CLOSE: one basis reader purview_or_occupation for seize/requisition"),
("WAR-050","R, S","war L13","NEW: value release by ratio / the peace covenant, delivered like dispatch (BS-4(e))"),
("EMERGENCE-040","E, S (cost)","HZ-1 (soak grade_cost fails)","profile one late season before any edit (not run)"),
("CHOOSER-042","E, S","Layer-1 conformance (04 §A.3 row 15)","CUT: delete the office-bonus term (B43.01); the measured price is -24% of acts (Jordan sees the price)"),
("SWITCHES-115","N, R (plan)","B98 BUILD rows","CLOSE (plan): mark the 12 flips as waiting on the positions that build their keys"),
("SWITCHES-093","R (plan)","B98.25/.27/.29/.31","CLOSE (plan): judge at the horizon the source needs, or on the scarce fixture"),
]
out+=["## 2. The 30 highest-consequence findings (by emergence / NERS / nine impact)","",
"Ordered by how many emergence chains and nine conjuncts the finding blocks (rows 1-6 share one root: the score values whom, never what). This orders findings, not the plan. est = the row's own estimate; G = grounded, U = ungrounded.",""]
for n,(i,ners,nine,fix) in enumerate(TOP,1):
    o=M[i]; f=o['fix']
    car=", ".join(c.split(' (')[0] for c in o['carrier'][:5])+(f" (+{len(o['carrier'])-5})" if len(o['carrier'])>5 else "")
    mf=f" [merged: {', '.join(o['merged_from'][1:])}]" if len(o['merged_from'])>1 else ""
    out.append(f"{n}. **{i}**{mf} — {o['title']}  \n   NERS: {ners} · nine/premise: {nine} · owner `{o['owner']}` · layer {o['layer']} · fix: {fix} · est {f['est_lines']} ({'G' if f['grounded'] else 'U'}) · carrier: {car or 'none'} · grade {o['evidence']['grade']}{' · needs_jordan' if o['needs_jordan'] else ''}")
NJ={
"Layer-1 ratifications":["CHOOSER-028","HYGIENE-048","GOVERN-055","SWITCHES-046","PLAN-039","SOCIAL-030","SEAMS-009","PLAN-145","HYGIENE-046","HYGIENE-047","COMBAT-034","CHOOSER-042","CHOOSER-029"],
"Content values (numbers, cells, cast)":["WAR-001","WAR-006","WAR-055","GOVERN-052","EMERGENCE-112","WAR-041","COMBAT-013","COMBAT-041","SWITCHES-077","ECONOMY-012","ECONOMY-015","SWITCHES-073","ECONOMY-021","ECONOMY-053","EMERGENCE-121","ECONOMY-018","SWITCHES-097","SOCIAL-027","SWITCHES-112","SWITCHES-099","SOCIAL-055","SOCIAL-065","EPISTEMIC-006","EPISTEMIC-011","COMBAT-028","SWITCHES-069","SWITCHES-060","SWITCHES-061","SWITCHES-072","SWITCHES-084","SWITCHES-063","SWITCHES-044","SWITCHES-054","SWITCHES-068","SWITCHES-103","SWITCHES-030","SWITCHES-059","WAR-010","EMERGENCE-021","WAR-012","WAR-013","COMBAT-046","COMBAT-051"],
"Design calls":["CHOOSER-002","EMERGENCE-111","EMERGENCE-125","CHOOSER-015","WAR-004","WAR-005","SWITCHES-062","GOVERN-042","COMBAT-018","COMBAT-023","COMBAT-031","COMBAT-042","COMBAT-048","COMBAT-049","SOCIAL-057","SOCIAL-063","EMERGENCE-069","WAR-050","WAR-053","SEAMS-030","CHOOSER-057","EMERGENCE-057","EMERGENCE-063","EMERGENCE-071","EMERGENCE-077","EMERGENCE-082","PLAN-040","PLAN-070"],
}
nj=[o['id'] for o in mer if o['needs_jordan']]
grouped=[i for g in NJ.values() for i in g]
missing=[i for i in nj if i not in grouped]; extra=[i for i in grouped if i not in nj]; dup=[i for i,c in collections.Counter(grouped).items() if c>1]
assert not missing and not extra and not dup,(missing,extra,dup)
out+=["",f"## 3. needs_jordan rows, grouped ({len(nj)} merged rows; each in exactly one group)",""]
for g,ids in NJ.items():
    out.append(f"### {g} ({len(ids)})")
    for i in ids: out.append(f"- {i} [{M[i]['kind']}, {M[i]['status']}] {M[i]['title']}")
    out.append("")
L1=[("CHOOSER-028 / HYGIENE-048","04:455 and :171 name Sensation(standing) as a decision/ input; deliberate.py:416 builds it, no term reads it (choose.py:1056). Amend 04 to retire the channel, or give it a reader (Layer 2). Owner split recorded (D-31)."),
("GOVERN-055 (+SWITCHES-046, PLAN-039)","rival_precedence ships 'draw' for seats, Records and larders; 04 §C.4 :662, PART D row 36 :1065, F.26 :1227 license a keyed draw only for the person case. A no-op in play today (SWITCHES-046). ED-IN-0405 (2) is held for Jordan."),
("SOCIAL-030","three recorded Layer-1 deviations of the fieldwork seam (Findings not Margin, driver store, pair return) stay unmade: amend 04 or move the code."),
("SEAMS-009","04 §A.2 names ConveningCondition as calendar state; no carrier exists and the matrix row names an unused key."),
("PLAN-145","B26.15 steps 4-5 add a sixth witness channel against 04's five (04_CODE_ARCHITECTURE.md:826-): ratify or re-route the plan."),
("HYGIENE-046","04 §B.3 declares Rung.dates, Rung.sites, Rung.records; no reader or writer exists."),
("HYGIENE-047","04 §B.2 still spells Person.axis_count[axis], retired by write_matrix (IN-08 H3)."),
("COMBAT-034 (conditional)","carrying fighting identity into a season fight needs a new Person field: a §B.2 type change."),
("Not amendments (recorded so they are not raised as such)","CHOOSER-003 (adjudicated: 04 bounds no score-term count); CHOOSER-042 (04 refuses the office bonus: the CODE moves); SEAMS-008 (name the two root files at their sites: CONVENTION); SEAMS-020 (04 §B.9's Act tuple has none of the dead fields); CHOOSER-052 (KILLED: feeding a term from world_q breaches AX-2).")]
out+=["## 4. Layer-1 amendments (Jordan ratifies)",""]+[f"- **{a}** — {b}" for a,b in L1]
out+=["","## 5. Known gaps in coverage, and what has not been examined","",
"- **ECONOMY read c_famine's header only.** The famine chain's links L8a/L8b (deaths known to nobody; neglect leaves no trace), theft and rising, and its build specs BS-7/8/9 are carried only in EMERGENCE-067, -068, -069, -071 (c_famine is cited by 2 ECONOMY rows, 11 EMERGENCE rows). The ECONOMY category has no row of its own for neglect or tax-raises-regard.",
"- **g10 (horizon) landed PARTLY.** 24 rows cite g10.md (23 EMERGENCE). Its R5 control reading is unwritten (EMERGENCE-037); one figure in it was wrong and is adjudicated here (EMERGENCE-123: the spine plays filled 2 of 6, not 'succession 0 of 3'). Re-digest g10.md if it has grown.",
"- **X-agent realm runs were killed under load.** The economy ship-set at realm scale is not measured (SWITCHES-092); regrow's realm figure is one season of a killed run (SWITCHES-077 [PARTIAL]); lattice_coupling/wound untested (SWITCHES-080); said_choices not run (SWITCHES-110 [CLAIM]); no run combines the five groups' ship-sets (SWITCHES-117); 34 of 72 B98 BUILD ids have no activation row (SWITCHES-116).",
"- **One-seed and short-horizon limits.** Most chain verdicts (c_war, c_succ, c_feud, c_justice, c_famine) are seed 0 and 1-4 seasons; horizon checks changed 5 of 12 Part 1 verdicts (g10 HZ-3). Three CONFLICT rows stay OPEN for want of a run (EPISTEMIC-024, COMBAT-024, EMERGENCE-046), plus D-07 and the seed-1 half of D-20.",
"- **Uncarried hole rows not digested one by one.** x_gaps.md lists 359 hole_register ids that no workplan names; the register holds them as one aggregate row (PLAN-136). Their individual consequence is unexamined.",
"- **x_plan.md / x_body.md (each ~0.5 MB, measured @ f22bdda1f) were not a digester source;** only PLAN rows cite them. Anything they hold beyond the x1-x5 tables is unexamined here.",
"- **Commit drift.** Source runs span 744ff2a92, f22bdda1f, a676f9e17, 2d205a843, 2aded4cdb; several sources state engine/ and modules/ unchanged since 744ff2a92. Adjudication greps here ran on HEAD 260675b59. A finding whose cite moved since is not re-checked unless listed in CONFLICTS.md.",
"- **Not examined at all by any source:** the Godot port and valoria-game repo (out of scope); presentation/UI; campaign-level balance (no live instrument: CLAUDE.md §7); save/resume beyond H-550 (GOVERN-037); performance beyond the one CPU-growth reading (EMERGENCE-040, unprofiled); canon P-01..P-15 compliance except where a row cites a P-id (no canon-guard pass in the inputs); proposals/ beyond the few cited (B15.14's design, U3_JORDAN_CALLS).",
"- **Side effect to know:** digest/validate_findings.py globs digest/*.jsonl, so it now also reads MERGED.jsonl and reports a duplicate id for every merged row. The category files themselves are unchanged; check them with MERGED.jsonl moved aside, or use validate_merged.py for the merged register.",
]
open(S+'/digest/MERGE_REPORT.md','w').write("\n".join(out)+"\n")
print("ok",len(nj))
