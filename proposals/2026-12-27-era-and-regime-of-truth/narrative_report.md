# Can Valoria's season loop produce legible stories and character arcs?

26 December 2026, game code at commit 303638db. Nothing in the game code was changed.

**Corrected the same day.** Two rows of the arc table first read "never" and were wrong: my test had not run the day an army arrives, and had not named a court on the King's case. Both now show the retested result.

## Verdict

**Partly.** The runs produce threads that can be followed and checked: a quarrel, an accusation, a duel, a ruling. They do not yet produce, on their own, stories a player could read, or the authored sample arcs. Three reasons:

1. **What people say has no words a reader can use.** A claim is stored as a person and an event type. The King's "decree" to a duchess reads, in full, *"Yrsa Vossen failed to forgive."* The Duchess's campaign against the Confessor repeats *"the Confessor's survey failed"*, which appears to be the failure of her own inquiry into him.
2. **Most acts do not answer anyone.** Depending on the run and the person, between 0 % and 36 % of the four leads' successful acts are logged as following from another person's act.
3. **The large events rarely move anyone.** A town is seized and a duke later marches on the taker's province, but the log gives something unrelated as what prompted each march.

The repository's own story tool, over four seasons, returned a single line, with a blank place name ("the seizure of ") and raw internal ids.

## What was run

- **Unprompted runs:** three seeds of the shipped game loop, nothing fed in. They completed 6, 7 and 6 seasons of 90 days plus part of the next; I stopped them short of the 8 planned because each season was taking about 15 minutes. About 13,000–14,000 acts each.
- **Forced tests:** 24 steps drawn from the repository's sample arcs, on one generated world, 10 dice draws each. Here I chose the act.

## The stories

All from the third run. "Because" and "in answer" appear only where the log itself records that one thing caused the other; otherwise the order is the only connection. The English sentences, and the renderings of what was said, are mine. Days are as logged.

### 1. The Confessor and Yrsa Vossen (the best thread)

Arne Himlensendt, Confessor, is pursuing the suppression of the Restoration. Yrsa Vossen leads it.

In the first season he tries to question her and is refused; she seeks him out and is refused in turn. On day 55 he proclaims that she holds office. It does not take. Ten days later he tries to forgive her and fails. In the second season he proclaims that she failed to forgive, this time believed, and moves to fight her, which is refused. In the third he looks for someone to plot with: the King will not, and in the end a plot is laid with Arnlod Olafsson, the Cardinal Justice.

