# Valoria workplan v19, part 11: the new battle, content, scenes, and reasons

## Status: ADOPTED 2026-12-27 (`ED-IN-0603`, Jordan: "yes to all", to four proposals put with their consequences). Each was critiqued once before Jordan saw it. The invented facts are HELD BACK: adopting this part ratifies none of them (part 9, rule 3). Resolves nothing at runtime.

Four answers, and what each changes in the plan. The first replaces two cards of part 2, the second amends cards that are
already there, the third adds two cards, the fourth adds one. No session is added but the battle's own.

---

## 1. The battle

**UNIT SIZE below replaces EVEN SIDES and UNIT SIZE of part 2.** Rulings: `ED-MB-0190`.

### UNIT SIZE · track: battle · M
- **Notice.** Both sides move, meet, strike and lose men at the same moment, whichever is named first. The same men in
  more or fewer units are near even. A man strikes the enemy he looks at, backed by the men behind him; those men are one
  pool, so a unit struck on two sides has fewer behind each front, and struck front and rear it goes first. Men who come
  round an enemy's end turn in and step up. A unit faces, and marches on, the enemy line and not one unit in it. A bigger
  body beats a smaller one, more surely the bigger it is.
- **Run.** Grouping (ten, five and two against one; six against three) for spears, levy and heavy foot, 100 to 200 fields,
  both ways round; one body of 1,000 against 1,100 to 3,000; one enemy in front, on the flank, on each end, front and
  rear; a mixed army against itself, handed over both ways on the same dice; foot with horse against foot; BENCH's eight
  battles. Control: `main`, and the unit-size branch with nobody's rear ranks counted.
- **The bar.** (1) Grouping, 35 to 65 in 100, judged on units of 200 men and up (`ED-MB-0101`). (2) Five to four, the
  smaller side wins at least 1 in 10; two to one, men and ground equal, the larger wins at least 9 in 10, and the smaller
  may win with plainly better men or a wall. (3) Walls: 300 spears behind walls; 900 spears beat them less often than in
  the open, 3,000 usually. (4) The brace is judged against spearmen.
- **Before it lands.** The feigned flight is mended, or its order withdrawn; an arrow's die is named for the army that
  shoots; stale tests set a unit as the build reads it; `main` merged in; battles recorded again; dead cascade code gone.
- **Owns.** Under `modules/mass_battle/`: `battle_loop.py`, `hierarchy/units.py`, `core/` (`contact`, `contact_draw`,
  `exchange`, `volley`), `geometry.py`, `orchestration.py`, `resolution.py`.
- **Wrong if.** Any grouping of units of 200 or more leaves 35 to 65 on fresh dice; a bigger body of the same men loses to
  a smaller; the same battle handed over the other way round differs in anything; a field moved by a tenth of a step
  fights differently; or two enemies, or friends of two units, stand in one another.
- **Rows.** `WAR-007`, `WAR-008`, `WAR-015`, `WAR-044`, `WAR-103`, `WAR-104`, `WAR-109`, `MBS-1`; from FRONT `WAR-047`,
  `WAR-123`; from RANKS `WAR-046`, `WAR-050`, `WAR-052`. **Moves:** yes, every stored battle.

**The cards after it.** ARMS comes before RANKS, and as soon as it can: until heavy foot can hurt heavy foot, half the
named battles end at dusk. FRONT keeps the horse that reaches the rear, word of an attack running through a unit, giving
ground, the wheel's price, the leaping ends of wide lines. RANKS keeps relief between units, closing ranks, the shock of
being surrounded, tiredness, roles and the killing figure. GROUND gains: a man running away gives way to friends, and
walls steady the men behind them.

---

## 2. Content: six amendments

The text is `proposals/2026-12-27-content-master/05_proposal.md`; its order stands. Rulings: `ED-WR-0121`.

