# Information, papers and bonds: 23 verbs

## Status: PROPOSED. Input to the next plan; nothing here is built.

"Change N" means `02_changes.md`. Paths are under `engine/season/`. The layout is that of `05_court_custody_seats.md`. "Trial" means a patched copy
replaying three saved seasons, made earlier in this work and not repeated.

## The chains, and where each breaks

| chain | first broken link | mended by |
|---|---|---|
| find out → conclude → say → accuse | the conclusion is never on the question considered; then the speaker never says whom they concluded did it | change 16 (order 4); `utter` |
| ask → answer | no reason to answer | changes 1, 11 |
| lie → caught → less believed | someone who already knew better notices nothing | `lie` |
| write → hand on → read → take, burn | an account never leaves its writer; a warrant heard of prompts no seizure | `create_record`; changes 7, 16 |
| offer → accept → bond → breach | acceptance counted without knowledge | change 6 |
| plot: invite → join → act | the first person who agrees is not joined | `conspire` |
| wrong → forgive | nothing marks amends | `forgive` |

**One fault runs through all four speaking and writing verbs: what a person picks to say.** Of 547 statements and accounts in play, 169 said only that
something exists (or does not), 231 that something failed or was refused, and 147 anything else. It has one owner and is fixed there, under `utter`.

## Finding out

#### examine
- **For:** looking closely at a place to learn its state and what was done there.
- **Today:** works. A half-good look at a building in condition 900 can report more than 1,000, the most possible.
- **Own work:** `queries/person_q.py::lossy_copy` keeps a condition within `Fixtures`' condition scale. S. The same rule serves tellers and liars.
- **Wrong if:** any of 100 half-good looks reports above the scale.

#### research
- **For:** reading a paper for what it says and whether it is genuine.
- **Today:** works.
- **Own work:** none.
- **Wrong if:** a good forgery is caught as often as a poor one.

#### surveil
- **For:** watching a place for a season.
- **Today:** a watcher rolls twice, once for the watch and again to notice, with the second made *harder* because they were not merely
  standing there. A deliberate watch sees less than an idle bystander.
- **Own work:** in `epistemic.py::notice`, the watch adds no difficulty. S. If it still sees too little, let the watch's own result stand as the noticing.
- **Wrong if:** the best watch sees fewer of 100 thefts than a bystander.

#### reconstruct
- **For:** putting together what one knows and concluding who did it. The conclusion may be wrong.
- **Today:** never tried. Of 97 people able to conclude, none had it on the question they were considering. By hand, with nothing to go on, it reports a
  conclusion anyway.
- **Own work:** a producer for its prompt, from the existing reader `queries/person_q.py::conclusion_cites`. M. The `lead` row lists it too, but that prompt is for
  deeds whose doer is *unknown*, so it can never pay; remove it there. S. Plus changes 4 and 16.
- **Wrong if:** still no conclusion in three worlds over two seasons.

#### interview
- **For:** questioning someone face to face, for the truth, a lie or silence.
- **Today:** 169 of 237 tries refused because the person was elsewhere. 18 successes brought no answer.
- **Own work:** remove `interview.disclosed` from `rosters.yaml: told_on_kinds`, so the person asked learns the topic, not the asker's own claim as news. S.
  Plus changes 1 and 11.
- **Evidence:** in the trial, ranking the question first and giving a reason to answer got both people asked at seed 0 to reply; ranking alone got
  none. At seed 1 the two chose something else.
- **Wrong if:** people asked answer no more often than people not asked.

#### survey
- **For:** as built, drawing up a sheet of a faction's strength. The word suggests looking over land.
- **Today:** naming a place gives its holder's faction, not the place. Liking draws people to it.
- **Own work:** none now, beyond changes 4 and 10. A sheet for a place is worth building only with a reader for it (`transfer`,
  `requisition`); that is not designed.
- **Wrong if:** people still survey mainly whom they like.

## Saying

