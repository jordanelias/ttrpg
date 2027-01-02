"""THE PLAY SURFACE'S DISPATCH SEAM — a `choose` that hands named persons to a callback and everyone
else to the chooser the caller already built. v9 PC-06 `S-1`.

    from engine.season.harness.play_surface import dispatching_chooser
    choose = dispatching_chooser(make_chooser(fx, mint, verbs, draw), {"p_carin": my_callback})
    driver.season(choose, None, contest_max_depth=...)

**This is the whole single-player hook, and it edits no engine file.** `SeasonDriver.season` already
RECEIVES its chooser (`loop/driver.py`, `season(self, choose, ...)`) and DELIBERATE calls it once per
person as `choose(p, v, s, ask_budget)` (`loop/deliberate.py`). So a client that wants to decide for
one person needs no engine change: it passes a `choose` that dispatches on `p.id`. That is all this
module is.

⚠ **THE CALLBACK SEES WHAT `choose` SEES AND NOTHING MORE.** It is called as
`callback(p, v, s, ask_budget, auto)`: the same four person-side arguments DELIBERATE passes (a
`Person`, a `View`, a `Sensation`, the budget QUERY), plus `auto`, the delegate chooser itself. No
`World` reaches it through this seam; what a callback closes over is the client's own, and no scan
reaches it (CONVENTION, `04:246`'s MECHANICAL path scan covers `make_chooser`, not a callback). `auto` is passed so a client can show
or replay what the shipped policy would have done; calling it is the caller's choice.

⚠ **THE SEAM ADDS NO RULE.** It does not validate what the callback returns: DELIBERATE already
refuses a return over the person's budget (S26.3), a scene over the interaction bound, and an Act
whose actor is not the person deciding (L1). Re-checking here would be a second owner of those
rules. Nor does it build the delegate: the caller constructs `auto` exactly as it would have passed
it to `season` (`headless.run`, `populated.run`), so with no overrides the run is the shipped run.

**A DEATH ENDS NOTHING (v10 CP-T02-06; ED-WR-0137)**: taking up another person is `carry_on`, the client's re-bind on this same seam, below.

The control (no file of that name exists; the seam is covered by `test_g2_token.py`, `test_rem30_character_sheet.py` and
`test_rem31_grid_suspension.py`): a callback that returns `auto`'s own pick leaves
`World.content_hash()` equal to the plain run on the same seed; a planted deviation for one person
moves it.

THE TRANSCRIPT (B34.04, `proposals/11_GO_player_surface_contract_B.md` §8) -- ONE RUNNER FOR EVERY PLAYABLE SCENARIO:

    python -m engine.season.harness.play_surface --seed S --person P --seasons K [--scenario NAME]

seats `P` (a name, or an id) with `take_ranked` and prints what a player reads (`Pages`): a short page at each stop and what was chosen, in words, with no id, code or score in it.
With `--developer` it prints, per deliberation, the `Situation` (the asked rows), the `Offer` (each row with its terms and odds,
then the withheld rows) and the pick; then, at his next deliberation and once more when the run ends, the `account` of what he has learned
since. `--scenario NAME` resolves through `scenarios.SCENARIOS` and the run is `scenarios.run` -- the runner has no season loop of its own;
with no `--scenario` the row is `life`, the realm as built. The line `content_hash <hash>` is the hash of the plain run on the same seed (the transcript reads and writes nothing); where the run ended on a realm ending it is followed by
`ENDING <name> <kind>`, the last line.

THE STDIO ENTRY POINT (GO.07e, `FORK:bab31c2c7:evidence/2026-12-14-state-of-the-union/godot_decision.md` §7 step 7) -- the same loop as a process a client that is not Python can drive:

    python -m engine.season.harness.play_surface --stdio --seed S --seasons K --seat P [--seat Q ...]

is `serve`: JSON lines on stdout, one line back on stdin for each, `surface_trace`'s loop with the player on the pipe. A line is a deliberation (`deliberation_message`: the `Situation` and `Offer` as `wire` of
the dataclasses, each row with its `index`, and `canonical`'s digest of both; with his calendar, what he sent and why the days stopped, v17 M.D10), a stretch they run on through, or somebody come to ask him for a
day; or that their character has died (`{"died", "offer"}`, answered `{"take": id}`); `serve` says what each is answered with. The last line out is `{"end": true, "content_hash": ...}`.

THE SEAT'S IMPACT (v16 S-R04.c1.01) is `storybar.seat_impact(base, seat, control)`: two pick policies at one seat, the other persons' later acts compared on
`storybar`'s `--remove` multiset, against a same-policy arm (must read 0) and a seatless arm (the same two policies at a person who holds no Office);
`storybar.seat_pair` names the two persons. B34's two unmet gate arms (S-R04.c1.02) are `storybar.outside_closure` (gate 1) and `storybar.holder_news` (gate 3's 'learns later'); they live there because they compose on `storybar`'s `--remove` reading (`_removal_run`, one owner of the act-multiset key), and this file is a client-side module that the runner cycle (aperture, scenarios, governance_spine) imports: it does not import the instrument layer. The seat's `take_reversed` and `seat_space` live in `boot/chooser.py`, the leaf `corpus_run` and `storybar` can both import.
Readers over runs of forks; none is wired into a gate.

THE END REVEAL (B38.77, A-49; `IS-B3-GO-04`; ED-WR-0137): `reveal(w, line, ending)`, below, is the one host-side reading of the world's truth beside what the seated line believed. It is refused
(`Forbidden`) while the run has no ending and a named adult lives (a death ends nothing), and for a line that is empty or names an id the world never held. `chronicle`'s omniscient render belongs to the reveal and nothing
else in this file: it is not imported here, and `Reveal` carries the world's answers, not a render.

⚠ **A PLAYER-FACING PRESENTATION IS TRIGGERED BY AN `AccountRow` OF THE SEATED PERSON, NEVER BY A LOG EVENT.** The log is the whole world; his
ledger is what he is entitled to. A port that hangs a cutscene on `scar.taken` in the log shows the player a scar he has not heard of (GO-B §7).

⚠ THE FACTION LINE IS THE HOST'S, NOT HIS. Once a season the transcript prints the seated person's faction's `faction_q.standing` at the
realm rung, labelled resolver-side: the world's reading, never his belief (AX-2). It is not a row of the `Situation` or of the `account`
and is never handed to `decision/`; it defines no footprint, density or provinces reading of its own.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from typing import Any, Callable, MutableMapping, Mapping, Optional, Sequence

from ..boot.chooser import Callback, Chooser, chooser, dispatching_chooser, seat_space, take_reversed
from ..boot.realm import build_realm
from ..data import goals as goals_data
from ..data.days import LATER, LETTERS, MET, NO, NO_END, REPLY, TALK, WROTE, YES, stretch_days
from ..data.geography import geography
from ..data.requires import HEARING_KEY, ISSUER_SEAT_KEY, UNKNOWN
from ..data.rosters import APPROACH_DEFERRED, APPROACH_KINDS, APPROACH_LAPSED, HINT_KEY, OCCASION_ANSWERS, PERSON_DEMANDED, PERSON_DIED, SEEN_PREDICATE
from ..data.instruments import ANSWERS_KEY
from ..data.verbs import CONCLUDED_KEY, CONCLUDED_RANK_KEY, DEED_KINDS, RECORD_REFERENT_KINDS, SAID_KEY, SAID_RANK_KEY, ASKED_KIND, KIND_VERB, TOPIC_OPERAND, VERB_TABLE, act_key, NOTHING_TO_GIVE, PLEADER_KEY
from ..decision.budget import Allowance
from ..decision.choose import OATH, FollowUp, TERM_NAMES, between_oaths, _payload_of, reasons_for
from ..decision.options import seat_of
from ..decision.sheet import Picks, account, chronicle, creation_sheet, development_space, offer, situation, take_ranked
from ..gaps import Forbidden
from .act_render import SOMEONE, Words, as_they, season_name, sentence as _sentence
from ..loop.driver import SeasonDriver, _refusals, resolvable_verbs
from ..loop.effects_migration import TURNED_BACK
from ..loop.witness import LETTER_LAPSED
from ..state.attribution import causing_act, event_by_id
from ..queries import faction_q, world_q
from ..queries.inputs import Choice, PlayHost
from ..seam.wrappers.sigma import PROCEEDING_ROLE
from ..queries.person_q import BESTED, known_persons, COMPLIANCE_WITHHELD, HELD_BY_PREDICATE, opening_kinds, PAIRED_KINDS, _seen_index, believed_holder, believed_holder_claim, containing_rung_of, content_kind, content_said, deed_doer_claims, deed_doers, dossier, regard_parts, holders_named, is_deed, present_persons
from ..queries.trouble_q import OVER, STRIFE_TOLD, card_named, in_common
from ..queries.world_q import continuations, offer_at_death, playable
from ..state.attribution import actor_of
from ..state.carriers import EFFORT, GRUDGED, PUT_OFF, interior_of, put_off, subject_of
from ..state.containment import lives_in
from ..state.ids import H, draw_factory
from ..state.world import canonical, digest128

def carry_on(w: Any, overrides: MutableMapping[str, Callback], pid: str, last: Sequence,
             pick: Callable[[Sequence], Any], taken: frozenset = frozenset()) -> tuple:
    """CP-T02-06, ED-WR-0137, THE RE-BIND: called by the client BETWEEN SEASONS for the seated person `pid`, with `last` the reading it took the season before (`()` at the first call). Returns
    `(pid_now, reading)`: the person the callback is bound to (`None` only where no named adult lives) and `world_q.continuations`' reading of them.

      * `pid` lives: the reading is refreshed and nothing is rebound.
      * `pid` is dead: the world goes on as it is and the player takes up another. The OFFER is `world_q.offer_at_death(w, last)`: kin, heirs, followers and friends of the dead first, then anyone.
        `pick(offer)` is the PLAYER's choice (a `Continuation` of the offer); `overrides[pid]` is moved to them. A choice outside the offer is REFUSED. `taken` are those other players hold:
        they are not offered.

    Writes nothing to the world: choosing one person or another changes nothing until that person next acts. The new character is shown their own memory and nothing of the dead's."""
    if pid in w.persons:
        return pid, continuations(w, w.persons[pid])
    offer = tuple(c for c in offer_at_death(w, last) if c.person not in taken)
    if not offer:
        overrides.pop(pid, None)
        return None, ()
    chosen = pick(offer)
    if chosen not in offer:
        # REFUSED before anything moves: the callback stays bound to `pid`, so a caller that catches this and asks again still has the player's binding to move
        raise Forbidden(f"{chosen!r} is not in the offer", "harness/play_surface.py::carry_on", needs="a member of the offer", law="ED-WR-0137 -- a living named person of age")
    callback = overrides.pop(pid, None)
    if callback is not None:
        overrides[chosen.person] = callback
    return chosen.person, continuations(w, w.persons[chosen.person])


def town_pages(w: Any, p: Any) -> list:
    """v19 PLANS: A PAGE FOR EACH TOWN `p` GOVERNS OR LIVES IN: `{"town", "holder", "stands", "rising", "missing"}` -- who holds it (the hold that governs it), what stands there as `(kind, condition)`,
    the plans being raised as `(plan, works id)`, and the buildings it lacks (`world_q.town_missing`). The town as it is: they are of it, or rule it."""
    lives = world_q.settlement_at(w, lives_in(p))
    pages = []
    for town in sorted({*world_q.towns_governed(w).get(p.id, ()), *((lives,) if lives is not None else ())}):
        held = world_q.governing_hold(w, town)
        pages.append({"town": town, "holder": held.subject if held is not None else None,
                      "stands": sorted((s.kind, s.condition) for s in w.sites.values() if world_q.settlement_at(w, s.rung) == town),
                      "rising": [(plan, rid) for rid, plan in world_q.works_under_way(w, town)],
                      "missing": list(world_q.town_missing(w, town))})
    return pages


def board(p: Any, fixtures: Any) -> list:
    """THE CASE BOARD: what `p` holds, laid out for a player to read (B11.77, `IS-B2-FI-04`, `08_FI_07` §3). A PRINT, NOT A READER: `person_q.dossier` is the one owner of what a row is and
    how it is weighed (`fixtures` is the `fx` it weighs under, as clause 4 does), and this groups nothing itself. A list of dicts, in order:

      * `{"kind": "claim", "row": DossierRow}` -- one per `dossier` row, a group's rows together;
      * `{"kind": "suspects", "goal", "doers", "by"}` -- one per goal of his that is a `deed_doers` case (a live `commit` Tenure on a goal row whose `object:` names one form of
        `rosters.yaml: goal_object_kinds.forms.deed_doers` and no `against`, which names another goal's referents and is a World read): `doers` is `person_q.deed_doers` over his own
        ledger, `by` the ids of the claims that name each; `()` and `{}` until his ledger names someone;
      * `{"kind": "document", "id", "of", "about"}` -- one per `dossier` row that is the content of a document on his live `hold`: its kind and what it says (`content_said`).

    Reads `p` alone: no World, no state written, no token."""
    out: list = [{"kind": "claim", "row": row} for row in dossier(p, None, fixtures)]
    for t in p.tenures:
        goal = goals_data.goal(t.object, fixtures) if t.kind == "commit" and t.live else None
        if goal is not None and goal.object["kind"] == "deed_doers" and "against" not in goal.object:
            out.append({"kind": "suspects", "goal": goal.id, "doers": deed_doers(p.ledger, goal.object, p.id),
                        "by": deed_doer_claims(p.ledger, goal.object, p.id)})
    out += [{"kind": "document", "id": x["row"].record, "of": content_kind(x["row"].claim), "about": content_said(x["row"].claim)}
            for x in out if x["kind"] == "claim" and x["row"].record is not None]
    return out


# ---------------------------------------------------------------------------------------------------
# THE END REVEAL (B38.77, A-49, `IS-B3-GO-04`) -- the one place the world's truth is shown beside what the line held.
# ---------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Held:
    """One claim of the line's ledger that names a doer, a holder or a death, beside the world's answer (a harness record: never in `World`, never hashed). `kind` is `doer`, `holder` (a hold opener's claim), `held_by` (what the marker reads: his newest `held_by` claim on a seat or rung, against the live holder, or for a rung the `governing_hold`'s) or `death`.
    `about` is the claim's subject (a deed's patient, a seat, the one said dead); `believed` is what the ledger says -- the doer's id; the tuple of ids `holders_named` reads off it; `True`
    for dead -- and `so` what the world answers -- `actor_of`'s actor of the Event the claim was deposited from (`None` where nobody did it); `hold_force`'s holder of the seat (`None` where it
    stands empty); `True` where the person is gone from `w.persons`. `agrees` is whether the two say one thing (a holder is agreed when the world's holder is among those named)."""
    holder: str
    claim: str
    kind: str
    about: str
    believed: Any
    so: Any
    agrees: bool


@dataclass(frozen=True)
class Reveal:
    """What the end of a run shows: `eras` and `strands` are the world's (`world_q.flows_in(w)`, each `Era` carrying `opened_by`, `closed_by`, its `rule` standing and `conditions`), and
    `held_against_true` one `Held` per claim of the line's living persons that names a doer, a holder or a death."""
    eras: tuple
    strands: tuple
    held_against_true: tuple


def is_person(w: Any, x: str) -> bool:
    """A PERSON, LIVING OR DEAD: `x` is in `w.persons` or the log holds the `person.died` that removed him. `holders_named` and an unpaired deed's subject name ids that are neither, and a reveal of a line none of whose ids is one is no reveal."""
    return x in w.persons or bool(w.last_emission_of(PERSON_DIED, x, written=True))


def _world_holder(w: Any, obj: str) -> Optional[str]:
    """The world's holder of a seat or rung, as an id or `None`: a rung's is its governing hold, an office's its `hold_force`."""
    t = world_q.governing_hold(w, obj) if w.class_of(obj) == "Rung" else world_q.hold_force(w, obj)
    return t.subject if t is not None else None


