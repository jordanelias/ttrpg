# State of the game on the night of 24 December, for Fable's assessment

## Status: REFERENCE — written by the coordinating session for one reader. It decides nothing and is deleted when the assessment it feeds is replaced.

Jordan's request, verbatim: *"Based upon current state of affairs with all the different sessions,
pass information for Fable to comprehensively assess in order to figure out the next best steps for
building out the game as a videogame/simulation to achieve the nine requirements."*

**How to read this.** Everything below is what sessions reported. A line marked *(verified)* is one the
coordinator ran or checked itself; the rest is a session's report, not re-run. Treat every number as a
lead and re-measure what your argument rests on.

## 1. The nine requirements

Owner: `engine/season/requirements.yaml`; read with
`python -m engine.season.harness.register --requirements`.

On main `b13c5e1b` it prints **met 3 (R-02, R-03, R-09) · partial 5 (R-01, R-04, R-06, R-07, R-08) ·
not met 1 (R-05)** *(verified)*. ⚠ Those rows are **stored readings taken on main `191d1e9d`**, before
about a hundred merges today. The register checks that each status matches its recorded conditions; it
does not re-run them.

The later baseline reading (READ-2, at `806545a9`, also before today's later merges): R-01.a, R-04.a,
R-04.c5(i), R-05.a, R-05.b, R-05.c and R-06.a do not hold; R-08.a was not printed. R-01.a read 90 of 97
arcs at seed 0 and 94 of 97 on two of three seeds (failing ARC-43, SCN-03, SCN-13).

Conditions last recorded as failing or unread: R-01.a; R-04.a, c2, c4, c5; R-05.a, b, c; R-06.a;
R-07.c, d; R-08.a.

## 2. What is on main now

Plan: `workplans/valoria_workplan_v17.md` and `_part2`…`_part5` (part 5 is only on
`claude/ecstatic-meitner-s2rpsu`, PR 774, not merged). Claims table and hourly state:
`proposals/2026-12-24-coordination/claims.md` on that branch. Design inputs: `20_reconciled.md`,
`10_decisions.md`, `11_time.md`, `12_verbs.md`, `13_content.md`, `14_days_design.md` beside it.

About 130 pull requests (776–888) merged on 24 December *(verified)*. By area: what is noticed, told and
believed; offers and prompts; orders, warrants, courts, offence rows; bonds, pledges, peace by letter
or envoy, accords; challenges, occupation, armies; hunger, dearth, work, goods, migration; troubles,
eras, the ending; the season's card draw; places, buildings, map, people and aims; refusing impossible
acts (in the last run); about ten premise-check corrections.

**Test state.** Each batch was run in full against its base and merged only where no failure was new
*(verified)*. About 27 tests fail on main itself: stored hashes and counts nobody has re-recorded (one
pass is owed), and real reds — `test_cr17_odds_weighting` ×3, `test_regard_unit` strong loyalty,
`test_in62` pursuit share, `test_staged_goals` ARC-47 (its petition finds no court to be carried to),
governance `24d_i`, six mass-battle partition tests, one fraction-of-a-pitch contact test.

## 3. The ninety-day season (branch `claude/days-spine`, PR 813, NOT on main)

Held because the architecture wording (PR 775, `claude/arch-days`) needs Jordan's approval. Every item
of the track is built; head `9df45413`. PR 813's body holds the readings and ten questions.

Two seasons, seeds 0/1/2, main `a39b9021` → spine `393003ea`:

| count | main | spine |
|---|---|---|
| acts attempted | 519/537/522 | 4181/3751/4669 |
| made | 276/281/275 | 1628/1680/2152 |
| refused | 163/143/177 (≈31%) | 1947/1485/1844 (40–47%) |
| verbs built out, of 75 | 24/28/23 | 35/34/35 |
| declared Event kinds never seen, of 302 | 201/198/204 | 156/159/150 |
| orders given / obeyed | 4/6/6 · 2/7/4 | 30/32/32 · 39/35/50 |
| fields fought | 11/0/3 | 6/1/1 |
| deaths | 0 | 2/1/4 (seat-holders 1/1/4), accepted duels |
| courts that came due | 0 | 3/8/2, **no matter ever determined or dismissed** |
| tellings | 14/6/11 | 85/74/87 |

A season takes about two to six minutes of machine time and the second costs twice the first (the event
log and each person's memory about double; no single hot spot). Aperture for three seeds: about 25
minutes. Suites were not finished on the final head; `test_endowment`'s one-band control is red since
the last merge of main, unexplained.

## 4. What the premise checks found (run, not read)

**The economy under hunger does not work.** At seed 0, 25 of 33 peopled settlements are starving after
season 4. Grain made is under need from season 0 (985 of 1100); salt capacity 392–420 against need
550–575. Surplus sits in other towns' larders, which nobody can draw from. The realm dearth was never
seen to end, and while it stands no peace returns and no ending can be counted.

**Justice does not run.** No computed case is ever opened on main (judges' grievances were over deeds
that are no listed offence); on the spine courts come due and decide nothing (register row H-1601).
Nobody is dismissed for defiance or silence in two four-season seeds. Order kinds and sentences are
loaded and read by nothing; no record carries an order kind.

**War is thin.** Armies on crossing roads pass each other and take each other's empty towns; nothing
ever commits a reserve; a marshal's fall-back comes after the unit has already broken; levy against
levy is nearly always drawn; armies at the start of a world (ARMY/4) turns attacks into draws, so it is
not merged; army soldiers are not heads for holding ground; a beaten commander is never hurt; starting
armies arrive well under peace strength.

**Much is built and has no effect.** The words of an authored aim change nothing (45 rewritten,
identical acts); an old grievance changes no act over four seasons; 52 of 53 new buildings are empty; a
storm-damaged harbour was never repaired; DTH-1's failed harvest is called by nothing; "construe" was
formed and never attempted in play; retain was attempted 0 times and PROMPTS/7a is not merged for that
reason; works are done about once in four seasons.

**Knowledge leaks or stalls.** On the spine, 3,564 of 18,347 first hearings came faster than a rider
could carry them (public news is instant realm-wide). On main, an earlier-season sighting never exposes
a lie; an honest teller with old news is flagged because claims carry no observation time; there is no
disbelief.

**Choice is close to determined where opinion exists.** Obedience is graded only within about ±0.1 of
zero regard on a scale that runs to 25; any whole-point opinion decides it. A person can win a reading
of an order and also obey or defy it.

**What held** in the runs: bonds' four effects and no-bond-in-absence; the ban on a dismissed man (on
the dismisser's ground); warrants reaching their addressee; notice and watch rules; the card draw and
weather; unpeopled ruins; differing ground; one thing at a time and travel taking days (spine).

## 5. Open, unmerged, or held

- PR 813 days spine and PR 775 wording: Jordan. PR 774 coordination record and plan: asked twice, unanswered.
- PR 799 (who sits in Parliament): held until VD 8. PR 801 (names): held until its file moves. PRs 768–773: design PRs, not approved.
- PR 863, ARMY/3, ARMY/4: not to be merged as built (inert or wrong-if fired). ORD-1 held (no record carries an order kind).
- REFUSE/3 and /4, OFFER's exchange, DRW-3, DEC-4 (a late ship has no trade mechanism), SIT-1(b) (PR 883, merged): check `claims.md` and the open PR list.
- Not built from the plan: whatever `claims.md` does not show as merged; CLM-1/3, COURTS/2, SEA-2, WAR/3, WAR/4, OCC-1 among them.
- Owed: one pass re-recording stored hashes, oracle pins, `season_loop` lane counts, the port's surface values; a fresh READ of the nine on a settled main.

## 6. Questions already waiting on Jordan

War declaration and who controls the realm (`20_reconciled.md` §6, with threadwork verbs, canon GD-1,
Parliament blocks, cast size, castes, officers' orders, judge at court, office holders out of reach of
a word). From today's work: should crossing armies meet; how far should regard move obedience; public
news at a rider's pace; is a covenant a meeting or a paper; must the other person be present to knot,
interrogate, arrest; should a committed person be able to renew on a covenant (35 of 53 covenants went
to such people); may the accused plead with nothing to cite; is the realm meant to be unable to feed
itself; should a town with grain and no salt starve; where can the razed go; does a drought cut the sea
catch; should an aim say whom it is about; is construing an order an answer to it; should a claim on an
empty seat be resisted; how local is a dismissal's ban; may an office holder die in a duel in the first
season; when a unit breaks against when a fall-back fires; whom an account of a deed concerns.

## 7. How the work was run (for planning the next round)

One coordinator, about 45 build sessions on their own branches, eight then nine premise-check sessions,
two test runners. A full run of `engine/season/tests` + `tests/valoria` takes 80–105 minutes on one
4-core container and about 35 split three ways. Shared files that caused most conflicts:
`queries/world_q.py`, `decision/options.py`, `engine_params/season_registries.json`, `data/*.py`. GitHub
refuses a merge with two merge bases even where git merges it cleanly. Builders reading their own card
did not find the inert and broken things; fresh readers who predicted first and ran did.