#### utter
- **For:** saying something openly to a room, as fact or as what ought to be.
- **Today:** 53 of 146 said only that something exists, 72 that something failed. A stated conclusion never names the person. "It ought to be
  eight" is heard as "it is eight".
- **Own work:** M. (a) `queries/person_q.py::said_of` drops things that are never news, from a short list beside `said_slants` in `rosters.yaml`:
  existence, one's own failures, refusals, "a conclusion was reached". Drop them after the subject's deeds are added, or they return. (b) A conclusion that
  names a person comes first. (c) `loop/witness.py::_told_items` passes a wish on as a wish. The recorded setting for what is chosen first
  (H-1462) is not touched.
- **Evidence:** two settings already in the code were tried and changed little.
- **Wrong if:** after `reconstruct` and then `utter`, nobody in the room holds the name.

#### tell
- **For:** passing on what one knows or believes to someone present.
- **Today:** works. 15 of 21 clean successes told the listener nothing new. Its row says it rolls on copying, a scribe's skill, while the roll read `argue`.
- **Own work:** M. `said_of` as above. In `opening_set`, prefer a claim the teller does not believe the listener already witnessed; that belief may be
  wrong. Correct whichever of the row and the roll is wrong. Telling stays a single exchange (A-122) and is heard by presence (ED-IN-0282). Plus change 11.
- **Honesty:** Attunement is meant to help a listener judge the truth (ED-IN-0327), but its mechanism is not ruled and is not designed here.
- **Wrong if:** tellings that add nothing stay the majority.

#### lie
- **For:** telling someone something false, at the risk of being caught.
- **Today:** 45 of 48 lies denied that someone or something exists. A liar is caught only if the listener sees the truth *later*.
- **Own work:** (a) `queries/person_q.py::lie_said_of` leaves out existence. (b) `queries/world_q.py::contradicted_tellers` also checks what was told against
  what the listener had already seen. S each, landed with (c), since in the trial (a) alone left no lies. (c) A lie about **who did it**: a conclusion already
  carries a person's name, so a false one can name another. M. A call taken (`00_head.md`), built only after courts rule in play; no new kind of
  claim is needed.
- **Not checked:** whether a false conclusion passes through telling unchanged.
- **Wrong if:** someone who saw the truth hears a lie about it and thinks nothing of the liar.

## Papers

#### create_record
- **For:** writing something down so it lasts and others can read it.
- **Today:** 61 of 214 accounts record only that something exists. No account is ever handed on. Each also reports an army roll taken up.
- **Own work:** an account names the person it concerns, by an **optional** key on `rosters.yaml: record_kinds` (a required key would make old saves unreadable), and
  the existing delivery prompt then leads to `give`. M. What is written follows `said_of`. Plus change 5.
- **Wrong if:** no account is ever given to anyone.

#### forge
- **For:** making a false copy so a reader believes the wrong thing.
- **Today:** works. Everyone in the room sees it, which is right for someone careless. A brilliant forgery is no better than a good one.
- **Own work:** one value in `rosters.yaml: forge_quality`, so the best result is harder to detect. S; `rosters.yaml` is not a fixture, so old saves load.
- **Wrong if:** `research` exposes both equally often.

#### conceal
- **For:** hiding one's part in something, by taking a false identity.
- **Today:** offered on every person and place, and the act ignores whom it was aimed at.
- **Own work:** offer it only to someone who holds a hidden deed of their own, or is in a live plot (`queries/person_q.py::attributed_deeds`), as a need
  declared on the row; record it as about the actor. M. Plus change 10.
- **Wrong if:** someone with nothing to hide takes a cover.

#### destroy_record
- **For:** burning a paper that would harm its holder.
- **Today:** works; rare because damning papers seldom reach the people they damn.
- **Own work:** none; `create_record`'s delivery feeds it.
- **Wrong if:** still never done once accounts are delivered.

