# How the world is

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

"Observed" or [run] means seen in the running game, mostly at one world seed; other marks mean read in code or in a document. Anything marked PROPOSED INFILL is neither canon nor Jordan's statement. The Valoria wiki, the root of the lore (ED-WR-0081), has not been read, so a difference from early writing is a lead to check against it.

Marks: **[run]** observed by running, **[code]** read in code or data, **[doc]** read in a document. Line references are to the branch `claude/hopeful-heisenberg-8v2k8d` unless a commit is named.

## 0. Main findings

1. **[code][run]** The game holds the skeleton of society (offices, ladders, goals, heritage, kin roles) and almost none of its texture: no festival or holy day, no dated calendar, no effect of season, no marriage or birth, no burial or prayer, no literacy gate, no coin in the world, no mint or market, no name for any place.
2. **[run]** One season at seed 0 (about 50 s): 0 exchanges, 0 transfers, 0 goods made, 0 bonds formed; 8 pieces of news told and 9 not; 9 journeys completed, 35 turned back, 37 blocked, 48 migrations refused. Four seasons did not finish inside the 580 s limit.
3. **[doc]** Much more was written than the game reads: a literacy table by upbringing, folk religion and a tiered vocabulary, festival hooks, ransom and truce rules, settlement customs, a paragraph on the world beyond Altonia.
4. **[doc]** The repository has drifted from the lore it first quoted (section C). The largest: the Altonian conquest moved from 122 years before Solmund to about 50 after, with no record of a decision; guild entry and burgher rules vanished.
5. **[run]** Every named person's "want" in the built world is a line of test prose ("A person holding no office ... must be able to ..."), so what others overhear of an aim is not world.

Geography, maps, metaphysical stability, threadwork, the Calamity, institutions and individual leaders are covered in the other parts of this proposal; they appear here only where custom or belief hangs on them.

## A. The history walk: what was written and what rewrites dropped

Walked from e2ab15477 (2026-03-25) forward over every file ever added whose path suggests world writing. Not every commit diff was read.

| When / commit | Document | What it said about the world | Fate |
|---|---|---|---|
| 03-26, 98be85367 | compilation stages 1-4, canon designs | Histories; "Circles" social contacts graded by rarity; "Resources" graded from a night's stay to a mercenary company; 5-year Solmund lifespan | superseded |
| before 04-01 | compilation stages 6, 7, 13, 16 | 15-territory map with Niflhel black market, Einhir heartland, one territory per day of travel | replaced by 17-territory geography |
| 04-02, 49aeba760 | worldbuilding integration v1 | Owner lore quoted: guild life, levies, taxes, court attendance, Church vs Almaic Kyriakos, three indigenous nations, cognatic senior succession | **rewrite v2/v3 cut the levy system, Cardinal modifiers, Ministry and Guild advancement; the 04-13 split left empty headings** |
| 04-0x, 06480eb29 | Solmund cultural guide (553 lines) | folk and vernacular religion | replaced by the Solmund master document; the folk table survived |
| 04-17 | character histories v30 | childhoods of eight kinds of place, formations, vocations | archived under `.designs/`; only 34 lifepath codes reached the game |
| 07-17, 6cdd3698d | cast and culture expansion (proposal) | each faction's self-image, rite, material culture, law-custom; six regions; settlement customs (Roll swearing, ford reckoning, harvest home, gate vigil, shift descent) | **deleted 08-04 (cadf9c756) with its two companion documents; no ledger row under its own name** |

The 07-17 culture document is speculative (its own status line) but is the only writing that gives places customs. It can be recovered with `git show cadf9c756^:proposals/2026-07-17-cast-and-culture-expansion.md`.

## B. Topic by topic

