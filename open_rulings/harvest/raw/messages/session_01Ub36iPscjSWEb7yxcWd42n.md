### 2026-12-25T06:18:19.840Z
REPORT content close: verdicts on the open pull requests (LATE: due 05:45, sent 06:18; the code-review step ran 74 minutes).
    #801 (NAM-1, head a3c14826): PASS on behaviour. A person minted at each of the 41 settlement rungs took the right crowd's heritage and a name of it; none at the 3 ruins and the Altonian post, as stated. Three corrections are in my pull request: the names loader sat inside a loop step (04 §A.2 gives loaders to data/, so a bad file was refused only mid-season and the port export missed the file); "Stalhof" is a trading post, not a family name; four comments still say heritage is set only at world build.
    #899 (DRW-3, head 65043f71): FIX. Do not merge it alone. Confirmed by running it:
     1. a person whose last home was razed in an earlier season arrives unharmed (card: nobody exempt);
     2. someone who enters the ground and moves again inside it the same season is never harmed;
     3. the harm cites the person's last `travel.moved` even when they came by `migrate`, march or order;
     4. locked ground would do harm once SPR-1 puts oscillating ground on the whole territory (read, then tested with a planted Site);
     5. its "once per arrival" test could not fail, and its edit loosened the body-write registry check.
    All are fixed in my pull request.
    claude/close-content CONTAINS both branches' commits plus the fixes, so merge mine in place of #899. #801 can merge before it or with it.
    My pull request follows by 06:45, with its number and head sha.

### 2026-12-25T06:37:00.358Z
COMPLETE claude/close-content #916 3cc33b8f48dd0fb1dc5e00ba07380b2154d89412
    Content close done. It CONTAINS #899: merge #916 in its place. It also carries the corrections to #801, which you have merged.
    Play changes: hearth fever no longer strikes an absent tenant or falls on an empty house; arrival harm now reaches a razed-out person and one who moves again inside the ground, and cites the right journey.
    Speed: every world build re-read the geography file 38 times (#792). Fixed; a build takes about half the time, with the same build hash.
    Also: names loader moved to data/, unread content_ids.yaml deleted, four venue tests made one, tests that could not fail repaired, canon text fixes.
    Tests on this head: 71 and 232 passed. Covering run of 75 files earlier: ten reds, all ten also red on main at cdc13900b. Two-season hash at seed 0 EQUAL to main (read before #904 and #905 merged). Whole season lane not run.
    Close: reviewers all Opus at extra-high effort. /simplify was not run as a skill (the code review took 74 minutes).
    #892 had no close or played reading: elections by hand fill both elected seats; in play (seeds 0 to 2) its new electors change no act.
    Not mine, for others:
    - GOODS: venues.yaml still seats Parliament at S-018 while crown.yaml builds its hall at S-001; NPC-008's home follows.
    - You: npcs.yaml `want` has had no reader since #851; the Praefectures aim (#866) has no seat, built or planned; the export holds venue fragments without venues.yaml (#791).
    - ARCH: 04, 00, 03 and 06 still say the world moves in three ways.
    - PINS: season_loop -5 and +3 tests; oracle_pins drifts on main too.
    For Jordan: camp flux takes a quarter then a third, not a fifth, and only a guard above two heads (at build, the King's) can catch it; seven of the eight identical towns still yield the same.

### 2026-12-25T06:37:00.358Z
COMPLETE claude/close-content #916 95b15787d705c0246d28caf9ac7843d6758c72b8
    This sha replaces 3cc33b8f4. Your 06:09 message reached me at 06:34, after my verdicts and first COMPLETE.
    - Level with origin/main (0 behind), no conflict.
    - The overlap with #914 is gone: I dropped my wording in the endings note of rosters.yaml and re-exported season_registries.json. A trial merge with #914 at 47afb5fd is clean, so either can go first. After merging both, run `python tools/export_season_registries.py --check`.
    - The change since 3cc33b8f4 is that note and its export only. The export tests pass (7); the other results stand from 3cc33b8f4.
    - #899: FIX, contained in #916. Merge #916 in its place, not both.
    - Left for whoever next edits that note: it still says terr_T15 has no settlement; it now holds three unpeopled ruins.