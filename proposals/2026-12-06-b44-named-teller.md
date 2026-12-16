# Who told it: the named teller on a reach deposit (B44.09, v16 R07.fi)

## Status: PROPOSED — design only; nothing here is built or ratified. Merging the PR ratifies it as a design (CLAUDE.md §2, ED-1094); the build is a later position.

Reference only (CLAUDE.md §0.05): this file is never cited as the reason a behaviour is correct.

## What the code does today (read, not assumed)

- A claim a person holds because an Event's news reached him by kind carries the source `told_by` and an **empty chain**: `Claim.teller` is `None`.
  `epistemic.py::_ch_reach` is only the *admission* test (his place lies within the rung the event kind reaches); the deposit is written at
  `loop/witness.py`'s one gated `_deposit`, and the told branch there (`chain=_held.chain + (_act.actor,)`, `witness.py:1298, 1320, 1339`) is the only place a hop is written.
- Census, run once and not kept (seeds 0, 1, 2; shipped fixtures at the time of this design, one season; claims whose source is `told_by`):
  chain length `{0: 6355, 1: 19}`, `{0: 5884, 1: 8}`, `{0: 6118, 1: 19}`: a teller is named on 0.1% to 0.3% of hearsay.
- Readers that need a named teller: the caught-liar route (`queries/world_q.py::contradicted_tellers`, which reads `t.teller is not None`, near `:6928`), `rival_gain` (B98.16) and a confidence's betrayal (B44.01).
  All three read the chain, so on reach hearsay they cannot fire.

Correction to the row's text: the row says the teller is written "in `_ch_reach` alone". `_ch_reach` is a boolean predicate and writes nothing; the one owner of a deposit is `witness.py::_deposit`'s caller for the channel. The rule below keeps the row's intent: one owner, never a second depositor.

## (1) Who the teller of a reach deposit is

**Chosen:** a person who holds a firsthand claim of the Event (a witness or the doer's own ledger entry, `source == "firsthand"`), is in the hearer's own settlement rung (`world_q.place_of` equal), and is not the hearer. Where several qualify, one is picked by the draw in (2). The deposit is then written `chain=(teller,)` — the shape the told branch already writes — and `source` stays `told_by`.

**Why this one:** it reuses the told branch's shape (S: one chain rule), needs no new carrier, and names a mouth who exists in the hearer's own ledger-visible neighbourhood (AX-2: the hearer learns the teller's identity as a fact of his own ledger, not a world read). EPISTEMIC-001's alternative, a two-step reach across laps, adds a lap of latency to every kind and moves more than the question needs.

**Falsifier:** at the build's arm, a reach deposit's chain names a person who holds no firsthand claim of that Event, or lives outside the hearer's settlement: the rule was not applied.

**Where it is written (the one owner):** the reach-channel deposits in `loop/witness.py` (the event-kind deposit sites, ~`:965` to `:1183`) take their `chain` from ONE helper the build adds beside `_deposit`; no site builds its own. The build's first commit lists the sites it routes.

**Match, since a Claim names no Event:** "holds a firsthand claim of the Event" is read as a firsthand claim with the Event's subject and predicate and `when` equal to the Event's tick, in a ledger already written (fan order: a teller whose own deposit has not landed is not a candidate; the helper reads the pre-call ledgers).

**Named risk, readers of a bare `not c.chain`:** `Claim.firsthand` is `not chain and source == "firsthand"` (`state/carriers.py`), and `person_q.py` (~`:411, 467, 515-519, 630, 843, 1046, 1124, 1243`) and `witness.py:424, 1316` use an empty chain to mean "his own observation". A chained reach deposit moves into the told index (deed pairing, the told-branch dedup `_origin`, the `told` counts). The build must read each of these sites and show the pairing and counts at the arm; this is the design's largest cost, not a detail.

**A feedback the build must price (second critic pass):** `person_q.known_persons` counts `chain[-1]` as a known person, so a named teller makes the hearer acquainted with a man he never met; that widens the `known` set `world_q.questions_for` stamps classes from (B44.03) and the offers he forms. The AX-2 reading above (the teller as a fact of his own ledger) holds only once the deposit is written; the choice of whom to name reads other ledgers, which the build must keep inside the resolver.

**Limits stated by the critic and kept:** no Act of telling exists, so the teller is an inferred mouth, not a speaker with a confidence and circle (R is met only in part: the claim is attributed, not narrated); and a settlement-bound teller will be absent for most wide-reach hearsay, so the supply gate in (5) may fail and then the design reopens rather than widening the radius by tuning.

## (2) The draw

One draw per `(hearer, event)` on `state/ids.py::draw_factory`, keyed `H(world_seed, tick, hearer, "teller:" + event id)`, so a same-seed run repeats and no other draw moves (the notice draw's precedent, A-30). A hearer with no qualifying teller gets today's deposit, empty chain.

**Falsifier:** the same seed twice gives identical chains; changing one unrelated hearer's candidate set changes no other hearer's pick.

## (3) What ships until a build

The empty chain is the control and ships. If the build adds a setting, it ships at the control and is named for a later calibration position (not this PR). **This PR builds none.**

## (4) The falsifier per reader (for the build)

- Caught-liar route: a seeded realm at the build's arm reads at least one told claim whose teller the route finds contradicted (above 0 at 2 of 3 seeds; control: today's 0).
- `rival_gain`: at least one hearer's regard for a named teller moves through it.
- Confided copy: a broken confidence names its teller.
- A world with no co-located teller deposits exactly as today (hash-equal at that world).

## (5) Supply

Share of reach hearsay the rule could name: not measured here. The chain census above is the control (0.1% to 0.3% named). The supply of qualifying tellers per hearer is the first reading the build takes, at seeds 0–2, one season; if it is under 5% of reach deposits the rule names too few and the design reopens.

## What this design does not decide

The size of the effect on belief: `teller_weight` (`person_q.py` ~`:3396`) gives an empty chain weight 1.0 and a chained claim `told_weight**hops` times its other terms, so every reach claim that gains a teller is down-weighted at any `told_weight` below 1. The sign is fixed by the existing rule; only the magnitude (`told_weight`) is a calibration, for the build.
