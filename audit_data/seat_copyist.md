# Player seat: Carin Vedel, a copyist of the Restoration Movement with no office: settle a grudge against the Senior Inquisitor Sæmund Haelgrund

Regenerate (from /home/user/ttrpg/audit_data): `PYTHONHASHSEED=0 python harness/play.py copyist 4`
Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e. Seed 0, 4 seasons, the engine's `play_surface.serve` JSON-lines protocol.
Every row offered at every stop is in `seat_data/copyist_offers.jsonl`.

**Intent.** Bring Sæmund Haelgrund down (or failing that Arnlod Olafsson, the Cardinal of Justice): challenge or fight, accuse, bring a case or a petition, tell people against them, look into them, forge or conceal a paper.

**How picks were made.** By this written rule, not by hand: at each stop, go down the list below; each line takes at most one
row per distinct target (at most two rows per line) until the budget the game shows is spent; a row already picked twice
running is passed over if another fits. Lines that find nothing are listed as such.

1. challenge him (challenge, fight, accept)
2. accuse or bring a case (open_case, arrest, warrant)
3. petition against him (petition, carry)
4. tell or lie about him (tell, lie, speak, argue)
5. look into him (surveil, research, interview, interrogate, survey, examine)
6. make or forge a paper about him (forge, create_record, utter)
7. plot against him (conspire, riot, knot, tie)
8. do anything that names him (give, transfer, conceal, covenant, retain, issue, determine, raze, destroy_record, move)
9. find friends (petition, carry, tell, tie, commit)
10. learn something (interview, research, survey)

When someone comes to the seat asking them to do something, the seat answers `yes`.

## Where the game asked nothing, offered nothing, or hid what happened

- 10 stops; 10 stretches ran on without stopping: half the game asked this person nothing. Sheets are small (29 to 242 rows).
- Intent lines with nothing on offer (stops out of 10): petition against him 10, challenge him 10, accuse or bring a case 10, tell or lie about him 2, forge a paper about him 1, anything that names him 1. The grudge could not be acted on by any open accusation, challenge or petition at any stop.
- Questions put: "a claim has landed" 19, "need" 11.
- Picks came back: ran 27, refused 11, waited 11.
- No case, duel or petition against either was made. What the seat could do about them was tell, lie, survey, interview, tie, utter and forge (closing list of what the world records).

## Stop 1: season 1, stretch 1 of 5 (days 1-18)

Why the game stopped here: a season opens
Question put to the seat: source `claim_landed`, about c_acq_p_npc_088_p_npc_003, naming Yrsa Vossen
Question put to the seat: source `need`, about Restoration Movement, naming Yrsa Vossen
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Body 850, budget 5.

**News since the last stop:** 90 claims: tenure.opened ×58, held_by ×9, exists:Person ×3, calamity_blamed_on ×1, conquest_was ×1, secession_was ×1, einhir_lodge_searched ×1, standing_stones_broken ×1, self:community ×1, self:doctrine ×1, self:family ×1, self:happiness ×1
  - Yrsa Vossen: exists:Person = 1 (firsthand)
  - Aldric Hann: exists:Person = 1 (firsthand)
  - Uwe Askeland: exists:Person = 1 (firsthand)
  - Gustav Linder: tenure.opened = 1 (told_by)
  - the Archbishop's Representative: tenure.opened = 1 (told_by)
  - Osten Jarnstal: tenure.opened = 1 (told_by)
  - the Cardinal of Fortitude: tenure.opened = 1 (told_by)
  - Arnlod Olafsson: tenure.opened = 1 (told_by)
  - the Cardinal Justice: tenure.opened = 1 (told_by)
  - Aldric Tormann: tenure.opened = 1 (told_by)

**Offered:** 29 rows. By verb: train 12, interview 4, tie 3, release 2, surveil 1, oblige 1, examine 1, utter 1, survey 1, conceal 1, tend 1, create_record 1
- train (12): train [Sæmund Haelgrund] to=Sæmund Haelgrund, kind=copying, effort=2 · train [Sæmund Haelgrund] to=Sæmund Haelgrund, kind=inquiry, effort=2 · train [Sæmund Haelgrund] to=Sæmund Haelgrund, kind=argue, effort=2 ...
- interview (4): interview [Arnlod Olafsson] to=Arnlod Olafsson, questioning=press, on=Yrsa Vossen · interview [Arnlod Olafsson] to=Arnlod Olafsson, questioning=calm, on=Yrsa Vossen · interview [Sæmund Haelgrund] to=Sæmund Haelgrund, questioning=press, on=Yrsa Vossen ...
- tie (3): tie [Yrsa Vossen] to=Yrsa Vossen · tie [Sæmund Haelgrund] to=Sæmund Haelgrund · tie [Arnlod Olafsson] to=Arnlod Olafsson
- release (2): release [the OUGHT word 'Sæmund Haelgrund Keep the suppressed Einhir texts copied and passed on True'] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] effort=2
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- utter (1): utter [Yrsa Vossen] to=Yrsa Vossen, mood=HOLDS, cites=['c_seat_p_npc_088_off_restoration_leader_0']
- survey (1): survey [Yrsa Vossen] to=Yrsa Vossen
- conceal (1): conceal [Yrsa Vossen] to=Yrsa Vossen
- tend (1): tend [Carin Vedel] to=Carin Vedel
- create_record (1): create_record [Yrsa Vossen] to=Yrsa Vossen

**Picked:**
- row 0: interview [Arnlod Olafsson] to=Arnlod Olafsson, questioning=press, on=Yrsa Vossen (odds 0.5434816049309594) — look into him
- row 2: interview [Sæmund Haelgrund] to=Sæmund Haelgrund, questioning=press, on=Yrsa Vossen (odds 0.5434816049309594) — look into him
- row 13: tie [Yrsa Vossen] to=Yrsa Vossen (odds 0.5514243634755461) — plot against him
- row 21: tie [Sæmund Haelgrund] to=Sæmund Haelgrund (odds 0.5514243634755461) — plot against him
- row 24: tie [Arnlod Olafsson] to=Arnlod Olafsson (odds 0.5514243634755461) — find friends
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him, tell or lie about him, make or forge a paper about him, do anything that names him

## Stop 2: season 1, stretch 2 of 5 (days 19-36)

Why the game stopped here: something can no longer happen ['interview', 'Arnlod Olafsson#press', ['Arnlod Olafsson', 'Arnlod Olafsson']]; something can no longer happen ['interview', 'Sæmund Haelgrund#press', ['Sæmund Haelgrund', 'Sæmund Haelgrund']]; something can no longer happen ['tie', 'Yrsa Vossen=Yrsa Vossen=tenure.opened=1', ['Yrsa Vossen', 'Yrsa Vossen']]; something can no longer happen ['tie', 'Sæmund Haelgrund=Sæmund Haelgrund=tenure.opened=1', ['Sæmund Haelgrund', 'Sæmund Haelgrund']]; something can no longer h
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about 1472a2f5cac89408, naming Arnlod Olafsson
Question put to the seat: source `claim_landed`, about 2057371cccff3c0b, naming Arnlod Olafsson
Body 850, budget 5.

**What became of what was chosen before:**
- {"verb": "interview", "key": "Arnlod Olafsson#press", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "refused", "why": {"outcomes": [{"kind": "interview.refused", "heard": [["Arnlod Olafsson", "exists:Person", 1], ["Arnlod Olafsson", "absent", "the workshop at Grauwald"]]}]}}
- {"verb": "interview", "key": "Sæmund Haelgrund#press", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "refused", "why": {"outcomes": [{"kind": "interview.refused", "heard": [["Sæmund Haelgrund", "exists:Person", 1], ["Sæmund Haelgrund", "absent", "the workshop at Grauwald"]]}]}}
- {"verb": "tie", "key": "Yrsa Vossen=Yrsa Vossen=tenure.opened=1", "about": ["Yrsa Vossen", "Yrsa Vossen"], "fate": "refused", "why": {"outcomes": [{"kind": "tie.refused", "heard": [["Yrsa Vossen", "tie.refused", true], ["Yrsa Vossen", "absent", "the workshop at Grauwald"]]}]}}
- {"verb": "tie", "key": "Sæmund Haelgrund=Sæmund Haelgrund=tenure.opened=1", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "refused", "why": {"outcomes": [{"kind": "tie.refused", "heard": [["Sæmund Haelgrund", "tie.refused", true], ["Sæmund Haelgrund", "absent", "the workshop at Grauwald"]]}]}}
- {"verb": "tie", "key": "Arnlod Olafsson=Arnlod Olafsson=tenure.opened=1", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "refused", "why": {"outcomes": [{"kind": "tie.refused", "heard": [["Arnlod Olafsson", "tie.refused", true], ["Arnlod Olafsson", "absent", "the workshop at Grauwald"]]}]}}

