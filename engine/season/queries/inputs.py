"""`queries/inputs.py` -- THE TYPED INPUT RECORDS the host builds for a module entry (A-25).

A-25 (`ED-IN-0284`, revised by `ED-IN-0285`): a verb is a loop-side ADAPTER. The host builds a typed
INPUT record from what `World` holds, calls the module ENTRY (a composition row carrying `entry:`,
registered in `manifest.MODULE_ENTRIES`) and interprets what comes back. A module never reads or
writes `World`; it reads the record. The record types live HOST-side, here, where projections are
built, and a module imports them -- it depends upward on `engine/`, and the host reaches the module
only by string. (`architecture/holonic_ARCHITECTURE.md` §45 puts a module's records inside the module;
in Python that would make `engine/` import module code, which
`test_importing_every_engine_module_pulls_in_no_subsystem` refuses, so the records stay here.)

⚠ THIS FILE IS A LEAF: stdlib only, and it imports nothing from the season package. A module that
imports a record type must pull in nothing else of the host
(`engine/season/tests/test_social_contest_module.py` observes it in a fresh process); a record type
placed beside a builder that reads `data/` would drag the registries into every module.

THREE INPUT RECORDS (plan positions `31a`, `31b`, `31c`) AND ONE OUTPUT RECORD, `Margin` (v9 SC-01 step
15). `Margin` types the MODULE -> HOST boundary of the social contest scene's provider: the module
entry returns one and the host adapter (`seam/wrappers/sigma.py::resolve`) refuses anything else, so a
winner cannot cross. The adapter still hands the seam the `dict` every provider returns -- the SEAM keeps
one return shape (`combat` returns a scene and `mass_battle` a field, neither a margin); typing the seam
itself is a `seam/` item of its own. It lives here, not in a sibling file, because a module imports it to
construct it and this leaf is the one host file a module may import
(`engine/season/tests/test_social_contest_module.py`).

B17.03 adds the mass-battle module's output record, `FieldOutcome` (with `SideOutcome`, `PartOutcome`), after `MassBattleInput`: the
entry returns it and the host adapter reads it (`seam/wrappers/mass_battle.py::resolve`). It carries no verdict.

B14.01 adds the combat module's output record, `CombatOutcome` (with `PartyWounds`, `Surrender`, `DecisiveBeat`), beside
`PersonalCombatInput`: the entry returns it and the host adapter reads it (`seam/wrappers/combat.py::resolve`). It is
not a `Margin` and carries no winner.

B24p.02 adds the proceeding's records after `Margin`: `Input` in (with `Present`, `Rite`, `Sitting`, `Point`, `Cond`, `Item`,
`Beat`), `Outcome` out, `View`/`Option`/`Choice`/`JudgeView` for a played chooser, and `Card` (derived by the host, never authored).

v9 FI-02 + FI-03 (`SM-3`, `ED-FI-0002`) add the fieldwork scene's pair, at the foot of the file:
`TrailItem` and `FieldworkInput` in, `Findings` out -- the `inquiry` role's records, for the same reason.
v9 IN-07 E1 adds the settlements module's larder records after them: `Eater`, `LarderInput` and `Under`
in, `DrawRow`/`DrawRecord` out (built by `queries/world_q.py::larder_input` and `under_input`).
v9 IN-07 E2 adds `SubsistInput` in, `SubsistOutcome`/`BodyFall` out, for `settlements.subsist`.
v9 IN-07 E3 adds `ProduceInput` in, `ProduceRow`/`ProduceOutcome` out, for `settlements.produce`.
v9 IN-07 E4..E6 add `HousingInput`/`Housing`, `FabricInput`/`Fabric` and `FortInput` (its entry returns a
`float`), for `settlements.housing`, `settlements.fabric` and `settlements.fortification`.
v9 IN-52 adds `ProvisionInput` in, `Provision` out, for `settlements.provision` (the levy-to-field feed).
v10 REM-31 (IN-46) adds, beside `PersonalCombatInput`, the PLAYABLE fight's pair: `PlayHost` (the host's one
optional argument) and `CombatRoundView` (what its per-round decider reads, handed outward by the module entry).
"""
from __future__ import annotations

from dataclasses import dataclass, field, fields
from typing import Any, Callable, Mapping, NamedTuple, Optional

# THE MATTER'S TWO SIDES, signed toward `for` (the sign every `stake` and `believes` is read in), and the flip to the other: the one owner
# the proceeding module, its host adapter, the person reads and the rite loader share.
SIDES = ("for", "against")
SIDE_SIGN = {"for": 1.0, "against": -1.0}


def other_side(side) -> str:
    return "against" if side == "for" else "for"


_NO_POINT = tuple((s, None) for s in SIDES)   # `Sitting`'s `live` and `last_voice` at the outset: no side has a point or a voice yet


@dataclass(frozen=True)
class SocialContestInput:
    """What the `social_contest` module's σ-leverage roll reads, and nothing else.

    Built by `seam/wrappers/sigma.py::contest_input` (the host input builder) from `World`:
      * `pool`      -- dice, from what the actor genuinely has (`sigma.py::faculty`);
      * `opposition` -- what a PERSON opposite brings to the act: his score in the opposing attribute the verb row names
                       (`opposed_attribute:`) PLUS his skill score in the verb's skill (A-79, A-137), or `None` where nobody is
                       opposite (a docket item, a Record, a site, a self-plea). A RAW OPERAND, not an obstacle;
      * `difficulty` -- the act's own, the size of its verb row's `difficulty:` level (`Fixtures.difficulty_ob`), raw;
      * `pool_default` -- the untrained score: the opposition where no person is opposite (`opposed_ob(pool_default, opposition_rate)`);
      * `pool_add` -- the pool's base, whose even line (`MU_PER_DIE x pool_add`) is the obstacle's first term;
      * `opposition_rate` -- the share of the opposing score an obstacle takes up, per point;
      * `obstacle_operands` -- `((name, raw operand, step), ...)` in `rosters.yaml: obstacle_terms` order, for the members that are a
                       raw operand times a step (`standard`, `stakes`, `regard` where each weighs, `reception`, `capability`; the three that do not need one carry their own field above);
      * `obstacle_ceiling` -- the `H-213` bound on how hard one matter can get; `None` is the
                       uncapped control arm;
      * `ceiling_per_pool` -- the `chance_floor` arm (CP-T01-06): from one die, the module solves the
                       cap for THIS pool from `obstacle_ceiling`'s own chance at one die, and the
                       fixed value stays the cap below one die. `False` is the fixed arm (the default);
      * `ceiling_form` -- the ceiling's form past the per-pool bound (`hard`: a flat bound; `soft`: the excess saturates toward it); `hard` by default, so every hand-built record keeps its reading;
      * `obstacle_refusal_multiple` -- S27.4's multiple, the fixture the host adapter refuses on,
                       on the pair the entry returns;
      * `leverage`  -- the σ-layer μ-shift: the host's `advantage_sigma` sums the act's advantage sources
                       (`rosters.yaml: advantage_sources`: `effort`, `capability`, `proofs`, `favour`), zero where none is taken.

    ⚠ NO `ob` FIELD, ON PURPOSE (v9 SC-01 step 14; ED-SC-0033 clause (3), *the obstacle has a single
    owner*). The obstacle is COMPOSED by the module (`modules/social_contest/roll.py::obstacle`) from
    the operands above; the host carries them and composes nothing, so a host-side obstacle has
    no field to travel in. `engine/season/tests/test_sc01_obstacle_ceiling.py` fails if one returns.
    ONE RECORD IS ONE MATTER'S DRAW: the ceiling bounds each matter's obstacle on its own and nothing
    aggregates obstacles across a bundle (ED-SC-0038's per-matter pick, `H-213`).

    THE ROOM'S OPERANDS (v9 SC-02 `22a`; proceedings `19_PLAN.md` steps 17, 18, 20), RAW AS THE OTHERS:
      * `reception` -- the bench's signed regard for the actor (`queries/world_q.py::reception`,
                       route erosion inside it); `0.0` where the prize is heard by no room;
      * `reception_gain` -- the `H-215` fixture scaling it into the obstacle;
      * `proofs`    -- the actor's unmirrored proofs against the opponent, each weighed by remove
                       (`queries/world_q.py::proofs`); `0.0` where no room hears the prize.
    B05.17 (PES-A): THE MODULE READS NONE OF THESE. The host turns them into what they are: the bench's hostile half is the
    obstacle's `reception` operand (`obstacle_operands`), and a proof or a friendly bench is `leverage` (`advantage_sources`:
    `proofs`, `favour`). They stay on the record raw, for the trace (SC-P1), and default to the no-room reading, which a record
    built for a prize no room hears carries.

    THE EXAMINED DOCUMENT'S OPERAND (v9 SC-02 `22b` step 25), RAW AS THE OTHERS:
      * `forgery_quality` -- `Record.forgery_quality` of the Record an INQUIRY examines (`sigma.py::
                       contest_input`'s `examined`); `0` for a genuine document, for any subject that
                       is not a Record, and for every contest a prize names; B11.68: the larger of that and
                       the strongest live cover among the doers of the trail an inquiry can uncover
                       (`epistemic.trail_concealment`). Composed by the module.

    THE FILED EXHIBITS (B24.20; EVID_B edit 5a), each defaulted, so a record built without them rolls as it did:
      * `exhibits`     -- the `Item`s shown for a docketed matter, each with its `pairs`, in the order shown; `()` is no case file: the host's `proofs` source
                         (`world_q.proofs`) is then the whole of the proofs levels (the control);
      * `proof_level`  -- the named level one whole unit of standing weight is worth, carried RAW; `None` (the fixture's control arm) is no level;
      * `side`         -- the roller's own side of the case (`"for"` | `"against"`), the one `Item.side` is read against: the docket's for a determiner's draw,
                         the speaker's for his own `speak`;
      * `evidence_cap` -- `evidence_cap`, the corroboration cap `evidence.standing` reads; `None` is uncapped.
    `modules/social_contest/roll.py` reads the four (`proof_levels` the counts, `leverage` the level they add): they are LEVERAGE, never an obstacle operand (A-25)."""
    pool: float         # FRACTIONAL (B05.25): the mean of his governing attributes plus his rank, to the tenth (`pool.faculty`)
    opposition: Optional[float]
    obstacle_ceiling: Optional[float]
    obstacle_refusal_multiple: float
    leverage: float
    difficulty: float    # B05.14: raw, no default -- a record built without the act's difficulty is no record of a rolled act
    pool_default: float
    pool_add: float
    opposition_rate: float
    reception: float = 0.0
    reception_gain: float = 0.0
    proofs: float = 0.0
    forgery_quality: float = 0.0
    ceiling_per_pool: bool = False
    ceiling_form: str = "hard"   # B05.53: how the obstacle behaves past its ceiling -- `hard` a flat bound, `soft` the excess saturating toward it; read by `modules/social_contest/roll.py::obstacle`, which refuses any other value
    obstacle_operands: tuple = ()
    exhibits: tuple = ()
    proof_level: Optional[str] = None
    side: str = "for"
    evidence_cap: Optional[float] = None


@dataclass(frozen=True)
class Margin:
    """What the social contest module's entry returns for one matter's draw: the roll's `net` and the
    `ob` it was thrown at, and the terms that made that `ob` (v9 SC-01 step 15; `08_SEAM.md`'s provider rule, intent
    only: *a MARGIN, never a winner*).

    `terms` (B05.14; OBS §1, §2; SC-B Edit B) is `((name, value), ...)`: every term of the obstacle in `rosters.yaml:
    obstacle_terms` order, then lane A's `forgery` where it acted, then `("ceiling", -clip)` and `("floor", +lift)`
    where a bound acted. THE VALUES SUM TO `ob`. Every roster member is non-negative (nothing lowers the obstacle: the favourable
    half of a room is leverage, B05.17); only the ceiling's clip is negative. `()` on a margin a
    stub entry returns with no composition behind it.

    ⚠ NO WINNER, NO BAND, NO SIDE. The band is the one ladder's reading of this pair
    (`seam/ladder.py::degree_of` -> `degree_from_net`), and who it favours is the fold's reading of the
    band; a field naming either would make the module a second resolver. The host adapter refuses a
    return of any other type (`seam/wrappers/sigma.py::resolve`)."""
    net: float
    ob: float
    terms: tuple = ()


@dataclass(frozen=True)
class Item:
    """A worldly matter one side brings: a typed reference, never text (V2 p2 §G; `rosters.yaml: matters`).

      * `id`      -- the item's own id;
      * `kind`    -- a member of `rosters.yaml: matters`;
      * `weight`  -- how much it weighs where it is shown;
      * `source`  -- whose it is (the holder, the witness, the one implicated), where it has one;
      * `about`   -- whom or what it bears on, where it has one;
      * `sincere` -- `False`: its holder knows it false (his own false word, or a forgery).

    B24.05: the item SHOWN at a sitting is this record (HEAR_B's `Exhibit` is not a second one), so it also carries, each defaulted
    (a record built without them is the record it was):
      * `side`   -- `"for"` | `"against"` the party it is shown for, `None` before it is entered;
      * `rung`   -- the `rosters.yaml: issue_rungs` member it bears on;
      * `cell`   -- `(subject, predicate, value)` as filed;  `origin` -- the root of its chain, the thing `impugn` halves by;
      * `forged_found` -- a filed finding names the Record it comes from forged.

    B24.19 (EVID_B edit 3; the same two cells HEAR_B's `Exhibit` names), each defaulted:
      * `pairs` -- `((another filed exhibit's id, "contradicts" | "agrees"), ...)`: the relation the host builder computed with `decision/options.py::contradicts`
        and hands over as data, so `modules/social_contest/evidence.py::standing` reads it and restates no pairing rule;
      * `answered_band` -- the band label (`dice_engine.DEGREE_LABEL`) of the best answering act drawn against it, `None` while none has been.

    B24.26 (ADM edit 4): `first` -- the room heard it first, at the top band (the filed stage's first-heard mark, `is_first`; the host builder `_exhibits_of` fills it): an
    `answer` to it faces the `first_heard` term. `standing` never reads it."""
    id: str
    kind: str
    weight: float
    source: Optional[str] = None
    about: Optional[str] = None
    sincere: bool = True
    side: Optional[str] = None
    rung: Optional[str] = None
    cell: tuple = ()
    origin: Optional[str] = None
    forged_found: bool = False
    pairs: tuple = ()
    answered_band: Optional[str] = None
    first: bool = False


