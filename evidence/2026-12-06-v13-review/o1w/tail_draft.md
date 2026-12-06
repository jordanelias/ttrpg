
## DECISIONS THAT OPERATE ARBITRARILY (each with the missing input or term)
| # | decision | how it is made today (measured) | the missing input / term |
|---|---|---|---|
| 1 | whether any GOVERNANCE/TURNOVER act is done (confer, revoke, establish, convene, requisition, succeed, march, move, work, restore, dispatch, retain, found) | never: scored by temperament cells alone (median -0.13..+0.02) against a stance-led top median 8.0; attempted 0 at seeds 0-2 (move 1 at seed 2) | an OUTCOME term (X1 `stake`): the occasion the world already judged ("vacant seat you may fill", "matter awaiting", "larder in purview", "live-war town") valued on the regard ladder, priced by the same odds/refusal factors |
| 2 | which of ~11 exactly-tied top candidates is done | the keyed Gumbel draw (48-51% of deliberations are exact ties at the top; 85% decided by the draw incl. outvoted) | nothing distinguishes them; X1 reduces ties only where a stake exists; elsewhere the tie is honest indifference |
| 3 | WHOM an act is done to/with (argue's/tell's/covenant's hearer, conspire's invitee, confer's conferee) | formation order = sorted person id (row A10, measured: every head group took hearers 0..k in sorted-id order): the draw key omits the counterparty and the stable sort keeps the first-formed | a counterparty input: `fit` for confer (dial 0.0), presence for hearers (`telling_hearers: known` offers the absent), and the counterparty in the draw key |
| 4 | examine, sabotage, comply, construe, evade/defy (zero-only verbs) | scored 0 on every term; placed only by the draw | alignment cells (data) and, for comply/evade, X1 (`writs_addressed` is their occasion) |
| 5 | forgive | always negative (-2.0 max); never chosen | a non-grudge motive: `regard_sign: 0` + cells (data) |
| 6 | who an officer seats (confer) when he does | `fit` 0.0 -> all conferees tie | `confer_fit_weight` > 0 (data), only after X1 makes confer reachable |
| 7 | whether a refused argue is retried | refusal memory never reaches it (pursuit 0 => factor unread); 131/172 refused at seed 0 | admission_weight on stance (or on X1) |
| 8 | whether a contested regard-led act is worth its odds | stance unpriced by believed chance | odds_weight on stance/X1 (S: one pricing for every value-bearing term) |
| 9 | what a hungry steward does about the shortfall he attends first | attention orders it (tier 1, -need), the score does not read it | X1's need gate (`places_named`/`larders_in_purview` answered only under a held shortfall claim) |
| 10 | which seat a man binds himself to by `oblige` (166 of 457 acts at seed 0; 164-165 at seeds 1-2) | a uniform draw over ~28 told-of seats: stance reads regard toward the SEAT id (0); `p.....` on 10,235 of 10,657 oblige candidates | the ROLE reading H-195 names (regard toward the holder his ledger names: `person_q.holders_named`), row A18 |
| 11 | which verb wins a tie when nothing is valued | the verb with the most distinct subjects (one Gumbel per (verb, subject)): oblige's ~28 seats | not at the draw; X1 + A18 shrink the tie set |

## SUBSYSTEM I/O SUMMARY — THE CHOOSER (decision/ + the question/occasion projection that feeds it)
| direction | item | supplier / consumer (file:site) | status |
|---|---|---|---|
| IN | the person's interior (pursuits, stance rows, ledger, tenures, body, manner) | loop/deliberate.py:150 `interior_of` <- characters (cast pursuits), witness (ledger), combat/march (body, grudge rows), social contest (`argue` -> Person.pursuits) | SUPPLIED |
| IN | Question[] (referents, classed occasions, about, bands, mandatory) | queries/world_q.py:6072 `questions_for` at barrier 2 (loop/driver.py:254-262) | SUPPLIED — but the occasion's NAME is dropped at `_stamped` (world_q.py:5827) |
| IN | the VALUE of an act's outcome for a stake the person holds | — | **MISSING** (no term; X1) |
| IN | the goal's OBJECT (what state meets a goal) | world_q.aim_state/goal_referents (world-side) -> only as referents of the `need` question | MISSING as value (aim/duty read the goal's pursuits, not its object) |
| IN | shortfall / hunger | loop/matter shortfall claims (SHORTFALL_PREDICATE) | read for attention (world_q:5931) and operand (options:1368); MISSING as value |
| IN | believed odds | seam/wrappers/sigma.believed_chance via View.odds (deliberate.py:150) | SUPPLIED; applied to pursuit only (A7) |
| IN | verb declarations (requires, class, counterparty, regard_sign, writes_by_degree, emits) | data/verbs.py <- verb_table.yaml | SUPPLIED |
| IN | alignment cells | rosters.yaml tables.alignment | SUPPLIED; 25/70 rows empty; bounded (max pursuit 2.04) |
| IN | conferee fitness | offices.yaml capability + person_q.believed_capability | SUPPLIED; dial 0.0 (A3) |
| IN | danger | sigma believed_estimate + budget.body_band_penalty | SUPPLIED; dial 0.0 (A5) |
| IN | the draw | boot/chooser.py draw_factory (state/ids) | SUPPLIED |
| IN | a hearer's presence | person_q.present_persons (arm `seen_since_move`) | SUPPLIED but not selected (`known` ships, B5) |
| OUT | Scene[] (acts: payload, via, after, occasion) | loop/deliberate.py (release per lap) -> loop/resolve.py (fold) -> loop/witness | CONSUMED |
| OUT | the 18 turnover acts | governance (state/gate may_fill, `_req_confer`), settlements (larders, sites), mass battle (march fold), court (convene -> docket) | **ORPHANED SUPPLY CHAINS**: each consumer is built and waits; the chooser never emits the act |
| OUT | Scene.decided | harness/chronicle.py, probes (instruments only) | instrument-only (no engine consumer, by design) |
| OUT | Scene.forgone | loop/resolve.py:928-935 (`scruple.overridden`) | always () at ship (refusal_axis None) |
| OUT | View.claim_ids | nothing in game (harness asserts; sheet copy) | ORPHANED (C4) |
| OUT | score_parts voices | harness/chronicle.py; tests | instrument-only (player surface) |
| OUT | declared intents (told claims) | loop/witness (would deposit) | OFF (intent_disclosure 0) |
COMPANIONS: characters (pursuits, regard); epistemics/witness (claims, refusals, tellers); social contest (argue/covenant/petition; pursuit.moved);
governance (seats, writs, docket, vacancies, recalls); settlements (shortfall, larders, crossed/works sites); mass battle (war_fields, march);
personal combat (disputes, wounds, grudges -> forgive); world clock (bands, occasions).
WHAT THE OTHER SUBSYSTEMS NEED FROM THE CHOOSER THAT NO SITE PROVIDES: governance needs a chosen confer/succeed/revoke/establish (succession and
appointment never happen: 0 tenure.opened at seeds 0-2); settlements need migrate/requisition/restore/work answering a shortfall or a crossing; mass battle
needs march/declare answering a live war; personal combat needs forgive to close a feud (negative by construction); the court needs convene (0 date.scheduled).

