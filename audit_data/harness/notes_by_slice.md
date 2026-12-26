Season series below are read with `python harness/horizontal.py` (seed 0 unless said; numbers are season 1, 2, 3 ...).

## Food and goods
- **Top-down:** an office's demand for grain reaches a town as `requisition`; most are stopped before they reach it (`requisition.unlicensed`, the council-licence rule) and a few are `requisition.taken`. A giver's `give` of a province or a hearth moves who holds it (`rung.ceded`).
- **Bottom-up:** a town's stores changing (`stores.changed`, `hunger.began`) is one of the things that sets off acts above: councils convened, petitions, lies about how much grain there is, surrender attempts, riots (from season 4 on).
- **Vertical:** yields are taken up (`yield.taken`) without an act; grain held on public rungs in seed 0 by season: 2078, 1765, 1573, 1552, 1691, 1693, 1538. Grain inside households under the towns is nil for most towns in most seasons.
- **Lateral:** hunger feeds Petitions/councils, Knowledge (lies, forgeries about stores), Orders (riot), Places (migration).
- **Horizontal:** `hunger.began` by season 0, 5, 12, 15, 1, 4, 7; `hunger.ended` 0, 0, 2, 3, 4, 7, 4. With nobody acting at all it goes the same way (stress.md, NobodyActs).
- **Diagonal:** a famine in a town is what a cardinal, a clerk or a duchess answers with a requisition of one unit of grain (`amount=1`) as often as with a large one (see chronicles).
- **Under stress:** every store emptied: 28 towns starving at once, townspeople die in season 3; one duchy starved: no grain is sent in by anyone (0 transfers, 0 requisitions taken), the neighbouring result is riots put down and petitions.
- **Sixteen seasons (seed 0):** grain on public rungs 2078 falls to 925-950; towns with empty stores 4 to 20; town populations die from season 8 (persons 100 to 61).

## Places, buildings, health, migration
- **Top-down:** an officeholder can raze a town (`rung.razed`; in seed 0 Lisbeth Ehrenwall razed Goldenfurt on day 3 of season 1) or order works founded; `raze.resisted` is the losing side of the same draw.
- **Bottom-up:** bodies wearing down (`body.changed` 15, 38, 43, 65, 87, 108, 88 by season) and buildings wearing (`condition.worn` about 98 a season) prompt tending, mending, moving away.
- **Vertical:** `migrate` moves households between towns and is mostly refused (`migrate.refused`); a founded hearth becomes a new holding that can later be given and given back.
- **Lateral:** the largest single feeder of other slices: being hurt prompts interviews, utterances, training.
- **Horizontal:** mean building condition 941, 934, 932, 927, 924, 916, 909 of 1000; wear accumulates faster than `restore` repairs it. Razed towns do not come back in any run.
- **Diagonal:** nothing observed of a building's state reaching a war or a court, beyond the prompts counted above.
- **Under stress:** a starved duchy: `migrate.refused` 50 against 20 in the control; deaths of whole town cohorts by wasting.

## Offices, seats, succession
- **Top-down:** the King and dukes `establish` lordships (mostly in seasons 1 and 2: 5, 5, 3, 1, 0, 0, 0), `confer` and `revoke`; many are resisted (`appointment.resisted`, `revocation.resisted`). `confer.held` recurs against seats already held.
- **Bottom-up:** subjects decline duties (`duty.declined`, by far the commonest event of the slice) and drop pledges (`release` always succeeds when tried).
- **Vertical:** `succeed` fired only when a seat was vacated by a death (KingDies, forced runs); the new holder's followers take a "succession scar".
- **Lateral:** releases and declined duties feed Knowledge and Bonds.
- **Horizontal:** some offices are empty in every season of a run (see stress.md, invariants); vacancies from deaths are not filled unless someone happens to `confer`.
- **Diagonal:** a revocation in the Crown's chain setting off a gathering or a riot elsewhere: nothing observed.
- **Under stress:** King killed: claimed by Lenneth on day 56; Duke of Varfell and Duchess of Hafenmark killed: never claimed, their faction's places drop to no faction (stress.md).
- **Sixteen seasons (seed 0):** offices with no holder 2, 6, 8, 7, 8, 8, 10, 10, 18, 18, then 19 to the end: the dead are not replaced.

