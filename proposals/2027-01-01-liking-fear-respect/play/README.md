# The play before landing 1

## Status: working files for a PROPOSED and HELD design. Delete this folder when landing 1 merges.

Tells whether fear and respect, worked out on worlds the game has played, still behave as `../01_FOR_THE_BUILDER.md` says. It reads; it changes nothing in the game. Three worlds take about 12 minutes of play, and the readings under a minute.

Run from this folder:

    export WORLDS=/some/empty/folder PYTHONHASHSEED=0
    for s in 0 1 2; do python play.py $s 4 & done; wait
    python ask_game.py          # who may dismiss or take whom, asked of the game itself
    python probe_design.py      # season by season; add drop=dead to leave out "believed dead, not feared"
    python probe_orders.py      # each real order to a named person, by today's rule and by this one

**Run it** once main holds the war (#1173), the lies work and the rulers' first-day dislikes, before landing 1 opens.

**Go on only if**, in each world: the rulers respect one another on the first day, and after four seasons their mean is no lower than 1.5; six people or more are somebody's most feared; respect follows place at .80 or less; and with the lies work in, leaving out the dead (`drop=dead`) changes who most fears the King by fewer than three people.

## The "before", main at e620d18c5, 1 January 2027

| after four seasons | world 0 | world 1 | world 2 |
|---|---|---|---|
| rulers' mean respect for one another (first day 2.13) | 2.42 | 2.02 | 2.99 |
| respect follows place | .69 | .74 | .78 |
| pairs in contempt, of 2,070 | 81 | 105 | 139 |
| most feared: how many different people | 8 | 9 | 7 |
| after one season, people who fear the King most: with the rule about the dead / without it | 9 / 19 | 9 / 20 | 11 / 20 |

- False rumours of the King's death are what parts 9 from 19. Until the lies work lands, the fourth test above cannot pass.
- Of 18 real orders to named people, fear and respect together change the answer to 1 as it stands, and to 9 if the order would hurt a friend (that harm is invented: orders do not yet say whom they hurt).

## Read again, main at 381654d0b, 1 January 2027: the war, the lies work and the judge's mend are in

| after four seasons | world 0 | world 1 | world 2 |
|---|---|---|---|
| rulers' mean respect for one another (first day 2.11) | 2.91 | 3.87 | 2.83 |
| respect follows place | .75 | .69 | .76 |
| pairs in contempt, of 2,070 | 89 | 106 | 86 |
| most feared: how many different people | 7 | 7 | **5** |
| people who fear the King most: with the rule about the dead / without it, after one season | 20 / 20 | 21 / 21 | 18 / 18 |

- **Three of the four tests pass in every world. One fails in world 2**: five people are most feared there after four seasons, and six were asked for.
- False rumours of the King's death no longer matter: in no season of any world does the rule about the dead move more than one person.
- Of 58 real orders to named people, fear and respect change the answer to 13, and to 16 if the order would hurt a friend.
- A skill somebody is believed to have no longer counts as a good mark (`../01_FOR_THE_BUILDER.md` section 1).
