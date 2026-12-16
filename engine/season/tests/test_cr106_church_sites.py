"""CR-106 (a)-(d), B11F1.01: the Church's buildings are three site kinds, an owner table (`rosters.yaml: site_owner`), ONE owner of
ownership (`faction_q.owner_of`) and an optional `site:` key on a venue row. This file asks of the real data and the real query what a
planted Site reads, never of a design document.

(1) a planted `worship` Site on a rung another faction holds reads the Church; null the cell and it reads the rung's holder.
(2) rename every kind and faction consistently, `site_owner`'s cells included: the readings are the same (no name is branched on).
(4) no venue row carries `site:`, so the realm mints none of the three kinds and its hash is the hash of a build with the key
    absent; a row that DOES carry `site:` mints the Site (the control that the minting step is live).
(3) is B11F1.02's.
"""

from __future__ import annotations

import inspect

from ..boot import realm as boot_realm
from ..boot.realm import VENUES, build_realm
from ..data import rosters as R
from ..harness import probes as P
from ..queries import faction_q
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


def _with_site_on_a_row(monkeypatch):
    real = boot_realm._load

    def load(rel):
        doc = real(rel)
        if rel == VENUES:
            doc = {**doc, "buildings": {k: [dict(b) for b in v] for k, v in doc["buildings"].items()}}
            for b in doc["buildings"]["Cathedral-City"]:
                if b["slug"] == "cathedral":
                    b["site"] = {"kind": "worship", "condition": 1000}
        return doc
    monkeypatch.setattr(boot_realm, "_load", load)


def test_cr106_4_no_row_carrying_site_mints_none_and_a_row_that_does_mints_it(monkeypatch):
    base = build_realm(0)
    assert not any(s.kind in CHURCH_KINDS for s in base.sites.values())
    h0 = base.content_hash()
    _with_site_on_a_row(monkeypatch)
    w = build_realm(0)
    minted = [s for s in w.sites.values() if s.kind in CHURCH_KINDS]
    assert len(minted) == 1 and minted[0].condition == 1000 and minted[0].id.endswith("_cathedral_worship")
    assert w.content_hash() != h0                                    # the control: the hash CAN move, so equality above is a reading
    assert faction_q.owner_of(w, minted[0]) == CHURCH
