"""`season.state.gate` -- THE RECEIPT MINT AND THE WRITE TOKEN. Where a `Receipt` comes from, and
the type a write must present.

`04:1024` step 3 names *"the gate · the four tokens · the receipt mint · the log"* as one unit of
the critical path. The mint is `Gate`; the tokens are `Token` (G2, below).

WHAT THIS FILE OWNS AND WHAT IT DOES NOT. It owns **the authority to say a write happened**, and
the TYPE of the authority to ask for one (`Token`). It does NOT own the matrix check, the step check,
the emission rule or the `(kind, field)` keying -- those are `World.write`, Layer-2 policy welded to
`World`'s own state. The gate also asks WHO wrote a Tenure (`NotYours`, G3) and WHETHER the write
changed anything, refusing the receipt when it did not (`NoOpReceipt`, G4).

THE AUTHORIZATION WINDOW. An effect hands the gate a `Change` that NAMES ITS SUBJECTS BEFORE IT RUNS,
so `World.write` reads each subject before and after applying it and mints the receipts itself, for
the subjects that moved and no others (`04 §C.2`: *"before = get(); store._set(); after = get() /
before == after or raise NoOpReceipt / r = Receipt(...)"*). `mint()` outside an open window raises, so
**you cannot mint a receipt without having just performed a real gate write.** The window closes
unconditionally at the end of every `World.write` call, success or exception (`try`/`finally:
self.gate.close()`), never carrying open into a next write or a step barrier; see `opening()` and
`close()`."""
from collections import Counter
from dataclasses import dataclass
from typing import Any, Callable, Optional

# ⚠ 04 §A.2:164 says the gate "may read: the write matrix"; §C.2 (04:572-611) has it read seats,
# purview and a bench's ground, hence data/rosters, data/arrangements and the stores (layer-
# conformance B4, disposition 3: §C.2 is the later, more specific row, and is the one taken).
from ..data.arrangements import ARRANGEMENTS, kinds_of
from ..data.geography import area_of, town_lands
from ..data.matrix import MATRIX, WriteClass
from ..data.requires import Observation
from ..data.rosters import PLOT_PREDICATE
from ..data.rosters import RULERS_GROUND, title_domain      # ED-SC-0110
from ..data.rosters import (is_stand_in, seat_admits, ADMIT_ACT, PARISH, AUTHORITY_BY_FACTION, BAN_KIND, CONCURRING_BODIES, CONFERRAL_BASES, DETAIN_KIND, CAUSE_FACTIONS, FACTION_BY_PROP, HEAD_SEAT, HEAD_SEATS, SERVES, LADDERS, MARCH_TARGET_KINDS, RESTRAINT_KINDS, REVOCATION_BASES, territory_rung_id,
    ESTATE_HEIR_ORDER, SEAT_HEIR_ORDER, SEASONS_OF_YEAR, REGENT_FOR, SEAT_ROW_BY_ID, PERSON_DIED, SUCCESSIONS, TENURE_KINDS, faction_prop_id, is_faction_proposition, roster,
)
from ..gaps import Forbidden, InstrumentDefect, Unspecified
from .carriers import Office, Receipt, Tenure, in_custody
# ⚠ NO `World` IMPORT, NOT EVEN UNDER `TYPE_CHECKING`: `world` imports this module, and the tree's
# import-cycle instrument (`tests/valoria/test_import_cycle_game_state_npe.py`) reads a guarded
# import as an edge like any other. The functions below take the `World` they are handed and name
# its type as a string only.
from .containment import RESIDE_KIND, ancestry, descendants, edges_all, edges_of, edges_to, ground_of, home_of, home_of_one, lives_in, parent_of


@dataclass(frozen=True)
class Token:
    """`04:199` -- *"`Token := (write_class, tick)` -- constructed by loop/driver and NOWHERE
    ELSE"*.

    WHY A TYPE AND NOT THE ENUM. `04 §A.3` row 3: *"A parameter can be passed by anyone; a token
    only by whoever was handed it."* `WriteClass.ACTS` is a module constant, so any function that
    can import `data.matrix` could write in any class. A `Token` has one constructor call site,
    `loop/driver.py::mint_token`, and every step receives its token as a PARAMETER from
    `SeasonDriver.season` -- so a step writes in the class the driver handed it, and DELIBERATE,
    which is handed none, has nothing to present at the gate.

    ⚠ WHAT HOLDS THAT, AND IT IS A SCAN, NOT THE LANGUAGE. Python has no private constructor, so
    `04:206` grades this MECHANICAL: `tests/test_g2_token.py` walks the AST of every module under
    `engine/season/` and fails on a `Token(` call anywhere but `loop/driver.py`, and on a
    `mint_token(` call from any game module other than the driver. What the scan CANNOT see is
    named rather than implied away: `type(t)(...)`, `dataclasses.replace(t, ...)` and
    `copy.copy(t)` all produce a token without spelling `Token(`. ⚠ `frozen=True` IS THE ONE
    STRUCTURAL PART: a MATTER token cannot be rewritten into an ACTS token in place.

    ⚠ THE TICK IS READ, NOT CARRIED. `World.write` refuses a token whose `tick` is not the world's
    current tick, so a token kept past its season -- the §C.1 pseudocode's `drop` not happening --
    is refused at the gate rather than silently authorizing a write a season late. Without that
    check the second field would be a carrier nothing reads."""

    write_class: WriteClass
    tick: int


class NoToken(InstrumentDefect):
    """`World.write` was called without a token for the world's current tick.

    ⚠ AN `InstrumentDefect`, NOT A `Forbidden`, and the distinction is the one `gaps.py` states at
    length: a missing token is a CALL-SITE BUG -- whoever wrote was never handed authority -- and
    not the design refusing a case. Filing it as a `ShapeGap` would let `run_cases` count a probe
    that forgot its token as a hole in the design.

    ⚠ ITS OWN CLASS, SO A TEST CAN ASSERT *WHICH* REFUSAL FIRED. The gate's other refusals are
    `Unspecified` (no matrix row) and `Forbidden` (wrong step, wrong class, L4, S15.3, D22); this
    check runs BEFORE all of them, so a write with no token fails for want of a token even when
    its row, step and class would all have been admitted. `test_g2_token.py` asserts exactly that."""


# =================================================================================================
# G3 -- F3 AT THE GATE. `04 §C.2`, verbatim:
#
#     -- ⚠ F3 · AX-4 CLAUSE 2, ENFORCED HERE FOR THE FIRST TIME
#     kind is Tenure => one of:
#         actor == subject(id)                                   -- T-m, the owner's discretion
#         cause is this Tenure's declared `term` maturation       -- T-n
#         via is a Seat whose `revocation` basis reaches it       -- T-o, and `via` MUST be present
#         cause is an existence change this same act caused       -- destroy's cascade
#       otherwise                                                 raise NotYours
#
# plus the clause `04 §C.2` does not carry and `proposals/2026-09-05-proceedings-subsystem/
# 04_VERBS.md` (the `determine` row's correction ⑴) found missing: *"a conferral-basis opener
# matches none of the four. So does `confer`, today"*. The plan (position 6) makes this the ONLY
# place the F3 branch is authored, so it is authored here, once, as the fifth basis. The sixth,
# `handover`, is in `tenure_write_basis` and `refuse_unauthored`, which is where the one judgment that spans two
# Tenures of the same write is made.
#
# Each further basis (`renewal`, `determination`, `founding`, `warrant`, ...) is defined at its constant
# below and its clause in `tenure_write_basis`. `04 §C.2` still enumerates nine and is Layer 1 text, not
# edited here; the constants below are the code's enumeration. A determination OPENS any kind some
# arrangement row disposes (`DISPOSABLE_KINDS`: `oblige`, `detain`, `ban`) and CLOSES a `detain` or `ban`
# (`RESTRAINT_KINDS`), never an `oblige`; `T-m` does not admit an owner opening or closing his own restraint.
#
# WHAT IS HERE AND WHAT IS NOT. This module owns the JUDGMENT -- which basis, if any, admits one
# Tenure change -- and the seat-authority rules the judgment composes on (ruling (3)'s revocation
# rule, ruling (4)'s purview, the conferral-basis test). `World.write` owns the OBSERVATION: it
# snapshots the tenure store around `apply()`, hands every changed Tenure here, and rolls the store
# back before raising. The split is the one `Gate`/`World.write` already had -- the gate says what
# is lawful, the store says what happened.
#
# ⚠ `loop/predicates.py` ASKS THESE SAME FUNCTIONS, AND THAT IS §8 RATHER THAN CONVENIENCE.
# `_req_revoke` asks `may_revoke` and `_req_confer` asks `may_fill` -- the precondition refuses
# (and EMITS, `§E2`) exactly what the gate would refuse (and RAISE), because both read one owner.
# A precondition with its own copy of the rule is how the two would come to disagree, and the
# disagreement would surface as the fold's unnamed gate refusal (B03.76) of an act the precondition admitted.
# =================================================================================================


class NotYours(Forbidden):
    """`04 §C.2` F3 / AX-4 clause 2: a `Tenure` was written by someone no admitted basis licenses.

    ⚠ A `Forbidden`, NOT AN `InstrumentDefect` -- AND THE OPPOSITE CHOICE FROM `NoToken`, FOR THE
    REASON `gaps.py` GIVES. `NoToken` says *you called me wrong*: a write with no token was never
    handed authority, which is a call-site bug. This says *the design forbids it*: the call was
    well-formed, the row, step and class all admitted it, and AX-4 -- *the owner is the value's ONLY
    writer* -- refuses it anyway. That is a law refusing, which is what `Forbidden` means, and a
    probe that meets it (`F2`) is reporting a finding about the design, not a bug in the probe.

    ⚠ ITS OWN CLASS, SO A TEST CAN ASSERT *WHICH* REFUSAL FIRED, on `NoToken`'s precedent: the
    falsifiers here must distinguish *the gate asked who* from every other `Forbidden` the same
    write could raise (S30, S30.2, L4, S15.3, D22)."""


# THE BASES' NAMES -- what `tenure_write_basis` returns, and what a refusal message lists. `T-m`,
# `T-o` and `T-n` are `04 §B.8`'s own names (Stage 1 `§E.1.2`); `cascade` is `04 §C.2`'s *destroy's
# cascade*; `conferral` is named for the thing that licenses it -- the seat's declared conferral
# basis -- rather than coined.
T_M = "T-m"
NAMING = "follow"             # ED-FA-0186: what a motion asks Parliament for that names who follows a ruler, where another holds the act it asks leave for
MOTION_SPENT = "motion"       # v19 MOTION: the basis of `tenure_write_basis`'s plot closure
T_O = "T-o"
# `04 §B.8`'s own name: the actorless closure of an edge whose declared `term` has matured -- MATTER's
# write, the second cause `04 §B.8`'s synthesis call licenses.
T_N = "T-n"
CASCADE = "cascade"
CONFERRAL = "conferral"
# `renewal`: a seat's seated holder, exercising that very seat,
# extending the `term` of an `oblige` edge on it -- the post paying its establishment (`04 §B.7`'s
# `upkeep`; `F.18`: *"the repair is a verb"*). Named, like `conferral`, in the ordinary word for
# the change it admits. See `may_renew` and the block in `tenure_write_basis`.
RENEWAL = "renewal"
# `handover`: a `hold` on something that is not a seat, opened in
# the same write that ended the actor's own live `hold` on it under `T-m`. Named, like `cascade`
# and `conferral`, for the thing that licenses it -- the giver's own edge, handed over -- and in
# the ordinary word for passing a thing into another's keeping. ⚠ NOT A `T-` LETTER: `T-a`..`T-o`
# are `architecture/meta/01_AXIOMS.md`'s theorem labels, of which only `T-m`/`T-n`/`T-o` are
# tenure bases, and the obvious next letter for a GIVE, `T-g`, is already that file's OBSTRUCTION.
HANDOVER = "handover"
# `determination`: a judging seat's seated holder, exercising that
# very seat, OPENING an `oblige` on it for the person a determination binds. Named, like `conferral`,
# for the thing that licenses it -- confer is to `conferral` as determine is to `determination` --
# and NOT `disposal`, the unratified proceedings design's word for the edge (`21_RECONCILIATION.md`
# C-1): read cold, *"the disposal basis"* is a licence to throw an edge away, which is the opposite of
# what it admits (`CLAUDE.md` §4's idempotence test). See `may_determine`.
DETERMINATION = "determination"
# `appeal` (v12 B24a.03, CR-59, A-39): a PURE CLOSURE of a `detain` or `ban` by a bench that is NOT the edge's object -- the seat its arrangement row names
# through `appeal_to`. Named for the thing it is, in the ordinary word (CLAUDE.md §4): *asking another authority, never the same bench, to void a
# restraint*. See `may_appeal`. The basis admits the appeal; whether the grounds are new is `19_LACUNA_verdict_ladder_and_reversal`'s (B27), not this gate's.
APPEAL = "appeal"
# `founding` (`found`): an OPENING of a `contain` edge whose SUBJECT the
# SAME write brought into existence -- `found`'s only exerciser is a newly founded Rung placed
# in its parent, but the TEST ITSELF is not Rung-typed (`born` spans every store, `world.py`'s
# existence diff): any producer minting some OTHER newborn kind with a `contain` edge is admitted the
# same way, no ruling has considered that case, and CENSUS's `person.individuated` birth
# (`loop/census.py::_individuate`, a `contain` edge only) is one such producer. Named, like `conferral`
# and `determination`, for the act it licenses (found is to founding as confer is to conferral) and in
# the ordinary word for bringing a place into being.
# CAUSATION-BOUND, the mirror of `cascade`: a Tenure lives and dies THROUGH its object
# (`holonic §15.3`), so what closes an edge through a death may also open one through a birth -- and
# nothing else. See the block in `tenure_write_basis`.
FOUNDING = "founding"
# v10 IN-61 (RS-27, Jordan 2026-10-14: *"the heir still has to claim their throne"*): AN OPENING of the
# actor's OWN `hold` on a VACANT seat whose `rosters.yaml: successions` title the actor ended under `T-m`
# in this same write -- the heir's claim (`succeed`). Named in Jordan's own word for the act. ⚠ NOT
# `Claim`, the epistemic carrier (a belief in a ledger): this is the basis that admits a write, and reads
# no ledger. CAUSATION-BOUND like `handover` (the licence is the actor's own title, ended in the same
# act), never authority-bound: no seat is exercised (`succeed` is `own`-eligible, `via` is `None`). See
# `may_claim` and the block in `tenure_write_basis`.
# ⚠ LAYER 1 DECIDES THIS TWO WAYS, AND THIS NAMES WHICH IS TAKEN (`layer-conformance` B4; the spec is not edited
# to match the code, `CLAUDE.md` §0.05): `architecture/meta/04_CODE_ARCHITECTURE.md` §B.7 (:329) lists `succeed`
# among the acts that fill a seat by its `conferral`, while §B.8 (:377) calls §C.2's pseudocode (:600-620) "the
# current, complete enumeration of every basis" and that pseudocode has one inheritance arm only, the
# determination's election arm, "any claimant" (CR-35, B10-17). (It was already short of the code before `claim`:
# `warrant`, `seizure`, `muster` and T-o's ban arm below are in neither it nor D-10a's nine.) The heir's claim is
# taken from §B.7: a seat with `conferral: inheritance` is filled by `succeed`, which needs a gate basis, so `claim`
# is that basis. The Layer 1 wording is IN-44 row 14.
CLAIM = "claim"

# THE REMIT ACT THAT MAKES A SEAT A JUDGING SEAT -- `H-32`'s swept default, and the `bench_basis` of
# every seeded `arrangements.yaml` row. ONE OWNER, read by `queries/world_q.py::judging_set`
# and by `may_determine` below, so *who sits in judgment*
# cannot mean one thing to the bench and another to the gate. A per-arrangement basis
# (`judging_set`'s `bench_basis_of(w, matter)`, not built) would narrow it HERE.
BENCH_BASIS = "determine"

# v9 SC-03a (#453 §10.4 steps 2b/3, K-55): WHAT A DETERMINATION MAY OPEN. The docket item now names
# its arrangement row, and `_eff_determine` opens the kind that row `disposes:`; an item naming none
# (every computed `open_case` -- no operand channel carries an arrangement) opens `UNDECLARED_DISPOSAL`,
# the one kind every determination opened before SC-03a, so a world with no declared arrangement
# disposes exactly as it did. ONE OWNER, two readers: the effect asks it for the undeclared case, the
# gate's `determination` clause admits an opening of any kind in `DISPOSABLE_KINDS`.
# ⚠ THE GATE CANNOT ASK WHICH ARRANGEMENT IS DOCKETED FOR THIS PARTY, and does not pretend to: the
# determination takes the matter off the docket in the same write (`may_determine`'s docket/quorum
# split, below), so *the kind the docketed row disposes* is the effect's to read, and the gate bounds
# it by *a kind some row disposes* -- derived from `arrangements.yaml`, never listed here.
UNDECLARED_DISPOSAL = "oblige"
# v11 CR-35 (B21c.02): THE KIND A ROW DISPOSES WHEN IT FILLS A SEAT -- `election` and `succession` (`arrangements.yaml`) dispose a `hold`, and
# the determination opens it on the seat the docketed petition's `terms` name (`world_q.petitioned_seat`), NEVER on the seat exercised: the
# gate's election arm (`may_elect`) is its basis. So it is NOT a member of `DISPOSABLE_KINDS`, the kinds a determination opens ON `via`:
# were it one, the clause below would admit a bench installing someone in its own seat, which no effect writes (the planted falsifier
# `test_u7_remit.py` names). `loop/effects_information.py::_determinable` admits a row disposing either.
SEAT_DISPOSAL = "hold"
# v11 CR-36 (B21c.04): THE `disposes:` A ROW DECLARES WHEN ITS DETERMINATION MINTS A DOCUMENT (`parliamentary_debate`, `council_of_state`):
# not a Tenure kind, so not a `DISPOSABLE_KINDS` member; `loop/effects_information.py::_eff_determine` mints a `resolution` into the
# determiner's hand under it, and `_determinable` admits it. The gate admits that mint as any mint (the maker's own `hold`, `T-m`).
RECORD_DISPOSAL = "Record"
# B27.02 (ARR edit 3): THE UNION OVER A BAND-MAPPED ROW'S VALUES (`arrangements.kinds_of`), so a verdict that opens `ban` at one band and `oblige` at another is admitted at both. ⚠ LAYER 1, NAMED AT THE
# SITE (`skills/layer-conformance` B4, third disposition): `04` §B.8's tenure-kind list (`[hold, contain, commit, oblige, succeed, tie, knot]`) names neither `ban` nor `detain`; the code already ships
# both as disposal kinds (the `determination` basis, `04` §C.2) and this union extends it. The spec row is behind the code; it is not edited to match (CLAUDE.md §0.05).
DISPOSABLE_KINDS = frozenset(
    {UNDECLARED_DISPOSAL} | {kind for row in ARRANGEMENTS.values() for kind in kinds_of(row)
                             if kind in TENURE_KINDS and kind != SEAT_DISPOSAL})
# The two disposals a determination makes OFF `via`, about the seat the docketed petition's `terms` name (`world_q.petition_seat`), and the
# whole set a determination may dispose of (`loop/effects_information.py::_determinable`, `_eff_open_case`).
PETITIONED_DISPOSALS = frozenset({SEAT_DISPOSAL, RECORD_DISPOSAL})
DETERMINABLE_DISPOSALS = DISPOSABLE_KINDS | PETITIONED_DISPOSALS
# `warrant` (v9 SC-03a, K-52) -- an OPENING of a `detain` on a SEAT, for a person the
# exercised seat's purview reaches, by a seated holder whose grant carries `WARRANT_ACT`. Named for
# the instrument that licenses an arrest, in the ordinary word. AUTHORITY-BOUND ON `via` AND READING
# TENURES AND `state/` READERS ONLY (K-52's resolution): the warrant RECORD itself, and which seat
# issued it (the edge's object, read through `state/attribution.py::causing_act` on the warrant's
# creating Act), are the precondition's and the effect's -- `arrest`, #453 §10.4 step 5 (IN-12) --
# because the gate never reads a Record's content (`founding`'s REJECTED reading, below).
WARRANT = "warrant"
# `detention` (B37.12, `HAP_C` edit 8, A-96/A-97) -- the holding of a man stopped trying to reach a guarded target,
# by the guard who stopped him: an OPENING of a `detain` on the seat exercised (`via`), of a person whose access draw
# THIS SAME ENCOUNTER ended in a Failure (`stopped`, handed down by the write's caller), by a man sworn to that seat
# (`is_sworn_to`: a live oath, not an imposed sentence). Not a warrant: an oath grants no `dispatch` (A-97 dropped the
# oath arm of `may_warrant`), so this basis reaches the one detain the Failure admits and nothing more.
DETENTION = "detention"
# `field_capture` (WOUNDS, decision A2 rule 3) -- an OPENING of a `detain` on a seat, owned by a person the march's own field took (`taken`, the write's
# caller's): who was beaten and failed to get away is the effect's reading of the fight it wrote, as `stopped` is the access draw's.
FIELD_CAPTURE = "field_capture"
# [ASSUMPTION; medium; Jordan to correct; revert: name another remit act here, or drop the grant
# conjunct from `may_warrant`]: `dispatch` is the act whose grant licenses a warrant. K-52 names it,
# and a seat holds a remit act iff its row names it (`engine/season/offices.yaml`), so the posts that
# carry the grant are the rows that name `dispatch`, and this basis moves with those rows.
WARRANT_ACT = "dispatch"
# `seizure` (v9 IN-12 step 6, #453 §10.4 step 6, `seize`'s Record half; v9 IN-13 the Rung
# half) -- the PURE CLOSURE of another person's live `hold` on a RECORD or a RUNG, by a seated
# holder whose grant carries `SEIZURE_ACT` and whose seat's purview reaches the dispossessed holder's
# home (a Record) or the rung itself (`may_seize`, its `place`).
# Named, in the ordinary word, for the act it licenses. AUTHORITY-BOUND ON `via` AND READING TENURES
# AND `state/` READERS ONLY (K-52): the licence -- a held warrant naming the Record -- is the
# EFFECT's (`loop/effects_information.py::_eff_seize`), because the gate never reads a Record's
# content (`founding`'s REJECTED reading, below). The actor's own opening of the hold is `T-m`, as
# any person opening a non-seat `hold` for himself; this basis admits only the closure that
# displaces the previous holder. A SEAT IS NEVER SEIZED: a `hold` on an Office is `conferral`'s and
# `T-o`'s alone, and the clause tests the object is a Record or a Rung (neither is an Office).
SEIZURE = "seizure"
# [ASSUMPTION; medium; Jordan to correct; revert: name another remit act here]: `issue` is the act
# whose grant licenses a seizure. #453 §9.1 / the `seize` row: eligibility `remit:issue`, "its grant
# carrying `issue`" -- the same remit act `requisition` and `transfer` ride, `RUNG_REMIT_ACTS`' shape.
SEIZURE_ACT = "issue"
# `muster` (v9 IN-13, #453 §10.4 step 8, K-33 + K-52, the arrival) -- a `contain`
# RE-HOME of ANOTHER person (one or more closures and exactly one opening of that person's `contain` in
# ONE write, judged across the batch as `handover` is), by a seated holder whose grant carries
# `MUSTER_ACT`, for a subject holding a live `commit` to the exercised seat's faction Proposition
# (`may_muster`). Named in the ordinary word the query it moves already uses (`world_q.mustered`), as
# K-33 chose it over `dispatch` (a remit act and a verb). AUTHORITY-BOUND ON `via` AND READING TENURES
# ONLY (K-52: the faction conjunct is a live `commit`, a Tenure the gate observes, never
# `faction_holding`, a query `state/` may not import). Nothing else: no `hold`, no other kind, no
# eviction without a destination, no second presence. Its producer is `march`'s arrival
# (`loop/effects_combat.py::_eff_march`, through `move`'s journey body `_relocate`); the marcher's
# own legs are `T-m`.
MUSTER = "muster"
# The remit act whose grant licenses a muster: `march`'s own eligibility, `remit:dispatch`, and the
# act `may_warrant` reads (`WARRANT_ACT`). A seat holds a remit act iff its row names it
# (`engine/season/offices.yaml`), so the rows that name `dispatch` gate this basis as they gate
# `warrant`. One owner of the string: it IS `WARRANT_ACT`'s value, re-named for its second reader.
# ⚠ THE VALUE IT MUST EQUAL IS `verb_table.yaml`'s `march` eligibility (`remit:dispatch`), which the
# fold admits the act on. Re-pointing `WARRANT_ACT` without re-pointing this line leaves `_fold`
# admitting the march while `_not_yet_under`'s `may_muster` filter drops every non-actor claimant:
# the field is graded on the whole army and only the commander arrives.
MUSTER_ACT = WARRANT_ACT
# `cession` (v11 CP-T04-07, B10-12, AM-C-12) -- a `hold` on a SETTLEMENT-class Rung (a
# `march_target_kinds` kind), opened for ANOTHER person or purely closed on another's, by a seated holder whose grant
# carries `CESSION_ACT`, whose exercised seat's PURVIEW reaches the place, and whose FACTION is not the receiver's
# (`may_cede`). Named in the ordinary word for the act it licenses (a place yielded on terms). AUTHORITY-BOUND ON `via`
# like `warrant` and `seizure`, READING TENURES AND `state/` READERS ONLY: `seize`'s precedent (K-52) -- what a
# Query would answer (that the seat's faction IS `holder_faction_of(place)`, that a `siege.pressed` names the place,
# that the receiver is the act that pressed it) is the EFFECT's licence (`loop/effects_information.py::_eff_surrender`),
# because `state/` may not import `queries/`. Why a basis at all, re-derived against this function's body: the
# receiver's opening is neither `T-m` (the actor is not the receiver), `handover` (nothing of the actor's own was
# released: a seeded town is held through its territory, so usually nothing closes), nor any seat basis; and the
# yielder's closure is not `seizure` (that is `SEIZURE_ACT`'s, `issue`, and a seizer's warrant), nor `T-m`.
CESSION = "cession"
# [ASSUMPTION; medium; Jordan to correct; revert: name another remit act here]: `dispatch` is the act whose grant licenses a
# cession, the row's own eligibility (`remit:dispatch`, the entry) and the act `may_warrant` and `may_muster` read. One owner
# of the string: it IS `WARRANT_ACT`'s value, re-named for a third reader.
CESSION_ACT = WARRANT_ACT
# `retention` (B21b.16, CP-T09-07 (a), AM-F-15) -- an OPENING of an `oblige` whose OBJECT is the seat exercised and whose owner is ANOTHER
# person (the man who swears), by a seated holder whose grant carries `RETAIN_ACT` (`may_retain`). Named in the ordinary word for what it licenses
# (to keep a man in one's service). AUTHORITY-BOUND ON `via` like `determination`, its nearest sibling: the same edge, the same object, the owner
# another's -- but there the licence is a bench's judgment over a person on its ground, and an IMPOSED edge; here it is the seat's offer, and the oath
# is a SWORN one (`Tenure.imposed` false, which the clause asks, so neither basis admits the other's edge). Why a basis at all, against this
# function's body: the sworn man's opening is not `T-m` (the actor is not the owner), `renewal` pushes a term and opens nothing, and
# `determination` reads the bench. WHAT THE GATE DOES NOT DECIDE is the contest (the offer WON, at a band that writes) and the person's own
# standing (a seat he holds, a live oath to it already, a ban): the fold's draw and `_eff_retain`'s, as `determination` leaves the docket.
RETENTION = "retention"
# [ASSUMPTION; medium; Jordan to correct; revert: name another remit act here]: `confer` is the act whose grant licenses a retainer -- FA §3.3 S3's
# own reading (*"a seat-holder `via` a seat granting `confer`"*), and the row's eligibility (`remit:confer`). One owner of the string, read by
# `may_retain` and named by the row.
RETAIN_ACT = "confer"
# `recruitment` (B21b.18, CP-T09-09, AM-F-17) -- an OPENING of a `commit` whose OBJECT is a PLOT, owned by ANOTHER person (the man invited), by a plotter who
# is himself committed to that plot (`may_recruit`). Named in the ordinary word for what it licenses (to enlist a man in a plot). NOT AUTHORITY-BOUND on `via`
# (`conspire` is an `own` act: a plot is a person's, and a plotter sits in no seat for it): the authority is the plot he holds and has committed to. Why a
# basis at all, against this function's body: the invited man's opening is not `T-m` (the actor is not the owner) and no seat basis reads a Proposition. WHAT THE
# GATE DOES NOT DECIDE is that the invitation was won (the fold's draw: a Failure writes nothing, so this is never asked of it) and the invited man's own
# standing (a cohort, the target himself): the fold's cell and `_eff_conspire`'s declines.
RECRUITMENT = "recruitment"
# A PLOT, as a Proposition: mood OUGHT (so `commit` to it is an ambition, `world_q.ambitions`), `subject` the target seat's holder, `predicate` `plot:<seat>`.
# One owner of the spelling, read by `may_recruit` and by `queries/world_q.py` (`plot_held`, `plot_targets`) and `_eff_conspire`.
PLOT_MOOD = "OUGHT"


