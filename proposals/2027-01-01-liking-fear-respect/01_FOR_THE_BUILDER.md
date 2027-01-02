# Liking, fear and respect: for the builder

## Status: APPROVED by Jordan, 2027-01-01 (`ED-FA-0172`: fear gets less, and later, than liking or respect, which changes 08's rule). Lane FA (reaches every lane in which a person chooses). Landing 1, orders, is built (`person_q.fear`, `person_q.respect`, `choose.order_weighed`); its numbers live in `rosters.yaml: fear_and_respect`, and where this page and the code differ the code stands. The rest is not built, nor is the scale from dutiful to self-willed (`ED-IN-0618` (4)). Reference under `CLAUDE.md` §0.05. Answers `ED-FA-0144` to `0149`; carries out `ED-IN-0620` (`../2026-12-30-character-feeling/08_to_obey.md`, "08" here). Mended once after one critic (section 10). **The mended figures have had no second reader.**

**Every number is an assumption for Jordan to correct.** Paths are under `engine/season/` unless they say otherwise. `pq` is `queries/person_q.py`, `choose` is `decision/choose.py`, `wq` is `queries/world_q.py`, `gate` is `state/gate.py`. "W1 s3" is world 1 after three seasons.

## 0. The whole of it

1. Two readings beside `regard` in `pq`: **`fear(p, x)`**, never below 0, and **`respect(p, x)`**, which can go below 0 (contempt). Both are worked out when asked from `p`'s memory and beliefs. Nothing is stored.
2. **One join in choosing:** 08's rule for answering an order. Fear *is* its "what refusing would cost". Demands and requests follow the same rule.
3. **One join in talk:** the conversations session's `feeling_toward` returns three feelings, not one.
4. What somebody *believes* another feels is one claim that a meeting leaves, read by Attunement.

The unit is the step of feeling: a post is 10, a town one governs 7 (the war session's price, 1 January 2027: a part of one's rule, where a post is the whole), an oath 3. It belongs in `theirs_worth` (rosters.yaml), beside kin and post.

## 1. What each feeling is

**Liking** is `regard` (pq:2176), unchanged.

### Fear: what it would cost to cross them

> fear = the worst they could do to me × how likely they are to do it × my Will × their Presence

**The worst** is the largest of these, at the prices `harm_grades` × `own_worth` already set (pq `_harms`, :409):

| what | steps | while |
|---|---|---|
| my post | 10 | they hold a seat that may dismiss me: ask `may_dismiss` (gate:1104) |
| my freedom | 10 | theirs is the nearest seat over my home that stands above me: a commoner's lord, a lord's duke, a duke's King |
| a town I govern | 7 | they lead another power |
| my body | wound 5, capture 10, death 15 | they are known to have done it to somebody, and not in a duel the hurt person accepted (`_duel_hurt`, pq:404) |

**How likely** = (1 + times done) ÷ (4 + times done + times it came to nothing). This is 08's first guess, 1 in 4, worth four sightings.
- A refusal of an order of theirs: punished is "done", let go is "came to nothing". An offer declined (`terms.declined`) is no refusal and never counts.
- The *same thing* done to anybody: a dismissal, where I fear for my post. It says they use that power. An attempt that failed (`revocation.resisted`, `arrest.resisted`, `warrant.ignored`) came to nothing. Other harms do not count.

**My Will**: 1.5 at Will 1, 1 at 4, 0.5 at 7 (`about_mid`). **Their Presence**, once I have met them: from 0.25 at 1, through 1 at 4, to 1.75 at 7.

