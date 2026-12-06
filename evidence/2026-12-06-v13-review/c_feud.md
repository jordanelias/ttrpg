# C-FEUD — flagship chain premise check: FEUD / DUEL

Agent C-FEUD. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_feud/.
Method: premise-check SKILL (STEP 0 → 7). O below is written BEFORE opening notes or code for this chain
(caveat, as C-SUCC: the caller's prompt already named code facts — H-337 grudge polarity, learned regard 25-65x smaller, challenge
accepted twice, stakes all 'blood', 0/66 accept scorings with risk, mirror 52/48, wound 8 claims / yield 1 witness, reverse dispute,
0 stance rows move — so O is not perfectly blind; it is written from the words, and those facts are treated as claims to RE-RUN, not as O).
Status: IN PROGRESS — written incrementally.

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
- L6 ACCEPT FORMS but is not chosen: A's `accept` scores -0.81 (stance -0.90, pursuit 0.09), rank 76 of ~77 candidates (A's top: `utter` 0.51).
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