def is_plot(prop: Any) -> bool:
    """Is `prop` a plot (B21b.18): an OUGHT whose predicate is `plot:<seat>`, the shape `_eff_conspire` mints."""
    return (prop is not None and str(prop.mood).upper() == PLOT_MOOD
            and str(prop.predicate).partition(":")[0] == PLOT_PREDICATE and bool(str(prop.predicate).partition(":")[2]))


def seat_hold(w: "World", actor: Optional[str], via: Optional[str]) -> Optional[Tenure]:
    """THE SEAT EXERCISED, OR NOTHING: the live `hold` by which `actor` occupies the seat `via`.

    `04 §B.8`'s T-o row: the seat's basis is *"exercised through `Act.via`, refused the instant the
    occupant is not seated"*. So `via` names a seat and this asks whether the actor SITS in it --
    a `via` naming a seat the actor does not hold exercises nothing, which is what stops `Act.via`
    being a string anyone may write. `None` for a missing actor, a missing `via`, a `via` that is
    not an office, and an actor with no live `hold` on it.

    ⚠ A `hold` AND NOTHING ELSE SEATS A PERSON. `04:353` says *"a regent has the seat's purview"*, and
    a regent is the HOLDER OF A SECOND SEAT (B21b.25, IN-48): delegation is `04:354`'s `establish` ->
    `confer` -> `revoke`, a seat over the domain conferred while the principal keeps his own, ended by its
    term (T-n), the regent's `release` (T-m) or a `revoke` under `revocation: same_rung_same_faction`
    (`seated_on_the_same_rung`). No relation other than a `hold` makes a person a seat's regent (`oblige`,
    `04 §B.7` call 2's council membership, seats nobody; ⚠ SINCE v9 IN-40 a live, non-imposed `oblige` to a
    seat IS read, by `purview_reaches`' oblige clause, as vassalage, not as a seat). The "puppet ruler"
    (a title seat whose remit was conferred elsewhere) is the same route composed: a partial `revoke` (`keeps: []`)
    then a `confer` -- `test_in48_delegation.py::test_a_puppet_duke_keeps_his_title_seat_while_a_governor_holds_its_remit`.
    Returned as the Tenure, not the Office, because `_eligible`'s remit branch reads the GRANT the
    holder has (`Tenure.granted_acts`, the `13e` snapshot), not the office's live remit."""
    if not actor or not via or via not in w.offices:
        return None
    for t in edges_of(w, "hold", actor):
        if t.object == via and t.live:
            return t
    return None


def _seat_grants(w: "World", actor: Optional[str], via: Optional[str], act: str) -> bool:
    """`actor` SITS in `via` (`seat_hold`) AND the hold's GRANT snapshot (`Tenure.granted_acts`, `13e` --
    never the office's live field) carries `act`: the first two conjuncts every remit-act basis
    (`may_determine`, `may_warrant`, `may_seize`, `may_muster`, `may_cede`) opens with -- AND `actor` is
    not in custody (B21.11, A-23: a holder detained acts through no seat; *custody suspends, it does
    not vacate*, so `seat_hold` is untouched and the `hold` stays live for the day he is pardoned).
    The custody read is `carriers.in_custody`, the live `detain` the actor owns (`world_q.restrained(w, actor,
    DETAIN_KIND)` answers for a Query, over every Tenure including an unowned one; `state/` may not import a Query,
    `04` §A.2). Its mirror on the person side is `decision/options.py::seat_of`, so a candidate is not formed on a
    seat this refuses."""
    t = seat_hold(w, actor, via)
    if t is None or act not in t.granted_acts:
        return False
    if (ruler := keeps_for(w, t)) is not None and ruler in w.persons and not in_custody(w.persons[ruler].tenures):      # whoever they ruled for is free, and rules again
        return False
    holder = w.persons.get(actor)
    return holder is None or not in_custody(holder.tenures)


def seat_faction(w: "World", via: Optional[str], besides: Optional[Tenure] = None) -> Optional[str]:
    """THE HOUSE BEHIND THE SEAT `via`, as its faction Proposition's id, or `None` for a `via` that is no office or a seat of no faction (Jordan, ED-IN-0652: there is no post without a faction behind it). The one reader
    of it in the world. A town's lord is of the house that holds the land NOW (`_land_house`), so the post goes with the land; a post of the realm, which Parliament alone empties, is of the house whose share it is
    (`_realm_house`; ED-IN-0608, ED-IN-0612); every other is of the faction written on its row, whatever happens. `besides` is a hold this very write opens, which the gate asks about after it is made.
    ⚠ WHAT A PERSON TAKES A POST'S HOUSE TO BE is still the row's (`person_q.SEATS_OF_FACTION`), so nobody yet learns that a taken town's lord is another house's man."""
    office = w.offices.get(via)
    if office is None or not office.faction:
        return None
    if lord_seat(w, office):
        return _land_house(w, office)
    return _realm_house(w, office, besides) if office.revocation == COUNTED_BASIS else faction_prop_id(office.faction)


def _headed(objects) -> list:
    """The houses whose head seat is among `objects`; a cause (the Church, the Restoration) is no house that rules land."""
    return [faction_prop_id(f) for f, seat in HEAD_SEAT.items() if seat in objects and f not in CAUSE_FACTIONS]


def _land_house(w: "World", office: Office) -> str:
    """WHICH HOUSE HOLDS A LORD'S TOWN: the one its ruler heads, whatever else they are sworn to; else, of an officer who holds it, the one they are of (`_land_holder`). A ruler dead and not yet followed: the house they
    headed. The row's where nobody has held it."""
    written = faction_prop_id(office.faction)
    held = next((t for t in edges_to(w, "hold", office.rung) if t.live and not is_stand_in(t.subject)), None)
    dead = last_dead_holder(w, office.rung) if held is None and w.estates else None
    headed = _headed({t.object for t in edges_of(w, "hold", held.subject) if t.live} if held is not None else w.estates[dead]["objects"] if dead is not None else ())
    if headed:
        return written if written in headed else headed[0]
    return held is not None and _land_holder is not None and _land_holder(w, office.rung) or written


def _realm_house(w: "World", office: Office, besides: Optional[Tenure] = None) -> str:
    """WHOSE SHARE A POST OF THE REALM IS: while somebody of a house that rules land holds it, that house's; else the house furthest short of its share, the posts shared by the towns' lands each holds now, the largest
    remainders first. So a share moves with the land, as posts fall empty, and nobody is dismissed for it. [ASSUMPTION; Jordan to correct: the rounding, and that ties go to who holds more land. ED-IN-0608 says owned:
    read title here once the world records it, ED-SE-0114]"""
    lands: dict = {}
    for o in w.offices.values():
        if lord_seat(w, o):
            house = _land_house(w, o)
            lands[house] = lands.get(house, 0) + 1
    if not lands:
        return faction_prop_id(office.faction)
    posts = [o.id for o in w.offices.values() if o.revocation == COUNTED_BASIS]
    held: dict = {}
    for t in (t for post in posts for t in edges_to(w, "hold", post)):
        if t is not besides and t.live and t.subject in w.persons and not is_stand_in(t.subject):
            own = w.persons[t.subject].tenures
            house = next((h for h in (*_headed({x.object for x in own if x.kind == "hold" and x.live}), *(x.object for x in own if x.kind == "commit" and x.live)) if h in lands), None)
            if house is not None:
                if t.object == office.id:
                    return house
                held[house] = held.get(house, 0) + 1
    exact = {h: len(posts) * n / sum(lands.values()) for h, n in lands.items()}
    share = {h: int(x) for h, x in exact.items()}
    for h in sorted(exact, key=lambda h: (share[h] - exact[h], -lands[h], h))[:len(posts) - sum(share.values())]:
        share[h] += 1
    return min(lands, key=lambda h: (held.get(h, 0) - share[h], -lands[h], h))


def purview_reaches(w: "World", seat: Office, rung: Optional[str]) -> bool:
    """`ED-IN-0256` RULING (4), PURVIEW -- *"owner of highest rung in chain of ownership, eg
    territory is owned by Duke if it's within boundaries of duchy"* -- ASKED OF THE SEAT, per
    `04:332`: *"purview is asked of the seat exercised, not the actor ... every purview walk uses
    `via.scope`"*.

    True when `rung` is the seat's own rung or lies inside it -- `descendants(w, seat.rung)`, the
    walk the plan names for this ruling (part 2 `18a`, r2 `05:450-451`) -- or, since v9 IN-40, when a
    seat sworn to this one brings it (the oblige clause, below); True ONLY for those two. `Office.rung` IS `via.scope`:
    `04 §B.7`'s `scope? (null = a cluster)` is the field this tree spells `rung: Optional[str]`, with
    the same null. `Office.scope_rung` is a DIFFERENT field, from a DIFFERENT purview question (a
    bench's, `judging_set`'s `H-32` containment test).

    ⚠ THE READING OF "HIGHEST", STATED BECAUSE THE RULING ADMITS TWO. (a) ADOPTED: every seat on
    the chain above a rung has purview over it -- the Duke over a territory in his duchy, and the
    King over it too, the King being the owner of the HIGHEST rung in that chain. (b) REJECTED:
    ONLY the single highest owner has purview. The ruling's own example refutes (b): it names the
    DUKE as owning a territory inside his duchy, and in any realm a duchy is not the highest rung.
    A walk that returned only the top would make the example false.

    ⚠ REFLEXIVE ON THE RUNG. A seat reaches its own rung -- `descendants` is PROPER, so without the
    first disjunct a Duke would not reach the chancellor seated beside him at the duchy (r2 `03`
    §A.6 measured the one-rung difference). EXCLUSIVE ON THE SEAT is not decided here: that is a
    property of what is being done (`may_fill` refuses `via == the seat filled`), not of purview.

    ⚠ A SEAT WITH NO RUNG REACHES NOTHING BY ITS OWN GROUND, and a rung of `None` is reached by
    nothing. The cluster seat (`Office.rung is None`, S6.2) has no ground, so by rung containment it
    has purview nowhere -- a CONTENT fact about such a seat, not a permission failure. (The oblige
    clause below is the one way such a seat reaches anything: by a sworn holder's ground, not its
    own.) The `if rung is None: return False` branch is the TARGET half: a rungless (cluster) seat
    has no ground, so no seat's purview reaches it and no `confer` fills it; it is filled only when
    its owner gives it a rung (H-142, decided (a), ladder step 4).
    ⚠ AND IT DOES NOT ASK DIRECTION UPWARD: a Duke has no purview over the realm above him.
    Upward reach is petition, never purview.

    ⚠ THE OBLIGE CLAUSE (v9 IN-40, `H-101` -- vassalage across factions, #453 §7.2). A seat ALSO
    reaches the ground of every seat whose holder owes IT a live `oblige` (`sworn_to`, below): that
    held seat's rung and its descendants, exactly the first disjunct asked of the sworn holder's
    seat. NO STORED PARENT: `H-101`'s cite rejects one (*a static parent field would freeze the
    pre-detachment state as permanent*), so "under" is read off an edge the SUBORDINATE owns -- the
    swearer's own `oblige : Person -> Office`. It is still not upward: the edge is the vassal's act,
    read DOWNWARD from the seat sworn to; the swearer's own seat gains nothing over the seat he swore
    to, and a seat nobody has sworn to reaches nothing new. A DETACHMENT is the edge ceasing to be
    live -- the swearer's `release`, or its `term` maturing at MATTER unrenewed (#453 `:1389-1391`)
    -- after which the same question answers no, with nothing else written: the Ehrenwall Split.
      * ONE EDGE DEEP [ASSUMPTION; medium; Jordan to correct; revert: recurse through
        `purview_reaches` of each held seat instead of `_ground_reaches`]. A vassal's own sworn
        vassals are NOT reached through him: the vassal's vassal swore to the vassal's seat, not to
        this one, and the edge is the swearer's act -- "the vassal of my vassal is not my vassal".
        What the vassal's ground CONTAINS is reached (the first disjunct, asked of his seat), so a
        sworn Grandmaster's commanderies inside his rung are reached; a lord who swore to the
        Grandmaster from ground outside it is not. Non-recursive, so a cycle of mutual `oblige`s
        terminates by construction.
      * ANY HELD SEAT OF THE SWEARER (a live `hold` on an Office), not only one: the edge is sworn
        by the PERSON (#453 `:2076`, *"the Grandmaster forswore the King"*), and his seats are
        what he brings. A swearer who holds no seat brings no ground -- an establishment member
        or a council member who holds nothing extends no purview.
      * AN IMPOSED OBLIGE IS NOT AN OATH. A determination with no declared arrangement opens an
        `oblige` on the judging seat for the convict (`_disposal`); that edge carries payload
        `DETERMINED_BY` (`Tenure.imposed`) and is SKIPPED here, or the bench would gain purview over the ground of every
        man it sentences. `sworn_to` still lists it (`establishment_of` is the persons bound, sworn
        or sentenced); only this clause tells the two apart. A sworn edge (`_swear`, a populated
        oblige) carries no payload and counts.
      * AN OBEDIENCE IS NOT AN OATH EITHER (B28.03, S1-B §2). A won `comply` opens an `oblige` on the seat that issued the writ, carrying
        payload `OBEYED_WRIT` (`Tenure.obeyed`); `sworn_seats` skips it as it skips a sentence."""
    if rung is None:
        return False
    if _ground_reaches(w, seat, rung):
        return True
    return any(_ground_reaches(w, s, rung) for s in sworn_seats(w, seat))


def purview_of(w: "World", seat: Office) -> set:
    """THE SET FORM OF `purview_reaches` (B21b.21, CR-09 with `H-101`): every rung the predicate admits for `seat`, read by the SAME
    two disjuncts -- the seat's own ground (`_ground`) UNION the ground of each seat a sworn holder brings (`sworn_seats`, the oblige
    clause's walk, one edge deep, an imposed `oblige` skipped). So `rung in purview_of(w, seat) == purview_reaches(w, seat, rung)` for
    every rung, and the predicate and the set read one rule (`test_in40_oblige_purview.py` pins the equality over every rung of a
    hand-built world). `queries/world_q.py::own_purview` (`reach`'s limb 4, `attention_key` tier 1) reads this; the interactions log reads it too. Includes the CLAUSE'S OVER-REACH exactly as the predicate does
    (`H-101` cite: a high seat's holder sworn to a low seat hands it his whole subtree)."""
    out = _ground(w, seat)
    for s in sworn_seats(w, seat):
        out |= _ground(w, s)
    return out


def sworn_seats(w: "World", seat: Office) -> list:
    """THE OBLIGE CLAUSE'S WALK, ONCE (B21b.21): the Offices held -- a live `hold` on an Office -- by every holder of a live,
    NON-IMPOSED `oblige` to `seat` (`sworn_to`; `Tenure.imposed` is a sentence, no oath), in `w.tenures` order. Its two readers are
    `purview_reaches` (the predicate) and `purview_of` (the set form). The swearers are collected first so `w.tenures` is walked once for
    their seats, not once per sworn edge. Not recursive: a sworn seat's own swearers are not reached through it ("the vassal of my vassal
    is not my vassal", `purview_reaches`' ONE EDGE DEEP). B28.03 (S1-B §2): an OBEDIENCE (`Tenure.obeyed`, the `oblige` a won `comply` opens to the issuing seat)
    is skipped exactly as a sentence is: an obedience is not an oath, and obeying an order must not hand the seat the complier's ground."""
    swearers = {t.subject for t in sworn_to(w, seat.id) if t.sworn}
    if not swearers:
        return []
    return [w.offices[h.object] for h in edges_all(w, "hold")
            if h.live and h.subject in swearers and h.object in w.offices]


def _ground(w: "World", seat: Office) -> set:
    """THE CONTAINMENT DISJUNCT AS A SET: `seat`'s own rung and its `descendants`; empty for a rungless seat. `_ground_reaches` is
    membership in it, asked without building the set."""
    if seat.rung is None:
        return set()
    return {seat.rung, *descendants(w, seat.rung)}


def _ground_reaches(w: "World", seat: Office, rung: str) -> bool:
    """THE CONTAINMENT DISJUNCT, ONCE: `rung` is `seat`'s own rung or one of its `descendants`. A
    rungless seat has no ground. `purview_reaches` asks it of the seat exercised and, under the oblige
    clause, of each seat a sworn holder holds -- never recursively."""
    if seat.rung is None:
        return False
    return rung == seat.rung or rung in descendants(w, seat.rung)


def sworn_to(w: "World", seat_id: Optional[str]) -> list:
    """THE LIVE `oblige` EDGES SWORN TO A SEAT -- every live `oblige` Tenure whose OBJECT is `seat_id`,
    in `w.tenures` order. ONE WALK, TWO READERS: `purview_reaches`' oblige clause (v9 IN-40) and
    `queries/world_q.py::establishment_of` (the persons obliged to a seat), which composes on it. It
    lives here, not in `queries/`, because the gate asks it and `state/` may not import `queries/`
    (`ancestry`, in `state/containment.py`, is the precedent); `world_q`
    re-exports it as its Query. `[]` for an unknown seat or `None`."""
    if seat_id is None:
        return []
    return [t for t in edges_to(w, "oblige", seat_id) if t.live]


def is_sworn_to(w: "World", person: Optional[str], seat_id: Optional[str]) -> bool:
    """Does `person` own a live `oblige` to the seat -- one of `sworn_to`'s edges? The one spelling of that membership test, asked by
    `may_muster` and `commands_a_seated`."""
    return any(t.subject == person and t.sworn for t in sworn_to(w, seat_id))     # `Tenure.sworn`: an IMPOSED oblige (a sentence) is no oath, nor (B28.03) an obedience to a writ


def seated_on_the_rung_above(w: "World", seat: Office, off: Office) -> bool:
    """`ED-IN-0256` ruling (3), verbatim: *"rung above of same faction"* -- WHO MAY STRIP A SEAT.

    ⚠ ASKED OF THE SEAT EXERCISED, NOT THE ACTOR: `04:332` says purview is asked of the seat
    exercised, and `04 §B.8` says T-o is *"the Seat's `revocation` basis, exercised through
    `Act.via`"* -- so this asks of ONE seat, the one the act names: is `seat` on the rung directly
    above `off`'s rung (`parent_of`, the one owner of the containment edge), in `off`'s faction.
    Whether the actor SITS in that seat is `seat_hold`'s question, asked by `may_revoke` before this
    is. Lives here, not in `loop/predicates.py`, because the gate's T-o clause evaluates it and the
    gate may not import the loop.

    ⚠ THE RULE: GENERAL over every seat and every depth -- no post is read; the one rung kind named is `province`, stepped over while nobody sits over it (ED-SE-0112);
    the rung above means the PARENT, not any ancestor, so a King does not reach past an empty duchy
    to a Lord (`test_13d_i_an_empty_parent_refuses_even_a_same_faction_grandparent` pins it); a
    rungless seat has no rung above it, so NOBODY may strip it, nor may a rungless seat strip
    anyone; a seat on a TOP rung is strippable by nobody. Two readings are REJECTED: LAND (`in_holdings` -- who owns the parent rung) and THE NEAREST SAME-FACTION SEAT
    ABOVE (a walk, which is ruling (4)'s verb, `purview_reaches`, not ruling (3)'s)."""
    # the houses behind the two seats (`seat_faction`), not the words on their rows: a town's lord goes with the land (ED-IN-0652)
    return seated_on_the_rung_above_structure(w, seat, off) and seat_faction(w, seat.id) == seat_faction(w, off.id)


def seated_on_the_rung_above_structure(w: "World", seat: Office, off: Office) -> bool:
    """THE STRUCTURAL CONJUNCT BOTH REVOCATION BASES SHARE, ONCE: `seat` is on the rung DIRECTLY above
    `off`'s rung (`parent_of`). A rungless seat has no rung above it; a seat on a top rung has none."""
    return seat_on_parent_of(w, seat, off.rung)


def seat_on_parent_of(w: "World", seat: Office, rung: Optional[str]) -> bool:
    """`seated_on_the_rung_above_structure`'s body over a bare rung id (v11 CR-25), so a founding asks the
    SAME conjunct of a rung no office stands on yet (`queries/world_q.py::founds_over`, conjunct (iv)) and
    the rule stays in one place. Unchanged in behaviour for every caller of the Office form."""
    if rung is None or rung not in w.rungs or seat.rung is None:
        return False
    above = parent_of(w, rung)
    if above is not None and w.rungs[above].kind == "province" and not any(o.rung == above and held_by_name(w, i) for i, o in w.offices.items()):
        above = parent_of(w, above)          # ED-SE-0112: a province with nobody sitting over it is stepped over, so a duke still dismisses his lords
    return above is not None and seat.rung == above


# The write gate's T-o clause evaluates the `rung_above_in_holdings` basis below and the gate may not
# import the loop -- `seated_on_the_rung_above`'s own reason for living here. `predicates` re-exports it.
def in_holdings(w: "World", actor: str, rung: Optional[str]) -> bool:
    """Is this rung one of the actor's HOLDINGS? A `hold` Tenure whose object is a RUNG.

    ⚠ HOLDINGS ARE NOT GOVERNING AUTHORITY, AND JORDAN RULED THE DIFFERENCE OPERATIONAL:
    *"King/Queen cannot revoke title of Duke/Duchess if they do not have duchy is in their
    holdings. King/Queen can revoke title of Duke/Duchess if the duchy is one of their
    holdings."* So a king with governing authority over the whole realm still cannot unmake a
    duke whose duchy he does not hold — which is the same ruling as *"they do not necessarily
    have all territories/provinces/duchies in their holdings"*, made mechanical.

    ⚠ NO NEW TENURE KIND, AND NOT EVEN A NEW OBJECT CLASS. `hold` is already polymorphic over an
    office and over a Record (§13), and a `hold` WHOSE OBJECT IS A RUNG is a shape the tree already
    uses (probe `F2` writes one holding the settlement `S`; `test_r8_4_document_key_reaches_a_non_author_through_a_store`
    holds the hearth `Hh`), so `tenure_kinds` does not move (§8). It does not bound the READERS:
    `_ch_document_key` makes a landholder a witness of every Event that changed their rung (`H-92`). (`decision/budget.py::budget` counted
    every live `hold` as an office until B43.01; no hold buys a scene now.)

    ⚠ `_req_revoke` DOES NOT CALL THIS. Revocation is `ED-IN-0256` ruling (3), *"rung above of same
    faction"* (`seated_on_the_rung_above`, below), which is neither holdings nor purview. The
    `hold`-on-a-rung relation is live, and `ED-IN-0256` ruling (4) defines purview as *"owner of
    highest rung in chain of ownership"* -- an ownership walk, `state/gate.py::purview_reaches`,
    asked of the seat an act exercises (`Act.via`) and not of anything the actor holds, this relation
    included."""
    if rung is None or rung not in w.rungs:
        return False
    land = parent_of(w, rung)
    place = (rung, land) if town_lands().get(land) == rung else (rung,)          # ED-SE-0112: whoever holds a town's land holds the town
    return any(t.object in place and t.live for t in edges_of(w, "hold", actor))


