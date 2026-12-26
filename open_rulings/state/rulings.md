# Jordan's rulings since 20 December 2026, and whether the game now does them

Checked on 26 December 2026 against the code of `main` at `303638db5`. "Read" means the code was opened at the place
named; nothing in this file was checked by playing a season unless it says so. Quotations are as the named record gives
them; they were not re-checked against a transcript. No ledger row is dated 20 to 22 December, and no other ruling from
those three days was found (a search of the ledgers and of the 24 December collation, not of every document).

Records: ledger rows are in `registers/editorial_ledger_<lane>.jsonl`. R1 to R29 are rows of `ED-IN-0518`, whose
fuller wording is in `proposals/2026-12-24-coordination/01_rulings.md`.

## 0. The newest ruling

| Jordan's words | when | what it reaches | does the game do it |
|---|---|---|---|
| "use the strife research and event decks in workplan v19" | 26 December 2026, relayed by the coordinating session | both strife pages (the typology and case docket, and the mechanics of strife); the two decks workplan v17 planned and nobody built (events from outside the realm; tears in the Thread); the unbuilt hard-winter and delayed-traveller cards; the older decks in the repository's history | **No.** Three small decks and the tensions deck ship; the rest is not built (read `engine/season/deck/`). See `proposals.md`, "Strife and decks" |

## 1. Time, the season and the orders

| id | Jordan's words | does the game do it | how checked |
|---|---|---|---|
| R1 (ED-IN-0518) | "Yes, writing stays free, up to the paperwork cap" | Yes | Read: `data/days.py` gives a written piece its own count, apart from meetings |
| R2 | "Yes, five you start, first replies free" | Yes | Read: `fixtures.py` `written_budget=5`; `days.py` `REPLY` |
| R3 | "Yes, seat holders get extra answering slots" | Yes, as callers heard in a day | Read: `fixtures.py` `callers_heard_at` 2, 3, 4, 5 by level |
| R8 | "Both." (encounters and time both run out) | Yes | Read: `scene_budget=5` and `season_days=90` both ship |
| R9 | "1 Yes" (something set in motion may arrive later the same season) | Yes | Read: `loop/post.py` delivers a letter on the day its road ends |
| R10 | "Plan" (the opening slate is a plan) | Not checked | |
| R11 | "yes" (five is the cap on meetings and fights you start) | Yes | Read: `scene_budget=5`, `days.py` `MET`. A refused meeting no longer costs one of the five (pull request 813, approved for now) |
| R12, R13 | "yes"; "it goes to someone under you" | Partly: an order spends neither five | Read: `days.py` `ORDER`. Whether an order can be given mid-season was not played |
| R14 | "yes" (an architecture rule may be rewritten so the game counts in days) | Done | The text came in with pull request 813 (it carried 775) |
| R15 | "yes, that's what I meant by free" (changing a standing rule of a place you run) | No verb does it | The ledger reading says so; not re-searched |
| R23 | "4 Yes" (design around the ninety-day season; lengths adjustable) | Yes | Read: `season_days=90`, `season_laps=5` |
| ED-IN-0516 (23 December) | "doing a thing" means a scene with consequences; petitions and paperwork are not counted; "we should still limit the number of paperwork" | Partly | Counts and cap as above. Answering petitions as one batch: not checked |
| "approve for now" (25 December) | "For all sessions requiring my approval: yes, approve for now so long as it is rational and complies with premise" | Applied to the ten questions of pull request 813 and to the architecture wording | Read: `open_rulings/pr813_days.md`; `10_decisions.md` |

## 2. The five spans and the ending

