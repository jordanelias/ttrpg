The ninety-day season (workplan v17 part 2 §6, M.C to M.D11), with main at f03bfc68 (marching #923, the food ruling #933 and petitions #935 included) in it, and the architecture text of #775 carried here, so **#775 can be closed when this lands**.

**What a player sees.** A season has dates. It is ninety days in five stretches of eighteen; everyone chooses once a stretch, and what they do is then resolved, fought and logged day by day. Going to another town takes days on a road. A letter takes a rider's days to arrive and may be taken on the way. A meeting is asked for, and may be put off or refused. A court is called for a day, and those called must get there. A person may start five meetings or fights and send five written pieces a season.

**This reverses A-62.** A-62 said a refused scene counts against the budget exactly as a made one. Now a refused meeting costs its days but **not** one of the five starts. The coordinating session relays Jordan's standing words of 25 December for this and for the architecture wording: "approve for now so long as it is rational and complies with premise". Merging ratifies the text (ED-1094).

This session merges nothing.

**QUESTIONS FOR JORDAN.** Each is marked at the option this session recommends for now, which is the one that is built. Jordan has not answered them one by one.

1. **Armies that pass on the road.** *Built: they meet.* When two armies of factions at war come opposite ways along one stretch of road, the army of the side the war was declared on turns back to hold its home; the other comes on and is fought there. Who gives way is this session's choice. The other rules considered: the smaller army gives way, or they fight on the open road (card WAR/2). Read from the traced marches at one seed and not run, the first of these would leave `test_in36_foreign` red.
2. **A word in passing to an office holder.** *Approved for now: it takes a meeting, whatever the office.* It cut the news passed on in a season from 110 / 111 / 150 tellings to 60 / 49 / 44; the lighter rule would hold only for offices of a whole territory and above.
3. **Deaths of office holders.** *Built: a fight fought to a yield or to first blood kills nobody.* War, a fight out of enmity and a challenge to the death still can. The rule covers every such fight, so arrests and self-defence too, and not only duels. Before it, 9 people died in the first season over seeds 0 to 7, four of them office holders, every one in a fight to a yield. **With it, nobody died in two seasons at seeds 0, 1 and 2.** In one season at each of seeds 0 to 7 every computed challenge was to a yield, so death by violence is now rare; that may be too gentle.
4. **Courts decide little.** Courts are called and sit (10 or 11 in two seasons), and two matters were judged at seed 2, none at seeds 0 and 1. *Approved for now: as it is.*
5. **A party on the road.** *Approved for now: someone in another town can be judged, someone on a road cannot,* since a court binds whoever stands in its land.
6. **Public news.** *Approved for now: offices, oaths and war are known everywhere at once,* so strangers hear a seat was taken away before the person written to about it. The alternative is a rider's pace.
7. **Covenants.** *Approved for now: a paper that may be drawn up while the other side is away (32 of 101 were, seed 0), and negotiated only where both are.*
8. **Being there.** *Approved for now: `knot`, `interrogate` and `arrest` do not ask it.* Read from the rules, not seen in play; the first two look wrong and should be the next to change.
9. **An army that draws or loses.** *Approved for now: it stands back where it started the same day.*
10. **Late arrivals.** *Approved for now: a bad throw makes the ride a leg longer,* and most journeys get one (30 of 45, 36 of 62). That is a high share; the odds, not the rule, would be what to change.

**PASS** (card DAYS/1)

- `base:` main at f03bfc68. Registries and the exports under `engine/engine_params/` are re-derived, not merged by hand
- `files:` 175 against main f03bfc68
- `two seasons, seeds 0 / 1 / 2:` all finish on this tree, a hundred people. Processor minutes, season 1: 2.9 / 3.1 / 3.0; season 2: 5.8 / 5.3 / 6.0 (main's season 1: 0.55 / 0.52). Main's first season holds 271 / 291 acts, this one 2,240 / 2,073 / 2,192. Hashes on the merged tree ca06bcb94ab892497163f8d0ffcbfb71, 7750a9161d6d1e2ba703dc2dfc17825e, 7cab16f1493e24c45720194a3a7970db. Over the two seasons nobody died, 3 / 1 / 3 fields were fought, 11 / 11 / 10 courts sat, and 5 / 3 / 0 towns began to starve
- `tests:` one file at a time, on four processors.
  - The petitions merge (#935): 52 related files, 750 passed; of 5 red, one is the stored `test_sc02` hash and four were hearings at seeds that no longer reached a ruling, re-seeded with their assertions unchanged (24 pass)
  - The food and marching merge's covering files: 340 passed and 1 failed of 341 (every file #923 and #933 changed but two, with courts, consent, docket, war by day, occupation, the answer, exchange and five mass-battle files), then that one repaired; before them 173, two of them repaired. `test_hunger` 33 and `test_storybar` 52 on the merged tree, one of them repaired
  - Every season test file was run once at some head of this work: 254 files at bf7fbc43, the rest at 6b29019b to e71d1e9e, a few slow ones only there. **They were not all run again after the last merge:** the coordinator runs both whole suites on the merged tree
- `failing:` stored values, all owed to the one re-recording task and none re-recorded here: `test_go07` (2: the build and the season), `test_task_draw…pinned_hash`, `test_claim_fade…season_one_log` (now 49,955), `test_cr81` build hash, `test_season_shape::test_w15` (`runs/results.json`, taken from the merged branch), `test_cp_t03_08…rem52s_fall…`, `oracle_pins`. Not stored values, and red on main too when last read: `test_cr17` (3), `test_in62…pursuit_share…`, `test_governance_build::test_24d_i…`
- `one blocking check is red, by choice:` `tools/freshness_gate.py`. `references/module_contracts.yaml` lost the retired `settlements.exposure` role (5 lines), so its stored fingerprint in `references/canonical_sources.yaml` line 244 is out of date. This session was not permitted to re-pin it. The other 19 pass. The test lane caps are over on main as well, and this branch adds about 200 season tests
- `close:` one `methodology-close` (every reviewer on the strongest tier). A blind reader's predictions against played worlds, two reviewers, a cross-examiner, code review, clean-up, a last critique. Fixed by it, or while building:
  - an offer written to a town is answered by whoever kept it that day, who learns of it when the letter comes
  - a letter to someone riding can be taken on the road it goes by
  - a petition still on its way is not raised again; one about, or to, someone on a road waits where they set out from
  - a judge is offered a matter only at a court they are at or going to
  - leaving prison does not cancel another person's no
  - a crowd on a road does not grow; hungry people at long work may leave it
  - two answers to one order in one stretch are now one; a wound from arriving on broken ground names the arrival
- `petitions with the days:` a judge is offered only people a seat of theirs may lawfully hear (#935). A judge plans a stretch at its opening, when the person called is often still riding to the court, so someone who will be there by the day of the sitting counts as there; they are still judged only once they stand there
- `the food ruling with the days:` a foreign army cuts a town off only while it stands there. One that has marched away is on a road for days, and its occupation is read until it arrives
- `found and left open:`
  - an oath sworn by letter to a lord in another town never reaches them, unless they hear of it another way
  - a petition learned of late in one season and answered early in the next is still remembered as ignored; one that arrives after the turn of the season is never judged
  - a petition written to someone already dead is refused the same day, which tells the writer of the death
  - who is sworn to a seat, or governs a town, is read at the end of a stretch and not on the day
  - the odds shown before a fight call it undecided where one side would be beaten down and live
  - a besieger is kept at their own home and not at the siege; sieges are not offered in ordinary play
  - the deleted `modules/settlements/exposure.py` has no row yet in `references/restructure_ledger.md`, which this session may not edit
  - an army that has marched away is still read as occupying the town until it stands somewhere else, up to the length of its road; peace and the realm's endings can wait on that
  - a request for a council's count is heard only while the asker stands on land that council sits over. That is main's rule; with journeys it bites more often
- `rests on:` R1, R2, R8, R9, R11, R13, R14, R23 (`ED-IN-0518`); `11_time.md` M.C, X1, X2, X5, X7, X11 to X13, X21, X24
- `assumed:` each `[ASSUMPTION; Jordan to correct]`
  - past the first thing they do in a stretch, a computed person does an act that spends neither five only if it scores above zero, does not add an act they dislike to a meeting, and gives one order about one matter to one person a stretch (`H-2323`)
  - a first reply is a piece about the same subject, to someone who wrote to them about it and has had no answer since; `utter` is spoken, never a written piece
  - an act done alone with extra effort takes its days again for each step of effort
- `tests changed, not only added:` restated because they described a sparse season, each with its reason beside it: in `test_season_shape` the bailiff's ledger (now a share, not an absence), which declared acts of Carin's ran (now hers only), questions by fan-out arm (direction reversed, 679 / 408 / 289), Carin's budget; in `test_fi03_trail` the realm run no longer claims that no find is reached; `test_storybar` leaves out bands that no draw decides; `test_vm_s2_c_case` reads 40 draws, not 10; `test_crisis_draw` clears the caches before it plants a past Event. After the merges: `test_season_shape` (chain length at three seasons against seven; the cap read off the fullest living ledger; the question floor per claim held; the fading rate no longer inert in one arm), `test_storybar` (removal, told claim, pinned draws), `test_journal`, `test_case_on_the_realm` (seed 3), `test_governance_spine_play`, `test_scruple`, `test_span_report`, `test_in50…`, `test_sc01_the_bar` and `test_sc_hearing_sitting` (other seeds; the hand-built hearing's judges now stand at the court), `test_scenarios_runner`, `test_authority_occasions`, the invariant sweep
- `for others:` every seeded result moves, so the re-recording task follows this. A two-season test takes minutes, and the season lane will not fit its job limits as it stands. The port's `oracle_pins.json` was not taken again
- `undone:` an adjourned court's new day (M.D6 waits on M.B4). Balance is not tuned: `train` and `forge` are among the commonest acts, and no levy was granted in a first season, here or on main, for want of a council's count

https://claude.ai/code/session_01Ub36iNk3YDTJguYgArtgkc

---
_Generated by [Claude Code](https://claude.ai/code)_
