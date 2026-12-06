# C-JUSTICE — flagship chain premise check: CRIME → JUSTICE → MEMORY

Agent C-JUSTICE. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_justice/.
Method: premise-check SKILL (STEP 0 → 7), followed literally. O below is written BEFORE opening notes or code for this chain.
Caveat (as C-SUCC / C-FEUD): the caller's prompt already named code facts (9,088/9,108 anonymous told claims; H-277 the King's case
against himself; 82 inquiries → 1 trail item; notice_arm off; H-317; G1 custody; B25.10 confession; 32/60 determined; speak 0;
legal_trial imprisons / tribunal bans; pardon never offered; no alignment on arrest/capture/pardon/interrogate). O is written from
the WORDS; those facts are claims to RE-RUN, not O.
Status: COMPLETE (O written before notes/code; rows appended as run).

## STEP 0 — FRAME
PREMISE (verbatim, the caller's sentence): *"When a crime is committed and a witness or victim knows of it, the matter can be
reported, investigated, brought before a judge, proved or disproved, and punished or pardoned; the accused, the accuser and the
community remember the outcome."*
Scope: SLICE named by the caller — entry link = the crime (a covert deed: forgery, theft, killing, breach); exit link = the memory
of the outcome in the accused, the accuser and the community, plus the record. Scale: season loop (engine/season) — the only scale
that owns justice; no module owns a trial (checked at STEP 3).

## STEP 1 — CHAIN (links, in play order; provisional dependencies in [ ])
| # | link (plain sentence) | deps |
|---|---|---|
| J1 | THE CRIME: a person commits a covert wrong (forgery, theft, killing, breach of oath/contract) as one authored deed that leaves a trace | — |
| J2 | THE KNOWLEDGE: a witness (someone present) or the victim comes to KNOW of it — who did it, what was done — as a belief naming the doer; a told account carries who told it | J1 |
| J3 | REPORTING / ACCUSING: the knower can report it to an authority / accuse the doer — an act that OPENS a case naming accuser, accused and charge | J2 |
| J4 | THE INQUIRY: someone (the authority, an investigator, the accuser) can investigate — the inquiry can uncover the deed's trace, better inquiry finds more, found leads are followed | J1 (trace), J3 (a case to serve) |
| J5 | ARREST / CUSTODY: the accused can be seized and held for trial; custody ends (trial, release, escape) | J3 |
| J6 | INTERROGATION: the held accused can be questioned; a confession (or denial) is recorded and bears on the case | J5 |
| J7 | THE TRIAL: the case is brought before a judge (a seat holder with jurisdiction); the judge hears the case and the evidence | J3 (J4, J6 feed) |
| J8 | PROVED / DISPROVED: the verdict follows the evidence — strong evidence convicts, weak evidence acquits; the verdict is one of an ordered set; an innocent is more often acquitted | J7 |
| J9 | THE SENTENCE'S EFFECT: a conviction is punished (fine, imprisonment, exile/ban, death) — the punishment actually happens to the convict | J8 |
| J10 | PARDON: a person with the power (ruler, judge) may pardon instead — the punishment is lifted or never applied | J8 (or J9) |
| J11 | MEMORY — THE ACCUSED: the accused remembers the outcome (grudge toward accuser/judge if convicted; relief/gratitude if pardoned/acquitted) | J8–J10 |
| J12 | MEMORY — THE ACCUSER: the accuser remembers (satisfied if convicted; aggrieved at the accused or the judge if acquitted/pardoned) | J8–J10 |
| J13 | MEMORY — THE COMMUNITY: the community (those who saw / heard) remembers: regard for the convict falls; the judge's/court's standing moves with a just or unjust verdict; a pardon is seen | J8–J10 |
| J14 | THE RECORD: the Event log tells the story with causes[] linking crime → knowledge → accusation → inquiry → trial → verdict → punishment/pardon → memory | all |

## STEP 2 — ORDINARY ACCOUNT (O), written from the words before reading notes or code
| # | O predicted (E-classes that apply) |
|---|---|
| J1 | E2: one event, an author, a victim (or wronged party), a time, a TRACE (physical: a forged seal, missing goods, a body; witnesses). E3: forgery / theft / killing / breach are distinct named crimes, each with a victim. E4: the decision layer offers crimes to people with motive (greed, hatred) [GENRE: CK intrigue / Crusader murder plots]. E9: no crime → nothing downstream |
| J2 | E3: "a witness or victim" = those present or harmed; the knowledge names the doer (or at least the deed). E4: a witness who saw it knows more than someone told; a told claim carries its teller (a court weighs who said it) [GENRE: hearsay vs eyewitness]. E10: the knower's beliefs record it. E9: a perfectly covert crime is known to nobody except the victim (who knows the deed, maybe not the doer) |
| J3 | E1: anyone who knows may report/accuse (a peasant to a magistrate; a noble to the king). E2: one act; accuser, accused, charge, forum. E4: no knowledge → no accusation (or a false one, costly) [GENRE]. E5: accusing is risky (a false accusation can rebound). The decision layer OFFERS accusing to knowers with motive (grievance against the accused, duty of office) |
| J4 | E4: investigation turns up evidence proportional to effort/skill and to the trace's strength; an ordered result ladder (nothing < a lead < proof); a better grade finds strictly more. E6: found leads are followed in later seasons until the case closes. E9: no crime → no trail (no false evidence from nothing) |
| J5 | E1: an authority with jurisdiction can arrest; E5: the accused can flee/resist. E6: custody ends — at trial, release, ransom, escape; a prisoner is not held forever without reason. E8: a prisoner is a person in a place |
| J6 | E4: a confession makes conviction (much) more likely; a denial under weak evidence helps acquittal; torture risks false confession [GENRE]. E10: the confession is written into what the court reads |
| J7 | E1: a judge = holder of a judicial seat with jurisdiction over the accused/place; a judge does not try a case nobody brought [GENRE: no trial without a charge]. E2: one trial event naming judge, accused, accuser, charge. E3: the case file (evidence, testimony) is what is heard. E6: trials happen within a season or two of the arrest |
| J8 | E4: verdict tracks evidence (more/better evidence → conviction more likely); an ordered verdict set (acquitted < convicted; maybe degrees); innocent accused acquitted more often than guilty. E11: proved and disproved are opposites with opposite effects. E12: a verdict that changes nothing is dead. Context [GENRE]: a tyrant's court or wartime court may be harsher |
| J9 | E4: conviction leads to a punishment proportional to the crime (theft < killing); the punishment HAPPENS: the convict is fined (wealth falls), imprisoned (custody), exiled (moves/banned), executed (dies). E8: a fine goes to the court/victim. E11: acquittal releases |
| J10 | E1: a ruler/judge may pardon; E2: one act naming pardoner and pardoned; E4: pardon lifts the punishment (prisoner freed); E5/E11: pardon is the opposite of punish. The decision layer OFFERS pardon to the one who holds the prisoner/convict [GENRE: CK "release prisoner"] |
| J11 | E4: convicted accused's regard for accuser and judge FALLS (a grudge); pardoned accused's regard for pardoner RISES. E6: persists across seasons |
| J12 | E4: accuser's regard for the convicted stays low / satisfied; if acquitted/pardoned the accuser's grievance remains and regard for the judge/pardoner may fall |
| J13 | E3: "the community" = those who know of the trial (witnesses, the settlement, the faction). E4: the convict's standing/regard falls among them; a just verdict raises the court's standing, an unjust one lowers it; a pardon is known. Some regard/standing row MOVES for third parties [GENRE: CK "known murderer" opinion malus]. E10: traceable |
| J14 | E10: each step is an Event with causes[] linking it to the previous; a player can read the case as a story: "X forged the seal; Y saw; Y accused X before the Duke; the Duke's man found the forged writ; X was convicted and imprisoned; X hates Y; the town thinks less of X" |

## STEP 2b — THE NOTES IN AGGREGATE (N), one reader, read AFTER O and BEFORE the runs below
Sources opened: `verb_table.yaml` rows forge / fight / sabotage / seize / evade-defy / petition / carry / open_case / determine (their
`*_note` cells); `rosters.yaml: covert_kinds` note; hole rows H-52, H-162, H-163, H-173, H-226, H-232, H-254, H-277, H-280, H-299,
H-301, H-302, H-310, H-313, H-317, H-337, H-356, H-667; `harness/scenarios.py` inquiry row docstrings (B11.70-B11.76, 08_FI_03/08_FI_07);
`loop/effects_information.py::_eff_speak` docstring; G1's N (g1.md STEP 2b) reused for custody/pardon/forgive. HANDOFF "Rulings — do not
re-raise": the archive holds no justice ruling (grep crime/accus/verdict/court/judge/trial: 0 relevant).
N, in plain words:
- J1 CRIME. Four deeds exist as verbs: `forge` (own; mints a false sheet into the forger's hand; "a forgery is a private act, neither
  broadcast channel reads it; witnesses learn THAT a document was made; that it is false, nobody learns from the Event"); killing = `fight`
  at Felled (`person.died`); `sabotage` (`site.damaged`); breach of a decree = `evade / defy` (`compliance.withheld`, writes []).
  THEFT HAS NO VERB (`seize` is a seat's act, remit:issue; grep steal/theft: 0). Covert kinds (trail-leaving) = record.forged,
  site.damaged, cover.assumed, person.died, body.changed, person.captured (membership rule: no broadcast row, no remit, writes an inquirable thing).
- J2 KNOWLEDGE. Only those a witness channel admits learn of a covert deed (co-location; `notice_arm` ships off so every co-located
  person sees perfectly; a Partial notice "keeps the deed and not the hand"). A deed claim carries `doer`. Hearsay arrives mostly by the
  anonymous `reach` channel (O4/p1_A2: 9,088 of 9,108 told claims name no teller).
- J3 ACCUSING. No `accuse` verb. The only case-opener is `open_case`, gated on `remit:determine` (H-52: a swept ASSUMPTION; "`own` is a
  different game (anyone may open a case)"); it needs only purview, mints its own case file, needs no accusation, witness or petition
  (G1 J10). A commoner's route is `petition` (whose terms are its addressee, H-280) + his own `carry` to a docket (H-299: the addressee
  learns nothing). H-277: a seat-holder opens a case on himself.
- J4 INQUIRY. research/examine/surveil/reconstruct (graded), interview (ungraded, finds nothing); trail via `find_trail`; Overwhelming ==
  Success by ruling (H-326, do not re-raise); H-317 a finding raises its question for one window only. The inquiry scenario (B11.70) gives
  the investigator a GOAL whose referents are the doers his own ledger names of any covert deed ("the case is a goal", R-44).
- J5 ARREST/CUSTODY: as G1 (warrant -> arrest -> one detain edge; suspends seats; no term; pardon the only exit).
- J6 INTERROGATION: needs custody + a docketed petition naming the prisoner; writes [] (K-56); confession onto the case file is B25.10,
  unbuilt; H-310 graded by dice, never by whether there is anything to confess.
- J7 TRIAL. `determine` contests `a verdict` through the proceeding; a computed case (no arrangement) is heard under `arbitration`,
  default rite, `disposes: oblige`. `evidence_from: case_file` ships (H-667, ASSUMPTION): the proofs a docketed matter brings are the
  exhibits FILED on its case file, and the only filer is a citing `speak` — whose docstring says it declines "where the act cites and
  answers nothing -- every computed `speak` today". H-301: default judge pool vs fixed obstacle; SC-07 (O3): era/regime/strife constants.
- J8 VERDICT: Failure = `matter.undetermined`, item stays, NO ACQUITTAL (H-162/H-301; B27.01 carries it). The scenario's own developer
  read (`named_and_actor`) asks "is the person named the Event's actor?" — so the designers meant proof to track truth.
- J9 SENTENCE: `oblige` term 4 (H-173: a sentence and a job are the same edge to every reader); detain/ban only under a seeded arrangement.
- J10 PARDON: closes detain/ban on the issuing seat (G1); H-232 forms on every referent.
- J11-J13 MEMORY: `determine` moves the DETERMINER's own pursuits (`consequence_pursuits`); regard is built from deeds judged by alignment
  cells (`person_q.deeds_judged`); arrest/capture/pardon/interrogate uncelled (G1 J8); H-337: a grudge makes most hostile acts LESS likely.
- J14 RECORD: every Event carries causes[]; a deposit chains to the witnessed Event (W4).

## STEP 3 — OWNERS (call sites opened) and re-marked dependencies
| # | owner (file:line, call site) |
|---|---|
| J1 | `loop/effects_information.py:1046` `_eff_forge` (forge); `loop/effects_combat.py::_eff_kill` (fight at Felled); `verb_table.yaml` `evade / defy` (writes []); covert membership `rosters.yaml: covert_kinds` -> `data/rosters.py::COVERT_KINDS`. THEFT: NO OWNER (no verb; `seize` is remit:issue) |
| J2 | `epistemic.py:395` `_ch_co_located`, `:595` `_ch_reach`; deposit `loop/witness.py:893-920` (claim subject = the doer for a witness; `doer` field set only in the doer's own claim) |
| J3 | `open_case` row (eligibility remit:determine, H-52) -> formation `decision/options.py:90` `opening_set` on the Person class stamped by `queries/world_q.py:5610` `own_referents_of_class` -- which reads ONLY `out[0]`, the question the person answers (`questions_for` :6376); score `decision/choose.py:85` `stance_term` x `regard_sign` (opponent rule `decision/options.py:665` `subject_is_opponent`: open_case is NOT an opponent row). Commoner route: `petition` `loop/effects_information.py:914` + `carry` :509 |
| J4 | inquiry rows via `seam/contest.py::find_trail`; `world_q.attention_key` :5848 (H-317); no lead reader (O3 FW-02). `person_q.deed_doers` EXISTS (the inquiry scenario's goal object) and is read by no formation path |
| J5 | `arrest` `loop/effects_information.py::_eff_arrest`; warrant = `issue`; custody `state/carriers.py` Tenure detain (G1) |
| J6 | `loop/predicates.py:624` `_req_interrogate` (charge = a docketed PETITION naming the prisoner) |
| J7 | `determine` `loop/effects_information.py:578` `_eff_determine`; the sitting `seam/wrappers/sigma.py:1933` `proceeding_input`; exhibits `sigma.py:803` `_exhibits_of` <- filed stages written only by `_eff_speak` :782 (a citing speech); context constants `sigma.py:1683` |
| J8 | the band -> `_eff_determine` (Failure writes [], no acquittal) |
| J9 | `_eff_determine` -> `oblige` with `Tenure.imposed` (`state/carriers.py:119`), term (`_new_oblige_term`) |
| J10 | `pardon` `loop/effects_governance.py:436` `_eff_pardon` (row `domain: [detain, ban]`); `release` :293 + `loop/predicates.py:512` `_req_release` (A-37 refuses an imposed edge, predicates.py:539-546) |
| J11-13 | regard `queries/person_q.py:891` `regard_parts` <- `:113` `deeds_judged` (claim SUBJECT is read as the doer for an unpaired kind); claim subjects `epistemic.py:110` `claim_subjects`, `:93` `_hold_tenure_ends`; stance writes: none for a verdict; the determiner's pursuits `person_q.py:1335` `consequence_pursuits` |
| J14 | causes[] of an effect's Event = the causing act (`loop/resolve.py::_fold`) |
Re-marked dependencies: J4 does NOT depend on J3 (an inquiry needs no case) -> independent branch, tested on its own. J5 needs J3 only for "arrest OF THE ACCUSED"; custody itself is independent (G1). J7-J10 depend on J3 (no case, no trial) -> tested by PLANTING the case (labelled PROXY). J11-J13 depend on J8. J6 depends on J5 and on J3's docket item.

## STEP 4 — RUNS (all at HEAD; scratch scripts in /tmp/claude-0/s/820534643000/scratchpad/c_justice/; PYTHONHASHSEED=0)
World for EXECUTES/FORMS: G1's custody world (`probes.tiny_world` + off_king R + off_watch S; TEST FIXTURE, not canon) + the Crown's
faction Proposition (trail_world's shape) + every person given pursuits {justice 1.0, stability .5, honour .5}. CRIME = the clerk p_mid
forges a sheet on the Crown at hearth Hh, where the copyist p_low and p_other stand; the Duke p_high (off_duke: determine, purview D) has
moved to Hh first (firsthand witness AND judge); the King p_king (off_king, purview R) is away at R. CONTROL = identical, the clerk makes an
honest record (`create_record`). Premise acts folded with the task draw off (flat_fold_fixtures, inquiry_world's practice).
- `walk.py` (W1-W3, 17 s) · `walk2.py` (planted case; bands; 4-arm drawn guilt test n=60/arm; 59 s) · `walk3.py` (5th guilt arm; sentence
  -> pardon/release; arrest+interrogation of a case-named man; memory; record; 27 s) · `walk4.py` (killing, breach, what the verdict claim
  names, judge regard after convicting the innocent) · `walk5.py` (PROXY: a citing speech files the witness's claim; drawn n=60) ·
  `walk6.py` (data rung: `evidence_from: ledger`, n=60/arm) · `dbg_oc.py` (why open_case forms on whom).
- The repo's own crime->justice world: `harness/scenarios.py` `inquiry` row (forger, holder, witness-of-handover, seated investigator with a
  "the case is a goal" goal, two magistrates), `inq.py SEED 4 [det]`: shipped seeds 0-5 and PROXY arm `det` (`determine` added to the Cut A
  verb set, H-497's diagnostic) seeds 0-7; seed 0 hash 456f0e99... equals `headless --world inquiry --auto --seasons 4 --seed 0` (run happened).
- Realm FIRES: `realm_chain.py 2 1` (`build_realm(2)`, 1 season, 487 acts, hash a479693b..., 227 s); G1's realm s0x4 / s1x2 cited, not re-run.
- `fires.py 0 6` (tiny crime world, 1 season, shipped chooser, 6 world seeds x 2 arms; 18 min wall under load ~45; per-seed hashes in
  `fires_0_6.json`, 42-59 acts a season): what the witnesses DO about the forger with no hand in it.

## STEP 5 — THE LINK TABLE (season-loop scale; no module owns a trial). O = STEP 2; N = STEP 2b; C = observed.
| # | link | ordinary reading (O) | notes (N) | code owner | RUN (command · seed · seasons · control · observed) | verdict (depth) · cause | genre-surprise |
|---|---|---|---|---|---|---|---|
| J1 | the crime | one authored covert deed with a trace | forge/fight/sabotage/defy; no theft verb | `_eff_forge` :1046; `_eff_kill`; defy row | walk.py W1: `forge` -> `record.forged`, causes [the act], mints `rec:crime` into the forger's hand; walk4 K1: drawn `fight` (5th id) -> `person.died`; B1: `evade / defy` -> `compliance.withheld`. Realm s2x1: 8 covert deeds in one season (forged 3, cover 4, a duel death 1). THEFT: grep steal/theft 0 hits, no verb | **FOLLOWS** (EXECUTES, FIRES) for forgery/killing/breach; **ASSERTED** for theft | N (theft absent: [GENRE] note) |
| J2 | the knowledge | the co-present witness knows who did it; the absent do not; a told account names its teller | co-location; notice off; anonymous reach | `_ch_co_located` :395; `loop/witness.py:893-920` | W2: the three co-present (Duke, copyist, p_other) hold firsthand `record.forged` claims whose SUBJECT is the forger (and the sheet); the absent King holds none (control holds). The forger's own claim carries `doer`; witnesses' carry `doer=None` (the subject carries the hand). Killing: Duke + p_other hold `person.died` on killer and victim. Realm s2x1: every covert kind that occurred had holders (1-14 per kind; per-deed attribution not isolated). Told-by: O4/V4 9,088 of 9,108 told claims name no teller (cited, CONFIRMED by V4, not re-run) | **FOLLOWS** for eyewitnesses (EXECUTES, FIRES); **DEPARTS** for "told, knowing who said so" (known limit, O4 P2) · COMPOSITION. Victim: knows only if present (no victim channel) — NARROWED [GENRE] | N (eyewitness) / Y (anonymous rumour) |
| J3 | reporting / accusing | a knower may report or accuse; knowing of a crime makes accusing MORE likely; a case names accuser, accused, charge | no accuse verb; open_case remit:determine (H-52); petition to the addressee (H-280); H-277 self-case | `own_referents_of_class` :5610 (reads `out[0]` only); `stance_term` :85; `subject_is_opponent` :665 | **W3 FORMS, crime vs honest control, same world:** the judge-witness Duke is offered `open_case` on the clerk ONLY IN THE CONTROL (score 0.78, rank 2/40); in the crime arm never — there his first question is his own `seen` claim, so `open_case` forms on HIMSELF (dbg_oc: classes `(p_high, Person)`), the H-277 mechanism. The crime instead tops his list with `determine` on the undocketed clerk (1.145, rank 0/36; refused at the fold, G1's unexplained "judges try men nobody accused") and `challenge` (a duel, 1.13, rank 0/37). Commoner witness p_low: no case-opening verb; `petition` (addressed to the clerk himself) falls from +0.31 to -0.875 (rank 17/25 -> 20/26). Control holds: the King (knows nothing) is offered the same set at the same scores in both arms. **inquiry scenario (shipped, 6 seeds x 4 seasons):** `case.opened` on the forger in 5 of 6 seeds (5 cases) and on innocents 5 times plus 1 admitted self-case (`det` arm, 8 seeds: forger 6, innocents 8); of the forger cases, 1 was opened by someone shown to hold a claim of the forgery (the investigator, seed 0; the second magistrate's ledger was not dumped) — in a six-person world, cases land on the forger about as often as on anyone. **FIRES, tiny world (`fires.py 0 6`, 1 season x 6 seeds, shipped chooser):** the judge-witness opened a case on the forger in **3 of 6** crime seeds vs on the innocent clerk in **5 of 6** control seeds; **every witness challenged the forger to a duel in every seed (18 of 18 witness-seasons; control 0)**, 1 accepted; the copyist's 12 speeches against him unheard. **Realm s2x1:** 0 `open_case`, 0 petitions about a doer, docket empty; on doers: `determine` x2 refused (undocketed), `speak` x3 unheard. G1: realm s1x2 only case = the King's self-case (cited) | **FAILS at FORMS — FIRST BREAK; INVERTED at FIRES** (knowing of the crime makes the case against the doer RARER — removed on the first deliberation, 3/6 vs 5/6 over a season — and the petition lower, while the duel becomes universal) + COMPOSITION (whom a judge can charge is set by which question heads his attention, not by what he knows) | **Y** |
| J4 | the inquiry | the suspected crime is investigated; better inquiry finds more; found leads followed | trail + finding_terms; O==S ruled; H-317; scenario goal = deed_doers | `find_trail`; `attention_key` :5848 | W3: after the crime, `reconstruct`/`surveil`/`interview` ON THE FORGER fall from +0.42/+0.445/+0.40 (control) to -0.765/-0.74/-0.785 (H-337 polarity: suspicion makes investigating the suspect LESS likely). inquiry scenario: the investigator's `reconstruct` on the forger reached `conclusion.reached` and an inferred `record.forged` claim in seeds 0 and 3; no `concluded:` claim (H-497, known). O3 FW-02: 82 inquiries / 1 trail item vs 12 covert deeds; H-317 2 of 20 (cited) | **INVERTED at FORMS** (on the suspect) · BEHAVIOUR (H-337 sign); **HOLDS at EXECUTES** (p1_A2 S2a, cited); aimless at FIRES (O3, cited) | **Y** |
| J5 | arrest / custody | the accused is seized and held for trial; custody ends | warrant -> arrest; no term; pardon only exit | `_eff_arrest`; detain Tenure | walk3 (c): warrant + arrest of the case-named clerk EXECUTE (pinned); **FORMS after the case is docketed:** neither the Duke (bench) nor the King is offered `issue` (a warrant) or `arrest` naming the accused (verbs offered on him: challenge, determine, pardon, raze, speak, tell ... ). G1: FIRES 0 detain in 2 seeds; no term (cited) | **HOLDS at EXECUTES; ASSERTED at FORMS for "arrest OF THE ACCUSED"** (no case->warrant hand-off) · COMPOSITION | Y |
| J6 | interrogation | the held accused is questioned; a confession bears on the verdict | needs custody + a docketed PETITION; writes []; B25.10 | `_req_interrogate` :624 | walk3 (c): the case-named prisoner (docketed by `open_case`, petition None) -> `interrogation.refused` for the bench Duke AND the custodian King. G1: with a planted petition, a confession changes no verdict (18/12 x 3 arms, cited) | **FAILS at EXECUTES on a case-borne charge** (new) · COMPOSITION (the case route and the interrogation route never meet); confession inert (known, B25.10) | Y |
| J7 | the trial | the case is heard by a judge on its charge and evidence | determine via the proceeding; computed case -> arbitration, oblige; exhibits only from a citing speech | `_eff_determine` :578; `proceeding_input` :1933; `_exhibits_of` :803 | walk2 P0 (PLANTED case, Duke on the forger): `case.opened`, case file holds 3 default stages, no charge, no evidence; P1 pinned bands: Failure -> `matter.undetermined` (item stays), Partial/Success/Overwhelming -> `matter.determined` + imposed `oblige` to off_duke. Realm: speak 0 heard (O3/V4, cited); inquiry `det` arm (8 seeds x 4): 44 `determine` attempts, 38 refused (on the settlement 15, on Records 13, on persons 10), 6 heard -> 6 `matter.undetermined` (3 forger, 3 innocents), 0 determined | **HOLDS at EXECUTES (planted); UNREACHED at FIRES** (no case on a doer) | N at EXECUTES |
| J8 | proved / disproved | the verdict follows the evidence; the guilty is convicted more often than the innocent; acquittal exists | evidence_from case_file (H-667); no acquittal (H-162) | proceeding -> band | **walk2 P2 + walk3 (a), determine DRAWN, n=60/arm, same act ids:** forger accused in the crime world **33/60** determined = clerk accused in the no-crime world **33/60**, IDENTICAL first roll record (pool 10, ob 4.8, leverage 0.367, net 6.106); the INNOCENT copyist accused, crime world **41/60** = no-crime world **41/60**; King (knows nothing) judging the forger 26/60. **walk6 (data rung):** `evidence_from: ledger` -> the same 33/33/41 (insufficient, measured). **walk5 (PROXY):** one witness's claim FILED by a citing speech -> 38/60 (vs 33): the machinery reads filed evidence, but even then the innocent (41, no evidence) is convicted more than the cited forger (38). No acquittal: Failure leaves him docketed | **FAILS at EXECUTES — the verdict does not read whether he did it** (a draw on the accused's identity) · COMPOSITION (nothing files evidence in computed play) + known limit (no acquittal, B27.01) | **Y** |
| J9 | punishment | a conviction is punished in proportion (fine, prison, exile, death) | oblige term 4 (H-173 sentence == job); detain/ban only under a seeded arrangement | `_eff_determine`; `Tenure.imposed` | walk3 (b): Success -> one imposed `oblige` to the judge's seat, `Term(matures_at=5)` (4 seasons' service); G1: detain/ban only on a hand-planted arrangement (cited) | **NARROWED** (a sentence exists and binds; every computed sentence is the same 4-season service, for forgery or killing alike) · WORD/[GENRE] | Y |
| J10 | pardon | a ruler/judge may pardon instead; the sentence lifts | pardon closes detain/ban (domain); H-232 forms on wrong referents | `_eff_pardon` :436; `_req_release` :512 (A-37) | walk3 (b): after the computed sentence, `pardon` by the sentencing Duke -> `pardon.refused`; by the King -> `pardon.refused`; the convict's `release` -> `release.refused` (A-37, correct); the sentence edge unchanged | **FAILS at EXECUTES for every computed sentence** (pardon's domain omits the imposed oblige every computed verdict opens) · BEHAVIOUR; INERT at FORMS (H-232, G1, cited) | **Y** |
| J11 | memory — the accused | the convict resents his judge (and accuser) | B27.28 fold (loser -brute -wrong, grudge), B27.03 | `regard_parts` :891 <- `deeds_judged` :113 | walk3 (d): the convict's judged regard of his judge **rises** with the verdict: no case -0.1125 -> undetermined +0.0775 -> convicted **+0.2575**; grievance unchanged 0.66; no stance row written anywhere. walk4 M2: the INNOCENT copyist convicted regards his judge at the same +0.2575 | **INVERTED** (EXECUTES) · COMPOSITION (`matter.determined` is judged by its alignment cell, as a deed of the judge the convict approves of; nothing writes the injury) — known limit, carried (B27.03, B27.28) | **Y** |
| J12 | memory — the accuser | the accuser is satisfied / aggrieved | — | as J11 | No separate accuser exists in computed play (no accuse act; J3). Here the accuser IS the judge: judge -> accused -0.3925 -> -0.4018 (convicted): unmoved by the verdict | **UNREACHED** (no accuser) / judge-as-accuser: no memory of the outcome · ASSERTED | Y |
| J13 | memory — the community | the convict's standing falls among those who know; a just verdict raises the court, an unjust one lowers it | B27.03: "a sentence is witnessed as done to someone" (NOT BUILT) | `claim_subjects` :110; `_hold_tenure_ends` :93 | walk4 M1: all five persons (the absent King included) hold `matter.determined` claims whose subjects are the JUDGE and the sentence's tenure id — **no ledger names the convict**; walk3 (d): witness/bystander regard of the convict -0.3925 before and after conviction (it fell from witnessing the crime, W2b, not from the verdict); the absent King 0.0. walk4 M2: the judge's judged regard rises +0.18 alike for convicting the forger or the innocent copyist | **DEPARTS** (EXECUTES) — the community remembers THAT the judge ruled, not WHOM · known limit confirmed, carried (B27.03 names exactly this) | **Y** |
| J14 | the record | the log tells crime -> knowledge -> accusation -> trial -> verdict -> punishment, linked by causes[] | causes[] = the causing act | `loop/resolve.py::_fold` | walk2 P0 / walk3 (e): `case.opened` causes = [the open_case act]; `matter.determined` causes = [the determine act]; the events citing the forgery are only `scar.taken` and `claim.deposited` — nothing in the justice chain cites the crime, a witness or a claim (even with the case brought by a witness of it) | **DEPARTS** · E10 (the story cannot be read off the log) | Y |

**Three accounts (STEP 2b's patterns):** J3 formation — N = C, O differs (REM-21's note says `open_case` forms only on the answered question's
referent, `[ASSUMPTION]`): the design does not make plain sense; J3/J4 polarity — O = N (H-337 measures it as a defect), C differs: code wrong.
J6, J10 — N = C, O differs (the notes define the charge as a petition and pardon's domain as restraints; nobody joined them to the case route
or the computed sentence). J8 — O = N (the evidence design, B24, and the scenario's own `named_and_actor` both mean proof to track the deed),
C differs: code wrong (composition: nothing files). J11, J13 — O = N (B27.03, B27.28 describe exactly the missing behaviour, NOT BUILT): known
limits confirmed. J14 — N silent; O differs from C.

### First break and the breaks after planting past it
- **FIRST BREAK: J3 (reporting/accusing) at FORMS.** The crime happens and is seen (J1, J2 FOLLOW), and the witnesses even think less of
  the forger (W2b: judged regard -0.39 vs +0.20 for an honest record; grievance 1.22 vs 0). But knowing of the crime removes, rather than
  raises, the act that would bring it to a judge: the judge-witness is offered a case on the forger only in the world where he did nothing,
  and is offered a case on himself in the world where he did (the Person class is stamped on the first question only, which was the Duke's
  own sighting); the commoner witness has no accusing act and his petition score falls. Over a played season (tiny world, 6 seeds) he
  opens a case on the forger in 3 of 6 seeds against 5 of 6 on the innocent clerk, and all three witnesses challenge the forger to a duel
  in every seed (control: none) — the honour route is wired to the grievance (`disputes_held`), the law route is not. At realm FIRES: 0 cases against a doer (realm s2x1),
  the King's self-case (G1 s1x2), cases opened blind in the 6-person inquiry world (5 on the forger, 5 on innocents + 1 self-case over 6 seeds; 1 forger-case opener shown to know).
- **Independent branch J4 (inquiry):** INVERTED at FORMS on the suspect (H-337 polarity); aimless at FIRES (O3).
- **Planted past J3 (the Duke opens the case by hand):** J5 holds at EXECUTES but nobody is offered a warrant on the accused (ASSERTED at
  FORMS); **J6 FAILS at EXECUTES** (a case-borne charge cannot be interrogated: the predicate wants a petition); J7 holds at EXECUTES;
  **J8 FAILS at EXECUTES — the verdict does not read whether he did it** (33/60 forger-in-crime-world = 33/60 clerk-in-no-crime-world;
  innocent copyist 41/60 in both worlds); J9 NARROWED (every computed sentence is 4 seasons' service); **J10 FAILS at EXECUTES** (the
  computed sentence cannot be pardoned by the sentencing seat or the King); **J11 INVERTED** (the convict, guilty or innocent, thinks
  better of his judge); J12 UNREACHED (no accuser exists); **J13 DEPARTS** (the community's claim names the judge, never the convict);
  J14 DEPARTS (no causes[] link from the verdict back to the crime).
- **Planted past J8's missing evidence (a witness's citing speech filed by hand):** the verdict moves the right way (33 -> 38/60) — the
  machinery reads filed evidence; the break is that nothing files in computed play.
- Links that cannot be tested at FIRES until another fix lands: J5 (arrest of the accused), J6, J7-J13 all wait on BS-1 (a case against
  a doer must form); J8 at FIRES waits on BS-1 + BS-6; J11-J13's justice-sensitivity waits on B27.03 + BS-6; J10 at FORMS waits on BS-7
  and a conviction existing at FIRES. Each was tested at EXECUTES by hand-building the missing precondition (the case, the warrant, the
  arrest, the citing speech, the pinned verdict), labelled PROXY above.

## STEP 6 — PLAY-BACK
**Control-P (hand-built; the case and the evidence planted):** *The clerk forged a sheet on the Crown in front of the copyist, a stranger and
the visiting Duke, and they all thought less of him. The Duke, who is a judge, did not open a case: he was most drawn to challenging the
clerk to a duel, or to ruling on him at once, which the court refused because nobody had brought the matter; the only case he was offered
was against himself. When the case was opened for him, the ruling had nothing to do with the forgery: the clerk was bound to four seasons'
service exactly as often as in a world where he forged nothing, and the innocent copyist, accused instead, was bound more often. No one
could pardon the sentence. The convicted clerk came to think better of his judge; the town learned that the Duke had ruled, but not on whom;
and nothing in the record ties the case to the forgery.*
Wait-whats: (1) a duel offered as the judge's first answer to a forgery (`challenge` rank 0) — traced to J3 (the forgery makes the forger a
`Disputant` on the judge's first question); (2) the innocent convicted more often than the guilty — J8; (3) the convict warms to his judge —
J11; (4) "the Duke ruled" with no one named — J13.
**FIRES (tiny crime world, one season, 6 seeds):** *In every seed all three who saw the forgery challenged the clerk to a duel; once he
accepted. The judge-witness opened a case on him in half the seeds — fewer than he opened on the same clerk in the world where he forged
nothing.*
**FIRES (realm seed 2, one season):** *Three men forged sheets, four took false identities and one died in a duel, each seen by someone.
Nobody accused anybody. Two church judges tried to rule on a man nobody had charged and were turned away; three speeches about wrongdoers
went unheard. The docket stayed empty.*

## BUILD SPECS (ordered by dependency; every one Layer 2 — game code or its data — unless marked; no Layer-1 amendment is needed by any)
Ladder answered for each (CLAUDE.md §0): none needs Jordan except where marked; Jordan's licence for a new decision term (C3-L10 and
ED-FA-0056(B) overridden) is used only where the data rung was measured insufficient or the decision runs on nothing.

| id | link | what must change | single owner (file) | layer / 04 row | leanest sufficient form | est. lines (grounded by) | plan carrier | walk test (command · seed · observable · control) |
|---|---|---|---|---|---|---|---|---|
| BS-1 | J3 (FIRST BREAK) | A person who holds a crime of another must be OFFERED the case against him whatever question heads his attention. Today `open_case` forms only on the Person stamped on `out[0]` (`own_referents_of_class`), so the forgery's witness-judge is offered a case on HIMSELF. The duel route already has the fix: `disputes_held` stamps a held grievance as a STANDING OCCASION (`Disputant`) so `challenge` forms on the wronger. Give the court route the same occasion: a sibling stamp over `person_q.holds_dispute` (the one owner the duel uses) WITHOUT the beside-him filter, as a class `open_case` declares | `queries/world_q.py::questions_for` (the stamp, beside `disputes_held`) + `verb_table.yaml` `open_case.referent_class` | 2 · 04 §A.2 queries row (resolver-side read of the person's own ledger, as `disputes_held`) | **reuse** (`holds_dispute`, `_stamped`, the `Disputant` precedent) + one class line | ~20 (`disputes_held` is ~20 with its docstring) | **none** (H-277: 0 plan hits; O3 FW-02 none) | `walk.py` W3 (world seed 1): crime arm — the Duke is offered `open_case` on the clerk (today: only on himself); honest control: unchanged; the King (holds nothing): not offered. Then `fires.py 0 6`: `case.opened` on the clerk by a witness-judge in the crime arm > control |
| BS-1b | J3 | The self-case (H-277): `open_case` must not form on the actor | `verb_table.yaml` `open_case` (`counterparty: subject`, so `opening_set`'s existing self-decline reads it — O2-B12's form) | 2 · verb row | **data**, 1 line | 1 (O2-B12) | none (H-277 0 hits) | `dbg_oc.py`: crime arm, no `open_case` on p_high; `inq.py 2 4`: no `case.opened` with actor == subject |
| BS-2 | J3, J4 | Suspicion must make acting AGAINST the suspect likelier, not rarer: `open_case` (and `interview`, `surveil` aimed at a suspect) read regard with `+` sign, so a judged crime LOWERS them (W3: open_case gone; inquiry -0.77 vs +0.42) | `verb_table.yaml` (`regard_sign: -1` on `open_case`, `interview`, `surveil`; B10.11's column, the declare/conspire precedent) read by `decision/choose.py::stance_term` | 2 · verb rows | **data**, 3 cells; IF the stamped `open_case` still loses to stance-led tops (`challenge` 1.13), the licensed new term: `accuse` = `grievance_against(p, subject).deeds x accuse_gain` on the justice rows (`open_case`, a petition naming an accused, `interview`) — measure first | 3 (data); term ~20 (`duty_term`'s size) | **none** (H-337 0 plan hits) | `walk.py` W3: crime arm `open_case` on the clerk scores above the control's 0.78 and above `challenge`; `interview`/`surveil` on the clerk > control; King's row unchanged |
| BS-3 | J3 (commoner) | A witness with no seat must be able to accuse: today `petition`'s terms ARE its addressee (H-280), so "a petition against the clerk" is addressed to the clerk. Bind the accused as `subject` and the addressee `to` a person over the place (the lord/judge); `carry` dockets the subject | `decision/options.py::operand_bags` (the petition Candidate's `subject`) + `loop/effects_information.py::_eff_petition` (terms = subject) | 2 · verb row + formation | **reuse** the petition->carry->docket route that exists (precedent, no H-52 ruling needed); data for the operand + ~10 | ~10 + data (O2-B9's estimate) | none for H-280/H-299 (O2-B9: ED-IN-0210 ruling 2 covers only the answer) | `walk.py` W3: p_low offered `petition` to the Duke about the clerk; hand fold `carry` -> docket item matter = clerk; control: honest arm none |
| BS-4 | J5 | A docketed accused must be an occasion for the bench to seize him: after the case, nobody is offered a warrant (`issue` naming him) or `arrest` | `queries/world_q.py::docket_question` (exists; stamp the accused for `issue` of a warrant) + `decision/choose.py::duty_term` (an addressed warrant is valued by no term, G1) | 2 | **reuse** `docket_question` + the K1 #1 funnel's duty value | ~15 | B44.05 (motive) / B47.07 -> B43.04 (d) (the duty half); the stamp: none | `walk3.py` (c) FORMS: after the case, the Duke is offered `issue` naming the clerk; G1 `b_forms.py` held arm then forms `arrest` for the warrant's holder |
| BS-5 | J6 | A case-borne charge must be interrogable: `_req_interrogate` reads the charge only as a docketed PETITION naming the prisoner; `open_case`'s item (petition None) is refused | `loop/predicates.py::_req_interrogate` (charge = any live docket item naming the prisoner, `world_q.docketed`) | 2 | **edit the owner**, one conjunct | ~3 | B25.11 edits the same predicate (H-313), not this clause; B25.10 (confession onto the case file) is the next link | `walk3.py` (c): the custodian King's `interrogate` on the case-named prisoner -> `confession.*` (today `interrogation.refused`); control: a man with no docket item still refused |
| BS-6 | J7, J8 | The verdict must rest on evidence. Nothing files in computed play (a citing `speak` exists, B24.27, but is never heard: `speech.unheard`), so the band is a draw on the accused's identity (33 = 33; innocent 41). The data rung was RUN and is insufficient (`evidence_from: ledger`: 33/33/41 unchanged). PROXY shows the machinery works once something is filed (one witness claim: 33 -> 38) | (a) carried: `loop/calendar.py` + `loop/matter.py` convene the docket so a citing speech is heard (B27.28 item 5); (b) leanest uncarried: `loop/effects_information.py::_eff_open_case` files the OPENER's `person_q.held_cites` on the subject as `filed` stages of the case file it mints (`world_q.filings`' admission and `_eff_speak`'s stage shape: reuse) — a case brought by a witness rests on his testimony | 2 · 04 §C.4 F6 (winning-band writes sanctioned) | (b) **reuse** (`held_cites`, `filings`, the stage shape) | (b) ~15 | (a) B27.28 item 5 (v12_part31_cont); (b) none; acquittal B27.01 | `walk2.py` P2 arms + `walk5.py`: forger-in-crime-world determined MORE often than clerk-in-no-crime-world (today 33 = 33) and than the innocent copyist accused without evidence (today 41 > 33); if the accused's identity still outweighs the filing (41 vs 38 today), that is the draw's leverage (H-301) — route to `resolution-diagnostic`, not here |
| BS-7 | J10 | Every computed sentence (an imposed `oblige`) must be pardonable by its bench and by a seat over it: `pardon`'s `domain` is detain/ban only, so both are refused | `loop/effects_governance.py::_eff_pardon` + `verb_table.yaml` pardon (`domain` gains the imposed `oblige`; a kind for the remitted sentence in `emits`) | 2 · verb row | **edit the owner** + data | ~8 + 2 data | none (G1: H-232 0 plan hits) | `walk3.py` (b): the Duke's `pardon` after the verdict closes the imposed edge; N: a SWORN (non-imposed) oblige is not pardoned; the convict's `release` still refused (A-37) |
| BS-7b | J10 FORMS | `pardon` must form on the restrained/sentenced, not on every referent (H-232) | `verb_table.yaml` pardon `referent_class` over a class stamped from detain/ban/imposed edges (`world_q.detainees_held` widened) | 2 | **data** + stamp (G1's falsifier: `referent_class: Detainee` held for detain) | ~5 | none | G1 `h_falsify.py` + a sentenced arm |
| BS-8 | J11, J13 | The convict must resent his judge; the community must remember WHOM: today the verdict claim names the judge and a tenure id, and `matter.determined` is judged as the judge's deed the convict approves of (+0.37) | carried: `epistemic.py::_hold_tenure_ends` -> `_public_edge_ends` + `person_q.PAIRED_KINDS` / `rosters.yaml: counterparty_kinds` (B27.03); then the fold's regard writes (B27.28) | 2 | carried as written | (B27.03 / B27.28) | **B27.03** (v12_part31: `test_every_witness_holds_a_claim_naming_the_convicted`); **B27.28** (loser's grudge, "wrong by the merits") — which needs BS-6 for merits to exist | `walk3.py` (d) + `walk4.py` M1/M2: after B27.03 every witness holds a claim naming the convict; the convict's regard of the judge FALLS with conviction; after BS-6 + B27.28 the judge's standing differs between convicting the guilty (evidence filed) and the innocent |
| BS-9 | J14 | The record must link the verdict to the crime: `case.opened` and `matter.determined` cite only their own act | `loop/resolve.py::_fold` (where an effect's Event takes its causes): let `_eff_open_case`'s Change name the occasioning Events of the claims it files (BS-6b; `world_q.occasioned_by`) and `_eff_determine`'s name the `case.opened` Event | 2 | **edit the owner** | ~12 | none | `walk3.py` (e): `matter.determined`'s chain reaches `record.forged` |
| note | J9 | Every computed sentence is the same 4-season service, forgery or killing alike (H-173) | content: the arrangement a charge kind is heard under (`open_case` derives none) | 2 data | Jordan's content (arrangement per crime kind) | — | B27.02 (band-mapped disposes) partly | — |
| note | J1 | No theft verb | ASSERTED; build only if Jordan wants theft in the slice | — | — | — | none | — |
| note | J7 | courts blind to era/regime/strife (`sigma.py:1683` constants) | O3 SC-07's spec (`world_q.strife_row`, ~25) — not repeated here | 2 | — | ~25 (O3) | none | O3's |

Dependency order: BS-1 (+1b) -> BS-2 (measure; term only if needed) -> BS-3 (independent of BS-1's owner; same occasion) -> BS-6 -> {BS-4,
BS-5} (the arrest/interrogation branch) -> BS-7 (+7b) -> B27.03 -> B27.28 (BS-8) -> BS-9.

**BS-1/BS-2 FALSIFIER, RUN (`falsify_bs.py`, in-memory patch of the `open_case` row; scratch only, the repo is untouched):**
| arm | crime world: the Duke's `open_case` (score, subject, rank) · his top act | honest control: the Duke | the King (knows nothing) |
|---|---|---|---|
| 0 shipped | (0.155, **himself**, 3) · top `determine` on the undocketed clerk 1.145 | (0.78, clerk, 2) | (0.38, the Duke, 2) in both worlds |
| 1 `referent_class: Disputant` (the duel's standing occasion, reused) | (-0.405, **the clerk**, 24) — formation fixed, score buried | none (no grievance, no case: correct) | none |
| 2 = 1 + `regard_sign: -1` | (**1.165, the clerk, 0**) — the Duke's TOP act, above `determine` 1.145 and `challenge` 1.13 | none | none |
| 3 = 2 + `counterparty: subject` | identical to 2 (the Disputant stamp already excludes self) | none | none |
So two data cells restore J3 at FORMS for a judge who witnessed the crime BESIDE the doer. They are NOT the whole fix: `disputes_held`
keeps "only a man beside him" (right for a duel, wrong for a case, which is opened from afar), and its docstring reserves `Disputant` for
`challenge`. The sufficient form is BS-1 as specified (a sibling stamp over `holds_dispute` without the co-location filter, self excluded)
plus BS-2's `regard_sign: -1`. The margin over `determine` is 0.02, and `determine` on an undocketed man is formed only to be refused
(G1, O3 SC-12's family): **BS-2b** — `determine` forms only on a matter the judge believes docketed (`decision/options.py`, a person-side
docket read, ~10 lines; carrier none; walk test `walk.py` W3: no `determine` offered on the undocketed clerk; with BS-1's case planted, it is).

## END-TO-END WALK TEST (the premise, run whole, once BS-1..BS-9 land)
- **World:** `walk.py::base` (crime arm and honest-record control; the Duke a witness-judge beside the forger, the King a judge who knows
  nothing; pursuits set) — and the repo's own `inquiry` scenario with `determine` in its verb set.
- **Command shape:** `PYTHONHASHSEED=0 python c_justice/fires.py 0 10` extended to 3 seasons (a docket convenes a season later), world seeds
  0-9, both arms; plus `inq.py SEED 4 det` for seeds 0-7.
- **Observables, in chain order, each with its control:**
  1. `case.opened` with subject = the forger, by a holder of a claim of the forgery, in >= half the crime-arm seeds; 0 in the control arm;
     0 cases with actor == subject in either (BS-1, 1b, 2). The King-only control opens none.
  2. the case file carries `filed` stages citing the forgery claim (BS-6) and `case.opened`'s causes reach `record.forged` (BS-9).
  3. a warrant naming the accused is FORMED for the bench seat, and `arrest` for its holder (BS-4); a case-borne prisoner can be interrogated (BS-5).
  4. `matter.determined` on the forger MORE often than on the clerk in the paired control seed (today 33 = 33 of 60) and than on an innocent
     accused without evidence; a Failure dismisses (B27.01).
  5. the sentence can be pardoned by its bench (BS-7) and `pardon` forms on the sentenced, not on rungs (BS-7b).
  6. every witness holds a claim naming the convict (B27.03); the convict's regard of his judge FALLS with conviction (today +0.37);
     a witness's regard of the convict falls further than the crime alone moved it; the judge's standing differs between a verdict on the
     guilty with evidence and on the innocent without (B27.28 after BS-6).
  7. inquiry scenario: `inquiry_answer` reads "named is the actor: yes" in more seeds than "no" (today: nobody named in 14 of 14 runs).
- **Run-happened checks:** non-empty logs; the kinds above counted; `World.content_hash()` equal on a same-seed re-run; the control arm's
  counts reported beside the treatment's, never alone.

## RECEIPT (12 lines)
1. Holds to J2 (crime done, seen, witnesses think less of the doer); FIRST BREAK J3 (accusing) at FORMS, INVERTED at FIRES.
2. J3: knowing of the crime removes the judge-witness's case on the doer at first deliberation (a case on HIMSELF instead: the class is
   stamped on out[0] only, H-277's cause); over a season 3/6 seeds vs 5/6 on the innocent clerk; every witness duels instead (18/18 vs 0).
3. Planted past J3: J8 FAILS at EXECUTES — the verdict ignores guilt (forger 33/60 = no-crime clerk 33/60; innocent copyist 41/60);
   `evidence_from: ledger` insufficient (unchanged); PROXY one filed witness claim 33 -> 38 (machinery works, nothing files in play).
4. J4 inquiry on the suspect INVERTED (-0.77 vs +0.42); J5 no warrant/arrest formed on an accused; J6 a case-borne charge cannot be interrogated.
5. J9 every sentence = 4 seasons' service; J10 no seat can pardon it; J11 the convict (guilty or innocent) warms to his judge (+0.37);
   J13 the community's claim names the judge, never the convict; J14 no causes[] link from verdict to crime.
6. Falsifier: two data cells on `open_case` (Disputant class + regard_sign -1) make the case the witness-judge's top act (1.165, rank 0).
7. Carried: B27.01, B27.03, B27.28, B25.10/.11, B44.05/B47.07. Uncarried: BS-1/1b/2/2b/3/5/6b/7/7b/9. No L1 amendment; no needs_jordan.

Skill friction (one line): `fight` cannot be folded at a pinned band (`_eff_kill` needs a `wound_state`), so the killing was drawn and the act id searched (5th id); and `--log` prints nothing for `headless --world`, so the inquiry scenario was read through `scenarios.run`.
