# Audit B — offices, seats, succession; petitions, councils, law and courts

Auditor B of seven. Game code audited: branch `claude/audit-data-1798254000` (code of commit 99fcb21e). Audit only; no game code changed.
Status: COMPLETE. One premise check (the auditor) and one NERS review (one reviewer), one round.

**How to read the evidence.** "Long runs" = the saved seeds 0–3, 34 season-runs. "Auditor" = run or read by the auditor. "Reviewer" =
measured by the NERS reviewer and not re-run by the auditor, except where it says confirmed. The premise sentences were written after a
first look at the verb table and effect code, not strictly before reading, so "what the words promise" is less independent than the method
asks. The reviewer disproved or narrowed four of the auditor's first claims; this file is the corrected version.

## The question put to auditor B: by season 9 of seed 0, 18 seats stand empty. Why does nobody claim or appoint?

1. **One refusal closes a post for good.** When an appointee says no, the game records that as news that somebody took the seat, so the
   appointer believes it filled. Reviewer: 19 of 19 seats left empty after a refusal were never tried again by that ruler (8 in seed 0).
   Auditor confirmed that the refusal is on the list of "somebody now holds it" news (`queries/person_q.py:3225`, read by `vacant_named`).
2. **Most people miss the announcement that a seat is empty, the appointer often among them.** The owner has already ruled that such news
   reaches the whole realm (A-32), and it is sent that way; then the "did a bystander notice a deed done in front of him" rule is applied
   to it, once. About 10 in 98 learn it.
3. **One death empties all of a person's seats with one announcement**, so one missed notice loses them all (eight were one woman's).
4. **A dead person's lands are never offered to their heir, and most have no heir at all.**

## Slice 1 — Offices, seats, succession

**Premise.** When a seat falls empty, someone with the right to it appoints or claims a new holder; the holder has the seat's powers and
lands; a holder can be appointed, removed, or lay the office down.

**Premise verdict.** Holds while everyone's knowledge is current (lordships are founded, holders seated, refusals and resignations work, a
heir who has heard claims). Breaks where the slice matters: after a holder dies or an appointee refuses, the seat usually stays empty.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling (choice and consequence) |
|---|---|---|---|---|---|---|---|
| Offices | horizontal | premise, R | breaks play | Offer someone an empty post, they say no, and the post is never offered again. From season 9 of seed 0, 19 seats stay empty to the end. | Cause 1 above. Reviewer: by hand the seat leaves the King's list though nobody holds it; with that one rule switched off (seed 0, two dukes killed) the King fills Varfell in season 2. Seed 0 seats emptied in seasons 7, 9, 11 got no appointment attempt afterwards (auditor). Same line on origin/main. | Knowledge | No |
| Offices | top-down, vertical | S, premise | breaks play | A duke dies and almost nobody, the King included, learns the seat is empty; the three people who could claim Hafenmark never hear either. | Auditor, kill test seed 0, three seasons: the King (only one who may fill Varfell) and all three Hafenmark heirs never learned; no appointment or claim after season 1. Reviewer: 94 of 98 are reached by the announcement, then about 69 miss it and 15 half-notice (`notice.py`). With noticing switched off for this news, all 94 know, three heirs contest Hafenmark and the King makes an offer for Varfell. | Knowledge, War | No — already ruled (A-32: seat news is realm-wide) |
| Offices | vertical | premise | breaks play | The King dies, the widow takes the crown, and his provinces belong to nobody. She is never offered the chance to take them. | Auditor: her question carries the lands as an inheritance, but `succeed` is formed only for seats listed for succession (`decision/options.py:498`; same on origin/main, :496 on wave 3). Hand-built world: offered move, research, surveil; the same claim made by hand succeeds. 9 things unheld after two seasons; KingDies run: 24 places with no faction against 6. She must also first hear of the death, which by ruling is not realm-wide news (A-33). | World setup, War | No (built and tested, never offered) |
| Offices | vertical, lateral | premise, R | breaks play | Kill a duke and their lands leave their faction for good. | Auditor: only 5 of 99 people have a family tie naming them; the Duke of Varfell, Duchess of Hafenmark, Confessor and Ehrenwall have none (Baralta is heirless on purpose in canon). GreatOfficesVacated: 34 places with no faction against 6. | Bonds, War | Yes: who takes heirless lands? The superior takes them back (factions stay whole), a race of claimants (conflict), or they stay lordless (today, factions dissolve). |
| Offices | diagonal, lateral | R, E | breaks play | The King hands posts and provinces to the head of a rival faction, even one that has just declared war on him, sometimes after dismissing his own officers. | Reviewer: 52 of the King's 59 successful appointments went to Ehrenwall or Vaynard. Seed 0: Ehrenwall declares war on day 5; from day 15 he gives her the Riskbreakers, the spymaster's post and four lordships, knowing of the war; her score is liking 2.71 against 0.73 for his marshal. Every other part of the score was equal for all candidates. | How characters choose, War | Yes: should war, faction or existing service count when a ruler picks? If not, rulers keep arming enemies; if so, courts grow more partisan and predictable. |
| Offices | bottom-up | R | weakens play | However hated a ruler is, nothing his people do can cost him his seat. | Reviewer, grievance-flood run: 134 petitions named the King, none decided; 13 attempts to open a case all refused (no court reaches him). A way to depose a King is written (`offices.yaml`, joint concurrence) but needs a motion naming an office, and characters petition only about people and places. | Orders and unrest | Yes: who may hear a complaint against the King, and can it cost him the crown? |
| Offices | top-down | premise | weakens play | "Elected" offices are never elected; a superior fills them. The King makes his wife head of the Church. | Reviewer: GreatOfficesVacated, season 1 day 38; `offices.yaml:409` says the Cardinals elect. No ruling in the long runs filled a seat; the election form exists but nothing in play can name it. | Bonds | Yes: may a superior fill an elected seat when no election is held? Yes = elections stay optional; no = those seats stay empty until elections work. |
| Offices | top-down | E, S | weakens play | Rulers keep offering filled posts and attempting dismissals they have no right to. | Auditor: 124 of 289 appointments refused because the seat was held; seed 0: 58 dismissals refused for no authority, 49 by one ruler on four seats, every season. Reviewer: 62 of the 124 followed the same ruler filling that seat earlier the same season. | How characters choose | No |
| Offices | bottom-up | E | weakens play | People keep trying to swear service to their own office or to empty ones. | Auditor: `oblige` 1,977 tries, 198 took effect; 273 refused as own seat, 189 "no such seat", 115 already sworn, 134 barred. Reviewer: the 189 named real offices, at least 166 of them empty. | How characters choose | No |
| Offices | lateral | premise | small | Two foreign offices can never be refilled once empty. | Auditor: `conferral: null` for Katepano and Kommerkiarios; reviewer: `offices.yaml:691` says this is deliberate for the first; the Kommerkiarios resigns in seed 1 season 3. | War | No |