@dataclass(frozen=True, kw_only=True)
class Present:
    """Everyone in the room: participant, adjudicator, audience (V2 p2 §A.1). Built by the host from `World`; read-only.

    ONE INVARIANT (A-139, as corrected): a sitting has at least two distinct characters (`Input.__post_init__`).
    `side` and `decides` are independent cells: a party may also decide, and he is partial by the same reading as anyone.

      * `id`, `weight` -- a cohort is a person at weight above one;
      * `side`         -- `"for"` | `"against"` | `None`   } the role is these two cells;
      * `decides`      -- he ADJUDICATES                    }
      * `focus`, `reason`, `attunement`, `presence`, `grace`, `will` -- his six attributes;
      * `rank`         -- his rank in the proceeding's skill;
      * `care`         -- `(want, hold, bond)` in 0..1: how much each kind of thing moves him (0.5 where none);
      * `stake`        -- `(want, hold, bond)` in -1..1: how THIS matter bears on him, toward `for`;
      * `bonds`        -- `((other person, -1..1), ...)`;
      * `start`        -- where his track starts (host: `start_step` x mean(stake), plus the arrangement);
      * `holds`        -- `((channel, tag, weight, how the matter bears on it), ...)`: his wants and convictions, tag by tag;
      * `believes`     -- what he KNOWS of the matter, -1..1 toward `for` (his own ledger);
      * `bias`         -- his stable misjudgement of what his options are worth: -1 pessimist .. +1 optimist;
      * `power`, `precedence` -- his circumstances: seat, office, wealth, influence, faction (host);
      * `items`        -- the `Item`s he holds;  `strain` -- what he carries in from earlier rattles;
      * `backed`       -- B24.35 (WGM edits 2-3): the grounds that move HIM for this act, `None` for every ground (the default: he is moved by any, as he was), else the tuple of
        those whose `backed_by` condition holds for the act (`seam/wrappers/sigma.py::_backed`). A ground outside it counts none of its positive fit with him
        (`proceeding.speech`): a misfit still counts. (`None` and not the roster's tuple, because this leaf imports nothing of the host's rosters.)"""
    id: str
    weight: int = 1
    side: Optional[str] = None
    decides: bool = False
    focus: float
    reason: float
    attunement: float
    presence: float
    grace: float
    will: float
    rank: float
    care: tuple = (0.5, 0.5, 0.5)
    stake: tuple = (0.0, 0.0, 0.0)
    bonds: tuple = ()
    start: float = 0.0
    holds: tuple = ()
    believes: float = 0.0
    bias: float = 0.0
    power: float = 0.0
    precedence: int = 0
    items: tuple = ()
    strain: float = 0.0
    backed: Optional[tuple] = None


@dataclass(frozen=True, kw_only=True)
class Rite:
    """The type's cells (V2 p2 §B), read by the module; it compares no row, move or person id (a move is read by its `effect`).

      * `id`; `live` -- what the live thing is called (claim, offer, question, charge, motion, theme, plea);
        `bears` -- which side bears it: he opens;
      * `reply`   -- per side, `((side, must | may | raise), ...)`;
      * `silence` -- what not answering a standing point means here: `admits` | `refusal` | `free` (A-145);
      * `issues`  -- the stasis rungs it runs through (`rosters.yaml: issue_rungs`);
      * `weighs`  -- stasis: what each rung is argued from, `((issue, ((ground, weight), ...)), ...)`;
      * `concede`  -- `descends` | `accepts`;
      * `moves`   -- per side, `((side, (argue | press | rest | concede, ...)), ...)`;
      * `close`   -- `bench` | `declared` | `hearers` | `consent` | `exchange` (the abridged form);
      * `turns`   -- each speaker's turns this sitting; `standard` -- the Grace the occasion asks; `reason_lean` -- the
        venue's lean on Reason's share of the dice; `admits` -- the kinds of matter shown here;
      * `difficulty`, `gravity` -- the obstacle the close is drawn against; `gravity` is how grave the times make a change
        (renamed from `stakes`); `quorum` -- read by a `declared` close; `unrest` -- the pull of the times (Focus holds against it).

    B24.10 (the hearing's cells, from the rite; each defaulted, so a rite built without them is the rite it was):
    `faults` -- the `proceeding_faults` the sitting records, read by the module's board (B24.06); `disclosed` -- whether the other side's filings stand on a mover's board;
    `bears_by_rung` -- `((rung, side), ...)`, who bears each rung of the issue ladder (`bears` is the bearer of the first). `disclosed` and `bears_by_rung` are carried; no module
    reader yet."""
    id: str
    live: str
    bears: str
    reply: tuple
    silence: str
    issues: tuple
    weighs: tuple
    concede: str
    moves: tuple
    close: str
    turns: int
    standard: float
    reason_lean: float
    admits: tuple
    difficulty: float
    gravity: float
    quorum: Optional[int] = None
    unrest: float
    faults: tuple = ()
    disclosed: bool = False
    bears_by_rung: tuple = ()


@dataclass(frozen=True)
class Cond:
    """One person's condition in a sitting (V2 p2 §C.1): `rattles` landed on him, `strain` he carries, `heat` this sitting's
    provocation (a rattle adds one; it cools at each beat he makes), `spoken` his turns had, `spent` staying power used."""
    rattles: int = 0
    strain: float = 0.0
    heat: float = 0.0
    spoken: int = 0
    spent: float = 0.0


@dataclass(frozen=True)
class Point:
    """A point on the table (V2 p2 §C.1): `id`, `side`, `issue`, `ground`, `item`, `by` (its maker), and `held` -- how far it
    stands with each listener, `((person, value), ...)`."""
    id: int
    side: str
    issue: str
    ground: str
    item: Optional[str]
    by: str
    held: tuple


@dataclass(frozen=True)
class Sitting:
    """A sitting's value (V2 p2 §C.1): `Input.state` is a whole one, so a resume needs no replay.

      * `n` -- beats so far; `issue` -- the rung reached; `points` -- every `Point`, older ones kept;
      * `live` -- `((side, the side's live point id | None), ...)`: one live point a side;
      * `tracks` -- `((person, value), ...)`, each person's own running `start + the beats' moves` (never a verdict);
      * `cond` -- `((person, Cond), ...)`; `used` -- grounds and items used, for staleness;
      * `last_voice` -- `((side, who spoke last for it), ...)`; `ended` -- `None` | `budget` | `rested` | `yielded`.

    B24.06 adds the board (each defaulted, and each in `UNWRITTEN`: carried on the sitting, not written to `Event.ending`): `board` -- `((Item, status), ...)` in the order
    entered, an `Item` carrying the side it stands for and the weight it entered at (what it counts for now is `evidence.standing`'s, B24.19), `status` `stands` |
    `answered` (stands, an answer tried and failed or halved it) | `struck` (by `standing`) | `withdrawn` (refused at entry, the lighter of two of one side's); `faults` -- `((a `proceeding_faults` member, the side at fault), ...)` in order."""
    n: int = 0
    issue: int = 0
    points: tuple = ()
    live: tuple = _NO_POINT
    tracks: tuple = ()
    cond: tuple = ()
    used: tuple = ()
    last_voice: tuple = _NO_POINT
    ended: Optional[str] = None
    board: tuple = ()
    faults: tuple = ()


@dataclass(frozen=True)
class Option:
    """One entry of `View.options` (V2 p2 §E): `move`, `ground`, `item`, `relation`; `ev` its PERCEIVED worth and `p` its perceived
    chance; `frame` -- argue: what of the listeners' it is framed on; press: the held thing it hits."""
    move: str
    ground: Optional[str]
    item: Optional[str]
    relation: str
    ev: float
    p: Optional[float]
    frame: Optional[str] = None


class Choice(NamedTuple):
    """A chooser's pick for one exchange (V2 p2 §E): the move, and where it takes one the ground, the item and the relation."""
    move: str
    ground: Optional[str] = None
    item: Optional[str] = None
    relation: Optional[str] = None


@dataclass(frozen=True)
class Beat:
    """The typed record of one exchange (V2 p2 §C.1); no text field. `terms` (true values) is in the outcome only.

      * `n`, `mover`, `voice`, `side`, `move`, `relation`, `issue`, `ground`, `item`, `point`, `target`;
      * `margin` -- the speech's margin; `drift` -- how far he was pulled off the point;
      * `evaded` -- PRICED: a point he must answer left standing, or a matter he bears not put;
      * `left` -- the other side's point that stood against him and that he did not answer, in any rite, priced or not;
      * `insincere` -- 0..1; `caught` -- those whose reading of him turned a speech he did not hold;
      * `rattled` -- whom it rattled; `frame` -- the frame of an argument or the object of a press;
      * `relevance` (Reason), `heard` (Presence), `esteem` (Grace) -- the operands of the speech;
      * `broke` -- he spoke with his temper broken; `moved` -- each listener's move; `closed` -- how it ended the sitting;
      * `mood` -- the room's, named only at the beat that turns it; `terms` -- true values.

    B24.06 adds the board's three cells, each defaulted and after `terms`: `entered` -- the ids of the items this exchange put on the board;
    `struck` -- the ids it struck; `fault` -- the first `proceeding_faults` member it recorded. The item a move uses is `item`, as it always was.

    ⚠ EVERY FIELD BUT THOSE IN `UNWRITTEN["Beat"]` IS WRITTEN: `loop/resolve.py::_BEAT_CELLS` and `queries/world_q.py::EndedBeat` both read `written(Beat)`,
    so a field added here and left out of `UNWRITTEN` is a cell of every proceeding's `Event.ending` and moves the content hash."""
    n: int
    mover: str
    voice: str
    side: str
    move: str
    relation: str
    issue: str
    ground: Optional[str]
    item: Optional[str]
    point: Optional[int]
    target: Optional[str]
    margin: float
    drift: float
    evaded: bool
    left: Optional[int]
    insincere: float
    caught: tuple
    rattled: Optional[str]
    frame: Optional[str]
    relevance: float
    heard: float
    esteem: float
    broke: bool
    moved: tuple
    closed: Optional[str]
    mood: float
    terms: tuple = ()
    entered: tuple = ()
    struck: tuple = ()
    fault: Optional[str] = None


#: THE CELLS OF A RECORD THE EVENT'S `ending` DOES NOT CARRY AS CELLS, by record name (B24.06; the ONE OWNER, read through `written`): `Beat.terms` (the true
#: values are never written) and the board's cells (a cell on every beat and every sitting of every proceeding is a hash mover, the realm's own `tell` sittings
#: among them). B24.14 WRITES `Beat.entered` and `Beat.struck` AS THE EXCHANGE LIST (`exchanges`, one `("exchange", kind, item)` tuple beside the beats, only
#: where a sitting entered or struck an item), so they stay in this row: they are not a cell of a beat. `Beat.fault` and `Sitting.board`, `.faults`
#: are carried on the sitting, not written to `Event.ending`.
UNWRITTEN = {"Beat": ("terms", "entered", "struck", "fault"), "Sitting": ("board", "faults")}

#: THE BEAT CELLS THAT ARE THE EXCHANGE LIST, in the order an exchange lists them (B24.14): an item an exchange put on the board, then one it struck. Each
#: cell's name is the kind of the stage written.
EXCHANGE_CELLS = ("entered", "struck")


# B24.25 -- THE STAGES A CITING SPEECH WRITES ON A CASE FILE, beside the sitting's two-cell exchange stages above (the ONE OWNER of the shapes; `loop/effects_information.py::_eff_speak`
# writes them, `seam/wrappers/sigma.py::_exhibits_of` reads them; none is a clock stage, `state/carriers.py::is_clock_stage`):
#   `(tick, "filed", side, rung, ref, weight, origin, act)` -- an item the room took, `ref` the cited claim as the citer said it (a `Said`) or the id of the cited Record, `weight` what it was
#       entered at (its derived weight times the speech band's share), `origin` the root of its chain; the 9-cell form adds a ninth, `True`, at the top band only (the first-heard mark, B24.26);
#   `(tick, "excluded", side, ref, act)` -- an item the room did not take (the speech's band entered nothing): the record an appeal cites, and no exhibit;
#   `(tick, "answered", target, band, impeached, act)` -- an answering speech against the filed stage at index `target`: `band` the speech's own band (the target's `answered_band`) and
#       `impeached` whether the speech cited a finding that the Record is forged (the target's `forged_found`).
# [JUSTIFIED: `filed` 8 cells, 9 with the first-heard mark: the cell count of the stage shape written above, a width read to tell one stage from another in a case file's `Record.stages` (B24.25), not a tunable.]
FILED_STAGE, FILED_CELLS, FIRST_CELLS = "filed", 8, 9
# [JUSTIFIED: `excluded` 5 cells: the cell count of the stage shape written above, a width read to tell one stage from another in a case file's `Record.stages` (B24.25), not a tunable.]
EXCLUDED_STAGE, EXCLUDED_CELLS = "excluded", 5
# [JUSTIFIED: `answered` 6 cells: the cell count of the stage shape written above, a width read to tell one stage from another in a case file's `Record.stages` (B24.25), not a tunable.]
ANSWERED_STAGE, ANSWERED_CELLS = "answered", 6