def held_against_true(w: Any, p: Any, link: Mapping) -> list:
    """The `Held` rows of ONE person's ledger. `link` is `{claim id: the Event it was deposited from}` (`world_q.events_by_claim`, the one Claim-to-Event link). Reads `w` and `p`, writes nothing.
      * DOER: each deed claim that names a doer other than himself, `person_q.deed_doer_claims` over every deed kind (the one reading of whom a ledger names). Only a `PAIRED_KINDS` claim is a row: its doer is the hand a sighting named (`deed_doer`). An unpaired kind's doer is its
        subject by [ASSUMPTION; H-192] and not by anything the ledger says (measured at seed 0, one season: `survey.failed`, `forge.failed` and `argument.lost` claims read their subject as doer and the Event's
        actor is another), so it would show the player a lie he never held; the world's answer is `actor_of` the
        Event the claim was deposited from. A TOLD claim has no Event of its own to read (its deposit's cause is the telling), so it is left out: no row, not a row that agrees.
      * HOLDER: each seat or rung a claim that somebody came to hold it (`person_q.opening_kinds`) is about, `person_q.holders_named` (persons only, living or dead);
        the world's answer is `world_q.hold_force`'s holder. `holders_named` is over-inclusive by its own account (the conferrer beside the man conferred on), so `agrees` is one-sided: the world's holder is among them.
      * DEATH: each `person.died` deed claim, read as its subject dead as `holders_named` reads it; the world's answer is that he is no longer in `w.persons`. [ASSUMPTION; medium; Jordan to correct;
        revert: leave the death rows out. A kill's claim may anchor on the killer (`person_q.deed_doer`'s note), who lives: such a row reads `agrees=False` though the ledger lied about nothing.]"""
    out: list = []
    ledger = p.ledger
    by_id = {c.id: c for c in ledger}
    for doer, ids in deed_doer_claims(ledger, {"kinds": DEED_KINDS}, p.id).items():
        for cid in ids:
            ev = None if by_id[cid].chain or by_id[cid].predicate not in PAIRED_KINDS or not is_person(w, doer) else link.get(cid)
            if ev is not None:
                so = actor_of(w, ev)
                out.append(Held(p.id, cid, "doer", by_id[cid].subject, doer, so, doer == so))
    opener: dict = {}                                  # seat or rung -> the id of the first claim of a hold opener's kind about it
    for c in ledger:
        if c.predicate in opening_kinds(c.subject) and w.class_of(c.subject) in ("Office", "Rung"):
            opener.setdefault(c.subject, c.id)
    for obj in sorted(opener):
        named = tuple(h for h in holders_named(ledger, obj) if is_person(w, h))
        so = _world_holder(w, obj)
        out.append(Held(p.id, opener[obj], "holder", obj, named, so, (so in named) if so is not None else not named))
    for obj in sorted({c.subject for c in ledger if c.predicate == HELD_BY_PREDICATE and w.class_of(c.subject) in ("Office", "Rung")}):
        believed, so = believed_holder(p, obj), _world_holder(w, obj)
        out.append(Held(p.id, believed_holder_claim(p, obj).id, "held_by", obj, believed, so, believed == so))
    for c in ledger:
        if is_deed(c) and c.predicate == PERSON_DIED:
            gone = c.subject not in w.persons
            out.append(Held(p.id, c.id, "death", c.subject, True, gone, gone))
    return out


def reveal(w: Any, line: "str | Sequence[str]", ending: Optional[str]) -> Reveal:
    """THE END REVEAL (A-49, as ED-WR-0137 amends it: *shown only at the end of the game*, and a death ends none): the world's eras and strands, and for each claim in the ledgers of `line`'s living persons that names a
    doer, a holder or a death, the world's answer beside it (`held_against_true`). `line` is the seated person or the persons the seat has been (`scenarios.run`'s `passed`); `ending` is the run's
    ending as `scenarios.run` returned it (`None` while it goes on). REFUSED (`Forbidden`) when `line` is empty or names an id the world never held (neither alive nor dead), and unless `ending` is
    not `None` or no named adult lives (`world_q.playable`). A person who has died is not in `w.persons` and his ledger went with him: it is read for the living of the line only. Reads `w`, writes nothing.
    `harness/chronicle.py`'s omniscient render belongs to the reveal and nothing else in a played run: it is not imported here, the host that shows the reveal calls it (`chronicle.main` drives a run of its own)."""
    ids = (line,) if isinstance(line, str) else tuple(line)
    unknown = [i for i in ids if not is_person(w, i)]
    if not ids or unknown:
        raise Forbidden(f"the line {list(ids)!r} names {'no one' if not ids else repr(unknown) + ', who is no person this world held'}", "harness/play_surface.py::reveal",
                        needs="the seated person, or the persons the seat has been, each one the world held (living or dead)", law="A-49 -- the reveal is of the line a player lived")
    living = [i for i in ids if i in w.persons]
    if ending is None and playable(w):
        raise Forbidden("the run has no ending and there is someone left to play", "harness/play_surface.py::reveal",
                        needs="an ending the run returned, or no named adult alive", law="ED-WR-0137 -- a death ends neither the game nor the world")
    flows = world_q.flows_in(w)
    link = world_q.events_by_claim(w)
    return Reveal(flows.eras, flows.strands, tuple(h for i in living for h in held_against_true(w, w.persons[i], link)))


# ---------------------------------------------------------------------------------------------------
# THE TRANSCRIPT (B34.04) -- printers of what `decision/sheet.py` reads, and the command that runs a scenario through `scenarios.run`.
# ---------------------------------------------------------------------------------------------------

def account_lines(p: Any, since: tuple, known: frozenset = frozenset()) -> list:
    """The `account` of `p` since `since` without the claims whose ids are in `known`, one line a row: the claim as he holds it, whether it echoes his own deed, who told him, and
    what changed. Reads `p`'s own ledger only."""
    out = []
    for r in (r for r in account(p, since) if r.claim.id not in known):
        c = r.claim
        via = f" told by {c.teller} ({c.hops} hops)" if getattr(c, "teller", None) else ""
        out.append(f"   learned {c.subject} · {c.predicate} = {str(c.value)} · {c.source} · when {c.when}.{c.lap}{via}"
                   + (" · his own deed" if r.own else "")
                   + (f" · before: {str(r.prior.value)}" if r.prior is not None else "")
                   + (" · nobody is named as the doer" if r.unattributed else ""))
    return out


def seen_at(w: Any, sheet: Any, verbs: Optional[frozenset] = None) -> tuple:
    """`(p, s, off)` of one deliberation: the person as the chooser ranked him (`loop/deliberate.py`: a stored `Person` reads his claims unfaded, so `interior_of` at the
    tick), his `Situation` and his `Offer`, rows in the sheet's own order. The one place
    the transcript and `surface_trace` read the two readers, so they cannot show different things. Reads `w`, writes nothing."""
    p = interior_of(w.persons[sheet.person_id], w.tick, w.fixtures.claim_decay())
    v, allow = sheet.view, Allowance.of(sheet.budget, w.fixtures)
    return p, situation(p, v, lambda: sheet.budget), offer(p, sheet, allow.reach)


def deliberation_lines(w: Any, sheet: Any, verbs: Optional[frozenset] = None) -> list:
    """The `Situation` and the `Offer` of the seated person at one deliberation, as printed lines. `sheet` is the `DevelopmentSheet` `development_space` hands `pick`
    (its `view` and `budget` are the deliberation's own); `w` is read only to find the person's own record (`w.persons[...]`) and the `fx` and `draw` the chooser was
    built with. The offer rows are the sheet's own order (`make_ranker`'s, the picked question's occasions first when he picked a later one, B34.16), so `[i]` is the
    index a pick names."""
    p, s, off = seen_at(w, sheet, verbs)
    lines = [f"   situation · body {s.body} · budget {s.budget} · small meetings {Allowance.of(sheet.budget, w.fixtures).talks} · holds {list(s.holdings)} · pursuits {dict(s.pursuits)} · stance {list(s.stance)}"]
    for a in s.asked:
        lines.append(f"   asked {a.question.id} · {a.question.source} · about {a.question.about}"
                     + (f" · his claim: {a.claim.predicate} = {str(a.claim.value)}" if a.claim is not None else "")
                     + (" · asked for" if a is s.asked[sheet.asked_index] and sheet.asked_index > 0 else ""))
    for i, r in enumerate(off.rows):
        c = r.candidate
        terms = " ".join(f"{n} {t:+.2f}" for n, t in zip(TERM_NAMES, r.terms))
        said = " ".join(f"{k}={x}" for k, x in sorted(c.operands.items()) if isinstance(x, str) and k not in ("via", ISSUER_SEAT_KEY, HEARING_KEY, PLEADER_KEY, NOTHING_TO_GIVE, ANSWERS_KEY))      # the string operands: `to=` tells two rows of one verb and subject apart
        seat = seat_of(p, c)                                                                                          # and the seat the act is exercised through (`Act.via`)
        lines.append(f"   [{i}] " + " ".join(x for x in (c.verb, c.subject or "", said, f"through {seat}" if seat else "") if x)
                     + (f" · for {r.occasion}" if r.occasion else "") + f" · {terms}"
                     + (f" · believes {r.odds:.2f}" if r.odds is not None else "") + f" · {r.reach.form}, spends {r.spends}, {r.reach.days} days"
                     + (("" if not r.reach.shut else " · not now: only at its court, on its day" if VERB_TABLE[c.verb].how == "sitting" else " · not now")) + (" · This is a line of theirs." if r.line else ""))
    for x in off.withheld:
        lines.append(f"   withheld {x.verb} {x.subject if x.subject is not None else ''}".rstrip() + f" · unmet {x.unmet}")
    return lines


# ---------------------------------------------------------------------------------------------------
# THE SURFACE TRACE (B41.05, `16_PESSIMIST_GO_surface_pins` §1) -- what a seated person was offered, as a value a port can be checked against.
# ---------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class SurfaceRow:
    """One deliberation of one seated person (a harness record: never in `World`, never hashed). `tick` and `day` are the driver's (`SeasonDriver.day`, the first of the stretch he chose in); `budget` his season
    remainder; `questions` the ids of `View.questions` in the order carried (`attention_key`'s); `rows` the length of the offer he was handed; `digest` the blake2b-128 hex of
    `canonical` (GO-07's encoding) over `(asked, kept)`: `asked` is `Situation.asked` as `(question id, source, about, his claim's id or None)` per row, and `kept` is, for
    each row of the `Offer` the pick took in the order it took them, `(verb, subject, sorted operands, occasion, terms, odds)`. With the control pick (`take_ranked`) `kept` is
    the whole offer in `make_ranker`'s order."""
    tick: int
    day: int
    person: str
    budget: int
    questions: tuple
    rows: int
    digest: str


def surface_trace(seed: int, seasons: int, seats: Sequence[str], pick: Callable[[Any], Sequence[int]] = take_ranked,
                  on_build: Optional[Callable[[Any], None]] = None, on_drive: Optional[Callable[[SeasonDriver], None]] = None,
                  answer: Optional[Callable[[Any, Any, Any], Optional[str]]] = None, record: bool = True,
                  reply: Optional[Callable[[Any, Any, tuple], Any]] = None, follow: Optional[Callable[[Any, Any, Any, tuple], Any]] = None, turn: Optional[Callable[[Any], Any]] = None,
                  take_up: Optional[Callable[[Any, str, Sequence], Any]] = None) -> tuple:
    """Seat each of `seats` on `development_space(..., pick)` (default `take_ranked`, the control: the run is then the automated run, its hash the plain run's) over
    `build_realm(seed)` for `seasons` seasons, and record one `SurfaceRow` per deliberation of a seated person, in the order they happened. It forms nothing and ranks
    nothing: the rows are the `Offer` and `Situation` `seen_at` reads (`decision/sheet.py`'s readers) and the encoder is `state/world.py::canonical`, the one the world hash uses.
    `pick` is what a seated person takes; it sees the sheet only, and the digest is of the rows it keeps, so a pick that keeps fewer rows than `take_ranked` moves the
    digest; it is also what the seat means to do, packed as such, so the run may move with it. `on_build(w)` is handed the built world before any season, as `scenarios.run`'s is, for the caller that reads
    `w.content_hash()` afterwards, and `on_drive(d)` its driver, for the one that reads the day. `answer(p, v, act)` is what a seated person says to whoever comes to them to do `act`
    (v17 M.D3), `None` where it is left to what they would say of themselves. A seat the world does not hold is refused (`Forbidden`). `record=False` makes no rows: they are a second
    reading of the offer, after the pick, which a player would wait on (v19 MEANWHILE; `serve` returns none of them). `take_up(w, was, offer) -> Continuation` is asked between seasons for a
    seat whose person has died (`carry_on`, ED-WR-0137); without it a dead seat is not refilled."""
    w = build_realm(seed)
    if on_build is not None:
        on_build(w)
    missing = [pid for pid in seats if pid not in w.persons]
    if missing:
        raise Forbidden(f"{missing!r} are not persons the realm built", "harness/play_surface.py::surface_trace",
                        needs="seats among `w.persons`", law="IN-47 C1 -- a seat is a person the builder already seated")
    verbs = resolvable_verbs()
    d = SeasonDriver(w)
    d.seats = frozenset(seats)          # v19 MEANWHILE: asked first
    rows: list = []

    def seated(sheet: Any) -> Sequence[int]:
        taken = pick(sheet)
        if not record:
            return taken
        p, s, off = seen_at(w, sheet, verbs)
        asked = tuple((a.question.id, a.question.source, a.question.about, None if a.claim is None else a.claim.id) for a in s.asked)
        kept = tuple((r.candidate.verb, r.candidate.subject, tuple(sorted(r.candidate.operands.items())), r.occasion, tuple(r.terms), r.odds)
                     for r in (off.rows[i] for i in taken))
        rows.append(SurfaceRow(w.tick, d.day, sheet.person_id, sheet.budget, tuple(q.id for q in sheet.view.questions), len(sheet.candidates),
                               digest128(canonical((asked, kept)))))
        return taken

    space = seat_space(w, seated, verbs)
    auto = chooser(w, verbs=verbs)
    if answer is not None:
        space.answer = answer
    if reply is not None:
        space.reply = reply
    if follow is not None:
        space.follow = follow
    if on_drive is not None:
        on_drive(d)
    overrides = {pid: space for pid in seats}
    choose = dispatching_chooser(auto, overrides)
    held = {pid: continuations(w, w.persons[pid]) for pid in seats}
    for n in range(seasons):
        # FIELDWORK: a pressing is argued turn by turn by whoever plays either side of it (`turn`)
        host = None if turn is None else PlayHost(frozenset(held), deciders={PROCEEDING_ROLE: turn}, asks=lambda pid, inp, act: act is not None and act.verb == KIND_VERB[ASKED_KIND])
        d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"), host=host)
        if take_up is None or n + 1 == seasons:
            continue
        for was in tuple(held):
            # one seat a person: whoever another player holds is not offered
            now, reading = carry_on(w, overrides, was, held[was], lambda offer: take_up(w, was, offer), taken=frozenset(held) - {was})
            del held[was]
            if now is not None:
                held[now] = reading
        d.seats = frozenset(held)
    return tuple(rows)


# ---------------------------------------------------------------------------------------------------
# THE PLAYER'S PLAN AND CALENDAR (v17 M.D10) -- the player's own notebook, kept here and not on the world: nothing in play reads a plan, and choosing writes nothing.
# ---------------------------------------------------------------------------------------------------

