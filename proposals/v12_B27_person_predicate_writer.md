# B27.22 — a writer of person-predicate claims through the channels: its design

## Status: PROPOSED (V12 Batch B27-sc-proceedings, item B27.22; A1-87 with H-222; design-first, no code; the build is HELD on this file's merge, ED-1094's default unless held back; reference only, resolves nothing at runtime, CLAUDE.md §0.05)

Read at `0370ba3cc` (B27.01 to B27.13 on the tree; B27.13 falsified and unbuilt). Every key, roster and
symbol this file cites was `git grep`-ed on that tree; the quoted lines are in **§ Citations** at the end,
with their `file:line`. Canadian spelling in prose; identifiers as the code spells them.

**What the item asks** (`workplans/valoria_master_workplan_v12_part31_cont.md` `### B27.22`): one design,
stating with falsifiers (1) the writer's owner and channel (E3 Block 9, copied); (2) for each of the five
`person_predicates`, which Event already carries it and so which channel deposits it; (3) whether the design
lifts H-222's second limit, the told channel's exact-triple guard (`T5`); (4) the build's gate. The item's
own falsifier binds every section: **a design that writes a person-predicate claim with no Event behind it
(AX-7)** fails.

**The problem in one paragraph.** The consumer is built and proven on a hand-built world:
`decision/options.py::standing_of` (the gap between what a person is told about himself and what he holds
of himself, paired by predicate on the `person_predicates` roster), `loop/matter.py::_standing_crossings`
(one `standing.band_crossed` Event when that gap changes band, no changes written) and
`queries/world_q.py::standing_crossed` (a `claim_landed` question to him naming the tellers). In computed
play nothing feeds it: no deposit mints a claim whose predicate is a `person_predicates` member, because
WITNESS deposits the Event's kind as the predicate (`tenure.opened`, `residence.changed`) and the
observation reads in the `requires` vocabulary, and both vocabularies are disjoint from
`{heritage, grade, church_standing, office, residence}` (H-116 measured the disjointness; H-222 measured
`standing_of` at `condition_scale` for 78 of 78 persons). This design names the deposit that closes that,
on the channels that already exist, and nothing else.

---

## (1) The owner and the channel

**Block 9, copied (the item's text):** "A deposit through the existing channels (AX-7,
`01_AXIOMS.md:113-120`: no unmediated world truth), owned by the successor to 19_PLAN step 19 (superseded
by the verb-coverage proposal, ED-IN-0288, per G2). The game (pressure surfaces as a question about the
tellers) is the same whichever channel carries it. `[ASSUMPTION; medium; Jordan to correct]`"; revert:
"pressure is not person-keyed (remove step 23's consumer)".

**Decided.** The writer is a **third deposit in WITNESS's fan loop** (`loop/witness.py::witness`), on the
exact shape of B11.60's ending deposit, which already holds one fact "in the words a requirement reads"
beside the event-kind claim:

