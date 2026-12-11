"""Batch C covers."""
import math, random
from kit import *


def emoji_game():
    # Vintage magic theatre: plum house, gilt proscenium, crimson curtains drawn back over teal baize,
    # emojis on ivory lacquered chips, one empty spot ringed in a dashed red circle.
    d = (lin("house", [(0, "#14070d"), (.6, "#3a1424"), (1, "#14070d")])
         + lin("gilt", [(0, "#f7de97"), (.25, "#d9a84a"), (.7, "#a8782a"), (1, "#7a5416")])
         + lin("vel", [(0, "#c22a3e"), (.4, "#8f1a2b"), (1, "#46080f")])
         + rad("felt", [(0, "#2a8a80"), (.55, "#14605a"), (1, "#0a312e")], cy="25%", r="80%")
         + rad("chipG", [(0, "#fff8e6"), (.78, "#e2cfa4"), (1, "#b89a62")], cx="50%", cy="60%", r="60%")
         + rad("shine", [(0, "#ffffff"), (1, "#ffffff00")], cx="34%", cy="27%", r="32%")
         + '<pattern id="folds" width="46" height="10" patternUnits="userSpaceOnUse">'
           '<rect width="46" height="10" fill="url(#vel)"/><rect width="46" height="10" fill="#000" opacity=".0"/>'
           '<rect x="0" width="12" height="10" fill="#000" opacity=".35"/><rect x="22" width="8" height="10" fill="#fff" opacity=".08"/>'
           '<rect x="36" width="10" height="10" fill="#000" opacity=".25"/></pattern>')
    b = [rect(0, 0, 600, 800, "url(#house)")]
    for x in (8, 140, 272, 404, 536):
        b.append(rect(x, 0, 56, 800, "#4a1c2e", 0, 'opacity=".8"'))
    b.append('<polygon points="40,0 160,0 420,800 -120,800" fill="#ffe3a6" opacity=".08"/>')
    b.append('<polygon points="440,0 560,0 720,800 180,800" fill="#ffe3a6" opacity=".08"/>')
    # marquee title
    b.append(rect(40, 34, 520, 150, "#1a0b10", 14, 'stroke="#d9a84a" stroke-width="6" filter="url(#k-drop)"'))
    for i in range(18):
        cx = 62 + i * 28.6
        for cy in (48, 170):
            b.append(f'<circle cx="{cx:.1f}" cy="{cy}" r="7" fill="#ffc65a" opacity=".35"/><circle cx="{cx:.1f}" cy="{cy}" r="3.6" fill="#fffbe6"/>')
    b.append(glow_text(300, 136, "What Changed?", "Limelight", 58, "#fff3d6", "#ffb84d"))
    # proscenium
    px, py, pw, ph = 36, 214, 528, 470
    b.append(rect(px, py, pw, ph, "url(#gilt)", 20, 'filter="url(#k-drop)"'))
    b.append(rect(px + 14, py + 14, pw - 28, ph - 28, "url(#felt)", 8))
    # chips
    em = [("🐸", 160, 360), ("🚀", 272, 340), ("🍉", 390, 362), ("⚽", 196, 466), ("🦊", 410, 472), ("😎", 160, 574), ("🍋", 276, 588), ("🚲", 404, 578)]
    for e, x, y in em:
        b.append(f'<g filter="url(#k-drop-s)"><circle cx="{x}" cy="{y + 4}" r="43" fill="#7d6233"/>'
                 f'<circle cx="{x}" cy="{y}" r="43" fill="url(#chipG)" stroke="#c99a46" stroke-width="4"/>'
                 f'<circle cx="{x}" cy="{y}" r="43" fill="url(#shine)" opacity=".8"/></g>')
        b.append(emoji(x, y + 17, e, 46))
    b.append('<circle cx="300" cy="466" r="44" fill="none" stroke="#ff4a3a" stroke-width="5" stroke-dasharray="12 9"/>')
    b.append(text(300, 488, "?", "Limelight", 64, "#ff6a5a"))
    # curtains drawn back + valance
    b.append(f'<path d="M{px+14} {py+14} H{px+92} Q{px+70} {py+200} {px+40} {py+ph-14} H{px+14} Z" fill="url(#folds)"/>')
    b.append(f'<path d="M{px+pw-14} {py+14} H{px+pw-92} Q{px+pw-70} {py+200} {px+pw-40} {py+ph-14} H{px+pw-14} Z" fill="url(#folds)"/>')
    b.append(rect(px + 14, py + 14, pw - 28, 44, "url(#vel)", 6))
    for i in range(10):
        b.append(f'<circle cx="{px + 40 + i * 50}" cy="{py + 56}" r="25" fill="#46080f"/>')
    b.append(rect(px + 14, py + 54, pw - 28, 6, "#f7de97"))
    b.append(footer("Watch. The curtain closes. Say what changed.", "Albert Sans", "#f7de97", 19, 1, 740, 700))
    return svg(d, "".join(b))


def emoji_logic():
    d = rad("bg", [(0, "#193440"), (1, "#0d1b21")], cy="30%")
    b = [rect(0, 0, 600, 800, "url(#bg)")]
    b.append(emoji(300, 92, "🐢 🍕 🚲 🎸", 54))
    b.append(text(300, 186, 'Emoji <tspan fill="#ffb03a">Logic</tspan>', "Space Grotesk", 86, "#f2f6f7", 700))
    b.append(text(300, 228, "Read the clues. Who lives where?", "Inter", 20, "#8fb2bd", 500))
    cols = ["#ff6b81", "#5fe0b0", "#a78bfa", "#ffb03a", "#4cc9f0"]
    rows = [["🐱", "🐶", "🐢", "🐟", "🦜"], ["🍕", "🍣", "🍔", "🌮", "🍩"], ["🚲", "🚗", "🛴", "🚂", "⛵"]]
    known = {(0, 2), (1, 0), (2, 3), (1, 4), (0, 0)}
    hx0, hw = 34, 106
    for i in range(5):
        x = hx0 + i * hw + 4
        c = cols[i]
        b.append(f'<polygon points="{x},330 {x+49},282 {x+98},330" fill="{c}"/>' + rect(x + 6, 330, 86, 330, "#13272f", 0, f'stroke="{c}" stroke-width="3"'))
        b.append(text(x + 49, 320, i + 1, "JetBrains Mono", 22, "#0d1b21", 800))
        for r, row in enumerate(rows):
            y = 350 + r * 100
            if (r, i) in known:
                b.append(emoji(x + 49, y + 66, row[i], 56))
            else:
                b.append(rect(x + 19, y + 16, 60, 60, "#193440", 10, 'stroke="#27505f" stroke-dasharray="5 5" stroke-width="2"')
                         + text(x + 49, y + 58, "?", "Space Grotesk", 30, "#527180", 700))
    # clue card
    b.append(f'<g filter="url(#k-drop)">{rect(46, 682, 508, 80, "#f2f6f7", 12)}</g>')
    b.append(text(300, 716, "Clue 3: The 🐢 lives next to the 🍕.", "Inter", 20, "#0d1b21", 600))
    b.append(text(300, 746, "Clue 4: The 🚂 is in a pink house.", "Inter", 20, "#0d1b21", 600))
    return svg(d, "".join(b))