#: How much a calendar row binds him: `FIRM` has begun or is promised, `ASKED` is sent and unanswered, `OWN` is his own intention, his to change until it begins.
FIRM, ASKED, OWN = "firm", "asked", "own"
#: What became of a pick (v17 SEAT/1). `RAN` covers an attempt made and lost: `why` names its band.
RAN, WAITED, REFUSED, GONE = "ran", "waited", "refused", "gone"
#: Why a pick waits: his long work holds him, a day is set, it is an order he has sent word will wait, this offer does not hold it, or it did not begin in the stretch (no room
#: left, or he had done it this season). `BROKEN_OFF` is why one he had begun or had a day for is `GONE` with nothing said of how it came out, `DIED` why one he never saw the end of is.
UNDER_WAY, BOOKED, PUT_BY, NOT_OFFERED, NOT_BEGUN, BROKEN_OFF = "under_way", "booked", "put_off", "not_offered", "not_begun", "broken_off"
DIED = "died"
#: Why the days stop for him. There is no sixth: an empty plan is not a reason.
BEGINS, ASKS, BROKEN, FORCE, SEASON = "something of his begins", "something asks an answer", "something can no longer happen", "force was used on him", "a season opens"
#: The classes of paper that ask an answer of whoever they are addressed to (an order, a challenge).
ANSWERED_CLASSES = frozenset(f"Record.{k}" for k in RECORD_REFERENT_KINDS)
#: WITNESS's own Event, which ties a claim to the Event it came from, and MATTER's, a paper's last term running out.
DEPOSITED, RAN_OUT = "claim.deposited", "term.matured"


@dataclass(frozen=True)
class Kept:
    """What the surface keeps for one seated person from one stretch to the next (a harness record: never in `World`, never hashed). `noted` fills it, from what is his alone."""
    now: tuple = ()             # `(season, first day, last day)` of the stretch that is opening
    picks: tuple = ()           # `plan_key`s, what he means to do and has not begun, in his order
    gone: tuple = ()            # those of `picks` that can no longer happen: he has heard that someone or something they are about is no more
    turned: tuple = ()          # what he meant to do and was turned away from since the last opening: the rules refused it, or whoever he went to said no
    asks: tuple = ()            # what waits on his answer: `("order", the paper)`, `("reply", whom, the matter)`, `(an asking occasion, its id)`
    booked: tuple = ()          # his meetings to come: `(when, days, the other, verb, the matter)`
    called: tuple = ()          # the courts to come that he was called to, has heard of and will be at (`world_q.courts_of`): `(when, the room, the claim he knows it by, the side his being there votes on a motion, or `None`)`
    sent: tuple = ()            # `Sent`, what he has written
    struck: tuple = ()          # of the claims new to him, those of what somebody did to him by force (`VerbRow.how`), one an Event
    folded: int = 0             # how much of the log his own acts have been read from
    known: frozenset = frozenset()      # the ids of the claims he held
    watch: tuple = ()           # `plan_key`s he picked that have not ended: in `picks`, under way, or with a day set
    ended: tuple = ()           # `fate_row`s of those that have ended and that he has not been told
    waiting: tuple = ()         # `fate_row`s of those of `watch` that had not ended at this opening, with why
    so_far: tuple = ()          # `(plan_key, outcomes)` of those of `watch` that his acts have already said something of and that are still held up
    acted: frozenset = frozenset()      # the ids of his acts the log has already shown: what it says of one of them later (a term running out) is no news of a new pick
    live: frozenset = frozenset()       # the ids of those of them that were still to end: under way, or with a day set


@dataclass(frozen=True)
class Sent:
    """One piece he wrote: `paper` is the Record it made, `None` where it made none."""
    act: str
    verb: str
    form: str
    to: Optional[str]
    subject: Optional[str]
    when: tuple
    paper: Optional[str]
    answer: tuple = ()          # ids of his claims of what it came to where it was read


def plan_key(verb: str, subject: Any, operands: Any) -> tuple:
    """`(verb, key, whom or what it is about)`: what makes a kept pick and a row of a later offer, or the act it became, one thing (`data/verbs.py::act_key`). What is
    said or concluded is named by what it says and not by its place among what he might say, which moves as he learns more."""
    ops = operands if isinstance(operands, dict) else {}
    said = ops.get(SAID_KEY)
    what = (*((said.subject, said.predicate, str(said.value)) if said is not None else ()), *((str(ops[CONCLUDED_KEY]),) if ops.get(CONCLUDED_KEY) is not None else ()))
    what = (*what, *(("put off",) if ops.get(PUT_OFF) == GRUDGED else ()))      # ED-FA-0172: to send word that an order waits is not to obey it
    key = act_key(verb, subject, {k: v for k, v in ops.items() if k not in (SAID_RANK_KEY, CONCLUDED_RANK_KEY)})
    return verb, "=".join((key, *what)), tuple(x for x in (subject, ops.get("to")) if isinstance(x, str) and x)


def fate_row(key: tuple, fate: str, **why: Any) -> dict:
    """What became of one pick, as data: `key` is its `plan_key`."""
    verb, operand, about = key
    return {"verb": verb, "key": operand, "about": about, "fate": fate, "why": why}


def asked_of(questions: Sequence, records: Mapping = {}) -> tuple:
    """v19 WAITING (D8 a): WHAT PEOPLE HAVE PUT TO HIM, `(occasion, id)` each, once: the occasions on his questions whose `occasion_answers` row is marked `asking`. A paper in his
    hand is stamped beside what it says (`world_q.terms_in_hand`), and the two are one thing put to him: the paper (in `records`, his own) is left out where its terms are there."""
    asked = tuple(dict.fromkeys((name, oid) for q in questions for oid, name in q.occasions if OCCASION_ANSWERS.get(name, {}).get("asking")))
    ids = {oid for _, oid in asked}
    return tuple((name, oid) for name, oid in asked if not (oid in records and records[oid].subject_matter.get("terms") in ids))


def answers_him(r: Any, asked: Sequence = ()) -> Optional[tuple]:
    """What a row of an offer answers, as `Kept.asks` carries it: a thing put to him (`asked`, `asked_of`'s), an order or challenge addressed to him, or a first reply to whoever wrote. `None` where it answers nothing."""
    for name, oid in asked:
        slot = OCCASION_ANSWERS[name].get("slot", "subject")     # v19 PLEA: an answer to a plea names the paper under `plea`, not as its subject
        named = r.candidate.subject if slot == "subject" else (getattr(r.candidate, "operands", None) or {}).get(slot)
        if named == oid and r.candidate.verb in OCCASION_ANSWERS[name]["answered_by"]:
            return name, oid
    if VERB_TABLE[r.candidate.verb].referent_class in ANSWERED_CLASSES:
        return "order", r.candidate.subject
    if r.reach.form == REPLY:
        return "reply", r.reach.other, r.candidate.subject
    return None


def _outcome(a: Any, e: Any) -> Optional[dict]:
    """What one Event of his own act says of it, `None` where it is no outcome of the act (a mark it left). Of a letter only that it was refused: what came of one he sent is his
    to hear (`sent_rows`), though the resolver has it at once. `noted` adds `heard`, what reached him from that Event."""
    row, turns_away = VERB_TABLE[a.verb], e.kind in _refusals(a.verb)
    if not turns_away and e.kind not in (*(row.emits or ()), *row.draw_kinds, *row.access_kinds, TURNED_BACK):      # a lost draw is on neither list (`data/verbs.py`)
        return None
    sent_for = a.verb == "confer" and e.kind == PERSON_DEMANDED      # v19 JOINING: declared on the refusal column, and no refusal: the person is on the way
    o = {"act": a.id, "event": e.id, "kind": e.kind, "degree": e.degree, "refused": turns_away and e.degree is None and not sent_for}   # a refusal kind AT a band is a contest he made and lost (`loop/driver.py`)
    if o["refused"] and e.kind not in APPROACH_KINDS:      # v19 REFUSALS (D9): what was short: the last read, which decided (`loop/resolve.py::_names_clause`). A person's own no is its kind
        r = e.observed[-1] if e.observed else None
        # no read, or a last read that held: the effect found nothing it could change and gave no reason of its own
        o["short"] = ((None if r is None else r.subject, "clause:nothing it could change", False) if r is None or r.value is True
                      else (r.subject, r.predicate, None if r.value is UNKNOWN else r.value))
    if put_off(a.payload):
        o.update(refused=False, put_off=True)
    elif not o["refused"] and a.form in LETTERS:
        o.update(kind=None, degree=None)
    return o


def _ended(key: tuple, got: list) -> Optional[dict]:
    """The row of a pick from the outcomes its own acts have had, `None` where they end nothing (another day set). An order put off is told once, as waiting: it is his to answer
    and no longer his plan. One refusal at no band settles an act
    (`loop/driver.py`'s reading): what else it said, a march declared before its road was found shut, does not make it one that ran."""
    no = [o for o in got if o["refused"] and o["kind"] != APPROACH_DEFERRED]
    shut = {o["act"] for o in no}
    done = [o for o in got if not o["refused"] and not o.get("put_off") and o["act"] not in shut]
    if done:      # SEAT-008: that he did it is his to know; what came of it only where a claim of it has reached him (`heard`)
        return fate_row(key, RAN, outcomes=tuple({(o["kind"], o["degree"]): {"kind": o["kind"], "degree": o["degree"]} for o in done if o["kind"] and o.get("heard")}.values()))
    if no:
        return fate_row(key, GONE if all(o["kind"] == APPROACH_LAPSED for o in no) else REFUSED,
                        outcomes=tuple({o["kind"]: {k: o[k] for k in ("kind", "heard", "short") if k in o} for o in no}.values()))
    if any(o.get("put_off") for o in got):
        return fate_row(key, WAITED, reason=PUT_BY)
    return None


def noted(w: Any, p: Any, off: Any, kept: Kept, now: tuple, asked: Sequence = ()) -> Kept:
    """HIS NOTEBOOK BROUGHT UP TO THIS OPENING, the one place the host reads the world for it, and it reads only what is his: his own acts and what they were done on, his bookings, the
    offer he is shown, and the courts he has heard he is called to. `off` is that offer (`None` at the run's end, where there is none); `now` is the stretch. What he has begun, or has a day set for, is a plan no longer."""
    sent, begun, turned, blows, struck, ledger = list(kept.sent), set(), {}, set(), {}, {c.id for c in p.ledger}
    watch = tuple(dict.fromkeys((*kept.watch, *kept.picks)))
    got: dict = {k: list(v) for k, v in kept.so_far}    # a watched pick -> what its acts' Events have said
    known = {s.act for s in sent}
    heard: dict = {}                                    # an Event -> what reached him from it, `(subject, predicate, value)` each
    own: dict = {}                                      # an Event of his own doing -> `(claim id, predicate)` he holds of it
    held_claims = {c.id: c for c in p.ledger}
    acted: set = set()                                  # his acts this reading of the log shows
    for e in w.log[kept.folded:]:
        if e.kind == DEPOSITED:
            for c in (c for s in e.changes if (c := held_claims.get(s.subject)) is not None and c.predicate != SEEN_PREDICATE):      # who was seen there is no reason
                heard.setdefault(e.causes[0], []).append((c.subject, c.predicate, c.value))
                if c.doer == p.id:
                    own.setdefault(e.causes[0], []).append((c.id, c.predicate))
            if e.causes[0] in blows:                        # what he holds of it names whoever did it, so it is known for his by the deed and not by its subject
                struck.update((e.causes[0], s.subject) for s in e.changes if s.subject in ledger and e.causes[0] not in struck)
            continue
        a = w.acts.get(e.causes[0]) if e.causes else None
        if a is None or a.actor != p.id:
            if a is not None and VERB_TABLE[a.verb].how == "force" and world_q.other_party(w, a.verb, a.payload) == p.id and e.kind not in (VERB_TABLE[a.verb].emits_on_refusal or ()):
                blows.add(e.id)
            continue
        if a.id in kept.acted and a.id not in kept.live:    # an act that had ended, spoken of again
            continue
        acted.add(a.id)
        key = plan_key(a.verb, subject_of(a), a.payload)
        begun.add(key)
        if key in watch and (o := _outcome(a, e)) is not None:
            got.setdefault(key, []).append(o)
        if key in kept.picks and e.degree is None and e.kind in _refusals(a.verb) and e.kind not in (APPROACH_DEFERRED, APPROACH_LAPSED):
            turned[key] = None
        if a.form in LETTERS:
            paper = next((s.subject for s in e.changes if s.subject in w.records), None)
            if a.id not in known:
                known.add(a.id)
                sent.append(Sent(a.id, a.verb, a.form, a.sent_to, subject_of(a), (e.emitted_at, a.day), paper))
    for eid, got_of in own.items():                     # NEWS (v19): what a contested letter of his came to is word of it once it has reached him
        e = event_by_id(w, eid)
        a = None if e is None or e.degree is None else causing_act(w, e)
        if a is not None and a.form in LETTERS and VERB_TABLE[a.verb].contests:
            new = tuple(cid for cid, predicate in got_of if predicate == e.kind)
            sent = [replace(s, answer=(*s.answer, *new)) if s.act == a.id and s.paper is None else s for s in sent]   # a writ's own issue is no answer to it
    held = [p.under_way.act] if p.under_way is not None else []
    mine = [b for b in w.booked if p.id in (b["asker"], b["asked"])]
    held_up = {plan_key(a.verb, subject_of(a), a.payload): fate_row(plan_key(a.verb, subject_of(a), a.payload), WAITED, reason=UNDER_WAY, begins=p.under_way.begun,
                                                                    until=None if p.under_way.until == NO_END else world_q.expected_until(w, p.id, p.under_way)) for a in held}
    for b in mine:
        for a in b["acts"] if b["asker"] == p.id else ():
            k = plan_key(a.verb, subject_of(a), a.payload)
            held_up[k] = fate_row(k, WAITED, reason=BOOKED, begins=(b["season"], b["day"]), days=b["days"], other=b["asked"])
    live = frozenset(a.id for a in (*held, *(a for b in mine if b["asker"] == p.id for a in b["acts"])))
    begun |= held_up.keys()
    picks = tuple(k for k in kept.picks if k not in begun)
    rows = () if off is None else off.rows
    open_now = {plan_key(r.candidate.verb, r.candidate.subject, r.candidate.operands) for r in rows}
    # v19 WAITING: what was put to him waits whether or not a row answers it, under its own name; a row's reply or order about the same thing adds no second entry
    put = {oid for _, oid in asked}
    asks = [*asked, *(x for r in rows if (x := answers_him(r, asked)) is not None and x[-1] not in put)]
    booked = tuple(((b["season"], b["day"]), b["days"], b["asked"] if b["asker"] == p.id else b["asker"], b["acts"][0].verb, subject_of(b["acts"][0])) for b in mine)
    called = tuple((when, w.dates[did]["venue"], next(c.id for c in p.ledger if world_q.tells_of_sitting(w, c, did)),
                    world_q.motion_side(w, p.id, did) if w.dates[did].get("motion") else None) for did, when in world_q.courts_of(w, p))     # v19 MOTION: the call says being there is a vote, and for which side
    # An offer is formed on what is asked of him, so a pick may be missing from one and be in the next: it is past doing only where, by the newest he has heard, what it is about is no more.
    # `exists:<class>` is also what a refusal reads of the wrong kind of thing (a Record of a person's id), which says nothing of whether it stands.
    stands: dict = {}                                   # what is no more, by the claim that says so; `None` for what he has newest heard stands
    for c in sorted((c for c in p.ledger if c.subject != p.id and (c.predicate == PERSON_DIED or (c.predicate.startswith("exists:") and w.class_of(c.subject) in (None, c.predicate.removeprefix("exists:"))))),
                    key=lambda c: (c.when, c.lap)):
        stands[c.subject] = None if c.predicate != PERSON_DIED and bool(c.value) else c
    gone = tuple(k for k in picks if k not in open_now and any(stands.get(x) is not None for x in k[2]))
    ended, waiting, still = list(kept.ended), [], []
    for o in (o for rows_of in got.values() for o in rows_of):
        o["heard"] = o.get("heard") or tuple(heard.get(o["event"], ()))
    for k in watch:
        row = None if k in held_up else _ended(k, got.get(k, []))
        if row is None and k not in held_up and k not in picks:     # begun or booked, and nothing holds it now: broken off with no word of an end
            row = fate_row(k, GONE, reason=BROKEN_OFF)
        if row is not None:
            ended.append(row)
        elif k in gone:                                 # still his plan (`calendar_rows` shows it as impossible), and told once
            if k not in kept.gone:
                why = next(stands[x] for x in k[2] if stands.get(x) is not None)
                ended.append(fate_row(k, GONE, claim=why.id, says=why.predicate, about=why.subject))
            still.append(k)
        else:
            still.append(k)
            waiting.append(held_up.get(k) or fate_row(k, WAITED, reason=NOT_OFFERED if off is not None and k not in open_now else NOT_BEGUN))
    return replace(kept, acted=kept.acted | acted, live=live, so_far=tuple((k, tuple(got[k])) for k in still if k in got), watch=tuple(still), ended=tuple(ended), waiting=tuple(waiting), now=now, picks=picks, gone=gone, turned=tuple(turned), asks=tuple(dict.fromkeys(asks)),
                   booked=tuple(sorted(booked)), called=tuple(sorted(called)), sent=tuple(sent), struck=tuple(struck.values()), folded=len(w.log),
                   known=frozenset(c.id for c in p.ledger))


