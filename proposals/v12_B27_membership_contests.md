# Membership contests: admission, expulsion, precedence (v12 B27.20, CR-66)

## Status: PROPOSED (design-first; the build is HELD on this file's merge, ED-1094's default unless held back; resolves nothing at runtime, CLAUDE.md §0.05; not canon)

**Item:** `workplans/valoria_master_workplan_v12_part31_cont.md` `### B27.20`. **Carry (copied there):** "the `tribunal` row
*binds the order* (`disposes: ban`) and a guild, an order or a council admits and excludes, yet no matter family holds it. Today
admission is a self-sworn `oblige` (255 acts at seed 0). Design what contests a membership: the party (the applicant or the
member), the disposal (`ban` for exclusion; admission is a `confer` or an `oblige` accepted), the bench, and what is witnessed."
**Read at:** `0370ba3cc` (B27.01 to B27.12 landed; B27.13 falsified, unbuilt). Every symbol below was opened or `git grep`-ed
at that commit; its line is quoted with the citation. Cites H-90 and closes nothing until its build.

## What this file decides (one line each)

| # | decision | how it was settled |
|---|---|---|
| 0 | **Membership is a live `commit` to a faction Proposition, not an `oblige`.** The carry's premise ("admission is a self-sworn `oblige`") reads a service oath as membership; the tree separates the two. | ladder step 1, superseded by B21.63 |
| 1 | **The party:** for admission, the joiner an admission names (exists); for expulsion, a person `members` lists, docketed as a matter like any other party. | step 4, precedent |
| 2a | **Admission's disposal is B21.63's answered `commit`, unchanged:** neither `confer` (fills a seat) nor `oblige` (swears service). No bench, no draw, no docket; nothing is built for it. | steps 1 and 4 |
| 2b | **Expulsion's disposal is the `ban` a docketed row already opens; what is built is the one thing it lacks: a live `ban` opened under a docketed row through a seat that may admit into the faction reads the man out of the faction.** His `commit` stays his own; `pardon` restores him. | step 5, architecture |
| 3 | **The bench is `may_determine`, unchanged.** No membership-specific bench test. | step 4 |
| 4 | **What is witnessed: the channels that exist, unchanged.** The expulsion is a restraint, so B27.03 already names the member; the admission is the uttered admission Proposition. The key B27.16 deleted (`engine/season/arrangements.yaml:64`; H-281 is its hole row) is not restored with a reader here. | step 4 |
| 5 | **Precedence among members is not built:** no reader of rank among members exists. | ID-13 (a fact nothing reads) |
| 6 | **Which bodies admit and exclude, and by which row, is content:** listed as `[ASSUMPTION]` rows for Jordan (D-19, P11). | not a `needs_jordan` row |

**`needs_jordan`: none survives CLAUDE.md §0's five-step ladder** (§8 below). The body list in §6 is content Jordan corrects
through the PR body (D-19), not a decision the build waits on.

---

## 0. The premise, read on the tree: membership is `commit`, service is `oblige`

The carry treats a self-sworn `oblige` as membership. The tree keeps two relations apart, and each has one owner:

- **Membership of a faction** is `engine/season/queries/world_q.py:2789` `def members(w: World, faction: str)`, whose docstring
  reads: *"Everyone with a LIVE `commit` to this Proposition. §14.2: "Membership is `commit`." ⚠ THIS IS THE WHOLE OF MEMBERSHIP AND
  THERE IS NO SECOND ROUTE: holding an Office whose `body` resolves to a faction is not membership."* Its state-side twin, which the
  gate reads because `state/` may not import `queries/`, is `engine/season/state/gate.py:1333` `def _committed_to(w, person, fac)`
  (*"Does `person` hold a LIVE `commit` to the faction Proposition `fac`?"*), read by `may_muster` (`gate.py:1254`), `may_admit`
  (`gate.py:1294`) and `may_cede` (`gate.py:1369-1370`).
- **Service to a seat** is `engine/season/queries/world_q.py:3832` `def establishment_of(w, office_id)`, *"AS A QUERY OVER LIVE
  `oblige` TENURES, the persons obliged to this seat"*, walked by `engine/season/state/gate.py:506` `def sworn_to`. How a seat takes
  servants is `rosters.yaml: binds_bases` (`engine/season/rosters.yaml:4060`), one value, `values: [members_by_admission]`
  (`:4078`), read by `engine/season/loop/predicates.py:523` `_req_oblige`.