# B24.38 -- THE STAGE A BENCH'S ADJOURNMENT WRITES, beside the exchange stages (the ONE OWNER of the shape; `loop/effects_information.py::_eff_determine` writes it; no game reader of the stage yet): `("adjourned", the bench member whose `adjourn` held the sitting)` -- two cells like an exchange's `(kind, item)`, the second a person because an adjournment enters no item.
# [JUSTIFIED: `adjourned` 2 cells: the cell count of the stage shape written above, a width read to tell one stage from another in a case file's `Record.stages` (B24.38), not a tunable.]
ADJOURNED_STAGE, ADJOURNED_CELLS = "adjourned", 2


# B27.01 (ACQ edits 2-3, PRES §4) -- THE STAGES A FAILED DETERMINATION WRITES ON THE CASE FILE (the ONE OWNER of the shape; `loop/effects_information.py::_failed` writes them,
# `queries/world_q.py::sitting_asked`, `reopening_barred` and this module's `is_failed`/`is_dismissed` read them): `(tick, "failed", act, party)` -- the bench heard the matter and did not carry it -- and
# `(tick, "dismissed", act, party)` -- the failure that was the file's `ballots`-th, which took the matter off the docket. FOUR CELLS, NOT THE THREE THE SOURCE SPELT: a three-cell stage
# is a clock's `(due, label, act)` (`state/carriers.py::is_clock_stage`), which MATTER would ripen into a `term.matured` Event and `harness/governance_spine.py::sitting_writes` would not count
# as a durable write; the fourth cell names the PARTY, because the docket item that named him is emptied by the dismissal and nothing else says whose matter the file was (`fresh` reads it).
# [JUSTIFIED: `failed` and `dismissed` 4 cells: the cell count of the stage shape written above, a width read to tell one stage from another in a case file's `Record.stages` (B27.01), not a tunable.]
FAILED_STAGE, DISMISSED_STAGE, VERDICT_STAGE_CELLS = "failed", "dismissed", 4


def is_failed(st) -> bool:
    """IS `st` A FAILED STAGE: a tuple of `VERDICT_STAGE_CELLS` cells labelled `FAILED_STAGE`."""
    return isinstance(st, tuple) and len(st) == VERDICT_STAGE_CELLS and st[1] == FAILED_STAGE


def is_dismissed(st) -> bool:
    """IS `st` A DISMISSED STAGE: a tuple of `VERDICT_STAGE_CELLS` cells labelled `DISMISSED_STAGE`."""
    return isinstance(st, tuple) and len(st) == VERDICT_STAGE_CELLS and st[1] == DISMISSED_STAGE


# B28.04 (A-81; S1-D §1) -- THE STAGE A PETITION THE ROOM DECLINED LEAVES ON IT (the ONE OWNER of the shape; `loop/effects_information.py::_eff_carry` writes it, `is_declined` reads it): `(tick, "declined", act, venue)` -- the carriage
# that was not taken and the room that did not take it, so the paper carries its own history. FOUR CELLS, NOT THE THREE THE SOURCE SPELT, for `failed`'s reason above: a three-cell stage is a clock's `(due, label, act)`, which MATTER would ripen
# into a `term.matured` Event. [JUSTIFIED: `declined` 4 cells: the cell count of the stage shape written above, a width read to tell one stage from another in a petition's `Record.stages` (B28.04), not a tunable.]
DECLINED_STAGE = "declined"


def is_declined(st) -> bool:
    """IS `st` A DECLINED STAGE: a tuple of `VERDICT_STAGE_CELLS` cells labelled `DECLINED_STAGE`."""
    return isinstance(st, tuple) and len(st) == VERDICT_STAGE_CELLS and st[1] == DECLINED_STAGE


# B27.12 (VERD R-19-07, edits 2-3) -- THE STAGE A SITTING THAT COULD NOT DECIDE LEAVES (a mistrial; the ONE OWNER of the shape and of its Event kind): `(tick, "voided", cause, act)` -- four cells like
# `failed` and `dismissed` above, for their reason (a three-cell stage is a clock's). `cause` is `"bench"` or `"quorum"` (the `determine` conjunct a refusal answered at; `act` the refused act,
# written by the next `convene` of the venue, `loop/effects_governance.py::_eff_convene`) or `"struck"` (every item the bearing side filed was struck origin-wide, `evidence.standing`'s `voided`; `act`
# the determining act, written by `_eff_determine`). The Event kind is the one `convene` and `determine` declare for it.
# [JUSTIFIED: `voided` 4 cells: the cell count of the stage shape written above, a width read to tell one stage from another in a case file's `Record.stages` (B27.12), not a tunable.]
VOIDED_STAGE, VOIDED_KIND = "voided", "matter.voided"
STRUCK_CAUSE = "struck"        # the host's cause; `"bench"` and `"quorum"` are the `determine` conjunct names a refusal answered at (`world_q.void_cause`)


def is_voided(st) -> bool:
    """IS `st` A VOIDED STAGE: a tuple of `VERDICT_STAGE_CELLS` cells labelled `VOIDED_STAGE`."""
    return isinstance(st, tuple) and len(st) == VERDICT_STAGE_CELLS and st[1] == VOIDED_STAGE


def is_adjourned(st) -> bool:
    """IS `st` AN ADJOURNED STAGE: a tuple of `ADJOURNED_CELLS` cells labelled `ADJOURNED_STAGE` (an exchange stage is labelled by `EXCHANGE_CELLS`, a filed one by `FILED_STAGE`)."""
    return isinstance(st, tuple) and len(st) == ADJOURNED_CELLS and st[0] == ADJOURNED_STAGE


def is_filed(st) -> bool:
    """IS `st` A FILED STAGE (an exhibit): a tuple of `FILED_CELLS` cells, or `FIRST_CELLS` with the first-heard mark, labelled `FILED_STAGE`."""
    return isinstance(st, tuple) and len(st) in (FILED_CELLS, FIRST_CELLS) and st[1] == FILED_STAGE


def is_first(st) -> bool:
    """DID THE ROOM HEAR THIS FILED STAGE FIRST -- the mark a top-band speech writes (`FIRST_CELLS`)."""
    return is_filed(st) and len(st) == FIRST_CELLS and bool(st[-1])


def is_answered(st) -> bool:
    """IS `st` AN ANSWERED STAGE: a tuple of `ANSWERED_CELLS` cells labelled `ANSWERED_STAGE`."""
    return isinstance(st, tuple) and len(st) == ANSWERED_CELLS and st[1] == ANSWERED_STAGE


def is_excluded(st) -> bool:
    """IS `st` AN EXCLUDED STAGE: a tuple of `EXCLUDED_CELLS` cells labelled `EXCLUDED_STAGE`."""
    return isinstance(st, tuple) and len(st) == EXCLUDED_CELLS and st[1] == EXCLUDED_STAGE


def exchanges(beats) -> tuple:
    """B24.14 -- THE EXCHANGE LIST OF A SITTING: `((kind, item id), ...)`, one for each item a beat entered or struck, in the beats' order and within a beat
    in `EXCHANGE_CELLS` order. The one owner of the list: `loop/resolve.py::_proceeding_ending` carries it on the Event's `ending` and
    `loop/effects_information.py::_eff_determine` appends it to the case file's `Record.stages`, so the two are one value. `()` where no beat entered
    or struck an item (every sitting at `sitting_exchanges` 0)."""
    return tuple((cell, iid) for b in beats for cell in EXCHANGE_CELLS for iid in getattr(b, cell))


def written(cls) -> tuple:
    """The names of `cls`'s fields the Event's `ending` carries, in the record's declared order: every field but `UNWRITTEN[cls.__name__]`.
    `loop/resolve.py::_proceeding_ending` writes them and `queries/world_q.py::EndedBeat` reads them back, both through this."""
    return tuple(f.name for f in fields(cls) if f.name not in UNWRITTEN.get(cls.__name__, ()))


@dataclass(frozen=True)
class View:
    """What a chooser sees each exchange (V2 p2 §E): own values true; everything else perceived, each with its own noise, or public.

      * `n`, `mover`, `side`, `issue`, `turns_left`;
      * `live_theirs`, `live_own` -- `(point, ground, item, perceived strength)` or `None`;
      * `options` -- `Option`s: perceived worth and chance; `own` -- his `Cond`;
      * `esteem`, `weary`, `awe` -- his standing, his weariness, how far those who decide cow him;
      * `broke` -- his temper has broken: he cannot hold his tongue, and `rest` is not on his menu (A-146);
      * `visible` -- each speaker's rattles; `mood`, `odds` -- the room as he reads it, and P(carried) on that reading before an ordinary bench;
      * `intent` -- the perceived stake of the man opposite; `acc` -- his accuracy;
      * `burden` -- he bears the matter and no point of his stands: resting is a charge not pressed;
      * B24.05 (each defaulted): `board` -- the `Item`s standing and struck, as the rite discloses them to him;
        `hand` -- his own `Item`s not yet shown;
      * `lever` -- the board's leverage on the closing draw as it stands (`proceeding._lever`: the standing items, the filed exhibits, the faults owed), the one figure
        `odds` and the NPC decider's believed chance (`sigma._believed_chance`) read it from, so the close and both readings are one ladder; `0.0` by default."""
    n: int
    mover: str
    side: str
    issue: str
    turns_left: int
    live_theirs: Optional[tuple]
    live_own: Optional[tuple]
    options: tuple
    own: Cond
    esteem: float
    weary: float
    awe: float
    broke: bool
    visible: tuple
    mood: float
    odds: float
    intent: float
    acc: float
    burden: bool = False
    board: tuple = ()
    hand: tuple = ()
    lever: float = 0.0


@dataclass(frozen=True)
class JudgeView:
    """What a played adjudicator has at the close (V2 p2 §D): his OWN mind (he knows it), `track` and `odds`, the `points` as they
    stood, and `tells` -- `((participant, perceived insincerity, perceived discomfort), ...)` by his Attunement. He rules at the
    close only and asks nothing during the sitting."""
    id: str
    track: float
    odds: float
    points: tuple
    tells: tuple = ()


@dataclass(frozen=True)
class Input:
    """What the proceeding entry reads, and nothing else (V2 p2 §C): built by the host from `World`.

      * `rite` -- the `Rite`; `matter` -- what is argued;  `room` -- the `Present` records;
      * `grounds` -- `((ground, reason weight, era weight), ...)`; `dials` -- the settings, a mapping;
      * `state` -- a whole `Sitting` to resume, or `None` (a resume needs no replay);
      * `frames` -- `((channel, tag), ...)`: the wants and convictions a speech here can be framed on;
      * `first_heard` -- B24.26: the act this input is built for answers an item the room heard first (the host's read of the stages its `answers` name,
        `world_q.hearing_terms`), so its speech faces the `first_heard` term; `False` for every other act. Inside a sitting the term is the answered `Item.first`'s, never this.
      * `answered_over` -- B24.43: the weight the item the act answers holds over its answer (`world_q.hearing_terms`), or `None` for an act that answers nothing. The abridged speech
        is then the sitting's `answer`: its difficulty is `answer_ob` and it meets the `answer` term on this weight. Inside a sitting the weight is the board's own, never this.
      * `exhibits` -- B24's close (R1; B24.20): the `Item`s filed on the matter's case file (`sigma._exhibits_of`, at `evidence_from: case_file`), each `side` on THIS sitting's axis
        (`for` the bearer's), with their `pairs` to one another and to every item in a hand; `()` where nothing is filed. NEVER ON THE BOARD (nothing enters, answers or strikes
        them in a sitting): `proceeding._lever` counts them with the board's standing items in one `evidence.standing`, so they reach the close as leverage only (A-25), and an
        abridged speech's own leverage the same way.

    `__post_init__` holds the one invariant (A-139) and refuses, each a `ValueError` whose message begins `refused[<key>]`:
    `one_character`, `abridged_self`, `no_weight`, `no_adjudicator`, `nobody_speaks`, `resume_yielded`, and, a resume being
    lawful only for the same people with a turn left, `abridged_resume`, `closed`, `room_changed`, `spent`."""
    rite: Rite
    matter: str
    room: tuple
    grounds: tuple
    dials: Mapping
    state: Optional[Sitting] = None
    frames: tuple = ()
    first_heard: bool = False
    answered_over: Optional[float] = None
    exhibits: tuple = ()

    def __post_init__(self):
        room, rite, state = self.room, self.rite, self.state
        if len({p.id for p in room}) < 2:
            raise ValueError("refused[one_character]: a sitting with one character (A-139)")
        if rite.close == "exchange" and not any(p.decides and not p.side for p in room):
            raise ValueError("refused[abridged_self]: an abridged act needs someone addressed other than the speaker")
        if any(p.weight <= 0 for p in room):
            raise ValueError("refused[no_weight]: a person or cohort of no weight")
        if rite.close != "consent" and not any(p.decides for p in room):
            raise ValueError(f"refused[no_adjudicator]: close `{rite.close}` with nobody to adjudicate")
        if not any(p.side for p in room):
            raise ValueError("refused[nobody_speaks]: nobody speaks")
        if state is None:
            return
        if state.ended == "yielded":
            raise ValueError("refused[resume_yielded]: a sitting that ended `yielded` is not resumed (an adjourned one is)")
        if rite.close == "exchange":
            raise ValueError("refused[abridged_resume]: an abridged act is one speech; it is not resumed")
        if state.ended == "rested":
            raise ValueError("refused[closed]: a sitting that ended `rested` was closed on what was said; its close is not drawn again")
        if {p.id for p in room} != {i for i, _ in state.tracks}:
            raise ValueError("refused[room_changed]: a resumed sitting has the same people; a changed room is a new sitting")
        spoken, moves = {i: c.spoken for i, c in state.cond}, dict(rite.moves)
        if not any(p.side and moves.get(p.side) and spoken.get(p.id, 0) < rite.turns for p in room):
            raise ValueError("refused[spent]: no speaker has a turn left; a close once drawn is not drawn again")