def fates(kept: Kept) -> tuple:
    """WHAT BECAME OF WHAT HE CHOSE, AS FAR AS HE HAS NOT BEEN TOLD: what has ended, then what still waits."""
    return (*kept.ended, *kept.waiting)


def fold_page(w: Any, p: Any, off: Any, asked: Sequence = ()) -> dict:
    """HIS OFFER AS A PAGE, over row indices and dropping none. v19 OFFERS: ONE LINE AN ACT -- the rows that do one thing to one subject are one line, the offices he could do it
    under a choice on it: `rows` best odds first (no odds last), `differs` what is not the same between them (`via`, the office it is done through: whose authority, and
    whose treasury pays or is paid; `from`, the store it leaves; `effort`; `odds`; `reach`). `answers`
    are the lines that answer something (`answers_him`), and `folds` the rest, one a person, place or other thing they are about, in the offer's order. A client may pick any
    index in either. `cannot` is what a player would look for with the one before him or the place he stands in, `(verb, subject, why)`: a verb no row of which is open on it,
    with the conjunct of its own cell that stopped it (`Offer.withheld`, `.ruled_out`)."""
    lines: dict = {}
    for i, r in enumerate(off.rows):
        c = r.candidate
        by_seat = ("via", ISSUER_SEAT_KEY, EFFORT, *(("from",) if c.operands.get("via") else ()))      # what an office brings to the act: its authority, its treasury, the effort it can bear
        same = (c.verb, c.subject, canonical({k: x for k, x in c.operands.items() if k not in by_seat}))
        lines.setdefault(same, []).append(i)
    answers, folds, persons = [], {}, {}
    for group in lines.values():
        group.sort(key=lambda i: -1.0 if off.rows[i].odds is None else off.rows[i].odds, reverse=True)
        line = {"rows": group}
        differs = [k for k in ("via", ISSUER_SEAT_KEY, "from", EFFORT) if len({repr(off.rows[i].candidate.operands.get(k)) for i in group}) > 1]
        differs += [k for k, of in (("odds", lambda r: r.odds), ("reach", lambda r: r.reach)) if len({of(off.rows[i]) for i in group}) > 1]
        if differs:
            line["differs"] = differs
        if any(answers_him(off.rows[i], asked) is not None for i in group):
            answers.append(line)
            continue
        r = off.rows[group[0]]
        ops = r.candidate.operands
        named = tuple(x for x in (r.reach.other, ops.get("to"), ops.get("dest"), r.candidate.subject) if isinstance(x, str) and x)
        for x in named:
            if x not in persons:
                persons[x] = is_person(w, x)        # living or dead: a death he has not heard of moves no row
        by, about = (next((("person", x) for x in named if persons[x]), None)
                     or next((("place", x) for x in named if w.class_of(x) in ("Rung", "Site")), None)
                     or ("thing", r.candidate.subject))
        folds.setdefault((by, about), []).append(line)
    before_him = {*present_persons(p.ledger, p.id), containing_rung_of(p)} - {None}
    cannot, open_on = {}, {(r.candidate.verb, r.candidate.subject) for r in off.rows}
    for x in (*off.withheld, *off.ruled_out):
        someone = x.subject in before_him and is_person(w, x.subject)
        # not asked of a person: what he would have to hold (`held:`), a man being no thing of his; nor of a place: a warrant, which names a man
        category = x.unmet.startswith("held:") if someone else x.unmet == "warrant"
        if x.subject in before_him and not category and (x.verb, x.subject) not in open_on:
            cannot.setdefault((x.verb, x.subject), x.unmet)
    return {"answers": answers, "folds": [{"by": by, "id": about, "lines": of} for (by, about), of in folds.items()],
            "cannot": [[verb, subject, why] for (verb, subject), why in cannot.items()]}


def last_word(p: Any, s: Sent) -> Any:
    """The newest claim in his ledger that is word of what he sent: of the paper it made, of what the one he wrote to has said of the matter since, or that it found its reader dead.
    That its paper ran out is word only where there is no other. `None` where he has heard nothing. Never the truth, only what has reached him."""
    since = [c for c in p.ledger if (c.when, c.lap) >= s.when and (c.doer != p.id or c.id in s.answer) and c.predicate != SEEN_PREDICATE and not c.predicate.startswith("content:")]
    of_it = [c for c in since if c.id in s.answer or (s.paper is not None and c.subject == s.paper) or (c.teller is not None and c.teller == s.to and c.subject == s.subject)
             or (c.predicate == LETTER_LAPSED and c.subject == s.to)]
    return max(of_it, key=lambda c: (c.predicate != RAN_OUT, c.when, c.lap), default=None)


def sent_rows(p: Any, kept: Kept) -> tuple:
    """WHAT HE SENT AND THE LAST WORD HE HAS OF IT, one row a piece, the newest last. `word` is `None` where no word has come."""
    out = []
    for s in kept.sent:
        c = last_word(p, s)
        out.append({"act": s.act, "verb": s.verb, "form": s.form, "to": s.to, "subject": s.subject, "sent": s.when,
                    "word": None if c is None else {"claim": c.id, "says": c.predicate, "when": (c.when, c.lap)}})
    return tuple(out)


def calendar_rows(w: Any, p: Any, kept: Kept) -> tuple:
    """HIS ONE CALENDAR: each row says how it binds him (`FIRM`, `ASKED`, `OWN`), what it is, from when until when (`None` where no day is set), and with or to whom. Every row is of his own
    state, his own bookings and letters, a claim he holds, or his own picks."""
    out = []
    if p.under_way is not None:
        u = p.under_way
        out.append({"mark": FIRM, "what": u.act.verb, "subject": subject_of(u.act), "with": None, "from": u.begun, "until": None if u.until == NO_END else world_q.expected_until(w, p.id, u)})
    out += [{"mark": FIRM, "what": verb, "subject": about, "with": other, "from": when, "until": (when[0], when[1] + days - 1)} for when, days, other, verb, about in kept.booked]
    out += [{"mark": FIRM, "what": "sitting", "subject": venue, "with": None, "from": when, "until": (when[0], when[1] + world_q.COURT_DAYS - 1), "claim": claim, **({"vote": side} if side else {})} for when, venue, claim, side in kept.called]
    out += [{"mark": FIRM, "what": "motion", "subject": w.dates[did]["against"], "with": w.dates[did]["caller"], "from": when, "until": when, "claim": claim, **({"vote": side} if side else {})}
            for did, when, claim, side in world_q.questions_heard(w, p)]      # v19 PARLIAMENT: a question they vote on, by envoy, and how; it takes none of their days
    out += [{"mark": ASKED, "what": r["verb"], "subject": r["subject"], "with": r["to"], "from": r["sent"], "until": None} for r in sent_rows(p, kept) if r["word"] is None]
    out += [{"mark": OWN, "what": verb, "subject": key, "with": None, "from": None, "until": None, "possible": k not in kept.gone} for k in kept.picks for verb, key, _about in (k,)]
    return tuple(out)


def stop_reasons(p: Any, kept: Kept, since: Optional[Kept]) -> tuple:
    """WHY THE DAYS STOP FOR HIM AT THIS OPENING, `(reason, what)` each, `()` where they run on. `since` is his notebook at the opening before (`None`: there was none).
    An order obeyed, or tried and failed, is word on his list and stops nothing; one refused, or run out unanswered, stops him."""
    season, first, last = kept.now
    out = [] if since is not None and since.now[0] == season else [(SEASON, season)]
    out += [(BEGINS, x) for x in (*kept.booked, *kept.called) if (season, first) <= x[0] <= (season, last)]
    out += [(ASKS, x) for x in kept.asks if since is None or x not in since.asks]
    out += [(BROKEN, x) for x in (*kept.turned, *(x for x in kept.gone if since is None or x not in since.gone))]
    out += [(FORCE, x) for x in kept.struck]
    papers = {s.paper for s in kept.sent if s.paper is not None}
    ran_out = {c.id for s in kept.sent if (c := last_word(p, s)) is not None and c.predicate == RAN_OUT}
    parties = {p.id, *(x[2] for x in (since.booked if since is not None else ()))}
    for c in p.ledger:
        if since is not None and c.id in since.known:
            continue
        if ((c.predicate == APPROACH_LAPSED and c.subject in parties) or c.predicate == LETTER_LAPSED        # a lapse is told him as his own doing where it was he who asked
                or (c.predicate == COMPLIANCE_WITHHELD and c.subject in papers and c.doer != p.id) or c.id in ran_out):
            out.append((BROKEN, c.id))
    return tuple(out)


# ---------------------------------------------------------------------------------------------------
# THE PAGE IN WORDS -- what the seated person reads. The words are `telling.yaml`'s and the sentences `act_render.Words`'; this lays them out and holds none of its own but the
# labels at the head of a line. Every line is off what is theirs (`seen_at`, `noted`, their own ledger), and a feeling, a chance or a doubt is put in words, never as a number.
# ---------------------------------------------------------------------------------------------------

#: How many lines the page gives to what is so (what is asked, what is ahead and, with the lines left, the news), to what is asked alone, and to what they may do; the rest is a
#: word away (`PAGE_MORE`). About a dozen lines a page with its head.
# [JUSTIFIED: how much one printed page shows, a matter of reading and not of the game; nothing in play reads it]
MATTERS_SHOWN, ASKS_SHOWN, CHOICES_SHOWN = 4, 2, 5
#: How many of those who may be taken up after a death are shown before `more`.
HEIRS_SHOWN = 10
#: The deeds word of which comes as one claim of whoever did it and one of what they did it with (`Pages._whose`): `telling.yaml` tells each of a person as their own doing.
TWO_CLAIMS = ("office.established", "covenant.offered", "dispensation.issued", "dispensation.ignored", "proposition.uttered", "proposition.believed", "plot.laid")
#: What a player may ask for beyond the page, and what answers it.
PAGE_MORE = {"more": "choices", "news": "all_news", "known": "all_known", "calendar": "calendar", "towns": "towns", "self": "self_lines", "talks": "talks"}
class NobodyCalled(Forbidden):
    """A name that is nobody's, or more than one person's: the player's slip, which a command line says in one line."""


def person_called(w: Any, said: str) -> str:
    """The id of the person `said` names: an id, or a name as the creation list prints it, in any case. REFUSED where nobody, or more than one, is called so."""
    if said in w.persons:
        return said
    words, name = Pages(w).words_for(None), said.strip().casefold()
    hits = [p.id for p in w.persons.values() if p.name and name in (p.name.casefold(), words.name(p.id).casefold())]
    if len(hits) != 1:
        raise NobodyCalled(f"{'nobody is' if not hits else 'more than one person is'} called {said!r}", "harness/play_surface.py::person_called",
                        needs="the name of one person of the world, as the creation list prints it", law="IN-47 C1 -- a seat is a person the builder already seated")
    return hits[0]