**Admission into a faction is already an answered offer, not a self-sworn act (B21.63).** `world_q.py:2804`
`def admission_stands(w, person, faction)`: *"An admission is a Proposition of mood `OUGHT` whose `subject` is the joiner and whose
`value` is the faction Proposition's id, `commit`ted to (live) by a member who may admit (`gate.may_admit` …). It is `covenant`'s
shape -- two commits make it in force -- with no new carrier."* `world_q.py:2816` `def admitted_to` (the `admitted` stem on `commit`'s
typed cell): *"A membership is a unilateral sentence nowhere: it is an offer the faction answers."* The verb row says the same at
`engine/season/verb_table.yaml:224`: *"the fold refuses a joining no one answered (`commitment.refused`)"*. Who answers is
`engine/season/state/gate.py:1277` `def may_admit`: the holder of the faction's `head_seat`, or a member whose seat of the faction
carries `ADMIT_ACT` (`gate.py:1274`, `ADMIT_ACT = "confer"`), or any member where the faction has neither.

**The 255 self-sworn `oblige`s are service oaths.** Reading @`0370ba3cc`, `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 1
--seeds 0` (one season; the carry names no season count): `oblige` attempted 161, executed 160, refused 1 (`duty.own_seat`); `retain`
formed 4, attempted 0. Each is an `oblige` to a seat under `members_by_admission`, which `establishment_of` lists as a servant, and
`members` does not list as a member. The carry's 255 is not reproduced at one season and is not relied on here.

**Decided (ladder step 1, superseded):** the carry's question "what contests a membership" is answered on `commit`, the relation the
tree names as membership. A design that contested `oblige` as membership would build a second route to membership, which
`members`' docstring forbids by name.

- **Falsifier:** a seeded or hand-built world in which `members(w, f)` lists a person who holds no live `commit` to `f`, or in which
  a live `oblige` to a seat of `f` makes its owner a member of `f`. Either shows the premise wrong and this design void.
- **Control:** `establishment_of` and `members` read on the same world list different persons (a servant who never committed is in
  the first only), which is what the two owners say today.

---

## 1. The party

**Admission: the joiner.** He is the `subject` of the admission Proposition (`world_q.py:2801`, `ADMISSION_MOOD = "OUGHT"`), as
`admission_stands` reads him. Nothing is added: the party is already the person the answered offer names.

**Expulsion: a member, docketed as any party is.** The matter is an `open_case` on the member under a row that `disposes: ban`,
heard by `determine` (`engine/season/loop/effects_information.py:600`), whose party is the act's `subject`
(`party, seat = _operand(a, "subject"), a.via`). Who may be expelled is read off the disposal's effect (§2b), not off a new party
test: a `ban` on a person who is no member of the bench seat's faction opens exactly as it does today and excludes him from
nothing, because he belongs to nothing it could exclude him from. A judge does not expel himself: `may_determine`'s conjunct 2
(*"`party` is a PERSON other than the actor"*, `engine/season/state/gate.py:1049` ff.) refuses it, and nobody opens the case on
himself either: B27.09 put `counterparty: subject` on `open_case` (`engine/season/verb_table.yaml:1566`), beside `determine`'s own
(`:487`).

**Not a party here: a servant.** A person sworn by `oblige` to a seat is a servant (§0). A servant under a `ban` already cannot swear
again within the ban's reach (`predicates.py:590-591`, *"5. v9 SC-03a: a banned man serves no seat"*); an oath already live is
not closed by a ban (`engine/season/queries/world_q.py:2521`: *"A ban does not close seats already held (no reader here asks it of
a hold)"*), and ends by its term (`_eff_oblige`'s declared term, `H-159`) or his own `release`. That is service, not membership,
and this design leaves it as it is.

- **Falsifier:** an expulsion matter heard to a disposing band on a person who is no member of the bench seat's faction changes
  `members` of that faction; or an expulsion's party is the determining judge and the roll is reached.
- **Control:** a `ban` opened under the same row on a non-member leaves `members` of every faction byte-equal to the reading
  before the act.

---

## 2. The disposal

### 2a. Admission: B21.63's answered `commit`, unchanged

