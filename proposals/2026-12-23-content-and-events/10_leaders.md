# Leaders and named people

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

"Observed" or [run] means seen in the running game, mostly at one world seed; other marks mean read in code or in a document. Anything marked PROPOSED INFILL is neither canon nor Jordan's statement. The Valoria wiki, the root of the lore (ED-WR-0081), has not been read, so a difference from early writing is a lead to check against it.

**Labels.** [run] = the realm was built (`build_realm(0)`, `7640da972`) and read. [code] = read in a data
file the game opens. [doc] = read in a document (reference only, not a mechanism). Deleted files are
`commit:path`. The earliest lore carried into the repository
stands in for the wiki.

**Short source names used below.**
REG = `references/npc_registry.yaml` ·
ROS = `.designs/systems/npcs/reference/npc_roster_v30.md` (+ `_infill`) ·
BEH = `.designs/systems/npcs/reference/npc_behavior_v30.md` ·
ANA = `.designs/systems/npcs/reference/npc_character_analyses_v30_infill.md` ·
POL = `.designs/systems/factions/reference/faction_politics_v30.md` ·
CAN = `canon/03_canonical_timeline.md` ·
S13 = `092450efe:compilation/stage13_npcs.md` ·
ARC = `d7c5f200e:designs/arcs/arc_expansion_v30.md` ·
RUL = `092eb65fe:canon/editorial_ledger.yaml` (the owner's ballot rulings R-1..R-81, March 2026) ·
LORE = `49aeba760:designs/worldbuilding/worldbuilding_integration_v1.md` (lines marked "From lore").

## 0. The five things that matter most

1. **What a named person argues for is engineering text, not their aim.** [run] Every cast member is built
   with a personal proposition `prop_npc_NNN` that they are committed to. Its wording is a software test
   requirement about some other, unrelated person. Almud's reads "A single leader must be able to face several
   independent, ongoing pressure sources in one season and only be able to substantively address a subset of
   them…", with Torvi Heljason as subject. Carin Vedel's is about tracking a multi-week copying task, with
   Sæmund Haelgrund as subject. All 46 are like this: every one contains "must" and none is about its holder. [run] The cause is
   `engine/season/boot/realm.py:154` `wants_of`, which takes a person's want from the first `core` requirement
   of their test case (the `want` in `engine/season/npcs.yaml` carries the same text). [code] A social contest
   drawing on a person's propositions would be arguing these sentences; whether one does was not checked. In a
   two-season run at seed 0 the only events naming one of them were one person releasing that commitment.
2. **Arcs, beliefs, flaws, secrets and "what they would do" have no home in the data.** They are written for
   most leaders (ROS, BEH, ANA, ARC). The registry has no field for any of them; `goals` and `notes` are in
   `cast.UNREAD_KEYS`, read by no code. [code] Goals that do run come from `engine/season/goals.yaml`, mostly by
   organisation or office, so two officers of one body want the same thing. [run]
3. **Several owner rulings about people did not carry forward.** Three ruled Restoration figures (Maren
   Solberg, Dahl Erikssen, Katri Voss; R-75) are not in the registry or the game. So are the ruling that the
   first Almqvist's killer is rolled per campaign (R-69) and Elske's inner conflict (R-70). [doc]
4. **The game holds two values the canon table says are superseded, or that nothing supports.** Almud has
   Thread Sensitivity 28 in the registry and the running world; CAN's "Conflicts Resolved" table says
   "Earlier: Almud TS 28 → Almud TS 0" (2026-04-11). [run][doc] Riskbreakers are committed to and like the
   royal persons by name (that part is the owner's ruling of 2026-10-14, see (c)).
5. **Most offices below the top have no person.** 34 offices, 32 authored; no holder of any county, lordship,
   mayoralty, magistracy, rectorate, ministry (except one clerk), guild council, arm of the Löwenritter other
   than the Grandmaster and two Riskbreakers, or any church post below Senior Inquisitor. [run][code]

## Numbers [run]

100 persons: 46 named (ids `p_npc_*`) and 54 one-per-settlement crowds ("the people of Valorsplatz").
Every named person has: 15 pursuit weights, a religious-affiliation vector (where the registry gives one),
generated attributes, a residence, a birth date where set, and a ledger of claims (who exists, who holds
what). Goals census: 15 organisation goals, 24 orientations, 63 commitments, 48 stance rows.

## (a) Every named person

Status words: **ruled** = the owner's recorded ruling · **canon** = `canon/` · **designed** = design documents
or registry · **proposed** = registry status "proposed" or a document saying "propose" · **retired**.
"Game" lists office, ties and notable traits [run]; every one also has the common set above. "+fac goals" means
the person carries their faction's or body's goals.

### Crown and royal house

| Person (former names) | Role | Written, best source first | Status | Game holds | Written, not in game |
|---|---|---|---|---|---|
| **Almud Almqvist** ("The Golden Lion/King", S13) NPC-020 | King; Duke of Valorsmark | CAN; REG; BEH §2, §5.2; S13; ANA | canon | King + Duke, 6 territories, army; kin to wife and both children; likes Lenneth +4, hostile to Baralta −3; TS 28; northern Einhir; speaks (argue 3); +fac goal peninsular sovereignty | trade with Altonia; knows caste is wrong and will not act; wants Torben ratified; arcs A–F (reformer … eliminated, assassination fuse); parallel Manuel I; no personal goals in REG |
| **Lenneth Almqvist** NPC-032 | Queen; widow regent | REG; CAN; ANA; S13 | canon; TS path ruled R-20 | "Queen" seat with no powers; kin; likes Almud +4; capabilities inquiry/copying/law; +fac goal | wants Crown-led Einhir revival (REG goals, unread); funds Edith Varn's work through a retired magistrate; holds a pre-Altonian coastal survey; her archive awoke Torsvald; may gain TS; becomes regent and "avenger" if Almud dies |
| **Elske Almqvist** NPC-030 | Princess, married in Altonia (**was wed to Duke Hardar Veldensohn** in `e32f3e8ce:designs/valoria_boardgame_v04.md`, then Doux Laskaris) | RUL R-70, R-72; CAN; REG | ruled | "Princess" seat; kin to husband, parents, brother; TS 0; +fac goal | R-70: resents male-heir preference; ambition against guilt (her advance needs Torben's death); loves husband, anxious about his frontier posting; return arc; legal claim |
| **Torben Almqvist** (**"Prince Edvar"**, replaced, CAN) NPC-031 | Heir apparent, early teens | CAN; REG; BEH; POL §1.1d | canon | heir seat; kin; age 13; +fac goal | loyalty clock; beliefs form in seasons 1–8 (ED-618); tutored by Almstedt (POL); Altonia demands to tutor him; assassination fuse |
| **First Almqvist** (no first name) | Almud's father, founder, killed ~218 | CAN; RUL R-69 | canon; culprit ruled R-69 | nothing | R-69: killer random per campaign (Schoenland, Altonia, Church, Restoration, accident). CAN now says "TBD" |
| **Wilhelm Voss** NPC-036 | Royal Marshal | REG; BEH §2.15; POL §1.1d | designed | office; likes Almud +4; arms 3; +fac goal | distrusts Löwenritter (−1 to Grandmaster); conservative; −1 to southern Einhir |
| **Annalie Reichard** NPC-037 (the struck "Cardinal Reichard" was a confusion with her) | Lord Treasurer | REG; POL; BEH | designed | office; likes Almud +3; +fac goal | merchant family; distant cousin of Feldhaus; +1 toward Baralta |
| **Kolbrun Thale** NPC-033 | Spymaster | REG; POL; BEH | designed | office; **hostile** to Crown −1; +fac goal | rumoured southern Einhir; only Crown line to the underworld; wary of Haelgrund |
| **Gustav Linder** NPC-034 | Church's man in the Crown council | REG; POL | designed | office; church +4, hostile to Vossen −4; +church goals | reports weekly to Himlensendt; −2 toward practitioners (no reporting duty seen in the data; not searched thoroughly) |
| **Theodor Kreutz** NPC-035 | Captain of the Royal Guard | REG; POL | designed | office; likes Almud +4; arms 5; +fac goal | sworn to Almud personally over the Grandmaster; his removal drives Löwenritter split |
| **Gerik Strand** NPC-009 | Lord Steward | ROS; ANA | designed | office; likes Almud +2 | overperformer; weak to flattery; conditional appointment; from Feldmark |
| **Peder Almstedt** NPC-008 | Chief Parliamentary Clerk | ROS; ANA; POL §1.2c (Hafenmark reading, superseded); CAN ("two monarchs") | designed | office; likes Almud +4; law 5 | blocks by procedure; only one who remembers the founding terms |
| **Hedda Kronvald** NPC-083 | Governor of Ehrenfeld | REG | proposed | **no office** ; likes Almud +4; law 3 | governs a five-road chokepoint |

### Church

| Person | Role | Written | Status | Game holds | Missing |
|---|---|---|---|---|---|
| **Arne Himlensendt** NPC-021 (title "**The Holy See**" in LORE) | Confessor | CAN; REG; BEH; S13; ANA | canon | Confessor seat, holds Himmelenger; hostile to Vossen −4; +church goals | sincere and wrong; wants a complete mandate before an Altonian schism; handles the originary Locks secret; three Cardinals once resigned after handling relics; crisis if asked to consecrate Baralta; arcs zealot/crisis/confrontation; no goals in REG |
| **Arnlod Olafsson** NPC-038 | Cardinal of Justice | REG; S13; RUL R-74 | ruled (office "per Jordan 2026-05-08") | office; church +4; +find heresy, suppress Restoration | active collaborator with the underworld (R-74, a secret Baralta has partial proof of; witness Solvind Brak); heresy targeting falls on southern Einhir |
| **Magnus Klapp** NPC-039 (merged NPC-051) | Cardinal of Temperance ("candidate") | REG; LORE/S13; ARC | designed | office; church +5; TS **none** | TS 31, approaching Stirring, contact with originary locks; church archive exposure; drifts to private practice |
| **Osten Jarnstal** NPC-040 | Cardinal of Fortitude ("candidate") | REG; S13 | designed | office; church +4; **no capability at all** | wants Templars free of political authority; drifting to acting alone |
| **Aldric Tormann** NPC-013 (**unnamed "Prudence"** until ED-639) | Cardinal of Prudence | ROS; ANA; POL ED-639 | designed | office; church +2 | maximises tithes; parish revolt arc; funds charity while undermining standing; parallel Suger |
| **Sæmund Haelgrund** NPC-004 (listed as Cardinal of Justice in `faction_canon_v30`) | Senior Inquisitor / field inquisitor | REG; ROS | designed ("NOT a Cardinal") | Senior Inquisitor office; TS 15; +2 goals | does not know he is Thread-sensitive; proceduralist; a player can diagnose him |
| *Curate Wessel* | parish priest, Goldenfurt | `.designs/systems/settlements/goldenfurt_slice/reference/npc_cast.md` | designed | nothing | enmity with Greta Saatfeld; patron is the Inquisitor |
| *Sister Aldith* | lay almoner, Goldenfurt | same | designed | nothing | torn between parish and hungry |
| *Cardinals "Theodric Voss", "Gunnar Stark", "Elsa Vorn", "Sigrid Kald"* | alternative names for the four arms, with full profiles | ARC (marked "[Propose: …]") | proposed, superseded by the names above | nothing | their profiles were never moved onto the adopted names |
| *Cardinal "Renborg"*, *Confessor "Mads Brohl"* | schism remnant; a rural confessor | `3dc466cc1:references/simulation_workplan_v1.md`; `31656d05d:session_log_current.md` | test constructs | nothing | — |

### Löwenritter and Riskbreakers

| Person | Role | Written | Status | Game holds | Missing |
|---|---|---|---|---|---|
| **Lisbeth Ehrenwall** NPC-070 (**"Sigrid Ehrenwall"**: `a22edc5d7:lowenritter_faction_card.md`, S13 and still CAN) | Grandmaster | REG; BEH §2.5; the faction card; S13 | designed; canon carries the old name | Grandmaster seat (in "Lions' Table"); oath to the King; likes Almud +3; TS 0; arms 5 | loyal to the Crown as an institution, not the bloodline; keeps count of its failures and acts without warning (coup counter); cold contempt for the Church; would move loyalty to whoever the deed-logic names, maybe Baralta |
| **Sigrid Torsvald** NPC-005 (first name reused from the Grandmaster) | Riskbreaker, secretly sensitive | ROS; ANA; REG | designed | Riskbreaker seat; TS 35; +royal safety, threats, corruption | shrinks from Thread damage others cannot see; TS woke in Lenneth's archive; parallel Christine Granville |
| **Vidar Haldorsen** NPC-080 | Riskbreaker, her foil | REG | proposed | seat; TS 0; same goals | finishes what she aborts |
| **Halvar Brandt** NPC-006 | officer, Lions' Table | ROS; ANA | designed | **no office**; arms 5; +throne security | held Lowenskyst pass three days; judges all by the Altonian threat; succeeds Ehrenwall |

### Hafenmark

| Person (former) | Role | Written | Status | Game holds | Missing |
|---|---|---|---|---|---|
| **Inge Baralta** NPC-050 (**"Inga"** LORE; "The Hammer / The Black Ram" S13) | Duchess | CAN; RUL R-72; `ED-307`; REG; ANA; `.designs/…/npcs/reference/baralta_v30.md` | canon; theology extension by the owner | Duchess, 4 territories, army; oath to King; hostile to Almud, Himlensendt, Torben; law 5 | wants the Crown; believes anyone may commune with Solmund and her deeds show divine favour; unmarried, childless (CAN); holds proof against Olafsson; suppresses church influence; exile and restoration path. "Wants the Crown" is not among her registry goals |
| **Torvi Heljason** NPC-071 | legal adviser | REG; BEH §2.16; POL | designed | office; law 5 | only one who may contradict her in private |
| **Olaf Geirson** NPC-072 | military commander | REG; POL | designed | office; arms 5 | logistician more than general |
| **Uta Falkenrath** NPC-081 | commune representative | REG | proposed | elected seat; opposes their own faction's goals | — |
| *Unnamed successor* | Baralta's heir | `ED-610` (open content item); "Adelheid Feldhaus, Kammer-Speaker" offered in `b5db2c810:designs/audit/2026-07-08-open-items-jordan-decision-docket/README.md` | unnamed | a claim race among her council's titles [code] | name and profile |

### Varfell

| Person (former) | Role | Written | Status | Game holds | Missing |
|---|---|---|---|---|---|
| **Magnus Vaynard** NPC-052 (**"Dienton Vaynard"** LORE, superseded ED-775; "The White Wolf" kept in the document, absent from data) | Duke | CAN; REG; ANA; BEH §2.4; S13 | canon | Duke (elected), 4 territories; oath to King; hostile to Baralta −4; southern Einhir; TS **none** | wants Church and Altonian residue expelled and caste broken; TS from environment (S13: 14); Private Collection; approaching knowledge of the Calamity, would seek Edeyja |
| **Maret Uln** NPC-002 (S13 writes **"Scholar Maret Uln", "his"**) | intelligence operative, fallback successor | ROS; ANA; POL §1.3c (Huscarl Captain); REG | designed | **no office**; TS 50; inquiry 5 | southern Einhir sympathy against duty; wants to rebuild the Ceiral ritual (S13); takes over if Vaynard falls (PP-486) |
| **Björn Holdar** NPC-073 (**"Björn Torben"**, renamed to avoid the prince) | Senior Jarl, West | REG; POL | designed | elected seat | controls fjords; wants help developing |
| **Ingrid Stenskald** NPC-074 (**"Ingrid Ehrenwall"**, renamed) | Skald-Chief | REG; POL; `abd06500a` | designed | elected seat | must endorse any deed-claim; makes room for Uln against Hann |
| **Njal Torberg** NPC-082 | military Jarl | REG | proposed | elected seat | fights for the cause, not Vaynard |
| **Thorvald Hann** | Senior Jarl, Eastern March | POL §1.3c, §7.4; `abd06500a:tests/sim_npc_player_batch4_2026-04-17.md` | designed, **silently dropped** | nothing | leads the largest military bloc; bloodline succession; −1 to Uln |

### Guilds, trade, underworld

| Person | Role | Written | Status | Game holds | Missing |
|---|---|---|---|---|---|
| **Annika Feldhaus** NPC-007 | Guild Comptroller | ROS; ANA | designed | elected seat, a granary; argue 5; no stance at all | maximises profit over standing; Artisans' Compact; Thread-touched goods bought through Virke |
| **Frieda Kessler** NPC-084 | guild leader | REG | proposed | "Guild Leader" seat | opposes Feldhaus from inside |
| **Nessa Grindvold** NPC-085 | guild advocate | REG | proposed | no office | defends guild autonomy at court |
| **Joren Bergvall** NPC-086 | guild surveyor | REG | proposed | no office | has proof the southern sea route is physically blocked |
| *Guildmaster Orsk / Orsk Tallow* | grain factor | Goldenfurt cast; `517c1d2f6:designs/territory/governance_play_redesign_v1.md` | designed | nothing | cornering the granary; pays the bailiff |
| **Dalla Virke** NPC-010 | syndicate broker | ROS; ANA; REG | designed; Niflhel dissolved | no office, **no faction** | network first; family recall; third conflict with family brings enforcement |
| *Tomas Vorn* | smuggler | Goldenfurt cast | designed | nothing | Hedda Vorn's brother |
| *Rolf Dunmark, Solvind Brak* | Niflhel figures "referenced in source" | `c570abdef:session_log_current.md`; S13 | never compiled; Niflhel retired | nothing | Brak's testimony is the proof against Olafsson, so that plot has lost its witness |
| *Niflhel's four arm heads* | — | RUL R-78: **no heads, on purpose** | ruled, then faction dissolved | nothing | — |

### Restoration Movement

| Person (former) | Role | Written | Status | Game holds | Missing |
|---|---|---|---|---|---|
| **Yrsa Vossen** NPC-003 (**"Maret Vossen"**, PP-665) | leader | ROS; BEH; ANA | designed | leader seat; TS 25; hostile to both heresy officers; +evade capture | her visibility is her weakness; parallel Rosa Luxemburg |
| **Aldric Hann** NPC-041 | visible co-leader | REG; BEH | designed | bound to the leader seat; argue 5 | logistics; "infrastructure, not speeches" |
| **Uwe Askeland** NPC-087 | hedge-school teacher | REG | proposed | no office | illegal Einhir schooling; discoverable |
| **Carin Vedel** NPC-088 | pamphleteer | REG | proposed | copying 5 | pamphlets raise Church attention |
| **Maren Solberg** | orator | RUL R-75 | **ruled, dropped** | nothing | whole person |
| **Dahl Erikssen** | organiser, TS 18 | RUL R-75; `.designs/…/edeyja_npc.md` | **ruled, dropped** | nothing | whole person |
| **Katri Voss** | theorist, TS 12 | RUL R-75 | **ruled, dropped** | nothing | whole person |
| *Elder Solvei Kaldring* | southern elder, TS 22 | LORE §9 (the lore "doesn't name one") | proposed, never adopted | nothing | full profile |
| *Edith Varn* | scholar Lenneth funds | S13 | referenced "in source", never compiled | nothing | Lenneth's secret network has no far end |
| *Greta Saatfeld* | cell elder posing as a farm widow | Goldenfurt cast | designed | nothing | full collision profile |

### Wardens, Ministry, settlements

| Person | Role | Written | Status | Game holds | Missing |
|---|---|---|---|---|---|
| **Edeyja** NPC-001 | Warden-Chief | `.designs/…/edeyja_npc.md`; REG; BEH | canon name (2026-05-08) | TS 75; **no office, no faction tie**, only her own proposition | the Wardens' purpose; injury; who she will admit and when (Sensitivity gates); would speak with Vaynard at TK 5; no body, no seat for the Wardens at all |
| **Orm** NPC-075 | second Warden | REG; BEH | designed | TS 60; no office or faction | 31 years there; death-mending seals a Gap |
| **Lennart Haelgrund** | Registrar, Ministry | BEH §2.14; `06d089a5c:designs/audit/throughline_specifications_2026-04-17.md`; in the deleted SQL registry `f8efbce13:references/npc_registry.sql` (NPC-060) | designed, **dropped** between SQL v3 and v3.1 | nothing | keeps census anomaly reports; neutral / whistleblower / archivist arcs |
| *Henrik Solvang* | NPC-076 in SQL v3 only | `92967accf:references/npc_registry.sql` | dropped in v3.1 | nothing | not read |
| *Magistrate Hedda Vorn; Bailiff Konrad Ems; Mertha; Old Brun* | Goldenfurt | Goldenfurt cast | designed | nothing | wants, fears, secrets, ties and trajectories for each |

### Foreign powers

| Person | Role | Written | Status | Game holds | Missing |
|---|---|---|---|---|---|
| **Alexios Laskaris** NPC-011 ("Altonian prince" → Doux) | Doux | CAN; ROS; ANA | canon | kin to Elske; +conquer Valoria; no office | protects Elske above all; has twice leaked imperial intentions to her; sandbags orders. The game commits him to conquest, against that |
| **Zoe Palaiologina** NPC-089 | Katepano | REG | proposed | seat, holds "ALT" | sincere imperialist |
| **Stephanos Doukas** NPC-090 | Kommerkiarios | REG | proposed | seat | treaty trade officer |
| **Rikard Solberg** NPC-012 | Schoenland factor | ROS; ANA | designed | no office; argue 3 | seven years homesick, has children; wants stability |

Not named anywhere searched: the Altonian emperor, any leader of the Almaic Kyriakos in owner writing
(a "Metropolitan Anthimos Skleros" is an assistant-written proposal), and any ruler of Schoenland (the
relational graph mentions a "Schoenland Governor" with no name).

Also met and left out: names that are only test or player-character constructs (for example Marshal Edren,
Commander Rell, Elder Siv, Inquisitor Vald, Sister Dagmara Kuhl, Captains Vossler and Reinholt, "Cesare" and
"Lorenzo" as Crown succession alternates in `conviction_migration_roster_v30.md`), and assistant-written
proposed characters in `proposals/` and analysis files. Cesare and Lorenzo have relationship edges with Almud
in `npc_relational_graph_v30.md`, so someone should say whether they are people or sample data.

## (b) Offices and factions with no leader found, or none in the game

**No person written anywhere searched** (title or body exists):
- Counts and Countesses (the owner ruled the rank on 2026-09-02; LORE says Valorsmark has 3 counties,
  Hafenmark 2, Varfell 3); Lords; Mayors (except Goldenfurt's cast).
- Ministers of Law, Taxation, Water, Granaries, Logothetes, Guilds; the proposed Hochschule minister
  ("TBD", POL §7.1); heads of the Rectorates and Praefectures.
- Commanders of the Lions' Helm (naval), Knights of the Peace, Royal Investigators; the Riskbreaker
  Commander; the Templar commander; the Inquisitor-General and Grand Inquisitor.
- Bishops, prelates, abbots, parish priests (except Curate Wessel).
- The five-master Council of any guild, and any Guild Forum chair.
- Chairs of the Hafenmark committees (except Almstedt); Hafenmark's Chancellor and Speaker.
- Niflhel arm heads (none on purpose, R-78).

**Written but the game seats nobody:** Wardens (no body or office; Edeyja and Orm belong to no
organisation) [run]; Lions' Helm, Knights of the Peace, Royal Investigators, Rectorates, Praefectures,
Court Parliament, Imperial Court, Grand Adjudication exist as named bodies or function strings in
`rosters.yaml: office_bodies` with no holder [code]; Brandt, Uln, Kronvald, Virke, Grindvold, Bergvall,
Askeland, Vedel hold no office [run].

## Departures from the earliest carried lore (to check against the wiki)

"Deliberate" means a ruling or recorded decision was found. "Drift or silent loss" means none was found; that
is not proof there is none. Scope: people and the institutions they lead.

| # | Earliest lore says | Later | Verdict |
|---|---|---|---|
| 1 | Duke is **Dienton** Vaynard, "The White Wolf" | Magnus | Deliberate (ED-775 / PP-699; timeline is authority). The epithet was kept on paper and is in no data: silent loss |
| 2 | **Inga** Baralta | Inge | Recorded as a recommendation in `worldbuilding_canon_audit_v30.md`; `worldbuilding_v30.md:34` still asks to confirm. No ruling found: check |
| 3 | Church head is **The Holy See** | "Confessor" as person, "Holy See" as office | Recorded recommendation ("both canonical"); the game has both. No owner ruling found: check |
| 4 | Four Cardinals **appointed by the Holy See**; Prudence unnamed | same; Tormann named | Kept; naming recorded (ED-639) |
| 5 | Lions' **Council** over five arms, chaired by the Grandmaster | game seats the Grandmaster **in the Lions' Table**; no Council body | Drift |
| 6 | Lions' Table **appoints the Royal Guard** | Guard captain is a Crown office, appointed by the Crown side | Drift (the captain is still written as a Löwenritter knight on loan) |
| 7 | Riskbreakers are under the Löwenritter but **loyal to Valoria the concept, not the institutions or the Crown** | game goal: keep the royal family and monarch safe; members like the King, Queen, heir, princess | **Deliberate**: owner, 2026-10-14 (ED-IN-0293 row 3 (8)). The old sentence still sits in the body's function text, so the data contradicts itself: check which the wiki means |
| 8 | (same) | the Riskbreaker career ladder is filed under the Crown (Valorsmark), its seats under the Löwenritter body | An assumption flagged in `offices.yaml`, not ruled |
| 9 | Löwenritter **serves King and Queen** | became an independent faction, then re-made a subfaction of the Crown by oath | Deliberate both ways (ED-IN-0293 (7)). The oath names the King only; the Queen is not in it: drift |
| 10 | Early card: Löwenritter **predate the Church** in Valoria | CAN: the post-war settlement creates the Löwenritter | No ruling found: check |
| 11 | Court Parliament: national, of titled aristocrats; recommends; monarch may veto; may depose a monarch with **Holy See and Imperial Court** both finding him unfit | parliament became largely Hafenmark's identity; deposal is "Holy See concurs with a carried motion" | Deposal mechanism deliberate (CR-37, an assumption pending the owner); the Imperial Court's finding has dropped out. National parliament vs Hafenmark: check |
| 12 | Ministries headed by **Ministers** nominated by Parliament | one "Ministries" body, one clerk, no minister | Deliberate simplification, recorded in `rosters.yaml` (one row until a seat needs more). A second list of six ministries in POL is superseded there |
| 13 | Each guild has a **Council of five** Guild Masters; city Guild Forum | a collective "Guildmaster Council", then single seats "Guild Comptroller" and "Guild Leader" | Drift |
| 14 | All three duchies pass by **cognatic senior succession** | Varfell's Duke is **elected** by a Jarl confederacy | No ruling found that withdraws the lore rule for Varfell (CAN says Varfell "retains territorial independence", and still calls cognatic succession native): check |
| 15 | Dukes **and Counts**, each with a **privy council** | counties have a title and nobody; councils exist for Crown, Hafenmark, Varfell dukes only | Silent loss for Counts' people |
| 16 | Revolution needs a contact; lore names none | owner ruled three (R-75) | The three were then lost (not lore, but the owner's) |

## (c) Contradictions, and which wins

1. **Ehrenwall's first name.** CAN says Sigrid; registry and game say Lisbeth (and Sigrid is now Torsvald).
   The registry is later; CAN was not updated. Owner to confirm.
2. **Almud's sensitivity.** 28 (registry, game) against 0 (CAN conflict table, 2026-04-11). CAN's recorded
   decision should win; the game is wrong unless the owner says otherwise.
3. **Baralta's children and blood.** R-72 (2026-03-30): succession "Torben → Elske → Baralta (two sons) →
   Vaynard". ED-307 (2026-04-06): cadet branch of the royal house. CAN (2026-04-11, ED-393..407):
   "unmarried, childless, heirless" and a deed-family, "not genealogical relationship". CAN is later and
   recorded, so it wins; ask the owner, because two earlier rulings say otherwise.
4. **Who is Cardinal of Justice.** `faction_canon_v30` says Haelgrund; registry says Olafsson, "per Jordan
   2026-05-08". Olafsson wins.
5. **First Almqvist's killer.** R-69 rules a per-campaign roll; CAN says "TBD". R-69 is the only ruling.
6. **Laskaris.** Written to shield Elske and sabotage invasion; the game commits him to "conquer Valoria"
   because every Altonian member gets the faction goal. [run] The writing should win (no ruling either way).
7. **Vaynard's convictions and aims.** Registry goals still list "intelligence-first approach"; CAN records
   that he is not intelligence-themed (ED-787, 2026-05-03). CAN wins.
8. **Maret Uln.** S13: male scholar; later: woman, operative. Later wins.
9. **Baralta's creed.** "Does not question the Church's theology" (ANA) against the owner's direct-communion
   extension (`baralta_v30.md`, marked pending review). Owner's extension is later.
10. **Elske's husband.** Duke Hardar Veldensohn (April board game) → Doux Alexios Laskaris (CAN). CAN wins.
11. **Thale.** Sworn Crown spymaster, yet built hostile to their own faction (−1) from the registry's low
    certainty. [run] Possibly derived from the low certainty the registry note records (not checked); no writing seen says Thale
    opposes the Crown.
12. **Falkenrath** is built opposing their own faction's goals. [run] No writing seen says it is intended.
13. **Restoration leadership.** BEH, registry: Vossen and Hann. R-75 names three others. Both can stand;
    nobody has said the three were replaced.

## (d) Which file should own each missing kind of content

| Content | Recommended owner | Note |
|---|---|---|
| A person's beliefs (what they will argue) | `references/npc_registry.yaml`, a `beliefs:` list (claim, subject, ought/is) | replaces the test-requirement `prop_npc_*` text; the engine already has `Proposition` to receive it |
| Personal goals | registry `goals:`, taken off `UNREAD_KEYS` and loaded as `engine/season/goals.yaml` loads organisation goals | so a person can want something against their faction (Laskaris, Uln) |
| Flaws and temperament | registry `manner:` / `traits:` (both already read) | fill them; no new field |
| Secrets and who knows them | registry `secrets:` seeding ledger claims with visibility; `unaware` already exists | Olafsson, Haelgrund, Lenneth, Virke, Thale |
| Relations and kin | registry `relations:` / `kin:` (read today) | only five people have any |
| Succession claims and order | `engine/season/rosters.yaml: successions` | R-72 or CAN, once chosen |
| "What they would do when X happens" | a rows file beside `engine/season/goals.yaml` (when condition → goal or verb weight), not prose | arcs A–F and the like; ask the owner before building it |
| Offices for Wardens, Guild councils, ministers, counts | `engine/season/offices.yaml` and `rosters.yaml: office_bodies` | people for them belong in the registry |
| Former names and epithets | `references/names_index.yaml` `aliases`/`legacy` | only Vossen has an npc row |
| Settlement-level people (Goldenfurt and like) | the registry, with a `seat` or `residence` key | today they exist only in quarantined prose |
| Source and standing of each fact | registry `source:` (exists) plus the status word (ruled/canon/designed/proposed) | stops a later pass dropping a ruled person |

## (e) Not checked

- The wiki and Jordan's Google Drive.
- History of every individual name. The all-history scan covered about 40 names; a title-plus-name scan
  (`Cardinal X`, `Jarl X`…) covered every text blob but misses people written without a title.
- Read only in part or not at all: `npc_foils_v30`, `companion_specification_v30`, `factions_personal_v30`,
  `faction_succession_split_v30`, `baralta_crown_claim_v30`, `varfell_path_b_v30`, `npc_behavior_system_v1`,
  most of `npc_relational_graph_v30`, `solmund_master_document.md`, `generation_sourcebook_v1.md`, arc files
  other than the cardinal section of ARC, `engine/season/cases/NPC*.yaml` bodies, `proposals/` cast files and
  the 2026-11-04 content docket, `research/by_lane/NPC_npc_cast.md` beyond its headings.
- Rulings after March 2026 about people, except where cited: the lane ledgers were searched by keyword only.
- Parliament as an institution beyond its offices; historical research files for infill.
- Seeds other than 0; no seasons were run, so nothing here says how anyone behaves over time. The social-contest code was not
  opened to confirm which propositions a contest actually draws.
- Non-people lore departures (geography, economy, levies) were left to other reports.
