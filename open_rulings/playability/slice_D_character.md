# Slice D — the character model and the decision layer (tree 303638db)

"Ran" = I executed it. "Read" = source only. Candidates are offers for the adjudicator.

## 1. Map
- `Person` (`state/carriers.py:935-1040`): 15 pursuits, 10 attributes, skills, affiliation intensities, scar counts, stance rows, traits, manner offset, TS, heritage, body and ceiling, birth tick, claim ledger, tenures.
- Pursuits → 7 bipolar axes (`rosters.yaml: pursuit_projection`, 105 cells) → dotted with verb×axis `alignment` (75 verbs, 54 with any lean, 122 non-zero cells).
- A candidate's score is a sum of six terms: pursuit, stance, fit, aim, duty, occasion (`decision/choose.py:596-656`).
- Stance = `regard`: stored rows + judged deeds + told + sentenced + dues + heritage (`queries/person_q.py:1250-1272`).
- The order is then drawn (Gumbel, temperature 0.1 × a Focus factor, `choose.py:957-1090`) and packed.
- One card from `tensions.yaml`, `goals.yaml` rows and goal stages set which questions arise.
- About 25 fixture dials shape the score and draw (`data/fixtures.py`).

## 2. Player contact
- Creation: pick an existing person (`sheet.py:111-133`; ruled, ED-IN-0349). Nothing about a character is chosen. Ran: the realm sheet prints each person's 15 pursuit weights as raw decimals.
- In play: own body, budget, holdings, pursuits, stance rows; each offered row shows five or six signed numbers, a believed chance and days (`harness/play_surface.py:299-310`). The full sheet object also carries attributes, skills, scar, conviction, TS, heritage and `decisiveness` (`sheet.py:141-169`).
- Other people: readers give only a 3-value regard band and a 4-value "how he stands to another" (`sheet.py:399-402, 604-619`). No reader shows what another person is like.
- Prediction: the pursuit weights barely move the outcome (probe below), so even a player who reads them cannot predict much from them.

## The probe (ran)
`probeD/probe*.py`: realm, shipped chooser, observer hook only. For each deliberation with ≥2 candidates, one quantity is zeroed or altered, the same candidates are re-scored and re-drawn with the same keyed draw, and the new first pick is compared. Reproduction failures: 0; a recompute-stance control changed 0%. Limits: per deliberation only (no knock-on), and "top-5 set" is a stand-in for what gets packed.

| change | first pick changes (seed 0, 1 season / seed 1, 1 season) |
|---|---|
| zero **stance** | 46% / 51% |
| zero **occasion** | 45% / 44% |
| draw off (temperature 0) | 33% / 29% |
| zero **pursuit** | **8% / 14%** |
| every person given the **realm-average pursuits** | **6% / 12%** |
| keep only each person's **top 2** pursuits | 1% / 2% |
| drop all pursuit weights below 0.1 | 1% / 2% |
| alignment cells reduced to sign only | 4% / 9% |
| zero aim | 1% / 0% |
| zero fit | 0% / 0.4% |
| zero **duty** | **0% / 0%** |
| scar weight shift off | 0% / 0% |
| one axis switched off | 0–4% / 0–10% (`selfish_selfless` 0% / 0%) |
| believed odds off (where attributes and skills bite) | — / 25% |

Term sizes (ran): median |pursuit| 0.05, max 0.61; stance up to 27.5; occasion 9 or 12; fit ≤2.4; aim ≤0.74; duty ≤0.86.
Deciding term as the engine attributes it, seed 0 / seed 1 (227 / 226 deliberations): draw 94 / 90, occasion 45 / 48, stance 26 / 19, pursuit alone 11 / 17.

Seed 0, 2 seasons (491 deliberations), regard parts:

| removed | first pick changes |
|---|---|
| judged deeds (`judged_gain`) | 12% |
| told (`told_valence_gain`) | 11% |
| heritage (`heritage_gain`) | 6% (non-zero on only 12 of 2,681 person-subject pairs, but up to ±12.5, larger than any stored stance, ±10) |
| `stance_gain` 1 → 0 | 20% |
| sentenced, dues | 0% — no such claims arose, so **not reached**, not shown dead |
| `hostile_stance_gain`, `stance_clamp` | 0% |
| Focus temper | 2% |
| refusal memory | 5% |

