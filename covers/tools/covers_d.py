"""Batch D covers."""
import math, random
from kit import *


def wood_tile(x, y, s, ch, fill="#e9c88f", ink="#2b1d0f", size=None):
    size = size or s * .62
    return (f'<g filter="url(#k-drop-s)">{rect(x, y, s, s, fill, s*.14, "stroke=\"#8a5a2b\" stroke-width=\"3\"")}'
            f'{rect(x+4, y+4, s-8, s*.25, "#fff", s*.1, "opacity=\".25\"")}</g>'
            + text(x + s/2, y + s/2 + size*.36, ch, "Alfa Slab One", size, ink))


def letter_swap():
    """Station restyle (Dec 2026): split-flap departure board, brass clock, ticket stubs, Teko + Albert Sans."""
    d = (lin("lsw-sky", [(0, "#060c19"), (.6, "#13223d"), (1, "#34405a")])
         + lin("lsw-top", [(0, "#3a3e47"), (1, "#2a2d34")]) + lin("lsw-bot", [(0, "#24272d"), (1, "#1a1c21")])
         + lin("lsw-brass", [(0, "#f4d983"), (.5, "#c99a3c"), (1, "#7a5a1c")])
         + lin("lsw-house", [(0, "#2a2f33"), (1, "#101214")])
         + rad("lsw-lamp", [(0, "#ffd9a066"), (1, "#ffd9a000")], r="50%"))
    b = [rect(0, 0, 600, 800, "url(#lsw-sky)"), stars(5, 90, y1=420)]
    for cx_, w in ((-60, 380), (300, 520), (660, 380)):
        r = w / 2
        b.append(f'<path d="M{cx_-r} 800 L{cx_-r} 420 A{r} 230 0 0 1 {cx_+r} 420 L{cx_+r} 800" fill="none" stroke="#0b121f" stroke-width="12"/>')
    for lx in (70, 530):
        b.append(f'<circle cx="{lx}" cy="430" r="110" fill="url(#lsw-lamp)"/>' + rect(lx-3, 430, 6, 370, "#0b121f") + f'<circle cx="{lx}" cy="430" r="8" fill="#ffe2b0"/>')
    b.append(text(300, 150, "Letter", "Teko", 150, "#f3ead2", 600))
    # board
    b.append(f'<g filter="url(#k-drop)">{rect(40, 200, 520, 220, "url(#lsw-house)", 16, "stroke=\"#c99a3c\" stroke-width=\"5\"")}</g>')
    for k, ch in enumerate("SWAP"):
        x = 66 + k * 120
        hot = k == 2
        b.append(rect(x, 228, 108, 82, "url(#lsw-top)", 8) + rect(x, 312, 108, 82, "url(#lsw-bot)", 8))
        b.append(f'<clipPath id="lsw-c{k}"><rect x="{x}" y="228" width="108" height="166" rx="8"/></clipPath>')
        b.append(f'<g clip-path="url(#lsw-c{k})">' + text(x + 54, 382, ch, "Teko", 190, "#e5412d" if hot else "#f3ead2", 600) + '</g>')
        b.append(rect(x, 309, 108, 4, "#07080a") + rect(x-3, 303, 6, 14, "url(#lsw-brass)", 2) + rect(x+105, 303, 6, 14, "url(#lsw-brass)", 2))
    # stubs
    for k, (w, c) in enumerate((("late", "#ff8a2a"), ("lame", "#2fa8ff"), ("came", "#ff8a2a"))):
        x = 90 + k * 150
        b.append(f'<g filter="url(#k-drop-s)">{rect(x, 470, 120, 54, "#efe2c2", 3)}{rect(x, 470, 120, 7, c)}</g>' + text(x + 60, 514, w, "Teko", 42, "#2a2118", 600))
        if k: b.append(rect(x - 30, 494, 30, 5, "url(#lsw-brass)", 2))
    # clock
    b.append(f'<g filter="url(#k-drop)"><circle cx="300" cy="640" r="92" fill="url(#lsw-brass)"/><circle cx="300" cy="640" r="78" fill="#f6efdc"/></g>')
    b.append('<path d="M300 640 m0 -68 a68 68 0 1 1 -58.9 34" fill="none" stroke="#ff8a2a" stroke-width="12"/>')
    b.append(text(300, 668, "9", "Teko", 90, "#2a2118", 700))
    return svg(d, "".join(b))


def lexicon_duel():
    """Forge restyle (Nov 2026): bronze tiles on an iron anvil plate, heraldic banners, Pirata One + Sofia Sans."""
    d = (lin("ld-wall", [(0, "#2b2320"), (1, "#120e0d")])
         + rad("ld-hearth", [(0, "#ff7628"), (1, "#ff762800")], cy="78%", r="60%")
         + lin("ld-bronze", [(0, "#e3b06d"), (.5, "#b9804a"), (1, "#875a2f")], x2=.4, y2=1)
         + lin("ld-silver", [(0, "#eef2f5"), (.5, "#a9b4bd"), (1, "#6c7781")], x2=.4, y2=1)
         + lin("ld-hot", [(0, "#ffcf7a"), (.55, "#f08a2c"), (1, "#b8410e")], x2=.4, y2=1)
         + lin("ld-iron", [(0, "#3c4047"), (.6, "#23262b"), (1, "#18191d")], x2=.3, y2=1)
         + lin("ld-gold", [(0, "#f6c84a"), (1, "#a8780f")]) + lin("ld-blue", [(0, "#5a9cff"), (1, "#1f4fa8")]))
    b = [rect(0, 0, 600, 800, "url(#ld-wall)")]
    r = random.Random(11)
    for row in range(13):
        y, x = row * 62, (-50 if row % 2 else 0)
        while x < 600:
            w = r.uniform(90, 150)
            b.append(rect(round(x + 3), y + 3, round(w - 6), 56, f"rgba(0,0,0,{r.uniform(.05, .12):.2f})", 6, 'stroke="rgba(255,255,255,.05)"'))
            x += w
    b.append(rect(0, 0, 600, 800, "url(#ld-hearth)", 0, 'opacity=".55"'))
    # banners
    def banner(x, grad, crest_fill, sun):
        pts = f"{x},96 {x+120},96 {x+120},292 {x+60},266 {x},292"
        out = [f'<polygon points="{pts}" fill="url(#{grad})" filter="url(#k-drop)"/>',
               f'<polygon points="{x+8},104 {x+112},104 {x+112},278 {x+60},256 {x+8},278" fill="none" stroke="#f3dca8" stroke-opacity=".6" stroke-width="2"/>',
               rect(x - 14, 84, 148, 16, "#2b2e33", 8), f'<circle cx="{x-14}" cy="92" r="12" fill="#c08a4a"/><circle cx="{x+134}" cy="92" r="12" fill="#c08a4a"/>']
        cx, cy = x + 60, 176
        out.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="{crest_fill}" stroke="rgba(0,0,0,.35)" stroke-width="4"/>')
        if sun:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#2a1a06"/>' + "".join(
                f'<line x1="{cx+16*math.cos(a):.1f}" y1="{cy+16*math.sin(a):.1f}" x2="{cx+24*math.cos(a):.1f}" y2="{cy+24*math.sin(a):.1f}" stroke="#2a1a06" stroke-width="3.5" stroke-linecap="round"/>'
                for a in [k * math.pi / 4 for k in range(8)]))
        else:
            out.append(f'<circle cx="{cx-3}" cy="{cy}" r="18" fill="#fff"/><circle cx="{cx+6}" cy="{cy-5}" r="16" fill="{crest_fill}"/>')
        return "".join(out)
    b.append(banner(24, "ld-gold", "#f0b429", True) + banner(456, "ld-blue", "#3f8cff", False))
    # title
    b.append(text(300, 168, "Lexicon", "Pirata One", 92, "#1a0d06", extra='opacity=".6" transform="translate(0 5)"')
             + text(300, 168, "Lexicon", "Pirata One", 92, "#e7b878"))
    b.append(text(300, 252, "Duel", "Pirata One", 104, "#1a0d06", extra='opacity=".6" transform="translate(0 5)"')
             + text(300, 252, "Duel", "Pirata One", 104, "#e7b878"))
    # plate
    b.append(rect(118, 300, 364, 300, "url(#ld-iron)", 18, 'stroke="#7a4f26" stroke-width="5" filter="url(#k-drop)"'))
    for cx, cy in [(132, 314), (468, 314), (132, 586), (468, 586)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#8a9099"/>')
    letters = ["S", "W", "O", "R", "D", "K", "A", "L", "E", "T", "Q", "I"]
    picked = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5}
    order = [7, 0, 9, 2, 5, 1, 6, 3, 8, 4, 10, 11]
    s = 76
    for k in range(12):
        rr, c = divmod(k, 4)
        x, y = 146 + c * 80, 324 + rr * 90
        ch = letters[order[k]]
        rare = ch in "WKQ"
        hot = order[k] in picked
        fill = "url(#ld-silver)" if rare else "url(#ld-bronze)"
        op = ' opacity=".45"' if hot else ""
        b.append(f'<g{op}>' + rect(x, y + 5, s, s, "#3e2610" if not rare else "#3e464e", 12) + rect(x, y, s, s, fill, 12) + rect(x + 6, y + 4, s - 12, 12, "#fff", 6, 'opacity=".28"')
                 + text(x + s / 2, y + s / 2 + 20, ch, "Sofia Sans", 54, "#1d2832" if rare else "#3a2212", 900) + '</g>')
        if hot:
            b.append(f'<circle cx="{x+s-6}" cy="{y+8}" r="14" fill="#f0b429" stroke="#14110f" stroke-width="3"/>'
                     + text(x + s - 6, y + 14, str(picked[order[k]]), "Sofia Sans", 18, "#2a1a06", 900))
    # rail with hot word
    b.append(rect(70, 626, 460, 92, "#1d1f23", 16, 'stroke="#7a4f26" stroke-width="4" filter="url(#k-drop)"'))
    for k, ch in enumerate("SWORD"):
        x = 110 + k * 78
        b.append(f'<rect x="{x}" y="638" width="68" height="68" rx="10" fill="url(#ld-hot)" stroke="#f0b429" stroke-width="3" filter="url(#k-drop-s)"/>'
                 + text(x + 34, 686, ch, "Sofia Sans", 46, "#3a1405", 900))
    b.append('<g transform="translate(492 330) rotate(-10)">' + text(0, 0, "−24", "Pirata One", 92, "#1a0505", extra='opacity=".7" transform="translate(0 5)"')
             + text(0, 0, "−24", "Pirata One", 92, "#ff6b5e") + '</g>')
    for k in range(26):
        b.append(f'<circle cx="{r.uniform(80,520):.0f}" cy="{r.uniform(560,780):.0f}" r="{r.uniform(1.2,2.8):.1f}" fill="#ffb057" opacity="{r.uniform(.35,.9):.2f}"/>')
    b.append(text(300, 762, "Forge words. Deal damage.", "Sofia Sans", 26, "#e6cfae", 800))
    return svg(d, "".join(b))