### NERS, slice 1

- **Necessary: holds.** Orders (issue 271, dispatch 219), marches (184), war declarations (17), sittings (241), rulings (50) and levies (28)
  all ran through an office. The claim to a seat (`succeed`) was never offered in the long runs: needed, but absent in play.
- **Elegant: finding.** Who gets an office comes down to one number, the ruler's liking; a player cannot guess the odd results from that.
- **Robust: finding.** One refusal closes a seat; offices pile onto one person (7 to 13 of about 45); nothing from below removes a ruler.
- **Smooth: finding.** The same kind of announcement travels two ways: 91 of 100 learn their faction is under attack, about 10 of 98 learn a
  duke's seat is empty. A refusal is stored as "filled".

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding: missed announcement; elected seats filled from above | holds: orders, marches, levies all ran through offices | finding: offers of filled posts | finding: posts go to rivals | finding: missed announcement |
| bottom-up | holds: appointees refuse; resigning works | holds: refusal is the one check from below | finding: swearing to own or empty seats | finding: ruler cannot be removed | does not apply: nothing built up below reaches an office, so there is no handoff to test |
| vertical | finding: lands never offered | holds: without the claim the crown could not pass (widow) | holds: a claim is one act; three heirs contested cleanly once told | finding: no heirs exist | finding: missed announcement |
| lateral | finding: two offices never refilled | holds: 925 acts in other slices prompted from here | finding: one number decides appointments | finding: posts to rivals | holds: cross-faction posts allowed and priced; giving oneself one is refused |
| horizontal | finding: refusal closes the seat | holds: with nobody acting, empty seats stay at 3 for eight seasons | holds: no seat ever held twice | finding: seats emptied by death stay empty | finding: refusal stored as "filled" |
| diagonal | finding: posts to rivals | holds: private liking moves high office | finding: outcome cannot be guessed | finding: posts to rivals | holds: losing a contested succession leaves a lasting grudge |

## Slice 2 — Petitions, councils, law and courts

**Premise.** A person with a grievance takes it to someone with authority; a sitting hears it and decides; a wrongdoer can be arrested,
judged, punished and pardoned.