#### seize
- **For:** taking a paper by authority, against the holder's will.
- **Today:** an officer who has heard of a warrant for a paper may take it but is not prompted. An unlawful try reads "resisted". The person robbed may not
  know.
- **Own work:** none. Changes 2, 4 and 7, then change 16 (order 7). Whether a ruler may take *land* in peace is unruled and not raised here (H-295).
- **Wrong if:** a try with no warrant reports resistance.

## Bonds

#### commit
- **For:** binding oneself to a cause, an offer or a faction.
- **Today:** 45 of 50 tries were for a faction that had not admitted the person. That refusal is right.
- **Own work:** a second commitment to the same thing is refused in `loop/effects_information.py::_eff_commit`. S. Change 12 would stop the
  refused tries, and is held.
- **Wrong if:** a second commitment to the same thing succeeds.

#### covenant
- **For:** offering another person terms that, once accepted, bind both.
- **Today:** acceptance can be counted before the other person has heard the offer. The maker is not bound by their own offer.
- **Own work:** `loop/effects_information.py::_eff_covenant` opens the maker's own commitment in the same write, as a plot already does. S. Plus changes 6 and 17.
- **Peace** may go by letter or by envoy (ED-FA-0058). The envoy carries the paper and hands it over with `give`, as built: it costs the journey, they can
  argue the case, and they can be captured. The letter costs the risk of interception. Both may arrive in the season.
- **Wrong if:** a covenant is in force and one party holds no claim of it.

#### oblige
- **For:** as built, swearing oneself to the service of a seat. The plain word means binding someone else.
- **Today:** 132 of 165 tries are lost on the dice, and an empty seat accepts service.
- **Own work:** ask in `loop/predicates.py::_req_oblige` that the seat is held. S. Change the word on screen to "pledge"; **do not rename it in
  code** (`01_architecture.md` §5 and §6).
- **Wrong if:** an empty seat accepts a pledge.

#### retain
- **For:** taking someone into the service of one's seat, with their consent.
- **Today:** never chosen. The person may be elsewhere, is sworn in anyway and is not told.
- **Own work:** refuse a second oath to the same seat. S. Plus change 6, then change 16 (order 5), for a held seat with nobody sworn to it.
- **Wrong if:** someone sworn in holds no claim of it.

#### conspire
- **For:** drawing someone into a secret plan against a seat-holder.
- **Today:** the first person who agrees is not joined. 219 of 268 tries refused; the person invited need not be present.
- **Own work:** `loop/effects_information.py::_eff_conspire` opens both commitments in the first write. M. Plus change 6. Bystanders may overhear; private
  whispers are ruled out (ED-IN-0282). A plot ends by `succeed` or `revoke` on the seat, as ruled.
- **Evidence:** in a one-season trial the gate admitted this, and the first person joined at once.
- **Wrong if:** a plot is laid with one member.

#### forgive
- **For:** letting go of a wrong.
- **Today:** three tries, none succeeded. A grudge kept as a feeling, not a remembered deed, makes no difference. With nothing to forgive, it rolls
  and "fails".
- **Own work:** the difficulty also reads `queries/person_q.py::held_against` (`seam/wrappers/sigma.py::_grievance_of`). S. Plus change 4. An occasion when amends are made
  is wanted, but which acts count as amends has not been designed.
- **Wrong if:** a large grudge is dropped as easily as a small one.

## Threadwork (held by your word; described only)

#### tie
- **Today:** makes a one-sided bond that raises trust in the other's word. 64 of 85 tries were refused, mostly for an absent partner; change 1 helps
  without touching this verb. **Own work:** none while held.

#### knot
- **Today:** has a reader and no effect, so it is never offered; made by hand, it raises an error. **Own work:** none while held.

#### thread_read
- **Today:** switched off. By hand it finds what `examine` would and says nothing about bonds. **Own work:** none while held.

## Not verified

- The trials cover only what is marked as evidence above. Everything else is read from the code.
- The figures for `forge`, `survey` and `surveil` come from PR #770 and were not recounted.
