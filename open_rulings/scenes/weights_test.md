# Do weights on verbs find the scenes? A test of Jordan's idea of 27 December

Tree babcddcdf, seeds 0-2. Stage A: 3 worlds, 2 seasons, 6,758 acts by named people that went through. Stage B: 3 worlds, 1 season, 6 arms. With `WEIGHTS_ARM=base` the patched tree gives seed 0 the
same season hash as the unpatched one (8d1533063229).

## Head

1. **Freeing small acts from the scene budget works and breaks nothing seen here.** Nobody runs out of scenes (19 to 22 people did a season; now none). Wars declared, troubles and deaths (none) hold.
   But alone it adds little: 29 to 34 scenes of about 230 are spent, because few notable things are on offer.
2. **Called scenes work as machinery.** Two people act in turn, up to 8 acts, where today every scene is one person's. **What happens in them is weak**: 17% of replies are on the subject of
   something the other did, 29 of 34 stop only at the limit of 8, and 3% of their acts are notable, the same as outside.
3. **The weights add nothing over counting.** On the record they mark matters no better than equal weights; in the game they gave identical seasons, to the hash, in 2 worlds of 3 (14 scenes against 12 in the third).
4. **A matter is what stands between two people.** Not a subject (worse than chance), not a trouble (no better than chance), not a chain of causes (cannot be judged fairly this way).
5. **Simplest version:** keep both caps, spend no scene on small things, count what passes between two people, call a scene at 8, no weights. Before that is worth building, a scene needs a question
   to settle and an end. Leave forging out until its flood is fixed.

## The rule for weights

Notable, 5: done by force, or gives a verdict, or makes an event on the game's own list of moves that open a trouble (`rosters.yaml` strife_kinds `opens`), or defies an order. Forging as well, in the arm that
includes it. Everything else 1. So one notable act weighs as much as a season's five small ones. What a rule turned away is not counted; what a person refused is.

## A. On the record

What follows = later acts, within 90 days, whose causes lead back to the group. Control = as many acts drawn at random within 4 days of each. Groups that passed the line in season 1; 95% intervals by
resampling groups (they share people, so the true intervals are wider).

| matter, trigger | scenes a season a world | n | follows | random | excess |
|---|---|---|---|---|---|
| two people, weights, line 5 | 98 | 239 | 4.31 | 3.22 | +1.08 [0.14, 2.10] |
| the same, groups of small acts only | 91 | 216 | 3.67 | 3.29 | +0.38 [-0.44, 1.30] |
| two people, equal weights, line 5 | 95 | 227 | 4.20 | 3.24 | +0.96 [0.06, 1.99] |
| **two people, weights, line 8** | 45 | 88 | 9.48 | 4.74 | **+4.74 [2.35, 7.31]** |
| the same, groups of small acts only | 39 | 68 | 8.81 | 4.94 | +3.87 [1.29, 6.71] |
| **two people, equal weights, line 8** | 43 | 80 | 9.65 | 5.30 | **+4.35 [1.85, 7.12]** |
| two people, only a change of person counts, line 4 | 31 | 66 | 3.41 | 2.78 | +0.63 [-1.02, 2.54] |
| two people, only a change of person counts, line 5 | 17 | 27 | 4.78 | 3.46 | +1.31 [-1.51, 4.67] |
| two people, notable acts only | 7 | 23 | 11.83 | 4.73 | +7.10 [2.72, 12.27] |
| two people and one subject, weights, line 5 | 23 | 36 | 8.19 | 1.88 | +6.31 [2.95, 10.38] |
| one subject, weights, line 8 | 93 | 209 | 3.57 | 4.52 | -0.95 [-1.81, 0.01] |
| one trouble, weights, line 5 | 21 | 54 | 3.11 | 2.65 | +0.46 [-0.76, 1.81] |