@dataclass(frozen=True)
class Outcome:
    """What the proceeding entry returns (V2 p2 §M): `beats`, the whole `state` (a `Sitting`), `ended` and `ended_by`, `verdicts`,
    and `ruled` -- `((decider, how far his ruling departed from his own track), ...)` for a played judge.

    `verdicts` is a tuple of `(id, Margin)`: margins, never a band, a side or a winner: the host grades each on the one
    ladder (`seam/ladder.py::degree_of`).

    B24.05 (each defaulted): `standing` -- the `Item`s left standing on the board at the close; `faults` -- the `proceeding_faults`
    members recorded over the sitting, in order. Neither names a side or a winner.

    B27.12 (VERD edit 3): `voided` -- `evidence.standing`'s own flag over the board's items and the matter's filed exhibits together (`proceeding._counted`'s call): every `for` item was
    struck origin-wide, so the sitting could not lawfully decide. A fact the host reads (`_eff_determine` writes the `voided` stage); it is no band and names no winner."""
    beats: tuple
    state: Sitting
    ended: str
    ended_by: Optional[str]
    verdicts: tuple
    ruled: tuple = ()
    standing: tuple = ()
    faults: tuple = ()
    voided: bool = False


@dataclass(frozen=True)
class Card:
    """What the proceeding IS (V2 p1 §E): derived by the host from the arranged rite and the room (B24p.13), NEVER authored; every
    participant reads it before and during a sitting. It holds no true attribute and no true start.

      * `kind`, `genre`; `arranged_by`, `tilt`, `tilted_against` -- who tilted the forum, how far, against whom (named only where there is a tilt);
      * `stake` -- what is disposed; `outcomes` -- `((band, the typed writes), ...)`;
      * `room` -- `((person, role, visible circumstances), ...)`;
      * `live`, `bears`, `reply`; `moves`, `barred`; `admits`;
      * `close`; `decided_by` -- the adjudicators (none under consent: each party's own accept);
      * `turns`, `issues`;
      * `silence` -- what not answering a standing point means here; `unargued` -- what happens to the matter if nobody speaks;
        `ends` -- when it closes;
      * `standard` -- the Grace asked; `unrest` -- the pull of the times (Focus); `gravity` -- how grave a change is;
      * `reason_weight` -- Reason's share of the dice per ground here; `recused` -- seats that stepped down for a conflict;
      * `odds` -- P(carried) of the close itself where nobody speaks; `None` where nothing is drawn (consent) or the verdict is the speech itself."""
    kind: str
    genre: str
    arranged_by: Optional[str]
    tilt: float
    tilted_against: Optional[str]
    stake: str
    outcomes: tuple
    room: tuple
    live: str
    bears: str
    reply: tuple
    moves: tuple
    barred: tuple
    admits: tuple
    close: str
    decided_by: tuple
    turns: int
    issues: tuple
    silence: str
    unargued: str
    ends: str
    standard: float
    unrest: float
    gravity: float
    reason_weight: tuple
    recused: tuple
    odds: Optional[float]


@dataclass(frozen=True)
class PersonalCombatInput:
    """What the `combat` module's fight reads, and nothing else (plan position `31b`).

    Built by `seam/wrappers/combat.py::combat_input` (the host input builder) from `World`:
      * `claimants` -- the two parties' ids, `(A, B)`: each is a `Combatant` label, and the engine's
                       result is `+1` when A wins, `-1` when B does, `0` UNRESOLVED (a ruled outcome);
      * `ends`      -- each party's `end`, in `claimants` order (`combat.py::party_end`, `H-97`): the authored
                       `attr.body.endurance` (else the class default) less the body-band penalty, floored at 1;
      * `wound_quantities` -- the `WoundTracker` fields the host reads per party after the fight
                       (`rosters.yaml: wound_quantities`, in roster order) and the decider's view lifts. The module
                       returns `PartyWounds`'s five fixed fields whatever it names; the refusal for a name that
                       record lacks is the host's (`combat.py::_wound_state`);
      * `terms`     -- the duel's terms (RS-25, PC-10a, CP-T03-09): one of `modules/combat/wrapper.py::DUEL_TERMS`,
                       read by the module entry and handed to `wrapper.fight`. The default is the STRING `'death'`
                       (the engine's `LETHAL_TERMS`, pinned equal by `engine/season/tests/test_cp_t03_09_capture.py`), never `None`:
                       `wrapper.fight` refuses a term outside `DUEL_TERMS`, so a `None` default would raise. The ONE path
                       a non-lethal term reaches the fight by is `combat.py::combat_input`, from `rosters.yaml:
                       duel_terms` -- and, since v10 PC-10b, from the `stakes` of the `challenge` Record an
                       `accept` is about (`world_q.stakes_of`), into this same field through the same function;
      * `kits`      -- each party's kit, `(primary, secondary, armor)`, in `claimants` order, `ends`' shape (CP-T03-03, B18.08,
                       `world_q.kit_of`: what the rungs the person holds store, read not consumed; `secondary` is the weapon he
                       carries and does not hold, `None` where he stocks one kind). The module passes each to
                       `Combatant(..., weapon=, secondary=, armor=)`. A two-entry `(weapon, armor)` is read as a kit with no
                       secondary (the length tells them apart): a record built by hand, or by the workbench, before there was one.
                       The default is `()`: a record built without kits is fought by two Combatants at the engine's own default kit;
      * `scores`    -- each party's SKILL SCORE for the fight's verb, in `claimants` order, `ends`' shape (CR-85, ED-IN-0330,
                       B05.57; `seam/wrappers/pool.py::score`: no attribute, no addend; 0 where the skill gives him none). Passed
                       to `Combatant(..., score=)`, where it is the number the opponent's Ob is taken from
                       (`core.ob_from_defender`) and the base of his own pool. The default is `()`: a record built without it
                       is fought at the module's own default (3);
      * `addends`   -- each party's registered pool addends for the verb, the sum of `pool.py::POOL_ADDENDS` (`pool.addends_of`,
                       whole dice), in `claimants` order. The pool is `pool_of(score, addends, pool_add, pool_floor)`: the addend
                       raises his pool and never an opposition (A-79). The default is `()`: none;
      * `pool_add`, `pool_floor` -- the fight's row's two operands, carried raw from the fixtures the `fight` site's `dice` row
                       names (`rosters.yaml: tables.capability_uses`; `pool_add`, `pool_floor`). `None` is the module's own
                       constants (`core.BASE_POOL`, `core.POOL_FLOOR`), the workbench's;
      * `opposition_rate` -- the share of a defender's skill score the obstacle takes per point, carried for
                       `sigma_leverage.opposed_ob`. `None` is the module's own constant (0.5): in B05 `combat_input` carries
                       `None`, and the flip to the fixture belongs to B15;
      * `carried`   -- each party's wound carried into the fight, as a SIGNED net sigma (a level against his own rolls is negative), in
                       `claimants` order (B05.61, `UPR` §3 edit 2; A-8). The host reads it once, from the `wounds` advantage source alone
                       (`combat.py::_carried_of`: `levels_to_net_sigma` over that member's against-list for the party's own `body`), and
                       fills it only under `Fixtures carried_wound_model` `level`; the default `(0.0, 0.0)` is `endurance_cut`, the control,
                       where the wound rides on `ends` instead. The module adds the aggressor's against his attack and the defender's against
                       his defence beside `wound_impairment` (`combat_systems.assemble_net_sigma`) and holds no `wound_step` of its own;
      * `attributes` -- each party's authored `Person.attributes`, `{registry key: whole number}`, in `claimants`
                       order (PC-06 K-1, ED-IN-0347). The module maps each key to its `Combatant` field by PC-14's
                       `registry_key` (`modules/combat/attributes.py`); a key absent from the dict leaves its field at
                       the class default, and `end` is carried by `ends`, not read from here. The default is `()`:
                       `combat_input` fills it only when a claimant has an authored attribute;
      * `traditions`, `techniques`, `axes`, `dispositions` -- the WORKBENCH's four fields (B14.11, `03_PC_typed_outcome_one_door`
                       Part B), each one entry per party in `claimants` order, `ends`' shape, each entry `None` where that party
                       gives none, each defaulting to `()` so every record built before them is the record it was. The module
                       passes them to `Combatant(..., tradition=, equipped=, skills=, disp=)` as it passes `kits`:
                       `traditions` a tradition name; `techniques` `{name: level}` (a list of names is each at level 1.0);
                       `axes` `{axis: bonus}` (`Combatant`'s own attribute stays `skills`); `dispositions` the `disp` number.
                       The season fills none of them until a carrier exists (`03_PC_person_inputs_content.md`);
      * `mortal`    -- the MORTAL-WOUND DRAW's operands (B15.07, PHY_A A3), one entry per party in `claimants` order: `(pool, obstacle,
                       levels_for, levels_against, key)`. `(pool, obstacle)` is `queries/world_q.py::mortal_terms` at the record's
                       `terms`; the levels are tuples of `sigma_leverage.LEVEL_SIGMA` names, the host's reading of the `mortal` site's
                       `edge` rows and the `wounds` advantage source (`combat.py::_mortal_operands`); `key` the 16-hex key of the keyed
                       draw `(world_seed, tick, party, "fight.mortal:<causing act>")` (A-30, `state.ids.draw_factory`), never a position in the scene's
                       stream -- a key, not a `Draw`, so the record stays a value -- or `None` for a sampled estimate, whose draw is a
                       sub-key of its own private stream. The module draws (`modules/combat/fight.py::mortal_wound`) for each party the
                       scene felled. The default `()` is no draw: a felling stands, as before the draw;
      * `decisiveness` -- each party's σ for the YIELD ROLL (B15.10, `PC_A`, A-24), in `claimants` order: what the host knows that the module does
                       not (what he is fighting for). It enters the roll as `net_sigma`, under the owner's soft cap, beside his Spirit and wounds
                       (`wrapper._yield_roll`). The host reads it from `person_q.decisiveness` (`combat.py::combat_input`). The default `()` is
                       0.0 for both parties (`fight.py` passes `inp.decisiveness or (0.0, 0.0)`);
      * `short`     -- each party's SHORTFALL, `max(0, carry_demand - strength)` in Strength points, in `claimants` order (B18.07,
                       `03_PC_loadout_and_carry`): one entry per party, a pair `(with the primary in hand, with the secondary in hand)`,
                       the second `None` while the kit carries no secondary (B18.08: `combat_kit.short_pair`). The host evaluates `combat_kit.carry_demand` against
                       the party's Strength and hands the figure raw (`combat.py::combat_input`; the workbench's `fight_record.py` the
                       same way); the module reads it, off the `Combatant`, in `combat_systems.act_cost` (fatigue, `ACT_WEIGHT / D_WT`
                       a point) and `close_rate` (`1 / (1 + CARRY_CLOSE_K * short)`), and imports nothing of the carry rule. The default
                       `()` hands none: the Combatant is then short of the harness alone, `max(0, ARMOR_DEMAND[tier] - strength)`, the
                       charge `act_cost` always made (`combat_systems.carry_short`);
      * `opener_edge` -- THE OPENER'S EDGE (B37.15, `UPR` §6, D-41 B): a named level of `sigma_leverage.LEVEL_SIGMA`, or `None`. The opener is the
                       first claimant (the act's actor). The host fills it from `Fixtures surprise_level` where the target did not expect him
                       (`combat.py::combat_input`, `options.expected_by`); the module adds it to his net sigma on his first exchange of the fight's
                       first round and on nothing after (`fight.py::fight_round`, `wrapper.engagement`). The default `None` is no edge."""
    claimants: tuple
    ends: tuple
    wound_quantities: tuple
    terms: str = "death"
    kits: tuple = ()
    scores: tuple = ()
    addends: tuple = ()
    pool_add: Optional[float] = None
    pool_floor: Optional[float] = None
    opposition_rate: Optional[float] = None
    carried: tuple = (0.0, 0.0)
    attributes: tuple = ()
    traditions: tuple = ()
    techniques: tuple = ()
    axes: tuple = ()
    dispositions: tuple = ()
    mortal: tuple = ()
    decisiveness: tuple = ()
    short: tuple = ()
    opener_edge: Optional[str] = None