def escalation():
    import random as _r
    rr = _r.Random(11)
    d = (lin("wall", [(0, "#14353a"), (1, "#081a1b")]) + lin("sky", [(0, "#0a1430"), (1, "#2d2c5a")])
         + lin("tt", [(0, "#ffe3a1"), (1, "#c79432")]) + lin("jade", [(0, "#34856f"), (1, "#123a31")])
         + lin("riser", [(0, "#e8eef0"), (1, "#8c969c")]) + lin("brass", [(0, "#f3d184"), (.45, "#a8792c"), (.7, "#efc56d"), (1, "#7d5a1d")], x2=1, y2=1)
         + rad("ivory", [(0, "#fffaf0"), (1, "#d9ccaa")], cy="35%"))
    b = [rect(0, 0, 600, 800, "url(#wall)")]
    # arched window onto the night city
    arch = "M150 760V330A150 150 0 0 1 450 330V760Z"
    b.append(f'<clipPath id="cwin"><path d="{arch}"/></clipPath><g clip-path="url(#cwin)">{rect(150, 170, 300, 600, "url(#sky)")}')
    b.append(stars(5, 40, "#fff", 520, (0.8, 1.8), (.3, .9)).replace("<circle", "<circle transform=\"translate(0,0)\""))
    x = 140
    while x < 460:
        bw, bh = rr.uniform(30, 64), rr.uniform(110, 300)
        b.append(rect(round(x), round(760 - bh), round(bw), round(bh), "#070e1e"))
        for yy in range(int(760 - bh + 12), 750, 20):
            for xx in range(int(x + 7), int(x + bw - 7), 14):
                if rr.random() < .33: b.append(rect(xx, yy, 6, 9, "#f7d27a", 0, 'opacity=".85"'))
        x += bw + 4
    b.append("</g>" + f'<path d="{arch}" fill="none" stroke="#1d4a43" stroke-width="12"/>')
    b.append(rect(0, 730, 600, 70, "#121c1b") + rect(0, 727, 600, 5, "#c3923a"))
    # escalator: 8 steps rising left to right, numbered coins climbing
    X0, Y0, SW, SH = 40, 760, 64, 46
    b.append(f'<path d="M30 700 C25 640 60 600 {X0+40} {Y0-SH-120} L{X0+8*SW} {Y0-9*SH-120} L600 {Y0-9*SH-126}" fill="none" stroke="#111515" stroke-width="13" stroke-linecap="round"/>')
    for k in range(8):
        tx, ty = X0 + k * SW, Y0 - (k + 1) * SH
        b.append(f'<polygon points="{tx},{ty} {tx+SW},{ty} {tx+SW+10},{ty-9} {tx+10},{ty-9}" fill="#eef2f4"/>' + rect(tx, ty, SW, SH, "url(#riser)") + rect(tx, ty, SW, 3, "#f2c94c"))
    X1, Y1 = X0 + 8 * SW, Y0 - 8 * SH
    b.append(f'<polygon points="0,{Y0} {X0},{Y0} {X1},{Y1} 600,{Y1} 600,{Y1+80} {X1},{Y1+80} {X0},{Y0+80} 0,{Y0+80}" fill="url(#jade)"/>')
    b.append(f'<polyline points="0,{Y0+2} {X0},{Y0+2} {X1},{Y1+2} 600,{Y1+2}" fill="none" stroke="#e9c06a" stroke-width="5"/>')
    teams = ["#2f8de4", "#22a35a", "#f2b51d", "#e6493a"]
    for i, (k, n) in enumerate([(0, 2), (2, 4), (4, 7), (6, 9)]):
        cx, cy = X0 + k * SW + SW / 2 + 5, Y0 - (k + 1) * SH - 36
        b.append(f'<g filter="url(#k-drop-s)"><circle cx="{cx}" cy="{cy}" r="30" fill="url(#ivory)" stroke="{teams[i]}" stroke-width="6"/></g>')
        b.append(text(cx, cy + 15, n, "Antonio", 42, "#%02x%02x%02x" % tuple(int(int(_mix((n - 1) / 9)[i:i+2], 16) * .72) for i in (1, 3, 5)), 700))
    # floor-indicator dial
    cx, cy, R = 420, 326, 120
    b.append(f'<g filter="url(#k-drop)"><path d="M{cx-R-14} {cy} A{R+14} {R+14} 0 0 1 {cx+R+14} {cy} Z" fill="url(#brass)"/></g>')
    b.append(f'<path d="M{cx-R} {cy-4} A{R} {R} 0 0 1 {cx+R} {cy-4} Z" fill="#fbf3e2"/>')
    import math
    for n in range(1, 11):
        th = math.radians(180 - (n - 1) * 20)
        b.append(f'<line x1="{cx+math.cos(th)*(R-16):.1f}" y1="{cy-math.sin(th)*(R-16):.1f}" x2="{cx+math.cos(th)*(R-4):.1f}" y2="{cy-math.sin(th)*(R-4):.1f}" stroke="{_mix((n-1)/9)}" stroke-width="10"/>')
        b.append(text(round(cx + math.cos(th) * (R - 38)), round(cy - math.sin(th) * (R - 38) + 8), n, "Antonio", 22, "#14201e", 700))
    th = math.radians(180 - 8 * 20)
    b.append(f'<line x1="{cx}" y1="{cy-6}" x2="{cx+math.cos(th)*(R-30):.1f}" y2="{cy-6-math.sin(th)*(R-30):.1f}" stroke="#2a1e0c" stroke-width="6" stroke-linecap="round"/>')
    b.append(f'<circle cx="{cx}" cy="{cy-6}" r="11" fill="url(#brass)" stroke="#5e4214" stroke-width="2"/>')
    # title
    b.append(f'<g filter="url(#k-drop)">{text(300, 132, "Escalation", "Antonio", 112, "url(#tt)", 700)}</g>')
    b.append(text(300, 176, "From mild to wild", "Lexend", 22, "#cfe6de", 500))
    return svg(d, "".join(b))