Format: **Written** (where, and its standing) · **Game holds** · **Missing for play** · **Home** (where it should live) · **Met as** (how a player or character would meet it) · **PROPOSED INFILL** (mine, not the owner's; analogue cited). Infill is a proposal only; nothing here was changed in the repository.

Standing words used: *canon* = `canon/`; *design* = `.designs/` (archived, "ARCHIVED-NOT-CANON"); *ruled* = a ledger row quoting the owner; *proposed*; *retired* = deleted from the tree.

### 1. Peoples, languages, names

**Written.** Canon timeline: Einhir before the catastrophe; Altonian conquest and destruction of Valnese records, monuments and temples; three indigenous nations; Altonia; Schoenland. Geography (design): regional flavours (Italian, Swiss, Norwegian). Culture proposal (retired): a naming convention of saga-Norse personal names with Hanseatic-German place names, imperial Greek for Altonia; it describes existing names and marks new ones as proposals. **On language**, three lines only were found: the geography design says that before the Calamity the peninsula had the "same language, same Thread practices, same cultural foundation" (`geography_v30_infill.md`, Geographic Unity); the Solmund voice bible says Einhir descendants "speak the Church's language, the only language available"; the conviction track says a wholly Church-held territory has replaced "the old Einhir names for landmarks". A test case names "Einhir cultural/language instruction" (`engine/season/cases/chain/NPC1.yaml`). I found no description of what anyone speaks today, in any version searched. **[doc]**

**Game holds. [code][run]** Five heritages (`references/descriptor_registry.yaml`); seed 0: 45 persons none, 25 northern, 16 southern, 10 central Einhir, 2 Schoenlander, 2 Altonian. Believed heritage moves how one person regards another (the "caste estimate", gain 0.5, `data/fixtures.py`, hole H-358). Cohorts get heritage from the territory's distance band. No language field, no name lists, no name generator. A person individuated during play is named by their internal id and has no heritage (`engine/season/loop/census.py::_individuate`).

**Missing for play.** Names for new people; names for settlements and territories in the world itself (rungs have no name field; places are named only inside cohort labels **[run]**); whether anyone fails to understand anyone; how heritage is read from a face, voice or name.

**Home.** A names data file under `references/` (given names and bynames by heritage), read by the individuating step; a `name` on rungs filled from the geography file. Language, if wanted, belongs as a heritage-linked tag on a person, not a new system.

**Met as.** A stranger's name tells you their people; a clerk mocks a southern byname; a Church sermon in the only written language.

**PROPOSED INFILL.** One common spoken tongue across the peninsula today (the one-language line above is about the time before the Calamity); Einhir survives as song words, craft terms and place names, not as a language; Altonian is the language of treaty and the Kyriakos. Analogue: Breton, Welsh or Sámi under a state language, where the older tongue lasts in household, song and place names while office and writing use the other. (General historical knowledge; not searched.)

### 2. Classes, ranks, and who may do what

**Written.** *Canon:* an informal caste against southern Einhir, a gradient by distance from the Southernmost, "not a formal legal act" (timeline, The Caste System). *Design:* burgher status for Guild Masters and Free Masters; Journeymen Years; deed-monarchy and cognatic senior succession; per-faction rank ladders with entry gates (a sponsor; for Hafenmark, a year's residence) and livery by rank (Crown tabard, advocate's sash, huscarl's band, confessor's robe) (`faction_politics_v30.md`). *Lore quotes (04-02):* Guild entry rules; court attendance; vassal duties. *Retired:* caste annotations per named person (701eacfbf, `npc_roster_caste_annotations.md`: who profits, enforces or suffers); culture proposal: in Hafenmark a southern Einhir "cannot be entered on the Roll, and so cannot own, testify, or inherit" (speculative; not the owner's). **[doc]**

**Game holds. [code]** Who may act is decided by office powers, presence and what you hold. A title ladder (`offices.yaml: titles`, from the owner's own wording) and nine faction rank ladders (`offices.yaml: ladders`, e.g. Apprentice to Grand Guildmaster; Petitioner to Speaker-Regent). "Burgher" is a description string in `rosters.yaml`. A ladder marked as showing livery lets a witness read the post off the person (`offices.yaml: ladders`). There is no estate or class field on a person, and no commoner, noble or serf status. Heritage changes regard only; it bars nothing. Capability "supplies dice and gates nothing" (`verb_table.yaml:43`).

**Missing for play.** What a person without office may do that another may not: own land, bear arms, testify, sue, marry across the caste line, hold a seat, enter a trade. Dress and marks outside office, and forms of address. Any way the caste is met except a change in regard.

**Home.** A short closed list of legal standings in `rosters.yaml`, held on a person, read by the existing eligibility clauses (petition, testimony, seat conferral). Which standings exist is the owner's call: it changes the game.

**Met as.** A petition refused at the door; a witness not heard; a title used or withheld.

**PROPOSED INFILL.** Three customary standings, enforced by people, not statute: enrolled (burgher, clergy, knightly), free (country folk), unenrolled (much of the south). Unenrolled persons can act but need an enrolled sponsor to petition or testify. This keeps canon's "not a formal legal act". Analogue: town citizenship rolls against resident non-citizens in medieval German and Italian towns; the need for a patron or compurgator to be heard. (General historical knowledge; not searched.)

### 3. Family, marriage, inheritance

**Written.** *Canon:* cognatic senior succession "native to the deed-logic"; royal marriages (Lenneth; Elske to Altonia). *Design:* the same succession rule in all three duchies. A royal marriage can end by parliamentary annulment or by widowing (deprecated `succession_mechanic`, NPC state cards). The queen is Widow Regent if the king is eliminated (ruled, ED-IN-0357). Settlement play slice: a miller's widow whose only son is taken in the war levy (`goldenfurt_slice`). I found no custom for ordinary marriage, dowry, fostering, bastardy, adoption or property at death in any version searched. **[doc]**

**Game holds. [code][run]** Kin roles spouse, parent, child, sibling; heir order spouse, parent, sibling, child (`rosters.yaml: estate_heir_order`). At seed 0 there are 14 kin ties, one family and one spouse. Persons have no sex or gender field. None of the 75 verbs marries, betroths or births (`tie` and `knot` make bonds, not kin). The only step that makes a person in play is individuation from a demand, which gives no parents. No births. After one season: 0 bonds formed.

**Missing for play.** Marriage as an act and an alliance; births and coming of age; who gets a household's stores; widows and wards; contested inheritance below the crown. Without births a long game only loses people.

**Home.** Kin edges seeded in `npcs.yaml`/`cohorts.yaml`; marriage as one more instrument form in `instruments.yaml` (which already holds homage, wardship and tribute), so it is defined data, not a new system.

**Met as.** A match offered to end a feud; a widow petitioning for a workshop; a cousin contesting an estate.

**PROPOSED INFILL.** Consent makes a marriage; the Church wants it announced; property follows contract. Offices and titles pass to the eldest of either sex, as canon says. Farm land in the western fjords stays in the kin group, with a kinsman's right to buy it back if sold outside; a daughter not taking the farm takes movables or outlying land. Analogues: medieval canon law (consent sufficient; banns asked for from 1215 but not needed for validity: [late medieval marriage law](https://pages.uoregon.edu/dluebke/Reformations441/441MarriageLaw.html)); Norwegian odal right and the 1274 national law, which gave daughters inheritance ([Storting](https://www.stortinget.no/en/In-English/About-the-Storting/historical-highlights/magnus-lagabotes-landslov), [Odelsrett](https://en.wikipedia.org/wiki/Odelsrett); secondary sources, verify).

### 4. Customs, festivals, calendar

**Written.** *Canon:* years count "AG", After Solmund; the calendar's in-world name is open (E-03). No months or holy days in canon. *Design hooks for festivals:* sponsoring a festival, market or shrine as a governance act; a flourishing settlement holds a "local festival, trade fair"; a Cathedral settlement holds processions and sermons as devotion shifts (`settlement_layer_v30.md`); a deprecated event card, Einhir Festival, that the Church takes as pagan offence. *Design:* Hours of the Loom (morning and evening prayer); "feast days" in a sample sermon; one file writes "BS/AS" for canon's AG. *Retired culture proposal:* swearing of the burgher roll (Gransol), weighing at the ford (Goldenfurt), harvest home and granary count (Feldmark), night vigil at the south gate (Stillhelm), shift descent (miners), shore-shrine offering (Oastad). **[doc]**

**Game holds. [code][run]** Four season names marked as an assumption; every season multiplier is 1.0 and hardship 0 (a harsher winter was swept and not shipped). No calendar date exists at build or after one season. No festival, fast, fair or rite of life; "rite" in code means a form of hearing or assembly (`arrangements.yaml`).

**Missing for play.** Days when people gather; when rent and debts fall due; when fighting or trade stops; anything that makes spring differ from autumn.

**Home.** A calendar data file under `references/` (day, season, place or people, who attends, what falls due), read where meetings are already dated (`convene`, `date.scheduled`). Season effects already have a switch.

**Met as.** "Come at harvest home"; a debt called on quarter day; a vigil where a rumour spreads because everyone is there.

**PROPOSED INFILL.** Four quarter days, one a season, when hired terms end, rent and tithe fall due and courts sit; one local feast per settlement, starting from the six customs of the retired proposal. Analogues: English and Scottish quarter and term days and hiring fairs ([Quarter days](https://en.wikipedia.org/wiki/Quarter_days), [Hiring fair](https://www.wikiwand.com/en/articles/Hiring_fair); general reference pages); guild patron-saint feasts with attendance owed ([Guild feasts in medieval England](https://en.wikipedia.org/wiki/Guild_feasts_in_medieval_England)).

### 5. Faith as ordinary people live it

**Written.** *Design, draft or provisional:* folk forms: harvest songs that never name Solmund; threshold prayers ("faith as reflex"); sailors' invocations against the sea's Forgetting; funeral rites (the thread returns to the loom; no resurrection; "thread" and "pattern", not "soul") (`solmund_master_document.md` §15). Vocabulary in three tiers, orthodox, suppressed and forbidden (§16). Scripture, liturgy, hymns, saints' lives, pamphlets, memorial name lists (`solmund_artifacts_v30.md`, PROVISIONAL). **[doc]**

**Game holds. [code]** Devotion 0-5 to three creeds; 37 worship sites (chapel, church, cathedral by condition) that wear and can be built up. I found no act or roll formed on a worship site (searched code and data for "worship": only venue and condition rows). No prayer, burial, blessing, confession or tithe. Church offices and structure belong to another reader.

**Missing for play.** What a household does at a birth or death; what the parish priest knows of people; heresy as something a neighbour can hear said.

**Home.** The vocabulary tiers as a small data list, so speech can carry a forbidden word; rites in the calendar file.

**Met as.** A funeral where the wrong word is said; a doorway prayer; a harvest song the inquisitor cannot fault but dislikes.

**PROPOSED INFILL.** Parish custom: a child named within the season of birth; the dead buried with the name read into the parish list; a threshold saying at every journey. In the south the same acts carry Einhir words. Analogue: parish life-cycle rites with older local practice kept inside them (Brittany, rural Norway; general knowledge, not searched).

### 6. Economy, trade, money, what places make

**Written.** *Geography file (header canonical):* one line per settlement (breadbasket and granary at Feldmark, salt-trade town, mining villages, fishing villages, a salt-pan village, a tolled ford). *Canon:* trade via Schoenland from 220, direct Altonian trade from 238, arms sold to all sides. *Design:* guild organisation and monopoly. *Lore quotes:* entrance tax; Church tithes and charities. *Retired proposals:* toll-culture, weigh-house, tithe barn, salt measure. **[doc]**

**Game holds. [code][run]** Twelve goods kinds plus `arms`: grain, salt, timber, ore, coin and weapons/armour. Three producing sites: harbour (grain 40, salt 30), seam (ore 50, timber 10), field (grain 40). Recipes: coin from ore at a mint, arms from ore and timber at a smithy (marked invented); **the built world has no mint and no smithy**, and no coin at all. Every price base is 1000 (marked as the control). So the salt-pan village and fishing villages are "harbours", the timber town is a "seam", and the cathedral city gets a mine. No fish, wool, cloth, furs, iron as distinct from ore, wine or ale. In one season at seed 0: 0 exchanges, 0 transfers, 0 goods made, 0 coin.

**Missing for play.** What each place makes that others want; a way to pay wages, rent, toll or tax; what travels on which road; why Schoenland matters in the game.

**Home.** More `matter_kinds` rows and a per-settlement produce list keyed to the geography file; price bases per good.

**Met as.** A salt carrier held at a toll; a fishwife paid in grain; a shortage you can name.

**PROPOSED INFILL.** Coin is scarce: debts and wages are counted in coin but mostly settled in goods and credit, reckoned at quarter day. Produce by place from the geography lines: salt (Saltbrück, Salgrund), stockfish (fjord villages), timber (Rendstad valley), ore (Halvarshelm), grain (Kronmark, Feldmark). Analogue: chronic shortage of small coin, silver as money of account, settlement by credit and barter in medieval Europe ([Kohn, survey of money](https://www.gwern.net/doc/economics/1999-kohn.pdf); [Munro, lecture notes](https://www.economics.utoronto.ca/munro5/MONEYLEC.htm)); stockfish-for-grain exchange between Norway and the Hansa (general knowledge, not searched).

### 7. Travel, roads, seas (as lived; maps are in `11_geography_and_threadwork.md`)

**Written.** Sea travel south is shut by the Maritime Forgetting; folk answer it with sailors' invocations. Journeymen travel "the kingdom and abroad" (lore). Early compilation: one territory a day. **[doc]**

**Game holds. [code][run]** `move` and `migrate` with refusals; settlement adjacency (55 links); a journey price by terrain that is **switched off** (`route_pricing="off"`, so every priced journey costs one point). One season: 9 moved, 35 turned back, 37 blocked, 48 migrations refused. No roads, ships, seasons of travel, lodging, toll or safe-conduct as things.

**Missing for play.** How long news or a person takes; who may stop you; why a road matters.

**Home.** The existing route price, switched on or deleted (CLAUDE.md §0.2 forbids shipping it dark); tolls and passes as instrument forms.

**Met as.** A letter that arrives after the decision; a toll you cannot pay.

**PROPOSED INFILL.** About 15-20 miles a day on foot or with carts, 30-40 mounted, up to about 55-60 for a hired courier in short bursts; passes shut in winter. Analogue: medieval French and English road studies ([Medievalists.net](https://www.medievalists.net/2019/08/travel-middle-ages-road/), [transport summary](https://www.encyclopedia.com/history/news-wires-white-papers-and-books/transportation-means-conveyance); secondary).

### 8. Knowledge, literacy, news

**Written.** A literacy table by upbringing: full for church, ducal household, monastic and practitioner upbringing; "Trade" for guild apprentices (contracts, ledgers, marks, not scripture); "Functional" for soldiers (orders and dispatches); self-taught people illiterate unless stated; "in a mostly oral society, literacy is power" (`character_histories_v30.md`, Literacy model). The Church runs the only widespread education. News reaches a player as "tavern conversation, broadsheet, market rumor", marked unverified (`scale_transitions_v30.md`). **[doc]**

**Game holds. [code]** A real news model: presence, watching, knots, holding a document, reach by event kind, and telling, each with its own source mark (`rosters.yaml: witness_channels`). This is the strongest piece of "how the world is". But nothing is literate or illiterate: capability supplies dice only, so anyone who holds a paper has what it says. No crier, pulpit, market day or courier as carriers. 34 lifepath codes are all that survive of the upbringing table.

**Missing for play.** Who can read; who reads aloud to whom; where news pools (church door, market, inn); how rumour differs from proclamation.

**Home.** A literacy value derived from lifepath, read by the document channel; named gathering places (venues already exist) as news pools on calendar days.

**Met as.** A farmer who must ask the priest what the writ says, and the priest who shades it.

**PROPOSED INFILL.** Decrees are cried at markets and crossroads and read at church doors; most country people hear them from the priest or a neighbour. Printed matter is not common unless you say so ("broadsheet" above implies some printing: a choice for the owner). Analogue: paid royal criers in France from the 13th century ([Medievalists.net](https://www.medievalists.net/?p=106459); search summary, verify); "pragmatic literacy" among merchants and officials ([Lacey](https://lamop.pantheonsorbonne.fr/sites/default/files/inline-files/Helen_Lacey.pdf)).

### 9. War and arms as custom

**Written.** Ransom (2 Wealth per general; holding a captive costs standing; after three seasons execute or other choice; refusal offends the norms of conduct), truce, peace, tribute and capitulation forms (`faction_layer_v30.md`); levies raisable by the Crown from dukes and Church (lore); the levy that takes an only son (settlement slice). Löwenritter belong to another reader. **[doc]**

**Game holds. [code][run]** Muster, march, field battle, capture, raze, requisition; grounds for claiming land; levies shirked (20 in one season); instrument forms for tribute and capitulation. No ransom (searched code and data), no truce or parley, no campaign season, no rule on who may bear arms, no feud compensation.

**Missing for play.** What a captive is worth; when fighting is improper; what soldiers may take; what a family is owed for a death.

**Home.** Ransom and truce as instrument forms; campaign season in the calendar file.

**Met as.** A ransom your household cannot raise; a harvest truce someone breaks.

**PROPOSED INFILL.** Ransom is normal for anyone with a house behind them; common soldiers are exchanged or stripped and released; no fighting on holy days or in the harvest weeks, enforced by the Church and often broken; a killing can be settled by payment before a court. Analogues: Peace and Truce of God, and ransom among knights in the Hundred Years' War ([Stacey](https://courses.washington.edu/hist112/Winter2007/documents_2007/Stacey_Age_of_Chivalry.pdf), [Ambühl](https://cambridge.org/core/books/prisoners-of-war-in-the-hundred-years-war/7D466A5A7A1DC3E985EFC89165BBDABE)); Germanic wergild (general knowledge, not searched).

### 10. History and what is remembered of it

**Written.** *Canon:* a full chronology from the Einhir site-network to 245 AG; the popular story blames southern Einhir practitioners for the Calamity; Altonia destroyed records. *Design:* Einhir oral tradition, the Varfell skald as lawspeaker and keeper of memory, the Restoration's memorial name lists, Einhir fragments in work songs. *Retired:* recitation of descent at successions and feuds. **[doc]**

**Game holds. [code][run]** Persons keep ledgers of claims with sources; a chronicle names eras and stories from play (`telling.yaml`, marked "authored for play, not canon"). The past before the start is not held: no one remembers the secession, the Calamity or a grudge. The ruled "old grievance" at world start (ED-WR-0077) is not built.

**Missing for play.** What each people believes happened, and how they differ; anniversaries; monuments.

**Home.** Seeded claims at world build (the same seed step as the old grievance), with a teller and a heritage, so versions can conflict.

**Met as.** An old woman and a priest giving two accounts of the same ruin.

**PROPOSED INFILL.** Each heritage and the Church hold a short, differing account of three events (the Calamity, the conquest, the secession). Analogue: national and confessional memory kept by song, liturgy and lawspeakers, such as the Icelandic lawspeaker (general knowledge).

### 11. Neighbouring nations

**Written.** *Canon:* Altonia (conquest, containment of the Church, trade, a royal marriage); Schoenland. *Ruled:* Schoenland is a neutral offshore trade nation that deals with both sides (ED-IN-0356); foreign powers act by envoys and trade, with no armies for now (ED-WR-0079). *Design:* "Altonia occupies the continent east and north... Beyond Altonia to the northwest, other nations exist but cannot easily trade with Valoria due to Altonian naval and territorial control" (`geography_v30_infill.md`); the Almaic Kyriakos, Altonia's state religion; an Altonian court and Emperor in arc cards. *Retired:* an Altonian culture sketch (imperial condescension, legal view of secession as rebellion, gifts up and recognition down). I found no name, people or custom for any nation beyond Altonia. **[doc]**

**Game holds. [code]** Altonian and Schoenlander heritage (2 persons each at seed 0), a foreign-seat list, T16 for Schoenland. Nothing of either's custom, language, coin or goods.

**Missing for play.** What their envoys want and how they are received; what their goods are; how their people are treated here.

**Home.** Instrument forms for embassy and trade terms; goods lists (section 6).

**Met as.** An envoy whose gifts must be answered in kind; a Schoenland factor buying both sides' grain.

**PROPOSED INFILL.** Altonia treats the peninsula as a lost province and will not call its ruler an equal; Schoenland sells to anyone and lends to them too. Analogues: Byzantine diplomatic ranking of foreign rulers; Ragusa's trading neutrality (general knowledge; the retired culture proposal names both).

## C. Where later text departs from the earliest lore held here

The owner's wiki is the root of the lore (ED-WR-0081); I did not try to read it. The nearest witness in the repository is the set of "From lore:" quotations in `worldbuilding_integration_v1.md` (commit 49aeba760). They are quotations taken by an assistant from documents pasted into its instructions, so each row below needs checking against the wiki. **Deliberate** = a recorded ruling or editorial decision; *owner* means the owner's words are recorded. **Loss?** = no record of a decision found. **[doc]** throughout.

| Lore as first quoted | Now | Verdict |
|---|---|---|
| [the retired name] | Solmund | Deliberate, owner (v1: "User stated '[the retired name] is now Solmund'"; ruled naming gate) |
| Altonian conquest **122 before Solmund** | canon: about 50-200 AG, after Solmund, the Church already living under it | **Loss? Check first.** A history search finds "122 Before" only in that first integration file: the 04-03 rewrite dropped it, and canon's "~50 AG" was written on 04-11 (701eacfbf). It changes whether the Church predates or follows conquest |
| Secession Wars "50-67", 17 years | canon: about 195-200 AG | Deliberate by an assistant's recommendation ("Canonical timeline governs. Lore dates are from pre-project drafts"); no owner statement found. Check |
| Three **indigenous nations** that worshipped the Einhir | Altonian administrative overlays; pre-Calamity order "unknowable" | Deliberate (D-2, ED-723, 04-20), owner words not found. **Canon still says "three indigenous nations"** in its Secession section |
| Diocese of Valoria organised them | absent | Loss? (only ever in the first integration file) |
| "Valn Peninsula" | "Valorian peninsula" ("Valnese" survives) | Loss? |
| Guild entry: member's child or three vouchers; proof of skill; entrance tax | absent | **Loss?** |
| Ministry of Guilds: defines guilds, keeps membership lists, contracts with the court, sets tax, stops unregistered trade | "provides Crown oversight" plus an event card | **Loss?** |
| Ministry reads the lists to decide who is a burgher | "Guild Masters and Free Masters qualify" | Loss? |
| Journeymen travel kingdom **and abroad** | "3+ territories" | Loss? (small) |
| Four guild ranks | game ladder has seven (adds Senior Guild Master, Comptroller-equivalent, Grand Guildmaster) | Added from faction design; no decision found on the lore's four |
| Council of five per guild, meeting in a city Guild Forum | Council and Forum kept in design; judging members' disputes is only a proposal | Mostly kept |
| Church levies in every cathedral city, two thirds callable by the King | mechanic cut ("already reflected in starting Military stats") | Deliberate cut of the mechanic (v3); the duty itself is now nowhere in play |
| Church taxed on its owned lands | design keeps a Crown tax on Church lands; canon speaks of a tax-exempt cathedral city (under Altonia) | Probably compatible across eras; check |
| Dukes and Counts pay tax and owe two thirds of levies; privy councils | dropped with the v3 cut of ducal administration (its header names only the levy) | **Loss?** (privy councils, vassal tax) |
| Nobles spend half their time or more at court; court service outranks local office | one game-master note on absent dukes | Loss? (prestige) |
| Parliament may depose if the **Holy See and the Imperial Court** find the monarch unfit | Parliament vote plus Holy See concurrence | **Loss?** The integration itself swapped the Court for Parliament (see `08_orders_and_parliament.md`) |
| Church opposes Altonia's Almaic Kyriakos and grows inside Altonia | design keeps it; canon mentions a Solmundan minority, never the Kyriakos | Canon omission; an audit called it "never adopted into the design" |
| Excommunication recommended by the Cardinal of Justice; penance and public service; sometimes banishment | paths kept; the recommending step not found in v30 | Minor, check |
| Duke "Dienton" Vaynard, "The White Wolf" | Magnus; epithet kept | Deliberate (ED-775, 04-30) |
| "Inga" Baralta | Inge | Assistant recommendation; the design file still asks to confirm |
| Head of Church "Holy See" | "Confessor" as address, "Holy See" as office | Recommendation, both kept |
| Varfell holds Oastad | T13 Oastad exists; T4 is Grauwald (was Vargstad) | Map change (see `11_geography_and_threadwork.md`) |
| Valorsmark holds Lowenskyst, Himmelenger, Arcansheld, Stillhelm | Lowenskyst Crown again on the live map; Himmelenger a sovereign Church city; no Arcansheld seen | Map (see `11_geography_and_threadwork.md`); the session log also quotes lore as "Himmelenger is Crown territory... NOT Church-controlled", which the game contradicts. **Check** |
| "Revolution" | Restoration Movement | Deliberate (timeline faction table) |
| Altonia destroyed Valnese records, monuments, temples; cognatic senior succession | unchanged | Held |

Later than the lore but not against a quoted lore line (deliberate, recorded): Solmund's span 5 years to 12 (D-1); Schoenland neutral (ED-IN-0356).

## D. What I found nobody has written

Searched: the working tree, `canon/`, `.designs/`, and a pattern search of prose and data file versions across all commits (18,925 versions, leaving out code, tests, tools and JSON; patterns per topic, so a passage in other words could be missed, as the "same language" line first was).

- The language spoken today, and names for new people by heritage.
- Ordinary marriage, dowry, birth, fostering, adoption, widowhood property.
- Months, week, market days, a named feast day in canon.
- What people eat and drink; everyday dress and what may not be worn (only rank livery is written).
- Coin names, wages, rents, prices.
- How ordinary people mark a death beyond one line on funeral rites.
- Any nation beyond Altonia (beyond the sentence that they exist).

## E. Contradictions

1. Canon timeline: "three indigenous nations" (Secession section) against D-2's colonial overlays; `worldbuilding_v30_infill.md` still heads it "Three Indigenous Nations" while the main file says Altonian provinces.
2. Canon says the Secession followed "200 years of colonial rule" but dates the rule about 50-200 AG (150 years).
3. Calendar: canon "AG"; the worldbuilding rename step says "AS/BS".
4. "Mostly oral society" with an illiteracy rule (histories) against "broadsheet" (scale transitions) and "printed" territory cards.
5. Restoration leader: proposed Solvei Kaldring (worldbuilding) against Yrsa Vossen (cast, goals).
6. Guild ranks: four (lore, worldbuilding) against seven (`offices.yaml`).
7. "Same language" before the Calamity (geography) sits beside pre-Calamity organisation being "unknowable" (D-2).

## F. Not checked

- The wiki (not readable; not attempted).
- Uncommitted material, and images or non-text files in history.
- Not every history hit was opened: the pattern search returned thousands of lines; I read samples filtered to design, canon, reference and deprecated paths.
- Research folder: searched for coverage of daily life and found little; the lane files were not read in full.
- Whether rejected journeys and migrations in the one-season run are custom-relevant; only counted.
- Infill marked "general knowledge" has no source behind it here; web sources were read as search summaries, not opened.
