# Valoria: four seeds, eight seasons each — narrative construction against engine state

## Status: PROPOSED, HELD BACK (merge does NOT ratify it) — reference only (CLAUDE.md §0.05); feeds no tool. Resolution plan: `2026-12-14-four-seed-resolution-plan.md`.

> **ERRATA (read first).** The resolution plan checked this write-up against the code at `1aa0d8a9a` and found four claims here wrong as stated. Where this file disagrees with that plan, the plan governs.
> - **"Challenges have no answering step" / "never answered" is wrong.** The `accept` row exists (`engine/season/verb_table.yaml:1247`); `accept.declared` and `duel.yielded` occur at seeds 1, 3 and 4. What is true: a fought duel settles nothing (plan F3a).
> - **"Covenants have no acceptance kind" is wrong.** Acceptance is the counterparty's own `commit`, the paper handed on by `give` (`verb_table.yaml:381`, `:399`). What is true: 181–192 are offered a seed and almost none is delivered (plan F4a).
> - **Section 6's "three acts in four are decided by a draw, not by pursuit, stance or fit" misreads the label.** `Scene.decided == 'draw'` means the sampler's top was not the score's top, or the top scores tied (`engine/season/decision/choose.py:1105-1112`); the realm draws at `choice_temperature` 0.1 by design. The realm-wide base rate is 53–66% (plan (a)); most of the four's ties are among candidates of one verb. The motive-legibility conclusions in section 6 are withdrawn; the "famine as occasion, 81 acts" count is not a defect and was not reproducible.
> - **`tend` is healing, not a famine verb;** and "Almud razes himself" is one act in seed 4 (`raze`, Almud → Almud, via `off_king`) among 16 `raze` acts aimed at him, 15 of them by others — the real finding is `raze` aimed at a person, which the row (requires a Rung) always refuses (plan F15).
> - Sections 3, 4, 7 and 8 inherit these errors wherever they say "no answering kind", "no acceptance kind", or tie Baralta's plot to her conviction loss (the latter was already withdrawn in section 6's own text, and the plan's F23 drops it).


**Verdict.** The engine produces a great deal of *activity* around the four principals and almost no *consequence* for them. Across seeds 1–4 (8 seasons each, shipped realm, `PYTHONHASHSEED=0`) none of King Almqvist, Duchess Baralta, Duke Vaynard or the Confessor Himlensendt moves, dies, loses or gains a top seat, or changes stance. Plots are laid and joined, never fired. A famine kills the same dozen cohorts every run, and no principal acts on it. The narratives below are therefore constructed *from* the log, not read *off* it: each depends on my pairing of events that the engine does not itself connect. The arc reader returns 0 arcs, and era, regime and strife are held at the constants `plain`, `crown`, `peace` (section 5, as corrected).

Nothing in the repository was modified. All numbers come from my own dumps of the four runs (scratch directory `out/`, `out/v2/`, `out/v3/`).

---

## 1. Method and controls

| item | what was done |
|---|---|
| Realm | `build_realm(seed)` (`engine/season/boot/realm.py:1427`), 86 persons |
| Driver | `SeasonDriver(w)` with `P.chooser(w, verbs=resolvable_verbs())`, `d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))` — the path `storybar`, `chronicle` and `populated` use |
| Seeds, length | 1, 2, 3, 4; 8 seasons each (s0–s7) |
| Event volume | 128,066 / 130,298 / 142,202 / 122,321 events |
| Control: determinism | v1 and v2 dumps of all four seeds reproduced identical event-id and kind sequences (checked True ×4) |
| Control: state read | per-season snapshots of the four principals, plus full-world dump (records, tenures, offices, props) at the end |
| Instruments read | `chronicle` (deepest cross-person chain), `strife.strands_block`, `arc.read_arcs`, `render_for`, `render_chains --min-depth 3` |
| Principal ids | Almud Almqvist `p_npc_020`; Arne Himlensendt `p_npc_021`; Inge Baralta `p_npc_050`; Magnus Vaynard `p_npc_052` |

Falsifier used for the headline "none moves, none dies, no seat changes": per-season snapshot of `place`, tenures and stance for each of the four, in each of four seeds, compared s0 against s7; plus `person.died` events checked for named persons (all 12–13 per seed are cohorts). A single changed field would have broken the claim. None did, except Baralta's conviction (seeds 3 and 4).

---

## 2. The four principals across all seeds

