"""`harness.record_page` -- WHAT THE TWO PAGES OF THE RECORD SHARE (the Chronicle): a world played with nobody at the seat, and a page with its data packed in it. Read by `whole_view` and `known`."""
from __future__ import annotations

import base64
import gzip
import json
from pathlib import Path
from typing import Optional

from ..boot.realm import build_realm
from . import storybar as SB

DATA_MARK = "__DATA__"


def page(data: dict, shown_by: Path) -> str:
    """The page `shown_by` with `data` packed in it, which the page unpacks as it opens: a record says the same names and reasons thousands of times over, so packed it is about a sixth of the size."""
    packed = gzip.compress(json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=str).encode(), mtime=0)
    return shown_by.read_text(encoding="utf-8").replace(DATA_MARK, base64.b64encode(packed).decode())


def played(seed: int, seasons: int, cap: Optional[int] = None) -> tuple:
    """A world played with nobody at the seat, and `{person id: name}` of everyone it held at any season's close."""
    w, names = build_realm(seed, cap), {}

    def seen(world, *_):
        names.update({pid: p.name for pid, p in world.persons.items() if p.name})
    seen(w)
    SB.drive(seed, seasons, "off", on_season=seen, world=w)
    return w, names
