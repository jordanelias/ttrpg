"""modules/mass_battle/squad.py -- THE SQUAD'S ENTRY, `resolve_squad` (B30.05; the squad proposal's section 3, moved from a wrapper into a registered entry, A-4, Layer 1 section 44.3).

A field between two sides of named persons only (no army, no cohort) is a SQUAD FIELD: pairings of duel rounds between the persons present, on a formation of PLACES.
The host adapter (`engine/season/seam/wrappers/mass_battle.py::resolve`, the scale rule) builds the typed `SquadInput` and hands the entry `duel`, the `combat.round` role
nested at depth 1 (`seam/contest.py::nested_entry`); THIS ENTRY NAMES NO OTHER MODULE'S RESOLVER, reads no `World`, holds no token and keeps nothing between calls. One
`DuelState` per person is held in the call's own frame for its length (`_Field`), as the officers' duel's states are held in the field's (`massbattle._duel_contacts`).

THE LOOP. Each pairing round (an `exchange`, at most `references/troops.yaml: deployment.field_exchanges`, read through `troop_types.table`):
  1. EVERY STANDING MEMBER DECLARES, against the grid as the exchange opens: his approach, his target and whether he withdraws. His standing orders are read in priority
     order, a row holding when its condition does (`holds`); the first holding approach row sets the approach (`normal` where none), the first holding target row names the
     target word (`opposite` where none), and a holding `withdraw` row ends the reading and he leaves. A played member's `deciders[person]` is asked between exchanges, through the
     duel's own view (`CombatRoundView`), and what it answers in the sheet's words stands in place of the sheet.
  2. THE ROW RULE (the squad row rule (1)): a front-row member may be struck by anyone; a rear-row member only when the front place of his own file holds no standing member
     (`reachable`), or by a striker whose weapon in hand reaches behind (`troop_types.table.reaches_behind`: the troop file's `duel_key` read in reverse, the class of the arm in
     hand). A target word chooses among reachable members only; a word that finds none falls back to the one opposite, and that to the first reachable member in place order.
  3. THE PAIRINGS FIGHT, in side-interleaved place order, one `duel` round each on a draw keyed by the field's key, the exchange and the pair (A-30: nothing is taken from
     the caller's stream). A pairing whose striker or target has left the grid since it was declared is dropped. Two members each choosing the other fight ONE round between them;
     a member struck by two fights two rounds on one carried state. A member felled or yielded leaves his place, and so does one who withdrew.
THE FIELD ENDS when a side has no standing member, or at the exchange cap. A SIDE IS OUT when none of its members stands: ROUTED if one of them fell or yielded, CONCEDED if one
withdrew (`field_degree` reads `routed or conceded`). Each member is a `PartOutcome`: `share` is his body on the body scale as his last round left it (`health_remaining` over
`health_full`), `routed` felled or yielded, `gave_ground` withdrawn; `broke_first` is his side's first to fall. A refused round (the nested entry's depth-cap `ContestError`) is
left unfought and reported in `unresolved_contacts`, `(exchange, striker, target, refusal)`.

PLACES ARE LABELS (the squad row rule (5), ED-MB-0102): a place `(row, file)` is compared for equality, never measured; nothing here turns one into a position or a distance.

[ASSUMPTION; Jordan to correct] the conditions carry no level in the sheet's row, so each holds at its least reading: `own_wounds` / `opponent_wounds` when that member (the one
opposite, for the second) has taken a wound; `round` from the second exchange; `measure_closed` when the pair's last round ended closed; `front_empty` when nobody stands before
the member; `leader_down` when his side's leader has fallen or yielded. NOT BUILT: the leader's `command` skill as a prior on his members' gates (the round has no input for it); the
approach words are read, validated and decided but the duel round reads no `plans` yet (`fight_round`, personal combat's round entry), so none changes a round."""
from __future__ import annotations

import itertools
from dataclasses import replace
from typing import Any, Optional

from engine.dice_engine import draw as _draw
from engine.season.queries.inputs import (CombatRoundView, DuelRoundInput, DuelRoundOutcome, DuelState, FieldOutcome, FieldReport, PartOutcome, SideOutcome,
                                          SQUAD_ROWS)