def holdings_of(w: "World", actor: Optional[str]) -> tuple:
    """THE ACTOR'S HOLDINGS, sorted by id: every rung a live `hold` Tenure of his names (the holds themselves: `in_holdings`
    also counts a town under a held land). Over `w.tenures`, the aggregate, so an edge not yet re-homed onto its subject is still his.
    `in_holdings` asks one rung of the same relation and stops at the first match; `queries/world_q.py::kit_of` and
    `holdings_to_found` read the set."""
    return tuple(sorted({t.object for t in edges_of(w, "hold", actor) if t.live and t.object in w.rungs}))


# THE REVOCATION BASES, DISPATCHED BY VALUE -- `H-109`'s shape: *"two VALUES of a seat's declared
# `revocation` basis instead of two code paths"*. The members are DATA (`rosters.yaml:
# revocation_bases`); the rule each names is BEHAVIOUR and lives here, the `fan_out_modes` split.
# `predicates` imports it.
def seated_on_the_rung_above_in_holdings(w: "World", actor: Optional[str], seat: Office,
                                          off: Office) -> bool:
    """Jordan, 2026-10-12: *"it's basically a flag as to whether that office is in the holdings of the
    monarch"*; *"if a duchy is a holding for a monarch, then it is subservient and the title/office can
    be stripped"*; *"if a duchy is not a holding for a monarch, then the Duke/Duchess is the highest
    authority and would need to resign/strip themselves of office/title"*; *"so it's not ONLY based on
    hierarchy of rungs, but also where it is placed in holdings"*.

    TWO CONJUNCTS: `seat` is on the rung DIRECTLY above `off`'s rung (the structure ruling (3) reads,
    `parent_of`), AND `off`'s rung is one of the ACTOR'S HOLDINGS (`in_holdings`: a live `hold` Tenure
    the actor owns, whose object is that rung). Neither is enough alone: a King who holds a rung two
    below him is not on the rung above it, and a seat on the rung above a rung its holder does not
    hold is the highest authority of nothing here. THE FACTION CLAUSE IS NOT ASKED --
    [ASSUMPTION; medium; Jordan to correct; revert: add `seat.faction == off.faction` below]: a
    subservient duchy's Duke may be of another faction than the monarch who holds the duchy, and the
    ruling says a holding's title *can be stripped* without that condition. Not ruled either way."""
    if not seated_on_the_rung_above_structure(w, seat, off):
        return False
    return in_holdings(w, actor, off.rung)


def seated_on_the_same_rung(w: "World", seat: Office, off: Office) -> bool:
    """THE `same_rung_same_faction` BASIS (B21b.25, IN-48's early dismissal of a regent): is `seat` ANOTHER seat on `off`'s OWN rung, of its faction?
    Asked of the seat exercised, as `seated_on_the_rung_above` is, and `may_revoke` has already asked that the actor SITS in it.

    A regency is a seat conferred over a domain on the SAME rung as the title seat (`01_AXIOMS.md` §E.2.2), so neither shipped rule can end it
    early: both read the PARENT rung, and the top rung has none. STRUCTURAL, as ruling (3) is: no purview walk, no holdings, no rank. The faction
    clause is kept. `seat.id != off.id` makes it exclusive on the seat, as `may_fill` is: a holder stripping his own seat is `release` (T-m), not this.

    ⚠ WHO IT LICENSES IS EVERY OTHER SEAT ON THE RUNG, of the faction, whose grant carries `revoke` (that is `revoke`'s eligibility, not this rule's) --
    the principal's seat is one, not the only one, and no lighter rule can name the CONFERRING seat (`Tenure.conferrer` is not a field). It is
    SYMMETRIC: a principal's seat declaring this value is as strippable by its regent as the regent's by him. Only a seat that DECLARES it reaches it:
    the four cardinals and the senior inquisitor (v19 MOTION, A-35), whose peers hold no `revoke`."""
    return (seat.rung is not None and seat.rung == off.rung and seat.faction == off.faction and seat.id != off.id)


COUNTED_BASIS = "parliament"
REVOCATION_RULES = {"rung_above_same_faction": lambda w, actor, seat, off: seated_on_the_rung_above(w, seat, off) or lord_seat(w, off) and in_holdings(w, actor, off.rung) and seat_faction(w, off.id) != faction_prop_id(off.faction),      # ED-IN-0652: and whoever holds land another house lost, its lord: no seat of theirs stands over it
                    "rung_above_in_holdings": seated_on_the_rung_above_in_holdings,
                    "same_rung_same_faction": lambda w, actor, seat, off: seated_on_the_same_rung(w, seat, off),
                    # v11 CR-37 (B21c.05) step 3: the revoking seat belongs to a body named in `rosters.yaml: concurring_bodies` (the Holy
                    # See). STRUCTURAL, as ruling (3) is; the motion half is the record conjunct (`CONCURRED_BASES`, below), not here.
                    "joint_concurrence": lambda w, actor, seat, off: seat.body in CONCURRING_BODIES,
                    # B23.02 (A-58, C3-L7): the actor holds the rung the seat is anchored on -- `seated_on_the_rung_above_in_holdings`'s second
                    # conjunct alone, because a seizer holds no seat above a seized territory.
                    "holder_of_rung": lambda w, actor, seat, off: in_holdings(w, actor, off.rung),
                    # v19 PARLIAMENT: a post of the realm is emptied by a count (`tenure_write_basis`'s `motion` clause) and stripped by no seat.
                    COUNTED_BASIS: lambda w, actor, seat, off: False,
                    "head_of_the_house": lambda w, actor, seat, off: seat.id == HEAD_SEAT.get(off.faction)}      # the head of the post's own house, wherever the post stands
# v11 CR-37 (B21c.05) step 4: THE REVOCATION BASES WHOSE `revoke` NEEDS A CARRIED MOTION -- admitted only where the revoking actor holds a
# live `resolution` naming the seat and its current holder, made by a determination through a seat other than `via`
# (`queries/world_q.py::confirming_resolutions`, CR-36's reader, asked by `_req_revoke` and again by `_eff_revoke`). The gate reads Tenures
# and never a Record's content (K-52), so the conjunct is the precondition's and the effect's. Keyed by basis, `CONFIRMED_BASES`' shape.
CONCURRED_BASES = frozenset({"joint_concurrence"})
PARLIAMENT_BASES = CONCURRED_BASES | {COUNTED_BASIS}      # v19 PARLIAMENT: the seats it counts on: the throne, which the Church must agree to empty, and the posts of the realm
if not CONCURRED_BASES <= set(REVOCATION_BASES):
    raise Unspecified(
        f"concurred revocation bases {sorted(CONCURRED_BASES)} are not all `revocation_bases` members", "state/gate.py -- CONCURRED_BASES",
        needs="name only rostered revocation bases", law="v11 CR-37 -- a conjunct keyed on a basis no seat can declare reaches nothing")
# ⚠ REFUSED AT IMPORT, NOT IN THE FOLD. A member with no rule, or a rule for no member, is drift
# between data and code; raised from inside `_req_revoke` it would escape the fold (the `13f`
# lesson), and dispatched by fall-through it would run a new basis as some other one.
if set(REVOCATION_RULES) != set(REVOCATION_BASES):
    raise Unspecified(
        f"revocation bases {sorted(REVOCATION_BASES)} and revocation rules "
        f"{sorted(REVOCATION_RULES)} disagree", "rosters.yaml -- revocation_bases",
        needs="give every rostered basis its rule in `state/gate.py::REVOCATION_RULES`, "
              "and every rule a rostered basis",
        law="`04 §B.13` ID-12 -- a declared row that reaches no code is the defect the loader's "
            "cross-validation exists to catch; ED-IN-0256 (3) is the one rule ruled")


# v9 IN-31 (H-100): WHAT A REVOCATION COSTS THE MAN REVOKED, BY THE SEAT'S PROVENANCE -- the one owner.
# A `hold`'s provenance is its SEAT's declared conferral basis (`Office.conferral`, `rosters.yaml:
# conferral_bases`, ED-IN-0256 (2)), read at revoke time: no act changes it on a live seat
# (`_req_establish` refuses a re-founding that does), so the read equals a stamp taken at seating.
# ⚠ IT IS THE SEAT'S BASIS, NOT THE ROUTE BY WHICH THIS MAN CAME TO SIT (`confer` fills `appointed`, `elected` and
# `annex`; the heir's `succeed` fills `inheritance`, v10 IN-61).
# The value is the restraint kind `revoke` opens on him, owned by him and objected on the revoking
# seat (`Act.via`), or `None` for nothing. JORDAN, 2026-10-21 (B-Q, answering the IN-31 design's A1
# box, *"Design's answer"*): an `appointed` seat revoked -> a PERMANENT `ban` (SC-03a's restraint; it
# carries no term; the code admits a pardon, `_eff_pardon` closing it through the dismissing seat, and otherwise his death ends it: "PERMANENT" is
# Jordan's word, left as his); `elected`, `annex` and `None`
# -> nothing; and a `confer` that displaces an incumbent costs nothing (`_eff_confer` reads no row
# here). Python and not a YAML column, `REVOCATION_RULES`' precedent: the roster names the basis, the
# rule is behaviour. READERS ASK IT IN PLACE (`revocation_disposal`, `has_revocation_disposal`, or
# this module's attribute), never through a `from`-import of the dict, so an in-place mutation reaches
# every reader. `None` IS A VALUE (a seat declaring no ruled way of being filled -- Hafenmark's is
# strippable, Jordan 2026-10-12), not "unreadable" [ASSUMPTION; medium; Jordan to correct; revert:
# drop the `None` key, so a `None` revocation refuses -- which overwrites the Hafenmark ruling].
# v10 IN-61 (RS-27): `inheritance` -> nothing. An inherited seat is revoked by nobody today (`off_king`'s
# `revocation` is `null`); were one revocable, the deposed heir is not banned from a seat he never held
# by appointment [ASSUMPTION; medium; Jordan to correct; revert: drop the key -- the import check then
# refuses `inheritance` until it has one].
#
# v11 CR-36 (B21c.04): `nominated` -> a `ban`, as `appointed`: a confirmed nominee is an appointee
# [ASSUMPTION; medium; Jordan to correct; revert: None].
REVOCATION_DISPOSAL = {"appointed": BAN_KIND, "elected": None, "annex": None, "inheritance": None,
                       "nominated": BAN_KIND, None: None}


def check_revocation_disposal() -> None:
    """REFUSED AT IMPORT, `REVOCATION_RULES`' shape: the mapping must be TOTAL over `CONFERRAL_BASES`
    plus `None` (a fourth basis cannot land without an outcome; `conferral_bases` is `open: false`),
    and every value a restraint kind or `None`. Callable again so a test can observe it refuse."""
    want = set(CONFERRAL_BASES) | {None}
    if set(REVOCATION_DISPOSAL) != want:
        raise Unspecified(
            f"revocation disposals {sorted(map(str, REVOCATION_DISPOSAL))} and conferral bases "
            f"{sorted(map(str, want))} disagree", "rosters.yaml -- conferral_bases",
            needs="give every rostered conferral basis, and `None`, its revocation disposal in "
                  "`state/gate.py::REVOCATION_DISPOSAL`, and no other key",
            law="`04 §B.13` ID-12 -- a declared row that reaches no code is the defect the loader's "
                "cross-validation exists to catch; v9 IN-31 (H-100)")
    bad = {k: v for k, v in REVOCATION_DISPOSAL.items() if v is not None and v != BAN_KIND}
    if bad:
        raise Unspecified(
            f"revocation disposals {bad!r} name no restraint `_eff_revoke` opens (only {BAN_KIND!r})",
            "state/gate.py -- REVOCATION_DISPOSAL",
            needs=f"a revocation disposes {BAN_KIND!r} (the one restraint `_eff_revoke` and the `revoked` "
                  "licence implement) or nothing (`None`); `detain` would load and do nothing",
            law="v9 IN-31 (H-100) -- what a revocation opens on the man revoked is a restraint he "
                "cannot release himself, or nothing")


check_revocation_disposal()


# v10 IN-61 (RS-27; the second decision round's item 3 (a), `-05` §1b): WHICH GATE BASIS MAY OPEN A
# `hold` ON A SEAT OF EACH CONFERRAL BASIS -- the one owner. KEYED BY GATE BASIS, NEVER BY VERB:
# `tenure_write_basis` receives no verb, and `may_fill` is the conferral basis every seat-hold-opening act
# passes, so the narrowing is asked where the basis is judged and every precondition that asks `may_fill`
# (`_req_confer`, `_req_establish`, `world_q.vacancies`) inherits it. THE FIRST NARROWING ONLY:
# `inheritance` opens by the claim basis alone and is refused to `conferral` (so no seat confers a
# throne); `appointed` and `annex` keep `conferral`; `elected` keeps `conferral` until CR-35 (B10-17)
# narrows it to the determination's election arm. `None` IS A KEY, `REVOCATION_DISPOSAL`'s shape: a
# seat declaring no basis is filled by NOTHING (the empty set; `has_conferral_basis` refuses it too), so
# the mapping is total over every value `Office.conferral` can hold. READERS ASK IT IN PLACE
# (`filled_by`, or this module's attribute), `REVOCATION_DISPOSAL`'s rule, so an in-place mutation
# reaches every reader [ASSUMPTION; medium; Jordan to correct; revert: no `FILLED_BY` (every basis
# passes `confer`); the claim opens the throne only].
# v11 CR-35 (B21c.02): `elected` and `inheritance` GAIN THE DETERMINATION'S ELECTION ARM (`determination`, `may_elect`): an elected seat
# is filled by its faction's bench, and a vacant throne by a bench ruling between claimants (the contested succession). `elected` KEEPS
# `conferral` here: dropping it is CR-35 (8)'s measured narrowing (B21c.03), not this item's. [ASSUMPTION; medium; Jordan to correct;
# revert: drop `DETERMINATION` from both -- no seat is filled by a bench.] `has_filler` and `check_successions` do not count the arm: an
# electorate may be empty (a seat whose faction holds no other judging seat stays vacant once vacated), and no computed docket item names
# an election (REACH 0), so neither the found-a-seat precondition nor the import check moves on it.
# v11 CR-36 (B21c.04): `nominated` IS FILLED BY THE CONFERRAL BASIS -- the confirming seat's `confer`. The gate reads Tenures and never a
# Record's content (K-52), so the confirmation (a held `resolution` naming seat and conferee, made through another seat) is the
# precondition's and the effect's (`queries/world_q.py::confirming_resolutions`), not a conjunct here.
FILLED_BY = {"appointed": frozenset({CONFERRAL}), "elected": frozenset({CONFERRAL, DETERMINATION}),
             "annex": frozenset({CONFERRAL}), "inheritance": frozenset({CLAIM, DETERMINATION}),
             "nominated": frozenset({CONFERRAL}), None: frozenset()}
# v11 CR-36 (B21c.04): THE CONFERRAL BASES WHOSE `confer` IS A CONFIRMATION -- admitted only on a `resolution` the confirming actor holds
# (`queries/world_q.py::confirming_resolutions`, asked by `_req_confer` and again by `_eff_confer`). Keyed by basis, `_ELECTION_SKIPS_FACTION`'s
# shape; refused at import by `check_filled_by` unless every member is a rostered basis the conferral basis opens.
CONFIRMED_BASES = frozenset({"nominated"})

# The gate bases that OPEN a `hold` on a seat -- what a `FILLED_BY` value may name. Every other basis
# refuses a seat-hold opening by construction (`T-m`'s seat carve-out; `handover` is non-seat only).
_SEAT_OPENERS = frozenset({CONFERRAL, CLAIM, DETERMINATION})


def check_filled_by() -> None:
    """REFUSED AT IMPORT, `check_revocation_disposal`'s shape: `FILLED_BY` must be TOTAL over
    `CONFERRAL_BASES` plus `None` (a basis with no opener would be a seat nobody can fill, and a key off
    the roster a rule for no seat), every rostered basis's value a NON-EMPTY set of the bases that open a
    seat-`hold`, and `None`'s the empty set. Callable again so a test can observe it refuse."""
    want = set(CONFERRAL_BASES) | {None}
    if set(FILLED_BY) != want:
        raise Unspecified(
            f"seat openers {sorted(map(str, FILLED_BY))} and conferral bases {sorted(map(str, want))} "
            "disagree", "rosters.yaml -- conferral_bases",
            needs="give every rostered conferral basis the gate bases that may open its seat's `hold` in "
                  "`state/gate.py::FILLED_BY`, `None` the empty set, and no other key",
            law="`04 §B.13` ID-12 -- a declared row that reaches no code is the defect the loader's "
                "cross-validation exists to catch; v10 IN-61 (RS-27)")
    bad = {str(k): sorted(v) for k, v in FILLED_BY.items()
           if not set(v) <= _SEAT_OPENERS or (not v) != (k is None)}
    if bad:
        raise Unspecified(
            f"seat openers {bad!r} name no basis that opens a seat-`hold` (only {sorted(_SEAT_OPENERS)})",
            "state/gate.py -- FILLED_BY",
            needs=f"each conferral basis maps to a non-empty subset of {sorted(_SEAT_OPENERS)}",
            law="v10 IN-61 (RS-27) -- a seat is filled by a basis that can open its `hold`, or by nothing")
    stray = sorted(b for b in CONFIRMED_BASES if b not in CONFERRAL_BASES or CONFERRAL not in FILLED_BY.get(b, ()))
    if stray:
        raise Unspecified(
            f"confirmed bases {stray!r} are not rostered conferral bases the conferral basis opens", "state/gate.py -- CONFIRMED_BASES",
            needs="name only `conferral_bases` members whose `FILLED_BY` value holds `conferral`",
            law="v11 CR-36 -- a confirmation is a `confer`; a basis `confer` cannot fill confirms nothing")


check_filled_by()


def filled_by(off: Office) -> frozenset:
    """The gate bases that may open a `hold` on `off` -- empty for a seat declaring no basis."""
    return FILLED_BY.get(off.conferral, frozenset())


def has_filler(off: Office) -> bool:
    """CAN ANY ACT EVER FILL `off`? (v10 IN-61.) `confer` fills a seat whose `FILLED_BY` names
    `conferral`; the heir's claim fills a seat it names only if a title passes it (`successions`). A seat whose
    basis only the claim opens and that no title passes is a seat nobody can ever fill, the defect
    `_req_establish` exists to prevent (`check_successions` refuses it at import for the authored rows)."""
    f = filled_by(off)
    return CONFERRAL in f or (CLAIM in f and (off.id in SUCCESSIONS or off.id in HEAD_SEATS))


def check_successions() -> None:
    """REFUSED AT IMPORT: `rosters.yaml: successions` against `offices.yaml` and `FILLED_BY`. A key or a
    title (every member of a value's tuple) that is no `offices.yaml` row names a seat that cannot exist, and an
    empty tuple names no claimant (B21.16); a key whose row's basis the claim
    does not open (`FILLED_BY`) is a title that passes nothing; and a row whose basis ONLY the claim opens,
    with no key, is a seat nobody can ever fill. Callable again so a test can observe it refuse."""
    rows = SEAT_ROW_BY_ID
    bad = sorted(f"{k}: {v}" for k, v in SUCCESSIONS.items() if k not in rows or not v or any(t not in rows for t in v))
    bad += sorted(f"{k} (conferral {rows[k].get('conferral')!r}): the claim does not open it"
                  for k in SUCCESSIONS if k in rows
                  and CLAIM not in FILLED_BY.get(rows[k].get("conferral"), ()))
    bad += sorted(f"{i} (conferral {r.get('conferral')!r}): no title passes it"
                  for i, r in rows.items() if FILLED_BY.get(r.get("conferral"), frozenset()) & {CONFERRAL, CLAIM} == {CLAIM}
                  and i not in SUCCESSIONS and i not in HEAD_SEATS)     # a head seat's claimants are its house's officers (`claim_titles`)
    if bad:
        raise Unspecified(
            f"`rosters.yaml: successions` disagrees with `offices.yaml`: {bad}", "rosters.yaml -- successions",
            needs="map each seat whose basis only the claim opens to the `offices.yaml` row of its title, "
                  "and no other seat",
            law="v10 IN-61 (RS-27) -- the heir is a title and the throne is the title-holder's claim")


check_successions()


def claim_titles(w: "World", seat: str) -> tuple:
    """THE SEATS WHOSE HOLDERS MAY CLAIM `seat` (v19 SUCCESSION, decision C1): `rosters.yaml: successions`' list where it has one (the King's own, A-19); for a
    faction's head seat it does not list, every other seat of that faction, founded ones included, so an heirless house is contended by its own officers. `()` else."""
    listed = SUCCESSIONS.get(seat)
    if listed:
        return listed
    off = w.offices.get(seat) if seat in HEAD_SEATS else None
    if off is None or off.faction is None:
        return ()
    return tuple(o for o, x in w.offices.items() if o != seat and x.faction and seat_faction(w, o) == faction_prop_id(off.faction))


def _next_in_line(w: "World", who: str, barred, seats: tuple, by_blood: bool = True) -> Optional[str]:
    """WHO STANDS NEXT AFTER `who`, never one of `barred`: kin in `estate_heir_order` (`heir_of`'s ranking) where it goes `by_blood`, else whoever holds a title that may claim one of `seats`, ties by id."""
    rank = {role: i for i, role in enumerate(ESTATE_HEIR_ORDER)}
    titles = {title for seat in seats for title in claim_titles(w, seat)}
    fit = []
    for p in w.persons.values():
        if p.id == who or p.id in barred or p.is_cohort or is_stand_in(p.id):      # ED-FA-0126: a stand-in takes up nobody's quarrel
            continue
        kin = [rank[t.payload] for t in p.tenures if by_blood and t.kind == "kin" and t.object == who and t.live and t.payload in rank]
        if kin:
            fit.append((0, min(kin), p.id))
        elif any(t.kind == "hold" and t.live and t.object in titles for t in p.tenures):
            fit.append((1, 0, p.id))
    return min(fit)[2] if fit else None


def quarrel_heir_of(w: "World", dead: str, against: str, seats: tuple) -> Optional[str]:
    """AFTERMATH (v19): THE ONE PERSON WHO TAKES UP `dead`'s QUARREL, read while the edges still stand (`_next_in_line`); never `against`. [ASSUMPTION; medium; Jordan to correct: one heir, not every claimant.]"""
    return _next_in_line(w, dead, (against,), seats)


def held_ruler(w: "World", seat: str) -> Optional[str]:
    """THE HEAD OF A HOUSE WHO SITS IN `seat` AND IS IN CUSTODY, or `None`. Custody suspends and does not vacate (B21.11): the post stays theirs."""
    if seat not in HEAD_SEATS:
        return None
    return next((t.subject for t in edges_to(w, "hold", seat) if t.live and not t.kept and t.subject in w.persons and in_custody(w.persons[t.subject].tenures)), None)


def keeps_for(w: "World", t: Tenure) -> Optional[str]:
    """WHOSE RULE THE `hold` `t` KEEPS WHILE THEY ARE HELD (`Tenure.kept`), or `None` for a hold that keeps nobody's."""
    if not t.kept:
        return None
    return next((o.subject for o in edges_to(w, "hold", t.object) if o is not t and o.live and o.subject != t.subject), None)


def stands_next(w: "World", seat: str, besides: Optional[Tenure] = None) -> Optional[str]:
    """WHO MAY RULE IN THE PLACE OF THE HEAD OF A HOUSE WHO IS HELD (`held_ruler`), or `None`: whoever stands next in the house and is at liberty, of age and not barred (`_next_in_line`), and only while nobody does yet.
    [ASSUMPTION; Jordan to correct: who stands next is who would take up their quarrel if they died, kin aside where the post is elected]"""
    who = held_ruler(w, seat)
    if who is None or any(t is not besides and t.live and t.subject != who for t in edges_to(w, "hold", seat)):
        return None
    unfit = {p.id for p in w.persons.values() if in_custody(p.tenures) or ban_reaches(w, p.id, w.offices[seat].rung) or under_regency(w, p.id)}
    return _next_in_line(w, who, unfit, (seat,), by_blood=w.offices[seat].conferral != "elected")


def may_keep(w: "World", actor: Optional[str], seat: str, besides: Optional[Tenure] = None) -> bool:
    """MAY `actor` RULE IN THE PLACE OF THE HEAD OF A HOUSE WHO IS HELD (`stands_next`)?"""
    return actor is not None and actor == stands_next(w, seat, besides)


def heir_of(w: "World", dead: str, obj: str, order: tuple = ESTATE_HEIR_ORDER) -> Optional[str]:
    """WHO INHERITS `obj` FROM `dead` (B37p.03, CP-T10-07, AM-F-02): the first living person, by `order` (`rosters.yaml: estate_heir_order`, or `seat_heir_order` for a seat), among those who
    OWN a `kin` edge naming `dead` that closed AT HIS DEATH (`World.remove_person`'s cascade, the tick `World.estates` records); ties by id.
    `None` where `obj` is not in his estate or no such person lives. It reads HEIR-OWNED edges only: the dead man's own left with him, and an edge
    its owner `release`d before the death closed earlier, so he forfeits (AM-F-01, one-sided). The order is read off the edge's payload, what the
    dead man is to the heir (`estate_heir_order`'s note)."""
    entry = w.estates.get(dead)
    if entry is None or obj not in entry["objects"]:
        return None
    rank = {role: i for i, role in enumerate(order)}
    kin = sorted((rank[t.payload], p.id) for p in w.persons.values() for t in p.tenures
                 if t.kind == "kin" and t.object == dead and t.until == entry["tick"] and t.payload in rank)
    return kin[0][1] if kin else None


def last_dead_holder(w: "World", seat: str, besides: Optional[Tenure] = None) -> Optional[str]:
    """WHO DIED HOLDING `seat` WITH THE SUCCESSION STILL OPEN, off `World.estates` (a death records the seats it emptied); `None` where nobody did, or somebody has
    since taken the seat outright. A half-won or regent's claim (`term`) settles nothing: the next claimant inherits as the first did. `besides` is the edge being judged."""
    last = max(((e["tick"], d) for d, e in w.estates.items() if seat in e["objects"]), default=None)
    if last is None or any(t is not besides and t.kind == "hold" and t.object == seat and t.since >= last[0] and t.term is None and not is_stand_in(t.subject) for t in w.tenures):
        return None
    return last[1]