## Petitions, councils, law and courts
- **Top-down:** `convene` sets a date; on the date, matters can be `determine`d by the seat that sits. Determinations are rare (seed 0 by season: 0, 2, 0, 0, 3, 0, 0).
- **Bottom-up:** petitions are cheap and always succeed (`petition.filed` 16, 19, 10, 22, 29, 53, 17); few become a decision. `matter.carried` (speakers advancing a petition) grows 0, 0, 3, 4, 8, 10, 14.
- **Vertical:** petition → docket → sitting → determination paper; the chain completes for a handful per run. Arrest → custody → interrogation → pardon never starts in play (no arrest succeeds).
- **Lateral:** Orders and Food are what most often bring a person to this slice (construing an order, petitioning about stores).
- **Horizontal:** a docketed petition is spoken for season after season (the same paper, the same few speakers: see the `matter.carried` lines).
- **Diagonal:** `open_case` is almost always refused (66 of 73): a wrong a person has seen rarely becomes a case.
- **Under stress:** a flood of grievances: petitions against the King 135 against 2; cases brought against him are turned away for lack of authority; nothing decides them.

## Orders, obedience, loyalty, unrest
- **Top-down:** `dispatch` and `issue` send orders; the addressee reads them after the road days (premises.md P12) and complies, fails, defers, withholds, defies or ignores (`dispensation.ignored`).
- **Bottom-up:** `conspire` is tried very often and mostly refused or declined; `riot` appears late and is put down (riot.put_down 0, 0, 1, 3, 8, 16, 20 against riot.made 0, 0, 0, 1, 0, 4, 3: in the later seasons most "put down" lines are answers to riots that failed).
- **Vertical:** order given → journey → compliance; the orderer learns of it by report (`tell`/`lie` prompted by `dispensation.ignored`).
- **Lateral:** orders are a main source of Petition/court acts (`construe`, which is refused as impossible 421 of 431 times).
- **Horizontal:** `dispensation.ignored` 18, 35, 1, 2, 4, 2, 8 and `plot.laid` 7, 7, 4, 2, 1, 1, 1: plotting and order-ignoring die away after the first two seasons.
- **Diagonal:** hunger low in a town reaching a plot against the King: nothing observed as a logged chain.
- **Under stress:** a starved duchy: riot.put_down 25 against 1. A universal grievance against the King: no rising (riot.made 0, plots as usual).

