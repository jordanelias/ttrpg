# Decisions C: people, houses and power

Nine open questions, decided on Jordan's delegation of 26 December 2026 ("have Opus run premise check, refer to precedents and
research, and scan overall videogame trajectory and previous rulings in order to decide best approach"). Each decision stands until Jordan
reverses it. Nothing here is built, and no stored value was changed.

**How "today" was read.** All runs are of `main` at 303638db (26 December, with the ninety-day season, petitions, marching, the food ruling
and per-cell casualties in it), under Python 3.11. "The three worlds" are the ordinary world at starting numbers 0, 1 and 2, run for two seasons with nobody
playing. Trials changed the game's rules in memory only. The audit's figures are quoted only where marked, since the audit read older code.

**How to read an id.** `A-` rows are Jordan's answers of 12 to 15 November, in
`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`. `ED-` rows are in `registers/`. `R` numbers are the time rulings in `ED-IN-0518`.

## The nine decisions

| # | question | decision | sure? |
|---|---|---|---|
| 1 | Who takes the lands of a great house with no heir | The house's own officers may claim the empty seat, and whoever wins the seat takes the lands with it. No outsider may fill it while an officer of the house lives. | high on the rule, medium on how often it is contested |

---

## 1. Who takes the lands of a great house with no heir

**The question.** When a duke, duchess, king or the head of any other body dies and no family member can inherit, who gets the lands?

**Today.** I had the Duke of Varfell and the Duchess of Hafenmark die on the first day of world 0 and ran two seasons (`_die`, the game's own rule for
a death outside a fight).

- Their eight provinces and the towns in them belong to nobody: 10 of 18 provinces and 23 of 40 towns have no holder at the end. (Two of the ten
  were empty from the start.)
- Nobody claimed anything. All six surviving officers of the two houses held their posts throughout.
- The only attempt on either seat was the King's, who on day 33 offered the Duchy of Varfell to Lisbeth Ehrenwall. Ehrenwall was at war with the King at the time. It came to nothing.
- After one season 6 people had heard that Hafenmark's seat was empty and none had heard about Varfell's; after two, 15 and 5. Nobody ever learned of either death.

The claim itself is written and works when made by hand (`queries/world_q.py::heir_of`, `inherited_from`). It is never offered, because the list of acts
forms a claim only for seats that have a list of titles (`decision/options.py:495`), and land has none. Only the royal family and one Altonian have
any family tie in the data, so a duke has no heir to find.

**What is already ruled.**
- A-58: "Seats pass with holdings." Jordan has already tied land and seat together for conquest.
- A-19: when the royal line fails, the crown goes to a race of claimants, and nobody takes it by right.
- `ED-FA-0080`: heirs may inherit a title. A-75 (births) and A-44 (a wider cast "plus kin") will in time give houses heirs.
- `ED-IN-0339`: the game is a contest among four powers, Valorsmark, Hafenmark, Varfell and the Church.
- Canon (`03_canonical_timeline.md`, The Settlement): the Crown is "first among equals", and "Ducal authority cannot be unilaterally overridden". The Duchess is "unmarried, childless, heirless".
- The data already holds the answer for one house: Hafenmark's seat may be claimed by the Duchess's three councillors, "a contested race and no order"
  (`rosters.yaml: successions`, marked as an assumption for Jordan).

**The options, each at its strongest.**
- *The superior takes them.* It is simple, it was law, and it keeps every acre held. English law sent land to "the immediately superior feudal lord", and for good to the
  King where it was held of the King directly ([Escheat](https://en.wikipedia.org/wiki/Escheat), opened). But here the superior of both dukes is the King, so two deaths would hand the King eight
  provinces. The four-power game would be decided by two funerals, and against canon's plain words.
- *Anyone may race for them.* The most drama. It is what happened at Jülich in 1609: the duke died without an heir, the Emperor sent an archduke to hold the land, two claimants marched in
  "in defiance", the local estates helped govern and swore to them, and the land was at last divided
  ([War of the Jülich Succession](https://en.wikipedia.org/wiki/War_of_the_J%C3%BClich_Succession), opened). But the game already gives outsiders that road: they may march (A-57, A-74). They need no second one on paper.
- *Nobody takes them* (today). The house dissolves and the map fills with holes that nothing refills.
- *The house's own officers claim them.* It keeps the house in the game, makes its officers matter, gives a player in a minor post a sudden road upward, and leaves outsiders the choice of
  force, bribery or backing a claimant.

**The decision.** *When someone who holds a great seat dies with no family to follow them, the seat falls to a contest among the people who hold that house's own offices, and
whoever wins the seat takes the lands that went with it. No outside lord, the King included, can hand the seat to someone else while any officer of the house is alive; they can only persuade, buy or
march.*

Three plain consequences. Family comes first, in the order already built (husband or wife, child, brother or sister, parent). A lesser lordship inside a house goes back to that house's head, who grants it
again: there the superior and the house are the same side. If a house has nobody left at all, its lands stand empty until taken by march.

**How it is built.** One rule replaces a list.
1. For a head seat with no living heir, the claimants are the holders of that faction's other seats. This is read from the offices data, so the hand-written row for Hafenmark is deleted and Varfell, the Guilds and
   every party founded in play are covered. The King's own list stays (A-19).
2. The dead holder's land passes with the claim: `inherited_from` answers for whoever now holds the seat the dead person held, and the act that opens the seat opens the lands in the same write. A half-won claim holds both for the
   same term.
3. `confer` stops filling a head seat that is "elected" while that faction has an officer. The rules file already names this narrowing as owed.
4. News that a seat is empty reaches everyone, as Jordan ruled (A-32). The fault that hides it is number 3 in the audit's list and must be repaired first, or nobody claims.

**Depends on.** Fault 3's repair. Question 4 below, for houses that run out of officers. A's answer on marching into land that nobody holds: I assume it stays allowed.

**What would prove it wrong.** Kill both dukes at the start of worlds 0, 1 and 2 and run four seasons. It is wrong if a seat with living officers stands empty for more than two seasons in most of them; if the
same office wins every time (the race is then no race); or if fewer than two people ever claim the same seat, since then there is no contest to watch.

**How sure.** High that the lands must follow the seat and that the King may not simply take them: ruling, canon and an existing row agree. Medium on whether enough officers will claim: in the audit's older version three did for
Hafenmark once they were told, and I did not repeat that on `main`.
