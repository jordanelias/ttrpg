# How the game decides what a person does, and what the plan already means to change

## Status: APPROVED by Jordan, 2026-12-30 (`ED-IN-0606`), with both recommended answers. Reference; resolves nothing at runtime.

Figures are from the game at commit `6b1ea9f3` (30 December 2026), worlds 0, 1 and 2, one season each unless said
otherwise. The premise check beside this file (`01_premise_check.md`) has the runs behind them.

## 1. How a choice is made today

Five times a season a person takes up one question ("word has reached me", "my house wants this", "somebody asked me
something"). The game lists everything they could do about it, from sixteen acts to three thousand. Each act gets a score, a
little luck is stirred in, and they do the best-placed ones until their days run out. The luck is small: a lead of a quarter
of a point wins about eleven times in twelve. So whatever speaks in whole points decides.

| what speaks | what it reads | usual strength in a chosen act | the most it reached |
|---|---|---|---|
| principle (15 "pursuits" turned into 7 scales) | the *kind* of act only: never who is helped or hurt | 0.04 | 0.6 |
| feeling | how much the person likes whoever the act is about (for an order: whoever sent it), counted for or against by a plus or minus fixed to each kind of act | 1 | 27.8 |
| a prompt answered | nothing about the person: the same worth for everyone | 9 | 12 |
| the aim of one's house | principle again, on the house's own question | 0.05 to 0.1 | 1.6 |
| the call of office | the same, weaker | 0.02 to 0.04 | 0.4 |
| fitness for a post | only when giving a post | 0.2 | 2 |

Liking is made of what was written for the person at the start, plus everything they have seen or heard the other do.
Before anyone acts, about 70 pairs of people have any feeling at all; after one season, 670 to 870, and by then more than
half of all feeling comes from judging deeds. The luck and the many options are sound, and so is reading a person's own
memory rather than the truth. The faults are in what is read.

**Five faults, in order of harm.**

1. **An act is weighed by whom it is *about*, not by what it does to them.** Telling, lying, training, writing a record,
   sending on an errand and nursing a wound all count as friendly, equally. Levying a town's stores and resigning from a house count as friendly to the
   town and the house. Building counts as hostile.
2. **Being somebody's is not a feeling the game has.** Kin, a sworn lord and a home are on record and unread at the
   moment of choice. Kinship is read afterwards: a kinsman's death is a full
   grievance, enough to call for a duel. But in what a person *feels* it only makes the deed weigh half as much again; since the
   deed itself weighs 0.1, that is nothing.
3. **Deeds are judged by kind and counted by the dozen.** Hence the hated paperwork and the barely noticed murder.
4. **The voices are on different scales.** A prompt of 9 cannot be argued with by a principle of 0.04. The setting that
   would bring feeling and prompts down to the size of principle exists (`stance_scale`), was meant for exactly this, and ships at the
   value that does nothing. (Turning it was tried and is *not* proposed; see the design, section 7.)
5. **Nobody has a line, and nobody carries anything.** See the premise check.

**A sixth, about words.** A pursuit reaches a choice only as a taste for certain kinds of act. That works for some
(those who love liberty defy; the scholarly do not brawl) and is absurd for others. As the tables stand, the person who lives
for *love* most favours plotting and sabotage; for *family*, keeping retainers and levying stores; for *honour*, fighting.
Only three of 74 kinds of act say anything about selfish or selfless. Twenty say nothing on any scale, telling,
arguing and arresting among them.

## 2. The recent workplans on this ground

Workplan v19 already sees much of this and builds around it. Nothing below was found to be wrong work.

| card | what it does for a person's choice | state on 30 December | what this study says |
|---|---|---|---|
| WANTS | a written want about a real person or place, worth about 3 on its own question, opening the season | on a branch | right, and needed. Its worth sits on the same scale as feelings and prompts, so it moves with them. Let it land |
| OWN DEED | a deed belongs to its doer; a lost contest leaves a mark; rulers favour their own | merged | right. It built the record of *whom a deed touched*, which the design reuses |
| REASONS | nobody attacks, dismisses, spies on or robs without a grudge or a gain | not begun | needed, but the grudge it will accept is often paperwork. On these runs only 64 of 1,343 hostile acts lacked any reason but temperament, 47 of them spying; the trouble is the quality of the reason. Repair the feeling first |
| PRIVATE CARDS | tells a person "you were ordered against your own", "you are sworn to two enemies", and so on | on a branch | right as a *prompt*. Its worth is the flat 9, equal for all answers, so it raises the moment and leaves the choosing to feelings that do not know kin or lord. The design supplies those |
| ANSWERS | a fresh wrong to me or mine prompts an answer | not begun | the same: "mine" should be the one list the design defines, not a second list |
| CAST | family for at least 30 of 46 people (today 5) | not begun | the most valuable neighbour. Without it family can speak for five people |
| ORDERS | an order says what kind of thing it asks | on a branch | needed before anyone can balk at *what* an order asks |
| SWITCHES | turns on refusal on principle, and the weight of an oath | not begun | **replace both rows.** As built the refusal is one law for all 46 people and forbids defying a wicked order. The oath setting reads only a killed lord |
| STRAWS, QUARRELS, LADDERS, MOTION, JOINING | more occasions, and ways to leave or unseat | begun or not | presentation and consequence; no conflict |
| PENALTIES | amends that end a matter | not begun | what a carried mark needs in order to be settled |

Cards that name fear, grief, shame, guilt, gratitude, home or love as something felt in a choice: none. Workplans 16 to 18
are cited by v19 on this ground only for remembered refusals and unbuilt halves of offers and orders, which it carries.

The neighbouring study of strife decks decides what is *put before* a person. This one decides what they make of it. The
line has been put to that session: its lean belongs in what is offered and to whom, not in a prompt's worth.

## 3. The rulings, and whether play meets them

| ruling (Jordan) | met? |
|---|---|
| Choices follow inclination and are drawn, never optimal (`ED-IN-0577`) | **yes** in form; but the draw is so small beside feelings that it rarely matters where a feeling speaks |
| Holding to duty "is a refusal to take certain actions" (`ED-IN-0261`); later, a scruple is a drawn tendency and a threshold may open a draw but never decide (its November row) | **no**: switched off, and wrong if switched on |
| Acting against someone needs more than temperament (`ED-FA-0121`) | **mostly**: 64 of 1,343 hostile acts did not. But the feeling supplied is often manufactured |
| An office brings a duty to its aims, and a major betrayal should take "a significant series of events/opinions/circumstances" (`ED-IN-0335`, `0338`) | **no**: the call of office is 0.02 to 0.04, and in two worlds of three Kolbrun turns on her King within a season over routine business (in the third she warms to him, for the same sort of reason) |
| Feeling toward a lord affects obedience, "but ensure consequences for not obeying" (`ED-FA-0059`) | **half**: feeling decides it wholly; nobody obeyed an order from someone they disliked (0 of 74) |
| Leaving a house does not carry the land (`ED-FA-0122`) | not tested here; it is built on the JOINING branch |
| Nobody is moved by a trouble they have not heard of (`ED-WR-0124`) | **yes** for what was tested: feelings read only the person's own memory. A branch removes a remaining case |
| Characters must have "goals and ambitions, allegiances, memories, beliefs, convictions, ethical stances, pressures, stresses, relationships" (`ED-SC-0035`) | **part**: memories yes; allegiances do nothing; the 73 written beliefs of 43 people are read only as a stand-in want |
| "people don't stop knowing people"; "what remains the case though is your opinion about what that person has done" (`ED-IN-0319`, `0320`) | **built**; not tested over years here |
| People differ in appetite for risk and in how far ahead they look (`ED-IN-0304`) | **no** sign of it in the score. Outside this proposal |
| Do not ship things at a weight of nothing (`ED-IN-0569`) | **no**: the oath's weight, the refusal and the common scale all are |
| Lists may change and must be easy to change (`ED-IN-0563`, `0586`) | **yes**: they are data |
| Small and simple without losing robustness (`ED-IN-0601`) | governs the design |

No ruling of Jordan's was found, in any ledger, on grief, shame, guilt, fear or gratitude as things a person feels. The
search was by word over every ledger, not a reading of every row.
