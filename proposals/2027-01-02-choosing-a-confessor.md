# The cardinals choose the Confessor

## Status: BUILT (ED-FA-0182, 0183; that they choose is ED-FA-0178; how it works is invented, for Jordan to correct)

The Confessor names the cardinals, from the clergy. The cardinals choose the Confessor. Today they do not: when the seat falls empty, the first officer of the Church whose claim succeeds has it, a parish priest as readily as a cardinal.

## What a player sees

1. **The Confessor dies or lays the office down.** The word travels as it does now.
2. **The day is fixed by custom, not by whoever moves first:** in the season after the seat falls empty, as soon as the cardinals can ride to the Church's seat.
3. **Until then anybody of the clergy who holds a Church post may stand.** It takes saying so, and cannot fail; but nobody stands as readily against somebody they would sooner see in the seat than themself.
4. **Until then everybody works on the cardinals:** those who stand, and any lord who would sooner have one than another, by the means anybody has. Each cardinal's mind is their own.
5. **On the day, each cardinal there gives one vote** to whoever they think best of those standing: nobody who has wronged them if there is another; then what they feel for them, any oath to them, and how able they think them for that seat. It is what a voter in Parliament weighs, and each vote keeps its reason. A cardinal who stands votes for themself. If nobody stood, any cardinal may be chosen.
6. **Most votes wins.** The new Confessor lays down the post they had and takes the Church's lands and papers with the seat. How each voted is known, as a vote in Parliament is. Those who stood and lost hold it against the winner.

## When it does not go smoothly

- **A tie.** They vote again at once, and this time nobody may vote for themself. If that is level too, the second vote of whoever has been a cardinal longest decides; of two alike in that, the elder's.
- **A cardinal's seat is empty.** Those who remain choose, since only a Confessor can fill it. Somebody merely acting for a cardinal has no vote. One cardinal chooses alone. With none left, the seat goes to the clergy by claim, as today.
- **Whoever is chosen is on the road.** The seat is theirs when they come in. If they can no longer take it, the cardinals are called again.
- **A cardinal is held, or on the road.** The others go on without them. If none comes, they are called for the next season.
- **Somebody who stands dies or is barred from office** before the day: they are struck off. Somebody in prison may still be chosen, which gives the Church a reason to get them out.

## For the builder

- **The seat's row says who chooses** (`offices.yaml: posts`, the table #1276 extends): `from: clergy`, `given_by: {voices: [the four cardinals' posts]}`. The code reads that and never `conferral: elected`, which the jarls', guilds' and communes' seats share. It serves the seat at the head of a house and no other. **The jarls and the knights need more than a row:** a row goes by the post's name, and the King's own duchy is a "Duke" too; the one chosen lays down every post of the house, so a jarl would lose their town; and Varfell's seat stands on the whole duchy, so jarls in four towns would all count as there.
- **Standing is `succeed`** on such a seat, undrawn. It writes the name on the seat's Date and opens nothing. Who may stand and what a claim opens are one test today (`gate.may_claim`) and must be two; whoever already stands is not offered it again.
- **The Date has its own key,** or the calendar takes it for a court with no judge and puts it off, or for a motion, which lapses without its mover (`loop/calendar.py`).
- **The winner opens their own seat,** licensed by the count on the Date, as Parliament's count licenses a post's emptying. `may_elect` cannot do it: it refuses an actor who is the one chosen, and a cardinal who has laid down their post no longer sits in it. Laying down the old post and taking the dead holder's lands then stay the winner's own writes, in the same write.
- **The vote** is `voter_weighs`, which Parliament's count reads too, and `able_at`; never `fit_term`, which ranks anybody who already holds a post behind a stranger.
- **Wrong if:** with two standing and the cardinals preferring the second to stand, the first wins; a cardinal of name is in the room and the day ends with the seat empty; or the seat is opened by a claim while a cardinal of name lives.
- **Left out:** whether a Confessor can be removed (before Jordan).

*One critic read the first draft of this page, and one reviewer the code; what they found is mended, and nobody has read either since.*
