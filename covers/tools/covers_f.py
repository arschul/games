"""Batch F covers."""
import math, random
from kit import *


def trivia_badges():
    D, U = "Graduate", "Hanken Grotesk"
    d = (lin("tsky", [(0, "#0b1622"), (.6, "#16302f"), (1, "#2a3a2c")])
         + rad("tfire", [(0, "#ff963c55"), (1, "#ff963c00")], cx="50%", cy="100%", r="70%")
         + lin("tsash", [(0, "#2a5fc4"), (1, "#173a80")], x2=1, y2=1)
         + lin("taida", [(0, "#f1ebdb"), (1, "#dcd2b9")]))
    rr = random.Random(9)
    b = [rect(0, 0, 600, 800, "url(#tsky)"), stars(17, 70, "#fff", 380, (0.6, 1.7), (.25, .8))]
    for col, base, hgt in (("#1a3a32", 470, 120), ("#132f29", 560, 150), ("#0f2622", 650, 190)):
        x = -40
        g = []
        while x < 640:
            h = hgt * rr.uniform(.7, 1.25); w = h * .42; y = base + rr.uniform(0, 30)
            g.append(f'<path d="M{x} {y-h} l{w*.5:.0f} {h*.35:.0f} h-{w*.18:.0f} l{w*.38:.0f} {h*.3:.0f} h-{w*.2:.0f} l{w*.5:.0f} {h*.35:.0f} h-{w*2:.0f} l{w*.5:.0f} -{h*.35:.0f} h-{w*.2:.0f} l{w*.38:.0f} -{h*.3:.0f} h-{w*.18:.0f}z"/>')
            x += w * rr.uniform(.9, 1.6)
        b.append(f'<g fill="{col}">' + "".join(g) + f'<rect x="0" y="{base+20}" width="600" height="400"/></g>')
    b.append(rect(0, 0, 600, 800, "url(#tfire)"))
    b.append(text(300, 78, "Trivia", U, 34, "#b9c7b4", 800))
    b.append(text(302, 152, "BADGE", D, 82, "#000", extra='opacity=".4"') + text(300, 148, "BADGE", D, 82, "#E9E2CF"))
    b.append(text(302, 236, "HUNTERS", D, 72, "#000", extra='opacity=".4"') + text(300, 232, "HUNTERS", D, 72, "#E9E2CF"))

    def patch(cx, cy, r, e, base, rim, dashed=True):
        o = [f'<g filter="url(#k-drop-s)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{rim}"/>',
             f'<circle cx="{cx}" cy="{cy}" r="{r-r*.05:.1f}" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="{r*.1:.1f}" stroke-dasharray="2.2 2.2"/>',
             f'<circle cx="{cx}" cy="{cy}" r="{r*.86:.1f}" fill="{base}"/>']
        if dashed:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*.74:.1f}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2" stroke-dasharray="5 4"/>')
        o.append(emoji(cx, cy + r * .33, e, r * 0.95) + "</g>")
        return "".join(o)
    # felt sash across the poster
    b.append('<g filter="url(#k-drop)" transform="rotate(-18 300 470)"><rect x="-60" y="380" width="720" height="190" fill="url(#tsash)"/>'
             '<rect x="-60" y="392" width="720" height="166" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="10 7"/></g>')
    metals = {"b": "#B0703A", "s": "#AEB6C0", "g": "#DDAA2E"}
    row = [("🌍", "#2D4F7C", "g"), ("🧬", "#2F5D50", "s"), ("⚽", "#3E5F2A", "b"), ("🎮", "#7A2E3A", "g")]
    for k, (e, base, m) in enumerate(row):
        t = math.radians(-18); x = 120 + k * 120; y = 470 + (x - 300) * math.tan(t)
        b.append(patch(x, y, 50, e, base, metals[m]))
    # a patch flying in, with a running stitch trail
    b.append('<path d="M540 300 C560 240 470 220 460 280" fill="none" stroke="#f6e7b0" stroke-width="3" stroke-dasharray="6 6" opacity=".8"/>')
    b.append(patch(520, 318, 40, "🚀", "#3B4A63", metals["g"]))
    # aida strip with point cells
    b.append(f'<g filter="url(#k-drop)">{rect(40, 646, 520, 100, "#9b6a3a", 12)}{rect(52, 656, 496, 80, "url(#taida)", 4)}</g>')
    cols = ["#2E7D3E", "#2559A8", "#9C710A", "#C2561A", "#B3242C"]
    for k, c in enumerate(cols):
        x = 62 + k * 97
        b.append(rect(x, 664, 88, 64, c, 8, 'fill-opacity=".08" stroke="' + c + '" stroke-width="2.5" stroke-dasharray="5 4"'))
        b.append(text(x + 44, 709, (k + 1) * 100, D, 30, c))
    b.append(text(300, 784, "Bet, answer, collect the badges", U, 20, "#d8e2cf", 700))
    return svg(d, "".join(b))


