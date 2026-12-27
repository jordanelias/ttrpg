# Critic's verdict: workplan v19 part 9 (the content gaps)

Tree read: `/tmp/claude-0/s/129124329607/scratchpad/strife` at `efa4f5b34`. One round. Nothing in that tree was changed; every run
used copies in `/tmp/claude-0/s/129124329607/scratchpad/critic_content/`.

## Verdict: ADOPT WITH CHANGES (thirteen)

The strongest case for the part: it answers Jordan's order in full (35 gaps, every one with a place or a reason), it
writes before it builds, it scripts nobody, and it asks for no new session. The strongest case for what it rejects: the
largest thing it leaves out (sides for crowds) is left out for a reason that turns out to be written down and largely
removed by a card already being built. The part's weakness is one kind of mistake, made five times: **it says "the reader
exists" from the reader's name, and the reader, opened, reads something else.** LADDERS, LAWS, MATTERS, CAST and HELD
PAPERS each name a file or function that will not carry what the card writes. As written, the steps of LADDERS and the questions of MATTERS would load without
complaint and do nothing.

---

## Required changes, worst first

### 1. Sides for crowds: the cause is on file. Three lines say it is not.
**Evidence.** `proposals/2026-12-24-coordination/40_failures.md:87-95`, heading "COH-1: crowds belong to sides": the first
version broke 45 tests that pass on main, the narrowed one 20 ("squad field, march, leaving a fight, territorial
subsistence, field scene"); "Those tests assume crowds belong to no faction, or count the guard crowds. Making a side mean
membership was judged larger than the card." Pull request 821's body: "a `commit` per crowd side reds 20 war, land and
subsistence tests (CR-107b needs a reader audit)". The mechanism is in `engine/season/cohorts.yaml:74-76` ("a `commit` makes
the faction occupy the settlement at build"). The plan itself says so at part 7:459, three lines above the CLM-3 row this
amendment edited. So these are false: part 9:81-87 ("gives no cause ... I found no account of what broke ... a reason nobody
wrote down"); part 6 `WLD-043` ("with no cause"), which was truer before; part 5:124 (LAST WORD's addition).
**Does the cause still hold?** The mechanism does today (see "Runs", below). The reason to refuse mostly does not: OCCUPATION,
being built now, reads occupation from armed arrival and counts "the town's own people on the town's side" (part 2:227-229),
and TOWN WALLS has every held town defended by its own people. `boot/realm.py:562, 582-587` already accepts and checks a `side:`
on a crowd's row and nothing reads it. And Jordan has ruled it: `ED-IN-0352` (7), several crowds per town "along caste, creed
and allegiance".
**Edit.** Replace part 9:81-87 with: *"Sides for crowds. Tried once in v17 (COH-1) by making a side a sworn membership. That made
every crowd a soldier and every town read as occupied from the first day; 45 tests broke, then 20
(`40_failures.md:87`, pull request 821). OCCUPATION and TOWN WALLS remove most of that. The shape that follows: a side is what a
crowd's row says (`side:`, already accepted), read by whoever asks whom the town backs, and never a membership. First step:
list every reader that counts members."* Make it a card, **SIDES** (M; after OCCUPATION and TOWN WALLS), run against the fifteen
test files in `critic_content/q4.sh`; people and land for the Guilds and Schoenland stay in LAST WORD. If it is not made a card, LAST WORD
carries the paragraph. Correct part 6 `WLD-043` and part 5:124 to cite the cause. It is the largest gain on the list (stories
16, 40, 44, 46, 55) and the author's own reason for refusing it has gone.

### 2. LADDERS: the named reader cannot read what happened, and the working ladder is not mentioned.
**Evidence.** `goals.yaml:525-531`, the header of the very list the card owns: the steps cannot ask events ("a seizure or a lost
territory reaches a ledger as an event-kind claim ... which is no requirement stem"). Run: a step asking for a lost
field **loads without error and never passes**, with the matching memory in the person's ledger (a step on `Person` passes, the
control). So "a refusal, a defeat, an arrest, a verdict, a lost town" would be six silent ladders. The live one is
`rosters.yaml: tally_axes` (5730-5765), read by `world_q.py::tally_reached` (:236): it counts named events in a person's
own memory about a person, a post or a place, and opens a question at a number. It ships two rows, one written for story 47
("The Counter She Keeps") and one for Ehrenwall's coup. Neither the account nor the part names it. No row of
`occasion_answers` answers a full tally.
The two offences fail as well. An offence row takes only its event kinds (run: a condition is refused, "Forbidden"), and
`person_q.py::charge_offence` matches the kind alone; so "a march against one's own lord" can only be "a march", and **every
march becomes treason**. Of the 313 event kinds none says that a sworn agreement was broken (a breach is computed, not recorded).
**Edit.** Owns becomes: *"`rosters.yaml: tally_axes` (six or more rows, each: which events, about whom, how many) and one
`occasion_answers` row for a full tally."* Strike `goals.yaml: goal_stages` and "every step". Move both offences to LAWS, whose
work on `charge_offence` they need. Run: people whose tally filled, and what they did next, with the rows off as control. The
card is then truly small.

### 3. MATTERS cannot be built where it is placed, and its questions would be written in a form nobody can argue.
**Evidence.** (a) Wave 2, third landing, but it waits for TELLING, a wave 3 card (part 9:170; part 1's own table), and its run needs
ARGUMENT and INQUIRY, also wave 3. "Written now, loaded then" is content shipped inert, which CLAUDE.md §0.2 forbids (ruled).
(b) `argue` forms only on a **proposition** (`verb_table.yaml:203-223`); the seeder it names writes **claims and papers**
(`data/claims_seed.py`, `boot/realm.py:1058-1113`). A `claims/questions.yaml` "read by the same seeder" would never be argued,
so "a third of arguments are on a written question" would read nought. (c) It says that stances will lower the 4,652 of
4,950 pairs read as opposed. They cannot: `world_q.py::commensurate` (:12057) reads the five affiliations only. What lowers it is
a setting that exists, `held_reading` (`H-1561`): run on world 0, `any` (shipped) gives 4,652 opposed, `stands` gives **1,148**
opposed, 1,204 in accord, 2,598 neither. (d) The clue card it inherits stopped because "nobody is ever offered research on a
paper nobody holds" (`40_failures.md:103`); the card does not say so.
**Edit.** Move MATTERS to wave 3, talk, first session, after TELLING. Owns adds *"`boot/realm.py`: each question is seeded as a
proposition, and each stance as that person's sworn word for or against it, as aims are"*. Strike the sentence on opposed pairs and
in row 17 write *"the reading that calls nearly every pair opposed: SWITCHES, setting `held_reading`; an earlier attempt was
reverted (B38.03), so it is measured first"*. Clue rows go to INQUIRY, with that stopping reason beside them. LAWS and LEVERAGE,
both later, lose nothing.

### 4. LAWS: `lawful` does not read what may be done where, and the card is larger than M.
**Evidence.** `world_q.py:12434-12440` answers one thing: is the *form of a court or sitting* allowed under the constitution in
force. Its one caller is the contest (`seam/wrappers/sigma.py:2711`), and its own note says a list of forbidden acts "is not built"
(`H-1147`). An agreement's form binds only the people it names, never everyone in a place (`instruments.yaml`; its header: "a
clause forbids nothing and compels nothing"). Breaking a law makes no event, and the charge reads events only.
**Edit.** Owns: *"a new reading, whether an act is forbidden here and by whom; a form that binds a place and not a person; the
event of doing a forbidden thing in the sight of others; `person_q.py::charge_offence`, which gains a condition"*, plus the two
offences from change 2, with J-6's reading (risings before and after) as a named arm of the run. Size L. Strike "(which today
reads only the form of rule in force)" as a description of an extendable reader. One law should stand at the start, from canon and
not invented: the suppression of Einhir practice (`canon/03_canonical_timeline.md:98, 104`).

### 5. Two statements about the world are false: "nothing records a caste" and "a crowd holds no creed".
**Evidence.** *Caste:* `canon/03_canonical_timeline.md:94-102` is a section called "The Caste System" (the southern Einhir as
second class, by geography); `:138` and `:144` give the King's doubt and Vaynard's aim; `goals.yaml:424-432` is an aim to end it;
`rosters.yaml:3338-3347` has acts for upholding and overthrowing it; `cohorts.yaml:86-90` writes crowds by descent and calls them
caste crowds. Jordan would be asked what the game's own canon already says. *Creed:* run on world 0, all 51 crowds of
townspeople hold one (only the three lords' guards do not), the capital's at 4 of 5 for the Church. That false line is the reason given for
leaving out conversion (gap 7, "Loyalty that moves" in gap 17) and one of PARISH's "wrong if" lines. The adopted card SWITCHES
turns the crisis of faith on (part 4:541), so a named person's faith *will* move; the part does not know it.
**Edit.** Gap 26: *"Caste is in canon and in the data as descent. What is missing is one reading for the ending: how many towns
still hold their southern Einhir lower. To ENDING."* Strike caste from section 5, from part 1:477 and from part 5:128;
correct part 6 `WLD-023` and part 8 section 6. Gap 7: *"Conversion of a person: SWITCHES (the crisis of faith). Of a crowd: left
out; a crowd holds a creed and nothing moves it."* PARISH: strike "(a crowd holds no creed to move)".

### 6. CAST: the creeds overwrite what is authored, and the rows would go in a generated file.
**Evidence.** No one of the 46 is without a creed (run: 0). All were authored on Jordan's ruling (`ED-IN-0293` (2)); what the count
of twenty means is "none at 3 or more". Baralta at 2, Ehrenwall at 2, Almud's heir at 2 are written values: raising them breaks this
part's own second rule ("extended and never contradicted"). `engine/season/npcs.yaml` is written by `tools/export_npc_roster.py` and
hand edits are lost; ties and creeds are read from `references/npc_registry.yaml` (`kin:`, `affiliations:`;
`data/cast.py:548, 283`), whose convention is that a tie is written only where the person's own text states it. `heirs_named` (`world_q.py:9109`) reads
titles held, not family; family is read by `heir_of` (:9133). Titles: the game's own printers print no post at all today
(`harness/act_render.py:36` names people only); the 73 lines come from the testers' printing script, so "all exist" is not so.
**Edit.** Cut the creeds; change 3's setting does that job. Owns: *"`references/npc_registry.yaml: kin`, and its schema note, which now
allows a tie marked invented; `offices.yaml: post`; then the export is re-run."* Readers: `heir_of`, `kin_bond`, AFTERMATH; and for titles, WORDS,
which must own the names of posts as well as places (add to WORDS' Owns, part 3). Baralta stays "unmarried, childless, heirless" (canon).

### 7. The count of 19 is too high, and three of the credits are on the wrong card.
Walked, step by step, five stories (sources: `cases/chain/ARC1.yaml`, `ARC2.yaml`, `ARC4.yaml`):

| story | result |
|---|---|
| 20 The Tutoring Demand | **Not playable.** The demand is SITES' and the ward is PACTS', but the heir's loyalty turning abroad is left out (gap 17) and the refusal ends in an Altonian invasion, held by `ED-WR-0079`: the ground on which its neighbour, 45, is excluded. The account's own source list says it needs foreign powers (`gaps/4_arcs.md:99`) |
| 47 The Counter She Keeps | Two of its three counted wrongs are **already built** (`tally_axes: rule_failures`). Its ending, a lockdown over a faction's whole land, needs LAWS, not LADDERS |
| 34 Ehrenwall's Count | The count works by change 2. Emergency powers over a territory, revoked by debate, need LAWS and MOTION |
| 6 The Debate That Won the Wrong Thing | Holds with ARGUMENT, MATTERS and LAWS, less its hinge: a concession *worded* to change nothing. A paper has no wording of its own, so nobody can find it out later by reading |
| 17 The Sinigaglia Dinner | Holds: found out, pressed, defects with the evidence. Its mutual deterrence is thinner than told: nothing holds "each knows the other knows" |

**Edit.** Move 20 to the "foreign powers" line. The table says 18; 34 and 47 read "LADDERS and LAWS"; 6 reads "without its hinge".
Say the other seven credited stories were not walked.

### 8. PENALTIES and PACTS hang on a proposal that is not adopted, and on each other for no reason.
**Evidence.** PENALTIES waits for CLOSINGS (part 9:282), a card of part 8, itself only proposed; PACTS waits for PENALTIES. If Jordan
adopts part 9 alone, two cards can never start, and the part does not say so. PACTS reads nothing of trade, building or
punishments. PENALTIES says "each of the five sentences" and "the three new sentences"; it lists two old and **four** new.
**Edit.** PENALTIES: drop CLOSINGS from "waits for"; *"amends end the matter by the act that exists (`forgive`); where CLOSINGS has landed, by its
ending"*; "six" and "four". PACTS: put it first in the space after WAR AND PEACE and AFTERMATH, not behind PENALTIES. State at the
head of the part which cards need part 8 (after this edit, none).

### 9. PACTS: two of its three "one clause" forms cannot be one clause.
**Evidence.** `data/instruments.py:38-39`: a promise not to act may cover the granted ground or the receiver, never the giver, so
"neither marches on the other" needs a second kind of cover or two papers. An ally's call to arms is no clause at all (the card's prompt carries it, not the paper). Nothing in Owns
writes the tie of kin that a marriage is to make. A truce by a term of years is readable now (peace and tribute do it).
**Edit.** Owns adds `data/instruments.py: FORBEAR_OVER` (one value, the giver's ground) and the effect that writes the tie of kin on
acceptance and ends it on breach. Build in the order truce, ward, alliance, marriage; marriage is last and may be cut at no loss to
any story.

### 10. RELEASE: "a lord can let them" has no act, and leaving always reads as breaking faith.
**Evidence.** `release` may be done only by the one who is bound (`verb_table.yaml:2142`, `eligibility: own`), and its note records as ruled that nobody
closes another person's obligation (`:2162`, `ED-SC-0035`). A sworn follower may already leave; the act always leaves `commitment.ended`, which
onlookers judge as a broken vow (`:2157`). The card's own "wrong if" (a released follower treated as a deserter) is therefore
certain with what it owns.
**Edit.** Fold the first half (laying down a seat: one occasion row and its stamp) into ENDING, same session. Second half: *"a follower asks
by petition; leave granted is on paper; leaving with leave is not judged as a broken vow"*, owning the reading of
`commitment.ended`. Otherwise cut it and leave Maret's case forced, as now.

### 11. HELD PAPERS names the wrong file.
**Evidence.** The gap is real (`boot/realm.py:1067-1069`: a paper's holder "gets no content claim"). But `data/claims_seed.py` only loads and checks;
`boot/realm.py::seed_content` writes, and `claims_seed.py` is TELLING's file. **Edit.** Owns: `boot/realm.py::seed_content`.

### 12. Shared lists: two cards add prompts that part 1 does not order.
**Evidence.** PARISH and PACTS each add an `occasion_answers` row; a row does nothing without its stamp in `questions_for`, which neither
owns, and part 1's fixed order of stamps names only RELEASE's. PARISH's tithe must be granted by a lord *to* the Church, but a
due can be paid only at the giver's own seat or on the granted ground (`data/instruments.py:38`), and the header of `instruments.yaml` (:33) lists the
tithe among the forms not landed. **Edit.** Add both stamps to the order in part 1 and to the cards; PARISH owns `DUE_PLACES`, or makes the Church the giver.

### 13. Two left-out gaps are left out wrongly or silently; one safeguard is not loud.
- **The friend who stands by someone** (gap 22): "waits on Jordan", and section 5 never asks him. Under CLAUDE.md §0 it should be answered,
  and it can be: STRAWS already prompts "the person spoken of"; one more row prompts a *friend* of someone arrested, wronged or
  spoken against. It is what a player will look for first and the cheapest thing on the list. Give it to STRAWS, or put it in section 5.
- **Coming of age** (gap 4): `ED-IN-0357` makes the Queen regent for a boy of 13, and SUCCESSION builds the regency. Nothing ends it, because `majority_age` is never set.
  One value and one line in SUCCESSION. Not a card.
- Merging ratifies proposed content by default (`ED-1094`), "the exception must be loud". Section 5 must add: *the pull request's body
  names the invented facts as held back.*

---

## The questions, briefly
**Gaps placed.** All 35 have a row (counted). Of the re-placed rows, `CRT-003`, `CHO-021`, `WAR-096`, `BND-039`, `KNOW-036`, `WLD-063` and `WLD-014` now
tell the truth. `WLD-023` and `WLD-043` do not (changes 1, 5). CLM-3 omits why it stopped (change 3).

| card | reader live? | noticed in a season or two? | can its test fail? | keep? |
|---|---|---|---|---|
| CAST | kin yes; titles after WORDS | yes | yes | yes, less the creeds |
| HELD PAPERS | yes, in another file | only by a holder | yes | yes |
| MATTERS | secrets yes; questions no | yes, the most of any | yes | yes, moved |
| LADDERS | no | only the breaking point, by design | yes | as tally rows |
| LAWS | no | yes | yes | yes, larger |
| PARISH | posts yes; tithe no | yes | mostly: "acts alike" has no measure | yes |
| LEVERAGE | yes | yes | yes | yes |
| PENALTIES | list yes | if in court | yes | yes |
| PACTS | in part | rarely | yes | yes, marriage last |
| RELEASE | half | rarely | yes | fold |

**Lean.** RELEASE folds into ENDING and LADDERS shrinks to a few rows; SIDES is added, so the count stays at ten. Wave 3 keeps thirteen sessions, but LAWS at L
followed by PARISH makes prompts the longest track; PARISH should be the first thing to slip.
**Rightly refused.** Belongings and gifts (frees no story; a gift of grain is already in LEVERAGE); burial; mediation; a town's score.
**Scripting and canon.** No card names an outcome for a named person. Canon is set silently only by the creeds in CAST (change 6).

## What held, and how I checked
- LEVERAGE: opened `rosters.yaml: advantage_sources` and `sigma.py:558-568`. The list is live and closed, its note invites exactly these rows, a row without a function is
  refused at load, and pressing already has a working precedent in questioning (`_approach_levels`). The three quotations from `ED-SC-0035` are exact.
- PENALTIES' premise: `data/content.py:17` holds two sentences. PACTS' premise: fourteen forms, none of the three; wardship is there.
- The rulings: `ED-WR-0011`, `-0079`, `-0112`, `-0115`, `ED-IN-0590`, `-0515`, `-0352`, `ED-FA-0020` say what the part says.
- CAST's figures: 5 of 46 have family (run). The arithmetic of section 4: 19+5+3+5+20+3 = 55 (before change 7).
- The eleven cards being built now: the only shared files are `goals.yaml` (AIMS), the forms (FORMS, AGREEMENTS) and the court chain (COURT NAMED). Each is
  already a "waits for". OCCUPATION helps change 1. No other collision found.
- The table of P-01 to P-15 (`canon/02_canon_constraints.md:42-56`) read: LAWS, PARISH and MATTERS break none. P-08 (people without the gift can recite and not use) binds any secret about threads; none is proposed.

## Not checked
The other 50 stories; full seasons with any card's content in play; how often a tally fills in play; `ED-IN-0225` at source (I found
it only as cited by later rows); part 8, by instruction.

## Runs
- **Sides as membership (change 1).** Two copies of the tree at `efa4f5b34`; in one, six lines in `boot/realm.py` give each crowd a sworn membership of
  the house that holds its place. Fifteen test files on marching, taking, razing, leaving, mustering and feeding (`q4.sh`). Unchanged tree: **190 passed**.
  With the memberships: **43 failed, 147 passed** (marching 22, field squads 6, taking a place 5, razing 6, occupation 2, leaving 1, feeding 1). This matches
  the 45 on file, so the recorded cause is right and still holds today; OCCUPATION is not in this tree, so what it removes was read, not run.
- **Opposed pairs (change 3).** `opp.py`, world 0: `any` 4,652 opposed, 294 neither, 4 in accord; `stands` 1,148, 2,598, 1,204. Among the 46 named: 1,031 opposed falls to 130.
- **Creeds, families, crowds (changes 5, 6).** `census.py`, world 0.
- **A step that asks for an event; an offence with a condition (change 2).** Short probes against `data/goals.py` and the offence loader: the first loads and stays
  unknown, the second is refused.
