# Plan cards not built, carried lane items, and rows recorded as fixed or overtaken

Not merged with the system files. Section numbers are those of `../rows_as_collected.md`.

## 3. Plan v17 cards not built

Read from the coordination failure record, the next-steps draft and merged pull-request titles; not each re-checked in code.

| card | what it was | state |
|---|---|---|
| PINS, READ-1, READ-2, the final reading | re-record stored results; read the nine | not done (PINS/1 is due; next-steps) |
| ADJOURN (M.B4) | adjourning keeps a matter open; courts by day lacks the adjourned day | not built |
| COURTS/2 rest, COURTS/3, COURTS/4, CRT-2, SIG-1 | presence, the sitting, a sentence that fits its charge | partly or not built |
| NEWS/6 | a lie about who did a deed | not built |
| CHOOSE/2 | a refusal is remembered | not built |
| WAR/3 sieges, WAR/4 a march needs men | | blocked on ARMY/4; not built |
| ARMY/4 | whole armies at the start of a world | failed its own test, reverted (kept at 1c2164ea) |
| GOODS/3 a teacher's skill; GOODS/4 craft (#909) | | not built; #909 open |
| PROMPTS/4, PROMPTS/7a (#863) | reasons to reason out a conclusion and to retain | tried, no effect |
| OFFER/3 concealing half | do not offer to hide nothing | held on five tests (claude/offer-3) |
| ORD-1 | was the order obeyed | held: no record carries an order kind |
| COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1 | crowds' sides; a magistrate; two outside cards; found things; the spread card; known by standing | failed, stopped or not built |
| PAR-1 | who sits in Parliament | its function came in with #926; #799 closed |
| GRADES, HARDSHIP/2, RUN-1, RUN-3, INST-5 | smaller spans hold harder; readings | not done |

## 4. Carried items in the lane handoffs and ledgers

Not checked against the code. Older than the 24 December round unless said.

**Ledger rows still marked for Jordan (last row per id; counted by script: 8):** ED-IN-0351 (combat input `faculty` design held); ED-IN-0403 (attributes for every person, rulings of 13 and 14 November); ED-IN-0405 (its second call); ED-MB-0103 (army ration units; reserve split); ED-MB-0166 (the movement questions); ED-PC-0064 (length of a duel); ED-SC-0056 (may a pardon lift a sentence); ED-SE-0065 (its remaining settlement calls).

| lane | open in the handoff file (registers/handoffs/) |
|---|---|
| IN | the v16 carry-overs (`check R3` is a one-seed boolean; ED-FA-0059; H-1422; held pardon, surrender, succeed rows since lifted by ED-FA-0080); 29 season reds from #671; `restore` and `revoke` regressions (see X-11); choice temperature and `risk_gain` drafts; faction heads' remit and the widow regent (ED-IN-0357) |
| FA | B43 remainder; the B21 acceptance not met (R-04.a, R-04.c2); foreign faction seats and the Schoenland demand (ED-IN-0298); insurgency and vassalage |
| FI | six inquiry dials assumed (H-948 to H-955); inquiry endings unreachable at two seasons (H-497); `oblige` floods the act mix (H-493, out of date per decisions D question 15, not yet challenged); the telling settings unshipped |
| SC | the proceedings residue; calibration clause "no decider" |
| PC | three golden tests red on `unarmed`; `arrest` has no producer of a Person warrant; the duel's certain matchups; fight length against the yield roll (ED-PC-0064); the season reaches little of the combat engine |
| MB | see the mass-battle rows above (HANDOFF_MB is partly stale, X-12) |
| SE | B12c and B12a residue; works have no producer (see A-P2); MW-11 nothing raises a body |
| WR | three threadwork design calls (held); the constants bridge to the Godot repository is stale; era and strife residue |
| GO | the port gate; the port is not scheduled |

### Harvest rows that add a source to a row of section 3 or 4

- M1-053 adds to: ARMY/4 and WAR/3 (section 3)
- M2-018 adds to: ARMY/4
- P2-076 adds to: IN (section 4)
- P4-029 adds to: PC (section 4)
- E4-021 adds to: FI
- E4-024 adds to: FI
- E4-058 adds to: IN
- E3-064 adds to: FI
- E3-154 adds to: FI
- E3-162 adds to: FI
- E3-169 adds to: SE
- E3-225 adds to: WR
- B1r-032 adds to: AUD-L03-02
- B1r-065 adds to: AUD-L07a-05
- B1r-078 adds to: AUD-L09a-10
- B1r-083 adds to: AUD-L09a-10
- B1r-137 adds to: AUD-L14c-12
- B1r-151 adds to: AUD-L14a-07
- B1r-162 adds to: AUD-L15a-08
- M3-050 adds to: ORD-1 (section 3)
- M3-079 adds to: OFFER/3 concealing half (section 3)
- P3-057 adds to: COH-1 (section 3)
- P3-068 adds to: PROMPTS/4, PROMPTS/7a (section 3)
- P4-060 adds to: ORD-1 (section 3)
- P4-061 adds to: OFFER/3 concealing half (section 3)
- P5-031 adds to: OFFER/3 concealing half (section 3)
- P5-034 adds to: PROMPTS/4, PROMPTS/7a (section 3)
- M1-034 adds to: DEC-4 (section 3)
- M1-037 adds to: SIG-1 (section 3)
- M3-067 adds to: PROMPTS/4 (section 3)
- M3-068 adds to: PROMPTS/7a (section 3)
- P3-100 adds to: SEA-1 (section 3)
- P4-075 adds to: DEC-4 (section 3)
- P4-095 adds to: PINS (section 3)
- M1-060 adds to: COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1
- M2-037 adds to: COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1
- P1-060 adds to: FI
- P2-004 adds to: FI
- P4-049 adds to: COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1
- P5-015 adds to: COH-1, SEA-1, DEC-4, CLM-3, SPR-1, KNW-1
- B1-026 adds to: OFFER/3 concealing half
- B1-027 adds to: PROMPTS/4, PROMPTS/7a (#863)
- B1-028 adds to: PROMPTS/4, PROMPTS/7a (#863)
- B1-030 adds to: PAR-1
- B1-038 adds to: IN
- G2-007 adds to: CHOOSE/2
- G2-008 adds to: PROMPTS/4, PROMPTS/7a (#863)
- G2-018 adds to: ADJOURN (M.B4)
- G2-052 adds to: OFFER/3 concealing half
- E1-024 adds to: FI
- E1-046 adds to: IN
- E1-051 adds to: FI
- E1-062 adds to: WR
- E1-063 adds to: GO

## 5. Harvest rows recorded as fixed or overtaken

- M2-022: Fixed by pull request 937: the battle tests turned red on purpose and the goldens were re-recorded.
- M2-064: Overtaken by pull request 813: a fight to a yield or first blood now kills nobody.
- M2-065: Fixed: fit_term sets self-regard to 0 when seating oneself.
- M2-069: Fixed by pull requests 928 and 930 (ED-SC-0097).
- M2-074: Fixed at wave 5; the rebuild rule is in the exporter.
- M2-077: Fixed: the seen_why pool was doubled to 16 seeds.
- M2-078: Fixed: the three days-branch faults are repaired.
- M3-010: Fixed by pull request 907: only a commit by a muster holder makes a war.
- M3-020: Fixed by pull request 814: a laughed-off challenge counts as answered.
- M3-098: Overtaken in part: want has had no reader since pull request 851, so only the placeholder text remains.
- M3-105: Overtaken: yield and first blood no longer kill since pull request 813.
- P1-011: Fixed by v17 F2: the arrival now takes the entry draw.
- P1-012: Overtaken: the contact table was re-measured, and export_mb_contact.py --check passes now (read now, run).
- P2-045: Overtaken: export_mb_contact.py --check passes now with fingerprint a42db1e31d15 (run now).
- P3-079: Overtaken: export_mb_contact.py --check passes now (run now).
- P3-081: Fixed by 3d4a23344.
- P3-085: Overtaken: the harvest says the counts have since changed, and the audit reads many duels.
- P4-026: Fixed by pull request 880.
- P4-028: Fixed or no longer reproducing: the named test passed when run now on this checkout (one run).
- P5-075: Fixed by pull request 937.
- E4-004: Fixed: the chronicle prints the subject, chain ends are counted the right way and there is a journal (B36.06, B36.08).
- E4-006: Fixed in part: defiance is now judged in rosters.yaml alignment; the riot gathering is in the hole register.
- E4-007: Fixed: the weather arm now differs from the shipped value and dearth is emitted.
- E4-013: Fixed: a refused opportunity stays closed until news arrives (S-R03.01, #712).
- E4-014: Fixed: a Date now fires when due_at <= tick (loop/calendar.py).
- E4-015: Fixed: aim_gain ships 2.0.
- E4-025: Fixed: a writ can no longer be both obeyed and defied in one scene (decision/choose.py).
- E4-026: Fixed (read now): march is formed only on a Field place, which means a war target, a claim or grievance, or unheld land (queries/world_q.py::fields_in_reach); war offered on rumours is row E-WR9.
- E4-030: Fixed: recruit is no longer withheld; whether lords now raise armies is for the audit figures.
- E4-031: Fixed: the loser's grudge now names the victor (B23.18).
- E4-032: Fixed: the dead friction control arm is gone from modules/mass_battle (B19.68).
- E4-035: Fixed: refusing a challenge is now judged (B28.06).
- E4-036: Fixed: recovery, illness and ageing ship on.
- E4-040: Fixed: the unused settings are deleted.
- E4-045: Overtaken (read now): engine/season/requirements.yaml has no R-06.c conjunct and does not name conviction_spread.
- E4-051: Fixed: the four regard signs are -1 and the other weights and notice are on.
- E4-056: Reading notes only; the close-cost figure is overtaken (about 2.5 CPU minutes a season) and the scale-map note is carried by E4-039.
- E4-064: Overtaken: management_orders is deleted.
- E4-067: Cut and moot: the requisition cost helper.
- E4-069: Overtaken by ED-SE-0097 and ED-SE-0098: food reaches a town or it does not.
- E4-075: Moot: procedure notes and things that are not defects.
- G4-018: Fixed: claims carry a chain, hearers discount by teller and copies can be lossy.
- G4-019: Overtaken: the old decision audit described a superseded engine; choice now has several terms.
- G4-027: Overtaken: the season edge now reads a typed field outcome and the per-battle friction draw was deleted (ED-MB-0118).
- G4-031: Fixed (B14.11, B18.08) as the harvest gives it; row F-Combat F11 still reports that the season fills no tradition or technique, which a later reader should reconcile.
- G4-032: Fixed: generic abilities were generated for the empty levers and traditions; one regime is left empty on purpose.
- G4-033: Fixed: the opposing obstacle and the TN 7 rule are in code with a test.
- G4-034: Fixed: authored characters are loaded and the territory and settlement mismatch is closed.
- G4-035: Overtaken: Keys were retired (ED-IN-0232) and the old engine deleted.
- E3-001: fixed; the two stale register rows are gone (harvest).
- E3-004: fixed; body_mend ships on.
- E3-007: fixed; the contact table check passes (harvest). CI still has no line for it, and this reading disagrees with existing row HV6-10, which says the table is stale.
- E3-008: fixed; armies are made when the world is built.
- E3-009: fixed by the harvest reading of the code (B20.14); not run.
- E3-016: fixed for scoring; whether a realm now founds, builds or levies was not checked.
- E3-017: fixed in part (crowds can migrate and food travels by itself); no further fault named.
- E3-021: overtaken by ED-IN-0515, which keeps the verb rows.
- E3-025: overtaken (read now): covenant_in_force has callers in queries/world_q.py, so the covenant is read.
- E3-031: fixed; the scar settings ship on.
- E3-033: overtaken; the plan is retired.
- E3-038: fixed; the storybar seat-impact reading exists (not run).
- E3-039: fixed; the journal and recap exist.
- E3-042: fixed; the play surface serves JSON lines.
- E3-043: fixed according to the ledger; the other repository was not readable.
- E3-053: fixed; the unused stores and rows are deleted.
- E3-057: answered by rule (CLAUDE.md 0.2 and the realm lines in later plans); history only.
- E3-058: fixed; the duplicate ids were renamed.
- E3-112: the register row says it was retired at B09.01; no damping cycle exists to derive.
- E3-116: the register row says the determination degree is now produced; the leftovers named in its cite cell were not re-checked.
- E3-171: fixed (read now): the tend row in verb_table.yaml has a fed conjunct, so a hungry crowd cannot be rested back to health.
- E3-172: fixed (read now): hunger_loss ships per_head.
- E3-173: overtaken by the season in days, where travel takes days (harvest and HV4-14; not re-run).
- B1r-009: OVERTAKEN: the except TypeError in the roster loader falls through to a typed refusal, so it is not a fault.
- B1r-010: OVERTAKEN: runs/results.json was rebuilt (729607c72).
- B1r-011: FIXED: the contact-table check passes (same subject as row HV6-10).
- B1r-037: OVERTAKEN: the helper-testing lines are no longer in the file.
- B1r-059: OVERTAKEN: loop/matter.py now uses hunger.
- B1r-090: FIXED: export_mb_contact.py --check passes.
- M1-010: Resisting arrest charged by nobody: fixed.
- M1-011: A captive charged with unlawful holding for their own capture: fixed.
- M1-018: Visits offered to someone found absent: fixed for acts that ask the subject to be with the actor (excluding strangers would break 04 section C.3).
- M1-019: tie has no absent filter: overtaken; the tie cell now has a 'with to' conjunct, so decision/options.py line 769 drops absent people (read now).
- M1-025: Refusals forgotten on save and load: fixed (loop/driver.py::_noes).
- M2-049: Official acts free or counted: overtaken, they count among the five.
- M2-052: tie escapes the absent filter: overtaken for the same reason as M1-019 (read now); the ruling it asked for is no longer needed for this cause.
- M2-057: A peace sent by letter could not be accepted: fixed (#852, #880).
- M2-059: Laying a plot was no offence: fixed.
- M3-052: Reading an order your own way beside obeying it: fixed (#918).
- M3-053: Five arrest, custody, conspiracy and news faults: fixed (#918).
- M3-054: Judges offered only people their seat may hear: fixed (#813).
- M3-078: forgive never winning: overtaken by ED-SC-0097; effect unchecked.
- P1-034: Judge offered cases off their own bench: overtaken (#935).
- P1-035: Jordan's J1 option B (a town eats only up to the nearest seat): overtaken by ED-SE-0097 and ED-SE-0098.
- P1-056: Gathering and defiance shipped inert: fixed (deleted at e42b2df33).
- P2-014: case.accuser had no reader: fixed.
- P2-016: A denied pardon left a claim: overtaken (#782).
- P3-052: Order kinds, offences and Church reach read by the game: fixed.
- P3-053: Unlicensed requisition refusals: overtaken (#935).
- P3-069: Lost asks retried each season: fixed (#808).
- P4-062: tie offered on an absent person: fixed (#873, #928 in #931).
- P5-036: Negotiation with a counterparty in another town: fixed (#887).
- P5-037: Unanswered peace read as consent for passage: fixed (#911 in #910).
- P5-038: No forgiveness ever succeeded: fixed (#928, #930).
- M1-064: fixed: territory-wide cards now reach settlement residents.
- M1-065: fixed, per the builder's own note; not re-checked.
- M3-059: overtaken: a per-tick memo for fight estimates exists; the share of season time was not re-measured.
- M3-066: a finding that overtakes an earlier 'no effect' note (better forgeries are harder to detect at real pool sizes); it names no fault.
- M3-089: fixed by #933: growth needs a town with nobody short, and famine now takes bodies.
- M3-090: overtaken by #933: food now travels by open roads.
- P2-033: fixed: the uncalled confliction query was deleted.
- P3-033: fixed: liking no longer counts where the conferrer is the actor.
- P3-090: fixed: ruled and landed (#793).
- P3-091: fixed (#810, #824); that work runs in only one seed of three is recorded in hole row H-1348.
- P3-093: fixed: a dearth now ends when a settlement is emptied or razed (#798).
- P3-095: fixed: territory cards reach settlement residents.
- P3-096: fixed: content rows are now written at build.
- P3-097: fixed (DRW and DEC cards); the two outside cards remain under DEC-4.
- P5-083: overtaken by #933 and #925.
- P5-084: overtaken: #933 removed the next-season sizing of levies.
- P5-085: overtaken in part by #926 and #933; refusals for want of leave remain under NR-7.
- P5-086: fixed for the readers (#899); the lattice caveat is in the hole register.
- M1-040: road_hazard and its ladder are deleted (no hits in engine/season, read now).
- M3-023: Overtaken: an act now stores whom it was sent to and letters_sent reads it.
- M3-033: Fixed by #813: negotiating with an absent person is refused.
- M3-034: Fixed by #813 and #937: the ride, save and reload, letter position and territory court faults.
- M3-117: Fixed: the module contracts fingerprint pin matches and the exposure.py row is present.
- M3-118: Fixed: the requirements.yaml line on test_fi03_trail is corrected.
- M3-119: Fixed by #937: movement to a territory court, the arms-control test helper and the interactions-log test.
- M3-120: Fixed or pending in #897 as the harvest gives it; P5-113 records #897 as fixed.
- M3-121: Table header of the quotations section; no content.
- P1-022: Overtaken: road_hazard no longer exists in engine/season (read now).
- P1-026: Overtaken: ED-SE-0097 removed the hungry band.
- P1-040: Fixed by #711 (read on hand-built worlds only).
- P1-067: Overtaken: the premise findings were folded into v16, itself retired by v17; the live residue is in other rows.
- P2-081: Fixed: boot no longer imports an instrument (boot/army_presets.py).
- P2-082: Fixed: the AX-5 amendment and the ED-IN-0518 row are in place.
- P2-083: Fixed: the test_seen_why band uses 16 seeds.
- P2-084: Overtaken: #775 landed with #937.
- P2-085: Overtaken: the gathering thresholds and mechanisms were deleted at #763.
- P2-086: Overtaken: the audit reads hundreds of duels.
- P2-087: Overtaken: the slice was deleted and a PC tradition suite proposal exists.
- P2-088: Overtaken by v17 and #813.
- P3-022: Fixed: the restructure row for exposure.py is present.
- P3-023: Fixed by #813: each verb carries how it reaches.
- P3-024: Overtaken: #813 replaced the laps and budget.
- P3-039: Fixed in ce3f52d5f.
- P3-040: Fixed by #815 (freed and robbed shown by unit test only).
- P3-041: Fixed by #790.
- P3-114: Table header of the quotations section; no content.
- P4-010: Fixed: marches take road days (#870) and letters can be taken.
- P4-050: Overtaken: #873 and #928 drop absent people from every with operand.
- P4-100: Fixed: world_q.custody_seat.
- P4-101: Fixed by #873: the drop applies to every with operand.
- P5-006: Fixed: rosters.yaml has the Worn row and _opening_of prefers the row's class, so restore has a cause to name (read now; not run).
- P5-113: Fixed by #897.
- B1-012: a control that held (same results across hash seeds and repeated runs), not a fault.
- B1-014: season-time brief overtaken by rulings R8 to R15 and R23 and pull requests 769 and 813; its open questions were not answered by name (unchecked).
- B1-019: primary-attribute proposal overtaken by the 16 October attribute derivation and the registry.
- B1-029: premise-offers was replaced by pull request 915.
- B1-031: close-war holds nothing needed; its commit 02ab84d59 is in main and the helper was later replaced (main has _held_at in world_q.py, read now).
- B1-032: close-inst has nothing that is not in main.
- B1-033: s-r05-verb-proposal superseded by the v17 verb work and ED-FA-0080.
- B1-034: days-data landed through pull request 813.
- B1-035: wip and checkpoint branches of 16 and 17 December; the harvest's line check found no substantial code missing.
- B1-047: missing math import is fixed (modules/mass_battle/orderofbattle.py).
- B1-056: frontal contact read as a side strike, and the untraced shock, are fixed.
- B1-058: envelopment shock and high-ground questions ruled (ED-MB-0115, ED-MB-0116).
- B1-059: personal combat blocks A, B, C and E built; the nine unbisected tests were taken by workplan v16.
- B1-060: reach weapons against the arming sword ruled, reach kept (ED-PC-0074).
- B1-063: a spoken lie now carries the false word into a sitting.
- B1-069: BR-2 and BR-7 are fixed.
- B1-073: deaths are now observed.
- B1-086: summary of pull request 688; blocks built, F4 ruled, the nine reds passed to v16.
- G3-039: A list of claims the harvest rejected (no event deck, three wars at build, witnesses can do nothing and the like); corrections, not to be chased.
- G3-040: More rejected claims (nobody learns of a bad year, the tear has no source, the authorless foreign letter, levy as a verb); corrections.
- G3-041: Overtaken by reading, not run: conspire now requires the person to be there (BONDS/3) and covenant's reach is "person"; utter may go in writing.
- G3-048: Rejected or withdrawn claims about time and strife; corrections, not to be chased.
- G3-054: The coordinator's withdrawn readings; the verdicts govern and there is nothing to fix.
- G3-055: Overtaken by the adopted v17 plan and later rulings; read now, management_orders is gone from engine/season and order_kinds.yaml exists, so no list is still to be drafted there.
- G1-051: Overtaken: dismissal now succeeds sometimes (X-11), and the earlier successes were refused attempts.
- G1-076: Fixed: the packer now takes each opportunity once per stretch.
- G1-085: Overtaken by the 90-day clock; choosing at the start of a stretch remains as FA-17.
- G1-093: Overtaken: v17 part 5 carries the deselected tests and the proceeding run; the Godot rows are unchecked.
- G2-005: Fixed (37de86858 and NEWS/5); the committed verb premise report still states the old verdict.
- G2-006: Overtaken: declaring now reads the head seat (WAR/1).
- G2-011: Fixed (OFFER/1): people already found absent are not approached.
- G2-012: Fixed (REFUSE/1 and /2): an impossible act is refused.
- G2-013: Fixed (CHOOSE/1): liking counts only where it is a reason.
- G2-014: Fixed (PROMPTS/2): being asked is a reason to answer.
- G2-015: Fixed (PROMPTS/1, /5, /6, /8): the four prompts are built.
- G2-022: Overtaken, on a reading of 303638db5: sittings_before now also admits a court the judge heard called; not run.
- G2-023: Fixed (NOTICE/1, ED-FA-0059, NOTICE/2): the people affected now learn.
- G2-024: Fixed in another shape: rows for waiting cases, parties and uncounted levies call sittings.
- G2-025: Fixed (OFFER/2, COURTS/2, WAR/5): charges, warrants, arrest and capture have preconditions.
- G2-026: Fixed (#935 HEAR/2).
- G2-027: Fixed (COURTS/1): the petition court is no longer chosen from where the carrier stood.
- G2-032: Fixed (ORDERS/3, WAR/1 and the ignored-order count).
- G2-033: Fixed (ORDERS/1, PROMPTS/6); how often dismissal follows defiance is unchecked (see X-11).
- G2-034: Fixed (OFFER/4, ORDERS/2, L6).
- G2-035: Fixed (BONDS/2, BONDS/3): bonds need both sides.
- G2-036: Fixed (BONDS/4): peace can be offered by letter; weakness remains as C-B4, C-C1 and C-C2.
- G2-041: Fixed (WAR/2, ARMY/2, ARMY/3, WAR/1 cards).
- G2-047: Fixed (uprooted rows); the homeless residue is A-P3.
- G2-048: Fixed (GOODS/1 to /3, REFUSE/3 and /4).
- G2-049: Overtaken by the day-based season; late arrivals are D813-Q10.
- G2-055: Fixed (L6, ARMY/2, GOODS/2, NEWS/1, OFFER/5).
- G2-056: Fixed (NEWS/1 to /3, NOTICE/3 and /4).
- G2-058: Fixed: the army presets moved to boot.
- E1-016: Fixed: the spear now ranks above the arming sword, with a test that fights each pair.
- E1-017: Fixed: body_mend ships True, so wounds heal (the lasting ceilings in row A-P1 are a different fault).
- E1-018: Fixed by the ruling of 16 December on the grudge after a man is struck (S-R07.02; not re-run).
- E1-029: Overtaken: v17 deletes management orders along with the order relation.
- E1-030: Overtaken: Jordan ruled that convening is allowed at any place.
- E1-032: Overtaken: ED-SE-0097 and ED-SE-0098 let food reach a town with nobody moving it, and it is built (world_q._beyond_towns, read now; rulings list says Built); grain sent for other reasons is covered by rows C-O1 and HV2-91.
- E1-035: Fixed: transfer now requires the keeps relation, so not anyone can give away a granary.
- E1-036: Fixed: famine_loss ships 250.
- E1-043: Overtaken: ruled (D-45) that a badly done look never misleads.
- E1-044: Fixed: Overwhelming on an inquiry now shows why.
- E1-045: Fixed: the fold_* settings are now all referenced.
- E1-057: Overtaken: v17 says winter changes nothing and adds no setting (a later proposal to give winter values is already in the proposals list).
- E1-058: Fixed: build_realm(tensions=True) draws the tension deck.
- E1-085: Fixed: score_parts.py, the Key-graph code and about 30 other dead items are deleted.
