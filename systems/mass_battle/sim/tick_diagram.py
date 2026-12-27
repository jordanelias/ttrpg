"""tick_diagram.py -- one SVG a frame of a recorded field, with the transcript of what changed since the frame before.

The frames are `battle_record.fight`'s. Every line of the transcript says where it came from: `state` is a difference
between the two frames' live state, `contact` the engine's contact set, and `casualty`, `volley`, `melee`, `order`,
`draw`, `broke`, `bout` are the engine's own trace events. Pure functions: they return text, the caller writes it.
Reference only (CLAUDE.md section 0.05).
"""
from __future__ import annotations

import math
from xml.sax.saxutils import escape


def centroid(unit: dict):
    live = [(c[1], c[2], c[3]) for c in unit['cells'] if c[3] > 0]
    total = sum(n for _r, _c, n in live)
    if not total:
        return None
    return (sum(r * n for r, _c, n in live) / total, sum(c * n for _r, c, n in live) / total)


def _bearing(unit: dict):
    """Troop-weighted mean facing of a unit's live cells, in degrees from its own line of advance (0 ahead, 180 behind)."""
    live = [c for c in unit['cells'] if c[3] > 0]
    fr = sum(c[4] * c[3] for c in live)
    fc = sum(c[5] * c[3] for c in live)
    if not (fr or fc):
        return 0.0
    return math.degrees(math.atan2(fc, fr * unit['advance']))


def _pairs(frame: dict) -> set:
    a, b = frame['armies']['A']['units'], frame['armies']['B']['units']
    return {(a[ia]['name'], b[ib]['name']) for ia, ib, *_ in frame['contacts']}


def transcribe(prev, cur: dict) -> list:
    """[(source, text)] for what changed from `prev` to `cur`; `prev` None is deployment."""
    if prev is None:
        out = []
        for side, army in cur['armies'].items():
            out.append(('state', f"{side} deploys {army['hp']:.0f} men in {len(army['units'])} units"))
            for u in army['units']:
                at = centroid(u)
                out.append(('state', f"{side} {u['name']}: {u['troops']:.0f} {u['type']}, {len(u['cells'])} cells, "
                                     f"{u['stance']}, at row {at[0]:.0f} col {at[1]:.0f}"))
        return out
    out = []
    for e in cur['events']:
        if e['cat'] == 'bout' and e['n'] > 1:
            out.append(('bout', f"bout {e['n']} begins after a lull"))
    for side, army in cur['armies'].items():
        before = prev['armies'][side]
        lost = before['hp'] - army['hp']
        by = {}
        for e in cur['events']:
            if e['cat'] == 'casualty' and e['faction'] == side:
                by[e['source']] = by.get(e['source'], 0.0) + e['delta']
        if lost or by:
            out.append(('casualty', f"{side} loses {lost:.1f} men ({', '.join(f'{k} {v:.1f}' for k, v in by.items()) or 'none attributed'}); "
                                    f"{army['hp']:.0f} of {army['hp_max']:.0f} left"))
        for flag in ('routed', 'rallied'):
            if army[flag] != before[flag]:
                out.append(('state', f"{side} ARMY {flag if army[flag] else 'no longer ' + flag}"))
        for u0, u in zip(before['units'], army['units']):
            bits = []
            d = u['troops'] - u0['troops']
            if abs(d) >= 0.05:  # [JUSTIFIED: page layout or print precision, no game value]
                bits.append(f"{d:+.1f} men ({u['troops']:.0f})")
            c0, c1 = centroid(u0), centroid(u)
            if c0 and c1 and math.hypot(c1[0] - c0[0], c1[1] - c0[1]) >= 0.05:  # [JUSTIFIED: page layout or print precision, no game value]
                bits.append(f"moves {math.hypot(c1[0] - c0[0], c1[1] - c0[1]):.2f} ({(c1[0] - c0[0]) * u['advance']:+.1f} ahead, {c1[1] - c0[1]:+.1f} col)")
            turn = (_bearing(u) - _bearing(u0) + 180) % 360 - 180  # [JUSTIFIED: page layout or print precision, no game value]
            if abs(turn) >= 5:
                bits.append(f"turns {turn:+.0f} deg (now {_bearing(u):.0f} off advance)")
            if abs(u['morale'] - u0['morale']) >= 0.05:  # [JUSTIFIED: page layout or print precision, no game value]
                bits.append(f"morale {u0['morale']:.1f} to {u['morale']:.1f}")
            for key in ('stance', 'disordered', 'yielding', 'routed'):
                if u[key] != u0[key]:
                    bits.append(f"{key} {u0[key]} to {u[key]}")
            if u['pursuit_lost'] > u0['pursuit_lost']:
                bits.append(f"{u['pursuit_lost'] - u0['pursuit_lost']:.1f} felled in pursuit")
            if u['captured'] > u0['captured']:
                bits.append(f"{u['captured'] - u0['captured']:.1f} taken alive")
            if bits:
                out.append(('state', f"{side} {u['name']}: " + '; '.join(bits)))
    if cur['stage'] == 'tick':
        now, was = _pairs(cur), _pairs(prev) if prev['stage'] == 'tick' else _pairs(prev)
        for a, b in sorted(now - was):
            out.append(('contact', f"A {a} and B {b} come into contact"))
        for a, b in sorted(was - now):
            out.append(('contact', f"A {a} and B {b} lose contact"))
    melee = [e for e in cur['events'] if e['cat'] == 'melee']
    if melee:
        out.append(('melee', f"{len(melee)} exchanges: felled of A {sum(e['cas_a'] for e in melee):.1f}, of B {sum(e['cas_b'] for e in melee):.1f}"))
    for e in cur['events']:
        if e['cat'] == 'volley':
            out.append(('volley', f"{e['shooter']} shoots at range {e['d']:.1f} ({e['band']}): {e['loss']:.1f} felled"))
        elif e['cat'] == 'order':
            unit = cur['armies'][e['side']]['units'][e['ix']]['name']
            out.append(('order', f"{e['side']} {unit}: standing order fires on {e['trigger']}"))
        elif e['cat'] == 'draw':
            out.append(('draw', f"{e['side']} {e['unit']}: {e['kind']} draw, {e['band']}"))
        elif e['cat'] == 'broke':
            unit = cur['armies'][e['side']]['units'][e['unit']]['name']
            out.append(('broke', f"{e['side']} {unit} BREAKS"))
    return out


