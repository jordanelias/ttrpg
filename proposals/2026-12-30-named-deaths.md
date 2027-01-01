# Named people dying of illness, old age and murder

## Status: APPROVED by Jordan, 2027-01-01 (`ED-IN-0631`), as amended below for `ED-WR-0137` and `ED-FA-0129`. Lane WR, for `ED-WR-0125`. Not built yet. One critic read it before the amendments, not after.

Jordan, 30 December: named people should die more often, by illness, old age or murder. Nobody named dies in battle
(ED-898), and that stands.

## What happens now (main at `f8dce6502`)

46 named people begin a game, aged 13 to 66. Illness and old age are already on (`fixtures.py`: `illness_rate` 0.04,
`age_step` 0.001), but a bout kills only somebody already weak, so it takes two bad bouts within about three seasons.

| natural deaths in one world | after 3 years | after 12 years |
|---|---|---|
| now | 0.47 (4,569 modelled worlds) | 3.6 of 46 (1,249) |
| proposed | 1.1 (3,000) | about 8 of 46 (estimate; 8.8, from 1,213, with the winter change that is dropped below) |

These are from a model of the illness step built from the engine's own functions, checked against the real step in four
worlds. Wounds are left out, and hunger only bounded. No full season has been run at the proposed setting.
The comment in `fixtures.py` that says two deaths in three years was true of the older code and is stale.

Murder exists as an attack out of hatred. In world 0 over two seasons the test for it was asked 447 times and passed none:
83 times the hatred was there, but not the reason (a rival, or a wrong of one's own).

## Proposed, in order

1. **People to fill the gaps come first.** JOINING has landed, but it fills only posts that are appointed, so it does not
   replace everyone who dies. `ED-FA-0141` and `0142` (emptied posts can be filled, by people generated where needed) are
   being built, and land before any of this.
2. **Old age.** `age_step` 0.001 to 0.002, and the stale comment put right.
3. **Illness.** Not a silent roll on the healthy young. An outbreak in a town should be able to kill: its card now stops one
   point short of the weakness that lets a bout kill (`matter.py`, the sickness card). It lowers a whole household, so what it
   does to crowds is measured first. A heavier winter was tried and dropped: it adds about a tenth of a death in three years.
4. **Murder, as its own later piece.** Somebody in a live plot who also hates its target gains a reason to kill. This amends
   ED-FA-0118 ("no murder is added") and A-16 ("yes, rarely") by Jordan's newer word. When tried for one season it formed one
   attack, refused because the two were not in one place, so reaching the victim must be solved too. Read two seasons over eight
   worlds. Never without a motive; always leaving something to find.

## What would show it wrong

- Natural deaths, read from the illness step alone over many worlds: under 0.8 or over 1.6 in three years.
- Twelve seasons in three worlds beside the present settings: more seats empty over a year; a great house with no living
  claimant; the cast more than a tenth smaller.
- Any murder by someone with neither a wrong nor a rivalry, or by someone who does not hate the victim.

## The three rulers

Duchess Baralta, Duke Vaynard and King Almqvist are largely safe from death for their first six to eight seasons, and hard
to kill after that without a coup or a major plot (`ED-FA-0129`). Old age, illness and murder all respect it. It is built
as one rule about a ruler's safety, not as an exception written into each of the three.

## When the player's character dies

Jordan, 1 January 2027 (`ED-WR-0137`): "world persists, player's place in world depends on character they're inhabiting".

- The world goes on exactly as it is. A death ends neither the game nor the world.
- The player takes up another living named person of age. Kin, sworn followers and close friends of the dead are shown
  first; anyone else may be chosen.
- They take that person as they are: post, home, ties, wants, memory, and what they have heard. What the dead knew goes
  with them, unless they had told it.
- This replaces the rule that only an heir or a sworn follower may carry on and that the game otherwise ends
  (`rosters.yaml`, `continuation_ties`). That list becomes the order in which people are shown, with kin and close friends added.

**It is wrong if** choosing one person or another changes anything in the world before that person next acts; if a game ends
at a death while any named adult lives; or if the player is shown anything that the new character had not seen or heard.
