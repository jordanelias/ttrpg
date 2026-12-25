# Löwenritter, Risk Breakers and Parliament

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

"Observed" or [run] means seen in the running game, mostly at one world seed; other marks mean read in code or in a document. Anything marked PROPOSED INFILL is neither canon nor Jordan's statement. The Valoria wiki, the root of the lore (ED-WR-0081), has not been read, so a difference from early writing is a lead to check against it.

Branch `claude/hopeful-heisenberg-8v2k8d` at `cc2f75c8e` (2026-12-24). Read-only; nothing in the repo changed. 5,712 commits reachable from this HEAD.
Marks: **[RUN]** observed by building the world, **[CODE]** read in code or data, **[DOC]** read in a document, **[HIST]** historical source, **PROPOSED INFILL** = my proposal, not fact.
Summary first; departures from the early lore are in section 10.

## 0. Findings in short

1. **[RUN] Parliament never meets, and consent therefore acts as a ban.** Seed 0, two seasons: no convening, no petition, no determination; 27 of 28 requisitions refused for want of a council's licence, none succeeded.
2. **[CODE] Parliament has no members or seat**, though the owner ruled one parliament and who sits in it (ED-IN-0353).
3. **[RUN] The Löwenritter are four people, the Risk Breakers two.** Ranks and arms are names; no pay, no men, no law work, nothing covert.
4. **[RUN] The Grand Master's oath to the throne is wired**, and releasing it is named as the Split; I found nothing that follows from it in code.
5. **[DOC] Several points of the earliest lore were lost with no recorded change** (section 10): the Risk Breakers' purpose against cults and criminal organisations; the Lions' Council; the Imperial Court's say in deposing the monarch; the Knights of the Peace settling disputes.
6. **[DOC] The consent rule limits the monarch where the lore says Parliament only recommends**; the data row records it as an assumption for the owner to correct.
7. **One question only the owner can answer:** how much Parliament binds the sovereign (contradiction 7 in section 7).

---

## 1. Löwenritter

### 1a. History, oldest first  [DOC unless marked]