def _mix(t):
    a, bb, c = (0x4c, 0xc9, 0xf0), (0xff, 0xc8, 0x57), (0xef, 0x47, 0x6f)
    if t < .5:
        p, q, u = a, bb, t * 2
    else:
        p, q, u = bb, c, (t - .5) * 2
    return "#%02x%02x%02x" % tuple(int(p[i] + (q[i] - p[i]) * u) for i in range(3))


def escape2():
    d = rad("bg", [(0, "#13234a"), (1, "#071024")], cy="45%") + lin("wood", [(0, "#6b4a2b"), (1, "#3d2816")])
    b = [rect(0, 0, 600, 800, "url(#bg)"), stars(3, 40, "#9aa6b2", 800, (0.8, 1.6), (.1, .4))]
    b.append(text(300, 78, "ESCAPE 2", "Fraunces", 24, "#9aa6b2", 700, ls=10))
    b.append(text(300, 150, "The Riddle Door", "Fraunces", 64, "#f3ead6", 700, italic=True))
    # door
    b.append('<g filter="url(#k-drop)"><path d="M150 760 V320 Q 150 200 300 200 Q 450 200 450 320 V760 Z" fill="url(#wood)" stroke="#2a1a0c" stroke-width="8"/></g>')
    for k in range(5):
        b.append(f'<line x1="{180+k*60}" y1="{230 if k in (0,4) else 210}" x2="{180+k*60}" y2="760" stroke="#2a1a0c" stroke-opacity=".5" stroke-width="3"/>')
    cols = ["#22c3d6", "#f59e0b", "#8b5cf6", "#f472b6", "#22c55e"]
    for k, c in enumerate(cols):
        y = 320 + k * 82
        b.append(f'<g transform="translate(300 {y})" filter="url(#k-drop-s)">'
                 f'<path d="M-20 -6 V-22 A20 20 0 0 1 20 -22 V-6" fill="none" stroke="#cbd5e1" stroke-width="7"/>'
                 + rect(-32, -8, 64, 52, c, 10, 'stroke="#071024" stroke-width="3"')
                 + f'<circle cx="0" cy="12" r="7" fill="#071024"/><rect x="-3" y="14" width="6" height="16" fill="#071024"/>' + "</g>")
    # riddle scroll + whisper
    b.append(f'<g transform="translate(110 620) rotate(-8)" filter="url(#k-drop)">{rect(-90, -70, 180, 140, "#f6efdc", 8)}'
             + text(0, -32, "I have keys", "Fraunces", 18, "#3b2a1e", 600, italic=True)
             + text(0, -6, "but no locks.", "Fraunces", 18, "#3b2a1e", 600, italic=True)
             + text(0, 20, "What am I?", "Fraunces", 18, "#3b2a1e", 600, italic=True)
             + text(0, 52, "RIDDLE 3", "Inter", 12, "#8a6a3a", 800, ls=3) + "</g>")
    b.append(emoji(500, 600, "👂", 56) + '<path d="M450 560 q -20 30 0 60 M430 548 q -30 42 0 84" fill="none" stroke="#9aa6b2" stroke-width="4" stroke-linecap="round"/>')
    return svg(d, "".join(b))


def escape_vault():
    d = rad("steel", [(0, "#9aa4b2"), (.7, "#5b6573"), (1, "#2f3640")], cy="40%") + rad("bg", [(0, "#1c2430"), (1, "#0a0e14")])
    b = [rect(0, 0, 600, 800, "url(#bg)")]
    b.append(text(300, 78, "ESCAPE", "JetBrains Mono", 26, "#38e1a6", 800, ls=14))
    b.append(text(300, 146, "The Cipher Vault", "JetBrains Mono", 46, "#e6edf3", 800))
    # vault door
    cx, cy = 300, 420
    b.append(f'<g filter="url(#k-drop)"><circle cx="{cx}" cy="{cy}" r="210" fill="#2f3640"/><circle cx="{cx}" cy="{cy}" r="196" fill="url(#steel)"/></g>')
    for k in range(12):
        a = math.radians(k * 30)
        b.append(f'<circle cx="{cx+178*math.cos(a):.1f}" cy="{cy+178*math.sin(a):.1f}" r="8" fill="#3c4450"/>')
    # caesar ring
    b.append(f'<circle cx="{cx}" cy="{cy}" r="150" fill="#1f2630" stroke="#0a0e14" stroke-width="4"/>')
    for k, ch in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        a = math.radians(k * 360 / 26 - 90)
        b.append(text(f"{cx+132*math.cos(a):.1f}", f"{cy+132*math.sin(a)+6:.1f}", ch, "JetBrains Mono", 15, "#38e1a6", 700))
    for k, ch in enumerate("DEFGHIJKLMNOPQRSTUVWXYZABC"):
        a = math.radians(k * 360 / 26 - 90)
        b.append(text(f"{cx+106*math.cos(a):.1f}", f"{cy+106*math.sin(a)+5:.1f}", ch, "JetBrains Mono", 12, "#9aa4b2", 600))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="88" fill="url(#steel)" stroke="#0a0e14" stroke-width="4"/>')
    for k in range(3):
        a = math.radians(k * 120 + 20)
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+82*math.cos(a):.1f}" y2="{cy+82*math.sin(a):.1f}" stroke="#2f3640" stroke-width="14" stroke-linecap="round"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#2f3640"/>')
    # pigpen glyphs + color code + keypad strip
    pig = ['M0 0 H30 V30', 'M0 0 V30 H30 V0', 'M30 0 H0 V30 H30', 'M0 0 H30 V30 H0 Z']
    for k, p in enumerate(pig):
        b.append(f'<g transform="translate({60+k*48} 676)"><path d="{p}" fill="none" stroke="#e6edf3" stroke-width="4"/>'
                 + ('<circle cx="15" cy="15" r="4" fill="#e6edf3"/>' if k % 2 else "") + "</g>")
    for k, c in enumerate(["#ef4444", "#3b82f6", "#facc15", "#22c55e"]):
        b.append(f'<circle cx="{380+k*42}" cy="690" r="15" fill="{c}"/>')
    b.append(rect(60, 726, 480, 44, "#0a0e14", 8, 'stroke="#38e1a6" stroke-width="2"') + text(300, 756, "► 4 · 1 · 7 · 9 · _", "JetBrains Mono", 22, "#38e1a6", 700, ls=4))
    return svg(d, "".join(b))