class Pages:
    """THE SEATED PERSON'S PAGES OVER ONE RUN. `open(sheet)` is the short page of one stop; `ask(word)` answers a word of `PAGE_MORE` about the same stop (`None` for any other);
    `chose(taken)` says back what was picked, and must be called once a stop, for the next page's news is what has come since; `close(...)` is the last page. Build it over the world as it
    was built, before a season is played (`scenarios.run`'s `on_build`). It reads the world through
    the same readers `serve` does and writes nothing."""

    def __init__(self, w: Any, seat: Optional[str] = None) -> None:
        from .chronicle import telling                 # lazy: the loader's module reads the whole instrument layer
        self.w, self.t, self.seat = w, telling(), seat        # `seat`: who is played, so a page can say that another now is
        self.names: dict = {}                          # everyone seen alive, so the dead keep their names
        self.vague: set = set()                        # the lines of news that say too little for the page (`act_render.Words.vague`)
        self.books: dict = {}                          # person -> their `Kept`
        self.told = {pid: {c.id for c in p.ledger} for pid, p in w.persons.items()}        # the ids of the claims they have been told of: what they knew when the run began is no news
        self.taken_up: set = set()                     # who was taken up when another died: what they know by then is their memory, and no news
        self.every_talk = False                        # whether the player speaks in every talk of theirs, or only in those that matter to them (`talk`)
        self.picked: dict = {}                         # person -> the `plan_key`s they chose by number, and did not leave to themselves
        self.spoke = False                             # whether the player was asked to speak in the act being folded (`ended`)
        self.own: set = set()                          # the lines of news that say what came of their own doing
        self.told_of: set = set()                      # the sentences that said how a talk went, as it ended: no news at the next stop
        self.left = False                              # whether the player has left the rest of this talk to them (`played_host`)
        self.now: Optional[tuple] = None               # the talk being had: `(who of theirs speaks, the other, the matter, the rite, why it was put to the player, whose mind is to be moved, whether it is argued)`
        self.call: Any = None                          # whom they will call on first, going round the town, and on what, this stop
        self.sheet: Any = None                         # the stop that is open, `None` before the first
        self.cares: dict = {}                          # person -> the three things they cared for most at their last stop
        self.meant: dict = {}                          # person -> {plan_key: the phrase it was offered as}

    def words_for(self, p: Any) -> Any:
        self.names.update({x.id: x.name for x in self.w.persons.values() if x.name})
        return Words(self.w, self.t, self.names, p)

    def season(self, tick: int) -> str:
        return season_name(tick)

    def _read(self, sheet: Any) -> None:
        w, pid = self.w, sheet.person_id
        self.pid, self.sheet, self.person, self.first = pid, sheet, w.persons[pid], pid not in self.books
        self.p, self.s, self.off = seen_at(w, sheet)
        self.words = self.words_for(self.person)
        self.why = self._reasons()
        self.day = world_q.opening(w)[1]
        self.last = next(b for a, b in (stretch_days(w.fixtures, n) for n in range(int(w.fixtures.get("season_laps")))) if b >= self.day)
        self.asked = asked_of(sheet.view.questions, w.records)
        self.kept = self.books[pid] = noted(w, self.person, self.off, self.books.get(pid) or Kept(), (w.tick, self.day, self.last), self.asked)
        self.fresh = self.news(self.person)
        cares = _cares(self.sheet.pursuits)
        if self.cares.get(pid, cares) != cares:
            self.fresh.append(_sentence(self.t.page["cares"].format(what=", ".join(cares))))
        self.cares[pid] = cares

    # -- what has happened that they know of ---------------------------------------------------

    def news(self, p: Any, everything: bool = False) -> list:
        """What `p` has learned and not been told, in sentences, each once: what came of their own doing first, then the weightiest (`telling.yaml: weights`), then the newest."""
        known = set() if everything else self.told.get(p.id, set())
        newest = {(c.subject, str(c.predicate).partition(":")[0] if c.predicate.startswith(HELD_BY_PREDICATE) else c.predicate): c.id for c in sorted(p.ledger, key=lambda c: (c.when, c.lap))}
        first_hand = {(c.subject, c.predicate) for c in p.ledger if c.teller is None}
        link, seen, out = world_q.events_by_claim(self.w), _seen_index(p.ledger), {}
        there = max(((c.when, c.lap) for c in p.ledger if c.subject == p.id and c.predicate == "travel.moved" and c.id not in known), default=(-1, 0))
        of = lambda c: None if (e := link.get(c.id)) is None else e.id
        beaten = {of(c) for c in p.ledger if c.subject == p.id and c.predicate == "argument.lost"} - {None}
        ended = {(c.subject, c.when, c.lap) for c in p.ledger if c.predicate == "commitment.ended"}
        whose = self._whose(p)
        for r in account(p, ()):
            c, stem = r.claim, str(r.claim.predicate).partition(":")[0]
            if c.id in known or (c.subject == p.id and c.predicate == "pursuit.moved"):          # what they care for now is said as it is (`_read`)
                continue
            if (c.predicate == BESTED and of(c) in beaten) or (c.predicate == "travel.set_out" and c.subject == p.id and (c.when, c.lap) <= there) or (c.predicate == "tenure.closed" and (c.subject, c.when, c.lap) in ended):
                continue                               # the same thing, told by its other claim
            if p.id in (c.subject, str(c.predicate).partition(":")[2], c.value) and ((c.subject, c.predicate) in first_hand if c.teller is not None else c.predicate not in self.t.sentences):
                continue                               # how things stand with them, and what they are told of themselves and knew at first hand
            if c.predicate not in self.t.sentences and newest[c.subject, stem if stem == HELD_BY_PREDICATE else c.predicate] != c.id:
                continue                               # how a thing stood, and they have heard since how it stands
            if c.id in whose.values():
                continue                               # told with what it was done to
            text = self.words.claim(c.subject, c.predicate, c.value, next(x.subject for x in p.ledger if x.id == whose[c.id])) if c.id in whose else self.words.say(p, r, link, seen)
            if text is None:
                continue
            strife = card_named(c.predicate)
            if strife is not None and c.value.state != OVER and (common := self.words.shares(in_common(self.w, p, c.subject, strife[1], lambda seat: believed_holder(p, seat)))):
                text = f"{text}. In common with it: {'; '.join(common)}"
            vague = self.words.vague(text, p)
            if c.teller is not None and c.teller != p.id:
                vague = vague or self.words.name(c.teller) == SOMEONE
                text = f"{self.words.name(c.teller)} says that {text}"
            text = as_they(text, self.words.name(p.id))
            if vague:
                self.vague.add(_sentence(text))
            if r.own:
                self.own.add(_sentence(text))
            rank = (not r.own, -self.t.weights.get(c.predicate if strife is None else STRIFE_TOLD, 0), -c.when, -c.lap)
            out[text] = min(rank, out.get(text, rank))
        fates_ = [] if everything else [self.t.page["lapsed" if f["fate"] == GONE and "claim" not in f["why"] else f["fate"]].format(what=what) for f in self.books.get(p.id, Kept()).ended if f["fate"] in (REFUSED, GONE)
                                        and (what := self.meant.get(p.id, {}).get((f["verb"], f["key"], f["about"])))]
        return [*map(_sentence, dict.fromkeys(fates_)), *map(_sentence, sorted(out, key=out.get))]

    def _whose(self, p: Any) -> dict:
        """`{the claim of a paper, a post or a thing said: the claim of whoever it was}` for a deed that reached `p` as two claims, one of each: of one day and by one road, where they hold no other of
        that kind from that day, so that the two can only be one deed. Theirs to work out, and off their own ledger alone."""
        by: dict = {}
        for c in p.ledger:
            if c.predicate in TWO_CLAIMS and c.doer != p.id and c.subject != p.id:
                by.setdefault((c.predicate, c.when, c.lap), []).append(c)
        out = {}
        for both in by.values():
            who, what = ([c for c in both if (c.subject in self.names) is named] for named in (True, False))
            if len(who) == len(what) == 1 and (who[0].source, who[0].chain) == (what[0].source, what[0].chain) and self.words.name(what[0].subject) != "something":
                out[what[0].id] = who[0].id
        return out

    def shown_news(self, room: int = MATTERS_SHOWN) -> list:
        """The page's few: two lines at most of what came of their own doing, and the rest what they have heard."""
        fresh = [x for x in self.fresh if x not in self.vague and x not in self.told_of]
        mine = sorted((x for x in fresh if x.startswith("They ") or x in self.own or " told them" in x), key=lambda x: " told them" not in x)      # the last answer of a day's asking comes to no other page
        return (mine[:2] + [x for x in fresh if x not in mine])[:room]

    # -- what is asked of them ------------------------------------------------------------------

    def asks(self) -> list:
        """What waits on their answer, by whoever put it to them where the paper in their hand or the offer itself names them. A paper and the terms it holds are one thing asked."""
        name, records, out = self.words.name, self.w.records, []
        put = {what[-1] for _kind, *what in self.kept.asks}
        for kind, *what in self.kept.asks:
            if kind == "reply":
                out.append(f"{name(what[0])} has written to them about {name(what[1])}, and waits for a reply")
                continue
            if kind == "order" and what[0] in records and records[what[0]].subject_matter.get("terms") in put:
                continue
            of = next((x for r in self.off.rows if what[0] in (r.candidate.subject, r.candidate.operands.get("plea"))
                       and (x := r.candidate.operands.get(PLEADER_KEY) or r.candidate.operands.get(ISSUER_SEAT_KEY))), None)
            of = of[0] if isinstance(of, tuple) else of
            offers = [x for r in self.off.rows if kind == "terms_held" and r.candidate.subject == what[0] and isinstance(x := r.candidate.operands.get(ISSUER_SEAT_KEY), tuple) and x[1] in self.words.read]
            if offers:                                 # the row names who made the offer and the paper it is in
                out += [self.t.page["offered"].format(who=name(maker), what=name(paper).replace(f"{name(maker)}'s ", "the ", 1), whom=name(what[0])) for maker, paper, *_ in offers]
                continue
            thing = f"an offer resting on {name(what[0])}" if what[0] in self.w.propositions else name(what[0])
            out.append(f"{thing} waits for their answer" + (f", from {name(of)}" if of else ""))
        return list(dict.fromkeys(_sentence(as_they(x, name(self.pid))) for x in out))

    def aims(self) -> list:
        return [self.words.proposition(a.question.about) for a in self.s.asked if a.question.source == "need"]

    # -- what they may do -----------------------------------------------------------------------

    def choice(self, i: int) -> str:
        c = self.off.rows[i].candidate
        seat = self.w.offices.get(seat_of(self.p, c))
        return self.words.choice(c.verb, c.subject, c.operands, self.pid) + (f", as {self.words.post(seat)}" if seat is not None else "")

    def hint(self, i: int) -> str:
        """Why it might appeal to them and how it might go: what in their own judgement set it apart from what else is offered (`_reasons`), or that nothing does, and their own guess at the chance in
        words. The cuts are thirds, `sheet.firmness`' own [ASSUMPTION; low; Jordan to correct]."""
        r, page = self.off.rows[i], self.t.page
        out = [x] if (x := self.words.account(self.why[i])) else []
        if not out and sum(r.terms) < 0:
            out = [page["against"]]
        if r.odds is not None:
            out.append(self.chance(r.odds))
        if r.reach.days > 1:
            out.append(f"it takes {r.reach.days} days")
        if r.reach.shut:
            out.append(page["court" if VERB_TABLE[r.candidate.verb].how == "sitting" else "shut"])
        return "; ".join([*out, *([page["line"]] if r.line else [])])

    def _reasons(self) -> list:
        """What is said for each row of the offer (`set_apart` of all that speaks for it, `choose.reasons_for`), and the oath it would go against (`choose.between_oaths`)."""
        memo: dict = {}
        apart = set_apart([reasons_for(self.p, r.candidate, r.terms, self.sheet.question, self.w.fixtures, memo) for r in self.off.rows])
        return [[*said, *([OATH] if between_oaths(self.p, r.candidate, self.w.fixtures, memo) else [])] for said, r in zip(apart, self.off.rows)]

    def chance(self, odds: float) -> str:
        return self.t.page["likely" if 3 * odds >= 2 else "even" if 3 * odds >= 1 else "unlikely"]

    def row(self, i: int) -> str:
        hint = self.hint(i)
        return f"   [{i}] {self.choice(i)}" + (f" ({hint})" if hint else "")

    def first_choices(self, page: dict) -> list:
        """The page's few: what answers whoever asks, then the first of each other kind of act, in the order of the offer, what sits ill with them last; nothing shut, and no two that read alike."""
        for_them = lambda i: sum(self.off.rows[i].terms) >= 0
        answers = sorted(line["rows"][0] for line in page["answers"])
        rest = sorted(line["rows"][0] for fold in page["folds"] for line in fold["lines"])
        out, kinds, phrases = [], set(), set()
        for i in (*answers, *filter(for_them, rest), *(i for i in rest if not for_them(i))):
            r, phrase = self.off.rows[i], self.choice(i)
            if r.reach.shut or phrase in phrases or (i not in answers and r.candidate.verb in kinds):
                continue
            kinds.add(r.candidate.verb)
            phrases.add(phrase)
            out.append(i)
        return out[:CHOICES_SHOWN]

    # -- the page, and what a word more brings ---------------------------------------------------

    def open(self, sheet: Any) -> list:
        """The short page of this stop, and before it, where another had to be taken up, that it is so."""
        before = [] if self.seat is None or self.seat in self.w.persons else self.passed(self.seat, sheet.person_id)
        self.seat = sheet.person_id
        self._read(sheet)
        self.call = None
        w, name = self.w, self.words.name
        rung = containing_rung_of(self.p)
        at = self.words.place(rung or "")                # a hand-built world may have a place nobody named
        posts = [self.words.office(x).removeprefix("the office of ") for kind, x in self.s.holdings if kind == "hold" and x in w.offices]
        state = [f"hold the office of {' and '.join(posts)}"] if posts and not self.first else []
        state += ["are hurt"] if self.s.body < self.person.body_ceiling else []
        left = Allowance.of(self.s.budget, w.fixtures).left()
        some = lambda n, what: f"{n or 'no'} {what}{'' if n == 1 else 's'}"
        lines = [_sentence(f"{self.season(w.tick)}, days {self.day} to {self.last}. {name(self.pid)[:1].upper() + name(self.pid)[1:]}{' is at ' + at if at else '' if rung else ' is on the road'}"),
                 *([_sentence(_describe(self.words, creation_sheet((self.person,))[0]))] if self.first else []),
                 *([_sentence("They " + " and ".join(state))] if state else []),
                 _sentence(self.t.page["left"].format(met=some(left[MET], "long meeting"), talk=some(left[TALK], "short talk"), wrote=some(left[WROTE], "letter")) + ("; there are people here they could call on (visit)" if first_calls(w, sheet, self.person.ledger) else ""))]
        asks = self.asks()
        asked = [f"Asked: {x}" for x in asks[:ASKS_SHOWN]] or [f"On their mind: {x}." for x in self.aims()[:1]]
        asked += [f"Ahead: {x}" for x in self.calendar(FIRM)[:1]]      # what is under way, or the next day that is set
        shown = self.shown_news(MATTERS_SHOWN - len(asked))
        rest = len(self.fresh) - len(shown)
        lines += [f"{'They remember' if self.first and self.pid in self.taken_up else 'Heard'}: {x}" for x in shown]
        if rest > 0:
            lines += [] if shown else ["Heard: nothing that says much."]
            lines[-1] += f" ({rest} more under news)"
        lines += asked
        self.page = fold_page(w, self.p, self.off, self.asked)
        first = self.first_choices(self.page)
        left = len(self.page["answers"]) + sum(len(f["lines"]) for f in self.page["folds"]) - len(first)
        lines.append("They may:" if first else "There is nothing they can do now.")
        lines += [self.row(i) for i in first]
        if left > 0 and first:
            lines[-1] += f"  ({left} more under more)"
        return before + lines

    def visit(self, text: str) -> Optional[list]:
        """`visit` and what follows it, `None` for any other word: whom they could call on round the town (`first_calls`), then, of the one named by number, what they could ask first, then both named, which sets it
        for this stop (`self.call`); `visit none` unsets it."""
        words = text.casefold().split()
        if words[:1] != ["visit"]:
            return None
        calls, t, name = first_calls(self.w, self.sheet, self.person.ledger), self.t.page, self.words.name
        who = list(dict.fromkeys(c.who for c in calls))
        if words[1:] == ["none"] or not who:
            self.call = None
            return [_sentence(t["visit.none"])] if not who else ["They will call on nobody."]
        at = [int(x) for x in words[1:] if x.isdecimal()]
        if len(at) != len(words) - 1 or len(at) > 2 or (at and at[0] >= len(who)):
            return ["There is no such call."]
        if not at:
            return [_sentence(t["visit"].format(what="any of these")), *(f"   [visit {i}] {name(x)}" for i, x in enumerate(who))]
        on = [c for c in calls if c.who == who[at[0]]]
        if len(at) == 1:
            return ["They may first:", *(f"   [visit {at[0]} {i}] {self.question(c)}" for i, c in enumerate(on))]
        if at[1] >= len(on):
            return ["There is no such call."]
        self.call = on[at[1]]
        return [_sentence(t["visit.set"].format(who=name(self.call.who), whom=self._about(self.call)))]

    def question(self, c: Any) -> str:
        """A question they may put (`choose.FollowUp`), as a phrase."""
        return self.t.page["press.hint" if c.press and c.hints else "press" if c.press else "ask.above" if c.above else "ask"].format(who=self.words.name(c.who), whom=self._about(c))

    def _about(self, c: Any) -> str:
        """What a question is about: another's own doings, or whoever or whatever it names."""
        return "them" if c.on == self.pid else self.words.name(c.on) + ("'s own doings" if c.on == c.who else "")

    def answered(self, p: Any, asked: Any, heard: Any, options: Sequence, everything: bool = False) -> list:
        """What came of the question they put, as they heard it, and what they may ask next. That an answer was false, or left something out, is nothing they could know, and nothing here says so; what they noticed of
        it (`HINT_KEY`, ED-FI-0061) is said, in the words their own memory keeps it in, and that they noticed nothing is not."""
        self.words, lines = self.words_for(p), []
        about = None if asked is None else asked.payload.get(TOPIC_OPERAND) or subject_of(asked)
        if asked is not None and not everything:
            who = self.words.name(subject_of(asked))
            said = self.words.fact(heard, self.words.name(p.id), who, "") if isinstance(heard, str) else f"{who} says that {self.words.said(heard)}"
            hints = [self.t.stems[hint].format(value=who, whom="themself" if about == subject_of(asked) else "them" if about == p.id else self.words.name(about)) for hint in asked.payload.get(HINT_KEY, ())]
            lines = ["", _sentence(as_they(said, self.words.name(p.id))), *map(_sentence, hints)]
        return lines + self._some([self.question(c) for c in options], everything, lead=frozenset(i for i, c in enumerate(options) if asked is not None and c.press and (c.who, c.on) == (subject_of(asked), about)))      # to press on what they have just heard comes first

    def asked_about(self, p: Any, act: Any, options: Sequence, everything: bool = False) -> list:
        """Who asks them what, and what they may answer."""
        self.words = self.words_for(p)
        about = act.payload.get(TOPIC_OPERAND) or subject_of(act)
        rows = [self.t.page["silent"] if isinstance(o, str) else self.words.choice(o.verb, o.subject, o.operands, p.id) for o in options]
        head = [] if everything else ["", _sentence(self.t.page["asked"].format(who=self.words.name(act.actor), whom="their own doings" if about == p.id else self.words.name(about)))]
        return head + self._some(rows, everything)

    def _some(self, rows: Sequence, everything: bool, lead: frozenset = frozenset()) -> list:
        """Numbered phrases, each once, the page's few unless `everything`; those numbered in `lead` first, under their own numbers."""
        at: dict = {}
        for i, text in enumerate(rows):
            at.setdefault(text, i)
        first = [f"   [{i}] {text}" for text, i in sorted(at.items(), key=lambda x: (x[1] not in lead, x[1]))]
        few = first if everything else first[:CHOICES_SHOWN]
        return ["They may:", *few[:-1], few[-1] + (f"  ({len(first) - len(few)} more under more)" if len(first) > len(few) else "")]

    def ask(self, word: str) -> Optional[list]:
        reader = PAGE_MORE.get(word.strip().casefold())
        return None if reader is None else (getattr(self, reader)() if self.sheet is not None else None) or ["There is nothing to tell."]

    def choices(self) -> list:
        """Every row of the offer, under whoever or whatever it is about, and what they might look for and cannot do."""
        under: dict = {}                               # a heading -> {what a row says: the rows that say it}
        for fold in ({"id": None, "lines": self.page["answers"]}, *self.page["folds"]):
            head = "To answer what is asked" if fold["lines"] is self.page["answers"] else "Concerning " + (self.words.name(fold["id"]) if fold["id"] else "nobody in particular")
            for line in fold["lines"]:
                for i in line["rows"]:
                    under.setdefault(head, {}).setdefault(self.row(i).partition("] ")[2], []).append(i)
        out = []
        for head, rows in under.items():
            out += [f"{head}:", *(f"   [{at[0]}] {text}" + (f" (also {', '.join(map(str, at[1:]))})" if at[1:] else "") for text, at in rows.items())]
        cannot = dict.fromkeys(self.words.choice(verb, subject, {}, self.pid) for verb, subject, _why in self.page["cannot"])
        return out + ([_sentence("not open to them now: " + "; ".join(cannot))] if cannot else [])

    def all_news(self) -> list:
        return self.fresh

    def all_known(self) -> list:
        """Everything they hold, with the board's own two kinds of line besides (`board`): whom they suspect, and the papers in their hands; and what is said where they stand."""
        name, out = self.words.name, [_sentence(x.replace(" · ", ", ")) for x in (world_q.material_map(self.w, self.pid), world_q.town_talk(self.w, self.pid)) if x]
        for x in board(self.person, self.w.fixtures):
            if x["kind"] == "suspects":
                out.append(f"They suspect {', '.join(map(name, x['doers'])) or 'nobody yet'}.")
            elif x["kind"] == "document":
                out.append(f"They hold {name(x['id'])}.")
        return [*dict.fromkeys(out), *self.news(self.person, everything=True)]

    def calendar(self, only: Optional[str] = None) -> list:
        """`calendar_rows` in sentences: what is promised, what they have sent and not been answered, and what they mean to do."""
        name, out = self.words.name, []
        meant = {(k[0], k[1]): text for k, text in self.meant.get(self.pid, {}).items()}
        for r in calendar_rows(self.w, self.person, self.kept):
            if r["mark"] == ASKED and r["with"] not in self.names:          # no one is there to send word: a pledge, or goods sent to a place
                continue
            if only is not None and r["mark"] != only:
                continue
            vote = f"; they would vote {r['vote']} the motion" if r.get("vote") else ""
            if r["what"] == "sitting":
                seat = self.w.dates.get(next((c.subject for c in self.person.ledger if c.id == r["claim"]), None), {}).get("choosing")
                what = f"those called choose who holds {name(seat)}, at {name(r['subject'])}" if seat else f"a court sits at {name(r['subject'])}{vote}"
            elif r["what"] == "motion":
                what = f"the votes are counted on {name(r['with'])}'s motion about {name(r['subject'])}{vote}"
            elif r["mark"] == OWN:
                what = f"they mean to {meant.get((r['what'], r['subject']), 'do something more')}" + ("" if r["possible"] else ", and it is past doing")
            else:
                what = self.words.choice(r["what"], r["subject"], {"to": r["with"]}, self.pid)
                what = f"no word yet since they set out to {what}" if r["mark"] == ASKED else f"they {what}"
            day = lambda at: f"{self.season(at[0])}, day {at[1]}"
            start, end = (None if x is None else tuple(x) for x in (r["from"], r["until"]))
            if start is not None and r["mark"] == FIRM and start < (self.w.tick, self.day):
                when = f"{'under way' if end is None else 'until ' + day(end)}: "
            else:
                when = "" if start is None else day(start) + (f", to {day(end)}" if end is not None and end != start else "") + ": "
            out.append(_sentence(when + what))
        return list(dict.fromkeys(out))

    def towns(self) -> list:
        """`town_pages` in sentences: the towns they govern, and their own while they are in it."""
        name, out = self.words.name, []
        plain = lambda kinds: ", ".join(f"{n} {k.replace('_', ' ')}{'s' if n > 1 else ''}" for k, n in Counter(kinds).items())
        here = world_q.settlement_at(self.w, containing_rung_of(self.p)) if containing_rung_of(self.p) else None
        for page in (x for x in town_pages(self.w, self.person) if x["town"] == here or x["town"] in world_q.towns_governed(self.w).get(self.pid, ())):
            out.append(_sentence(f"{name(page['town'])} is held by {name(page['holder']) if page['holder'] else 'no one'}"))
            for label, text in (("There stand", plain(k for k, c in page["stands"] if c > 0)), ("In ruins", plain(k for k, c in page["stands"] if c <= 0)),
                                ("Being raised", plain(plan for plan, _rid in page["rising"])), ("It has no", ", ".join(k.replace("_", " ") for k in page["missing"]))):
                if text:
                    out.append(f"   {label}: {text}.")
        return out

    def self_lines(self) -> list:
        """Who they are: whom they stand with, what they care for, most first, and what they are after."""
        row = creation_sheet((self.person,))[0]
        return [_sentence(_describe(self.words, row)), *(f"They are after {x}." if x.startswith("the aim ") else f"They stand by {x}." for x in self.aims())]

    def chose(self, taken: Sequence[int]) -> list:
        """What they will do, said back; what was offered is kept, so that what comes of it can be told by its own words."""
        keys = [plan_key(c.verb, c.subject, c.operands) for c in (self.off.rows[i].candidate for i in taken)]
        phrases = [self.choice(i) for i in taken]
        own = len(taken) > 1 and list(taken) == list(take_ranked(self.sheet))
        self.meant.setdefault(self.pid, {}).update(zip(keys, phrases))
        self.told.setdefault(self.pid, set()).update(c.id for c in self.person.ledger)
        self.told_of.clear()
        self.books[self.pid] = replace(self.kept, picks=tuple(dict.fromkeys(keys)), gone=(), ended=(), watch=tuple(dict.fromkeys((*keys, *(k for k in self.kept.watch if k not in self.kept.picks)))))
        self.picked[self.pid] = (self.picked.get(self.pid, set()) & set(self.kept.watch)) | (set() if own else set(keys))      # a meeting put off is still one they chose
        few = list(dict.fromkeys(phrases))
        if self.call is not None:
            few.insert(0, f"go round the town, and first {self.question(self.call)}")
        if not few:
            return ["They let the days go by."]
        return [("They follow their own judgement, and mean first to " if own else "They mean to ") + "; then to ".join(few[:3]) + (f"; and {len(few) - 3} things after." if len(few) > 3 else ".")]

    # -- a sitting they speak in ------------------------------------------------------------------

    def caller(self, pid: str, act: Any) -> list:
        """That somebody has come to `pid`, and for what (`act`, as the one who came would have it); of a word they bring, only what it is about, and of a matter with a row of its own (`caller@conspire`) only what that says."""
        words, about = self.words_for(self.w.persons[pid]), subject_of(act)
        row = own if (own := f"caller@{act.verb}") in self.t.page else "caller_word" if "said" in act.payload else "caller"
        what = words.choice(act.verb, about, {k: x for k, x in act.payload.items() if k != "subject"}, act.actor) if row == "caller" else words.name(about)
        return ["", _sentence(as_they(self.t.page[row].format(who=words.name(act.actor), what=what), words.name(pid)))]

    def talks(self) -> list:
        """The word that turns it round whether they speak in every talk of theirs or only where it matters."""
        self.every_talk = not self.every_talk
        return [_sentence(self.t.sitting["matters.all" if self.every_talk else "matters.few"])]

    def talk(self, pid: str, inp: Any, act: Any) -> bool:
        """WHETHER A TALK OF THEIRS IS PUT TO THE PLAYER (`PlayHost.asks`): a sitting always, and a talk of more than one turn each; any other where the player chose it by number, or it is about them, or touches an aim, a post or a kinsman
        of theirs, or they face one who has wronged them; and every talk while they have asked for every one (`talks`). Any other they see to themselves, as with no player. Off what is theirs: their own
        ties, aims and ledger. [ASSUMPTION; medium; Jordan to correct: what counts as mattering]"""
        self.left = False
        w, p = self.w, self.w.persons[pid]
        others = [x.id for x in inp.room if x.side and x.id != pid]
        prop = w.propositions.get(inp.matter)
        named = {x for x in (inp.matter, *((prop.subject, prop.value, str(prop.predicate).partition("plot:")[2]) if prop is not None else ())) if isinstance(x, str) and x}
        mine = lambda kind: {t.object for t in p.tenures if t.kind == kind and t.live}
        kin = mine("kin") | {t.subject for t in w.tenures if t.kind == "kin" and t.live and t.object == pid}
        key = None if act is None or act.actor != pid else plan_key(act.verb, subject_of(act), act.payload)
        argued = "@cause" if act is not None and act.verb == "argue" else ""          # whoever argues speaks for the matter; whoever tells of it does not
        why = ("sitting" if f"talk.{inp.rite.id}.for" not in self.t.sitting else "chosen" if key in self.picked.get(pid, ()) else "self" if pid in named
               else "aim" if inp.matter in world_q.ambitions(w, p) else "post" if {x for x in mine("hold") if x in w.offices or x in w.rungs} & named else "kin" if kin & (named | set(others))
               else "harmed" if any(o in w.persons and regard_parts(p, o, w.fixtures).harmed < 0 for o in others) else "long" if inp.rite.turns > 1 else "all" if self.every_talk else None)
        # whose mind `View.mood` is: those who only listen, else those who decide, else the other side's (`modules/social_contest/proceeding.py::mood`)
        mind = "" if any(x.side is None for x in inp.room) else "own." if any(x.decides and x.id == pid for x in inp.room) else "talk."
        self.now = None if why in (None, "sitting") else (pid, others[0] if others else None, inp.matter, inp.rite.id, why, mind, argued)
        return why is not None

    def _opening(self, v: Any, words: Any) -> list:
        """How a turn is announced: a talk of their own by whom it is with and why it was put to them, a sitting by the side they speak for and what is in issue."""
        t, name = self.t.sitting, words.name
        if self.now is not None and self.now[0] == v.mover and (row := t.get(f"talk.{self.now[3]}.{v.side}{self.now[6]}") or t.get(f"talk.{self.now[3]}.{v.side}")) is not None:
            _pid, other, matter, _rite, why, _mind, _argued = self.now
            return [_sentence(as_they(row.format(who=name(other) if other else "those present", what=name(matter)), name(v.mover))), t[f"matters.{why}"] + f". Turns left to them: {v.turns_left}."]
        return [_sentence(f"{name(v.mover)} speaks {t[v.side]}"), f"In issue: {t.get(f'issue.{v.issue}') or name(v.issue)}. Turns left to them: {v.turns_left}."]

    def sitting(self, v: Any, everything: bool = False) -> list:
        """One turn of a sitting (`queries/inputs.py::View`), as its speaker reads it: what is in issue, how the room leans, what stands against them and what lies before the court, and then what they
        may say, the best of each move and ground by their own reading, or `everything`. The numbers are `View.options`' own."""
        w, t = self.w, self.t.sitting
        words, self.spoke = self.words_for(w.persons[v.mover]), True

        def shown(x: Any) -> str:
            item = next((i for i in (*v.hand, *(i for i, _state in v.board)) if i.id == x), None)
            a = "" if item is None else f"{'an' if item.kind[0] in 'aeiou' else 'a'} {item.kind}"
            if item is not None and x in words.tenures:
                return f"{a} to {words.name(words.tenures[x].object)}"
            if item is not None and item.cell and x not in w.records:
                return f"{a} that {words.claim(*item.cell)}"
            named = words.name(x)
            return named if item is None or named not in ("a paper", "something", "someone") else a + (" of the other side" if item.side not in (None, v.side) else "")

        def said(o: Any) -> str:
            frame = o.frame if o.move == "argue" else None
            key = f"ground.{o.ground}"
            ground = t.get(f"{key}@own" if o.move == "answer" else f"{key}@frame" if frame else key) or t.get(key, "")
            item = shown(o.item) if o.item else "what was shown"
            text = (t.get(f"{o.move}@{o.relation}") or t[o.move]).format(ground=ground.format(item=item, frame=str(frame).replace("_", " ")), item=item)
            return text + (f" ({self.chance(o.p)})" if o.p is not None else "")
        rows = list(dict.fromkeys(said(o) for o in v.options))
        at = {text: [i for i, o in enumerate(v.options) if said(o) == text] for text in rows}
        if everything:
            return [f"   [{i[0]}] {text}" + (f" (also {', '.join(map(str, i[1:]))})" if i[1:] else "") for text, i in at.items()]
        lines = ["", *self._opening(v, words),
                 _sentence(t[("" if self.now is None else self.now[5]) + ("leans" if 3 * v.mood >= 1 else "doubts" if 3 * v.mood <= -1 else "listens")].format(
                     who=words.name(self.now[1]) if self.now is not None and self.now[1] else ""))]
        if v.live_theirs is not None and v.live_theirs[3] > 0:                       # a point that still stands
            _point, ground, item, _strength = v.live_theirs
            proof = shown(item) if item else "what was shown"
            lines.append("Unanswered: the other side has argued from " + (t[f"ground.{ground}"].format(item=proof) if proof not in ("something", "a paper") else t["ground.evidence@own"]) + ".")
        before = [shown(i.id) for i, state in v.board if state == "stands"]
        if before:
            lines.append(_sentence("brought out so far: " + ", ".join(dict.fromkeys(before))))
        best: dict = {}
        for i in sorted(range(len(v.options)), key=lambda i: -v.options[i].ev):
            best.setdefault((v.options[i].move, v.options[i].relation, v.options[i].ground), i)
        first = list(best.values())[:CHOICES_SHOWN]
        left = len(rows) - len(first)
        return [*lines, "They may:", *(f"   [{i}] {said(v.options[i])}" for i in first[:-1]), f"   [{first[-1]}] {said(v.options[first[-1]])}" + (f"  ({left} more under more)" if left > 0 else "")]

    def ended(self, act: Any, events: Sequence) -> list:
        """How a talk the player was asked to speak in went, as it ends: what came of it, and the argument that moved whoever heard it most, with whose it was (how far it moved its own speaker is theirs alone to know); `[]` for any other act. Told of what was said aloud."""
        spoke, self.spoke = self.spoke, False
        e = next((x for x in events if world_q.ending_beats(x)), None)
        if not spoke or e is None or self.seat not in self.w.persons:
            return []
        words, t, me = self.words_for(self.w.persons[self.seat]), self.t.sitting, self.seat
        out = [_sentence(as_they(words.act(act, e.kind), words.name(me)))]
        self.told_of.update(out)
        beats = [(sum(d for who, d in b.moved if who not in (b.mover, b.voice)), b) for b in world_q.ending_beats(e) if b.ground]
        far, b = max(beats, key=lambda x: abs(x[0]), default=(0, None))
        if far:
            key = f"ground.{b.ground}"
            ground = t.get(f"{key}@own") or t[key]
            out.append(_sentence(t["most" if (far > 0) == (b.side == "for") else "most.ill"].format(who="their own argument" if b.voice == me else f"{words.name(b.voice)}'s argument", ground=ground)))
        elif beats:
            out.append(_sentence(t["most.none"]))
        return out

    def passed(self, was: str, now: str) -> list:
        self.words = self.words_for(None)
        self.taken_up.add(now)
        return [f"{_sentence(self.words.name(was) + ' is dead')} The world goes on, and is played now as {self.words.name(now)}."]

    def heirs(self, offer: Sequence, everyone: bool = False) -> list:
        """Who may be taken up when their character has died (`carry_on`'s offer: kin, heirs, followers and friends of the dead first), by name and by how they stood to the dead, and nothing else of
        them. The first few, unless `everyone`."""
        words, shown = self.words_for(None), offer if everyone else offer[:HEIRS_SHOWN]
        lines = [f"   [{i}] {words.name(c.person)}" + (f", {tie}" if (tie := self.t.page.get(c.tie)) else "") for i, c in enumerate(shown)]
        if len(shown) < len(offer):
            lines[-1] += f"  ({len(offer) - len(shown)} more under more)"
        return lines

    def close(self, pid: Optional[str], ending: Optional[str], kind: Optional[str]) -> list:
        """The last page: what has come since the last stop, and how it ended."""
        out = []
        if pid in self.w.persons and pid in self.books:
            p = self.w.persons[pid]
            self.words, self.pid = self.words_for(p), pid
            self.books[pid] = noted(self.w, p, None, self.books[pid], self.books[pid].now)
            self.fresh = self.news(p)
            out += [f"Heard: {x}" for x in self.shown_news()]
        said = self.t.endings.get(ending) or self.t.endings.get(kind)
        return [*out, _sentence(said) if said else "It goes on."]


