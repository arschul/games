"""Batch G covers."""
from kit import *


def peel():
    d = (lin("wood", [(0, "#d9a45f"), (.5, "#c48a45"), (1, "#a8702f")])
         + lin("tile", [(0, "#fff0a8"), (1, "#f1c24a")])
         + lin("mat", [(0, "#e8d3a6"), (1, "#d2b67f")])
         + '<pattern id="grain" width="600" height="14" patternUnits="userSpaceOnUse"><rect width="600" height="1.6" y="6" fill="#000" opacity=".08"/></pattern>')
    b = [rect(0, 0, 600, 800, "url(#wood)"), rect(0, 0, 600, 800, "url(#grain)")]
    # striped awning
    for i in range(8):
        b.append(rect(i * 75, 0, 75, 150, "#d63b2f" if i % 2 == 0 else "#fbf1d8"))
    b.append(f'<path d="M0 150 ' + "".join(f"Q{37.5 + i*75} 196 {75 + i*75} 150 " for i in range(8)) + 'L600 0 L0 0Z" fill="none"/>')
    for i in range(8):
        b.append(f'<path d="M{i*75} 150 Q{i*75+37.5} 198 {i*75+75} 150Z" fill="{"#d63b2f" if i % 2 == 0 else "#fbf1d8"}" filter="url(#k-drop-s)"/>')
    # title
    b.append(text(300, 318, "Peel!", "Alfa Slab One", 150, "#2a1a0c", extra='stroke="#fff3cf" stroke-width="10" paint-order="stroke" filter="url(#k-drop)"'))
    b.append(text(300, 366, "Race to build the grid", "Figtree", 28, "#3b2713", 800))
    # kraft mat with a crossword of tiles
    b.append(rect(60, 410, 480, 300, "url(#mat)", 14, 'stroke="#7a5527" stroke-width="5" filter="url(#k-drop)"'))
    cs, g = 64, 6
    def tile(c, r, ch, rot=0):
        x, y = 130 + c * (cs + g), 458 + r * (cs + g)
        return (f'<g transform="rotate({rot} {x+cs/2} {y+cs/2})">' + rect(x, y + 5, cs, cs, "#9a6f1d", 10)
                + rect(x, y, cs, cs, "url(#tile)", 10, 'stroke="#fff6cf" stroke-width="2"')
                + text(x + cs / 2, y + cs / 2 + 18, ch, "Alfa Slab One", 48, "#2a1a0c") + "</g>")
    cells = [(0, 0, "P"), (1, 0, "E"), (2, 0, "E"), (3, 0, "L"), (3, 1, "A"), (1, 2, "N"), (2, 2, "A"), (3, 2, "P")]
    for i, (c, r, ch) in enumerate(cells):
        b.append(tile(c, r, ch, (-2, 1.5, -1, 2)[i % 4]))
    # banana hint: loose tile in hand rack
    b.append(rect(60, 736, 480, 44, "#5a3718", 10))
    for i, ch in enumerate("BANANAS"):
        x = 78 + i * 66
        b.append(rect(x, 742, 54, 32, "url(#tile)", 6) + text(x + 27, 766, ch, "Alfa Slab One", 24, "#2a1a0c"))
    return svg(d, "".join(b))