The carry offers "a `confer` or an `oblige` accepted". Neither is membership on this tree: `confer` fills a seat (a `hold`,
`engine/season/loop/effects_governance.py:88` `_eff_confer`), and `oblige` swears service (`effects_governance.py:551`
`_eff_oblige`; `retain`, `effects_governance.py:598`, is the seat's offer of service, *"THE EDGE'S OWNER IS THE COUNTERPARTY"*).
The relation that admits is the `commit` an admitting member makes to the joiner's admission Proposition (§0), and the joining is
the joiner's own `commit` to the faction, which `admitted_to` admits only where that answer stands.

**Decided (steps 1 and 4): admission builds nothing.** It is already an answered offer with one owner per question (who answers:
`may_admit`; whether the answer stands: `admission_stands`; whether the joining may stand: `admitted_to`). A bench drawing on an
admission would be a second route to the same fact. The contest is the admitter's: his chooser forms, or does not form, the
`commit` that answers, priced by what he already reads of the joiner. Where a body should admit only through its head or an
admitting seat, that is content (`rosters.yaml: factions.head_seat`, `engine/season/rosters.yaml:2513`; an `offices.yaml` row
naming `confer` in its `remit_acts`), already read by `may_admit`, and listed for Jordan in §6.

**B27.01 does not reach admission, and the design says so rather than routing around it.** B27.01's dismissal is written on a docketed
matter's case file (`effects_information.py:816` `_failed`: *"a `failed` stage … is appended to the case file the docket item
names"*). An admission is not docketed; a joining nobody answered is refused at the fold (`commitment.refused`, keyed `admitted`),
and an answer is withdrawn by its admitter's own `release` (`admission_stands`' docstring: *"releasing the commit withdraws it"*).
The joiner may be answered later without "something new": the re-opening rule binds a court, not an offer.

- **Falsifier:** a joining `commit` to a rostered faction with live members executes where no admission stands for the joiner, or
  where the only `commit` to his admission Proposition is by a person `may_admit` refuses.
- **Control:** a rostered faction with no live member admits its first joiner (`admitted_to`: *"the first to join founds it"*).

### 2b. Expulsion: the `ban` that exists, and the one rule it lacks

**The disposal kind is `ban`, and it exists.** `tribunal` (`engine/season/arrangements.yaml:467-484`) carries `disposes: ban`,
under the header's reading at `:434-435`: *"a body disposing of MEMBERSHIP excludes (`tribunal`, whose finding "binds the order" ->
`ban`; `inquisition_hearing`, the Church's bench, whose terminal outcome is excommunication, #453 §8.1 -> `ban`)"*. `ban` is a
member of `DISPOSABLE_KINDS` (`engine/season/state/gate.py:235`) and has a literal site in `_disposal`
(`effects_information.py:978`: `return Tenure(tid, party, seat, "ban", since=w.tick, degree=degree, payload=arranged)`), the
payload carrying the docketed row (`Tenure.arranged_under`, `engine/season/state/carriers.py:127`).