def feud():
    d = rad("bg", [(0, "#1a2a8a"), (1, "#0a0a1a")], cy="30%") + lin("gold", [(0, "#fff3a0"), (.5, "#FFD700"), (1, "#B8860B")])
    b = [rect(0, 0, 600, 800, "url(#bg)")]
    for k in range(18):  # marquee lights
        b.append(f'<circle cx="{40+k*31}" cy="30" r="6" fill="#FFD700" opacity="{.9 if k%2 else .4}"/>')
    b.append(glow_text(300, 168, "FEUD", "Bebas Neue", 170, "url(#gold)", "#FFD700", ls=10))
    b.append(text(300, 212, "100 PEOPLE SURVEYED…", "Nunito", 22, "#ffffff", 900, ls=4))
    b.append(f'<g filter="url(#k-drop)">{rect(40, 244, 520, 420, "#111133", 18, "stroke=\"url(#gold)\" stroke-width=\"6\"")}</g>')
    ans = [("SANDWICH", 38), ("PIZZA", 24), None, ("SALAD", 12), None, None]
    for k, a in enumerate(ans):
        col, row = divmod(k, 3)
        x, y = 62 + col * 252, 268 + row * 128
        if a:
            b.append(rect(x, y, 236, 108, "#003399", 8, 'stroke="#4488FF" stroke-width="3"')
                     + text(x + 14, y + 66, a[0], "Bebas Neue", 34, "#fff", anchor="start")
                     + rect(x + 172, y + 24, 52, 60, "#0a0a1a", 6) + text(x + 198, y + 68, a[1], "Bebas Neue", 36, "#FFD700"))
        else:
            b.append(rect(x, y, 236, 108, "#1a1a3a", 8, 'stroke="#2a2a6a" stroke-width="3"')
                     + f'<circle cx="{x+118}" cy="{y+54}" r="30" fill="#003399" stroke="#4488FF" stroke-width="3"/>'
                     + text(x + 118, y + 68, k + 1, "Bebas Neue", 40, "#fff"))
    b.append(text(300, 704, "“Name something you eat for lunch”", "Nunito", 22, "#cfd6ff", 800, italic=True))
    for k in range(3):
        b.append(text(220 + k * 80, 770, "✕", "Nunito", 48, "#ff2222" if k < 1 else "#3a1a2a", 900))
    return svg(d, "".join(b))


def forbidden_island():
    d = (rad("sea", [(0, "#1e4fa6"), (1, "#061524")], cy="50%", r="70%") + lin("gold", [(0, "#ffe39a"), (1, "#d97706")]))
    b = [rect(0, 0, 600, 800, "url(#sea)")]
    for k in range(14):
        y = 230 + k * 40
        b.append(f'<path d="M0 {y} q 25 -10 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0 t 50 0" fill="none" stroke="#5eead4" stroke-opacity=".12" stroke-width="2"/>')
    b.append(text(300, 98, "Forbidden", "Cinzel", 66, "url(#gold)", 700, extra='filter="url(#k-drop)"'))
    b.append(text(300, 166, "Island", "Cinzel", 66, "url(#gold)", 700, extra='filter="url(#k-drop)"'))
    b.append(text(300, 202, "CAPTURE THE TREASURES · ESCAPE TOGETHER", "Inter", 13, "#eaf3fa", 700, ls=3))
    layout = ["..XX..", ".XXXX.", "XXXXXX", "XXXXXX", ".XXXX.", "..XX.."]
    cs = 74
    x0, y0 = (600 - 6 * cs) / 2, 236
    flooded = {(1, 1), (3, 5), (4, 2)}
    sunk = {(2, 0)}
    treasures = {(0, 2): "#a855f7", (2, 4): "#ef4444", (4, 4): "#38bdf8", (5, 3): "#f59e0b"}
    for r, row in enumerate(layout):
        for c, ch in enumerate(row):
            if ch != "X" or (r, c) in sunk:
                continue
            x, y = x0 + c * cs, y0 + r * cs
            fl = (r, c) in flooded
            b.append(f'<g filter="url(#k-drop-s)">{rect(x + 4, y + 4, cs - 8, cs - 8, "#3b7ddd" if fl else "#d9c08a", 8, "stroke=\"#0d2233\" stroke-width=\"2\"")}</g>')
            if not fl:
                rr = random.Random(r * 9 + c)
                b.append(f'<path d="M{x+12} {y+cs-18} q 16 -{rr.randint(10,24)} 32 -4 t 18 -6" fill="none" stroke="#8f7a4a" stroke-width="3"/>')
            else:
                b.append(f'<path d="M{x+10} {y+40} q 9 -6 18 0 t 18 0 t 18 0" fill="none" stroke="#bfe3ff" stroke-width="3"/>')
            if (r, c) in treasures:
                col = treasures[(r, c)]
                b.append(f'<polygon points="{x+cs/2},{y+16} {x+cs/2+16},{y+34} {x+cs/2},{y+58} {x+cs/2-16},{y+34}" fill="{col}" stroke="#fff" stroke-width="2.5"/>')
    # pawns
    for (r, c, col) in [(2, 2, "#fbbf24"), (3, 3, "#22c55e"), (1, 3, "#ef4444")]:
        x, y = x0 + c * cs + cs/2, y0 + r * cs + cs/2
        b.append(f'<g transform="translate({x} {y})" filter="url(#k-drop-s)"><circle cx="0" cy="-12" r="9" fill="{col}" stroke="#061524" stroke-width="2"/>'
                 f'<path d="M-12 14 Q 0 -10 12 14 Z" fill="{col}" stroke="#061524" stroke-width="2"/></g>')
    # helicopter
    b.append(emoji(510, 290, "🚁", 52))
    # water meter
    b.append(rect(30, 700, 540, 26, "#020a12", 13) + rect(30, 700, 230, 26, "#3b7ddd", 13) + text(300, 760, "WATER LEVEL RISING", "Inter", 14, "#5eead4", 800, ls=5))
    return svg(d, "".join(b))


