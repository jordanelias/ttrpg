"""CR-106 (a)-(d), B11F1.01: the Church's buildings are three site kinds, an owner table (`rosters.yaml: site_owner`), ONE owner of
ownership (`faction_q.owner_of`) and an optional `site:` key on a venue row. This file asks of the real data and the real query what a
planted Site reads, never of a design document.

(1) a planted `worship` Site on a rung another faction holds reads the Church; null the cell and it reads the rung's holder.
(2) rename every kind and faction consistently, `site_owner`'s cells included: the readings are the same (no name is branched on).
(4) a realm built with no `site:` key on any venue row mints none of the three kinds; a row that DOES carry it mints the Site, and the
    shipped rows (B11F1.02) mint theirs and move the hash (the control that the minting step is live).
(3) (B11F1.02): the shipped `venues.yaml` places the Church's buildings, counted by reading it and never by a literal.
"""

from __future__ import annotations

import collections
import inspect

from ..boot import realm as boot_realm
from ..boot.realm import VENUES, build_realm
from ..data import rosters as R
from ..data.geography import geography
from ..harness import probes as P
from ..queries import faction_q, world_q
from ..state.carriers import Site, Tenure

CHURCH_KINDS = ("worship", "templar_quarters", "school")
CHURCH = R.faction_prop_id("Church of Solmund")
OTHER = R.faction_prop_id("Valorsmark")


def _world_held_by_other():
    """`probes.tiny_world`: `S` (settlement) holds `Hh`. `p_other` holds `S` and commits to Valorsmark, so `holder_faction_of(S)` is Valorsmark."""
    w = P.tiny_world()
    w.add_tenure(Tenure("t_h", "p_other", "S", "hold", since=0))
    w.add_tenure(Tenure("t_c", "p_other", OTHER, "commit", since=0))
    return w


def test_cr106_1_a_church_kind_reads_the_table_and_a_null_cell_reads_the_rung(monkeypatch):
    w = _world_held_by_other()
    assert set(CHURCH_KINDS) <= set(R.roster("site_kinds"))
    for kind in CHURCH_KINDS:
        s = Site(f"s_{kind}", "S", kind, condition=500)
        assert faction_q.owner_of(w, s) == CHURCH
    # an ordinary kind is owned through the rung
    assert faction_q.owner_of(w, Site("s_h", "S", "harbour", condition=500)) == OTHER
    # the null variant: the same kind, its cell null, reads the rung's holder (the table is the only thing that decided it)
    monkeypatch.setitem(R.SITE_OWNER, "worship", None)
    assert faction_q.owner_of(w, Site("s_w", "S", "worship", condition=500)) == OTHER


def test_cr106_2_renaming_every_id_and_name_consistently_changes_no_reading(monkeypatch):
    w = _world_held_by_other()
    src = inspect.getsource(faction_q.owner_of)
    assert "Church" not in src and "worship" not in src            # the exception is data on the kind row, not a branch in code
    rename = {k: f"zz_{k}" for k in R.SITE_OWNER}
    renamed = {rename[k]: ("fac_zz_church" if v == CHURCH else v) for k, v in R.SITE_OWNER.items()}
    monkeypatch.setattr(R, "SITE_OWNER", renamed)
    monkeypatch.setattr(faction_q, "SITE_OWNER", renamed)
    assert faction_q.owner_of(w, Site("s", "S", "zz_worship", condition=500)) == "fac_zz_church"
    assert faction_q.owner_of(w, Site("s2", "S", "zz_harbour", condition=500)) == OTHER


def _venues_with(monkeypatch, keep_site):
    """`venues.yaml` as loaded, every row's `site:` dropped, and the cathedral row of Cathedral-City planted with one when `keep_site`."""
    real = boot_realm._load

    def load(rel):
        doc = real(rel)
        if rel == VENUES:
            doc = {**doc, "buildings": {k: [{x: y for x, y in b.items() if x != "site"} for b in v] for k, v in doc["buildings"].items()}}
            if keep_site:
                for b in doc["buildings"]["Cathedral-City"]:
                    if b["slug"] == "cathedral":
                        b["site"] = {"kind": "worship", "condition": 1000}
        return doc
    monkeypatch.setattr(boot_realm, "_load", load)
    merged = boot_realm.venues

    def venues():                                   # the fragments' settlement rows lose their `site:` too
        doc = merged()
        return {**doc, "settlements": {s: {**blk, "buildings": [{x: y for x, y in b.items() if x != "site"} for b in blk.get("buildings", [])]}
                                       for s, blk in doc.get("settlements", {}).items()}}
    monkeypatch.setattr(boot_realm, "venues", venues)


