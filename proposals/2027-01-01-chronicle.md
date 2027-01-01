# The chronicle: what it keeps and how it is laid out

## Status: PROPOSED 2027-01-01, lane WR (`ED-WR-0129`, `ED-WR-0131`). Design only; nothing is built. Held: merging waits for Jordan's word.

**What it changes in `engine/season/`:** the layout of the plan's card CHRONICLE (`workplans/valoria_workplan_v19_part8.md`), keeping its names and its size of an event; `harness/chronicle.py`, `harness/spans.py`; the events that open and close a post. ERA TURNS, TOLD BY TENET, DECKS, PAGE, ENDING and RETELLING stand.

## What it is

The chronicle is the record of the realm, kept by nobody in the story. No character writes it, reads it or acts on it, and it pushes no one. It sorts what really happened under fixed headings, so that a player can look into any of it and trace how it came about.

It does not tell a story. As in Dwarf Fortress and RimWorld, the world makes situations and the player finds the stories in them. The chronicle makes a situation findable: who, where, since when, over what, and what came of it. It never says what an event meant.

## The first page

What is open now, largest first, and what has changed this season. Any name, anywhere, opens that person's or town's page.

## The seven books behind it

| Book | An entry is | It opens when | It closes when |
|---|---|---|---|
| **1. The era** | the realm's standing argument: for each of your six axes, whether it is settled, disputed, or held shut by force | the world begins, or the last era closes | on a question of belief or order, the side that rules changes, or a long dispute is settled, and that holds for two seasons |
| **2. Regimes of truth** | one institution that decides, for people who never agreed to it, what counts as true: what it holds, who may say so, by what proof, whom it reaches, who is shut out | its courts, laws or rites first bind such people | they no longer bind anyone |
| **3. Strife** | one trouble, under its deck: what it is over, the sides, the seat that must answer | the trouble begins | it is settled, answered or dies out |
| **4. Wars and land** | one war; one town or province changing hands | war is declared; land is taken, ceded or surrendered | peace, surrender, or the end of a side |
| **5. Posts and houses** | one person's time in one post; one house's line | appointment, claim or birth | dismissal, death or extinction |
| **6. Law and judgment** | one law; one case | it is made; it is brought | it is repealed; it is decided |
| **7. People and places** | a person: posts, kin, oaths, quarrels, what they have openly sought, and every entry they are in. A town: who has held it, its troubles, its buildings | | |

- **The era is never peace or war.** A new ruler or a war alone does not end one. It is judged only by what institutions apply, what townspeople hold and what is done in public. The faith is measured first; the other axes say "not yet measured" until they are.
- **A war is a strife too.** It is entered once, in book 4, and its deck in book 3 points to it.

## What an entry says

In books 3 to 6, the same six lines in the same order:

1. **What**, by a plain name ("The hunger at Auerheim").
2. **Where and when**: place, first season, last season or *still open*.
3. **Who**: each person by name and post.
4. **Following from**: what the record holds as coming before it, as a link. It is not proof of a motive.
5. **What happened**: the acts that mattered, in order, one line each.
6. **What came of it**: how it ended, who gained and who lost by it, and links to whatever followed.

An example of the form (invented, not from a run):

> **The hunger at Auerheim.** Auerheim; spring to autumn, year 2. *Subsistence.*
> **Who:** the lord of Auerheim, who must answer; the townspeople.
> **Following from:** the siege of Auerheim *(Wars and land)*.
> **What happened:** The stores ran out. The lord's men were cut off. Forty people left.
> **What came of it:** Ended when the siege was lifted. The grain factors gained; the lord lost the town's goodwill. Followed by *The petition against the lord of Auerheim*.

## What is left out

An entry shows its opening, its close, and the acts that changed a post, land, a law, a life or a side. The rest are a count that can be opened ("and 590 lesser acts"). An act that belongs to no entry appears only on the page of the person who did it. Lists run largest first, by the rank of the place and the people in it and by whether the change lasted.

This matters: one test world held 11,224 acts in four seasons, and only 668 of them belonged to any strife.

## Who sees it, and when

You have ruled that the whole truth is shown only when a line has ended. So there is one record with two readings:

- **While you play**, you see only what your character has witnessed or heard, as they heard it. An entry says "the last you heard was…" and never hints that there is more. A lie you believe stands as you believe it.
- **When your line has ended and you do not play on**, the whole record opens. Where you had believed otherwise, both are shown side by side.

## What it uses, drops and needs

- **Uses:** the log of events the game already keeps, the existing reading of troubles, the nine decks and your six axes. It is worked out afresh each time and never stored as a second account.
- **Drops:** an era called "the peace" or "the war"; "regime" used to mean the ruling house; the present report that prints the single longest chain of acts as the season's story.
- **Needs one repair.** A post's beginning and end are logged without naming who held what, so a name is lost when its holder dies; and posts held when the world began have no beginning recorded. Both must be written down.
- **Is weakest at line 4.** In the test world all 21 court cases, and 117 of 142 refused orders, lead back to another person's act. Only 5 of 71 petitions do, and no orders or plots. Those will often read "nothing recorded" until the planned work that stores what prompted each act.

## How we would know it works

1. **By machine, three worlds of four seasons:** every trouble, post, war, change of land and case has exactly one entry, with an opening and either a close or "still open".
2. **By readers who have not seen the world:** ten questions with answers known from the log, five of which need two links or more ("what led to the rising at Auerheim?"). Some readers get the chronicle, some the same pages with the links shuffled, some today's report. The first group must do clearly better than both on the linked questions.
3. **For interest:** each reader is asked to find a situation they want to follow and say why. If most cannot, it has failed, however tidy it is.

## Order of building

1. The repair; then books 3, 4, 5 and the cases in 6, with names instead of codes, and the first page.
2. Your character's reading of them.
3. Laws, once laws exist in the game. The decks as headings, once they are built.
4. Books 1 and 2, after the planned work that makes laws and divided towns bear on the faith. Until then they would be nearly empty.

## Assumed, for you to correct

- The struggle for the throne (your fifth axis) and independence from Altonia (your fourth) are shown in the era but do not end one by themselves. If the Empire did take Valoria, the change would register through who rules, by what law and in whose faith.
