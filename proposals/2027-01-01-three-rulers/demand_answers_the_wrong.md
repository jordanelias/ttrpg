# Three rulers: where it stands (2027-01-02, paused by Jordan)

**Pushed.** #1264 accord (joined for a run; push no joins). #1271 grants and land, stacked on it, reviewed, 349 tests (push no joins).
**Pushed as branches, no pull request yet.**
- `claude/v19-heads-not-forgotten`: a decided case keeps nobody's memory full; nobody hears that a throne is empty from a motion. Reviewed once, findings mended. STILL OWED: result of the 36 nearest test files (scratchpad hf_j.log); world 0 played with the fix (h0.log) and on main (m0.log), for the time of one season before and after and whether anybody still loses the heads (lines LOST, GONE, SWELL); then the pull request.
- `claude/v19-a-plea-has-a-cause`: stacked on grants; reviewed, nothing found; 59 tests; body text in scratchpad pl_body.md. Needs #1271's head joined in, then the pull request.

**Next, in order.**
1. The two pull requests above.
2. The demand that answers the wrong (below), from main once #1258, the disputed-town work (ED-SE-0127, 0128) and grants are on it. No second critique.
3. Gifts of land with a reason: a service done to the giver; a claim of theirs to that very place; a man worth winning only where his help bears on something in hand (a refused demand, a war, a vote). Price unchanged, the reason in the telling, a holder left with none knowing why. A few gifts in six worlds is the aim; none in one world is no fault.
4. Report worlds 4 and 5 (e4, e5). Worlds 0 to 3: accord taken by the Grand Master 4 of 4, the Restoration's head 2 of 2, the Duchess and the Duke 0 of 8; one war (world 1).
5. Check in an ordinary played world that a house settling a demand can hold an accord with the same head (holds on a hand-built quarrel).
6. Later: the rest of the Confessor's parts (penance, barring, the PENALTIES card); `cause_against` joined into `offer_weighed`; H, I, J, F; final worlds.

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
