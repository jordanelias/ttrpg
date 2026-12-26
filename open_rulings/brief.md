# Open rulings: what is to be decided, and how

Working folder on a kept branch. Never merged to `main`; it feeds the next workplan (v19).

## The authority

Jordan, 26 December 2026: "Yes. For open rulings, have Opus run premise check, refer to precedents and research, and scan
overall videogame trajectory and previous rulings in order to decide best approach".

So you DECIDE. You do not hand questions back. A decision made here is Jordan's delegation: it stands, it is recorded as
decided on Jordan's behalf, and Jordan can reverse it. A decision may never overturn something Jordan has already ruled; where a
question can only be answered by overturning a ruling, say so, leave the ruling standing, and choose the best course under it.
The recommendations in `audit/whole-game-audit.md` part 5 were written before this work. They are one opinion, not a default.

## What to read

1. `CLAUDE.md` whole, then `CURRENT.md` and `HANDOFF.md`.
2. `open_rulings/audit/whole-game-audit.md` whole, and the findings files for your questions.
3. `open_rulings/running_list.md`: the coordinator's list, oldest first. A later line overrides an earlier one.
4. Rulings: `registers/editorial_ledger*.jsonl` (search every lane file), the `A-` rows (find where they live by searching
   `A-125`), `canon/` P-01 to P-15, `engine/season/hole_register.yaml`, `engine/season/requirements.yaml` (the nine requirements).
5. Where the game is going: the active plan `CURRENT.md` names; `proposals/2026-12-25-gameplay-read.md`,
   `2026-12-25-godot-supply.md`, `2026-12-25-interface-solutions.md` and its part 2. It is to be a Godot videogame, played by one
   person in one seat, with no game master, in a world that must make drama when nobody is watching.
6. Research and older design in the repository: `research/`, `.designs/`, `.audit/` (hidden folders: search them by name).
   Then the web, for history and for how comparable games settle the same question. Cite what you opened, with the page or line.
   Mark what you know only from a search summary.

## How to decide each question

1. **State it** in one plain sentence, with what the game does today. Confirm "today" by RUNNING the current `main`, not from the
   audit: the audit measured an older version (before petitions, marching, food, the ninety-day season and per-cell casualties).
   Several faults may be gone. Use `.claude/skills/premise-check` for the method. A season costs about 3 processor minutes, the second 5
   to 6: size every run to its question, use small built worlds and hand-built acts where they can observe the thing, and run
   independent runs side by side.
2. **Search for an answer already given:** a ruling, a precedent in the code, a canon principle. If one settles it, that is the
   answer. Quote it with its id.
3. **Build the strongest case for each real option**, then attack each. Judge by: Jordan's rulings and stated intent; the nine
   requirements; NERS (`CLAUDE.md` section 0.06); how it plays from one seat on a screen; the history; comparable games; and
   what it does to the other open questions.
4. **Choose one**, and say what would show the choice was wrong, as something a run could observe.
5. **Say how it is built in the least code**: which existing owner changes, what is deleted, what it depends on. A rule, not a
   tuned number. Where a number is needed, say how it will be found by measurement and mark the starting value as an assumption.
   Special cases for a named person, faction or place are forbidden.

You may try a change in a scratch copy to see what it does. Build nothing that ships, open no pull request, change no stored value.

## What to write

One file, `open_rulings/decisions_<your letter>.md`, on your own branch. Write it as you go and push after each question. For each
question: the question; today, with the run that shows it; earlier rulings that bear on it, with ids; the options with their best
cases; precedents and research with sources; **the decision** in two sentences a player would understand; what it changes and what it
depends on; what would prove it wrong; how sure you are, and why. Put a table of all your decisions first.

Write for someone who has seen none of this work. Plain words, full sentences, Canadian English; no coined labels, and explain any id
you cite. Refer to people as "they" unless the game's own data gives their pronoun.

Use subagents only where they pay for themselves. Never schedule your own wake-ups, never poll GitHub, and do not subscribe to any
pull request. If something is unclear, ask the coordinator (@parent), not Jordan, and go on with the rest meanwhile.
When you finish, send @parent the branch, the commit and your table.