def linking_park():
    d = lin("sky", [(0, "#0b1a2e"), (1, "#1a2e1a")]) + lin("gt", [(0, "#8fe06a"), (1, "#3a7a1e")])
    b = [rect(0, 0, 600, 800, "url(#sky)"), stars(11, 50, "#fff", 320, (.6, 1.6), (.2, .7)),
         '<circle cx="70" cy="352" r="26" fill="#f6efc8"/><circle cx="81" cy="344" r="23" fill="#0b1a2e"/>']
    b.append(text(300, 160, "LINKING", "Bebas Neue", 122, "url(#gt)", ls=6, extra='filter="url(#k-drop)"'))
    b.append(text(300, 268, "PARK", "Bebas Neue", 122, "url(#gt)", ls=6, extra='filter="url(#k-drop)"'))
    b.append(text(300, 306, "TRANSITION WORD GAME", "Nunito", 18, "#d4a017", 900, ls=6))
    b.append('<path d="M0 520 Q 300 450 600 520 V800 H0 Z" fill="#2d6020"/><ellipse cx="300" cy="610" rx="170" ry="40" fill="#1e4a6b"/>'
             '<path d="M0 640 Q 300 600 600 650 V800 H0 Z" fill="#3a7a20"/>')
    def tree(x, y, s):
        return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="0" width="16" height="70" fill="#5c3d1e"/>'
                '<circle cx="0" cy="-20" r="46" fill="#2d6020"/><circle cx="-26" cy="4" r="32" fill="#3a7a20"/><circle cx="24" cy="0" r="34" fill="#4a8a2a"/></g>')
    b.append(tree(70, 450, 1.1) + tree(540, 470, 1.2) + tree(150, 520, .7))
    # signpost
    b.append('<rect x="292" y="380" width="16" height="320" fill="#7a5030" stroke="#3a2410" stroke-width="3"/>')
    signs = [("HOWEVER", -6, "#d4a017"), ("THEREFORE", 5, "#c8a84b"), ("IN ADDITION", -4, "#d4a017")]
    for k, (w, rot, col) in enumerate(signs):
        y = 410 + k * 76
        dx = 70 if k % 2 == 0 else -70
        b.append(f'<g transform="translate({300+dx} {y}) rotate({rot})" filter="url(#k-drop-s)">'
                 f'<polygon points="-120,-26 100,-26 130,0 100,26 -120,26" fill="{col}" stroke="#3a2410" stroke-width="3" transform="scale({1 if dx>0 else -1} 1)"/>'
                 + text(0, 11, w, "Bebas Neue", 34, "#2a1a08", ls=3) + "</g>")
    b.append(footer("A1–B2 · TEAMS · DRAG THE CONNECTOR", "Nunito", "#c8e6a0", 13, 3, 784, 900))
    return svg(d, "".join(b))