**What the `ban` does not do today: exclude.** Whether a man is banned is `world_q.restrained` (`world_q.py:2511`, *"the ONE read
behind every reader the two kinds ship with"*), asked of a ban by `_req_oblige`, `_req_succeed`, `_eff_confer` and the seat-filling
disposal. No reader of membership asks it: `members` and
`_committed_to` read the `commit` alone. A member a bench has banned is still listed by `members`, may still admit others
(`may_admit`'s second disjunct, a seat of the faction granting `ADMIT_ACT` or the no-such-seat fallback, reads `_committed_to`,
`gate.py:1291-1296`; its head-seat disjunct, `gate.py:1288-1290`, asks only `seat_hold` and never reads it, so the change below
does not reach a man who admits as the holder of the head seat, a residue this design names and does not close
`[ASSUMPTION: the head-seat disjunct is left as it is — basis: it asks a seat, not a commit, and the ban's own object is a seat of the faction; revert: have the disjunct ask the exclusion predicate too]`), may still be mustered (`may_muster`), and may still cede (`may_cede`). The verdict that
*"binds the order"* binds nothing about the order.

**Decided (step 5, architecture): exclusion is a read over the live `ban`, in the two membership owners; the member's `commit` is
not closed.** One new predicate in `state/gate.py`, beside `_committed_to` (it must live in `state/`, where the gate can read it;
`sworn_to`'s precedent, `gate.py:506`: *"It lives here, not in `queries/`, because the gate asks it and `state/` may not import
`queries/`"*):

> a person is **excluded from** faction `fac` while he owns a live `ban` whose `arranged_under` names a row (opened by a
> determination under a docketed row) and whose object is a seat of `fac`: the faction's `HEAD_SEAT`
> (`engine/season/data/rosters.py:2140`) or a seat whose `seat_faction` (`gate.py:385`) is `fac`.

`_committed_to` returns `False` for an excluded person, and `members` skips him. Every reader of membership that composes on either
owner follows with no edit; a reader that walks `commit` edges to a faction itself is found at the build's open (§7 step 1).

**A consequence, named: founding.** `world_q.admitted_to` (`world_q.py:2799-2816`) admits the first to join a rostered faction with no
live member (*"the first to join founds it"*, `:2813-2815`), and reads "live member" through `members`. Once `members` skips an excluded
man, a faction whose members are ALL excluded reads as having none, and the next joiner is admitted without any admission standing. This
design leaves it, as a residue: `admitted_to` is not edited, so exclusion does not keep the member counted for founding (the narrower
choice: no edit to a third reader, where the other would add a conjunct there). The reading it rests on is `admitted_to`'s own, *"a
faction nobody belongs to has nobody to answer"*: with every member out, none may answer an admission. `[ASSUMPTION: a faction whose
members are all banned is joinable without admission — basis: the narrower of the two choices, and the reading above; revert: count an
excluded member as live in `admitted_to`'s emptiness test, one conjunct, so the first joiner founds only a faction no one has `commit`ted
to at all.]`

The reasoning, each choice with the reading it rejects:

- **The `commit` stays live and stays his.** A commitment is the man's own edge: *"Leaving stays the member's own `release` (AX-1);
  nothing here ends an edge"* (`admitted_to`'s docstring). REJECTED: closing the member's `commit` under the bench's act. It would
  need a new `T-o` closure basis over another man's allegiance, and it would erase what he still believes; an expelled man may
  still hold to the cause he was expelled from, and the world can see the difference.
- **The read lives in the membership owners, not at each reader.** REJECTED: a filter at `may_admit`, `may_muster` and the rest one
  by one. That is the read/write asymmetry CLAUDE.md §0.1 pt 1 names: each reader would have to remember the ban, and the next one
  added would not.
- **Only a ban a determination opened under a docketed row excludes.** `arranged_under` is set only where a row was docketed
  (`_disposal`'s docstring: *"`None` (no row docketed, every computed `open_case`) writes none"*). REJECTED: every live ban. A
  revocation's ban (`effects_governance.py:366-369`, IN-31's cost of a dismissed appointee) is a bar from a seat, not a verdict on
  membership, and would make every appointed dismissal an expulsion by side effect.
- **Only a seat of the faction excludes, named as `may_admit` names one** (its head seat, or a seat whose `seat_faction` is the
  faction). REJECTED: any seat; a polity court that bans a man from its own seat does not thereby expel him from a church he belongs
  to. REJECTED too: narrowing it to `may_admit`'s `confer`-granting seats; the bench test already narrows it to a seat whose grant
  carries `determine`, and asking a second grant of one verdict would make expulsion need two remits.
- **`pardon` restores, with no new act.** `_eff_pardon` (`effects_governance.py:438`) closes *"EVERY LIVE RESTRAINT the subject owns
  ON THE EXERCISED SEAT"*. With the ban closed, the predicate reads false, and his still-live `commit` makes him a member again.
  A fresh admission does not override a live ban: `members` excludes him regardless of what stands.

**B27.02, the band map, composes unchanged.** A membership row may author `disposes:` as a map (`engine/season/data/arrangements.py:477`
`def kind_at`, `:483` `def kinds_of`); the writing bands are `DISPOSING_BANDS` (`engine/season/data/verbs.py:1623`), read
`{"Overwhelming", "Success", "Partial"}` by `engine/season/tests/test_arrangements.py:386`. Expulsion at the higher bands and a lesser
disposal at `Partial` is a data edit: `{Overwhelming: ban, Success: ban, Partial: oblige}` makes `Partial` an imposed service to the
bench (a penance) that excludes nothing. One limit is read off the code, not assumed: `_eff_determine` declines a disposal of a kind
the party already owes this seat (`effects_information.py:765`: `elif any(t.kind == kind and t.subject == party and t.object == seat
and t.live`), so a member already sworn in service to the bench's own seat takes no `Partial` penance there. The map is content (§6);
no seeded row is changed here.

**B27.01, the failed expulsion, composes unchanged.** At `Failure` the bench did not carry the matter: `_failed` writes the `failed`
stage, at the row's `ballots` the `dismissed` stage, and opens nothing; the member stays a member. Re-opening the matter needs
something new (B27.01's `fresh` conjunct and `new_items`).

- **Falsifier:** after a ban opened by `determine` under a docketed row through the faction's head seat, `members(w, fac)` still
  lists the banned man, or `may_admit(w, him, fac)` still reads true; or after `pardon` closes that ban, `members` does not list him
  while his `commit` is live.
- **Control:** a revocation's ban (no `arranged_under`) on a member, and a docketed ban through a seat of another faction, each leave
  `members(w, fac)` and `_committed_to` byte-equal to their readings before the act. The member's `commit` is live before and after
  every arm.

---

## 3. The bench

**Decided (step 4): `may_determine`, unchanged** (`engine/season/state/gate.py:1049`). Its four conjuncts already answer what a
membership bench needs: the actor sits in a judging seat whose grant carries the bench basis (1); the party is another person (2);
the bench's ground holds where the party is present (3); and the seat is of the authority the row names (4, CR-60:
`gate.py:1034` `def seat_has_authority`, *"a seat's is its OWN faction's (`AUTHORITY_BY_FACTION` …)"*). The exclusion read of §2b
adds its own condition on top of the bench, not inside it: the seat exercised must be one that may admit into the faction, or the
ban excludes from nothing.

Three consequences, read off the code and stated rather than repaired:

- **Presence binds.** Conjunct 3 asks where the party stands (`home_of`), so a member away from the bench's ground is not expelled
  in his absence. REJECTED: a membership-only bench test reaching members wherever they are. That would be a scale-local dialect of
  the one bench rule (shape divergence); `excommunication_deliberation`'s declared close is the tree's in-absentia shape and keeps
  the same conjunct.
- **Authority binds the row to the faction's kind.** `tribunal` is `authority: polity` (`arrangements.yaml:470`), so only a seat
  whose faction maps to `polity` (`engine/season/rosters.yaml:4241` `authorities`, `by_faction`) may sit it; a Church bench sits
  `inquisition_hearing` or `excommunication_deliberation` (`authority: church`, `:516`, `:557`). No seeded row has `authority: guild`.
- **Which seats can sit a membership bench today is read off their grants.** `offices.yaml` authors `faction: null` on several
  seats, but the built world carries a faction on each: read @`0370ba3cc` by `build_realm(0)`, `seat_faction` is
  `fac_church_of_solmund` for `off_confessor`, `off_senior_inquisitor` and `off_cardinal_justice`, `fac_löwenritter` for
  `off_grand_master`, and `fac_guilds` for `off_guild_leader`; `seat_has_authority(off, "church")` is true for the three Church
  seats, and `seat_has_authority(off, "polity")` for `off_grand_master` and `off_king`. What bars a bench is the grant: in
  `engine/season/offices.yaml`, `off_grand_master` carries `remit_acts: [convene, dispatch]` and `off_guild_leader` carries
  `remit_acts: [convene]`, neither `determine`, so neither sits any bench (`may_determine` conjunct 1). The Church's three seats
  above carry `determine`. Content, §6.

- **Falsifier:** a membership exclusion is opened by an actor `may_determine` refuses, or a seat whose authority differs from the
  row's sits it.
- **Control:** the same docketed matter heard through a judging seat of the right authority opens the ban, and through one of the
  wrong authority is refused `determine.refused` before the roll.

---

## 4. What is witnessed

**Decided (step 4): the channels that exist, with nothing added.** `epistemic.py:797` `def observers_for` and the roster
`witness_channels` (`values: [co_located, witness_key, document_key, reach, post_remit]`, `engine/season/rosters.yaml:399`) already
decide who learns of an Event.

- **An expulsion is witnessed as done to the member.** The `ban` is a restraint, so B27.03's widening applies
  (`engine/season/epistemic.py:93` `_public_edge_ends`: *"a restraint (`RESTRAINT_KINDS`: `detain`, `ban`) … returns its `(subject,
  object)` pair"*), and the sentence's kind is read as done to the party (`rosters.yaml: counterparty_kinds`,
  `engine/season/rosters.yaml:4544`). Those present hold a claim that names the expelled man and the seat that expelled him; the
  servants of the bench's seat learn it `inferred` through the obligee channel (`epistemic.py:528` `_ch_post_remit`).
- **A failed expulsion is witnessed as B27.01 left it:** `matter.undetermined` or `matter.dismissed`, each on its own receipt.
- **An admission is witnessed as the uttered admission Proposition,** whose subject is the joiner. The admitter's answering
  `commit` and the joiner's own stay opaque: B27.03 kept them so (`epistemic.py:101`: *"THE SCOPING THAT KEPT `commit`, SWORN
  `oblige`, `succeed`, `tie` AND `knot` OPAQUE IS KEPT -- nobody has ruled an oath or a bond witnessable in this form"*).
- **Not taken here: the key B27.16 deleted.** Every arrangement row once declared a reach for its disposal (`tribunal`'s was `body`), and
  nothing read it (`engine/season/hole_register.yaml` H-281: *"FOUR ARRANGEMENT KEYS ARE VALIDATED AT LOAD AND READ BY NOTHING IN THE LOOP"*);
  B27.16 deleted it (`engine/season/arrangements.yaml:64`: *"A key lands WITH the reader that needs it"*). How
  far a disposal is proclaimed is every row's question, not a membership question; restoring the key with a reader for membership rows alone
  would make one row family publish by a rule the others lack. The body at large learns of an expulsion by telling, which the
  world already carries.

- **Falsifier:** a person co-located with an expulsion's sitting holds no claim whose subject names the expelled member; or a
  witness of an admission holds a claim naming the joiner deposited from a `commit`.
- **Control:** the same sitting ending in a sworn `oblige` (no restraint) deposits no claim naming the party, as B27.03 leaves it.

---

## 5. Precedence

**Decided (ID-13): not built.** The title names precedence; the carry's four points do not. A contest over rank among members needs a
carrier for rank and a reader that cares, and neither exists: membership is a set (`members` returns a sorted list of ids), and the
tree's "precedence" is a scene-ordering draw (`Fixtures rival_precedence`, `engine/season/data/fixtures.py:604-606`) and a
proceeding's turn order (`data/arrangements.py`'s header: *"the bearer opens, the rest by precedence"*), neither about members. A rank
stored now would be read by nothing.

- **Falsifier:** a reader appears that orders members (a turn order, a succession within a body, a seating), and with it the question.
  Its lightest answer is the age of each member's `commit` (`Tenure.since`), read where it is needed, before any contest is designed.
- **Control:** none (nothing is built).

---

## 6. The bodies: content for Jordan (D-19, P11)

The carry: "content (which bodies admit by contest) is Jordan's, P11". Each row below is `[ASSUMPTION; Jordan to correct]`, listed in
the build's PR body, and none is seeded by this design.

| body (faction) | admits through (`may_admit`, as seeded) | expels under | note |
|---|---|---|---|
| Löwenritter | the head seat, `off_grand_master` | `tribunal` (`authority: polity`) through `off_grand_master`, which needs `determine` in its `remit_acts` (it has `[convene, dispatch]`) | the row whose finding *"binds the order"*; the grant is content `[ASSUMPTION]` |
| Church of Solmund | the head seat, `off_confessor` | `inquisition_hearing`, `excommunication_deliberation` (both `disposes: ban`, `authority: church`) through any Church seat granting `determine` (`off_confessor`, `off_cardinal_justice`, `off_senior_inquisitor`) | excommunication as expulsion `[ASSUMPTION]` |
| Guilds | any live member (headless, `rosters.yaml:2509-2511`) | none: no `authority: guild` row, and `off_guild_leader` grants only `convene` | a Guild exclusion row and a Guild bench are both content `[ASSUMPTION]` |
| Valorsmark, Hafenmark, Varfell, Restoration Movement | each head seat | `tribunal` through the head seat would expel | whether a polity faction expels at all `[ASSUMPTION; revert: a row naming a `polity` faction disposes a ban that excludes from nothing, by authoring no head seat as its bench]` |
| Altonia, Schoenland | any live member (headless) | none | WR's content |
| Riskbreakers, Jarl Council, Inner Circle | not factions: bodies (`office_bodies`) | n/a | their members are servants (`oblige`), §1 |

Each `disposes:` band map (§2b) is content too, e.g. `tribunal: {Overwhelming: ban, Success: ban, Partial: oblige}` `[ASSUMPTION]`.

---

## 7. The build, held on this file's merge

1. **Open:** `git grep -n 'kind == "commit"' engine/season` and every `members(` / `_committed_to(` caller (both owners and the
   readers that bypass them), read before any edit; a reader that walks faction `commit` edges itself is routed through an owner in
   the same commit, or named in the commit body with why it does not read membership.
2. `engine/season/state/gate.py`: the exclusion predicate (§2b), beside `_committed_to`; `_committed_to` returns `False` for an
   excluded person. About ten lines, and one at `members` (step 3): CONDITIONAL on step 1's census, which this design has not run.
   About twenty-five non-test sites are reported to walk `kind == "commit"` directly `[ASSUMPTION: the count, unverified here]`; each
   that reads faction membership bypasses both owners, so the estimate holds only if the census finds them reading something else, and
   grows by one routing per site that does not.
3. `engine/season/queries/world_q.py::members`: skips a person the predicate excludes. One line.
4. No verb row, no arrangement key or row, no roster value, no Tenure kind, no fixture. The key B27.16 deleted stays deleted (H-281).
5. Test, written first and read red: NEW `engine/season/tests/test_membership_contests.py` `[ASSUMPTION: the name]`, **game-state,
   lane `season_loop`**, on a hand-built world through the real fold: (a) a member banned by `determine` under a docketed
   `tribunal` row through his faction's head seat leaves `members`, and `may_admit` and `may_muster` read him out, while his
   `commit` stays live; (b) `pardon` through the same seat restores him; (c) controls: a revocation's ban and a docketed ban
   through another faction's seat leave membership unchanged; (d) a `Failure` on the expulsion matter writes `failed` and
   `dismissed` (B27.01) and he stays a member. Each with `assert checked >= 1`.
6. **Gate:** that file passes; `python -m engine.season.harness.register --check` counts do not rise; realm content hash at seeds 0
   to 2, one and two seasons, equal to the parent commit's (`reading @<parent sha>`).
7. **Hash movers:** expected none in the seeded realm: H-281's own reading at `0370ba3cc` counts disposal Tenures with `arranged_under`
   *"0 of 278, 0 of 204, 0 of 258"* at seeds 0 to 2, two seasons, so no seeded world holds a ban the predicate reads. A mover only where
   a docketed ban falls on a member of the bench seat's faction; declared then. **Reach:** the same reading says computed play
   reaches no docketed ban today (H-80 for a computed docket naming a row; H-90's own text: *"REACH 0: no computed docket item names
   an arrangement (H-80)"*). The build makes expulsion binding where it happens; it does not make it happen.

---

## 8. The ladder (CLAUDE.md §0), for every open fork

| fork | answered at | by |
|---|---|---|
| is admission an `oblige`, a `confer`, or something else | step 1, superseded | B21.63: `admission_stands`, `admitted_to`, `may_admit` |
| should admission be heard by a bench and draw | step 4, precedent | B21.63 chose *"`covenant`'s shape … with no new carrier"*; a bench would be a second route |
| does a failed admission dismiss (B27.01) | step 4 | B27.01 writes on a docketed case file; an admission is not docketed |
| what an expulsion disposes | step 4, precedent | `tribunal`'s `disposes: ban`, `arrangements.yaml:434-435` |
| close the member's `commit`, or read the ban | step 5, architecture | AX-1 (his edge, his `release`); one owner per read (§0.1 pt 1) |
| which bans exclude | step 5, architecture | `arranged_under` marks a determination's ban; `may_admit`'s two disjuncts mark the seats |
| the bench | step 4 | `may_determine`, four conjuncts, unchanged |
| what is witnessed | step 4 | B27.03's restraint widening; its kept opacity of oaths and commits |
| precedence | step 2-like (never built) and ID-13 | no reader of member rank |
| which bodies, which rows, which band maps | content | D-19 listing, §6 |

**No `needs_jordan` row survives.** The one fork with two defensible games (whether a polity faction expels at all) is content in §6,
correctable by a data edit (a head seat authored or not, a row's `authority`), not a mechanism the build waits on.