- **What triggers it is the gate's receipt, never an event kind or a verb name.** For each `StateChange` of
  the witnessed Event whose subject is a Tenure (`epistemic._tenure_by_id`, the lookup
  `_public_edge_ends` already makes for B27.03's widened ends) that the change OPENED, the Tenure's kind
  and object decide the predicate:
  - a `hold` whose object is an Office (`t.object in w.offices`, the one test `World.seat_holds` owns) →
    `office`, value the seat id;
  - a `reside` → `residence`, value the rung id;
  - the same seat `hold`, where it carries a ladder `post` (`Tenure.post`) → `grade`, value the post
    (§ (2) states this as an assumption).

  And one deposit reads the witness's own `Seen` struct rather than a change: where the struct shows `who`
  and `marks` (only `co_located` supplies `marks`), the member of `marks` that is a `descriptors.HERITAGES`
  member → `(who, heritage, that member)` (§ (2)). Both shapes read only what the witness was already
  handed; neither reads a `Person` field. **The heritage branch's costs, read on the tree:** (1) it is keyed on the `Seen` struct, not on
  the gate's receipt, so it DEPARTS from B11.60's precedent (`loop/witness.py:922-941`: *"keyed on the receipt the gate minted, never
  on an event kind or a verb"*); the precedent covers `office`, `residence` and `grade` only, and the branch is taken because
  `Person.heritage` is never written in play and so no Event's receipt carries it. (2) It DUPLICATES the `seen` claim's own `marks`
  (`epistemic.py:946-951`, `_term_marks` at `:988-1003`: `(actor.heritage,)` is already in the struct) as a second claim in
  `agreement`'s vocabulary, which pairs `person_predicates` only and not `seen`; B11.60's reason (one fact, two vocabularies) is the
  one given, and it is a second copy all the same. (3) It has NO `zero_held`-style dedup: `zero_held` (`witness.py:933-935`) skips an
  ending only where a 0 is already held, and nothing like it guards this deposit, whose claim id is `H(world_seed, tick, pid, ...)` per
  Event. The value cannot change, so a witness who sees one man act N times holds N identical `heritage` claims, each a
  `ledger_cap` slot (`ledger_cap=3200`, `data/fixtures.py:308`) that eviction takes from another claim. `[ASSUMPTION: the branch ships
  without a dedup — basis: the quoted eviction bounds the ledger at the cap, and §4's reading counts the claims deposited; revert:
  skip the deposit where the witness already holds `(who, heritage, member)` firsthand, one conjunct.]`

  The map from edge kind to predicate is **data the loader reads**, a key on the existing
  `rosters.yaml: person_predicates` entry `[ASSUMPTION: the key's name and shape, e.g.
  `edge_kinds: {office: hold, residence: reside}` — basis: CLAUDE.md §0.05 cl. 1, a roster code reads;
  `data/rosters.py` refuses at load a value outside `person_predicates.values` or a key outside
  `tenure_kinds.values`]`. No new roster, no new Claim source, no new Event kind, no new channel.
- **Who receives it:** every person `epistemic.observers_for` admitted to the Event, at the admitting
  channel's source (`CHANNEL_CLAIM_SOURCE`: `co_located` → `firsthand`, `witness_key` →
  `firsthand_via_knot`, `document_key` and `reach` → `told_by`, `post_remit` → `inferred`), the same
  confidence and the same refraction as the event-kind claim — B11.60's words for its own deposit, kept.
  A governor reached by purview (`only`) gets the reads alone, as today.
- **The claim:** `(edge.subject, <predicate>, edge.object)`. Its subject is a PERSON (the holder, the
  resident), so for that person it is a claim ABOUT HIMSELF, and for every other witness a claim about
  somebody, which the told channel can later carry to him.
- **A closing deposits no person-predicate claim.** The event-kind claim (`tenure.closed`) and, for a
  death, B11.60's `exists:` ending stand as they are. `[ASSUMPTION: no closing value — basis: least code;
  a "no longer holds" value would need a value no reader of `_pair` interprets (it compares whole values
  with `==`). Limit, named: a man revoked from his seat keeps the stale `office` claim, as every witness
  does, until a later opening or decay supersedes it.]`
- **No genesis seed.** Seats, residences and heritages that exist at build have no Event (`ROOT` is not an
  act anyone witnessed), so nobody holds them as person-predicate claims until an Event moves them. This
  is the item's falsifier applied, and it keeps H-222's named latent boundary (`landing_floor` at ticks 0
  and 1 would log a crossing for a genesis-planted self-claim) latent.

**The owner (the successor to step 19).** `19_PLAN.md`'s own table gives step 19 the self-claims ("a
person's own firsthand self-claims, which standing already pairs | the marks field is **deleted**; the
vocabulary stays in its roster; step 19 writes it"), and step 19 is STOPPED (`H-218`: "the step's two
load-bearing halves are decided the other way by the later design"), whose subject was the investigation
acts' products, not seats or residences. This design takes the self-claim half only, and its code owner is
**WITNESS** (`loop/witness.py`), whose fan loop is where the event-kind, ending, observation and told
deposits already mint their Claims. CLAUDE.md §0's ladder on the owner: (1) no later ruling names a writer;
(2) not irrelevant, the consumer is built; (3) no design document names the channel (Block 9 says the game
is the same whichever carries it); (4) **precedent: B11.60's ending deposit**, one fact deposited beside
the event-kind claim in a second vocabulary, keyed on the receipt, at the same witness, source, confidence
and refraction — followed; step 4 settles it. A writer anywhere other than WITNESS would be a second
deposit site, the second owner CLAUDE.md §8 forbids.

**Falsifier.** On a hand-built world (the precedent's `probes.tiny_world`), a `confer` of a seat to `p`
witnessed by `q` co-located: after WITNESS, `q` holds `(p, office, seat)` firsthand and `p`, co-located,
holds `(p, office, seat)` firsthand; the same act with the seat replaced by a `hold` over a RUNG deposits
NO `office` claim (the `w.offices` test, `_ch_document_key`'s warning that a `hold` is not only over an
office); and **the falsifier of the item:** a person-predicate claim in any ledger whose
`w.last_emission_of("claim.deposited", c.id)` chains to no witnessed Event fails (AX-7). A `move` (which
re-homes `contain`, not `reside`) deposits no `residence` claim.

**Control.** With the map empty (`edge_kinds: {}`), every ledger and the realm content hash equal the
parent commit's at seeds 0 to 2, two seasons: the new deposit is the only mover.

**Revert (Block 9's).** Pressure is not person-keyed: delete step 23's consumer. Kept as written; this
design does not take it.

---

## (2) Each of the five `person_predicates`: the Event that carries it, and the channel

Read at the design's open by `git grep` on `0370ba3cc` (lines quoted in § Citations). The rule for every row
is (1)'s: the deposit reads what the witnessed Event's own receipt or the witness's own `Seen` struct already
carries; where neither carries the predicate, no claim is minted.

| predicate | the Event that carries it (by symbol) | the channel that deposits it, and the source it lands at | decided |
|---|---|---|---|
| `office` | an Event whose `changes[]` opens a `hold` Tenure over an Office (`t.object in w.offices`, `World.seat_holds`' test): `_eff_confer` (`effects_governance.py:145`, emits `tenure.opened`), `_eff_succeed` (`:209`), the seat disposal of a `determine` (`effects_information.py:1011`, "the seat-`hold` an election or a contested succession opens") | every channel `observers_for` admits him by, at `CHANNEL_CLAIM_SOURCE`: `co_located` → `firsthand`, `witness_key` → `firsthand_via_knot`, `document_key`/`reach` → `told_by`, `post_remit` → `inferred` | **carried**; value the seat id |
| `residence` | `_eff_migrate`, which opens the `reside` edge (`effects_migration.py:294`, emits `residence.changed`) | as `office` | **carried**; value the rung id. ⚠ **Not `contain`**, as the item's example has it: the tree decided `contain` is PRESENCE and `reside` is RESIDENCE (`_eff_migrate`'s docstring, plan position `19c`; `world_q.residence_of` "reads `reside`: WHERE THEY LIVE, which only `migrate` changes"), so a `move` deposits no `residence` claim |
| `heritage` | **every act the person performs**, through the `seen` deposit's `marks` term: `epistemic._term_marks` returns `(actor.heritage,)` plus his shown posts, "public at co-location … deposited TRUE and verbatim"; `rosters.yaml: observation_terms.supplied_by` gives `marks` to `co_located` alone | `co_located` → `firsthand`, only. The deposit reads the witness's own `Seen` struct (`who` and the member of `marks` that is a `descriptors.HERITAGES` member), never `Person.heritage` a second time | **carried**, by the existing `seen` carrier; value the heritage. `Person.heritage` itself is "set here and NEVER written in play" (`boot/realm.py:1787`), so no Event changes it: this predicate can only be AGREED or told falsely (a `lie`), never moved by the world |
| `grade` | the `post` a seat `hold` carries (`Tenure.post`, stamped by `World._grant_remit` from `offices.yaml: ladders`, whose comment says the post makes "the holder's own standing … readable person-side"), opened by the same Events as `office` and shown in `marks` where the ladder's `livery` is true (`rosters.shown_post`) | as `office` at the opening; `co_located` → `firsthand` through `marks` thereafter | **carried, as an `[ASSUMPTION; medium; Jordan to correct]`** that `grade` is a ladder post — basis: `#353 §14`'s `marks[]` list (the roster's `source:`) names grade beside office, and the ladder post is the one rank-in-a-body the tree stamps on a person's edge; revert: `grade` carried by nothing, as `church_standing`. A `hold` with no `post` deposits no `grade` |
| `church_standing` | **none.** `grep -rn church_standing engine/season` (GV-G12's command, B27.27's reading) returns the roster (`rosters.yaml:803`), a planted claim in `tests/test_sc02_22b_standing_crossing.py:52`, `:59`, and two `hole_register.yaml` texts (`:2096`, `:4787`): no producer, and no Event's receipt names a person's standing in a church | — | **no Event carries it; named as such.** No claim is minted. The roster stays `open: true`; giving it a carrier is content (which act or seat confers a church standing) and is not this design's |