def post_army(w: "World", off: Office, besides: Optional[Tenure] = None) -> tuple:
    """THE ARMY PAPERS THAT WAIT ON THE POST `off`: those its last holder died holding, where `off` is a muster seat not yet taken since (`last_dead_holder`), each
    still in nobody's hand. `()` for every other seat."""
    if MUSTER_ACT not in (SEAT_ROW_BY_ID.get(off.id) or {}).get("remit_acts", ()) or not w.estates or (dead := last_dead_holder(w, off.id, besides)) is None:
        return ()
    return tuple(o for o in w.estates[dead]["objects"] if o in w.records and w.records[o].kind == "army"
                 and not any(t.kind == "hold" and t.object == o and t.live and (besides is None or t.subject != besides.subject) for t in w.tenures))


def lord_seat(w: "World", off: Office) -> bool:
    """IS `off` THE LORD'S SEAT OF ONE TOWN AND ITS LAND (a territory rung)?"""
    return off.post == "Lord" and off.rung in w.rungs and w.rungs[off.rung].kind == "territory"


def holds_a_town(w: "World", pid: Optional[str]) -> bool:
    """DOES `pid` ALREADY SIT AS THE LORD OF A TOWN? v19 DEPUTIES: such a person is given no other town's seat to keep."""
    return any(t.kind == "hold" and t.live and t.subject == pid and t.object in w.offices and lord_seat(w, w.offices[t.object]) for t in w.tenures)


def carried_seats(w: "World", dead: str, heads) -> tuple:
    """v19 DEPUTIES: THE LORD SEATS THAT GO WITH THE HEAD SEATS `heads`: those `dead` died holding of a claimed head seat's own house, still empty. A duchess who was also
    queen leaves each house its own towns; a seat handed to a deputy is the deputy's and goes nowhere. [ASSUMPTION; medium; Jordan to correct]"""
    held = w.estates[dead]["objects"] if dead in w.estates else ()
    houses = {seat_faction(w, o) for o in heads if o in HEAD_SEATS and o in held}
    return tuple(o for o in held if o in w.offices and lord_seat(w, w.offices[o]) and seat_faction(w, o) in houses
                 and not held_by_name(w, o))


def waits_on_claim(w: "World", off: Office) -> bool:
    """v19 DEPUTIES: IS `off` A DEAD DUKE'S OWN LORD SEAT WHOSE HOUSE'S HEAD SEAT STILL STANDS EMPTY? No seat confers it then: the claim carries it."""
    if not w.estates or (dead := last_dead_holder(w, off.id)) is None:
        return False
    empty = [o for o in w.estates[dead]["objects"] if o in HEAD_SEATS and not any(t.kind == "hold" and t.object == o and t.live for t in w.tenures)]
    return off.id in carried_seats(w, dead, empty)


def regency_ends(w: "World", actor: str) -> Optional[int]:
    """THE TICK `actor`'s CLAIM RUNS TO WHEN IT IS A REGENCY: `actor` holds a title whose row names it regent for another (`offices.yaml: regent_for`) and a living
    holder of that other title is under the age of majority; the tick that child comes of age. `None` for no regency."""
    for t in w.seat_holds(actor):
        wards = REGENT_FOR.get(t.object)
        for h in (h for h in w.tenures if wards and h.kind == "hold" and h.live and h.object == wards):
            of_age = w.persons[h.subject].born + _majority(w)
            if of_age > w.tick:
                return of_age
    return None


def _majority(w: "World") -> int:
    return w.fixtures.get("majority_years") * len(SEASONS_OF_YEAR)


def under_regency(w: "World", actor: str) -> bool:
    """A CHILD WITH A LIVING REGENT CLAIMS NOTHING: `actor` is under age and somebody sits who is named regent for a title of `actor`'s."""
    p = w.persons.get(actor)
    if p is None or w.tick - p.born >= _majority(w):
        return False
    mine = {t.object for t in w.seat_holds(actor)}
    regents = {i for i, ward in REGENT_FOR.items() if ward in mine}
    return any(t.kind == "hold" and t.live and t.object in regents for t in w.tenures)


def _gave_up(w: "World", actor: str, seat: str) -> bool:
    """HAS `actor` HELD `seat` AND LOST OR LAID IT DOWN: an ended `hold` that did not simply run out its term (a half-won or regent's claim that lapsed may be made again)."""
    p = w.persons.get(actor)
    return p is not None and any(t.kind == "hold" and t.object == seat and not t.live and not t.ran_out for t in p.tenures)


def ban_reaches(w: "World", person: str, at: Optional[str]) -> bool:
    """IS `person` UNDER A LIVE `ban` whose seat reaches the rung `at` (B21.02; `at` `None`: any live ban). The one body: `queries/world_q.py::restrained` reads it, and the claim does."""
    p = w.persons.get(person)
    return p is not None and any(t.kind == BAN_KIND and t.live and (at is None or (t.object in w.offices and purview_reaches(w, w.offices[t.object], at)))
                                 for t in p.tenures)


def may_claim(w: "World", actor: Optional[str], off: Office, titles,
              besides: Optional[Tenure] = None) -> bool:
    """THE CLAIM, AS ONE PREDICATE (v10 IN-61, RS-27): may `actor` take `off`?

    `off` is opened by the claim (`FILLED_BY`) or is a faction's head seat. FAMILY FIRST for a seat that descends by blood (`conferral: inheritance`, ED-FA-0162),
    where `successions` authors no list (the King's is a race, A-19), and before either whoever Parliament named to follow in the seat (`named_heir`), or the regent of a child so named: where its last holder died and left a living kin heir (`heir_of`, `seat_heir_order`), that heir alone, with or without a title. Otherwise one of `claim_titles(off)` is among `titles` -- the seats the CALLER says the actor
    holds the title by. Never a child with a living regent, never somebody who has held it and lost or laid it down, and `off` has no live `hold` but
    `besides`. Two readers, `may_fill`'s shape: `_req_succeed` asks it BEFORE the write with the actor's live seat-holds and `besides=None`; the gate asks
    it AFTER the write -- which closed the title in the same act -- with `released` and `besides` the opened edge itself. ⚠ "First valid claim wins" is
    the vacancy conjunct: the first claim opens the seat, and every later one meets a live `hold`."""
    if actor is None or not (off.id in HEAD_SEATS or CLAIM in filled_by(off)):
        return False
    if held_ruler(w, off.id) is not None:
        return may_keep(w, actor, off.id, besides)
    named = _named_claimants(w, off, besides)
    if named:
        return actor in named and not any(t is not besides and t.kind == "hold" and t.object == off.id and t.live for t in w.tenures)
    by_blood = off.conferral == "inheritance" and off.id not in SUCCESSIONS     # the King's list is a race (A-19)
    dead = last_dead_holder(w, off.id, besides) if w.estates and by_blood else None
    kin = heir_of(w, dead, off.id, SEAT_HEIR_ORDER) if dead is not None else None
    if kin is not None and not (under_regency(w, kin) or _gave_up(w, kin, off.id) or ban_reaches(w, kin, off.rung)):     # a kin heir who cannot claim shuts nobody out
        if actor != kin:
            return False
    elif not any(t in titles for t in claim_titles(w, off.id)):
        return False
    if under_regency(w, actor) or _gave_up(w, actor, off.id):
        return False
    return not any(t is not besides and t.kind == "hold" and t.object == off.id and t.live and not t.kept      # whoever kept it for somebody who has died bars nobody
                   for t in w.tenures)


def titles_held(w: "World", actor: str) -> set:
    """THE SEATS `actor` MAY CLAIM BY: those they hold as their own, and none they keep for another (`Tenure.kept`)."""
    return {t.object for t in w.seat_holds(actor) if not t.kept}


def held_by_name(w: "World", seat: str, besides: Optional[Tenure] = None) -> bool:
    """ED-FA-0126: DOES ANYBODY OF NAME SIT IN `seat`? To anything that asks whether a post is taken, a stand-in's hold takes nothing."""
    return any(t is not besides and t.kind == "hold" and t.object == seat and t.live and not is_stand_in(t.subject) for t in w.tenures)


def may_sit(w: "World", person_id: Optional[str]) -> bool:
    """MAY `person_id` HOLD A SEAT AT ALL? (B21.60, `16_PESSIMIST_FA_B` edit 1, A-19, A-58.) A seat is held by an individual: the
    person exists and `not Person.is_cohort` (S9, a population is a person at `weight > 1`, and a population is no officeholder).
    ONE BODY, FOUR READERS: `tenure_write_basis`'s `conferral` and `claim` clauses ask it of the subject of the opened seat-`hold`,
    and `loop/predicates.py::_req_confer` (of `to`) and `_req_succeed` (of the actor) ask it through the same name, so the fold
    refuses (`confer.refused`, `succession.refused`) where the gate would raise. The person-side counterparty fan
    (`decision/options.py`) cannot ask it (AX-2 gives `decision/` no `World`), so `world_q.questions_for` asks it for the persons
    a vacancy names and the fan ranges over those alone (ORDERS/2): no `confer` forms on a cohort. A seat-eligibility rule of a later item composes on this: it is its
    first conjunct, never a second predicate."""
    p = w.persons.get(person_id) if person_id else None
    return not is_stand_in(person_id) and p is not None and not p.is_cohort


def across_chains(w: "World", via: Optional[str], seat: Optional[str]) -> bool:
    """ARE THE SEAT EXERCISED AND THE SEAT NAMED OF DIFFERENT CHAINS OF SEATS? (B21.61, `16_PESSIMIST_FA_B` edit 2, A-105.) Both are
    seats the world holds and the houses behind them (`seat_faction`) differ; False where either is no seat (an act exercised
    through none, or naming none). ONE BODY, TWO READERS: `loop/predicates.py::_req_confer` refuses a conferrer seating himself across
    chains, and the roll's `cross_chain` term (`seam/wrappers/sigma.py::_cross_chain_term`, `rosters.yaml: obstacle_terms`) prices any other
    act across them."""
    if via is None or seat is None:      # an act exercised through no seat, or naming none, crosses no chain (and reads no office table)
        return False
    a, b = w.offices.get(via), w.offices.get(seat)
    return a is not None and b is not None and seat_faction(w, via) != seat_faction(w, seat)


def passes_a_seat(off: Office) -> bool:
    """IS `off` A TITLE THAT EXISTS ONLY TO PASS A SEAT? (B21.16, HAPPENINGS-B edit 3.) `conferral: appointed` and an empty remit:
    `off_heir`, the Princess, the consort once her standing grant is gone. A claim lays down such a title it claims by -- it was
    the claimant's licence and has no use beside the seat -- and keeps any other: a duke who takes the throne keeps his duchy,
    a consort whose seat still carries a grant keeps hers. A claim that takes its seats only for a term lays down none
    (v17 L6 (ED-FA-0080)). `_eff_succeed` closes by it and `tenure_write_basis` counts a title the claim did not close as licence by
    it, so the two cannot disagree."""
    return off.conferral == "appointed" and not off.remit_acts


def named_heir(w: "World", seat: str, besides: Optional[Tenure] = None) -> Optional[str]:
    """ED-FA-0186: WHOM PARLIAMENT HAS NAMED TO FOLLOW WHOEVER SITS IN `seat`: the newest count that carried on it (`NAMING`), while that person lives and nobody has taken the seat outright since; a regent's term in it settles nothing.
    A later naming sets an earlier one aside. What the throne's own house passes by the same titles (`SUCCESSIONS`, the Crown's duchy) goes with the throne. `besides` is the edge being judged."""
    asked = HEAD_SEAT.get(w.offices[seat].faction, seat) if seat in SUCCESSIONS else seat
    carried = [d for d in w.dates.values() if d.get("leave") == NAMING and d["against"] == asked and d.get("carried") is not None]
    if not carried:
        return None
    last = max(carried, key=lambda d: (d["due_at"], d["named_at"]))
    who = last["heir"]
    taken = any(t is not besides and t.kind == "hold" and t.object == asked and t.since >= last["carried"] and t.term is None and not is_stand_in(t.subject) and (t.subject, t.since) != (who, w.tick) for t in w.tenures)
    return who if who in w.persons and not taken else None


def _able_to_claim(w: "World", person: str, off: Office) -> bool:
    return not (_gave_up(w, person, off.id) or ban_reaches(w, person, off.rung))


def _named_claimants(w: "World", off: Office, besides: Optional[Tenure]) -> frozenset:
    """Who alone may claim `off` because Parliament named somebody to follow in it: that person, or for a child the regent of theirs who still can. Empty where nobody is named, or neither can claim: then it goes as it would have."""
    who = named_heir(w, off.id, besides) if off.conferral == "inheritance" and w.dates else None
    if who is None:
        return frozenset()
    if not under_regency(w, who):
        return frozenset({who} if _able_to_claim(w, who, off) else ())
    mine = {t.object for t in w.seat_holds(who)}
    return frozenset(t.subject for t in w.tenures if t.kind == "hold" and t.live and REGENT_FOR.get(t.object) in mine and _able_to_claim(w, t.subject, off))


def claimable_seats(w: "World", actor: Optional[str], titles) -> tuple:
    """Every seat `actor` may take by the claim of a title in `titles` (`may_claim`, so vacancy and basis are asked
    once), sorted -- what ONE claim opens (v10 IN-61's one-act write, *"opens every vacant seat whose
    `successions` titles include the claimant's, then closes that title"*). The seat the act names is in
    the set whenever `_req_succeed` admitted it. The caller says the actor holds `titles`."""
    held = set(titles)
    return tuple(sorted(s for s in {*SUCCESSIONS, *HEAD_SEATS} if s in w.offices and may_claim(w, actor, w.offices[s], held)))


def has_revocation_disposal(off: Office) -> bool:
    """Does `off`'s conferral basis have a revocation disposal? False only for a value off the roster,
    which `Office.__post_init__` refuses to construct -- reached by a hand-mutated office alone.
    `_req_revoke` refuses on it and `_eff_revoke` declines on it: unreadable provenance never
    defaults to a cost."""
    return off.conferral in REVOCATION_DISPOSAL


def revocation_disposal(off: Office) -> Optional[str]:
    """The restraint kind a revocation of `off` opens on the man revoked, or `None` -- for nothing, or
    for a basis with no disposal (`has_revocation_disposal` tells the two apart)."""
    return REVOCATION_DISPOSAL.get(off.conferral)


def has_conferral_basis(off: Office) -> bool:
    """THE BASIS TEST, ONCE: does this office declare HOW IT IS FILLED, from the ruled set?

    `_req_confer` asks it of the office being conferred, `_req_establish` of the office being
    founded, and the gate's `conferral` basis of the seat an opened `hold` is on -- three readers,
    one test. It is ROSTER MEMBERSHIP (`13d-i`): `conferral` must be one of `rosters.yaml:
    conferral_bases`, `ED-IN-0256` ruling (2) -- *appointed · elected · annex*, and `inheritance` since v10 IN-61.
    `None` refuses; so
    does a string off the roster, which `Office.__post_init__` refuses to construct, so that arm is
    reached only by a hand-mutated office. Lives here because the
    gate asks it and the gate may not import the loop; `predicates` imports the name, so a
    `monkeypatch` of `predicates.has_conferral_basis` still reaches both preconditions.

    ⚠ MEMBERSHIP ONLY: every rostered basis passes, `inheritance` included (v10 IN-61). WHICH gate
    basis may open the seat's `hold` is `FILLED_BY`'s, asked by `may_fill` and `may_claim`, not here."""
    return off.conferral in CONFERRAL_BASES


def may_revoke(w: "World", actor: Optional[str], via: Optional[str], off: Office) -> bool:
    """T-o, AS ONE PREDICATE: may `actor`, exercising `via`, close a `hold` on the seat `off`?

    Three conjuncts, in `04 §B.8`'s own order: `via` is PRESENT and the actor SITS in it
    (`seat_hold` -- *"`via` MUST be present"*, *"refused the instant the occupant is not seated"*);
    `off` declares a basis on `rosters.yaml: revocation_bases` (`None` -- a seat declaring none --
    is strippable by nobody); and the rule that basis names admits `via`. Asked by the gate for
    every closed `hold` on a seat, and by `_req_revoke` / `_req_confer` before their effects run."""
    if seat_hold(w, actor, via) is None:
        return False
    if off.revocation not in REVOCATION_BASES:
        return False
    return REVOCATION_RULES[off.revocation](w, actor, w.offices[via], off)


def may_dismiss(w: "World", actor: Optional[str], via: Optional[str], off: Office) -> bool:
    """MAY `actor`, EXERCISING `via`, DISMISS THE HOLDER OF `off` ON HIS OWN AUTHORITY? `may_revoke`, less the seats whose basis is in
    `CONCURRED_BASES`: such a seat is strippable only with a carried motion (the record conjunct `_req_revoke` and `_eff_revoke` ask),
    so the concurring seat does not command its holder. A-22 class (ii)'s one reader (`commands_a_seated`, `world_q.recalls`,
    `boot/realm.py::seed_command_knowledge`); `may_revoke` stays the gate's write basis."""
    if off.revocation == "same_rung_same_faction" and "revoke" not in getattr(seat_hold(w, actor, via), "granted_acts", ()):
        return False      # v19 MOTION (A-35): on one rung only the seat whose grant strips (the Church's head) commands; its peers, the cardinals, command nobody
    return may_revoke(w, actor, via, off) and off.revocation not in CONCURRED_BASES


def may_fill(w: "World", actor: Optional[str], via: Optional[str], off: Office, besides: Optional[Tenure] = None) -> bool:
    """THE CONFERRAL BASIS, AS ONE PREDICATE: may `actor`, exercising `via`, open (or re-grant) a
    `hold` on the seat `off` FOR SOMEBODY ELSE?

    The fifth F3 clause (`04_VERBS.md`'s *"conferral-basis opener"*). What licenses writing an edge
    another person will own is not the actor's ownership but THE SEAT'S BASIS: `off` declares how
    it is filled (`has_conferral_basis`), and the seat exercised has PURVIEW over it
    (`purview_reaches`, ruling (4) on `via.scope`) -- r2 `03` §A.4's *"a superior names the holder.
    A seat whose ground lies inside another seat's ground, filled by that seat's exercise"*. And
    `via` is not `off` itself: reflexive on the RUNG, exclusive on the SEAT, so a holder does not
    fill the seat he is exercising (r2 `03` §A.6).

    ⚠ WHICH conferral basis this basis may fill IS `FILLED_BY`'s (v10 IN-61): the preconditions inherit it
    by asking this. `appointed`, `elected`
    and `annex` pass; `inheritance` is refused -- a throne is claimed by its title's holder
    (`may_claim`), never conferred by any seat.

    ⚠ A DECLARED BASIS IS NOT ENOUGH ON A SEAT WITH NO RUNG: a rungless (cluster) seat has no
    ground, so no seat's purview reaches it and no `confer` fills it; it is filled only when its
    owner gives it a rung (H-142, decided (a), ladder step 4).
    `besides` is the hold this very write opens, which the gate asks about after it is made: whoever is being seated is not yet a sitting head."""
    if seat_hold(w, actor, via) is None or via == off.id:
        return False
    if not has_conferral_basis(off) or CONFERRAL not in filled_by(off):
        return False
    # v19 SUCCESSION: A REGENT'S TITLE IS ITS OWN HOLDER'S, handed to nobody.
    if off.id in REGENT_FOR:
        return False
    # (C1) NO OUTSIDER HANDS OUT A VACANT HEAD SEAT WHILE AN OFFICER OF THE HOUSE LIVES, and an elected one is not conferred at all then: it is theirs to claim.
    if (off.id in HEAD_SEATS and (off.conferral == "elected" or w.offices[via].faction != off.faction)
            and not held_by_name(w, off.id)):
        officers = set(claim_titles(w, off.id))
        if any(held_by_name(w, o) for o in officers):
            return False
    # ED-SC-0107, ED-IN-0652: A HOUSE'S POSTS ARE ITS OWN TO FILL WHILE SOMEBODY HEADS IT: the sovereign's officers act in every land, and the sovereign names no duke's. A house that serves theirs is theirs to fill. Whose
    # a post is, `seat_faction` says: a town's lord is of whoever holds the land now, a post of the realm of the house whose share it is.
    house = seat_faction(w, off.id, besides)
    name = FACTION_BY_PROP.get(house)
    if (head := HEAD_SEAT.get(name)) and seat_faction(w, via) not in (house, *(faction_prop_id(f) for f in (SERVES.get(name),) if f)) and held_by_name(w, head, besides):
        return False
    if is_parish(off):
        return heads_parish(w, via, off)      # v19 PARISH: a priest is the Church's man; no lord whose ground holds the parish names him
    if via == head or lord_seat(w, off) and in_holdings(w, actor, off.rung):      # nor is any post of theirs out of its head's reach, wherever it stands; nor a town's lord out of reach of whoever holds the land
        return True
    if is_parish(w.offices[via]) or via in PARISH["named_by"]:      # ED-SE-0120: nor does a priest name a lord, though both posts stand on one town's land: the post grants nothing; nor a cardinal anybody but a priest
        return False
    return purview_reaches(w, w.offices[via], off.rung)


def is_parish(off: Office) -> bool:
    """v19 PARISH: is `off` a priest's post (`offices.yaml: parish`)."""
    return off.post == PARISH["post"] and off.faction == PARISH["faction"]


def heads_parish(w: "World", via: str, off: Office) -> bool:
    """v19 PARISH: THE CHURCH'S HEAD AND THE CARDINALS (`parish.named_by`) FILL THE CHURCH'S PRIEST POSTS, WHEREVER THEY STAND. Their seats' ground is the one territory, so purview alone would leave
    every other parish with nobody who may fill it; and a king or duke whose ground holds a parish does not name its priest."""
    return is_parish(off) and (via == HEAD_SEAT.get(off.faction) or via in PARISH["named_by"])


def may_renew(w: "World", actor: Optional[str], via: Optional[str], off: Office) -> bool:
    """THE RENEWAL BASIS, AS ONE PREDICATE: may `actor`, exercising `via`,
    wind the `term` of somebody's `oblige` edge on the seat `off`?

    Two conjuncts: `via` IS `off` -- the seat pays its OWN establishment, *"what the post pays its
    establishment out of the office's stake"* (`holonic_ARCHITECTURE.md:428`), so a renewal is the
    seat's act and is asked of the seat exercised (`04 §B.7`'s purview invariant) -- and the actor SITS in it
    (`seat_hold`, *"refused the instant the occupant is not seated"*). Asked by the gate for every
    extended `oblige` term, and by `_eff_transfer` before it names one, so the effect never writes a
    renewal the gate would refuse (the fold catches a `NotYours` and emits the row's refusal, B03.76,
    so the act is refused either way; asked early, the refusal is the precondition's): one owner, two readers, `may_fill`'s shape.

    ⚠ REFLEXIVE ON THE SEAT, THE OPPOSITE OF `may_fill`, AND FOR THE REASON THAT FUNCTION GIVES.
    `may_fill` refuses `via == off` because a holder filling the seat he exercises is authority over
    himself. Paying the seat's own obligees is authority over nothing but the seat's own treasury;
    it is the only seat that may. ⚠ THREE READINGS REJECTED, each with the reason:
      * PURVIEW (`purview_reaches`, a superior seat paying a subordinate's establishment). `04
        §B.7`'s upkeep is what the seat pays ITS establishment; a Duke paying his reeve's men is a
        gift to them, and gifts renew no one's service.
      * NO SEAT AT ALL -- whoever moves matter from the treasury to an obligee's home renews. That
        is causation-bound, `handover`'s shape, and it would need the gate to observe STORES, which
        it does not (it observes Tenures; `World.write` owns the only before/after read of a rung).
        And it would make paying a man's wages something a thief can do for you.
      * THE OBLIGEE'S OWN ACT (`T-m`). A term the servant can extend for himself is not a term.

    ⚠ WHAT IT DOES NOT DECIDE: whether the payment was ENOUGH, or from the right store. Those are
    `_eff_transfer`'s (with `queries/world_q.py::upkeep_of`), because the gate observes Tenures and
    never a rung's stores -- the split `may_fill` already has with `_req_confer`."""
    return via == off.id and seat_hold(w, actor, via) is not None


# REA-1 (I05a): the factions on whose land a Church bench reaches an accused (`rosters.yaml: church_reach`), as Proposition ids.
CHURCH_REACH = frozenset(faction_prop_id(f) for f in roster("church_reach"))
# WHICH FACTION HOLDS A RUNG, HANDED IN: `queries/world_q.py::holder_faction_of` is the one owner and `state/` may not import a Query, so that module
# provides it at import. Asked before it is provided, the bench refuses loudly and never answers on a guess.
_land_holder: Optional[Callable] = None


# WHETHER A RISEN TOWN'S DOORS ARE SHUT TO A FACTION, HANDED IN (v19 RISING): `queries/world_q.py::shut_to`, which this module may not import. Unprovided, no door is shut.
_shut_reader: Optional[Callable] = None


def provide_shut_reader(reader: Callable) -> None:
    global _shut_reader
    _shut_reader = reader


_occupier: Optional[Callable] = None


def provide_occupier(reader: Callable) -> None:
    global _occupier
    _occupier = reader


def provide_land_holder(reader: Callable) -> None:
    global _land_holder
    _land_holder = reader


# WHOSE QUARREL THE DEAD LEAVE, HANDED IN (v19 AFTERMATH): `queries/person_q.py::strongest_wrong`, provided the same way by `queries/world_q.py`. Unprovided, a death records none.
quarrel_reader: Optional[Callable] = None


def provide_quarrel_reader(reader: Callable) -> None:
    global quarrel_reader
    quarrel_reader = reader