| when | commit / path | what changed |
|---|---|---|
| 03-25 | `e2ab15477` `valoria_session_log.md` | only a pre-repo checkpoint line naming "Inquisitor/Riskbreaker mechanics" |
| 03-25 | `92c14078e` `designs/batch_d_designs.md` | seven faction packages; **no Löwenritter** |
| 03-25 | `a22edc5d7` `lowenritter_faction_card.md` (later `designs/`, `designs/ttrpg/` `4c129a8fd`, deprecated `b6be5d9f2`, removed `497f91892` 05-29) | the eighth faction: oath to the office, not the person; no Mandate (from Crown) and no Wealth (Crown treasury); coup triggers; Martial Law; Grandmaster Sigrid Ehrenwall |
| 03-26 | `b68e58523` `compilation/stage6_factions.md` §8.9 | Military 5, Intel 3, Influence 3, Stability 5; "institutional instrument of the Crown"; northern-border fortress; private coup counter; Riskbreakers its covert arm |
| 04-02 | `31d6a80ee` PP-194 `references/params_board_game.md` | structure restated (Table, Helm, Riskbreakers, "Civic arm"); Riskbreakers corrected to a sub-unit; Royal Deposition mechanic |
| 04-02 | `49aeba760` `designs/worldbuilding/worldbuilding_integration_v1.md` | **the owner's pre-project lore arrives**: Lions' Council chaired by the Grandmaster; five arms; levy rule; Court Parliament; Ministries (quoted in 1b) |
| 04-03 | `5f9bc91ae` (v2), `d94f285eb` (v3) | **cut, with stated reasons**: Ministry and parliamentary-action mechanics, Lions' Helm naval rules, the Knights' territory modifier (v2), levies (v3); some points also vanished without being listed (section 10) |
| 04-17 | PP-660/PP-701 `faction_politics_v30`, `faction_canon_v30` (now `.designs/systems/factions/reference/`) | eight-rank knight ladder; "the Crown's standing army IS the Löwenritter before a coup" (ED-775) |
| 05-11 | ED-809, ED-810 (ruled by the owner) | **not a separate faction at start**, only the Crown's military arm; own stats only on a Split (Crown Military 5→2) |
| 08-04 | `cadf9c756` deletes `engine/params/bg/*` | graduated autonomy track, Parliament Integrity, Reconstitution, Löwenritter victory path leave the tree (victory paths struck by the sole-victory ruling) |
| 09-01/02 | H-90 (`engine/season/hole_register.yaml`) | owner: there is a Parliament, so no ruler has a monopoly of power |
| 10-14 | ED-IN-0293 | owner's goals: "military security and stability"; Löwenritter is a sub-faction of the Crown |
| 11-28 | `441d779c8` (#653) | nominate-confirm, joint concurrence, election built |
| 12-24 | head `cc2f75c8e` | state in 1c |

### 1b. How it is written to work  [DOC]

- **Identity.** A royal military order. (The first card says it predates the Church in Valoria; `canon/03_canonical_timeline.md` lists it among things the post-war settlement establishes.) The oath is to the office of the sovereign, not the person (card `a22edc5d7`). Honour code: defending sovereignty −1 Ob; serving a foreign power +2 Ob.
- **Leadership.** Lions' Council chaired by the Grandmaster (lore). The Lions' Table can vote to remove the Grand Master (`faction_politics_v30` §2.1). Grand Master answers to the Crown at faction level and to nobody inside the Order; the Crown directs through a Royal Marshal (Voss).
- **Five arms** (lore `49aeba760`; repeated in `worldbuilding_v30` §4.1): Lions' Table (military levies; appoints the Royal Guard, +2 Ob against assassination); Lions' Helm (navy: sea routes, blockade, coast defence against Schoenland and Altonia; **marked "NO MECHANICS"**); Knights of the Peace (patrol, aid civilians, settle disputes, protect roads and borders, enforce law); Royal Investigators (investigate, counter-espionage, bring cases to court; public evidentiary records, `stage13_npcs` `092450efe`); Riskbreakers (section 2).
- **Ranks** (`faction_politics_v30` §2.1, 0–7): Squire (Knappe), Knight (Ritter), Knight-Sergeant, Knight-Commander, Preceptor, Marshal of the Order (three: Western, Eastern, Naval), Grand Master-Designate, Grand Master. Gates are service (escort or combat mission, duties, mass battles). Livery: white tabard with a lion.
- **Recruitment.** Squire training is a named character education (`character_histories_v30` §2E). Vocations: Knight, Border Ranger, Riskbreaker, Patrol Officer who has met a Thread-cut being and was ordered to file a false "anomalous wildlife" report (3-LO4). Who may apply is **not stated**.
- **Place.** Citadel at Ehrenfeld (T14; settlements S-012, S-014), northern border and passes to Altonia.
- **Money.** No treasury of its own; Crown pays. Two thirds of ducal levies may be raised by the Monarch (lore). Nothing states what a knight is paid, holds or retires on. **Gap.**
- **Rites.** White tabard and lion, halls, an oath to the office. The oath's words, the investiture, burial and degradation rites are **not written anywhere I found**.
- **Relations.** Crown (parent); Church ("cold contempt" for it from the Grandmaster; Templars deploying into Löwenritter land raises tension); Parliament (Royal Investigators' findings go before courts; Parliament Integrity fell by 3 on a coup); Altonia (the enemy the Order is built against).
- **In play (design only).** Autonomy track Loyal → Restless (Crown Stability ≤3, no military action 4+ seasons, or a lost province) → Autonomous (Stability ≤2, Ehrenwall hostile, or 4 seasons Restless) → Split (attacked, Crown eliminated, or 4 seasons), reversible until Split; a coup installs an heir (Torben, Elske, Lenneth) or a Duke who absorbs the Crown (ED-810). Martial Law: Military against Ob 3, others +1 Ob, blocked where Church Mandate exceeds Crown's. On the battlefield: immune to rout once; winning brings Martial Law next season (`mass_battle_v30` :849).
- **People.** Lisbeth Ehrenwall (late 50s, Grand Master, Order then Autonomy, "keeping count"); Halvar Brandt (border-war officer, sees only Altonia; would turn the Order into a frontier army); Theodor Kreutz (Royal Guard captain, pre-pledged to the king; removing him pushes toward Split, ED-775).

### 1c. The running game today

- [CODE] `engine/season/rosters.yaml` `office_bodies`: five arms listed with their quoted functions, mapped to "Löwenritter". `offices.yaml`: `off_grand_master` (NPC-070; acts allowed: convene, dispatch), two Riskbreaker seats, `off_guard_captain`; an eight-step ladder of rank **names and order only** (CR-32). `venues.yaml`: barracks, muster yard, armoury serve them; Ehrenfeld S-014 is their seat. `goals.yaml`: military security, throne security, Lions' Table coordination, Knights of the Peace patrol; **Lions' Helm has no goal row**; the three coup conditions cannot be expressed as questions and are collapsed to "a docketed matter naming the king".
- [RUN] seed 0 `build_realm`: **4 persons** commit to the Löwenritter (Ehrenwall, Torsvald, Haldorsen, Brandt), against 11 for the Crown. No seat for Lions' Helm, Knights of the Peace or Royal Investigators. No squire, no knight below the named four, no autonomy state, no martial law.
- [CODE] No coup, split, levy or pay rule in `engine/season/` or `modules/` that I found by term search.

**In one sentence:** the game has the Order's names and its head, and none of its body, its money, its law-enforcement work or its break with the Crown.

---

## 2. Risk Breakers

### 2a. History  [DOC]

| when | commit / path | what changed |
|---|---|---|
| before 03-25 | `e2ab15477` session log | "Inquisitor/Riskbreaker mechanics" already named |
| 03-26 | `b68e58523`, `092450efe` | the Crown's deniable covert arm; operations absent from Ministry of Law documents; Deniability Debt 0–5 (3: Parliament's trust erodes; 5: inquiry, a five-exchange debate); per-operative Cumulative Exposure (+1 residue, +2 witnessed thread operation, +2 monstrous, +1 practitioner extraction; 3+ forces a sensitivity check) |
| 04-02 | `31d6a80ee` PP-194 | corrected from independent body to Löwenritter sub-unit |
| 04-02 | `49aeba760` lore | "technically under Löwenritter, but they are loyal to Valoria the concept, not the institutions or the crown itself"; operate outside the law against cults and criminal organisations. The same document adds a broad recruit pool (former criminals, guild dropouts, southern Einhir, disgraced nobles), but **not** marked "From lore" |
| 04-06 to 04-19 | PP-287 `params/factions/riskbreakers_identity.md` (deleted `cadf9c756`) | "small-cadre elite consequentialists"; **full operational profile deferred, and it never was written** |
| 04-19 | ED-632/633 (owner-approved), `faction_politics_v30` §2.2 | seven-rank covert ladder, Shadow Renown 0–10, Deniability Debt 0–**7** |
| 04 | `npc_roster_v30` §5; ED-596 | Sigrid Torsvald, sensitive operative; her arc "requires approval" and was never approved, only reclassified as content backlog |
| 10-14 | ED-IN-0293 (ruled) | goal: safety of the royal family and monarch; prevent corruption and threats |
| now | `goals.yaml`, `offices.yaml` | three goal rows, two seats, a ladder of names |

### 2b. How they are written to work  [DOC]

- **Status.** Officially do not exist; ranks kept off paper. A member keeps a public knightly rank.
- **Recruitment.** Two incompatible accounts: (i) `49aeba760` (not marked as lore): from criminals, dropouts, Einhir, disgraced nobles; (ii) `faction_politics` §2.2: only a Löwenritter Knight-Commander with a matching hidden conviction, offered by a serving Riskbreaker (Intel Ob 2, Overwhelming).
- **Ranks.** Candidate, Operative (Geheimagent), Senior Operative, Squad-Leader (leads 3; may authorise assassination within a mission), Field-Commander, Deputy, Commander (answers only to the Grand Master; may secretly sabotage Löwenritter operations).
- **Powers.** Infiltration and deniable operations; stash points and safe houses in garrisoned cities; a concealed token. May not refuse a mission (refusal raises Debt).
- **Cost.** Deniability Debt: partial +1, failure +2, evidence or witness +1, traced use of Order assets +2; sinks by a quiet season, counter-intelligence, or the Commander burning records. 2: harder work. 3: Exposure (hurts the **Crown's** actions). 5: parliamentary inquiry. 7: Commander removed, every rank drops one.
- **Conscience.** Hidden conviction "Valoria (the nation as an idea)": ordered against it, comply on Intel Ob 2 or refuse or sabotage (`worldbuilding_v30` §4.2, resolving ED-006).
- **Base.** Ehrenfeld, "subbasement, unofficially".
- **In play.** The character vocation 3-LO3 (a handler who is the only person alive who knows what you did). The Crown's answer when its Mandate or Torben's loyalty drops below 3. One per campaign tactic "deploy an assassin equivalent". Torsvald aborts about 30% of operations in Thread-active land, leaving evidence.
- **Contacts.** Kolbrun (another faction) keeps an informal deniable link to them; Olafsson is described using them as an intelligence pipeline (a shape-tracer workings file, not canon).
- **Vanished name.** "Schattendienst" (shadow service) was one of six Crown ministries; I did not trace whether it was ever the same body.

### 2c. The running game today

- [CODE] `offices.yaml`: `off_riskbreaker_covert` (Torsvald) and `off_riskbreaker_doctrine` (Haldorsen), acts allowed: `dispatch` only; the riskbreaker ladder is filed under faction **Valorsmark** while the body map says Löwenritter. No Commander seat. `goals.yaml`: royal safety, prevent threats, prevent corruption (measured by `terms.distorted`, `record.destroyed`).
- [RUN] both seats are held; there are no other operatives, no stash point, no debt, no inquiry. Acts of the two holders over two seasons: see 4.
- [CODE] Nothing in the running code makes an act covert or deniable for this body. The engine does have witnessing and records, which is the substrate a debt would be counted from.

**In one sentence:** two people with a secret-service goal list and one verb, with nothing that makes their work secret, costly or dangerous.

---

## 3. Parliament

### 3a. History  [DOC unless marked]

| when | commit / path | what changed |
|---|---|---|
| 03-25 | `92c14078e` batch D designs | Parliament is a limit on the Crown; Hafenmark's method is "parliamentary maneuvers" |
| 03-26 | `b68e58523` stage 6 §8.11 | **Parliamentary Vote**: faction pools, obstacle = opponent's stat ÷2, best of three; a draw fails the motion (clocks +1) |
| 03-29 | `364c4e7f3`… debate redesign | Grand Debate before Parliament |
| 04-02 | `49aeba760` lore | **Court Parliament** and **Imperial Court**: landed and service aristocrats; votes to recommend policy and nominate Ministers, Rectorates and Magistrates; "Parliament recommends. The Monarch decides… The Monarch can veto"; may depose a monarch found unfit by **both** the Holy See and the Imperial Court; dukes and counts spend half their time at court, and absence halves their weight |
| 04-02 | `31d6a80ee` PP-194 | deposition as a mechanic (conditions on clocks) |
| 04-03 | `5f9bc91ae`, `d94f285eb` | ministry mechanics and parliamentary action list cut, reasons stated in the documents |
| 04 | PP-180/553/560 `params/bg/parliament.md` | **Parliament Integrity** track (0–20, start 7): full, standard, degraded, non-functional (Crown rules by decree); Crown Policy once a season |
| 04-17 | ED-625, ED-631; `faction_politics_v30` §1.2, §7.2 | Parliamentary Stay of a Church tribunal; Hafenmark's own parliament at Gransol with a Roll of Burghers, an entry examination, six committees |
| 05-04 | `franchise_v30` (**DRAFT, never ratified**) | each territory 0–5 seats' weight, total 47 |
| 05-17 | `parliamentary_transfer_v30` (CANONICAL then) | a motion can transfer a territory between factions |
| 08-04, 09-16, 10-01 | `cadf9c756`, `ef56acb3f`, `71ab17ba2` | the track, the bridge and the vote/transfer/stay/censure sim code all deleted |
| 09-02 | H-90 (owner) | "Sovereign power is uncontested and absolute … there is a Parliament, so there is no monopoly of power in the ruler." **Ruled, not built** |
| 10-29 | `proposals/2026-10-29-parliament-and-debate/` (PROPOSED) | a council per rung; motion = a proposition about a person; 13 blockers |
| 11-05 | ED-IN-0339 | owner: stakes rise until Parliament and diplomacy stop working, then civil war, with royal factions still meeting in parliament |
| 11-08 | ED-IN-0353 | owner: **one** parliament; seated at Valorsplatz [assumption]; members = holders at territory rank and above plus those with a recorded service |
| 11-28 | `441d779c8` | nomination by a body with confirmation, joint concurrence for deposition, election |
| 12-17 | `14655bcad`, `39e0488fb` | **consent**: ceding or requisitioning a settlement or larger needs a council's recorded resolution |

### 3b. How it is written to work  [DOC]

- **Membership.** Lore: aristocrats with landed titles plus distinguished servants. ED-IN-0353 (latest): seat holders of territory rank and above, plus holders of a recorded service deed. Hafenmark's ladder adds Burghers and Parliamentarians admitted by vote, with a written Roll. Guild and Free Masters petition through a Ministry (obstacle 4). Insurgents that are not yet a faction cast no vote (canon GD-3).
- **Franchise.** No vote qualification is in force. The draft weights whole territories (Crown 23, Hafenmark 13, Varfell 6, Church 5 of 47); war role, church presence and caste set the weight.
- **Summons, sitting, quorum.** Not specified anywhere as a calendar. The 10-29 proposal states that nothing summons members.
- **Powers.** Recommend policy; nominate officers; depose (with the Holy See); transfer a territory on a casus belli; stay a church tribunal; open an inquiry into the covert arm; license cessions and requisitions (built); in the draft track, being weakened by decrees, seizures and coups.
- **Procedure.** Faction vote on a persuasion track (≥7 pass, ≤3 fail, else committee); personal contest of 3 or 5 exchanges on top. Built row `parliamentary_debate`: open floor, closed bench, the bench decides, appeal to the Crown, outcome is a written resolution; `council_of_state` the same, closed to watchers.
- **Money, place, rites.** Gransol chamber and archive (Hafenmark design), Valorsplatz (ruled seat). Robes and sashes for Hafenmark ranks only. **No parliamentary tax, no members' expenses, no opening ceremony, no speaker for the single parliament** is written.

### 3c. The running game today

- [CODE] **No parliament exists as a body.** `rosters.yaml: office_bodies` names "Court Parliament" with its one-line function; `offices.yaml` has no member, seat or speaker for it. The one seat with a parliamentary name is the Chief Parliamentary Clerk (Almstedt), filed under Ministries. Hafenmark's ladder titles (Parliamentarian, Chair, Speaker-Regent) are names only.
- [CODE] `arrangements.yaml: parliamentary_debate` and `council_of_state` are real procedure rows. `queries/world_q.py::parliament_sits` is true only if a realm-level bench determined a matter in the past year (a stand-in; the body's own state is marked unbuilt). `bench_quorum` is 1.
- [CODE] Built and real: nomination with confirmation (the Clerk's seat), deposition of the King by Holy See concurrence plus a carried motion (`off_king`), election, and consent (`rosters.yaml: consent_acts`: settlement, territory, province, duchy, realm).
- [RUN] seed 0, two seasons:
  - **No `convene`, `determine`, `petition` or `confer` act by anyone; no sitting scheduled; no matter determined; `parliament_sits` False at the end of each season.**
  - 28 `requisition` acts: **27 refused `requisition.unlicensed`**, 1 refused otherwise, **0 succeeded**. 3 `give` acts, 2 refused.
  - So the consent rule built on 12-17 currently works as a ban: it asks for a council's resolution and no council ever meets to give one.
  - One seed, two seasons. The 10-29 measurement saw sittings convened (but empty of matters), so behaviour has moved since or differs by seed; I did not establish which.

---

## 4. The named people in the run [RUN, seed 0, two seasons, most frequent acts]

| person | seat | what they did |
|---|---|---|
| Ehrenwall | Grand Master | forge ×4; examine, conceal, commit, utter, create a record, evade/defy, interview |
| Torsvald | Riskbreaker (covert) | argue ×6; create a record ×2; oblige, declare, train, survey, tell, tie |
| Haldorsen | Riskbreaker (doctrine) | commit ×5; tie ×3; oblige, declare, record, train |
| Kreutz | Royal Guard captain | lie ×5; record ×2, oblige ×2, tell ×2, tie, argue |
| Almstedt | Parliamentary clerk | requisition ×5; record, oblige, tell, conceal, argue |

No `dispatch` or `convene` shows in any of the five. A Grand Master of an oath-bound order forging four times suggests the chooser has nothing from the Order to weigh against it. I did not investigate why.

- [RUN] **The oath is already wired.** Ehrenwall holds an `oblige` to the King's **seat** (not the person), so it carries to a successor. `offices.yaml` describes the release of it as the Split. I found no code that does anything further when that happens. No other Löwenritter member is sworn to the throne.

---

## 5. Missing content: what, which file, what calls it, what changes

### Löwenritter
| missing | owning data file | called up by | changes |
|---|---|---|---|
| Marshals, commanders, knights, squires as seats or groups | `offices.yaml`, `cohorts.yaml` | realm build; muster | the Order has men to march, withhold or take with it |
| Pay and upkeep from the Crown | holdings/cessions + a fixture | season accounting | a grievance that can actually arise |
| Oath words, admission, degradation | `arrangements.yaml` (rites), `offices.yaml` obligees | conferring a rank | membership means something; others can be sworn, so a Split can divide them |
| What a release does (who follows) | `rosters.yaml` + a query in `queries/` | the Grand Master's `release` | the Split becomes an event with an army |
| Seats and acts for Knights of the Peace and Investigators | `offices.yaml`, `verb_table.yaml` | a crime, a dispute, a complaint | law on the roads; cases reach courts |
| An heir to install (coup) | `rosters.yaml: successions` | release + vacancy | ED-810's coup path |

### Risk Breakers
| missing | owning data file | called up by | changes |
|---|---|---|---|
| Cults and criminal organisations to go after (the lore's purpose) | a content file for such bodies; I found none | rumour, complaint, investigation | the arm has its own enemy |
| Commander and officer seats; agents | `offices.yaml`; ties/cohorts | realm build; recruitment | a network, not two people |
| Acts that are hidden and can leak | `rosters.yaml: covert_kinds`, `verb_table.yaml` | their dispatches | secrecy has a price |
| Exposure reading and its consequence | fixtures, `arrangements.yaml` | witnessed deeds traced to a member | an inquiry, a shamed Crown |
| Royal persons to protect | `goals.yaml`, `offices.yaml` | a claim of a plot | the owner's goal can be acted on |
| Safe house, stash points | `venues.yaml` | covert meeting | places to raid or betray |

### Parliament
| missing | owning data file | called up by | changes |
|---|---|---|---|
| Members (ED-IN-0353: already ruled) | `rosters.yaml: office_bodies`, `offices.yaml` | realm build; every new title | a bench bigger than the King |
| Summons: who, when, for what | `arrangements.yaml`, `rosters.yaml` | an `unlicensed` refusal; a petition; a yearly date | **unblocks requisition and cession** |
| Agenda order (petitions, then grants) | `arrangements.yaml` | the sitting | petitions gain leverage |
| Speaker, roll, quorum above 1 | `offices.yaml`, fixtures | the sitting | a chair to capture; a sitting that can fail |
| A count of members' stated positions | `queries/world_q.py` (the SC research lane marks it blocked) | `determine` | persuading members matters |
| Accusing an officer; inquiry into the covert arm | `arrangements.yaml` | the exposure reading | links sections 2 and 3 |

---

## 6. PROPOSED INFILL (not stated by the owner; none of this is fact)

Source marks: [web] = searched or fetched today, mostly secondary summaries; [repo] = `research/` here; [memory] = my own knowledge, not checked.

**Löwenritter**
- **L1 PROPOSED INFILL, admission.** A postulant is asked whether they are free of other obligations (another order, debts, a prior oath) and the assembled chapter decides. The worst penalty short of expulsion is loss of the tabard. Analogue: Templar admission and penalties [web: [primitive Rule](https://sourcebooks.web.fordham.edu/source/templars-primitiverule.asp), listed by the search; page not opened].
- **L2 PROPOSED INFILL, the oath's meaning.** The words name the office of the sovereign; knights may say the holder is failing the office. Analogue: the 1308 English declaration that loyalty is owed to the Crown rather than the king's person, later turned against its authors [web: [doctrine of capacities](https://en.wikipedia.org/wiki/Doctrine_of_capacities)].
- **L3 PROPOSED INFILL, pay.** Crown treasury (as the card says), through estates assigned for upkeep that remain the Crown's; arrears build when it cannot pay. Analogue: the Spanish Crown taking over the military orders' masterships and revenues, with a Council of Orders (1498) [web: [Order of Santiago](https://en.wikipedia.org/wiki/Order_of_Santiago)].
- **L4 PROPOSED INFILL, what breaks the oath.** Two things together: a material grievance (arrears, lost land, idleness) **and** a legitimating claim (an heir, a foreign master, a Church seizure). Neither alone. Analogue: Janissary revolt plus fatwa and other two-signal cases [repo: `research/by_lane/FA_faction_actions.md` T-FA-2]. Read from the world each season rather than stored as a track.
- **L5 PROPOSED INFILL, Knights of the Peace.** Patrol of roads and borders and summary judgment of disputes and road crime (the duties are lore; the shape is mine): towns supply men and a levy, and resent the Order's jurisdiction. Analogue: the Santa Hermandad (1476; its council suppressed 1498) [web: [Santa Hermandad](https://en.wikipedia.org/wiki/Santa_Hermandad)].
- **L6 PROPOSED INFILL, Royal Investigators.** Prosecutors who file a written record and can bring an officer before a court or Parliament. Analogue: Venice's Avogadori [repo: `research/by_lane/SC_social_contest.md`, Venetian row].
- **Lions' Helm:** propose nothing until the world has sea routes.

**Risk Breakers**
- **R1 PROPOSED INFILL, two tiers.** Officers come only from Knight-Commanders (§2.2); agents and informants come from anyone, including the 04-02 document's criminals, dropouts, Einhir and disgraced nobles. This keeps both accounts. Analogue: Walsingham's mix of professional intelligencers, merchants, students and turned prisoners [web: [Francis Walsingham](https://en.wikipedia.org/wiki/Francis_Walsingham)].
- **R2 PROPOSED INFILL, money.** An off-book allowance from the sovereign's purse, always short; officers sometimes pay agents themselves, which buys loyalty to the officer. Same analogue.
- **R3 PROPOSED INFILL, debt.** Count witnessed covert deeds traced to members over a few years; past a line, Parliament may open an inquiry. No stored meter. Analogue: Venice's Council of Ten, a security body that grew its own jurisdiction and was checked by the larger council [repo: same Venetian row; dates not checked].
- **R4 PROPOSED INFILL, conscience.** Loyalty "to Valoria" shows as refusing or defying an order; protecting the royal family (ED-IN-0293, the later ruling) is how they serve Valoria in ordinary times. No historical analogue claimed.

**Parliament** (membership is already ruled, so no infill there)
- **P1 PROPOSED INFILL, summons.** The sovereign or regent summons by writ naming place and business, whenever something needs consent, plus one fixed sitting after harvest. Analogue: the 1295 writs and their "what affects all, by all should be approved" [web, page read: [Edward I's summons](https://sourcebooks.web.fordham.edu/source/ed1-summons.asp)]; consent to tax as the Commons' main business [web: [UK Parliament](https://webtest.parliament.uk/about/living-heritage/evolutionofparliament/originsofparliament/birthofparliament/overview/edward)].
- **Not proposed:** town representatives (the 1295 writs summon them) would contradict ED-IN-0353's membership rule. A townsman gets in by the recorded-service route.
- **P2 PROPOSED INFILL, order of business.** Petitions are heard before any grant; members may withhold until answered. Analogue: the Good Parliament of 1376 [web: [Good Parliament](https://en.wikipedia.org/wiki/Good_Parliament)].
- **P3 PROPOSED INFILL, speaker and officers on trial.** Members choose a speaker; the clerk keeps the roll; members may accuse an officer and a bench judges. Same source: first Speaker, earliest recorded impeachment.
- **P4 PROPOSED INFILL, deposition.** A written list of charges; the sovereign may be absent; recorded as a renunciation. Analogue: 1327 and 1399 [web: [Parliament of 1327](https://en.wikipedia.org/wiki/Parliament_of_1327)].
- **P5 PROPOSED INFILL, quorum.** A fixed share of members, so absence is a tactic. Analogue: Venetian Senate quorum [repo: `research/by_lane/IN_infrastructure.md`, lot-and-ballot row].
- **Recommendation, not infill:** do not build the draft per-territory Franchise table. With membership derived from seats, a faction's weight is the number of its people who sit.

---

## 7. Contradictions between sources

1. An eighth faction with its own sheet (card, stage 6, the game's faction roster) versus ED-809 "not a separate faction at start".
2. Risk Breaker recruits: from anywhere (the 04-02 document) versus Knight-Commanders only (§2.2).
3. "Loyal to Valoria, not the Crown" (lore) versus the owner's later goal of protecting the royal family (ED-IN-0293).
4. The Risk Breaker ladder is filed under Valorsmark in `offices.yaml`, the body under Löwenritter.
5. Deniability Debt tops at 5 (stage 13) or 7 (§2.2b, later). Exposure damages the Crown although the arm is the Order's.
6. Two parliaments in the design (Valorsplatz and Gransol), resolved to one by ED-IN-0353; unbuilt. `venues.yaml` still seats "Parliament" at Gransol (S-018).
7. **Parliament's strength.** Lore: it recommends, the Monarch decides and can veto. Design and code: it can transfer territory (deleted), license cessions and depose. `canon/03` says the Crown is "first among equals, not absolute sovereign" and "ducal authority cannot be unilaterally overridden". The owner's H-90 sentence says both that sovereign power is "uncontested and absolute" and that Parliament exists so the ruler has no monopoly of power. **This one needs the owner.**
8. Deposal needs the Holy See and the **Imperial Court** (lore) versus Parliament and the Holy See (current design and code).
9. Grand Master "Sigrid Ehrenwall" (early card and `canon/03_canonical_timeline.md`) versus "Lisbeth Ehrenwall" (registry); Sigrid is now Torsvald.

## 8. Other early bodies that have gone, briefly

Checked by name against `offices.yaml`, `rosters.yaml`, `cohorts.yaml`; a name in a comment counts as present.

- **In history, absent from those three files:** Haushalt, Kriegsamt, Kirchenamt, Gerichtsamt, Markamt (five of six early Crown ministries); Guildmaster Council; Lions' Council; Civil Magistrates; Supreme Judiciary (I infer the other Hafenmark committees likewise); Tribune; Ducal Militia; Censor; Consulta.
- **Present as a name, with no members or seat that I found:** Imperial Court, Rectorates, Praefectures, Royal Investigators, Knights of the Peace, Lions' Helm.
- **Dissolved by ruling:** Niflhel (ED-775; the name still occurs in the data files).
- **Surviving in some form (state not checked):** Royal Guard, Templars, Inquisitors, Wardens, Jarl Council.

## 9. Not checked

- The Valoria wiki itself (cannot be read from here; not fetched, nor any mirror or archive).
- `.audit/` files mentioning Parliament; `insurgency_pipeline_v30`; most of the 10-29/11-01 debate proposals, including the open question in `v12_B21c_court_parliament_bench.md` §6.
- `registers/archive/` only searched by term.
- Only seed 0, two seasons. No test files run. The port repository not looked at.
- Why the chooser never convenes.
- Web sources are largely encyclopaedia-grade; check a scholarly work before relying on a detail.

---

## 10. Departures from the earliest lore

**Witnesses used** (the wiki itself was not read or fetched): the two earliest carriers of the pasted lore, both 04-02. (W1) `31d6a80ee` PP-194, "canonical source integration", last readable at `cadf9c756^:engine/params/bg/institutions.md` and `references/params_board_game.md`. (W2) `49aeba760:designs/worldbuilding/worldbuilding_integration_v1.md`, "Source: Pre-project lore documents"; only its lines marked **From lore** and its tables under them count. Both are an agent's restatement, not the lore's own words. Designs written 03-25/26, before these, may or may not rest on the wiki.

"Deliberate" = a ruling, a stated cut or a recorded decision is behind it. "Check" = I found no recorded change; it looks like loss or drift.

| lore (witness) | later text | verdict |
|---|---|---|
| A **Lions' Council**, chaired by the Grandmaster, oversees all arms (W1, W2) | gone from worldbuilding v2 on; survived in the PP-194 params until their deletion; the Lions' Table (the military arm) is now the body that removes the Grand Master and holds his seat | **Check** |
| The order **serves the Monarch / the King and Queen** (W1, W2) | oath to the office, not the person (first card, 03-25); sentence vanished when the levy section was cut | card predates the witnesses, so **check**; sub-faction of the Crown is **deliberate** (ED-IN-0293) |
| An arm of the realm; no coup or break stated in either witness | eighth faction with coup, Martial Law, later autonomy and Split | **deliberate** (ED-809, ED-810 rule the Split); the eighth-faction start was struck by ED-809 |
| Knights of the Peace **aid civilians, resolve disputes, protect roads and borders**, enforce law (W2) | v2: "border security" kept, disputes dropped; v3 and now: "road patrol, civilian protection, law enforcement"; game goal is "patrol" | **Check** (disputes, borders). Only the v1 territory modifier is listed as cut |
| Lions' Helm: naval affairs | name kept, no mechanics | **deliberate** (v2: no naval system, ED-NEW-10) |
| Risk Breakers **infiltrate and root out cults and criminal organisations** (W1, W2) | from v2 on only "extralegal infiltration"; stage 13 and the game treat them as political deniable operations | **Check** (strongest loss). No cut is listed |
| Loyal to Valoria, not the institutions **or the Crown** (W2); "not Almud personally" (W1) | v3 and `rosters.yaml` drop "or the Crown"; owner's goal is now royal safety | the dropped words: **check**; the goal: **deliberate** (ED-IN-0293) and stands over the lore |
| Royal Guard appointed by the Lions' Table, **protects Imperial Court members** (W2) | a captain's seat described around the King; court protection has no carrier in data | **Check** |
| Crown may raise two thirds of ducal and Church levies (W1, W2) | levy system removed | **deliberate** (v3 §4.4: folded into starting Military) |
| Imperial Court and Court Parliament (W2) | ED-IN-0353: one parliament; Imperial Court is a name with no members | one parliament **deliberate** (it merged a Hafenmark parliament that neither witness has); the empty Court **check** |
| Members: landed titles plus distinguished service (W2) | territory rank and above plus recorded service | **deliberate** (ED-IN-0353), close to the lore |
| Parliament recommends policy and nominates Ministers, Rectorates, Magistrates; **Ministers confirmed by the Monarch** (W1, W2) | function text kept; v3 drops "confirmed by Monarch"; nomination with confirmation built at `441d779c8` | wording **check**; the build restores it |
| **Parliament recommends. The Monarch decides and may veto any decision** (W2) | first sentence survives (`worldbuilding_v30_infill`); but a motion could transfer territory (05-17), and consent now blocks cessions and requisitions | transfer: recorded design, later deleted. Consent: marked **[ASSUMPTION; Jordan to correct]** (CR-58), so **check**; H-90 (owner: no monopoly of power) may be the later change behind it |
| Deposal needs the monarch found unfit by the **Holy See and the Imperial Court** (W2) | v2 keeps the sentence beside a parliamentary vote; v3 and the code: Parliament vote plus Holy See | **Check** (the Imperial Court's say vanished at v3 with no note) |
| Ministries: Law, Taxation, Water (Pure Water), Granaries, Logothetes, Guilds (W1, W2) | one "Ministries" row; names gone from data; an earlier set of six other names (Haushalt and the rest) also exists | mechanics cut **deliberate** (v2); loss of the list **check** |
| Rectorates judicial, **evaluated by the Ministry of Law**; Praefectures run by **Civil Magistrates who chair councils** (W2) | "Judicial. Execute law." / "Local governance." | **Check** |
| Dukes and Counts spend half their time or more at court (W2) | kept as a game-master note; not in the game | prestige economics cut **deliberate** (v2); presence **check** (nothing carries it) |
| Each Duke and Count has a **privy council** (W2) | absent from v2 on; not in the cut list | **Check** (seat councils exist in data; I did not trace whether they are these) |
| Burghers petition Parliament through the Ministry of Guilds (W2) | in v3 and v30 text; the game's `petition` goes to governors only | text kept; **not built** |

**What the infill in section 6 should defer to until the wiki is checked:** L5 should include disputes and borders (the lore's duties). R1's broad recruit pool rests on a line not marked as lore. P1 and P2 give Parliament power over grants; the lore says it only recommends, so both depend on the answer to contradiction 7.