- Per person, two-people matters: 4.2 scenes a season at line 5, 1.9 at line 8 (busiest 17 and 8.5). One subject at line 5 gives 18 a person.
- Two people and one subject looks strong, but 63% of those groups are one person repeating, and the figure rests on 23 groups with a notable act of 36.
- The averages hide a tail: at line 8 only 55% of groups beat their control. Against other acts of the same people (small-only groups, line 8) 30 of 68 do, 8.81 against 4.69 on average.
- Groups under the line at the same size: 18 usable pairs, 11.67 against 7.33, too few to lean on.
- A chain of causes is defined by what follows, so its excess is partly built in; not used.
- **Forging as notable floods it:** two people at line 5 goes from 98 scenes a season to 289, and what follows falls to 2.01 against 1.80 at random. Of 400 forgeries 97% lead to nothing.
- **Decay:** halving every 30 days cuts line 5 from 98 to 39 and line 8 from 45 to 12. Its excess at line 8 is +3.34 [-0.69, 7.67], n 34: no gain shown. Not needed.
- **What gets answered is not what is notable.** Mean that follows one act: accepting a duel 10.3, a challenge 7.3, a dispensation or edict (`issue`) 5.0, an order 2.3, a petition 2.3; a march 0.5, a seizure 0.5,
  defiance 0.0, forging 0.1, an obligation 0.1. If weights are wanted, weigh what asks for an answer. That comes from this same record and is untested.
- **Do they read as episodes?** Of the ten below, picked at random, I would call three episodes (the duel; two pairs disputing the king). The others are lists of unconnected small things.

## B. In the game

Arms: `base`; `free` (small meetings leave the scene budget, own cap of five); `called8`, `called5` (weights, that line); `equal5` (counting); `tight5` (line 5, but only acts about the matter's subjects or what the
other just raised). **tight5 was added after seeing the called5 scenes.** Line 8 was picked from A before running; line 5 to get more scenes to look at.

Only a force act or a court's verdict spends a meeting; defying and forging spent none before and still do not. Small words said in passing were never capped and are not now. A called scene costs one of the five of
whoever acted last, and a day for both. It opens the next stretch of days, one a person a stretch, 8 acts at most.

| mean a world | base | free | called8 | called5 | equal5 | tight5 |
|---|---|---|---|---|---|---|
| called scenes held | 0 | 0 | 5.7 | 11.3 | 10.7 | 11.3 |
| people at the scene cap | 21 | 0 | 0* | 0* | 0* | 0* |
| people at the small-meeting cap | - | 18 | 18 | 18 | 18 | 18 |
| people at the writing cap | 32 | 31 | 31 | 30 | 30 | 31 |
| scenes spent, of about 230 | 149 | 31 | 35 | 41 | 40 | 42 |
| ordinary meetings with one act | 80% | 82% | 82% | 82% | 82% | 81% |
| notable acts, no forging | 34 | 37 | 38 | 39 | 39 | 39 |
| argue / conspire | 23 / 45 | 22 / 49 | 35 / 60 | 47 / 66 | 45 / 64 | 31 / 50 |
| tell / lie | 74 / 58 | 66 / 48 | 74 / 51 | 76 / 58 | 74 / 56 | 94 / 76 |
| deaths | 0 | 0 | 0 | 0 | 0 | 0 |

*No person at five in any run.* No hunger trouble stood in any arm; wars declared are the same in every arm (3.3 a world). n = 3 worlds, so small differences between arms are noise.

- **People and acts:** both people acted in 32 of 34 called5 scenes; 29 of 34 ran to 8 acts. Nobody stops wanting to act, so the limit ends it.
- **Answering:** on the subject of an earlier act of the other's, 17% of acts after the first in called5 (37 of 221), 33% in tight5 (72 of 218). The causes say 33% and 97%, but I wire each turn to the latest news about the
  matter, so that figure is mostly mine and is no evidence.
- **Tight scenes stay on the matter and turn into talk:** 165 of 252 acts are telling or lying, and 1 is notable.
- **Afterwards:** a called5 act is cited by 0.57 later acts outside its scene, an ordinary act of the same verb by 0.36 (tight5 0.31 against 0.10). Part of this is timing: called scenes open a stretch, so more people can still react.
- **Most matters over the line could not be played at once:** in called5, 34 scenes held against 123 matters blocked at their first try: one had a day taken (45), was in another called scene (28), stood in another town (27) or was on the road (23).
  Finding the first day both have free would help the first two.
- **Time:** called scenes took 28 to 43 s of processor time of 99 to 119 s a season at line 5 (measured in equal5), about 40% on top, since each turn runs the whole witnessing step.

## C. What I would do