def _church_reaches(w: "World", seat: Office, accused: Optional[str]) -> bool:
    """MAY THIS SEAT'S BENCH REACH `accused`, BY WHOSE LAND HE STANDS ON? Asks nothing of a seat of any authority but the church's, and nothing where
    no person is accused. Land nobody holds is in no faction's row, so it is not reached."""
    if AUTHORITY_BY_FACTION.get(seat.faction) != "church" or accused not in w.persons:
        return True
    if _land_holder is None:
        raise InstrumentDefect("a Church bench was asked whose land a man stands on before `queries/world_q.py` provided the reader")
    at = ground_of(w, accused)
    return at is not None and _land_holder(w, at) in CHURCH_REACH


def sits_over(w: "World", seat: Office, rung: Optional[str], accused: Optional[str] = None) -> bool:
    """THE BENCH'S CONTAINMENT TEST, ONCE: does `seat` sit in judgment over `rung`?

    `H-32`'s ruled default, verbatim in substance: *"an Office ... whose `scope_rung` contains the
    sitting's rung"* -- `seat.scope_rung` is `rung` itself or one of its ancestors (`ancestry`, the
    one owner of the walk up), so a seat scoped one rung above still finds it (`21_RECONCILIATION.md`
    PHASE 2 step 7's own falsifier). `queries/world_q.py::judging_set` asks it, so the bench `judging_set` lists and the bench the write
    gate's `determination` basis admits are ONE test (`CLAUDE.md` §8).

    ⚠ `scope_rung`, NOT `rung` -- AND SO NOT `purview_reaches`, AND THE DIFFERENCE IS KEPT, NOT
    PAPERED OVER. `purview_reaches` asks ruling (4)'s purview of `Office.rung` (`04:330`'s `via.scope`);
    `judging_set` reads `scope_rung` by `H-32`'s own default. The two agree on every TITLED seat
    (`Office.__post_init__` sets `scope_rung = rung` for a titled post) and differ on a ranked,
    untitled seat with no authored `scope_rung`, which purview reaches and no bench seats. Whether a
    bench's ground IS its purview is `H-32`'s sweep (*"remit+scope · remit only · scope only"*), not
    this function's to decide. A rung of `None` is judged by nobody.

    REA-1: where a person is `accused`, a Church seat's bench reaches him only if `_church_reaches` also says so. A caller asking about a room or about
    one seat's ground against another's names nobody, and gets containment alone."""
    if seat.scope_rung is None or rung is None:
        return False
    return seat.scope_rung in ancestry(w, rung) and _church_reaches(w, seat, accused)


# v12 B24a.04 (CR-60): the authorities an OFFICE bears -- the members `rosters.yaml: authorities.by_faction` maps a faction to. The rest (`parties`, `none`) are
# borne by no seat, so a row naming one asks nothing of the seat; DERIVED from the mapping, never a second list.
OFFICE_AUTHORITIES = frozenset(AUTHORITY_BY_FACTION.values())


def seat_has_authority(seat: Office, authority: Optional[str]) -> bool:
    """THE AUTHORITY CONJUNCT, ONCE (CR-60, R-34): is `seat` one of the authority a row names (`arrangements.yaml: authority`)? A venue's force comes from the
    parties, the polity or the church (`rosters.yaml: authorities`), and a seat's is its OWN faction's (`AUTHORITY_BY_FACTION`: the office's faction, never the
    seat's proposition id). An authority no office bears (`parties`, `none`) and no authority named (`None`: a computed case, which docketed no row) ask nothing
    of the seat. Asked by `may_determine` (the gate and the precondition's `bench` stem: RESOLVE admission) and by `sigma._bench_of` (the sitting's seating:
    ENCOUNTER), so a seat one admits is a seat the other seats."""
    return authority is None or authority not in OFFICE_AUTHORITIES or AUTHORITY_BY_FACTION.get(seat.faction) == authority


def scope_reaches(w: "World", seat: Office, rung: Optional[str], accused: Optional[str] = None) -> bool:
    """`open_case`'s ground (v12 B24a.04, CR-60): the seat's bench ground where it has one (`sits_over`), else its purview -- a seat built outside the realm with no
    `scope_rung` (`corpus_run._seat_office`, an untitled post) sits over nothing (`judging_set`'s warning) and keeps `purview_reaches`' reach."""
    return (purview_reaches(w, seat, rung) and _church_reaches(w, seat, accused)) if seat.scope_rung is None else sits_over(w, seat, rung, accused)


def may_determine(w: "World", actor: Optional[str], via: Optional[str], party: Optional[str], row: Optional[str] = None, at: Optional[str] = None) -> bool:
    """THE DETERMINATION BASIS, AS ONE PREDICATE: may `actor`, exercising
    `via`, open (or, for a restraint, close) a disposal edge on that seat that `party` owns -- bind
    `party` to the bench? (An `oblige` when no arrangement is declared; see `DISPOSABLE_KINDS`.)
    `at`: where to take `party` to stand, for one who only asks which court his matter waits at while he is on a road (`petition_venue`), or who chooses now what to hear on the day he arrives (`hearings_before`); a judgment never gives it: away from a bench's ground, a man is judged only by a court of this season that listed him (v19 COURT).

    Four conjuncts, each the ONE owner of its rule (the fourth, v12 B24a.04, only where `row` -- the arrangement row the matter is docketed under, or the one
    the edge names (`Tenure.arranged_under`) -- is given; `None` is a computed matter, which docketed none):
      1. `via` is a JUDGING seat the actor SITS in: `seat_hold` (*"refused the instant the occupant
         is not seated"*, `04 §B.8`) and its GRANT carries `BENCH_BASIS` -- the snapshot on the
         hold (`Tenure.granted_acts`, `13e`), exactly what `judging_set` and the fold's `remit:`
         eligibility read, never the office's live field.
      2. `party` is a PERSON other than the actor. Only a person owns a disposal edge (`oblige`,
         `detain`, `ban`: `holonic §15`; `_req_oblige` clause 1's lesson from `ED-IN-0211`), and a
         judge does not bind himself --
         the occupant is not his own seat's obligee (`_req_oblige` clause 3's rule, one step over).
      3. the bench's ground holds the party: `sits_over(w, via, <party's home>)`, the SAME test
         `judging_set` lists a bench by, asked of where the person bound IS PRESENT (`home_of`,
         the one owner of *where a person is*) -- `04:330`'s *"purview is
         asked of the seat, never the actor"*, with the bench's ground as the seat's reach. ⚠ PRESENCE,
         NOT RESIDENCE: `home_of` reads `contain`, and residence is its own edge
         (`residence_of`'s `reside`). A party STANDING in a
         bench's ground binds him, whether or not he LIVES there -- settled by J-17 (delegated-ruled
         2026-10-12, [ASSUMPTION; medium; Jordan to correct]): jurisdiction follows presence; the
         revert, `residence_of`, is in `hole_register.yaml` H-174.
      4. `via` is a seat of the authority `row` names (`seat_has_authority`): the polity's seat does not judge a church row's matter, nor the church's a
         polity row's (R-34). The sitting seats by the same test (`sigma._bench_of`), so a seat this admits at RESOLVE is never refused for want of a seat at
         ENCOUNTER.

    ⚠ WHY A BASIS OF ITS OWN AND NOT A WIDER READING OF `conferral`: `conferral` admits an opening of a `hold` ON A SEAT OTHER THAN `via`, by `via`'s
    purview over that seat. This admits an opening of an `oblige` ON `via` ITSELF, by the bench's
    ground over a PERSON. Kind, object and authority all differ, and `may_fill` refuses the object
    case by name (*"exclusive on the SEAT"*). Its nearest sibling is `renewal` -- an `oblige` on the
    seat exercised, by its seated holder -- which may only push an existing term later and never
    open; this is the opening `renewal` refuses, licensed by judgment rather than by payment.

    ⚠ WHAT IT DOES NOT DECIDE, AND WHERE THAT LIVES -- `may_fill`/`_req_confer`'s split. The DOCKET
    (was the matter put before the room?) and the QUORUM (is the bench large enough to sit?) are
    the precondition's (`verb_table.yaml`'s `determine` cell), because the gate observes Tenures and
    the determination takes the matter off the docket IN THE SAME WRITE -- a licence the write
    consumes cannot be read after it (`handover`'s problem, which that basis solves only because
    its licence IS a Tenure). The bench conjunct of the precondition is this function, asked early
    through `WorldReader`'s `bench` stem, so the fold refuses (and emits) exactly what this refuses
    (and raises): a precondition with its own copy would surface as a `NotYours` the fold converts
    to the row's refusal (B03.76) instead of the precondition's own.

    ⚠ THE KIND IS NOT THIS PREDICATE'S. `may_determine` takes no `kind` at all: WHICH edges a bench
    may open or close is `tenure_write_basis`'s DETERMINATION clause: it OPENS any kind some
    arrangement row disposes (`DISPOSABLE_KINDS`) and CLOSES `detain`/`ban` only
    (`RESTRAINT_KINDS`), and this predicate, the authority half, is asked unchanged for both. The clause sits BEFORE the `if seat is None`
    branch, so a disposal edge on the judging seat is judged here and never reaches `T-o`/`conferral`
    (which claim every seat-`hold`); a `hold` is not a `DISPOSABLE_KIND`: the rows that dispose one (`SEAT_DISPOSAL`) open it on ANOTHER
    seat, by `may_elect` (CR-35, B21c.02)."""
    if not _seat_grants(w, actor, via, BENCH_BASIS):
        return False
    if party is None or party == actor or party not in w.persons:
        return False
    if not seat_has_authority(w.offices[via], ARRANGEMENTS.get(row, {}).get("authority")) or names_it(w, party, w.offices[via]):
        return False
    if sits_over(w, w.offices[via], at or home_of_one(w, party), party):
        return True
    # v19 COURT (CRT-064): a court of this season that listed them may rule them though they have left its ground (a Church seat's reach still asks whose land they stand on); that word of it reached them is the ruling's own precondition (`world_q._room_allows`)
    return at is None and any(d.get("due_at") == w.tick and party in d.get("list", ()) and sits_over(w, w.offices[via], d.get("venue"), party) for d in w.dates.values())


def names_it(w: "World", who: str, off: Office) -> bool:
    """ED-SC-0110: IS `who` THE RULER WHOSE JUSTICE SITS IN `off` -- an appointed seat of their own faction that judges over the very ground their title governs? Such a judge has no power over them, as no seat had before there were justices."""
    return off.conferral == "appointed" and any(
        r.id != off.id and "confer" in t.granted_acts and title_domain(r.post) in RULERS_GROUND and r.faction == off.faction and r.scope_rung == off.scope_rung for t in w.seat_holds(who) for r in (w.offices[t.object],))


def may_appeal(w: "World", actor: Optional[str], via: Optional[str], edge: Tenure) -> bool:
    """THE APPEAL BASIS, AS ONE PREDICATE (v12 B24a.03, CR-59, A-39): may `actor`, exercising `via`, close the restraint `edge` -- a `detain` or `ban`
    -- though `via` is not the seat it is on?

    `may_determine`'s own three conjuncts (a judging seat the actor sits in; its owner a person other than the actor; the bench's ground holds the
    owner's home), then the appellate ones: (4) `edge.object` is a seat other than `via` -- an appeal goes to ANOTHER authority, never back to the same
    bench (that closure is `determination`'s); (5) the row the restraint was opened under (`Tenure.arranged_under`) names an `appeal_to`, and `via` is a
    seat of that ladder's faction (`LADDERS`, `offices.yaml`), and where it is the seat's OWN faction that opened the restraint, a seat above it (the room it
    sits over contains the other's, never the reverse). A restraint naming no row, or a row naming no `appeal_to`, has no appeal.
    ⚠ WHAT IT DOES NOT DECIDE: whether the grounds are new (A-39: B27's, `19_LACUNA_verdict_ladder_and_reversal`) and what the appellate bench found; it
    admits the closure, as `may_determine` admits a determination and leaves the contest to the fold. `_eff_pardon` asks it for which edges it closes."""
    row = ARRANGEMENTS.get(edge.arranged_under)
    ladder = LADDERS.get(row.get("appeal_to")) if row is not None else None
    seat = w.offices.get(via)
    if edge.kind not in RESTRAINT_KINDS or edge.object == via or edge.object not in w.offices or ladder is None or seat is None:
        return False
    if seat.faction != ladder.faction or not may_determine(w, actor, via, edge.subject):
        return False
    opened_on = w.offices[edge.object]
    # "BELOW THE SOVEREIGN" (the plan's `appeal_to` default): within ONE faction's ladder the appeal goes UP -- the appellate seat sits over the room the seat the
    # restraint is on sits in, and that seat does not sit over the appellate's -- so a peer or a vassal cannot void a superior's determination. Across authorities (the
    # Crown's seat over the Church's custody) the two are separate powers and the order is none; two POLITY factions are one authority, so the test still holds.
    return AUTHORITY_BY_FACTION.get(opened_on.faction) != AUTHORITY_BY_FACTION.get(seat.faction) or (sits_over(w, seat, opened_on.scope_rung) and not sits_over(w, opened_on, seat.scope_rung))


# v11 CR-35 (B21c.02) step 1: THE CONFERRAL BASES WHOSE ELECTION SKIPS THE PARTY'S FACTION. An `elected` seat is filled from its own faction
# (the candidate holds a live `commit` to it, and to no second faction); an `inheritance` seat's contested succession drops the clause, so a
# claimant of any faction may be judged (Baralta's claim, RS-23's contest). Every other basis the election arm does not open (`FILLED_BY`).
_ELECTION_SKIPS_FACTION = frozenset({"inheritance"})


def may_elect(w: "World", actor: Optional[str], via: Optional[str], party: Optional[str], seat: Optional[Office],
              besides: Optional[Tenure] = None) -> bool:
    """THE DETERMINATION'S ELECTION ARM, AS ONE PREDICATE (v11 CR-35 step 1, B21c.02): may `actor`, exercising `via`, open a `hold` on `seat`
    for `party` -- fill a seat by the bench's determination?

    `may_determine`'s first two conjuncts, then the seat's: (1) `via` is a judging seat the actor sits in, not detained (`_seat_grants` of
    `BENCH_BASIS`); (2) `party` is a person other than the actor, and may sit -- composed on `may_sit` itself (B21.60), which
    `may_determine` does not ask; (3) `seat` is not `via`, and has no live
    `hold` but `besides` (one per object -- the opened edge itself, when the gate asks after the write); (4) `FILLED_BY[seat.conferral]`
    names `determination`; (5) `via`'s faction is `seat`'s (`seat_faction`, both sides) -- the electorate is the seat's own faction's bench;
    (6) for an `elected` seat the party holds a LIVE `commit` to that faction's Proposition and none to a second faction Proposition
    (`is_faction_proposition`, the one test) -- `may_muster`'s shape: the gate reads the Tenure and may not import `queries/`. The
    contested succession (`inheritance`) drops (6).
    NO CONTAINMENT WALK (`judging_set`'s electorate, step 3): an elector judges where he sits, and the seat filled is his faction's wherever
    the candidate stands -- `may_determine`'s third conjunct (the bench's ground holds the party) is the disposal-on-`via` rule, not this.
    TWO READERS, `may_fill`'s shape: the precondition's `bench` stem asks it BEFORE the write (`besides` `None`) and `tenure_write_basis`
    AFTER (`besides` the opened edge), so the fold refuses (`determine.refused`) what the gate would raise."""
    if seat is None or not _seat_grants(w, actor, via, BENCH_BASIS) or via == seat.id:
        return False
    if party is None or party == actor or not may_sit(w, party):
        return False
    if DETERMINATION not in filled_by(seat):
        return False
    if held_by_name(w, seat.id, besides):
        return False
    fac = seat_faction(w, seat.id)
    if fac is None or seat_faction(w, via) != fac:
        return False
    if seat.conferral in _ELECTION_SKIPS_FACTION:
        return True
    commits = {c.object for c in w.persons[party].tenures if c.kind == "commit" and c.live}
    others = {o for o in commits - {fac} if is_faction_proposition(o, w.propositions.get(o))}
    return fac in commits and not others


def warrant_reaches(w: "World", via: str, place: Optional[str]) -> bool:
    """WHERE AN OFFICER SEATED IN `via` MAY ACT ON A WARRANT (`ED-SC-0107`): their own post's ground, and all the ground that whoever rules the duchy the post stands in judges over, and none that is only sworn to them. So the King, whose own duchy his officers' posts
    stand in, has them act in every territory of the realm; a duke's act in the duke's land and no further, whoever's warrant it is. A post in no duchy, as the Church's, reaches its own ground alone."""
    off = w.offices[via]
    duchy = next((r for r in ancestry(w, off.rung) if w.rungs[r].kind == "duchy"), None) if off.rung in w.rungs else None
    ruler = next((t.subject for t in edges_all(w, "hold") if t.live and t.object in w.offices and w.offices[t.object].rung == duchy and "determine" in t.granted_acts), None) if duchy is not None else None
    return purview_reaches(w, off, place) or ruler is not None and any(
        _ground_reaches(w, w.offices[t.object], place) for t in edges_of(w, "hold", ruler) if t.live and t.object in w.offices and "determine" in t.granted_acts)


def may_warrant(w: "World", actor: Optional[str], via: Optional[str],
                prisoner: Optional[str], court: Optional[str] = None) -> bool:
    """THE WARRANT BASIS, AS ONE PREDICATE (v9 SC-03a, K-52): may `actor`, exercising `via`, take
    `prisoner` into custody -- open the `detain` edge he will own?

    K-52 lists THREE conjuncts, each the ONE owner of its rule, `may_determine`'s shape:
      1. `via` is a seat the actor SITS in (`seat_hold`);
      2. its GRANT carries `WARRANT_ACT` (the `13e` snapshot -- never the office's live field);
      3. the seat's PURVIEW reaches where the prisoner IS (`purview_reaches` of `home_of`, ruling (4)
         asked of the seat, `04:330`) -- purview and not a bench's ground, because an arrest is an
         enforcement seat's act and not a judgment (`sits_over` is the bench's).
    THIS BUILD ADDS ONE K-52 DOES NOT LIST: `prisoner` is a PERSON other than the actor (only a person
    owns a Tenure of this kind, and a man does not arrest himself).
    `court` is the seat the prisoner would be held for: it widens the third conjunct (`warrant_reaches`). That it issued a warrant is the caller's to have read, as below.
    ⚠ WHAT IT DOES NOT DECIDE (K-52): whether a WARRANT EXISTS and which seat issued it. The warrant
    is a Record the gate never reads, and the edge's object -- the issuing seat -- is `arrest`'s effect
    to read off the warrant's creating Act; both landed with `arrest` (v9 IN-12 step 5,
    `loop/effects_information.py::_eff_arrest`), its producer, which asks this predicate before it
    builds the edge."""
    if not _seat_grants(w, actor, via, WARRANT_ACT):
        return False
    if prisoner is None or prisoner == actor or prisoner not in w.persons:
        return False
    home = home_of(w).get(prisoner)
    return purview_reaches(w, w.offices[via], home) if court is None else warrant_reaches(w, via, home)


def may_seize(w: "World", actor: Optional[str], via: Optional[str],
              holder: Optional[str], place: Optional[str] = None) -> bool:
    """THE SEIZURE BASIS, AS ONE PREDICATE (v9 IN-12 step 6, #453 `seize` row): may `actor`, exercising
    `via`, take a Record -- or, since v9 IN-13 and with `place` given, a Rung -- out of `holder`'s
    hands: close the `hold` he owns?

    `may_warrant`'s shape, three conjuncts, each the ONE owner of its rule:
      1. `via` is a seat the actor SITS in (`seat_hold`);
      2. its GRANT carries `SEIZURE_ACT` (the `13e` snapshot -- never the office's live field);
      3. the seat's PURVIEW reaches where the dispossessed IS (`purview_reaches` of `home_of`,
         ruling (4), `04:330` -- asked of the seat, never the actor).
    PLUS ONE THE ROW DOES NOT LIST: `holder` is a PERSON other than the actor (a man does not seize
    from himself; only a person owns a `hold` here).
    ⚠ WHAT IT DOES NOT DECIDE (K-52): whether a WARRANT names the Record. That is a Record's
    content, which the gate never reads; `_eff_seize` asks it (and asks this, so an act the
    precondition admitted is never killed at the gate by a disagreement about the holder's place).

    v9 IN-13 (#453 §10.4 step 8, the Rung half): `place` -- WHERE THE OBJECT IS, when it is not the
    holder's home. A Record is where its holder is (`world_q.place_of`'s record limb), so the Record
    half passes nothing and conjunct 3 reads the dispossessed's home exactly as before; a RUNG is its
    own place (`place_of`'s rung limb), so the Rung half passes the rung. K-52: *"purview over the
    object's place"* -- one rule, the object's place read the way the precondition's `purview` stem
    reads it, never a second purview walk. Whether the seat's faction OCCUPIES the rung is the
    effect's licence (`_eff_seize`); this predicate asks occupation only for a town's land (`_occupier`)."""
    if not (_seat_grants(w, actor, via, SEIZURE_ACT) or place in w.rungs and w.rungs[place].kind in MARCH_TARGET_KINDS and _seat_grants(w, actor, via, MUSTER_ACT)):      # v19 SEIZURES: a marching seat takes a place a march arrives at; never a paper
        return False
    if holder is None or holder == actor or holder not in w.persons:
        return False
    if purview_reaches(w, w.offices[via], place if place is not None else home_of(w).get(holder)):
        return True
    return place is not None and _occupier is not None and _occupier(w, via, place)      # a town's land goes with the town an army occupies


def may_muster(w: "World", actor: Optional[str], via: Optional[str],
               subject: Optional[str]) -> bool:
    """THE MUSTER BASIS, AS ONE PREDICATE (v9 IN-13, #453 §10.4 step 8, K-33 + K-52): may `actor`,
    exercising `via`, re-home `subject`'s presence -- close and open `subject`'s own `contain`?

    `may_warrant`'s shape, three conjuncts, each the ONE owner of its rule:
      1. `via` is a seat the actor SITS in (`seat_hold`);
      2. its GRANT carries `MUSTER_ACT` (the `13e` snapshot -- never the office's live field);
      3. `subject` holds a LIVE `commit` to the seat's FACTION Proposition -- K-52's faction conjunct,
         a Tenure the gate observes. The seat's display faction is turned into its Proposition id by
         `data/rosters.py::faction_prop_id`, the one owner of that relation (`loop/sides.py` musters
         the army through the same id) -- OR (B21.57, CP-T09-07 (b)) a LIVE `oblige` to `via` itself
         (`sworn_to`, the walk `purview_reaches` and `establishment_of` read): a vassal's oath is the tie, so an
         obligee who belongs to no faction of the seat's is as mustered as a member is. A seat with no faction
         still has its sworn.
    PLUS ONE THE ROW DOES NOT LIST: `subject` is a PERSON other than the actor (the marcher's own legs
    are `T-m`'s). ⚠ WHAT IT DOES NOT DECIDE: where the army goes and whether the field allowed it to
    arrive -- the effect's (`_eff_march`); and whether a mustered person may refuse -- `sides_of`'s,
    pre-existing and not opened here (K-33)."""
    if not _seat_grants(w, actor, via, MUSTER_ACT):
        return False
    if subject is None or subject == actor or subject not in w.persons:
        return False
    fac = seat_faction(w, via)
    if fac is not None and _committed_to(w, subject, fac):
        return True
    return is_sworn_to(w, subject, via)


def may_wage(w: "World", person: Optional[str], faction: Optional[str], captive_too: bool = False) -> bool:
    """DOES `person` HOLD A SEAT OF `faction` WHOSE GRANT CARRIES `MUSTER_ACT`? (B21.58, `06_FA_war_lives_in_seats_B`
    edit 1; A-20.) `faction` is the Proposition id; `seat_faction` is the one owner of seat -> faction id. A war lives in
    the seats that wage it: `world_q.at_war` asks this of the subject of each live `commit` to a WAR Proposition, so a
    commit by a man who sits in no such seat (an unseated member, a treasurer, a holder detained by `_seat_grants`'s
    custody clause) keeps no war alive. It adds no rule: both conjuncts are `may_muster`'s first two, and the faction
    read is `seat_faction`'s. `False` for a missing person or faction, or a person with no live `hold`.
    `captive_too` (v19 WAR AND PEACE): asked of a war already declared, which is waged by a post and does not end the day its holder is taken; custody is then not asked."""
    if not person or not faction or person not in w.persons:
        return False
    return any((MUSTER_ACT in t.granted_acts if captive_too else _seat_grants(w, person, t.object, MUSTER_ACT)) and seat_faction(w, t.object) == faction
               for t in w.persons[person].tenures if t.kind == "hold" and t.live)


def may_declare(w: "World", person: Optional[str], faction: Optional[str]) -> bool:
    """MAY `person` DECLARE WAR FOR `faction`? (WAR/1, v18; `10_decisions.md` V6, approved for now by Jordan.) `faction` is the Proposition id. War is
    the act of the faction's head: he sits in its `head_seat` (HEAD_SEAT; he need be no member, as in `may_admit`: a Duchess who inherits the throne
    heads the Crown), is not in custody, and SOME seat of the faction can wage the war (`may_wage` of whoever holds it), which need not be his: the
    Confessor musters nobody and the Church's judges do; his declaration is a call, and the war stands when a muster-holder of either party commits (`world_q.at_war`, A-20). A faction with no head seat authored keeps the older
    rule: any live member of it who `may_wage` (Altonia's one muster-holder; the Guilds, Schoenland and an emerged party hold no such seat)."""
    head = HEAD_SEAT.get(FACTION_BY_PROP.get(faction))
    if head is None:
        return may_wage(w, person, faction) and _committed_to(w, person, faction)
    if seat_hold(w, person, head) is None or person not in w.persons or in_custody(w.persons[person].tenures):
        return False
    return any(may_wage(w, p, faction) for p in w.persons)


# The remit act whose grant makes a seat one that ADMITS a joiner into its faction (B21.63, `16_PESSIMIST_FA_B` edit 3): `confer`, the act
# that names a person to a seat -- admitting a man is the faction's own naming of him. One owner of the string, read by `may_admit` alone.


