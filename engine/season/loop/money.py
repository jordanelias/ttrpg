"""v19 MONEY: a season's coin. A purse is the `coin` store of a place: a town's on its own rung, a ruling house's on the widest rung one of its seats sits at (`house_rung`). Nobody carries coin.

In order, each season, off what the larder draw gave: a town earns for each unit its people ate (`coin_per_mille_eaten`); the Church takes a tithe of that in proportion to the townspeople who hold its
creed (`tithe_per_mille`), none from a town whose lord refuses the Church (v19 PARISH, `world_q.tithe_withheld`); the house that governs the town takes its share of the rest (`lord_share_per_mille`) and the town keeps what is left; a town pays one coin a unit, as far as its purse goes, for
food that walked to it from another place; and each army's house pays its keep (`keep_per_hundred` coins a hundred men), a house that governs no town being kept by the house its commander is
sworn to. Men the purse does not cover are named in an `army.unpaid` Event; unpaid a second season running, their unit is gone from the army and its men are home. No debt is kept. [ASSUMPTION; medium; Jordan to correct.]

A NAMED DEPARTURE: `04` F.18 says a payment at MATTER would be a fourth clock and its repair is a verb. The coordinator's MONEY ruling (2026-12-29) has earnings, rent and keep move with the season and no act, so they do.
"""
from __future__ import annotations

from ..data.requires import ARMY_STATE_STEMS, Observation
from ..data.rosters import FACTION_BY_PROP, FACTION_CREED, RUNG_KINDS, church_faction, faction_prop_id
from ..queries import world_q
from ..state.carriers import Event
from ..state.ids import H, ROOT
from .keeping import share as kept_share

# [JUSTIFIED: engine/season/hole_register.yaml H-553 -- a unit, not a game value: the denominator of "per-mille", in which rates such as `rosters.yaml: store_spoil` and this module's shares are stated]
PER_MILLE = 1000
COIN = "coin"
#: A kind of its own, not `stores.changed`: hunger's causes are read off that kind's last write at a place, and coin fed nobody.
PURSE_CHANGED = "purse.changed"


def lord_share(w, town: str) -> int:
    """THE GOVERNING HOUSE'S SHARE, PER MILLE, OF WHAT `town` EARNS AFTER THE TITHE: the one reader, so that a later landing can vary it by town (ED-IN-0623)."""
    return w.fixtures.get("lord_share_per_mille")


def house_rung(w, faction: str):
    """THE RUNG A HOUSE KEEPS ITS PURSE AT: the widest one a seat of its own sits at (ties by id); `None` for a house with no seat that has a place."""
    seats = [o.rung for o in w.offices.values() if o.rung in w.rungs and o.faction and faction_prop_id(o.faction) == faction]      # the seat's own house, held or vacant: a death moves no purse
    return max(seats, key=lambda r: (RUNG_KINDS.index(w.rungs[r].kind), r), default=None)


def ruling_houses(w) -> set:
    """THE HOUSES THAT GOVERN A TOWN."""
    return {world_q.holder_faction_of(w, t) for t, r in w.rungs.items() if r.kind == world_q.HUNGER_KIND} - {None}


def payer_of(w, commander, faction: str, ruling: set) -> str:
    """WHOSE PURSE KEEPS AN ARMY OF `faction`: its own where the house governs a town (`ruling`); a house that governs none (the Löwenritter) is kept by the house whose office its commander is
    sworn to (a live oath, `Tenure.sworn`), and by itself once the oath is broken."""
    if faction in ruling:
        return faction
    person = w.persons.get(commander)
    for t in (person.tenures if person is not None else ()):
        if t.live and t.sworn and t.object in w.offices and w.offices[t.object].faction:      # the office's own house: a vacant seat still keeps them
            return faction_prop_id(w.offices[t.object].faction)
    return faction


def _armies_owed(w, houses: dict):
    """`(Record, its army as read, the rung its keep is paid from or None, coin owed)` for each army, in id order."""
    keep, ruling = w.fixtures.get("keep_per_hundred"), ruling_houses(w)
    for rec, read in world_q._armies(w):
        holder = world_q.hold_force(w, rec.id)
        payer = _purse_rung(w, houses, payer_of(w, holder.subject if holder else None, read["faction"], ruling))
        yield rec, read, payer, world_q.army_men(read) * keep // 100


def _purse_rung(w, houses: dict, faction: str):
    if faction not in houses:
        houses[faction] = house_rung(w, faction)
    return houses[faction]


def units_of(record: dict) -> list:
    """`(unit name, men)` in the record's order, the unassigned men last; the absent are still the army's (`by_type`'s reading)."""
    rows = [(u["name"], sum(n for _c, n in u["assigned"]) + sum(e[2] for e in u.get("absent", ()))) for u in record["units"]]
    waiting = sum(n for _c, _t, n in record["trained"])
    return rows + ([(world_q.UNASSIGNED, waiting)] if waiting else [])