| | Almud (King; Duke of Valorsmark) | Himlensendt (Confessor) | Baralta (Duchess of Hafenmark) | Vaynard (Duke of Varfell) |
|---|---|---|---|---|
| Verbs used (of 72) | 13 — confer 60, issue 56, covenant 38, argue 32 | 8 — covenant 103, argue 49 | 10 — conspire 60, revoke 47 | 17 — conspire 85, establish 36 |
| Acts that write state (seeds 1/2/3/4) | 20/51, 29/55, 22/55, 30/53 | 26/51, 33/49, 34/47, 26/46 | 15/56, 12/52, 19/53, 11/49 | 14/56, 13/48, 13/55, 9/53 |
| What the acts are | dispensations whose `terms` is only the faction name; 8–11 cross-chain lordship self-grants per run, all refused as `confer.across_chains` (one success, seed 2 s7, conferring T17 on the Queen) | covenant offers to his own Church members (Record minted, never answered); 3–10 conspire attempts against Yrsa Vossen, all refused but one | establishes and confers lordships T7/T8/T10/T17 on followers; 12–14 `revoke.unauthorized` per seed against the King's and the Duke of Valorsmark's offices | establishes T4/T11/T12/T13 and confers them on himself; 15–22 refused recruitment attempts against Baralta's seat; 5–10 `revoke.unauthorized` against `off_duchess_hafenmark` |
| Done to them | ~4–7 forgeries, 14–25 cover/survey/conclusion events about him per run, by ~8 actors; no content attached | 33–52 refused recruitment attempts by Torvi Heljason per run; a plot against `off_confessor` exists in all four seeds (3–5 commits) | 30–45 recruitment attempts by Kolbrun Thale (seeds 1, 3, 4), 15–22 by Vaynard, 10–17 by Torvi, 7–24 by Maret Uln; Nessa Grindvold challenges her 6–8 times per seed | targeted by Maret Uln's plot against `off_duke_varfell` and Nessa's plot, every seed |
| Changes s0→s7 | none | none (pursuits and conviction fixed in every seed) | conviction: seeds 3 and 4 only (section 4) | none |

Cross-seed regularities (all four seeds):

