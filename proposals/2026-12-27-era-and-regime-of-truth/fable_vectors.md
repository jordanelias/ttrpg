# Vectors, layers and transformers for Valoria: the adjudication

27 December 2026. Code read at origin/main `fa6600258`; nothing changed, nothing run by me. Counts and timings come from the decision extract, the narrative report and notes in the code. Revised once after an independent critic, whose points I checked.

## Verdict

**Adopt a named part; do not train a transformer now.**

| piece | verdict | why |
|---|---|---|
| Things represented as vectors (short lists of named numbers) | **Yes** | The game already does it for pursuits; the director's measure of an era needs it for tenets |
| Weights set by hand, each named | **Yes** | The kind a player can be given a reason for |
| A pass up the rungs and back down, each season | **Yes, as plain arithmetic** | It is the missing upward flow. What it may add up is choice 1 |
| Attention | **The idea yes, set by hand; the training no** | Ranking a person's memories and earlier acts by shared tenet, person and place is how events get connected |
| Weights learned from examples | **Not yet** | No examples a person has approved as good exist |
| A trained transformer | **No** | It cannot give reasons, has no approved examples, and must be retrained at every rule change |

**To the later question** ("if we can translate … into vectors then surely we can better dynamically weight probabilities of everything and harness narrative?"): **better weighting, yes; better narrative, only once events carry content; "everything", no.** Vectors give unlike events a common measure. But the runs failed for want of content (news does not reach the injured, nothing calls for an answer, speech has no words), and a vector made from a blank is a blank. And the dice are outside "everything" by ruling.

## 1. What is ruled

- **ED-IN-0352 (8 November):** a layered system "both bottom-up granular and top-down holistic with handshakes"; weighting decisions is permitted; **(3)** "no obstacle, target number, probability, pool or draw is touched"; **(4)** a weight inside a person's choice breaks the second axiom as worded and is built only on a change the director orders, after a test of the bias idea. That test, on against off, was never built.
- **Exceptions to (3): two on the record, not one.** The unopposed entry onto held land (12 November), and ED-IN-0408 (1), a court reading the era's conditions.
- **The second axiom (AX-2):** "A person decides from what they hold, and what they hold may be false. There is no view of world truth available inside a decision — not capped, not filtered: **absent.**" The director on it: "I am okay with breaking this axiom under the notion that there is a split between what the character [is] aware that they are choosing based on their knowledge and a mechanism whereby era regime and strife all condition the characters contextual field of decisions".
- **A rule on adding up (the ratified architecture, part 22.4):** "No resolver-side Query may aggregate per-person tallies across holders." One exception exists, for grievance, and "No second such Query exists." **This conflicts with any era measure that counts what each person privately holds.** Whether a conviction is a "tally" is arguable. Section 8 takes the cautious reading.
- **27 December:** curating chooses what is noticed, what it is taken to be, who must answer and what is remembered, "while events still come from what characters do and the dice are left alone".

Everything below is my proposal.

## 2. What already runs

- **Vectors:** the chooser scores each option as six named terms; one multiplies a person's seven named leanings against a 180-cell table of verbs. It is tiny beside liking and dislike (average 0.07 against 1.58); more vectors do not fix that, relative sizes do.
- **Curating by noticing, in a first form:** a stake in a trouble reorders a person's questions. The code's own note: two seasons identical on three seeds; over four, one seed gained 24 events. Little effect.
- **The strongest lever: the occasion to act.** A named reason to answer (a vacancy, a writ, a challenge) is the largest term after liking and decided 45 of those 227 choices. It is how "who must answer" is done.
- **Readings of legibility** (`harness/arc.py`, `storybar.py`). Nobody has compared them with the director's own judgment of a good story.

**What is new:** tenets as the subject; events marked by tenet; the adding-up; and occasions and links drawn from tenets.

## 3. "Number of rungs + 2"

| reading | fits? |
|---|---|
| Ten stacked transformer layers. A transformer's layers are not levels of a hierarchy; each looks at everything at once | No |
| Ten levels of summary: the record of events below the person, the eight rungs, the era's reading above the realm | **Yes** |