def may_admit(w: "World", person: Optional[str], faction: Optional[str]) -> bool:
    """MAY `person` ADMIT A JOINER INTO `faction`? (B21.63, `16_PESSIMIST_FA_B` edit 3, G3.) `faction` is the Proposition id. Joining is an
    offer the faction's side answers, so the answer is a member's whose seat answers for it: he holds a live `hold` (not in custody) on
    EITHER the faction's `head_seat` (HEAD_SEAT: its holder need be no member, the Confessor's vacant-and-refilled Church is still the Church's
    to admit into) OR a seat of the faction (`seat_faction`) whose grant carries `ADMIT_ACT` while he is a LIVE MEMBER of it (`_committed_to`).
    WHERE THE FACTION HAS NO SUCH SEAT AT ALL -- no authored head seat and no seat of it whose row grants `ADMIT_ACT` (the Guilds, Schoenland,
    Altonia, an unrostered party) -- ANY live member admits. A faction that has such a seat and nobody sitting in it admits nobody. `False`
    for a missing person or a faction the roster does not name. Reads Tenures and offices only (`state/` may not import a Query)."""
    name = FACTION_BY_PROP.get(faction) if faction else None
    if name is None or person not in w.persons or in_custody(w.persons[person].tenures):
        return False
    head = HEAD_SEAT.get(name)
    if head is not None and seat_hold(w, person, head) is not None:
        return True
    # Which seats of the faction ADMIT is the AUTHORED row's (`offices.yaml`'s `remit_acts`), never the `Office` attribute (position `13e`:
    # a grant is read off the holder's own `Tenure.granted_acts`, below, and nothing else reads the live field).
    admitting = [oid for oid in w.offices if seat_faction(w, oid) == faction and seat_admits(oid)]
    if not _committed_to(w, person, faction):
        return False
    if head is None and not admitting:
        return True
    return any(_seat_grants(w, person, oid, ADMIT_ACT) for oid in admitting)


def commands_a_seated(w: "World", actor: Optional[str], via: Optional[str], person: Optional[str]) -> bool:
    """DOES `via` COMMAND `person` BY THE FIRST TWO OF A-22's CLASSES (B21.59)? (i) he is SWORN to the seat (a live `oblige`,
    `sworn_to`), wherever he lives; (ii) he holds a seat OTHER than `via` that `actor`, exercising `via`, may dismiss
    (`may_dismiss`), so whom a seat may order and whom it may dismiss are one relation. The third class, an unseated person in
    its land, is `world_q.commands`' own (it reads where he stands). ONE BODY, TWO READERS: `world_q.commands` composes on it
    and `may_levy` asks it of a SEATED cohort (the A-22 arm), so neither keeps a second copy of the two disjuncts."""
    if person is None or via not in w.offices or person not in w.persons:
        return False
    if is_sworn_to(w, person, via):
        return True
    return any(may_dismiss(w, actor, via, w.offices[t.object]) for t in w.seat_holds(person) if t.object != via)


def _same_area(w: "World", seat_rung: Optional[str], home: Optional[str]) -> bool:
    """ED-SE-0112: levies reach as far as they did. A seat on a chief town's territory reaches the people of the other towns of its old area."""
    area = area_of(seat_rung)
    return area is not None and seat_rung == territory_rung_id(area) and any(area_of(r) == area for r in ancestry(w, home) if home is not None)


def may_levy(w: "World", actor: Optional[str], via: Optional[str], cohort: Optional[str], faction: Optional[str], raising: bool = True) -> bool:
    """MAY `actor`, EXERCISING `via`, PUT `cohort`'s PEOPLE UNDER ARMS FOR `faction`'S ARMY? (B21.59, `06_FA_levy_through_the_seat_B`
    edit 1; A-22.) `faction` is the Proposition id. `may_muster`'s shape: `_seat_grants` (he sits in `via`, the grant carries
    `MUSTER_ACT`, he is not in custody); `seat_faction(via) == faction`; `purview_reaches(via's seat, the rung the cohort LIVES
    in)` (`lives_in`, his own `reside` edge). A-22: the basis is command over the unseated on the seat's ground, so a cohort that
    holds a seat is levied through `via` only if the seat commands him (`commands_a_seated`: sworn to it, or a holder of a seat it
    may dismiss) -- living on its ground is not enough.

    ⚠ NOT HERE: the entry's fifth conjunct, `world_q.raisable_by` (the faction governs where the cohort lives, or the cohort is
    committed to it) -- a Query, which `state/` may not import (`04` §A.2). `_eff_recruit` and `harness/military_menu.py::
    cohorts_raisable` ask it beside this, the one owner of that rule. `False` for a cohort that is no person."""
    if not faction or seat_faction(w, via) != faction or not _seat_grants(w, actor, via, MUSTER_ACT):
        return False
    p = w.persons.get(cohort) if cohort else None
    if p is None or not (purview_reaches(w, w.offices[via], lives_in(p)) or _same_area(w, w.offices[via].rung, lives_in(p))):
        return False
    if raising and _shut_reader is not None and _shut_reader(w, lives_in(p), faction):        # v19 RISING: a risen town raises no soldiers for its lord
        return False
    return not w.seat_holds(cohort) or commands_a_seated(w, actor, via, cohort)


def _committed_to(w: "World", person: Optional[str], fac: str) -> bool:
    """Does `person` hold a LIVE `commit` to the faction Proposition `fac`? `may_muster`'s last conjunct, named once for
    `may_cede`'s two readings of it."""
    return person in w.persons and any(c.kind == "commit" and c.object == fac and c.live
                                       for c in w.persons[person].tenures)


def commands_within(w: "World", actor: Optional[str], seat: Office, rung: Optional[str]) -> bool:
    """ED-SE-0123: DOES `seat` COMMAND `rung` FOR WHOEVER SITS IN IT AS A CASTELLAN DOES: its purview reaches the place (`purview_reaches`), or `actor` stands inside it."""
    return purview_reaches(w, seat, rung) or (at := ground_of(w, actor)) is not None and rung in ancestry(w, at)


def may_cede(w: "World", actor: Optional[str], via: Optional[str], place: Optional[str], *,
             to: Optional[str] = None, yielder: Optional[str] = None,
             holder_faction: Optional[str] = None) -> bool:
    """THE CESSION BASIS, AS ONE PREDICATE (v11 CP-T04-07, AM-C-12): may `actor`, exercising `via`, yield `place` -- open
    the `hold` `to` will own on it, or close the `hold` `yielder` owns?

    `may_warrant`'s shape, four conjuncts, each the ONE owner of its rule:
      1. `via` is a seat the actor SITS in (`seat_hold`);
      2. its GRANT carries `CESSION_ACT` (the `13e` snapshot -- never the office's live field);
      3. the seat's PURVIEW reaches `place` (`purview_reaches`, ruling (4), `04:330` -- asked of the seat), or the actor stands inside it (`commands_within`);
      4. the seat belongs to a faction at all, and the persons named fit the two readings: an OPENING names `to`, a person
         other than the actor who is NOT committed to the seat's faction (a place is yielded to the other side); a CLOSURE
         names `yielder`, a person who IS (the yielding seat's own faction's hold). Exactly one of the two is given.
    `holder_faction`, when given, adds the entry's own conjunct: the seat's faction is that faction -- the exercised seat
    BELONGS TO `holder_faction_of(place)`. ⚠ A CALLER THAT CAN READ A QUERY PASSES IT; THE GATE CANNOT (`state/` may not
    import `queries/`, `containment.py`'s reason), so the write gate asks this predicate without it and `_eff_surrender`
    asks it with it, `seize`'s split of the occupation licence. The gate is therefore the looser reader, never the
    stricter: an act the effect admitted is never killed at the gate by a disagreement about the holder.
    ⚠ WHAT IT DOES NOT DECIDE: that a threat names the place and who made it -- Events, which the gate never reads."""
    if not _seat_grants(w, actor, via, CESSION_ACT) or place is None:
        return False
    fac = seat_faction(w, via)
    if fac is None or (holder_faction is not None and holder_faction != fac):
        return False
    if not commands_within(w, actor, w.offices[via], place):
        return False
    if (to is None) == (yielder is None):
        return False
    if to is not None:
        return to in w.persons and to != actor and not _committed_to(w, to, fac)
    return yielder != actor and _committed_to(w, yielder, fac)


def may_retain(w: "World", actor: Optional[str], via: Optional[str], party: Optional[str]) -> bool:
    """THE RETENTION BASIS, AS ONE PREDICATE (B21b.16, CP-T09-07 (a), AM-F-15): may `actor`, exercising `via`, open the `oblige` `party` will own to
    that seat -- offer `party` service and have it taken?

    `may_determine`'s shape, three conjuncts, each the ONE owner of its rule:
      1. `via` is a seat the actor SITS in and its GRANT carries `RETAIN_ACT` (`_seat_grants`: the `13e` snapshot, never the office's live field,
         and not a holder in custody);
      2. `party` is a PERSON other than the actor (only a person owns an `oblige`, and a man does not retain himself);
      3. `party` does not HOLD `via` (the occupant is not his own seat's obligee, `_req_oblige` clause 3's rule).
    ⚠ WHAT IT DOES NOT DECIDE, AND WHERE THAT LIVES: that the offer was won, which is the fold's draw (a Failure writes nothing, so this is never asked of
    it); that `party` has no oath to `via` already or no ban -- `_eff_retain`'s declines, as `_req_oblige`'s clauses 4 and 5 are for `oblige`."""
    if not _seat_grants(w, actor, via, RETAIN_ACT):
        return False
    if party is None or party == actor or party not in w.persons or is_stand_in(party):
        return False
    return seat_hold(w, party, via) is None


def may_recruit(w: "World", actor: Optional[str], plot: Optional[str], party: Optional[str]) -> bool:
    """THE RECRUITMENT BASIS, AS ONE PREDICATE (B21b.18, CP-T09-09, AM-F-17): may `actor` open the `commit` `party` will own to the plot `plot` -- invite `party`
    into a plot and have it taken?

    Three conjuncts, each the ONE owner of its rule:
      1. `plot` is a plot (`is_plot`) the actor HOLDS (his live `hold`, the maker's, `_mint_utterance`) AND is himself committed to (his live `commit`): a
         man recruits only to a plot that is his own, and a plot he has left (`release`) recruits nobody;
      2. `party` is a PERSON other than the actor (only a person owns a `commit`);
      3. `party` is not the plot's target, the holder it names as its `subject` (a man is not invited to a plot against himself).
    ⚠ WHAT IT DOES NOT DECIDE, AND WHERE THAT LIVES: that the invitation was won (the fold's draw), that `party` is no cohort and holds no commit to it already
    (`_eff_conspire`'s declines)."""
    prop = w.propositions.get(plot) if plot is not None else None
    if not is_plot(prop) or actor not in w.persons or party is None or party == actor or party not in w.persons or party == prop.subject:
        return False
    return any(t.kind == "hold" and t.object == plot and t.live for t in w.persons[actor].tenures) and _committed_to(w, actor, plot)


def _moved(t: Tenure, was: Optional[Tenure]) -> Optional[set]:
    """Which of an existing edge's five non-end fields the write changed; `None` for an edge the
    write OPENED. The ends (`subject`, `object`, `kind`) are not listed: rewriting them is refused
    before this is read (`tenure_write_basis`'s *nothing admits rewriting an edge's ends*).

    ⚠ `term` IS THE FIFTH, AND LEAVING IT OUT WOULD ADMIT A TERM
    REWRITE UNDER EVERY BASIS THAT TESTS `moved`: a `T-o` closure that also shortened the edge's
    term would read as `{"until"}`, a pure closure, and a `conferral` re-grant that also wound a
    term would read as `{"payload"}`. Each basis now sees the term as the change it is."""
    if was is None:
        return None
    return {name for name, now, then in (
        ("since", t.since, was.since), ("until", t.until, was.until),
        ("degree", t.degree, was.degree), ("payload", t.payload, was.payload),
        ("term", t.term, was.term)) if now != then}


def _closes(t: Tenure, was: Optional[Tenure], moved: Optional[set] = None) -> bool:
    """A PURE CLOSURE: an edge that was live before the write, has `until` set after it, and had
    nothing else moved. The one change `cascade`, `T-o` and `T-n` may make -- and the change on the giver's side that
    licenses a `handover` on the receiver's -- and the change a `determination`
    makes to a `detain` or `ban` (each clause reads `closed` the same way). One test for
    every reader, so what counts as *ended in this write* cannot differ between them.

    `moved` is the caller's own `_moved(t, was)`, when it already has one -- `tenure_write_basis`
    computes it the line above its own `_closes` call. `None`
    derives it here, so every other caller is unaffected."""
    if moved is None:
        moved = _moved(t, was)
    return (was is not None and was.until is None and t.until is not None and moved == {"until"})