def set_apart(spoke: Sequence) -> list:
    """WHAT SETS EACH CHOICE APART, of `{reason: how much}` a choice: the reason that speaks for it furthest beyond what it says for the lot of them, and where another choice would say that same one first, the
    next such reason after it. What speaks less than a tenth as loudly as the loudest is no reason [ASSUMPTION; medium; Jordan to correct]."""
    usual = {x: sum(s.get(x, 0.0) for s in spoke) / len(spoke) for x in sorted({x for s in spoke for x in s})}
    ranked = [sorted((x for x in s if 10 * s[x] >= max(s.values())), key=lambda x: (usual[x] - s[x], x)) for s in spoke]
    shared = Counter(x[0] for x in ranked if x)
    return [x[:2] if x and shared[x[0]] > 1 else x[:1] for x in ranked]


def _cares(pursuits: Mapping) -> list:
    """The three things cared for most, most first."""
    return sorted((k for k, v in pursuits.items() if v > 0), key=lambda k: (-pursuits[k], k))[:3]


def _describe(words: Any, c: Any) -> str:
    """One person of the creation sheet, by name: the offices they hold, whom they stand with, where they live, and the three things they care for most, in that order."""
    held = lambda kind: [x for k, x in c.holdings if k == kind]
    parts = [words.office(x) for x in held("hold") if x in words.w.offices]
    parts = ["holds " + " and ".join(parts)] if parts else []
    parts += [f"stands with {words.proposition(x)}" for x in held("commit") if x.startswith("fac_")]
    parts += [f"lives at {at}" for x in held("reside") if (at := words.place(x))]
    cares = _cares(c.pursuits)
    parts += ["cares most for " + ", ".join(cares)] if cares else []
    return f"{words.name(c.id)}: {'; '.join(parts) or 'nothing much is known of them'}"


