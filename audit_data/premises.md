# Premises the game is making, and what happened when each was run

Regenerate the numbers (from /home/user/ttrpg/audit_data), with `PYTHONHASHSEED=0` before each:
`python harness/premise_quick.py` (war heads, a letter) · `python harness/premise_counts.py` (long-run counts) · `python harness/metrics.py` ·
`python harness/battles.py mass fights` · `python harness/forced.py forced_rare 4 "disband_unit,discharge_troops,order_unit,pardon,craft,sabotage,knot,interrogate,thread_read,succeed,arrest,seize,riot,capture,warrant" kill` · `python harness/folded.py`.
The requirement rows come from `python -m engine.season.harness.register --requirements` (copy in `requirements_register.txt`: of the nine, 3 met, 5 partial, 1 not met, by the register's own count).

Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e. "Long runs" = the realm as built, nobody seated: seed 0 for 16 seasons, seeds 1 and 2 for 8, seed 3 for 2 (34 season-runs,
65,236 acts). Counts from `python harness/probe_late.py`, `premise_counts.py` and `metrics.py`. Acts written into the world at build are not counted.

Each entry: the premise in plain words · the smallest run that shows it · what happened. No verdict is given; "seen" means the thing happened at least once in that run.

## From the requirements register

**P1. What one person does sets off what another does.** Run: long runs, acts whose logged prompt is another person's act or its event.
Happened: 15,676 of 65,236 acts were prompted by another person's act; 3,987 by the actor's own; 8,407 by an event with no person behind it; the rest record no prompt.
Examples: the King's order to Magnus Vaynard (`dispensation.issued`) → the guard of the King `comply` the order; an order ignored → Torben Almqvist `tell` / `lie` to the King about it.

**P2. What someone learns changes what they do later.** Run: long runs, which question each deliberation answered.
Happened: 53,956 of 57,565 deliberations were asked by a claim that had just landed in the person's memory (`claim_landed`).

**P3. Something learned in one stretch of a season changes a later stretch.** Run: long runs; act days.
Happened: acts are formed on days across the whole season and many are prompted by events of earlier days (see any season of the chronicles). Not isolated from P2 by a control run.

**P4. Every verb in the table gets used.** Run: long runs, plus the forced runs.
Happened: no. Never offered on any sheet in the long runs (6): craft, interrogate, knot, sabotage, succeed, thread_read. Offered, never tried (2): pardon (1,195 rows), seize (28). Tried, never once done: arrest (3), capture (5), disband_unit (1), form_unit (1), order_unit (1), surrender (247).
Forced: `succeed` fires once a seat is vacant (the King killed); `riot`, `seize`, `capture`, `warrant`, `sabotage`, `thread_read` can be put through the rules by hand; `craft` refused 165 of 165; `knot` raises `Unspecified` (no effect written for it); `arrest` passed 0 of 175 tries, so nobody was ever held and `interrogate` and `pardon` could not be tried at all. `craft` and `thread_read` are switched off in the shipped settings (`withheld_verbs`).

**P5. Different people, in different positions, choose differently.** Run: long runs, acts by person.
Happened: yes in mix. Example from the first 14 season-runs: the King `issue` 336, `confer` 123, `dispatch` 104 of 1,196; Magnus Vaynard `evade / defy` 60, `construe` 54, `march` 27 of 468; Carin Vedel (copyist) `forge` 86, `interview` 77, `argue` 77 of 573. The person who forged most in that sample formed 704 forgeries. `forge` is the most tried verb overall (15,441).

**P6. The same world with another seed tells another story.** Run: long runs, season 1 hashes and counts.
Happened: all four seeds differ (hashes in logs/seed*.log); wars declared in season 1: 4, 4, 2, 3.

**P7. The same seed twice gives the same world.** Run: seed 0 twice, and once with another PYTHONHASHSEED; compare `World.content_hash()` per season.
Happened: yes: identical hashes in every repeat, across PYTHONHASHSEED 0 and 12345 (2 seasons) and across two runs of seed 2 (5 seasons). See stress.md.

**P8. A roll gives a graded result, not only yes or no.** Run: long runs, degrees on events.
Happened: yes: Failure 8,906, Partial 1,858, Success 3,162, Overwhelming 2,317.

## From this week's features

**P9. Only the head of a faction can start a war.** Run: `premise_quick.py` (ask `gate.may_declare` for every person and faction; put three declarations through the rules).
Happened: yes. Declare: Altonia only Zoe Palaiologina; Church only Arne Himlensendt; Hafenmark only Inge Baralta; Löwenritter only Lisbeth Ehrenwall; Valorsmark only Almud Almqvist (the King); Varfell only Magnus Vaynard; Guilds, Restoration Movement, Schoenland: nobody. The Royal Marshal and a copyist were refused (`declare.refused`); the King's passed (`war.declared`).
In the long runs a declaration costs nothing visible in advance: 2 to 4 wars are declared in season 1 of every seed.

**P10. A war that is declared is fought, and can end.** Run: long runs, wars and fields.
Happened: fought; ends sometimes, by letting go. 17 declarations, 24 fields won, 19 lost, 107 unopposed. A war ends when its last pledge holder `release`s it: by the end of the runs 4 of 6 wars in seed 0 (16 seasons), 1 of 4 in seed 1, 0 of 3 in seed 2, 0 of 4 in seed 3. No `peace.*` or `war.ended` event appears in any run.

**P11. An army is raised before it marches.** Run: long runs, `recruit`, `form_unit`, `assign_troops`.
Happened: hardly. `recruit` 5 tries (2 done) on 686 rows offered, `form_unit` 1 (refused), `assign_troops` 2 (1 done), the first of them in season 7 to 9 of seed 0. The armies that march before that are the ones written into the world at build. Forced, the three verbs do work (stress.md).

**P12. A letter takes days to arrive, and nothing happens at the far end until it does.** Run: `premise_quick.py` (a season where only the King acts and only writes to Magnus Vaynard).
Happened: yes. The King's order was made on day 1; Vaynard read it on day 7 (a rider's road of 6 days). No order row to the Katepano (Altonia) was offered to the King.

