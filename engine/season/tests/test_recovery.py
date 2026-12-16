"""R04.c2d B37p.04 / B37p.05 (CP-T10-04): the wounded mend. `tend` heals a SHARE of the headroom to the person's own ceiling; the bodies pass mends a named person
a `recovery_step` a season, to his ceiling and no further. Each is asked of the real fold and the real MATTER barrier."""
from __future__ import annotations

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from .test_cp_t03_07_body_ceiling import _tended


@pytest.mark.flat_fold
def test_tend_heals_a_share_of_the_headroom_to_the_ceiling_never_past_it():
    assert _tended(DEFAULT_FIXTURES.get("condition_scale")).body == 625           # 250 + 0.5 x 750
    marked = _tended(799)
    assert marked.body == 524 and marked.body < 799, "a marked man is healed a share of HIS headroom (250 + 0.5 x 549), not toward `condition_scale`"