- **Same plot skeleton.** Baralta against `off_king`; Vaynard against `off_duchess_hafenmark`; Torvi against `off_confessor`; Maret Uln against `off_duke_varfell`. No plot fires: no `succession.claimed`, no top seat changes hands.
- **Famine.** The same ~12 settlement and guard cohorts die in s5–s7 in every seed. Almud's ledger holds 277–282 `stores:grain` claims and 10–18 `shortfall:grain` claims from s3. The other three hold one to three shortfall claims each. Verbs that could answer it (`give`, `requisition`, `transfer`, `tend`) appear only as `tend.refused` ×27–49, `transfer.refused` ×1, `record.given` ×1. No principal acts on grain.
- **External war.** Zoe Palaiologina declares war on `fac_valorsmark` at s0 in every seed. Marches arrive unopposed (seed 1: s2 to `set_s_003`; seed 2: s1 on `set_s_006`, plus Njal Torberg's war at `terr_T4`, s1, and march, s2). In seeds 1, 3 and 4 no principal holds a war claim. In seed 2 all four are told of Njal's `war.declared` and do nothing.
- **Covenants.** 181–192 `covenant.offered` per seed. Acceptance is the counterparty's own `commit` on the paper, handed on by `give` (`verb_table.yaml:381`, `:399`); `record.given` is 0–1 per seed, so almost none is delivered.
- **Knowledge asymmetry.** Plot targets mostly hold no claim about their plotters (Himlensendt holds none about Torvi's plot; Vaynard none about Maret or Nessa). Baralta and Vaynard see each other's refusals firsthand (about 16–27 claims).

---

## 3. The four narratives

Each narrative is written as a chronicler would write it, followed by a table that pairs every load-bearing claim with the engine state beneath it. A claim marked **constructed** is my joining of facts the engine records separately; a claim marked **recorded** is a direct event or state.

### Seed 1 — "Baralta's reach"

*Season 0.* Zoe Palaiologina, an Altonian, declares war on Valorsmark, and the crown takes no notice. Almud Almqvist keeps issuing dispensations in the name of Valorsmark; the Duchess of Hafenmark, Inge Baralta, spends the season establishing lordships and bestowing them on her people. Magnus Vaynard in Varfell does likewise for himself, taking T4 at once, and T12 and T13 after. Himlensendt, in the market of the capital, offers covenants to his own congregation and, at Yrsa Vossen's Restoration Movement, argues and is refused.

*Seasons 2–4.* Zoe's army reaches the settlement of `set_s_003` and meets no one. Queen Lenneth, from the Widow Regent's seat, lays a plot against the Duchess (s4) and offers it to Hedda Kronvald. Kolbrun Thale, the Crown's spymaster, lays hers and draws the prince Torben in. Hafenmark is surrounded by recruiters and answers none.

*Seasons 5–6.* Twelve cohorts of the poor starve across two seasons while the King's ledger counts their stores. Baralta, who has refused every approach, now commits, in s5, to Torvi Heljason's plot against the Confessor and to Maret Uln's plot against Vaynard, and at s6 lays her own against the King, inviting Torben. In the same season Almud is enrolled in Maret's plot against Vaynard by someone else's recruitment, and never learns it.

*Season 7.* Nothing resolves. The King is King, the Duchess Duchess, the Duke Duke, the Confessor Confessor.

| claim | status | engine state | gap |
|---|---|---|---|
| Baralta commits to Torvi's plot (target `off_confessor`) and Maret's plot (target `off_duke_varfell`) at s5 | recorded | commit Tenures on the plot objects, s5 | none |
| She lays a plot against `off_king` at s6, inviting Torben | recorded | `plot.laid` Partial | the plot never fires; no event follows from it |
| "Baralta, who had refused every approach, now commits" | constructed | refusals recorded; the engine records no decision to *change* stance | **no motive layer** — her stance and pursuits are unchanged s0→s7 in this seed |
| Almud joins Maret's plot "without learning it" | constructed | commit Tenure on the plot at s6, no Almud act at that point; no claim in his ledger | the *without learning* is true of the ledger, but the engine has no mechanism that makes it a story: nobody uses it |
| Twelve cohorts starve while the King counts stores | recorded | `person.died` ×12 cohorts; Almud holds 277+ `stores:grain` and 10–18 `shortfall:grain` | the juxtaposition is mine; the engine attaches no consequence to Almud's holding the claim |
| Zoe's army arrives unopposed | recorded | `march.declared` s2 → `field.unopposed` → `army.arrived` | arrival changes nothing downstream |
| Vaynard holds T4, T12, T13; Voss holds T17; Strand held T8 s1–s3 | recorded | Tenure rows | the lordships have no recorded function |
| Nobody changes place or seat | recorded | stasis check | this is the finding |

### Seed 2 — "The seventh season"

*Seasons 0–1.* Frieda Kessler, the guild leader, lays a plot against the Duchess (s0) and invites Nessa Grindvold. In s1 Vaynard lays his own against Baralta, inviting Björn Holdar, and gets the strongest result the dice give. Njal Torberg declares war at `terr_T4`; every principal is told, and none answers.

*Seasons 4–7.* Edeyja, who belongs to no faction, challenges the Duke of Varfell four seasons running; Nessa Grindvold challenges the Duchess six times. Neither principal replies. Nessa's plot against Baralta gathers five commits, including the guard of the Duchess herself (s5) and Hedda Kronvald (s6).

*Season 7.* In one season the world appears to move. Almud, who has tried for seven seasons to confer other chains' lordships on himself and been refused each time, succeeds at last: he confers T17 on Queen Lenneth. Baralta tries to revoke it and is resisted. The same season Baralta lays a plot against the King and invites Vaynard, the one man who might be expected to want it.

| claim | status | engine state | gap |
|---|---|---|---|
| Almud's first successful cross-chain confer is at s7 (T17 to Lenneth) | recorded | `confer` Success s7; earlier ~8–11 attempts refused `confer.across_chains` | **the refusal is a rule about chains (`verb_table.yaml:342-346`), the success is not explained by anything in the world**; I cannot tell the reader why s7 differs |
| Baralta's `revoke` is "resisted" | recorded | `revocation.resisted` | an authentic Failure kind, the only revoke she makes that is not `revoke.unauthorized` — the one place a rule produced a story |
| Baralta lays a plot against the King at s7, inviting Vaynard | recorded | `plot.laid` Success; her commit is on the plot | |
| "…the one man who might be expected to want it" | constructed | **Vaynard's commit is not on the plot**; he is not recorded as accepting | the invitee is simply the one invited; the engine has no model of who would want it |
| Edeyja challenges Vaynard s4–s7; Nessa challenges Baralta ×6 | recorded | `challenge.issued` events | an `accept` row exists (`verb_table.yaml:1247`) and some challenges are accepted at seeds 1, 3 and 4; I did not trace whether these particular challenges were; a fought duel settles nothing |
| Njal's war reaches all four principals as a claim | recorded | `war.declared` claim in each of the four ledgers, s1 | claim received, no verb used |
| Frieda's plot "invites Nessa" at s0 | recorded | `plot.laid` | the two later appear on opposing sides; the narrative of a falling-out is mine |

### Seed 3 — "The Crown against Hafenmark" (the richest)

*Seasons 0–2.* Two plots against the Confessor are laid at s0, by Olaf Geirson and by Torvi Heljason, and both invite the Duchess. In s1 Baralta commits to Torvi's. Meanwhile lordships begin to change hands: the Queen takes T10 (s2), Sigrid Torsvald T7 (s2) and T17 (s1), Hedda Kronvald T8 (s1), Vaynard T13 (s2).

*Seasons 3–5.* Queen Lenneth lays a plot against the Duchess at s3 and draws eight into it: Gerik Strand, Elske, Torben, Kolbrun Thale, Wilhelm Voss, Hedda. Kolbrun's own plot has six. Almud is enrolled in Nessa's plot against Vaynard at s3 and in Maret's against the same man at s5. T10 passes from the Queen to Sigrid (s4) and then to Elske (s6).

*Season 6.* The crown's coalition has not moved, but something in the Duchess has. Three times she has watched a forgery done — Torben's at s0, and then Elske's and Sigrid Torsvald's at s6 — and her scar on the element *solmund orthodoxy* has risen from one to three. At s6 the element is gone from her convictions. In the same season she confers Vaynard's T12 lordship upon Princess Elske, the engine's one cross-chain success by her.

*Season 7.* Baralta lays a plot against the King, inviting Wilhelm Voss, who is already in the Queen's plot against her.

| claim | status | engine state | gap |
|---|---|---|---|
| Baralta's conviction `solmund_orthodoxy` is dropped at s6 (2→absent) | recorded | snapshot s5→s6 | the only character change I found, besides seed 4's |
| It follows from witnessing forgeries (scar 1→2→3) | recorded for scar; **constructed** for cause | scar events at the element; three forgery witnessings | the correlation is real, but I have not shown from code that scar crosses a threshold to drop a conviction — section 6 shows the engine does not support it |
| That change *explains* the plot at s7 | **constructed** | `plot.laid` s7 follows; no causal link in the event `causes` | no link in the engine; the narrative is mine |
| Wilhelm Voss sits in both the Queen's plot against Baralta and Baralta's against the King | recorded | commits on both plot objects | **a plotter in two opposed plots has no recorded divided loyalty** |
| Almud commits to Nessa's plot (s3) and Maret's (s5) | recorded | commit Tenures | no act of his; recruitment by others |
| Baralta confers T12 on Elske at s6 | recorded | `confer` Success | proves cross-chain conferral can succeed |
| Torvi's and Olaf's plots at s0 invite Baralta; she commits to Torvi's at s1 | recorded | `plot.laid` s0; commit s1 | the plot that Himlensendt might notice leaves him with no claim of it |

### Seed 4 — "Two throne plots"

*Seasons 0–2.* Nessa Grindvold, who is not of any court, lays a plot against the King himself, and by s5 it carries six: Sigrid Torsvald (s0), Annika Feldhaus and Joren Bergvall (s3), and Gerik Strand and Wilhelm Voss (s5), the last two Baralta's own vassal lords. Vaynard takes T11 (s1); Torben T8 and Maret T12 (s2). Baralta watches three forgeries (Gerik s1, Hedda s1, Gerik s2); by s2 her orthodoxy is gone.

*Seasons 3–6.* Vaynard lays a plot against the Duchess (hold from s3) and draws four commits, among them Njal Torberg (s4), the guard of the Duke (s6) and the Queen (s7). In s4 Baralta lays her own plot against the King, alone. Nessa challenges Baralta seven times and Torben three.

*Season 7.* A duel. The prince Torben's body falls from 1000 to 696 to 348 and Nessa's to 675. Nothing follows. In the same season the Duke of Varfell, attempting to raze, razes himself and is refused.

Himlensendt's single success of the whole study — a `plot.laid` against Yrsa Vossen (s5, Overwhelming, inviting Arnlod Olafsson) — has no sequel.

| claim | status | engine state | gap |
|---|---|---|---|
| Two plots against `off_king` run concurrently (Nessa, six commits; Baralta, solo) | recorded | plot objects, commits | the only seed where the throne is the object of two coalitions; still never fires |
| Two of Baralta's vassal lords sit in Nessa's plot against the King | recorded | Gerik Strand and Wilhelm Voss commits (s5) | **vassal commits against the liege's liege carry no consequence to the lordship** |
| Baralta's orthodoxy is dropped at s2 after three witnessed forgeries | recorded | snapshot, scar events | as seed 3 |
| Her plot against the King (s4) follows from that | **constructed** | 2 seasons later; no `causes` link | as seed 3 |
| Duel s7, Torben 1000→696→348, Nessa 675 | recorded | body values | **a prince at 35% body has no recorded sequel: no event, claim or office change** |
| Himlensendt's `plot.laid` against Yrsa (s5) | recorded | Overwhelming | no follow-up on the plot |
| Almud razes himself (`raze.failed`, s6); Vaynard `raze.refused` (s7) | recorded | events | the chooser aims `raze` at its own actor; target selection error, not a story |

---

## 4. Character arcs: evidence for and against

**What there is.** Two recorded changes in a principal over the 4 principals × 4 seeds × 8 seasons of the study (128 principal-seasons): Baralta's conviction drop (seed 3 s6, seed 4 s2), each preceded by three witnessed forgeries, each followed by a plot against the King (seed 3 s7; seed 4 s4). In both seeds Baralta lays a plot against the King *after* her orthodoxy has gone. In seeds 1 and 2, with no conviction loss, she also lays plots against the King (s6; s7) — **so the conviction loss is not necessary for the plot**, and I should not claim it is sufficient on two samples.

**What is not there.** Almud's, Himlensendt's and Vaynard's convictions, pursuits and stance do not change in any seed. `arc.read_arcs` returns 0 arcs on all four seeds because no `on_thrust` input is authored (`thrust_axes` is B10-05); the instrument for the question cannot answer it today.

**Depth/legibility.** *Depth*: very low. A character's recorded interior is fixed apart from one element on one person, (section 6's draw reading is withdrawn in the errata). *Legibility*: the Baralta conviction event is the one place a reader can say "this happened to her and then she did that"; it is legible but its causal link is mine.

---

## 5. Era, regime, strife, chronicle

**Era.** Defined in `engine/season/queries/world_q.py` as the realm's one flow; `strife.py` reads it. Seeds 1 and 2 open their eras on the outside war (OW); seeds 3 and 4 open them on `compliance.withheld`, i.e. ordinary refusals. Era counts: seed 1: 3 eras, 1 of 4 strands concluded, open era 86 moves. Seed 2: 1 open era, 104 moves, 2 of 8 concluded. Seed 3: 3 eras (2 concluded). Seed 4: 2 eras (1 concluded, 1 open at 93 moves). Era *naming* from `arrangements.yaml` (plain / age_of_faith / mercantile) is a cell-delta table the social-contest rite wrapper consumes; **I found no code that derives an era or a regime from world state.** A player has no sentence "we are in an Age of Faith" to read.

**Regime.** Crown / theocracy / commune are cell-delta tables (`arrangements.yaml:236-249`). `regime_gain=0.5` (`data/fixtures.py:1313`) governs witness credit. **No docketed hearing, sitting or verdict event occurs in any of the four runs.** [CORRECTION: the regime and strife tables are read in play: every `speak`, `argue`, `lie` and `tell` act resolves through `proceeding_input` (`sigma.py:2218`), 148 calls in one season at seed 1, always at the constants `plain`, `crown`, `peace` (`sigma.py:1942`).] `date.scheduled`/`date.fired` do appear in seeds 2–4 (Frieda Kessler's `convene`) and `matter.lapsed` in seeds 3 and 4, but no sitting results. What does not run is a docketed trial; the tables are read, at their default row, by speech acts.

**Strife.** `strife.py` classifies Events into 40 codes (`strife_moves.yaml`).

| seed | strands | eras | concluded | leave-and-rejoin |
|---|---|---|---|---|
| 1 | 4 | 3 | 1/4 | 0/4 |
| 2 | 8 | 1 open | 2/8 | 0/8 |
| 3 | 4 | 3 | 1/4 | 1/4 |
| 4 | 3 | 2 | 0/3 | 1/3 |

The study the instrument cites has 74 of 102; these seeds do not approach that. All four seeds: every strand ends off the flow; all 16 drawn links show 0 or UNREACHABLE (DR, DA and FA are unreachable); 13 of 312 route pairs end `-> DN` with no act route. **Legibility defect:** in seed 1, 145 of 149 `tenure.closed` events are caused by `oblige` acts (staffing churn), and the strife map reads `tenure.closed` as BR/RV ("breach of right" / "grant revoked"). A reader of the strife table sees dispute where the engine did routine rostering. [ASSUMPTION: the 145 are routine churn — they are caused by `oblige`, an act of assigning duties; I did not open each.]

**Chronicle.** Deepest cross-person chains:

| seed | depth | consequence acts | chain |
|---|---|---|---|
| 1 | 3 | 832 of 4065 | Vaynard establish → Dalla Virke oblige → Annika Feldhaus challenge |
| 2 | 3 | 796 | Baralta establish → oblige → Joren Bergvall challenge |
| 3 | 4 | 905 | Baralta establish → guard oblige → Vaynard establish → people of Valorsplatz oblige |
| 4 | 4 | 842 | similar |

All the deepest chains are institutional staffing. None surfaces a plot, the war, the famine or the duel. `--chains --min-depth 3` ends in: seed 1: 4 (challenge ×2, record ×2); seed 2: 3; seed 3: 18; seed 4: 40 (duty.probation 21, duty.taken 17). **The chronicle reports the most-connected thing, and in this engine the most-connected thing is bureaucracy.**

---

## 6. Motive legibility (from `Scene.decided`, 829 principal acts across the four seeds)

`Scene.decided` names the term that separated the chosen act from its alternatives (`w.acts.scene_of(act_id)`; run via `tools/dump_motive.py`).

| seed | acts by the four | decided by `draw` | Almud | Himlensendt | Baralta | Vaynard |
|---|---|---|---|---|---|---|
| 1 | 214 | 171 | 51/51 | 46/51 | 45/56 | 29/56 |
| 2 | 204 | 137 | 50/55 | 39/49 | 27/52 | 21/48 |
| 3 | 210 | 166 | 54/55 | 37/47 | 40/53 | 35/55 |
| 4 | 201 | 154 | 44/53 | 43/46 | 37/49 | 30/53 |
| all | 829 | 628 (75.8%) | | | | |

(Per-principal cells are draw-decided acts over that principal's acts in the run; the denominators match section 2.)

**Reading (withdrawn in part; see the errata).** `decided == 'draw'` covers an outvoted score or a tie, and the realm base rate is 53–66% by design (`choose.py:1105-1112`); the claim below that "three acts in four" were chosen without character is wrong, since most ties are among candidates of one verb (the verb was score-chosen and the operand drawn). The per-principal counts are as recorded. Almud's acts are draw-decided in 44–54 of 51–55 per run; his pursuit appears in 1–9 acts per seed. Vaynard is the most character-driven (stance or fit takes part in 27 of his 56 acts in seed 1), Himlensendt the least.

**Baralta's plots against the King.** Her `conspire` acts in s4–s7 are decided by `draw` in all but a few: two `stance` acts in seed 1 (s5), two `pursuit+stance` acts in seed 4 (s6); the rest, including the s6/s7 acts of seeds 1–3 and the s7 act of seed 4, are draws. [ASSUMPTION: I did not isolate which of these acts carried the King's office as target; the dump records the occasion, not the plot id.] In seeds 3 and 4 the plot follows her conviction loss, but the deciding term of her late `conspire` acts is mostly a draw, not the lost conviction. **The construction in section 3 that her plot "follows from" her loss of orthodoxy is therefore not supported by the engine: it is a narrative I supplied.** Her occasions are mostly her own recorded `interview.declined` claims (seed 1: s3–s5), `plot.refused` claims (seed 2: 29 of the four principals' acts) or `seen` claims.

**Famine as occasion.** My earlier statement that no principal acts on grain stands for *verbs chosen*, but the claim is not unseen: `shortfall:grain` is the recorded occasion of 15–24 principal acts per seed (81 of 829 across seeds 1–4: covenant 27, issue 18, argue 18, confer 12, conspire 6). All 81 are decided by draw, and none is a grain verb. The count of 81 is unverified as an occasion of any consequence: the occasion is the question that opened the deliberation, and a newest-claim coincidence is not a decision (plan (d)). [CORRECTION: section 2's "no principal acts on grain" — the famine is the stated occasion of 81 acts, none of them a response.]

---

## 7. Gap between construction and engine state — summary

| what the narrative needs | what the engine holds | size of gap |
|---|---|---|
| a reason a principal does a thing | `Scene.decided` terms and pursuits exist; no authored thrust (`arc.read_arcs` = 0) | large |
| a plot that resolves | `plot.laid`/`joined`/`refused` only; no succession event in four runs | total |
| a duel with an aftermath | `accept` exists and duels are fought; a fought duel causes deposits only | total |
| a covenant delivered and in force | acceptance is the counterparty's `commit`; `record.given` 0–1 a seed | near-total |
| a famine that costs a ruler something | cohorts die; rulers' ledgers hold the shortfall; no verb is chosen | total |
| a war that costs a ruler something | marches arrive unopposed; no battle in any seed | total |
| a duel with an aftermath | bodies drop; nothing follows | total |
| a forgery with content | forged records have `subject_matter=None` | large |
| an investigation of the King with a finding | 14–25 `conclusion.reached`/cover/survey events per seed about Almud, with no stated content | large |
| an era or regime a player can name | cell-delta tables only; no deriver found | total |
| a principal who changes | one element, one person, two seeds | near-total |

---

## 8. Defects, worst first

1. **No consequence layer for the top of the tree.** Plots, challenges, covenants, wars, famine and a duel all terminate without effect on the four principals. (Evidence: stasis check, section 1.)
2. **Principals act on the wrong objects.** Almud razes himself once (seed 4 s6; 15 more `raze` acts are aimed at him by others), confers cross-chain seats he has been refused eight to eleven times, and utters dispensations whose terms are the string 'Valorsmark'. Baralta makes 12–14 `revoke.unauthorized` against offices she has no right to revoke. Himlensendt conspires against Yrsa 3–10 times with one success. The chooser spends most acts on refusals: about 2,100–2,500 of ~4,040 acts per seed end in a `*.refused` kind.
3. **The engine's most-connected chain is staffing.** The chronicle instrument and the strife instrument both read routine rostering as the realm's story.
4. **Regime/era/strife are constants in play.** The tables are read (148 `proceeding_input` calls in one season at seed 1) but always at `plain`/`crown`/`peace`; no docketed hearing runs.
5. **Authored "concerns" rows from `npcs.yaml` never become interactions** (Vaynard concerns NPC-021 Himlensendt; Almud concerns NPC-071 Torvi, and so on).
6. **Knowledge asymmetry produces no drama.** Targets of plots hold no claim of them; a plot against a ruler cannot be answered by that ruler because he cannot know it.
7. **Famine is the same twelve cohorts every seed.** [UNVERIFIED: whether this is by design or because the cohorts are the only populations the hunger rule reaches.]

What held up: determinism (four of four reproduced from the event-id sequence), and that the engine produces enough structured events (plot objects with commits, lordship Tenures, scar on convictions, dated challenges) that the four seeds *can* be told as stories; the missing part is the engine acting on them, not recording them.

---

## 9. Tags

- [ASSUMPTION: "act writes state" means one of its non-consequence events carries a non-empty `changes` — the ratios in section 2 are a proxy.]
- [ASSUMPTION: the 145 `oblige`-caused tenure closures in seed 1 are routine churn — read from the `causes` link, not each event.]
- [ASSUMPTION: "none moves" refers to `place` as the dump records it; I did not check body-level position.]
- [GAP: eight seasons per seed; later seasons grow costly (24 s → 130 s each), and I did not run beyond s7.]
- [GAP: I did not trace every caller of `regime` in `seam/wrappers/sigma.py`; the "no deriver" claim rests on a grep of `queries`, `loop`, `boot` and `modules/social_contest`.]
- [GAP: dump `payload` was truncated at 700 chars (v2); some act detail is not seen.]
- [GAP: Himlensendt's and Almud's per-seed narratives rest on fewer distinguishing events than Baralta's and Vaynard's; the engine gives them less to do, but I did not read every one of their acts individually.]
- [CONFIDENCE: medium — `plot.joined` and `commit` semantics: I read the commit Tenure on the plot object as membership, not as a recorded intention.]
- [NULL: no hearing, sitting or verdict event in any of the four runs; no `succession.claimed`; no named-person death.]
