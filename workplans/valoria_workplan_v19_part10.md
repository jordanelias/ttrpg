# Valoria workplan v19, part 10: era, regime of truth and the called cards

## Status: ADOPTED 2026-12-27 (`ED-WR-0120`, Jordan: "yes adopt"), less the two cards marked HELD, and with CARD COUNT waiting (see that card). Two critics read the plan behind it; none read the cards. Resolves nothing at runtime.

Thirteen cards for what part 8, section 4 holds open. The wording is `ED-WR-0117`; the specification is
`proposals/2026-12-27-era-and-regime-of-truth/fable_unified.md`. **Eleven can be built; two are HELD for the
director** because the answer first taken rested on something untrue. Part 2's rules and paths apply.

**Words.** A **tenet** is a fundamental question the peninsula argues over. A **crowd** is townspeople of one descent,
stored as one figure. A town is **divided** when it holds a crowd for each of two rival creeds (3 or more of 5), and
**strained** when a law or an occupier forbids what one of its crowds holds.

**PROVISIONAL, the director to correct:**

| taken for now | where |
|---|---|
| the era's division and strain count toward a card | DISPUTATION |
| the faith first | DIVIDED TOWNS; the Altonian order is HELD |
| an ignored trouble calls again only when a new kind crosses its line or the office changes hands | CARD COUNT |
| cards reach people as news does | CARD COUNT |
| petty misery that keeps changing kind does not count | CARD COUNT |

---

## 1. First

### STALE ROWS · S
- **Notice.** Nothing. Four rows no play can reach are deleted.
- **Run.** World 0, one season: the fingerprint is identical with and without them. Today two ages are never chosen
  (`AGE` is fixed at `plain`), nothing opens a schism, and nobody can bring "the state of the realm" to a hearing.
- **Owns.** `arrangements.yaml`: `ages.age_of_faith`, `ages.mercantile`, `strife.schism`, its `strife_of` line, and
  `state_of_realm` in the two `admits` lists; `rosters.yaml`: `era_conditions` (`schism`), `matters`
  (`state_of_realm`); `queries/world_q.py::MAJOR_TROUBLES`; the schism line of `telling.yaml`; `H-1149` in
  `hole_register.yaml`; the two tests that name a schism (`tests/test_constitution.py`, `tests/test_strife_flows.py`);
  the registries' export, re-run.
- **Waits for.** Nothing. **Changes.** TROUBLES (one major trouble fewer).
- **Wrong if.** Any fingerprint moves.
- **Rests on.** CLAUDE.md §0.2 (nothing ships inert); `ED-IN-0601`. **Moves:** no.

### DIVIDED TOWNS · S
- **Notice.** Nothing yet in play. The reports say how each town divides between Solmund's faith and the Einhir's.
- **Run.** World 0 as built. Today nothing prints it. By a count of `cohorts.yaml`, 10 of 37 towns with crowds are
  divided: three each in Feldmark, Halvardshelm and Sigurdshelm, one in Grauwald. Control: creeds shuffled.
- **Owns.** One row in `rosters.yaml` naming the faith's two creeds; one reading in `queries/world_q.py`, by weight
  over a town's crowds, using `queries/person_q.py::stands_for` at its `stands` reading; a line in `harness/spans.py`.
  The figure is eight times one share times the other: 2 for an even split, 0 where all agree.
- **Waits for.** Nothing. **Changes.** None; read by DISPUTATION, HELD SHUT and ERA TURNS.
- **Wrong if.** "Against" is read as a stored 0 (no crowd stores one, so every town reads 0); a named person's private
  creed is counted; or it reaches a person's page.