def mastermind():
    # Vault restyle (Dec 2026): riveted steel wall, vault-door rings, oak tray of cut gems, brass shutter, gold/white key pegs.
    import math
    d = (lin("wall", [(0, "#26303a"), (1, "#0d1217")]) + lin("oak", [(0, "#5c3b22"), (.55, "#422817"), (1, "#33200f")])
         + lin("brass", [(0, "#f0d27e"), (.55, "#c49b3e"), (1, "#8f6b23")])
         + rad("hole", [(0, "#080402"), (.7, "#1b1008"), (1, "#2c1b0f")], cy="42%"))
    b = [rect(0, 0, 600, 800, "url(#wall)")]
    for y in range(0, 800, 150):
        for x in range(0, 600, 200):
            b.append(rect(x + 4, y + 4, 192, 142, "#2c3640", 5) + "".join(
                f'<circle cx="{x+px}" cy="{y+py}" r="4" fill="#5d6b78"/>' for px, py in [(16, 16), (184, 16), (16, 134), (184, 134)]))
    b.append('<g transform="translate(300 470)" opacity=".75"><circle r="330" fill="#2f3943"/>'
             + "".join(f'<circle cx="{math.cos(a/24*6.283)*305:.1f}" cy="{math.sin(a/24*6.283)*305:.1f}" r="10" fill="#66737f"/>' for a in range(24))
             + '<circle r="280" fill="none" stroke="#0e1317" stroke-width="8"/><circle r="230" fill="none" stroke="#0e1317" stroke-opacity=".5" stroke-width="6"/></g>')
    # title plate
    b.append(f'<g filter="url(#k-drop)">{rect(46, 40, 508, 110, "url(#brass)", 10)}</g>')
    b.append(text(300, 118, "Mastermind", "Alfa Slab One", 70, "#3a2808"))
    b.append(text(300, 196, "Crack the secret gem code", "Instrument Sans", 26, "#e9edf1", 700))
    # oak tray
    b.append(f'<g filter="url(#k-drop)">{rect(70, 230, 460, 530, "url(#oak)", 26, "stroke=\"#22150a\" stroke-width=\"5\"")}</g>')
    for gx in range(80, 530, 9):
        b.append(f'<path d="M{gx} 236 V754" stroke="#000" stroke-opacity=".07" stroke-width="1.5"/>')
    b.append(rect(96, 254, 408, 70, "#160c06", 12))
    b.append(f'<g filter="url(#k-drop-s)">{rect(96, 254, 408, 58, "url(#brass)", 12)}</g>')
    for yy in range(260, 310, 8):
        b.append(f'<path d="M100 {yy} H500" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>')
    b.append('<circle cx="300" cy="278" r="9" fill="#2a1b06"/><path d="M296 282 L304 282 L307 298 L293 298 Z" fill="#2a1b06"/>')
    pal = ["#e8283c", "#f7841a", "#f6d21c", "#1fb85a", "#2a6cf0", "#9b4cf0"]
    def gem(cx, cy, c, r=24):
        col = pal[c]
        shp = {
            0: f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>',
            1: rect(cx - r * .86, cy - r * .86, r * 1.72, r * 1.72, col, r * .35),
            2: f'<polygon points="{cx},{cy-r} {cx+r},{cy+r*.8} {cx-r},{cy+r*.8}" fill="{col}"/>',
            3: '<polygon points="' + " ".join(f"{cx+math.cos(a*1.0472)*r:.1f},{cy+math.sin(a*1.0472)*r:.1f}" for a in range(6)) + f'" fill="{col}"/>',
            4: f'<polygon points="{cx},{cy-r} {cx+r},{cy} {cx},{cy+r} {cx-r},{cy}" fill="{col}"/>',
            5: '<polygon points="' + " ".join(f"{cx+math.cos(-1.5708+a*0.6283)*(r if a%2==0 else r*.45):.1f},{cy+math.sin(-1.5708+a*0.6283)*(r if a%2==0 else r*.45):.1f}" for a in range(10)) + f'" fill="{col}"/>',
        }[c]
        return (f'<g filter="url(#k-drop-s)">{shp}</g><circle cx="{cx-r*.3}" cy="{cy-r*.35}" r="{r*.25}" fill="#fff" opacity=".6"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r*.32}" fill="#fff" opacity=".18"/>')
    rows = [[0, 1, 2, 3], [4, 0, 5, 3], [3, 0, 2, 4], [2, 0, 3, 1], [3, 0, 2, 1]]
    fb = [(1, 2), (1, 1), (2, 1), (3, 0), (4, 0)]
    for r, row in enumerate(rows):
        y = 370 + r * 82
        if r == 4:
            b.append(rect(90, y - 36, 420, 72, "#e5484d", 14, 'fill-opacity=".22" stroke="#ff8a8e" stroke-width="3"'))
        for c, p in enumerate(row):
            x = 150 + c * 70
            b.append(f'<circle cx="{x}" cy="{y}" r="28" fill="url(#hole)"/>' + gem(x, y, p))
        blk, wht = fb[r]
        b.append(rect(418, y - 30, 66, 60, "#000", 9, 'fill-opacity=".28"'))
        for i in range(4):
            px, py = 437 + (i % 2) * 28, y - 13 + (i // 2) * 26
            if i < blk:
                b.append(f'<circle cx="{px}" cy="{py}" r="10" fill="#f2c84c" stroke="#5c3f0a" stroke-width="2"/><circle cx="{px-3}" cy="{py-3}" r="3" fill="#fff7cc"/>')
            elif i < blk + wht:
                b.append(f'<circle cx="{px}" cy="{py}" r="9" fill="none" stroke="#f4f1ea" stroke-width="5"/>')
            else:
                b.append(f'<circle cx="{px}" cy="{py}" r="9" fill="#120a05"/>')
    return svg(d, "".join(b))


def robot(x, y, col, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#k-drop-s)">'
            f'<line x1="0" y1="-38" x2="0" y2="-50" stroke="{col}" stroke-width="4"/><circle cx="0" cy="-52" r="6" fill="{col}"/>'
            f'<rect x="-26" y="-38" width="52" height="40" rx="10" fill="{col}" stroke="#050a17" stroke-width="3"/>'
            '<circle cx="-10" cy="-18" r="7" fill="#e6fbff"/><circle cx="10" cy="-18" r="7" fill="#e6fbff"/>'
            '<circle cx="-10" cy="-18" r="3" fill="#050a17"/><circle cx="10" cy="-18" r="3" fill="#050a17"/>'
            f'<rect x="-20" y="4" width="40" height="30" rx="6" fill="{col}" stroke="#050a17" stroke-width="3"/>'
            '<rect x="-24" y="34" width="14" height="10" rx="3" fill="#313c52"/><rect x="10" y="34" width="14" height="10" rx="3" fill="#313c52"/></g>')


def maze_race():
    d = rad("bg", [(0, "#0c1834"), (1, "#050a17")], cy="40%")
    b = [rect(0, 0, 600, 800, "url(#bg)")]
    b.append(text(300, 120, 'MAZE <tspan fill="#22d3ee">RACE</tspan>', "Exo 2", 96, "#eef3f9", 900, extra='font-style="italic"'))
    b.append(text(300, 162, "RACE YOUR ROBOT · WALL IN YOUR RIVALS", "Open Sans", 15, "#8fa6c9", 700, ls=3))
    cs, n = 56, 9
    x0, y0 = (600 - n * cs) / 2, 200
    b.append(rect(x0 - 10, y0 - 10, n * cs + 20, n * cs + 20, "#313c52", 14))
    for r in range(n):
        for c in range(n):
            b.append(rect(x0 + c*cs + 3, y0 + r*cs + 3, cs - 6, cs - 6, "#0c1834", 6))
    walls = [(1, 1, "h", 2, "#ef4444"), (3, 2, "v", 2, "#3b82f6"), (5, 4, "h", 2, "#ef4444"), (2, 6, "v", 2, "#3b82f6"),
             (6, 1, "h", 2, "#3b82f6"), (7, 5, "v", 2, "#ef4444"), (4, 7, "h", 2, "#3b82f6"), (0, 4, "v", 2, "#ef4444")]
    for (r, c, o, ln, col) in walls:
        if o == "h":
            b.append(rect(x0 + c*cs + 2, y0 + r*cs - 5, ln*cs - 4, 10, col, 4, 'filter="url(#k-drop-s)"'))
        else:
            b.append(rect(x0 + c*cs - 5, y0 + r*cs + 2, 10, ln*cs - 4, col, 4, 'filter="url(#k-drop-s)"'))
    # goal rows
    b.append(rect(x0, y0 - 4, n * cs, 4, "#ef4444") + rect(x0, y0 + n * cs, n * cs, 4, "#3b82f6"))
    # conduit path hint
    b.append(f'<polyline points="{x0+4.5*cs},{y0+7.5*cs} {x0+4.5*cs},{y0+5.5*cs} {x0+6.5*cs},{y0+5.5*cs} {x0+6.5*cs},{y0+3.5*cs}" fill="none" stroke="#22d3ee" stroke-width="4" stroke-dasharray="6 8" opacity=".8"/>')
    b.append(robot(x0 + 4.5*cs, y0 + 7.5*cs + 6, "#3b82f6", .9) + robot(x0 + 3.5*cs, y0 + 1.5*cs + 6, "#ef4444", .9))
    b.append(footer("2 OR 4 PLAYERS · STRATEGY", "Exo 2", "#22d3ee", 16, 5, 744, 800))
    return svg(d, "".join(b))


def minefield():
    d = rad("bg", [(0, "#1a2440"), (1, "#0b1220")], cy="30%") + lin("amb", [(0, "#fbbf24"), (1, "#f59e0b")])
    b = [rect(0, 0, 600, 800, "url(#bg)")]
    b.append(emoji(108, 132, "💣", 66) + text(150, 150, "Minefield", "Sora", 78, "url(#amb)", 800, "start"))
    b.append(text(300, 196, "ANSWER TO DIG · GRAB TREASURE · DODGE MINES", "Inter", 14, "#93a3c2", 800, ls=2))
    cs, g = 90, 10
    x0, y0 = (600 - 5 * cs - 4 * g) / 2, 236
    dug = {2: "💎", 6: "💥", 9: "🪙", 13: "🔄", 17: "💰", 19: "💣"}
    for k in range(25):
        r, c = divmod(k, 5)
        x, y = x0 + c * (cs + g), y0 + r * (cs + g)
        if y > 700:
            break
        if k in dug:
            hot = dug[k] in ("💥", "💣")
            b.append(rect(x, y, cs, cs, "#3a1420" if hot else "#0f2a2a", 14, f'stroke="{"#ef4444" if hot else "#10b981"}" stroke-width="3"')
                     + emoji(x + cs/2, y + cs/2 + 18, dug[k], 50))
        else:
            b.append(f'<g filter="url(#k-drop-s)">{rect(x, y, cs, cs, "#1a2440", 14, "stroke=\"#25314c\" stroke-width=\"2\"")}</g>'
                     + text(x + cs/2, y + cs/2 + 12, k + 1, "Sora", 32, "#dde4f0", 700))
    b.append(text(300, 780, "TEAMS · STEAL · SWAP SCORES", "Sora", 16, "#f59e0b", 800, ls=4))
    return svg(d, "".join(b))


def mistake_hunters():
    # Jungle field camp at night: bamboo-framed cork specimen board, a paper sentence strip,
    # lacquered insect pins in the four mistake colours, a collecting jar, fireflies.
    d = (lin("mh-sky", [(0, "#04110e"), (1, "#0d261f")]) + rad("mh-glow", [(0, "rgba(255,190,90,.30)"), (1, "rgba(255,190,90,0)")], "50%", "50%", "55%")
         + rad("mh-cork", [(0, "#c99a66"), (.6, "#b8895a"), (1, "#8f6539")], "50%", "40%", "80%")
         + lin("mh-bamH", [(0, "#ecdc92"), (.38, "#cdb35c"), (.72, "#9c8236"), (1, "#6f5c22")])
         + lin("mh-bamV", [(0, "#ecdc92"), (.38, "#cdb35c"), (.72, "#9c8236"), (1, "#6f5c22")], x2=1, y2=0)
         + lin("mh-paper", [(0, "#f5eedb"), (1, "#e9dfc4")])
         + rad("mh-ff", [(0, "#fff7b0"), (.35, "rgba(255,224,102,.7)"), (1, "rgba(255,210,63,0)")], "50%", "50%", "50%")
         + "".join(rad(f"mh-p{k}", [(0, "#ffffff"), (.25, c), (1, dk)], "35%", "30%", "80%") for k, (c, dk) in enumerate(
             [("#ff5b47", "#7a1a10"), ("#3d9bff", "#0f3f7a"), ("#a874ff", "#3f1f80"), ("#26d095", "#0a5a3c")])))
    b = [rect(0, 0, 600, 800, "url(#mh-sky)"), stars(12, 40, "#e8f3df", 300)]
    rr = random.Random(4)
    def canopy(base, amp, r0, r1, fill, seed):
        q = random.Random(seed); x = -40; out = ""
        while x < 640:
            r = r0 + q.random() * (r1 - r0); out += f'<circle cx="{x:.0f}" cy="{base - q.random() * amp:.0f}" r="{r:.0f}"/>'; x += r * (0.9 + q.random() * 0.5)
        return f'<g fill="{fill}">{out}<rect x="0" y="{base}" width="600" height="{800 - base}"/></g>'
    b.append('<circle cx="500" cy="96" r="34" fill="#f3ebc6" opacity=".9"/>')
    b.append(canopy(300, 60, 40, 80, "#123a2e", 7) + canopy(420, 70, 50, 90, "#0b2a21", 11))
    b.append(rect(0, 0, 600, 800, "url(#mh-glow)"))
    b.append(text(300, 104, "Mistake", "Saira Stencil One", 104, "#f1ead2", extra='filter="url(#k-drop)"'))
    b.append(text(300, 196, "Hunters", "Saira Stencil One", 104, "#f6dc8e", extra='filter="url(#k-drop)"'))
    # board
    bx, by, bw, bh = 40, 250, 520, 330
    b.append(f'<g filter="url(#k-drop)">{rect(bx + 14, by + 14, bw - 28, bh - 28, "url(#mh-cork)", 4)}</g>')
    for _ in range(260):
        b.append(f'<circle cx="{bx + 16 + rr.random() * (bw - 32):.0f}" cy="{by + 16 + rr.random() * (bh - 32):.0f}" r="{.8 + rr.random() * 1.2:.1f}" fill="rgba(70,36,10,{.2 + rr.random() * .3:.2f})"/>')
    b.append(rect(bx - 6, by, bw + 12, 26, "url(#mh-bamH)", 13) + rect(bx - 6, by + bh - 26, bw + 12, 26, "url(#mh-bamH)", 13))
    b.append(rect(bx, by - 6, 26, bh + 12, "url(#mh-bamV)", 13) + rect(bx + bw - 26, by - 6, 26, bh + 12, "url(#mh-bamV)", 13))
    for k in range(1, 4):
        b.append(f'<rect x="{bx + k * 130}" y="{by}" width="3" height="26" fill="rgba(70,52,10,.6)"/><rect x="{bx + k * 130}" y="{by + bh - 26}" width="3" height="26" fill="rgba(70,52,10,.6)"/>')
    for (cx, cy) in [(bx, by), (bx + bw, by), (bx, by + bh), (bx + bw, by + bh)]:
        b.append(f'<g transform="rotate(45 {cx} {cy})">' + rect(cx - 20, cy - 20, 40, 40, "#8a6a3a", 8) + "".join(
            f'<rect x="{cx - 20}" y="{cy - 20 + k * 8}" width="40" height="3" fill="#5b4322"/>' for k in range(5)) + '</g>')
    # paper strip with the sentence
    b.append('<g transform="rotate(-1.5 300 410)" filter="url(#k-drop)">' + rect(78, 300, 444, 216, "url(#mh-paper)", 3)
             + '<line x1="112" y1="300" x2="112" y2="516" stroke="rgba(224,65,47,.4)" stroke-width="2"/>')
    words = [  # (x, y, text, colour index or None)
        (126, 380, "Yesterday", None), (322, 380, "she", None), (414, 380, "go", 2),
        (126, 466, "to", None), (178, 466, "the", None), (258, 466, "libary", 0), (398, 466, "early.", None)]
    for (x, y, w, c) in words:
        wd = len(w) * 19.5
        if c is not None:
            col = ["#ff5b47", "#3d9bff", "#a874ff", "#26d095"][c]
            b.append(rect(x - 6, y - 40, wd + 12, 52, col + "3d", 6) + rect(x - 6, y + 6, wd + 12, 6, col, 2))
        b.append(text(x, y, w, "Atkinson Hyperlegible", 40, "#1f1b14", 700, anchor="start"))
    b.append('</g>')
    for (x, y, k) in [(434, 326, 2), (314, 412, 0)]:
        b.append(f'<line x1="{x}" y1="{y}" x2="{x + 6}" y2="{y + 22}" stroke="#c9cdd2" stroke-width="3" stroke-linecap="round"/>'
                 f'<circle cx="{x}" cy="{y - 6}" r="17" fill="url(#mh-p{k})" filter="url(#k-drop-s)"/>')
    # stamp
    b.append('<g transform="rotate(-9 430 540)">' + rect(338, 508, 196, 66, "rgba(245,238,219,.85)", 10, 'stroke="#e0412f" stroke-width="5"')
             + rect(345, 515, 182, 52, "none", 6, 'stroke="#e0412f" stroke-width="2"') + text(436, 556, "Caught!", "Saira Stencil One", 40, "#e0412f") + '</g>')
    # jar + loose pins
    jx, jy = 70, 610
    b.append(rect(jx - 4, jy, 108, 26, "url(#mh-p1)", 7) + rect(jx, jy + 22, 100, 120, "rgba(200,230,220,.16)", 14, 'stroke="rgba(255,255,255,.45)" stroke-width="3"'))
    b.append(f'<g fill="#0f3f7a" transform="translate({jx + 28} {jy + 50})"><ellipse cx="22" cy="34" rx="15" ry="20"/><circle cx="22" cy="10" r="8"/>'
             '<g stroke="#0f3f7a" stroke-width="3" stroke-linecap="round"><path d="M8 26-2 20M8 36-3 37M9 46 0 54M36 26l10-6M36 36l11 1M35 46l9 8"/></g></g>')
    b.append(rect(jx + 10, jy + 30, 10, 100, "rgba(255,255,255,.25)", 5))
    for k, (x, y) in enumerate([(230, 676), (290, 700), (350, 672), (410, 704)]):
        b.append(f'<line x1="{x}" y1="{y}" x2="{x + 26}" y2="{y + 12}" stroke="#c9cdd2" stroke-width="3" stroke-linecap="round"/>'
                 f'<circle cx="{x}" cy="{y}" r="15" fill="url(#mh-p{k})" filter="url(#k-drop-s)"/>')
    for _ in range(16):
        b.append(f'<circle cx="{rr.random() * 600:.0f}" cy="{220 + rr.random() * 560:.0f}" r="{6 + rr.random() * 8:.0f}" fill="url(#mh-ff)" opacity="{.5 + rr.random() * .5:.2f}"/>')
    b.append(text(300, 770, "Pin every mistake", "Atkinson Hyperlegible", 30, "#f6dc8e", 700))
    return svg(d, "".join(b))


def orbit():
    d = lin("tt", [(0, "#00e5ff"), (.5, "#7c4dff"), (1, "#ff4081")], x2=1, y2=0)
    b = [rect(0, 0, 600, 800, "#0a0a0f"), stars(21, 70, "#e0e0ff", 800, (.6, 1.6), (.15, .6))]
    for r in (330, 260, 190):
        b.append(f'<ellipse cx="300" cy="470" rx="{r}" ry="{r*.32}" fill="none" stroke="#7c4dff" stroke-opacity=".25" stroke-width="2" transform="rotate(-18 300 470)"/>')
    b.append(glow_text(300, 136, "ORBIT", "Orbitron", 112, "url(#tt)", "#7c4dff", 900, ls=18))
    b.append(text(300, 180, "ROTATION STRATEGY GAME", "Space Mono", 16, "#6060a0", 700, ls=5))
    cs = 98
    x0, y0 = (600 - 4 * cs) / 2, 250
    b.append(f'<g filter="url(#k-drop)">{rect(x0 - 18, y0 - 18, 4 * cs + 36, 4 * cs + 36, "#12121a", 30, "stroke=\"#2a2a40\" stroke-width=\"3\"")}</g>')
    arrows = ["→", "→", "→", "↓", "↑", "→", "↓", "↓", "↑", "↑", "←", "↓", "↑", "←", "←", "←"]
    marbles = {0: "p1", 5: "p1", 10: "p1", 3: "p2", 6: "p2", 12: "p2", 9: "p2", 1: "p1"}
    for k, a in enumerate(arrows):
        r, c = divmod(k, 4)
        cx, cy = x0 + c * cs + cs/2, y0 + r * cs + cs/2
        b.append(f'<circle cx="{cx}" cy="{cy}" r="40" fill="#0f0f1e" stroke="#2a2a40" stroke-width="2.5"/>')
        m = marbles.get(k)
        if m:
            col, dk = ("#00e5ff", "#007a9e") if m == "p1" else ("#ff4081", "#9e1a40")
            b.append(f'<circle cx="{cx}" cy="{cy}" r="31" fill="{dk}"/><circle cx="{cx}" cy="{cy}" r="27" fill="{col}"/>'
                     f'<circle cx="{cx-9}" cy="{cy-9}" r="8" fill="#fff" opacity=".55"/>')
        else:
            b.append(text(cx, cy + 10, a, "Space Mono", 28, "#45457a", 700))
    b.append(text(300, 712, "FOUR IN A ROW · THEN EVERYTHING SPINS", "Space Mono", 15, "#e0e0ff", 700, ls=2))
    b.append(f'<circle cx="230" cy="752" r="12" fill="#00e5ff"/>' + text(300, 760, "vs", "Orbitron", 20, "#6060a0", 700) + '<circle cx="370" cy="752" r="12" fill="#ff4081"/>')
    return svg(d, "".join(b))


def order_up():
    """Diner kitchen: neon sign, brushed-steel ticket rack, paper tickets, order bell."""
    d = (lin("wall", [(0, "#14282e"), (1, "#0b161a")])
         + rad("lamp", [(0, "#ff9a3c"), (1, "#ff9a3c00")], cy="0%", r="60%")
         + lin("steel", [(0, "#d5dde1"), (.6, "#9aa6ad"), (1, "#7d8a92")])
         + lin("groove", [(0, "#20272b"), (1, "#3a454b")])
         + lin("paper", [(0, "#fffaf0"), (1, "#f0e6cf")])
         + rad("dome", [(0, "#ffffff"), (.45, "#c9d2d7"), (1, "#5d686e")], cx="35%", cy="30%"))
    b = [rect(0, 0, 600, 800, "url(#wall)")]
    for y in range(0, 800, 32):
        b.append(f'<rect x="0" y="{y}" width="600" height="2" fill="#000" opacity=".3"/>')
        off = 0 if (y // 32) % 2 == 0 else 32
        b.append("".join(f'<rect x="{x + off}" y="{y}" width="2" height="32" fill="#000" opacity=".3"/>' for x in range(0, 600, 64)))
    b.append(rect(0, 0, 600, 360, "url(#lamp)", 0, 'opacity=".35"'))
    # neon sign
    b.append(text(300, 118, 'Order <tspan fill="#fff3c9" stroke="#ff9a3c">Up!</tspan>', "Titan One", 96, "#ff4b3e", 400, extra='filter="url(#k-glow)" opacity=".9"'))
    b.append(text(300, 118, 'Order <tspan fill="#fff3c9" stroke="#ff9a3c">Up!</tspan>', "Titan One", 96, "#fff6ef", 400, extra='stroke="#ff4b3e" stroke-width="3" paint-order="stroke"'))
    # rack
    rx, ry, rw, rh = 70, 176, 460, 520
    b.append(f'<g filter="url(#k-drop)">{rect(rx, ry, rw, rh, "url(#steel)", 18, "stroke=\"#5f6a70\" stroke-width=\"4\"")}</g>')
    for cx, cy in [(rx + 16, ry + 16), (rx + rw - 16, ry + 16), (rx + 16, ry + rh - 16), (rx + rw - 16, ry + rh - 16)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#e3e9ec" stroke="#4c575d" stroke-width="2"/>')
    def plate(y, label, up):
        tri = (f'<path d="M{208} {y+29} l11 -16 l11 16z" fill="#e23b2e"/>' if up else f'<path d="M{208} {y+13} l11 16 l11 -16z" fill="#e23b2e"/>')
        return rect(196, y, 208, 42, "#fbf3e2", 9, 'stroke="#e23b2e" stroke-width="3"') + tri + text(316, y + 30, label, "Titan One", 22, "#9e1f16")
    b.append(plate(ry - 14, "HEAVIEST", True))
    b.append(plate(ry + rh - 28, "LIGHTEST", False))
    items = ["Watermelon", "Pineapple", "Apple", "Strawberry", "Grape"]
    tape = ["#f2b322", "#f2b322", "#f2b322", "#f2b322", "#f2b322"]
    gy0, gh, gap = ry + 46, 78, 12
    for k, it in enumerate(items):
        y = gy0 + k * (gh + gap)
        b.append(rect(rx + 12, y, rw - 24, gh, "url(#groove)", 12))
        b.append(f'<circle cx="{rx + 42}" cy="{y + gh/2}" r="20" fill="{"#e8b13a" if k == 0 else "#f4ecd8"}" stroke="#8f8266" stroke-width="2"/>')
        b.append(text(rx + 42, y + gh/2 + 9, k + 1, "Titan One", 24, "#2a2420"))
        if k == 2:
            continue  # this ticket is mid-hop
        tx, ty = rx + 72, y + 7
        b.append(f'<g filter="url(#k-drop-s)">{rect(tx, ty, 362, gh - 14, "url(#paper)", 5)}{rect(tx, ty, 14, gh - 14, tape[k], 4)}</g>')
        b.append(text(tx + 30, ty + 42, it, "Red Hat Text", 30, "#2a2420", 700, "start"))
        if k in (0, 4):
            b.append(f'<g transform="rotate(-9 {tx+300} {ty+32})">{rect(tx+250, ty+15, 98, 36, "none", 7, "stroke=\"#227a47\" stroke-width=\"4\"")}'
                     + text(tx + 299, ty + 42, "RIGHT", "Titan One", 22, "#227a47") + "</g>")
    # the hopping ticket + its arc
    y2 = gy0 + 2 * (gh + gap)
    b.append(f'<path d="M150 {y2 + 40} Q 260 {y2 - 70} 360 {y2 - 20}" fill="none" stroke="#e8b13a" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round" opacity=".9"/>')
    b.append(f'<g transform="rotate(-6 330 {y2 - 6})" filter="url(#k-drop)">{rect(170, y2 - 40, 362, 64, "url(#paper)", 5, "stroke=\"#e8b13a\" stroke-width=\"5\"")}{rect(170, y2 - 40, 14, 64, "#f2b322", 4)}'
             + text(200, y2 + 2, "Apple", "Red Hat Text", 30, "#2a2420", 700, "start") + "</g>")
    # order bell
    b.append(f'<g filter="url(#k-drop)"><ellipse cx="520" cy="742" rx="56" ry="10" fill="#3b4246"/><path d="M472 738 a48 46 0 0 1 96 0z" fill="url(#dome)"/><rect x="514" y="682" width="12" height="14" rx="3" fill="#c9d2d7"/></g>')
    b.append(text(240, 750, "Rank it. Bet on it. Ring the bell.", "Red Hat Text", 21, "#eef3f4", 700))
    return svg(d, "".join(b))


def perfect_fit():
    """Molded-plastic pop-up toy: teal tray on a pegboard, chrome wind-up timer, Shrikhand title."""
    d = (rad("pfLamp", [(0, "#ffbf6e"), (1, "#22313f")], cx="20%", cy="0%", r="90%")
         + lin("pfTray", [(0, "#2cc6bb"), (.5, "#14a39b"), (1, "#0f8c84")], x2=.2, y2=1)
         + rad("pfGloss", [(0, "#ffffff"), (1, "#ffffff00")], cx="34%", cy="24%", r="60%")
         + rad("pfFace", [(0, "#fffdf6"), (1, "#ece2cc")])
         + rad("pfBezel", [(0, "#ffffff"), (.45, "#d9dee4"), (.85, "#7d8794"), (1, "#5a636e")], cx="38%", cy="30%", r="80%")
         + '<pattern id="pfPeg" width="30" height="30" patternUnits="userSpaceOnUse"><circle cx="15" cy="16" r="4" fill="#ffffff" opacity=".07"/><circle cx="15" cy="15" r="3.8" fill="#121a23"/></pattern>'
         + '<filter id="pfIn" x="-20%" y="-20%" width="140%" height="140%"><feOffset in="SourceAlpha" dy="5"/><feGaussianBlur stdDeviation="2.5" result="b"/>'
           '<feComposite in="SourceAlpha" in2="b" operator="arithmetic" k2="-1" k3="1" result="i"/><feFlood flood-color="#000" flood-opacity=".8"/>'
           '<feComposite in2="i" operator="in" result="s"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="s"/></feMerge></filter>')
    b = [rect(0, 0, 600, 800, "#22313f"), rect(0, 0, 600, 800, "url(#pfLamp)", 0, 'opacity=".45"'), rect(0, 0, 600, 800, "url(#pfPeg)")]
    # title
    b.append(text(300, 128, "Perfect Fit", "Shrikhand", 92, "#063f3b", extra='transform="translate(0,7)"'))
    b.append(text(300, 128, "Perfect Fit", "Shrikhand", 92, "#fbf3e2"))
    b.append(text(300, 172, "Fit every shape before the board pops!", "Atkinson Hyperlegible", 22, "#e9dcc2", 700))
    # tray
    b.append(rect(64, 214, 472, 26, "#9aa4af", 13, 'stroke="#5c656f" stroke-width="2"'))
    b.append(rect(40, 238, 520, 470, "#0b6762", 36))
    b.append(f'<g filter="url(#k-drop)">{rect(40, 228, 520, 470, "url(#pfTray)", 36)}</g>')
    b.append(rect(40, 228, 520, 200, "url(#pfGloss)", 36, 'opacity=".18"'))
    shapes = ["circle", "star", "tri", "square", "hex", "heart", "cross", "diamond", "square"]
    cols = {0: "#e8453c", 1: "#f5b300", 3: "#2f7ff0", 5: "#e84393", 6: "#8b5cf6", 8: "#ff7a1a"}
    rims = ["#e8453c", "#f5b300", "#38cf6d", "#2f7ff0", "#ff7a1a", "#e84393", "#8b5cf6", "#2cc6bb", "#ff7a1a"]
    for k, sh in enumerate(shapes):
        r_, c = divmod(k, 3)
        cx, cy = 150 + c * 150, 320 + r_ * 140
        b.append(f'<g filter="url(#pfIn)">{_shape(sh, cx, cy, 48, "#063f3b", rims[k])}</g>')
        col = cols.get(k)
        if col:
            b.append(f'<g filter="url(#k-drop-s)">{_shape(sh, cx, cy, 44, col, "#ffffff55")}</g>')
            b.append(_shape(sh, cx, cy, 44, "url(#pfGloss)", "none").replace('fill="url', 'opacity=".55" fill="url'))
            b.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{col}" stroke="#00000044" stroke-width="2"/>')
    # loose piece in flight toward its hole
    b.append('<path d="M500 640 Q 560 470 462 352" fill="none" stroke="#fbf3e2" stroke-width="3" stroke-dasharray="4 9" opacity=".7"/>')
    b.append(f'<g filter="url(#k-drop)" transform="rotate(-18 505 690)">{_shape("tri", 505, 690, 56, "#38cf6d", "#ffffff66")}</g>')
    # chrome kitchen timer
    b.append('<circle cx="122" cy="690" r="88" fill="#4b535d"/><circle cx="122" cy="684" r="88" fill="url(#pfBezel)"/>'
             '<circle cx="122" cy="684" r="72" fill="url(#pfFace)"/>'
             '<path d="M122 684 L122 626 A58 58 0 0 1 172 713 Z" fill="#ff4b3e" opacity=".92"/>'
             '<circle cx="122" cy="684" r="18" fill="#c8ced6" stroke="#6c7682" stroke-width="2"/>'
             '<path d="M114 592 L130 592 L122 608 Z" fill="#ff4b3e"/>')
    b.append(rect(0, 752, 600, 48, "#4a311c"))
    b.append(footer("TEAMS OR SOLO \u00b7 SHAPES \u00b7 AGAINST THE CLOCK", "Atkinson Hyperlegible", "#e9dcc2", 15, 3, 782))
    return svg(d, "".join(b))


def _shape(kind, cx, cy, r, fill, stroke):
    a = f'fill="{fill}" stroke="{stroke}" stroke-width="3"'
    if kind == "circle":
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" {a}/>'
    if kind == "square":
        return f'<rect x="{cx-r*.85}" y="{cy-r*.85}" width="{r*1.7}" height="{r*1.7}" rx="6" {a}/>'
    if kind == "tri":
        return f'<polygon points="{cx},{cy-r} {cx+r},{cy+r*.8} {cx-r},{cy+r*.8}" {a}/>'
    if kind == "hex":
        return f'<polygon points="{hexpts(cx, cy, r)}" {a}/>'
    if kind == "diamond":
        return f'<polygon points="{cx},{cy-r} {cx+r*.75},{cy} {cx},{cy+r} {cx-r*.75},{cy}" {a}/>'
    if kind == "star":
        p = " ".join(f"{cx + (r if i%2==0 else r*.45)*math.cos(math.radians(i*36-90)):.1f},{cy + (r if i%2==0 else r*.45)*math.sin(math.radians(i*36-90)):.1f}" for i in range(10))
        return f'<polygon points="{p}" {a}/>'
    if kind == "cross":
        w = r * .38
        return f'<path d="M{cx-w} {cy-r} h{2*w} v{r-w} h{r-w} v{2*w} h-{r-w} v{r-w} h-{2*w} v-{r-w} h-{r-w} v-{2*w} h{r-w} Z" {a}/>'
    if kind == "heart":
        return f'<path d="M{cx} {cy+r*.85} C {cx-r*1.4} {cy-r*.1} {cx-r*.6} {cy-r*1.1} {cx} {cy-r*.35} C {cx+r*.6} {cy-r*1.1} {cx+r*1.4} {cy-r*.1} {cx} {cy+r*.85} Z" {a}/>'
    if kind == "moon":
        return f'<path d="M{cx+r*.3} {cy-r} A {r} {r} 0 1 0 {cx+r*.3} {cy+r} A {r*.75} {r*.75} 0 1 1 {cx+r*.3} {cy-r} Z" {a}/>'


def problem_solvers():
    # inventor's workshop: pegboard wall, birch drafting board, blueprint, brass stopwatch, gear tokens
    d = (lin("ps-wall", [(0, "#34291f"), (1, "#1b140e")]) + rad("ps-lamp", [(0, "#ffb868"), (1, "#ffb868")], "20%", "0%", "80%")
         + lin("ps-birch", [(0, "#efd7a8"), (.5, "#d9b77e"), (1, "#ad8952")])
         + lin("ps-bp", [(0, "#2559a3"), (.6, "#1e5096"), (1, "#123563")], 1, 1)
         + rad("ps-bezel", [(0, "#fff2b8"), (.4, "#d9ac48"), (1, "#7e5d19")], "38%", "30%", "80%")
         + rad("ps-face", [(0, "#fffdf4"), (.85, "#efe3c4"), (1, "#d4c294")], "45%", "38%", "75%")
         + lin("ps-gold", [(0, "#fff0b0"), (.45, "#e2b54a"), (1, "#8a6418")]) + lin("ps-silver", [(0, "#ffffff"), (.5, "#bcc4cc"), (1, "#66707a")])
         + '<pattern id="ps-holes" width="30" height="30" patternUnits="userSpaceOnUse"><circle cx="15" cy="15" r="4" fill="#0b0805"/></pattern>'
         + '<pattern id="ps-grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#c8e1ff" stroke-opacity=".14" stroke-width="1"/></pattern>'
         + '<pattern id="ps-grid2" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100 0H0V100" fill="none" stroke="#c8e1ff" stroke-opacity=".28" stroke-width="2"/></pattern>'
         + '<radialGradient id="ps-lampg" cx="20%" cy="0%" r="85%"><stop offset="0" stop-color="#ffb868" stop-opacity=".32"/><stop offset="1" stop-color="#ffb868" stop-opacity="0"/></radialGradient>')
    def gear(cx, cy, r, n, fill, stroke):
        p = []
        st = 2 * math.pi / n
        for k in range(n):
            a = k * st - math.pi / 2
            for q, o in ((r * .83, 0), (r, .16), (r, .44), (r * .83, .6)):
                p.append(f"{cx + q*math.cos(a + st*o):.1f},{cy + q*math.sin(a + st*o):.1f}")
        return f'<polygon points="{" ".join(p)}" fill="{fill}" stroke="{stroke}" stroke-width="2.5" stroke-linejoin="round"/>'
    b = [rect(0, 0, 600, 800, "url(#ps-wall)"), rect(0, 0, 600, 800, "url(#ps-holes)"), rect(0, 0, 600, 800, "url(#ps-lampg)")]
    # drafting board
    b.append(f'<g filter="url(#k-drop)">{rect(28, 44, 544, 716, "#5d4227", 22)}{rect(36, 52, 528, 700, "url(#ps-birch)", 18)}</g>')
    b.append("".join(rect(36, 60 + i * 23, 528, 1.5, "#7a5428", 0, 'opacity=".12"') for i in range(30)))
    for x in (150, 380):
        b.append(f'<g filter="url(#k-drop-s)">{rect(x, 30, 70, 30, "#c9d0d7", 8)}<circle cx="{x+35}" cy="45" r="7" fill="#6b737c"/></g>')
    # blueprint
    b.append(f'<g transform="rotate(-2 300 290)" filter="url(#k-drop)">{rect(64, 88, 472, 400, "url(#ps-bp)", 4)}'
             f'{rect(64, 88, 472, 400, "url(#ps-grid)", 4)}{rect(64, 88, 472, 400, "url(#ps-grid2)", 4)}'
             f'{rect(78, 102, 444, 372, "none", 2, "stroke=\"#dcecff\" stroke-opacity=\".5\" stroke-width=\"2\"")}'
             + text(300, 216, "Problem", "Alfa Slab One", 84, "#f1f7ff")
             + text(300, 306, "Solvers", "Alfa Slab One", 84, "#f1f7ff")
             + text(300, 352, "Silly machines for everyday problems", "Outfit", 21, "#a9cdfa", 600)
             + '<g fill="none" stroke="#dcecff" stroke-opacity=".6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'
               '<path d="M118 446c-14-8-19-27-8-41s35-14 45 2-2 32-11 40v9h-26z" stroke-dasharray="5 5"/><path d="M120 462h22"/>'
               '<circle cx="214" cy="430" r="26"/><circle cx="214" cy="430" r="9"/><path d="M214 396v-6M214 470v-6M248 430h6M174 430h6"/>'
               '<path d="M280 456h120M280 450v12M400 450v12"/></g>'
             + rect(420, 404, 100, 64, "none", 0, 'stroke="#dcecff" stroke-opacity=".6" stroke-width="2"')
             + text(470, 424, "No.", "Outfit", 14, "#a9cdfa", 600) + text(470, 458, "042", "Alfa Slab One", 28, "#f1f7ff") + "</g>")
    # stopwatch
    ticks = "".join(f'<line x1="{430 + 74*math.sin(math.radians(i*30)):.1f}" y1="{612 - 74*math.cos(math.radians(i*30)):.1f}" x2="{430 + 84*math.sin(math.radians(i*30)):.1f}" y2="{612 - 84*math.cos(math.radians(i*30)):.1f}" stroke="#3a2e1e" stroke-width="4" stroke-linecap="round"/>' for i in range(12))
    b.append(f'<g filter="url(#k-drop)">{rect(414, 500, 32, 22, "#d5a640", 6)}<circle cx="430" cy="612" r="104" fill="url(#ps-bezel)"/><circle cx="430" cy="612" r="92" fill="url(#ps-face)"/>'
             f'<path d="M430 542 A70 70 0 1 1 369.4 577" fill="none" stroke="#3a9e58" stroke-width="12" stroke-linecap="round"/>{ticks}'
             f'<path d="M430 622 L425 612 L374 578 L433 606Z" fill="#b5502a"/><circle cx="430" cy="612" r="9" fill="url(#ps-bezel)"/></g>')
    b.append(text(430, 662, "4:00", "Alfa Slab One", 26, "#2b2117"))
    # gear tokens
    b.append(f'<g filter="url(#k-drop-s)">{gear(140, 610, 58, 12, "url(#ps-gold)", "#6b4d10")}<circle cx="140" cy="610" r="36" fill="none" stroke="#000" stroke-opacity=".2" stroke-width="3"/></g>')
    b.append(text(140, 622, "100", "Alfa Slab One", 32, "#3a2a08"))
    b.append(f'<g filter="url(#k-drop-s)">{gear(254, 664, 44, 12, "url(#ps-silver)", "#4a525b")}<circle cx="254" cy="664" r="27" fill="none" stroke="#000" stroke-opacity=".2" stroke-width="3"/></g>')
    b.append(text(254, 674, "50", "Alfa Slab One", 27, "#2f3740"))
    # steel rule
    b.append(rect(56, 724, 488, 16, "#c9d0d7", 3) + "".join(rect(60 + i * 16, 724, 1.5, 6 if i % 5 else 10, "#333", 0) for i in range(30)))
    return svg(d, "".join(b))


def question_mark():
    # Library card catalog after hours: oak drawers with brass label frames, typed index cards, lamp glow.
    d = (lin("qm-wall", [(0, "#17130f"), (1, "#2a2018")]) + lin("qm-oak", [(0, "#b07a44"), (.55, "#90602f"), (1, "#764b22")])
         + lin("qm-brass", [(0, "#f7e3a4"), (.3, "#d9b45c"), (.7, "#b88d34"), (1, "#8a6420")])
         + rad("qm-glow", [(0, "rgba(255,196,110,.45)"), (1, "rgba(255,196,110,0)")], "50%", "45%", "60%"))
    b = [rect(0, 0, 600, 800, "url(#qm-wall)")]
    rr = random.Random(9)
    for x0 in (0, 520):
        b.append(rect(x0, 0, 80, 800, "#3a2616"))
        for y in range(40, 800, 130):
            x = x0 + 6
            while x < x0 + 74:
                bw = 8 + rr.random() * 9; bh = 70 + rr.random() * 40
                b.append(rect(x, y + 110 - bh, bw, bh, rr.choice(["#5b2a22", "#2f4a3a", "#3a3456", "#7a5a2a"]), 1.5))
                x += bw + 1.5
            b.append(rect(x0, y + 110, 80, 8, "rgba(0,0,0,.4)"))
    b.append(rect(0, 0, 600, 800, "url(#qm-glow)"))
    b.append(text(300, 118, "Question Mark", "Fjalla One", 84, "#f4e8d0", extra='filter="url(#k-drop)"'))
    b.append(text(300, 164, "open a drawer, guess the answer", "Karla", 24, "#e2bf62", 800))
    cx0, cy0, cw, ch = 70, 210, 460, 430
    b.append(rect(cx0, cy0 + 14, cw, ch, "#2c1a0b", 14))
    b.append(rect(cx0, cy0, cw, ch, "url(#qm-oak)", 14, 'filter="url(#k-drop)"'))
    b.append(rect(cx0 + 130, cy0 + 14, 200, 40, "url(#qm-brass)", 6) + rect(cx0 + 146, cy0 + 20, 168, 28, "#f3ecd8", 3)
             + text(300, cy0 + 42, "Geography", "Fjalla One", 22, "#2b2117"))
    words = {1: "is", 4: "ocean?"}
    dw, dh, gx, gy = 128, 100, 16, 18
    k = 0
    for r in range(3):
        for c in range(3):
            x = cx0 + 22 + c * (dw + gx); y = cy0 + 74 + r * (dh + gy)
            if k in words:
                b.append(f'<g transform="rotate({(-2 if k == 1 else 1.5)} {x + dw/2} {y + dh/2})">' + rect(x - 3, y - 3, dw + 6, dh + 6, "#f3ecd8", 3, 'filter="url(#k-drop-s)"')
                         + f'<line x1="{x}" y1="{y + 26}" x2="{x + dw}" y2="{y + 26}" stroke="#d1352b" stroke-width="1.5"/>'
                         + "".join(f'<line x1="{x}" y1="{y + 26 + 16 * m}" x2="{x + dw}" y2="{y + 26 + 16 * m}" stroke="rgba(70,120,190,.3)" stroke-width="1"/>' for m in range(1, 5))
                         + text(x + 10, y + 18, str(k + 1), "Courier Prime", 14, "#d1352b", 700, "start")
                         + text(x + dw / 2, y + 66, words[k], "Courier Prime", 30 if len(words[k]) < 4 else 26, "#1d1813", 700) + '</g>')
            else:
                b.append(rect(x, y + 5, dw, dh, "#3e2510", 7) + rect(x, y, dw, dh, "url(#qm-oak)", 7, 'stroke="rgba(0,0,0,.25)" stroke-width="2"')
                         + rect(x + 30, y + 16, dw - 60, 40, "url(#qm-brass)", 4) + rect(x + 36, y + 21, dw - 72, 30, "#f3ecd8", 2)
                         + text(x + dw / 2, y + 45, str(k + 1), "Fjalla One", 26, "#2b2117")
                         + f'<path d="M{x + 44} {y + 68} h40 a20 14 0 0 1 -40 0z" fill="url(#qm-brass)"/>')
            k += 1
    b.append(f'<g transform="rotate(-9 440 660)">' + rect(330, 615, 230, 84, "rgba(250,242,226,.92)", 10, 'stroke="#2e9e5b" stroke-width="6"')
             + rect(338, 623, 214, 68, "none", 6, 'stroke="#2e9e5b" stroke-width="2"') + text(445, 676, "Solved", "Fjalla One", 52, "#2e9e5b") + '</g>')
    b.append(text(300, 760, "Call a number. Open a drawer.", "Karla", 24, "#f4e8d0", 800))
    return svg(d, "".join(b))

def record_breaker():
    d = (lin("rbsky", [(0, "#0b0a20"), (.6, "#1d1645"), (1, "#4b2a58")]) + lin("rbpost", [(0, "#c9b38a"), (.35, "#f6ead0"), (1, "#d8c49a")], 1, 0)
         + rad("rbbell", [(0, "#fff8d0"), (.3, "#f6d77a"), (.65, "#d4a63a"), (1, "#7d5a14")], cx="38%", cy="30%")
         + lin("rbwood", [(0, "#a8693c"), (.45, "#7a4a2a"), (1, "#4a2a16")])
         + '<pattern id="rbline" width="20" height="20" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="20" fill="#ffcf4a"/><rect x="10" width="10" height="20" fill="#d6332f"/></pattern>')
    b = [rect(0, 0, 600, 800, "url(#rbsky)"), stars(31, 70, y1=520)]
    # ferris wheel + tent silhouettes
    b.append('<g fill="none" stroke="#2a2152" stroke-width="6"><circle cx="520" cy="560" r="170"/>' + "".join(
        f'<line x1="520" y1="560" x2="{520 + 170*math.cos(k*math.pi/6):.0f}" y2="{560 + 170*math.sin(k*math.pi/6):.0f}" stroke-width="3"/>' for k in range(12)) + '</g>')
    b.append('<path d="M0 800 L0 640 L90 560 L180 640 L180 800 Z" fill="#140f2c"/><path d="M90 560 l0 -30 l26 9 l-26 9" fill="#d6332f"/>')
    b.append(rect(0, 760, 600, 40, "#2a1c10"))
    # string lights
    b.append('<path d="M-10 40 Q300 150 610 40" fill="none" stroke="#000" stroke-width="2" opacity=".7"/>')
    for k in range(1, 16):
        t = k / 16; x = (1-t)**2*-10 + 2*(1-t)*t*300 + t*t*610; y = (1-t)**2*40 + 2*(1-t)*t*150 + t*t*40
        col = "#ff7a6b" if k % 3 == 0 else "#ffd36b"
        b.append(f'<circle cx="{x:.0f}" cy="{y+8:.0f}" r="9" fill="{col}" filter="url(#k-glow-s)"/><circle cx="{x:.0f}" cy="{y+8:.0f}" r="5" fill="{col}"/>')
    # title sign
    b.append(f'<g filter="url(#k-drop)">{rect(40, 96, 520, 170, "url(#rbwood)", 18)}</g>')
    for cx, cy in [(56, 112), (544, 112), (56, 250), (544, 250)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="url(#rbbell)"/>')
    for y, s in [(178, "RECORD"), (248, "BREAKER")]:
        b.append(text(300, y + 5, s, "Bungee", 74, "#8e1b18"))
        b.append(text(300, y, s, "Bungee", 74, "#efe2c4"))
    # tower
    b.append(f'<g filter="url(#k-drop)">{rect(150, 330, 84, 430, "#d6332f", 10)}{rect(160, 338, 64, 422, "url(#rbpost)", 6)}</g>')
    b.append(rect(189, 330, 6, 430, "#9a9aa2"))
    b.append(f'<path d="M144 336 Q144 272 192 272 Q240 272 240 336 Z" fill="url(#rbbell)" filter="url(#k-drop-s)"/><circle cx="192" cy="268" r="9" fill="url(#rbbell)"/>')
    for k in range(7):
        y = 730 - k * 58
        b.append(rect(150, y - 4, 84, 8, "#d4a63a", 4) + text(130, y + 9, k + 1, "Bungee", 22, "#efe2c4", anchor="end"))
    pucks = [(0, "🦁", "#f2b322", "1.26"), (1, "🦉", "#4a86ff", "2.84"), (2, "🦊", "#ff7a2e", "4.73")]
    for k, em, col, val in pucks:
        y = 730 - k * 58
        b.append(f'<g filter="url(#k-drop-s)">{rect(244, y - 24, 190, 48, "#efe2c4", 9, f"stroke=\"{col}\" stroke-width=\"4\"")}</g>' + text(262, y + 12, val, "Bungee", 30, "#2a1a12", anchor="start") + text(392, y + 10, "m", "Figtree", 18, "#6b4f30", 800))
        b.append(f'<circle cx="192" cy="{y}" r="27" fill="{col}" filter="url(#k-drop-s)"/><circle cx="184" cy="{y-9}" r="9" fill="#fff" opacity=".45"/>' + emoji(192, y + 11, em, 30))
    # record line
    ly = 730 - 2.5 * 58
    b.append(rect(118, ly - 7, 360, 14, "url(#rbline)", 7, 'stroke="#5c0d0a" stroke-width="2"'))
    b.append(f'<g filter="url(#k-drop-s)">{rect(268, ly - 50, 230, 38, "#b4231e", 9)}</g>' + text(383, ly - 23, "RECORD: 6.31 m", "Bungee", 18, "#fff6e6"))
    # falling puck
    b.append(f'<g transform="translate(470 470) rotate(28)"><g filter="url(#k-drop)">{rect(-10, -22, 120, 44, "#ffd2c8", 8, "stroke=\"#c41d16\" stroke-width=\"4\"")}</g>' + text(50, 11, "12.4", "Bungee", 26, "#2a1a12") + '<circle cx="-26" cy="0" r="26" fill="#22c19a"/>' + emoji(-26, 11, "🐼", 28) + '</g>')
    for sx, sy, r in [(420, 430, 20), (445, 520, -35), (520, 420, 60), (400, 500, 10)]:
        b.append(f'<rect x="{sx}" y="{sy}" width="22" height="5" fill="#a8693c" transform="rotate({r} {sx} {sy})"/>')
    # stamp
    b.append('<g transform="translate(430 360) rotate(-10)"><rect x="-120" y="-46" width="240" height="92" rx="12" fill="#fff5e6" opacity=".92" stroke="#c41d16" stroke-width="7"/><rect x="-108" y="-34" width="216" height="68" rx="6" fill="none" stroke="#c41d16" stroke-width="2"/>' + text(0, 22, "NO WAY!", "Bungee", 44, "#c41d16") + '</g>')
    b.append(text(300, 790, "How high dare you go?", "Figtree", 22, "#f4ead2", 800))
    return svg(d, "".join(b))


def resistance():
    D = "Saira Extra Condensed"
    d = (lin("rsoak", [(0, "#4a2f1a"), (1, "#22150b")])
         + rad("rslamp", [(0, "#ffd08a"), (1, "#ffd08a")], cx="45%", cy="45%")
         + '<radialGradient id="rspool" cx="48%" cy="48%" r="60%"><stop offset="0" stop-color="#ffce82" stop-opacity=".38"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>'
         + rad("rspin", [(0, "#ff8a80"), (.35, "#e0473f"), (1, "#7c1410")], cx="34%", cy="28%")
         + rad("rsbrass", [(0, "#fff3c4"), (.4, "#d8ae52"), (1, "#6e5017")], cx="34%", cy="28%"))
    b = [rect(0, 0, 600, 800, "url(#rsoak)")]
    for x in range(0, 600, 7):
        b.append(f'<line x1="{x}" y1="0" x2="{x + 3}" y2="800" stroke="#000" stroke-opacity="{.05 + (x * 37 % 11) / 120:.3f}" stroke-width="1.5"/>')
    for x in (150, 300, 450):
        b.append(f'<line x1="{x}" y1="0" x2="{x}" y2="800" stroke="#000" stroke-opacity=".45" stroke-width="2"/>')
    b.append(rect(0, 0, 600, 800, "url(#rspool)"))
    # map
    r = random.Random(5)
    m = [f'<g transform="translate(46 300) rotate(-3)" filter="url(#k-drop)">', rect(0, 0, 510, 400, "#e8dcc0", 4)]
    y = 18
    while y < 400:
        m.append(f'<line x1="0" y1="{y}" x2="510" y2="{y + r.uniform(-6, 6):.0f}" stroke="#d3c29e" stroke-width="4"/>'); y += r.randint(34, 52)
    x = 22
    while x < 510:
        m.append(f'<line x1="{x}" y1="0" x2="{x + r.uniform(-8, 8):.0f}" y2="400" stroke="#d3c29e" stroke-width="4"/>'); x += r.randint(44, 66)
    m.append('<path d="M6 386 L504 34" stroke="#c9b48a" stroke-width="12"/><path d="M17 300 C 120 260, 200 360, 330 320 S 470 250, 493 290" stroke="#9fbcb7" stroke-width="34" fill="none"/>')
    m.append('<path d="M17 300 C 120 260, 200 360, 330 320 S 470 250, 493 290" stroke="#b9d0cb" stroke-width="20" fill="none"/>')
    sites = [(70, 250), (170, 110), (265, 240), (360, 105), (440, 230)]
    dd = f"M{sites[0][0]} {sites[0][1]}" + "".join(f" Q{(a[0]+c[0])/2} {max(a[1], c[1]) + 30} {c[0]} {c[1]}" for a, c in zip(sites, sites[1:]))
    m.append(f'<path d="{dd}" transform="translate(2 5)" stroke="#000" stroke-opacity=".25" stroke-width="5" fill="none"/><path d="{dd}" stroke="#a8221d" stroke-width="4" fill="none"/>')
    # scorch at site 2 (fail), flags at 1 and 3
    m.append('<circle cx="170" cy="110" r="62" fill="#3a1a0a" opacity=".35" filter="url(#k-glow)"/>')
    for k, (sx, sy) in enumerate(sites):
        done = k < 3
        m.append(f'<circle cx="{sx}" cy="{sy}" r="15" fill="url(#{"rsbrass" if done else "rspin"})" filter="url(#k-drop-s)"/>')
    for sx, sy in (sites[0], sites[2]):
        m.append(f'<g filter="url(#k-drop-s)"><rect x="{sx - 2}" y="{sy - 86}" width="4" height="86" fill="#e9d29a" stroke="#6e5017"/><path d="M{sx + 2} {sy - 84} C {sx + 26} {sy - 92}, {sx + 40} {sy - 76}, {sx + 74} {sy - 84} L {sx + 66} {sy - 64} L {sx + 74} {sy - 44} C {sx + 40} {sy - 36}, {sx + 26} {sy - 52}, {sx + 2} {sy - 44} Z" fill="#2f7fe0" stroke="#173d7a" stroke-width="2"/></g>')
    m.append('<g transform="translate(176 64) rotate(-9)"><rect x="-74" y="-26" width="148" height="52" rx="7" fill="#fff4e8" opacity=".55" stroke="#c62f2a" stroke-width="5"/>' + text(0, 16, "FAILED", D, 40, "#c62f2a", 900, ls=2) + '</g>')
    # current mission ring + team pawns
    m.append('<circle cx="360" cy="105" r="30" fill="none" stroke="#e8c264" stroke-width="5"/>')
    for k, (col, ini) in enumerate([("#f2a81d", "An"), ("#1fb3a3", "Bru"[:2]), ("#8e5bd8", "Ca")]):
        px = 318 + k * 42
        m.append(f'<g filter="url(#k-drop-s)"><circle cx="{px}" cy="52" r="19" fill="{col}"/><circle cx="{px - 6}" cy="45" r="6" fill="#fff" opacity=".5"/></g>' + text(px, 60, ini, D, 20, "#fff" if k else "#2a2118", 900))
    for tx, ty in ((14, 14), (496, 14), (14, 386), (496, 386)):
        m.append(f'<circle cx="{tx}" cy="{ty}" r="9" fill="url(#rsbrass)"/>')
    m.append('</g>')
    b.append("".join(m))
    # title
    b.append(text(300, 116, "The", D, 64, "#f3e7c9", 700))
    b.append(text(303, 252, "Resistance", D, 168, "#000", 900, extra='opacity=".35"'))
    b.append(text(300, 246, "Resistance", D, 168, "#f3e7c9", 900))
    b.append('<rect x="210" y="262" width="180" height="6" rx="3" fill="#c62f2a"/>')
    # lamp glow corner + footer
    b.append(text(300, 772, "Who can you trust?", "Libre Franklin", 26, "#f3e7c9", 800))
    return svg(d, "".join(b))


def reveal_it():
    D, U = "Alfa Slab One", "Figtree"
    d = (lin("rsky", [(0, "#1d1630"), (.45, "#43284a"), (.75, "#8f4a45"), (1, "#e08a4c")])
         + rad("rsun", [(0, "#ffcf7a"), (.35, "#ffcf7a80"), (1, "#ffcf7a00")], cx="50%", cy="50%", r="50%")
         + lin("rwood", [(0, "#b98b5a"), (.6, "#9b6d41"), (1, "#86592f")])
         + lin("rsoil", [(0, "#9a6a40"), (.12, "#8a5a35"), (.125, "#7a4a2b"), (.31, "#6d4026"), (.315, "#80502f"), (.52, "#74472a"),
                         (.525, "#5f3820"), (.74, "#6a3f24"), (.745, "#57321c"), (1, "#4b2b17")])
         + rad("rplaster", [(0, "#f6eedb"), (1, "#e4d5b4")], cy="45%"))
    b = [rect(0, 0, 600, 800, "url(#rsky)"), stars(31, 60, "#fff6e0", 330, (0.6, 1.8), (.3, .9))]
    b.append('<circle cx="430" cy="640" r="220" fill="url(#rsun)"/><circle cx="430" cy="640" r="46" fill="#ffcf7a"/>')
    b.append('<path d="M0 800 L0 600 L40 560 L160 556 L190 600 L260 598 L300 540 L420 536 L450 590 L540 586 L570 548 L600 546 L600 800Z" fill="#3b2438"/>')
    b.append('<path d="M0 800 L0 680 L70 650 L200 654 L230 690 L380 688 L420 650 L600 660 L600 800Z" fill="#6c3d2c"/>')
    b.append('<path d="M0 760 C140 730 260 780 380 750 C470 728 540 760 600 740 L600 800 L0 800Z" fill="#a06b3f"/>')
    b.append(text(302, 126, "Reveal It!", D, 92, "#000", extra='opacity=".35"'))
    b.append(text(300, 120, "Reveal It!", D, 92, "#f3d88a"))
    b.append(text(300, 166, "Dig up the hidden picture", U, 26, "#f7eedb", 800))
    # dig pit
    n, cs = 4, 104
    x0, y0 = (600 - n * cs) / 2, 214
    b.append(f'<g filter="url(#k-drop)">{rect(x0 - 30, y0 - 30, n*cs + 60, n*cs + 60, "url(#rwood)", 12)}</g>')
    for k in range(9):
        b.append(f'<rect x="{x0 - 30}" y="{y0 - 30 + 14 + k * 54}" width="{n*cs + 60}" height="2" fill="#46240c" opacity=".18"/>')
    b.append(rect(x0 - 8, y0 - 8, n*cs + 16, n*cs + 16, "#2e1b0f", 6))
    b.append(f'<clipPath id="rcl"><rect x="{x0}" y="{y0}" width="{n*cs}" height="{n*cs}"/></clipPath>')
    b.append(f'<g clip-path="url(#rcl)">{rect(x0, y0, n*cs, n*cs, "url(#rplaster)")}{emoji(300, y0 + n*cs/2 + 118, "🦒", 340)}</g>')
    openc = {1, 5, 6, 9}
    import random as _r
    rr = _r.Random(5)
    for k in range(n * n):
        if k in openc:
            continue
        r, c = divmod(k, n)
        x, y = x0 + c * cs, y0 + r * cs
        g = [f'<svg x="{x}" y="{y}" width="{cs}" height="{cs}" viewBox="{c*cs} {r*cs} {cs} {cs}" preserveAspectRatio="none"><rect x="0" y="0" width="{n*cs}" height="{n*cs}" fill="url(#rsoil)"/></svg>']
        for _ in range(3):
            g.append(f'<circle cx="{x + rr.uniform(14, cs-14):.0f}" cy="{y + rr.uniform(14, cs-14):.0f}" r="{rr.uniform(2.5, 5):.1f}" fill="#b38a64"/>')
        g.append(rect(x, y, cs, 3, "#ffdeb4", 0, 'opacity=".25"') + rect(x, y + cs - 5, cs, 5, "#000", 0, 'opacity=".28"'))
        g.append(text(x + cs/2, y + cs/2 + 15, k + 1, D, 42, "#000", extra='opacity=".45"') + text(x + cs/2, y + cs/2 + 13, k + 1, D, 42, "#ffe8c4", extra='opacity=".85"'))
        b.append("".join(g))
    for k in range(1, n):
        p = x0 + k * cs
        b.append(f'<line x1="{x0 - 22}" y1="{y0 + k*cs}" x2="{x0 + n*cs + 22}" y2="{y0 + k*cs}" stroke="#efe3c2" stroke-width="2.5"/>')
        b.append(f'<line x1="{p}" y1="{y0 - 22}" x2="{p}" y2="{y0 + n*cs + 22}" stroke="#efe3c2" stroke-width="2.5"/>')
        for qx, qy in ((x0 - 22, y0 + k*cs), (x0 + n*cs + 22, y0 + k*cs), (p, y0 - 22), (p, y0 + n*cs + 22)):
            b.append(f'<circle cx="{qx}" cy="{qy}" r="7" fill="#6e4a2a" stroke="#3e2714" stroke-width="2"/>')
    for cx, cy in ((x0 - 18, y0 - 18), (x0 + n*cs + 18, y0 - 18), (x0 - 18, y0 + n*cs + 18), (x0 + n*cs + 18, y0 + n*cs + 18)):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#e0bb5f" stroke="#6e5418" stroke-width="2"/>')
    # a block mid-flight
    b.append(f'<g transform="translate(548 196) rotate(28) scale(.8)" filter="url(#k-drop-s)"><rect x="-38" y="-38" width="76" height="76" rx="4" fill="#7a4a2b"/><rect x="-38" y="-38" width="76" height="12" fill="#8a5a35"/>{text(0, 13, 2, D, 34, "#ffe8c4")}</g>')
    # brass label
    b.append(f'<g filter="url(#k-drop-s)">{rect(150, 694, 300, 62, "#d0aa4f", 8)}{rect(150, 694, 300, 4, "#f4dc93", 2)}</g>')
    b.append(text(300, 737, "What is it?", D, 32, "#3b2a0c"))
    return svg(d, "".join(b))


COVERS = {
    "letter-swap": letter_swap, "letter-battle": lexicon_duel, "linking-park": linking_park, "mastermind": mastermind,
    "maze-race": maze_race, "minefield": minefield, "mistake-hunters": mistake_hunters, "orbit": orbit, "order-up": order_up,
    "perfect-fit": perfect_fit, "problem-solvers": problem_solvers, "question-mark": question_mark,
    "record-breaker": record_breaker, "resistance": resistance, "reveal-it": reveal_it,
}