def bounds(frames: list, pad: float):
    rs = [c[1] for f in frames for a in f['armies'].values() for u in a['units'] for c in u['cells'] if c[3] > 0]
    cs = [c[2] for f in frames for a in f['armies'].values() for u in a['units'] for c in u['cells'] if c[3] > 0]
    return (min(rs) - pad, max(rs) + pad, min(cs) - pad, max(cs) + pad)


def _wrap(text: str, width: int):
    while len(text) > width:
        cut = text.rfind(' ', 0, width)
        cut = cut if cut > 0 else width
        yield text[:cut]
        text = '    ' + text[cut:].lstrip()
    yield text


def render(cfg: dict, frame: dict, prev, box, title: str, provenance: str, problems: list) -> str:
    d = cfg['diagram']
    r0, r1, c0, c1 = box
    scale = min(d['map_px'] / max(1.0, c1 - c0), d['map_px'] / max(1.0, r1 - r0))
    map_w, map_h = (c1 - c0) * scale, (r1 - r0) * scale
    px, lh = max(map_w, d['map_px']) + 20, d['line_px']  # [JUSTIFIED: page layout or print precision, no game value]

    def xy(r, c):
        return ((c - c0) * scale, 44 + (r - r0) * scale)  # [JUSTIFIED: page layout or print precision, no game value]

    out = []
    text = lambda x, y, s, size=11, fill='#111', weight='normal': out.append(  # [JUSTIFIED: page layout or print precision, no game value]
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{weight}">{escape(s)}</text>')
    text(6, 16, title, 14, weight='bold')  # [JUSTIFIED: page layout or print precision, no game value]
    text(6, 32, f"bout {frame['bout']}  tick {frame['t']}  ({frame['stage']})   frame {frame['k']}", 12)  # [JUSTIFIED: page layout or print precision, no game value]
    out.append(f'<rect x="0" y="44" width="{map_w:.0f}" height="{map_h:.0f}" fill="#fafafa" stroke="#999"/>')
    before = {(s, u['name']): centroid(u) for s, a in prev['armies'].items() for u in a['units']} if prev else {}
    engaged = {'A': {}, 'B': {}}
    for ia, ib, ac, bc, *_ in frame['contacts']:
        engaged['A'].setdefault(ia, set()).update(tuple(c) for c in ac)
        engaged['B'].setdefault(ib, set()).update(tuple(c) for c in bc)
    labels = []
    for side, army in frame['armies'].items():
        colour = d['colour'][side]
        for u in army['units']:
            fight = engaged[side].get(u['i'], set())
            cap = max((c[3] for c in u['cells']), default=0) or 1
            for cid, r, c, n, fr, fc in u['cells']:
                x, y = xy(r, c)
                rad = 0.48 * scale  # [JUSTIFIED: page layout or print precision, no game value]
                if n <= 0:
                    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad * 0.25:.1f}" fill="#bbb"/>')
                    continue
                edge = f'stroke="{d["contact"]}" stroke-width="{max(1.0, scale * 0.12):.1f}"' if tuple(cid) in fight else 'stroke="none"'
                if u['routed']:
                    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}" fill="none" stroke="{colour}" stroke-width="1" stroke-dasharray="2 2"/>')
                else:
                    shade = 0.25 + 0.75 * min(1.0, n / max(cap, 100.0))  # [JUSTIFIED: page layout or print precision, no game value]
                    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}" fill="{colour}" fill-opacity="{shade:.2f}" {edge}/>')
                mag = math.hypot(fr, fc) or 1.0
                out.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + fc / mag * rad * 1.25:.1f}" y2="{y + fr / mag * rad * 1.25:.1f}" stroke="#000" stroke-width="0.7"/>')
            at = centroid(u)
            if at:
                x, y = xy(*at)
                old = before.get((side, u['name']))
                if old and math.hypot(at[0] - old[0], at[1] - old[1]) >= 0.3:  # [JUSTIFIED: page layout or print precision, no game value]
                    ox, oy = xy(*old)
                    out.append(f'<line x1="{ox:.1f}" y1="{oy:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#111" stroke-width="1.5" marker-end="url(#tip)"/>')
                clear = 0.48 * scale + (24 if u['i'] % 2 else 11)   # neighbours alternate two heights: a wide line's tags do not collide  # [JUSTIFIED: page layout or print precision, no game value]
                labels.append((x, y - clear if side == 'B' else y + clear + 8,  # [JUSTIFIED: page layout or print precision, no game value]
                               f"{side}{u['i'] + 1} {u['troops']:.0f}{' ROUT' if u['routed'] else ''}", colour))
    for x, y, s, colour in labels:
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="11" font-weight="bold" fill="{colour}" stroke="#fff" '
                   f'stroke-width="3" paint-order="stroke" text-anchor="middle">{escape(s)}</text>')

    y = 16  # [JUSTIFIED: page layout or print precision, no game value]
    text(px, y, 'unit', 11, weight='bold')  # [JUSTIFIED: page layout or print precision, no game value]
    for x, head in ((190, 'type'), (330, 'men'), (390, 'change'), (450, 'morale'), (505, 'stance'), (590, 'state')):  # [JUSTIFIED: page layout or print precision, no game value]
        text(px + x, y, head, 11, weight='bold')  # [JUSTIFIED: page layout or print precision, no game value]
    for side, army in frame['armies'].items():
        was = {u['name']: u for u in prev['armies'][side]['units']} if prev else {}
        for u in army['units']:
            y += lh
            colour = d['colour'][side]
            state = 'ROUTED' if u['routed'] else 'giving ground' if u['yielding'] else 'disordered' if u['disordered'] else 'in contact' if u['i'] in engaged[side] else ''
            delta = u['troops'] - was[u['name']]['troops'] if u['name'] in was else 0.0
            for x, s in ((0, f"{side}{u['i'] + 1} {u['name']}"), (190, u['type']), (330, f"{u['troops']:.0f}"), (390, f"{delta:+.0f}" if delta else ''),  # [JUSTIFIED: page layout or print precision, no game value]
                         (450, f"{u['morale']:.1f}"), (505, u['stance']), (590, state)):  # [JUSTIFIED: page layout or print precision, no game value]
                text(px + x, y, s, 11, colour)  # [JUSTIFIED: page layout or print precision, no game value]
        y += lh
        text(px, y, f"{side} army: {army['hp']:.0f} / {army['hp_max']:.0f}{'  ROUTED' if army['routed'] else ''}{'  RALLIED' if army['rallied'] else ''}", 11, colour, 'bold')  # [JUSTIFIED: page layout or print precision, no game value]
    y += lh * 2
    text(px, y, 'What changed since the frame before  [source]', 12, weight='bold')  # [JUSTIFIED: page layout or print precision, no game value]
    for source, line in transcribe(prev, frame):
        for part in _wrap(f"[{source}] {line}", 112):  # [JUSTIFIED: page layout or print precision, no game value]
            y += lh
            text(px, y, part)
    y += lh * 2
    text(px, y, 'Count ledger: ' + ('every check passed this frame' if not problems else f'{len(problems)} FAILED'), 11,  # [JUSTIFIED: page layout or print precision, no game value]
         '#111' if not problems else '#b00', 'bold')
    for p in problems[:12]:  # [JUSTIFIED: page layout or print precision, no game value]
        y += lh
        text(px, y, f"{p['rule']} {p['side']}: {p['what']}"[:120], 11, '#b00')  # [JUSTIFIED: page layout or print precision, no game value]
    height = max(44 + map_h + 30, y + 30)  # [JUSTIFIED: page layout or print precision, no game value]
    text(6, height - 8, provenance, 10, '#555')  # [JUSTIFIED: page layout or print precision, no game value]
    width = px + d['panel_px']
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{height:.0f}" viewBox="0 0 {width:.0f} {height:.0f}" '
            f'font-family="DejaVu Sans Mono, monospace"><rect width="100%" height="100%" fill="#fff"/>'
            '<defs><marker id="tip" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L6,3 L0,6 z"/></marker></defs>')
    return head + ''.join(out) + '</svg>'