| step | what a player gets | goes into |
|---|---|---|
| 1 | what is said is judged by what people believe, and a forbidden teaching can be tried. One list of eight questions (`engine/season/claims/questions.yaml`); a hearer's own memory of a speech carries the question and the side; heresy names one of them | ARGUMENT (the list lands with it), MATTERS (who stands where), LAWS (the charge); SENTENCE fills the empty `bears` from the offence's `tag` |
| 2 | what is done is judged by whom it was done to, and over what | OWN DEED: a post taken away, a kindness, and whose house or oath was broken; `deed_counterparty` retired. ORDERS: what was ordered goes with what was seen. RISING: the officer who put down a riot is its doer |
| 3 | people want and believe what is written about them | WANTS (`concerns`, the registry's aims, second aims, love as a want about a person), MATTERS (the seven written secrets before any new one), LEVERAGE (a dread for each) |
| 4 | the past was done by someone, to someone | TELLING, MATTERS |
| 5 | a pardon clears a name; an heir takes up the dead person's one strongest grievance | PENALTIES, AFTERMATH |
| 6 | a challenge needs a wrong done to the challenger or theirs, and says which | DUELS, TROUBLES |

**And three acts ruled in:** keeping a forbidden rite, at a holy place or in secret (LAWS); a sentence of exile, which
the neighbours are seen to keep or break (SENTENCE); then death, as an order somebody must carry out and may refuse
(PENALTIES). No calendar of feasts, no sanctuary for now.

**Not written or built** (new strife cards were ruled in on 28 December, `ED-WR-0123`, part 13)**:** a mechanism for martyrs, caste, honour, charity or debt; a ninth question
before step 1's run has passed; LAWS' example "no rite outside a church" stands only with the act above.

---

## 3. Scenes: two cards

Rulings: `ED-SC-0104`. A letter, a request, a word passed on and a friendship cost days, not one of the five. A fight or
anything done by force, calling a court, laying a plot, pressing someone for a confession, and having a matter out cost one.

### FREE WORDS · track: seat, after WAITING · S
- **Notice.** Writing, asking, telling, offering, swearing service and making friends no longer use up a scene. The person
  you go to may still say no, or another day.
- **Run.** Three worlds, one season, then eight. First reading, before letters carried agreements: 19 to 22 of 46 people
  out of meetings; in the trial nobody was, and 29 to 34 scenes were spent. Control: every meeting marked as a scene.
- **Owns.** `verb_table.yaml`, the `reach:` block: one new mark on the rows that cost a scene; `data/verbs.py::_apply_reach`;
  `state/carriers.py::Scene`; `decision/budget.py::Allowance`; the count in `decision/choose.py::pack_scenes` and
  `loop/deliberate.py`; one setting, five small meetings. **Not** `small`, `reach_query`, or how a person is asked for the day.
- **Waits for.** COURT landed: before it, twice as many courts are called and rule on nothing.
- **Wrong if.** A person's own no (34, 32, 48 a season) drops by a third; courts that rule on nothing rise; decrees issued
  and orders obeyed stay a third lower over eight seasons (read this first); or acts that answer another person's keep falling.

### HAVE IT OUT · track: fieldwork (built there as pressing, inside the visit) · M
- **Notice.** You offer Hedda terms; she says no. That cost you a day. A week later you ride over to have it out: it goes
  back and forth until one of you gives way, neither has more to say, or the day is gone. Then she does something about
  it, and you may do one thing in return. It is over, and it is told as one story.
- **Its parts, in order.** (1) A no from a person, or a silence on WAITING's list, reopens that matter once in the season,
  by pressing it inside a visit, as that visit's one press, at no price beyond the visit's own scene (`ED-FI-0060`). **This is the one exception to REFUSALS' rule that a refused matter stays closed until there is
  news of it.** (2) Pressing's own row in `arrangements.yaml`, six turns a side; the `conversation` row keeps its one turn. (3) What each does
  about it: the other first, then the caller, one act each, only from the acts already listed as answers. Read play after
  (2) before building (3).
- **Run.** By hand: an offer refused, then had out; the same with nobody refused (no scene on offer); the same with the
  other unwilling to meet (a day lost, no scene). Then three worlds, eight seasons, against one turn and no reopening.
- **Waits for.** The visit (`proposals/2027-01-01-fieldwork-visit/`), then the answer given there and then.
- **Owns.** Pressing's row in `arrangements.yaml`; `sigma.py::_rite_of`; `loop/deliberate.py::_closed_by_refusal`; WAITING's list,
  under one owner for play and page; the `proceeds:` cells of the pressed acts; for (3) one row of `occasion_answers`.
- **Wrong if.** More than a third are cut off by time; the same side gives way four times in five; nine in ten end in
  agreement; fewer than one named person in five has a matter out in a season; or a stranger given the record cannot say
  what the matter was and how it ended. If nobody ever reaches five scenes with both cards in, the count of five goes and
  days alone decide.
- **For Jordan to correct.** Six turns; five small meetings.

---

## 4. Reasons

Ruling: `ED-FA-0121`.

**WAR AND PEACE gains a line, its first part:** a war on a power is felt toward whoever the declarer believes leads it, as
a dismissal is already felt toward the holder of the post (`decision/choose.py::stance_referent`). Today the score never
looks at the enemy: all four wars in three worlds were the Altonian governor's, who has nothing against anybody.

### REASONS · track: people, after WANTS · S
- **Notice.** Nobody is attacked, dismissed, spied on or robbed by a person who has nothing against them and nothing to
  gain. Temperament makes a reason weigh more; it is not a reason.
- **Run.** Three worlds, two seasons, then eight in one. In the trial on `main` (critic, 27 December): dismissals 35, of
  which 9 with a grudge, to 6 of 6; declarations of war with a reason, 0 of 11 to 12 of 12; seizures and razings 20 to 2;
  challenges 105 to 81; in one world spying 57 to 20. Control: the unchanged tree; and the quarrels between leaders taken
  out, where wars must stop.
- **Also (measured 28 December, the first two to be re-read before building).** (1) What someone does *first* is held to the
  same rule: `choose.py::pack_scenes` asks whether they lean to an act only from the second on, so 76 of 2,872 first acts
  scored nothing or less; a person with no reason to do anything does nothing. (2) A movement's aim does not make someone
  drop their own on the strength of the movement's question. (3) The chronicle says "because" only of what decided the
  act: where the draw overrode the score (`choose.py::deciding_term` already tells), it gives no reason.
- **Owns.** The `leans` line of `decision/choose.py::make_ranker`, for acts the verb table already marks as done against
  their subject. No list by hand.
- **Waits for.** OWN DEED, WANTS and FIRST QUARRELS, which give people reasons; WAR AND PEACE's first part.
- **Wrong if.** Seizures or spying all but vanish once those cards are in (find out why first: the trial did not); every
  world's first war is the same one; or a wrong or a want is on record and nobody acts on it.
- **Moves:** yes.

---

## 5. Two card texts corrected by what was built

- **OFFICIALS:** "half of all pleas stop below" is struck. What a lord does with a plea is that lord's choice, and the
  loss is in the choosing (PLEA).
- **REFUSALS:** a refused act stays closed within the season until something is learned; a new season opens it once more,
  at its lowered odds. The one exception is HAVE IT OUT.
