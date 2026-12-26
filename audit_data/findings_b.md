# Audit B — offices, seats, succession; petitions, councils, law and courts

Auditor B of seven. Game code audited: branch `claude/audit-data-1798254000` (code of commit 99fcb21e). Audit only; no game code changed.
Status: IN PROGRESS. Written slice by slice.

Note on method: the premise sentences below were written after a first look at the verb table and the effect code, not strictly before
reading, so treat "what the words promise" as less independent than the skill asks. The NERS reviewer was given them as claims to break.

## Slice 1 — Offices, seats, succession

**Premise.** When a seat falls empty, someone with the right to it appoints or claims a new holder; the holder has the seat's powers
and lands; a holder can be appointed, removed, or lay the office down.

**Verdict.** It holds while everyone's knowledge is current (appointing, establishing lordships, refusing, laying down all run and fire),
and breaks at the point the slice exists for: after a holder dies, the seat and lands usually stay empty.

**How it was checked.** Saved runs seed0–2 (16/8/8 seasons) and the stress runs; a fresh seed-0 world with chosen holders killed in
season 1 by the engine's own death routine (Duke of Varfell + Duchess of Hafenmark, 3 seasons; the King, 2 seasons), reading each
possible appointer's and heir's memory and every offered choice; a hand-built world for the estate claim.

**Why nobody claims or appoints (the question put to auditor B)** — three separate causes, each observed:
1. The people who could act never hear. 2. A dead person's lands and papers are never offered to their heir. 3. Most people who matter have no heir at all.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Offices | top-down / bottom-up | premise, R | breaks play | The King never fills Varfell's ducal seat: he does not know the Duke is dead. Hafenmark's three possible heirs never claim: they have not heard either. | Kill test, seeds 0, seasons 1–3: ten people had heard the Varfell seat was empty, not the King (the only one who may fill it); seven had heard of Hafenmark's, none of its three heirs. King's newest news of each seat is from before the game began. After season 1: no `confer`, no `succeed` event at all. 99fcb21e. | Knowledge | Yes: is the death of an office-holder public news? Yes = seats are contested at once; no = a death can be hidden, but then something must carry the news. |
| Offices | horizontal | premise, R | breaks play | From season 9 of seed 0 the government is half gone and never returns: 19 seats empty to the end. | Saved seed0: every seat emptied by a death in seasons 7, 9, 11 (Voss, Ehrenwall, Linder) got zero appointment attempts afterwards. Seats emptied earlier got attempts only in the season they emptied, then none. 99fcb21e. (Cause for the earlier group not established.) | Knowledge, How characters choose | same as above |
| Offices | vertical | premise | breaks play | The King is killed, the widow takes the crown, and his six provinces belong to nobody. She is never offered the chance to take them. | Kill test: her season's question carries the lands as an inheritance, but `succeed` is formed only for seats with a successions entry (`engine/season/decision/options.py:498`; same on origin/main, :496 on wave 3), so it is dropped. Hand-built world (`tests/test_estate.py` world, spouse told of the death): choices offered are move, research, surveil; the same claim made by hand succeeds. 9 things still unheld after 2 seasons; KingDies stress run: 24 places with no faction against 6. | Time and world setup, War | No (the claim is built and tested; it is never offered) |
| Offices | vertical / lateral | premise, R | breaks play | Kill a duke and their lands drop out of their faction for good. | Only 5 of 99 people have any family tie naming them; the Duke of Varfell, Duchess of Hafenmark, Confessor and Ehrenwall have none, so no heir exists for their lands (seats are passed separately from lands). GreatOfficesVacated: 34 places with no faction against 6; Varfell 14 places to none. 99fcb21e. | Bonds, War | Yes: who takes heirless lands — the superior takes them back, a claim race, or they stay lordless (today)? |
| Offices | top-down | E, S | weakens play | Rulers keep offering filled posts and trying dismissals they have no right to, season after season. | Long runs: 124 of 289 appointments refused because the seat was held. Seed0: 58 dismissals refused for no authority, 49 of them one ruler on four seats, repeating every season. | How characters choose | No |
| Offices | bottom-up | E | weakens play | People constantly try to swear service to their own office, or to things that are not offices. | Long runs `oblige`: 1,977 tries, 198 took effect; 273 refused as the person's own seat, 189 not a seat, 115 already sworn, 134 banned. | How characters choose | No |
| Offices | lateral | premise | small | Two foreign offices (Katepano, Kommerkiarios) can never be refilled once empty. | Fresh seed-0 world: both have no way of being filled (`offices.yaml` `conferral: null`). | War | No (deliberate or an oversight; either is harmless at present) |

