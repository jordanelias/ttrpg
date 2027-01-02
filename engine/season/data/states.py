"""THE LIST OF STATES, loaded (`states.yaml`, whose head says what a row is): the one owner of what the game tracks and of each line's value. Read by `data/fixtures.py`, whose settings take their numbers from
here, and by `queries/states_q.py`, which reads the figures."""
from __future__ import annotations

from typing import NamedTuple, Optional

from ..gaps import Unspecified
from . import files
from .rosters import load_yaml, require_member

LEVELS = ("realm", "war", "house", "town", "store", "building", "court", "post", "army", "person")


class Figure(NamedTuple):
    """One row of `states.yaml: figures`; a line that is a share is a pair."""
    level: str
    measures: str
    lines: dict
    side: str
    feeds: str
    then: str


def read_figures(text: str) -> dict:
    out = {}
    for name, row in load_yaml(text)["figures"].items():
        fig = Figure(**{**row, "lines": {k: tuple(v) if isinstance(v, list) else v for k, v in row["lines"].items()}})
        if fig.level not in LEVELS or fig.side not in ("up", "down"):
            raise Unspecified(f"states.yaml figure {name!r} has level {fig.level!r} and side {fig.side!r}", "states.yaml -- figures", needs=f"a level of {LEVELS} and a side of up or down",
                              law="ED-WR-0132 -- one list, and a row nothing can read is no state")
        out[name] = fig
    return out


FIGURES = read_figures(files.STATES_YAML.read_text())


class TroubleKind(NamedTuple):
    """One row of `states.yaml: troubles`; the comment above them says what each field means."""
    deck: str
    card: Optional[str]
    clock: "int | str | None"
    line: dict
    says: Optional[str] = None
    private: bool = False


def read_troubles(text: str) -> dict:
    """`{kind of trouble: TroubleKind}` in the file's order. A row naming no deck of the file's, or a field the class has not, is refused."""
    held = load_yaml(text)
    out = {k: TroubleKind(**row) for k, row in held["troubles"].items()}
    for k, row in out.items():
        require_member(row.deck, held["decks"], f"trouble kind {k!r} is of deck {row.deck!r}", "strife decks S1", law="states.yaml -- decks")
    return out


TROUBLE_KINDS = read_troubles(files.STATES_YAML.read_text())


def state_line(figure: str, name: str):
    """The value of one line. Called with two literal names, so `tools/export_sim_params.py` can read the same value from the same file."""
    return FIGURES[figure].lines[name]
