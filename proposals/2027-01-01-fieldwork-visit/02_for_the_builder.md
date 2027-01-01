# The visit and the conversation: for the builder

## Status: with `01_the_visit_and_the_conversation.md`: approved as to its two choices (`ED-FI-0060`, `ED-FI-0061`), NOT BUILT. Reference: what the design reuses, cuts and adds, and what it rests on.

Code read at `main` 213115d1d (rulings at 0f172337). "Read" means by reading; "ran" means executed.

## 1. Reused, cut, new

| part | reused as it is | cut or changed | new |
|---|---|---|---|
| Places | `venues.yaml`, `venues/*.yaml`, `boot/realm.py`; who may enter, `world_q.admits_audience` | nothing: moving inside one town takes no day already (`ED-IN-0630`, on `main` by #1132) | nothing |
| Who is where | `world_q.place_of` | during a visit it is read at a part of the day | three usual places a person, by part of the day; absent means home |
| The visit | `verb_table.yaml: reach` and its `scene` mark; "a day about the place" in `decision/choose.py::pack_scenes` | one scene and one day, holding any number of conversations in one town, where a day about the place holds three small things (`interactions_per_scene`) | the visit itself as a thing chosen; a played person is asked for each next step while the day is carried out, by a callback like `proceed`'s `deciders`; the night |
| Meeting | `world_q.stand_together` for whose day may be asked; `loop/deliberate.py::_settle_approaches`; rank by `ED-SC-0099` | consent is asked of those above you. The one visited is occupied while the talk lasts (A-63) and the higher office is heard first (A-64); their day is not used up, since everyone in town is met in passing | an agreed meeting puts both in one place, so the `with` condition holds |
| Matters each would raise | memory with its source; `questions_for`'s ordering; `person_q.dossier` | nothing | a query over the two memories, never stored |
| Ask | the Event `interview.asked`, so that being asked is remembered | `interview` loses its draw (`ED-IN-0615`) and is answered in the sitting, not by a later `tell` | the six answers, scored by the chooser's existing terms |
| Tell, lie, show | `tell`, `lie`, `give` of a paper, and what each leaves in memory | no draw on speech (settled by the coordinator under `ED-IN-0615`, 2027-01-01); belief is the hearer's | nothing |
| Offer | `covenant`, `commit`, `tie`, `oblige`, `give` | inside a visit they use no meeting of their own (`ED-FI-0059`) | nothing |
| Press | `proceeding.proceed` with its moves, callbacks and turn count | once in a visit, once in all, part of its one scene (`ED-FI-0060`); `argue` itself, which also covers rallies and letters, keeps its price | its own `arrangements.yaml` row, six turns. What landed is read from the sitting's `tracks` and becomes one term of the answer, chosen again by the chooser. **Not** the `conversation` row with `close: consent`: there, giving way is itself the decision (`proceeding.py:769-770`) and a sitting nobody yields is an impasse with no margin (`sigma.py:2704`) |
| Word within the day | telling, and who holds what (`told` claims keep their teller) | nothing | when the day is moved on, each person who heard the visitor may tell the one person it most concerns; at most one each, chosen by the chooser |
| Hints | `proceeding.accuracy` (the one ladder of a reading) and `person_q.contradicts` | nothing | section 4 |
| Kept back | `Claim` | nothing | one mark on a memory or a belief, `kept`, and who it shields. Nothing says what opens it |
| Past deeds | papers at a place and seeded memories (`data/claims_seed.py`); `epistemic.trail_of` | nothing | a seeded deed, written to the log as the world is made. Today's rows put a memory in a holder's head with no deed behind it |
| Business still going on | the acts that exist (taking goods, giving, moving them, `covert_kinds`) | nothing | the person goes on choosing it each stretch while it serves them. `transfer` lets a person move goods out of the store where they live (read, not run), which is the barge; it is not among `covert_kinds`, so today it leaves no trail. **The first build owns that**: goods moved in secret have to leave a trail. Being paid for it is **not checked** |
| Moments | acts between two people of a town in one stretch (18 days) | their day within the stretch may be moved to the day of the visit; what they do is not touched, and a day is moved only where nothing that depends on it changes order | the choice of which one a visitor walks in on: the chronicle's, if it is to orchestrate (`ED-WR-0133`) |
| Traces | `trail_of` finds who did a hidden deed; papers can lie at a place | nothing | what a deed leaves that is no paper and no person: a count that does not match, a mark on goods. One row a kind of deed, read when someone looks |
| Posts | `callers_heard_at` | nothing | later: an audience is the same sitting opened by the caller; a council lets each present speak once. It is not the parliamentary debate (`ED-IN-0625`) |
| Telling | `telling.yaml`, `act_render.Words` | nothing | sentence frames by matter, answer, tie and place; the rule in section 3 |
| Notes | `play_surface.board`, `dossier` | nothing | grouped by matter; refusals; people named and not met |

**With no player:** one exchange a side, and the full sitting only when a played person is in it or comes in on it. That bounds the work: a full sitting for everyone would leave about 3.5 thousandths of a second a turn inside the allowance (the critic's arithmetic, not a measurement). **Measure this first.**

**Left out of the first build:** inner voices of your own. Jordan's "Filters speak as named voices" was about the other person's reasons for answering as they did; section 7's rule, that a refusal shows what stopped them, serves that, and answers the short "why they responded" line that `ED-FI-0004` asks for.

## 2. What was run

- **Six turns a side and not three.** 400 sittings between two even people: at three turns 240 ran out of turns; at six, 93 (207 gave way, 100 had nothing more to say), inside the plan's bar of a third.
- **Tiredness carried from one argument to the next changes almost nothing** at today's settings, so it is not carried.
- **Acts that fail because the two are not together:** `harness/interactions.run(seed, 1)`, seeds 0, 1, 2: 137, 111, 131. In 24, 33 and 39 of them both were in one town at the season's end (not read on the day itself).
- **Answers:** seed 0: 1 `interview.asked`, 34 `interview.refused`, 16 `interview.declined`; 296 `news.told`, 283 `news.untold`.

## 3. Making the telling

A line has up to three parts, each read from the game: the matter; how it went (the answer chosen, or what was offered); one detail. The detail is the first that applies:

1. for a refusal, what stopped them, if it stands in the room (a listener, a superior), otherwise what they turned to: the next matter of their own, or the trade of the place;
2. for "not here", the other place and time;
3. what stands between the two (a debt, a kindness, a quarrel);
4. a gesture from the written stock, chosen by patience, regard and how welcome the question was;
5. none.

A lie or a half-answer draws its detail from 3 to 5 only, as a true answer does, so the telling cannot give it away. A hint is a separate line, added for the one who got it. A frame used in the last few turns is passed over.

## 4. Hints (`ED-FI-0061`)

**What exists, and whether it serves.** Attunement is `attr.social.attunement`; Reason is `attr.mind.acuity`.

- **`JudgeView.tells` does not serve** (`proceeding.py::_judge_view`). Its insincerity is above zero only when the speaker believes the opposite of what they argue, with no error in it: in a conversation it would be a lie detector. It is also a number, made only for a judge at the close.
- **`read_sign` does not serve either.** It can be wrong, but by guessing: at the middle of the scale it would call about one easy, honest answer in four uneasy.
- **`accuracy` serves as it is.** Run over the scale with its shipped settings, the mean is 0.09, 0.19, 0.32, 0.50, 0.68, 0.82 and 0.91 for 1 to 7.

**Attunement.** First a true thing about the speaker: how uneasy they are on this matter, 0 to 1, the largest of: a kept memory on it; a lie, less where lying comes easily to them; fear of someone in hearing; dread of the matter itself. Not stored; read when they answer. The chance of a hint is `accuracy(Attunement)` times that. Nobody at ease ever draws one, and honest people who are not at ease do.

**Reason.** First a true thing about the two accounts: the answer `contradicts` a claim in the hearer's own memory, told or seen; or the hearer holds a claim on the same matter that the answer passes over. The chance is the same ladder read on Reason. Never from what the hearer does not hold. Today's caught-liar reading (`world_q.contradicted_tellers`) needs the hearer to have seen for themselves; this one also sets one person's word against another's, which `contradicts` allows.

**The draw.** One each, on a key of hearer, speaker, matter and visit, so that asking again gives the same result. The answer itself has no draw (`ED-IN-0615`: this is a thing noticed or not, and not anybody's decision).

**For anyone who gets one:** that claim is weighed less in their own memory, not their regard for the teller, and "who else would know" joins what they would raise. A second account or a sighting settles it, by the reading that exists. An informant's keeper doubts a report by the same rule.

## 5. What the cast still needs

Three usual places for each person; which memories and beliefs are kept and whom they shield (the coordinator has listed the ten beliefs); each city's past deeds as rows, with doer, place, time and trace; what is still going on, as an act somebody keeps choosing. "Would speak if" lines are for checking the result against, never for the game to read: a written key is a script.

## 6. The plan's cards it touches

- **HAVE IT OUT** (part 11, section 3) changes as follows.
  - **Part 1.** Now: a refusal reopens that matter once in the season "at the price of a scene". Becomes: once in the season, by pressing it inside a visit, at no price beyond the visit's own scene, and only as that visit's one press. To ride over and have a matter out is to make a visit.
  - **Part 2.** Now: "the sitting an argument already opens, at six turns a side". Becomes: pressing's own `arrangements.yaml` row, six turns a side. `turns` on the `conversation` row stays as it is, since `tell` and `argue` share that row.
  - **Part 3** (what each then does about it) stands.
  - **Owns:** pressing's own row in place of `turns`; `loop/deliberate.py::_closed_by_refusal` and WAITING's list stay its. **Waits for:** the visit. **Wrong if:** its five tests stand.
- **TELLING** (part 4) and **MATTERS** (part 9): being amended by the coordinator for the roll on speech and for deeds behind secrets.
- **INQUIRY** (part 4) owns papers lying about and the trail. **LEVERAGE** (part 9): naming a fear or a held secret is an offer, or a ground in pressing.
- **PAGE** and the action lists: ask, tell, lie, show, give, tie, agree terms, argue and question happen inside a conversation and leave the general list.

## 7. Informants: the one rule both use

Every faction may keep informants (`ED-FA-0133`; their design is the three rulers session's). An informant who reports and a townsperson who is asked answer **by the same rule, and it should be written once**:

> *Given one matter a person holds in memory, and who is asking, they choose among: tell it, with how they know it; tell part; lie; refuse; "not here"; or say they do not know. The choice weighs what the truth would cost them and those they shield, what they think of the asker, what they owe or are paid, who can hear, whether lying is against their nature, and what the asker already seems to know.*

So an informant knows only what is in their own memory, may be wrong, may keep something back from the one who pays them, and the one who pays is not told that they did, though they may get a hint (section 4). Being paid is one more weight in the choice and never a guarantee. What is the informants' own: how they are found, kept, paid for, and caught.

## 8. Rulings it rests on

`ED-FI-0057` to `0061`, `ED-WR-0129` to `0133`, `ED-IN-0516`, `0577`, `0600`, `0614`, `0615`, `0626`, `0629`, `0630`, `ED-FA-0133`, `ED-SC-0099`, `ED-SC-0104` (its prices stand outside a visit), `ED-FA-0109` to `0111`; A-63, A-64, A-81 (`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`); `proposals/2026-08-18-fieldwork-architecture-and-nonadversarial-play.md`, section 13.3.

## 9. What was taken from other games

Pages were read through a summarising reader except where noted.

| taken | from |
|---|---|
| Walking is free; a failed try reopens when something has changed | Disco Elysium: <https://discoelysium.wiki.gg/wiki/Time>, <https://discoelysium.wiki.gg/wiki/Skills> |
| The day moves on and cannot be taken back; whom you see, and when, matters; no true culprit named | Pentiment: <https://www.gamedeveloper.com/design/making-pentiment-s-most-macabre-murder-mysteries>, <https://pentiment.fandom.com/wiki/Dialogue_system> (meals from a search excerpt) |
| Place, then person, then talk or show; a visible refusal that the right thing opens. Changed: several things may open it | Ace Attorney: <https://aceattorney.fandom.com/wiki/Investigation>, <https://aceattorney.fandom.com/wiki/Psyche-Lock> |
| Subjects from what each holds; lies stored as sayings and undone by a second source; losing accounts kept beside held ones | Talk of the Town (Ryan and others, 2015; read as text): <https://jamesryan.computer/papers/2015_ryan_toward_characters_who_observe_tell_misremember_and_lie.pdf> |
| The other person changes the subject | Emily Short: <https://www.gamedeveloper.com/game-platforms/analysis-conversation-design-in-games> |
| A social reaction is shown even where its reason is not | Versu: <https://versu.com/about/how-versu-works/>, <https://www.cs.uky.edu/~sgware/reading/papers/evans2014versu.pdf> |
| Go to anyone you can name | Sherlock Holmes Consulting Detective: <https://officialgamerules.org/game-rules/sherlock-holmes-consulting-detective/> |
| Act on your belief at any time, never graded | Paradise Killer: <https://en.wikipedia.org/wiki/Paradise_Killer> |
| The same words as truth or as a lie | Planescape: Torment: <https://en.wikipedia.org/wiki/Planescape:_Torment> (the lie lines from a search excerpt) |

| Places as a menu and not a map; night as a different set of things to do; standing kept town by town | Darklands: <https://crpgaddict.blogspot.com/2019/05/game-329-darklands-1992.html>, <https://crpgaddict.blogspot.com/2019/06/darklands-von-eschenbachs-represent.html> |
| Talk cannot be taken back but can be reread; a wrong conclusion is acted on and the story goes on | Lacuna: <https://www.thegamer.com/lacuna-game-beginner-tips/>, <https://vulgarknight.com/lacuna-review/> |
| A warning: choices that change the reply and nothing else are what reviewers held against it | Tails Noir: <https://www.rpgfan.com/review/backbone/> |

| Choose the fact first, by what has just changed and what this person is taken up with; leave out what is already known | Heaven's Vault: <https://gamedeveloper.com/business/ideas-and-dynamic-conversation-in-heaven-s-vault> |
| People move through a day, remember what they saw and compare notes while you are elsewhere | Overboard!: <https://gamedeveloper.com/design/how-get-away-murder-overboard> |
| One or two sentences and one particular | 80 Days: <https://if50.substack.com/p/2014-80-days> |
| You choose which of two accounts goes up, and authority acts on it | Orwell: <https://www.honestgamers.com/13253/pc/orwell/review.html> |
| People come to a ruler; promises are remembered | Suzerain: <https://en.wikipedia.org/wiki/Suzerain_(video_game)> (little found beyond this) |
| The simulation makes the situation and the player finds the story in it | RimWorld: <https://gamedeveloper.com/design/the-simulation-dream>; Dwarf Fortress: <https://dwarffortresswiki.org/index.php/Legends> |
| A warning: a line whose subject has no tie to events ("chatted about aspen trees") | RimWorld, a player's log: <https://gist.github.com/ubergarm/fbf7594524d96f824e6572d1ce7db517> |

**Left out on purpose:** trying every command until one works (Famicom Detective Club, Snatcher); being thrown out for one wrong question (Hotel Dusk); typed free speech (Façade); random lies (Talk of the Town); hidden flags that a remark was remembered (Pentiment).
