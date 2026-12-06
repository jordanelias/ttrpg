# C-FAMINE — flagship chain premise check: FAMINE

Agent C-FAMINE. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_famine/.
Method: premise-check SKILL (STEP 0 → 7). O written below BEFORE opening notes or code for this chain
(caveat: the caller's prompt already named code facts — O7's 23/38 shortfall, the 4-season treasury, refusal counts,
hunger_loss/famine_loss = 0, the scale inversion — so O is not perfectly blind; it is written from the words, and those
facts are treated as claims to re-run, not as O).
Status: IN PROGRESS — written incrementally.

## STEP 0 — FRAME
PREMISE (verbatim, the caller's sentence): *"When the harvest fails or stores run out, people go hungry; the hungry ask their
lords for relief, move to where there is food, steal, or rise; the lords answer with grain, taxes, force or neglect; and some
of the hungry die, which changes who rules and who is loved or hated."*
Scope: SLICE named by the caller — entry link = the harvest (production, weather/season) and the stores; exit link = the
political consequence of the deaths (who rules, regard) and the record of it. Season-loop scale (engine/season).

## STEP 1 — CHAIN (links, in play order; provisional dependencies in [ ])
| # | link (plain sentence) | deps |
|---|---|---|
| L1 | HARVEST: land yields food each season; the yield varies — by season (winter lean, autumn harvest) and by bad years (blight, drought, war on the fields); a harvest can FAIL | — |
| L2 | STORES: what is not eaten is kept (granary/treasury); stores are drawn down when eating exceeds yield and refilled by surplus; they can RUN OUT | L1 |
| L3 | HUNGER: when yield + stores < what people eat, the people go hungry — a state the world holds per community, proportional to the gap | L1 L2 |
| L4 | CLAIM ON THE LORD: hunger becomes a need the hungry can press — a petition for relief addressed to their lord (the one with grain/authority over them) | L3 |
| L5a | MIGRATE: the hungry may move to where there is food (a fed neighbour, a city); movement goes from famine toward food, not the reverse | L3 |
| L5b | STEAL: the hungry may take food (theft, raid on stores/granaries); it moves grain from someone to them | L3 |
| L5c | RISE: hunger raises unrest; past a point the hungry riot or revolt against the lord | L3 |
| L6 | THE LORD ANSWERS: the lord receives the petition and chooses among grain (relief from his stores), taxes (remit or press harder), force (suppress) or neglect (ignore) | L4 (L5c) |
| L6a | GRAIN: relief moves food from the lord's (or a fed place's) stores to the hungry; the hunger falls | L6 |
| L6b | TAXES: the lord lowers (relief) or raises (exploitation) what he takes; it changes what the hungry keep | L6 |
| L6c | FORCE: the lord suppresses unrest/riot by arms; unrest falls, regard falls, people may die | L6 L5c |
| L6d | NEGLECT: the lord does nothing; hunger continues; that is itself visible and remembered | L6 |
| L7 | DEATH: some of the hungry die — in proportion to the depth and length of the shortfall; population falls | L3 |
| L8a | WHO RULES: deaths (and risings) change who rules — a dead holder vacates a seat, a successful rising deposes a lord, a depopulated place loses standing | L7 L5c |
| L8b | LOVED OR HATED: the hungry and their kin regard the lord better if he relieved them, worse if he neglected or crushed them; that regard is read by later decisions (loyalty, rising, defection) | L6* L7 |
| L9 | RECORD: the Event log tells the story — harvest failed; X went hungry; X petitioned Y; Y gave grain / refused; N died; X hates Y | all |

## STEP 2 — ORDINARY ACCOUNT (O), written from the words before reading notes or code
| # | O predicted (E-classes that apply) |
|---|---|
| L1 | E4: yield ∝ land/workers; E6: varies with the season (winter yields little, harvest season most) [GENRE: seasonal cycle], and some years fail (a draw or an event) — "the harvest fails" implies a failure state exists; E9: a place with no fields yields 0 and must import; E12: a constant yield every season with no failure possible makes "harvest fails" a dead word |
| L2 | E8: stores = previous stores + yield − consumption − outflows; surplus refills; E9: stores floor at 0 ("run out"); E6: a place with a persistent deficit runs out after stores/deficit seasons; a place in surplus never does |
| L3 | E4: hunger depth ∝ shortfall/need; E3: the hungry are a definite set (the cohort/settlement whose stores are empty); E9: zero shortfall → no hunger; E10: hunger is visible in state and log |
| L4 | E1: the hungry (or their headman) may petition; E3: addressed to THEIR lord — the holder with authority over them or with grain (not to themselves); E2: one act with author, addressee, time; E4: deeper hunger → more likely to petition [GENRE: CK/Banished-style] |
| L5a | E4: the hungry are offered "move" toward fed places; movement direction famine → food; E11: fed people do not migrate INTO a famine (or only rarely, for land); E8: population leaves the source and arrives at the destination; E5 the destination may refuse |
| L5b | E2/E8: theft moves food from a holder to the thief; E5: the victim may catch/punish; E4: hungrier → more likely to steal |
| L5c | E4: unrest rises with hunger (and length of it); E9: past a threshold → riot/revolt act; E10: rising is an event; the rising targets the lord |
| L6 | E1: the lord (the holder with authority/stores over the hungry) answers; E3: the petition reaches the lord; E5: the lord may refuse (neglect) and refusal is visible; E4: a lord with grain and regard for his people answers with grain more often |
| L6a | E8: grain leaves the lord's stores and arrives in the hungry's stores; E4: hunger falls by the amount given; E9: a lord with no grain cannot give it (refused visibly) |
| L6b | E4: lowering tax leaves more food with the hungry; raising it takes more; E11: remit and levy are opposites |
| L6c | E4: force lowers unrest/ends a riot; costs regard; may kill; E5: the hungry may resist |
| L6d | E2: neglect is legible as the absence of relief over time (or an explicit refusal); E4: it is remembered (regard falls) |
| L7 | E4: deaths ∝ depth × duration of the shortfall; proportion should be scale-invariant (a big town and a small town with the same per-head shortfall lose the same fraction); E6: starvation takes time (a season of hunger before deaths, or deaths growing with time); E8: the dead leave the population (fewer mouths → deficit shrinks); E9: a fed cohort dies 0 |
| L8a | E4: deaths among holders vacate seats (if holders can starve); a successful rising deposes or kills the lord; a depopulated settlement loses levy/standing; E10 traced in log |
| L8b | E4: regard toward the lord rises with relief, falls with neglect/force/deaths; E11: relief and neglect move regard in opposite directions; the regard is READ by later decisions (rising, loyalty, defection) — a regard nobody reads is dead (E12) |
| L9 | E10: the log names harvest failure, hunger, petition, answer, deaths, regard change, with causes[] tracing death → hunger → shortfall |