| id | Jordan's words | does the game do it | how checked |
|---|---|---|---|
| R4 | "Yes, add regime; one common span form for all five." | Partly checked | Read: eras and regimes are computed (`world_q.py::_eras`, `::regimes`). The one common form was not checked |
| R5, R26 | "Yes, that rule for ending a regime matches"; "regime is the government" | Yes | Read: `world_q.py::regimes` |
| R6 | "Rules are how a faction wants to choose and operate and decide" | Not checked | |
| R16 to R20 | regimes turn over more often than eras; an era needs major strife resolved and stability; "eg an era of peace, an era of war, an era of change" | Built in the era reader | Read: `_eras` names war, change and peace; three changes of hand make an era of change. How often either turns in play: not checked |
| R21, R22 | control by domination, treaties or both, ending in an era of peace and stability | Built | Read: `world_q.py::_settled`, `::bound_to`. The audit found no run that came near an ending |
| R24 | "yes, and they move only when hungry, homeless or in danger" | Reader built; movement rule built (S1 below) | Read |
| R25 | "yes, smaller spans hold harder" | Not checked | |
| R27, R28 | "rest as recommended" (a trouble ends by an act; peace held long enough ends the game for certain) | Yes | Read: `_settled` needs no open major trouble and `era_quiet_seasons=2` |
| R29 | "yes, a war lasting two seasons ends an era of peace because a war broke out" | Yes | Read: `era_war_seasons=2`, `world_q.py::_peace_cuts` |
| R30 (ED-IN-0560, 26 December) | "Accept all recommendations": if someone else brings the peace, or the player holds no office, the game ends for everyone and each ending is told from where that person stands | **No. Owed a card** | The ledger row says owed |
| R31 | a settled war whose prisoners were sentenced is over only if both sides accepted the sentences in the terms | **Half. Owed a card** | The row: the default is built (`open_referents`); terms cannot yet accept sentences |
| R32 | a treaty counts as control only if the other side accepts the winner as holder of the highest office and keeps its lands | Yes | Read: `world_q.py::bound_to` |
| R33 (ED-IN-0561) | "yes, amend GD-1 to say no major trouble stands" | Yes | Read: `canon/04_game_design_constraints.md` GD-1 and `_settled` |

## 3. Events, world and people

| id | Jordan's words | does the game do it | how checked |
|---|---|---|---|
| ED-IN-0517 (23 December) | "we need to have a way to generate events that are NOT caused by characters like weather and climate, threadwork events, external actors/nations"; "Content needs to include event decks and, perhaps, strife deck." | **Partly.** Weather (3 cards), sickness (2) and grievance (2) decks exist. **No threadwork event and no foreign-power event** | Read: `engine/season/deck/`; a search of the decks for thread, Altonia and Schoenland found nothing. `architecture/meta/01_AXIOMS.md` AX-5 and holonic 25.1 still disagree (running list) |
| ED-WR-0076 | "Calamity is the site of a former populated region." | No: a stand-in is still there | The ledger row; three unpeopled ruins were added (pull request 860), not re-checked against the ruling |
| ED-WR-0077 (24 December) | "Yes" (each world starts with an old grievance) | Cards exist | Read: `deck/grievance.yaml`. Whether every world draws one: not checked |
| ED-WR-0078 | "follow recommendations" (a settlement group is not tried) | Not checked | |
| ED-WR-0079 | "follow recommendations" (foreign powers act by envoys and trade, no armies for now) | **In tension:** the audit saw Altonian nobles with no soldiers march in and take towns | Audit report, decision 10; see `issues.md` |
| ED-WR-0080, 0081 | trace content through the whole history and fill from research; "it's the starting point. changes have been made from it, but it's the root" (the wiki) | A rule for content work, not a game rule. The wiki has not been read (the site refused) | The rows |
| ED-SE-0076 (24 December) | "yes, and they move only when hungry, homeless or in danger" | Yes | Read: `world_q.py::uprooted` |
| ED-SE-0097 (26 December) | "Characters should not need to actively feed the town. Either there is enough food in town or there isn't." / "It will interact with cohort size" / "any land not cut off is fine" | Yes, as `ED-SE-0098` builds it (pull request 933) | The ledger rows; the food rows of `issues.md` |
| ED-FA-0058 | "Both as each method has pro and con" (peace by letter and by envoy) | Built; the audit ended a war by a hand-steered peace letter | Audit report, "Bonds" |
| ED-FA-0059 | "Yes, but ensure consequences for not obeying" (feeling toward a lord affects obedience) | **Partly.** A giver can now dismiss after defiance; regard toward the issuer was not found as a term of obeying | Read: `HANDOFF_IN.md` row R08.in ("the issuer has no regard term"); not played |
| ED-FA-0080 (24 December) | "Yes, yes and yes" (pardon, surrender, inheriting a title) | The three verbs are in the game; how often they happen is in `issues.md` | Read: `verb_table.yaml`; `withheld_verbs=("craft", "thread_read")` |
| ED-SC-0097 (26 December) | "yes, forgive small wrongs more often than not" | Yes | Read: `forgive`, `grievance_step=0.5`. The row's measured 14 of 17 rests on two people's attempts |