Season 4, day 18: Yrsa challenges the Confessor. Four days later, in answer, he takes it up and she is wounded. On day 41 Arnlod opens a case against her, resting on his own injury in a contest with her. On day 55, because of that case, the Confessor sits in judgment on his own adversary and finds against her. Eighteen days later, because of the ruling, she lies to Arnlod. (The lie's content is not something I can put into words.)

In season 5 Arnlod brings a second case, hears it himself and dismisses it. In season 6 the Confessor spreads tales and lies about her to Arnlod and to the townspeople of Himmelenger, and in the same few days, incongruously, trains her. In season 7 Yrsa challenges both men. Arnlod takes up hers; both are wounded and he yields. That duel sets the Confessor trying to approach and tend her; he is refused, and she carries word of it to the town. The run ends there.

### 2. The King, the Duke and the town

On the first day Duke Magnus Vaynard seizes a town in one of King Almud's own provinces (`set_s_002`). The King then gives him command of the Riskbreakers and, later, the governorships of two royal provinces, with a decree ("the King ought to carry the creed of Valorsmark") that the Duke ignores. Because the decree was ignored, the royal commander, Lisbeth Ehrenwall, marches on the town in season 2 and wins the field; Ehrenwall and the Duke's researcher Maret Uln are hurt. Later that season the King gives the Duke a third province.

In season 3 the Duke marches into the King's home province and is beaten; he, Prince Torben and Queen Lenneth are hurt. No act of the King's is logged as answering it. He goes on sending orders, and tries four times to take back the third province: twice he lacks the authority, twice he is resisted. Over the run the Duke tries 26 times to defy royal orders and succeeds in withholding compliance 10 times.

### 3. The Duchess

On day 19 of the first season Duchess Inge Baralta, pursuing the suppression of the Church's influence, makes her first claim about the Confessor. The Duke challenges her on day 55; it comes to nothing, and what the log gives as prompting him is her failed inquiry into the Confessor. In season 2 the King hears her petition concerning one of her own towns and dismisses it. Six days later she marches on a town in the Duke's province, and in time takes it. In seasons 4 to 7 the Duke marches on her province four times (one drawn, three won) and seizes nothing; in season 6 he also marches back to the town she took. None of these marches is logged as prompted by her seizure. She tries a dozen times to draw others into a plot against him, mostly refused, and the reason logged is her quarrel with the Church. She claims, fails to forgive, claims again; once, in season 4, forgiveness moves her, and then she resumes.

### Across the three runs

The openings repeat exactly: the Duke seizes the same town on day 1 and the Duchess makes her first claim about the Confessor on day 19 in all three. Later courses differ; in the first run she loses fields and disbands her army in season 6.

## Can the sample arcs occur?

I take "sample arcs" to be the repository's authored arcs and character cases. "Forced" means I chose who acts, what they do, to whom and in which office; the next column is what else I had to supply before it could succeed at all. "Unprompted" counts how many of the three runs did it by themselves.

| Step | Forced | Also fed by me | Unprompted |
|---|---|---|---|
| The King gives up the throne | 10/10 | nothing | 0 |
| Torben claims the empty throne | 9/10 | the King's abdication first | 0 |
| Baralta claims the empty throne | 0/10 (0 of 60 on a longer test) | always loses the draw; I did not try giving her prior deeds | 0 |
| The King keeps holding formal sessions | 10/10 | nothing | 2 |
| Lenneth's argument changes the King's values | 4/10 | a claim I worded | 0 (one refused attempt) |
| The Confessor's argument changes the King's values | 2/10 | a claim I worded; moved him to the King | 0 (argues in 2 runs and loses) |
| Baralta publicly claims Solmund's authority | 10/10 | the claim's wording (never read by the game) | 0 (makes other claims in all 3) |
| The Confessor opens a case against Baralta | 10/10 | moved her onto Church land | 0 |
| Baralta is excommunicated | 8/10 | moved her onto Church land; opened the case and named the court (the game cannot); moved the Confessor to it | 0 |
| The Church opens a case against Maret | 10/10 | moved Maret onto Church land; gave the Confessor a memory of Maret | 0 |
| The King opens a case against Baralta | 10/10 | nothing | 0 |
| The King's court finds against Baralta | 6/10 (none without a named court) | opened the case and named a court (the game cannot); moved the King to it | 0 |
| A third party's violence strikes Baralta | 10/10 | moved Maret to her | 0 (one refused challenge) |
| Baralta's army moves against the Crown | 10/10 (loses the field every time) | nothing | 0 (she marches in all 3, never on royal land) |
| Ehrenwall renounces the oath to the King | 10/10 | nothing | 0 |
| Ehrenwall's army takes the field on Crown land | 10/10 | nothing | 3 (opposed in 1) |
| Vaynard takes Maret into service | 2/10 | moved them together | 0 |
| Vaynard abandons Maret | 0/10 | refused even after a successful retention; I saw no other act that would end it | 0 |
| Maret builds an ally in Yrsa | 1/10 | moved them together | 0 |
| The King has Maret arrested | 8/10 | two memories; moved the King and Ehrenwall to Maret; the warrant first | 0 |
| Vaynard sits in judgment on Maret | 6/10 | moved Maret to him; the case first | 0 |
| Maret reads the Thread | 6/10 | nothing | 0 |
| Vaynard's own understanding of the Thread advances | 0/10 | impossible: he has no sensitivity and nothing ever writes it | 0 |
| Duke's violence against Duchess | 10/10 | moved him to her | 1 (one failed challenge) |

I found nothing in the code that represents several things the sample arcs turn on: cultural drift that forces a crisis; a constraint on the sovereign that takes several costs to remove; a single reserve with a closing window; stages of knowledge that transform a person; a loyalty gauge with covert extraction; violence interrupting a hearing. This rests on searching and reading, not exhaustive proof.

**Of the steps that still never succeed** (the throne claim, ending Maret's service, Vaynard's understanding of the Thread), each fails for a different reason. The single missing piece that blocks most is that **a case the game opens cannot name a court**: without one the only penalty is an obligation, which the Duchess already owes the King, so neither the royal finding against her nor her excommunication can happen unaided.

## What made one act follow another

Across all acts logged as following another person's act (2,000 to 2,500 per run): 62–69 % were set off by news of the first act reaching the actor; 28–33 % acted on something the first act had made (a challenge taken up, an order obeyed or defied, a case heard, a record studied); 1–4 % followed a change of state. News mostly leads to passing it on, truthfully or not. The turns in the stories that read as cause and effect are mainly of the second kind.

## Every instance of content I fed in

**In the three stories: no acts, placements, memories or words.** The only additions are my English sentences and my renderings of what was said.

**Already authored in the game before the runs** (not mine, but not emergent either): the cast, their goals, offices and attitudes, some ages and homes marked in the data as assumptions, and the story and era names the story tool uses.

**In the forced tests**, listed row by row above, of these kinds:
1. The choice itself, in every row: actor, act, target and office.
2. Moving a person to be with another, or onto Church land.
3. Planting a first-hand memory.
4. Wording a claim the game never reads.
5. Naming the court on a case.
6. Performing an earlier act so that a later one is possible (abdication, opening a case, a warrant, a prior claim).
7. Trying many dice draws (10 per step, 60 for the succession).

For the army steps the test also had to run on to the day of arrival; that is the game's own calendar, not content. Earlier exploratory probes, before the table, used the same kinds of feeding; two results from them that go beyond the table: excommunication also works on Vaynard, the King and Yrsa once they are placed on Church land, and it strips no seat they already hold; a forced fight can kill (Baralta died in 8 of 12).

## Limits

- [GAP: run length — three seeds, stopped after six or seven full seasons; season 7 events in story 1 come from an unfinished season]
- [GAP: arc tests — one generated world; rarer paths may exist]
- [ASSUMPTION: "hurt" means the log records a change to the body from a fight — the code treats it as casualties]
- [ASSUMPTION: the Confessor's ruling put Yrsa under an obligation — the code allows computed cases no other outcome; I did not read it back from the run]
- [CONFIDENCE: medium — the three reasons in the verdict are my judgment from three runs]
- Another session's story review (branch `claude/audit-story-1798254000`, older game code) reached a similar verdict; I read only its opening part and did not check its figures.

## What would most improve legibility (not done)

1. Give claims and decrees readable content.
2. Let a death, a seizure, a lost field or a ruling be what its victims and their liege next act on.
3. Give the story tool place and person names.
4. Let the game name a court on a case, so excommunication and a royal finding can happen without help.

## Sources (act ids, third run unless noted)

- Story 1: 755a8b24, 8d055e62, 6bb6d7b6, 3bea526e, fb4cb2ca, 40e8d5a8, 1ebb0794, 10275ee3, 6a10f9f2, 0a1bf85f, b43cb523, abb23d66, edf3b23c, 9ad1c913, 5e141a9c, b5ef187e, 9c4a5aeb, 6285d42c, 0590988f, 277ce97f
- Story 2: be542974, c7fabdcc, f4a976a6, bacf595a, 05395313, 4ea061f5, a8544f85, bed8e1e9, 282b6a02
- Story 3: c3b13677, 3ffdb4f2, ddf2800a, 12c7b351, a336971d, 335f8759, 542250d4, 25f70134, aa54d24b, 72dd963e
- Forced conditions, exactly: `arcs.py` (helpers in `probe.py`), results `arcs_result.json`; retests `s14.py`, `s12_18.py`, `s12b.py`. Unprompted runs: seeds 0, 1 and 2, `collect.py`, read by `analyze.py` and `links.py`. The run data itself is not kept

## Running the files here

From the repository root at 303638db with `PYTHONHASHSEED=0` and `PYTHONPATH` holding the repository and this folder. Unprompted runs: `python collect.py SEED SEASONS OUT.json.gz`, seeds 0, 1, 2. The figures above came from data copied out of runs still in progress; a fresh run has not been checked against it. `arcs.py`, `analyze.py`, `links.py` and the retests carry paths to the working folder they were written in, which need changing.

## Corrections added before publication

- The 24 forced steps were softer tests than the table suggests. Each act was handed straight to resolution, so choosing it, finding a day for it and anyone hearing of it were not tested, and no arc was run from start to finish.
- In the two persuasion steps the script also planted the speaker's memory of themself, which the list of fed content above does not name.
- The scripts are in `runs/` beside this file.
