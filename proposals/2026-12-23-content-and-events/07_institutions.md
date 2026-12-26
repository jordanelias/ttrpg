# Political and religious institutions

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

"Observed" or [run] means seen in the running game, mostly at one world seed; other marks mean read in code or in a document. Anything marked PROPOSED INFILL is neither canon nor Jordan's statement. The Valoria wiki, the root of the lore (ED-WR-0081), has not been read, so a difference from early writing is a lead to check against it.

Read-only research, 2026-12-24, at `cc2f75c8e`. Nothing in the repository was changed.

Marks: **[run]** observed by running the game (seed 0, four seasons, foreign powers on) · **[code]** read in code or data · **[doc]** read in a document. "Ruled" means a ledger row or a quoted ruling says so. "Lore" means the owner's pre-project writing as transcribed in git: `49aeba760:designs/worldbuilding/worldbuilding_integration_v1.md` (lines marked "From lore:") and `31d6a80ee:references/params_board_game.md` ("PP-194, from original source documents"). **PROPOSED INFILL** means no writing I found says it.

People are named only where an office needs them (see `10_leaders.md`). Löwenritter, Risk Breakers and Parliament are in `08_orders_and_parliament.md`.

---

## Main findings

1. **The institutions are mostly written; the game holds their heads and little below.** 34 seats, 100 people, 7 factions, 38 settlements. No Count, Lord, Mayor, reeve, judge, bishop, parish priest, abbot, Templar or tax officer has a seat or a person, and there is one Inquisitor [run].
2. **The Church is the most fully written institution and the thinnest against its writing**: four arms, a rank ladder with entry gates, two sub-ladders, four departments, an investigation and tribunal procedure, jurisdiction by territory, tithe and charity rules, scripture and liturgy. The game has seven seats at one city and no rite, tithe, ordination or sanction verb [doc, run, code].
3. **What institutions do in a run is mostly swearing and moving.** In 953 acts over four seasons: `covenant` 39, `march` 19, `dispatch` 13, `establish` 9, `open_case` 7 (all the Cardinal of Justice); `confer`, `revoke`, `determine`, `convene`, `requisition`, `succeed`, `transfer` **0** [run].
4. **Two writings conflict on the Church's head and its elections** (see Contradictions). The owner's lore makes the Holy See the head who appoints Cardinals; a later design makes "Holy See" an outside body and has Prelates elect Cardinals. The game follows the lore for appointment.
5. **Most gaps are conversions, not inventions.** Genuinely unwritten: rates and schedules of dues, a law table, who appoints local officials and parish clergy, electors in the game, what each body wants from its members each year.

---

## Inventory: every institution and faction named in the history

Method: every added line of every `.md`/`.yaml`/`.txt` ever committed, oldest first (audit, research, ledger and test paths excluded), searched for institution names [doc]. 725 name forms; real-world analogues and game-mechanic phrases dropped. "Game" = what the built world holds [run/code].

