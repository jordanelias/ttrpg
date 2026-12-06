# C-JUSTICE — flagship chain premise check: CRIME → JUSTICE → MEMORY

Agent C-JUSTICE. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_justice/.
Method: premise-check SKILL (STEP 0 → 7), followed literally. O below is written BEFORE opening notes or code for this chain.
Caveat (as C-SUCC / C-FEUD): the caller's prompt already named code facts (9,088/9,108 anonymous told claims; H-277 the King's case
against himself; 82 inquiries → 1 trail item; notice_arm off; H-317; G1 custody; B25.10 confession; 32/60 determined; speak 0;
legal_trial imprisons / tribunal bans; pardon never offered; no alignment on arrest/capture/pardon/interrogate). O is written from
the WORDS; those facts are claims to RE-RUN, not O.
Status: IN PROGRESS — written incrementally.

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
- `fires.py 0 6` (tiny crime world, 1 season, shipped chooser, 6 world seeds x 2 arms) — see the FIRES row of J3 below.

## STEP 5 — THE LINK TABLE (season-loop scale; no module owns a trial). O = STEP 2; N = STEP 2b; C = observed.
| # | link | ordinary reading (O) | notes (N) | code owner | RUN (command · seed · seasons · control · observed) | verdict (depth) · cause | genre-surprise |
|---|---|---|---|---|---|---|---|
| J1 | the crime | one authored covert deed with a trace | forge/fight/sabotage/defy; no theft verb | `_eff_forge` :1046; `_eff_kill`; defy row | walk.py W1: `forge` -> `record.forged`, causes [the act], mints `rec:crime` into the forger's hand; walk4 K1: drawn `fight` (5th id) -> `person.died`; B1: `evade / defy` -> `compliance.withheld`. Realm s2x1: 8 covert deeds in one season (forged 3, cover 4, a duel death 1). THEFT: grep steal/theft 0 hits, no verb | **FOLLOWS** (EXECUTES, FIRES) for forgery/killing/breach; **ASSERTED** for theft | N (theft absent: [GENRE] note) |
| J2 | the knowledge | the co-present witness knows who did it; the absent do not; a told account names its teller | co-location; notice off; anonymous reach | `_ch_co_located` :395; `loop/witness.py:893-920` | W2: the three co-present (Duke, copyist, p_other) hold firsthand `record.forged` claims whose SUBJECT is the forger (and the sheet); the absent King holds none (control holds). The forger's own claim carries `doer`; witnesses' carry `doer=None` (the subject carries the hand). Killing: Duke + p_other hold `person.died` on killer and victim. Realm s2x1: every covert kind that occurred had holders (1-14 per kind; per-deed attribution not isolated). Told-by: O4/V4 9,088 of 9,108 told claims name no teller (cited, CONFIRMED by V4, not re-run) | **FOLLOWS** for eyewitnesses (EXECUTES, FIRES); **DEPARTS** for "told, knowing who said so" (known limit, O4 P2) · COMPOSITION. Victim: knows only if present (no victim channel) — NARROWED [GENRE] | N (eyewitness) / Y (anonymous rumour) |
| J3 | reporting / accusing | a knower may report or accuse; knowing of a crime makes accusing MORE likely; a case names accuser, accused, charge | no accuse verb; open_case remit:determine (H-52); petition to the addressee (H-280); H-277 self-case | `own_referents_of_class` :5610 (reads `out[0]` only); `stance_term` :85; `subject_is_opponent` :665 | **W3 FORMS, crime vs honest control, same world:** the judge-witness Duke is offered `open_case` on the clerk ONLY IN THE CONTROL (score 0.78, rank 2/40); in the crime arm never — there his first question is his own `seen` claim, so `open_case` forms on HIMSELF (dbg_oc: classes `(p_high, Person)`), the H-277 mechanism. The crime instead tops his list with `determine` on the undocketed clerk (1.145, rank 0/36; refused at the fold, G1's unexplained "judges try men nobody accused") and `challenge` (a duel, 1.13, rank 0/37). Commoner witness p_low: no case-opening verb; `petition` (addressed to the clerk himself) falls from +0.31 to -0.875 (rank 17/25 -> 20/26). Control holds: the King (knows nothing) is offered the same set at the same scores in both arms. **inquiry scenario (shipped, 6 seeds x 4 seasons):** a case is opened on the forger in 6/6 seeds and on innocents 9 times (bench members, the investigator, the holder; 2 self-cases admitted); the opener held a claim of the forgery in 2 seeds (0, 3). **Realm s2x1:** 0 `open_case`, 0 petitions about a doer, docket empty; on doers: `determine` x2 refused (undocketed), `speak` x3 unheard. G1: realm s1x2 only case = the King's self-case (cited) | **FAILS at FORMS — FIRST BREAK** · INVERTED (knowing of the crime REMOVES the case against the doer and LOWERS the petition) + COMPOSITION (whom a judge can charge is set by which question heads his attention, not by what he knows) | **Y** |
| J4 | the inquiry | the suspected crime is investigated; better inquiry finds more; found leads followed | trail + finding_terms; O==S ruled; H-317; scenario goal = deed_doers | `find_trail`; `attention_key` :5848 | W3: after the crime, `reconstruct`/`surveil`/`interview` ON THE FORGER fall from +0.42/+0.445/+0.40 (control) to -0.765/-0.74/-0.785 (H-337 polarity: suspicion makes investigating the suspect LESS likely). inquiry scenario: the investigator's `reconstruct` on the forger reached `conclusion.reached` and an inferred `record.forged` claim in seeds 0 and 3; no `concluded:` claim (H-497, known). O3 FW-02: 82 inquiries / 1 trail item vs 12 covert deeds; H-317 2 of 20 (cited) | **INVERTED at FORMS** (on the suspect) · BEHAVIOUR (H-337 sign); **HOLDS at EXECUTES** (p1_A2 S2a, cited); aimless at FIRES (O3, cited) | **Y** |
| J5 | arrest / custody | the accused is seized and held for trial; custody ends | warrant -> arrest; no term; pardon only exit | `_eff_arrest`; detain Tenure | walk3 (c): warrant + arrest of the case-named clerk EXECUTE (pinned); **FORMS after the case is docketed:** neither the Duke (bench) nor the King is offered `issue` (a warrant) or `arrest` naming the accused (verbs offered on him: challenge, determine, pardon, raze, speak, tell ... ). G1: FIRES 0 detain in 2 seeds; no term (cited) | **HOLDS at EXECUTES; ASSERTED at FORMS for "arrest OF THE ACCUSED"** (no case->warrant hand-off) · COMPOSITION | Y |
| J6 | interrogation | the held accused is questioned; a confession bears on the verdict | needs custody + a docketed PETITION; writes []; B25.10 | `_req_interrogate` :624 | walk3 (c): the case-named prisoner (docketed by `open_case`, petition None) -> `interrogation.refused` for the bench Duke AND the custodian King. G1: with a planted petition, a confession changes no verdict (18/12 x 3 arms, cited) | **FAILS at EXECUTES on a case-borne charge** (new) · COMPOSITION (the case route and the interrogation route never meet); confession inert (known, B25.10) | Y |
| J7 | the trial | the case is heard by a judge on its charge and evidence | determine via the proceeding; computed case -> arbitration, oblige; exhibits only from a citing speech | `_eff_determine` :578; `proceeding_input` :1933; `_exhibits_of` :803 | walk2 P0 (PLANTED case, Duke on the forger): `case.opened`, case file holds 3 default stages, no charge, no evidence; P1 pinned bands: Failure -> `matter.undetermined` (item stays), Partial/Success/Overwhelming -> `matter.determined` + imposed `oblige` to off_duke. Realm: speak 0 heard (O3/V4, cited); inquiry `det` arm (8 seeds x 4): 44 `determine` attempts, 38 refused (on a settlement 15, Records 14, undocketed persons), 6 heard -> 6 `matter.undetermined` (3 forger, 3 innocents), 0 determined | **HOLDS at EXECUTES (planted); UNREACHED at FIRES** (no case on a doer) | N at EXECUTES |
| J8 | proved / disproved | the verdict follows the evidence; the guilty is convicted more often than the innocent; acquittal exists | evidence_from case_file (H-667); no acquittal (H-162) | proceeding -> band | **walk2 P2 + walk3 (a), determine DRAWN, n=60/arm, same act ids:** forger accused in the crime world **33/60** determined = clerk accused in the no-crime world **33/60**, IDENTICAL first roll record (pool 10, ob 4.8, leverage 0.367, net 6.106); the INNOCENT copyist accused, crime world **41/60** = no-crime world **41/60**; King (knows nothing) judging the forger 26/60. **walk6 (data rung):** `evidence_from: ledger` -> the same 33/33/41 (insufficient, measured). **walk5 (PROXY):** one witness's claim FILED by a citing speech -> 38/60 (vs 33): the machinery reads filed evidence, but even then the innocent (41, no evidence) is convicted more than the cited forger (38). No acquittal: Failure leaves him docketed | **FAILS at EXECUTES — the verdict does not read whether he did it** (a draw on the accused's identity) · COMPOSITION (nothing files evidence in computed play) + known limit (no acquittal, B27.01) | **Y** |
| J9 | punishment | a conviction is punished in proportion (fine, prison, exile, death) | oblige term 4 (H-173 sentence == job); detain/ban only under a seeded arrangement | `_eff_determine`; `Tenure.imposed` | walk3 (b): Success -> one imposed `oblige` to the judge's seat, `Term(matures_at=5)` (4 seasons' service); G1: detain/ban only on a hand-planted arrangement (cited) | **NARROWED** (a sentence exists and binds; every computed sentence is the same 4-season service, for forgery or killing alike) · WORD/[GENRE] | Y |
| J10 | pardon | a ruler/judge may pardon instead; the sentence lifts | pardon closes detain/ban (domain); H-232 forms on wrong referents | `_eff_pardon` :436; `_req_release` :512 (A-37) | walk3 (b): after the computed sentence, `pardon` by the sentencing Duke -> `pardon.refused`; by the King -> `pardon.refused`; the convict's `release` -> `release.refused` (A-37, correct); the sentence edge unchanged | **FAILS at EXECUTES for every computed sentence** (pardon's domain omits the imposed oblige every computed verdict opens) · BEHAVIOUR; INERT at FORMS (H-232, G1, cited) | **Y** |
| J11 | memory — the accused | the convict resents his judge (and accuser) | B27.28 fold (loser -brute -wrong, grudge), B27.03 | `regard_parts` :891 <- `deeds_judged` :113 | walk3 (d): the convict's judged regard of his judge **rises** with the verdict: no case -0.1125 -> undetermined +0.0775 -> convicted **+0.2575**; grievance unchanged 0.66; no stance row written anywhere. walk4 M2: the INNOCENT copyist convicted regards his judge at the same +0.2575 | **INVERTED** (EXECUTES) · COMPOSITION (`matter.determined` is judged by its alignment cell, as a deed of the judge the convict approves of; nothing writes the injury) — known limit, carried (B27.03, B27.28) | **Y** |
| J12 | memory — the accuser | the accuser is satisfied / aggrieved | — | as J11 | No separate accuser exists in computed play (no accuse act; J3). Here the accuser IS the judge: judge -> accused -0.3925 -> -0.4018 (convicted): unmoved by the verdict | **UNREACHED** (no accuser) / judge-as-accuser: no memory of the outcome · ASSERTED | Y |
| J13 | memory — the community | the convict's standing falls among those who know; a just verdict raises the court, an unjust one lowers it | B27.03: "a sentence is witnessed as done to someone" (NOT BUILT) | `claim_subjects` :110; `_hold_tenure_ends` :93 | walk4 M1: all five persons (the absent King included) hold `matter.determined` claims whose subjects are the JUDGE and the sentence's tenure id — **no ledger names the convict**; walk3 (d): witness/bystander regard of the convict -0.3925 before and after conviction (it fell from witnessing the crime, W2b, not from the verdict); the absent King 0.0. walk4 M2: the judge's judged regard rises +0.18 alike for convicting the forger or the innocent copyist | **DEPARTS** (EXECUTES) — the community remembers THAT the judge ruled, not WHOM · known limit confirmed, carried (B27.03 names exactly this) | **Y** |
| J14 | the record | the log tells crime -> knowledge -> accusation -> trial -> verdict -> punishment, linked by causes[] | causes[] = the causing act | `loop/resolve.py::_fold` | walk2 P0 / walk3 (e): `case.opened` causes = [the open_case act]; `matter.determined` causes = [the determine act]; the events citing the forgery are only `scar.taken` and `claim.deposited` — nothing in the justice chain cites the crime, a witness or a claim (even with the case brought by a witness of it) | **DEPARTS** · E10 (the story cannot be read off the log) | Y |

### First break and the breaks after planting past it
- **FIRST BREAK: J3 (reporting/accusing) at FORMS.** The crime happens and is seen (J1, J2 FOLLOW), and the witnesses even think less of
  the forger (W2b: judged regard -0.39 vs +0.20 for an honest record; grievance 1.22 vs 0). But knowing of the crime removes, rather than
  raises, the act that would bring it to a judge: the judge-witness is offered a case on the forger only in the world where he did nothing,
  and is offered a case on himself in the world where he did (the Person class is stamped on the first question only, which was the Duke's
  own sighting); the commoner witness has no accusing act and his petition score falls. At FIRES: 0 cases against a doer (realm s2x1),
  the King's self-case (G1 s1x2), cases opened blind in the 6-person inquiry world (6 on the forger, 9 on innocents, 2 of 6 openers knowing).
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
**FIRES (realm seed 2, one season):** *Three men forged sheets, four took false identities and one died in a duel, each seen by someone.
Nobody accused anybody. Two church judges tried to rule on a man nobody had charged and were turned away; three speeches about wrongdoers
went unheard. The docket stayed empty.*