def creation_lines(w: Any) -> list:
    """THE CREATION SHEET AS PRINTED LINES, one per person who can be played (`decision/sheet.py::creation_sheet`, a crowd left out: it is offered nothing but to answer an order
    sent to it): the pick list `main` prints, here and in `scenarios.main`, for a scenario with no default seat. A person is picked by name (`person_called`). Reads `w`, writes nothing."""
    words = Pages(w).words_for(None)
    return [f"   {_describe(words, c)}" for c in creation_sheet(w.persons.values()) if not c.cohort]


# ---------------------------------------------------------------------------------------------------
# THE STDIO ENTRY POINT (GO.07e, `godot_decision` §7 step 7) -- the loop's own way in, for a client that is not Python.
# ---------------------------------------------------------------------------------------------------

def wire(v: Any) -> Any:
    """`v` as JSON-able values, derived from the dataclasses and no field list of its own: a dataclass is a mapping of its declared fields, a mapping with string keys is an object (any
    other keys, a list of `[key, value]` pairs), a sequence or a set (sorted by `canonical`, as the hash sorts it) a list, an `Enum` its value. It covers the types the offer and the situation hold (dataclasses,
    enums, mappings, sequences, sets, scalars): a type with no row here is refused (`TypeError`), including the `_DECLARED` carriers `canonical` encodes (a `Rung`, say), which no
    offer or situation carries today; a new field of a covered type reaches the wire by being declared and nowhere else."""
    if v is None or isinstance(v, (str, bool, int, float)):
        return v
    if is_dataclass(v) and not isinstance(v, type):
        return {f.name: wire(getattr(v, f.name)) for f in fields(v)}
    if isinstance(v, Mapping):
        return ({k: wire(x) for k, x in v.items()} if all(isinstance(k, str) for k in v)
                else [[wire(k), wire(x)] for k, x in v.items()])
    if isinstance(v, Enum):
        return wire(v.value)
    if isinstance(v, (set, frozenset)):
        return [wire(x) for x in sorted(v, key=canonical)]
    if isinstance(v, (list, tuple)):
        return [wire(x) for x in v]
    raise TypeError(f"no wire encoding for a {type(v).__module__}.{type(v).__qualname__} ({v!r}); `wire` follows `state/world.py::canonical`'s table")


def deliberation_message(n: int, w: Any, sheet: Any, verbs: Optional[frozenset] = None, seen: Optional[tuple] = None) -> dict:
    """The line the process writes at one deliberation of a seated person: `{"deliberation": n, "tick", "person", "situation", "offer", "digest"}`. `situation` and `offer` are `wire` of the
    `Situation` and `Offer` `seen_at` reads (the transcript's and `surface_trace`'s one pair of readers); each `offer.rows` entry also carries its `index`, the number a pick names (the
    sheet's own order). `digest` is the blake2b-128 hex of `canonical` over the wired pair, so a client that re-encodes what it received can see it is the offer the oracle formed. `seen` is
    `seen_at`'s answer where the caller has it."""
    _, s, off = seen_at(w, sheet, verbs) if seen is None else seen
    pair = wire((s, off))
    offered = dict(pair[1], rows=[{"index": i, **r} for i, r in enumerate(pair[1]["rows"])])
    return {"deliberation": n, "tick": w.tick, "person": sheet.person_id, "situation": pair[0], "offer": offered, "towns": wire(town_pages(w, w.persons[sheet.person_id])),
            "digest": digest128(canonical(pair))}


class PickRefused(Forbidden):
    """A reply on the pipe that is no pick: malformed, repeating a row, or naming one the offer does not hold. The only `Forbidden` `serve` reports to the client as a refusal."""


def first_calls(w: Any, sheet: Any, ledger: Any) -> tuple:
    """FIELDWORK: whom the seated person could call on first, going round the town they are in, and on what of their own, a `FollowUp` each (`above`: of one who stands above them, and may
    refuse to see them); none where they have no scene or no day left for it."""
    can = int(sheet.budget) > 0 and not sheet.budget.away and sheet.budget.held < sheet.budget.day <= sheet.budget.last
    free = [(x, above) for above in (False, True) for x in world_q.about_town(w, sheet.person_id, above=above) if not sheet.budget.done(KIND_VERB[ASKED_KIND], {"subject": x}, None)] if can else []
    return tuple(FollowUp(x, t, above=above) for x, above in free for t in world_q.matters(w, sheet.view.questions, frozenset(known_persons(ledger, sheet.person_id))))


def serve(seed: int, seasons: int, seats: Sequence[str], rin: Any = None, wout: Any = None) -> Optional[str]:
    """Run `surface_trace(seed, seasons, seats, pick)` with the player on a pipe, one JSON line out and one back each time.

    WHERE THE DAYS STOP (v17 M.D10): at a stretch's opening with a reason (`stop_reasons`), or one he asked to be stopped at, `deliberation_message` goes out with `stretch` (which of how
    many, and their days: a stretch is folded whole, so what he sends is answered at the next one at the soonest), `talks` (small meetings left), `why`, `calendar`, `sent`, `kept`, the rows his kept picks match, in his order, `shut` (the towns of his that have refused him, `(town, asks, when)`, as far as he has heard: v19 RISING), `waiting` (what has been put to him and not answered, `(kind, id)` or `("reply", whom, matter)`: v19 WAITING), `spent` (the rows he has done well this season or was turned away from with no news since: not to be shown as new), `refused` (`[index, what was short]` for those of `spent` he was refused: shown in place of the chance), `fates`
    (what became of what he chose, `noted`: each `ran`, `waited`, `refused` or `gone`, with why; a thing that is over is told once), `page` (`fold_page`), `account` (the claims of his not yet sent him) and `sheet`
    (his creation sheet). The reply is
    `{"pick": [row index, ...]}` in the order he would spend his budget (`[]` takes nothing and drops his plan; any other takes the place of what `kept` showed, and leaves what this offer did not hold); with no `pick` his plan stands. `"halt": true` beside it stops him at his next opening whatever happens.
    He is not stopped on a road, nor where nothing at all is asked of him (`View.question` is `None`): there he chooses nothing, and what would have stopped him does at the next opening.
    WHERE THEY RUN ON: `{"runs_on": {...}}`, and his kept picks are taken, or nothing where there are none. The reply is `{}`, or `{"halt": true}`: he is stopped here and asked.
    WHERE HIS CHARACTER HAS DIED (ED-WR-0137), between seasons: `{"died": {"person", "season"}, "offer": [{"person", "name", "tie"}, ...]}`, the dead one's kin, heirs, followers and friends first, then
    anyone else who may be taken up; the reply is `{"take": person id}`, one of those offered. Anything else ends the run refused.
    WHERE SOMEBODY COMES TO HIM (v17 M.D3): `{"approach": {...}}`, and the reply is `{"answer": "yes" | "no" | "later"}`, or `null` for what he would say of himself.
    WHERE SOMEBODY ASKS HIM SOMETHING (FIELDWORK, ED-IN-0615): `{"asked": {..., "says": [...]}}`: what he could tell or lie, and `"refused"`. The reply is `{"say": index}`, or `null` likewise.
    GOING ROUND A TOWN (FIELDWORK, ED-FI-0059): a deliberation's `calls` says whom he could call on, about the town he is in, and on what matters of his own; `"calls": {"who", "on"}` beside `pick` spends one
    scene and one day on it, and after that first question he is asked what next (`follow_up`), anybody there and on anything he has heard, until he leaves it.
    One who stands above him (`calls`' `above`, a `follow_up`'s `above: true`) may be asked for: called on first, it is a meeting of its own, which they grant, refuse or put off to another day; on the
    way round, they see him there and then, or one of theirs hears him at the door, or nobody does.
    WHERE HE HAS JUST BEEN ANSWERED (FIELDWORK): `{"follow_up": {"from", "about", "heard", "asks": [{"who", "on", "press"}, ...]}}`: what was said to him (or the kind of Event that came instead), and what he may ask
    next. The reply is `{"ask": index}`, or `null` to leave it there. `hints` (ED-FI-0061) is what he noticed of that answer, most often nothing: `uneasy`, they were not easy about it; `misfit`, it does not fit
    what he remembers (`telling.yaml: stems` has the words). Never what is amiss; that he noticed nothing is not said, and proves nothing. On a visit, whoever gave him a hint may be pressed on it: an `asks` with `press: true` carries the `hints` it rests on.
    WHERE HE PRESSES SOMEBODY, OR IS PRESSED (FIELDWORK, ED-FI-0060): a `follow_up`'s `asks` may hold one with `press: true`, on what somebody would not say, or said so that he noticed something; or, where `on` is a paper of his own, on an
    offer of his that `who` turned down, which they then answer again (HAVE IT OUT): `heard` is `commitment.made` or `terms.declined`. Somebody with such an offer put to him again is `asked` `about` it, with a yes and a no in `says`. It is argued turn by turn: `{"turn": {...}}`, a
    `View` with its `options` (`move`, `ground`, `item`, `relation`, and what he makes of each). The reply is `{"move": index}`, or `null` to leave that turn to himself.
    What is under way goes on whatever he replies: a halt undoes nothing.

    v19 MEANWHILE: a seated person is asked first, and between a line going out and its reply being read everyone else chooses (`SeasonDriver.meanwhile`), so a client that reads its
    line while the process works does not wait again on that choosing (a stretch in which he is asked nothing writes no line, and its choosing is waited on). Nothing about the run changes. `stretch` names the days a client shows while it waits.

    The run ends with `{"end": true, "content_hash", "seasons", "tick", "deliberations", "fates", "account"}` (both by seated person, the last stretch's included); `content_hash` is the realm's, so a client that halts always, sends every index in order but the last rows marked `line` and answers
    `null` reaches `take_ranked`'s. A refusal (`PickRefused`: a reply that is none, a repeated or out-of-range index, or an input that ends first; or a seat the realm does not hold) ends the run with
    `{"refused": reason}` and returns `None`; any other engine `Forbidden` propagates as the defect it is. Returns the hash."""
    rin, wout = sys.stdin if rin is None else rin, sys.stdout if wout is None else wout
    built: list = []
    drivers: list = []
    count = [0]
    verbs = resolvable_verbs()          # once: `seen_at` would scan the verb table on every deliberation
    books: dict = {}                    # person -> his `Kept` at his last opening
    sent_claims: dict = {}              # person -> the ids of the claims sent him as his account
    people: dict = {}                   # person -> himself, held past his death so the end line can say what became of his last picks
    halted: set = set()                 # who asked to be stopped at his next opening
    short_for: dict = {}                # person -> {plan_key: what was short}, of what he was refused: said on the row while it stays closed

    def ask(msg: dict, needs: str) -> Mapping:
        wout.write(json.dumps(msg, separators=(",", ":"), allow_nan=False) + "\n")
        wout.flush()
        if drivers[0].meanwhile is not None:    # v19 MEANWHILE: the line is out, so the others choose while the player reads it (`loop/deliberate.py`)
            drivers[0].meanwhile()
        line = rin.readline()
        try:
            reply = json.loads(line)
            if not isinstance(reply, dict) or not isinstance(reply.get("halt", False), bool):
                raise ValueError("a reply is an object, and its `halt` true or false")
            return reply
        except ValueError as e:
            raise refused(line.strip(), e, needs) from None

    def refused(said: Any, e: Any, needs: str) -> PickRefused:
        return PickRefused(f"deliberation {count[0]}: no answer came back ({said!r}: {e})", "harness/play_surface.py::serve", needs=needs, law="GO.07e -- one line in for each line out")

    def pick(sheet: Any) -> Sequence[int]:
        w, d, pid = built[0], drivers[0], sheet.person_id
        seen = seen_at(w, sheet, verbs)
        p, off = w.persons[pid], seen[2]            # the person, for what he is in the middle of, which `PersonInterior` does not carry
        first, last = stretch_days(w.fixtures, d.lap)
        people[pid] = p
        before = books.get(pid)
        asked = asked_of(sheet.view.questions, w.records)
        kept = noted(w, p, off, before or Kept(), (w.tick, first, last), asked)
        why = stop_reasons(p, kept, before)
        at: dict = {}
        for i, r in enumerate(off.rows):
            at.setdefault(plan_key(r.candidate.verb, r.candidate.subject, r.candidate.operands), i)
        mine = [at[k] for k in kept.picks if k in at]
        books[pid] = kept
        halt = pid in halted
        halted.discard(pid)
        stretch = {"season": w.tick, "stretch": d.lap + 1, "of": int(w.fixtures.get("season_laps")), "days": [first, last]}
        if not why and not halt and not ask({"runs_on": {"person": pid, **stretch, "kept": mine}}, '`{}` or `{"halt": true}`').get("halt"):
            return mine
        count[0] += 1
        needs = 'one JSON line `{"pick": [row index, ...]}` per deliberation'
        told = sent_claims.setdefault(pid, set())
        news = tuple(r for r in account(seen[0], (), sheet.view, w.fixtures) if r.claim.id not in told)      # his claims as faded at this tick
        # v19 REFUSALS: the rows he has done well this season, or was turned away from with no news since: the chooser's own test of a second attempt (`Allowance.done`)
        spent = [i for i, r in enumerate(off.rows) if sheet.budget.done(r.candidate.verb, _payload_of(r.candidate), seat_of(p, r.candidate))]
        said = short_for.setdefault(pid, {})
        for f in kept.ended:                # told once in `fates`; kept here for the row
            said.update(((f["verb"], f["key"], f["about"]), o["short"]) for o in f["why"].get("outcomes", ()) if "short" in o)
        refused_rows = [[i, said[k]] for i in spent if (k := plan_key(off.rows[i].candidate.verb, off.rows[i].candidate.subject, off.rows[i].candidate.operands)) in said]
        # FIELDWORK: whom they could call on first, going round the town, and on what; nobody where they have no scene or no day left for it
        round_calls = first_calls(w, sheet, seen[0].ledger)
        reply = ask({**deliberation_message(count[0], w, sheet, verbs, seen), "stretch": stretch, "calls": {"who": list(dict.fromkeys(c.who for c in round_calls)), "above": list(dict.fromkeys(c.who for c in round_calls if c.above)), "on": list(dict.fromkeys(c.on for c in round_calls))}, "talks": Allowance.of(sheet.budget, w.fixtures).talks, "spent": spent, "refused": wire(refused_rows), "why": wire(why), "calendar": wire(calendar_rows(w, p, kept)),
                     "sent": wire(sent_rows(p, kept)), "kept": mine, "fates": wire(fates(kept)), "page": fold_page(w, p, off, asked), "waiting": wire(kept.asks),
                     "shut": wire(world_q.shut_heard(w, w.persons[pid])),     # v19 RISING: the towns that will not answer him, and what each asked
                     "account": wire(news), "sheet": wire(creation_sheet((w.persons[pid],))[0])}, needs)
        told.update(r.claim.id for r in news)
        books[pid] = kept = replace(kept, ended=())
        if reply.get("halt"):
            halted.add(pid)
        if "pick" not in reply and reply.get("calls") is None:
            return mine
        chosen = reply.get("pick", mine)
        if not isinstance(chosen, list) or not all(type(i) is int for i in chosen):
            raise refused(reply, "`pick` is not a list of row indices", needs)
        if len(set(chosen)) != len(chosen) or not all(0 <= i < len(sheet.candidates) for i in chosen):
            raise refused(reply, f"`pick` repeats a row or names one the offer ({len(sheet.candidates)} rows) does not hold", needs)
        rows = [plan_key(c.verb, c.subject, c.operands) for c in (off.rows[i].candidate for i in chosen)]
        if (calls := reply.get("calls")) is not None:
            calls = next((c for c in round_calls if isinstance(calls, dict) and (c.who, c.on) == (calls.get("who"), calls.get("on"))), None)
            if calls is None:
                raise refused(reply, "`calls` is not somebody and a matter offered", needs)
        waits = [k for k in kept.picks if chosen and k not in at and k not in kept.gone]            # what this offer does not hold he had no way to pick again
        watch = (*rows, *(k for k in kept.watch if k not in kept.picks), *waits)        # a plan he saw and did not pick again is dropped
        books[pid] = replace(kept, picks=tuple(dict.fromkeys((*rows, *waits))), gone=(), watch=tuple(dict.fromkeys(watch)))
        chosen = Picks(chosen)
        chosen.calls = calls
        return chosen

    def answer(p: Any, v: Any, act: Any) -> Optional[str]:
        said = ask({"approach": {"person": p.id, "from": act.actor, "verb": act.verb, "subject": subject_of(act), "season": built[0].tick, "day": act.day}},
                   '`{"answer": "yes" | "no" | "later" | null}`').get("answer")
        if said not in (YES, NO, LATER, None):
            raise refused(said, "no such answer", '`{"answer": "yes" | "no" | "later" | null}`')
        return said

    def reply(p: Any, act: Any, options: tuple) -> Any:
        says = [o if isinstance(o, str) else {"verb": o.verb, "subject": o.subject, **o.operands} for o in options]
        n = ask({"asked": {"person": p.id, "from": act.actor, "about": act.payload.get(TOPIC_OPERAND) or subject_of(act), "season": built[0].tick, "day": act.day, "says": wire(says)}},
                '`{"say": index | null}`').get("say")
        if n is not None and not (type(n) is int and 0 <= n < len(options)):
            raise refused(n, "no such answer", '`{"say": index | null}`')
        return None if n is None else options[n]

    def turn(view: Any) -> Any:
        need = '`{"move": index | null}`'
        n = ask({"turn": wire(view)}, need).get("move")
        if n is not None and not (type(n) is int and 0 <= n < len(view.options)):
            raise refused(n, "no such move", need)
        return None if n is None else Choice(*(getattr(view.options[n], k) for k in Choice._fields))

    def follow(p: Any, asked: Any, heard: Any, options: tuple) -> Any:
        who, need = None if asked is None else asked.payload["subject"], '`{"ask": index | null}`'
        n = ask({"follow_up": {"person": p.id, "from": who, "about": None if asked is None else asked.payload.get(TOPIC_OPERAND) or who, "season": built[0].tick, "heard": heard if heard is None or isinstance(heard, str) else wire(heard._asdict()), "hints": [] if asked is None else list(asked.payload.get(HINT_KEY, ())), "asks": [o._asdict() for o in options]}}, need).get("ask")
        if n is not None and not (type(n) is int and 0 <= n < len(options)):
            raise refused(n, "no such question", need)
        return None if n is None else options[n]

    def take_up(w: Any, was: str, offer: Sequence) -> Any:
        need = '`{"take": person id}` of one offered'
        # names and how each stood to the dead, and nothing else of them: what they hold and want is theirs to learn once taken up
        said = ask({"died": {"person": was, "season": w.tick - 1}, "offer": [{"person": c.person, "name": w.persons[c.person].name, "tie": c.tie} for c in offer]}, need).get("take")
        chosen = next((c for c in offer if c.person == said), None)
        if chosen is None:
            raise refused(said, "not one of those offered", need)
        return chosen

    try:
        surface_trace(seed, seasons, seats, pick=pick, on_build=built.append, on_drive=drivers.append, answer=answer, reply=reply, follow=follow, turn=turn, record=False, take_up=take_up)
    except Forbidden as e:
        if not isinstance(e, PickRefused) and e.where != "harness/play_surface.py::surface_trace":
            raise                  # an engine refusal no `refusal_of` caught is a defect (gaps.py): it propagates, it is not the client's pick
        out = {"refused": str(e)}
    else:
        w = built[0]
        last = {pid: noted(w, w.persons.get(pid, people[pid]), None, k, k.now) for pid, k in books.items()}      # what the last stretch did with what he chose
        for pid, k in last.items():
            if pid not in w.persons:                # nothing of a dead man's is still to come
                last[pid] = replace(k, waiting=(), ended=(*k.ended, *(fate_row(x, GONE, reason=DIED) for x in k.watch if x not in k.gone)))
        out = {"end": True, "content_hash": w.content_hash(), "seasons": seasons, "tick": w.tick, "deliberations": count[0],
               "fates": {pid: wire(fates(k)) for pid, k in last.items()},
               "account": {pid: wire(tuple(r for r in account(interior_of(w.persons.get(pid, people[pid]), w.tick, w.fixtures.claim_decay()), (), None, w.fixtures)
                                           if r.claim.id not in sent_claims[pid])) for pid in last}}
    wout.write(json.dumps(out, separators=(",", ":"), allow_nan=False) + "\n")
    wout.flush()
    return out.get("content_hash")