def grammar_boom():
    d = rad("bg", [(0, "#232a45"), (1, "#101322")], cy="30%")
    b = [rect(0, 0, 600, 800, "url(#bg)")]
    b.append(text(300, 132, 'Grammar <tspan fill="#e8b34b">Boom</tspan>', "Playfair Display", 68, "#f2ecdd", 700))
    b.append(text(300, 176, "PICK A TILE · ANSWER · FACE YOUR FATE", "DM Sans", 15, "#9aa3c0", 700, ls=3))
    cs, g = 104, 14
    x0, y0 = (600 - 4 * cs - 3 * g) / 2, 220
    flipped = {1: ("+20", "#51cf66"), 6: ("SWAP", "#4dabf7"), 11: ("×2", "#b197fc")}
    for k in range(16):
        r, c = divmod(k, 4)
        x, y = x0 + c * (cs + g), y0 + r * (cs + g)
        if k == 9:
            continue
        if k in flipped:
            lab, col = flipped[k]
            b.append(rect(x, y, cs, cs, col, 14) + text(x + cs/2, y + cs/2 + 12, lab, "DM Sans", 34, "#101322", 800))
        else:
            b.append(f'<g filter="url(#k-drop-s)">{rect(x, y, cs, cs, "#f2ecdd", 14, "stroke=\"#e8b34b\" stroke-width=\"3\"")}</g>'
                     + text(x + cs/2, y + cs/2 + 18, k + 1, "Playfair Display", 48, "#101322", 700))
    # boom tile
    r, c = divmod(9, 4)
    x, y = x0 + c * (cs + g) + cs/2, y0 + r * (cs + g) + cs/2
    spikes = []
    for k in range(16):
        a = math.radians(k * 22.5)
        rr = 120 if k % 2 == 0 else 66
        spikes.append(f"{x + rr*math.cos(a):.1f},{y + rr*math.sin(a):.1f}")
    b.append(f'<polygon points="{" ".join(spikes)}" fill="#ff6b6b" stroke="#ffd43b" stroke-width="6" filter="url(#k-drop)"/>')
    b.append(text(x, y + 18, "BOOM!", "Playfair Display", 48, "#fff", 900, extra='stroke="#101322" stroke-width="5" paint-order="stroke"'))
    b.append(emoji(x - 4, y - 50, "💣", 0))
    b.append(footer("TEAMS · A1–B2 GRAMMAR", "DM Sans", "#e8b34b", 15, 4, 772, 800))
    return svg(d, "".join(b))


def herd_up():
    d = (lin("sky", [(0, "#0c1324"), (.6, "#252d57"), (1, "#a95a73")])
         + '<radialGradient id="moon"><stop offset="0" stop-color="#f1e4bd" stop-opacity=".55"/><stop offset="1" stop-color="#f1e4bd" stop-opacity="0"/></radialGradient>'
         + lin("barn", [(0, "#b13b31"), (1, "#882720")]) + lin("felt", [(0, "#5b8b45"), (1, "#466f36")]))
    b = [rect(0, 0, 600, 800, "url(#sky)"), stars(31, 70, "#fff", y1=380)]
    b.append('<circle cx="470" cy="300" r="150" fill="url(#moon)"/><circle cx="470" cy="300" r="44" fill="#f1e4bd"/>')
    b.append('<path d="M0 470 Q 120 410 260 440 T 600 420 V800 H0Z" fill="#2b3e50"/>'
             '<g fill="#1d3035"><rect x="390" y="400" width="80" height="62"/><polygon points="382,404 430,368 478,404"/><rect x="478" y="380" width="24" height="82"/></g>'
             '<path d="M0 520 Q 160 480 320 505 T 600 490 V800 H0Z" fill="#1d3035"/>')
    # hanging barn sign
    b.append('<g stroke="#c8a66a" stroke-width="6"><line x1="110" y1="0" x2="110" y2="70"/><line x1="490" y1="0" x2="490" y2="70"/></g>')
    planks = "".join(f'<line x1="{x}" y1="76" x2="{x}" y2="262" stroke="#000" stroke-opacity=".3" stroke-width="3"/>' for x in range(96, 560, 58))
    b.append(f'<g filter="url(#k-drop)" transform="rotate(-2 300 170)">{rect(40, 66, 520, 206, "#f1e8d4", 12)}{rect(52, 78, 496, 182, "url(#barn)", 4)}{planks}'
             + text(300, 186, "Herd Up!", "Rye", 104, "#f1e8d4", extra='stroke="#5a1a14" stroke-width="2" paint-order="stroke"')
             + text(300, 238, "Think like the herd.", "Onest", 28, "#f6d98f", 800) + '</g>')
    # pasture with fence
    b.append(f'<path d="M0 560 Q 300 530 600 560 V800 H0Z" fill="url(#felt)"/>')
    fence = '<g stroke="#6d4c2c" stroke-width="9" stroke-linecap="round">' + "".join(f'<line x1="{x}" y1="548" x2="{x}" y2="610"/>' for x in range(30, 600, 90)) + '<line x1="0" y1="566" x2="600" y2="562"/><line x1="0" y1="592" x2="600" y2="588"/></g>'
    b.append(fence)
    wool = [(40, 50, 18), (58, 38, 20), (78, 42, 19), (86, 58, 15), (66, 62, 18), (46, 64, 16), (28, 58, 14)]
    def sheep(x, y, s, col, edge, flip=False, hat=""):
        circ = "".join(f'<circle cx="{c[0]}" cy="{c[1]}" r="{c[2]}"/>' for c in wool)
        f = -1 if flip else 1
        return (f'<g transform="translate({x} {y}) scale({s*f} {s}) translate(-62 -48)" filter="url(#k-drop-s)">'
                '<g fill="#2b211d"><rect x="34" y="64" width="9" height="24" rx="3"/><rect x="48" y="66" width="9" height="22" rx="3"/><rect x="70" y="66" width="9" height="22" rx="3"/><rect x="83" y="62" width="9" height="26" rx="3"/></g>'
                f'<g fill="{edge}" stroke="{edge}" stroke-width="7">{circ}</g><g fill="{col}">{circ}</g>'
                '<ellipse cx="50" cy="34" rx="20" ry="8" fill="#fff" fill-opacity=".4"/>'
                '<ellipse cx="87" cy="33" rx="9" ry="5" fill="#2b211d" transform="rotate(-30 87 33)"/><ellipse cx="100" cy="46" rx="15" ry="18" fill="#2b211d"/>'
                '<circle cx="104" cy="41" r="4.2" fill="#fff"/><circle cx="105" cy="41.5" r="2" fill="#111"/>' + hat + '</g>')
    b.append(sheep(120, 650, 1.25, "#e4572e", "#7a2a14") + sheep(280, 630, 1.15, "#2f6fde", "#173a75")
             + sheep(200, 730, 1.35, "#e9a826", "#7a5510") + sheep(380, 720, 1.3, "#26a36a", "#11563a"))
    pirate = ('<g transform="rotate(-8 100 46)"><path d="M74 33 Q100 -2 126 33 Q100 24 74 33Z" fill="#1d1a1a" stroke="#e2b13c" stroke-width="2.5"/>'
              '<circle cx="100" cy="20" r="4" fill="#f1e8d4"/><path d="M88 34 L116 52" stroke="#111" stroke-width="2.6"/><ellipse cx="104.5" cy="41.5" rx="6.5" ry="6" fill="#111"/></g>')
    b.append(sheep(515, 690, 1.3, "#9257e0", "#4a2a7a", flip=True, hat=pirate))
    return svg(d, "".join(b))


