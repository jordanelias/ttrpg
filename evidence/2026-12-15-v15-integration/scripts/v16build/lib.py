"""Edit helpers: every edit names its cluster and asserts its anchor is unique, so a stale anchor fails loudly."""
import re
V15 = open('/home/user/ttrpg/workplans/valoria_workplan_v15.md').read()
TXT = {'t': V15}
LAND = {}        # cluster -> list of landing notes
FAIL = []        # (anchor, count) for anchors that failed
import functools, traceback


def soft(f):
    @functools.wraps(f)
    def w(*a, **k):
        try:
            return f(*a, **k)
        except AssertionError as e:
            fr = [x for x in traceback.extract_stack()[:-1] if x.filename.startswith('edits')]
            FAIL.append((fr[-1].filename + ':' + str(fr[-1].lineno) if fr else '?', str(e)[:140]))
    return w


def land(cl, where):
    LAND.setdefault(cl, []).append(where)


def _one(anchor):
    t = TXT['t']
    n = t.count(anchor)
    assert n == 1, (n, anchor[:90])
    return t.index(anchor)


@soft
def rep(cl, old, new, where):
    """replace a unique string"""
    i = _one(old)
    t = TXT['t']
    TXT['t'] = t[:i] + new + t[i + len(old):]
    if cl:
        for c in cl.split(','):
            land(c.strip(), where)


@soft
def app(cl, anchor, clause, where):
    """append a tagged clause at the end of the table cell (or sentence) holding a unique anchor"""
    i = _one(anchor)
    t = TXT['t']
    j = t.find(' |', i + len(anchor))          # end of the cell holding the anchor
    nl = t.find('\n', i)
    assert 0 <= j < nl, ('anchor not inside a table cell', anchor[:60])
    tags = ', '.join(c.strip() for c in cl.split(','))
    TXT['t'] = t[:j] + f' [from {tags}] {clause}' + t[j:]
    for c in cl.split(','):
        land(c.strip(), where)


@soft
def ins_after(cl, anchor, newline, where):
    """insert a whole new line after the line holding a unique anchor"""
    i = _one(anchor)
    t = TXT['t']
    e = t.index('\n', i)
    TXT['t'] = t[:e + 1] + newline + '\n' + t[e + 1:]
    if cl:
        for c in cl.split(','):
            land(c.strip(), where)


def section(start, end=None):
    t = TXT['t']
    a = t.index(start)
    b = t.index(end, a) if end else len(t)
    return t[a:b]
