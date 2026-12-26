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

## 7. Decided on 26 December, not yet challenged, and still being decided

All four sessions have reported; an Opus critic has started on all four, so **none of these is final**. They are decisions on Jordan's delegation, each reversible by Jordan.

### A: War, armies and battle, revised to eleven questions (decided, not yet challenged)

`claude/rulings-a-1798319027` at `58e516f89`, `open_rulings/decisions_a.md`. Whether the game does them: no; nothing is built.

| # | question | decision | how sure |
|---|---|---|---|
| 1 | what a person of name is worth beside soldiers; does a town defend itself | One fighter, bringing only the men who follow them. Every held town is defended by its own people on its own walls; taking one needs an army | high, high |
| 2 | how long a wound lasts, what it stops, may a battle kill | One step better each whole season (near death, badly hurt, hurt, sound). Near death keeps you in bed. A battle never kills someone of name (Jordan, ED-898); the beaten may be taken prisoner. At most one lasting mark, from a fight to the death | certain on death; high on mending; medium on capture |
| 3 | what a war is for | Name what you want: a place, or a person who wronged you. Your enemy is whoever holds it. When it is won, both sides' leaders are pressed to make peace, and decide. No war on a power without land | high; medium on which places may be named |
| 4 | two enemy armies meet on a road | They fight there, in the open, for no land. Either commander may turn back instead | high |
| 5 | a drawn or beaten army is home the same day | Keep it (ruled for draws, extended to defeats). It comes home tired and does not march again that season | certain for draws, high for defeats |
| 6 | may Altonia conquer | No, by Jordan's ruling: envoys, trade and money, no armies for now. Nor can the realm march on Altonia. No rule names it: a march needs men, and may only aim at land in the realm | certain; high |
| 7 | does an empty store hold an army back | It does not stop an army setting out or shrink it in battle; the switched-off rule is deleted. It stops an army staying: abroad it eats from its lord's stores, and unfed men go home | high; medium on how much soldiers eat |
| 8 | what breaks a unit and an army; how long a battle lasts | Each holds while it has fresh, steady men to put in front, and then breaks once more of its line has given way than still stands. Equals should fight two to four clashes; a charge or long odds can end it in one. Every block stands or runs for itself. Tiredness breaks only men with nobody behind them. No bonus for the trapped | high on the rule; medium to low on the whole: it cures heavy foot, does nothing for deep pikes, and light foot also need the killing refitted |
| 9 | the order of building the rest of the movement audit | The rule of question 8 with a first fitting of how fast men die, then commanders who send in reserves; then room to manoeuvre, one true front, men who turn and support one another; wrapping round and relief last | high on what comes first; medium after |
| 10 | may a march carry its lord or a court along | Only those who serve go: soldiers, their officers and people sworn to the one marching. Lords, families and ministers stay unless they choose to go; a player who serves is asked | high |
| 11 | who may declare a war | Only a power's head commits it. Anyone with a post in it may call for war, and the head must answer. A lord refused may ride out on their own quarrel with their own men, and answers for it | high; medium on how often heads agree |

### C: People, houses and power (decided, not yet challenged)

`claude/rulings-c-1798319027` at `626931b0b`, `open_rulings/decisions_c.md`. Whether the game does them: no; nothing is built.