def curio_cabinet():
    d = (lin("wall", [(0, "#3b2017"), (1, "#1c0c07")])
         + rad("lamp", [(0, "rgba(255,190,110,.32)"), (1, "rgba(0,0,0,0)")], cy="12%", r="70%")
         + lin("mah", [(0, "#9a5432"), (.45, "#7A3E22"), (1, "#4a2112")])
         + lin("brass", [(0, "#f1d48a"), (.5, "#C9A04A"), (1, "#7d5f22")])
         + rad("well", [(0, "#3a1d10"), (1, "#120502")], cy="35%")
         + rad("ivory", [(0, "#fffaf0"), (.6, "#E9DDBF"), (1, "#cfbf98")], cx="38%", cy="30%")
         + rad("wax", [(0, "#ef6a5a"), (1, "#7a1610")], cx="40%", cy="35%"))
    b = [rect(0, 0, 600, 800, "url(#wall)")]
    motif = "M0,-30 C7,-22 14,-20 14,-9 C14,-1 8,3 4,6 C9,5 16,9 16,17 C16,24 9,29 0,33 C-9,29 -16,24 -16,17 C-16,9 -9,5 -4,6 C-8,3 -14,-1 -14,-9 C-14,-20 -7,-22 0,-30 Z"
    for row in range(7):
        for col in range(6):
            x = col * 110 + (55 if row % 2 else 0); y = row * 120 + 20
            b.append(f'<path transform="translate({x},{y})" d="{motif}" fill="#C9A04A" opacity=".07"/>')
    b.append(rect(0, 0, 600, 800, "url(#lamp)"))
    b.append(text(300, 132, "Curio", "Gloock", 118, "#E9DDBF", extra='filter="url(#k-drop)"'))
    b.append(text(300, 232, "Cabinet", "Gloock", 96, "#E9DDBF", extra='filter="url(#k-drop)"'))
    b.append(rect(190, 254, 220, 4, "url(#brass)", 2))
    # cabinet
    cx, cy, cw, ch = 86, 318, 428, 404
    b.append(f'<g filter="url(#k-drop)">' + rect(cx - 18, cy - 34, cw + 36, 40, "url(#mah)", 8) + rect(cx, cy, cw, ch, "url(#mah)", 6)
             + rect(cx - 10, cy + ch - 4, cw + 20, 26, "url(#mah)", 6) + '</g>')
    b.append(rect(cx + 16, cy + 16, cw - 32, ch - 32, "#160804", 4))
    dw, dh, gap = 120, 112, 12
    gx, gy = cx + 28, cy + 28
    opened = {1: "🐱", 3: "🍎"}
    fronts = []
    sealed = {5: "🦉"}
    for i in range(9):
        x = gx + (i % 3) * (dw + gap); y = gy + (i // 3) * (dh + gap)
        b.append(rect(x, y, dw, dh, "url(#well)", 3))
        if i in opened:
            b.append(emoji(x + dw / 2, y + 52, opened[i], 50))
            fy = y + 58
            fronts.append(f'<g filter="url(#k-drop)">' + rect(x - 5, fy, dw + 10, dh + 6, "url(#mah)", 4) + "</g>"
                          + rect(x + 24, fy + 12, dw - 48, 24, "url(#brass)", 3) + rect(x + 27, fy + 15, dw - 54, 18, "#E9DDBF", 2)
                          + f'<path d="M{x + dw/2 - 22} {fy + 66} h44 a22 12 0 0 1 -44 0 z" fill="url(#brass)"/>')
        else:
            b.append(rect(x, y, dw, dh, "url(#mah)", 4, 'stroke="#2a0f06" stroke-width="2"'))
            b.append(rect(x + 10, y + 10, dw - 20, dh - 20, "none", 3, 'stroke="#000" stroke-opacity=".25" stroke-width="2"'))
            b.append(rect(x + 30, y + 16, dw - 60, 26, "url(#brass)", 3) + rect(x + 33, y + 19, dw - 66, 20, "#E9DDBF", 2)
                     + text(x + dw / 2, y + 35, i + 1, "Gloock", 18, "#2b1a10"))
            if i in sealed:
                b.append(f'<circle cx="{x + dw/2}" cy="{y + 74}" r="27" fill="url(#wax)" stroke="#5a0f0a" stroke-width="5" filter="url(#k-drop-s)"/>'
                         + emoji(x + dw / 2, y + 84, sealed[i], 28))
            else:
                b.append(f'<path d="M{x + dw/2 - 22} {y + 70} h44 a22 12 0 0 1 -44 0 z" fill="url(#brass)" filter="url(#k-drop-s)"/>')
    b.extend(fronts)
    # die
    b.append('<g transform="translate(486 700) rotate(-12)" filter="url(#k-drop)">' + rect(-62, -62, 124, 124, "url(#mah)", 22)
             + '<circle cx="0" cy="0" r="46" fill="url(#ivory)"/>' + emoji(0, 19, "🍪", 54) + "</g>")
    b.append(text(64, 770, "Roll the die. Open a drawer.", "Instrument Sans", 22, "#cfbf98", 600, "start"))
    return svg(d, "".join(b))


_DD_ART = {
    'dragon': (['...d..........d...', '...dd........dd...', 'b...ddaaaaaadd...b', 'bb...aaaaaaaa...bb', 'bab.aaaaaaaaaa.bab', 'babbabbaaaabbabbab', 'baabaaykaakyaabaab', 'bababaaaaaaaababab', 'baaba.aaaaaa.abaab', 'baababaccccababaab', 'b.ba.akccccka.ab.b', 'b.ba.aaccccaa.ab.b', '..b..awwkkwwa..b..', '....aaddddddaa....', '...aaaeddddeaaa...', '...aaaddddddaaa...', '...aaaeddddeaaa...', '..aaa.dddddd.aaa..', '..d.d........d.d..'],
        {'a': '#d8343f', 'b': '#96202c', 'c': '#ff8a6a', 'd': '#ffcf5a', 'e': '#c98a1f'}),
    'slime': (['..................', '.......cccc.......', '.....cccaaccc.....', '....ccaaaaaacc....', '...ccaaaaaaaacc...', '..ccaaaaaaaaaacc..', '..caaaaaaaaaaaac..', '.caawwaaaaaawwaac.', '.aaawkaaaaaakwaaa.', '.aaawkaaaaaakwaaa.', '.aaaaaaaaaaaaaaaa.', '.aaaaaakkkkaaaaaa.', 'baaaaaaaaaaaaaaaab', 'baaaaaaaaaaaaaaaab', 'bbbaaaabbbbaaaabbb', '.bbbbbbbbbbbbbbbb.'],
        {'a': '#3fbf6a', 'b': '#23854a', 'c': '#9af0b0'}),
    'sword': (['.............mmm', '............mmsm', '...........mmsm.', '..........mmsm..', '.........mmsm...', '........mmsm....', '.......mmsm.....', '..yy..mmsm......', '..yyymmsm.......', '...yyysm........', '....yyy.........', '...ttyyy........', '..tt..yy........', 'ytt.............', 'yy..............', '................'],
        {'m': '#f4f8ff', 's': '#aab6d0', 'd': '#56607c', 't': '#a8693c', 'T': '#7a4522', 'w': '#e8d8b8', 'y': '#f0b93a', 'Y': '#b9801a', 'r': '#c23a48'}),
    'potion': (['.....tttttt.....', '.....tttttt.....', '....wwwwwwww....', '.....wccccw.....', '.....wccccw.....', '....wccccccw....', '...wccccccccw...', '..wggggggggggw..', '.wggcggggggGggw.', '.wgcgggcgggGGgw.', '.wgcgggggggGGgw.', '.wgggggcggGGGgw.', '..wggggggGGGGw..', '...wgGGGGGGGw...', '....wwwwwwww....', '................'],
        {'t': '#a8693c', 'w': '#dff3ff', 'c': '#8ff5bd', 'g': '#35c476', 'G': '#1f8a52'}),
    'heart': (['..rrr..rrr..', '.rpprrrrrrr.', 'rpprrrrrrrrr', 'rprrrrrrrrrr', 'rrrrrrrrrrrr', 'rrrrrrrrrrrR', '.rrrrrrrrrR.', '..rrrrrrrR..', '...rrrrrR...', '....rrrR....', '.....rR.....'],
        {'r': '#e23b46', 'R': '#9c1d2c', 'p': '#ff98a0'}),
}


def _px(name, x, y, z):
    """A Dungeon Deck sprite: one square per pixel, plus a 1px ink outline (same rule as the game)."""
    rows, pal = _DD_ART[name]
    pal = {"w": "#ffffff", "k": "#0b0d1a", "r": "#e23b46", "y": "#ffd35a", **pal}
    h, w = len(rows), max(map(len, rows))
    at = lambda c, r: rows[r][c] if 0 <= r < h and 0 <= c < len(rows[r]) and rows[r][c] != "." else None
    o = []
    for r in range(-1, h + 1):
        for c in range(-1, w + 1):
            k = at(c, r)
            col = pal[k] if k else "#0b0d1a" if at(c - 1, r) or at(c + 1, r) or at(c, r - 1) or at(c, r + 1) else None
            if col:
                o.append(rect(x + (c + 1) * z, y + (r + 1) * z, z, z, col))
    return "".join(o)


def _frame(x, y, w, h, hi, mid, lo, fill, u=5):
    i = "#0b0d1a"
    return (rect(x + u, y, w - 2*u, h, i) + rect(x, y + u, w, h - 2*u, i)
            + rect(x + 2*u, y + u, w - 4*u, h - 2*u, mid) + rect(x + u, y + 2*u, w - 2*u, h - 4*u, mid)
            + rect(x + 2*u, y + u, w - 4*u, u, hi) + rect(x + 2*u, y + h - 2*u, w - 4*u, u, lo)
            + rect(x + 2*u, y + 2*u, w - 4*u, h - 4*u, i) + rect(x + 3*u, y + 3*u, w - 6*u, h - 6*u, fill))


def dungeon_deck():
    r = random.Random(5)
    d = ('<radialGradient id="tl" cx=".12" cy=".36" r=".5"><stop offset="0" stop-color="#ffb060" stop-opacity=".6"/><stop offset="1" stop-color="#ffb060" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="tr" cx=".88" cy=".36" r=".5"><stop offset="0" stop-color="#ffb060" stop-opacity=".6"/><stop offset="1" stop-color="#ffb060" stop-opacity="0"/></radialGradient>')
    b = [rect(0, 0, 600, 800, "#1b1c30")]
    for j in range(20):
        for i in range(-1, 8):
            x, y, k = i * 85 + (j % 2) * 42, j * 40, r.uniform(.8, 1.12)
            c = lambda m: "#%02x%02x%02x" % tuple(min(255, int(v * k * m)) for v in (62, 64, 92))
            b.append(rect(x + 3, y + 3, 80, 35, c(1)) + rect(x + 3, y + 3, 80, 4, c(1.25)))
    b.append(rect(0, 0, 600, 800, "url(#tl)") + rect(0, 0, 600, 800, "url(#tr)"))
    for tx in (54, 522):   # torches
        b.append(rect(tx, 300, 24, 90, "#0b0d1a") + rect(tx + 6, 306, 12, 78, "#8a5a33") + rect(tx - 12, 288, 48, 18, "#0b0d1a") + rect(tx - 6, 294, 36, 6, "#aab6d0"))
        for y, row in enumerate(["..o..", ".oo..", ".oyo.", "oyyo.", "oywyo", "oywyo", ".oyo."]):
            for x, ch in enumerate(row):
                if ch != ".":
                    b.append(rect(tx - 18 + x * 12, 206 + y * 12, 12, 12, {"o": "#ff7a1f", "y": "#ffc83a", "w": "#fff6c8"}[ch]))
    card = lambda n, sp, z, ox, oy, fr: (_frame(0, 0, 210, 300, *fr) + text(24, 76, n, "Jersey 10", 84, "#f2efe0", anchor="start") + _px(sp, ox, oy, z))
    b.append(f'<g transform="translate(40 322) rotate(-12)">{card(10, "sword", 6, 14, 120, ("#c9d8f5", "#6f86b8", "#3f5080", "#1c2a4c"))}</g>')
    b.append(f'<g transform="translate(356 278) rotate(12)">{card(9, "potion", 6, 96, 120, ("#8ff5bd", "#35b36b", "#1b6a3e", "#123a30"))}</g>')
    b.append('<g transform="translate(164 236)" filter="url(#k-drop)">' + _frame(0, 0, 272, 384, "#c58ad0", "#7d4a90", "#4a2858", "#2b1a3a", 6)
             + text(30, 98, 14, "Jersey 10", 112, "#f2efe0", anchor="start") + _px("dragon", 26, 120, 11) + "</g>")
    # title
    for dy, col in ((9, "#0b0d1a"), (0, "#ffd35a")):
        b.append(text(300, 112 + dy, "Dungeon", "Jersey 10", 146, col) + text(300, 206 + dy, "Deck", "Jersey 10", 146, col))
    # status bar
    b.append(_frame(40, 652, 520, 112, "#ffe08a", "#e0a92e", "#8f6212", "#1a2036") + _px("heart", 66, 672, 6) + text(160, 704, "13/20", "Jersey 10", 50, "#f2efe0", anchor="start"))
    b.append(rect(160, 714, 372, 30, "#0b0d1a"))
    for i in range(20):
        b.append(rect(164 + i * 18.3, 718, 15, 22, "#35b36b" if i < 13 else "#2a3150") + (rect(164 + i * 18.3, 718, 15, 6, "#7af0ab") if i < 13 else ""))
    return svg(d, f'<g shape-rendering="crispEdges">{"".join(b)}</g>')


COVERS = {"peel": peel, "curio-cabinet": curio_cabinet, "dungeon-deck": dungeon_deck}