## STEP 2b — THE NOTES IN AGGREGATE (N), read after O
Read: docstrings of `queries/world_q.py::subsistence_draw` (the cohort exemption), `harness/scarce.py` (module + `run`),
`loop/effects_information.py::_eff_petition`, `loop/effects_governance.py::_eff_requisition`, `loop/matter.py::_die`,
`queries/person_q.py::regard/legitimacy/stability/attributed_deeds`, `queries/world_q.py::plot_targets`, `harness/strife_moves.yaml`;
hole_register rows H-57, H-160, H-168, H-186, H-195, H-234, H-280, H-299, H-304, H-305, H-338, H-527/528, H-548; and the evidence
files o7.md (E1, D1, D3, M1, S2, M-b), g4.md (E7b R6/R7, E8 R4), x4.md (E-1, E-2), o2.md (petition), p1_A4.md.
N says, in plain words:
1. HARVEST: yield is per producing Site × condition × a per-territory weather band (Failure ×0.4); the season terms exist but ship
   flat (B98.30 BLOCKED on Jordan's values); the regional drought (`season_spell_draw`) and the Feldmark famine card
   (`tensions.yaml: tension_feldmark_famine`, `build_realm(tensions=False)`) ship off.
2. STORES: non-producing towns eat by the larder walk up to the treasury above (`larder_walk: through`); every treasury is seeded once
   with `granary_seasons` 4 seasons of its deficit (H-527); nothing refills it (04 F.18: a tax must be a verb, not a MATTER clock).
3. HUNGER is a cohort's alone: RULED ED-IN-0255 (Jordan 2026-09-18) — "lords and guild members" do not eat; a cohort thinned to
   weight 1 leaves the draw (H-548, RULED by precedent). A shortfall is reported ONCE (chronic dearth silent, D-69) as a claim to
   those present, the holder (`hold`), and seat purview (v9 IN-22).
4. CLAIM ON THE LORD: a petition is a Record addressed to `to`; "WHAT THIS DOES NOT BUILD: the two closers" (withdraw/deny);
   H-280: every computed petition addresses the person it concerns; H-299: the addressee learns nothing, nothing returns, a petition
   can go downward. Known limit.
5. MIGRATE: H-168 — formed wherever `move` is, refused every time in shipped worlds; the destination channel (`places_named`) names
   only places the ledger holds; the motive is B44.04/.05 (unbuilt).
6. STEAL: no verb (none of the 70 rows is theft/raid/loot; `seize` takes a whole settlement and needs a seat).
7. RISE: the strife instrument reads OP (rising) as march/seize by side R; `plot_targets` returns () for a cohort ("a population
   plots nothing"); `challenge` likewise (world_q.py:5751); `stability` counts shortfall/unrest claims and is read only by
   harness/storybar (H-234: degenerate); GD-3's insurgency trigger has its first condition only (H-186).
8. LORD'S ANSWER: grain = `transfer`/`give`; tax = `requisition` (the only upward flow; amount `default_transfer_amount` 1);
   force = `arrest` (needs a warrant) / `fight` (needs co-location); neglect = no act. The walk is "relief with no reliever"
   (g4 N-4: SILENCE BEATS DECISION).
9. DEATH: per_cohort loss scales with headcount (H-305); `famine_loss` 0 (whole cohort dies at once); `body_mend` False;
   `tend` restores a starving cohort with no food (H-304).
10. CONSEQUENCE: `_die` closes the dead person's seats (`death_subjects`); regard = stance + judged deeds + told + heritage, and an
   unpaired deed is attributed to a person only when the claim's SUBJECT is that person (`attributed_deeds`); H-338 "no act raises
   another person's regard; a gift moves it by hundredths"; H-195: nobody holds stance about a rung (no `held_by` claim).
N's own latest word on the economy: a "need" score term is LICENSED by Jordan (the brief: C3-L10 and ED-FA-0056(B) overridden).