**P13. A journey takes days.** Run: long runs, days between the act and the arrival.
Happened: yes: arrivals mostly 7, 10, 14, 21, 28 or 30 days after the act; 3 arrivals the same day.

**P14. An order can be obeyed or refused.** Run: long runs, `comply`, `evade / defy`.
Happened: both, plus more: `compliance.given` 399, `compliance.failed` 544 (the person tried to obey and lost the roll), `dispensation.ignored` 339, `compliance.deferred` 144, `compliance.withheld` 124.

**P15. A petition reaches a council and the council decides it.** Run: long runs, petition → docket → determination.
Happened: in part. `petition.filed` 752, `docket.formed` 349, `matter.carried` 157, `matter.determined` 37.

**P16. Taking goods for the Crown needs a council's licence.** Run: long runs, `requisition`.
Happened: the refusal is real: `requisition.unlicensed` 678 times against 13 `requisition.taken`.

**P17. A person can forgive a wrong, and it changes how they stand toward the wrongdoer.** Run: long runs, `forgive`.
Happened: yes: 47 done, 24 partial, 137 lost the roll; `stance.moved` rewrites the forgiver's stance. Forgiving can fail a roll.

**P18. The player is told what became of what they chose.** Run: the three seat plays.
Happened: in part. Each stop lists the earlier picks with a fate (ran, refused, waited, gone) and, where there is one, the event and degree. Over the three seats: the King was shown ran 24, refused 34, waited 16, gone 1; Magnus Vaynard ran 13, refused 10, waited 18 (17 of them "not_begun"); Carin Vedel ran 27, refused 11, waited 7. Vaynard's `declare` picks appear as "ran" with an empty outcome list. A refusal names its event kind (`give.unlicensed`, `case.refused`), not a reason in words. Each file ends with news never shown at any stop and with what the world records the seat did.

**P19. An army struck on the flank or rear, or surrounded, breaks.** Run: `battles.py mass`, section 1.3 (20 seeds each, with same-number controls on the front).
Happened: yes: front and rear 20 of 20 broke, surrounded 20 of 20, three sides 19 of 20; controls with the same numbers all in front 0 of 20. The defender breaks having lost 2 to 4 men of 3,200.

**P20. The bigger army wins.** Run: `battles.py mass`, 1.1 and 1.2.
Happened: with orders of battle, 10 to 1 always won and held; 2 to 1 did not always. With headcount sides (what the season fields), large fields can end in 2 ticks with under 1% lost. See battles.md.

**P21. A fight under blood terms ends at blood; under death terms people die.** Run: `battles.py fights`.
Happened: under blood terms, 0 mortal wounds in 200 fights; under death terms, 9 to 31 of 40 ended in a death. In the long runs a death by violence is rare (metrics.md).

**P22. When a seat's holder dies, someone succeeds.** Run: the King killed in season 1 (stress.md).
Happened: Lenneth Almqvist claimed King and Duke of Valorsmark on day 56. The dead King's territories stood with no holder and no faction. See stress.md.

## The owner's ruling being built elsewhere

**P23. A town is fed or not without anyone acting.** Run: `python harness/longrun.py 0 8 runs/NobodyActs NobodyActsSeat` (nobody chooses anything).
Happened, as the code stands at this commit: towns starve with nobody acting: starving towns by season 0, 5, 17, 30, 28, 29, 31, 21 (of about 40); people 100 → 95 (season 7) → 88 (season 8). The branch that changes this was not given to this run.
With everyone acting, the same: in seed 0 persons fall 100 → 96 (season 8) → 90 → 82 → 79 → 74 (season 12). Most of the dead are town populations (from season 8); named people among them include Kolbrun Thale, Maret Uln, Wilhelm Voss, Lisbeth Ehrenwall, Gustav Linder and Njal Torberg (`python harness/probe_deaths.py`).