def draw_all(cfg: dict, frames: list, ledger: dict, title: str, provenance: str) -> list:
    """[svg] for every frame, on one scale for the whole field so frames compare."""
    box = bounds(frames, cfg['diagram']['pad_cells'])
    by_frame: dict = {}
    for v in ledger['violations']:
        by_frame.setdefault(v['frame'], []).append(v)
    return [render(cfg, f, frames[i - 1] if i else None, box, title, provenance, by_frame.get(f['k'], []))
            for i, f in enumerate(frames)]


def viewer(title: str, count: int) -> str:
    """A page that steps through `frame_000.svg` ... with the arrow keys or the slider."""
    return f"""<!doctype html><meta charset="utf-8"><title>{escape(title)}</title>
<style>body{{font:14px system-ui;margin:12px}}img{{max-width:100%;border:1px solid #ccc}}input{{width:60%}}</style>
<p><button id="p">&larr;</button> <input id="s" type="range" min="0" max="{count - 1}" value="0"> <button id="n">&rarr;</button> <span id="l"></span></p>
<img id="f" alt="battle frame">
<script>
const s=document.getElementById('s'),f=document.getElementById('f'),l=document.getElementById('l');
function show(k){{k=Math.max(0,Math.min({count - 1},k));s.value=k;f.src='frame_'+String(k).padStart(3,'0')+'.svg';l.textContent='frame '+k+' of {count - 1}';}}
s.oninput=()=>show(+s.value);document.getElementById('p').onclick=()=>show(+s.value-1);document.getElementById('n').onclick=()=>show(+s.value+1);
document.onkeydown=e=>{{if(e.key==='ArrowLeft')show(+s.value-1);if(e.key==='ArrowRight')show(+s.value+1);}};show(0);
</script>"""