@dataclass(frozen=True)
class DuelState:
    """WHAT ONE PARTY CARRIES FROM ROUND TO ROUND, in the FRAME of the loop that calls `modules/combat/fight.py::fight_round`
    (the duel's `fight`, a skirmish's or a field's own loop), for one provider call: no adapter, module attribute or `World` field
    holds it, and it is outside `World.content_hash()`. The carried set is damage,
    stamina, concentration and poise; `form` is the WEAPON IN HAND (B18.09): `engagement` re-takes the weapon's base form at its start (B14.13), so what
    a round reads of it is WHICH RECORD of the kit is in hand, the primary or the secondary (a half-sword form of either names its base); a switch changes it
    (`fight.py::_combatants` lays it on; initiative, grip, lunge, facing and the selected mode are re-taken at the round's open measure).
      * `cumulative_damage` -- the party's damage so far this fight;
      * `stamina`, `conc`   -- live Stamina and Concentration; `None` is the start of a fight (the module derives the maximum);
      * `poise`             -- balance, `1.0` whole;
      * `form`              -- the weapon record in hand when the last round ended; `None` is the kit's own (the primary)."""
    cumulative_damage: int = 0
    stamina: Optional[float] = None
    conc: Optional[float] = None
    poise: float = 1.0
    form: Optional[str] = None


@dataclass(frozen=True)
class DuelRoundInput:
    """WHAT ONE ROUND READS (`fight_round`). Every number the roll takes is carried once, on `fighters`.
      * `fighters`    -- who they are: a `PersonalCombatInput` (ends, attributes, kits, terms, and the roll's numbers raw:
                         `scores`, `addends`, `pool_add`, `pool_floor`, `opposition_rate`);
      * `states`      -- `(DuelState, DuelState)`, in `fighters.claimants` order;
      * `plans`       -- per party `{phase: approach}`; a missing phase is `normal`;
      * `round`       -- 1-based;
      * `prev_closed` -- the measure the last round ended in;
      * `switch`      -- who changes weapon in the round, at its first closed beat (B18.09): the ids of the parties who put their secondary in hand, each of whom must carry one;
                         `()` is none, and `None` is no one (`wrapper.round_switchers`: the engine has no trigger of its own; only a host's answer
                         switches). A switch costs one `ACT_THRESHOLD` of the switcher's readiness."""
    fighters: PersonalCombatInput
    states: tuple
    plans: tuple
    round: int
    prev_closed: bool = False
    switch: Optional[tuple] = None


@dataclass(frozen=True)
class DuelRoundOutcome:
    """WHAT ONE ROUND RETURNS: how it ended, never who won (A-3: an ending, not a winner; the host reads the rest).
      * `states`   -- each party's `DuelState` as the round left it (the between-round recovery applied where the fight goes on);
      * `wounds`   -- `{id: {quantity: value}}` over `fighters.wound_quantities`, a fresh copy per party;
      * `felled`   -- the id of the party the round felled, or `None`;
      * `yielded`  -- the id of the party whose yield roll failed, or `None`;
      * `closed`   -- the measure the round ended in (the next round's `prev_closed`);
      * `trace`    -- this round's events;
      * `ended_by` -- a member of `modules/combat/vocabulary.py::ROUND_ENDS`: `engagement`'s own third element;
      * `exchanges`-- the round's `outcome` events;
      * `attempts` -- `{claimant id: attack attempts}`: the round's `roll`, `stophit` and pursued `disengage` events by striker."""
    states: tuple
    wounds: Mapping
    felled: Optional[str]
    yielded: Optional[str]
    closed: bool
    trace: tuple
    ended_by: str
    exchanges: int
    attempts: Mapping


@dataclass(frozen=True)
class MortalResult:
    """ONE FELLED PARTY'S MORTAL-WOUND DRAW (B15.07, PHY_A A3), returned on `CombatOutcome.mortal` by the module
    (`modules/combat/fight.py::mortal_wound`) and MAPPED by the host onto that party's `felled` and `wounds`
    (`seam/wrappers/combat.py::_wound_state`), which computes nothing (holonic §44.3: a wrapper that computes an outcome is the second resolver).
      * `mortal` -- he dies: the draw's band was Failure, and `felled` stands;
      * `wounds` -- his wounds after the draw: at least `max_wounds` at Partial (left for dead), the scene's otherwise;
      * `degree` -- the band (`core.degree`'s label of the one ladder, `degree_from_net`), for the trace."""
    mortal: bool
    wounds: int
    degree: str


@dataclass(frozen=True)
class PartyWounds:
    """One party's lifted `WoundTracker`: five FIXED fields (B14.01), whatever `wound_quantities` names. The host's
    `seam/wrappers/combat.py::_wound_state` reads it by that roster and refuses, by name, a roster member this record
    lacks."""
    felled: bool
    wounds: int
    max_wounds: int
    health_remaining: int
    health_full: int


@dataclass(frozen=True)
class Surrender:
    """The scene's `yield` event, lifted off its trace by the module entry (B14.01). `round` is the round at whose
    start or end the yield came (A-101; the engine's `yield` trace event names it `round`)."""
    by: str
    round: int
    accepted: Optional[bool]   # `None`: the scene ended with the yielder standing under `death` terms, the victor's choice the host's (B15.10)


@dataclass(frozen=True)
class DecisiveBeat:
    """The wound that ended the scene: the trace's last `wound` event that felled its victim (B14.01).
      * `by`     -- the striker's id;
      * `victim` -- the felled party's id;
      * `source` -- the engine's own site name for the wound: exchange | bind | stophit | pursuit | displace_graze | finalblow_riposte (a counter that fells, B15.09);
      * `weapon` -- the striker's weapon key as the fight opened (the `fight_start` event; the `wound` event carries none);
      * `round`  -- the round it landed in (A-101; the count of `round_start` events up to it)."""
    by: str
    victim: str
    source: str
    weapon: str
    round: int


@dataclass(frozen=True)
class SceneShape:
    """WHAT THE SCENE'S TRACE SAYS OF ITS COURSE, folded by the module entry from the trace it already holds (B14.15; a pure
    fold over `wound`, `round_start` and `yield`, no new engine event). The host reads it off the result and puts it on the
    act's Events (`loop/effects_combat.py::_eff_kill`); nothing is kept between scenes.
      * `rounds`      -- rounds fought: the `round_start` count (A-101; `CombatOutcome.rounds`);
      * `blows`       -- wounding blows LANDED, by claimant id (a `wound` event is emitted only for a blow that took Health);
      * `first_blood` -- who landed the first wounding blow, `None` where none landed;
      * `lead_changes`-- times the party ahead on Health fraction changed (a tie is no lead and no change);
      * `nearest`     -- each party's lowest Health remaining during the scene, in points (his Health when no blow reached him);
      * `shaken`, `rallied` -- the yield roll's `shaken` and `rallied` events, counted by the party they befell (B42.01; `rallied` is an overwhelming yield roll, not a recovery from `shaken`: only about 3 percent of rallied events follow a shaken for the same man, and the count carries no round); a party with
        none is absent, so a scene with neither is the shape it was.
    A party whose Combatant carries no tracker has no full Health to read a fraction against: it is absent from `nearest`
    and the scene's `lead_changes` is `0`."""
    rounds: int
    blows: Mapping[str, int]
    first_blood: Optional[str]
    lead_changes: int
    nearest: Mapping[str, int]
    shaken: Mapping[str, int] = field(default_factory=dict)
    rallied: Mapping[str, int] = field(default_factory=dict)


@dataclass(frozen=True)
class CombatOutcome:
    """WHAT THE `combat` MODULE ENTRY RETURNS FOR ONE SCENE (B14.01; the combat entry's output record, as `Margin` is
    the social contest's).

    ⚠ THIS RECORD IS NOT A `Margin`, AND MUST NOT BE 'FIXED' INTO ONE. Combat's degree is read off its WOUND STATE
    (`seam/ladder.py::combat_degree` over `wounds`), never off a net and an obstacle; a `net`/`ob` pair here would
    make the module a second resolver (Jordan, 2026-09-03: *"kill/wound degrees should be directly taken from scene
    combat"*). Nor does it name a winner: who prevailed is the fold's reading of `wounds` and `surrender`.

      * `claimants` -- `(A, B)`, as the input;
      * `wounds`    -- `{claimant id: PartyWounds}`; a party whose Combatant carries no tracker is ABSENT (the host
                       refuses it by name);
      * `surrender` -- the scene's `yield` event the engine did not refuse, or `None` (a refused declaration is not a surrender);
      * `beat`      -- the wound that felled a party, or `None` when nobody was felled;
      * `rounds`    -- rounds fought (A-101; the `round_start` count);
      * `shape`     -- the scene's course, folded from its trace (B14.15);
      * `trace`     -- the scene's events, for a viewer; `shape` and `beat` are the only folds of it;
      * `mortal`    -- `{party id: MortalResult}` for each party the scene felled, where the record carried the draw's operands
                       (`PersonalCombatInput.mortal`, B15.07); empty where it carried none. `wounds` stays the scene's tracker: the host maps
                       this onto it."""
    claimants: tuple
    wounds: Mapping[str, PartyWounds]
    surrender: Optional[Surrender]
    beat: Optional[DecisiveBeat]
    rounds: int
    shape: SceneShape
    trace: tuple
    mortal: Mapping[str, MortalResult] = field(default_factory=dict)


@dataclass(frozen=True)
class CombatRoundView:
    """What a PLAYABLE fight's per-round decider reads, and nothing else (v10 REM-31, IN-46).

    Built by the `combat` module entry (`modules/combat/fight.py::fight`) at the top of each round, before
    any draw of that round, and handed OUTWARD to the host's decider -- the one record that crosses the
    module boundary in that direction. It names the quantities the input record already names and the
    round index, never a `Combatant` (the design's `## Re-read at B-L`, [ASSUMPTION]):
      * `round`       -- the 1-based round about to be fought;
      * `claimants`   -- `PersonalCombatInput.claimants`, `(A, B)`;
      * `wound_state` -- `{id: {quantity: value}}` over `PersonalCombatInput.wound_quantities`, a fresh copy
                         per call, so a decider that mutates it moves nothing in the engine."""
    round: int
    claimants: tuple
    wound_state: Mapping


#: THE ROLE a host's decider for a PLAYABLE fight is stored under in `PlayHost.deciders`: the per-round decider of a PLAYABLE fight (`combat.fight`, a `composition.json` row).
DECIDE_ROLE = "combat.fight"


@dataclass(frozen=True)
class PlayHost:
    """THE HOST'S ONE OPTIONAL ARGUMENT for PLAYABLE (v10 REM-31, IN-46; A-25's *"a `game/` scene for which
    the driver suspends"*). `SeasonDriver.season(..., host=)` threads it to ENCOUNTER alone, through
    `_contest` and `seam/contest.py::contest` to the provider, the path `contest_max_depth` already takes.
      * `persons`  -- the ids the host plays. The mode is a PARTY TEST (`seam/wrappers/_entry.py::played_by`, where a played party's decider is chosen; `seam/wrappers/sigma.py` pre-filters its own speakers by `host.persons` first): a
                      scene either of whose parties is in this set is PLAYABLE for a role the host has a decider for; every other
                      scene, and every scene with no host, is AUTOMATED;
      * `deciders` -- B24.05, B34.15: `module role -> decide(view) -> choice` (`combat.fight`, `social_contest.proceeding`, ...). A decider is written
                      to draw nothing, write nothing and hold no token (CONVENTION; `test_rem31_grid_suspension.py::test_no_draw_and_no_mint_while_suspended`
                      checks the shipped deciders): it is called inside the provider's frame, with the driver below it on the stack (a call-out, not a
                      return), and its return is the only resume. The wrapper resolves a role's decider (`decider_for`) and passes it as `decide=`; a role
                      with none is AUTOMATED for this host. Empty by default, so a host built with none is the host that is not there (a season's hash is the
                      same with it and without). A fight's decider is `deciders[DECIDE_ROLE]`; there is no other store.
    A scene with no decider is decided by the person's own policy (`11_GO_fidelity_and_campaign_modes` §2): the one a person's chooser supplies, never a
    module constant, so a player who lets a scene resolve gets what an NPC with his sheet would get. THE PRESENT INTERIM is the module default: `decide=None`
    reaches `modules/combat/fight.py` as the engine's own engage-every-turn loop, a constant, the same for an NPC and for a player who declines, so nothing
    is forked today and the clause binds the decider that replaces it.
    Nothing records the mode: no Event, id purpose, carrier or `RESOLVED` field names it."""
    persons: frozenset
    deciders: Mapping[str, Callable] = field(default_factory=dict)

    def decider_for(self, role: str) -> Optional[Callable]:
        """The host's decider for `role`, or `None` (the role is AUTOMATED for this host)."""
        return self.deciders.get(role)


@dataclass(frozen=True)
class FieldOrder:
    """CP-T04-02: ONE SIDE'S STANDING ORDER as the field reads it -- the content of the `standing_order`
    Record `seam/wrappers/mass_battle.py::field_input` chose (`rosters.yaml: record_kinds`): `retreat_at`, one of `ORDER_RETREAT_AT`, which the
    module reads (CP-T04-03) as each subunit's `own_strength` retreat Order. A plain string: the closed set is the module's (`engine/substrate/battle_orders.py`). B22.32 (H-361): the order
    carries no `role`; a unit's role is its army's."""
    retreat_at: str


@dataclass(frozen=True)
class CommandRecord:
    """B19.02 (27A-1): one commander's or one officer's typed record on the field's input; the module reads these fields and no
    `World` (A-25). Absent (`None` on `MassBattleInput.commanders`) is a side with no record, which reads no literal `command`
    integer (D-U1-11g: the 1..7 integer is retired).
      * `person`  -- the person id, for the report only; the module reads nothing by it;
      * `score`   -- the skill score in `command`, or the untrained score (`pool.py::skill_score`, which the builder calls);
      * `addends` -- whole dice from the registered pool addends (practice) (D-U1-01);
      * `levels`  -- signed sigma: the two attribute rows summed (`sigma.py::advantage_sigma`), and the `office` level of the
                     seat the march is made through (D-U1-01; the commander only);
      * `post`    -- the unit he rides with (the commander only); `None` is the army's rear centre;
      * `fed_by`  -- U1 §8's reason trail rows, echoed on the report."""
    person: str
    score: int
    addends: int
    levels: float
    post: Optional[str]
    fed_by: tuple