from modules.mass_battle.orderofbattle import SQUAD_APPROACHES, SQUAD_RESPONSES, SQUAD_TARGET_WORDS, SQUAD_WITHDRAW
from modules.mass_battle.troop_types import table as _table

__all__ = ['resolve_squad']

_FRONT = SQUAD_ROWS[0]
_STANDING, _FELLED, _YIELDED, _WITHDREW = 'standing', 'felled', 'yielded', 'withdrew'
_FALLEN = (_FELLED, _YIELDED)
#: The per-party tuples of a `PersonalCombatInput`, `claimants` order: a person's half carries himself at index 0, the pair takes index 0 of each half. Where a half holds none, the
#: value is what `combat_input` leaves for a party that gives none (`_FILL`); every other field is filled for both parties or for neither.
_PARTY_FIELDS = ('ends', 'kits', 'scores', 'addends', 'carried', 'attributes', 'traditions', 'techniques', 'axes', 'dispositions', 'mortal', 'decisiveness', 'short')
_FILL = dict(attributes={}, traditions=None, techniques=None, axes=None, dispositions=None)
#: The condition names (`orderofbattle.SQUAD_CONDITIONS`) each have one reading in `_holds`; the names are not copied here.


def _pair(a, b):
    """The pair's `PersonalCombatInput` from the two members' halves (`SquadMember.combat`, each a `combat_input` of the person, himself at index 0 of every per-party tuple)."""
    ha, hb = a.combat, b.combat
    got = {}
    for name in _PARTY_FIELDS:
        va, vb = getattr(ha, name), getattr(hb, name)
        if not va and not vb:
            got[name] = ()
        elif name in _FILL:
            got[name] = (va[0] if va else _FILL[name], vb[0] if vb else _FILL[name])
        elif va and vb:
            got[name] = (va[0], vb[0])
        else:
            raise ValueError(f"squad: {a.person!r} and {b.person!r} are not both given {name!r}")
    return replace(ha, claimants=(a.person, b.person), **got)


def _refusal(inp) -> Optional[dict]:
    """The typed refusal of an input the entry cannot fight, or `None`: a side of nobody (`PARTY-GAP`); a leader who is not a member of his side, a person on both sides or a place
    held twice (`SCALE-GAP`: the formation holds one person to a place)."""
    for side in inp.sides:
        if not side:
            return dict(status="PARTY-GAP", why="a squad field needs at least one member on each side")
    named = [m.person for side in inp.sides for m in side]
    if len(set(named)) != len(named):
        return dict(status="SCALE-GAP", why="a person stands on both sides of a squad field, or twice on one")
    for side, leader in zip(inp.sides, inp.leaders):
        if leader not in [m.person for m in side]:
            return dict(status="PARTY-GAP", why=f"the leader {leader!r} is not a member of his side")
        places = [(m.row, m.file) for m in side]
        if len(set(places)) != len(places):
            return dict(status="SCALE-GAP", why=f"a side of a squad field holds one place twice: {places!r}")
    return None