def hex_duel():
    d = rad("bg", [(0, "#4a2c18"), (1, "#1a0f08")], cy="30%") + lin("org", [(0, "#ffb26b"), (1, "#e2672a")])
    b = [rect(0, 0, 600, 800, "url(#bg)")]
    for k in range(30):
        b.append(f'<line x1="0" y1="{k*28}" x2="600" y2="{k*28+6}" stroke="#000" stroke-opacity=".12" stroke-width="2"/>')
    b.append(text(300, 136, "Hex Duel", "Barlow Condensed", 128, "url(#org)", 800, extra='filter="url(#k-drop)"'))
    b.append(text(300, 182, "WIN DUELS · TAKE TILES · OWN THE BOARD", "Figtree", 16, "#e8d2b8", 700, ls=3))
    teams = {"F": ("#e8743b", "🦊"), "W": ("#3a8fd6", "🐬"), "G": ("#4caf50", "🐸"), "L": ("#e2b33b", "🦁")}
    r = 46
    owner = [["F", "F", ".", "W", "W"], ["F", "F", "G", "W", "W"], [".", "G", "G", "L", "W"], ["G", "G", "L", "L", "."],
             ["G", ".", "L", "L", "L"], ["F", "G", ".", "L", "W"]]
    for row, cells in enumerate(owner):
        for col, o in enumerate(cells):
            cx = 120 + col * r * 1.75 + (r * .875 if row % 2 else 0)
            cy = 270 + row * r * 1.52
            if o == ".":
                b.append(f'<polygon points="{hexpts(cx, cy, r-3, 30)}" fill="#3a2414" stroke="#6b4a2b" stroke-width="3"/>')
            else:
                c, e = teams[o]
                b.append(f'<g filter="url(#k-drop-s)"><polygon points="{hexpts(cx, cy, r-3, 30)}" fill="{c}" stroke="#1a0f08" stroke-width="3"/></g>'
                         + emoji(cx, cy + 12, e, 32))
    # duel banner
    b.append(f'<g filter="url(#k-drop)">{rect(90, 700, 420, 66, "#2a1a10", 33, "stroke=\"url(#org)\" stroke-width=\"4\"")}</g>'
             + text(300, 744, "🦊  DUEL!  🐸", "Barlow Condensed", 34, "#ffb26b", 800, ls=3))
    return svg(d, "".join(b))


def hot_seat():
    d = rad("bg", [(0, "#1a2540"), (1, "#0b1220")], cy="40%") + lin("fire", [(0, "#fbbf24"), (1, "#ea580c")])
    b = [rect(0, 0, 600, 800, "url(#bg)")]
    b.append('<circle cx="300" cy="450" r="260" fill="#f97316" opacity=".12" filter="url(#k-glow)"/>')
    b.append(emoji(300, 104, "🔥", 76))
    b.append(text(300, 196, 'Hot <tspan fill="url(#fire)">Seat</tspan>', "Sora", 96, "#f6f7fb", 800))
    b.append(text(300, 236, "DESCRIBE IT · DON'T SAY IT", "Inter", 17, "#94a3b8", 800, ls=5))
    b.append(f'<g filter="url(#k-drop)">{rect(70, 272, 460, 420, "#111c30", 22, "stroke=\"#f97316\" stroke-width=\"4\"")}</g>')
    b.append(rect(262, 296, 76, 32, "#ea580c", 16) + text(300, 319, "A2", "Sora", 18, "#fff", 800))
    b.append(text(300, 410, "weather", "Sora", 82, "#f6f7fb", 800))
    b.append(text(300, 452, "DO NOT SAY", "Inter", 14, "#ef4444", 800, ls=4))
    for k, w in enumerate(["rain", "sun", "forecast", "temperature"]):
        r, c = divmod(k, 2)
        x, y = 100 + c * 206, 470 + r * 62
        b.append(rect(x, y, 194, 50, "#1f2a44", 10, 'stroke="#3a1f2a" stroke-width="2"') + text(x + 97, y + 33, w, "Sora", 22, "#f6f7fb", 600)
                 + f'<line x1="{x+20}" y1="{y+25}" x2="{x+174}" y2="{y+25}" stroke="#ef4444" stroke-width="3" opacity=".75"/>')
    b.append(text(300, 664, "1:00", "Sora", 40, "#fbbf24", 800))
    b.append(footer("TEAMS · TIMER · A1–B2", "Inter", "#f97316", 14, 5, 760, 800))
    return svg(d, "".join(b))


