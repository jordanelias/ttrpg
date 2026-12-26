#!/bin/bash
# Rebuild the trial folders outside the repository: setup.sh <new empty folder>
# main/ = 303638db; held/ = claude/mb-standing at 2ae70355; rule/ = held + the rule patch; order/ = main + the army-order patch.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(git -C "$HERE" rev-parse --show-toplevel); W=$(mkdir -p "$1" && cd "$1" && pwd)
MAIN=303638db; HELD=2ae70355e5360aef0e1812ccef165d57ec0d6b20
git -C "$REPO" cat-file -e $HELD 2>/dev/null || git -C "$REPO" fetch -q origin claude/mb-standing
take(){ mkdir -p "$W/$2"; git -C "$REPO" archive $1 | tar x -C "$W/$2"; }
take $MAIN main; take $MAIN order; take $HELD held; take $HELD rule
(cd "$W/rule" && patch -s -p1 < "$HERE/patches/rule_on_mb-standing_2ae70355.patch")
(cd "$W/order" && patch -s -p1 < "$HERE/patches/army_order_on_main_303638db.patch")
(cd "$W/held" && sed -i "s/^\(    CELL_BREAK_ROUT_FRAC: float = \)0.5/\1float(__import__('os').environ.get('X_UNIT','0.5'))/; s/^\(    ROUT_CASCADE_FRAC: float = \)0.6/\1float(__import__('os').environ.get('X_ARMY','0.6'))/" modules/mass_battle/config.py && sed -i "s/^APPROACH_ROWS = 3/APPROACH_ROWS = int(__import__('os').environ.get('X_ROWS','3'))/" modules/mass_battle/orderofbattle.py)
cp "$HERE"/battle/* "$HERE"/season/* "$W/"; sed -i "s#@WORK@#$W#g" "$W"/*.py "$W"/*.sh
echo "ready in $W"