## The questions

### A. War, armies and battle
1. What a named person is worth beside soldiers, and whether a town's garrison defends it when nobody of name is there.
2. How long a bad wound lasts, what it stops a person doing, and whether a battle may kill someone of name. (A repeated-wound ceiling
   of 99 for life is part of this.)
3. What a war is for: must a declaration name an aim, what happens when it is met, and may war be declared on a power that holds no land.
4. Two armies of enemies meet on a road. #813 built: the army of the side the war was declared on turns back and is fought at home.
5. An army that draws or loses stands back where it started the same day (#813, question 9). Keep it?
6. Whether Altonia may conquer, given ED-WR-0079 (foreign powers have no armies for now).
7. Whether an empty store holds an army back. The rule is built and switched off; CLAUDE.md section 0.2 says nothing ships switched off.
8. What breaks a unit and an army, and how long a battle lasts: the five choices and the bar are in `running_list.md`
   ("v19 CARD (mass battle)"). Includes whether standing cell by cell lands (`claude/mb-standing`), whether tiredness alone may break a
   unit, whether trapped men fight harder, why Hannibal's cavalry never reaches the Roman rear, and why the same men split in two lose
   to one block. Jordan's own statements on support, rotation and encirclement are in the ledger under ED-MB-0165 to ED-MB-0170 and in
   `proposals/2026-12-25-mb-movement-formation-frontage-audit*.md`.
9. The order in which the rest of the movement and formation audit is built.
10. Whether a march may carry its lord, or a whole court, along unasked.

### B. Land, food, unrest and endings
1. Whether fully worked land keeps itself in repair, whether townspeople mend storm damage, and what a storm should cost
   (the trial's table is in `audit/findings_*.md` and `running_list.md`, "LAND TRIAL DONE"; branch `claude/trial-worked-upkeep`).
2. What a successful riot takes from the ruler.
3. What a failed riot costs the crowd. Today's cost empties the realm over decades.
4. What a hungry town's petition may ask for, and who hears requests when the King is away.
5. Whether a town that was ruled "fed or not" (ED-SE-0098, Jordan: "Characters should not need to actively feed the town") should grow
   more food than it does, and by what rule the amount is found.
6. Whether the story can end in collapse, and when; and how an ending is told (R30, R31).
7. Whether decline over long play is wanted at all, and what a healthy long game looks like: name the readings that define it.

### C. People, houses and power
1. Who takes the lands of a great house with no heir.
2. Who may admit someone to a faction.
3. What a ripe plot allows.
4. Whether new people of name rise from the crowds when offices stand empty.
5. How a king is called to account.
6. Whether private wants drive what people do, and how strongly beside liking and duty.
7. Death by violence is now rare: a fight to a yield or to first blood kills nobody, arrest and self-defence included (#813, question 3).
   Is that right, and does it cover arrest and self-defence?
8. Whether the Crown is meant to buy off its enemies with offices while they are in arms (audit part 6 has a provisional rule).
9. Ties between equally good choices are broken by list order. What should break them, so that the choice is honest and repeatable?

### D. The season, word and the player's seat
1. to 7. Questions 2, 4, 5, 6, 7, 8 and 10 of `pr813_days.md`: a word in passing to an office holder; courts that decide little (and the
   accuser who seldom gets to speak); judging a party on the road; public news known everywhere at once; covenants drawn up while the
   other side is away; which acts ask that both be present; late arrivals.
8. The three assumptions marked for Jordan in `pr927_seat.md`.
9. What a player is shown before choosing: whether an act that must be refused (a hearth with no timber) is offered, and what a refusal says.
10. Whether the player moves through rooms of a place or works from panels in Godot, and what the first playable screen is.
11. How long a season may take to compute, given that a player waits for it, and what gives way: fewer choices weighed, fewer crowds
    choosing, or fewer news items. Measure where the time goes.
12. Part 6 of the audit, "What I have settled unless you object": check each line against the rulings and confirm or correct it.
