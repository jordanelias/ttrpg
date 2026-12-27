for t in "$@"; do ( cd /tmp/claude-0/s/442496415335/scratchpad/$t; /usr/bin/python3.11 -c "
from engine.season.boot.realm import build_realm
w=build_realm(0); print('$t', w.content_hash())" 2>&1 | tail -n 1 ); done