def interrupt():
    d = rad("felt", [(0, "#1f4436"), (1, "#0e2019")], cy="40%")
    b = [rect(0, 0, 600, 800, "url(#felt)")]
    b.append(text(300, 150, 'Inter<tspan font-style="italic" fill="#E0B252">rupt!</tspan>', "Instrument Serif", 116, "#FBFAF6"))
    b.append(text(300, 196, "Tell the story. Play your cards. Steal the turn.", "Inter Tight", 19, "#8FAFA0", 500))
    cards = [("CHARACTER", "a nervous pilot", "#D8556B", -24), ("PLACE", "an old lighthouse", "#4C8FD1", -8),
             ("EVENT", "the lights go out", "#2FA98A", 8), ("ASPECT", "suddenly", "#9B7BD4", 24)]
    for k, (kind, txt, col, rot) in enumerate(cards):
        cx = 165 + (k % 2) * 270
        cy = 370 + (k // 2) * 230
        b.append(f'<g transform="translate({cx} {cy}) rotate({rot*0.25})" filter="url(#k-drop)">'
                 + rect(-118, -95, 236, 190, "#FBFAF6", 14, f'stroke="{col}" stroke-width="5"')
                 + rect(-118, -95, 236, 42, col, 14) + rect(-118, -67, 236, 14, col)
                 + text(0, -67, kind, "Inter Tight", 15, "#fff", 800, ls=3)
                 + text(0, 26, txt, "Instrument Serif", 30, "#14261F", italic=True)
                 + "</g>")
    b.append(f'<g transform="translate(300 736) rotate(-4)" filter="url(#k-drop)">{rect(-80, -30, 160, 60, "#E0B252", 30)}'
             + text(0, 10, "STEAL!", "Inter Tight", 28, "#14261F", 800, ls=2) + "</g>")
    return svg(d, "".join(b))


def _wrap2(s):
    w = s.split()
    if len(w) <= 2:
        return [s]
    h = len(w) // 2
    return [" ".join(w[:h]), " ".join(w[h:])]


def inventions():
    d = (lin("brass", [(0, "#fff2c0"), (.2, "#e7c06a"), (.55, "#b98a2e"), (1, "#5e4113")])
         + lin("plate", [(0, "#e3bd66"), (.6, "#b9862c"), (1, "#8d6420")])
         + lin("paper", [(0, "#fdf6e6"), (.6, "#f1e6cc"), (1, "#dccaa0")])
         + lin("plq", [(0, "#f4d98a"), (.55, "#c99a3b"), (1, "#94681f")])
         + lin("green", [(0, "#a8ecc4"), (.55, "#3fae7a"), (1, "#1f6b48")])
         + rad("lamp", [(0, "#4f7a63"), (.55, "#23493f"), (1, "#0e211b")], cy="34%", r="80%")
         + rad("wax", [(0, "#ffd98a"), (.45, "#d9a43c"), (1, "#8d6420")], cx="36%", cy="30%", r="70%"))
    b = [rect(0, 0, 600, 800, "#0b1416"), rect(0, 0, 600, 800, "url(#lamp)")]
    b.append("".join(f'<line x1="0" y1="{y}" x2="600" y2="{y+6}" stroke="#000" stroke-opacity=".06" stroke-width="2"/>' for y in range(0, 800, 9)))
    b.append(rect(14, 14, 572, 772, "none", 10, 'stroke="#c99a3b" stroke-opacity=".35" stroke-width="2"'))
    for x, y, sx, sy in [(14, 14, 1, 1), (586, 14, -1, 1), (14, 786, 1, -1), (586, 786, -1, -1)]:
        b.append(f'<polygon points="{x},{y} {x+70*sx},{y} {x},{y+70*sy}" fill="url(#plate)"/>')
    # title plate
    b.append(f'<g filter="url(#k-drop)">{rect(70, 70, 460, 128, "url(#plate)", 14)}</g>')
    b.append('<circle cx="98" cy="134" r="8" fill="#6e4c14"/><circle cx="502" cy="134" r="8" fill="#6e4c14"/>')
    b.append(text(300, 165, "Timeline", "Alfa Slab One", 84, "#3a2708"))
    b.append(text(300, 246, "Put inventions in order", "Public Sans", 30, "#f6ecd6", 700))
    # rail with hanging patent cards
    def card(cx, y, e, yr, kind="plain", w=118):
        h = 156; x = cx - w / 2
        stroke = {"good": 'stroke="#3fae7a" stroke-width="5"', "new": 'stroke="#ff6b3d" stroke-width="5"'}.get(kind, 'stroke="#a07a40" stroke-opacity=".4" stroke-width="1.5"')
        out = f'<g filter="url(#k-drop)">{rect(x, y, w, h, "url(#paper)", 8, stroke)}</g>'
        out += rect(cx - 16, y - 22, 32, 34, "url(#brass)", 6) + f'<circle cx="{cx}" cy="{y-10}" r="5" fill="#4a3610"/>'
        out += emoji(cx, y + 74, e, 52)
        fill = "url(#green)" if kind == "good" else "url(#plq)"
        out += rect(x + 8, y + h - 46, w - 16, 36, fill, 6) + text(cx, y + h - 19, yr, "Alfa Slab One", 22 if len(yr) < 6 else 15, "#fff" if kind == "good" else "#3a2708")
        return out
    ry = 356
    b.append(f'<g filter="url(#k-drop-s)">{rect(40, ry - 12, 520, 22, "url(#brass)", 11)}</g>')
    b.append(f'<circle cx="40" cy="{ry-1}" r="19" fill="url(#brass)"/><circle cx="560" cy="{ry-1}" r="19" fill="url(#brass)"/>')
    for cx, e, yr, kind in [(102, "🛞", "3,500 BCE", "plain"), (222, "💡", "1879", "plain"), (378, "📱", "1973", "plain"), (498, "💬", "2022", "plain")]:
        b.append(card(cx, ry + 22, e, yr, kind, 104))
    b.append(f'<rect x="286" y="{ry+24}" width="28" height="154" rx="9" fill="#ff6b3d" fill-opacity=".28" stroke="#ff6b3d" stroke-width="3" stroke-dasharray="8 6"/>')
    b.append(text(300, ry + 110, "+", "Alfa Slab One", 34, "#fff"))
    b.append('<path d="M190 640 C 150 600, 210 560, 286 548" fill="none" stroke="#f6ecd6" stroke-opacity=".55" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>')
    b.append('<path d="M276 538 l14 10 -16 6z" fill="#f6ecd6" fill-opacity=".7"/>')
    b.append(f'<g transform="rotate(-7 300 660)">{card(300, 588, "📺", "?", "new", 132)}</g>')
    return svg(d, "".join(b))


def last_one_standing():
    d = lin("gold", [(0, "#ffe9a0"), (1, "#f5c842")])
    b = [rect(0, 0, 600, 800, "#0a0b10")]
    b.append('<polygon points="250,0 350,0 470,800 130,800" fill="#f5c842" opacity=".07"/>')
    b.append(glow_text(300, 112, "LAST ONE", "Bebas Neue", 104, "url(#gold)", "#f5c842", ls=6))
    b.append(glow_text(300, 208, "STANDING", "Bebas Neue", 104, "url(#gold)", "#f5c842", ls=6))
    b.append(text(300, 246, "THE ELIMINATION GAME", "DM Sans", 16, "#5a607a", 700, ls=8))
    cats = [("Countries", "🌍"), ("Animals", "🦁"), ("Colors", "🎨"), ("Sports", "⚽"), ("Months", "📅"), ("Fruits", "🍓"),
            ("Jobs", "💼"), ("Music", "🎸"), ("Food", "🍕")]
    out = {0, 2, 3, 5, 6, 8, 1, 7}
    for k, (c, e) in enumerate(cats):
        r, col = divmod(k, 3)
        x, y = 50 + col * 172, 290 + r * 128
        alive = k not in out
        b.append(rect(x, y, 156, 110, "#11131d" if not alive else "#1a1d2e", 12,
                      f'stroke="{"#f5c842" if alive else "#1e2235"}" stroke-width="{4 if alive else 2}"'))
        b.append(f'<g opacity="{1 if alive else .3}">' + emoji(x + 78, y + 58, e, 40) + text(x + 78, y + 94, c, "DM Sans", 18, "#e8eaf0", 700) + "</g>")
        if not alive:
            b.append(f'<path d="M{x+30} {y+20} L{x+126} {y+90} M{x+126} {y+20} L{x+30} {y+90}" stroke="#e5484d" stroke-width="6" stroke-linecap="round" opacity=".8"/>')
    b.append(text(300, 720, "Choose differently from me", "DM Sans", 24, "#e8eaf0", 700))
    b.append(text(300, 754, "and you win.", "DM Sans", 24, "#f5c842", 700))
    return svg(d, "".join(b))


def left_to_right():
    d = lin("die", [(0, "#ffffff"), (1, "#cfd4ff")])
    b = [rect(0, 0, 600, 800, "#0d0f1a")]
    b.append('<circle cx="300" cy="330" r="220" fill="#00c8ff" opacity=".12" filter="url(#k-glow)"/>')
    b.append(glow_text(300, 112, "LEFT TO", "Black Ops One", 84, "#e9fbff", "#00c8ff", ls=4))
    b.append(glow_text(300, 200, "RIGHT", "Black Ops One", 100, "#e9fbff", "#00c8ff", ls=6))
    b.append(text(300, 238, "ELIMINATE YOUR SQUARES — LAST ONE STANDING WINS", "Barlow Condensed", 16, "#8b93c4", 700, ls=2))
    # 3D die
    cx, cy, s = 300, 360, 70
    b.append(f'<g filter="url(#k-drop)"><polygon points="{cx},{cy-s} {cx+s*1.1},{cy-s*.45} {cx},{cy+s*.1} {cx-s*1.1},{cy-s*.45}" fill="#ffffff"/>'
             f'<polygon points="{cx-s*1.1},{cy-s*.45} {cx},{cy+s*.1} {cx},{cy+s*1.2} {cx-s*1.1},{cy+s*.65}" fill="#c9cff5"/>'
             f'<polygon points="{cx+s*1.1},{cy-s*.45} {cx},{cy+s*.1} {cx},{cy+s*1.2} {cx+s*1.1},{cy+s*.65}" fill="#a3abe6"/></g>')
    b.append(f'<ellipse cx="{cx}" cy="{cy-s*.45}" rx="12" ry="7" fill="#ff2d87"/>')
    for (dx, dy) in [(-.55, .1), (-.55, .75), (-.3, .45)]:
        b.append(f'<ellipse cx="{cx+dx*s}" cy="{cy+dy*s}" rx="7" ry="9" fill="#14172a"/>')
    for (dx, dy) in [(.3, .05), (.8, .55), (.55, .3)]:
        b.append(f'<ellipse cx="{cx+dx*s}" cy="{cy+dy*s}" rx="7" ry="9" fill="#14172a"/>')
    cols = ["#ff2d87", "#00ff99", "#ffe600", "#ff7b00"]
    for p, col in enumerate(cols):
        y = 500 + p * 66
        b.append(text(40, y + 30, f"P{p+1}", "Black Ops One", 24, col, anchor="start"))
        for k in range(6):
            x = 110 + k * 76
            filled = (k + p) % 3 != 0
            b.append(rect(x, y, 64, 46, col if filled else "#14172a", 8, f'stroke="{col}" stroke-width="2.5" fill-opacity="{.85 if filled else 1}"')
                     + text(x + 32, y + 32, k + 1, "Black Ops One", 22, "#0d0f1a" if filled else col))
    return svg(d, "".join(b))


COVERS = {
    "emoji": emoji_game, "emoji-logic": emoji_logic, "escalation": escalation, "escape2": escape2, "escape": escape_vault,
    "family-feud-efl": feud, "forbidden-island": forbidden_island, "grammar-boom": grammar_boom, "herd-up": herd_up,
    "hex-duel": hex_duel, "hot-seat": hot_seat, "interrupt": interrupt, "inventions": inventions,
    "last-one-standing": last_one_standing, "leftright": left_to_right,
}