**Two consequences the table makes, stated so the build reads them rather than discovers them.**

- **Which side of the gap a deposit lands on is the channel's, not this design's.** `standing_of` puts a
  claim on the OWN side only at `source == "firsthand"` and on the TOLD side at `source == "told_by"`; a
  `firsthand_via_knot` or `inferred` self-claim is on neither. So the seat holder learns of his own seat on
  the own side only where he stands at the Event's place, and an absent conferee holding the changed thing
  receives a `told_by` self-claim with an EMPTY chain (`document_key`/`reach`): it counts on the told side,
  and `standing_crossed` raises no question from it (its referents are chain members; "`None` when there is
  no crossing or no teller"). This is the existing channel map, kept.
- **The told channel carries one claim per telling, and at the shipped `said_slant: newest` the
  person-predicate claim is not first.** `person_q.said_of` picks by `LedgerReader`'s comparator, "most
  recent, then most confident", "a tie goes to the first listed" (`_pair`'s docstring on `_best`). The new
  deposit is minted after the event-kind claim of the same Event (B11.60's position), at the same tick and
  confidence, so a teller who saw a conferral passes on `tenure.opened`, not `office`, unless a later claim
  intervenes. The design does NOT reorder the deposits: reordering changes what every telling about a seat
  holder carries, which moves deed-judged regard (`deeds_judged` reads the event-kind claim) far outside this
  item. The build reads the count of told person-predicate claims (§ (4)), and a zero there is reported, not
  repaired by reordering.

**Falsifier.** (a) A computed-play ledger holding a `church_standing` claim, or a `heritage` claim whose
deposit is not a co-located witnessing of an act by its subject: a writer this table does not name exists;
fail. (b) A `move` that deposits a `residence` claim, or a `hold` over a rung that deposits an `office`
claim: the deposit keys on the wrong edge; fail. (c) A `heritage` value in any claim that differs from the
`marks` term the same witness was shown in the same barrier, other than through `_refract` or a `lie`: the
deposit read `Person.heritage`, an unmediated world truth; fail (AX-7).

**Control.** B27.27's reading of `grep -rn church_standing engine/season`, taken again at the build's
commit: no hit in non-test code under `engine/season/loop/` or `engine/season/queries/`.

---

## (3) H-222's second limit, the told channel's exact-triple guard (`T5`): lifted, narrowly, and only if the gate needs it

**The limit, copied from H-222:** "a second limit that a writer alone would not lift: `loop/witness.py`'s
exact-triple guard (`T5`) deposits no told claim the hearer already holds firsthand, so a telling that
AGREES with what he already holds never lands -- the told side of the gap agrees only with a firsthand
belief formed AFTER the telling, and a man told only what he denies, or only what he already holds, stays
at `condition_scale`."

**Why it bites this design, by `standing_of`'s own arithmetic.** The gap is `dis * scale // paired`, and
`condition_scale` when nothing pairs. Under the guard (`witness.py`: a held copy "with an EMPTY chain
(firsthand, seen, inferred -- anything not told) always skips"), a telling to `p` of `(p, office, s)` that
`p` holds firsthand never lands; the told self-claims that do land on a predicate he holds firsthand are
the ones that DISAGREE (a `Partial` drift through `_told_value`, a stale seat, a `lie`). Every landed pair
is then a disagreement, `dis == paired`, and the gap reads `scale` exactly as it did with nothing paired:
**a writer alone moves no gap and crosses no band**, except where the telling happens to precede his own
firsthand claim. The limit is real, not cosmetic.

**A hash mover this section did not state: REFRACTION.** `person_q.dissents` (`queries/person_q.py:3057`) reads, as its first prior, a
claim ABOUT `p` on a `person_predicates` member against `p`'s FIRSTHAND self-claims (`agreement`, `:3087-3089`), and `_refract`
(`loop/witness.py:292`, calling `refracted_confidence`, `person_q.py:3207`) cuts a deposit's confidence by `1 − gain · dissents(...)`.
Today no firsthand self-claim on a person predicate is ever held (§ (1)'s writer is the first), so the term reads False for every told
self-claim. Once the writer deposits them, EVERY told self-claim that disagrees with a held firsthand one lands with its confidence cut
(factor `1 − gain` on that term, `refraction_gain=0.5` shipped, `data/fixtures.py:1253`), and the told deposit sites refract
(`witness.py:1248`, `:1270`, `:1289`). Those are exactly the disagreeing tellings this section says are the ones that land, so the cut
reaches every one. The design's position: **accept the discount as the intended effect** `[ASSUMPTION: no exemption for told self-claims —
basis: it is `AX-7`'s *"(2) IS REVISABLE BY (3)"* seen from the receiving end, `dissents`' own docstring, so a man's firsthand word about
himself resisting a contradicting telling is the designed reading, and an exemption would be a special case in `dissents` for one shape;
the narrower of the two is to leave `dissents` and `_refract` as they are; revert: exempt a claim whose subject is the holder, one
conjunct in `dissents`]`. It moves hashes wherever a witnessed act carries a predicate AND a disagreeing telling lands, and it is
declared at the build with the writer's own move (§ (4), Control).

**Decided: the guard is lifted for one shape, as the build's SECOND step, taken only if its gate (§ (4))
reads red with the writer alone.** The shape is read off the claim, never a verb: the told claim's
subject is the hearer himself (`_held.subject == pid`) AND its predicate is a `person_predicates` member
(`data/rosters.py::PERSON_PREDICATES`, the one roster `agreement` already admits by). For that shape a held FIRSTHAND copy no longer skips
the deposit; a held TOLD copy of the same origin still does (`T5`'s same-origin rule, `ED-IN-0282`, kept
whole). Every other claim the told channel carries is guarded exactly as today.

The reason is the guard's own: it exists because a told copy of what the hearer saw is "one belief stored
twice". For a claim ABOUT THE HEARER on a person predicate that premise is false: `standing_of` keeps the
two apart by source by design (*"the gap between what everyone reads off you and what you hold"*), so the
told copy is a different fact — that somebody else reads it off him — and the guard, applied to it, deletes
the very input the built consumer reads. CLAUDE.md §0's ladder: (1)–(3) silent (H-222 names the limit and
rules nothing; no design document decides it); (4) precedent: `T5` itself already narrowed the guard once
for the same reason (a told copy from a different origin "does not skip: the second claim is how two
independent tellers come to outweigh one"); **step 5, the architecture, settles the conditional order**:
the least code that turns the gate green is taken (CLAUDE.md §0, "refine before you build"), so the lift
is not built if the writer alone crosses a band.

**Its cost, named.** Each agreeing telling about the hearer costs one `ledger_cap` slot the eviction then
takes from another claim; the lift is scoped to self-claims on five predicates, so the cost is bounded by
how often a person is told about himself (H-222 measured 2 persons of 71 holding any told self-claim after
two seasons at seed 0).

**Falsifier.** On the precedent's hand-built world: `p` holds `(p, office, s)` firsthand; `q` tells `p`
`(p, office, s)` through the real told channel. With the lift, `p` holds a `told_by` copy with
`chain == (q,)` and `standing_of(p)` reads 0, crossing 500 (`standing_band_floors`, shipped `(500,)`);
without it, `p` holds no told copy and `standing_of(p)` reads `condition_scale`. And: `q` tells `p` a
claim about `r` that `p` holds firsthand → nothing lands, with or without the lift (the guard unchanged off
the shape). A lift that lands the second telling fails.

**Control.** The writer alone (lift off) read through the same gate at the same seeds, quoted beside the
lift-on reading in the build's commit body; at the lift-off arm every told deposit equals the parent
commit's.

---

## (4) The build's gate

**Copied from E3 (the item's text):** "`standing_of` non-constant in a seeded realm and a standing-band
crossing occurs", at two seasons, seeds 0 to 2, with `assert checked >= 1`.

**Stated as the build will run it.** Over `build_realm(s)`, s = 0, 1, 2, two seasons, `PYTHONHASHSEED=0`,
at the shipped `standing_band_floors` `(500,)`: (a) at some seed, after some season, `standing_of(p)`
reads a value other than `condition_scale` for at least one living person (`checked` counts the persons
read; `assert checked >= 1` on the persons off `condition_scale`); (b) at some seed, MATTER logs at least
one `standing.band_crossed` Event (`STANDING_CROSSED`, minted by `_standing_crossings` under
`world_q.standing_crossing_id`). Beside them, printed and quoted in the commit body: per seed, the count of
person-predicate claims deposited by predicate and source, and the count of told ones that landed through
the told channel (§ (2)'s second consequence), and the number of `standing_crossed` questions raised.

**The trigger, read before the build (B27.18 step 0's shape, and H-222's own precedent: "a consequence
with no input to gate is not built", `H-219`).** The aperture on this tree, read at the design's open:
`PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2` (`reading @0370ba3cc`), the
per-verb pooled block (attempted / executed): `confer` 0 / 0, `succeed` 0 / 0, `determine` 8 / 0 (8
refused), `migrate` 1 / 0 (1 refused), `tell` 42 / 5, `lie` 33 / 16; 1859 acts executed in all. So at this
tree **the Events that carry `office`, `grade` and `residence` execute zero times** in the gate's window,
and the realm half of the gate can be fed only by `heritage`, through the `seen` deposit of every act at
co-location, and only on the told side by the 21 executed tellings, of which an unknown number name the
hearer himself. The build therefore opens by re-reading this line on its own base. **STOPS IF** `confer`,
`succeed`, `migrate` and a seat-disposing `determine` all execute 0 times at all three seeds AND the
writer, built on a scratch tree, deposits no told person-predicate self-claim at any seed: nothing is
committed, the reading goes to the batch close, and the item returns to the held list with its trigger
(the first seat or residence Event executing in the realm). Otherwise the build lands, proven on the
hand-built world (the falsifiers of § (1) and § (3)) as H-222's own row was under v9 §0.5's 2026-10-13
ruling (*"a position is built when wired and proven on a hand-built world; its realm count is not
required"*), and the realm half is read and quoted whatever it shows.

**Falsifier.** (a) and (b) both red at every seed with the writer and the lift in: the consumer stays
unreached, and the design's claim that a writer through the channels feeds it is false on this realm.
(c) A crossing whose causes include a person-predicate deposit chaining to no witnessed Event (AX-7). (d)
`checked == 0`: the gate observed nobody, and its green is absent, not passed (CLAUDE.md §0.1 pt 2).

**Control.** The same run with the edge-kind map empty and the lift off: every realm content hash at seeds
0 to 2, one and two seasons, equals the parent commit's reading (`reading @<parent sha>`), and `standing_of`
reads `condition_scale` for every person, as H-222 measured. The build "moves hashes: yes" (E3) wherever a
witnessed act carries a predicate; that move is declared at the build, not here.

---

## What survives the ladder

Every decision above is settled by CLAUDE.md §0's ladder at a named step: the owner by step 4 (B11.60's
deposit, § (1)); the per-predicate carriers by reading the tree (§ (2)), with `grade` taken at step 5 as an
`[ASSUMPTION; medium; Jordan to correct]` (a ladder post) and `church_standing` named as carried by nothing;
the `T5` lift by step 4 (`T5`'s own narrowing) for its shape and step 5 for its conditional order (§ (3));
the gate by copy, with B27.18's and H-219's trigger-stop precedent (§ (4)). **No `needs_jordan` decision
survives.** What is content, not a ruling request, and is listed for Jordan to correct as D-19 has it:
`grade` read as a ladder post; and which act or seat gives a person a church standing, which this design
does not author.

---

## Citations (each `git grep`-ed at `0370ba3cc`)

- `engine/season/rosters.yaml:803` — `values: [heritage, grade, church_standing, office, residence]`
- `engine/season/data/rosters.py:1666` — `PERSON_PREDICATES = roster("person_predicates")`
- `engine/season/decision/options.py:1851` — `def standing_of(p: Person, fx: "Fixtures", tick: int = 0) -> int:`
- `engine/season/decision/options.py:1868` — `told = [c for c in p.ledger if c.subject == p.id and c.source == "told_by"]`
- `engine/season/decision/options.py:1869` — `own = [c for c in p.ledger if c.subject == p.id and c.source == "firsthand"]`
- `engine/season/decision/options.py:1871` — `return scale if paired == 0 else (dis * scale) // paired`
- `engine/season/queries/person_q.py:2915` — `agree, dis = _pair(told, own, lambda c: c.predicate, PERSON_PREDICATES, tick, decay)`
- `engine/season/queries/person_q.py:2932` — `truthful told claim against a belief the person no longer holds. A tie goes to the first`
- `engine/season/queries/person_q.py:2191` — `def said_of(claims, subject, fx, teller: "Person | None" = None, *, tick: int = 0, weigh=None) -> "Said | None":`
- `engine/season/queries/person_q.py:115` — `def deeds_judged(p: Person, referent: str, …`
- `engine/season/data/fixtures.py:1218` — `said_slant="newest",               # \`H-196\`, swept newest (control, SHIPPED) / valence / unshared / unshared_first`
- `engine/season/data/fixtures.py:531` — `standing_band_floors=(500,),       # \`H-223\`, swept () (control) / (500,) (SHIPPED) / (250, 500, 750)`
- `engine/season/loop/matter.py:351` — `def _standing_crossings(w: "World") -> list:`; `:591` — `_standing_crossings(w)`
- `engine/season/data/rosters.py:1002` — `STANDING_CROSSED = LOGGED_KINDS["standing_crossed"]`
- `engine/season/queries/world_q.py:6267` — `def landing_floor(w: World, since: Optional[tuple] = None) -> tuple:`
- `engine/season/queries/world_q.py:6275` — `def standing_crossing_id(w: World, pid: str) -> str:`
- `engine/season/queries/world_q.py:6281` — `def standing_crossed(w: World, p: Person, since: Optional[tuple] = None) -> Optional[Question]:`
- `engine/season/queries/world_q.py:2481` — `def residence_of(w: World) -> dict:`; `:2486` — ``where they are"*), which `move` re-homes. This reads `reside`: WHERE THEY LIVE, which only``
- `engine/season/epistemic.py:81` — `def _tenure_by_id(w: "World", tid: str):`
- `engine/season/epistemic.py:93` — `def _public_edge_ends(w: "World", subject: str) -> tuple:` (B27.03's widening of a restraint and an imposed edge to their two ends)
- `engine/season/epistemic.py:434` — `def _ch_document_key(w: "World", e, pid) -> bool:`
- `engine/season/epistemic.py:797` — `def observers_for(w: "World", e: "Event", mode: str, everyone: list) -> list:`
- `engine/season/epistemic.py:988` — `def _term_marks(w: "World", e: "Event", act, pid: str) -> Optional[tuple]:`; `:1003` — `return ((actor.heritage,) if actor.heritage is not None else ()) + tuple(posts)`
- `engine/season/rosters.yaml:1426` — `values: [stratum, marks, who, why]`; `:1430` — `co_located:   [stratum, marks, who, why]`
- `engine/season/rosters.yaml:400`–`:405` — `claim_source:` / `co_located:   firsthand` / `witness_key:  firsthand_via_knot` / `document_key: told_by` / `reach:        told_by` / `post_remit:   inferred`
- `engine/season/data/rosters.py:1482` — `CHANNEL_CLAIM_SOURCE = roster_map("witness_channels", "claim_source")`
- `engine/season/rosters.yaml:113` — `values: [hold, contain, commit, oblige, succeed, tie, knot, reside, detain, ban]`
- `engine/season/loop/witness.py:548` — `def witness(self, token: Token, events: list[Event]) -> int:`
- `engine/season/loop/witness.py:922` — `# B11.60 (\`16_PESSIMIST_FI_C\` edit 3, R-02): A WITNESS OF AN ENDING HOLDS IT IN THE WORDS A REQUIREMENT READS. For each entity`
- `engine/season/loop/witness.py:329` — `def _ended_entities(w, e: Event) -> list:`
- `engine/season/loop/witness.py:193` — `def _told_value(w, pid: str, e: Event, held, told_hash: str = None, stem: str = None) -> object:`
- `engine/season/loop/witness.py:1211` — `# ⚠⚠ \`T5\` (\`ED-IN-0282\`): THE GUARD SKIPS ONLY A CLAIM THE HEARER HOLDS ON THE SAME`; `:1213` — `# told) always skips. A held`; `:1224` — `_origin = _held.chain[0] if _held.chain else _act.actor`
- `engine/season/state/world.py:1274` — `def seat_holds(self, who: str) -> list:`; `:1283` — `if t.kind == "hold" and t.subject == who and t.live and t.object in self.offices]`
- `engine/season/state/world.py:1151` — `def _grant_remit(self, t: Tenure, force: bool = False, acts: Optional[tuple] = None) -> bool:`
- `engine/season/state/carriers.py:409` — `def firsthand(self) -> bool:`
- `engine/season/loop/effects_governance.py:87` — `@effect_for("confer")`; `:145` — `nt = Tenure(H(w.world_seed, w.tick, to, f"hold:{obj}"), to, obj, "hold", w.tick, term=term)`
- `engine/season/loop/effects_governance.py:172` — `@effect_for("succeed")`; `:209` — `opened = [Tenure(H(w.world_seed, w.tick, a.actor, f"hold:{s}"), a.actor, s, "hold", w.tick, term=term)`
- `engine/season/loop/effects_information.py:1011` — `return Tenure(tid, party, seat, "hold", since=w.tick, degree=degree)`
- `engine/season/loop/effects_migration.py:191` — `@effect_for("migrate")`; `:198` — `⚠⚠ THE PRESENCE/RESIDENCE SPLIT, DECIDED HERE (plan position \`19c\`; …`; `:294` — `a.actor, dest, "reside", since=w.tick))`
- `engine/season/verb_table.yaml:1472` — `emits:       ["residence.changed"]`
- `engine/season/boot/realm.py:1787` — `# v10 CR-30: DESCENT, from the same row's \`heritage:\`, set here and NEVER written in play. No fallback and`
- `engine/season/data/rosters.py:3076` — `def shown_post(post) -> bool:`
- `engine/season/offices.yaml:169` — ``# readable person-side (`Tenure.post`); `epistemic._term_marks` shows it to a witness where `livery` is true; …``
- `engine/substrate/descriptors.py:228` — `HERITAGES = tuple(_DATA['heritage_roster']['names'])`
- `engine/season/hole_register.yaml:4777` — `- id:        H-222` (its `hole:`, `owner:` and `cite:` quoted in the head and § (3)); `:4725` — `- id:        H-218`
- `proposals/2026-09-05-proceedings-subsystem/19_PLAN.md:763` — `| **identity-embedded memory** | … step 19 writes it; …`
- `architecture/meta/01_AXIOMS.md` — AX-2 / AX-7 (`:113-120` per Block 9, opened: `:113` — *"`AX-2` AND `AX-7` ARE ADJACENT AND DO OPPOSITE WORK"*; `:118` — *"`AX-7` covers the world PUSHING truth into them"*)
- `grep -rn church_standing engine/season` at `0370ba3cc` — `rosters.yaml:803`, `tests/test_sc02_22b_standing_crossing.py:52`, `:59`, `hole_register.yaml:2096`, `:4787`