@dataclass(frozen=True)
class MassBattleInput:
    """What the `mass_battle` module's field reads, and nothing else (plan position `31c`).

    Built by `seam/wrappers/mass_battle.py::field_input` (the host input builder) from `World`, after
    the adapter's PARTY-GAP checks and its `Unopposed` branch (an empty defending side is never fought):
      * `weights`   -- `(attacker, defender)`, each a tuple of `Person.weight`, one per side member
                       `World` holds, in side order: the claimants, then the subject's members mustered
                       at the rung. The module sums each into its side's troops;
      * `territory` -- the geography territory id of the place fought over, or `None`
                       (`mass_battle.py::_territory_of`);
      * `fort_level` -- its fortification, `world_q.fortification_of`, in `[0.0, 1.0]`;
      * `stances`   -- `(attacker, defender)`: each side's weight-mean stance toward its own faction
                       (`mass_battle.py::_side_stance`), which the module turns into a morale-start. ⚠ Since
                       v11 CR-87 (5) that referent also carries every member's build-time loyalty row (H-256);
      * `walls_dr`  -- the `field_walls_dr` fixture (`H-150`); `None` is A.9's own number, which the
                       module reads from its terrain table;
      * `origin`    -- the geography territory id the attacking side marched from, or `None` where it
                       has no one origin (`mass_battle.py::_origin_of`, MB-05r). The module decides from
                       it and `territory` whether the march crossed a river (`terrain.py::river_crossed`);
      * `members`   -- CP-T04-01: `(attacker, defender)`, each a tuple of person ids, ONE PER ENTRY OF `weights`, in the
                       same order (`field_input` filters both by the same test). Read only on the `person` arm;
                       `((), ())`, the default, names nobody;
      * `units`  -- CP-T04-01: the `field_units` fixture (`H-359`), `side` or `person`. `side`, the default, is
                       the side as it was: one subunit sized by Σ weight. `person` is one subunit per member;
      * `orders`    -- CP-T04-02 (`H-361`): `(attacker, defender)`, each a `FieldOrder` or `None`, the standing order
                       `field_input` read for that side (the `standing_order` Record its faction's seat holds
                       about the place marched on whose holder edge is newest). `None`, the default, is both sides
                       without one: the field as it was;
      * `geography` -- the parsed geography file (`data/geography.py::geography`, read once per process
                       and SHARED by every record: read-only). The module's terrain lookup and river test
                       read it here and open no file. `repr=False`: a record in an assertion message
                       prints its facts, not a 37 KB map;
      * `condition_scale` -- B17.03: the body scale (`Fixtures condition_scale`) the module quantises each survivor share onto
                       (`FieldOutcome`): a share is `round(condition_scale x hp_left / hp_start)`, so a side the battle never
                       touched reads exactly the scale. The host's, handed on unread;
      * `orders_of_battle` -- ED-IN-0306: `(attacker, defender)`, each an `OrderOfBattle` (the module's own typed
                       record, `modules/mass_battle/orderofbattle.py`, held here as an opaque value: `engine/`
                       imports no module code) or `None`. `None` on both sides -- the default -- is the field as
                       it was: one headcount line per side. A side with an order of battle fights as that order
                       says; the record's headcounts are authoritative and `weights` is not read for that side;
      * `commanders` -- B19.02 (27A-1): `(attacker, defender)`, each a `CommandRecord` or `None`. `(None, None)`, the default,
                       is both sides with no record: the field as it was;
      * `pool_add`  -- B19.02: the obedience draw's pool addend; `0`, the default, is the field as it was;
      * `pool_floor` -- B19.02: the obedience draw's pool floor; `0`, the default, is the field as it was;
      * `obey_task` -- B19.02: the obedience draw's task; `0.0`, the default, is the field as it was. (Read: `massbattle` writes it to
                       `Army.obey_task` (with `obey_pool_add`, `obey_pool_floor`) and `core/contact.py` reads them in `pool_terms`
                       and the obstacle of the obedience draw, B19.05);
      * `entry_stamina` -- B19.28: `(attacker, defender)`, each side's share of full stamina at the start, in `[0, 1]`. A side's
                       entry is one number (the whole side), or a tuple of numbers, one per unit of that side's army in the order
                       the field builds them (the per-part form, so a later bout can start each unit at what the bout before left
                       it); a unit stands in columns, and a column two units stand in takes the lower entry. `(1.0, 1.0)`, the
                       default, writes nothing: the field as it was. Refused, not ignored, where the engine keeps no column grid;
      * `max_bouts` -- B19.22: the most bouts the field is fought in (`references/troops.yaml: deployment.max_bouts`, read by
                       `field_input`; a whole number of at least 1). A bout is one run of the engine's battle (18 ticks); a later one is
                       fought when the bout before ended with neither side out, after a lull that rests the columns
                       (`orchestration.between_turn_recovery`). `1`, the default, is the field as it was: one bout, no lull;
      * `interventions` -- B20.04 (MGR §5): `((side, window, CommanderAction), ...)`, `side` 'A' or 'B', `window` 1-based as
                       `FieldWindowView.window` is, at most one a side a window. When `resolve_field` is given no `decide`, the module
                       applies each listed action at its window; given a `decide`, the decider's choices are used and this is not read.
                       `()`, the default, is the delegated field: the standing orders decide. Feeding back `FieldOutcome.interventions`
                       replays a commanded field as it was;
      * `officer_pools` -- B20.16 (27D-2, 7b-16): `(attacker, defender)`, each `((unit name, pool or None), ...)`, one for each unit of that side's order of battle
                       whose officer carries a `CommandRecord`: the dice of that officer AS THE SIDE'S COMMANDER BELIEVES THEM, built by `seam/wrappers/mass_battle.py::field_input`
                       from the claims in his own ledger, `None` where he holds none. The module copies each into the commander's `FieldWindowView` and never reads the
                       officer's own record for it. `((), ())`, the default, is a side with none: every `officer_pool` in a view reads `None`, and nothing else reads this;
      * `duel_inputs` -- B30.03 (UMR §3, MGR §7): `(((attacker unit name, defender unit name), PersonalCombatInput), ...)`, one for each pair of units whose two officers
                       could meet, built host-side by `seam/wrappers/combat.py::combat_input` from the two officers' persons (the pair's halves, `claimants` in side order). The module
                       builds each window's `DuelRoundInput` from it and keeps the two `DuelState`s in its loop's frame; with no `duel` handed to the entry it is not read.
                       `()`, the default, is a field with no officers' duel: the field as it was."""
    weights: tuple
    territory: Optional[str]
    fort_level: float
    stances: tuple
    walls_dr: Optional[int]
    origin: Optional[str]
    geography: Mapping = field(repr=False)
    condition_scale: int
    orders_of_battle: Optional[tuple] = None
    members: tuple = ((), ())
    units: str = "side"
    orders: Optional[tuple] = None
    commanders: tuple = (None, None)
    pool_add: int = 0
    pool_floor: int = 0
    obey_task: float = 0.0
    entry_stamina: tuple = (1.0, 1.0)
    max_bouts: int = 1
    interventions: tuple = ()
    officer_pools: tuple = ((), ())
    duel_inputs: tuple = ()


#: B30.04: the two rows of a squad's grid, front first (the places a side's persons stand in).
SQUAD_ROWS = ('front', 'rear')


@dataclass(frozen=True)
class SquadMember:
    """B30.04 (UMR §3 row 2): one person of a squad side. `person` is the person id; `row` is `front` or `rear` and `file` a whole number from 1
    (the place on the grid, `references/troops.yaml: deployment.rows` and `files`); `standing_orders` is `((condition, response), ...)`, at most
    `battle_orders.json: standing_order_cap`, in priority order, `()` the empty sheet (fight the one opposite at the `normal` approach); `combat` is
    this person's half of a `PersonalCombatInput`, held as an opaque value (`engine/` imports no module code)."""
    person: str
    row: str
    file: int
    standing_orders: tuple = ()
    combat: Any = None

    def __post_init__(self):
        from engine.substrate import battle_orders as bo
        if self.row not in SQUAD_ROWS:
            raise ValueError(f"squad member {self.person!r}: row {self.row!r} is not one of {SQUAD_ROWS}")
        if isinstance(self.file, bool) or not isinstance(self.file, int) or self.file < 1:
            raise ValueError(f"squad member {self.person!r}: file {self.file!r} is not a whole number of at least 1")
        if len(self.standing_orders) > bo.STANDING_ORDER_CAP:
            raise ValueError(f"squad member {self.person!r}: {len(self.standing_orders)} standing orders is more than standing_order_cap ({bo.STANDING_ORDER_CAP})")
        for condition, response in self.standing_orders:
            if condition not in bo.CONDITIONS:
                raise ValueError(f"squad member {self.person!r}: condition {condition!r} is not one of {bo.CONDITIONS}")
            if response not in bo.RESPONSES:
                raise ValueError(f"squad member {self.person!r}: response {response!r} is not one of {bo.RESPONSES}")


@dataclass(frozen=True)
class SquadInput:
    """B30.04 (UMR §3 row 2, the squad proposal §2): WHAT `mass_battle.resolve_squad` reads, and nothing else (B30.05 registers it).

      * `sides`   -- `(attacker, defender)`, each a tuple of `SquadMember`, in claimant order, front row first;
      * `leaders` -- `(attacker leader, defender leader)`, each a person id of that side: the acting person for the attackers, the holder of the target
                     for the defenders;
      * `condition_scale` -- B30.05: the body scale (`Fixtures condition_scale`) the entry quantises each member's remaining body onto, as `MassBattleInput.condition_scale`.
    Built by `seam/wrappers/mass_battle.py::squad_input`. A member's `combat` is his HALF: the `combat_input` of the person against himself, so each per-party tuple of the record
    holds him at index 0; the entry builds each pairing's record from the two halves."""
    sides: tuple
    leaders: tuple
    condition_scale: int


# B17.03: THE FIELD'S OUTPUT RECORD, on every arm. `modules/mass_battle/massbattle.py::resolve_field` returns one; the host adapter
# (`seam/wrappers/mass_battle.py::resolve`) lifts it, `seam/ladder.py::field_degree` reads the band off its two sides' flags and
# `loop/effects_combat.py::_eff_march` writes each person's casualty from the share of the part he is, else of his side.
# FIELD_ENDED is the one closed set of how a field stopped; the base fields are declared HERE and the other fields of the one
# `FieldOutcome` land each with its own proposal and are declared nowhere else (D-U1-11e).
FIELD_ENDED = ("rout", "concession", "time")

# B22.03 (`27_MB_E`, D-U1-11e): how a PART stood at the field's end, the one closed set `PartOutcome.ended` is drawn from. `withdrew` is a part that left in good order under its own
# `retreat_at` order; `gave_ground` one that fell back fighting; `routed` one that broke and did not return to the line; `rallied` one that broke and did.
PART_ENDED = ("stood", "gave_ground", "routed", "rallied", "withdrew")


@dataclass(frozen=True)
class PartOutcome:
    """One part of a side: a member's person id (the headcount `person` arm) or a cohort's (the army path). `share` is its
    survivors on the body scale, `round(condition_scale x hp_left / hp_start)`, `0..scale`; `routed` is whether its unit broke.

    B19.53 (D-U1-11e): the part's five loss fields, declared HERE and nowhere else (no `pursuit_loss` per side), each at a default
    that is the field as it was; B19.58 to B19.60 fill them (all five are filled now). `fight_loss` is the share of its men lost before it
    broke or the field ended, `(scale - share) / scale - pursuit_loss` (never below 0), written by `massbattle._grade`; `pursuit_loss` is the share lost after it broke;
    `captured` is, of those lost, the share taken alive (the source's `taken`, S-2); `gave_ground` is whether the part gave
    ground; `rallied` is whether a routed part rallied.

    B22.03 (`27_MB_E` 27E-2, D-U1-11e): `stamina_left` is the share of full stamina the part's men ended the field with, in [0, 1] (the troop-weighted mean over the units it
    fed of each unit's density-weighted mean over its live column blocks, `massbattle._unit_stamina`; 1.0 where the engine keeps no column grid and for every part a field
    does not tire), and `ended` is the part's end state (`PART_ENDED`). The defaults are a part no field named them on: it stood at full stamina."""
    id: str
    share: int
    routed: bool
    fight_loss: float = 0.0
    pursuit_loss: float = 0.0
    captured: float = 0.0
    gave_ground: bool = False
    rallied: bool = False
    stamina_left: float = 1.0
    ended: str = "stood"

    def __post_init__(self) -> None:
        if self.ended not in PART_ENDED:
            raise ValueError(f"PartOutcome.ended {self.ended!r} is not one of {PART_ENDED}")
        if isinstance(self.stamina_left, bool) or not 0.0 <= self.stamina_left <= 1.0:
            raise ValueError(f"PartOutcome.stamina_left is a share in [0, 1], got {self.stamina_left!r}")


@dataclass(frozen=True)
class SideOutcome:
    """One side of a finished field. `share` is the side's survivors on the same scale; `parts` are its `PartOutcome`s in
    input order, `()` on the headcount `side` arm; `broke_first` is the part id that broke on its own account first (the engine's
    own order of breaking, `battle_loop.run_battle`), or `None`."""
    share: int
    routed: bool
    conceded: bool
    parts: tuple
    broke_first: Optional[str]