class _Field:
    """ONE SQUAD FIELD'S FRAME: the people, each one's `DuelState`, status and last wounds, the pairs' round books and the report so far. Built by `resolve_squad` for the length of
    one call and dropped with it; no module attribute holds any of it."""

    def __init__(self, inp, rng, duel, deciders):
        self.inp, self.rng, self.duel, self.deciders = inp, rng, duel, deciders or {}
        self.sides = inp.sides
        self.order = tuple(m for pair in itertools.zip_longest(*self.sides) for m in pair if m is not None)    # interleaved, each side in the host's place order
        self.side_of = {m.person: i for i, side in enumerate(self.sides) for m in side}
        self.member = {m.person: m for m in self.order}
        self.state = {p: DuelState() for p in self.member}
        self.status = {p: _STANDING for p in self.member}
        self.wounds = {p: None for p in self.member}
        self.book = {}
        self.draws, self.unresolved = [], []
        self.broke = [None, None]

    # --- the grid ---------------------------------------------------------------------------------------------------------------------------------------------------
    def standing(self, side: int) -> tuple:
        return tuple(m for m in self.sides[side] if self.status[m.person] == _STANDING)

    def front_held(self, target) -> bool:
        """Whether the front place of `target`'s own file holds a standing member of his side."""
        return any(o.row == _FRONT and o.file == target.file and self.status[o.person] == _STANDING for o in self.sides[self.side_of[target.person]])

    def weapon_in_hand(self, person: str) -> Optional[str]:
        held = self.state[person].form
        kits = self.member[person].combat.kits
        return held if held is not None else (kits[0][0] if kits else None)

    def reachable(self, striker, target) -> bool:
        """THE ROW RULE (the squad row rule (1)): the front row by anyone; the rear row once his file's front place is empty, or by a weapon that reaches behind."""
        if target.row == _FRONT or not self.front_held(target):
            return True
        return _table.reaches_behind(self.weapon_in_hand(striker.person))

    def reach_of(self, striker) -> tuple:
        return tuple(t for t in self.standing(1 - self.side_of[striker.person]) if self.reachable(striker, t))

    def health(self, person: str) -> float:
        w = self.wounds[person]
        return 1.0 if not w else w['health_remaining'] / w['health_full']

    # --- the sheet --------------------------------------------------------------------------------------------------------------------------------------------------
    def opposite(self, m, reach: tuple):
        """The member at the same file across, front place first; failing him the first reachable member in place order; `None` where none is reachable."""
        return next((t for t in reach if t.file == m.file), reach[0] if reach else None)

    def holds(self, condition: str, m, exchange: int, opp) -> bool:
        wounded = lambda p: bool(self.wounds[p]) and self.wounds[p]['wounds'] > 0
        side = self.side_of[m.person]
        if condition == 'own_wounds':
            return wounded(m.person)
        if condition == 'opponent_wounds':
            return opp is not None and wounded(opp.person)
        if condition == 'round':
            return exchange >= 2
        if condition == 'measure_closed':
            return opp is not None and self.book.get(frozenset((m.person, opp.person)), {}).get('closed', False)
        if condition == 'front_empty':
            return m.row == _FRONT or not self.front_held(m)
        if condition == 'leader_down':
            return self.status[self.inp.leaders[side]] in _FALLEN
        raise ValueError(f"squad: condition {condition!r} has no reading")

    def declare(self, m, exchange: int) -> tuple:
        """`(approach, target or None, withdraws)` for one standing member, against the grid as the exchange opens."""
        reach = self.reach_of(m)
        opp = self.opposite(m, reach)
        approach, word, leaves = None, None, False
        for condition, response in m.standing_orders:
            if not self.holds(condition, m, exchange, opp):
                continue
            if response == SQUAD_WITHDRAW:
                leaves = True
                break
            if response in SQUAD_APPROACHES and approach is None:
                approach = response
            elif response in SQUAD_TARGET_WORDS and word is None:
                word = response
        decide = self.deciders.get(m.person)
        if decide is not None and not leaves:
            view = CombatRoundView(round=exchange, claimants=(m.person, opp.person if opp is not None else ""),
                                   wound_state={p: None if self.wounds[p] is None else dict(self.wounds[p]) for p in (m.person, *( [opp.person] if opp is not None else []))})
            said = decide(view)
            if said is not None:
                if said not in SQUAD_RESPONSES:
                    raise ValueError(f"squad: the decider of {m.person!r} answered {said!r}, which is not one of {SQUAD_RESPONSES}")
                leaves = said == SQUAD_WITHDRAW
                if said in SQUAD_APPROACHES:
                    approach = said
                elif said in SQUAD_TARGET_WORDS:
                    word = said
        approach = approach or 'normal'
        if leaves or not reach:
            return approach, None, leaves
        if word == 'weakest':
            target = min(reach, key=lambda t: (self.health(t.person), reach.index(t)))
        elif word == 'leader':
            target = next((t for t in reach if t.person == self.inp.leaders[self.side_of[t.person]]), opp)
        else:
            target = opp
        return approach, target, False

    # --- the exchange -----------------------------------------------------------------------------------------------------------------------------------------------
    def exchange(self, number: int) -> None:
        declared = [(m, *self.declare(m, number)) for m in self.order if self.status[m.person] == _STANDING]
        for m, _approach, _target, leaves in declared:
            if leaves:
                self.status[m.person] = _WITHDREW
        fought = set()
        for m, _approach, target, leaves in declared:
            if leaves or target is None or self.status[m.person] != _STANDING or self.status[target.person] != _STANDING:
                continue
            key = frozenset((m.person, target.person))
            if key in fought:                                  # the two chose each other: one round between them
                continue
            fought.add(key)
            self.round(number, m, target)

    def round(self, number: int, striker, target) -> None:
        book = self.book.setdefault(frozenset((striker.person, target.person)), dict(round=0, closed=False))
        rng = _draw.seeded(_draw.H2(self.rng.key, f"squad|{number}|{striker.person}|{target.person}"))
        out = self.duel(DuelRoundInput(fighters=_pair(striker, target), states=(self.state[striker.person], self.state[target.person]), plans=({}, {}),
                                       round=book['round'] + 1, prev_closed=book['closed']), rng)
        if not isinstance(out, DuelRoundOutcome):
            self.unresolved.append((number, striker.person, target.person, out))
            return
        book.update(round=book['round'] + 1, closed=out.closed)
        for person, st in zip((striker.person, target.person), out.states):
            self.state[person] = st
            self.wounds[person] = out.wounds.get(person) or self.wounds[person]
        self.draws.append((number, None, 'AB'[self.side_of[striker.person]], f"{striker.person}>{target.person}", 'duel', out.ended_by))
        for person, status in ((out.felled, _FELLED), (out.yielded, _YIELDED)):
            if person is not None:
                self.status[person] = status
                if self.broke[self.side_of[person]] is None:
                    self.broke[self.side_of[person]] = person

    # --- the outcome ------------------------------------------------------------------------------------------------------------------------------------------------
    def share(self, person: str, scale: int) -> int:
        w = self.wounds[person]
        return scale if not w else max(0, round(scale * w['health_remaining'] / w['health_full']))

    def outcome(self, exchanges: int, scale: int) -> FieldOutcome:
        sides = []
        for i, side in enumerate(self.sides):
            parts = tuple(PartOutcome(id=m.person, share=self.share(m.person, scale), routed=self.status[m.person] in _FALLEN,
                                      fight_loss=(scale - self.share(m.person, scale)) / scale, gave_ground=self.status[m.person] == _WITHDREW) for m in side)
            gone = not self.standing(i)
            n = len(parts)
            sides.append(SideOutcome(share=(sum(p.share for p in parts) + n // 2) // n, routed=gone and any(p.routed for p in parts),
                                     conceded=gone and any(p.gave_ground for p in parts), parts=parts, broke_first=self.broke[i]))
        ended = 'rout' if any(s.routed for s in sides) else 'concession' if any(s.conceded for s in sides) else 'time'
        return FieldOutcome(ended=ended, ticks=exchanges, attacker=sides[0], defender=sides[1], report=FieldReport(draws=tuple(self.draws)),
                            unresolved_contacts=tuple(self.unresolved))


def resolve_squad(inp: Any, rng: Any, *, duel: Any, deciders: Optional[dict] = None):
    """THE SQUAD'S ENTRY (B30.05; composition row `mass_battle.resolve_squad`): `(inp: SquadInput, rng, *, duel, deciders=None) -> FieldOutcome`, or the typed refusal dict of
    `_refusal`. `duel` is `(DuelRoundInput, rng) -> DuelRoundOutcome` as the host adapter's `nested_entry` hands it (the depth cap's typed refusal comes back from it unfought);
    `deciders` is `{person id: decide(CombatRoundView) -> a response word of the sheet or None}`, asked between exchanges and drawing nothing. `rng` is read for its key alone:
    every round takes a draw keyed from it, so the caller's stream is not advanced and nothing here draws from the cell engine."""
    refused = _refusal(inp)
    if refused is not None:
        return refused
    cap = _table.deployment()['field_exchanges']['value']
    frame = _Field(inp, rng, duel, deciders)
    ran = 0
    for number in range(1, cap + 1):
        if not frame.standing(0) or not frame.standing(1):
            break
        frame.exchange(number)
        ran = number
    return frame.outcome(ran, inp.condition_scale)