Held up: `establish` founds lordships and `confer` seats holders when the appointer knows the seat is empty (seed0 season 1, several `done`);
a refusal by the appointee is shown (`appointment.resisted`); resigning works (`release`); an heir who has heard does claim (the widow took
King and Duke of Valorsmark, day 56); a dismissed person is barred from re-appointment (`confer.banned`). No seat was held twice in any run.

## Slice 2 — Petitions, councils, law and courts

**Premise.** A person with a grievance takes it to someone with authority; a sitting hears it and decides; a wrongdoer can be arrested,
judged, punished and pardoned.

**Verdict.** It holds as far as filing, putting on the docket, calling a sitting and reaching a yes/no; it breaks at what a petition says,
what a ruling does, and at arrest.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Courts | top-down | premise | breaks play | Whatever the matter, losing a case means the same thing: you become the judge's sworn servant for a while. Nobody is ever jailed or banned by a court. | Saved runs: 37 matters determined; 26 opened a duty tie to the judge, 0 detention or ban. A case opened in play names no kind of proceeding, so the fallback is used (`loop/effects_information.py:966`, `UNDECLARED_DISPOSAL` = oblige; same on origin/main). `offences.yaml` lists custody / ban for forgery, killing and others; the ruling does not use it. | Offices (the duty tie is the same as a job), Orders | No for punishing by the offence's own listed penalty; yes if service was meant to be the penalty. |
| Courts | bottom-up | premise, E | breaks play | A petition has no complaint in it, only a name. A ruling on it lands on the person named, who may have been the one needing help, not on the petitioner or the person petitioned. | A petition records subject, addressee and place only. 756 petitions: 335 about a person, 421 about a place; none about oneself. Determined examples: petition "about Sigrid Torsvald" to the King → Sigrid owes the King service; likewise "the people of Lowenskyst Fortress". 307 of the 335 person petitions were prompted by no logged event. | Food and goods, Bonds | Yes: what should a petition ask for, and what should granting it do? |
| Courts | vertical | premise | breaks play | Over half of petitions are about a town, and no court can ever rule on one. | `determine` requires its subject to be a person (verb row `existence … Person`); 421 of 756 petitions are about a place. They are carried, docketed, then lapse (106 matters lapsed). | Food and goods, Places | same as above |
| Courts | vertical | premise | breaks play | Nobody is ever arrested. So nobody is ever questioned in custody or pardoned. | Long runs: `arrest` 3 tries, 0 passed; forced run 175 tries, 0. Hand test (fresh seed-0 world, King → guard captain): the warrant issues and stays in the King's hand; once the paper is handed to the officer by hand, the same arrest works (four of four officer/target pairs through the Duke of Valorsmark's seat: 1 made, 3 resisted; without the paper all refused). 7 warrants issued in 34 season-runs; `arrest` offered 4 times. | Orders, Knowledge | No (delivery is missing) |
| Courts | top-down | E | weakens play | Warrants are mostly refused. | Long runs 123 of 142 refused. Fresh world: only 4 seats command any officer at all (the King's: the two other dukes and Ehrenwall; the Duke of Valorsmark's: two officers; the two other duchy seats: one each); trying others fails on "no authority" and it is still offered. | How characters choose | No |
| Courts | lateral | E | weakens play | Most legal moves a character makes bounce. | Long runs refused/tried: `construe` 476/486, `open_case` 136/148 (71 no authority, 65 no charge or already heard), `carry` 144/177, `examine` 403/885, `determine` 92/187, `convene` 107/348. | How characters choose | No |
| Courts | horizontal | R, S | weakens play | The same matter is spoken for season after season and rarely ends in a ruling. | 349 docket slots formed; 157 carriages, 37 determined, 45 dismissed, 106 lapsed, 32 voided. | Argument | No |

Held up: petitions are filed and reach a docket; sittings are scheduled and fire (241 scheduled, 237 fired); a sitting can decide for or against
and the judge's own outlook moves with it; dismissal after repeated failure and lapsing both happen, so matters do end; a warrant delivered by hand
produces an arrest that can be resisted. Lead 4 from another session ("no ruling against anyone") was not observed: 37 determinations.