@dataclass(frozen=True)
class PhaseSummary:
    """What one phase of a battle (six ticks, `TICKS_PER_PHASE`) cost each side (B20.05, SCN §D). `phase` counts from 0; a bout's phases fold onto the
    same three, so a field of several bouts has at most three. `attacker` and `defender` are each `(lost_share, parts_broken)`: the share of the side's
    men the phase took, an integer on the body scale (the difference of the side's quantised survivors at the phase's two ends, so the phases of a side
    add to `scale - share` exactly), and how many of its units broke in the phase. `flanked` is `(attacker, defender)`: whether the phase's contact struck that
    side on the flank or rear on the whole (its mean octagon multiplier over the phase's exchanges at the flank's or above)."""
    phase: int
    attacker: tuple = (0, 0)
    defender: tuple = (0, 0)
    flanked: tuple = (False, False)


#: THE DRAW KIND a rally is traced under (`FieldReport.draws`' fifth member), named because the word is also an `arrangements.yaml` row id: a reader comparing it names this, and the
#: comparison is not read as a branch on that arrangement (`tests/test_sc01_the_bar.py`'s closure scan).
RALLY_DRAW = "rally"


@dataclass(frozen=True)
class FieldReport:
    """The report of a field, what a commander's after-action report says (B20.05, U-6): the members are declared here, each with a default so a
    `FieldOutcome` built by any arm before its item lands stays valid, and each added by its own item. `phases` is the `PhaseSummary`s of the
    battle in order, `()` where none was fought or none was traced. `orders_fired` (B20.06, MGR §6) is `((tick, unit, trigger), ...)`, each standing order
    the engine applied, in the order applied: the tick, the name the unit goes by in a window's view and an action, and the order's trigger (`()` where none fired).
    The commander's actions taken are not a second member: they are `FieldOutcome.interventions`, which the report is written beside (one copy).
    `truncated_troops` (B20.07, R-29) is the troops the engine dropped from the fight for want of a sub-phase: the engaged-troop weight of the pairs in
    the depth groups past the fifth (`config.MAX_SUB_PHASES`), which deal no damage that tick, summed over every tick of every bout, a whole number.
    A troop dropped on several ticks is counted on each. `0` is a field no group of which was past the bound.
    `draws` (B20.23, 27_MB_C 27C-1) is `((bout, tick, side, unit, kind, band), ...)`, each named draw the field made, in the order it fell: the bout it fell in
    (counted from 1), then the tick (bout-local; `None` for a draw made outside a tick: the recall, the feint), the side `A` or `B`, the unit, the kind (`stand`,
    `close`, `obey`, `rally`, `recall`, `feint`, `chase`, `pursuit`, `captured`, `shock`, and B30.03's `duel`) and the band the draw graded to. `()` is a field that made none. `minutes` (26 §3) is the
    field's duration, `bouts x deployment.scale.bout_minutes`; `0` where no field was traced."""
    phases: tuple = ()
    orders_fired: tuple = ()
    truncated_troops: int = 0
    draws: tuple = ()
    minutes: int = 0


@dataclass(frozen=True)
class FieldOutcome:
    """What the mass-battle module's field returns (B17.03; A-3: no `verdict`, the host's `field_degree` reads the band off the two
    sides' flags). `ended` is `FIELD_ENDED`: `rout` when a side's army routed, `concession` when a side gave the field up,
    `time` when the ticks ran down; `ticks` is the field's ticks run. Shares are integers on the body scale, quantised at this seam
    (A-29: the engine's floats are declared floats now; this is not an integer-state commitment). `bouts` (B19.22, D-U1-11e) is how
    many bouts the field was fought in, `1..max_bouts`; `ticks` is the sum over them. The end state is the last bout's.
    `interventions` (B20.04, MGR §5, D-U1-11e) is the commander actions taken at the field's windows, `((side, window, CommanderAction), ...)` in the
    order taken, a `none` not listed: a decider's choices, or the listed ones of `MassBattleInput.interventions` that a field with no decider
    applied. `()` is the delegated field. `resolve_field(replace(inp, interventions=out.interventions), rng)` returns `out`.
    `report` (B20.05, SCN §D, D-U1-11e) is the field's `FieldReport`: what each phase cost each side, read off the engine's own trace.
    `unresolved_contacts` (B30.03, PB step 5) is the officers' duel contacts a window could not resolve, `((window, attacker unit, defender unit, refusal), ...)`: the refusal
    is the typed `ContestError` the nested entry returned at the depth cap, and the contact is left as it was. `()` is none."""
    ended: str
    ticks: int
    attacker: SideOutcome
    defender: SideOutcome
    bouts: int = 1
    interventions: tuple = ()
    report: FieldReport = FieldReport()
    unresolved_contacts: tuple = ()

    def __post_init__(self) -> None:
        if self.ended not in FIELD_ENDED:
            raise ValueError(f"FieldOutcome.ended {self.ended!r} is not one of {FIELD_ENDED}")


# ---------------------------------------------------------------------------
# v9 FI-02 + FI-03 (`SM-3`, `ED-FI-0002`): THE FIELDWORK SCENE'S RECORDS -- the `inquiry` role's
# input and output, built and held by `seam/wrappers/fieldwork.py`, read by `modules/fieldwork/find.py`.
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class TrailItem:
    """One Event an inquiry COULD uncover: a covert deed the investigator did not witness
    (`epistemic.trail_of`, the host's projection). Its id, its kind and when it was emitted -- what
    the module orders by; the Event itself stays with the host."""
    event_id: str
    kind: str
    emitted_at: int


@dataclass(frozen=True)
class FieldworkInput:
    """What the fieldwork module's `find` reads, and nothing else.

    Built by `seam/wrappers/fieldwork.py::fieldwork_input` (the host input builder) from `World`:
      * `band`  -- the finding Event's degree (`Event.degree`), the one ladder's reading of the
                   inquiry's roll; `None` for an ungraded finding;
      * `items` -- the trail the host projected for the inquiry's subject (`TrailItem`s);
      * `terms` -- `rosters.yaml: finding_terms`, band -> the observation terms a finding at that band
                   shows. Handed in because a module holds no data (A-25), on `MassBattleInput.geography`'s
                   precedent."""
    band: Optional[str]
    items: tuple
    terms: Mapping


@dataclass(frozen=True)
class Findings:
    """What the fieldwork module's `find` returns, and the host adapter refuses anything else: per
    uncovered trail item, `(event id, the terms shown)`. Empty is a real answer -- nothing found."""
    found: tuple


# B12b.08 (`16_PESSIMIST_WR_A_the_road_is_drawn` edit 2, A-25, A-29): the road's typed pair. Read by `modules/settlements/exposure.py`, built by
# `queries/world_q.py::road_input` (B12b.09). No `World` crosses.

@dataclass(frozen=True)
class RoadInput:
    """What `settlements.exposure` reads, and nothing else:
      * `travellers` -- `((pid, pool, obstacle, draw_key), ...)`, one per traveller whose last leg crossed a border, in the host's order. `pool` the one pool
                        rule's number (`seam/wrappers/pool.py::faculty`, fractional where a score is, A-5), `obstacle` a declared float (A-29: the obstacle is fractional, never rounded), `draw_key`
                        the 16-hex key of the keyed draw `(world_seed, tick, pid, "road:<leg index>")` (A-30, `state.ids.draw_factory`) -- a key, not a `Draw`, so
                        the record stays a value."""
    travellers: tuple


@dataclass(frozen=True)
class RoadOutcome:
    """What `settlements.exposure` returns: `rows`, `((pid, degree), ...)` in the input's order, `degree` a `dice_engine.Degree`, one per traveller."""
    rows: tuple


# R04.c2d B37.04 (`HAP_A` edit 4): the spell's typed pair. Read by `modules/bodies/spell.py`, built by `queries/world_q.py::spell_input`. No `World` crosses.

@dataclass(frozen=True)
class SpellInput:
    """What `bodies.spell` reads, and nothing else: `strikes` -- `((pid, pool, obstacle, draw_key), ...)`, one per person the bodies pass's strike draw hit, in `pid` order.
    `pool` the one pool rule's number, `obstacle` a declared number (`world_q.mortal_terms`' spell obstacle), `draw_key` the 16-hex key of the keyed draw
    `(world_seed, tick, pid, "spell")` (A-30)."""
    strikes: tuple


@dataclass(frozen=True)
class SpellOutcome:
    """What `bodies.spell` returns: `rows`, `((pid, degree), ...)` in the input's order, `degree` a `dice_engine.Degree`."""
    rows: tuple


# ---------------------------------------------------------------------------
# THE SETTLEMENTS MODULE'S LARDER RECORDS (v9 IN-07 E1; `proposals/2026-10-07-settlements-computation-
# modules.md` §3 E1, intent only). Read by `modules/settlements/larder.py`'s two `query` entries; built
# by `queries/world_q.py`'s projection builders, which also turn the output back into the public dict
# shapes. ⚠ EVERY COLLECTION IS AN ORDERED TUPLE, NEVER A MAPPING: the order the draw debits a rung's
# kinds reaches `Rung.stores`' insertion order (the content hash no longer reads it: GO-07 folds a
# mapping sorted by its encoded keys; the order still decides what a reader iterating `stores` sees).
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Eater:
    """One housed person the larder draw considers: id, home rung, `Person.weight` and
    `Person.is_cohort` -- the carrier's own predicate, handed in so the module never re-derives it."""
    pid: str
    home: str
    weight: int
    is_cohort: bool


@dataclass(frozen=True)
class LarderInput:
    """What `settlements.larder_draw` reads, and nothing else. Built by
    `queries/world_q.py::larder_input` from `World`:
      * `weights` -- `subsistence_weight`, `((kind, weight), ...)` sorted by kind;
      * `eaters`  -- every housed person (`home_of`), `Eater`s sorted by pid, cohort or not;
      * `ladders` -- `((home, (rung, parent, ...)), ...)`: each COHORT eater's home's containment
                     ancestry (only a cohort eats, so no other home is projected), the home first, cut at
                     the first id that is not a rung and, under `through`, after his settlement;
      * `stores`  -- `((rung, ((kind, units), ...)), ...)` for every rung on a cohort ladder or beyond it, each in its
                     own `Rung.stores` order. An eater whose home has no ladder here draws from nothing,
                     so the cohort exemption (`larder_draw`'s) and this projection must agree;
      * `walk`    -- `Fixtures.larder_walk` (B12a.53, `H-528`): `"first"` (the control; `through` ships; the draw is the first
                     stocked rung's alone) or `"through"` (the remainder goes on up the ladder). Last, with a
                     default, so the positional empty `LarderInput((), (), (), ())` of `_larder_parts`' head builds.
      * `beyond`  -- ED-SE-0098: `((home, (rung, ...)), ...)`, the rungs outside a home's own town that feed it with nobody sending anything, walked once its
                     own ladder is done with: the towns the open roads reach, nearest first, then the stores above it. `()` under `first`, and for a home in no town;
      * `order`   -- B12b.39: the cohort pids in the season's DRAWN order (`world_q._larder_order`), the order the units a short rung's
                     proportional shares leave over go out in, one each. `()` (the default, the control) is host order."""
    weights: tuple
    eaters: tuple
    ladders: tuple
    stores: tuple
    walk: str = "first"
    order: tuple = ()
    beyond: tuple = ()


@dataclass(frozen=True)
class DrawRow:
    """One eater's draw: `cells` is `((kind, want, take, source or None, parts), ...)` in kind order. `source` is
    the first rung the walk drew from (the first it pointed at when a short rung's share gave it nothing); `parts` is
    `((rung, units), ...)`, every rung it drew from in walk order (`sum(units) == take`; `()` where nothing was drawn). The debit reads `parts`."""
    pid: str
    home: str
    cells: tuple


@dataclass(frozen=True)
class DrawRecord:
    """What `settlements.larder_draw` returns: one `DrawRow` per eating cohort, in pid order."""
    rows: tuple


@dataclass(frozen=True)
class Under:
    """What `settlements.drawn_under` reads: a draw, the subtree (`world_q._subtree`) whose homes
    count, and the column summed -- `"want"` (`demanded`) or `"take"` (`delivered`)."""
    record: DrawRecord
    subtree: frozenset
    column: str


# v9 IN-07 E2: the `settlements.subsist` step_call's records -- one season's subsistence ledger. Built by
# `queries/world_q.py::subsist_input`, read by `modules/settlements/subsist.py`, interpreted by MATTER
# (`loop/matter.py`), which makes every write from the outcome.