def test_cr106_4_a_realm_without_the_key_mints_none_and_a_row_that_carries_it_mints_the_site(monkeypatch):
    shipped = build_realm(0)
    assert any(s.kind in CHURCH_KINDS for s in shipped.sites.values())
    _venues_with(monkeypatch, keep_site=False)
    base = build_realm(0)
    assert not any(s.kind in CHURCH_KINDS for s in base.sites.values())
    h0 = base.content_hash()
    assert shipped.content_hash() != h0                              # the shipped rows move the hash: the equality below is a reading
    _venues_with(monkeypatch, keep_site=True)
    w = build_realm(0)
    minted = [s for s in w.sites.values() if s.kind in CHURCH_KINDS]
    assert len(minted) == 1 and minted[0].condition == 1000 and minted[0].id.endswith("_cathedral_worship")
    assert w.content_hash() != h0
    assert faction_q.owner_of(w, minted[0]) == CHURCH


def test_cr106_3_every_settlement_with_a_worship_row_holds_a_worship_site_and_every_territory_holds_a_church_site():
    """The expected counts are read off `venues.yaml` (the rows carrying `site:` x the settlements of their type), never a literal."""
    venues = boot_realm._load(VENUES)
    w = build_realm(0)
    per_type = collections.Counter(d["type"] for d in geography()["settlements"].values())
    want = collections.Counter()
    for stype, rows in venues["buildings"].items():
        for b in rows:
            if "site" in b:
                want[b["site"]["kind"]] += per_type[stype]
    for block in boot_realm.venues().get("settlements", {}).values():          # and one for each Church row a settlement's own block carries
        for b in block.get("buildings", []):
            if "site" in b and b["site"]["kind"] in CHURCH_KINDS:
                want[b["site"]["kind"]] += 1
    got = collections.Counter(s.kind for s in w.sites.values() if s.kind in CHURCH_KINDS)
    assert want["worship"] > 0 and got == want                       # the count is the rows', and the rows place something
    assert all(faction_q.owner_of(w, s) == CHURCH for s in w.sites.values() if s.kind in CHURCH_KINDS)
    # coverage: every territory under the realm that holds a settlement holds at least one Church-owned Site
    realm = next(r for r, g in w.rungs.items() if g.kind == "realm")
    under = world_q.descendants(w, realm)
    ruins = {boot_realm.settlement_rung_id(sid) for sid, d in geography()["settlements"].items() if d.get("unpeopled")}     # MAP-1
    settled = {t for t in (world_q.enclosing_territory(w, r) for r, g in w.rungs.items() if g.kind == "settlement" and r not in ruins) if t in under}
    with_site = {world_q.enclosing_territory(w, w.rungs[s.rung].id) for s in w.sites.values() if s.kind in CHURCH_KINDS}
    assert settled and not (settled - with_site)
    # the Church's seat holds the one highest worship Site, and a village chapel sits below a town church
    worship = [s for s in w.sites.values() if s.kind == "worship"]
    top = max(s.condition for s in worship)
    assert [s.rung for s in worship if s.condition == top and s.rung] and \
        {world_q.enclosing_territory(w, s.rung) for s in worship if s.condition == top} == {world_q.enclosing_territory(w, boot_realm.settlement_rung_id(venues["seats"]["Church"]))}
    by_type = {t: {b["site"]["condition"] for b in rows if "site" in b and b["site"]["kind"] == "worship"} for t, rows in venues["buildings"].items()}
    assert max(by_type["Village"]) < min(by_type["Town"]) < max(by_type["Cathedral-City"])