## 4. Mass battle

| words | where | does the game do it |
|---|---|---|
| "One roll DOES NOT DECIDE. each cell in contact rolls individually" (26 December) | ED-MB-0167 | **Half.** Casualties are drawn per cell (read: `core/contact_draw.py::contact_key`). The roll to stand is still one per body (read: `orchestration.py::stand_draw(unit, atom, shock)`) |
| The ten statements on support, rotation and encirclement (25 December, 23:26 UTC), with "I never said splits apart--just that it gets increasingly strained and hollowed out" | `proposals/2026-12-25-mb-movement-formation-frontage-audit.md` section 0 | **Mostly not.** The audit read one statement as holding (no instant turning), eight in part, two absent (opposite sides; distance between contacts), and hollowing absent. That was before per-cell casualties (pull request 934); see the mass-battle rows of `issues.md` |
| "For open rulings, have Opus carefully review against academic research, war games, historical military battles..."; "Opus to decide on my behalf based upon what makes sense" | same, section 0 | Done: rulings by delegation in part 4, each reversible. Built: row 2 of its order of building only |
| Cannae is the test case | running list, "Cannae staging" (no quotation recorded) | **No.** The historical battle is not reproduced |
| "if relevant, design army units that are our parallels to what you can build in romance of the three kingdoms series so that we have content" (25 December) | `proposals/2026-12-25-unit-roster.md` | Yes: `references/troops.yaml` holds `armoured_foot` and `hammermen` (read). Whether a season ever raises one: not checked |
| a unit with several weapons pays in fatigue and speed against one with a single weapon (first stated 12 November; restated 25 December, "Ruled to be built") | `10_decisions.md`; `troops.yaml` "A SECOND WEAPON" | Built (read: the header of `troops.yaml`, `table.py::has_second`); not run |

## 5. How the work is run (binds sessions, not the game)

| Jordan's words | when | state |
|---|---|---|
| "yes, add that rule to CLAUDE.md." (an Opus steelman before a proposal is shown) | 23 December | In `CLAUDE.md` section 0 |
| "All open sessions are allowed to use Fable..." | 24 December | In `CLAUDE.md` section 10 |
| "as soon as new workplan has been carefully written then reviewed for accuracy and quality, spawn all agents to work on it"; "yes, merge them into main yourself as they pass" | 24 December | v17 was run this way |
| "all of these sessions should have been using methodology execute. so please run methodology close on ALL work sessions..."; "use opus extra at minimum for reviewers here" | 25 December | Applied, per `10_decisions.md` |
| "ya" (the rule that kept CI advisory has lapsed; ED-IN-0559) | 25 December | Pull request 897 merged |
| "once all these open sessions are completed and integrated by you as coordinator alongside your premise checks/NERS auditing, have Sonnet collect current state of affairs including all still existing issues alongside new issues as well as all proposals developed over past few days to give to Fable to develop plan the next workplan v19"; "close and merge sessions when complete" | 26 December | This folder |
| "Yes. For open rulings, have Opus run premise check, refer to precedents and research, and scan overall videogame trajectory and previous rulings in order to decide best approach" | 26 December | Four sessions are deciding (section 7) |

Older, but binding on v19: "Do NOT allow unwarranted accretion to happen" (23 November; the test caps), which `main`
breaks today.

## 6. Decided on Jordan's behalf on 26 December (not rulings of theirs; each reversible)

| decision | by | state |
|---|---|---|
| When battle cells break one by one, panic spreads cell to cell and a unit breaks when broken cells hold half its men | coordinator | Held with `claude/mb-standing`; not on `main` |
| A general's fall or a feint is felt first by the nearest cells and spreads; panic and steadiness cross between friendly units, not counted twice | coordinator | Held with the same branch |
| A marching cell takes its unit's facing (ED-MB-0169) | coordinator | Built |
| A chase moves and ends (ED-MB-0170) | coordinator | Built |
| A church king raises no levy by leave ("Decided (a)") | coordinator, per the running list | Stands |
| How the food ruling is built (ED-SE-0098) | coordinator | Built |