**Premise verdict.** The council half holds: petitions are filed, docketed, heard and decided, and leave to levy granted by a sitting is
used. The punishment half breaks: every accusation upheld gives the same result, and nobody is arrested, questioned or pardoned.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling (choice and consequence) |
|---|---|---|---|---|---|---|---|
| Courts | top-down | premise | breaks play | Whatever the crime, losing means becoming the judge's sworn servant. No court jails or bans anyone. | Auditor: 37 rulings; all 26 accusation rulings opened a duty tie, 0 detention or ban. A case opened in play names no form of hearing, so the fallback applies (`loop/effects_information.py:966`; same on origin/main). `offences.yaml` lists custody and ban; unused. Planned as workplan v17 COURTS/4, not built. | Offices, Orders | No — already planned |
| Courts | vertical | premise, R | breaks play | Arrest orders go to people who cannot arrest, sometimes to the wanted person. So nobody is ever arrested, questioned or pardoned. | Auditor: long runs `arrest` 3 tries, 0; forced 175 tries, 0; `arrest` offered 4 times. Hand test: the arrest works once the officer has the warrant (1 made, 3 resisted) — the mechanism is sound. Reviewer: of 7 warrants, 2 went to the wanted person, 2 to guards who cannot arrest, 2 to legal advisers, 1 to a real officer, who tried from another town; all 3 tries failed on "is he with the man". Hearing of the order is enough; handing over the paper is not needed. | Orders, Knowledge | No |
| Courts | top-down | N | weakens play | Being sentenced to serve the judge asks nothing of you. | Reviewer: 25 of 26 people so bound got no order from that judge that season or the next two, or before the run ended. | Orders | No, once offences carry their own penalty |
| Courts | lateral | E, S | weakens play | "Granting" a petition punishes the person named in one kind and rewards the asker in another, and the paper does not say what the wrong was. | A petition records subject, addressee and place only (auditor). Reviewer: 756 petitions = 335 accusing a person, 235 asking leave to levy, 186 pleading hunger; of 37 rulings, 26 bound the accused and 11 granted leave. | Food and goods | No for how a grant differs; the missing statement of the wrong is a design gap for the maintainer |
| Courts | bottom-up | premise, R | weakens play | A hungry town's plea is filed and never answered. | Reviewer: 186 hunger pleas, no ruling on any (auditor: `determine` needs a person as its subject; requests to levy about a town are heard). | Food and goods | Partly: what may a hungry town ask for, now that nobody feeds towns by hand? If nothing, drop the plea. |
| Courts | top-down | E | weakens play | Warrants are mostly refused. | Auditor: 123 of 142 refused. Reviewer: 88 because the judge does not command the person ordered, 35 no right over the accused. Only four seats command any officer. | How characters choose | No |
| Courts | lateral | E | weakens play | Most legal moves a character makes bounce. | Auditor, refused/tried: `construe` 476/486, `examine` 403/885, `carry` 144/177, `open_case` 136/148, `convene` 107/348, `determine` 92/187. Reviewer, main causes: `construe` 473 had no second reading; `examine` 362 aimed at a non-place; `determine` 81 outside the judge's reach; `open_case` 71 wrong court. | How characters choose | No |
| Courts | horizontal | R | weakens play | Most matters die of old age rather than being decided. | Reviewer: about 183 matters entered, 188 endings: 37 ruled, 45 dismissed, 106 ran out of time. | Argument | No |

Lead 4 from another session ("no ruling against anyone") was not observed: 37 rulings.

### NERS, slice 2

- **Necessary: split.** The council half holds: 11 rulings granted leave to levy, and 5 of 13 successful levies used such leave. The
  punishment half (warrant, arrest, question, pardon, sentence) changes nothing in play today.
- **Elegant: finding.** "Petition" covers three different things and a ruling cuts opposite ways; most refusals have one avoidable cause.
- **Robust: finding.** Nobody is ever arrested; nobody can bring a case against the King.
- **Smooth: finding.** The accusation and request routes give opposite results for "granted". Handoffs inside the council route work.

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding: one penalty for every accusation | finding: sentence asks nothing | finding: warrants mostly refused | finding: warrants to the wrong people | holds: council leave led to levies (Himmelenger, seeds 1 and 2) |
| bottom-up | finding: hunger pleas unheard | holds: 299 of 756 petitions came from town populations, their one formal voice | finding: petition kinds differ unseen | finding: ruler unreachable | holds: a petition reaches a judge's docket without further help |
| vertical | finding: no arrest | finding: warrant, arrest, question, pardon produce nothing | finding: order given to the wanted person | finding: warrants to the wrong people | finding: officer does not travel to the wanted person |
| lateral | holds: 3,801 acts in other slices prompted from here | holds: council leave is the only way past 678 refused levies | finding: most legal moves bounce | holds: 26 bound, 11 leaves, several judges | finding: grant means opposite things |
| horizontal | holds: matters are entered and do end | holds: repeated failure and lapse both end matters | holds: ruled, dismissed or lapsed are easy to follow | finding: most end by running out of time | holds: a court-imposed duty has a term and lapses |
| diagonal | holds: a false identity reached the King's court (seed 0 season 2) | holds: private plots became Church cases (seed 2 season 7) | finding: the paper does not say the wrong | finding: ruler unreachable | does not apply: no ruling yet touches war or office, so nothing crosses to test |

## Held up

Founding lordships and seating holders; refusal by an appointee being visible; resigning; an heir who has heard claiming (King's widow, day
56); a dismissed person barred from re-appointment; no seat ever held twice. Petitions reaching a docket; sittings scheduled and fired (241 and
237); decisions both ways; dismissal and lapse; an arrest that can be made or resisted once the officer has the order.

## Not done

No switched-off-rule comparison beyond seed 0. Whether giving posts to rivals changes who wins wars was not tested. Why seats emptied in the
first seasons of seed 0 by means other than death were not retried is covered by cause 1 only where a refusal preceded; the Clerk's seat was
not traced.