## NERS OF THE CHOOSER'S I/O, ALL SIX DIRECTIONS (definitions CLAUDE.md §0.06; E scored last as a ratio)
- TOP-DOWN (premise "people want things and act to get them" -> code): the premise dies at one site — no term reads what an act achieves (A1-A6); every
  link below it (occasion producers C6, formation B6/B7, fold, effects) is built and waits.
- BOTTOM-UP (code -> premise): the most exercised outputs serve no premise a player reads: 166 obliges/season to a drawn seat (A18), argue to the
  alphabetically-first known persons, 76% refused (A10, B5), ~9,000 confer candidates/season scored and discarded (B2).
- VERTICAL (person <-> faction <-> realm): the person scale chooses; the faction scale (march, declare, establish, confer) is formed and never chosen,
  so no vertical hand-off exists to zoom to.
- LATERAL (across subsystems at one scale): epistemics -> chooser HOLDS (claims raise 85% of questions); settlements -> chooser NARROWED (a shortfall is
  attended, not valued: C2/E3); governance -> chooser BROKEN (vacancies offered, not valued); combat -> chooser BROKEN on the closing side (forgive, B4).
- HORIZONTAL (across seasons): nothing the chooser does accumulates into a threshold: 0 turnover Events at seeds 0-2, season 1.
- DIAGONAL (a personal act -> another subsystem at another scale): a death closes a seat (tenure.closed 1-4/season) -> `vacancies` stamps it for the
  conferrer -> confer scores ~0 -> nothing. Broken at the chooser.
- N: the score layer is necessary (cut it and nothing chooses); the six terms are not each necessary: aim/fit/risk ship 0 (false N-lines until X1);
  the stance term is a true N-line (A5 L2: cut it and oblige floods). R: the no-player half fails at the response side (0 turnover), and completeness fails
  at the extremes (forgive negative by construction; a refused argue never discounted; a tie won by subject count). S: two ladders in one sum (stance
  4-10, pursuit <= 2.04 by bound) and two pricings (odds/refusal on pursuit only) — calculations inconsistent in methodology. E (ratio, last): ~4,300
  lines of decision/ plus the stamp yield, in 85% of deliberations, a draw among ties; overhead is high against what N and R found.