| # | question | decision | sure? |
|---|---|---|---|
| 1 | Who takes the lands of a great house with no heir | The house's own officers may claim the empty seat, and whoever wins the seat takes the lands with it. No outsider may fill it while an officer of the house lives. | high on the rule, medium on how often it is contested |
| 2 | Who may admit someone to a faction | Its head, or an officer trusted to fill posts, when the person asks in person or is asked. They say yes unless they think ill of the person, who must first lay down any post held for another faction. | high |
| 3 | What a ripe plot allows | A motion to take the post away, on a named day, with the plot's members as its votes. No murder is added. | high on the form, medium on timing |
| 4 | Whether new people of name rise from the crowds | Yes. Whoever may fill an empty post can raise someone from the people of the place. Nobody appears unless someone chooses to raise them. Jordan ruled the wider cast in November (A-44). | high |
| 5 | How a king is called to account | A member of Parliament the King has wronged, and who got no redress in a season, may move to unseat them. Parliament votes and the Church must agree; then the throne is empty and the King yields or fights. | high, medium on the last step |
| 6 | Whether private wants drive what people do | Yes. Everyone opens the season with their own want. It counts for more than the call of office and less than a wrong just done to them. First, every want must be about the right person or place; today they are not. | high, medium on the opening turn |
| 7 | Whether a fight to a yield may kill | Never in a duel on agreed terms. In an arrest or in self-defence, seldom, since nobody agreed to terms there. | high, medium on the number |
| 8 | Whether the Crown is meant to buy off its enemies with offices | No. A ruler's own people come first and an enemy in arms last, behind a stranger. To buy an enemy off, the post is the price in a peace. | high |
| 9 | What breaks a tie between equally good choices | Reason first: each form of an act is offered only where it makes sense. What is still equal is settled by chance, the same way every time for the same world. List order never decides. | high, medium on the list of reasons |

### D: The season, word and the player's seat (decided, not yet challenged)

`claude/rulings-d-1798319027` at `30f4702d`, `open_rulings/decisions_d.md`, final at fifteen questions (13 to 15 added by the coordinator). Whether the game does them: no; nothing is built.

| # | question | decision | sure? |
|---|---|---|---|
| 1 | A word in passing to an office holder | You may speak in passing to anyone who does not stand above you. Someone whose office outranks yours must be asked for a meeting. | high |
| 2 | Courts that decide little | A court is called to hear something, and all it concerns are told in time, the accuser included. It is heard on that day only; whoever brought it speaks before anyone rules; a judge alone in the room decides nothing. | high on the causes; medium that it is enough |
| 3 | Judging a party on the road | Riding away does not save you: the court of the place you left may rule without you if word of it reached you. A prison sentence on someone absent makes them wanted, not held. | high; medium on the summons test |
| 4 | Public news | What is announced to the realm goes out by riders and is told in each town the day they arrive. Everyone in the town hears it; nobody rolls to notice. | high on one speed and no roll; medium on the pace |
| 5 | Agreements drawn up while the other side is away | Writing up terms alone is a written piece, not a meeting, and binds only the offer. An agreement is made when both are there: the paper changes hands in that meeting. | high |
| 6 | Which acts ask that both be there | What is done to someone's person, taken from their hands or said to their face needs both there; what is done by paper or office travels. Arrest and questioning already comply; seizing a paper and speaking at court do not. | high |
| 7 | Late arrivals | On an open road, in good health, you arrive on the day you reckoned. Badly hurt, or crossing an enemy's land, you may be a week late, and are told why. | high that easier odds are no cure; medium-high on the replacement |
| 8 | The three assumptions in #927 | (a) Widened: whatever a person has put to you comes first, then what stands open and is yours to settle. (b) Changed: you learn at once that a letter was sent, and its outcome when word comes back. (c) Confirmed: crowds cannot be played. | high |
| 9 | What is shown before choosing; what a refusal says | You see what your character believes they can do. What they believe they cannot is folded away with the reason; what they do not know is offered and says what it hangs on. A refusal always says what was short. | high |
| 10 | Rooms or panels; the first screen | You will walk through places in the end, but start from a page showing the place you are in: who is there, what waits on you, your plan and Continue. A room is how a day spent about a place is drawn. | high on the order |
| 11 | How long a season may take | After you press Continue the game is back within ten seconds, in season ten as in season one. The others choose while you decide, repeated sums go, hopeless options are not weighed. Nobody is made simpler and no news is dropped. | high on where the time goes; medium that it holds to season 10 |
| 12 | The audit's "settled unless you object" | Ten lines checked: four stand, five stand with a correction, one is too narrow (everyone of name is asked before a march takes them, not only the lord). None contradicts a ruling. | high; medium on the two-season wait |
| 13 | Threadwork: the time a working takes, and what the Leap risks | One day for each Leap, in person; a great working is several Leaps. You risk yourself, not your life: nothing in a sound place working with the grain; more where the place is torn, the work goes against the grain, the thing is large or you stay under. It stays held, as Jordan ruled; only "when" is left to them. | high on what is ruled and on a day; the sizes are unmeasured |
| 14 | The player's turn: what to leave undone | The principle stands (Jordan's `A-48`); the scene generator does not. Three lists of real things: what waits on you, what calls for you, what you want. Each says what it costs; at the season's end you hear what came of those you let pass. | high for rulers; medium for people with no office, on whom little calls today |
| 15 | How the other people choose | No two-step draw: nothing important is crowded out any more, and what and with whom is already settled first. What is missing is the second step, so people settle on one way of doing a thing, the best to them, and chance decides only between equals. | high on both measurements; medium that it makes better stories until the ways are worth different things |