**News since the last stop:** 256 claims: tenure.closed ×93, commitment.ended ×88, seen ×32, tie.refused ×6, tenure.opened ×6, absent ×5, war.declared ×5, held_by ×4, revocation.resisted ×4, body.changed ×2, exists:Person ×2, appointment.resisted ×2
  - the workshop at Grauwald: card.drawn = True (firsthand)
  - the workshop at Grauwald: card:card_hearth_fever = True (firsthand)
  - the workshop at Grauwald: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - Carin Vedel: body.changed = True (firsthand)
  - Carin Vedel: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - Carin Vedel: body.changed = True (firsthand)
  - Carin Vedel: body = 850 (firsthand)
  - Carin Vedel: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - Halvarshelm province: office.unrecognised = True (told_by)
  - the hall at Gransol: seen = {'stratum': 'binding_decision', 'marks': None, 'who': None, 'why': None} (told_by)

**Offered:** 105 rows. By verb: train 36, conspire 18, interview 12, tie 6, argue 5, tell 4, move 3, utter 2, survey 2, release 2, conceal 2, forgive 2, commit 2, lie 2, create_record 2, migrate 1, examine 1, surveil 1, tend 1, oblige 1
- train (36): train [Magnus Klapp] to=Magnus Klapp, kind=copying, effort=2 · train [Magnus Klapp] to=Magnus Klapp, kind=inquiry, effort=2 · train [Magnus Vaynard] to=Magnus Vaynard, kind=copying ...
- conspire (18): conspire [Arnlod Olafsson] to=Uwe Askeland · conspire [Sæmund Haelgrund] to=Uwe Askeland · conspire [Almud Almqvist] to=Uwe Askeland ...
- interview (12): interview [Magnus Klapp] to=Magnus Klapp, questioning=press, on=Magnus Klapp · interview [Gustav Linder] to=Gustav Linder, questioning=press, on=Gustav Linder · interview [Aldric Tormann] to=Aldric Tormann, questioning=press, on=Aldric Tormann ...
- tie (6): tie [Magnus Vaynard] to=Magnus Vaynard · tie [Aldric Tormann] to=Aldric Tormann · tie [Gustav Linder] to=Gustav Linder ...
- argue (5): argue [Restoration Movement] to=Uwe Askeland · argue [the OUGHT word 'Sæmund Haelgrund Keep the suppressed Einhir texts copied and passed on True'] to=Uwe As · argue [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justice ...
- tell (4): tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 · tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 · tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 ...
- move (3): move [the hall at Gransol] to=the hall at Gransol · move [Auerheim] to=Auerheim · move [Königsbrück] to=Königsbrück
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['c_seat_p_npc_088_off_cardinal_justice_0'] · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['c_seat_p_npc_088_off_senior_inquisitor_0']
- survey (2): survey [Sæmund Haelgrund] to=Sæmund Haelgrund · survey [Arnlod Olafsson] to=Arnlod Olafsson
- release (2): release [the OUGHT word 'Sæmund Haelgrund Keep the suppressed Einhir texts copied and passed on True'] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi
- conceal (2): conceal [Arnlod Olafsson] to=Arnlod Olafsson · conceal [Sæmund Haelgrund] to=Sæmund Haelgrund
- forgive (2): forgive [Sæmund Haelgrund] to=Sæmund Haelgrund · forgive [Arnlod Olafsson] to=Arnlod Olafsson
- commit (2): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word
- lie (2): lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False · lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False
- create_record (2): create_record [Arnlod Olafsson] to=Arnlod Olafsson · create_record [Sæmund Haelgrund] to=Sæmund Haelgrund
- migrate (1): migrate [the hall at Gransol] to=the hall at Gransol
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- tend (1): tend [Carin Vedel] to=Carin Vedel
- oblige (1): oblige [the Leader] 
Withheld: [{"verb": "give", "subject": "Arnlod Olafsson", "unmet": "held: held_by"}, {"verb": "give", "subject": "Sæmund Haelgrund", "unmet": "held: held_by"}]

**Picked:**
- row 98: tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 (odds None) — tell or lie about him
- row 101: tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 (odds None) — tell or lie about him
- row 22: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 26: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
- row 103: create_record [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — make or forge a paper about him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him

*(season 1, day 19: Uwe Askeland comes to the seat: `conspire` Arnlod Olafsson; answered `yes`)*

*(season 1, day 24: Uwe Askeland comes to the seat: `conspire` Aldric Tormann; answered `yes`)*

*(season 1, day 25: Uwe Askeland comes to the seat: `conspire` Njal Torberg; answered `yes`)*

*(season 1, day 28: Uwe Askeland comes to the seat: `conspire` Lisbeth Ehrenwall; answered `yes`)*

*(season 1, day 37: Uwe Askeland comes to the seat: `argue` a sworn word; answered `yes`)*

## Stop 3: season 2, stretch 1 of 5 (days 1-18)

Why the game stopped here: a season opens
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about 1472a2f5cac89408, naming Arnlod Olafsson
Question put to the seat: source `claim_landed`, about 2057371cccff3c0b, naming Arnlod Olafsson
Body 900, budget 5.

**What became of what was chosen before:**
- {"verb": "tell", "key": "Sæmund Haelgrund>Uwe Askeland#False=Sæmund Haelgrund=tenure.opened=1", "about": ["Sæmund Haelgrund", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.told", "degree": "Success"}]}}
- {"verb": "tell", "key": "Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=tenure.opened=1", "about": ["Arnlod Olafsson", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.told", "degree": "Partial"}]}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "ran", "why": {"outcomes": [{"kind": "faction.surveyed", "degree": "Partial"}]}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "ran", "why": {"outcomes": [{"kind": "faction.surveyed", "degree": "Overwhelming"}]}}
- {"verb": "create_record", "key": "Arnlod Olafsson=Arnlod Olafsson=tenure.opened=1", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "ran", "why": {"outcomes": [{"kind": "record.spoiled", "degree": "Failure"}]}}

**News since the last stop:** 169 claims: seen ×52, tenure.opened ×18, tenure.closed ×13, date.scheduled ×10, commitment.ended ×10, train.refused ×8, held_by ×7, plot.refused ×6, content:dispensation ×5, faction.surveyed ×4, plot.declined ×4, plot.laid ×4
  - Sæmund Haelgrund: news.told = True (firsthand, by Carin Vedel)
  - the workshop at Grauwald: seen = {'stratum': 'social', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
  - Arnlod Olafsson: news.told = True (firsthand, by Carin Vedel)
  - the workshop at Grauwald: seen = {'stratum': 'social', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
  - Carin Vedel: faction.surveyed = True (firsthand, by Carin Vedel)
  - a paper: faction.surveyed = True (firsthand, by Carin Vedel)
  - a paper: seen = {'stratum': 'uncontested_material', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
  - a paper: content:faction_sheet = [['proposition', 'Church Of Solmund'], ['members', []], ['holdings', []], ['seats', []], [ (firsthand, by Carin Vedel)
  - the workshop at Grauwald: seen = {'stratum': 'social', 'marks': [], 'who': 'Uwe Askeland', 'why': None} (firsthand)
  - Carin Vedel: faction.surveyed = True (firsthand, by Carin Vedel)

**Offered:** 242 rows. By verb: train 108, interview 36, conspire 19, tie 17, move 13, forge 12, argue 8, commit 4, tell 4, release 3, utter 2, survey 2, migrate 2, conceal 2, forgive 2, lie 2, create_record 2, tend 1, examine 1, surveil 1, oblige 1
- train (108): train [Kolbrun Thale] to=Kolbrun Thale, kind=copying · train [Kolbrun Thale] to=Kolbrun Thale, kind=inquiry · train [Theodor Kreutz] to=Theodor Kreutz, kind=copying, effort=2 ...
- interview (36): interview [Almud Almqvist] to=Almud Almqvist, questioning=press, on=Almud Almqvist · interview [Almud Almqvist] to=Almud Almqvist, questioning=calm, on=Almud Almqvist · interview [Arne Himlensendt] to=Arne Himlensendt, questioning=press, on=Arne Himlensendt ...
- conspire (19): conspire [Arnlod Olafsson] to=Uwe Askeland · conspire [Sæmund Haelgrund] to=Uwe Askeland · conspire [Almud Almqvist] to=Uwe Askeland ...
- tie (17): tie [Gerik Strand] to=Gerik Strand · tie [Stephanos Doukas] to=Stephanos Doukas · tie [Osten Jarnstal] to=Osten Jarnstal ...
- move (13): move [Yrnastead] to=Yrnastead · move [Valorsplatz] to=Valorsplatz · move [Auerheim] to=Auerheim ...
- forge (12): forge [a paper] to=Yrsa Vossen · forge [a paper] to=Sæmund Haelgrund · forge [a paper] to=Uwe Askeland ...
- argue (8): argue [Restoration Movement] to=Uwe Askeland · argue [plot:p_npc_087:off_legal_advisor_hm] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland ...
- commit (4): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word ...
- tell (4): tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 · tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 · tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 ...
- release (3): release [plot:p_npc_087:off_legal_advisor_hm] · release [the OUGHT word 'Sæmund Haelgrund Keep the suppressed Einhir texts copied and passed on True'] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['26be201da87f1787'] · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['dbfa0d575fdc9138']
- survey (2): survey [Sæmund Haelgrund] to=Sæmund Haelgrund · survey [Arnlod Olafsson] to=Arnlod Olafsson
- migrate (2): migrate [the hall at Gransol] to=the hall at Gransol · migrate [the court at Valorsplatz] to=the court at Valorsplatz
- conceal (2): conceal [Sæmund Haelgrund] to=Sæmund Haelgrund · conceal [Arnlod Olafsson] to=Arnlod Olafsson
- forgive (2): forgive [Arnlod Olafsson] to=Arnlod Olafsson · forgive [Sæmund Haelgrund] to=Sæmund Haelgrund
- lie (2): lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False · lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False
- create_record (2): create_record [Sæmund Haelgrund] to=Sæmund Haelgrund · create_record [Arnlod Olafsson] to=Arnlod Olafsson
- tend (1): tend [Carin Vedel] to=Carin Vedel
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] 
Withheld: [{"verb": "give", "subject": "Arnlod Olafsson", "unmet": "held: held_by"}, {"verb": "give", "subject": "Sæmund Haelgrund", "unmet": "held: held_by"}]

**Picked:**
- row 236: tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 (odds None) — tell or lie about him
- row 239: tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=1 (odds None) — tell or lie about him
- row 44: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 47: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
- row 56: forge [a paper] to=Sæmund Haelgrund (odds None) — make or forge a paper about him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him

*(season 2, day 1: Uwe Askeland comes to the seat: `argue` Restoration Movement; answered `yes`)*

*(season 2, day 19: Uwe Askeland comes to the seat: `conspire` Arnlod Olafsson; answered `yes`)*

*(season 2, day 22: Uwe Askeland comes to the seat: `conspire` Gustav Linder; answered `yes`)*

*(season 2, day 23: Uwe Askeland comes to the seat: `conspire` Lisbeth Ehrenwall; answered `yes`)*

*(season 2, day 26: Yrsa Vossen comes to the seat: `covenant` Restoration Movement; answered `yes`)*

*(season 2, day 41: Uwe Askeland comes to the seat: `argue` Valorsmark; answered `yes`)*

## Stop 4: season 3, stretch 1 of 5 (days 1-18)

Why the game stopped here: a season opens
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about 4ba52108565e8243, naming Arnlod Olafsson
Question put to the seat: source `claim_landed`, about 52c28550b991e049, naming Arnlod Olafsson
Body 950, budget 5.

**What became of what was chosen before:**
- {"verb": "tell", "key": "Sæmund Haelgrund>Uwe Askeland#False=Sæmund Haelgrund=tenure.opened=1", "about": ["Sæmund Haelgrund", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.untold", "degree": "Failure"}]}}
- {"verb": "tell", "key": "Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=tenure.opened=1", "about": ["Arnlod Olafsson", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.untold", "degree": "Failure"}]}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "ran", "why": {"outcomes": [{"kind": "survey.failed", "degree": "Failure"}]}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "ran", "why": {"outcomes": [{"kind": "faction.surveyed", "degree": "Success"}]}}
- {"verb": "forge", "key": "a paper>Sæmund Haelgrund", "about": ["a paper", "Sæmund Haelgrund"], "fate": "ran", "why": {"outcomes": [{"kind": "record.forged", "degree": "Overwhelming"}]}}

**News since the last stop:** 253 claims: seen ×56, tenure.closed ×33, commitment.ended ×26, date.scheduled ×18, tenure.opened ×15, dispensation.ignored ×13, content:dispensation ×12, held_by ×8, plot.refused ×6, matter.docketed ×5, pursuit.moved ×5, term.matured ×4
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': '5326d0ff7ec360a4'} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - a paper: matter.docketed = True (told_by)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (told_by)

**Offered:** 146 rows. By verb: train 30, forge 24, conspire 20, argue 14, interview 10, commit 9, move 6, tie 5, release 4, tell 4, utter 2, petition 2, migrate 2, survey 2, conceal 2, forgive 2, lie 2, create_record 2, tend 1, examine 1, surveil 1, oblige 1
- train (30): train [Torvi Heljason] to=Torvi Heljason, kind=copying, effort=2 · train [Torvi Heljason] to=Torvi Heljason, kind=inquiry, effort=2 · train [Torvi Heljason] to=Torvi Heljason, kind=argue, effort=2 ...
- forge (24): forge [a paper] to=Aldric Hann · forge [a paper] to=Uwe Askeland · forge [a paper] to=Sæmund Haelgrund ...
- conspire (20): conspire [Almud Almqvist] to=Uwe Askeland · conspire [Arnlod Olafsson] to=Uwe Askeland · conspire [Lisbeth Ehrenwall] to=Uwe Askeland ...
- argue (14): argue [Restoration Movement] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland ...
- interview (10): interview [Almud Almqvist] to=Almud Almqvist, questioning=press, on=Almud Almqvist · interview [Almud Almqvist] to=Almud Almqvist, questioning=calm, on=Almud Almqvist · interview [Inge Baralta] to=Inge Baralta, questioning=press, on=Inge Baralta ...
- commit (9): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word ...
- move (6): move [Gelbgrund] to=Gelbgrund · move [Saltbrück] to=Saltbrück · move [the court at Valorsplatz] to=the court at Valorsplatz ...
- tie (5): tie [Torvi Heljason] to=Torvi Heljason · tie [Hedda Kronvald] to=Hedda Kronvald · tie [Olaf Geirson] to=Olaf Geirson ...
- release (4): release [plot:p_npc_087:off_archbishops_rep] · release [plot:p_npc_087:off_legal_advisor_hm] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi ...
- tell (4): tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 · tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 · tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 ...
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['26be201da87f1787'] · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['eeb9780c8afd3288']
- petition (2): petition [Magnus Vaynard] to=Lenneth Almqvist, from=the workshop at Grauwald · petition [Almud Almqvist] to=Magnus Vaynard, from=the workshop at Grauwald
- migrate (2): migrate [the hall at Gransol] to=the hall at Gransol · migrate [the court at Valorsplatz] to=the court at Valorsplatz
- survey (2): survey [Arnlod Olafsson] to=Arnlod Olafsson · survey [Sæmund Haelgrund] to=Sæmund Haelgrund
- conceal (2): conceal [Sæmund Haelgrund] to=Sæmund Haelgrund · conceal [Arnlod Olafsson] to=Arnlod Olafsson
- forgive (2): forgive [Arnlod Olafsson] to=Arnlod Olafsson · forgive [Sæmund Haelgrund] to=Sæmund Haelgrund
- lie (2): lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False · lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False
- create_record (2): create_record [Sæmund Haelgrund] to=Sæmund Haelgrund · create_record [Arnlod Olafsson] to=Arnlod Olafsson
- tend (1): tend [Carin Vedel] to=Carin Vedel
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] 
Withheld: [{"verb": "give", "subject": "Arnlod Olafsson", "unmet": "held: held_by"}, {"verb": "give", "subject": "Sæmund Haelgrund", "unmet": "held: held_by"}]

**Picked:**
- row 130: lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False (odds None) — tell or lie about him
- row 134: lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False (odds None) — tell or lie about him
- row 33: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
- row 39: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 45: forge [a paper] to=Arnlod Olafsson (odds None) — make or forge a paper about him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him

*(season 3, day 1: Yrsa Vossen comes to the seat: `covenant` Restoration Movement; answered `yes`)*

## Stop 5: season 3, stretch 2 of 5 (days 19-36)

Why the game stopped here: something can no longer happen ['lie', 'Sæmund Haelgrund>Uwe Askeland#False=Sæmund Haelgrund=exists:Person=0', ['Sæmund Haelgrund', 'Uwe Askeland']]; something can no longer happen ['lie', 'Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=exists:Person=0', ['Arnlod Olafsson', 'Uwe Askeland']]
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about 0c16d3408052e868, naming Arnlod Olafsson
Question put to the seat: source `claim_landed`, about 1a060b9706fc861a, naming Arnlod Olafsson
Body 950, budget 5.

**What became of what was chosen before:**
- {"verb": "lie", "key": "Sæmund Haelgrund>Uwe Askeland#False=Sæmund Haelgrund=exists:Person=0", "about": ["Sæmund Haelgrund", "Uwe Askeland"], "fate": "refused", "why": {"outcomes": [{"kind": "tell.refused", "heard": [["Sæmund Haelgrund", "tell.refused", true], ["Uwe Askeland", "absent", "the workshop at Grauwald"]]}]}}
- {"verb": "lie", "key": "Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=exists:Person=0", "about": ["Arnlod Olafsson", "Uwe Askeland"], "fate": "refused", "why": {"outcomes": [{"kind": "tell.refused", "heard": [["Arnlod Olafsson", "tell.refused", true]]}]}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "ran", "why": {"outcomes": [{"kind": "faction.surveyed", "degree": "Overwhelming"}]}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "ran", "why": {"outcomes": [{"kind": "survey.failed", "degree": "Failure"}]}}
- {"verb": "forge", "key": "a paper>Arnlod Olafsson", "about": ["a paper", "Arnlod Olafsson"], "fate": "ran", "why": {"outcomes": [{"kind": "record.forged", "degree": "Partial"}]}}

**News since the last stop:** 116 claims: seen ×28, duty.lapsed ×22, tenure.closed ×16, date.scheduled ×12, commitment.ended ×9, matter.docketed ×6, term.matured ×3, faction.surveyed ×2, content:faction_sheet ×2, tell.refused ×2, record.forged ×2, pursuit.moved ×2
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': 'c67123e5b8e5a6d1'} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': '321745f51fdcee41'} (firsthand)
  - Arnlod Olafsson: duty.lapsed = True (told_by)
  - 005406a18645a1f3: duty.lapsed = True (told_by)
  - 005406a18645a1f3: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (told_by)
  - Maret Uln: duty.lapsed = True (told_by)

**Offered:** 81 rows. By verb: forge 36, commit 10, train 6, release 4, interview 2, utter 2, migrate 2, survey 2, petition 2, move 2, conceal 2, forgive 2, research 2, create_record 2, tend 1, examine 1, surveil 1, oblige 1, tie 1
- forge (36): forge [a paper] to=Aldric Hann · forge [a paper] to=Uwe Askeland · forge [a paper] to=Sæmund Haelgrund ...
- commit (10): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word ...
- train (6): train [Almud Almqvist] to=Almud Almqvist, kind=copying, effort=2 · train [Almud Almqvist] to=Almud Almqvist, kind=inquiry, effort=2 · train [Almud Almqvist] to=Almud Almqvist, kind=argue, effort=2 ...
- release (4): release [plot:p_npc_087:off_archbishops_rep] · release [plot:p_npc_087:off_legal_advisor_hm] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi ...
- interview (2): interview [Almud Almqvist] to=Almud Almqvist, questioning=press, on=Almud Almqvist · interview [Almud Almqvist] to=Almud Almqvist, questioning=calm, on=Almud Almqvist
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['26be201da87f1787'] · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['eeb9780c8afd3288', '672c696e2cfe4ab9']
- migrate (2): migrate [the hall at Gransol] to=the hall at Gransol · migrate [the court at Valorsplatz] to=the court at Valorsplatz
- survey (2): survey [Arnlod Olafsson] to=Arnlod Olafsson · survey [Sæmund Haelgrund] to=Sæmund Haelgrund
- petition (2): petition [Magnus Vaynard] to=Lenneth Almqvist, from=the workshop at Grauwald · petition [Almud Almqvist] to=Magnus Vaynard, from=the workshop at Grauwald
- move (2): move [the court at Valorsplatz] to=the court at Valorsplatz · move [the hall at Gransol] to=the hall at Gransol
- conceal (2): conceal [Sæmund Haelgrund] to=Sæmund Haelgrund · conceal [Arnlod Olafsson] to=Arnlod Olafsson
- forgive (2): forgive [Arnlod Olafsson] to=Arnlod Olafsson · forgive [Sæmund Haelgrund] to=Sæmund Haelgrund
- research (2): research [a paper] to=a paper · research [a paper] to=a paper
- create_record (2): create_record [Sæmund Haelgrund] to=Sæmund Haelgrund · create_record [Arnlod Olafsson] to=Arnlod Olafsson
- tend (1): tend [Carin Vedel] to=Carin Vedel
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] 
- tie (1): tie [Almud Almqvist] to=Almud Almqvist

**Picked:**
- row 7: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
- row 11: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 71: create_record [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — make or forge a paper about him
- row 2: utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['26be201da87f1787'] (odds 1.0) — make or forge a paper about him
- row 80: tie [Almud Almqvist] to=Almud Almqvist (odds 0.5514243634755461) — plot against him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him, tell or lie about him

## Stop 6: season 3, stretch 3 of 5 (days 37-54)

Why the game stopped here: something can no longer happen ['tie', 'Almud Almqvist=Almud Almqvist=tenure.opened=1', ['Almud Almqvist', 'Almud Almqvist']]
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about 09359bb8819811f8, naming 
Question put to the seat: source `claim_landed`, about 2bbad5b7c64bde6f, naming Sæmund Haelgrund
Body 950, budget 5.

**What became of what was chosen before:**
- {"verb": "create_record", "key": "Sæmund Haelgrund=Sæmund Haelgrund=survey.failed=True", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "ran", "why": {"outcomes": [{"kind": "record.created", "degree": "Overwhelming"}]}}
- {"verb": "utter", "key": "Arnlod Olafsson#('26be201da87f1787',)=Arnlod Olafsson=record.spoiled=True", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "ran", "why": {"outcomes": [{"kind": "proposition.uttered", "degree": "Failure"}]}}
- {"verb": "tie", "key": "Almud Almqvist=Almud Almqvist=tenure.opened=1", "about": ["Almud Almqvist", "Almud Almqvist"], "fate": "refused", "why": {"outcomes": [{"kind": "tie.refused", "heard": [["Almud Almqvist", "tie.refused", true]]}]}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "waited", "why": {"reason": "not_begun"}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "waited", "why": {"reason": "not_begun"}}

**News since the last stop:** 43 claims: tenure.opened ×12, seen ×9, pursuit.moved ×4, held_by ×4, record.created ×2, proposition.uttered ×2, matter.turned ×2, matter.carried ×2, tie.refused ×2, date.scheduled ×2, content:account ×1, war.declared ×1
  - Carin Vedel: record.created = True (firsthand, by Carin Vedel)
  - a paper: record.created = True (firsthand, by Carin Vedel)
  - a paper: seen = {'stratum': 'uncontested_material', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
  - a paper: content:account = [['terms', 'Sæmund Haelgrund'], ['said', [['subject', 'Sæmund Haelgrund'], ['predicate', ' (firsthand, by Carin Vedel)
  - Arne Himlensendt: pursuit.moved = True (told_by)
  - Sæmund Haelgrund: pursuit.moved = True (told_by)
  - Sæmund Haelgrund: seen = {'stratum': 'social', 'marks': None, 'who': None, 'why': None} (told_by)
  - the workshop at Grauwald: seen = {'stratum': 'social', 'marks': [], 'who': 'Uwe Askeland', 'why': None} (firsthand)
  - Carin Vedel: proposition.uttered = True (firsthand, by Carin Vedel)
  - a sworn word: proposition.uttered = True (firsthand, by Carin Vedel)
Calendar: [{"mark": "own", "what": "survey", "subject": "Arnlod Olafsson", "with": null, "from": null, "until": null, "possible": true}, {"mark": "own", "what": "survey", "subject": "Sæmund Haelgrund", "with": null, "from": null, "until": null, "possible": true}]

**Offered:** 205 rows. By verb: train 54, forge 42, conspire 20, interview 18, argue 15, commit 10, tie 7, move 6, release 4, tell 4, challenge 3, utter 2, migrate 2, survey 2, conceal 2, forgive 2, research 2, petition 2, lie 2, create_record 2, tend 1, examine 1, surveil 1, oblige 1
- train (54): train [Torvi Heljason] to=Torvi Heljason, kind=copying, effort=2 · train [Torvi Heljason] to=Torvi Heljason, kind=inquiry, effort=2 · train [the people of Gelbgrund] to=the people of Gelbgrund, kind=copying ...
- forge (42): forge [a paper] to=Aldric Hann · forge [a paper] to=Uwe Askeland · forge [a paper] to=Sæmund Haelgrund ...
- conspire (20): conspire [Almud Almqvist] to=Uwe Askeland · conspire [Arnlod Olafsson] to=Uwe Askeland · conspire [Lisbeth Ehrenwall] to=Uwe Askeland ...
- interview (18): interview [Almud Almqvist] to=Almud Almqvist, questioning=press, on=Almud Almqvist · interview [Almud Almqvist] to=Almud Almqvist, questioning=calm, on=Almud Almqvist · interview [Inge Baralta] to=Inge Baralta, questioning=press, on=Inge Baralta ...
- argue (15): argue [Restoration Movement] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland ...
- commit (10): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word ...
- tie (7): tie [Torvi Heljason] to=Torvi Heljason · tie [the guard of the King] to=the guard of the King · tie [Hedda Kronvald] to=Hedda Kronvald ...
- move (6): move [Gelbgrund] to=Gelbgrund · move [Saltbrück] to=Saltbrück · move [the court at Valorsplatz] to=the court at Valorsplatz ...
- release (4): release [plot:p_npc_087:off_archbishops_rep] · release [plot:p_npc_087:off_legal_advisor_hm] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi ...
- tell (4): tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 · tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 · tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 ...
- challenge (3): challenge [Uwe Askeland] to=Uwe Askeland, stakes=yield · challenge [Uwe Askeland] to=Uwe Askeland, stakes=blood · challenge [Uwe Askeland] to=Uwe Askeland, stakes=death
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['26be201da87f1787'] · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['eeb9780c8afd3288', '672c696e2cfe4ab9']
- migrate (2): migrate [the hall at Gransol] to=the hall at Gransol · migrate [the court at Valorsplatz] to=the court at Valorsplatz
- survey (2): survey [Arnlod Olafsson] to=Arnlod Olafsson · survey [Sæmund Haelgrund] to=Sæmund Haelgrund
- conceal (2): conceal [Sæmund Haelgrund] to=Sæmund Haelgrund · conceal [Arnlod Olafsson] to=Arnlod Olafsson
- forgive (2): forgive [Arnlod Olafsson] to=Arnlod Olafsson · forgive [Sæmund Haelgrund] to=Sæmund Haelgrund
- research (2): research [a paper] to=a paper · research [a paper] to=a paper
- petition (2): petition [Magnus Vaynard] to=Björn Holdar, from=the workshop at Grauwald · petition [Almud Almqvist] to=Magnus Vaynard, from=the workshop at Grauwald
- lie (2): lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False · lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False
- create_record (2): create_record [Sæmund Haelgrund] to=Sæmund Haelgrund · create_record [Arnlod Olafsson] to=Arnlod Olafsson
- tend (1): tend [Carin Vedel] to=Carin Vedel
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] 
Withheld: [{"verb": "give", "subject": "Arnlod Olafsson", "unmet": "held: held_by"}, {"verb": "give", "subject": "Sæmund Haelgrund", "unmet": "held: held_by"}]

**Picked:**
- row 142: argue [the OUGHT word 'Sæmund Haelgrund Keep the suppressed Einhir texts copied and passed on True'] to=Uwe Askeland (odds None) — tell or lie about him
- row 190: tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 (odds None) — tell or lie about him
- row 33: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
- row 39: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 10: utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['eeb9780c8afd3288', '672c696e2cfe4ab9'] (odds 1.0) — make or forge a paper about him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him

*(season 3, day 37: Uwe Askeland comes to the seat: `argue` Restoration Movement; answered `yes`)*

*(season 3, day 39: Uwe Askeland comes to the seat: `argue` a sworn word; answered `yes`)*

*(season 3, day 55: Uwe Askeland comes to the seat: `conspire` Gustav Linder; answered `yes`)*

*(season 3, day 73: Uwe Askeland comes to the seat: `conspire` Gustav Linder; answered `yes`)*

## Stop 7: season 4, stretch 1 of 5 (days 1-18)

Why the game stopped here: a season opens
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about 09359bb8819811f8, naming 
Question put to the seat: source `claim_landed`, about 21d0dedfb113a959, naming Yrsa Vossen
Body 1000, budget 5.

**What became of what was chosen before:**
- {"verb": "argue", "key": "prop_npc_088>Uwe Askeland", "about": ["prop_npc_088", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "argument.lost", "degree": "Failure"}, {"kind": "pursuit.moved", "degree": "Failure"}]}}
- {"verb": "tell", "key": "Sæmund Haelgrund>Uwe Askeland#False=Sæmund Haelgrund=survey.failed=True", "about": ["Sæmund Haelgrund", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.untold", "degree": "Failure"}]}}
- {"verb": "utter", "key": "Sæmund Haelgrund#('eeb9780c8afd3288', '672c696e2cfe4ab9')=Sæmund Haelgrund=survey.failed=True", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "ran", "why": {"outcomes": [{"kind": "proposition.uttered", "degree": "Partial"}]}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "waited", "why": {"reason": "not_begun"}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "waited", "why": {"reason": "not_begun"}}

**News since the last stop:** 120 claims: seen ×40, tenure.closed ×16, commitment.ended ×14, pursuit.moved ×12, argument.won ×6, argument.lost ×5, tie.refused ×4, date.scheduled ×3, train.refused ×3, plot.refused ×3, tenure.opened ×3, proposition.uttered ×2
  - a paper: dispensation.issued = True (told_by)
  - a paper: seen = {'stratum': 'binding_decision', 'marks': None, 'who': None, 'why': None} (told_by)
  - a paper: content:dispensation = [['terms', 'a sworn word'], ['to', ['Aldric Hann']], ['at', None], ['force', 'Success']] (told_by)
  - Carin Vedel: argument.lost = True (firsthand, by Carin Vedel)
  - the OUGHT word 'Sæmund Haelgrund Keep the suppressed Einhir texts copied and passed on True': exists:Proposition = 1 (firsthand, by Carin Vedel)
  - Carin Vedel: seen = {'stratum': 'social', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
  - Carin Vedel: pursuit.moved = True (firsthand, by Carin Vedel)
  - Carin Vedel: seen = {'stratum': 'social', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
  - Sæmund Haelgrund: news.untold = True (firsthand, by Carin Vedel)
  - the workshop at Grauwald: seen = {'stratum': 'social', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
Calendar: [{"mark": "own", "what": "survey", "subject": "Arnlod Olafsson", "with": null, "from": null, "until": null, "possible": true}, {"mark": "own", "what": "survey", "subject": "Sæmund Haelgrund", "with": null, "from": null, "until": null, "possible": true}]

**Offered:** 209 rows. By verb: train 54, forge 42, conspire 20, interview 18, argue 15, commit 10, tie 9, move 7, release 4, tell 4, migrate 3, challenge 3, utter 2, survey 2, conceal 2, forgive 2, research 2, petition 2, lie 2, create_record 2, exchange 1, examine 1, surveil 1, oblige 1
- train (54): train [the people of Erzbach] to=the people of Erzbach, kind=copying · train [the people of Erzbach] to=the people of Erzbach, kind=inquiry · train [the guard of the King] to=the guard of the King, kind=copying ...
- forge (42): forge [a paper] to=Arnlod Olafsson · forge [a paper] to=Sæmund Haelgrund · forge [a paper] to=Uwe Askeland ...
- conspire (20): conspire [Almud Almqvist] to=Uwe Askeland · conspire [Arnlod Olafsson] to=Uwe Askeland · conspire [Lisbeth Ehrenwall] to=Uwe Askeland ...
- interview (18): interview [Almud Almqvist] to=Almud Almqvist, questioning=press, on=Almud Almqvist · interview [Almud Almqvist] to=Almud Almqvist, questioning=calm, on=Almud Almqvist · interview [Inge Baralta] to=Inge Baralta, questioning=press, on=Inge Baralta ...
- argue (15): argue [Restoration Movement] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland · argue [plot:p_npc_087:off_legal_advisor_hm] to=Uwe Askeland ...
- commit (10): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word ...
- tie (9): tie [the guard of the King] to=the guard of the King · tie [the people of Erzbach] to=the people of Erzbach · tie [the people of Gelbgrund] to=the people of Gelbgrund ...
- move (7): move [Gelbgrund] to=Gelbgrund · move [Saltbrück] to=Saltbrück · move [the hall at Gransol] to=the hall at Gransol ...
- release (4): release [plot:p_npc_087:off_legal_advisor_hm] · release [plot:p_npc_087:off_archbishops_rep] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi ...
- tell (4): tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 · tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 · tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 ...
- migrate (3): migrate [the court at Valorsplatz] to=the court at Valorsplatz · migrate [the hall at Gransol] to=the hall at Gransol · migrate [Auerheim] to=Auerheim
- challenge (3): challenge [Uwe Askeland] to=Uwe Askeland, stakes=yield · challenge [Uwe Askeland] to=Uwe Askeland, stakes=blood · challenge [Uwe Askeland] to=Uwe Askeland, stakes=death
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['26be201da87f1787'] · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['eeb9780c8afd3288', '672c696e2cfe4ab9']
- survey (2): survey [Arnlod Olafsson] to=Arnlod Olafsson · survey [Sæmund Haelgrund] to=Sæmund Haelgrund
- conceal (2): conceal [Arnlod Olafsson] to=Arnlod Olafsson · conceal [Sæmund Haelgrund] to=Sæmund Haelgrund
- forgive (2): forgive [Sæmund Haelgrund] to=Sæmund Haelgrund · forgive [Arnlod Olafsson] to=Arnlod Olafsson
- research (2): research [a paper] to=a paper · research [a paper] to=a paper
- petition (2): petition [Magnus Vaynard] to=Björn Holdar, from=the workshop at Grauwald · petition [Almud Almqvist] to=Magnus Vaynard, from=the workshop at Grauwald
- lie (2): lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False · lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False
- create_record (2): create_record [Sæmund Haelgrund] to=Sæmund Haelgrund · create_record [Arnlod Olafsson] to=Arnlod Olafsson
- exchange (1): exchange [Auerheim] from=the workshop at Grauwald, kind=grain, amount=1, to=Auerheim, return_kind=salt, return
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] 
Withheld: [{"verb": "give", "subject": "Arnlod Olafsson", "unmet": "held: held_by"}, {"verb": "give", "subject": "Sæmund Haelgrund", "unmet": "held: held_by"}]

**Picked:**
- row 195: tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 (odds None) — tell or lie about him
- row 198: tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 (odds None) — tell or lie about him
- row 42: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
- row 44: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 46: forge [a paper] to=Arnlod Olafsson (odds None) — make or forge a paper about him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him

*(season 4, day 4: Uwe Askeland comes to the seat: `argue` Restoration Movement; answered `yes`)*

*(season 4, day 5: Uwe Askeland comes to the seat: `argue` a sworn word; answered `yes`)*

*(season 4, day 8: Uwe Askeland comes to the seat: `argue` a sworn word; answered `yes`)*

## Stop 8: season 4, stretch 2 of 5 (days 19-36)

Why the game stopped here: something can no longer happen ['survey', 'Arnlod Olafsson', ['Arnlod Olafsson', 'Arnlod Olafsson']]
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about ab0459509adafdee, naming 
Question put to the seat: source `claim_landed`, about 4abe1c2800b15279, naming Arnlod Olafsson
Body 1000, budget 5.

**What became of what was chosen before:**
- {"verb": "tell", "key": "Sæmund Haelgrund>Uwe Askeland#False=Sæmund Haelgrund=news.told=True", "about": ["Sæmund Haelgrund", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.untold", "degree": "Failure"}]}}
- {"verb": "tell", "key": "Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=news.told=True", "about": ["Arnlod Olafsson", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.told", "degree": "Success"}]}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "refused", "why": {"outcomes": [{"kind": "survey.refused", "heard": [["Arnlod Olafsson", "survey.refused", true]]}]}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "ran", "why": {"outcomes": [{"kind": "survey.failed", "degree": "Failure"}]}}
- {"verb": "forge", "key": "a paper>Arnlod Olafsson", "about": ["a paper", "Arnlod Olafsson"], "fate": "ran", "why": {"outcomes": [{"kind": "record.forged", "degree": "Overwhelming"}]}}

**News since the last stop:** 140 claims: seen ×45, commitment.ended ×16, tenure.closed ×15, duty.lapsed ×10, date.scheduled ×9, term.matured ×8, pursuit.moved ×6, argument.lost ×5, matter.docketed ×3, matter.turned ×2, matter.carried ×2, record.forged ×2
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': 'ffe4067dd5842cda'} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)
  - a paper: term.matured = True (firsthand)
  - a paper: seen = {'stratum': None, 'marks': None, 'who': None, 'why': None} (firsthand)

**Offered:** 228 rows. By verb: train 60, forge 48, interview 20, conspire 20, argue 16, commit 11, tie 9, move 8, release 4, research 4, tell 4, challenge 3, migrate 3, utter 2, survey 2, conceal 2, forgive 2, petition 2, lie 2, create_record 2, exchange 1, examine 1, surveil 1, oblige 1
- train (60): train [the people of Geirsvik] to=the people of Geirsvik, kind=copying · train [the people of Geirsvik] to=the people of Geirsvik, kind=inquiry · train [the people of Erzbach] to=the people of Erzbach, kind=copying ...
- forge (48): forge [a paper] to=Arnlod Olafsson · forge [a paper] to=Sæmund Haelgrund · forge [a paper] to=Uwe Askeland ...
- interview (20): interview [Almud Almqvist] to=Almud Almqvist, questioning=press, on=Almud Almqvist · interview [Almud Almqvist] to=Almud Almqvist, questioning=calm, on=Almud Almqvist · interview [Inge Baralta] to=Inge Baralta, questioning=press, on=Inge Baralta ...
- conspire (20): conspire [Almud Almqvist] to=Uwe Askeland · conspire [Arnlod Olafsson] to=Uwe Askeland · conspire [Lisbeth Ehrenwall] to=Uwe Askeland ...
- argue (16): argue [Restoration Movement] to=Uwe Askeland · argue [plot:p_npc_087:off_legal_advisor_hm] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland ...
- commit (11): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word ...
- tie (9): tie [the guard of the King] to=the guard of the King · tie [the people of Erzbach] to=the people of Erzbach · tie [the people of Gelbgrund] to=the people of Gelbgrund ...
- move (8): move [Gelbgrund] to=Gelbgrund · move [Geirsvik] to=Geirsvik · move [Saltbrück] to=Saltbrück ...
- release (4): release [plot:p_npc_087:off_legal_advisor_hm] · release [plot:p_npc_087:off_archbishops_rep] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi ...
- research (4): research [a paper] to=a paper · research [a paper] to=a paper · research [a paper] to=a paper ...
- tell (4): tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 · tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 · tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 ...
- challenge (3): challenge [Uwe Askeland] to=Uwe Askeland, stakes=yield · challenge [Uwe Askeland] to=Uwe Askeland, stakes=blood · challenge [Uwe Askeland] to=Uwe Askeland, stakes=death
- migrate (3): migrate [the court at Valorsplatz] to=the court at Valorsplatz · migrate [the hall at Gransol] to=the hall at Gransol · migrate [Auerheim] to=Auerheim
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['6bec61145533dbe2', '9e408fc3b4d14fcb'] · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['eeb9780c8afd3288', '672c696e2cfe4ab9', '64b5
- survey (2): survey [Arnlod Olafsson] to=Arnlod Olafsson · survey [Sæmund Haelgrund] to=Sæmund Haelgrund
- conceal (2): conceal [Arnlod Olafsson] to=Arnlod Olafsson · conceal [Sæmund Haelgrund] to=Sæmund Haelgrund
- forgive (2): forgive [Sæmund Haelgrund] to=Sæmund Haelgrund · forgive [Arnlod Olafsson] to=Arnlod Olafsson
- petition (2): petition [Magnus Vaynard] to=Björn Holdar, from=the workshop at Grauwald · petition [Almud Almqvist] to=Magnus Vaynard, from=the workshop at Grauwald
- lie (2): lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False · lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False
- create_record (2): create_record [Sæmund Haelgrund] to=Sæmund Haelgrund · create_record [Arnlod Olafsson] to=Arnlod Olafsson
- exchange (1): exchange [Auerheim] from=the workshop at Grauwald, kind=grain, amount=1, to=Auerheim, return_kind=salt, return
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] 
Withheld: [{"verb": "give", "subject": "Arnlod Olafsson", "unmet": "held: held_by"}, {"verb": "give", "subject": "Sæmund Haelgrund", "unmet": "held: held_by"}]

**Picked:**
- row 218: tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=1 (odds None) — tell or lie about him
- row 213: lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False (odds None) — tell or lie about him
- row 40: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
- row 42: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 4: utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['6bec61145533dbe2', '9e408fc3b4d14fcb'] (odds 1.0) — make or forge a paper about him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him

*(season 4, day 22: Uwe Askeland comes to the seat: `conspire` Gustav Linder; answered `yes`)*

## Stop 9: season 4, stretch 3 of 5 (days 37-54)

Why the game stopped here: something can no longer happen ['survey', 'Arnlod Olafsson', ['Arnlod Olafsson', 'Arnlod Olafsson']]
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about ab0459509adafdee, naming 
Question put to the seat: source `claim_landed`, about 6c5f1ba668fa28b2, naming Yrsa Vossen
Body 1000, budget 5.

**What became of what was chosen before:**
- {"verb": "lie", "key": "Sæmund Haelgrund>Uwe Askeland#False=Sæmund Haelgrund=exists:Person=0", "about": ["Sæmund Haelgrund", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.told", "degree": "Success"}]}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "refused", "why": {"outcomes": [{"kind": "survey.refused", "heard": [["Arnlod Olafsson", "survey.refused", true]]}]}}
- {"verb": "utter", "key": "Arnlod Olafsson#('6bec61145533dbe2', '9e408fc3b4d14fcb')=Arnlod Olafsson=news.told=True", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "ran", "why": {"outcomes": [{"kind": "proposition.uttered", "degree": "Failure"}]}}
- {"verb": "tell", "key": "Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=tenure.closed=True", "about": ["Arnlod Olafsson", "Uwe Askeland"], "fate": "waited", "why": {"reason": "not_begun"}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "waited", "why": {"reason": "not_begun"}}

**News since the last stop:** 39 claims: seen ×11, tenure.closed ×7, commitment.ended ×6, pursuit.moved ×2, matter.held ×2, matter.turned ×2, proposition.uttered ×2, date.scheduled ×2, news.told ×1, survey.refused ×1, plot.refused ×1, train.refused ×1
  - Magnus Klapp: pursuit.moved = True (told_by)
  - Magnus Klapp: seen = {'stratum': 'social', 'marks': None, 'who': None, 'why': None} (told_by)
  - Uwe Askeland: matter.held = True (firsthand)
  - a paper: matter.held = True (firsthand)
  - a paper: seen = {'stratum': 'social', 'marks': [], 'who': 'Uwe Askeland', 'why': None} (firsthand)
  - Uwe Askeland: matter.turned = True (firsthand)
  - a paper: matter.turned = True (firsthand)
  - a paper: seen = {'stratum': 'social', 'marks': [], 'who': 'Uwe Askeland', 'why': None} (firsthand)
  - Sæmund Haelgrund: news.told = True (firsthand, by Carin Vedel)
  - the workshop at Grauwald: seen = {'stratum': 'social', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
Calendar: [{"mark": "own", "what": "tell", "subject": "Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=tenure.closed=True", "with": null, "from": null, "until": null, "possible": true}, {"mark": "own", "what": "survey", "subject": "Sæmund Haelgrund", "with": null, "from": null, "until": null, "possible": true}]

**Offered:** 220 rows. By verb: train 54, forge 48, conspire 20, interview 18, argue 16, commit 11, tie 9, move 8, release 4, research 4, tell 4, challenge 3, migrate 3, utter 2, survey 2, conceal 2, forgive 2, petition 2, lie 2, create_record 2, exchange 1, examine 1, surveil 1, oblige 1
- train (54): train [the people of Geirsvik] to=the people of Geirsvik, kind=copying · train [the people of Geirsvik] to=the people of Geirsvik, kind=inquiry · train [the people of Erzbach] to=the people of Erzbach, kind=copying ...
- forge (48): forge [a paper] to=Arnlod Olafsson · forge [a paper] to=Sæmund Haelgrund · forge [a paper] to=Uwe Askeland ...
- conspire (20): conspire [Almud Almqvist] to=Uwe Askeland · conspire [Arnlod Olafsson] to=Uwe Askeland · conspire [Lisbeth Ehrenwall] to=Uwe Askeland ...
- interview (18): interview [Almud Almqvist] to=Almud Almqvist, questioning=press, on=Almud Almqvist · interview [Almud Almqvist] to=Almud Almqvist, questioning=calm, on=Almud Almqvist · interview [Inge Baralta] to=Inge Baralta, questioning=press, on=Inge Baralta ...
- argue (16): argue [Restoration Movement] to=Uwe Askeland · argue [plot:p_npc_087:off_legal_advisor_hm] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland ...
- commit (11): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word ...
- tie (9): tie [the people of Erzbach] to=the people of Erzbach · tie [the people of Gelbgrund] to=the people of Gelbgrund · tie [the people of Geirsvik] to=the people of Geirsvik ...
- move (8): move [Gelbgrund] to=Gelbgrund · move [Geirsvik] to=Geirsvik · move [Saltbrück] to=Saltbrück ...
- release (4): release [plot:p_npc_087:off_legal_advisor_hm] · release [plot:p_npc_087:off_archbishops_rep] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi ...
- research (4): research [a paper] to=a paper · research [a paper] to=a paper · research [a paper] to=a paper ...
- tell (4): tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 · tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 · tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 ...
- challenge (3): challenge [Uwe Askeland] to=Uwe Askeland, stakes=yield · challenge [Uwe Askeland] to=Uwe Askeland, stakes=blood · challenge [Uwe Askeland] to=Uwe Askeland, stakes=death
- migrate (3): migrate [the court at Valorsplatz] to=the court at Valorsplatz · migrate [the hall at Gransol] to=the hall at Gransol · migrate [Auerheim] to=Auerheim
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['6bec61145533dbe2', '9e408fc3b4d14fcb'] · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['dbfa0d575fdc9138', 'c2c7ee9d99cdc9b4']
- survey (2): survey [Sæmund Haelgrund] to=Sæmund Haelgrund · survey [Arnlod Olafsson] to=Arnlod Olafsson
- conceal (2): conceal [Arnlod Olafsson] to=Arnlod Olafsson · conceal [Sæmund Haelgrund] to=Sæmund Haelgrund
- forgive (2): forgive [Sæmund Haelgrund] to=Sæmund Haelgrund · forgive [Arnlod Olafsson] to=Arnlod Olafsson
- petition (2): petition [Magnus Vaynard] to=Björn Holdar, from=the workshop at Grauwald · petition [Almud Almqvist] to=Magnus Vaynard, from=the workshop at Grauwald
- lie (2): lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False · lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False
- create_record (2): create_record [Sæmund Haelgrund] to=Sæmund Haelgrund · create_record [Arnlod Olafsson] to=Arnlod Olafsson
- exchange (1): exchange [Auerheim] from=the workshop at Grauwald, kind=grain, amount=1, to=Auerheim, return_kind=salt, return
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] 
Withheld: [{"verb": "give", "subject": "Arnlod Olafsson", "unmet": "held: held_by"}, {"verb": "give", "subject": "Sæmund Haelgrund", "unmet": "held: held_by"}]

**Picked:**
- row 208: lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False (odds None) — tell or lie about him
- row 80: argue [the OUGHT word 'Sæmund Haelgrund Keep the suppressed Einhir texts copied and passed on True'] to=Uwe Askeland (odds None) — tell or lie about him
- row 44: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 77: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
- row 10: utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['dbfa0d575fdc9138', 'c2c7ee9d99cdc9b4'] (odds 1.0) — make or forge a paper about him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him

*(season 4, day 39: Uwe Askeland comes to the seat: `conspire` Gustav Linder; answered `yes`)*

*(season 4, day 57: Uwe Askeland comes to the seat: `conspire` Gustav Linder; answered `yes`)*

## Stop 10: season 4, stretch 5 of 5 (days 73-90)

Why the game stopped here: something can no longer happen ['survey', 'Arnlod Olafsson', ['Arnlod Olafsson', 'Arnlod Olafsson']]
Question put to the seat: source `need`, about goal_restoration_evade_capture, naming Arnlod Olafsson, Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about 8576ba3d4f2c23a9, naming Sæmund Haelgrund
Question put to the seat: source `claim_landed`, about 236ed0044f6e0a0e, naming Gustav Linder
Body 1000, budget 4.

**What became of what was chosen before:**
- {"verb": "lie", "key": "Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=exists:Person=0", "about": ["Arnlod Olafsson", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "news.told", "degree": "Overwhelming"}]}}
- {"verb": "argue", "key": "prop_npc_088>Uwe Askeland", "about": ["prop_npc_088", "Uwe Askeland"], "fate": "ran", "why": {"outcomes": [{"kind": "argument.lost", "degree": "Failure"}, {"kind": "pursuit.moved", "degree": "Failure"}]}}
- {"verb": "utter", "key": "Sæmund Haelgrund#('dbfa0d575fdc9138', 'c2c7ee9d99cdc9b4')=Sæmund Haelgrund=news.told=True", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "ran", "why": {"outcomes": [{"kind": "proposition.uttered", "degree": "Failure"}]}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "refused", "why": {"outcomes": [{"kind": "survey.refused", "heard": [["Arnlod Olafsson", "survey.refused", true]]}]}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "waited", "why": {"reason": "not_begun"}}

**News since the last stop:** 86 claims: seen ×22, commitment.ended ×9, tenure.closed ×9, tenure.opened ×7, proposition.uttered ×6, pursuit.moved ×5, order.given ×4, date.scheduled ×4, argument.lost ×3, held_by ×3, content:dispensation ×3, plot.refused ×2
  - 435cf09745c0b564: commitment.ended = True (told_by)
  - 435cf09745c0b564: seen = {'stratum': 'binding_decision', 'marks': None, 'who': None, 'why': None} (told_by)
  - the workshop at Grauwald: seen = {'stratum': 'social', 'marks': [], 'who': 'Uwe Askeland', 'why': None} (firsthand)
  - Arnlod Olafsson: news.told = True (firsthand, by Carin Vedel)
  - the workshop at Grauwald: seen = {'stratum': 'social', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
  - Carin Vedel: proposition.uttered = True (firsthand, by Carin Vedel)
  - a sworn word: proposition.uttered = True (firsthand, by Carin Vedel)
  - a sworn word: seen = {'stratum': 'social', 'marks': [], 'who': 'Carin Vedel', 'why': None} (firsthand, by Carin Vedel)
  - Uwe Askeland: proposition.uttered = True (firsthand)
  - a sworn word: proposition.uttered = True (firsthand)
Calendar: [{"mark": "own", "what": "survey", "subject": "Sæmund Haelgrund", "with": null, "from": null, "until": null, "possible": true}]

**Offered:** 159 rows. By verb: forge 48, conspire 20, argue 18, commit 13, train 12, move 5, interview 4, release 4, migrate 4, research 4, tell 4, challenge 3, utter 2, survey 2, conceal 2, forgive 2, tie 2, petition 2, lie 2, create_record 2, exchange 1, examine 1, surveil 1, oblige 1
- forge (48): forge [a paper] to=Arnlod Olafsson · forge [a paper] to=Sæmund Haelgrund · forge [a paper] to=Uwe Askeland ...
- conspire (20): conspire [Almud Almqvist] to=Uwe Askeland · conspire [Arnlod Olafsson] to=Uwe Askeland · conspire [Lisbeth Ehrenwall] to=Uwe Askeland ...
- argue (18): argue [Restoration Movement] to=Uwe Askeland · argue [a sworn word] to=Uwe Askeland · argue [plot:p_npc_087:off_legal_advisor_hm] to=Uwe Askeland ...
- commit (13): commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word · commit [a sworn word] to=a sworn word ...
- train (12): train [the people of Geirsvik] to=the people of Geirsvik, kind=copying · train [the people of Geirsvik] to=the people of Geirsvik, kind=inquiry · train [the people of Geirsvik] to=the people of Geirsvik, kind=argue ...
- move (5): move [Rendstad] to=Rendstad · move [Geirsvik] to=Geirsvik · move [the hall at Gransol] to=the hall at Gransol ...
- interview (4): interview [Almud Almqvist] to=Almud Almqvist, questioning=press, on=Almud Almqvist · interview [Almud Almqvist] to=Almud Almqvist, questioning=calm, on=Almud Almqvist · interview [the people of Geirsvik] to=the people of Geirsvik, questioning=calm, on=the people of Geirsvik ...
- release (4): release [plot:p_npc_087:off_legal_advisor_hm] · release [plot:p_npc_087:off_archbishops_rep] · release [the OUGHT word 'the Cardinal Justice the Restoration Movement evades capture -- the Cardinal of Justi ...
- migrate (4): migrate [the court at Valorsplatz] to=the court at Valorsplatz · migrate [the hall at Gransol] to=the hall at Gransol · migrate [Rendstad] to=Rendstad ...
- research (4): research [a paper] to=a paper · research [a paper] to=a paper · research [a paper] to=a paper ...
- tell (4): tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 · tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=1 · tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 ...
- challenge (3): challenge [Uwe Askeland] to=Uwe Askeland, stakes=yield · challenge [Uwe Askeland] to=Uwe Askeland, stakes=blood · challenge [Uwe Askeland] to=Uwe Askeland, stakes=death
- utter (2): utter [Arnlod Olafsson] to=Arnlod Olafsson, mood=HOLDS, cites=['6bec61145533dbe2', '9e408fc3b4d14fcb', '5d2720 · utter [Sæmund Haelgrund] to=Sæmund Haelgrund, mood=HOLDS, cites=['dbfa0d575fdc9138', 'c2c7ee9d99cdc9b4']
- survey (2): survey [Sæmund Haelgrund] to=Sæmund Haelgrund · survey [Arnlod Olafsson] to=Arnlod Olafsson
- conceal (2): conceal [Arnlod Olafsson] to=Arnlod Olafsson · conceal [Sæmund Haelgrund] to=Sæmund Haelgrund
- forgive (2): forgive [Sæmund Haelgrund] to=Sæmund Haelgrund · forgive [Arnlod Olafsson] to=Arnlod Olafsson
- tie (2): tie [the people of Geirsvik] to=the people of Geirsvik · tie [Almud Almqvist] to=Almud Almqvist
- petition (2): petition [Magnus Vaynard] to=Björn Holdar, from=the workshop at Grauwald · petition [Almud Almqvist] to=Magnus Vaynard, from=the workshop at Grauwald
- lie (2): lie [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False · lie [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False
- create_record (2): create_record [Sæmund Haelgrund] to=Sæmund Haelgrund · create_record [Arnlod Olafsson] to=Arnlod Olafsson
- exchange (1): exchange [Auerheim] from=the workshop at Grauwald, kind=grain, amount=1, to=Auerheim, return_kind=salt, return
- examine (1): examine [the dwelling at the workshop at Grauwald] site=the dwelling at the workshop at Grauwald, to=the dwell
- surveil (1): surveil [the workshop at Grauwald] to=the workshop at Grauwald
- oblige (1): oblige [the Leader] 
Withheld: [{"verb": "give", "subject": "Arnlod Olafsson", "unmet": "held: held_by"}, {"verb": "give", "subject": "Sæmund Haelgrund", "unmet": "held: held_by"}]

**Picked:**
- row 143: tell [Sæmund Haelgrund] to=Uwe Askeland, in_confidence=False, said_rank=0 (odds None) — tell or lie about him
- row 148: tell [Arnlod Olafsson] to=Uwe Askeland, in_confidence=False, said_rank=0 (odds None) — tell or lie about him
- row 34: survey [Sæmund Haelgrund] to=Sæmund Haelgrund (odds None) — look into him
- row 64: survey [Arnlod Olafsson] to=Arnlod Olafsson (odds None) — look into him
Intent lines with nothing on offer: challenge him, accuse or bring a case, petition against him

## End of the run

Stops with a choice: 10. Stretches that ran on without stopping: 10. Approaches made to the seat: 22. Content hash df22f23af80d199be77b49770478c15b.

Last word on the picks:
- {"verb": "tell", "key": "Sæmund Haelgrund>Uwe Askeland#False=Sæmund Haelgrund=survey.failed=True", "about": ["Sæmund Haelgrund", "Uwe Askeland"], "fate": "waited", "why": {"reason": "not_begun"}}
- {"verb": "tell", "key": "Arnlod Olafsson>Uwe Askeland#False=Arnlod Olafsson=news.told=True", "about": ["Arnlod Olafsson", "Uwe Askeland"], "fate": "waited", "why": {"reason": "not_begun"}}
- {"verb": "survey", "key": "Sæmund Haelgrund", "about": ["Sæmund Haelgrund", "Sæmund Haelgrund"], "fate": "waited", "why": {"reason": "not_begun"}}
- {"verb": "survey", "key": "Arnlod Olafsson", "about": ["Arnlod Olafsson", "Arnlod Olafsson"], "fate": "waited", "why": {"reason": "not_begun"}}

News never shown at a stop (5 claims): tenure.closed ×2, commitment.ended ×2, seen ×1

## What the world records the seat did (read from the world after the run; the player is not shown this list)

38 acts. For each: what the log shows came of it.

- tie ×4: tie.refused
- tell ×4: news.untold [Failure]
- survey ×3: survey.failed [Failure]
- utter ×3: proposition.uttered [Failure]
- survey ×3: survey.refused
- interview ×2: interview.refused
- tell ×2: news.told [Success]
- survey ×2: faction.surveyed [Overwhelming]
- forge ×2: scar.taken; record.forged [Overwhelming]
- lie ×2: tell.refused
- argue ×2: argument.lost [Failure]; pursuit.moved [Failure]
- tell ×1: news.told [Partial]
- survey ×1: faction.surveyed [Partial]
- create_record ×1: record.spoiled [Failure]
- survey ×1: faction.surveyed [Success]
- forge ×1: scar.taken; record.forged [Partial]
- create_record ×1: scar.healed; record.created [Overwhelming]
- utter ×1: proposition.uttered [Partial]
- lie ×1: news.told [Success]
- lie ×1: news.told [Overwhelming]

Acts by others that name the seat in their operands: 68: conspire ×28, argue ×23, covenant ×4, forge ×4, tell ×3, lie ×2, interview ×2, give ×1, train ×1
The seated person is alive at the end.
Offices held at the end: the faction_sheet paper (proposition Church Of Solmund, head Arne Himlensendt), the faction_sheet paper (proposition Church Of Solmund, members [Sæmund Haelgrund, Aldric Tormann, Arne Himlensendt, Gustav Linder, Arnlod Olafsson, Mag…), the faction_sheet paper (proposition Church Of Solmund, members [Sæmund Haelgrund, Aldric Tormann, Arne Himlensendt, Gustav Linder, Arnlod Olafsson, Mag…), the faction_sheet paper (proposition Church Of Solmund, members [Sæmund Haelgrund, Aldric Tormann, Arne Himlensendt, Gustav Linder, Arnlod Olafsson, Mag…), the faction_sheet paper (proposition Church Of Solmund, members [Sæmund Haelgrund, Aldric Tormann, Arne Himlensendt, Gustav Linder, Arnlod Olafsson, Mag…), the faction_sheet paper (proposition Church Of Solmund, members [Sæmund Haelgrund, Aldric Tormann, Arne Himlensendt, Gustav Linder, Arnlod Olafsson, Mag…), the account paper (terms Sæmund Haelgrund, to [Sæmund Haelgrund]), the HOLDS word 'Arnlod Olafsson record.spoiled True', the HOLDS word 'Sæmund Haelgrund survey.failed True', the faction_sheet paper (proposition Church Of Solmund, members [Sæmund Haelgrund, Aldric Tormann, Arne Himlensendt, Gustav Linder, Arnlod Olafsson, Mag…), the HOLDS word 'Arnlod Olafsson news.told True', the HOLDS word 'Sæmund Haelgrund news.told True'
Wars in the world: Löwenritter on Valorsmark (live=True); Altonia on Varfell (live=True); Altonia on Guilds (live=True); Hafenmark on Guilds (live=True)

Totals of picks by verb: survey 18, tell 10, tie 4, lie 4, utter 4, forge 3, interview 2, create_record 2, argue 2
Fates reported back: ran 27, refused 11, waited 7
Wall time 1082s.