def tenure_write_basis(w: "World", t: Tenure, was: Optional[Tenure], actor: Optional[str],
                       via: Optional[str], gone: frozenset,
                       released: frozenset = frozenset(), *,
                       born: frozenset = frozenset(),
                       rehomed: frozenset = frozenset(),
                       revoked: frozenset = frozenset(),
                       stopped: frozenset = frozenset(), taken: frozenset = frozenset()) -> Optional[str]:
    """F3's JUDGMENT FOR ONE CHANGED TENURE: the name of the basis that admits it, or `None`.

    `t` is the Tenure as it stands after the write; `was` is a detached copy of it from before, or
    `None` if the write OPENED it. `gone` is every id the same write removed from the world -- the
    existence changes THIS act caused, observed by the store rather than claimed by the caller.
    `born` is its mirror: every id the same write ADDED to the world, observed
    the same way (`World.write` diffs the same collections either side of `apply()`), keyword-only
    and empty by default.
    `released` is every OBJECT on which the same write ended the actor's own live `hold` under
    `T-m` and has not yet handed it on -- computed by `refuse_unauthored` from the batch it holds,
    because this function sees one Tenure and cannot (see `handover` below). Empty by default, so a
    caller judging a Tenure alone gets the answer of every basis but `handover` and `muster`.
    `rehomed` is the PERSONS whose presence this same write re-homes (at least one `contain` purely
    closed and exactly one opened, counted across the batch) -- likewise computed by
    `refuse_unauthored`, which holds the batch; empty by default, so a lone-Tenure caller cannot get
    `muster` either (it admits only a `contain` of a person in `rehomed`).
    `revoked` (v9 IN-31) is the PERSONS whose `hold` on a seat this same write closed under `T-o`,
    where that seat's revocation disposal is a `ban` (`REVOCATION_DISPOSAL`), and who have not yet
    been banned for it -- computed by `refuse_unauthored` likewise; empty by default, so a lone-Tenure
    caller cannot get a revocation's `ban` under `T-o` (below).
    `stopped` (B37.12) is the PERSONS whose access draw this same encounter ended in a Failure -- handed down by
    the write's caller (`World.write`'s keyword), never observed here; empty by default, so every caller that
    predates it is judged as before and only `detention` reads it.

    THE BASES, AND WHAT EACH MAY WRITE -- a basis admits a KIND of change, not any change:

      `T-m`       the actor IS the owner -- `was.subject` for an existing edge, `t.subject` for a
                  new one. Anything the owner does to their own edge EXCEPT open or re-grant a
                  seat-`hold` (never T-m's, even the actor's own -- `conferral`'s alone) or rewind
                  its `term` (`release`, `move`'s legs, `create_record`'s `hold` are what remains)
                  -- a `term` rewrite on an existing edge is `T-n`'s or `renewal`'s to admit, never
                  T-m's (see the clause's own comment). ⚠ The owner is read
                  from BEFORE the write, so an effect cannot make itself the owner by rewriting
                  `subject` and then be admitted as it.
      `T-n`       an ACTORLESS CLOSURE (`until` set, nothing else, no actor) of an edge whose OWN
                  declared `term` -- read from BEFORE the write -- has `matures_at <= w.tick`.
                  The cause is the term itself, so it is CAUSATION-BOUND like `cascade` and reads no
                  seat: `04 §B.8`, *"an actorless row may write `until` only where its cause is
                  the existence change it also caused, OR the maturation of a term declared by
                  the act that opened this Tenure"*. MATTER is its one writer
                  (`loop/matter.py`'s tenure-term branch). ⚠ ACTORLESS ONLY: an ACT closing an
                  edge whose term has come is that actor's act and needs that actor's basis
                  (`T-m`, `T-o`); a term that matured licenses its own lapse, never a stranger's
                  hand. ⚠ The term is read from `was`, so a write cannot shorten a term and then
                  be admitted as its maturation -- and `_moved` lists `term`, so such a write is
                  not a pure closure anyway.
      `cascade`   a CLOSURE (`until` set, nothing else) of an edge whose subject or object is in
                  `gone`. `04 §B.8`: *"`destroy` sets `until` on every Tenure naming the id AND
                  NOTHING ELSE"* -- so the cascade may close and may not open, grade or re-grant.
                  The one basis an ACTORLESS write can meet (S15.3's causation rule), which is how
                  MATTER's death reaches it.
      `T-o`       a CLOSURE of a `hold` on a SEAT, by `may_revoke` -- `via` present, the actor
                  seated in it, and the seat's revocation basis admitting it -- or (B21.69) a re-stamp of
                  its grant that drops an act (a partial revocation), by the same predicate. AND (v9 IN-31,
                  H-100) the revocation's COST: an OPENING of a `ban` whose OBJECT is `via` and
                  whose owner is in `revoked` -- the same write closed his `hold` under `T-o` on a
                  seat whose `REVOCATION_DISPOSAL` is `ban`. One ban per such closure, spent by
                  `refuse_unauthored`. The authority is the one `T-o` judged on the closure, so it
                  is not a thirteenth basis [ASSUMPTION; medium; Jordan to correct; revert: a named
                  basis `revocation`, with its line in `not_yours`' `needs=` text]. ⚠ THE GATE
                  ENFORCES THE MAPPING ONLY FOR A NON-JUDGING `via`: `determination` is asked
                  first and admits any `ban` on a judging `via` for a person its bench holds, so
                  there the mapping is `_eff_revoke`'s alone to keep -- accepted, because that
                  seat could write the same ban by a `determine`, and a conjunct keyed on the
                  act's verb would widen this function's interface for one caller.
      `conferral` an OPENING of a `hold` on a SEAT, or a change to that `hold`'s grant (`payload`)
                  alone that leaves out no act the grant carried, by `may_fill`. The re-grant is `establish`'s re-stamp (`13f`): the grant a
                  seat confers on its holder, written by the authority that may fill the seat. A change that DROPS an act is a
                  partial revocation (B21.69): `T-o`'s, by `may_revoke`, and `revoke`'s `keeps` writes it.
                  Never on a seat whose `FILLED_BY` lacks it (v10 IN-61: an `inheritance` seat), and never for a
                  subject that may not sit (`may_sit`, B21.60: a cohort).
      `claim`     an OPENING of the ACTOR'S OWN `hold` on a seat whose `FILLED_BY` names it, which
                  has no other live `hold`, and whose `successions` title is in `released` -- the
                  actor ended his own `hold` on that title under `T-m` in this same write (v10 IN-61,
                  RS-27: the heir's `succeed`) -- or is a title still held that licenses it: one that
                  passes no seat (B21.16), or any, where the opening is TERMED (v17 L6 (ED-FA-0080)). `may_claim`;
                  causation-bound like `handover`, no seat exercised. Not spent: one title opens every
                  vacant seat naming it.
      `handover`  an OPENING of a `hold` on something that is NOT a seat, whose object is in
                  `released` -- the actor ended their own live `hold` on that object under `T-m`
                  in this same write. `give` is the verb; the basis is general
                  over every non-seat `hold` object. See the block below.
      `renewal`   a change to `term` ALONE on a LIVE `oblige` edge, that pushes a term the edge
                  already carried LATER, by `may_renew` -- `via` IS the seat the edge is on and the
                  actor sits in it: the post paying its establishment's
                  `upkeep` (`_eff_transfer`) winds each paid obligee's clock. AUTHORITY-BOUND like
                  `T-o` (a seat's act through `Act.via`), and NARROWER than every other basis in
                  what it may write: it cannot open, close, grade or re-grant, cannot ADD a term
                  to an edge that had none (payment renews a term; it does not impose one), and
                  cannot SHORTEN one (an earlier `matures_at` is a revocation wearing a receipt,
                  and revocation is `T-o`'s). `oblige` ONLY, because upkeep is what the seat pays
                  those obliged to it (`04 §B.7` call 2: *"the size is whatever the holder admits
                  and the upkeep pays"*); a `hold` on the seat is its holder's own seat and a term
                  on it is not this position's.
      `determination` an OPENING of an edge of a kind some arrangement row `disposes:`
                  (`DISPOSABLE_KINDS`: `oblige`, `detain`, `ban`), or a PURE CLOSURE of a `detain`
                  or `ban` (`RESTRAINT_KINDS`), whose OBJECT is `via` itself and whose owner is
                  someone other than the actor, by `may_determine` -- `via` is a judging seat the
                  actor sits in and its bench's ground holds the owner's home:
                  `determine`'s disposal, *"a determination opens the disposal Tenure on its
                  subject via the seat"* (`21_RECONCILIATION.md:575`). AUTHORITY-BOUND like `T-o`
                  and `renewal`. ⚠ IT MAY CLOSE, ON ONE SIDE AND NARROWLY
                  (#453 §8.3, §10.4 step 3), the two kinds whose
                  holder cannot release them, so a bench (and, with step 5, `pardon`) can end a
                  custody or an exclusion -- and never an `oblige`, which would be the obligee-side
                  closer D-5 refused, nor any other kind. It still cannot grade, re-grant or touch a
                  term on an edge that exists (a second sentence on a bound man is a new edge, and
                  the effect declines one -- one live disposal of a kind per person and seat,
                  `_req_oblige`'s rule). The term an opening carries is the opening act's
                  declaration (T-n), as `_eff_oblige`'s is, so it is the edge's own and not a write
                  this basis judges. AND (v11 CR-35, B21c.02) ITS ELECTION ARM: an OPENING of a
                  `hold` on a seat OTHER than `via`, by `may_elect` -- a bench of the seat's faction
                  filling it (`election`), or ruling between claimants to a vacant throne
                  (`succession`).
      `appeal`    a PURE CLOSURE of a `detain` or `ban` on a seat OTHER than `via`, by `may_appeal` -- the
                  bench `may_determine` admits, a seat of the faction the restraint's arrangement row
                  names in `appeal_to` (`Tenure.arranged_under`). v12 B24a.03 (CR-59, A-39);
                  AUTHORITY-BOUND on `via`. Closing only; the grounds are B27's.
      `warrant`   an OPENING of a `detain` whose OBJECT is a seat, owned by a person other than
                  the actor, by `may_warrant` -- `via` a seat the actor sits in, granted
                  `WARRANT_ACT`, whose purview reaches where the prisoner is. v9 SC-03a, K-52;
                  AUTHORITY-BOUND on `via`, reading Tenures and `state/` readers only. Its producer
                  is `arrest` (v9 IN-12 step 5).
      `field_capture` an OPENING of a `detain` on any seat, and the presence moved (`contain`), owned by a person in `taken` -- the march's own field took them (`loop/effects_combat.py::
                  _eff_march`, handed down on its `Change`). WOUNDS.
      `detention` an OPENING of a `detain` whose OBJECT is `via` (a seat), owned by a person in `stopped`,
                  by an actor sworn to `via` (`is_sworn_to`). B37.12 (A-96/A-97); asked AFTER `warrant`,
                  so a write `warrant` admits keeps its name. Its producer is `capture` on the formed
                  act's Failure (`_eff_capture`'s `_stopped` licence).
      `seizure`   a PURE CLOSURE of another person's `hold` on a RECORD (never a seat's), by
                  `may_seize` -- `via` a seat the actor sits in, granted `SEIZURE_ACT`, whose purview
                  reaches the dispossessed's home. v9 IN-12 step 6; AUTHORITY-BOUND on `via`,
                  reading Tenures and `state/` readers only. The warrant that licenses it is the
                  effect's (`_eff_seize`); the taker's own opening is `T-m`. WIDENED at v9 IN-13 to a
                  `hold` on a RUNG, the purview asked over the rung itself (`may_seize`'s `place`);
                  the occupation that licenses it is the effect's.
      `muster`    a `contain` of ANOTHER person, opened or purely closed, in a write that RE-HOMES
                  him (one or more closures and exactly one opening of his `contain`, counted over
                  the batch), by `may_muster` -- `via` a seat the actor sits in, granted
                  `MUSTER_ACT`, the person holding a live `commit` to the seat's faction. v9 IN-13
                  (K-33, K-52); its producer is `march`'s arrival. The marcher's own legs are `T-m`.
      `cession`   a `hold` on a SETTLEMENT-class Rung (never a seat) OPENED for another person, or purely CLOSED
                  on another's, by `may_cede` -- `via` a seat the actor sits in, granted `CESSION_ACT`, whose
                  purview reaches the place; the opened hold's owner is outside the seat's faction, the closed
                  one's inside it. v11 CP-T04-07 (AM-C-12); AUTHORITY-BOUND on `via`, reading Tenures and `state/`
                  readers only. That the seat IS the place's holder faction and that a siege names the place are the
                  effect's (`_eff_surrender`): `seizure`'s split.
      `founding`  an OPENING of a `contain` edge whose SUBJECT is in `born` -- a thing this same
                  write brought into existence -- and which is that subject's ONLY live `contain`
                  (*"`contain : Rung → Rung`, one parent"*, `rosters.yaml: rung_kinds`' source).
                  `found` mints a Rung and places it in the works' `at`,
                  `add_tenure` enforcing strict ascent. CAUSATION-BOUND, the MIRROR OF `cascade`:
                  the cascade may close an edge through the death of what it names, and nothing
                  else; this may open the edge that places what was just born, and nothing else --
                  not a second parent, not an edge from a thing that already existed, and no kind but `contain`,
                  a person's home (`reside`) and the one house they are raised for (`commit`). See the block at the clause for why it is a basis at all.

    ⚠ JUDGED ON THE WORLD THE WRITE LEAVES. `World.write` asks this after `apply()`, so `T-o` and
    `conferral` read `seat_hold` -- is the actor seated in `via`? -- AFTER the effect ran. `04 §B.8`'s
    *"refused the instant the occupant is not seated"*, read literally: an act that vacates the seat
    it exercises (conferring that very seat closes every `hold` on it, his own included) writes
    nothing else through it. No effect today both vacates its `via` and writes another's edge
    through it, so the reading moves no run; it is stated because the other reading -- occupancy as
    the act FOUND the world -- is defensible and would need `seat_hold` captured before `apply()`.

    ⚠ NOTHING ADMITS REWRITING AN EDGE'S ENDS. A change to `subject`, `object` or `kind` of an
    existing Tenure is a different edge wearing this one's id, and no basis licenses it -- not even
    `T-m`, because the new subject is somebody else's store.

    ⚠ `handover` -- `give` (`ED-IN-0277`). The giver's close is `T-m`. The RECEIVER'S open matches
    none of the other bases: `renewal` pushes an `oblige`'s term and
    opens nothing, `determination` opens only a kind some arrangement disposes
    (`DISPOSABLE_KINDS`: `oblige`, `detain`, `ban` -- never a `hold`), `warrant` opens a `detain`, and
    `founding` admits only a `contain` for a newborn `Rung` --
    it is not the receiver's act, no seat is exercised (`give` is `own`-eligible, `via` is
    `None`), and nothing ceased to exist. So it has its own basis, CAUSATION-BOUND like the cascade
    rather than authority-bound like T-o: *a `hold` opened on an object that is NOT a seat, of the
    same kind and object as an edge the actor OWNED, was live before, and closed under `T-m` in this
    same write*. The authority to open the receiver's edge is the giver's own edge, ended in the
    same act -- so *release-before-mint* (r2 `05` row 6, ⊕ R14) is the GATE'S condition rather than
    the effect's discipline, and a `give` that forgets the release is refused here (`NotYours`,
    store put back) before `hold_force` ever sees two holders. SEATS ARE EXCLUDED: a seat passes by
    its conferral basis, never by its holder handing it on. It does NOT read `via` (no seat is
    exercised), and it is NOT the receiver's own act (`give` is one two-party verb, by
    the giver). ⚠ `hold` ONLY, as the settled rule says: `hold` is the custody edge, one per object
    (`holonic §15`), and so the one edge there is something to hand on; a `commit` or a `tie` is the
    holder's own relation and an ending of one licenses nobody else's opening.
    ⚠ THE CLAUSE IS JUDGED HERE, THE LICENCE IS COMPUTED IN `refuse_unauthored`. This function judges ONE
    changed Tenure and cannot see what the same write did to any OTHER; `gone` carries existence
    removals only, and `until == w.tick` cannot tell this write's closure from an earlier write's in
    the same tick. So `refuse_unauthored`, which holds the whole batch, judges every change first,
    collects the objects of the `hold`s this actor ended under `T-m` (`_closes` -- the same closure
    test `cascade` and `T-o` use), and passes the ones not yet handed on in as `released`. ⚠ ONE
    ENDING HANDS ON ONE EDGE: a write that ends one `hold` and opens two on the same object gets one
    `handover`, and the second opening is refused -- otherwise the gate would admit the two holders
    the basis exists to prevent."""
    opened = was is None
    owner = t.subject if opened else was.subject
    if not opened and (t.subject, t.object, t.kind) != (was.subject, was.object, was.kind):
        return None
    moved = _moved(t, was)
    closed = _closes(t, was, moved)
    seat = w.offices.get(t.object) if t.kind == "hold" else None
    # v19 MOTION: `motion` -- THE COUNT ENDS EVERY MEMBER'S WORD TO THE PLOT: a pure closure of a `commit` to a plot whose motion the actor brought and that is named for this season.
    if closed and was.kind == "commit" and is_plot(w.propositions.get(was.object)) and any(
            d.get("motion") == was.object and d.get("caller") == actor and d.get("due_at") == w.tick for d in w.dates.values()):
        return MOTION_SPENT
    # v19 PARLIAMENT: AND A CARRIED COUNT EMPTIES A POST OF THE REALM: a pure closure of its holder's `hold`, on the day of the motion against them that the count found carried.
    if closed and seat is not None and seat.revocation == COUNTED_BASIS and any(
            d.get("carried") == w.tick and d.get("seat") == was.object and d.get("against") == owner for d in w.dates.values()):
        return MOTION_SPENT
    # ⚠ T-M NEVER ADMITS OPENING OR RE-GRANTING A SEAT-HOLD, EVEN THE ACTOR'S OWN. `owner` on an
    # OPENED edge is read from the write itself (`t.subject`), so "the actor IS the owner" is
    # self-fulfilling for any actor who names themselves the new holder: a bare gate write would let
    # an UNRELATED actor with no via and no purview open a hold on ANY seat naming themselves
    # subject, and let a sole holder re-stamp their own seat's remit (`establish`'s re-grant) the
    # same way. `04:330` -- purview is asked of the SEAT exercised,
    # never the actor -- and a seat's authority over itself is never personal, not even to its own
    # sitting holder: a duke does not grant himself new powers by re-founding his own duchy. A
    # PURE CLOSURE is unaffected -- voluntary resignation of one's own seat (`release`) is still
    # T-m, because closing what you hold is not an act of authority over the seat, it is giving it
    # up. Only `closed` distinguishes the two; `is_seat_hold` alone would also refuse `release`.
    #
    # ⚠ T-M NEVER ADMITS A CHANGE TO AN EXISTING EDGE'S `term`, EITHER. The seat carve-out above is
    # computed only for `t.kind == "hold"` (`seat` is `None` for every other kind), so an `oblige`
    # edge's T-m guard would reduce to bare `actor == owner`: `may_renew`'s own docstring REJECTS "the
    # obligee's own act (T-m) -- a term the servant can extend for himself is not a term," and the
    # bare guard would admit exactly that for ANY term rewrite (extend, shorten, add, remove) an
    # obligee makes on their own edge, bypassing `renewal`'s `may_renew` seat-authorization and its
    # later-only direction. `moved` is what excludes it: T-m admits an owner's own OPENING
    # (`moved is None`) and PURE CLOSURE (`release`, including a convict discharging his own
    # penance), and not a `term` rewrite on an existing edge, which is `T-n`'s or `renewal`'s to admit.
    #
    # ⚠ T-M NEVER ADMITS AN OWNER OPENING OR CLOSING HIS OWN RESTRAINT EITHER:
    # a `detain`/`ban` is the one kind whose holder cannot release it (`RELEASABLE_KINDS`), and a
    # prisoner closing his own at the gate would be exactly that release by another door, or
    # self-opening one a bench had not imposed. Only `determination` (a bench) and `warrant` open one;
    # `determination` (a bench), or `cascade` on a death, closes one -- no effect writes a restraint
    # with the actor as the owner.
    if (actor is not None and actor == owner
            and t.kind not in RESTRAINT_KINDS
            and not (seat is not None and not closed)
            and not (moved and "term" in moved)):
        return T_M
    if closed and (t.subject in gone or t.object in gone):
        return CASCADE
    # THE FOUNDING -- `cascade` read in the other direction. WHY A BASIS OF ITS OWN: the edge
    # `found` opens is `contain : <the new Rung> -> <its parent>`, and S15.1 makes a Tenure its
    # SUBJECT's -- here a Rung, which is nobody's (`World._unowned` holds every such edge). So `T-m`
    # can never admit it (no actor IS a Rung); `conferral`/`T-o` read seats and `determination`/
    # `renewal` read `oblige` edges on `via`; `handover` admits only a `hold` licensed by a closure;
    # and `cascade` admits only CLOSING. The
    # licence is the BIRTH, observed by the store (`born`), never claimed by the caller; the authority
    # to found at all is the precondition's (`found`'s typed cell: the subject is a works the actor
    # holds), which is `may_fill`/`_req_confer`'s split -- the gate observes Tenures, and a works'
    # plan is not one. REJECTED: an authority-bound reading (the actor holds the works naming this
    # parent) -- it would make the gate read a Record's content, which no basis does, and duplicate
    # the precondition in a second owner. ⚠ ONE PARENT, CHECKED ON THE WORLD THE WRITE LEAVES: a
    # write that opened two `contain` edges for one newborn sees each beside the other, and both are
    # refused -- the ladder's *one parent* is a property of the store, not of this effect's habit.
    # ED-FA-0141: a person's home opens with them, on the same terms; and so does the house they are raised for (ED-IN-0652).
    if (opened and (t.kind in ("contain", RESIDE_KIND) or t.kind == "commit" and is_faction_proposition(t.object)) and t.subject in born
            and not any(o is not t and o.kind == t.kind and o.subject == t.subject and o.live
                        for o in w.tenures)):
        return FOUNDING
    # ED-FA-0126: A STAND-IN'S POST. It opens with them (the same licence as their `contain`: the birth), and anyone who may give the post ends it, asking no right to unseat.
    if t.kind == "hold" and is_stand_in(t.subject):
        if opened and t.subject in born and t.object in w.offices:
            return FOUNDING
        if closed:
            return CONFERRAL
    if (closed and actor is None and was.term is not None
            and was.term.matures_at <= w.tick):
        return T_N
    if opened and t.kind == "hold" and seat is None and t.object in released:
        return HANDOVER
    if (not opened and t.kind == "oblige" and t.live and moved == {"term"}
            and was.term is not None and t.term is not None
            and t.term.matures_at > was.term.matures_at):
        served = w.offices.get(t.object)
        if served is not None and may_renew(w, actor, via, served):
            return RENEWAL
    # THE BENCH'S DISPOSAL. Asked only of an edge ON THE SEAT EXERCISED -- the one shape
    # `may_determine` licenses -- so no other seat reaches it. `via is not None` is `may_determine`'s
    # own first conjunct too (`seat_hold`); it is written here as well so the object test cannot
    # match a `None` object on a malformed edge. It OPENS any kind an arrangement row disposes (`DISPOSABLE_KINDS` -- `oblige`, `detain`, `ban`),
    # and it CLOSES (a pure closure, `_closes`) a `detain` or a `ban` only (`RESTRAINT_KINDS`) -- the
    # kinds the holder cannot release himself, so a bench's act is what ends them. NEVER an `oblige`:
    # a bench closing a service disposal would be the obligee-side closer D-5 refused (*"no creditor
    # verb, no `call_in`, no obligee-side closer on an obligation exists or will"*, #453 §8.3), and
    # never a `hold` -- the planted falsifier in `test_u7_remit.py`.
    # B27.11 (PRES §8 part 1; A-38): THE ONE SERVED -- an OPENED imposed `oblige` whose object is a seat other than `via` is the same basis where the row it was opened under `disposes_to: petition`
    # (`data/arrangements.py`): the sentence names the seat the petition names, and which seat that is the effect's (`_eff_determine`, off the docketed petition, which the write takes off the
    # docket and this reads no more). Not a new basis: the writer is the determining judge and `may_determine` is asked unchanged.
    served = (opened and t.kind == UNDECLARED_DISPOSAL and t.imposed and t.object in w.offices
              and (ARRANGEMENTS.get(t.arranged_under) or {}).get("disposes_to") == "petition")
    if (via is not None and (t.object == via or served)
            and ((opened and t.kind in DISPOSABLE_KINDS)
                 or (closed and t.kind in RESTRAINT_KINDS))
            and may_determine(w, actor, via, t.subject, t.arranged_under)):
        return DETERMINATION
    # v12 B24a.03 (CR-59, A-39): THE APPEAL -- a PURE CLOSURE of a `detain` or `ban` on ANOTHER seat than the one exercised, by the bench its row's
    # `appeal_to` names (`may_appeal`). Closing only, as `determination`'s closure is; the closure of an edge ON `via` is `determination`'s above.
    if closed and t.kind in RESTRAINT_KINDS and via is not None and t.object != via and may_appeal(w, actor, via, t):
        return APPEAL
    # v11 CR-35 (B21c.02) step 1: THE ELECTION ARM -- the same basis, the other object. An OPENED `hold` on a SEAT OTHER THAN `via`, for a
    # person `may_elect` admits (the seat vacant but for this edge, its basis opened by the determination, `via` of the seat's faction, and,
    # for an `elected` seat, the party committed to that faction alone). Asked before `conferral` claims the seat-hold below, so a bench that
    # also holds `confer` over the seat is judged as the bench it acts as.
    if (opened and seat is not None and via is not None and t.object != via
            and may_elect(w, actor, via, t.subject, seat, besides=t)):
        return DETERMINATION
    # B21b.16 (CP-T09-07 (a), AM-F-15): THE RETENTION. An OPENED `oblige` on the seat exercised, owned by another person, that is an OATH (not a bench's
    # imposed edge: `determination`'s) -- by a seated holder granted `RETAIN_ACT` (`may_retain`). Opening only: the man's own way out is `release`, `T-m`.
    # B28.03: nor an obedience (`Tenure.sworn`): retaining a man is an oath, and the obedience a `comply` opens is the complier's own act, never a retention.
    if (opened and t.sworn and via is not None and t.object == via
            and may_retain(w, actor, via, owner)):
        return RETENTION
    # B21b.18 (CP-T09-09, AM-F-17): THE RECRUITMENT. An OPENED `commit` to a plot, owned by another person -- by a plotter who holds and is committed to that
    # plot (`may_recruit`). Opening only: the man's own way out is `release`, `T-m`. No `via`: a plot is a person's, not a seat's.
    if opened and t.kind == "commit" and t.object in w.propositions and may_recruit(w, actor, t.object, owner):
        return RECRUITMENT
    # v9 SC-03a, K-52: THE WARRANT. An OPENED `detain` whose object is a SEAT and whose owner the
    # exercised seat may take into custody (`may_warrant`). Not `via`-objected as `determination`
    # is: the custody edge's object is the ISSUING seat (K-17/K-52), which the enforcement seat acts
    # through but does not own. Opening only -- custody ends by the issuing seat's bench under
    # `determination` (`pardon`, v9 IN-12 step 5), never by the arresting hand.
    if (opened and t.kind == DETAIN_KIND and t.object in w.offices
            and may_warrant(w, actor, via, t.subject, t.object)):
        return WARRANT
    # B37.12 (`HAP_C` edit 8, A-96/A-97): THE DETENTION. An OPENED `detain` on the seat exercised, owned by a man whose
    # access draw this encounter ended in a Failure (`stopped`, the caller's), by a man sworn to that seat. After
    # `warrant`, so a write `warrant` admits keeps its name; an oath alone never reaches `warrant` (A-97).
    if (t.kind == "contain" and (opened or closed) and owner in taken) or (opened and t.kind == DETAIN_KIND and t.subject in taken and t.object in w.offices):
        return FIELD_CAPTURE
    if (opened and t.kind == DETAIN_KIND and t.subject in stopped and via is not None and t.object == via
            and t.object in w.offices and is_sworn_to(w, actor, via)):
        return DETENTION
    # v9 IN-12 step 6: THE SEIZURE. A PURE CLOSURE of another person's `hold` on a RECORD -- `seat` is
    # `None` (a `hold` on an Office is `conferral`'s and `T-o`'s alone, so a seat is never seized) and the
    # object is in `w.records` (existence only; the gate reads no content) -- by a seat the actor sits in,
    # granted `SEIZURE_ACT`, whose purview reaches the dispossessed (`may_seize`). Closing only: the
    # seizer's own opening is `T-m`. The warrant that licenses the taking is the effect's to read.
    # v9 IN-13 (#453 §10.4 step 8, the Rung half): it also covers a RUNG -- the same pure closure of
    # another person's `hold` on a RUNG, the seat's purview asked over the rung itself -- a Rung is its
    # own place, a Record is where its holder is (`may_seize`'s `place`). Still never a seat (`seat is
    # None`); whether the seat's faction occupies the rung is the effect's licence, never the gate's.
    if (closed and t.kind == "hold" and seat is None
            and (t.object in w.records or t.object in w.rungs)
            and may_seize(w, actor, via, was.subject,
                          t.object if t.object in w.rungs else None)):
        return SEIZURE
    # v9 IN-13 (#453 §10.4 step 8, K-33 + K-52): THE MUSTER. A `contain` of ANOTHER person, opened or
    # purely closed, where that person's presence is RE-HOMED in this write (`rehomed`: at least one
    # closure and exactly one opening of his `contain`, counted across the batch by
    # `refuse_unauthored`, `handover`'s two-pass shape) -- by a seat the actor sits in, granted
    # `MUSTER_ACT`, for a person committed to the seat's faction (`may_muster`). An eviction with no
    # destination, or a second presence opened beside a live one, is no re-home and is refused.
    if (t.kind == "contain" and (opened or closed) and owner in rehomed
            and may_muster(w, actor, via, owner)):
        return MUSTER
    # v11 CP-T04-07 (AM-C-12): THE CESSION. A `hold` on a SETTLEMENT-class Rung (never a seat: `seat is None`; a Rung of a
    # `march_target_kinds` kind, so a person's own rung and a hearth are no cession's), another person's -- OPENED for a
    # person who is not the actor, or purely CLOSED on one who is not -- by `may_cede`. The faction conjunct (the seat IS the
    # place's holder faction) is the effect's: this gate reads no query. Opening and closing are the two halves of one
    # yielding; the pairing is the effect's, as `seizure` leaves the warrant to `_eff_seize`.
    if (t.kind == "hold" and seat is None and owner != actor and (opened or closed)
            and t.object in w.rungs and w.rungs[t.object].kind in MARCH_TARGET_KINDS
            and (may_cede(w, actor, via, t.object, to=owner) if opened
                 else may_cede(w, actor, via, t.object, yielder=owner))):
        return CESSION
    # v9 IN-31 (H-100): A REVOCATION'S BAN, licensed by the `T-o` closure of the same man's seat-`hold`
    # in this write (`revoked`, computed by `refuse_unauthored`, `handover`'s two-pass shape). Before
    # `if seat is None`: a `ban` is not a seat-`hold`, so `seat` is `None` here.
    if opened and t.kind == BAN_KIND and via is not None and t.object == via and owner in revoked:
        return T_O
    # v19 small offices: A DEAD COMMANDER'S ARMY GOES WITH THE POST. The paper opened on the man just seated on a muster seat whose holder died holding it
    # (`post_army`), by the seat that filled it. [ASSUMPTION; medium; Jordan to correct; revert: drop this arm and `_eff_confer`'s.]
    if opened and t.kind == "hold" and seat is None:
        for h in w.tenures:
            off = w.offices.get(h.object)
            if off is not None and h.kind == "hold" and h.live and h.subject == t.subject and h.since == w.tick \
                    and t.object in post_army(w, off, besides=h) and may_fill(w, actor, via, off):
                return CONFERRAL
    # v19 DEPUTIES: THE DEAD DUKE'S OWN LORD SEAT, opened by whoever takes a head seat of theirs in this same write (`_eff_succeed`).
    if opened and seat is not None and owner == actor and may_sit(w, t.subject) and lord_seat(w, seat) and w.estates:
        dead = last_dead_holder(w, seat.id, besides=t)
        if dead is not None and any(h.kind == "hold" and h.live and h.subject == actor and h.since == w.tick and h.object in HEAD_SEATS
                                    and h.object in w.estates[dead]["objects"] and seat_faction(w, h.object) == seat_faction(w, seat.id) for h in w.tenures):
            return CLAIM
    if seat is None:
        return None
    if closed and may_revoke(w, actor, via, seat):
        return T_O
    # v10 IN-61 (RS-27): THE CLAIM. The actor's OWN `hold` opened on a vacant seat whose title he ended
    # under `T-m` in this same write (`released`, `refuse_unauthored`'s first pass) -- so it is reached on
    # the second pass only, `handover`'s licence read for a seat. Not spent: one title opens every vacant
    # seat that names it (`claimable_seats`), and the seat's own vacancy (`besides=t`) bars a second.
    # B21.16: A TITLE THE CLAIM DOES NOT LAY DOWN (`passes_a_seat` false: a duke's duchy) licenses by being STILL HELD, so it is
    # counted with the ones `released`; a title that exists to pass a seat licenses an outright (untermed) taking only by its closure
    # in this write. v17 L6 (ED-FA-0080): a TERMED taking (a half-won claim) is licensed by it still held, and keeps it.
    # B21.60: A SEAT IS HELD BY AN INDIVIDUAL -- `may_sit` of the subject of the opened seat-`hold`, on both openings (`claim`'s subject
    # is the actor, `conferral`'s the conferee). An existing edge's payload re-grant (`establish`'s re-stamp) opens no seat-hold: unchanged.
    if opened and owner == actor and may_sit(w, t.subject) and may_claim(
            w, actor, seat, set(released) | {s.object for s in w.seat_holds(actor) if not s.kept and (t.term is not None or not passes_a_seat(w.offices[s.object]))},
            besides=t):
        return CLAIM
    # B21.69 (`IS-B3-FA-07`, A-105): A REDUCTION OF A SITTING HOLDER'S GRANT IS A PARTIAL REVOCATION. A re-stamp of a live seat-`hold` that is
    # nothing but its payload and leaves out an act the grant carried is the holder's seat cut short, so it is `T-o`'s -- `may_revoke`, the one
    # predicate a whole strip asks -- and never `conferral`'s: the authority that may FILL a seat may widen a grant, and may not narrow one it
    # could not revoke. The verdict is final here (`None` where `may_revoke` refuses), so the `conferral` return below is never reached for a cut.
    if (not opened and t.live and moved == {"payload"}
            and set(was.granted_acts) - set(t.granted_acts)):
        return T_O if may_revoke(w, actor, via, seat) else None
    if ((opened and may_sit(w, t.subject)) or moved == {"payload"}) and may_fill(w, actor, via, seat, besides=t):
        return CONFERRAL
    return None


def refuse_unauthored(w: "World", changes: list, actor: Optional[str], via: Optional[str],
                      gone: frozenset, born: frozenset = frozenset(), *,
                      stopped: frozenset = frozenset(), taken: frozenset = frozenset()) -> list:
    """Every `(t, was)` in `changes` that NO basis admits, as `(t, was)` pairs -- `[]` admits all.
    `born` is passed through to every judgment, for `founding`; `stopped` likewise, for `detention` (B37.12).

    Asked by `World.write` after `apply()` and before anything is traced as written. It returns
    rather than raises so the store can put the tenures back FIRST: the refusal is only honest if
    the edge it refused is as it was (`NotYours`' own raise is `World.write`'s, via `not_yours`).

    TWO PASSES, BECAUSE ONE BASIS SPANS TWO TENURES. The first judges every change
    on its own -- the bases that need nothing but the change, the actor, `via`, `gone`,
    `born` and `rehomed` (every basis but `handover`; none of them reads another CHANGE of
    the batch -- `founding`'s one-parent check reads the store the write left, which holds them).
    From those verdicts it takes the `handover` licence: the object of every `hold` this actor
    ENDED under `T-m` in this write, counted. The second re-judges only what the first refused,
    now with the licence, and spends one unit of it per `handover` it admits. The two passes are
    exact rather than approximate: `handover` admits only an OPENED edge, which `T-m` never admits
    for anyone but the actor, and the licence is read off `T-m` closures, which never depend on it.
    v9 IN-31 (H-100) READS A SECOND LICENCE OFF THE SAME FIRST PASS: `revoked`, the owner of every
    seat-`hold` closed under `T-o` whose seat's `REVOCATION_DISPOSAL` is `ban`, counted; the second
    pass passes it too, and spends one unit per `ban` it admits under `T-o`. Exact for the same
    reason: the ban arm admits only an OPENED `ban`, and the licence is read off closures of `hold`s.
    ⚠ THE LICENCE IS COMPUTED HERE AND NOT IN `World.write`: *which change was a `T-m` closure* is a
    judgment, and the store observes changes and never judges them -- the split this module's G3
    header states.

    ⚠ `closes` IS A NAMED LIST, NOT AN EFFICIENCY FIX: `closed` is a named, reused value inside the
    `zip` loop below rather than re-spelled inline. `_closes` still runs twice per change (once inside
    `tenure_write_basis`, once here); removing the pair would need `tenure_write_basis` to return
    `closed` alongside its basis, a signature change to the write gate's own judgment function."""
    closes = [_closes(t, was) for t, was in changes]
    # v9 IN-13: THE `muster` LICENCE, read off the batch BEFORE any judgment, because it is a
    # property of the WRITE, never of one edge: whose presence this write re-homes -- a person with
    # at least one `contain` purely closed and EXACTLY ONE `contain` opened in it. Read off the
    # changes alone (no verdict), so unlike `handover`'s it needs no second pass.
    c_open = Counter(t.subject for t, was in changes if was is None and t.kind == "contain")
    c_shut = Counter(was.subject for (t, was), closed in zip(changes, closes)
                     if closed and was.kind == "contain")
    rehomed = frozenset(s for s, n in c_open.items() if n == 1 and c_shut[s] >= 1)
    bases = [tenure_write_basis(w, t, was, actor, via, gone, born=born, rehomed=rehomed, stopped=stopped, taken=taken)
             for t, was in changes]
    released = Counter(was.object for (t, was), basis, closed in zip(changes, bases, closes)
                       if closed and basis == T_M and was.kind == "hold")
    # v9 IN-31 (H-100): THE REVOCATION LICENCE, `released`'s shape -- the OWNER of every seat-`hold`
    # this write closed under `T-o` on a seat whose disposal is a `ban`. `.get`, so a hand-mutated
    # conferral off the mapping grants nothing and does not raise here. A `confer` displacing an
    # appointed incumbent earns one too and never spends it: `_eff_confer` opens no ban (A1's answer).
    revoked = Counter(was.subject for (t, was), basis, closed in zip(changes, bases, closes)
                      if closed and basis in (T_O, MOTION_SPENT) and was.kind == "hold" and was.object in w.offices
                      and revocation_disposal(w.offices[was.object]) == BAN_KIND)
    refused = []
    for (t, was), basis in zip(changes, bases):
        # `+released` is the Counter with its spent (zero) entries dropped: what is left to hand on.
        if basis is None and (+released or +revoked):
            basis = tenure_write_basis(w, t, was, actor, via, gone, frozenset(+released),
                                       born=born, rehomed=rehomed, revoked=frozenset(+revoked),
                                       stopped=stopped, taken=taken)
            if basis == HANDOVER:
                released[t.object] -= 1
            elif basis == T_O:          # only the ban arm can answer `T-o` on a second pass
                revoked[t.subject] -= 1
        if basis is None:
            refused.append((t, was))
    return refused