- **Rests on.** `ED-WR-0117` (3). [ASSUMPTION: crowds may be counted; the architecture's §22.4 needs one sentence.]
  **Moves:** no.

### TWO STANDS · S
- **Notice.** The Restoration is publicly for the old faith and the Church for Solmund's, and people warm or cool to
  each accordingly.
- **Run.** World 0, one season: what each faction reads as standing for. Today the Church reads against the old faith,
  from its goals, and the Restoration reads nothing. Control: the two rows removed.
- **Owns.** `rosters.yaml: factions.creed.poles`, two rows. The loader and the reader
  (`queries/world_q.py::engaged_poles`) exist.
- **The true effect.** It feeds what each person thinks of the faction (`::opinion_of`), so it moves who may join or
  leave, and one obstacle: taking someone into service (`seam/wrappers/sigma.py::_opinion_of_faction_term`).
- **Waits for.** Nothing. **Changes.** None.
- **Wrong if.** Members leave either faction in a rush.
- **Rests on.** The director's November stances for the Church; the Restoration's is [ASSUMPTION; Jordan to correct],
  held back as part 9's rule 3 says. **Moves:** yes.

---

## 2. The called cards

### CARD COUNT · written into STRIFE DECK and DENSITY · S
- **WAITS.** Jordan, 27 December: "strife cards need to be from those primitives tho" (the 40 moves of the strife
  study, `engine/season/harness/strife_moves.yaml`), then "assess strife cards from primitives versus plans trouble
  kinds". Do not build this card, or the cards of part 8 section 1.3, until that is settled (`ED-WR-0120`).
- **Notice.** "Auerheim is hungry and Baralta's men sit in it" is one card, not two with one waiting. A duke is no
  longer summoned over a fresh plea, a fresh case and a fresh refused due. An empty seat no longer means nobody is
  asked.
- **What it changes.** (1) The three kinds that call in the superior must each be *past their own line*, not merely
  standing. (2) A card names everything standing in the place. (3) Each kind is written once, when it crosses. If a
  card is open there, that is news and gives its own occasions under the same card. The card closes when its gathering
  has sat or its kinds have ended; what still stands calls again only as the table above says. (4) With nobody in the
  seat, the next officer up is looked to. (5) One trouble is on one card, at the smallest place that reaches the line;
  dearth is hunger's name at the realm, and a plea about a trouble already counted adds nothing. (6) Hunger may call
  in its first season where over half the need is unmet [ASSUMPTION].
- **What it needs from the trigger being designed for scenes and cards.** Kinds counted once each, without weights or
  a running total; a kind leaves when its trouble ends; letters, gossip, the card, its gathering and its refusal never
  count; a new kind is told from one already called. None is designed here.
- **Run.** By hand: hunger past its line with an army past its line (today's plan: the army waits; after: one card
  names both). Three fresh petty kinds (the duke; nothing). A rising while the three-kind card is open (nobody is
  told; they are). An empty seat. Then DENSITY's run. Control: part 8's rules as written.
- **Owns.** Those cards' own lines, and in `loop/matter.py::_hardship_crossings` a read of the unmet need
  `queries/world_q.py::hunger` already returns.
- **Waits for.** What those cards wait for; the shared trigger. **Changes.** STRIFE DECK, DENSITY, TROUBLES (hunger's
  line), and part 8 sections 1.2 and 1.4 (point 3).
- **Wrong if.** Two cards stand in one place; a card is called every season; or a trouble that crosses under an open
  card tells nobody.
- **Rests on.** The director's words of 27 December; `ED-IN-0601`; `ED-IN-0600` (5), an idea under test. **Moves:**
  yes.

### DISPUTATION · M
- **Notice.** A town split between the two faiths, or ruled against its own, is a trouble people can answer: the
  Church's head or a bishop may call a disputation, a lord may make a law on worship. It ends when both sides keep a
  law, though nobody's creed has changed.
- **Run.** World 0 by hand in Feldmark: the trouble stands, a law is made and kept, the trouble ends; a new act
  against the law reopens it. Kronmark never has it. Today part 8's reader calls 4,652 of 4,950 pairs opposed, so the
  card is written and not loaded. Control: creeds shuffled.
- **Owns.** The creed row in TROUBLES' table, with its own reader (`queries/world_q.py`), since `::troubles` opens a
  trouble only on an event and a division present at the start has none: it is dated from the build. The card's
  loading in `deck/strife.yaml`; two rows of `rosters.yaml: occasion_answers`.
- **One kind.** Divided, strained or both, it counts one; else one quarrel would summon the duke alone.
- **Waits for.** DIVIDED TOWNS, CARD COUNT, LAWS, MATTERS. **Changes.** TROUBLES, STRIFE DECK.
- **Wrong if.** It never ends; one side wins every time; or it stands almost everywhere (with canon's starting law on
  Einhir practice, 15 of the 37 towns would qualify, so TROUBLES' count sets its line and DENSITY's rule gathers
  them).
- **Rests on.** `ED-WR-0117`; R27. **Moves:** yes.

### FOLLOWERS · S
- **Notice.** When the Confessor wounds the Restoration's leader, those sworn to her cause who hear of it are
  prompted, not only her kin.
- **Run.** That wounding by hand: a sworn follower has the occasion, a stranger does not. Today neither has. Control:
  the relation removed.
- **Owns.** One entry in ANSWERS' list of relations that count as "mine": the head of a faction I am sworn to.
- **Waits for.** ANSWERS. **Changes.** ANSWERS.
- **Wrong if.** It fails RETELLING's rule, or most of a faction is prompted in an ordinary season.
- **Rests on.** The specification's thread. **Moves:** yes.

---

## 3. What a regime of truth does to people

### PUBLIC WORD · S
- **Notice.** A priest's news is weighed as a priest's, even one who has secretly turned.
- **Run.** A Church officer privately of the old faith tells an orthodox hearer something, and is credited as the
  Church's. Today private creeds decide, and 4,652 of 4,950 pairs read as opposed. Control: `regime_gain` at 0.
- **Owns.** `queries/world_q.py::commensurate`: the teller's side is read from the faction they are sworn to and its
  stand, not their private creed. `loop/witness.py::_credit` is unchanged.
- **Waits for.** TWO STANDS; SWITCHES. **Changes.** SWITCHES (`held_reading` then serves the hearer only).
- **Wrong if.** Nobody doubts anybody.
- **Rests on.** `ED-WR-0117` (3), "Public and carried". **Moves:** yes.

### NAMED · S
- **Notice.** A finding against someone on a matter of faith marks their creed. Named again and again, one hardens and
  another gives way.
- **Run.** One finding by hand on a charge LAWS adds: the person named gains one mark. Today a creed is marked only by
  seeing an act against it. Control: the same finding on a charge not of faith.
- **Owns.** `loop/resolve.py::_scar_witnesses`, the one writer of marks. The existing limits stand: one a season for
  each creed, only a creed held at 3 or more.
- **Waits for.** SENTENCE, LAWS, SWITCHES. **Changes.** SENTENCE.
- **Wrong if.** One finding alone turns anybody.
- **Rests on.** `ED-WR-0117`: "people are subjected and subjectified". **Moves:** yes.

---

## 4. The era

### HELD SHUT · S
- **Notice.** A realm won by forbidding what most of its people hold is not at peace: the winner must repeal, persuade
  or wait.
- **Run.** A won realm by hand. A law against Solmund's faith, which 62 of 102 by weight stand for: no ending; repeal
  it, and the ending comes two seasons later. A law against the old faith, which 30 of 102 stand for: the ending
  comes. Today all three end alike. Control: no law.
- **Owns.** `queries/world_q.py::_settled` (one condition, and the date it lifted) and `::endings_near`, which says
  so.
- **Waits for.** DIVIDED TOWNS, LAWS, ENDING (same function). **Changes.** ENDING.
- **Wrong if.** An ending is barred with no law and no occupier.
- **Rests on.** `ED-WR-0117` (2); GD-1 as amended. **Moves:** only where an ending is reached.

### TOLD BY TENET · S
- **Notice.** The chronicle gathers what bears on the faith, so the Confessor's pursuit of the Restoration's leader
  reads as one thread and a brawl stays out.
- **Run.** World 0, four seasons: how many of that thread's acts fall under the faith. Today none do. Control: the two
  stands swapped between other factions.
- **Owns.** One reading in `queries/world_q.py` (an act bears on the faith when it joins or leaves a cause that stands
  on it, speaks a creed, makes, breaks or charges a law on it, or sets members of two opposed factions against each
  other); the grouping in `harness/chronicle.py`.
- **Waits for.** TWO STANDS, LAWS, CHRONICLE. **Changes.** CHRONICLE, by one heading.
- **Wrong if.** Every act between two factions lands there, or any choice reads it.
- **Rests on.** `ED-WR-0117`: "helping curate narrative". **Moves:** no.

### ERA TURNS · M
- **Notice.** An era is no longer called war or peace. It ends when the faith that rules changes, or when its quarrel
  has been settled two seasons, and the chronicle says who was shut out. In a short game it may never end.
- **Run.** By hand: the ruling side changes and holds, one turn; a war of three seasons under an unchanged law, none.
  Today the war cuts one. Control: the old cut on the same worlds.
- **Owns.** Deleted: `queries/world_q.py::_peace_cuts`, `ERA_WAR`, `ERA_PEACE`, `ERA_CHANGE`, `::regimes`; the three
  names in `telling.yaml: era_names`; `era_war_seasons` in `data/fixtures.py`; the regime column of
  `harness/spans.py`; their tests. Edited: `::_eras`; `::within_stamped` and
  `::presented`, which read the open era and get the unfinished matters directly; `harness/chronicle.py`. Kept:
  `era_quiet_seasons`, which GATHERINGS uses, and the replay of who rules.
- **Waits for.** DIVIDED TOWNS, LAWS, SWITCHES (or a changed creed leaves no event), RETELLING (it may delete the
  stamp). **Changes.** Part 8 section 4; TROUBLES, whose list of an era's conditions stays.
- **Wrong if.** An era turns on a war or a death alone, or turns and turns back within a year.
- **Rests on.** `ED-WR-0117` (1). **Moves:** yes.

---

## 5. HELD for the director

### COURTS' OWN RULES · HELD
- **Put to you as.** Today a court's rules follow the throne; make each use its own institution's. **That was untrue
  in play.** The Crown's row adds and drops no proof and changes no standard, so each court already uses its own
  (`arrangements.yaml: context.constitutions`).
- **What it would really do now.** Change two hearings, the Church's inquisition and its excommunication. Both become
  harder to prove (one step), graver, admit oaths and lean less on reason. Church officers in the room weigh more and
  Crown officers less, which moves obstacles and awe. Excommunication reads silence as admission.
- **What it would do later.** Under a Church or guild ruler, keep the other courts' rules as they are. A guild ruler
  could still forbid every inquisition, and a Church ruler Parliament's debate and the council of state. It never
  changes who may be tried, for what, or where.
- **Yours to choose.** Take it now, or leave it until a Church or guild ruler can happen. If taken it owns
  `queries/world_q.py::constitution_in_force`, `seam/wrappers/sigma.py::proceeding_input` and the "law in force" lines
  of `harness/arms.py`; hearings the parties hold themselves read the Crown's neutral row; the guild row's rules of
  proof, which no court could then reach, are deleted. It waits for COURT NAMED and COURT, and changes COURT.

### ALTONIAN ORDER · HELD
- **Put to you as.** Start with the faith and the Altonian order. **There is nothing to start with.** One crowd of 51
  stands for that order, in one town (Lowenskyst); none stands against it, and no rival is named.
- **True effect.** None: no town divided, no card called.
- **What it needs.** Your word on what opposes it and which crowds hold each side; then a row beside the faith's in
  DIVIDED TOWNS. Caste and form of government wait too.

---

## 6. Left out

- **Hearth, community, province.** Nothing reads the first two; world 0 builds no province.
- **A card for caste.** A real gap.
- **For TROUBLES.** The Church's reach rose alike in three test worlds whatever anyone did. Recount it before its
  cards.