- **Take the budget change.** It does what he asked. Keep a cap of five on writing and five on small meetings.
- **Do not build weights.** Count, between two people, line 8. The cost of weights is a table to maintain; the gain measured is nil. Notable acts are too rare (about 34 a season a world) to move the sum.
- **Notable acts need no sum.** They already are scenes of their own; the count is for the small things.
- **What goes wrong is inside the scene.** Each turn a person picks whatever they lean to most, and nothing is at issue between the two, so it wanders and never closes. It needs one question both are there to settle, and to end when it is
  answered, refused or walked out on. Not tested here.
- **Not tested:** more than two in a scene, a second season with called scenes, a player in one.

## Three called scenes, in full (called5, picked at random, seed 3)
```
--- seed 1 arm called, day 55: Inge Baralta and Uta Falkenrath; the matter stood at 6; Uta Falkenrath spent a meeting on it
  what had gathered:
     d 1 Uta Falkenrath: conceal about Inge Baralta -> conceal.failed
     d 7 Inge Baralta: covenant about the claim [Inge Baralta | carries the creed of | Hafenmark] -> covenant.offered
     d14 Uta Falkenrath: create_record about Inge Baralta -> record.spoiled
     d19 Inge Baralta: dispatch about Uta Falkenrath -> order.given
     d20 Uta Falkenrath: oblige about the office of Duchess -> duty.declined
     d21 Uta Falkenrath: forgive about Inge Baralta -> stance.moved
  the scene:
     Inge Baralta: argue about the claim [Inge Baralta | carries the creed of | Hafenmark] to Uta Falkenrath -> argument.refused  (turned away by a rule)

--- seed 0 arm called, day 73: Elske Almqvist and Torben Almqvist; the matter stood at 5; Torben Almqvist spent a meeting on it
  what had gathered:
     d10 Torben Almqvist: oblige about the office of Princess (married to Doux Alexios Laskaris) -> duty.declined
     d12 Elske Almqvist: oblige about the office of Prince (Heir Apparent) -> duty.declined
     d65 Torben Almqvist: tell about Almud Almqvist -> news.told
     d65 Torben Almqvist: lie about Almud Almqvist -> news.untold
     d65 Torben Almqvist: argue about the claim [Almud Almqvist | carries the creed of | Valorsmark] -> argument.lost, pursuit.moved
  the scene:
     Elske Almqvist: tell about Almud Almqvist to Torben Almqvist -> news.untold/Failure
     Torben Almqvist: conspire about Sæmund Haelgrund to Elske Almqvist -> plot.declined/Failure
     Elske Almqvist: lie about Almud Almqvist to Torben Almqvist -> news.untold/Failure
     Torben Almqvist: conspire about Magnus Klapp to Elske Almqvist -> plot.laid/Success
     Elske Almqvist: argue about the claim [Almud Almqvist | carries the creed of | Valorsmark] to Torben Almqvist -> argument.lost/Failure, pursuit.moved/Failure
     Torben Almqvist: lie about Elske Almqvist to Elske Almqvist -> news.untold/Failure
     Elske Almqvist: conspire about Gustav Linder to Torben Almqvist -> plot.declined/Failure
     Torben Almqvist: tell about Elske Almqvist to Elske Almqvist -> news.told/Success

--- seed 2 arm called, day 55: Sigrid Torsvald and Hedda Kronvald; the matter stood at 9; Hedda Kronvald spent a meeting on it
  what had gathered:
     d23 Sigrid Torsvald: tell about Almud Almqvist -> news.untold
     d23 Sigrid Torsvald: challenge about Hedda Kronvald -> challenge.failed
     d37 Hedda Kronvald: accept about a challenge paper -> accept.declared, body.changed, capability.raised
     d37 Hedda Kronvald: argue about the claim [Almud Almqvist | carries the creed of | Valorsmark] -> argument.lost, pursuit.moved
     d37 Hedda Kronvald: conspire about Arnlod Olafsson -> plot.declined
  the scene:
     Sigrid Torsvald: argue about the claim [Lisbeth Ehrenwall | carries the creed of | Löwenritter] to Hedda Kronvald -> argument.won/Overwhelming, pursuit.moved/Overwhelming
     Hedda Kronvald: lie about Almud Almqvist to Sigrid Torsvald -> news.untold/Failure
     Sigrid Torsvald: conspire about Sæmund Haelgrund to Hedda Kronvald -> plot.laid/Overwhelming
     Hedda Kronvald: tell about Almud Almqvist to Sigrid Torsvald -> news.told/Partial
     Sigrid Torsvald: give about a challenge paper to Hedda Kronvald -> give.declined/Failure
     Hedda Kronvald: utter about Sigrid Torsvald to Sigrid Torsvald -> proposition.uttered/Overwhelming, proposition.believed/Overwhelming
     Sigrid Torsvald: argue about the claim [territory terr_T1 | held_by | Almud Almqvist] to Hedda Kronvald -> argument.lost/Failure, pursuit.moved/Failure
     Hedda Kronvald: conspire about Njal Torberg to Sigrid Torsvald -> plot.declined/Failure
```