| Institution | First | Main writing (last or best home) | Game |
|---|---|---|---|
| Church of Solmund (first under the retired name) | 03-25 `92c14078e` | §1 below | 7 seats, 37 places of worship |
| Holy See; College of Prelates; four Cardinal arms; four Dicasteries | 04-02 / 04-17 | §1 | Holy See as a body name; Cardinals |
| Inquisition; Church and Excommunication Tribunal | 03-26 | §1 | 1 Inquisitor; two hearing forms |
| Knights Templar; Parish Militia | 03-25 `c5a1ffbc3`, 03-31 | §1 | 1 chapter house, no Templar |
| Almaic Kyriakos (Altonia's religion) | 03-26 | lore; `stage5_clocks` | none |
| Crown; Inner Circle; Royal Guard; Royal and Imperial Court | 03-25 | §2 | Inner Circle seats |
| Ministries (Law, Taxation, Water, Granaries, Logothetes, Guilds; proposed Universities); Rectorates; Praefectures | 04-02 | lore; `faction_politics_v30` | one clerk |
| Ministry of the Peninsula | 04-17 | `factions_personal_v30` §8.9b | none |
| Privy councils; Regency Council | 03-31 | lore | none |
| Valorsmark, Hafenmark (Inner Council), Varfell (Jarl Assembly and five councils) | 03-25 / 04-17 | §3 | dukes and a few council seats |
| Guilds (Guildmaster Council, Guild Forum) | 03-25 | §7 | 2 seats |
| Restoration Movement / "People's Revolution" | 03-25 | §8 | 1 seat |
| Niflhel (Quiet Network) | 03-25 | §9 | none |
| Wardens of the Thread (Southernmost) | 03-30 | `designs/edeyja_npc.md` onward; `.designs/systems/npcs/reference/edeyja_npc.md` | none as a body |
| Town holders: Seggio, Commune, Guild and Church "subnational" managers | 07-11 | `governance_ripple_substrate_v1`, `settlement_layer_v30` | a `commune` constitution |
| Reformed Settlement Church | 04-04 | ED-085 (three responses) | none |
| Altonia; Schoenland | 03-25 | §10 | 2 seats; 1 person |
| Court Parliament; Löwenritter; Riskbreakers | 03-25 | `08_orders_and_parliament.md` | 0 / 1 / 2 seats |

---

## 1. The Church of Solmund

### 1.1 The structure as written

**Name and belief.** The Church, first written under the retired name, became the Church of Solmund [doc: lore, rename]. It worships Solmund as an unchanging, all-knowing God who determines all; Solmund did not found it or design its rites or structure; the error is a category error, not a fraud (`canon/philosophy/08_history.md`; ruled 2026-09-07) [doc].

**Rise.** Forms in the first 200 years: Cardinals, dioceses, Templars, a monopoly on education, one orthodoxy. Altonia contains it by granting a cathedral city, tax-free religious lands, education, archives and charity for political quiet. It consecrates the first Almqvist king (`canon/03_canonical_timeline.md` lines 50–62) [doc]. `PP-726` (`9b56c9d9d`) makes Himmelenger a sovereign church city-state like the Vatican; ED-IN-0342 says the Church owns its own territory (ruled) [doc].

**Head and Cardinals** [doc: lore, PP-194]:
- The **Holy See**, elected from among the bishops, second only to the Monarch. The design title is **Confessor**.
- Four Cardinals appointed by the Holy See: **Fortitude** (Knights Templar; monstrous incursions), **Justice** (Grand Adjudication, Inquisitors, excommunication recommendations, suppressing texts), **Prudence** (tithes, charities, church land), **Temperance** (universities, observatories, monasteries, archives).
- A dead Cardinal is replaced at year end. A Cardinal may challenge the Confessor when the Church is unstable.
- Named: Olafsson (Justice, "per Jordan 2026-05-08", `references/npc_registry.yaml`), Klapp (Temperance), Jarnstal (Fortitude), Tormann (Prudence); Confessor Himlensendt; Sæmund Haelgrund, Field Inquisitor, **not** a Cardinal; Gustav Linder, the Archbishop's representative at court.

**Departments** (`.designs/systems/factions/reference/faction_politics_v30.md` §7.3) [doc]: Defense of the Faith (Fortitude), Doctrinal Adjudication (Justice), Temporal Affairs (Prudence), Doctrine and Archives (Temperance). Staffed by Canons, Bishop's Delegates and Prelates, each chaired by its Cardinal, with competence and corruption that matter. The Confessor may move jurisdictions at a cost.

**Ranks** (same file §1.4) [doc]:

| Rank | Entry | What it allows |
|---|---|---|
| Catechumen | a season in a Church town, instruction | attend rites |
| Lay Confessor | witness a Codex reading at Himmelenger | assist at ceremony |
| Deacon | two duties, scripture examination | conduct minor services; serve a cathedral |
| Canon | invested by a Cardinal; chooses an arm | authority in one territory; may sanction investigations |
| Bishop's Delegate | public defence of doctrine, Cardinal's endorsement | church trials in own territory; bless or withhold |
| Prelate | all five Prelates confirm, and a recognised deed | College of five; may succeed the Confessor |
| Cardinal | vacancy; College elects by two thirds | heads an arm |
| Confessor-Presumptive, then Confessor | College majority, then consecration: Holy See concurrence, College unanimity, ceremony at Himmelenger | heads the Church |

Demotion causes are listed per rank (heresy, unreported thread activity, failed duty).

**Inquisition** (§2.3 there): Scribe, Junior Inquisitor, Inquisitor, Senior, Inquisitor-General, Grand Inquisitor (the Cardinal of Justice's level). Rank 2 may open heresy proceedings against ordinary people; rank 3 against high-standing people with the Cardinal's leave [doc].
- **Investigation** (`social_contest_v30.md` §7.3, ED-772): file and summon (1 season), investigate with one interrogation a season (2–4), verdict: acquit, suspend for lack of evidence, or send to tribunal. It lapses if the Inquisitor dies or falls; one investigation per target [doc].
- **Excommunication tribunal** (§7.1 there, ED-625): needs evidence or a broken vow; heavily tilted to the Church; no supporting witnesses. Results: loss of standing and legitimacy, exclusion from Parliament's motions, companions may leave. Lifted by an act of contrition. Lore adds: recommended by the Cardinal of Justice; penance, public service, sometimes banishment; `worldbuilding_v30` adds release by a great debate [doc].
- **Jurisdiction by who holds the land** (`4d69e6995:designs/npcs/npc_behavior_v30.md` §2.13a, ED-670): full on Church land; on Crown land only with permission requested by the Archbishop's representative; **blocked in Hafenmark** (extradition may be asked); tolerated and resisted in Varfell, where the Jarl Council may overrule a sentence; none on unheld land [doc].
- **The Confessor accused**: three of the College decide (ED-629, resolved) [doc].
- **The Church does not investigate its own** members who act in its interest (PP-349) [doc].

**Templars** (`c5a1ffbc3:designs/batch_bc_designs.md` G-045; `faction_politics_v30` §2.4) [doc]: a Church military asset, deployed only on the Cardinal of Fortitude's order, immune in church matters, defensive only (Jarnstal would widen this), losses slow to replace, may arrest a convicted heretic. Ranks: Postulant, Templar, Sergeant, Commander, Master, Grand Master. Jarnstal's drift toward Templar independence is written as a crisis.

**Money and land** [doc]:
- Levies stationed in cathedrals in every major city; the King may raise two thirds. The Church is taxed on the land it owns (lore).
- Tithes (`worldbuilding_integration_v1` §10.1, a design built on the lore): from church land, half as much from cathedral territories, none from very poor ones, where the Cardinal of Prudence runs charities instead; charities build popular support and compete with the Restoration; guild pressure can suspend a tithe.
- Buildings (ED-319, resolved): a parish takes two seasons of church work, a cathedral three more; one per territory; a parish survives a change of ruler. Over-tithing produces a parish revolt in which parish leaders refuse collection (`npc_roster`, `arc_register`).

**Scripture and rite** (`.designs/systems/world/reference/solmund_master_document.md` §13–14) [doc]: the Weavings of Solmund (scripture), Hours of the Loom (daily liturgy), hymns, cathedral inscriptions, doctrinal treatises, texts from cathedral school or monastery, lives of holy figures. Against them: practitioner clergy's journals, Einhir fragments, Restoration counter-theology. Church relics include "originary Locks" (`valoria_narrative_scenario_chains.md`). Marriage is a sacrament (`npc_character_analyses_existing`).

**Public power** [doc]: a growing Church influence lets it claim land. CI 100 version: a mass seizure declaration wherever a church building stands, proclaimed by the Archbishop, resolved per territory, and the Church must then govern what it takes (`campaign_architecture_v1` §1.3, `conviction_track_v30` §2). Ruled 2026-10/11: build theocratic seizure from accumulated world events (ED-IN-0343–0345). At influence 40+ advancement ceremonies of Crown and Hafenmark need the Archbishop's representative (`faction_politics_v30`).

**Abroad** [doc: lore]: the Church opposes Altonia's Almaic Kyriakos and grows inside Altonia.

### 1.2 What the game holds

- Seats at Himmelenger (territory T9, one settlement): Confessor (body "Holy See", `elected`, realm-wide, convene/confer/determine/issue/revoke, nobody can remove), Cardinals Justice (realm, determine/convene/issue/dispatch), Fortitude (issue/convene), Prudence and Temperance (issue), Senior Inquisitor (determine/dispatch); Archbishop's representative at court (issue) [run].
- `offices.yaml: titles.ladders` keeps the church, inquisitor and templar **rank names** only; no gate, duty or demotion [code].
- 37 places of worship (3 cathedrals), 3 scriptoria, 1 chapter house. **Nobody serves any of them** [run].
- Church store at T9: 80 grain, 40 salt [run].
- Proceedings: `inquisition_hearing`, `excommunication_deliberation` (quorum 2, ends in a ban), `examination`, `tribunal`; a `theocracy` constitution that makes debate and parliament unlawful and doubles church weight [code: `arrangements.yaml`].
- Goals: spread orthodoxy; root out heresy (read as any vow-shaped deed or Einhir tie, which the file itself calls looser than its text); suppress the Restoration [code: `goals.yaml`].
- Church influence is computed and brings about nothing; the war ground for a church under theocratic war always answers no [doc: `proposals/2026-12-23-content-and-events/02_gaps.md`].
- In four seasons: Confessor and Cardinals swear to their own Church; Prudence seizes a place three times; the two Justice seats march; Justice opens 7 cases; **no case is decided** [run].

### 1.3 What was lost or weakened on the way

| Written | Now |
|---|---|
| Elected Holy See, chosen from bishops | `elected` seat with no electors; no bishops |
| Holy See appoints Cardinals; year-end replacement | Cardinals `appointed`; nothing replaces one |
| Departments under each Cardinal | gone; `body` labels only |
| Ranks with gates, duties, demotion | names only |
| Investigation as a multi-season procedure | hearing forms without the stages or evidence bar |
| Jurisdiction differs by territory; Hafenmark bars trials | the two Justice seats have realm-wide scope; I found no limit by who holds the land |
| Tithe and charity | none |
| Cathedral levy the King may raise | none |
| Parish building, parish revolt | buildings seeded; no building of them, no parish |
| Templar force | a building |
| Self-protection of own members (PP-349) | none found |
| Parliament may stay a trial (ED-631) | **struck**; do not revive it |

### 1.4 Missing content, owner, triggers

| Missing | Owner file (`engine/season/`) | Called up by | Changes |
|---|---|---|---|
| Doctrine as statements a person can hold, preach or deny; which deeds are heresy | `rosters.yaml` | preaching, a seen deed | who is accused; what spreads |
| Rites (liturgy, marriage, burial, ordination, consecration) | `rosters.yaml`; `verb_table.yaml` only if an existing verb cannot carry one | birth, death, marriage, vacancy | standing, legitimacy, kin |
| Sees, cathedral clergy, parishes, houses, university | `offices.yaml` (vacant rows by template) | an empty seat | who acts locally |
| Electors (College; bishops for the Confessor) | `offices.yaml` | death | who heads the Church |
| Investigation stages, evidence bar, jurisdiction by holder | `arrangements.yaml` | a filed suspicion | whether a trial can happen |
| Tithe, charity, levy | `instruments.yaml` (forms), `rosters.yaml` (shares) | harvest, shortage, muster | stores; popular support |
| Sanctions (penance, excommunication, interdict) and their release | `arrangements.yaml`, `instruments.yaml` | defiance | who will deal with whom |
| Seizure of land from influence | `rosters.yaml: casus_grounds` and the existing strife path | accumulated events | land, war |

### 1.5 PROPOSED INFILL (only where the writing above is silent)

- **Sees**: canon says dioceses and lore says bishops, but no see is named. One vacant see per duchy at the cathedral city: `proposals/2026-11-12-subsystem-audit-suite/proposals/15_INSTITUTIONS_PAPACY_E_*.md` item 1 (itself PROPOSED).
- **Parish priest**: a parish is written but not who fills it. The local lord nominates, the bishop admits, which the game's `nominated` basis already expresses. Analogue: [advowson](https://en.wikipedia.org/wiki/Advowson), [benefice](https://www.wikipedia.org/wiki/Benefice).
- **Tithe share and timing**: one tenth of grain yearly by writ to see-holders (PAPACY_E item 2; first value marked as an assumption there).
- **Interdict on a place** (rites and alms withheld): `15_INSTITUTIONS_PAPACY_D_sanction_and_absolution.md`. Excommunication of a person is already written.
- **Proof standard for a heresy case**: two witnesses before harsh questioning, one appeal: `research/social_contest_procedures/02_inquisition_heresy_procedure.md`.

---

## 2. The Crown

**Written.** Royalty comes from deeds in the secession war: first the king, then the first Dukes of Hafenmark and Varfell (owner, quoted in `proposals/2026-11-12-subsystem-audit-suite/INSTITUTIONS_BRIEF.md`; ruled). Valorsmark is a faction, the King holds land and has the Dukes as vassals (ED-IN-0342, ruled). Imperial Court of nobles and advisors, advisory. Ministries whose Ministers Parliament nominates and the Monarch confirms; Rectorates carry out law and are reviewed by the Ministry of Law; Praefectures under Civil Magistrates who chair local councils; vassals spend half their time or more at court (lore). Inner Circle: Marshal, Treasurer, Spymaster, Archbishop's representative (`faction_canon_v30`, marked CANONICAL, quarantined) [doc].

**Game.** King (inheritance, full remit), duke, queen, heir, princess, Marshal, Treasurer, Spymaster, Steward, Archbishop's rep, parliamentary clerk, guard captain; three lords sworn to the King [run]. No Minister, Rectorate, magistrate or Praefecture seat; those words are in `rosters.yaml: office_bodies` with nobody in them [code, run]. The King swears to his own faction 6 times, dispatches once, decides nothing [run].

**Missing.** Ministry and magistrate posts and their powers; where the court sits and what absence costs; what the Treasurer holds and collects; the yearly demand on each duchy.

**Owner.** `offices.yaml`, `rosters.yaml: office_bodies`, `instruments.yaml`, `goals.yaml`. **Called up by** a vacancy, a due unpaid, a petition, a refused writ. **Changes** who may act, where stores go, vassal loyalty.

**PROPOSED INFILL.** One head seat per ministry with `issue` and sworn clerks (Byzantine logothetes and roll, `15_INSTITUTIONS_BYZANTINE_A`, `_B`). A royal magistrate per duchy with `determine` and `convene` (justices in eyre, `research/fa_se_historical_precedent_research_v1.md`). Absence from court costs standing (written as ED-FA-0020 in `faction_politics_v30`; analogue Tokugawa alternate attendance).

---

## 3. Duchies, counties, lordships and places

**Written** [doc]. Dukes and Counts are vassals, taxed on titled land, each with a privy council; senior cognatic succession; Valorsmark 3 counties, Hafenmark 2, Varfell 3 (lore). Later 14 provinces and 35 settlements (PP-726), then a Territory tier with provinces as groupings (`scale_hierarchy_v1`, a direct ruling of 2026-07-13). Hafenmark: Inner Council, parliamentary habit, the "Sovereign Authority Doctrine". Varfell: the Duke "first among the Jarls"; Jarls raised on death or resignation or by agreement of senior landholders; the Assembly can find the Duke unfit (3 of 5); councils of March, Highlands, Skald, Warden, Voices with a readiness that decays unused. Settlement types say which body naturally manages a place (Cathedral the Church, market the Guilds), with disputes settled by social contest (`settlement_layer_v30`).

**Game.** Land: Almud T1,2,3,5,6,14; Baralta T7,8,10,17; Vaynard T4,11,12,13; Church T9; Altonia one [run]. A few council seats; no assembly votes [run, code]. **No seat for Count, Lord, Mayor, Community Leader or Family Head**, though `offices.yaml: titles.domains` names them; no county or province level; 38 settlements, 60 communities, 211 households with no head [run]. The dukes found seats (9 `establish` acts); the one I inspected was a "Lord" seat over T7, vacant; no `confer` ever fires [run]. A duchy head can be removed only by a superior holding the duchy, and nobody holds one [code].

**Missing.** Local heads and how they are chosen; whether counties exist; what is owed upward and down; assemblies that decide; ducal courts and law.

**Owner.** `offices.yaml` (by template per rung), `arrangements.yaml`, `instruments.yaml`. **Called up by** an empty seat, dearth, complaint, raid (ED-WR-0078, ruled: the place's leader answers once offices exist). **Changes** who can requisition, judge and raise men.

**PROPOSED INFILL** (no writing found on who fills a village or town seat beyond "Governor posted by the controlling faction", `settlement_layer §3.2`, which wins where it applies). A head per settlement with small `determine` and `requisition`; villages get a reeve chosen locally under a lord's steward: [reeve](https://en.wikipedia.org/wiki/Reeve_(England)), [manorial officials](https://www.hertsmemories.org.uk/content/herts-history/places/manors/the-manorial-officials). Varfell's assembly as an elected bench on the existing election path (Norse thing; `research/governance/political_hierarchy_standing.md`).

---

## 4. Courts and law (all jurisdictions)

**Written.** Royal law through the Ministry of Law and Rectorates; guild councils judge members; the Church as in §1; town and territory disputes by social contest; the social-contest subsystem owns all contests (ED-SC-0033, ruled) [doc].
**Game.** Fifteen proceeding forms and three constitutions [code]. Judges only at ducal level and above, plus Church and a few council seats [run]. **No list of offences, penalties or courts by subject** [code: `rosters.yaml`, `arrangements.yaml`, `verb_table.yaml`]. Seasons 0–1 nothing; 2–3: 30 petitions, 7 cases, 3 docketed, no date set, no verdict [run].
**Missing.** Offence, which court, proof, penalty, who carries it out, appeal, whether a lay court may try a cleric.
**Owner.** A law table beside `arrangements.yaml`. **Called up by** a witnessed act and a complaint. **Changes** custody, dues, seats, grievance.
**PROPOSED INFILL.** Land and violence lay; oaths, marriage and doctrine Church; craft and trade guild; a cleric is tried by the Church first, which gives Crown and Church a standing quarrel (Clarendon 1164, in the research file of §1.5).

---

## 5. Succession and removal

**Written.** Senior cognatic (lore); a 25 March design with male priority and Parliament exclusion was marked superseded (`96c64d14e:designs/ttrpg/succession_mechanic.md`). Parliament may depose the Monarch only if Holy See **and** Imperial Court find them unfit (lore). Heirs may inherit a title (ruled 24 December, as reported by the verb-design proposal on `claude/friendly-cannon-gku8qu`; I did not find the ledger row) [doc].
**Game.** `successions` lists who may claim the King's, Valorsmark's and Hafenmark's seats; Varfell's ducal seat is `elected` with no list [code]. Removal of the King needs the Holy See only [code]. Nothing fired; nobody dies of age [run; doc].
**Missing.** An order of heirs; regency; what "unfit" means; the Court's and Parliament's part.
**Owner.** `rosters.yaml: successions`, `offices.yaml`. **Called up by** death, removal, claim.
**PROPOSED INFILL.** Regency by the Inner Circle for a minor (English regencies of 1422 and 1483).

---

## 6. Money, land, dues, levies

**Written.** Vassal land taxed for central government; two thirds of ducal and church levies raisable by the Crown; Church taxed on land; tithe and charity as §1; guild taxes set by the Ministry of Guilds; entry tax into a guild (lore). The "levy system" was later cut as a board-game simplification (`worldbuilding_v30`). Stock above a seated place is the holder's to send down (ED-SE-0066, ruled) [doc].
**Game.** No coin; stores on places; `requisition` by a seat over its ground and `transfer`; instrument forms with dues (homage, land grant, farm, staple, tribute, wardship, commission, others) but **no tax, tithe, rent or toll** [code]. `requisition` and `transfer` never chosen [run].
**Missing.** Rates, dates, collectors, refusal, coin, debt. **Owner.** `instruments.yaml`, `rosters.yaml`. **Called up by** the season of harvest, a muster, a shortfall.
**PROPOSED INFILL.** A yearly land writ Crown to Duke to Lord so refusal shows at each step; service commutable to payment (scutage); state debt as in `15_INSTITUTIONS_VENICE_B`.

---

## 7. Guilds

**Written** [doc: lore]. Guild Masters, Free Masters, Journeymen (work for any registered guild, travel abroad), Apprentices. Each guild elects five masters who deal with government, set policy and judge members; a city Guild Forum; a Ministry of Guilds that defines guilds, keeps rolls, makes contracts, taxes and bars the unregistered; entry by birth or three vouchers, proof of skill and a fee; masters may vote and hold town office. Later: collective Guildmaster Council with no single head, guarantor entry or bought mastership (ED-FA-0022/0023); an eight-step ladder; guilds profit from Einhir suppression (`faction_politics_v30` §2.5).
**Game.** Comptroller and Guild Leader at Hafenmark (elected, 4-season term, leader may only `convene`), four people; the leader forges and builds, using no guild power [run]. No trades, ranks, rolls, monopoly or guild court [code, run].
**Missing from the writing.** Which trades exist and where. Everything else above needs building, not inventing.
**Owner.** `rosters.yaml` (trades), `offices.yaml`, `instruments.yaml` (`charter`, `staple` exist). **Called up by** a new shop, an outsider selling, a shortage.
**PROPOSED INFILL.** One guild per main trade of a city's sites and goods; its charter granted by the town's holder.

---

## 8. Restoration Movement

**Written** [doc]. A commoners' movement with no formal leader, no legal standing, money or army; pamphlets, protecting practitioners, recovering Einhir practice; grows latent → insurgency → faction, inside or outside Parliament (`factions_personal_v30` §8.8; `insurgency_pipeline_v30`, marked CANONICAL; canon GD-3).
**Game.** One `elected` Leader with no electors (contrary to "no formal leader"), one sworn, four committed; issues writs, later swears [run].
**Missing.** Cells and places, joining and exposure, demands, the stages, what success changes. Stages and triggers are written and unbuilt.
**Owner.** `rosters.yaml`, `goals.yaml`. **Called up by** a hanging, a tithe in dearth, a seized shrine.
**PROPOSED INFILL.** Lay preaching circles without offices (Waldensians, Lollards).

---

## 9. Niflhel, Wardens, town holders

- **Niflhel**: a decentralised four-arm covert network (25 March, "permanently decentralized"), smugglers of Church-condemned goods after "Thread Harvest" was struck, used by Olafsson to suppress texts; later "Niflhel Dissolution" appears in settlement black markets (ED-SE-0047, superseded). Not in the game [doc, run]. **Retired by ruling** (ED-775, 2026-04-30, completing earlier strikes); do not build it.
- **Wardens**: keepers of the Southernmost and of knowledge the Church suppresses; a ranked Varfell liaison. No body or seat in the game [doc, run].
- **Town holders** (Seggio, commune, chapter, guild managing a place by its type): written; the game has only the `commune` constitution (bans inquisitions) and I saw no town assigned it [doc, code].

---

## 10. Foreign powers

**Written.** Envoys and trade, no armies for now (ED-WR-0079, ruled). Altonia once ruled, set up the Diocese of Valoria and destroyed native records; three inner parties (military expansion, trade, Kyriakos) for players to discover (`valoria_editorial_authorship_register.md`, 03-27); Elske married into it. Schoenland: neutral offshore trading nation (ED-IN-0356, ruled) [doc].
**Game.** Altonia: Katepano and Kommerkiarios, one territory, three people. Schoenland: one person, no seat [run].
**Missing.** Envoy, treaty, alliance, marriage and trade forms (treaty types are written in G-038, `c5a1ffbc3`); goods; claims; Schoenland's government.
**Owner.** `instruments.yaml`, `offices.yaml`, `rosters.yaml`. **Called up by** harvest failure, succession, church seizure.
**PROPOSED INFILL.** Resident envoy and merchant quarter with its own judge (`15_INSTITUTIONS_COLONIAL_A`, `_BYZANTINE_D`).

---

## Questions no writing I found answers (the owner's to decide)

1. Is the **Holy See** the Confessor's own title, or a body above the Confessor that must agree?
2. Who elects the Confessor: the bishops (lore) or the College of Prelates (design)? Who are the other Prelates?
3. Which sees exist, and do bishops sit between parish and Cardinal?
4. Tithe share and date; what refusing it brings.
5. Who appoints a village or parish head.
6. Do counties exist in play, or only territories?
7. What makes a monarch "unfit", and who speaks for the Imperial Court?

## Contradictions

| Conflict | Which stands |
|---|---|
| Holy See = elected head (lore) vs outside "fictional Valorian Papacy" concurring (`faction_politics_v30` §1.4c) | lore is the owner's own; the game treats Holy See as the Confessor's body |
| Cardinals appointed by Holy See (lore) vs elected by Prelates 2/3 (`faction_politics_v30`) | lore; game agrees |
| "Confessor" vs "The Holy See" as title (open note ED-NEW-04) | game uses both: post Confessor, body Holy See |
| Cardinal of Justice: Haelgrund (older rosters) vs Olafsson | Olafsson (owner, 2026-05-08) |
| Cardinal challenge at low stability vs independence roll per act | unresolved; neither built |
| Church can try anyone realm-wide (game) vs barred in Hafenmark (ED-670) | ED-670 is recorded `resolved` but unbuilt |
| Parliament may stay a Church trial (ED-631) | struck |
| Restoration has no formal leader (design) vs elected Leader seat (game) | unruled |
| Church holds T9 and Stillhelm (`faction_canon_v30`) vs T9 only (game) | ED-IN-0342 says own territory; game gives Stillhelm to the Crown |
| Three "indigenous nations" conquered (lore) vs Altonian colonial overlays (2026-04-20) vs ED-IN-0342 wording | not settled by me; does not change any institution above |

## Not checked

- The owner's original lore documents are not in the repository; I read only their transcriptions. Anything they say that was not transcribed is unseen.
- Git history was searched by line, not read document by document. Narrative arc files (`arcs/`, `gm_ref/`), `.jsx`/`.docx` files and `npc_roster` entries were not read for institutional rules; other rite, monastery or parish detail may be there.
- The ledger status of ED-670, ED-625, ED-629, ED-319 reads `resolved`, which is not proof the owner ruled their contents.
- One seed, four seasons. Zero counts mean "not chosen in this run", not "impossible"; hand-built courts and appointments work by existing tests, which were not re-run.
- I did not read the proposal branches beyond the court and seats part of the verb design; the other two concern verb faults and time.
