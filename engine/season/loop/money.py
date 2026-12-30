"""v19 MONEY: a season's coin. A purse is the `coin` store of a place: a town's on its own rung, a ruling house's on the widest rung one of its seats sits at (`house_rung`). Nobody carries coin.

In order, each season, off what the larder draw gave: a town earns for each unit its people ate (`coin_per_unit_eaten`); the Church takes a tithe of that in proportion to the townspeople who hold its
creed (`tithe_per_mille`); the house that governs the town takes its share of the rest (`lord_share_per_mille`) and the town keeps what is left; a town pays one coin a unit, as far as its purse goes, for
food that walked to it from another place; and each army's house pays its keep (`keep_per_hundred` coins a hundred men), a commander sworn to another house's office being paid by that house. Men the
purse does not cover are named to their commander; unpaid a second season running, their unit is disbanded and its men go home. No debt is kept. [ASSUMPTION; medium; Jordan to correct.]
"""
from __future__ import annotations

from engine.substrate import composition

from ..data.requires import Observation
from ..data.rosters import RUNG_KINDS, church_faction, roster
from ..queries import world_q
from ..queries.inputs import ArmyCommand

COIN = "coin"
ARMY_UNPAID = "army.unpaid"
#: The unit name the trained men no unit holds are counted under.
UNASSIGNED = "unassigned"


def house_rung(w, faction: str):
    """THE RUNG A HOUSE KEEPS ITS PURSE AT: the widest one a seat held by one of its members sits at (ties by id); `None` for a house that holds no seat with a place."""
    seats = [o.rung for o in w.offices.values() if o.rung in w.rungs
             and any(t.live and world_q.faction_holding(w, t.subject) == faction for t in world_q.edges_to(w, "hold", o.id))]
    return max(seats, key=lambda r: (RUNG_KINDS.index(w.rungs[r].kind), r), default=None)


def payer_of(w, commander, faction: str) -> str:
    """WHOSE PURSE KEEPS AN ARMY OF `faction`: its own where the house governs a town; a house that governs none (the Löwenritter) is kept by the house whose office its commander is sworn to
    (a live `oblige`), and by itself once the oath is broken."""
    if any(world_q.holder_faction_of(w, t) == faction for t, r in w.rungs.items() if r.kind == world_q.HUNGER_KIND):
        return faction
    person = w.persons.get(commander)
    for t in (person.tenures if person is not None else ()):
        if t.live and t.kind == "oblige" and t.object in w.offices:
            for held in world_q.edges_to(w, "hold", t.object):
                other = world_q.faction_holding(w, held.subject)
                if other is not None:
                    return other
    return faction


def units_of(record: dict) -> list:
    """`(unit name, men)` in the record's order, the unassigned men last; the absent are still the army's (`by_type`'s reading)."""
    rows = [(u["name"], sum(n for _c, n in u["assigned"]) + sum(e[2] for e in u.get("absent", ()))) for u in record["units"]]
    waiting = sum(n for _c, _t, n in record["trained"])
    return rows + ([(UNASSIGNED, waiting)] if waiting else [])


def earnings(w, sub) -> tuple:
    """`(earned {town: coin}, walked {(town, source rung): units})` off the larder draw's rows: every unit a town's people ate, and every unit that came to it from outside it."""
    per, earned, walked = w.fixtures.get("coin_per_unit_eaten"), {}, {}
    for row in sub.draw.rows:
        town = world_q.settlement_at(w, row.home) if row.home in w.rungs else None
        if town is None:
            continue
        for _kind, _want, take, _src, parts in row.cells:
            earned[town] = earned.get(town, 0) + take * per
            for rung, units in parts:
                if rung in w.rungs and world_q.settlement_at(w, rung) != town:
                    walked[town, rung] = walked.get((town, rung), 0) + units
    return earned, walked


def opening_purses(w) -> None:
    """THE HOUSES' PURSES AS THE WORLD IS MADE: `opening_keep_seasons` of the keep of the armies each pays (`boot/realm.py`)."""
    keep, seasons = w.fixtures.get("keep_per_hundred"), w.fixtures.get("opening_keep_seasons")
    owed: dict = {}
    for rid, rec in sorted(w.records.items()):
        if rec.kind != "army" or not isinstance(rec.subject_matter, dict):
            continue
        base = world_q.army_read(w, rec)[0]
        holder = world_q.hold_force(w, rid)
        rung = house_rung(w, payer_of(w, holder.subject if holder else None, base["faction"]))
        if rung is not None:
            owed[rung] = owed.get(rung, 0) + sum(n for _u, n in units_of(base)) * keep // 100
    for rung, coin in owed.items():
        if coin * seasons:
            w.rungs[rung].stores = {**(w.rungs[rung].stores or {}), COIN: coin * seasons}


