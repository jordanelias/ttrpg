# C-FEUD — flagship chain premise check: FEUD / DUEL

Agent C-FEUD. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_feud/.
Method: premise-check SKILL (STEP 0 → 7). O below is written BEFORE opening notes or code for this chain
(caveat, as C-SUCC: the caller's prompt already named code facts — H-337 grudge polarity, learned regard 25-65x smaller, challenge
accepted twice, stakes all 'blood', 0/66 accept scorings with risk, mirror 52/48, wound 8 claims / yield 1 witness, reverse dispute,
0 stance rows move — so O is not perfectly blind; it is written from the words, and those facts are treated as claims to RE-RUN, not as O).
Status: COMPLETE (R5 arm P appended last).

## STEP 0 — FRAME
PREMISE (verbatim, the caller's sentence): *"When one person insults, wrongs or humiliates another, the wronged remembers; he may
answer with words, a challenge to a duel, a plot or violence; the duel is fought and one side yields or falls; the people who saw it
take sides; the quarrel is settled, or it passes to kin and friends and comes back."*
Scope: SLICE named by the caller — entry link = the wrong (insult / wrong / humiliation act); exit link = the quarrel settled, or
inherited by kin and friends and returning, plus the narrative record. Two scales: season loop (engine/season) and module
(modules/combat, the duel's resolution).

## STEP 1 — CHAIN (links, in play order; provisional dependencies in [ ])
| # | link (plain sentence) | deps |
|---|---|---|
| L1 | THE WRONG: one person performs an act that insults, wrongs (harms, cheats, betrays) or humiliates another, as one authored event | — |
| L2 | WHAT THE WRONG WRITES: the act leaves a grievance in the wronged (a remembered injury naming the wrongdoer), lowers his regard for the wrongdoer, and is known to those who saw it | L1 |
| L3 | MEMORY: the wronged REMEMBERS — the grievance persists across seasons (fades slowly, or not at all for a grave wrong), and is proportional to the wrong (humiliation in public > slight in private) | L2 |
| L4 | THE CHOICE TO ANSWER: the wronged's decision layer offers him answers — words (a retort, demand for apology), a challenge to a duel, a plot, violence — and picks among them by what he values and the size of the grievance; no grievance → no answer | L3 |
| L5 | THE CHALLENGE: a challenge is one act addressed to the wrongdoer, with stakes (first blood, yield, death) | L4 |
| L6 | ACCEPT / REFUSE: the challenged decides to accept or refuse; his choice weighs his own risk (the challenger's skill vs his) and the cost of refusal (shame, lost standing); refusing is visible and costs | L5 |
| L7 | THE DUEL: the duel is fought between the two, by their skill, arms and armour; better fighter wins more often; mirror ~50/50 | L6 |
| L8 | THE OUTCOME: one side yields or falls (wounded, killed); the stakes chosen bound the outcome (first blood stops at a wound, death may kill); the result is known — to the two, and to those who saw it | L7 |
| L9 | THE WITNESSES TAKE SIDES: those who saw the duel move — regard toward victor/loser, honour/standing of each changes; some side with the winner, some with the loser (kin of the loser especially) | L8 |
| L10 | SETTLEMENT: the duel (or an apology, a pardon, a forgiveness, a payment) settles the quarrel — the grievance closes; the loser does not re-challenge at once; the winner has no fresh grievance to answer | L8 |
| L11 | INHERITANCE: if not settled (or if the wronged dies), the quarrel passes to his kin and friends — they take up his grievance against the wrongdoer | L8 L10 |
| L12 | RETURN (REVENGE): the inheritors answer in their turn (challenge, plot, violence) — the feud comes back | L11 L4 |
| L13 | RECORD: the Event log tells the story with causes[]: X insulted Y; Y remembered; Y challenged X; X accepted; they fought; X yielded; the crowd turned on X; the matter closed / Y's brother took it up | all |

## STEP 2 — ORDINARY ACCOUNT (O), written from the words before reading notes or code
| # | O predicted (E-classes that apply) |
|---|---|
| L1 | E2: one event, an author (wrongdoer), a target (wronged), a time, a trace. E3: insult (words), wrong (a harmful/cheating/betraying deed), humiliation (an insult before witnesses / a defeat shown) are three nameable acts or one act with a severity. E4: the decision layer OFFERS an insult to someone with low regard / rivalry (a CK-style AI insults rivals) [GENRE for "offered"]. E9: no wrong → nothing downstream |
| L2 | E4 direction: the wronged's regard for the wrongdoer FALLS (never rises), and a grievance naming the wrongdoer is written in the wronged. Proportion: humiliation > insult > slight; a wrong witnessed by many is known to many. E10: the witnesses' beliefs record it. E8: the insulter loses something (regard of witnesses, honour) [GENRE] |
| L3 | E6: the grievance persists across seasons; fades slowly; a grave wrong (killing kin) does not fade for years [GENRE: CK "never forgive"]. E4: its size is proportional to the wrong and is the SAME size wherever it is read (the decision layer reads what was written, not a much smaller copy). E11: a kindness raises regard; a wrong lowers it — opposite polarity |
| L4 | E4: the bigger the grievance, the more likely an answer; E9: zero grievance → no hostile answer is ever chosen toward that person. The choice between words / challenge / plot / violence depends on who the wronged IS (a proud swordsman challenges; a schemer plots; a weak man retorts or bides his time) and on the relative strength (a weak man does not challenge a champion). E5: the wrongdoer can refuse a demand. All four answers are OFFERED to the wronged |
| L5 | E1: anyone can challenge anyone of comparable standing [GENRE: honour cultures restrict duels to peers]. E2: one act; author, addressee, stakes. E3: the stakes are chosen by the challenger (and maybe negotiated): first blood / yield / death — at least two levels |
| L6 | E4: the challenged's willingness falls as the challenger's advantage rises (a weak man refuses a champion) and rises with the shame of refusing. E5: refusal is possible, visible, and costs (honour, regard of witnesses). E2: one act per challenge — accepted once. E9: a challenge already accepted cannot be accepted again |
| L7 | E4: skill, arms, armour, wounds decide; better fighter wins more; E12 mirror ~50/50 and flips on swap; same seed → same duel |
| L8 | E4: yield ends it without death; a fall is a wound or death; the stakes cap it (first blood stops at the first wound). E10: the result is in the record; everyone who watched learns both the wound AND the yield (the same audience for both). E9: a yielded loser is not killed after yielding [GENRE]. E11: winning ≠ losing in effect |
| L9 | E3: "the people who saw it" = the witnesses (those present). E4: their regard/standing judgement of victor rises, of loser falls (or the crowd sides with the wronged party if the duel was just); kin/friends of the loser side with him. Some regard row MOVES for witnesses. E10 traceable |
| L10 | E4: a duel fought to its stakes SETTLES: the grievance closes (or shrinks); the loser cannot immediately re-challenge over the same wrong; the winner has no NEW grievance. E11: forgiveness / pardon / apology also close a grievance, without fighting. E7: a settled quarrel stays settled unless a new wrong. E12: no loop where every duel spawns the next |
| L11 | E3: "kin and friends" = family (by blood/marriage) and those with high regard for the wronged. E4: when the wronged dies (or loses and the quarrel is unsettled) his kin/friends acquire a grievance toward the wrongdoer, proportional to closeness. [GENRE: CK blood feuds pass to heirs] |
| L12 | E4: the inheritors answer (challenge / plot / violence) — the feud returns, generations later in some cases; E6 slower than the first answer; E12 not every season forever: there is an exit (settlement, reconciliation, extinction of a line) |
| L13 | E10: each step is an Event with causes[] linking the answer to the wrong, the duel to the challenge, the side-taking to the duel, the revenge to the inherited grievance; a player can read the feud as a story |

## STEP 2b — THE NOTES IN AGGREGATE (N), read after O was written
Sources opened: `verb_table.yaml` rows challenge/accept/fight/forgive/pardon/conspire/speak/argue/utter (+ notes); `queries/person_q.py`
`held_against`, `deeds_judged`, `holds_dispute`, `_deed_grievance`, `grievance_against`, `deed_term`, `deed_steps`, `_bond`, `is_deed`,
`BOND_STEM`/`room_as_held`; `rosters.yaml` `violence_contexts`, `opposed_without_prize`, `relation_grounds`; hole rows H-337, H-338, H-255,
H-264, H-346, H-340, H-577, H-240, H-342; ED-IN-0336, ED-IN-0337; HANDOFF_PC row "CP-T03-06 the survivor's grudge" + its proposal
`proposals/2026-11-24-b15-14-survivors-grudge.md` (PROPOSED); plan rows B28.05/.06/.07 (`workplans/valoria_master_workplan_v12_part35.md`),
B98.15 (`..._part44.md`); evidence p1_A3 PC-1..3/XS-1, o5 PC-08..PC-33/DEC-01/02, o4 D3/D6/M5, g2 R-POL/R-FADE.
N in plain words (latest ruling wins):
- THE WRONG. No verb is named insult, slight, humiliate, betray, mock or shame (grep: 0 code hits for insult/affront/slander/defam/revenge/
  vendetta). A "wrong" is ANY deed claim `(doer, <kind>, True)` (`is_deed`: an emitted, non-refusal kind) whose kind's alignment cells point
  against the holder's projected pursuits (`deed_steps` < 0). Unpaired kinds are judged by the holder's pursuits alone (counterparty arm at
  control, H-474); paired kinds (person.died, body.changed...) by `lean · _bond(patient)`, `_bond` reading the STORED stance toward the patient.
  "Betrayal" is a band (`betrayal_band` 2.0) on `grievance_against` that lifts the duty decline between officers of one faction (B21d.05).
- WHAT IT WRITES. WITNESS deposits deed claims; `tell` copies them. No act writes a stance row except `march` (toward a faction) and
  `forgive` (removal) (H-338). regard = stored rows + 0.5·judged + 0.5·told + heritage (caste estimate, not inheritance).
- MEMORY. Grievance reads STORED confidence ("no fade is decided here", CR-83); stance rows never fade by ruling (#453 R-9(a), cited in
  `forgive`'s writes_note: "a grudge ends by its holder's act, never by MATTER"). g2: the deed half of regard never fades either.
- THE ANSWER. `challenge` forms only on a `Disputant` referent (`disputes_held` over `holds_dispute`, "the deed half above zero"); listed in
  `opposed_without_prize` so a grievance RAISES its score (ED-IN-0336, cited there as "RULED: a duel settles a dispute"). `conspire` (plot,
  Target class, regard_sign -1). `fight` is gated by `violence_contexts` war/crime/defence (ED-IN-0337: rare in civil society; `duel` removed
  from fight's line: a duel is accept's). Words: `speak` contests "a matter", `argue` "a proposition"; no verb is a retort, demand or apology.
- CHALLENGE. A standing Record {terms, to, stakes, challenger}; `stakes` only from a payload: a computed challenge carries none, fought at
  `blood` (CR-87). B28.06 (plan) adds a stakes choice, a draw, and "reads as declined" when unanswered.
- ACCEPT. Forms on a held challenge addressed to the acceptor; `risk_term` ships 0 (`risk_gain` 0; B98.15 flips it).
- DUEL. The module (`combat.fight`) under the Record's terms; `blood` stops at the first wound; yield rides `surrender` (H-98).
- OUTCOME. Felled / Wounded / Untouched bands; `duel.yielded` earned by the yielder alone; `Event.ending` names (pid, felled|yielded|prevailed|
  undecided). H-577: a spared felling reads undecided for both.
- SIDES. `_scar_witnesses` reads the verb's alignment, not the result. B15.14 (PROPOSED): a survivor's grudge reads 0 in 8/12 survivors.
- SETTLEMENT. ED-IN-0336 (hedged direction): a duel is "a martial means to resolve a dispute that cannot be otherwise solved". B28.07 (plan):
  a fought challenge is spent. B28.05 (plan): forgiveness becomes a drawn mark the grievance reader honours; today `forgive` removes stance
  rows only, which a deed grievance does not have. `pardon` ends a detention or a ban (remit:determine), not a quarrel.
- KIN AND FRIENDS. `bond:<ground>` claims (kin, oath, service, patronage, rivalry, feud) are seeded at build; "nothing reads a ground as a
  rule (kin is no eligibility)"; only `rivalry` is read (teller_weight). `sworn_bond` (an oath to the victim's seat) ships 0.0.
- RECORD. Events carry causes[]; harness chronicle reads person.died / body.changed / field.* as terminals.
Disagreements inside N: (a) `challenge.writes_note` says "in computed play a challenge mints and no `accept` forms on it" (R-05 residue) —
p1_A3/o5 observed accepts FIRE: the note is stale (STALE-PROSE, run below). (b) rosters.yaml calls "a duel settles a dispute" RULED; the
ledger row it cites (ED-IN-0336) records it as a HEDGED direction. Either way the intent is settlement; no ruling says a duel must NOT settle.

## STEP 3/4 — OWNERS AND RUNS (appended as each run lands)
Fixture for every hand-built run: `probes.tiny_world` (test fixture, not canon): A = p_mid (wrongdoer), B = p_low (wronged), C = p_other
(bystander, same hearth Hh), D = p_high (elsewhere, settlement S). Driver recipe = `test_pc10b_challenge_record.py::_world/_run` + `d.witness`
(`test_sc_hearing_admission.py`). Scripts and raw outputs: /tmp/claude-0/s/820534643000/scratchpad/c_feud/ (lib.py, r*.py, r*.out).
Machine load average 60 on 4 cores during the runs (other agents): no `build_realm` run was started; realm figures are cited from p1_A3/o5
(their numbers, labelled), and the two `o5` facts re-confirmed here are re-confirmed on tiny_world, not the realm.

### R1 — L1/L2/L3: a violent wrong (A `fight`s B, hand-built, real fold + WITNESS); B, C, D swept over the 15 single pursuits
`python c_feud/r1_wrong.py` (15 arms, one act each, act id wr{i}); control = the same readings before the act (all False).
- Victim B survived in 13/15 arms. B held a dispute with A (`person_q.holds_dispute`) in **0 of 13**; regard parts toward A all 0.0 in all 13.
  Bystander C (same temperament) held one in 1/15 (honour, where B died); D (elsewhere, holds only `body.changed`) 0/15.
- +40 seasons (`w.tick += 40`, no MATTER): every grievance and regard reading identical to tick 0 (C/honour 0.314 -> 0.314). Grievance and
  the deed half of regard do not fade (known limit confirmed: `_deed_grievance` docstring "no fade is decided here"; g2 R-FADE; H-341).
### R1b — L2, why: `python c_feud/r1b_blame.py 20` (all three at pursuits {justice: 3}, which condemns fight.declared -0.38 and body.changed -0.29)
- Both survived 11/20; attacker A died 6/20, B 3/20. With both alive and A also wounded (10): **B disputes A 0/10; A disputes B (his victim)
  10/10; C disputes B (the victim) 10/10, C disputes A 0/10 (2/12 overall).** With A untouched and both alive (1): B disputes A 1/1.
- Cause, read at the owners and confirmed in the ledgers: (i) `fight.declared` writes nothing, so `epistemic.claim_subjects`
  (epistemic.py:219-220, "AND WHAT THE ACT NAMED ... IT REPLACES THE ACTOR") deposits it about the act's referent: every ledger holds
  `(p_low, fight.declared, True)` (B 11/11, C 14/14 where A lived); `person_q.attributed_deeds` (:342-359) reads an unpaired kind's
  subject as its DOER (H-192 (a)), so the VICTIM is the one who "declared the fight", to himself, to his attacker and to the bystander.
  (ii) The wound: ONE `seen` claim per (witness, event), anchored on "the changed thing" (witness.py:1083-1098) = the first change, the
  attacker's own body when both are hit (B's seen claims: `(p_mid, who=p_mid)` 10/11, `(p_low, who=p_mid)` 1/11), so `deed_doer` (:488)
  pairs no doer to B's `(p_low, body.changed)` and the paired deed scores nothing. H-192 (a) records the general limit ("a single-emitter
  kind's patient is judged as its doer (a rung under transfer.made, a give receiver)"); the feud consequence (victim blamed 10/10) is
  named nowhere I found (register grep for fight.declared/declared+subject: none; B15.14 PROPOSED covers (ii) only, "no doer attributed").

### R2 — L4: the choice to answer (`c_feud/r2_answer.py`, `r2b_answer.py`, `r2c_plot.py`)
PLANTED PAST L2 (labelled PROXY): B holds `(A, fight.declared, True)` firsthand (the shape `test_b11a_duel_reach._grievance` plants), pursuits
{justice: 3}. Every Candidate B forms over every question he is asked, with `choose.score_terms` (pursuit, stance, fit, aim, risk, duty).
- Control (no deed): 0 questions, 0 candidates. Learned grievance only: dispute True, regard (stored 0, judged -0.45); B forms 21 candidates,
  **`challenge` on A rank 1 (0.99 = pursuit 0.09 + stance 0.90), `speak` on A rank 2 (0.90 = stance 0.90)**: the challenge beats words by
  a pursuit term of 0.09. Plus stored grudge row (A, -4, 1): challenge 8.99, speak 8.90 (stance 8.90 on both): the stored row is 9x the learned
  half here (o4's 25-65x is the realm's figure, theirs).
- **Relative strength is not an input**: B at End 1/Str 1 vs A at End 6/Str 6 scores challenge 8.99, identical to the even arm; risk 0.0,
  fit/aim/duty 0.0 in every scoring (risk_gain ships 0; o5 DEC-01's 66/66 is the accept side, theirs).
- Plot: `conspire` formed **0** times on A, including with A seated (off_dicastery), B's `legitimacy(A)` -4.9, `plot_targets(B) = (A,)` and a
  third man known (C, via a `bond:oath` claim). Cause not isolated within budget; by construction a plot's occasion is a SEAT-HOLDER read
  below 0 (`world_q.plot_targets` docstring), never a private wrongdoer. NOT OBSERVED at FORMS on this fixture.
- Violence: `fight` formed 0 times on A (violence-context decline, ED-IN-0337 deliberate, H-264 known). The `defence` context
  (`options._defence_context`: "he saw r do to him ... a deed of a kind a violent row emits") reads `attackers_of`, which needs the doer
  pairing R1b shows missing: after a REAL attack with both wounded (r2b, 7 trials both alive), **B's `attackers_of` = () in 7/7, B forms only
  `speak` on A (no challenge, no fight); the ATTACKER A forms `challenge` + `speak` on his victim B in 7/7.**

### R3 — L5-L10 (`c_feud/r3_duel.py 10`), L2 planted past (B: planted deed of A + stored row (A,-4,1); all four at {justice: 3}; End 4/Str 4 both)
- L5 CHALLENGE EXECUTES: `challenge.issued`; Record `{'terms': 'p_mid', 'to': ['p_mid'], 'stakes': None, 'challenger': 'p_low'}` (stakes None for a
  payload with no `stakes`, as every computed challenge: o5's 11/11 realm Records, theirs). `challenge.issued` claims anchor on the challenger
  (writes the Record, so `claim_subjects` keeps the actor): held by B, A and C. The Record reaches A (`challenges_heard(A) = ('rec:ch0',)`)
  with no `give`: `challenge.writes_note`'s "no `accept` forms on it" is STALE (accept forms below; p1_A3/o5 saw it fire).
- L6 ACCEPT FORMS but is not chosen: A's `accept` scores -0.81 (pursuit -0.90, stance +0.09), rank 76 of ~77 candidates (A's top: `utter` 0.51).
  **Identical in all four arms: even, A End 1 vs B End 6, A End 6 vs B End 1, A at body 200/1000** (risk 0.0, fit/aim/duty 0.0): the danger
  to the acceptor and the shame of refusing are both absent from the choice (o5 DEC-01 re-confirmed on tiny_world). Refusing costs nothing:
  no event, no claim, no regard move (nothing reads an unanswered Record; B28.06 plans "reads as declined").
- L7 THE DUEL (hand-built accept, n=10, equal sides): B prevailed/A yielded 4, A prevailed/B yielded 2, `undecided` for both 4 (each of the 4
  had a `body.changed`: at `blood` a first wound with no yield is recorded as nobody's win, H-577's shape at duel scale). Module mirror
  52/48 at n=300 and monotone in endurance/skill/kit is p1_A3's (theirs, not re-run: load).
- L8 WHO KNEW: `body.changed` held by all four incl. D in the settlement (10/10); `duel.yielded` held by the three in the room only (6/6
  yields), D 0. `accept.declared` is deposited about the RECORD (`rec:chN`, 10/10): no person is the doer of having accepted.
- L9 SIDES: witness regard toward victor/loser moved in 3/10 (C's judged regard of A only), D's in 0/10; stance rows of C and D: 0 new in 10/10.
- L10 SETTLEMENT FAILS: disputes (B->A, A->B) before (True, False), after (True, False) in **10/10, whoever won**; `challenges_heard(A)` still lists
  the fought Record 10/10; A forms `accept` on it again 10/10; a second hand-built accept of the SAME Record resolves into a second duel 10/10
  (one of them killed a man); B forms a fresh `challenge` on A 10/10. `forgive` forms on A for B (the stored row) at -8.9, near last (H-340).
  (o5's "reverse dispute" A->B is NOT reproduced at {justice: 3}: it is temperament-dependent — whether the challenged's pursuits condemn
  `challenge.issued` — so it is not claimed here.)

### R4 — L9 values, L11, L12 (`c_feud/r4_kin.py 10`): a duel to the DEATH (challenge payload `stakes: death`), B weak (End 1 vs A End 6)
Arms: k0 control (no bond); k1 C (present) and D (absent, settlement) each hold a `bond:kin` claim of B; k2 = k1 + a stored love row (B, +5, 1).
- Stakes honoured when supplied: B died 9/10 in every arm (the `death` payload reaches the module: `combat_input` reads the Record's stakes).
- **Kinship changes nothing**: C (present) holds a dispute with the killer in 9/9 in ALL THREE arms; regard part judged -0.18 in k0 and k1
  (identical: `bond:kin` is read by no grievance or regard owner, as `rosters.yaml: relation_grounds` says: "nothing reads a ground as a rule"),
  -0.216 in k2 (the love row enters only through `_bond`'s stored-stance factor: +20%).
- **Absent kin learns nothing**: D holds no `person.died` claim of B in 9/9 (k1, k2 included), no dispute, regard 0.0.
- L12 COMES BACK, for whoever stood in the room: C forms `challenge` + `speak` on the killer 9/9 in every arm, the stranger (k0) exactly as
  the kinsman (k1). The quarrel passes to WITNESSES, not to kin and friends.
- L9 sides (from R3 + R4): only the judged half of a present witness's regard moves (R3 3/10 yield duels; R4 9/9 deaths, -0.18); no stance row,
  no standing, no regard toward the VICTOR as victor (the yield is valued 0 on all seven axes: `align_kind('duel.yielded', ax)` = 0.0 for every
  axis, printed in this run's alignment dump; o5 PC-20 known).

### R6 — PROTOTYPE of BS-1/BS-2 (`c_feud/r6_proto.py 20`; runtime monkeypatch, labelled PROXY, NO repo edit), R1b's 20 act ids
| arm | both alive | B->A | A->B | C->A | C->B | B's `attackers_of` names A (defence) |
|---|---|---|---|---|---|---|
| ship (= R1b) | 11 | 1 | 11 | 1 | 11 | 1 |
| BS-1 (a write-nothing Declared-band deed is deposited about its ACTOR) | 11 | **11** | **0** | **11** | **0** | 1 |
| BS-1 + BS-2 (`seen_subject` prefers the witness himself when he is a changed subject) | 11 | 11 | 0 | 11 | 0 | **11** |
BS-1 alone restores "the wronged remembers" and removes the victim-blame; BS-2 adds the victim's sight of who struck him (the `defence`
context, so violence becomes an available answer, and the paired-deed half of his grievance). The prototype's Declared set, derived from
`verb_table.yaml` `emits.Declared`, is {accept, capture, determine, fight, march}.declared: the build narrows it (BS-1 below).
Determinism: R5 control arm re-run, `World.content_hash()` cbe39891a0bf36f3060378482fc9dc40 both runs.

## STEP 5 — LINK TABLE (season scale; module scale noted on L7)
| # | link | ordinary reading (O) | notes (N) | code owner file:line (call site) | RUN (command, seed, seasons, control, observed) | verdict · cause | genre surprise |
|---|---|---|---|---|---|---|---|
| L1 | the wrong (insult / wrong / humiliation) | one authored act, three nameable kinds | no insult/slight/humiliate/betray verb; a wrong = any condemned deed claim | `verb_table.yaml` (70 rows, none named so); `person_q.is_deed`:785, `deed_steps`:380 | name grep 0 code hits; R1: `fight` used as the wrong (EXECUTES) | violence: EXECUTES · insult/humiliation: ASSERTED (no act owns them) | Y (no way to insult or shame anyone) |
| L2 | what the wrong writes (grievance in the wronged, witnesses know) | the wronged's regard of the wrongdoer falls; witnesses hold who did it | `attributed_deeds`: unpaired subject = doer (H-192 a); paired via `seen.who` | `epistemic.claim_subjects` :219-220 (write-nothing -> referent); `witness.py` :1093-1098 + `epistemic.seen_subject` :1092 (one seen, first change); `person_q.attributed_deeds` :342, `deed_doer` :488 | R1 15 arms + R1b n=20, tiny_world, 1 act, control no-act: victim disputes attacker 0/13 and 0/10; **attacker disputes victim 10/10, bystander disputes victim 10/10**; R6 prototype flips all to correct 11/11 | **INVERTED** · BEHAVIOUR/COMPOSITION (two owners read a claim's subject two ways); H-192 (a) known in general | Y (the beaten man is the one everyone blames) |
| L3 | memory (persists, fades slowly, proportional) | grudge persists; a grave wrong lasts | no fade by ruling (#453 R-9(a)); grievance reads stored confidence | `person_q._deed_grievance` :207 | R1 +40 seasons: identical readings (0.314 -> 0.314) | FOLLOWS (persistence) · DELIBERATE no-fade; proportion: learned half 9x smaller than one stored row here (o4: 25-65x realm, theirs) — DEPARTS on scale, WORD/[GENRE] | N (persistence) / Y (a lived wrong weighs a tenth of a birth grudge) |
| L4 | the choice to answer (words / challenge / plot / violence) | all four offered; chosen by temperament and relative strength | challenge on `Disputant`; stance term dominates; fight context-gated; plot = seat-holder only | `decision/options.py::opening_set`; `choose.score_terms` :576, `stance_term` :85, `risk_term` :514; `world_q.disputes_held` :5735, `plot_targets` :5803 | R2 (planted past L2): challenge rank 1 (0.99 = pursuit 0.09 + stance 0.90), speak rank 2 (0.90); weak-vs-strong identical (8.99); conspire 0 Candidates even with A seated; fight 0 (no context); after a REAL attack B forms only `speak` 7/7, A forms challenge on his victim 7/7 | NARROWED at FORMS: 2 of 4 answers offered; strength not an input (E4); `speak` needs a docket ("a live occasion ... whose docket names the subject"), so the words answer is court speech · BEHAVIOUR (risk) / DELIBERATE (fight, ED-IN-0337) / [GENRE] (plot) | Y (a clerk challenges a champion as readily as an equal) |
| L5 | the challenge (one act, stakes) | challenger picks stakes | Record {terms,to,stakes,challenger}; computed challenge has no stakes -> `blood` | `loop/effects_information.py::_eff_challenge` :354 | R3: Record stakes None for a subject-only payload; `death` payload honoured (R4: B died 9/10) | EXECUTES; stakes chosen by nobody (o5 PC-10, carried B28.06) · BEHAVIOUR | Y (every duel to first blood, by nobody's choice) |
| L6 | accept / refuse (weighs own risk, shame of refusal) | weaker refuses more; refusal costs | `risk_gain` 0; nothing reads an unanswered challenge | `choose.risk_term` :514 (0.0 at gain 0); `world_q.challenges_heard` :4951 (no spent filter) | R3: accept -0.81 rank 76/77 in 4 arms (even / weak / strong / body 200): identical; refusal emits nothing. R8: the stance half reads A's regard of the challenge RECORD (`attributed_deeds(A, rec:ch0)` = its own `challenge.issued`), and a -5 row toward the challenger moves accept by 0.00 | FORMS, not chosen here; decided by temperament (pursuit -0.90) and the regard of a paper · BEHAVIOUR (risk dark, refusal free, the opponent unread: H-255 names the branch never reaching accept) | Y |
| L7 | the duel | better fighter wins more; mirror ~50/50 | module `combat.fight` under the Record's terms | `modules/combat/fight.py:313` via `seam/wrappers/combat.py` | module: p1_A3 mirror 52/48 n=300, monotone (theirs); season R3 n=10 equal: 4/2 wins, 4 undecided | FOLLOWS (module, theirs) / FOLLOWS at EXECUTES (season) | N |
| L8 | the outcome (yield or fall; who knew) | stakes bound it; the crowd learns wound AND yield | yield earned by yielder; `event_reach` lacks duel.yielded; ending orphaned | `loop/effects_combat.py::_eff_kill` :68-243, `fight_ending` :407; `rosters.yaml: event_reach` :421 | R3: body.changed held by all 4 incl. D 10/10; duel.yielded by the room only (6/6); 4/10 blood duels end `undecided` for both despite a wound | DEPARTS · BEHAVIOUR (yield untold; first-blood win unrecorded, H-577 shape) | Y |
| L9 | the witnesses take sides | regard/standing of victor up, loser down | yield valued 0 (no deed cell); scar reads the verb | `person_q.deed_steps` (align_kind 0.0 x7 for duel.yielded); `loop/resolve.py::_scar_witnesses` :995 | R3: C's regard moved 3/10, D 0/10, stance rows 0 new; R4: deaths move C's judged -0.18 | INERT for a yield / thin for a death · BEHAVIOUR (no cell) | Y |
| L10 | settlement (duel settles; forgive; pardon) | a duel fought to its stakes closes the quarrel | ED-IN-0336 intent; B28.07 spent, B28.05 mark (plans) | `person_q.holds_dispute` :190; `world_q.challenges_heard` :4951; `_eff_forgive` | R3: dispute B->A True after 10/10 whoever won; same Record re-accepted and re-fought 10/10; B re-challenges 10/10; forgive -8.9 near last; `pardon` ends detention/ban only | **FAILS** · BEHAVIOUR (missing hand-off; O = N, C differs: code is wrong) | Y (a feud that cannot end) |
| L11 | passes to kin and friends | kin take up the grievance | `bond:<ground>` read by nothing as a rule; `sworn_bond` 0; A-33: death reaches only those present/told | `person_q._bond` :761 (stored stance only); `boot/realm.py::seed_relations` :944 | R4: kin k1 = stranger k0 exactly (9/9 disputes, -0.18); love row +20%; absent kin holds no death claim 9/9 | FAILS for kin (INERT: the kin claim is dead) · BEHAVIOUR; absent-kin ignorance DELIBERATE (A-33, route: tell) | Y |
| L12 | it comes back (revenge) | inheritors answer in turn | (follows L4) | as L4 | R4: the present witness forms challenge on the killer 9/9 in every arm | FOLLOWS at FORMS for witnesses; UNREACHED for kin (L11) | N for witnesses / Y that kin never avenge |
| L13 | the record tells the story | log names each step with causes[] | causes[] per act; chronicle reads deaths/wounds | `state/carriers.py` Event; `harness/chronicle.py` | R5 (below) | see R5 | — |
Re-marked dependencies (STEP 3): L4 depends on L2 (a dispute is the only occasion of a challenge); L6-L10 depend on L5 only (tested with L2
planted past); L11 is an independent branch (tested by planting kin claims); L12 depends on L4 and L11.

## BUILD SPECS (ordered by dependency; Layer 2 throughout unless said; none needs a Layer-1 amendment)
**BS-1 · L2 INVERTED — a violent act's declared deed names its doer.** (unblocks L4 from a real wrong, and removes the victim-blame)
- Change: for an Event whose kind is the `Declared`-band kind of a violent row (`fight.declared`, `accept.declared`, `capture.declared`) and
  which wrote nothing, deposit the claim about the ACTOR (the anchor), not the act's referent. The write-nothing replacement stays for every
  other kind (its stated reason, "a claim minted from a telling is about what was told", does not apply to a blow).
- Owner: `engine/season/epistemic.py::claim_subjects` (the one owner of "what a deposit is about"); the kind set derived beside
  `VIOLENT_VERBS` in `engine/season/data/verbs.py` (`frozenset(k for v in VIOLENT_VERBS for k in VERB_TABLE[v].emits.get("Declared", ()))`).
- Layer 2; 04 §C.6 (witness deposit) row. Form: lean new code at the owner (data cannot express it; no reuse covers it). ~5 lines
  (comparable: `VIOLENT_OPPONENT_VERBS`' one-line derivation, options.py:723; the 2-line branch at epistemic.py:219).
- Alternative rejected: re-reading the doer in `person_q.attributed_deeds` from a same-lap `seen` (a second pairing rule; the deposit
  would keep meaning two things). Narrower than the prototype: `determine.declared`/`march.declared` are left alone (governance/field news).
- Carrier: none (workplans grep `fight.declared`/`claim_subjects` write-nothing: none; H-192 (a) records the general limit only).
- Walk test: `r1b`/`r6` shape as a season-lane test: tiny_world, A `fight`s B, {justice: 3} on A, B, C, act ids bl0..bl19; observable:
  among trials with both alive, `holds_dispute(B, A)` and `(C, A)` True in all, `(A, B)` and `(C, B)` False in all (prototype: 11/11, 0/11);
  control: the shipped deposit gives B->A 1/11, A->B 11/11. Hash mover: every world with a fight/accept/capture (declare it).
**BS-2 · L2/L4 — the struck man sees who struck him.**
- Change: `seen_subject` returns the witness himself when he is among the Event's changed subjects (before the "first held object" rule),
  so the victim's `body.changed` pairs with `who` = attacker (`deed_doer`), and the `defence` context (`options._defence_context`) opens.
- Owner: `engine/season/epistemic.py::seen_subject` (:1092; already per-witness by its own docstring: "the one THIS WITNESS holds").
  Layer 2, 04 §C.6. Form: edit at the owner, ~2 lines. Still one `seen` per (witness, event) (R8.1 kept).
- Residue not covered: a BYSTANDER still pairs no doer to the victim's wound when both are hit (his seen anchors on the first change):
  B15.14 Stage 1/2 (`proposals/2026-11-24-b15-14-survivors-grudge.md`, PROPOSED; HANDOFF_PC row "CP-T03-06") is the carrier for that half.
- Carrier: B15.14 (PROPOSED design; its plan row's file `..._v12_part18.md` is not in `workplans/` now) — partial.
- Walk test: r6 arm bs1+bs2: B's `attackers_of(B.ledger, B, _OPPONENT_DEED_KINDS)` names A in 11/11 (ship 1/11); B forms `fight` on A
  (defence) in the same world; control: shipped `seen_subject`.
**BS-3 · L4/L6 — the choice weighs one's own danger, and refusing costs.**
- Change: (a) `risk_gain` above 0 (B98.15 flip, data); (b) `risk_term` reads the believer's OWN band odds from `fight_estimate`'s sample
  (o5 DEC-01/PC-12), not P(subject hurt) (its docstring's "[ASSUMPTION; low]: not that chance"); (c) `challenge` counted as exposed (it
  licenses a bodily contest): a roster line beside `bodily_prizes` read by `risk_term`'s `exposed`; (d) refusal cost = B28.06 ("reads as
  declined", `deed:challenge.declined` cells).
- Owner: `engine/season/decision/choose.py::risk_term` (:514); `rosters.yaml` (exposure row; `bodily_prizes` is keyed on `contests:`,
  which `challenge` lacks until B28.06 gives it `a standing`). Layer 2, 04 §C.3. Form: data flip + reuse of the existing sixth slot (no new
  term needed; the brief's licence is not used) + ~6 (b) + ~3 (c) lines; (d) per B28.06.
- Carriers: B98.15 (`..._v12_part44.md` :423); B28.06 (`..._v12_part35.md` :260); (b) and (c) none.
- Walk test: r2 arm 3 / r3 accept arms: B End 1 vs A End 6 must score `challenge` below the even arm, and A at body 200 must score `accept`
  below A at 1000 (today identical: 8.99/8.99, -0.81 x4); control `risk_gain` 0 reproduces today's scores exactly.
**BS-4 · L6/L10 — a fought challenge is spent.** B28.07 as planned (`_eff_kill` writes the Record's `spent` stage; `challenges_heard` skips
  it). Owner `loop/effects_combat.py::_eff_kill` + `queries/world_q.py::challenges_heard` (:4951). ~12 lines (o5's estimate). Carrier
  B28.07 (`..._v12_part35.md` :286). Walk test: r3: after the duel `challenges_heard(A)` is () and no second `accept` forms (today 10/10).
**BS-5 · L10 FAILS — the duel settles the dispute.** (depends on B28.05's mark)
- Change: on the duel's Wounded/Felled bands the fold appends B28.05's forgiveness mark for BOTH parties toward each other (factor 0), so the
  one grievance reader closes the dispute both ways; `forgive` then forms on `holds_dispute` (B28.05 step 1). Design call left to Jordan
  only for an `undecided` duel (o5 PC-23's wording); ED-IN-0336 settles the rest (intent: "a martial means to resolve a dispute").
- Owner: `queries/person_q.py::holds_dispute`/`_deed_grievance` (reader, via B28.05's `forgiven_since`); `loop/effects_combat.py::_eff_kill`
  (the write; accept's `writes` gains `Person.stance`). Layer 2, 04 §A.2 person_q row. Reuse, ~6-8 lines + the verb-table cell.
- Carrier: B28.05 (forgiveness, `..._v12_part35.md` :235); the duel's use of it: none (o5 PC-23 "UNCARRIED").
- Walk test: r3: `holds_dispute(B, A)` False after a Wounded/Felled duel in all trials (today True 10/10); a planted later deed makes it
  True again; control: B28.05's `grievance_step` 0 / no mark -> True.
**BS-6 · L8/L9 — the yield is told and judged.** `rosters.yaml: event_reach` gains `duel.yielded: settlement` (the wound already travels);
  `deed:duel.yielded` cells authored (Jordan's content, BA1) with the doer rule checked (o5 PC-20: whose deed a yield is); B42.01 records
  "prevailed" over a first-blood wound with no yield (4/10 `undecided` in R3; H-577). Owners: `rosters.yaml` (event_reach :421; tables.
  alignment cells), `loop/effects_combat.py::fight_ending` (:407). Data ~4 + doer ~8 lines. Carriers: B42.01 (v13_part2); the reach row and
  cells: none. Walk test: r3: D holds `duel.yielded` in every yield trial (today 0/6) and C's/D's regard of the yielder moves in every yield
  trial (today 3/10, 0/10); control: no cell -> 0.
**BS-7 · L11 — kin and friends take up the quarrel.** (independent branch)
- Change: `_bond` adds a kin allegiance where the judge holds a `bond:kin` claim of the patient, exactly as the `sworn_bond` arm adds an
  oath's (`a += kin_bond` before the clamp), so a kinsman condemns a deed done to his kin harder than a stranger does; value Jordan's
  (NUMBER row, control 0.0).
- Owner: `engine/season/queries/person_q.py::_bond` (:761) + `data/fixtures.py` (`kin_bond`, beside `sworn_bond` :1545) + the pass-through
  where `sworn_bond` is passed. Layer 2. Reuse of the `sworn_bond` arm's shape; ~12-15 lines (sworn_to_holder + its plumbing is the comparable).
  Absent kin learning of a death stays A-33 (deliberate; a `tell` carries it).
- Carrier: none (B10.62 seeded the grounds and states "nothing reads a ground as a rule").
- Walk test: r4: arm k1 (C kin) must hold a larger grievance/regard against the killer than arm k0 (stranger) at the same seed (today
  identical, -0.18/-0.18); `kin_bond` 0.0 reproduces today exactly.
**Not specced (no defect, or not this premise's to build):** L3 no fade (DELIBERATE, #453 R-9(a)); plot as political-only (conspire's occasion
  is a seat-holder, [GENRE] for a private feud); `fight` gated by contexts (ED-IN-0337); "answer with words" as a retort or a demand for
  apology has no verb (ASSERTED; a design call before any build — `speak` is court speech needing a docket); insult/humiliation acts
  (ASSERTED: the premise's entry act; Jordan's design call whether an insult is a verb or a band of an existing one).

## END-TO-END WALK TEST (after BS-1..BS-7 land; one season-lane test per link, then one chain run)
World: `probes.tiny_world`, A p_mid, B p_low, C p_other (hearth), D p_high (settlement), all {justice: 3}; C and D hold `bond:kin` of B
in the kin arm; act ids fixed (wrong `wr0`, then the chooser), `w.world_seed` 1; `World.content_hash()` twice per arm (E12).
1. WRONG: A `fight`s B. Observe `holds_dispute(B, A)` True and `(A, B)`, `(C, B)` False (BS-1); B's `attackers_of` names A (BS-2).
2. ANSWER: B's opening set holds `challenge` and `fight` (defence) on A; with B End 1 vs A End 6, `challenge` scores below the even arm (BS-3).
3. CHALLENGE + ACCEPT: Record carries a non-None `stakes` (B28.06); A's `accept` score falls as B's believed odds rise and as A's body falls (BS-3).
4. DUEL: hand-built `accept`; n=40 equal arm inside 50% +- 16%; swap flips (module mirror stays p1_A3's 52/48).
5. OUTCOME: D holds `duel.yielded` on every yield; a first-blood wound records a `prevailed` party (BS-6, B42.01).
6. SIDES: C's and D's regard of the yielder moves in every yield trial (BS-6).
7. SETTLED: after a Wounded/Felled duel `holds_dispute` False both ways, `challenges_heard(A)` = (), no second `accept` or `challenge`
   forms (BS-4, BS-5); an `undecided` duel per Jordan's call.
8. INHERITED: in a `death`-stakes duel B falls; C (kin) holds a larger grievance against A than C (stranger) at the same seed (BS-7) and
   forms `challenge` on A; D (absent kin) learns only through a `tell` (A-33).
9. FIRES (accumulates; chain-wide run): `r5_story.py` arms 0 / W over 3 seasons on the fixture, then `build_realm` seeds 0-2 x 4 seasons:
   count wrongs -> challenges by the WRONGED (not by the wrongdoer) -> accepts -> spent Records -> closed disputes; control arm 0 shows none.

### R7 — L13: what the record links (`c_feud/r7_causes.py`, one chain: real wrong `wrong0`, planted grievance, `challenge` ch0, `accept` acc0)
- Every Event's `causes` holds only its own act id: `fight.declared`/`body.changed` -> ['wrong0']; `challenge.issued` -> ['ch0'] (not the
  wrong); `accept.declared`/`body.changed` -> ['acc0'] (not the challenge; the link survives only as the act's payload `subject: rec:ch0`).
  The Record's content carries no grounds: `{'terms','to','stakes': None,'challenger'}`. Both fights (the wrong, and the duel) here ended
  `(('p_mid','undecided'),('p_low','undecided'))` with a `body.changed`: the log names no winner of either.
- Verdict L13: NARROWED · each step is an Event, the thread between steps is not in `causes[]` (E10); a reader cannot tell from the log that
  the challenge answered the wrong or that the duel answered the challenge.
**BS-8 (lowest, after BS-1..BS-7) · L13 — the challenge names its grounds.** `_eff_challenge` (effects_information.py:354) writes the
  dispute's deed-claim ids (the distinct triples `_deed_grievance` counted) under a `grounds` content key (`rosters.yaml: record_kinds.
  challenge`), so chronicle/play surface trace wrong -> challenge -> accept (the accept's subject is the Record). ~8 lines + one roster key.
  Carrier: none. Walk test: r7: the Record's content names `c_feud_deed`; control: today's content has no such key.

### R8 — L6: what accept's score reads (`c_feud/r8_accept_stance.py`; CORRECTION to R3's term order: accept is pursuit -0.90, stance +0.09)
- `regard(A, rec:ch0)` = judged +0.045 and `attributed_deeds(A.ledger, 'rec:ch0')` = [('rec:ch0', 'challenge.issued')]: the Record is read as
  the DOER of its own challenge (the same subject-as-doer rule, H-192 (a)). accept's stance term is that regard x2 = +0.09.
- Control: a stored row (B, -5, 1) in A (A hates his challenger): accept's terms unchanged (-0.90, +0.09; total -0.81). The man who issued the
  challenge is not read by the decision to accept it. H-255 records that the hostile-stance branch never reaches `accept` ("its opponent is
  `to`"); the reading of a Record as the subject is this run's.
- BS-3 gains (e): `choose.stance_term` reads the row's counterparty operand (`to`) where the subject is a Record and the row declares
  `counterparty: to` (accept), and the CR-87 hostile gain then reaches it (`VIOLENT_OPPONENT_VERBS` excludes accept today). Owner
  `decision/choose.py::stance_term`/`_stance_arm` (:85, :207); ~4-6 lines; carrier none (H-255 the row). Walk test: r8's control arm must move
  accept's stance term by the row (today 0.00).

### R5 — FIRES on the fixture (`c_feud/r5_story.py <arm> 3`: tiny_world, all five at {justice: 3}, the game's chooser `probes.chooser`
(resolvable_verbs), 3 seasons; NOT canon, NOT the realm)
- Arm 0 (control, no wrong): 25 acts, no challenge/accept/fight/forgive, no dispute held; hash cbe39891... twice (deterministic).
- Arm W (real wrong: A `fight`s B before season 0): 98 acts. **The two challenges of the run are the BYSTANDER C challenging the VICTIM B,
  and the ATTACKER A challenging the VICTIM B.** Nobody challenges A. No `accept` (no duel). A then `tend`s B twice (the attacker nurses the
  man he beat, while challenging him). Disputes at the end: B<->A both ways, C->B, C->A. Hash 7ceb14fd...

## STEP 6 — PLAY IT BACK
Premise: *one man wrongs another; the wronged remembers; he answers; they duel; one yields or falls; the crowd takes sides; it is settled, or it
passes to kin and comes back.*
- As it runs, no hand after the wrong (R5 arm W): *The clerk attacks the copyist in the hall; both are cut. Afterwards the stranger who watched,
  and the clerk himself, each call the copyist out; the copyist calls out no one. The clerk then twice dresses the copyist's wounds. Nobody
  accepts, nobody fights, and at the end everyone in the hall holds a grievance against everyone else.* Every "wait, what?" traces to L2
  (the victim recorded as the one who declared the fight) and L6 (accepting runs on temperament and on a regard of the paper).
- With L2 planted past (R3/R7, the hand-built "P" chain): *The copyist, wronged, calls the clerk out. The clerk would rather not (accepting
  ranks near last for him, whatever their strengths). Made to accept, he fights; one man yields, or both are cut and the record names no
  winner. The town hears of the wounds, never of the yield. The copyist still holds his grievance; the same challenge can be fought again
  next season, and is; if the copyist dies, the stranger who watched takes up the quarrel exactly as his kinsman would, and the kinsman in the
  next street never hears of the death.*
- Sentences I could not write without repo words: "the challenge Record is regarded as the one who issued the challenge" (R8) — an E10 finding.

## STEP 7 — VERDICT
**The premise holds at the module (the duel resolves well: p1_A3's mirror 52/48, theirs) and does not hold at season scale: it breaks at L2
(INVERTED at EXECUTES — a beaten man is recorded as having declared the fight; his attacker and the bystander hold the grievance against
him, 10/10), and, planted past that, breaks again at L6 (accept decided by temperament and a regard of the challenge document; danger and
the challenger both unread), at L8/L9 (the yield untold and valued 0), at L10 (FAILS: no duel settles anything, the same challenge is
fought again 10/10), and at L11 (kinship read by nothing: kin = stranger exactly).** L1's insult/humiliation is ASSERTED (no act). Depths:
L2 EXECUTES; L4-L6 FORMS; L7-L10 EXECUTES; L11-L12 FORMS; R5 FIRES on the fixture only (realm not run: load).
Cannot be tested until another fix lands: L4 from a REAL wrong (needs BS-1), the victim's violent answer (needs BS-2), L10's forgiveness
route (needs B28.05), L12 for kin (needs BS-7). Tested by hand-building the missing precondition: L4-L10 with a correctly attributed planted
deed (R2, R3, R7, R8); L11-L12 with planted `bond:kin` claims and love rows (R4); BS-1/BS-2 by a runtime monkeypatch prototype (R6).

## ADVERSARIAL PASS (one round, on my own claims)
- "Victim blamed 10/10" could be a hand-built-fold artifact: the deposit goes through the same `d.witness` a season calls, and R5 arm W
  (the real chooser, 3 seasons) shows its consequence unprompted (attacker and bystander challenge the victim). Reach in the REALM is small
  today because `fight` forms 0 (H-264) and `capture` is rare; the defect fires wherever violence does. Non-violent wrongs whose Event writes
  something (`challenge.issued` R3, a forged Record) ARE attributed to the actor: L2's inversion is the write-nothing violent declarations only.
- Scope residue even after BS-1 (R6 bs1): the bystander's grievance equals the victim's (C->A 11/11 = B->A 11/11): a grievance is
  disapproval of a deed, not having been wronged, for every unpaired kind (H-474's `person_subject` arm is the swept route; it does not reach
  `fight`, whose row has no `referent_class: Person`). Reported, not specced (a design call).
- o5's "duel creates the reverse dispute" was NOT reproduced at {justice: 3} (temperament-dependent): not claimed.
- R3's term order was misread once and corrected (R8). n=10 duels is an instance, not a balance claim.

## RECEIPT (<=12 lines)
1. Premise: breaks at L2 (INVERTED, EXECUTES): a beaten man holds no grievance (0/13 temperaments, 0/10 trials); his attacker and the bystander hold one against HIM (10/10).
2. Cause: `epistemic.claim_subjects` deposits a write-nothing `fight.declared` about the target; `person_q.attributed_deeds` reads it as the doer (H-192 a); `seen_subject` anchors the wound's sighting on the attacker.
3. Prototype (runtime patch, no edit): BS-1 flips it to B->A 11/11, A->B 0/11; BS-2 adds the victim's defence context 11/11 (from 1/11).
4. L4 (planted past): challenge rank 1 and words (court `speak`) rank 2, split by a 0.09 pursuit term; strength unread (8.99 = 8.99); plot 0, fight 0.
5. L6: accept identical in 4 arms (weak/strong/wounded); it reads the regard of the challenge Record, not the challenger (-5 row moves it 0.00).
6. L7: duel resolves (season 4/2/4 undecided n=10; module 52/48 p1_A3's); L8: wound reaches the town 10/10, yield only the room 6/6.
7. L10 FAILS: dispute survives 10/10 whoever won; same Record re-accepted and re-fought 10/10; challenger re-challenges 10/10.
8. L11: `bond:kin` changes nothing (kin = stranger, -0.18/-0.18); the witness, not the kin, avenges (9/9); absent kin never hears (A-33, deliberate).
9. FIRES on fixture (3 seasons): after a real wrong, bystander and attacker challenge the victim, nobody the attacker; with L2 planted, the wronged challenges 3/3 seasons and is never accepted (0 duels, refusal free); control none.
10. Build order: BS-1 claim_subjects (~5) -> BS-2 seen_subject (~2) -> BS-3 risk/opponent in choice (B98.15 + ~15) -> BS-4 B28.07 -> BS-5 duel mark on B28.05 (~8) -> BS-6 yield reach+cells -> BS-7 kin_bond (~15) -> BS-8 grounds (~8).
11. Carried: B28.05/.06/.07, B98.15, B42.01, B15.14 (PROPOSED, partial). Uncarried: BS-1, BS-2 (victim half), BS-3 (b,c,e), BS-5 duel use, BS-6 reach/cells, BS-7, BS-8.
12. No repo edits; realm not run (load avg ~50-60 on 4 cores); realm figures cited are p1_A3/o5's, labelled.
- Arm P (L2 planted past: B holds a correctly attributed deed of A + stored row (A,-4,1)): 98 acts. **B challenges A once a season, 3/3
  seasons; A never accepts (0 `accept`, 0 duels); the unanswered challenges cost nobody anything and nothing marks them declined.** Dispute at
  the end: B->A only. Hash ece2948f... So with L2 repaired by hand the wronged DOES answer by challenge (FIRES on the fixture), and the chain
  then stalls at L6: the challenged never takes it up (accept -0.81, near last, R3/R8) and refusing is free (B28.06 "reads as declined" is the
  planned closer). L7-L12 are reached only by hand-built accepts.