def true_or_false():
    # Night fact-check desk: mahogany, green leather blotter, a typed fact slip, a red/green rubber stamp, brass coins.
    d = (lin("tf-mah", [(0, "#5a2418"), (.6, "#3d160e"), (1, "#250b06")]) + rad("tf-lamp", [(0, "rgba(255,200,110,.38)"), (1, "rgba(255,200,110,0)")], "50%", "40%", "60%")
         + rad("tf-blot", [(0, "#24574a"), (1, "#173a31")], "50%", "35%", "80%") + lin("tf-paper", [(0, "#f4ecd8"), (1, "#e6d9bb")])
         + rad("tf-coin", [(0, "#f2d68a"), (.55, "#c79a3b"), (1, "#7a5a1c")], "35%", "30%", "75%")
         + rad("tf-tokA", [(0, "#ff9a9a"), (.5, "#e5484d"), (1, "#7a1a1d")], "40%", "30%", "80%")
         + rad("tf-tokB", [(0, "#9cc4ff"), (.5, "#2f7cf6"), (1, "#123f80")], "40%", "30%", "80%"))
    b = [rect(0, 0, 600, 800, "url(#tf-mah)")]
    rr = random.Random(9)
    for k in range(0, 800, 7):
        b.append(f'<rect x="0" y="{k}" width="600" height="{1 + rr.random() * 2:.1f}" fill="rgba(0,0,0,{.04 + rr.random() * .06:.2f})"/>')
    b.append(rect(0, 0, 600, 800, "url(#tf-lamp)"))
    b.append(text(300, 112, "True or", "Abril Fatface", 92, "#f3e6c9", extra='filter="url(#k-drop)"'))
    b.append(text(300, 204, "False", "Abril Fatface", 104, "#f3e6c9", extra='filter="url(#k-drop)"'))
    b.append(rect(34, 236, 532, 470, "url(#tf-blot)", 10, 'filter="url(#k-drop)" stroke="rgba(199,154,59,.55)" stroke-width="3"'))
    # fact slip
    b.append('<g transform="rotate(-2 300 420)" filter="url(#k-drop)">' + rect(66, 268, 468, 300, "url(#tf-paper)", 4)
             + '<line x1="110" y1="330" x2="500" y2="330" stroke="rgba(200,35,44,.55)" stroke-width="3"/>'
             + text(132, 318, "Fact no. 3", "Courier Prime", 22, "#5a4f3d", 700, anchor="start")
             + text(300, 392, "An octopus has", "Courier Prime", 40, "#1d1a16", 700)
             + text(300, 440, "three hearts.", "Courier Prime", 40, "#1d1a16", 700)
             + '<g transform="rotate(-9 388 512)">' + rect(282, 470, 212, 82, "none", 10, 'stroke="#1f8a4c" stroke-width="6"')
             + rect(290, 478, 196, 66, "none", 6, 'stroke="#1f8a4c" stroke-width="2.5"')
             + text(388, 530, "True", "Abril Fatface", 60, "#1f8a4c") + '</g></g>')
    b.append('<rect x="88" y="250" width="22" height="64" rx="11" fill="none" stroke="#9aa3ab" stroke-width="5" transform="rotate(-2 300 420)"/>')
    # coins and team tokens
    for k in range(6):
        b.append(f'<ellipse cx="150" cy="{668 - k * 11}" rx="44" ry="15" fill="url(#tf-coin)" stroke="#5a4210" stroke-width="2.5"/>')
    for k in range(3):
        b.append(f'<ellipse cx="256" cy="{668 - k * 11}" rx="44" ry="15" fill="url(#tf-coin)" stroke="#5a4210" stroke-width="2.5"/>')
    b.append('<circle cx="396" cy="642" r="40" fill="url(#tf-tokA)" filter="url(#k-drop-s)"/>' + emoji(396, 658, "🦊", 44))
    b.append('<circle cx="490" cy="642" r="40" fill="url(#tf-tokB)" filter="url(#k-drop-s)"/>' + emoji(490, 658, "🦈", 44))
    b.append('<g transform="rotate(-6 470 580)">' + rect(418, 560, 104, 38, "#e0662a", 8) + text(470, 588, "×3", "Abril Fatface", 30, "#fff") + '</g>')
    b.append(text(300, 760, "Bet on the facts", "Archivo", 28, "#f2d68a", 800))
    return svg(d, "".join(b))