**The King and the two rulers.** He cannot dismiss either (`may_dismiss` says no in all three worlds; Jordan's ruling of 2026-10-12). He can have them taken: `may_warrant` (gate:1418) says yes in all three. So by the one rule they fear him for their freedom: the Duke 2.5 to 3.8, the Duchess 1.7 to 2.5. 08 calls a duke "very hard to jail in their own seat", and nothing in the game reads that yet. If the rule stopped at one's own land, they would fear him only for a town: 1.8 to 2.6 and 1.2 to 1.8.

### Respect: what is due to their place, and what they have shown

> respect = place + shown + manner

- **Place** = 0.75 for each rung above a town of the highest seat I believe they hold (`seat_rank`, data/rosters.py:2623): lord 0.75, duke or duchess 2.25, King 3. A seat that gives no orders (neither `issue` nor `dispatch`) counts half its rungs: heir, princess and queen 1.5, guild posts 0.75. The head of a power whose reach is the realm counts as the realm: the Confessor, 3.
- **Shown** = 4 × (good marks - bad marks) ÷ (marks + 2). One new table, `deed_shows`:

| mark | kinds of deed |
|---|---|
| good | `argument.won`, `motion.carried`, `field.won`, `duel.fought`, `determine.declared` (gave judgment), `site.built`, `site.restored`, `finding.made`, `plea.granted`, `compliance.given`, `body.tended`, `peace.accepted` |
| bad | `challenge.declined`, `conceal.failed`, `record.forged`, `confidence.broken`, `petition.ignored`, `requisition.taken`, `commitment.ended` (only where it was owed to somebody) |
| bold and wrong: good or bad by the onlooker (section 2) | `tenure.revoked`, `person.died`, `rung.seized`, `riot.put_down` |

- A deed counts once for its kind and each one it touched, whoever it was done for. A harm to *me* is not counted here: liking has it.
- **Manner** = a third of a step for each point of Grace over or under 4, once I have met them.
- **Ability is left out.** It is the skills session's, in `fit_term`. Counting a skill believed at 5 or more as a good mark was tried on main at 381654d0b, where everybody begins by knowing what everybody else is good at: 35 of 46 people then respected the Duchess most on the first day, before anybody had done anything.

### Shared

- **Fading.** Neither fades by the calendar. When memory drops a claim, the feeling moves back toward its first guess. A lord who harms nobody is feared at the first guess for ever, unless refusals are seen to be let go.
- **What goes with the post**: place, and the fear for post, freedom and town, once I believe somebody else holds it. **What stays**: shown, manner, wounds given.
- **Believed dead, not feared** (the coordinator's ruling, 1 January 2027): while `believed_dead` (pq:4150) says so, every part of fear is 0; it returns whole when they are seen or heard to live. Respect stays. Today false rumours are common (after one season 9, 19 and 11 people wrongly believed the living King dead), so landing 1 waits for the session "Lies and rumours that make sense", which makes them rare. The figures on these pages were taken without this rule. With it, respect is unmoved and the King is the person most feared by 10, 9 and 11 people after one season, where it was 19, 20 and 20 (worlds 0 to 2): so many believe him dead.
- **Giver unknown**: the post alone is feared and respected, by its rank.

### The first day

(liking, fear, respect), no past deeds, worlds 0 to 2:

| | of the King | of the Duchess | of the Duke | respect for an ordinary lord |
|---|---|---|---|---|
| King | | -2.6, 1.8, **2.9** | 0.4, 1.8, **2.9** | 0.97 |
| Duchess | -3.0, 1.7 to 2.5, **2.2** | | 0.0, 1.2 to 1.8, **1.7** | 0.56 |
| Duke | 0.0, 2.5 to 3.8, **1.7** | -4.0, 1.8 to 2.6, **1.3** | | 0.44 |

Only the Confessor stands level with them. All of it is place: nobody has seen a deed. One bad mark would cost the Duchess 1.9 with the Duke, more than her 0.9 over an ordinary lord, so if the past gives her one, give her a good one too.

## 2. Character

| what | what it turns | answers that change without it (468, after four seasons) |
|---|---|---|
| **Will** | how much one fears | 12% |
| **hierarchical to equal** | place × (1 - e), shown × (1 + e); e is twice the axis, at most 1 | 4% |
| **deontological to instrumental** | the four bold wrongs only: their mark is four times the axis, at most 1 either way | 3% |
| **their Grace** | manner | 4% |
| **their Presence** | fear | 1% |
| what they were seen to do | likelihood, shown | 17% |

- **Presence** moves half of the fears between people who have met by half a step or more (23 of 45). It changes few answers because only 45 of 144 fears are of somebody met.
- **One deed, three ways.** W1 s4: the Duchess has dismissed an officer. Torvi Heljason, whose post is in her gift, Will 1, *fears* her at 5.4. The Duke, who looks to results, *thinks better* of her for it (+1.0). Yrsa Vossen, who looks to principle, *thinks worse* (-1.1). Across eight such dismissers, a dismissal raises its doer with 4 to 8 of those who know of it, lowers them with 6 to 22, and frightens the 0 to 4 whose own post is at stake.
- Attributes are drawn by world: the Duke's Will is 1, 3 and 4.

## 3. Deciding

### 3.1 An order: 08's rule, part by part

Orders carry their kind and place (`loop/effects_governance.py:69`), not why, nor who is hurt. A harm named in the order still waits.

| 08's part | the feelings in it |
|---|---|
| the deed; the trouble | none |
| liking | once, at most 5 either way |
| what I owe: the largest of oath 3, house up to 3, post under them 2, their land 1 | **place joins the list**, where it is above my own. One obeys upward; to an equal one is only civil |
| what refusing would cost | **is fear** |
| (new) | shown and manner, added |

**Fear gets it later.** With *heart* = everything but fear:

> does it = heart + fear · puts it off = half of heart + fear, only where the heart is half a step or more against it · refuses = 0. The best of the three.

Putting off is in the game: word that the order must wait (`PUT_OFF`, choose:1844; `compliance.deferred`). It works once for each order (:1849) and answers nothing, so the order is asked again. An order stays open three seasons (`record_stages_default` 3 × `record_stage_term` 1). In the saves 20 papers were put off: 15 were later obeyed, 2 refused, 3 not yet answered. Once it can be put off no longer, the choice is to do it or refuse.

**What the build must add:** today word goes back only from somebody willing who *cannot begin* (`wait`). It must become a third answer. **Settled while building, 2027-01-02:** an order put off is asked again the next season, not in its last, for a sitting would be long past; a call to a sitting is asked again when they next choose; and in the last season an order can be answered it can be put off no longer.

| 3 steps of one feeling, nothing else | liked | respected | feared |
|---|---|---|---|
| an errand | does it | does it | puts it off, then does it |
| one that hurts a friend, -4 | refuses | refuses | puts it off, then refuses |

A liked lord and an equally respected one get the same yes or no. They differ in how the feeling is won and lost, and in who is believed.

**What an order will say** (agreed with "Orders that move people", not built). Its paper carries `touches`, the ids the deed is done to, the receiver among them where it costs them something of their own, and the person who gives it. An empty list touches nobody; no key means the paper does not say. The deed weighs the gravest grade of the order's verb in `harm_grades` × how dear each id is to the receiver. **Decided by the coordinator, 1 January 2027, for Jordan to overturn:** raising men from a town is a harm to it at the lightest grade (0.33, as taking goods), except while an enemy army is on its land or before its walls; at most once a year for a town. Not built: one muster draws men from several towns in one act, and its news names the army and never the towns (`_raise`, loop/effects_army.py), so nobody can hold it against anybody. The news must first name each town. Once it does, no yearly cap is needed: a harm counts once for its kind and the one it touched (`_harms`, pq:409), so a townsman's whole resentment of a ruler for musters is 0.33 × 3, one step, however often they come.

### 3.2 Changes to 08

1. Somebody moved only by fear puts an order off. 08 had putting off for anybody within half a step of undecided. **The largest change.**
2. How likely punishment is also counts the same thing done to others, not only refusals punished.
3. Fear is turned by my Will and their Presence. 08 left it unturned.
4. Freedom costs 10, not 8: one price table.
5. Liking is held to 5 either way in an answer.
6. Respect is new in it: place among what is owed, shown and manner beside liking.

Fines, banishment and land are never the worst while post or freedom is at stake. Liking holds no oath today (rosters.yaml:531), so 08's taking it out waits.

### 3.3 Sizes: nothing decides alone

Today liking is counted for and against and doubled, while every other reason that tells two answers apart is 0.05 to 0.6. So put what the act *does* in the same steps.

| reason | steps |
|---|---|
| who the deed hurts | 2 a little, 4 a friend arrested, 10 oneself or kin |
| what is owed; trouble | 0 to 4.2; 1 or 2 |
| liking | up to 5, the worth of oneself. Unbounded it ran from -10 to +14 |
| fear | median 2.5 where there is any, highest 7.5 |
| shown and manner | median 1.1 where there is any, nine in ten under 1.8 |

The same pairs asked four matters of weight 0, -2, -4 and -10 (weights invented, feelings the worlds', after four seasons):

| | orders, 117 pairs | talk, 1,028 pairs |
|---|---|---|
| the pair answers differently by the matter | 100% | 86% |
| answers that change without liking / fear / shown and manner / all three | 29 / 37 / 13 / 47% | 11 / 1 / 10 / 17% |
| liking / fear alone outweighs all the rest | 0 / 2% | 5 / 0% |

Errands: 89% done, 9% put off and then done, 3% put off and then refused. At -4: 34, 26, 32, and 8% refused outright.

### 3.4 A demand

The ask stage of `declare`; `wq.war_stage` stays free of feeling. At the strife session's `stance_term` seam, beside disliking:

> + what I suppose they fear and respect in me - what I fear and respect in them

"Suppose" is the newest reading from a meeting (section 5), else the first guess: the worst I could do ÷ 4, and my place. On the first day the King leans +0.8 toward asking either; the Duke -0.2 to -1.5 and the Duchess +0.1 to -0.7 toward asking the King; the Duke and Duchess +0.1 to +1.1 toward asking each other.

The one asked weighs it by 3.1, with no middle: they yield or are silent. Asked for a town (-7) on the first day, nobody yields one. The Duke comes nearest, to the King (-1.5 to -0.2): a little more fear, or a favour, would do it.

**A yes must cost something first.** On main an `accord` "reads here as all gift" (`terms_worth`, pq): in one trial the accused accepted all five old quarrels opened against them, though they dislike whoever offered. The rulers session has priced it on `claude/v19-rulers-terms` (not merged, not read here): land made over to the maker, and what that does to the aims of one's house. Join the feelings after that lands, in one place: `person_q.offer_weighed(p, who, terms, offer, fx)` (pull request 1207, read; it takes `p` alone, so the seats that stand over `p` must be handed to it for fear), which both the answer and "no, unless you also promise this" read. It also makes a broken promise touch whoever it was owed to, which is the `commitment.ended` mark respect counts (section 1).

### 3.5 Being received

`answer_request` (choose:989), trouble 0, and here place is due from anybody. On the first day the King's dislike turns the Duchess away (-5.3 today); by the rule he receives her (-2.6 + 2.9 + 1.0). She receives him. The Duke turns her away in two worlds and names another day in the third.

### 3.6 Cornered

Where what is asked costs at least **the worst they could do**, giving in saves nothing. Then fear leaves the answer and adds to an act against that person, if one is offered on the same question. Otherwise fear and respect are subtracted from acts against somebody. A matter of -4 corners nobody and one of -10 everybody under a lord. No order can ask that much today, so this waits for a demand that can, and for strife to say which act is offered.

### 3.7 Every step of a choice

| step | fear, respect? |
|---|---|
| what is noticed; which question is taken up | no: a pull on attention would hide the matter itself |
| which acts are offered or barred; lines; luck | no: a feeling is a reason, not a wall |
| pursuits, want, fitness, occasion | no |
| liking's term | the join, for answers; subtracted for acts against somebody |
| duty | place, in the largest-of |

### 3.8 Every place that reads liking

I opened each but `strongest_wrong`, `leaving_term`, `_betrays`, `_hates` and `portents`, which rest on the shared extract.

| | places |
|---|---|
| **all three** | `_toward_arm` for answers (choose:297), `answer_request` (:1007), `_answer_arrest` (:1020; "outnumbered" stays), `what_they_answer` (branch `claude/fieldwork-answer`) |
| **read respect instead** | the `rank` term of `teller_weight` (pq:4904): respect ÷ 4, held to 1 either way |
| **subtract both, later** | conspire, revoke, succeed, motion, open_case, declare. Not fight, accept or march: believed odds carry that danger |
| **leave to liking** | harm and kinship: `own_worth`, `_harms`, `strongest_wrong`, `grievance_against`, `_toward`, `_bond`, `_cares_for`, `bereaved_by`, `fabric_resented`, `aggrieved_at`, `_card_kin_held`. War, as ruled: `war_ground`, `_occasion_grievance`, `entry_ending`. What a holder's deeds are worth, respect being a second count: `legitimacy`, `plot_targets`, `_claim_received`. Skills: `fit_term`. The contest's dice: `tie`, `care`, `bearing`, `_regard_of`, `_residents_regard`, `_favour_of`, `_when_regard_at_least`. Liking is meant: `leaving_term`, `_betrays`, `_hates`, `towns_unvoiced`, `whereabouts_told`, `motion_side`, army morale and return, `forget`, `opinion` |
| **show** | `marker`, `portents` (decision/sheet.py:452, 558): a word for each feeling |

**Counted once:** an oath in liking or in duty (08); place or oath (largest-of); a harm to me in liking; a failed dismissal in fear and not in respect; ability in `fit_term`; `rank` or respect in belief; danger in a fight, by the odds.

### 3.9 Worked choices

"Today" is the doubled liking that leans to obey. "Done" is what the saved world records.

1. **Fear moves somebody.** W0, a real order: the Duke, who can dismiss Ingrid Stenskald, sends them to mend a building. Today -14.8; **done: refused.** Rule: trouble -1.0, liking -5.0, oath 3.0; heart -3.0; fear 4.3. They **put it off** (+2.8), and at the last **do it** (+1.3). *And the Duke himself*, told by the King to attend, W0: today -5.9; **done: refused.** Rule: -1.0 - 3.0 + 3.0 + 0.6 shown; heart -0.4; fear of arrest 2.5. He **goes**. In W2 the same.
2. **Respect over dislike** (the errand is invented). W2 s3: Rikard Solberg and the King: liking -1.1, place 3.0, shown 1.0, trouble -1.0; heart +1.9; fear 3.1. Today -2.2, a refusal; by the rule they **go**. With only the King's land owed they would put it off first.
3. **Neither.** The Duchess, the same order as the Duke, W1. Today -8.7; **done: refused.** Rule: -1.0 - 4.4, and nothing owed, since she no longer takes him for King; fear 0.8. She **refuses**. In W0 and W2, still owing an oath (heart -2.5 and -2.4, fear 1.3 and 1.7), she puts it off, then refuses.
4. **Cornered** (the demand is invented). W0 s3: Aldric Hann, who lives on the Confessor's land: liking -1.3, fear 3.8, respect 2.1. A plot against them is worth +2.6 today, -9.2 under the rule, and +6.0 if they came for Hann's freedom.
5. **A lord dismissed.** W1: the throne passes from the King to his wife Lenneth; he keeps his duchy. The captain of his guard, Theodor Kreutz, fears him exactly as before, 2.9, since he can still dismiss them; respect falls from 3.4 to 1.1 and liking holds at 4.0. The Duke's fear falls from 3.6 to 0 when he hears, and next season he fears Lenneth at 2.9. Across 45 people respect for the fallen King falls from 2.73 to 0.84, liking not at all. *A flaw:* by season three some forget who holds the duchy, and fear him less than they should.
6. **Feared with no post.** W2 s4: Gustav Linder fears Aldric Hann, who wounded an inquisitor and not in a duel: 3.8.

## 4. Over years

| after season | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| respect follows place (correlation) | 1.00 | .84 to .88 | .71 to .79 | .76 to .79 | **.76 to .79** |
| earned respect up / down by half a step, pairs of 2,070 | 0 | 102 to 128 / 51 to 101 | 198 to 227 / 135 to 148 | 230 to 277 / 139 to 191 | 203 to 399 / 169 to 229 |
| the rulers' mean respect for one another, W0 / W1 / W2 | 2.13 | 2.05 / 2.00 / 2.07 | 2.24 / 2.25 / 2.08 | 2.32 / 2.03 / 2.78 | **2.34 / 1.81 / 3.18** |
| pairs in contempt | 0 | 6 to 18 | 56 to 78 | 62 to 130 | 112 to 169 |

- **Respect is still mostly rank after four seasons.** The most respected person is one of the highest placed for 31 to 38 of 46. The rulers' respect for one another lasts; in W1 it dips because one of them lost a throne. Contempt goes on growing.
- **Everyone the same few?** After three and four seasons 7 or 8 people are most feared, and 7 to 12 most respected. In W0 and W2 the King is most feared by 15 to 19 of about 40, since he is lord of the capital and duke of the largest duchy. In W2 31 of 46 respect him most.
- **Ruling by fear alone: not shown.** Ten invented years, forty people, three seeds, each kind of lord a control for the others. Orders done in year ten: by a lord who punishes every refusal 33%, one who does nothing 52%, one who is respected and punishes a third 29%. Leave out the ill will of the punished person's friends and it is 54, 52 and 45%. The answer turns on what was put in. From the rule alone: fear gets things done late, and ends the day the power does.

## 5. Talk

**To be asked for a word is to be asked for something**, in a private talk, a hearing's questions, a debate's asides or a letter.

> heart = what the truth would do to me or mine + 1 for civility + liking + what is owed (place from anybody) + shown and manner
> tells = heart + fear · tells a part = half of heart + fear, where putting off would be · lies = fear - liking - shown and manner (each only above 0) - 1 · will not say = 0

It joins at `feeling_toward` and `what_they_answer`, whose other reasons are about 0.05 until **what the truth would do** is in steps. "A part" is not formed there yet. For a visit, the middle is another day.

| asked by somebody who inspires 3 steps of | the road | a friend's debts, -2 | where a dear friend hides, -6 |
|---|---|---|---|
| liking, or respect | tells | tells | will not say |
| fear | tells | a part | **lies** |
| nothing | tells | will not say | will not say |

- **Pressed** (`whether_they_yield`): the same choice again, with what landed as one more reason. Fear is not added twice, and the contest's dice are untouched.
- **Whom they believe**: the same news is taken at 1.06 of a stranger's from somebody liked at 3, at 1.38 from somebody respected at 3.
- **LEVERAGE**: "sign, or the Confessor hears of it" is worth `fear(listener, Confessor)`.

**What a meeting leaves.** One new kind in `sitting_claims` (rosters.yaml:1249), `feels`, beside `leans`: the speaker as subject; toward whom, and the three feelings *as this person reads them*, as value. Everybody present gets it, as `leans` is given. One is kept for each holder, speaker and person spoken to, the newest replacing the last. `_sitting_claims` (`loop/witness.py`:544) writes it wherever a talk runs as a proceeding (`argue`, `tell`, `lie`, `speak`, a hearing). For a visit, its owner calls the same function.

> read = what was shown + accuracy × (what is felt - what was shown)

Accuracy is `accuracy` (`modules/social_contest/proceeding.py`:804): 0.08 at Attunement 1, 0.5 at 4, 0.92 at 7, with its luck. *Shown*, for respect, is the place due, less a third of a step for each point Grace falls short of the room (`rite.standard`); for liking 0; for fear the first guess. People act on the reading.

**Offence** is for manners alone: where they fall short by more than a step before somebody of more than a lord's place, those present like the speaker one step less while the reading stands. Pairs it touches: none in a plain room, 1 to 3% in a stricter one, 7 to 10% in a solemn one. Contempt read in a face is no offence.

- *Unfelt respect.* W0 s3: Theodor Kreutz, Grace 6, scorns Prince Torben (-1.2) and shows the 1.5 due. Torben (Attunement 2) reads 1.1; the Duke, looking on (6), reads **-0.7**.
- *Respect that offends.* W1 s3: Vidar Haldorsen, Grace 1, respects the Duke at 3.5. In a solemn hall they show 0.6 where 2.25 is due. The Duke (2) reads 1.1 and is offended. The King, looking on (5), reads 2.6.

**How one comes to know Presence and Grace**: by sight. `_term_marks` (epistemic.py:1380) records what a witness sees: descent, a post that shows. It adds one of seven words for bearing and one for manners. Hearsay carries neither.

**No attribute twice.** A played contest already has Presence, Grace, Will and Attunement, so the host passes it fear and respect **without** Will, Presence or manner. Where no dice are thrown they are in the feeling.

*Later, with the conversations session's yes:* a hearing's `awe` and `_standing_term` could read fear and respect in place of rank.

## 6. What the log says

- `score_terms` gains `fear` and `respect`; `TERM_NAMES` and `telling.yaml`'s `reasons` gain two words (`harness/chronicle.py:342` refuses a mismatch). Place is counted under `respect` when it was the largest owed, else under `duty`.
- **A reason below 0 is moved to the other answer with its sign turned.** The choice is the same, and `spoke` (choose:1416) then names why somebody refused.
- **Keep fear outside `admission_weight`** (choose:449): a remembered refusal multiplies every other reason toward nothing, costs included, so a refused order would make the next one look safer. (From the session that built how people choose, which found no other error of fact in 3.7 and 3.8.) If respect is ever joined to `fit_term`, regard is already halved there.
- `felt_for` (choose:1423) says what the fear was for and whether the respect was for place or deeds.
- Loudest reason for a yes or a putting off, in the saves: fear 42%, respect 27%, liking 24%, duty 7%.

## 7. Landings

Each runs worlds 0 to 2, four seasons, and moves the season's hash pins; say so when re-recording.

| | what | replaces | owner | wrong if |
|---|---|---|---|---|
| **1** | `fear`, `respect`, `deed_shows`, the words of a sighting; **08's rule** for orders, its two scales, putting off as an answer; the log | the two stance terms of comply and defy; comply's pursuit penalty (choose:861) | this session, with the feeling session | 08's list; fewer than 8 in 10 errands done, late or not; nobody puts an order off from fear |
| **2** | a lord answers a refusal (08 §5) | nothing: none is answered today | this session, with ARREST | no refusal is punished, or every one; fear never leaves 1 in 4 |
| **3** | demands, both sides; cornered, once an ask can cost that much | the stance term of the ask | strife, after its own work | the Duke gives up a town for the asking; a dislike alone still brings a demand |
| **4** | being received; what they answer; whether they yield | `feeling_toward`'s one figure | conversations | liking alone settles whether the truth is told; nobody lies from fear |
| **5** | `feels`; shown respect; offence; 3.4 reads it | the first guess, once they have met | conversations | readings at Attunement 1 are as true as at 7 |
| **6** | acts against somebody; belief | `rank` in belief | this session | plots stop |

**Not ours:** that a favour is offered and not ordered (`wq.is_offer`), the reason of a refusal reaching the giver, and when an order lapses belong to "Orders that move people". The rulers' first-day dislike is the rulers session's.

**What the readers need:** the seats over `p` and what each may take, filled where the View is assembled from `may_dismiss` and the walk up from home (not `seats_over`, which returns 18 seats in the capital, the parish priest among them). `feeling_toward` takes it as an argument.

**The whole is wrong if:** fear or respect follows liking at .5 or closer; respect follows place at .9 or closer after four seasons; the rulers' mean respect for one another falls under 1 with none of them dismissed; one person is most feared by more than half; three lords who differ only in the feeling they inspire all get the same answers; a reader of the log cannot say which feeling moved somebody.

## 8. What the probe showed

In /tmp/claude-0/s/128510413753/scratchpad: `ask_game.py` (the gate's answers), `probe_design.py` (formulas, yearly report), `probe_orders`, `probe_parts`, `probe_scale`, `probe_cases`, `probe_years`, `tune_marks`. The first version is in `v1/`. The scripts went when landing 1 was built.

Main at 381654d0b, 1 January 2027, with the judge's mend (#1217), the lies work and the war in it. Without skills (section 1).

| after three / four seasons | world 0 | world 1 | world 2 |
|---|---|---|---|
| liking with fear | .03 / .06 | .06 / .11 | .16 / .02 |
| liking with respect | .02 / .13 | -.02 / .00 | .04 / .00 |
| fear with respect | .25 / .25 | .28 / .24 | .24 / .27 |
| among the 45 to 52 pairs that hold fear: liking with fear; fear with respect (four seasons) | -.01; .08 | .11; .00 | -.09; .15 |
| liked, not respected | 17 / 12 | 14 / 16 | 18 / 14 |
| respected, not liked | 280 / 295 | 397 / 373 | 293 / 309 |
| feared, not liked | 27 / 27 | 23 / 25 | 18 / 23 |
| respect follows place | .75 / .75 | .73 / .69 | .71 / .76 |
| rulers' mean respect for one another (first day 2.11) | 3.61 / 2.91 | 3.89 / 3.87 | 2.85 / 2.83 |
| pairs in contempt | 70 / 89 | 94 / 106 | 47 / 86 |
| different people most feared | 7 / 7 | 6 / 7 | 7 / **5** |
| most fear the King, of those who fear anybody | 17 of 40 / 16 of 40 | 21 of 43 / 17 of 43 | 19 of 42 / 19 of 39 |

**Tried and dropped:** failed motions as a bad mark (`tune_marks`: contempt 204 to 329 after four seasons in place of 112 to 169); lost arguments and botched papers, likewise; a dismissal resisted and an order ignored as bad marks (fear counts them already, and they alone had drained the rulers' respect); the three feelings as one plain sum; liking without a bound; a duke's fear of the lord of his own hall, whom he appointed himself.

## 9. Not verified

- **What has been read again on main at 381654d0b:** section 8, and the figures in this entry. The worked choices (3.9), the first-day table (1), section 2, section 4 and the talk of section 5 are still from the older worlds.
  - *First day:* the rulers now dislike one another by 1 each (the King 0.7). Respect is as it was but for one thing: the Duke's for the Duchess is 1.5 and for the King 2.0. All three receive one another.
  - *Orders* (3.3): liking / fear / shown and manner / all three change 42 / 33 / 9 / 45% of answers. Errands: 74% done, 12% put off and then done, 12% put off and then refused, 2% refused.
  - *Talk:* 12 / 3 / 9 / 16%.
  - *Real orders to named people:* 58, where there were 18. Fear and respect change 13, and 16 if the order hurt a friend.
  - *What people did in play:* 46 of the 58 were answered. In 37 the rule ends in the same yes or no. In 7 that were refused it has them obeyed, 5 at once and 2 late; in 2 that were obeyed, refused. The feelings are those at the season's end, not at the moment of answering.
  - *The worked choices:* Stenskald no longer hates the Duke (-0.4, 0.4, -0.2), Solberg no longer dislikes the King, no throne changes hands, and the Duchess now goes when called, in time or late, in all four cases on record. Cases to take their place: fear, W2, the King calls Kolbrun Thale to attend (liking held to -5, fear of arrest 4.2): refused in play, put off and then done by the rule. Respect over dislike, W1, the King calls the Duchess (-2.8, fear 1.7, shown and manner 2.6): refused in play; she goes, and without respect would put it off. Scorn behind good manners, W1 s3, Frieda Kessler (Grace 6) and the Confessor (-1.6): he reads 1.6, the King, looking on, -0.2. The Duchess's dismissals, W1 s4, still part the same three: Torvi Heljason fears her at 8.0, where it would be 3.8 without them; the Duke respects her 1.1 more for them; Yrsa Vossen 2.1 less.
  - None of this separates the judge's mend from everything else merged since e620d18c5.

- **The price of a town went from 4 to 7 after the other tables were made.** Redone by it: the first day, 3.4, and `play/`. It moves only what rulers fear of one another; over the years the count of pairs in fear, the median and who is most feared stay as they were. Case 3's small fear (0.8) would be a little larger.

- The worked choices and the tables are from worlds played before main's mend of the change of faith. `play/` holds the probes, what to run before landing 1, and the same readings on main at e620d18c5: the yearly shape holds, but of 18 real orders fear and respect change 1 as it stands, and case 1 (Stenskald) no longer occurs.
- Who may dismiss whom was asked of each world's first day and used for all its seasons.
- I did not check that new marks on a sighting leave `heritage_regard` and `title_ordinal` undisturbed.
- 26 real orders to named people exist in the saves. What they would cost anybody is invented. House loyalty, wants and 08's two scales were not in the trial.
- The saves hold one arrest by a named person, no death, field won or town seized, and no refusal punished.
- Being caught in a lie is not weighed. Replacing a claim by the newest was not tried. Nothing here was run in a season.

## 10. What one critic found

- *Mended:* the King cannot dismiss the two rulers, so the leading cases were false; they now rest on `may_dismiss`, `may_warrant` and the saves' own record.
- *Mended:* the dismissed-lord case was forgetting passed off as good sense.
- *Mended:* "the letter of an order" was no act; it is now putting off. "Cornered" fired for nearly everybody.
- *Mended:* two marks were counted twice and drained respect; princes outranked dukes; duels counted as harms; Grace and Presence hardly acted; offence was common; six changes to 08 went unlisted.
- *Mended by removal:* the claim about ruling by fear alone, and the hearing's operands.
- *Unmended:* respect is still mostly rank; Presence changes few answers, since few have met those they fear.