## Bonds, pledges, peace and factions
- **Top-down:** covenants are offered downwards (homage, farm, tribute) from seats; `covenant` is by far the largest block on a ruler's choice sheet.
- **Bottom-up:** `utter` puts a proposition into the world that others `argue`, `commit` to, or plot over.
- **Vertical:** `commit` / `release` are how a person joins or leaves a war; a war ends only when its last holder releases it (seed 0: Altonia's war on Varfell ended in season 4 when the Katepano let it go). No peace event of any kind in any run.
- **Lateral:** feeds Argument (someone argues against an uttered word) and Knowledge.
- **Horizontal:** `tie.refused` 101, 93, 19, 49, 29, 25, 15; `commitment.ended` 59 in season 1 (the pledges written into the world at build being dropped), then about 13 to 19. `forgive` succeeds about a third of the time and rewrites the forgiver's stance.
- **Diagonal:** forgiveness changing who wages war on whom: nothing observed.
- **Under stress:** faction membership of places follows the living holder of the seat: killing three great holders empties Varfell and Hafenmark of their lands.

## Knowledge, rumour, records, secrets
- **Top-down:** an order or declaration is learned by those present the same day, others by letter later (`news.told`, `news.untold`).
- **Bottom-up:** reports, lies and forgeries travel upward to seat-holders (`tell`/`lie` prompted by ignored orders and by stores).
- **Vertical:** `interview` is refused about 9 times in 10; `interrogate` and `thread_read` never happen in play.
- **Lateral:** nearly every other slice's events end up as something researched, told or forged here: it is the largest receiver of cross-slice prompts (4,131 acts).
- **Horizontal:** forging grows with the seasons (`record.forged` 76, 139, 271, 176, 203, 225, 288) and is the single most common thing that happens; the same person forges the same paper many times over (see How characters choose).
- **Diagonal:** a forged paper being acted on as genuine by a court or an army: nothing observed.

## Argument and social contest
- **Top-down:** a sitting (a date convened by a seat) is where arguments are heard.
- **Bottom-up:** `argue` shifts the hearer's pursuits (`pursuit.moved`, written about 1,600 times), which is how talk below reaches what people want.
- **Vertical:** `speak` advances a petition toward its decision (`matter.carried`, `matter.turned`).
- **Lateral:** fed mostly by Bonds (uttered words to argue with) and Petitions.
- **Horizontal:** pursuits keep moving each season; nothing observed of a debate being settled and closed. Note from the hand-built hearing (battles.md 3): most hearings on the accuser's own matter end `dismissed` with no exchanges.
- **Diagonal:** argument won changing an office or a war: nothing observed.

## War and armies across a season
- **Top-down:** only a faction's head can `declare`; season 1 of every seed opens with 2 to 4 declarations; `march` sends people and armies; followers then `release` or `commit` to the war.
- **Bottom-up:** bodies broken on a march (body to 1) and places seized are what reach those above; nobody is seen suing for peace.
- **Vertical:** declare → march → arrive (days later) → `field.won`/`lost`/`unopposed` → `rung.seized`. `recruit`, `form_unit`, `assign_troops`, `order_unit`, `disband_unit`, `discharge_troops` are offered and (almost) never taken: the armies are the ones written at build.
- **Lateral:** takes prompts from Places (wounds), Personal combat, Food.
- **Horizontal:** marches 9, 10, 9, 10, 9, 13, 9 a season; wars declared mostly in season 1 and left standing; `train.refused` 98, 68, 7, 33, 31, 22, 12.
- **Diagonal:** a war changing a town's hunger or a court's docket: nothing observed as a logged chain.
- **Under stress:** forced war: 11 declarations and 38 marches in 3 seasons, no more places seized than in the control, no death, no surrender, no peace.
- **Sixteen seasons (seed 0):** marches fall from 9-13 to 4-6 a season; four of six wars are let go; `recruit` is first tried by choice in season 9.

## Mass battle
- **Top-down:** a march onto a defended place is what starts a field; the field resolves inside the act with no choice by anyone on the ground.
- **Bottom-up:** losses write back as body damage to the people who marched.
- **Vertical:** season act → module → degree and losses → place seized or not.
- **Lateral:** nothing observed.
- **Horizontal:** the losers march again the next season; no army is observed running out.
- **Diagonal:** nothing observed.
- **Under stress:** forced war: fields won or lost 14 against 6; no army destroyed.

## Personal combat and duels
- **Top-down:** nothing observed.
- **Bottom-up:** a challenge accepted and lost wounds a person (`duel.yielded`, `body.changed`) who is then tended, talked about, plotted over.
- **Vertical:** `challenge` is a paper handed or sent; `accept` starts the fight; answer windows run on MATTER. `fight` as a verb is rare (4 tries).
- **Lateral:** a major feeder of Knowledge (662 acts), War (111) and Bonds.
- **Horizontal:** duels continue at a low rate (3, 1, 3, 3, 2, 4, 1 yields a season); deaths from them in the long runs: none directly observed (deaths come from `body.changed` at the season's start).
- **Diagonal:** a duel between officers moving a faction's war: nothing observed.

## Dice, odds and shared foundations
- **Top-down / bottom-up / lateral / diagonal:** not separately observable from outside; see the degree table.
- **Vertical:** the same four degrees come back from the season's verbs; field results use Won/Lost/Drawn/Unopposed and `Declared`/`Wounded` appear as further labels.
- **Horizontal:** failure is the commonest degree throughout.

## How characters choose
- **Top-down:** an order or a date on someone's calendar narrows what they are asked about.
- **Bottom-up:** 9 in 10 deliberations are asked by a claim that has just landed (something seen or heard).
- **Vertical:** nothing observed beyond the above.
- **Lateral:** nothing observed.
- **Horizontal:** the same person repeats the same act on the same thing, many times within one run (list above).
- **Diagonal:** nothing observed.

## Time, turn order, world setup, ending
- **Top-down / bottom-up:** not applicable.
- **Vertical:** an act made on one day arrives 7 to 30 days later if it needs a road; a letter is read after the rider's days.
- **Lateral:** `term.matured` (papers, works, armies ripening) is the commonest actorless event and prompts other slices.
- **Horizontal:** 90-day seasons in five stretches; no ending of any kind is reached in any run, and no `ending.*` event is logged.
- **Diagonal:** nothing observed.
- **Under stress:** no setup tried ends the game.
- **Long run:** in seed 0 the population falls 100, 100, 100, 99, 98, ..., 96 (season 8), 90, 82 (season 10); see stress.md.

## The player seat
- **Top-down:** the seated King's sheet is over a thousand rows, most of them `covenant` and `issue` variants.
- **Bottom-up:** people come to the seat asking (`tend`, `train`, `tie`), answered yes or no.
- **Vertical:** results come back at the next stop, one line per pick with its fate and the reason when there is one.
- **Lateral / diagonal:** nothing observed.
- **Horizontal:** 20 stops over 4 seasons; see each seat file for what carried over (calendar, letters and orders out).