def money(w, token, sub) -> None:
    """One season's coin, written once a purse through the `stores` write; then each army's keep, and what is not paid."""
    earned, walked = earnings(w, sub)
    purse: dict = {}                      # rung -> coin as this season leaves it

    def held(rung):
        return purse.setdefault(rung, (w.rungs[rung].stores or {}).get(COIN, 0))

    def pay(rung, coin):
        purse[rung] = held(rung) + coin

    church = church_faction()
    chapter = house_rung(w, church) if church else None
    (creed,) = roster("church_creed")
    houses: dict = {}

    def purse_of(faction):
        if faction not in houses:
            houses[faction] = house_rung(w, faction)
        return houses[faction]

    for town in sorted(earned):
        coin = earned[town]
        share = world_q.creed_shares(w, town).get(creed, 0) if chapter else 0
        tithe = int(coin * share * w.fixtures.get("tithe_per_mille")) // 1000
        house = world_q.holder_faction_of(w, town)
        lord = purse_of(house) if house else None
        rent = (coin - tithe) * w.fixtures.get("lord_share_per_mille") // 1000 if lord else 0
        if tithe:
            pay(chapter, tithe)
        if rent:
            pay(lord, rent)
        pay(town, coin - tithe - rent)
    per = w.fixtures.get("coin_per_unit_eaten")
    for town, source in sorted(walked):
        seller = world_q.settlement_at(w, source)
        if seller is None:                                    # out of a lord's store: the lord of that ground is paid
            house = world_q.holder_faction_of(w, source)
            seller = purse_of(house) if house else None
        if seller is None or seller == town:
            continue
        paid = min(held(town), walked[town, source] * min(per, 1))      # one coin a unit
        if paid:
            pay(town, -paid)
            pay(seller, paid)
    keep = w.fixtures.get("keep_per_hundred")
    armies = []
    for rid in sorted(w.records):
        rec = w.records[rid]
        if rec.kind != "army" or not isinstance(rec.subject_matter, dict):
            continue
        base = world_q.army_read(w, rec)[0]
        holder = world_q.hold_force(w, rid)
        payer = purse_of(payer_of(w, holder.subject if holder else None, base["faction"]))
        units = units_of(base)
        owed = sum(n for _u, n in units) * keep // 100
        paid = min(owed, held(payer)) if payer else 0
        if payer and paid:
            pay(payer, -paid)
        armies.append((rec, base, units, owed, paid))
    for rung in sorted(purse):
        if purse[rung] == (w.rungs[rung].stores or {}).get(COIN, 0):
            continue
        prior = w.last_emission_of("stores.changed", rung)
        w.write("stores", token, lambda rung=rung: w.rungs[rung].stores.update({COIN: purse[rung]}),
                record_kind="Rung", fieldname="stores", driver="Event",
                emits="stores.changed", subject=rung, causes=[prior] if prior else [world_q.ROOT])
    for rec, base, units, owed, paid in armies:
        _keep(w, token, rec, base, units, owed, paid, keep)


def _keep(w, token, rec, base: dict, units: list, owed: int, paid: int, keep: int) -> None:
    """NAME WHO WAS NOT PAID, AND SEND HOME WHO WAS NOT PAID TWICE RUNNING. Units are paid in the record's order as far as the coin reaches; the record holds how many seasons running each unit has
    gone unpaid (`unpaid`), written only when that changes."""
    before = base.get("unpaid", {})
    after, reach, covered = {}, 0, (paid * 100) // keep if keep else 0
    for name, men in units:
        reach += men
        if paid < owed and men and reach > covered + 99 // max(1, keep):
            after[name] = before.get(name, 0) + 1
    gone = tuple(name for name, seasons in after.items() if seasons >= 2)
    if not after and not before:
        return
    army = composition.require(world_q.ARMY)
    new = base
    for name in gone:
        if name != UNASSIGNED:
            new = army(ArmyCommand(new, "disband", {"name": name}))
    if gone:                                              # the men of a disbanded unit, and the unassigned, go home
        kept = {(c, t): n for c, t, n in base["trained"]} if UNASSIGNED not in gone else {}
        for cohort, kind, n in new["trained"]:
            home = n - kept.get((cohort, kind), 0)
            if home > 0:
                new = army(ArmyCommand(new, "discharge", {"cohort": cohort, "troop_type": kind, "count": home}))
    new = {**new, "unpaid": {name: seasons for name, seasons in after.items() if name not in gone}}
    if new == rec.subject_matter:
        return
    observed = tuple(Observation(rec.id, f"unpaid:{name}", seasons) for name, seasons in after.items())
    prior = w.last_emission_of(ARMY_UNPAID, rec.id)
    w.write("subject_matter", token, lambda: setattr(rec, "subject_matter", new),
            record_kind="Record", fieldname="subject_matter", driver="Event",
            emits=ARMY_UNPAID, subject=rec.id, causes=[prior] if prior else [world_q.ROOT], observed=observed)
