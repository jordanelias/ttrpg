# A demand that answers the wrong (after its one critique)

**Today.** Before war a head asks for: a place taken; whoever took a town or killed one of theirs; a place their house once held and claims; else any town on the border. That last is what every other wrong comes to. In world 1 the King's quarrel with Varfell was duels, lies and a plot. He asked for Grauwald "for their own people there", nobody answered, and it was war. The house asked can only give up a town.

**The change.** What is asked, in this order:

| the wrong | what is asked | it is met when the one wronged has heard that |
|---|---|---|
| one of theirs is held | that the person be let go | they are free |
| a place was taken, or is claimed (as now) | the place | that house no longer holds it |
| otherwise the gravest wrong with a doer, of weight 1 or more (a killing, a taking, a dismissal, a wound, a plot, a forgery) | that the doer answer for it | the doer has been judged for it, or is dead |

- **What the house asked may do.** Give up the town (as now); pardon the captive, by whoever holds the seat they are held on; open a case against the doer, whose friends then hold that against the lord as they do today.
- **Met, it is no longer asked for and no last straw rests on it.** The wrongs still count in the quarrel itself, so a house that goes on giving offence is asked again.
- **An arrest alone meets nothing**, or a day in a cell would settle a killing. Nor does a dismissal.
- **The doer is the head asked.** They cannot judge themself. Only the settlement paper (#1258) can answer it.

**What is lost, on purpose.** No house demands a town merely because it is near, has grain or has friendly people. Wars for land then come only from land taken or once held. A quarrel of nothing but small wrongs (lies, levies) has nothing to demand, so it never comes to war by itself.

**Left out.** The demander choosing among several fitting demands; a misfit demand held against them (none can be made any more); stopping a thing still going on; owning openly to a lie. A starting card's demand stays as its page names it.

**How it would be shown wrong.** Worlds 0 to 5: what was asked beside the wrong behind it; how many demands were met, and by which act; wars before and after.

**Coordinator's answer (2027-01-01), agreed, no second critique.** Put back: (a) a place may also be demanded where the gravest wrongs were done to that town or to the demander's own people in it, or a claim to it has been laid by the disputed-town act; friendly people alone are no ground. (b) Fourth: a quarrel of lesser wrongs still going on asks the sworn word to stop, by a promise papers already carry; met by the oath, broken it is a fresh wrong; no such promise (a lie), nothing asked. Order: captive; place; doer; word to stop. Three starting-deck demands not of these kinds must still stand. Build after grants. After that: gifts of land with a reason (a service done to the giver; a claim of theirs to that place; a man worth winning only where his help bears on something in hand: a refused demand, a war, a vote), price unchanged, reason in the telling.

**War session's answer, agreed.** (1) The demand says what is asked; for the word to stop, the HEAD ASKED draws up the settlement with that promise added (`ALSO_KEY` binds its maker only). (2) A settlement accepted ends the whole quarrel, so kind 4 met clears everything before it, kinds 1 to 3 only the demand. (3) `choose.settling_term` charges the demander a town's worth: make it the worth of the thing asked (`theirs_worth`: town, kin, post; a promise cheap); no second cost beside it. (4) "Still unanswered" as cheap as `_still_theirs`; also used by the spent war (`quarrels`). (5) A post lost at their own head's hand also answers for the doer, for as long as it is not given back. Build from main after #1258 merges; leave `last_straw`, `war_stage`, `presses` to the war session.

**Coordinator's limit.** For a killing only judgment or the doer's death answers, never dismissal. For a plot, forgery, wound or taking, loss of the post answers while it lasts. A breach of the oath to stop weighs as a broken oath (so BROKEN_OATH must take the settlement with its added promise).

**Disputed-town session.** Claim = CLAIM_MOOD Proposition seated at boot (`claim:fac_varfell:terr_T11`, `when` < 0, names LAND); accept any age, no act behind; `standing_claims` entry in harms_between has a Proposition id in no ledger; keep the word "claim" (their war_stage reads it). Places in order: taken, claimed, town where the gravest wrong was done. Rewrite test_the_town_a_head_asks_for_says_why_they_want_it. Their ED-SE-0127/0128 PRs come first.


**2 January: the thing itself (coordinator; the starting-deck session's list).** A demand must be able to ask for goods, a price, a post, an act undone. Reading the wrong itself gives it, with what is already in the game: `person_q.put_right(p, doer, kind, to, since)` answers "have they put that wrong right since", by help to whoever was wronged, by building up again, or by land given back. So:

| the wrong | asked | met when the wronged head has heard that |
|---|---|---|
| one of theirs is held | let them go | they are free |
| a place taken, or claimed | the place | that house no longer holds it |
| a death, a taking of a person, a wound, a plot, a forgery | the doer | judged, or dead; except for a death, out of their post |
| anything else done to a town, a person or the house: goods taken, a work or books spoiled, a post taken away, an oath, a case | that they make it good | `put_right`: goods sent to that town, the work built up, a post given, the oath let go, the person helped |
| a wrong still going on | their word to stop, in the settlement | the oath is sworn |

The demand names the wrong (its kind) and whom it was done to; the words of it come from the kind. Nothing is counted in coin. A head whose page on the card asks for more (a check of the count, a family sent home) has that from the card.
Cards: 1, 2, 3, 8, 10, 12, 14, 15 make it good with goods; 9 with a post; 11 an oath let go; 6, 7 a person, the card's own; 4 their word to stop. The Confessor makes no house's demand today (7, 12).
Traced cases (deck session): five demands in four worlds asked for a town over salt, grain or posts.

Deck session, 2 Jan: agreed. `touched` is right on every dated deed. Goods count only when sent to that town after the last such wrong; one sending answers two wrongs to one town; two dismissed men need two posts. sworn_twice's doer is Falkenrath (p_npc_081), touched fac_valorsmark: the demand is still her head's to answer. bread_for_the_north (petition.ignored) is no harm and brings no demand. Cards 4, 6, 7, 12 have no dated deed: left to talk and courts.

**After the code's review (2 January).** Mended: whoever made a demand hears, wherever they are, of what may meet it (goods come, a post given, a judgment); a judge who sentences somebody else has not answered for themself; a crowd is of whatever house it sides with, so wrongs done to one's own people in another's town count; a wrong to a house is made good by help to its head or its towns; the house asked is offered a captive's pardon and a post to give.

**What would take the Duke, or the Duchess, to war in their own right (asked by the coordinator; nothing built).** In six worlds of ten seasons every war was the King's. From the written quarrels, each holds what another wants:

| | wants, and who holds it | why it does not come to war today |
|---|---|---|
| The Duke | of the Duchess: Halvardshelm, claimed for 27 years; the salt of Sundfjord; the struck families of Gransol. Of the King: the two posts; the bread sent north; the southern Einhir of Stillhelm | his wrongs are light ones (a third of a grave one each), and a last straw must be grave. He serves the crown openly while he weakens those who could stop him, so he is the one who should go last, and against the Duchess first |
| The Duchess | of the King: the grain of Rendstad, and the throne she believes is hers by right. Of nobody: land | she has one old wrong and no claim on paper. She tries another lawful road when blocked, so what should take her to war is a lawful road shut in her face: her claim refused by Parliament, or the Church's blessing refused |

Two things would follow, for whoever takes them: a demand refused outright, in so many words, counts as a straw (the war session's); and her claim to the throne, made and refused, is a wrong of its own. Neither ruler should go to war in most worlds.