def faction_line(w: Any, pid: Optional[str]) -> Optional[str]:
    """THE HOST'S LINE (resolver-side, never his belief): where the faction `pid` coheres under stands at the realm rung, `faction_q.standing`'s record and no reading of
    this file's own. `None` for a person the world no longer holds or a world with no realm rung."""
    from .governance_spine import _top_rung            # lazy: governance_spine imports this module
    top = _top_rung(w)
    if top is None or pid not in w.persons:
        return None
    prop = world_q.faction_of(w, pid)
    if prop is None:
        return f"host (resolver-side, not his belief) · {pid} coheres under no single faction"
    s = faction_q.standing(w, prop, top)
    return (f"host (resolver-side, not his belief) · faction {prop}: footprint {len(s.footprint)} rungs, {s.present} of {s.persons} present, "
            f"largest holder's share {s.sovereign_share:.2f}, {len(s.provinces)} provinces")


def transcript(name: str, seed: int, seasons: int, person: Optional[str] = None, out: Callable[[str], None] = print,
               ask: Optional[Callable[[Any], int]] = None, developer: bool = False) -> dict:
    """Play `scenarios.SCENARIOS[name]` through `scenarios.run` with `person` seated on `take_ranked`, and print what a player reads: a page at each stop, what was then chosen, and the last
    page (`Pages`). `developer` prints the instrument's own lines instead, ids and scores and the world's truth with them: each deliberation (`deliberation_lines`), the pick, the
    `account` since his last deliberation, and once a season the host's faction line. `ask(situation) -> int` is his pick of one of the questions asked of him
    (`development_space`'s), the first where `None`. Prints `content_hash` and, last, `ENDING <name> <kind>` where the run ended on one (B34.20, `IS-B3-GO-02`: the kind is the row's `kinds`, from the seat's side; before it,
    his `chronicle` and his whole `account`, and nothing of the antecedents `endings_reached` computes, which stay host-side until `reveal`, B38).
    THE STOPS (B34.19, `U5a_CORE_owed_edits` §F): the run's own, read through `scenarios.run`'s `ending`: a reached victory stops it for every seat
    (v17 S8; any other ending is recorded, printed as `realm ending reached`, and the run plays on); a dead seat says `re-seated`, and only a world with no named adult left stops it (`line_extinct`); and `seasons` stops it. No reveal is printed (B38). Returns `scenarios.run`'s dict, with `recorded`, the realm endings reached. Nothing here writes the world: the readers are `decision/sheet.py`'s."""
    from . import scenarios as SC                      # lazy: scenarios imports this module
    row = SC.SCENARIOS[name]
    built: list = []
    show, out = out, out if developer else (lambda _line: None)         # `show` is the player's, `out` the instrument's
    shown: list = []                                   # the one `Pages`, made as the world is built
    last: dict = {}                                    # person id -> the ids of the claims he held at his last deliberation
    state = {"n": 0, "tick": None, "seat": None}
    recorded: list = []                                # the realm endings reached while the run went on (`endings_reached`'s ids, in the order first seen)

    def note_endings(w: Any, pid: Optional[str]) -> None:
        for e in world_q.endings_reached(w, w.tick - 1):
            if e.ending not in recorded:
                recorded.append(e.ending)
                out(f"   realm ending reached: {e.ending}")

    def host_line(pid: Optional[str]) -> None:
        text = faction_line(built[0], pid)
        if text is not None:
            out(f"   {text}")

    def learned(pid: Optional[str]) -> None:
        w = built[0]
        if pid in last and pid in w.persons:
            rows = account_lines(w.persons[pid], (), last[pid])
            out(f"   he has learned {len(rows)} thing(s) since his last deliberation")
            for line in rows:
                out(line)

    def page(sheet) -> list:
        """One stop as the player has it."""
        pages = shown[0]
        show("")
        for line in pages.open(sheet):
            show(line)
        chosen = list(take_ranked(sheet))
        for line in pages.chose(chosen):
            show(line)
        return chosen

    def pick(sheet):
        w = built[0]
        state["n"] += 1
        pid = sheet.person_id
        was = state["seat"]                            # the one he was, though he never deliberated before dying (`on_build`)
        if not developer:
            note_endings(w, pid)
            state["seat"] = pid
            return page(sheet)
        if pid != was:
            out(f"-- re-seated: {was} is dead; the world goes on, and you take up {pid}")
        out(f"-- deliberation {state['n']} · tick {w.tick} · {pid}")
        learned(pid)
        if state["tick"] != w.tick:
            host_line(pid)
            note_endings(w, pid)
            state["tick"] = w.tick
        for line in deliberation_lines(w, sheet, row.verbs):
            out(line)
        chosen = list(take_ranked(sheet))
        out(f"   pick {chosen}")
        # What he holds now is what he knew when he chose; the next `account` is the claims he holds then that he did not hold now. (A claim carries the stamp of the lap it
        # landed in, and WITNESS runs after DELIBERATE, so no `since` stamp read here can tell the lap just played from the ones before: the driver's `(tick, lap)` is a local, D-21.)
        last[pid] = frozenset(c.id for c in w.persons[pid].ledger)
        state["seat"] = pid
        return chosen

    def on_build(w: Any) -> None:
        built.append(w)
        state["seat"] = person_called(w, person) if person is not None else row.seat(w)
        if not developer:
            shown.append(Pages(w, state["seat"]))
    r = SC.run(name, seed, seasons, pick=pick, person=person, on_build=on_build, ask=ask)
    w = built[0]
    if not developer:
        show("")
        for line in shown[0].close(r["seat"], r["ending"], r["kind"]):
            show(line)
    note_endings(w, r["seat"])                         # an ending reached after his last deliberation is the one the run stopped on
    r["recorded"] = recorded
    if r["seat"] is not None and r["seat"] == state["seat"]:
        out("-- the run ended")
        learned(r["seat"])
        host_line(r["seat"])
    if r["ending"] is not None and r["seat"] in w.persons:      # AT AN ENDING (B34.20, `IS-B3-GO-02` (3)) his own chronicle and his whole account, and nothing of the world's truth
        held = w.persons[r["seat"]]
        c = chronicle(held, w.fixtures)
        out(f"-- the ending · {held.id} · chronicle {len(c.ledger)} claim(s) on {len(c.beliefs)} subject(s), {len(c.threads)} thread(s) · conviction {dict(c.conviction)}"
            f" · scar {dict(c.scar_pursuits)} · held {dict(c.scar_affiliations_held)} · history {dict(c.scar_affiliations_history)}")
        for line in account_lines(held, ()):
            out(line)
    out(f"{name} · seed {seed} · {r['seasons']} season(s) · tick {r['tick']} · seat {' > '.join(r['passed'])}")
    out(f"content_hash {r['hash']}")
    if r["ending"] is not None:                        # the last line, where the run ended on one (the batch gate reads it so)
        out(f"ENDING {r['ending']} {r['kind']}")
    return r


def _parse(argv: Sequence[str]) -> argparse.Namespace:
    ap = argparse.ArgumentParser(prog="python -m engine.season.harness.play_surface", description=__doc__.split("\n\n")[0])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--person", help="the seated person's name, or id (default: the scenario's own seat; the realm has none, so it prints its creation sheet)")
    ap.add_argument("--developer", action="store_true", help="print the instrument's lines (ids, score terms, the run's hash) in place of the player's pages")
    ap.add_argument("--seasons", type=int, default=1)
    ap.add_argument("--question", type=int, default=0, help="which of the questions asked of him he answers (an index in attention order; 0, the default, is the shipped ranking)")
    ap.add_argument("--scenario", default="life", help="a name in `scenarios.SCENARIOS` (default `life`: the realm as built)")
    ap.add_argument("--stdio", action="store_true", help="the loop as a process on JSON lines: one deliberation out, one pick in (`serve`); needs --seat, and reads --seed and --seasons")
    ap.add_argument("--seat", action="append", default=[], help="with --stdio, a person id to seat on the pipe (repeat for more)")
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    a = _parse(sys.argv[1:] if argv is None else argv)
    if a.stdio:
        if not a.seat:
            raise SystemExit("--stdio needs at least one --seat")
        return 0 if serve(a.seed, a.seasons, a.seat) is not None else 2
    from . import scenarios as SC                      # lazy: scenarios imports this module
    if a.scenario not in SC.SCENARIOS:
        raise SystemExit(f"no scenario {a.scenario!r}; registered: {sorted(SC.SCENARIOS)}")
    row = SC.SCENARIOS[a.scenario]
    if row.seat is None and a.person is None:          # no default seat: the creation sheet is the pick list, and the run does not start
        print(f"{a.scenario} has no default seat; pass --person with one of:")
        w = row.build(a.seed)
        for line in creation_lines(w):
            print(line)
        return 2
    try:
        transcript(a.scenario, a.seed, a.seasons, a.person, ask=None if a.question == 0 else (lambda s: min(a.question, len(s.asked) - 1)), developer=a.developer)
    except NobodyCalled as e:
        raise SystemExit(str(e)) from None
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