## 7. Being decided now: not answered here

Four Opus sessions are deciding these (`open_rulings/brief.md`). This file does not answer them.

- **War, armies and battle (A1 to A10):** a named person's worth and undefended garrisons; wounds and death in battle; what a war is for; armies meeting on a road; where a drawn army goes; Altonia; empty stores and armies; what breaks a unit and an army; the order of the movement audit's building; a march carrying a court.
- **Land, food, unrest and endings (B1 to B7):** repair and storms; what a successful riot takes; what a failed one costs; a hungry town's petition and who hears the King's requests; yield; collapse and how an ending is told; whether decline is wanted.
- **People, houses and power (C1 to C9):** heirless lands; who admits to a faction; a ripe plot; new people of name; calling a king to account; wants; death by violence; offices to enemies in arms; breaking ties.
- **The season, word and the seat (D1 to D13):** seven questions of pull request 813; the three assumptions of pull request 927; what a player is shown before choosing; rooms or panels and the first screen; how long a season may take; part 6 of the audit.

## 8. Words and rulings found by the harvest

As the harvest gives them; not checked against a transcript, and whether the game does each was not checked here.

| words or ruling | from | note |
|---|---|---|
| "Yes, build per-cell rolling for both casualties and standing" (typed by Jordan to the movement session) | M2-001 (NDs5u (PR #934)) | written down nowhere else; authority to build standing, which is held; ED-MB-0167 only assumes the ruling covers standing; casualties are built |
| Settled rulings listed for possible overrule: a failed order stays answerable; a mover keeps the seat; an appointee need not belong (A-81, H-309, H-353). The audit findings and running list reopen neighbouring points. | E4-070 (cluster H093) | recorded |
| "Let's leave threadwork dead for now" (threadwork held, ED-IN-0515). | E4-077 (clusters H179, H180) | ruled |
| The 25 verb rows marked for deletion were kept by Jordan (ED-IN-0515); do not propose deleting them again. The settings and dead code were deleted. | E4-083 (R05.del) | ruled |
| "Set J1 to option B in the PR"; "why are we testing so much, and aren't we testing in lane based suites now?"; "CI seems largely superfluous until we have a built out plan."; "plan needs to maximize parallelization."; "nine parallel slices as per the nine requirements"; "Relax exit rules."; "build eventually"; "Let's leave threadwork dead for now"; "commit all". | E4-108 (the quotations paragraph under section 11; not a table row) | the first is overtaken; the testing and CI words are recorded in CLAUDE.md section 0.4 and the ledgers |
| Jordan's reference set for character building, as the customization catalogue states it: Suikoden III skills with a per-person aptitude ceiling, Suikoden runes, FF7 Materia, FFT jobs, and four titles Jordan named (SOULVARS, TROUBLESHOOTER, Hero's Adventure, Wandering Sword). | G4-010 (page 6PFRHgmKJUfMp8Mx1Zuzn6) | Not a verbatim quotation. The page finds that no game reproduces Suikoden III whole (skills that change combat actions, capped per person). Partly written down nowhere else: the harvest found no Suikoden, SOULVARS or Wandering Sword on main. |
| A scene's acts chosen together, later ones depending on the earlier roll, is Jordan's ruled design (A-9); do not repair it by asking again mid-scene. | M1-016 (msg:…CNZ2) | The ruling exists; the warning to later builders is written down nowhere else. |
| Under a Church head of state parliamentary_debate is unlawful and requests lapse unheard. Decided: leave it. | M2-046 (LXJX3) | A coordinator decision, recorded in the running list. |
| Does a treaty bind the person or the seat? A peace binds only its parties. | M2-055 (LXMFR) | Coordinator's answer, recorded; row C-C2 cites it. |
| One jarl may prosecute across the whole Western Highlands (Jordan, 2026-12-17: yes). | P2-017 (HR H-1601; `offices.yaml`) | Built as duchy scope Varfell, an assumption (H-1601). |
| On time: a thing is a scene with another character and consequences; fieldwork may be its own phase; paperwork costs nothing but is capped; a season has x days and events take 1 day to a month; no spamming or repeating. | M1-043: message of 24 December, CNZ2 | design intent for the next plan; ED-IN-0516 |
| "Characters should not need to actively feed the town" (hunger). | M3-122 | landed in ED-SE-0097, #933 |
| "yes, amend GD-1 to say no major trouble stands"; "Accept all recommendations" (R30 to R33). | M3-123 | ED-IN-0560 and 0561, #929; terms that accept sentences (R31) and the ending told from where each person stands (R30) are still owed with no card |
| "yes, and they move only when hungry, homeless or in danger"; "Both as each method has pro and con"; "Yes, but ensure consequences for not obeying"; "Yes, yes and yes". | M3-124 | ED-SE-0076, ED-FA-0058, ED-FA-0059, ED-FA-0080 |
| "Content needs to include event decks and, perhaps, strife deck"; events no character causes (weather, threadwork, foreign powers); "Strike that October ruling"; the wiki "it's the starting point ... the root"; "Yes" to old grievance; "follow recommendations". | M3-125 | ED-IN-0517, ED-WR-0076 to 0081, #771 |
| "send to coordinator for review". | M3-126: #813, #893, #907, #915 | reviews requested; #893 still open as the harvest gives it |
| "Retire v15. Adopt v16. Approve rulings. Merge and close session." | P1-078: #694 | a session read approve rulings as approving every recommendation in the plan's section 11, marked for correction; many design calls rest on that reading; ED-IN-0412 |
| "Every session must run methodology-execute in full with a full close. All need a PR. Merge per the plan so conflicts are managed. Use agonist-antagonist." | P1-079: #720 | standing instruction on how builds run; ED-IN-0502 |
| "Carefully manage all merge conflicts. Log your behaviours." | P1-080: #720 body | the coordinator's log records that it wrongly told sessions the field digests matched on Python 3.11 and 3.13, merged four pull requests with no close and applied a --no-verify allowance wider than Jordan gave; ED-IN-0503 only points to the pull request body |
| The ninety-day season reverses axiom A-62: a refused meeting costs days but not one of the five starts, approved "for now so long as it is rational and complies with premise". | P3-021: #813, 25 December | a ruling later work must not undo; architecture/meta/04_CODE_ARCHITECTURE.md row 51; 10_decisions.md |
| "approve for now so long as it is rational and complies with premise" (25 December, for the A-62 reversal and the architecture wording). | P3-115: #813 | recorded in 10_decisions.md |
| "One parliament." | P3-116: #799 | ED-IN-0353; rosters.yaml |
| Common people migrate only when hungry, homeless or in danger (24 December). | P3-117: #793 | recorded and built (ED-SE-0076) |
| The back-step size is Jordan's value (H-695, 1.0). | B1-064 (pull request 687, SCPC-3; workplan v16 section 11 item 8) | Recorded; the value is unchanged |
| Change in peninsular society comes from characters' choices; weather, foreign empire and tears in the substrate are events acting on the world (31 August). | G3-032 (content-and-events part 01; coordination part 01; ED-IN-0517) | The line every card must respect |
| Regimes turn over more often than eras ("that is obvious"); this replaced the November rule that any change of ruler ends an era (24 December, 04:44). | G3-053 (coordination/round2; season time model part 02, R16 and R18) | Settled; already in rulings.md under R16 to R20 |
| How worldly events gather and spread across rungs into era, regime and strife (a question asked between 7 and 14 December). | G1 Part C (other_sessions.md) | found only second-hand, no matching wording in proposals or ledgers; the design it led to landed; written down nowhere else as a quotation |
| A request for a Fire Emblem style battle simulator, with an expectation about who takes damage in an exchange (14 December). | G1 Part C (other_sessions.md) | found only second-hand; written down nowhere else as a quotation |
| An instruction to make sure that era, regime and strife actually move play (15 December). | G1 Part C (other_sessions.md) | found only second-hand; written down nowhere else as a quotation |
| A test for any mechanic: content is pulled in from the world, used, and then affects the world (23 December). | G1 Part C (other_sessions.md) | the harvest did not search for it separately |
| 25 verb rows were to be deleted and Jordan kept them, so deleting them should not be proposed again (ED-IN-0515). | E1-079 (R05.del; v16 retirement message) | ruled; overtakes the deletion task |
