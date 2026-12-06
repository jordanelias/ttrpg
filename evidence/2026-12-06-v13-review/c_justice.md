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