# [JUSTIFIED: a MESSAGE LENGTH, not a game value -- how many refused edges a `NotYours` names before it counts the rest; nothing in the model reads it]
_NAMED_IN_MESSAGE = 4


def not_yours(refused: list, actor: Optional[str], via: Optional[str], record_kind: str,
              fieldname: str, why: Optional[str] = None) -> NotYours:
    """The `NotYours` for a write whose `refused` changes no basis admitted -- built here so the
    message and the law live once. `why` replaces "wrote Tenures it has no basis for" (and the list
    of bases) for a refusal that is NOT a lack of basis: CR-06 refuses an edge an effect's body moved
    before it returned its `Change`, however lawful the same edge would have been inside `apply`."""
    shown = ", ".join(
        f"{t.id} ({t.kind} {('owned by ' + (was.subject if was is not None else t.subject))}"
        f" on {t.object}, {'opened' if was is None else 'changed'})"
        for t, was in refused[:_NAMED_IN_MESSAGE])
    more = (f" and {len(refused) - _NAMED_IN_MESSAGE} more"
            if len(refused) > _NAMED_IN_MESSAGE else "")
    who = (f"a ({record_kind}, {fieldname}) write by {actor or 'no actor'} "
           f"{('exercising ' + via) if via else 'exercising no seat'} ")
    if why is not None:
        return NotYours(
            f"{who}{why}: {shown}{more}", "F3",
            needs="the mutation deferred into the returned Change's `apply`, where F3 judges it "
                  "(CR-06, H-137)",
            law="04 §C.2 F3 / AX-4 clause 2, applied to the effect's own body (CR-06, H-137) -- a "
                "Tenure moves only inside `Change.apply`, where F3 judges it; an edge moved "
                "earlier is outside the gate's window, so it is refused whole, lawful or not")
    return NotYours(
        f"{who}wrote Tenures it has no basis for: {shown}{more}", "F3",
        needs=f"{T_M} (the actor owns the edge), {T_O} (via present, the actor seated in it, the "
              f"seat's revocation basis reaching it; or a `ban` on via opened in the same write "
              f"that so closed the man's `hold` on a seat whose revocation disposal is a ban -- "
              f"one ban per closure), {CONFERRAL} (via's purview over a seat "
              f"that declares a conferral basis), {CASCADE} (the edge names something this "
              f"same write removed), {HANDOVER} (a `hold` on something that is not a seat, "
              f"opened in the same write that ended the actor's own live `hold` on it -- one "
              f"opening per ending), {T_N} (an actorless closure of an edge whose own declared "
              f"term has matured), {RENEWAL} (a live `oblige` edge's term pushed later, by "
              f"its seat's own seated holder exercising it), {DETERMINATION} (an edge of a "
              f"kind some arrangement disposes opened -- or a `detain`/`ban` closed -- on the "
              f"judging seat exercised, for a person its bench's ground holds), {APPEAL} (a "
              f"`detain`/`ban` on another seat closed, by a bench of the faction its arrangement row's "
              f"`appeal_to` names), {RETENTION} (a "
              f"sworn `oblige` to the seat exercised opened for another person, by a holder "
              f"granted `{RETAIN_ACT}`), {RECRUITMENT} (a `commit` to a plot opened for "
              f"another person, by a plotter who holds and is committed to that plot), {WARRANT} (a "
              f"`detain` opened on a seat, for a person the exercised seat's purview reaches, by "
              f"a holder granted `{WARRANT_ACT}`), {DETENTION} (a `detain` opened on the "
              f"exercised seat, for a person this encounter's access draw stopped, by a man sworn "
              f"to that seat), {FIELD_CAPTURE} (a `detain` opened on a seat, for a person this march's field took), {SEIZURE} (another person's `hold` on a "
              f"Record or a Rung closed, by a holder granted `{SEIZURE_ACT}` whose exercised "
              f"seat's purview reaches the object's place), {MUSTER} (another person's "
              f"`contain` re-homed, by a holder granted `{MUSTER_ACT}`, for a member of the "
              f"exercised seat's faction), {CESSION} (another person's `hold` on a settlement "
              f"opened for, or closed on, a person across the exercised seat's faction line, by a "
              f"holder granted `{CESSION_ACT}` whose seat's purview reaches the place), "
              f"{FOUNDING} (a `contain` opened for a thing this same write brought into "
              f"existence, its only parent), or {CLAIM} (the actor's own `hold` opened on a vacant "
              f"seat whose `successions` title he ended in the same write, or still holds where the opening is termed)",
        law="04 §C.2 F3 / AX-4 clause 2 -- the owner is the value's ONLY writer, and a non-owner "
            "writes only under a declared basis. Per-verb eligibility enforced this by "
            "CONVENTION until G3; a revocation with no seat in Act.via is refused here, so 'a "
            "superior may revoke' cannot degrade into 'anyone with a remit string'")


# The write classes in which ANY `Tenure` row may be written, DERIVED from the matrix rather than
# listed: `World.write` observes the tenure store around `apply()` only for a write in one of these.
# A write in any other class cannot LAWFULLY write a Tenure at all -- that is S30's matrix refusing,
# not F3 -- so F3 is not asked of it. ⚠ THE BOUND, STATED: a Tenure mutated INSIDE a CALENDAR or
# INTERIOR write is outside this observation. It is also outside the matrix's, because the matrix
# checks the pair a write DECLARES, not what its closure touches -- no step does that today (every
# CALENDAR closure fires a Date or forms a docket item, every WITNESS closure appends a claim to a
# ledger; `loop/calendar.py`, `loop/witness.py`), and the day one does, this set is
# where to widen F3's watch.
TENURE_WRITE_CLASSES = frozenset(
    row.write_class(step) for (kind, _f), row in MATRIX.items() if kind == "Tenure"
    for step in row.steps)


# =================================================================================================
# G4 -- F9 AT THE GATE. `04 §C.2`, verbatim:
#
#     before = get(); store._set(); after = get()               -- THE GATE APPLIES THE WRITE
#     before == after                     or raise NoOpReceipt  -- ⚠ F9 · see PART D row 5
#
# ⚠ THE SECOND LINE'S `or` READS INVERTED, AND WHAT IS BUILT IS WHAT ITS PROSE SAYS. `04:559-564`
# and PART D row 5 both state it the one way: *"The gate now refuses `before == after` at the
# write, so the receipt is never minted"*. EQUAL raises.
#
# THE CONTRACT OF EVERY EFFECT IN `loop/effects.py`: it returns a `Change` -- the SUBJECTS it writes,
# named before it runs, and the write. `World.write` reads every subject, applies the write, reads
# them again, and mints a receipt for each subject that moved and for no other, so an effect cannot
# name an id it never changed and obtain a gate-minted receipt (`ID-9`'s own worked example, `state/
# log.py`'s provenance check asking only WHO minted it). None moved: `NoOpReceipt`, and the fold turns
# it into the row's refusal.
#
# WHAT `get()` READS -- ONE RULE, THREE SUBJECT SHAPES, OWNED BY `World.state_of`:
#
#   `entity`  an id in one of `World._STATE_COLLECTIONS`: present-or-absent, and the entity's
#             `_entity_digest` -- THE SAME per-entity bytes `World.content_hash` folds, so a
#             subject has moved exactly when the content hash can see that it moved. `fields=`
#             narrows the read to named attributes; the effects that move one attribute use it
#             (`rg 'fields='` over `loop/effects_*.py` and `loop/resolve.py`; `kill / wound`'s
#             docstring says why).
#   `edge`    a Tenure, by IDENTITY. Not read here at all: it has moved iff G3's observation of the
#             tenure store (`World._tenure_changes`) lists it -- changed or opened. The snapshot G3
#             already takes is reused rather than a second one taken (the plan's own conflict
#             note: G4 composes with F3's observation, it does not duplicate it).
#   `staged`  a cell of `S27.3`'s sum-then-clamp-once accumulator (`World.stage`): the net
#             delta staged on it so far. An act's `work` moves it iff its delta is non-zero; the
#             accumulator's own write at the end of RESOLVE then moves the SITE, and that is where
#             the clamp can turn a staged delta into no change at all.
# =================================================================================================


class NoOpReceipt(Forbidden):
    """`04 §C.2` F9 / PART D row 5: a write whose every subject reads the same after it as before.

    ⚠ A `Forbidden`, ON `NotYours`' PRECEDENT AND FOR ITS REASON. The call was well-formed and the
    row, step, class and F3 all admitted it; what refuses it is `ID-9` -- *a success Event for a
    write that did not happen* -- made a property of the write rather than of the append. That is a
    law refusing. `loop/resolve.py` catches it at the fold boundary and emits the row's own
    `emits_on_refusal` (the same refusal an effect that declined has always produced), so in a
    season it is never seen as an exception; a probe that writes a `Change` by hand meets it raw.

    ⚠ ITS OWN CLASS, SO A TEST CAN TELL IT FROM `NotYours`. Both are raised after `apply()`, and
    F3 is asked FIRST: an unauthorized Tenure write is refused and PUT BACK as `NotYours` even when
    no declared subject moved, so an effect cannot launder an unlawful edge write as a mere no-op
    (a no-op refusal would otherwise leave the unlawful edge standing)."""


# `Subject.ref`'s three tags. What each reads is `World.state_of`'s; the block above says why.
ENTITY = "entity"
EDGE = "edge"
STAGED = "staged"

# CP-T02-01: THE TWO KINDS A DEATH EARNS PER SUBJECT -- the dead person's `person.died` and each emptied
# seat's `tenure.closed` (`death_subjects`). `PERSON_DIED` is spelt once in `data/rosters.py` and read here; `TENURE_CLOSED` is spelt once here, as `loop/effects_governance.py` spells the
# kinds its subjects earn; the fold's derived roster (`data/verbs.py::EVENT_KINDS`) still refuses either
# at emission if no column declares it.
TENURE_CLOSED = "tenure.closed"
DEATH_KINDS = (PERSON_DIED, TENURE_CLOSED)


@dataclass(frozen=True, eq=False)
class Subject:
    """ONE THING A WRITE NAMES: what a receipt will name (`id`), what the gate reads before and
    after (`ref`), and which of the row's `emits:` kinds it earns if it moves (`earns`).

    `earns=None` is the plain-list contract every effect had before per-kind earning existed: the
    subject earns EVERY kind the row declares. A named kind earns only that one -- `confer` opens
    one edge (`tenure.opened`) and closes another (`tenure.closed`), and conferring onto an unheld
    office must not publish a closure that did not happen.

    `eq=False`: a subject holding a Tenure compares by identity, as the Tenure store does (two
    Tenures may share an `id`; `World._tenure_changes` says so).

    ⚠ CP-T02-01 / HR-1: `earns` MAY NAME SEVERAL KINDS (a tuple), AND THAT IS THE FORM HR-1's SENTINEL
    TOOK. A non-empty `earned` set drops every declared kind no subject named (`loop/resolve.py::_fold`),
    so once a death names its own kinds (`person.died`, and `tenure.closed` on each seat it empties,
    `death_subjects`) every OTHER subject of the same write must name its kinds too, or a dead loser's
    `person.died` silences `field.lost`, `field.won` and `army.arrived`. An "all kinds" sentinel cannot be
    that name: a band declaring `person.died` would then publish a death on every write a sentinel
    subject moved, dead or not. So every subject of a death-capable write names its kinds, and a dead
    loser names two (`field.lost` and `person.died`), which one kind per subject cannot say.
    [ASSUMPTION; medium; Jordan to correct; revert: the plan's "explicit all-kinds sentinel" form.]"""

    id: str
    ref: tuple
    earns: Optional[str | tuple] = None
    # CP-T03-02: WHAT THE WRITE LEAVES THE SUBJECT AS, as `data/requires.py::Observation`s -- the value the
    # effect WRITES, never a pre-write read. They ride, through `loop/resolve.py::_fold`, the Event of each
    # kind this subject earns, beside the precondition's reads on `Event.observed`, so WITNESS deposits them
    # by its shipped `observation_deposit_mode` with no new channel. Only a subject that MOVED contributes:
    # the fold reads them off the gate's receipts. `()` on every subject but `_eff_kill`'s wounded parties.
    observed: tuple = ()

    @property
    def kinds(self) -> tuple:
        """The kinds this subject earns if it moves, as a tuple: `()` for `None` (the plain-list
        contract: it narrows nothing), one kind, or the several it names. A `None` subject may not
        sit beside a named one: `Change` refuses the mix at construction (H-141)."""
        if not self.earns:
            return ()
        return (self.earns,) if isinstance(self.earns, str) else tuple(self.earns)

    @classmethod
    def entity(cls, store: str, eid: str, earns: Optional[str | tuple] = None,
               fields: Optional[tuple] = None, observed: tuple = ()) -> "Subject":
        return cls(eid, (ENTITY, store, eid, tuple(fields) if fields else None), earns, tuple(observed))

    @classmethod
    def edge(cls, t: Tenure, earns: Optional[str | tuple] = None) -> "Subject":
        return cls(t.id, (EDGE, t), earns)

    @classmethod
    def seat(cls, t: Tenure) -> "Subject":
        """CP-T02-01: A SEAT `hold` CLOSED BY A DEATH, read as an edge (it moved iff G3's observation
        lists it, `edge`'s rule) and NAMED BY THE OFFICE IT WAS ON (`t.object`), not by the Tenure's
        own id. THE CARRIER CHOICE: the receipt is what WITNESS deposits a claim about
        (`epistemic.claim_subjects`), and a dead holder's `hold` leaves the owner-first store with him
        (`World.tenures` iterates `persons`), so `_public_edge_ends` can no longer expand its id into
        the seat. The Office id on the receipt is the seat itself: no Claim field, no Event field and
        no world stamp is added. It earns `tenure.closed` alone.

        ⚠ THE ONE RECEIPT WHOSE SUBJECT IS NOT THE RECORD WRITTEN, AND IT DEPARTS FROM A PINNED RULE ON
        PURPOSE. `loop/effects_governance.py::_eff_confer` keeps its Receipts on
        the TENURE'S OWN ID "after a rejected alternative" (a Receipt must name what was ACTUALLY written;
        `epistemic.py` states the same, `tests/test_season_shape.py` pins it for `confer`). A seat Receipt
        names the OFFICE with the write's own field (`body`/`exists`), which is no write on an Office. The
        reason is the alternative's cost: a
        dead man's Tenures leave `World.tenures` with him, so a Receipt on a Tenure id cannot be expanded to
        the seat by `_public_edge_ends`; that is H-206's option (b), which is not built.
        Its one known misreader is `harness/arc.py::_Records.of`; `read_arcs` skips a seat Receipt on a
        `tenure.closed` Event (nothing in the game reads it, so no hash depends on it).

        B09.22 (IN-58's carrier): THE SEAT CARRIES ONE Observation, `(seat, "hold", <the holder>)`, the value
        the write leaves (CP-T03-02's rule), so the Event it earns carries it on `Event.observed` and WITNESS
        deposits it by its shipped mode. It is the pairing IN-58 lacked -- a claim that names the dead holder
        WITH the seat, which `(seat, tenure.closed, True)` and `(victim, person.died, True)` could not say --
        carried by the existing channel; no Claim, Event or World field is added. The predicate `hold` is the
        closed edge's own kind (`t.kind`, `hold` for every seat `World.seat_holds` returns), derived from the
        form (`data/requires.py::Observation`); no claim reader is keyed on a `hold` predicate (the grep:
        `person_q.py` and `decision/` compare Tenure kinds only). [ASSUMPTION; medium; Jordan to correct; revert: `observed=` here]"""
        return cls(t.object, (EDGE, t), TENURE_CLOSED, (Observation(t.object, t.kind, t.subject),))

    @classmethod
    def staged(cls, record_kind: str, eid: str, fieldname: str) -> "Subject":
        return cls(eid, (STAGED, (record_kind, eid, fieldname)), None)


@dataclass(frozen=True, eq=False)
class Change:
    """WHAT AN EFFECT HANDS THE GATE: the subjects it writes, NAMED BEFORE IT RUNS, and the write.

    The gate calls `apply()` between its two reads -- *"the gate applies the write"* (S30.2) is
    literal for the fold. `apply` still mutates through the store's own methods (`add_tenure`,
    `remove_person`, `_grant_remit`), because those are the one owners of their rules; what moved
    is WHO DECIDES WHETHER IT HAPPENED. An effect says what it will write; the gate says whether it
    did.

    ⚠ THE BOUND, STATED RATHER THAN IMPLIED. `apply` is still a closure, so an effect can mutate
    something it did not name. The gate sees two things it did not declare: every Tenure (G3's
    observation, which F3 judges and a no-op refusal PUTS BACK), and nothing else. An undeclared
    mutation of a non-Tenure entity is as invisible to F9 as it was to everything before it;
    `H-130` is the same class one step over.

    ⚠⚠ AND THE BOUND ITSELF HAS A BOUND (`H-137`). "The
    gate sees ... every Tenure" is true only of what runs INSIDE `apply`. The effect that BUILDS
    this `Change` runs earlier, before `World.write` (and its tenure snapshot) is ever reached
    (`loop/resolve.py::_apply_write`) -- a mutation made there, before this object is even
    constructed, is invisible to F3 as well as F9, not merely to F9. Every shipped effect defers
    its mutation into `apply`. CR-06: `World.effect_body_observed` (called from `_apply_write`)
    snapshots the tenure store and each entity's field values around the effect call and refuses
    what the body moved (H-137; a mutable value mutated in place escapes it)."""

    subjects: tuple
    apply: Callable[[], None]
    # CP-T03-02: the per-party ending a fight's band Events carry (`Event.ending`); `()` for every effect
    # that is not a fight's. The gate does not read it -- the fold copies it onto the act's success Events.
    ending: tuple = ()
    # S-R04.c6.01: THE READS A DECLINED CHANGE GIVES AS ITS REASON (`declined`); the fold puts them on the act's refusal Event beside the reads that admitted it. `()` on a change that writes.
    why: tuple = ()
    # B27.34: THE EVENTS THE WRITE WAS OCCASIONED BY, beyond the act and its scene's occasion -- ids the log already holds, which the fold appends to the success Events' `causes`
    # (`loop/resolve.py::_fold`). `()` for every effect that cites none, so those Events are byte-identical. The gate does not read it.
    causes: tuple = ()
    # WOUNDS: the persons a lost field took, whose `detain` edges this Change opens: `field_capture`'s licence, handed to the gate as `stopped` is.
    taken: frozenset = frozenset()

    def __post_init__(self) -> None:
        # H-141: `_fold` reads an EMPTY `earned` set as "every declared kind", so one named subject
        # beside a `None` one would silently drop what the `None` subject earns. HR-1's rule (see
        # `Subject`): every subject of a write names its kinds, or none does.
        named = [s for s in self.subjects if s.kinds]
        plain = [s for s in self.subjects if not s.kinds]
        if named and plain:
            raise InstrumentDefect(
                "a `Change` mixes subjects that earn every declared kind (`earns=None`: "
                f"{[s.id for s in plain]}) with subjects that name theirs "
                f"({[(s.id, s.kinds) for s in named]}); the named kinds would silence the rest in "
                "`loop/resolve.py::_fold`. Name the kinds of every subject, or of none (H-141).")


def _nothing() -> None:
    return None


# AN EFFECT THAT DECLINES WRITES NOTHING: no subjects, nothing applied. The gate raises
# `NoOpReceipt` on it like on any other write that moved nothing, so "the effect declined" and "the
# effect ran and changed nothing" reach the fold through ONE channel and emit ONE refusal.
NO_CHANGE = Change((), _nothing)


def declined(*why: "Observation") -> Change:
    """S-R04.c6.01: `NO_CHANGE` THAT SAYS WHY. The effect writes nothing, so the fold emits the row's `write`-clause refusal as it does for `NO_CHANGE`; `why`, the `Observation`s of the reason,
    ride that Event (`loop/resolve.py::_fold`). A decline whose reason a witness cannot read off the admitting reads (they all passed) names it here."""
    return Change((), _nothing, why=tuple(why))


def death_subjects(w: "World", who: str, earns, fields: Optional[tuple] = None) -> tuple:
    """CP-T02-01: WHAT A DEATH WRITE NAMES, ONCE FOR ITS THREE WRITERS (`_eff_kill`, `_eff_march`'s
    `total` arm, MATTER's `_die`): the dying person, earning `earns` plus `person.died`, and every
    seat `hold` of his that the cascade will close (`World.seat_holds`), each a `Subject.seat` earning
    `tenure.closed`. Named BEFORE the write, as every subject is (G4); `World.remove_person` closes
    exactly these holds inside the same `apply()` and returns them. Only Office holds earn: Records,
    Rungs and the other edges the cascade closes are not named (R4).

    `earns` is the person's OWN kinds besides the death (a band's kinds, `own_kinds`), `None` or `()`
    for none."""
    own = (earns,) if isinstance(earns, str) else tuple(earns or ())
    person = Subject.entity("persons", who, earns=tuple(dict.fromkeys(own + (PERSON_DIED,))),
                            fields=fields)
    return (person,) + tuple(Subject.seat(t) for t in w.seat_holds(who) if not t.kept)      # a seat they kept for another falls empty for nobody


def own_kinds(declared) -> tuple:
    """A band's declared kinds less the two a death earns per subject (`DEATH_KINDS`): what a subject
    that moved earns as the band's own outcome, so a band declaring `person.died` publishes it only
    where `death_subjects` named a death (HR-1)."""
    return tuple(k for k in declared if k not in DEATH_KINDS)


def no_op(still: list, actor: Optional[str], record_kind: str, fieldname: str) -> NoOpReceipt:
    """The `NoOpReceipt` for a write none of whose `still` subjects moved -- built here so the
    message and the law live once, on `not_yours`' pattern."""
    shown = ", ".join(s.id for s in still[:_NAMED_IN_MESSAGE])
    more = f" and {len(still) - _NAMED_IN_MESSAGE} more" if len(still) > _NAMED_IN_MESSAGE else ""
    return NoOpReceipt(
        f"a ({record_kind}, {fieldname}) write by {actor or 'no actor'} changed nothing: "
        f"{('every subject it named reads the same after it -- ' + shown + more) if still else 'it named no subject'}",
        "F9",
        needs="a write that moves at least one subject it names",
        law="04 §C.2 / PART D row 5 (F9) -- `before == after` is refused AT THE WRITE, so the "
            "receipt is never minted: a success Event for a write that did not happen is ID-9, "
            "and a receipt minted by the gate for it passes every append-side check")


class _Window:
    """The write currently authorized to mint. Not a `Token` -- a token is the authority to ASK for
    a write; this is the record that one was granted, and it is what `mint` checks."""

    # roster-exempt: MECHANISM -- `__slots__` names THIS CLASS'S OWN ATTRIBUTES, as on
    # `carriers.Sensation` and `View`. It is a Python language construct, not a definition of
    # anything in the game, and moving it to `rosters.yaml` would make the attribute list of a
    # private helper into game data.
    __slots__ = ("record_kind", "fieldname", "wclass", "tick")

    def __init__(self, record_kind: str, fieldname: str, wclass: str, tick: int) -> None:
        self.record_kind, self.fieldname = record_kind, fieldname
        self.wclass, self.tick = wclass, tick

    def __repr__(self) -> str:
        return f"({self.record_kind}, {self.fieldname}) {self.wclass} @t{self.tick}"


class Gate:
    """Mints receipts, and remembers which ones it minted."""

    # roster-exempt: MECHANISM -- as above; these are the gate's own private attributes.
    __slots__ = ("_serial", "_minted", "_open")

    def __init__(self) -> None:
        self._serial = 0
        # serial -> the EXACT object handed out. The log checks identity against this, so a
        # forged receipt carrying a real serial is a different object and does not match.
        self._minted: dict[int, Receipt] = {}
        self._open: Optional[_Window] = None

    # -- the window -----------------------------------------------------------------------
    def opening(self, record_kind: str, fieldname: str, wclass: str, tick: int) -> None:
        """Called by `World.write` as it begins an authorized write, and by the harness's
        `probes.py::apparatus_receipt`, which opens a window only when none is open."""
        self._open = _Window(record_kind, fieldname, wclass, tick)

    def close(self) -> None:
        """Called by `World.write`'s own `finally`, unconditionally, at the end of every write --
        not only at a step barrier (`H-131`). A window left open past its own
        write would let a LATER write's first hand-built change mint against this one's instead."""
        self._open = None

    @property
    def is_open(self) -> bool:
        return self._open is not None

    # -- the mint -------------------------------------------------------------------------
    def mint(self, subject: str, mode: str, driver: str,
             field: Optional[str] = None, delta: Any = None, spec: Any = None) -> Receipt:
        """Issue a receipt for the write currently open. Raises outside a window."""
        if self._open is None:
            raise Forbidden(
                f"no gate write is open, so there is nothing to issue a receipt for "
                f"(subject {subject!r}, field {field!r})", "S16",
                needs="a `World.write(...)` that has begun",
                law="a Receipt asserts THE GATE WROTE THIS. Minting one with no write behind it "
                    "is the ID-9 fabrication the type exists to prevent, committed at the mint")
        self._serial += 1
        r = Receipt(subject, mode, driver, field, delta, spec, serial=self._serial)
        self._minted[self._serial] = r
        return r

    def issued(self, change: Any) -> bool:
        """True only for a receipt THIS gate handed out -- identity, never equality.

        ⚠ `is`, NOT `==`. `Receipt` is a dataclass, so `==` compares the six fields, and a forged
        receipt copying a real one's serial and values would compare equal to it. The object is
        the credential; a copy of a credential is not one.
        """
        if not isinstance(change, Receipt):
            return False
        return self._minted.get(change.serial) is change

    def __repr__(self) -> str:
        return f"Gate({self._serial} minted, window={self._open!r})"