@dataclass(frozen=True)
class SubsistInput:
    """What `settlements.subsist` reads, and nothing else. Built by `queries/world_q.py::subsist_input`:
      * `larder`    -- the `LarderInput` the draw reads (`larder_input`'s projection);
      * `chains`    -- `((home, (home, parent, ..., root)), ...)` per COHORT home, sorted: each home's whole
                       containment ancestry (`ancestry`), NOT cut at a non-rung as a ladder is. A drained
                       rung's gap counts the eaters whose chain passes through it -- `_subtree`'s
                       membership read from the other end on a single-parent containment tree (every
                       builder's; `World.add_tenure` checks ascent, not uniqueness, and `parent_of`
                       takes the first live edge), which is what `demanded`/`delivered` sum;
      * `body_step` -- the `body_step` fixture: body lost per unit short (`0` is the control arm);
      * `bodies`    -- `((pid, Person.body), ...)` for every eater in `larder.eaters`, sorted by pid;
      * `severity`  -- `((pid, multiplier), ...)` (B12a.59): the hunger draw's per-eater multiplier on the body
                       lost per unit short; empty means 1 for every eater. Last, with a default, so the
                       four-argument build of `world_q.subsist_input` stays valid;
      * `per_head`  -- B12b.35: the `hunger_loss` fixture read as `"per_head"`: the body lost per unit short is
                       divided by the eater's weight (`body_step x units // weight`); False (`"per_cohort"`) is
                       today's loss, undivided. Last, with a default, as `severity` was;
      * `short_before` -- B12b.40: `((pid, (kind, ...)), ...)` sorted, the kinds each person was short of in the LAST
                       barrier (`World._subsistence_shortfall`, read before MATTER overwrites it); `()` is a first season,
                       where nobody is yet known to be short (a loaded world holds the snapshot's record). A kind in it is no crossing this season;
      * `once_held` -- B12b.40: `((rung, (kind, ...)), ...)` sorted, the kinds each ladder rung's `stores` carries a KEY
                       for (a held-and-emptied kind keeps its key at 0): where a dearth with no drained source is reported."""
    larder: LarderInput
    chains: tuple
    body_step: int
    bodies: tuple
    severity: tuple = ()
    per_head: bool = False
    short_before: tuple = ()
    once_held: tuple = ()


@dataclass(frozen=True)
class BodyFall:
    """One body the season's dearth falls: who, and the body it falls to (`max(0, body - lost)`); the
    host reads death as `body_after <= 0`."""
    pid: str
    body_after: int


@dataclass(frozen=True)
class SubsistOutcome:
    """What `settlements.subsist` returns. Every collection is an ordered tuple:
      * `draw`            -- the `DrawRecord` (`settlements.larder_draw`'s, the same rule);
      * `short_by_person` -- `((pid, ((kind, units), ...)), ...)`, pid order then kind order;
      * `shortfalls`      -- `((rung, ((kind, units), ...)), ...)`: each drained rung (sorted) with its
                             subtree's positive gap per kind it ran out of (sorted), `want - take` summed;
      * `falls`           -- `BodyFall`s, pid order, only where the loss is `> 0`;
      * `larder_after`    -- `((rung, ((kind, units), ...)), ...)`, sorted rung, changed rungs only; kinds
                             in the order the draw first debited them (it reaches `Rung.stores`' order);
      * `short_at`        -- B12b.41: `((pid, rung), ...)`, pid order, the rung each short eater was short at (the rung that gave out for its
                             first short kind, else R2's: the first ladder rung that ever carried a key for the kind, else the ladder's first).
                             It is where a hunger fall's cause is read (`loop/matter.py`), NOT the report's rung: a chronic dearth has one here and reports none."""
    draw: DrawRecord
    short_by_person: tuple
    shortfalls: tuple
    falls: tuple
    larder_after: tuple
    short_at: tuple = ()


# v9 IN-07 E3: the `settlements.produce` step_call's records -- one season's yield and credit. Built by
# `queries/world_q.py::produce_input`, read by `modules/settlements/produce.py`, interpreted by MATTER
# (`loop/matter.py`), which makes the `yield` and `stores` writes from the outcome.

@dataclass(frozen=True)
class ProduceInput:
    """What `settlements.produce` reads, and nothing else. Built by `queries/world_q.py::produce_input`:
      * `table`        -- `((site_kind, ((kind, base), ...)), ...)`: `SITE_YIELD`, each kind's bases in
                          its table order (that order reaches `Rung.stores`' key order);
      * `scale`        -- the `condition_scale` fixture, as MATTER read it;
      * `factor`       -- `((rung, factor), ...)`, sorted, one entry per rung in `stores` (the same rungs):
                          that rung's `world_q.season_factor_of`, as MATTER read it through
                          `world_q.season_factors_by_rung` (one draw a season per TERRITORY, keyed on its
                          rung id, so rungs of one territory read one factor; CL-EVENTS (1));
      * `sites`        -- `((site_id, site_kind, rung, condition), ...)`, every Site sorted by id;
      * `stores`       -- `((rung, ((kind, units), ...)), ...)`, every rung a Site stands on, sorted,
                          each in its own `Rung.stores` order, read BEFORE this season's debit is written;
      * `larder_after` -- `SubsistOutcome.larder_after` (E2): the debited rungs and kinds only. The module
                          overlays it on `stores`, because MATTER credits a rung after that rung's debit;
      * `grown`        -- `frozenset` of the matter kinds the season's factor multiplies
                          (`rosters.yaml: grown_kinds`); a kind outside it yields at factor 1 (B12b.22);
      * `labour`       -- `((rung, ratio), ...)`, B12c.02: the rung's ONE hands ratio, `world_q.labour_ratios`, multiplying every Site's yield there; a rung
                          it does not list reads 1, and `()` (`labour_mode: off`) is 1 at every rung."""
    table: tuple
    scale: object
    factor: tuple
    sites: tuple
    stores: tuple
    larder_after: tuple
    grown: frozenset
    labour: tuple = ()


@dataclass(frozen=True)
class ProduceRow:
    """One producing rung: `produced` is its `yield` (`((kind, units), ...)`, nonzero only, site order
    then table order) and `credited` the stores it is written to (`((kind, held + produced), ...)`, in
    `produced`'s order, `held` read after the same rung's debit)."""
    rung: str
    produced: tuple
    credited: tuple


@dataclass(frozen=True)
class ProduceOutcome:
    """What `settlements.produce` returns: `rows`, one `ProduceRow` per rung with a nonzero yield, sorted."""
    rows: tuple


# v9 IN-07 E4..E6: the settlements module's three one-line `query` entries -- housing, a fabric's bound
# and share, a settlement's walls. Built by `queries/world_q.py`'s projection builders (one per half:
# `_housing_population_input`/`_housing_capacity_input`, `_fabric_ceiling_input`/`_fabric_share_input`;
# and `fort_input`), read by `modules/settlements/housing.py`, `fabric.py` and
# `fortification.py`; the public wrappers (`population`, `capacity`, `ceiling`, `share`,
# `fortification_of`) read the output back. ⚠ A HALF LEFT `None` WAS NOT PROJECTED: one record serves two
# public names (E4: `population` and `capacity`; E5: `ceiling` and `share`), and each wrapper projects only
# the half it reads, so it pays only the scans, `TRACE.query` rows and fixture reads its half needs
# (`residence_of` traces, `presence` traces, `Fixtures.reads` reaches `harness/corpus_run.py`'s
# report). The module answers `None` for a half it was not given.

@dataclass(frozen=True)
class HousingInput:
    """What `settlements.housing` reads. Built by `queries/world_q.py::_housing_population_input` / `_housing_capacity_input`:
      * `subtree`        -- the rung and everything under it (`world_q._subtree`);
      * `residents`      -- `((pid, residence rung, Person.weight), ...)`, every `residence_of` entry in
                            its own order; `None` when `capacity` asks;
      * `dwelling_rungs` -- `(rung, ...)`: each `dwelling` Site's own `rung`, one entry per Site, in
                            `World.sites` order; `None` when `population` asks;
      * `floor`          -- `capacity_floor[dwelling]` (`ED-SE-0051`); `None` when `population` asks."""
    subtree: frozenset
    residents: Optional[tuple]
    dwelling_rungs: Optional[tuple]
    floor: Optional[int]


@dataclass(frozen=True)
class Housing:
    """What `settlements.housing` returns: the subtree's `population` (summed resident weight) and its
    `capacity` (dwellings floored); either is `None` when its half was not projected."""
    population: Optional[int]
    capacity: Optional[int]


@dataclass(frozen=True)
class FabricInput:
    """What `settlements.fabric` reads. Built by `queries/world_q.py::_fabric_ceiling_input` / `_fabric_share_input`:
      * `scale`      -- the `condition_scale` fixture; `None` when `share` asks;
      * `live_works` -- how many live works name the site (`works_for`; the host refuses two, A6);
      * `declared`   -- that works' declared terms (`len(stages)`), `0` with no live works;
      * `matured`    -- its ripened terms (`matured_terms`, a log scan), counted only when `declared > 0`
                        (`0` otherwise, unread), so the scan is paid only where a works declares terms;
      * `present`    -- how many persons stand at the site's rung (`len(presence)`); `None` when
                        `ceiling` asks. The first four are `None` when `share` asks."""
    scale: Optional[int]
    live_works: Optional[int]
    declared: Optional[int]
    matured: Optional[int]
    present: Optional[int]


@dataclass(frozen=True)
class Fabric:
    """What `settlements.fabric` returns: `ceiling` (the bound on the fabric's rise) and `share`
    (`(1, n)`, the commons ratio); either is `None` when its half was not projected."""
    ceiling: Optional[int]
    share: Optional[tuple]


@dataclass(frozen=True)
class FortInput:
    """What `settlements.fortification` reads. Built by `queries/world_q.py::fort_input`:
      * `conditions` -- `(Site.condition, ...)` of every `garrison` Site in the subtree, `World.sites` order;
      * `scale`      -- the `condition_scale` fixture, read only when `conditions` is non-empty,
                        else `None`. The entry returns a bare `float`."""
    conditions: tuple
    scale: Optional[int]


@dataclass(frozen=True)
class ArmyCommand:
    """What `mass_battle.army` (`modules/mass_battle/armyrecord.py::apply`) reads (ED-IN-0306 phase 2). Built by
    `loop/effects_army.py`, one per army verb:
      * `record` -- the army Record's `subject_matter` (`armyrecord.KEYS`), as the world holds it;
      * `op`     -- `armyrecord.OPS`: recruit, form, assign or order;
      * `args`   -- the command's operands from the act's payload, plus for `recruit` the world's facts it needs
                    (`weight`, `sites`, `full`); `band`, a member of the dice engine's `Degree`, where the act was drawn (B22.24); and for a payload-less act the facts its step reads
                    (`cohorts`, `full`, `others`, `share`, `footing_wanted`). The entry returns the new `subject_matter` dict."""
    record: dict
    op: str
    args: dict


@dataclass(frozen=True)
class ArmyMuster:
    """What `mass_battle.army_order` (`modules/mass_battle/armyrecord.py::fielded`) reads (ED-IN-0306 phase 3).
    Built by `seam/wrappers/mass_battle.py::field_input` for one side of one field:
      * `record` -- the faction's army Record's `subject_matter` (`armyrecord.KEYS`), as the world holds it;
      * `fit`    -- `((cohort id, fraction), ...)`: each cohort of the side PRESENT on the field (mustered at the
                    place) and its body as a fraction of the full scale, in `[0.0, 1.0]`. A cohort not listed is
                    not there. The entry returns an `OrderOfBattle`, or None when nobody it names is present."""
    record: dict
    fit: tuple


@dataclass(frozen=True)
class ArmyOptionsQuery:
    """What `mass_battle.army_options` (`modules/mass_battle/armyrecord.py::options`) reads (ED-IN-0306 phase 5b). Built by
    `harness/military_menu.py`, read-only:
      * `record` -- the army Record's `subject_matter`, as the world holds it;
      * `cohorts` -- `((cohort id, weight, {site kind: best condition}), ...)`, the cohorts the army's faction may raise
                    (`world_q.raisable_by`);
      * `full`   -- the condition scale (`condition_scale`);
      * `others` -- every other army Record's `subject_matter` (`world_q.other_army_records`);
      * `footing_wanted` -- `war` where the army's faction is at war with any faction, else `peace` (B22.25, `world_q.army_state`): the footing `step('order')` sets."""
    record: dict
    cohorts: tuple
    full: float
    others: tuple
    footing_wanted: str = 'peace'


@dataclass(frozen=True)
class ArmyPresetQuery:
    """What `mass_battle.army_preset` (`modules/mass_battle/troop_types/presets.py::plan`) reads (ED-IN-0306 phase 5c). Built
    by `boot/army_presets.py`: `faction` (its Proposition id), and `cohorts`, `full` and `others` as
    `ArmyOptionsQuery` has them. The entry returns the commands, in order."""
    faction: str
    cohorts: tuple
    full: float
    others: tuple
    doctrine: str = 'balanced'      # B20.10: a key of `references/troops.yaml: doctrines`; B22 (SCN §E) sets it from the faction's own, until then every army is planned on `balanced`, which gives no order


# v9 IN-52: the `settlements.provision` query's records -- the levy-to-field feed. Built per side by
# `seam/wrappers/mass_battle.py::provision_input`, read by `modules/settlements/provision.py`; the field
# adapter hands `troops` to the mass-battle entry and `_eff_march` debits `consumed` from the treasury.

@dataclass(frozen=True)
class ProvisionInput:
    """What `settlements.provision` reads, and nothing else. Built by
    `seam/wrappers/mass_battle.py::provision_input`, once per side:
      * `weight` -- the side's Σ `Person.weight` (what the field fields today);
      * `stores` -- `((kind, units), ...)`: the side's treasury, in its own `Rung.stores` order, `()`
                    for a side with no treasury rung;
      * `ration` -- `((kind, units per weight), ...)`: `world_q.field_ration` (the `subsistence_weight` fixture cut to
                    `field_ration_kinds`), sorted by kind -- the larder's own ladder, so a field eats as the people it is made of eat;
      * `on`     -- the `field_provisioning` fixture. `False` is the control arm, today's field."""
    weight: int
    stores: tuple
    ration: tuple
    on: bool


@dataclass(frozen=True)
class Provision:
    """What `settlements.provision` returns: `troops`, the side's fielded troops, and `consumed`,
    `((kind, units), ...)` in `ration` order, what fielding them eats from the treasury (`()` when the
    arm is off)."""
    troops: int
    consumed: tuple