## The ten groups from the record, at random (two people, line 8)
```
TEN AT RANDOM OUT OF 269: matter = pair, line 8

--- seed 1, Elske Almqvist and Hedda Kronvald: 8 acts, season 1 day 9 to season 2 day 4; 0 later acts follow within 90 days
   s1 d 9 Hedda Kronvald: oblige (met) about the office of Princess (married to Doux Alexios Laskaris), to Elske Almqvist -> duty.declined
   s1 d41 Elske Almqvist: tell (small) about Nessa Grindvold, to Hedda Kronvald -> news.told
   s1 d46 Elske Almqvist: forge (own) about a account, to Hedda Kronvald -> forge.failed
   s1 d55 Elske Almqvist: lie (small) about Almud Almqvist, to Hedda Kronvald -> news.told
   s1 d56 Elske Almqvist: tell (small) about Almud Almqvist, to Hedda Kronvald -> news.untold
   s1 d56 Elske Almqvist: interview (small) about Hedda Kronvald, to Hedda Kronvald -> interview.declined
   s2 d 4 Hedda Kronvald: conspire (met) about Gerik Strand, to Elske Almqvist -> approach.refused
   s2 d 4 Elske Almqvist: tell (small) about Almud Almqvist, to Hedda Kronvald -> news.told

--- seed 2, Inge Baralta and Torvi Heljason: 8 acts, season 1 day 1 to season 1 day 39; 1 later acts follow within 90 days
   s1 d 1 Torvi Heljason: oblige (wrote) about the office of Duchess, to Inge Baralta -> duty.declined
   s1 d 1 Torvi Heljason: create_record (own) about Inge Baralta, to Inge Baralta -> record.spoiled
   s1 d 4 Torvi Heljason: survey (own) about Inge Baralta, to Inge Baralta -> faction.surveyed
   s1 d 7 Inge Baralta: covenant (met) about the claim [Inge Baralta carries the creed of Hafenmark], to Torvi Heljason -> covenant.failed
   s1 d16 Torvi Heljason: conceal (own) about Inge Baralta, to Inge Baralta -> conceal.failed
   s1 d19 Inge Baralta: dispatch (order) about Torvi Heljason, to Torvi Heljason -> order.given
   s1 d39 Inge Baralta: petition (wrote) about set_s_019, to Torvi Heljason -> petition.filed
   s1 d39 Inge Baralta: petition (wrote) about set_s_020, to Torvi Heljason -> petition.filed

--- seed 0, Halvar Brandt and Olaf Geirson: 8 acts, season 1 day 19 to season 1 day 43; 0 later acts follow within 90 days
   s1 d19 Halvar Brandt: argue (met) about the claim [Lisbeth Ehrenwall carries the creed of Löwenritter], to Olaf Geirson -> approach.refused
   s1 d21 Olaf Geirson: conspire (met) about Arne Himlensendt, to Halvar Brandt -> approach.refused
   s1 d26 Halvar Brandt: conspire (met) about Sæmund Haelgrund, to Olaf Geirson -> approach.refused
   s1 d34 Halvar Brandt: forge (own) about a account, to Olaf Geirson -> record.forged
   s1 d38 Halvar Brandt: argue (met) about the claim [Lisbeth Ehrenwall carries the creed of Löwenritter], to Olaf Geirson -> approach.refused
   s1 d40 Halvar Brandt: conspire (met) about Sæmund Haelgrund, to Olaf Geirson -> approach.refused
   s1 d43 Olaf Geirson: argue (met) about the claim [Inge Baralta carries the creed of Hafenmark], to Halvar Brandt -> argument.lost, pursuit.moved
   s1 d43 Olaf Geirson: conspire (met) about Gustav Linder, to Halvar Brandt -> plot.declined

--- seed 2, Halvar Brandt and Kolbrun Thale: 8 acts, season 2 day 33 to season 2 day 39; 0 later acts follow within 90 days
   s2 d33 Halvar Brandt: forge (own) about a account, to Kolbrun Thale -> forge.failed
   s2 d37 Halvar Brandt: argue (met) about the claim [Lisbeth Ehrenwall carries the creed of Löwenritter], to Kolbrun Thale -> argument.lost, pursuit.moved
   s2 d37 Halvar Brandt: conspire (met) about Torvi Heljason, to Kolbrun Thale -> plot.declined
   s2 d37 Halvar Brandt: argue (met) about the claim [the claim [Almud Almqvist carries the creed of Valorsmark] proposition.uttered , to Kolbrun Thale -> argument.lost, pursuit.moved
   s2 d38 Halvar Brandt: argue (met) about the claim [Almud Almqvist dispensation.ignored True], to Kolbrun Thale -> argument.lost, pursuit.moved
   s2 d38 Halvar Brandt: argue (met) about the claim [Magnus Vaynard record.spoiled True], to Kolbrun Thale -> argument.lost, pursuit.moved
   s2 d38 Halvar Brandt: argue (met) about the claim [Magnus Vaynard tenure.opened True], to Kolbrun Thale -> argument.lost, pursuit.moved
   s2 d39 Halvar Brandt: tell (small) about Magnus Vaynard, to Kolbrun Thale -> news.told

--- seed 1, Gustav Linder and Aldric Hann: 4 acts, season 1 day 41 to season 2 day 2; 0 later acts follow within 90 days
   s1 d41 Gustav Linder: tell (small) about a challenge, to Aldric Hann -> news.untold
   s1 d57 Aldric Hann: interview (small) about Gustav Linder, to Gustav Linder -> interview.declined
   s2 d 2 Gustav Linder: accept (met) about a challenge, to Aldric Hann -> accept.declared, body.changed, capability.raised
   s2 d 2 Gustav Linder: conspire (met) about Yrsa Vossen, to Aldric Hann -> plot.laid

--- seed 0, Gustav Linder and Annalie Reichard: 8 acts, season 1 day 20 to season 1 day 81; 0 later acts follow within 90 days
   s1 d20 Annalie Reichard: tell (small) about Almud Almqvist, to Gustav Linder -> news.untold
   s1 d20 Annalie Reichard: lie (small) about Almud Almqvist, to Gustav Linder -> news.untold
   s1 d21 Annalie Reichard: interview (small) about Gustav Linder, to Gustav Linder -> interview.declined
   s1 d32 Gustav Linder: lie (small) about Arne Himlensendt, to Annalie Reichard -> news.told
   s1 d33 Gustav Linder: tell (small) about Arne Himlensendt, to Annalie Reichard -> news.untold
   s1 d37 Gustav Linder: lie (small) about the claim [Arne Himlensendt carries the creed of Church of Solmund], to Annalie Reichard -> news.untold
   s1 d37 Gustav Linder: tell (small) about the claim [Arne Himlensendt carries the creed of Church of Solmund], to Annalie Reichard -> news.untold
   s1 d81 Annalie Reichard: forge (own) about a account, to Gustav Linder -> forge.failed

--- seed 0, Torben Almqvist and Hedda Kronvald: 8 acts, season 2 day 7 to season 2 day 58; 0 later acts follow within 90 days
   s2 d 7 Torben Almqvist: tell (small) about Elske Almqvist, to Hedda Kronvald -> news.untold
   s2 d19 Hedda Kronvald: tell (met) about Almud Almqvist, to Torben Almqvist -> news.told
   s2 d19 Hedda Kronvald: lie (met) about Almud Almqvist, to Torben Almqvist -> news.untold
   s2 d19 Hedda Kronvald: argue (met) about the claim [Almud Almqvist carries the creed of Valorsmark], to Torben Almqvist -> argument.lost, pursuit.moved
   s2 d26 Torben Almqvist: argue (met) about the claim [Almud Almqvist carries the creed of Valorsmark], to Hedda Kronvald -> approach.refused
   s2 d39 Torben Almqvist: argue (met) about the claim [Almud Almqvist carries the creed of Valorsmark], to Hedda Kronvald -> approach.refused
   s2 d58 Torben Almqvist: lie (small) about Almud Almqvist, to Hedda Kronvald -> news.untold
   s2 d58 Torben Almqvist: tell (small) about Almud Almqvist, to Hedda Kronvald -> news.untold

--- seed 0, Elske Almqvist and Lenneth Almqvist: 8 acts, season 1 day 13 to season 2 day 22; 0 later acts follow within 90 days
   s1 d13 Elske Almqvist: oblige (met) about the office of Queen (Widow Regent if Almud eliminated), to Lenneth Almqvist -> duty.declined
   s1 d31 Lenneth Almqvist: lie (met) about Almud Almqvist, to Elske Almqvist -> news.told
   s1 d31 Lenneth Almqvist: tell (met) about Almud Almqvist, to Elske Almqvist -> news.told
   s1 d31 Lenneth Almqvist: argue (met) about the claim [Almud Almqvist carries the creed of Valorsmark], to Elske Almqvist -> argument.lost, pursuit.moved
   s2 d 2 Elske Almqvist: argue (met) about the claim [Almud Almqvist carries the creed of Valorsmark], to Lenneth Almqvist -> approach.refused
   s2 d19 Elske Almqvist: argue (met) about the claim [Almud Almqvist carries the creed of Valorsmark], to Lenneth Almqvist -> approach.refused
   s2 d22 Lenneth Almqvist: tell (met) about Almud Almqvist, to Elske Almqvist -> news.told
   s2 d22 Lenneth Almqvist: lie (met) about Almud Almqvist, to Elske Almqvist -> news.told

--- seed 2, Halvar Brandt and Kolbrun Thale: 4 acts, season 1 day 55 to season 1 day 56; 33 later acts follow within 90 days
   s1 d55 Halvar Brandt: argue (met) about the claim [Lisbeth Ehrenwall carries the creed of Löwenritter], to Kolbrun Thale -> argument.lost, pursuit.moved
   s1 d55 Halvar Brandt: accept (met) about a challenge, to Kolbrun Thale -> accept.declared, body.changed, capability.raised, duel.yielded
   s1 d55 Halvar Brandt: tell (small) about Magnus Vaynard, to Kolbrun Thale -> news.untold
   s1 d56 Halvar Brandt: lie (small) about Magnus Vaynard, to Kolbrun Thale -> news.untold

--- seed 2, Sigrid Torsvald and Vidar Haldorsen: 8 acts, season 1 day 1 to season 2 day 40; 0 later acts follow within 90 days
   s1 d 1 Sigrid Torsvald: oblige (wrote) about the office of Riskbreaker (doctrine-following — foil to Torsvald), to Vidar Haldorsen -> duty.declined
   s1 d 6 Vidar Haldorsen: oblige (wrote) about the office of TS Riskbreaker (Covert), to Sigrid Torsvald -> duty.declined
   s1 d42 Vidar Haldorsen: forge (own) about a account, to Sigrid Torsvald -> forge.failed
   s1 d57 Vidar Haldorsen: forge (own) about a account, to Sigrid Torsvald -> record.forged
   s2 d 4 Vidar Haldorsen: forge (own) about a account, to Sigrid Torsvald -> record.forged
   s2 d22 Vidar Haldorsen: forge (own) about a account, to Sigrid Torsvald -> record.forged
   s2 d25 Vidar Haldorsen: oblige (wrote) about the office of TS Riskbreaker (Covert), to Sigrid Torsvald -> duty.declined
   s2 d40 Vidar Haldorsen: forge (own) about a account, to Sigrid Torsvald -> record.forged
```

Files: `weights_rule.py` (the rule), `stageA.py`, `runA.py`, `runA2.py`, `A_result.txt`, `A2_result.txt`; `rec.py` (recorder), `patch.diff` and `patch_weights_module.py` (the patch), `stageB.py`, `after.py`, `B_result.txt`, `show.py`, `scenes_tight.txt`.
