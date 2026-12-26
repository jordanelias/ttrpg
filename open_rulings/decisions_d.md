# Decisions, letter D: the season, word and the player's seat

Decided 26 December 2026 on Jordan's delegation ("For open rulings, have Opus run premise check, refer to precedents and research, and
scan overall videogame trajectory and previous rulings in order to decide best approach"). Each stands until Jordan reverses it. None
overturns anything Jordan has ruled; where an answer changes a rule that was only "approved for now", that is said.

**What was run.** The version of the game decided on is `main` at `303638db`, which holds the ninety-day season, petitions, marching, the
food ruling and the player's seat. "World 0, 1, 2" are the realm built from starting seeds 0, 1 and 2. Trials were made in scratch copies
and thrown away; nothing here ships code. Times are processor time on this container.

**How to read an id.** `R` numbers are Jordan's rulings on time (ledger rows `ED-IN-0518` and `ED-IN-0560`). `A-` numbers are Jordan's
answers of November (`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`). `X`, `C`, `O` and `M.D` numbers are
calls made by the planning sessions of 24 December, not by Jordan, and may be changed
(`proposals/2026-12-24-coordination/10_decisions.md`, `11_time.md`, `14_days_design.md`). "#813" is the pull request that brought in the
ninety-day season.

## The decisions in one table

| # | question | decision | sure? |
|---|---|---|---|
| 1 | A word in passing to an office holder | You may speak in passing to anyone who does not stand above you. Someone whose office outranks yours must be asked for a meeting. | high |

---

## 1. A word in passing to an office holder

**The question.** Two people are in the same town. May one simply speak to the other in the street, or must they ask for a meeting, which
costs one of their five for the season and may be refused?

**Today.** Anyone you have heard holds an office, of any rank, can be reached only by asking for a meeting
(`queries/world_q.py`, `reach_query` and `officers_heard_of`). Of the 46 named people, 33 hold an office. Counting every pair of named
people who stand in one town when the game opens, one can speak to the other in passing in 61 cases of 204 (the same in worlds 0, 1 and 2).
The King cannot have a word with his own steward in his own hall without spending one of five meetings.

**What was already ruled.**
- Jordan was asked "Is a slot spent on anything you do in person, alone or with someone, however minor, with no days at all?" and answered
  "no" (`proposals/2026-12-23-season-time-model_part2.md`, section 8, item 14). So a minor word costs no meeting.
- That an office holder is reached "only as a caller" was a planning session's call (`X8`), marked as its own and put to Jordan as a
  question, with the default built meanwhile (`14_days_design.md`, "For Jordan"). #813 calls it "approved for now".
- `A-64`: a visitor's rung of office decides who is seen sooner, and Jordan wants "situations where someone is trying to petition but can't
  get through to person". So the great must be hard to reach for those beneath them. That is a statement about rank between two people.

**The options.**

| option | best case | against it |
|---|---|---|
| Keep it: every office holder needs a meeting | Simple to say. News among the great is slow and precious. | It taxes most conversation between characters. It runs against "no" above. It cut news passed on from 110, 111 and 150 tellings a season to 60, 49 and 44 (#813's own count). |
| Only offices of a whole territory and above need a meeting (the lighter rule #813 offered) | Small officers can be spoken to. | **It changes almost nothing.** 31 of the 33 office holders are of that rank or higher, so the free pairs go from 61 to 65 of 204. |
| Only someone who stands above you needs a meeting | Matches `A-64`, and how a hall works: a lord speaks to whom they like; a petitioner waits. Free pairs go from 61 to 145 of 204. | One more thing to know about someone: do they outrank you. A player can see that at a glance from their titles. |
| Anyone may be spoken to | Most talk. | The King's ear costs nothing, so `A-64` is lost. |

**What the trial showed.** The third option, run for one season against today's rule:

| | news passed on, today | with the rule | meetings held, today | with the rule |
|---|---|---|---|---|
| world 0 | 62 | 103 | 247 | 250 |
| world 1 | 47 | 111 | 246 | 244 |

Talk roughly doubles and nobody gives up a meeting for it, so passing words fill idle days and do not replace the meetings that matter.
The season cost 119 seconds against 117 to compute in world 0.

**Precedent in the game.** An order "goes to someone under you" (`R13`), and a letter to a superior is a petition and not an order (`A-22`).
Rank between two people already decides how one may address the other. This is the same rule for speech.

**The decision.** *You can have a word in passing with anyone who does not stand above you. Someone whose office outranks yours has to be
asked for a meeting, and may say no or put you off.*

**What it changes, in the least code.** One function, `officers_heard_of`: it returns only those whose highest office you have heard of ranks
above your own highest, by the ladder of places the game already has. No new setting, nothing to tune. It goes on resting on what the speaker
has heard, so you can still mistake somebody's rank. Equals may speak freely; a person with no office stands below every office.

**Depends on.** Nothing. It makes slightly more to compute (question 11).

**What would prove it wrong.** Over two seasons in worlds 0 to 2: the average number of meetings held by office holders falls by more than a
tenth; or someone with no office gets a word with a duke without asking; or the news passed on is no more than today's.

**How sure.** High that rank between two people is the right test, since the alternative on offer does nothing. It does not cure a separate
fault the audit found: most tellings carry what the hearer already knew.