## How many numbers describe one person (ran, `census.py`, 46 named individuals, means)
Pursuits 15 (only **2.4** are ≥0.1) · attributes 10 · skills 1.4 · affiliations 3.2 (0–5) · stance rows 2.3 (two numbers each) · traits 0.8 · manner offsets 0.3 · TS 0.2 · heritage 0.1 · body, ceiling, birth. **About 38 numbers, plus 101 claims (each with a confidence) and 7 tenures**, plus scar counts later. Derived on top: 7 axes, temper, decisiveness.

## 3. Item table
| id | item | distinguishes | writes | reads that change an outcome | player chooses / sees | class | candidate | ruling |
|---|---|---|---|---|---|---|---|---|
| D1 | 15 pursuits | weight each | cast build (`boot/realm.py`); argue | `choose.py:630`; goal lean; judged regard | no / raw decimals | CUSTOMIZATION | **KEEP roster; PROXY the person's vector to 2–3 named pursuits** (top-2 changes 1–2% of picks) | ED-IN-0261 (15 named); Jordan 2026-09-02 "convictions roster and axes etc may be modified in future" (`rosters.yaml: pursuits` note) |
| D2 | 7 axes + 105 projection cells + alignment | verb lean | authored | `choose.py:630` | no / no | REALISM SIM (hidden psychometrics) | FOLD: simplify (sign-only changes 4–9%) or make the term big enough to matter; do not leave as is | ED-IN-0261; `doctrine` row provisional (RS-3) |
| D3 | 10 attributes | 1–7 | world build, never in play (`carriers.py:999-1010`) | dice pool, so odds, so occasion × odds (`choose.py:566`) | no / in sheet, not in printed situation | CUSTOMIZATION | KEEP; DEEPEN (let creation or growth touch it) | ED-IN-0328 (ten, "I think"); A-71 |
| D4 | Focus → temper | draw width | `temper_gain` −0.5 | `choose.py:936-961` | no / no | BOOKKEEPING | CUT candidate (2%, unreadable) | CR-93 / AR-23 (H-476) |
| D5 | 7 skills | rank 0–7 | cast, `train` | dice pool; `law` via contest moves (`rosters.yaml:4985-4990`) | train / yes | CUSTOMIZATION | KEEP | A-6, A-106 "a learned skill stays" |
| D6 | 34 lifepaths → skill grants | 34 ids, 4 outcomes (argue, arms, inquiry, none) | 5 cast rows (`npc_registry.yaml:126,212,257,1539,1816`) | `data/cast.py:650-671`; grant sits at `pool_default`, so it changes no pool, only trainability; id stored nowhere | no / no | BOOKKEEPING | **CUT** (rows already author `capabilities:`), or DEEPEN into a creation choice if Jordan reopens creation | CR-33; H-126 |
| D7 | 5 affiliations × 0–5 | side and intensity | cast; crisis | scar (`affiliation_engagement`), doctrine scaling (`person_q.py:1895-1920`), heritage, standing_to | no / bands intended (`descriptor_registry.yaml` `player_sees: bands`) | CUSTOMIZATION / WORLD DRAMA | KEEP, show as words; test 3 steps against 6 (not probed) | ED-IN-0251 ("affiliations a person can hold at full intensity at once") |
| D8 | scar counts per element | 1/2/3 thresholds | `loop/resolve.py::_scar_witnesses` | weight shift at 2 (0% of picks); crisis at 3 (max reached 3 after 2 seasons) | no / in chronicle, no cause shown | WORLD DRAMA | KEEP count and crisis; **CUT the threshold-2 weight shift** (`scar_weight_shift`, `scar_hold`, `scar_primary_mass`: three dials, 0 effect in 1-season runs) | ED-IN-0261 "WEIGHT SHIFTS, others gain proportionally" — Jordan's, so a proxy needs Jordan |
| D9 | crisis bands table + drawn arm | 4 bands | — | nothing: ships `crisis_arm="rule"` (`fixtures.py:1802`; `resolve.py:1346`) | no / no | WORLD DRAMA | DEEPEN (arm it) or delete; it is inert | A-24/A-47: "a crisis of faith is drawn and seen" (ledger ED-IN-0261 superseding row) |
| D10 | scruple gate: refusing pole, refusable verbs, scruple temperature, forgone record | 4 verbs | — | nothing: `refusal_axis=None` (`fixtures.py:1119`; `choose.py:1257-1261`) | no / no | STRATEGIC CHOICE | **DEEPEN: arm it** (the one trait a player could predict: "will not lie") or delete | ED-IN-0261 Jordan: "it's a refusal to take certain actions" (`rosters.yaml: pursuit_axes`); CLAUDE §0.2 |
| D11 | traits `moved_by_*` | 4 flags | cast | proceeding backing only (`seam/wrappers/sigma.py:640`), not the chooser; `carriers.py:1022` comment says no reader, which is stale | no / no | CUSTOMIZATION | KEEP, DEEPEN (show them; CK3-style) | A-107 |
| D12 | manner offset | 3 axes, ±0.15 | ~10 cast rows | `person_q.py:1984-1999` | no / no | REALISM SIM | PROXY (folds into D1); effect not probed | A-108 (Jordan allowed it) |
| D13 | TS + gate | 0–100, gate 30 | 9 cast rows | `requires` gate | no / yes | STRATEGIC | KEEP (threadwork lane) | design gate |
| D14 | heritage | 5 | cast, census | witness mark; regard ±12.5 | no / no | WORLD DRAMA | KEEP; check magnitude | ED-IN-0301 |
| D15 | stance rows (valence × weight) | −5..+5 × 0..5 | build, fights, governance | `person_q.py:94-103` | no / raw tuples | STRATEGIC | KEEP, the strongest lever; PROXY to a few named bands for display (rounding regard to the nearest 5 changes 20% of picks, seed 1) | — |
| D16 | regard's six addends | — | — | above | no / no | mixed | KEEP judged and told; show the reasons itemised | v9 IN-18 G1 |
| D17 | occasion | 9 or 12 | question producers | `choose.py:545-566` | yes (shown) | STRATEGIC | KEEP | H-941 |
| D18 | aim | goal lean ×2 | goals | `choose.py:440-472` | shown | BOOKKEEPING | FOLD with duty | B10.30 |
| D19 | duty | goal lean ×1 + price of `accept` | office | `choose.py:481-518` | shown | BOOKKEEPING | **CUT the lean half** (0% both seeds); keep the accept price only if a duel case needs it | CR-88; AR-52 |
| D20 | fit (conferrer's view) | regard + believed skill | — | `choose.py:415-437`; the skill half is always empty: no depositor of capability claims (`person_q.py:1280-1287`) | shown | BOOKKEEPING | FOLD into stance | H-414 |
| D21 | goals (43 rows), goal stages (3), tension deck (6, one drawn) | — | authored | questions, aim, stance at build | no / yes | WORLD DRAMA | KEEP | ED-IN-0293 |
| D22 | `thrust_axes` (14 values + opposes) and goal `axis:` | 14 | authored | **NONE**: grep for `.axis` readers finds none; `goals.yaml`'s header says the same | no / no | BOOKKEEPING | **CUT** | CL-THRUST B2.1 (design) |
| D23 | pursuit and affiliation signature tables | verbs per pursuit | authored | harness only; "reports and refuses nothing" (`rosters.yaml: pursuit_signatures`) | no / no | BOOKKEEPING | KEEP only as a tuning check | B10.17/19 |
| D24 | knots | tie kind | knot verb | witness reach (`queries/cache.py:102`), no score term; **0 knot edges** in the built realm (ran) | — | WORLD DRAMA | KEEP (threadwork lane) | ED-IN-0515 |
| D25 | bonds (kin, rivalry claims); wounds (body 0–1000, ceiling) | — | seeding; fights | grievance and judged regard (`person_q.py:1016-1019`); dice obstacle, so odds | no / body shown | STRATEGIC | KEEP; show body as bands | — |
| D26 | stance dials: polarity, gain, hostile gain, scale, clamp | 5 dials on one term | — | hostile and clamp changed 0% | — | BOOKKEEPING | freeze to values; drop the zero-effect two after a longer run | H-194/202/255/464/471 |

## 4. Top findings (worst first)
1. **Character hardly decides what a character does.** The largest authored apparatus (15 weights per person, 105 projection cells, the alignment table) changes the first pick in 8–14% of real deliberations; giving everyone the same average personality changes 6–12%. The blind draw changes about 30%, stance and occasion about 45–50% each. Cause: scale (pursuit ≤0.6 beside 9–27). *Overturned if* a multi-season run with knock-on effects shows personality diverging people much more, or a re-scale is measured (multiplying pursuit by 10 changes 19% of first picks, seed 1).
2. **A person is about 38 numbers and reads as none.** 13 of 15 pursuit weights are filler (dropping them: 1–2%). No name, word or trait summarises anyone; another person's character is not shown at all. *Precedent (from recall, not checked here):* CK3 gives an adult about three named personality traits, derives AI behaviour from them and itemises opinion with named reasons; RimWorld likewise uses a few named traits. Candidate: show 2 primary pursuits as words, traits as words, one scruple, regard with its reasons. *Overturned if* Jordan wants the numbers on screen.
3. **The readable, predictive parts are switched off.** The scruple ("will not lie") is unarmed; the crisis draw ships on the fixed rule; both contradict rulings (§0.2; A-24; ED-IN-0261). These are the depth worth having.
4. **Dead or near-dead detail:** 34 lifepaths that change no dice; `thrust_axes` with no reader; duty's lean at 0%; scar weight shift at 0%; fit's skill half with no writer.
5. **One quantity counted through several terms.** The goal's lean enters as `aim` (×2) and again as `duty` (×1) for an officer, beside the person's own pursuit term over the same table (`choose.py:456-509`). Pursuits also enter a second time inside regard (judged deeds). This is a skills/ners §3-style double weighting; the measured harm is small because all of them are small.
6. **No customization anywhere in the slice.** Creation picks an existing person; growth is `train` and being argued with. Jordan's presumption favours depth here. *Protected by* ED-IN-0349 (ratified): changing it needs Jordan.
7. **Ties settle much of the list.** Many rows score exactly +10.00 or +9.00 (ran: the King is offered 30-plus `covenant` rows differing only by form, seat and man). 18 verbs have no alignment cells at all, so character can never favour them. The draw decides.

## 5. Fine as it is
- Occasion and stance: they visibly drive choice and the player can name why ("the seat is vacant", "I hate him").
- Skills (7) and attributes (10): all have a reader, and odds reach the choice (25%).
- Goals and the tension card: small, named, world drama with no player needed.
- Traits as a separate 4-member roster: cheap and legible; it only needs showing.
- Deterministic keyed draw and the `deciding_term` record: they let every claim above be measured.
- The refusal memory (5% of first picks): intuitive ("he said no last time").

## 7. Hearths (settled by Jordan 2026-12-26: "hearths stay for named characters arc purposes and stuff, but they don't necessarily need characters")
**Nothing in the code forces a hearth to have people, and no hearth creates any** (ran `homes.py`, `hearth.py`, the probes).
- Built realm: 263 hearths, **21 occupied** (43 of the 46 named people; 15 hearths hold one, the fullest 9). All 54 crowds live on settlements, none on a hearth.
- Persons: 46 named (cast, `boot/realm.py:2060-2080`) + 54 crowds (`seat_cohorts`, `realm.py:757`) = 100; `hearth.py` minted 0 in one season and the 2-season probe still counted 100. No births. Kin edges (14) are authored; heirs follow kin, not households.
- The one in-play mint is `loop/census.py:63-145`, on `person.demanded` from a `dispatch` naming a person who does not exist. It is not hearth-driven, and by the register's own note (H-51) play cannot form that act, so only a hand-built one does (read).
- What assumes hearths: each gets a `dwelling` Site (`realm.py:1957-1975`): **263 of 402 Sites**, never wearing; they are what `capacity` counts for migration and the crowd-weight ceiling. So an empty hearth is housing room, not a person. The fever card targets households but only occupied, hungry ones (`deck/sickness.yaml:8-9`; `loop/matter.py`, `_hungry_and_lived_in`), so empty ones are skipped.
- "`hearth(giver)`" in giving is read as whatever rung the giver stands in (`person_q.py:3025-3070`), so it forces no hearth.
- Arc uses today: homes of named people (cathedral 8, court 7, market and barracks 5 each among `npcs.yaml` homes); co-presence in a building is who sees a deed; four planned works name or found hearths (`venues.yaml:200-237`: the Duke's new hearth at Auerheim, the Feldmark granary, dwellings at the court and cathedral). No goal, tension or deck card targets a particular hearth.
- Nothing to cut. One watch item: the 242 empty hearths are scenery plus capacity; a player-facing map should not list them.

## 6. Not checked
- Knock-on effects over seasons (probes are per deliberation). No run of the hash or test suites.
- Affiliation steps, manner offsets, conviction scaling and attributes were not individually zeroed.
- Sentence and dues regard never arose in two seasons.
- The Godot client; what `serve` renders is read from `sheet.py`, not run.
- `goals.yaml` rows one by one; the social-contest module's use of traits beyond `sigma.py:640`.
- CK3 and RimWorld points are recall, not verified.