Two hole-register rows, as D finds them:

- `H-493` (the `oblige` flood) is out of date: the act is now offered only for offices of one's own faction. D closes it as met. What remains is that the way of an act is never chosen.
- `H-1596` was misfiled when it was named to D with the question on how people choose: it is about whether acts record what caused them.

### B: Land, food, unrest and endings (decided, not yet challenged)

`claude/rulings-b-1798319027` at `1ffadac29`, `open_rulings/decisions_b.md`. Whether the game does them: no; nothing is built. Its seven faults found on the way are rows in `issues/` (search `id_index.md` for `B-found`).

| | question | the decision, in short | how sure |
|---|---|---|---|
| 1 | Does worked land keep itself, do people mend storm damage, what does a storm cost | Land with all its hands does not wear; short of hands it wears in proportion. A storm takes a fifth of what a harbour has, every time, and the townspeople mend it | high; medium on how fast they mend |
| 2 | What a won riot takes from the ruler | The town stops answering its lord (no soldiers, no takings, no orders) until he grants what it asked, or it is fed two seasons running, or his men stand in it. When all of a province's towns have risen, nobody holds the province | high; medium on the province step |
| 3 | What a failed riot costs the crowd | Its chance, not its life. A town may rise only if hungry now and refused or ignored by its lord, once for each hunger, and is hurt only if soldiers put it down. Walls no longer count against a riot | high |
| 4 | What a hungry town may ask, and who hears requests when the King is away | The one thing that answers the recorded cause of its hunger: open the road, mend the harbour or field, or take nothing for a year. The lord answers by letter. A matter that needs a sitting is heard by whoever the King set over that land; if nobody, it waits and is held against him | high; medium on hearing |
| 5 | Should towns grow more, and by what rule | Yes, a fifth more (48 grain, from 40), but two things first: stop taking 10,000 farmers off the fields for 225 soldiers (a fault), and let a town grow only on a year's food in store. The rule is the smallest harvest at which a peaceful realm holds steady and still grows | high on the fault, the limit and the rule; medium on 48 |
| 6 | Can the story end in collapse; how an ending is told | Only when nobody is left living in any town. Short of that, decline is a chapter. Every ending is told from where the person stands, in four parts, never as won or lost. Burning towns no longer shortens the way to peace | high on the telling; medium on collapse |
| 7 | Is decline wanted; what is a healthy long game | No. Left in peace the realm holds steady; everything lost can be regained, a razed town included. Eight readings define health | high; medium on the bounds |

Build order the session gives: the soldier count, the land rule, the riot rules, the limit on growth and the harvest, then petitions, what a won riot takes, endings and the readings.

### The coordinator's points for the critic

In `open_rulings/running_list.md` on `claude/open-rulings-1798319027`, "For the critic over decisions A to D": among them, A8 against ED-MB-0031, A-61 and Jordan's ten statements; a town defended by its own people against whether wars then take anything; D7 against A-24; D2 against A-139; C5 against A-24; the joins between A1 and B2, A2 and C7, A3 and D, A7 and B.

## Requirements the coordinator has set on workplan v19

As written in the running list (26 December), from the harvest: every open finding is carried by a card or dropped with a reason; no card closes because code exists (each names what a player would see, the run that shows it, and runs it first on the unchanged tree); one card owns each whole chain (hunger to petition, grievance to court, inquiry to accusation, grievance to rising to ending); strife and event decks are build cards (Jordan's ruling; older decks are raw material to be rewritten, marked there as an assumption); read `open_rulings/harvest/E4.md` section 12; success is also stated in a player's terms.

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
