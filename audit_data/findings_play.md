# Findings: playing the game (gameplay possibilities, and the player's seat)

**Verdict: a player can already change the world, but cannot yet form a plan, carry it out and read why it failed.** The first thing a
plan needs is usually missing from the list, or stands on it beside a chance of success although the rules will always turn it away; and
when it fails the player gets the name of an event, not a reason. One of my four plans reached a real turn (I beat a rival's leader in the
field and took her prisoner). None reached its goal, and none changed the war map or the holder of a single town.

Written 26 December 2026 by the gameplay critic, alone. Everything was seen on the snapshot (commit 99fcb21e) unless a cell says otherwise.
`origin/main` (cfdf0bdd) does not yet hold the ninety-day season or this version of the player's seat, so for the seat there is no newer
code to compare with; where a finding is in code `main` also has, the cell says so.

## What I played

I sat in four seats, two seasons each, choosing by judgment at every stop. No written rule chose for me. The three rule-played seats
in the data (King, Duke of Varfell, copyist) were read as well.

| | seat | seed | my plan |
|---|---|---|---|
| 1 | Arne Himlensendt, the Confessor, head of the Church | 0 | make the Church and the Crown agree; stay out of the wars |
| 2 | Njal Torberg, the Military Jarl of Varfell | 1 | become Duke of Varfell in Magnus Vaynard's place |
| 3 | Almud Almqvist, the King | 0 | end the wars by agreements and peace letters |
| 4 | Inge Baralta, Duchess of Hafenmark | 2 | win a war |

How to replay any of them: `harness/hand.py` (the seat; it waits for one answer file a stop), the answers and logs in `plays/`, and
`harness/look.py`, `news.py`, `cov.py`, `tally.py`, `offer_stats.py`, `give_probe.py` to read them. The same answers give the same world.
