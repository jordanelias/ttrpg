# The game maps: critique, corrections and how to use them

## Status: PROPOSED. Merging this ratifies nothing and changes no plan card. Resolves nothing at runtime.

28 December 2026. Fable critiqued `engine/season/GAME_MAP.md` (the maps) against the code, your rulings and plan v19.
An Opus critic then argued for and against the proposals and checked their claims; its corrections are applied. The
maps were read before 49 commits landed; this is against main at `718770b2`.

## Verdict

- The structure holds as a loop: structures gate choice, truth judges the act, news travels, people choose again.
- Most of its one-way places are already plan cards. Two small changes to cards are new, and one question is yours.
- The maps are out of date in three places after one day of merges, and their run counts are now unmeasured.
- Use the maps' chain to condition work, not the map file.

## The question for you

People can be prompted by a trouble they live inside before any news of it reaches them. It is switched on now. Your
8 November ruling allowed this once measured, and the test was never run. The plan runs that test (card RETELLING)
and deletes the prompt unless it passes. Your 27 December ruling bars unseen pressure from the **era**.

**Does it also bar it from troubles?**

- *Yes (recommended):* the prompt goes now, with the planned version for people who have not heard. Everyone acts
  only on what they know, so every act has a reason you can read.
- *No:* the plan stands, and a town may stir before the riders arrive.

**Answered 28 December: yes.** The prompt goes. Nothing in the game has changed yet.

## Changes proposed to the game

| # | What is wrong | Proposed change | In the plan? |
|---|---|---|---|
| 1 | How far news is believed depends on the teller's private creed as it truly is, which the hearer cannot know. Card PUBLIC WORD replaces that with the teller's true faction, which the hearer may not know either. Your ruling is "public and carried" (ED-WR-0117). | One clause on PUBLIC WORD: the teller's side is the faction the hearer's own memory gives them; if none is known, it changes nothing. The code already has that reading. | card exists; clause is new |
| 2 | Removing the two unused ages left a table of one row in which every weight is 1. It changes nothing. | Card ERA TURNS deletes it. Its file list must gain the table, its loader, the court code that reads it and one test. | new |

Already carried by cards, so nothing to add: a creed rewritten with no one told (expected from SWITCHES); a lost
argument pulling the loser round (ARGUMENT); no act able to make or repeal a law (LAWS); rumour barely passing a
second person (TELLING); endings that nothing acts on (ENDING); the town-divide figure that no character reads
(DISPUTATION, HELD SHUT).

**By your five lenses.**

- **Logic:** the main loop closes. Dead ends: the one-row table (change 2) and the endings (planned).
- **Ownership:** trust is decided in two places from different inputs (creed when news lands; rank, regard and past
  accuracy when it is used). PUBLIC WORD changes only the first. "Regime" still names two wrong things in code: card
  ERA TURNS deletes one, and the other is a setting's name.
- **Direction:** truth leaks into belief (change 1 and the question above). Changes pass down the ladder of places far
  better than up.
- **Expectations and precedent:** change 1 and the question. Hearths and communities carry housing but nothing of the
  era, which the plan leaves out.
- **Sequence:** the season order holds.

## Corrections to the maps

| Section | It says | Now |
|---|---|---|
| 7.4 | no card for the era is built | dead rows removed; divided towns and public stands are built |
| 6.6 | two other ages are written | deleted |
| 6.7 | only the Church's stand can be read | the Restoration has one too (its wording is an assumption held for you) |
| 6.3, 6.4 | courts barely sit | unmeasured since courts were rebuilt; a matter can now be held over; a judge still never adjourns by choice |
| 2.2 | an offer of terms is drawn | making one is; the answer to it now needs no luck |
| 7.2 | nothing done in a stretch is answered until the next | except agreeing to meet |
| 7.4 rung table | a province carries strife and story | true as a reading from who holds the territories; no province is built as a place |
| all run counts | | taken before the new cards |

The maps also sit in `engine/season/`, where prose is meant for run reports and case briefs. No check stops it.

## How to use the maps to organize development

**Recommended: keep the maps' questions, not the map as a living document.**

1. **Now.** At each of the plan's four points you are already owed each chain told in sentences. Ask that each one
   also say where it stops and what structure it changed. That is the map, redrawn from play.
2. **In the next plan.** Each card answers, for the structure it touches: what does it permit or forbid, and what in
   play can change it? "Nothing" is allowed and must say why. No tool, no test, no new document.
3. **One list for you at the next plan:** ranks and ladders, court rules and the turmoil figure. Nothing in play
   changes the first two, and the third changes nothing. Each is left fixed, made changeable or removed.
4. **The map file** moves beside this critique as a dated snapshot and is deleted when the plan closes. It gets no row
   in `CURRENT.md` and nothing reads it. If no reader has opened it by the next batch close, it is deleted then.

**Not recommended.**

- *Delete the maps now:* a close second. They lose only if someone uses them before the plan closes.
- *Generate them from the rule files:* a new tool serving only this repository's process, and it could not show what
  actually happens in play. A reader needing a structural fact can query the files that already exist.
- *Keep them as a living index:* their merit is that they are your only whole picture. The page at each point gives
  you that without upkeep, and a maintained copy was out of date within a day.
- *Do nothing:* loses change 1.

Not checked: no season was run for this critique, so nothing here says how often anything happens.