def ultimate_ttt():
    # Beach boardwalk at sunset: teak table, raked sand tray, lacquered wooden tokens, a rope across the winning line.
    d = (lin("tt-sky", [(0, "#1d2147"), (.55, "#5a3a6e"), (1, "#f0884a")]) + lin("tt-sea", [(0, "#c86a4c"), (.35, "#2b3f72"), (1, "#2b3f72")])
         + lin("tt-teak", [(0, "#7c4a28"), (.6, "#5a321a"), (1, "#4a2914")]) + lin("tt-sand", [(0, "#efdab0"), (1, "#dcbf88")])
         + rad("tt-sun", [(0, "rgba(255,170,90,.7)"), (1, "rgba(255,170,90,0)")], "50%", "50%", "50%")
         + rad("tt-x", [(0, "#ffb08a"), (.35, "#ff6a2b"), (1, "#8a3410")], "38%", "30%", "80%")
         + rad("tt-o", [(0, "#9cc8ff"), (.35, "#2f8cff"), (1, "#123f80")], "38%", "30%", "80%"))
    b = [rect(0, 0, 600, 800, "url(#tt-sky)"), stars(31, 50, "#fff", 300),
         '<circle cx="300" cy="372" r="230" fill="url(#tt-sun)"/><circle cx="300" cy="372" r="70" fill="#ffb35c"/>',
         rect(0, 372, 600, 200, "url(#tt-sea)")]
    rr = random.Random(5)
    for _ in range(22):
        y = 380 + rr.random() * 150; w = 20 + rr.random() * 70; x = 300 + (rr.random() - .5) * (160 + (y - 372) * 2)
        b.append(rect(x - w / 2, y, w, 3, "rgba(255,190,130,.5)", 1.5))
    b.append('<path d="M0 560 Q300 540 600 556 V800 H0Z" fill="#b98d5e"/>')
    b.append(text(300, 112, "Tic Tac Toe", "Passion One", 104, "#f6ecd6", extra='stroke="#3a1c0a" stroke-width="10" paint-order="stroke" filter="url(#k-drop)"'))
    b.append(text(300, 162, "on the boardwalk", "Plus Jakarta Sans", 26, "#ffe1c2", 800))
    # table
    tx, ty, ts = 90, 220, 420
    b.append(rect(tx, ty + 14, ts, ts, "#2e180a", 26))
    b.append(rect(tx, ty, ts, ts, "url(#tt-teak)", 26, 'filter="url(#k-drop)"'))
    for k in range(0, ts, 9):
        b.append(f'<line x1="{tx + 6}" y1="{ty + k}" x2="{tx + ts - 6}" y2="{ty + k + 3}" stroke="rgba(0,0,0,.08)" stroke-width="1.5"/>')
    sx, sy, ss = tx + 24, ty + 24, ts - 48
    b.append(rect(sx, sy, ss, ss, "url(#tt-sand)", 10))
    for k in range(0, int(ss), 7):
        b.append(f'<line x1="{sx}" y1="{sy + k}" x2="{sx + ss}" y2="{sy + k}" stroke="rgba(120,85,45,.12)" stroke-width="1"/>')
    c = ss / 3
    for k in (1, 2):
        for (x1, y1, x2, y2) in [(sx + k * c, sy + 16, sx + k * c, sy + ss - 16), (sx + 16, sy + k * c, sx + ss - 16, sy + k * c)]:
            b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="rgba(100,70,35,.6)" stroke-width="7" stroke-linecap="round"/>'
                     f'<line x1="{x1 + 2}" y1="{y1 + 2}" x2="{x2 + 2}" y2="{y2 + 2}" stroke="rgba(255,246,222,.6)" stroke-width="2.5" stroke-linecap="round"/>')
    board = {0: "O", 2: "X", 3: "X", 4: "X", 5: "X", 6: "O", 8: "O"}
    for i, v in board.items():
        cx, cy = sx + (i % 3) * c + c / 2, sy + (i // 3) * c + c / 2
        edge = "#7a2a0a" if v == "X" else "#0e3266"
        b.append(f'<circle cx="{cx}" cy="{cy + 5}" r="44" fill="{edge}"/><circle cx="{cx}" cy="{cy}" r="44" fill="url(#tt-{v.lower()})" filter="url(#k-drop-s)"/>'
                 f'<ellipse cx="{cx - 13}" cy="{cy - 16}" rx="16" ry="9" fill="rgba(255,255,255,.35)"/>')
        if v == "X":
            b.append(f'<path d="M{cx - 18} {cy - 18} L{cx + 18} {cy + 18} M{cx + 18} {cy - 18} L{cx - 18} {cy + 18}" stroke="#f6ecd6" stroke-width="10" stroke-linecap="round"/>')
        else:
            b.append(f'<circle cx="{cx}" cy="{cy}" r="17" fill="none" stroke="#f6ecd6" stroke-width="8"/>')
    ry = sy + c * 1.5
    b.append(f'<line x1="{sx + 10}" y1="{ry + 5}" x2="{sx + ss - 10}" y2="{ry + 5}" stroke="rgba(0,0,0,.3)" stroke-width="14" stroke-linecap="round"/>'
             f'<line x1="{sx + 10}" y1="{ry}" x2="{sx + ss - 10}" y2="{ry}" stroke="#d9b67a" stroke-width="13" stroke-linecap="round"/>'
             f'<line x1="{sx + 10}" y1="{ry}" x2="{sx + ss - 10}" y2="{ry}" stroke="#8a6a3a" stroke-width="13" stroke-dasharray="5 8"/>'
             f'<circle cx="{sx + 10}" cy="{ry}" r="10" fill="#ff6a2b" stroke="#fff6e0" stroke-width="3"/><circle cx="{sx + ss - 10}" cy="{ry}" r="10" fill="#ff6a2b" stroke="#fff6e0" stroke-width="3"/>')
    # pennant
    px, py = tx + ts - 6, ty - 70
    b.append(f'<rect x="{px}" y="{py}" width="7" height="110" rx="3" fill="#c9a46a"/>'
             f'<path d="M{px + 7} {py + 4} L{px + 78} {py + 14} L{px + 60} {py + 34} L{px + 78} {py + 54} L{px + 7} {py + 58} Z" fill="#ff6a2b" filter="url(#k-drop-s)"/>')
    b.append(emoji(px + 34, py + 41, "\U0001F980", 26))
    b.append(text(300, 740, "Classic, Ultimate and Gobble Up", "Plus Jakarta Sans", 24, "#fff1dc", 800, extra='stroke="#5a3a1c" stroke-width="5" paint-order="stroke"'))
    return svg(d, "".join(b))


def unscramble():
    # Letterpress print shop: walnut type case, maple wood type, brass composing stick.
    d = (lin("us-wall", [(0, "#130e0a"), (1, "#2a1d13")]) + lin("us-brass", [(0, "#fbe9b0"), (.12, "#f2d589"), (.5, "#c99f48"), (1, "#7a5a1f")])
         + lin("us-maple", [(0, "#f4d6a2"), (.6, "#e0b271"), (1, "#b47c3c")]) + lin("us-wal", [(0, "#7b5333"), (1, "#4a2f19")])
         + lin("us-paper", [(0, "#f8f2e3"), (1, "#ddcfb2")]) + rad("us-lamp", [(0, "rgba(255,190,110,.35)"), (1, "rgba(0,0,0,0)")], "50%", "0%", "80%"))
    b = [rect(0, 0, 600, 800, "url(#us-wall)")]
    r = random.Random(5)
    for row in range(9):
        for col in range(4):
            x, y = col * 150, row * 90
            b.append(rect(x + 6, y + 6, 138, 78, "#3a2819", 5) + rect(x + 6, y + 6, 138, 78, "#000", 5, f'opacity="{r.uniform(0, .25):.2f}"')
                     + rect(x + 53, y + 20, 44, 16, "#c99f48", 2, 'opacity=".7"')
                     + f'<path d="M{x+57} {y+56} q18 12 36 0" stroke="#c99f48" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>')
    b.append(rect(0, 0, 600, 800, "url(#us-lamp)"))
    # title on a newsprint sheet
    b.append(f'<g transform="rotate(-2 300 130)" filter="url(#k-drop)">{rect(40, 52, 520, 150, "url(#us-paper)", 3)}'
             + text(304, 150, "Unscramble", "Bevan", 70, "#d2382d", extra='opacity=".55"') + text(300, 146, "Unscramble", "Bevan", 70, "#1f150c")
             + text(300, 186, "Put the letters back in order", "Schibsted Grotesk", 20, "#1f150c", 700) + "</g>")
    # walnut type case with scrambled sorts
    b.append(f'<g filter="url(#k-drop)">{rect(46, 262, 508, 132, "url(#us-wal)", 14)}</g>')
    scr = list("MONKEY")
    rots = [-8, 6, -4, 10, -6, 4]
    for k, ch in enumerate("KYONEM"):
        x = 64 + k * 80
        b.append(f'<g transform="translate({x+36} {328}) rotate({rots[k]})" filter="url(#k-drop-s)">' + rect(-36, -38, 72, 76, "url(#us-maple)", 8, 'stroke="#76481f" stroke-width="2"')
                 + text(0, 20, ch, "Bevan", 50, "#1f150c") + "</g>")
    # brass composing stick with the answer
    b.append(f'<g filter="url(#k-drop)">{rect(30, 470, 540, 150, "url(#us-brass)", 14)}{rect(40, 452, 30, 184, "url(#us-brass)", 8)}'
             + rect(84, 494, 466, 104, "#2c3036", 9) + "</g>")
    for k, ch in enumerate(scr):
        x = 92 + k * 76
        ink = "#1f150c"
        b.append(rect(x, 502, 70, 88, "url(#us-maple)", 8, 'stroke="#76481f" stroke-width="2"') + text(x + 35, 563, ch, "Bevan", 50, ink))
    b.append(f'<path d="M300 408 v40" stroke="#f2d589" stroke-width="6" stroke-linecap="round"/><path d="M282 432 l18 20 l18 -20" fill="none" stroke="#f2d589" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    # stamp
    b.append('<g transform="rotate(-9 440 690)">' + rect(330, 650, 220, 70, "rgba(243,235,217,.92)", 8, 'stroke="#d2382d" stroke-width="6"')
             + rect(338, 658, 204, 54, "none", 5, 'stroke="#d2382d" stroke-width="2"') + text(440, 698, "PRINTED", "Bevan", 34, "#d2382d") + "</g>")
    b.append(text(150, 700, "Teams, easy or hard", "Schibsted Grotesk", 20, "#f2e4c8", 700) + text(150, 728, "A1 to B2", "Schibsted Grotesk", 20, "#f2e4c8", 700))
    return svg(d, "".join(b))


def chalkboard(b, x=0, y=0, w=600, h=800):
    b.append(rect(x, y, w, h, "#1e4535"))
    rr = random.Random(77)
    for _ in range(26):
        x1, y1 = rr.uniform(x, x + w), rr.uniform(y, y + h)
        b.append(f'<path d="M{x1:.0f} {y1:.0f} q {rr.uniform(20,60):.0f} {rr.uniform(-10,10):.0f} {rr.uniform(60,140):.0f} {rr.uniform(-6,6):.0f}" stroke="#f0ede0" stroke-opacity=".05" stroke-width="{rr.uniform(6,18):.0f}" fill="none"/>')


def vocab_toolkit():
    b = []
    chalkboard(b)
    b.append(rect(14, 14, 572, 772, "none", 10, 'stroke="#8a5a2b" stroke-width="14"'))
    b.append(emoji(110, 122, "✏️", 64) + text(160, 136, "Vocab Toolkit", "Caveat", 82, "#f0ede0", 700, "start"))
    b.append(text(300, 186, "Your word list → six activities", "Caveat", 36, "#f5d07a", 700))
    acts = [("🔍", "Word Search", "#5bb8d4"), ("🧀", "Save the Cheese", "#e8b84b"), ("🎱", "Bingo", "#e8604b"),
            ("🔀", "Anagram Scramble", "#4ecb71"), ("🧩", "Definition Match", "#f5d07a"), ("🃏", "Flashcards", "#c8a2f5")]
    for k, (e, name, col) in enumerate(acts):
        r, c = divmod(k, 2)
        x, y = 54 + c * 252, 230 + r * 168
        b.append(rect(x, y, 240, 148, "#245040", 16, f'stroke="{col}" stroke-width="3" stroke-dasharray="10 6"')
                 + emoji(x + 120, y + 72, e, 56) + text(x + 120, y + 124, name, "Caveat", 30, "#f0ede0", 700))
    b.append(rect(160, 742, 280, 14, "#f0ede0", 4, 'opacity=".85"') + rect(440, 742, 30, 14, "#e8b84b", 4))
    return svg("", "".join(b))


def wave():
    """Wave: teal radio-dial device, cream face, scoring wedge, red needle, smoked-glass screen swinging open."""
    d = (lin("sky", [(0, "#050b20"), (.6, "#0d2145"), (1, "#17406a")])
         + lin("shell", [(0, "#3aa0a9"), (.45, "#187180"), (1, "#0d4651")])
         + rad("face", [(0, "#fffaf0"), (.8, "#f7eed8"), (1, "#dccca5")], cy="100%", r="100%")
         + rad("glass", [(0, "#3a46a0"), (.7, "#1d2457"), (1, "#0c1033")], cy="100%", r="100%")
         + rad("cap", [(0, "#ffffff"), (.55, "#cbd6db"), (1, "#6f8188")], cx="38%", cy="30%", r="80%")
         + '<clipPath id="wv-win"><path d="M70 470 A230 230 0 0 1 530 470Z"/></clipPath>')
    cx, cy, R = 300, 470, 230
    def P(a, r):
        t = math.radians(a)
        return (cx + r * math.sin(t), cy - r * math.cos(t))
    def sec(r0, r1, a0, a1, fill):
        p0, p1, q1, q0 = P(a0, r1), P(a1, r1), P(a1, r0), P(a0, r0)
        return (f'<path d="M{p0[0]:.1f} {p0[1]:.1f} A{r1} {r1} 0 0 1 {p1[0]:.1f} {p1[1]:.1f} L{q1[0]:.1f} {q1[1]:.1f} '
                f'A{r0} {r0} 0 0 0 {q0[0]:.1f} {q0[1]:.1f}Z" fill="{fill}" stroke="rgba(28,26,43,.25)" stroke-width="1.5"/>')
    b = [rect(0, 0, 600, 800, "url(#sky)"), stars(41, 60, y1=330)]
    for k in range(6):
        b.append(f'<circle cx="300" cy="470" r="{290 + k * 70}" fill="none" stroke="rgba(120,200,230,.12)" stroke-width="{4 - k * .5}" stroke-dasharray="{"40 18" if k % 2 == 0 else "2 14"}"/>')
    sea = lambda base, amp, ln, ph: "M-20 800 L-20 %d " % base + " ".join(
        f"L{x} {base + math.sin((x + ph) / ln * math.pi * 2) * amp:.1f}" for x in range(-20, 621, 10)) + " L620 800Z"
    b.append(f'<path d="{sea(640, 10, 200, 0)}" fill="#1a4c74"/><path d="{sea(700, 9, 160, 60)}" fill="#123a5e"/><path d="{sea(752, 8, 130, 20)}" fill="#0b2a47"/>')
    b.append(text(300, 150, "Wave", "Bowlby One", 128, "#f7eed8", 400, ls=2, extra='filter="url(#k-drop)"'))
    b.append(text(300, 196, "One clue. Find the hidden target.", "Figtree", 23, "#a9c3d6", 700))
    # device housing
    b.append('<g filter="url(#k-drop)"><path d="M40 650 Q40 676 66 676 L534 676 Q560 676 560 650 L560 470 A260 260 0 0 0 40 470Z" fill="url(#shell)"/></g>')
    b.append(f'<path d="M{cx-242} {cy} A242 242 0 0 1 {cx+242} {cy}" fill="none" stroke="#cbd6db" stroke-width="14"/>')
    b.append(f'<path d="M{cx-R} {cy} A{R} {R} 0 0 1 {cx+R} {cy}Z" fill="url(#face)"/>')
    for u in range(0, 101, 5):
        a = (u - 50) * 1.8; ln = 16 if u % 10 == 0 else 8
        p0, p1 = P(a, R - 4 - ln), P(a, R - 4)
        b.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="#b9a77d" stroke-width="2.5" stroke-linecap="round"/>')
    tgt = 34  # degrees right of center
    w = []
    for lo, hi, col, n in [(-10, -6, "#f5d45e", 2), (-6, -2, "#ef8a3a", 3), (-2, 2, "#25b2c2", 4), (2, 6, "#ef8a3a", 3), (6, 10, "#f5d45e", 2)]:
        a0, a1 = tgt + lo * 1.8, tgt + hi * 1.8
        w.append(sec(30, R - 2, a0, a1, col))
        lp = P((a0 + a1) / 2, 202)
        w.append(text(f"{lp[0]:.1f}", f"{lp[1] + 8:.1f}", str(n), "Bowlby One", 22, "#1c1a2b", 400,
                      extra=f'transform="rotate({(a0 + a1) / 2:.1f} {lp[0]:.1f} {lp[1] + 0:.1f})"'))
    # smoked-glass screen swinging away (rotated 125deg around the hub)
    sh = (f'<g transform="rotate(152 {cx} {cy})"><path d="M{cx-234} {cy} A234 234 0 0 1 {cx+234} {cy}Z" fill="url(#glass)"/>'
          f'<path d="M{cx-234} {cy} A234 234 0 0 1 {cx+234} {cy}" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="4"/></g>')
    b.append(f'<g clip-path="url(#wv-win)">{"".join(w)}{sh}</g>')
    b.append(rect(52, 465, 496, 11, "#05232a", 5))
    # needle into the 4
    na = tgt + 0.6
    tip, gp = P(na, 236), P(na, 192)
    b.append(f'<g filter="url(#k-drop-s)"><line x1="{cx}" y1="{cy}" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" stroke="#e3243c" stroke-width="7" stroke-linecap="round"/>'
             f'<circle cx="{gp[0]:.1f}" cy="{gp[1]:.1f}" r="11" fill="#e3243c" stroke="#fff" stroke-width="3.5"/></g>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="28" fill="url(#cap)"/><circle cx="{cx}" cy="{cy}" r="11" fill="#e3243c"/>')
    # spectrum card in the slot
    b.append(rect(120, 500, 360, 10, "#05232a", 5))
    b.append(f'<g filter="url(#k-drop-s)"><path d="M126 506 L306 506 L290 646 L126 646 Q118 646 118 638 L118 514 Q118 506 126 506Z" fill="#9fe2ea"/>'
             f'<path d="M306 506 L474 506 Q482 506 482 514 L482 638 Q482 646 474 646 L290 646Z" fill="#ffd59a"/></g>')
    b.append(text(208, 588, "Cold", "Bowlby One", 40, "#1c1a2b") + text(392, 588, "Hot", "Bowlby One", 40, "#1c1a2b"))
    b.append(text(300, 740, "Talk. Turn. Reveal.", "Figtree", 22, "#f7eed8", 800, extra='opacity=".85"'))
    return svg(d, "".join(b))


def wheel_quest():
    d = (lin("wqsky", [(0, "#060b18"), (.6, "#101d38"), (1, "#2a3a5e")]) + lin("wqsea", [(0, "#16294a"), (1, "#050b17")])
         + lin("wqdeck", [(0, "#7a4c24"), (1, "#3f2410")]) + lin("wqboard", [(0, "#7a4c24"), (.5, "#5c3818"), (1, "#3f2410")])
         + rad("wqbrass", [(0, "#fff0b0"), (.35, "#e3b85a"), (.8, "#9a6c1e"), (1, "#5a3c0a")], cx="40%", cy="35%")
         + lin("wqtile", [(0, "#1f3a5a"), (1, "#0c1a2e")]) + rad("wqcloth", [(0, "#fffaf0"), (.6, "#efe4cc"), (1, "#d6c7a3")], cx="35%", cy="25%")
         + rad("wqmoon", [(.55, "#f4ecd0"), (1, "rgba(244,236,208,0)")], cy="50%"))
    b = [rect(0, 0, 600, 800, "url(#wqsky)"), stars(53, 70, y1=300)]
    b.append('<circle cx="470" cy="352" r="46" fill="url(#wqmoon)" opacity=".35"/><circle cx="470" cy="352" r="22" fill="#f4ecd0"/>')
    b.append(rect(0, 362, 600, 70, "url(#wqsea)"))
    for k in range(8):
        w = 16 + k * 8
        b.append(rect(470 - w / 2, 368 + k * 7.5, w, 2.5, "#f4ecd0", 1, f'opacity="{.5 - k * .05:.2f}"'))
    b.append(rect(0, 430, 600, 370, "url(#wqdeck)"))
    for k in range(9):
        b.append(rect(0, 470 + k * 42, 600, 2, "#2a170a", 0, 'opacity=".7"'))
    b.append(rect(0, 424, 600, 14, "#6b2e1f", 3))
    b.append(text(300, 92, "Wheel Quest", "Alfa Slab One", 76, "#3a1c08"))
    b.append(text(300, 86, "Wheel Quest", "Alfa Slab One", 76, "#f3d27a"))
    b.append(text(300, 124, "Spin, guess and solve the sentence", "Hanken Grotesk", 22, "#e6d6b0", 700))
    # nameboard
    b.append(f'<g filter="url(#k-drop)">{rect(48, 150, 504, 176, "#6b2e1f", 16)}{rect(60, 162, 480, 152, "url(#wqboard)", 10)}</g>')
    words, shown = ["SPIN THE", "WHEEL"], set("SNTHE")
    for r, w in enumerate(words):
        x0 = (600 - len(w) * 54) / 2
        for k, ch in enumerate(w):
            x, y = x0 + k * 54 + 3, 176 + r * 68
            if ch == " ":
                continue
            if ch in shown:
                b.append(rect(x, y, 48, 60, "url(#wqcloth)", 6, 'stroke="#c99a3b" stroke-width="3"') + text(x + 24, y + 46, ch, "Alfa Slab One", 38, "#1b2c4a"))
            else:
                b.append(rect(x, y, 48, 60, "url(#wqtile)", 6, 'stroke="#c99a3b" stroke-width="3"') + f'<circle cx="{x+24}" cy="{y+30}" r="8" fill="#c99a3b" opacity=".4"/>')
    # helm
    cx, cy, R = 300, 600, 160
    for k in range(8):
        a = math.radians(k * 45)
        x1, y1 = cx + 150 * math.sin(a), cy - 150 * math.cos(a)
        x2, y2 = cx + 205 * math.sin(a), cy - 205 * math.cos(a)
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#4a1d10" stroke-width="18" stroke-linecap="round"/><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#a0553a" stroke-width="7" stroke-linecap="round"/>')
        b.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="11" fill="#7a3522" stroke="#2a0f07" stroke-width="2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R+18}" fill="#6b2e1f" stroke="#2a0f07" stroke-width="4" filter="url(#k-drop)"/><circle cx="{cx}" cy="{cy}" r="{R+9}" fill="none" stroke="#c99a3b" stroke-width="3"/>')
    paint = [("#1f3a5a", "#f3e6c6"), ("#efe4cc", "#6b2e1f"), ("#1d6f66", "#f3e6c6"), ("#c98a2b", "#24180f")]
    vals = ["800", "300", "BANK", "700", "1000", "500", "LOSE", "900", "400", "600", "200", "800", "300", "BANK", "700", "500"]
    n = len(vals)
    for k, v in enumerate(vals):
        a0, a1 = math.radians(k * 360 / n - 90 - 11.25), math.radians((k + 1) * 360 / n - 90 - 11.25)
        p0, p1 = (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))
        col, ink = ("#c22a22", "#fff4e0") if v == "BANK" else ("#2b3447", "#a9c4ff") if v == "LOSE" else paint[k % 4]
        b.append(f'<path d="M{cx} {cy} L{p0[0]:.1f} {p0[1]:.1f} A {R} {R} 0 0 1 {p1[0]:.1f} {p1[1]:.1f} Z" fill="{col}" stroke="#c99a3b" stroke-width="2"/>')
        am = math.degrees((a0 + a1) / 2) + 90
        if v in ("BANK", "LOSE"):
            b.append(f'<g transform="rotate({am:.1f} {cx} {cy})">' + (f'<path transform="translate({cx} {cy-R+30})" d="M3 -15 L-7 3 H0 L-3 17 L9 -3 H2 Z" fill="#ffe27a"/>' if v == "BANK" else f'<g transform="translate({cx} {cy-R+30})" fill="none" stroke="#a9c4ff" stroke-width="3.5" stroke-linecap="round"><circle cy="-11" r="4"/><path d="M0 -7 V15 M-8 -1 H8 M-11 7 Q-10 17 0 17 Q10 17 11 7"/></g>') + '</g>')
        else:
            st = 22 if len(v) > 3 else 25
            b.append(f'<g transform="rotate({am:.1f} {cx} {cy})">' + "".join(text(cx, cy - R + 26 + j * st, ch, "Alfa Slab One", 24 if len(v) > 3 else 27, ink) for j, ch in enumerate(v)) + '</g>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="url(#wqbrass)" stroke="#5a3c0a" stroke-width="3"/>')
    b.append(f'<path transform="translate({cx} {cy})" d="M0 -34 L6 -6 L34 0 L6 6 L0 34 L-6 6 L-34 0 L-6 -6Z" fill="#6b2e1f"/><circle cx="{cx}" cy="{cy}" r="6" fill="#f3d27a"/>')
    b.append(f'<path d="M{cx} {cy-R+8} L{cx-13} {cy-R-48} Q{cx} {cy-R-66} {cx+13} {cy-R-48} Z" fill="url(#wqbrass)" stroke="#4a3208" stroke-width="3" filter="url(#k-drop-s)"/><circle cx="{cx}" cy="{cy-R-48}" r="6" fill="#2a1a0c"/>')
    # coins
    for x, y in [(96, 700), (122, 722), (500, 690), (476, 724)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="17" fill="url(#wqbrass)" stroke="#4a3208" stroke-width="2"/>')
    return svg(d, "".join(b))


def word_buzz():
    d = (lin("wbc", [(0, "#1a0619"), (.3, "#3a1338"), (.5, "#5e2357"), (.7, "#3a1338"), (1, "#1a0619")], x2=1, y2=0)
         + rad("wbspot", [(0, "rgba(255,214,150,.30)"), (1, "rgba(255,214,150,0)")], cy="0%", r="70%")
         + lin("wbwood", [(0, "#8a4f2a"), (.5, "#6b3a1f"), (1, "#4a2412")])
         + lin("wbchrome", [(0, "#f6f7fa"), (.46, "#c3c7cf"), (.54, "#e6e8ed"), (1, "#8a8f99")])
         + rad("wbglass", [(0, "#1d1624"), (1, "#09070c")], cy="0%", r="90%")
         + rad("wbcap", [(0, "#ff8fa6"), (.55, "#ef476f"), (1, "#7a1730")], cx="40%", cy="30%", r="75%"))
    b = [rect(0, 0, 600, 800, "#1a0619")]
    for x in range(-20, 620, 56):
        b.append(rect(x, 0, 56, 800, "url(#wbc)"))
    b.append(rect(0, 0, 600, 800, "url(#wbspot)"))
    b.append(rect(0, 0, 600, 22, "#5e2357") + "".join(f'<circle cx="{x}" cy="22" r="20" fill="#3a1338" stroke="#d9a441" stroke-width="3"/>' for x in range(20, 620, 40)))
    b.append(rect(0, 640, 600, 160, "#0b0409") + rect(0, 640, 600, 5, "#000", 0, 'opacity=".5"'))
    # marquee title board
    bx, by, bw, bh = 40, 70, 520, 330
    b.append(f'<g filter="url(#k-drop)">{rect(bx-8, by-8, bw+16, bh+16, "#6d727c", 30)}{rect(bx-4, by-4, bw+8, bh+8, "#d5d8de", 28)}{rect(bx, by, bw, bh, "#2c110d", 24)}</g>')
    b.append(rect(bx + 34, by + 34, bw - 68, bh - 68, "url(#wbglass)", 12))
    per = 2 * ((bw - 34) + (bh - 34)); n = 34
    for k in range(n):
        dd = k * per / n; W2, H2 = bw - 34, bh - 34
        if dd < W2: x, y = bx + 17 + dd, by + 17
        elif dd < W2 + H2: x, y = bx + bw - 17, by + 17 + dd - W2
        elif dd < 2 * W2 + H2: x, y = bx + bw - 17 - (dd - W2 - H2), by + bh - 17
        else: x, y = bx + 17, by + bh - 17 - (dd - 2 * W2 - H2)
        on = k < 26
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#ffc04a" opacity=".35" filter="url(#k-glow-s)"/>' if on else "")
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{"#ffe3a0" if on else "#4a2e1a"}"/>')
    b.append(glow_text(300, 200, "Word", "Bowlby One", 96, "#fff4dc", "#ffc04a"))
    b.append(glow_text(300, 300, "Buzz", "Bowlby One", 96, "#fff4dc", "#ffc04a"))
    b.append(text(300, 352, "You ride this with two wheels…", "Rethink Sans", 22, "#e8d6b8", 600))
    # split-flap tiles
    word = "BICYCLE"; tw = 62
    x0 = 300 - (len(word) * tw + (len(word) - 1) * 6) / 2
    for k, ch in enumerate(word):
        x = x0 + k * (tw + 6)
        b.append(f'<g filter="url(#k-drop-s)">{rect(x, 430, tw, 80, "#1e1e23", 8)}</g>' + rect(x, 470, tw, 2, "#000")
                 + text(x + tw / 2, 488, ch, "Bowlby One", 44, "#f6ecd6"))
    # podium + buzzer
    b.append(f'<g filter="url(#k-drop)"><ellipse cx="300" cy="610" rx="96" ry="18" fill="url(#wbchrome)"/>'
             f'<path d="M222 606 Q222 540 300 536 Q378 540 378 606 Z" fill="url(#wbcap)"/>'
             f'<ellipse cx="276" cy="560" rx="30" ry="12" fill="#fff" opacity=".45"/></g>')
    b.append(f'<g filter="url(#k-drop)">{rect(150, 624, 300, 150, "url(#wbwood)", 16)}{rect(144, 618, 312, 12, "url(#wbchrome)", 6)}{rect(150, 758, 300, 16, "#ef476f", 4)}</g>')
    b.append(rect(186, 646, 228, 96, "#0d0705", 12) + glow_text(300, 718, "+1", "Bowlby One", 64, "#ffc04a", "#ffc04a"))
    for (x1, y1, x2, y2) in [(200, 560, 160, 530), (400, 560, 440, 530), (190, 596, 140, 590), (410, 596, 460, 590)]:
        b.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#ffc04a" stroke-width="6" stroke-linecap="round"/>')
    return svg(d, "".join(b))


def word_gap():
    d = rad("bg", [(0, "#1e2f45"), (1, "#0f1923")], cy="40%")
    b = [rect(0, 0, 600, 800, "url(#bg)"), stars(41, 80, "#fff", 800, (.6, 1.8), (.2, .8))]
    b.append(text(280, 140, "WordGap", "Fraunces", 96, "#ffcc00", 700) + emoji(520, 112, "✨", 50))
    b.append(text(300, 186, "EFL CLASSROOM CHALLENGE", "Nunito", 17, "#4ecdc4", 900, ls=6))
    b.append(f'<g filter="url(#k-drop)">{rect(40, 240, 520, 150, "#1e2f45", 20, "stroke=\"#2e4a6a\" stroke-width=\"3\"")}</g>')
    b.append(text(300, 302, "She has lived here", "Nunito", 34, "#eef3f9", 800))
    b.append(text(300, 352, '<tspan fill="#ffcc00">______</tspan> 2015.', "Nunito", 34, "#eef3f9", 800))
    floats = [("since", 160, 520, "#4ecdc4", -8, True), ("for", 420, 480, "#ff6b6b", 6, False), ("ago", 450, 640, "#a78bfa", -4, False),
              ("during", 170, 660, "#ff6b6b", 5, False)]
    for (w, x, y, col, rot, good) in floats:
        b.append(f'<g transform="translate({x} {y}) rotate({rot})" filter="url(#k-drop)">{rect(-80, -36, 160, 72, "#0f1923", 36, f"stroke=\"{col}\" stroke-width=\"4\"")}'
                 + text(0, 12, w, "Nunito", 32, col, 900) + "</g>")
    b.append('<path d="M190 480 Q 220 420 260 380" fill="none" stroke="#4ecdc4" stroke-width="3" stroke-dasharray="6 8"/>')
    b.append(emoji(250, 470, "👆", 46))
    b.append(footer("WORDS DRIFT · CLICK THE RIGHT ONE", "Nunito", "#ffcc00", 14, 3, 776, 900))
    return svg(d, "".join(b))


def word_quest():
    d = lin("tt", [(0, "#7f5af0"), (1, "#2cb67d")], x2=1, y2=0)
    b = [rect(0, 0, 600, 800, "#0f0e17"), '<circle cx="300" cy="460" r="250" fill="#7f5af0" opacity=".12" filter="url(#k-glow)"/>']
    b.append(text(300, 122, "WordQuest", "Syne", 50, "url(#tt)", 800))
    b.append(text(300, 166, "TEACHER EDITION", "Space Mono", 17, "#72757e", 700, ls=8))
    def pat(g, t="BLUNT"):
        return "".join("c" if g[i] == t[i] else ("p" if g[i] in t else "a") for i in range(5))
    rows = [(w, pat(w)) for w in ["CRANE", "SPOIL", "BLUSH", "BLUNT"]] + [("", ""), ("", "")]
    col = {"c": "#2cb67d", "p": "#e9b949", "a": "#100f1e"}
    st = {"c": "#2cb67d", "p": "#e9b949", "a": "#3d3a68"}
    cs, g = 82, 10
    x0 = (600 - 5 * cs - 4 * g) / 2
    for r, (w, pat) in enumerate(rows):
        for c in range(5):
            x, y = x0 + c * (cs + g), 200 + r * (cs + g)
            if w:
                k = pat[c] if pat[c] in col else "a"
                b.append(rect(x, y, cs, cs, col[k], 8, f'stroke="{st[k]}" stroke-width="3"') + text(x + cs/2, y + cs/2 + 14, w[c], "Space Mono", 40, "#fffffe" if k != "a" else "#4a4960", 700))
            else:
                b.append(rect(x, y, cs, cs, "none", 8, 'stroke="#2e2c50" stroke-width="3"'))
    b.append(text(300, 768, "CUSTOM WORD · DICTIONARY CHECK", "Space Mono", 14, "#7f5af0", 700, ls=3))
    return svg(d, "".join(b))


def word_search():
    """Letterpress print shop: wooden type locked in an iron chase, inked words."""
    d = (lin("wsWall", [("0", "#2a2530"), ("1", "#141317")])
         + rad("wsLamp", [("0", "rgba(255,206,140,.32)"), ("1", "rgba(255,206,140,0)")], cy="0%", r="80%")
         + lin("wsIron", [("0", "#4a4a52"), (".55", "#26262b"), ("1", "#34343a")], x2=1, y2=1)
         + lin("wsMaple", [("0", "#d6a166"), ("1", "#ad7943")])
         + rad("wsFace", [("0", "#fbf3e0"), ("1", "#d8c6a4")], cx="30%", cy="25%", r="90%")
         + lin("wsBrass", [("0", "#f2d98d"), (".5", "#c8a24a"), ("1", "#8c6c25")]))
    b = [rect(0, 0, 600, 800, "url(#wsWall)")]
    rnd = random.Random(19)
    for _ in range(9):
        x, y, sz = rnd.uniform(0, 600), rnd.uniform(120, 820), rnd.uniform(140, 260)
        b.append(text(round(x), round(y), rnd.choice("AEQRWS&"), "Abril Fatface", round(sz), "rgba(233,220,196,.05)",
                      extra=f'transform="rotate({rnd.uniform(-12, 12):.1f} {x:.0f} {y:.0f})"'))
    b.append(rect(0, 0, 600, 800, "url(#wsLamp)"))
    b.append(text(300, 106, "Word", "Abril Fatface", 100, "#f1e9da"))
    b.append(text(300, 196, "Search", "Abril Fatface", 100, "#f1e9da"))
    grid = ["CATSPLM", "RXDOGBE", "OWLNKTS", "BFISHUA", "EHORSEM", "ARABBIT", "YDUCKLO"]
    n, cs, gap = 7, 56, 5
    side = n * cs + (n - 1) * gap
    x0, y0 = (600 - side) / 2, 262
    b.append(rect(x0 - 40, y0 - 40, side + 80, side + 80, "url(#wsIron)", 12, 'filter="url(#k-drop)"'))
    b.append(rect(x0 - 24, y0 - 24, side + 48, side + 48, "url(#wsMaple)", 5))
    b.append(rect(x0 - 10, y0 - 10, side + 20, side + 20, "#1a1310", 3))
    for qx, qy, rot in ((x0 + side * .62, y0 - 47, 0), (x0 - 47, y0 + side * .3, 90), (x0 + side + 35, y0 + side * .7, 90)):
        b.append(f'<g transform="rotate({rot} {qx + 22} {qy + 9})">' + rect(qx, qy, 44, 18, "url(#wsBrass)", 4) + '</g>')
    pitch = cs + gap
    found = [((0, 0), (0, 2), "#2F5FD0"), ((1, 2), (1, 4), "#E0442E"), ((3, 1), (3, 4), "#2E9E5B"),
             ((4, 1), (4, 5), "#C8338E"), ((6, 1), (6, 4), "#C9930F"), ((2, 0), (2, 2), "#12A0A8")]
    tint = {}
    for (r1, c1), (r2, c2), col in found:
        steps = max(abs(r2 - r1), abs(c2 - c1))
        for i in range(steps + 1):
            tint[(r1 + (r2 - r1) * i // steps, c1 + (c2 - c1) * i // steps)] = col
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            x, y = x0 + c * pitch, y0 + r * pitch
            b.append(rect(x, y + 3, cs, cs, "#8f6c45", 5))
            b.append(rect(x, y, cs, cs, "url(#wsFace)", 5))
            if (r, c) in tint:
                b.append(rect(x, y, cs, cs, tint[(r, c)], 5, 'fill-opacity=".3"'))
            b.append(text(x + cs / 2, y + cs / 2 + 14, ch, "Archivo", 40, "#2a2420", 800))
    for (r1, c1), (r2, c2), col in found:
        xa, ya = x0 + c1 * pitch + cs / 2, y0 + r1 * pitch + cs / 2
        xb, yb = x0 + c2 * pitch + cs / 2, y0 + r2 * pitch + cs / 2
        ang = math.degrees(math.atan2(yb - ya, xb - xa)); L = math.hypot(xb - xa, yb - ya); h = cs * .86
        b.append(f'<rect x="{xa - h/2:.1f}" y="{ya - h/2:.1f}" width="{L + h:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="none" '
                 f'stroke="{col}" stroke-width="5" transform="rotate({ang:.1f} {xa:.1f} {ya:.1f})"/>')
    sy = y0 + side + 58
    for i, (w, col) in enumerate((("CAT", "#2F5FD0"), ("DOG", "#E0442E"), ("FISH", "#2E9E5B"), ("HORSE", "#C8338E"))):
        sw = 22 + len(w) * 19
        sx = [83, 182, 281, 399][i]
        b.append(rect(sx, sy + 3, sw, 38, "rgba(0,0,0,.45)", 6))
        b.append(rect(sx, sy, sw, 38, col, 6))
        b.append(text(sx + sw / 2, sy + 27, w, "Archivo", 22, "#fff", 800, ls=1.5))
    return svg(d, "".join(b))


COVERS = {
    "trivia-teams": trivia_badges, "truorfalse": true_or_false, "tictactoe": ultimate_ttt, "unscramble": unscramble,
    "vocab-toolkit": vocab_toolkit, "wave": wave, "wheel": wheel_quest, "word-buzz": word_buzz, "word-gap-game": word_gap,
    "teacher-wordle": word_quest, "wordsearch": word_search,
}