Right as a count of **levels**. The steps are about double, since the pass goes up and comes back down. Research on this shape says each step "can be implemented with functions other than neural networks" ([Battaglia and others, 2018](https://ar5iv.arxiv.org/html/1806.01261)). The five scales are not layers; they are five readings at every level.

## 4. Attention, kept by hand

In a transformer, attention is a learned table of how much each item looks at each other. Learned, it is a doubtful account of why: one study found it "frequently uncorrelated" with what mattered ([Jain and Wallace](https://arxiv.org/abs/1902.10186v3)); a reply disputes how far that goes ([Wiegreffe and Pinter](https://arxiv.org/pdf/1908.04626)).

By hand it is what the director confirmed era and regime do: connect events. When news reaches a person, rank what they remember and have done by shared tenet, person and place. A forbidden rite here and a closed guild there become one cause, with a stated reason.

## 5. A learned version: what it needs and imitates

- **Examples:** the game's own choices. About 77,000 scored options a season, but only 227 rankings had two or more options. No human play; no run a person has approved.
- **What they teach:** to copy today's sum and its dice, faults included.
- **A language model, used outside the game, can help without learning anything into it:** drafting the table of which event bears on which tenet for a person to approve, and grading runs for readability. Reasons stay readable because the approved table is what ships.
- **Cost of any search or training by trial:** a twelve-season run takes 14 minutes to 3 hours (70 seconds to 15 minutes a season). A thousand runs is **about 10 days to 4 months** on one machine. This applies equally to a machine searching named numbers.

## 6. Practical tests

| test | named vectors, hand weights, computed pass | small frozen trained model |
|---|---|---|
| Telling player and director why | Every figure traces to a named tenet and listed events | No dependable account |
| Same seed, same world | Yes | **Possible**, if built with whole numbers or additions in a fixed order, as the game's own math file requires. Off-the-shelf engines do vary across machines ([NeurIPS 2023](https://papers.neurips.cc/paper_files/paper/2023/file/af076c3bdbf935b81d808e37c5ede463-Paper-Conference.pdf)) |
| Godot | Ordinary arithmetic | Possible written out as arithmetic; ready-made routes are "experimental" ([Godot RL Agents](https://huggingface.co/learn/deep-rl-course/unitbonus3/godotrl)) |
| Upkeep | A wrong number is found and changed | A fault, a new verb or a new rule each mean retraining; there is no campaign-level balance instrument to judge the result |

So the case against rests on **reasons, approved examples and upkeep**, not on seeds or Godot.

## 7. Snowballing and sameness

What is noticed gets acted on, which makes more events about it, which get noticed more. Positive feedback is "whenever one useful achievement makes subsequent achievements easier" ([Adams](https://gamedeveloper.com/design/designer-s-notebook-positive-feedback)); the counters listed there are a drawback on success, a cap, and chance. The runs already show sameness: the Duke seizes the same town on day 1 on all three seeds.

- **Weight by contest, not size.** The director's ruling does this: contest peaks at an even split and falls as one side wins, so attention fades as a tenet settles.
- **A ceiling on every curated weight**; none removes an option.
- **Keep the draw**, and separate lines for opening and closing.
- **Watch the empty stage:** a tenet "closing" because dissenters died unreplaced is a fake.

## 8. "Probabilities of everything"

| what could be weighted | status |
|---|---|
| What reaches a person, which question comes first, how news is read, who gets the occasion to answer | **Allowed now** |
| A weight inside the choice, from something the person does not hold | **Held**: breaks the second axiom as worded; the director is willing, by their order, after the on-against-off test |
| The odds of an outcome | **Barred**, but for the two exceptions |

**What the pass adds up, cautiously:** what is public. The positions institutions apply, the creeds of bodies of townspeople, and acts done in the open. Not what named persons privately hold.

## 9. The smallest thing, and what would justify more

1. Each event is marked, from an approved table, with the tenet it bears on and which way. Who did it and to whom is read from the act that caused it, as now: the ratified architecture deliberately keeps those off the event record, and this leaves that alone.
2. Institutions and bodies of townspeople hold a position on each tenet, or none.
3. Each season the pass goes up the ten levels and down. Coming down it gives **occasions** first (this office must answer this), then links, readings and what is kept.
4. Every weight hand-set, named, capped.

It depends on the active plan's work on news, aftermath, readable words and naming a court.

**First step, before building:** the director reads a handful of runs and says which read well. Compare with the existing readings. If they disagree, mend the readings.

**The test, fixed in advance.** Same seeds, twelve seasons, three arms: off; on; on with the tenet marks shuffled among events (the strife harness already has a shuffle of this kind). Named beforehand: the share of acts answering another's act (now 0 to 36 %), the share of seizures, deaths and rulings that set off a later act (seizures: 1 of 20), and troubles concluded. Each must rise by more than ordinary seeds differ from each other, and the true marks must beat the shuffled ones. If the shuffled arm does as well, tenets are doing nothing and I am wrong about this design.

**Going further, in order:**
- *A weight inside the choice:* the test fails with content repaired. Hand-set; the director's order.
- *Numbers found by machine search:* once the readings are agreed. The same named numbers, shipped fixed.
- *A small learned model:* only if it beats the tuned named numbers on the agreed readings, on seeds it never saw, by a margin the director sees in the stories, and can still say why. If it does, I am wrong about learning.

## 10. Choices for the director

**Choice 1 is now ruled** (27 December, "Public and carried"): public things only. Choice 2 is open.

1. **What the era may add up.** *Public things only* (institutions, townspeople's creeds, open acts): within the existing rule; a secret conviction moves the era only once acted on; secrecy stays whole. *Also what each named person privately holds:* closer to "how divided are we", and a quiet change of heart at court moves the era at once; it needs a second exception to the adding-up rule, by the director's order. **I recommend the first.**
2. **How "a good story" is agreed.** *The director reads about five runs first and the readings are checked against that judgment:* some days of reading; every later test and any machine tuning then rests on their taste. *Or accept the existing readings as they stand:* the test can start at once, and may reward what counts well and reads badly. **I recommend the first.**

## Not verified

- Counts and timings; no runs of my own.
- That the court exception operates in play (ledger read only).
- What `arc.py` and `storybar.py` measure in detail (I confirmed they exist, not their worth).
- Whether townspeople rows can carry positions without other changes; whether hearth, community and province hold enough to add up.
- The Godot route, read from documentation, untested.
