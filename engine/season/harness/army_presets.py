"""The harness's name for the preset installer, which is game code: `boot/army_presets.py` (`build_realm` runs it, and `boot/` imports no instrument)."""
from ..boot.army_presets import _commander, _fold, install, plan_for

__all__ = ["install", "plan_for"]