def earnings(w, sub) -> tuple:
    """`(earned {town: coin}, walked {(town, source rung): units})` off the larder draw's rows: every unit a town's people ate, and every unit that came to it from outside it."""
    per, ate, walked = w.fixtures.get("coin_per_mille_eaten"), {}, {}
    for row in sub.draw.rows:
        town = world_q.settlement_at(w, row.home) if row.home in w.rungs else None
        if town is None:
            continue
        for _kind, _want, take, _src, parts in row.cells:
            ate[town] = ate.get(town, 0) + take
            for rung, units in parts:
                if rung in w.rungs and world_q.settlement_at(w, rung) != town:
                    walked[town, rung] = walked.get((town, rung), 0) + units
    return {town: units * per // PER_MILLE for town, units in ate.items()}, walked


def opening_purses(w) -> None:
    """THE HOUSES' PURSES AS THE WORLD IS MADE: `opening_keep_seasons` of the keep of the armies each pays (`boot/realm.py`)."""
    owed: dict = {}
    for _rec, _read, rung, coin in _armies_owed(w, {}):
        if rung is not None:
            owed[rung] = owed.get(rung, 0) + coin
    for rung, coin in owed.items():
        total = coin * w.fixtures.get("opening_keep_seasons")
        if total:
            w.rungs[rung].stores = {**(w.rungs[rung].stores or {}), COIN: total}


def money(w, token, sub, kept: dict) -> list:
    """One season's coin, written once a purse through the `stores` write; then each army's keep. Returns the `army.unpaid` Events."""
    earned, walked = earnings(w, sub)
    purse: dict = {}                      # rung -> coin as this season leaves it

    def held(rung):
        return purse.setdefault(rung, (w.rungs[rung].stores or {}).get(COIN, 0))

    def pay(rung, coin):
        purse[rung] = held(rung) + coin

    church = church_faction()
    houses: dict = {}
    chapter = _purse_rung(w, houses, church) if church else None
    creed = max(FACTION_CREED["poles"].get(FACTION_BY_PROP.get(church), {}).items(), key=lambda kv: kv[1], default=(None, 0))[0]

    withheld = world_q.tithe_withheld(w) if chapter else frozenset()
    for town in sorted(earned):
        coin = earned[town]
        share = world_q.creed_shares(w, town).get(creed, 0) if chapter else 0
        tithe = int(coin * share * w.fixtures.get("tithe_per_mille")) // PER_MILLE
        house = world_q.holder_faction_of(w, town)
        lord = _purse_rung(w, houses, house) if house else None
        rent = (coin - tithe) * lord_share(w, town) // PER_MILLE if lord else 0
        if any(world_q.holds_town_or_land(w, x, town) for x in withheld):
            tithe = 0      # v19 PARISH: its lord refuses the Church: the town keeps the tithe's coin, and the house's share is what it was
        if tithe:
            pay(chapter, tithe)
        if rent:
            pay(lord, rent * kept_share(w, kept, town, "dues") // 100)      # ED-FA-0158: under a poor lord some of it is lost on the way, and nobody has it
        pay(town, coin - tithe - rent)
    price = w.fixtures.get("coin_per_unit_walked")
    selling = w.fixtures.get("coin_per_mille_eaten") > 0      # the control, where no town earns, pays for nothing either
    for town, source in sorted(walked):
        seller = world_q.settlement_at(w, source)
        if seller is None:                                    # out of a lord's store: the lord of that ground is paid
            house = world_q.holder_faction_of(w, source)
            seller = _purse_rung(w, houses, house) if house else None
        if seller is None or seller == town:
            continue
        paid = min(held(town), walked[town, source] * price) if selling else 0
        if paid:
            pay(town, -paid)
            pay(seller, paid)
    armies = []
    for rec, read, payer, owed in _armies_owed(w, houses):
        paid = min(owed, held(payer)) if payer else 0
        if paid:
            pay(payer, -paid)
        armies.append((rec, read, owed, paid))
    for rung in sorted(purse):
        if purse[rung] == (w.rungs[rung].stores or {}).get(COIN, 0):
            continue
        prior = w.last_emission_of(PURSE_CHANGED, rung)
        w.write("stores", token, lambda rung=rung: w.rungs[rung].stores.update({COIN: purse[rung]}),
                record_kind="Rung", fieldname="stores", driver="Event",
                emits=PURSE_CHANGED, subject=rung, causes=[prior] if prior else [ROOT])
    return [ev for army in armies if (ev := _keep(w, *army, w.fixtures.get("keep_per_hundred"))) is not None]


def _keep(w, rec, read: dict, owed: int, paid: int, keep: int):
    """NAME WHO WAS NOT PAID. Units are paid in the record's order as far as the coin reaches. The `army.unpaid` Event names each unit left and how many seasons running it has gone unpaid;
    at `unpaid_seasons_to_leave` the army is read without it, its men gone home (`world_q.army_read`; the Record itself is written only by a person's act), and a unit later made under its name
    counts afresh. The news is the commander's. Returns the Event, or `None` where all were paid."""
    if paid >= owed:
        return None
    before, leave = world_q.unpaid_seasons(w, rec.id, w.tick - 1), w.fixtures.get("unpaid_seasons_to_leave")
    named, gone, reach, covered = [], [], 0, paid * 100 // keep
    for name, men in units_of(read):
        reach += men
        if men and reach > covered:
            prior = before.get(name, 0)
            seasons = 1 if prior >= leave else prior + 1
            named.append(Observation(rec.id, f"{world_q.UNPAID_STEM}{name}", seasons))
            if seasons >= leave:
                gone.append(name)
    if not named:
        return None
    holder = world_q.hold_force(w, rec.id)
    commander = holder.subject if holder else None
    if gone and commander:      # and what the army is once they have left, so he does not choose on the muster he last read
        state = world_q.army_state(w, rec.id, commander, world_q.without_units(read, gone))
        named += [Observation(rec.id, f"{stem}:{commander}", state[stem]) for stem in ARMY_STATE_STEMS]
    last = next((e.id for e in (w.log[i] for i in range(len(w.log) - 1, -1, -1)) if (act := world_q.causing_act(w, e)) is not None and act.actor == commander), ROOT)      # his own last deed: the Event is his to hear
    ev = Event(id=H(w.world_seed, w.tick, rec.id, world_q.ARMY_UNPAID), kind=world_q.ARMY_UNPAID, changes=[], causes=[last], emitted_at=w.tick, observed=tuple(named))
    w.log.append(ev)
    return ev
