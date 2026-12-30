# Named people dying of illness, old age and murder

## Status: PROPOSED. Held for Jordan's word. Lane WR, for ED-WR-0125. Read by one critic; its changes are in.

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

1. **JOINING lands first.** Nobody new enters the game until it does, and seats already stand empty. It fills only posts
   that are appointed, so it does not replace everyone who dies.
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

## For Jordan

When the person you play dies, may their family carry on? The rule today (`rosters.yaml`, `continuation_ties`) lets an heir to
their seat or a sworn follower carry on; with neither, the game ends. At the start 40 of the 46 have neither (worlds 0 and 1).
Recommended: yes, near kin of age, after heirs and before followers. Few family ties are written yet (5 of 46 people),
so it helps little until the plan's CAST card lands.
