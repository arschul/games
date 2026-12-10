"""Cover generators — batch A (pilot). Each function returns a 600x800 SVG string."""
import math

SVG_OPEN = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 800" width="600" height="800">'


def wrap(defs, body):
    return f'{SVG_OPEN}<defs>{defs}</defs>{body}</svg>'


# ------------------------------------------------------------------ Beam of Ra
def beam_of_ra():
    """Scorching desert noon; a green laser bounces off a stepped pyramid and a scarab into a pharaoh mask."""
    defs = (
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3c675"/><stop offset=".55" stop-color="#fbe3ad"/><stop offset="1" stop-color="#fff3d6"/></linearGradient>'
        '<radialGradient id="sun" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fffef5"/><stop offset=".25" stop-color="#fff6d0"/><stop offset=".6" stop-color="#ffd27a" stop-opacity=".55"/><stop offset="1" stop-color="#ffc86a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="d1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efc488"/><stop offset="1" stop-color="#e2ad6b"/></linearGradient>'
        '<linearGradient id="d2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6aa62"/><stop offset="1" stop-color="#cf914b"/></linearGradient>'
        '<linearGradient id="d3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d48f45"/><stop offset="1" stop-color="#a86a2c"/></linearGradient>'
        '<linearGradient id="lime" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#dfe5ee"/><stop offset="1" stop-color="#8c97a8"/></linearGradient>'
        '<linearGradient id="limeD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9d1dd"/><stop offset="1" stop-color="#6c7789"/></linearGradient>'
        '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3c4"/><stop offset=".45" stop-color="#e8bb4f"/><stop offset="1" stop-color="#8a5f12"/></linearGradient>'
        '<linearGradient id="mirror" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a6f1ff"/><stop offset=".4" stop-color="#ffffff"/><stop offset="1" stop-color="#7fd0ee"/></linearGradient>'
        '<radialGradient id="shell" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ffb39f"/><stop offset=".45" stop-color="#d9472f"/><stop offset="1" stop-color="#5e1208"/></radialGradient>'
        '<radialGradient id="plinth" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ff9e86"/><stop offset=".5" stop-color="#c2412d"/><stop offset="1" stop-color="#5e1208"/></radialGradient>'
        '<linearGradient id="skin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9b07a"/><stop offset="1" stop-color="#a8673a"/></linearGradient>'
        '<clipPath id="nemes"><path d="M450 336 C 520 336 536 392 534 430 L 560 520 L 506 520 L 498 456 L 402 456 L 394 520 L 340 520 L 366 430 C 364 392 380 336 450 336 Z"/></clipPath>'
        '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>'
        '<filter id="drop" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="4" dy="9" stdDeviation="6" flood-color="#3a1d05" flood-opacity=".45"/></filter>'
    )
    b = ['<rect width="600" height="800" fill="url(#sky)"/>']
    rays = []
    for k in range(20):
        a = k * math.pi / 10
        rays.append(f'<line x1="{300+120*math.cos(a):.1f}" y1="{150+120*math.sin(a):.1f}" x2="{300+520*math.cos(a):.1f}" y2="{150+520*math.sin(a):.1f}"/>')
    b.append(f'<g stroke="#fff1c4" stroke-opacity=".5" stroke-width="22" stroke-linecap="round">{"".join(rays)}</g>')
    b.append('<circle cx="300" cy="150" r="230" fill="url(#sun)"/>')

    def dune(base, amp, k, ph, fill, crest=None):
        pts = [(x, base + amp * math.sin(x * k + ph) + amp * .4 * math.sin(x * k * 2.7 + ph * 2)) for x in range(-10, 611, 10)]
        out = '<path d="M-10 800 ' + " ".join(f"L{x} {y:.1f}" for x, y in pts) + f' L610 800 Z" fill="{fill}"/>'
        if crest:
            out += '<path d="M' + " L".join(f"{x} {y:.1f}" for x, y in pts) + f'" fill="none" stroke="{crest}" stroke-width="3"/>'
        return out
    b.append(dune(372, 10, .012, 1.1, "url(#d1)"))
    for (x, base, s) in [(92, 382, 74), (176, 386, 44), (514, 378, 60)]:
        b.append(f'<path d="M{x-s} {base} L{x} {base-s*.9} L{x+s} {base} Z" fill="#e3ad6b"/><path d="M{x} {base-s*.9} L{x+s} {base} L{x+s*.25} {base} Z" fill="#c98e4c"/>')
    b.append(dune(470, 16, .009, 2.3, "url(#d2)", "#fff0c8"))
    b.append(dune(640, 20, .007, .4, "url(#d3)", "#ffe0a8"))
    b.append('<text x="300" y="214" text-anchor="middle" font-family="Rakkas" font-size="104" fill="#8f2412" '
             'stroke="#fff3d0" stroke-width="7" paint-order="stroke" filter="url(#drop)">Beam of Ra</text>')
    path = [(-10, 620), (150, 620), (150, 430), (392, 430)]
    pts = " ".join(f"{x},{y}" for x, y in path)
    b.append(f'<polyline points="{pts}" fill="none" stroke="#0aa543" stroke-width="22" stroke-linejoin="round" filter="url(#glow)"/>')
    b.append(f'<polyline points="{pts}" fill="none" stroke="#5cff8f" stroke-width="8" stroke-linejoin="round"/>')
    b.append(f'<polyline points="{pts}" fill="none" stroke="#f0fff4" stroke-width="2.5" stroke-linejoin="round"/>')
    # stepped pyramid, mirror on the long face (faces up-left)
    X, Y, h = 150, 620, 62
    g = ['<g filter="url(#drop)">',
         f'<path d="M{X+h} {Y-h} L{X+h} {Y+h} L{X-h} {Y+h} Z" fill="#3d4757"/>',
         f'<path d="M{X+h} {Y-h} L{X} {Y} L{X+h} {Y+h} Z" fill="url(#limeD)"/>',
         f'<path d="M{X+h} {Y+h} L{X} {Y} L{X-h} {Y+h} Z" fill="url(#lime)"/>']
    for f in (.28, .5, .72, .9):
        s = h * f
        g.append(f'<path d="M{X+s} {Y-s} L{X+s} {Y+s} L{X-s} {Y+s}" fill="none" stroke="#000" stroke-opacity=".3" stroke-width="2"/>')
    c = h * .27
    g.append(f'<path d="M{X+c} {Y-c} L{X} {Y} L{X+c} {Y+c} Z" fill="#a8761c"/><path d="M{X+c} {Y+c} L{X} {Y} L{X-c} {Y+c} Z" fill="url(#gold)"/>')
    g.append(f'<line x1="{X+h*.97}" y1="{Y-h*.97}" x2="{X-h*.97}" y2="{Y+h*.97}" stroke="#0a141e" stroke-opacity=".7" stroke-width="15" stroke-linecap="round"/>'
             f'<line x1="{X+h*.97}" y1="{Y-h*.97}" x2="{X-h*.97}" y2="{Y+h*.97}" stroke="url(#mirror)" stroke-width="10" stroke-linecap="round"/></g>')
    b.append("".join(g))
    # scarab: beetle along its mirror diagonal
    X, Y = 150, 430
    sc = [f'<g transform="translate({X} {Y}) rotate(-45)" filter="url(#drop)">']
    for u, k in ((-24, -16), (2, 0), (28, 16)):
        for sg in (-1, 1):
            sc.append(f'<path d="M{u} {sg*22} L{u+k*.5} {sg*38} L{u+k*1.1+4} {sg*46}" fill="none" stroke="#2b1a0c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    sc.append('<path d="M-60 0 C -60 -16 -48 -18 -44 -14 L -40 0 L -44 14 C -48 18 -60 16 -60 0 Z" fill="#2a1d0e" stroke="#e3b24a" stroke-width="2"/>')
    sc.append('<ellipse cx="-30" cy="0" rx="14" ry="26" fill="url(#shell)" stroke="#e3b24a" stroke-width="3"/>')
    sc.append('<ellipse cx="16" cy="0" rx="38" ry="33" fill="url(#shell)" stroke="#e3b24a" stroke-width="3"/>')
    sc.append('<path d="M-6 -16 C 14 -26 36 -20 44 -10 M-6 16 C 14 26 36 20 44 10" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2.5"/>')
    sc.append('<line x1="-78" y1="0" x2="78" y2="0" stroke="#0a141e" stroke-opacity=".7" stroke-width="13" stroke-linecap="round"/>'
              '<line x1="-78" y1="0" x2="78" y2="0" stroke="#e6fbff" stroke-width="8" stroke-linecap="round"/></g>')
    b.append("".join(sc))
    # pharaoh mask, hit by the beam
    burst = []
    for k in range(14):
        a = k * math.pi / 7 + .15
        burst.append(f'<line x1="{450+96*math.cos(a):.1f}" y1="{430+96*math.sin(a):.1f}" x2="{450+136*math.cos(a):.1f}" y2="{430+136*math.sin(a):.1f}"/>')
    b.append(f'<g stroke="#fff6c8" stroke-width="7" stroke-linecap="round" opacity=".95">{"".join(burst)}</g>')
    b.append('<circle cx="450" cy="430" r="104" fill="#5cff8f" opacity=".35" filter="url(#glow)"/>')
    b.append('<circle cx="450" cy="432" r="92" fill="url(#plinth)" stroke="#e3b24a" stroke-width="6" filter="url(#drop)"/>')
    nem = 'M450 336 C 520 336 536 392 534 430 L 560 520 L 506 520 L 498 456 L 402 456 L 394 520 L 340 520 L 366 430 C 364 392 380 336 450 336 Z'
    b.append(f'<path d="{nem}" fill="#f1d27a"/>')
    b.append('<g clip-path="url(#nemes)" stroke="#1d1a17" stroke-width="10">' + "".join(f'<line x1="{450+k*15}" y1="320" x2="{450+k*22}" y2="530"/>' for k in range(-8, 9)) + '</g>')
    b.append(f'<path d="{nem}" fill="none" stroke="#3a2607" stroke-width="3"/>')
    b.append('<ellipse cx="450" cy="420" rx="40" ry="52" fill="url(#skin)" stroke="#5a3418" stroke-width="2.5"/>')
    b.append('<rect x="408" y="372" width="84" height="11" fill="url(#gold)"/>')
    b.append('<path d="M450 340 Q 464 356 456 376 L 444 376 Q 436 356 450 340 Z" fill="#ffd25a" stroke="#5a3d06" stroke-width="2"/>')
    b.append('<g stroke="#140c06" stroke-width="4" stroke-linecap="round" fill="none"><path d="M414 396 Q 426 388 438 394"/><path d="M462 394 Q 474 388 486 396"/></g><g fill="#fff" stroke="#140c06" stroke-width="3"><ellipse cx="427" cy="412" rx="9" ry="10"/><ellipse cx="473" cy="412" rx="9" ry="10"/></g><g fill="#140c06"><circle cx="428" cy="414" r="4"/><circle cx="472" cy="414" r="4"/><ellipse cx="450" cy="447" rx="7" ry="9"/></g>')
    b.append('<rect x="441" y="468" width="18" height="40" rx="6" fill="#1d1a17" stroke="#f1d27a" stroke-width="2.5"/>')
    # scorpion strolling over the sand
    sp = ['<g transform="translate(386 712) scale(1.6)" fill="#3a230f" stroke="#3a230f" stroke-linecap="round">',
          '<ellipse cx="-4" cy="8" rx="46" ry="9" fill="#000" fill-opacity=".18" stroke="none"/>']
    for k in range(4):
        for sg in (-1, 1):
            bx = 6 - k * 7
            sp.append(f'<path d="M{bx} {sg*4} L{bx-3+sg*2} {sg*13} L{bx-8+sg*3} {sg*20}" fill="none" stroke-width="2.6"/>')
    for sg in (-1, 1):
        sp.append(f'<path d="M10 {sg*4} L20 {sg*11} L30 {sg*10}" fill="none" stroke-width="3.2"/><ellipse cx="35" cy="{sg*10}" rx="7" ry="4.5" stroke="none"/>')
    sp.append('<ellipse cx="4" cy="0" rx="12" ry="8" stroke="none"/>' + "".join(f'<ellipse cx="{-8-k*6}" cy="0" rx="{7-k*.5}" ry="{8.5-k*.6}" stroke="none"/>' for k in range(5)))
    tail = []
    for k in range(7):
        u = k / 6
        a = math.pi * .95 * u
        tail.append((-36 - math.sin(a) * 24, -(1 - math.cos(a)) * 17))
    sp.append("".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6.4-k*.55:.1f}" stroke="none"/>' for k, (x, y) in enumerate(tail)))
    tx, ty = tail[-1]
    sp.append(f'<ellipse cx="{tx+4:.1f}" cy="{ty+1:.1f}" rx="5.5" ry="4" fill="#7a3a12" stroke="none"/><path d="M{tx+8:.1f} {ty+2:.1f} Q {tx+13:.1f} {ty+3:.1f} {tx+13:.1f} {ty+8:.1f}" fill="none" stroke-width="2.2"/></g>')
    b.append("".join(sp))
    b.append('<text x="300" y="776" text-anchor="middle" font-family="Figtree" font-weight="800" font-size="22" fill="#fff3d0">Laser and mirrors · 2 players or teams</text>')
    return wrap(defs, "".join(b))


# ------------------------------------------------------------------ Jeopardy
def jeopardy():
    """1970s TV studio: chase-light monitor wall of blue phosphor tiles, walnut lecterns, crimson curtains."""
    defs = (
        '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#241640"/><stop offset="1" stop-color="#07050d"/></linearGradient>'
        '<linearGradient id="fold" x1="0" y1="0" x2="22" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="repeat"><stop offset="0" stop-color="#2a0410"/><stop offset=".45" stop-color="#8a1530"/><stop offset=".7" stop-color="#8a1530"/><stop offset="1" stop-color="#2a0410"/></linearGradient>'
        '<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3d6" stop-opacity=".3"/><stop offset="1" stop-color="#fff3d6" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f4f8"/><stop offset=".35" stop-color="#a9b0bc"/><stop offset=".62" stop-color="#d6dbe2"/><stop offset="1" stop-color="#787f8c"/></linearGradient>'
        '<radialGradient id="glass" cx="50%" cy="42%" r="70%"><stop offset="0" stop-color="#3d66ff"/><stop offset=".55" stop-color="#1a3be0"/><stop offset="1" stop-color="#08135e"/></radialGradient>'
        '<radialGradient id="hglass" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#2a46c8"/><stop offset=".6" stop-color="#14268f"/><stop offset="1" stop-color="#091352"/></radialGradient>'
        '<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b0"/><stop offset=".5" stop-color="#ffc93c"/><stop offset="1" stop-color="#d89a10"/></linearGradient>'
        '<linearGradient id="walnut" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#80502a"/><stop offset=".7" stop-color="#4b2a13"/><stop offset="1" stop-color="#371e0c"/></linearGradient>'
        '<linearGradient id="brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset=".55" stop-color="#d29a22"/><stop offset="1" stop-color="#7a5208"/></linearGradient>'
        '<pattern id="grain" width="9" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(1)"><rect width="3" height="40" fill="#000" opacity=".1"/></pattern>'
        '<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>'
        '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>'
        '<filter id="drop" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity=".55"/></filter>'
    )
    b = ['<rect width="600" height="800" fill="url(#wall)"/>']
    for x in (110, 300, 490):
        b.append(f'<polygon points="{x-14},0 {x+14},0 {x+190},800 {x-190},800" fill="url(#beam)"/>')
    b.append('<rect y="610" width="600" height="190" fill="#0c0814"/>')
    # curtains + valance
    b.append('<rect x="0" y="0" width="46" height="800" fill="url(#fold)"/><rect x="554" y="0" width="46" height="800" fill="url(#fold)"/>')
    sc = 'M0 0 L600 0 L600 26' + ''.join(f' Q{x-30} 62 {x-60} 26' for x in range(600, 0, -60)) + ' Z'
    b.append(f'<path d="{sc}" fill="url(#fold)"/><path d="{sc}" fill="#000" opacity=".25"/><rect width="600" height="6" fill="#d29a22"/>')
    # title
    b.append('<text x="300" y="150" text-anchor="middle" font-family="Righteous" font-size="96" fill="#ffc93c" opacity=".7" filter="url(#glow)">Jeopardy!</text>')
    b.append('<text x="300" y="150" text-anchor="middle" font-family="Righteous" font-size="96" fill="url(#gold)" stroke="#5a3a00" stroke-width="4" paint-order="stroke">Jeopardy!</text>')
    # monitor wall with bulbs
    x0, y0, w, h = 50, 186, 500, 400
    b.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="16" fill="url(#chrome)" filter="url(#drop)"/>')
    k = 0
    for i in range(18):
        for (bx, by) in ((x0 + 14 + i * (w - 28) / 17, y0 + 9), (x0 + 14 + i * (w - 28) / 17, y0 + h - 9)):
            lit = (i % 2 == 0)
            if lit:
                b.append(f'<circle cx="{bx:.1f}" cy="{by}" r="6" fill="#ffd970" opacity=".55" filter="url(#soft)"/>')
            b.append(f'<circle cx="{bx:.1f}" cy="{by}" r="3.6" fill="{"#fffbe8" if lit else "#8d6a2c"}"/>')
    for j in range(1, 14):
        for bx in (x0 + 9, x0 + w - 9):
            by = y0 + 9 + j * (h - 18) / 14
            lit = (j % 2 == 0)
            if lit:
                b.append(f'<circle cx="{bx}" cy="{by:.1f}" r="6" fill="#ffd970" opacity=".55" filter="url(#soft)"/>')
            b.append(f'<circle cx="{bx}" cy="{by:.1f}" r="3.6" fill="{"#fffbe8" if lit else "#8d6a2c"}"/>')
    ix, iy, iw, ih = x0 + 22, y0 + 22, w - 44, h - 44
    b.append(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="8" fill="#05040a"/>')
    cats = ["VERBS", "FOOD", "FLAGS", "SPACE"]
    gap, cols = 7, 4
    tw = (iw - 14 - gap * (cols - 1)) / cols
    hh = 48
    rh = (ih - 14 - hh - gap * 4) / 4
    used = {(1, 0), (3, 1), (0, 2), (2, 3)}
    for c, name in enumerate(cats):
        x = ix + 7 + c * (tw + gap)
        b.append(f'<rect x="{x:.1f}" y="{iy+7}" width="{tw:.1f}" height="{hh}" rx="5" fill="url(#chrome)"/>')
        b.append(f'<rect x="{x+3:.1f}" y="{iy+10}" width="{tw-6:.1f}" height="{hh-6}" rx="3" fill="url(#hglass)"/>')
        b.append(f'<text x="{x+tw/2:.1f}" y="{iy+7+hh/2+8}" text-anchor="middle" font-family="Righteous" font-size="21" fill="#fff">{name}</text>')
        for r in range(4):
            y = iy + 7 + hh + gap + r * (rh + gap)
            b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{tw:.1f}" height="{rh:.1f}" rx="5" fill="url(#chrome)"/>')
            if (c, r) in used:
                b.append(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{tw-6:.1f}" height="{rh-6:.1f}" rx="3" fill="#0b0e22"/>')
                continue
            b.append(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{tw-6:.1f}" height="{rh-6:.1f}" rx="3" fill="url(#glass)"/>')
            b.append(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{tw-6:.1f}" height="{(rh-6)/2:.1f}" rx="3" fill="#fff" opacity=".08"/>')
            b.append(f'<text x="{x+tw/2:.1f}" y="{y+rh/2+13:.1f}" text-anchor="middle" font-family="Righteous" font-size="36" fill="#ffc93c" stroke="#5a3a00" stroke-width="2" paint-order="stroke">${(r+1)*200}</text>')
    # lecterns
    teams = [("#ff5d5d", "🦊", "$800"), ("#4dabff", "🦈", "$1,200"), ("#3ddc84", "🦁", "$400")]
    lw, lg = 160, 20
    lx0 = (600 - (3 * lw + 2 * lg)) / 2
    for i, (col, em, sc_) in enumerate(teams):
        x = lx0 + i * (lw + lg)
        y = 622 + (0 if i == 1 else 12)
        if i == 1:
            b.append(f'<ellipse cx="{x+lw/2}" cy="{y+10}" rx="110" ry="60" fill="#fff4d6" opacity=".18" filter="url(#glow)"/>')
        b.append(f'<rect x="{x}" y="{y}" width="{lw}" height="190" rx="12" fill="url(#walnut)" filter="url(#drop)"/>')
        b.append(f'<rect x="{x}" y="{y}" width="{lw}" height="190" rx="12" fill="url(#grain)"/>')
        b.append(f'<rect x="{x}" y="{y}" width="{lw}" height="10" rx="5" fill="url(#brass)"/>')
        b.append(f'<rect x="{x+12}" y="{y+10}" width="{lw-24}" height="6" rx="3" fill="{col}"/>')
        b.append(f'<rect x="{x+12}" y="{y+10}" width="{lw-24}" height="6" rx="3" fill="{col}" filter="url(#soft)"/>')
        b.append(f'<circle cx="{x+lw/2}" cy="{y+50}" r="24" fill="{col}"/>'
                 f'<circle cx="{x+lw/2-7}" cy="{y+42}" r="8" fill="#fff" opacity=".45"/>')
        b.append(f'<text x="{x+lw/2}" y="{y+59}" text-anchor="middle" font-family="Noto Color Emoji" font-size="26">{em}</text>')
        b.append(f'<rect x="{x+14}" y="{y+86}" width="{lw-28}" height="50" rx="8" fill="#05060c"/>')
        b.append(f'<text x="{x+lw/2}" y="{y+122}" text-anchor="middle" font-family="Righteous" font-size="32" fill="#ffc93c">{sc_}</text>')
    return wrap(defs, "".join(b))


# ------------------------------------------------------------------ Battle Pets
FIRE_PET = """
......b.....b...
.....bab...bab..
.....baab.baab..
....baaaabaaaab.
...baaaaaaaaaab.
...baawkaaawkab.
...baakkaaakkab.
..bccaaaaaaaaab.
..bcccaaabbaaab.
...bccaaaaaaab..
ff..baaaaaaaab..
fyf.baaaaaaaab..
.fyfbaa.bab.bab.
..ffbb..bb..bb..
"""


def pixel_sprite(art, x0, y0, px, pal, flip=False):
    rows = [r for r in art.strip("\n").split("\n")]
    width = max(len(r) for r in rows)
    out = []
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == "." or ch not in pal:
                continue
            ii = (width - 1 - i) if flip else i
            out.append(f'<rect x="{x0+ii*px}" y="{y0+j*px}" width="{px}" height="{px}" fill="{pal[ch]}"/>')
    return "".join(out)


def battle_pets():
    defs = '''
    <linearGradient id="title" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffe14a"/><stop offset=".55" stop-color="#9fe08a"/><stop offset="1" stop-color="#3fc7ff"/>
    </linearGradient>
    <radialGradient id="arena" cx="50%" cy="60%" r="60%">
      <stop offset="0" stop-color="#1f2640"/><stop offset="1" stop-color="#0b0e1a"/>
    </radialGradient>
    <pattern id="grid" width="16" height="16" patternUnits="userSpaceOnUse">
      <path d="M16 0H0V16" fill="none" stroke="#323a5c" stroke-width="1" opacity=".45"/>
    </pattern>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
    '''
    b = ['<rect width="600" height="800" fill="url(#arena)"/>', '<rect width="600" height="800" fill="url(#grid)"/>']
    # pixel stars
    import random
    rnd = random.Random(7)
    for _ in range(40):
        x, y = rnd.randrange(0, 600, 4), rnd.randrange(0, 260, 4)
        b.append(f'<rect x="{x}" y="{y}" width="4" height="4" fill="#eef1fb" opacity="{rnd.choice([.25,.4,.7])}"/>')
    # title
    b.append('<text x="300" y="118" text-anchor="middle" font-family="\'Press Start 2P\'" font-size="46" fill="#000" opacity=".6" transform="translate(5 5)">BATTLE</text>')
    b.append('<text x="300" y="118" text-anchor="middle" font-family="\'Press Start 2P\'" font-size="46" fill="url(#title)">BATTLE</text>')
    b.append('<text x="300" y="186" text-anchor="middle" font-family="\'Press Start 2P\'" font-size="46" fill="#000" opacity=".6" transform="translate(5 5)">PETS</text>')
    b.append('<text x="300" y="186" text-anchor="middle" font-family="\'Press Start 2P\'" font-size="46" fill="url(#title)">PETS</text>')
    b.append('<text x="300" y="228" text-anchor="middle" font-family="\'DM Sans\'" font-weight="700" font-size="14" letter-spacing="5" fill="#8089b3">EFL ELEMENTAL SHOWDOWN</text>')
    # HP bars
    def hp(x, label, col, frac):
        return (f'<text x="{x}" y="300" font-family="\'Press Start 2P\'" font-size="12" fill="{col}">{label}</text>'
                f'<rect x="{x}" y="310" width="200" height="18" fill="#161b2e" stroke="{col}" stroke-width="3"/>'
                f'<rect x="{x+4}" y="314" width="{192*frac:.0f}" height="10" fill="#5fd97a"/>'
                f'<rect x="{x+4+192*frac:.0f}" y="314" width="{192*(1-frac):.0f}" height="10" fill="#ff5e6a" opacity=".5"/>')
    b.append(hp(40, "P1 EMBERFOX", "#f5c84a", .72))
    b.append(hp(360, "P2 TIDEPUP", "#8c6cff", .45))
    # ground shadows
    b.append('<ellipse cx="150" cy="590" rx="110" ry="16" fill="#000" opacity=".45"/>')
    b.append('<ellipse cx="450" cy="590" rx="110" ry="16" fill="#000" opacity=".45"/>')
    fire = {"a": "#ff5e3a", "b": "#5a1608", "c": "#ffb08a", "w": "#ffffff", "k": "#160606", "f": "#ffe14a", "y": "#ff9a2a"}
    water = {"a": "#3fc7ff", "b": "#0a3a5c", "c": "#bdeeff", "w": "#ffffff", "k": "#04121e", "f": "#8ce6ff", "y": "#ffffff"}
    b.append('<circle cx="150" cy="490" r="90" fill="#ff5e3a" opacity=".22" filter="url(#glow)"/>')
    b.append('<circle cx="450" cy="490" r="90" fill="#3fc7ff" opacity=".22" filter="url(#glow)"/>')
    b.append(pixel_sprite(FIRE_PET, 150 - 8 * 14, 590 - 14 * 14 - 2, 14, fire))
    b.append(pixel_sprite(FIRE_PET, 450 - 8 * 14, 590 - 14 * 14 - 2, 14, water, flip=True))
    # VS bolt
    b.append('<polygon points="312,388 268,470 298,470 280,540 336,448 304,448 324,388" fill="#ffe14a" stroke="#0b0e1a" stroke-width="4"/>')
    b.append('<text x="300" y="610" text-anchor="middle" font-family="\'Press Start 2P\'" font-size="34" fill="#0b0e1a" transform="translate(4 4)">VS</text>')
    b.append('<text x="300" y="610" text-anchor="middle" font-family="\'Press Start 2P\'" font-size="34" fill="#eef1fb">VS</text>')
    # type chips
    types = [("FIRE", "#ff5e3a"), ("WATER", "#3fc7ff"), ("NATURE", "#5fd97a"), ("ELECTRIC", "#ffe14a"), ("STONE", "#c9a36a")]
    x = 30
    for name, col in types:
        w = 24 + len(name) * 9.6
        b.append(f'<rect x="{x}" y="660" width="{w:.0f}" height="30" fill="{col}22" stroke="{col}" stroke-width="2.5"/>'
                 f'<text x="{x+w/2:.0f}" y="680" text-anchor="middle" font-family="\'Press Start 2P\'" font-size="9.5" fill="{col}">{name}</text>')
        x += w + 8
    # dialogue box
    b.append('<rect x="30" y="712" width="540" height="62" fill="#161b2e" stroke="#eef1fb" stroke-width="3"/>'
             '<text x="48" y="740" font-family="\'Press Start 2P\'" font-size="11" fill="#eef1fb">PAST SIMPLE: "She ___ home."</text>'
             '<text x="48" y="762" font-family="\'Press Start 2P\'" font-size="11" fill="#5fd97a">▶ went    ate    goed</text>')
    return wrap(defs, "".join(b))


# ------------------------------------------------------------------ Spelling Bee
def hexagon(cx, cy, r, attrs):
    pts = " ".join(f"{cx + r*math.cos(math.pi/180*(60*k)):.1f},{cy + r*math.sin(math.pi/180*(60*k)):.1f}" for k in range(6))
    return f'<polygon points="{pts}" {attrs}/>'


def bee():
    # apiary at dusk: pine hive frame, wax honeycomb cells, Fraunces + Lexend (matches the Oct 2026 restyle)
    defs = '''
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#160d2a"/><stop offset=".55" stop-color="#3d2347"/><stop offset="1" stop-color="#d97b3f"/>
    </linearGradient>
    <radialGradient id="sun" cx="78%" cy="66%" r="45%">
      <stop offset="0" stop-color="#ffb347" stop-opacity=".9"/><stop offset=".4" stop-color="#ffb347" stop-opacity=".35"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pine" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ddb07a"/><stop offset=".45" stop-color="#b9844b"/><stop offset="1" stop-color="#93622f"/>
    </linearGradient>
    <radialGradient id="comb" cx="50%" cy="35%" r="75%">
      <stop offset="0" stop-color="#fbe2a0"/><stop offset=".75" stop-color="#e8bf62"/><stop offset="1" stop-color="#d6a64a"/>
    </radialGradient>
    <linearGradient id="honey" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffd76b"/><stop offset=".5" stop-color="#f2a516"/><stop offset="1" stop-color="#c97a08"/>
    </linearGradient>
    <radialGradient id="wax" cx="40%" cy="30%" r="80%">
      <stop offset="0" stop-color="#fffaf0"/><stop offset=".6" stop-color="#f6e3b0"/><stop offset="1" stop-color="#e2c27a"/>
    </radialGradient>
    <radialGradient id="bad" cx="40%" cy="30%" r="80%">
      <stop offset="0" stop-color="#ffd6cc"/><stop offset=".6" stop-color="#f08a74"/><stop offset="1" stop-color="#c4442c"/>
    </radialGradient>
    <filter id="sh"><feDropShadow dx="0" dy="6" stdDeviation="4" flood-color="#3a1f00" flood-opacity=".45"/></filter>
    <filter id="tsh"><feDropShadow dx="0" dy="4" stdDeviation="0" flood-color="#5a3412" flood-opacity="1"/></filter>
    <clipPath id="win"><rect x="44" y="290" width="512" height="420" rx="10"/></clipPath>
    '''
    b = ['<rect width="600" height="800" fill="url(#sky)"/><rect width="600" height="800" fill="url(#sun)"/>']
    import random
    rnd = random.Random(7)
    for _ in range(40):
        b.append(f'<circle cx="{rnd.random()*600:.0f}" cy="{rnd.random()*240:.0f}" r="{0.7+rnd.random()*1.3:.1f}" fill="#fff" opacity=".7"/>')
    # hills with hive boxes
    b.append('<path d="M0 760 Q 150 700 300 735 T 600 715 L600 800 L0 800Z" fill="#2a1d2c"/>')
    for x in (40, 470):
        b.append(f'<g fill="#1b1219"><rect x="{x}" y="700" width="70" height="56" rx="3"/><rect x="{x-6}" y="690" width="82" height="13" rx="3"/></g>')
    # title on a pine plank
    b.append('<rect x="24" y="40" width="552" height="210" rx="22" fill="url(#pine)" filter="url(#sh)"/>')
    for k in range(9):
        y = 58 + k * 22
        b.append(f'<path d="M36 {y} Q 300 {y + (6 if k % 2 else -5)} 564 {y}" stroke="#5a3412" stroke-opacity=".14" stroke-width="2" fill="none"/>')
    for (x, y) in ((44, 60), (556, 60), (44, 230), (556, 230)):
        b.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#d9a63a" stroke="#7a5212" stroke-width="2"/>')
    b.append('<text x="300" y="132" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="84" fill="#fff3d6" filter="url(#tsh)">Spelling Bee</text>')
    b.append('<text x="300" y="218" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="78" fill="#ffd36a" filter="url(#tsh)">Showdown</text>')
    # honeycomb frame window
    b.append('<rect x="28" y="274" width="544" height="452" rx="22" fill="url(#pine)" filter="url(#sh)"/>')
    b.append('<rect x="44" y="290" width="512" height="420" rx="10" fill="url(#comb)"/>')
    r = 30
    g = ['<g clip-path="url(#win)">']
    for row in range(0, 10):
        for col in range(0, 13):
            cx = 40 + col * r * 1.5
            cy = 290 + row * r * math.sqrt(3) + (r * math.sqrt(3) / 2 if col % 2 else 0)
            g.append(hexagon(cx, cy, r - 2, 'fill="none" stroke="#c99a3c" stroke-opacity=".5" stroke-width="2.5"'))
    g.append('</g>')
    b.append("".join(g))
    # letter cells (pointy-top hexes): B E E filled with honey, one cracked cell
    def cell(x, y, s, ch, fill, ink, crack=False):
        pts = " ".join(f"{x + s*math.cos(math.pi/180*(60*k-90)):.1f},{y + s*math.sin(math.pi/180*(60*k-90)):.1f}" for k in range(6))
        out = f'<g filter="url(#sh)"><polygon points="{pts}" fill="{fill}"/></g>'
        if crack:
            out += f'<path d="M{x-20} {y-s*.8} L{x+4} {y-6} L{x-8} {y+10} L{x+18} {y+s*.85}" stroke="#7a1a0c" stroke-width="4" fill="none" stroke-linecap="round"/>'
        out += f'<text x="{x}" y="{y+s*.38:.1f}" text-anchor="middle" font-family="Lexend" font-weight="700" font-size="{s*1.05:.0f}" fill="{ink}">{ch}</text>'
        return out
    word = [("S", "url(#honey)", "#3a1f00"), ("P", "url(#honey)", "#3a1f00"), ("E", "url(#honey)", "#3a1f00"), ("L", "url(#bad)", "#5c0d06"), ("L", "url(#honey)", "#3a1f00")]
    s0 = 56
    x0 = 300 - (len(word) - 1) * s0 * 0.93
    for i, (ch, f, ink) in enumerate(word):
        b.append(cell(x0 + i * s0 * 1.86, 420, s0, ch, f, ink, crack=(ch == "L" and f == "url(#bad)")))
    b.append(cell(300 - s0 * 0.93, 560, s0, "?", "url(#wax)", "#a8650a"))
    b.append(cell(300 + s0 * 0.93, 560, s0, "!", "url(#wax)", "#a8650a"))
    # stamp
    b.append('<g transform="translate(410 640) rotate(-9)"><rect x="-108" y="-38" width="216" height="76" rx="10" fill="#fff8e8" fill-opacity=".92" stroke="#b81d10" stroke-width="5"/>'
             '<rect x="-100" y="-30" width="200" height="60" rx="6" fill="none" stroke="#b81d10" stroke-width="2"/>'
             '<text x="0" y="17" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="48" fill="#b81d10">Stung!</text></g>')
    # bee
    bx, by = 128, 640
    b.append(f'<g transform="translate({bx} {by}) rotate(-12) scale(.9)">'
             '<ellipse cx="-10" cy="-38" rx="28" ry="19" fill="#eaf6ff" fill-opacity=".9" stroke="#5a3a12" stroke-width="3" transform="rotate(-25 -10 -38)"/>'
             '<ellipse cx="22" cy="-40" rx="24" ry="17" fill="#eaf6ff" fill-opacity=".9" stroke="#5a3a12" stroke-width="3" transform="rotate(20 22 -40)"/>'
             '<ellipse cx="0" cy="0" rx="52" ry="36" fill="#f2a516" stroke="#3a2206" stroke-width="5"/>'
             '<path d="M-20 -33 Q -27 0 -20 33 M2 -36 Q -5 0 2 36 M24 -31 Q 17 0 24 31" stroke="#3a2206" stroke-width="11" fill="none" stroke-linecap="round"/>'
             '<polygon points="-52,0 -70,-6 -70,6" fill="#3a2206"/>'
             '<circle cx="38" cy="-8" r="6" fill="#3a2206"/></g>')
    b.append('<text x="300" y="776" text-anchor="middle" font-family="Lexend" font-weight="600" font-size="20" fill="#fbe9c8">2–16 players · A1 to B2</text>')
    return wrap(defs, "".join(b))


# ------------------------------------------------------------------ Airtight
def airtight():
    defs = '''
    <linearGradient id="desk" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#2a221a"/><stop offset="1" stop-color="#14100c"/>
    </linearGradient>
    <pattern id="grain" width="600" height="14" patternUnits="userSpaceOnUse">
      <path d="M0 7 Q 150 3 300 8 T 600 6" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="2"/>
    </pattern>
    <linearGradient id="folder" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#e3d5ae"/><stop offset="1" stop-color="#cdbb8c"/>
    </linearGradient>
    <filter id="drop"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000" flood-opacity=".55"/></filter>
    <filter id="small"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".35"/></filter>
    <filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="3"/></filter>
    '''
    b = ['<rect width="600" height="800" fill="url(#desk)"/>', '<rect width="600" height="800" fill="url(#grain)"/>']
    # lamp light
    b.append('<radialGradient id="lamp" cx="40%" cy="35%" r="60%"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".22"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient>')
    b.append('<rect width="600" height="800" fill="url(#lamp)"/>')
    # folder
    b.append('<g transform="rotate(-2 300 430)" filter="url(#drop)">'
             '<path d="M50 140 h150 l20 -26 h110 l20 26 h200 v610 h-500 z" fill="#c2b494"/>'
             '<rect x="44" y="150" width="512" height="610" rx="6" fill="url(#folder)"/>'
             '<rect x="60" y="166" width="480" height="578" fill="none" stroke="#a8946655" stroke-width="2"/>'
             '</g>')
    # case-file tab label
    b.append('<g transform="rotate(-2 300 430)">'
             '<text x="275" y="133" text-anchor="middle" font-family="\'Special Elite\'" font-size="15" fill="#5a5142" letter-spacing="3">CASE FILE</text>'
             '</g>')
    # title
    b.append('<text x="84" y="250" font-family="\'Special Elite\'" font-size="84" fill="#241f18" transform="rotate(-2 300 430)">AIRTIGHT<tspan fill="#b3261e">.</tspan></text>')
    b.append('<text x="88" y="286" font-family="\'DM Mono\'" font-size="15" fill="#5a5142" transform="rotate(-2 300 430)">the alibi game — precinct nº 7</text>')
    # polaroids
    def polaroid(x, y, rot, label, shirt):
        return (f'<g transform="translate({x} {y}) rotate({rot})" filter="url(#small)">'
                '<rect x="-80" y="-96" width="160" height="192" fill="#f6efdc"/>'
                '<rect x="-68" y="-84" width="136" height="136" fill="#3b3f4a"/>'
                '<circle cx="0" cy="-30" r="30" fill="#16181f"/>'
                f'<path d="M-52 52 Q -50 4 0 2 Q 50 4 52 52 Z" fill="{shirt}"/>'
                '<text x="0" y="-22" text-anchor="middle" font-family="\'Special Elite\'" font-size="36" fill="#cfc4a8">?</text>'
                f'<text x="0" y="80" text-anchor="middle" font-family="\'Special Elite\'" font-size="17" fill="#241f18">{label}</text>'
                '</g>')
    b.append(polaroid(170, 440, -6, "SUSPECT A", "#16181f"))
    b.append(polaroid(430, 450, 5, "SUSPECT B", "#16181f"))
    # pins + red string with a broken clue between
    b.append('<path d="M172 350 C 240 420, 330 330, 428 362" fill="none" stroke="#b3261e" stroke-width="3"/>')
    b.append('<path d="M172 350 C 220 520, 300 560, 300 600" fill="none" stroke="#b3261e" stroke-width="3"/>')
    b.append('<path d="M428 362 C 400 520, 320 560, 300 600" fill="none" stroke="#b3261e" stroke-width="3"/>')
    for (x, y) in [(172, 350), (428, 362), (300, 600)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#b3261e" stroke="#5a0f0a" stroke-width="2"/><circle cx="{x-2}" cy="{y-2}" r="2.5" fill="#ffb3a8"/>')
    # note card with contradictory times
    b.append('<g transform="translate(300 652) rotate(-3)" filter="url(#small)">'
             '<rect x="-128" y="-38" width="256" height="76" fill="#f6efdc"/>'
             '<line x1="-118" y1="-6" x2="118" y2="-6" stroke="#a8c0d8" stroke-width="1"/>'
             '<line x1="-118" y1="18" x2="118" y2="18" stroke="#a8c0d8" stroke-width="1"/>'
             '<text x="-112" y="-12" font-family="\'Special Elite\'" font-size="17" fill="#241f18">A: "We left at 8:15"</text>'
             '<text x="-112" y="12" font-family="\'Special Elite\'" font-size="17" fill="#241f18">B: "We left at 9:30"</text>'
             '<path d="M-118 26 q 120 -8 236 0" fill="none" stroke="#b3261e" stroke-width="3"/>'
             '</g>')
    # stamp
    b.append('<g transform="translate(420 724) rotate(-8)" filter="url(#rough)" opacity=".85">'
             '<rect x="-108" y="-26" width="216" height="52" rx="6" fill="none" stroke="#b3261e" stroke-width="5"/>'
             '<text x="0" y="10" text-anchor="middle" font-family="\'Special Elite\'" font-size="27" fill="#b3261e" letter-spacing="4">CONFIDENTIAL</text>'
             '</g>')
    # paper clip
    b.append('<path d="M478 118 v-40 a14 14 0 0 1 28 0 v86 a20 20 0 0 1 -40 0 v-70" fill="none" stroke="#9aa0a8" stroke-width="5" stroke-linecap="round"/>')
    b.append('<text x="300" y="788" text-anchor="middle" font-family="\'DM Mono\'" font-size="13" letter-spacing="3" fill="#c9963f">TWO SUSPECTS · ONE ALIBI</text>')
    return wrap(defs, "".join(b))


# ------------------------------------------------------------------ Castle Roads
def castle_roads():
    T = 150
    defs = '''
    <pattern id="grass" width="12" height="12" patternUnits="userSpaceOnUse">
      <rect width="12" height="12" fill="#5d8a3c"/>
      <path d="M2 10 l2 -5 M8 11 l1 -4 M6 4 l1 -3" stroke="#4b7430" stroke-width="1.4" stroke-linecap="round"/>
    </pattern>
    <pattern id="brick" width="16" height="10" patternUnits="userSpaceOnUse">
      <rect width="16" height="10" fill="#a4543a"/>
      <path d="M0 5 H16 M8 0 V5 M0 5 V10 M16 5 V10" stroke="#7a3624" stroke-width="1.2"/>
    </pattern>
    <filter id="tile"><feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="#000" flood-opacity=".45"/></filter>
    <filter id="drop"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#000" flood-opacity=".6"/></filter>
    <linearGradient id="bevel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".3"/>
    </linearGradient>
    '''
    # tiles: (row, col): dict(roads=set, city=set, mon=bool, meeple=color)
    M = {
        (0, 0): dict(mon=True),
        (0, 1): dict(city="SE"), (0, 2): dict(city="SW"), (0, 3): dict(roads="S"),
        (1, 0): dict(roads="S"), (1, 1): dict(city="NE"), (1, 2): dict(city="NW"), (1, 3): dict(roads="NS"),
        (2, 0): dict(roads="NS"), (2, 1): dict(roads="ES"), (2, 2): dict(roads="EW"), (2, 3): dict(roads="NW"),
        (3, 0): dict(roads="NE"), (3, 1): dict(roads="NEW"), (3, 2): dict(roads="EW"), (3, 3): dict(roads="WS"),
        (4, 0): dict(), (4, 1): dict(mon=True), (4, 2): dict(city="S"), (4, 3): dict(roads="NS"),
        (5, 0): dict(city="E"), (5, 1): dict(city="WN"), (5, 2): dict(city="N"), (5, 3): dict(roads="N"),
    }
    meeples = {(1, 1): "#d55e00", (2, 2): "#0a6fc2", (4, 1): "#d55e00", (5, 1): "#f0d43a", (1, 3): "#0a6fc2"}
    edge_mid = {"N": (T/2, 0), "S": (T/2, T), "E": (T, T/2), "W": (0, T/2)}
    city_shape = {
        "N": f"M0 0 H{T} Q {T/2} {T*0.55} 0 0 Z",
        "S": f"M0 {T} H{T} Q {T/2} {T*0.45} 0 {T} Z",
        "E": f"M{T} 0 V{T} Q {T*0.45} {T/2} {T} 0 Z",
        "W": f"M0 0 V{T} Q {T*0.55} {T/2} 0 0 Z",
    }
    corner = {
        frozenset("SE"): f"M{T} 0 V{T} H0 Q {T*0.2} {T*0.2} {T} 0 Z",
        frozenset("SW"): f"M0 0 V{T} H{T} Q {T*0.8} {T*0.2} 0 0 Z",
        frozenset("NE"): f"M0 0 H{T} V{T} Q {T*0.2} {T*0.8} 0 0 Z",
        frozenset("NW"): f"M0 {T} V0 H{T} Q {T*0.8} {T*0.8} 0 {T} Z",
    }
    defs += '''
    <linearGradient id="oak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b4527"/><stop offset="1" stop-color="#3a2312"/></linearGradient>
    <pattern id="grain" width="600" height="38" patternUnits="userSpaceOnUse"><rect width="600" height="38" fill="none"/>
      <path d="M0 37 H600" stroke="#000" stroke-opacity=".28" stroke-width="3"/><path d="M0 12 C150 9 300 15 600 11 M0 25 C200 28 380 22 600 26" stroke="#000" stroke-opacity=".09" stroke-width="1.5" fill="none"/></pattern>
    <radialGradient id="candle" cx=".5" cy=".42" r=".7"><stop offset="0" stop-color="#ffba60" stop-opacity=".28"/><stop offset=".55" stop-color="#ff963c" stop-opacity=".06"/><stop offset="1" stop-color="#080401" stop-opacity=".7"/></radialGradient>
    <linearGradient id="vel" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#f8edd2"/><stop offset=".5" stop-color="#f1e4c3"/><stop offset="1" stop-color="#ddc795"/></linearGradient>
    <linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3d47e"/><stop offset=".6" stop-color="#b8892a"/><stop offset="1" stop-color="#7a5a14"/></linearGradient>
    <radialGradient id="wax" cx=".38" cy=".34" r=".7"><stop offset="0" stop-color="#e0645a"/><stop offset=".5" stop-color="#a8322a"/><stop offset="1" stop-color="#6b1a14"/></radialGradient>
    <radialGradient id="lacq" cx=".35" cy=".25" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".6"/><stop offset=".35" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></radialGradient>
    '''
    b = ['<rect width="600" height="800" fill="url(#oak)"/><rect width="600" height="800" fill="url(#grain)"/>']
    ox, oy = 0, -50
    for (r, c), t in M.items():
        x, y = ox + c * T, oy + r * T
        g = [f'<g transform="translate({x} {y})">', f'<rect x="1.5" y="1.5" width="{T-3}" height="{T-3}" rx="5" fill="url(#grass)"/>']
        city = t.get("city", "")
        wall = {
            "N": f"M{T} 0 Q {T/2} {T*0.55} 0 0", "S": f"M{T} {T} Q {T/2} {T*0.45} 0 {T}",
            "E": f"M{T} {T} Q {T*0.45} {T/2} {T} 0", "W": f"M0 {T} Q {T*0.55} {T/2} 0 0",
            frozenset("SE"): f"M0 {T} Q {T*0.2} {T*0.2} {T} 0", frozenset("SW"): f"M{T} {T} Q {T*0.8} {T*0.2} 0 0",
            frozenset("NE"): f"M{T} {T} Q {T*0.2} {T*0.8} 0 0", frozenset("NW"): f"M{T} 0 Q {T*0.8} {T*0.8} 0 {T}",
        }
        keys = [frozenset(city)] if (len(city) == 2 and frozenset(city) in corner) else list(city)
        for k in keys:
            d = corner[k] if isinstance(k, frozenset) else city_shape[k]
            g.append(f'<path d="{d}" fill="url(#brick)"/>')
            g.append(f'<path d="{wall[k]}" fill="none" stroke="#e8dcc0" stroke-width="7" stroke-linecap="round"/>')
            g.append(f'<path d="{wall[k]}" fill="none" stroke="#5b4a32" stroke-width="2.5" stroke-dasharray="7 6"/>')
        roads = t.get("roads", "")
        segs = []
        if len(roads) == 2 and roads[0] + roads[1] not in ("NS", "SN", "EW", "WE"):
            (x1, y1), (x2, y2) = edge_mid[roads[0]], edge_mid[roads[1]]
            segs.append(f"M{x1} {y1} Q {T/2} {T/2} {x2} {y2}")
        else:
            for e in roads:
                ex, ey = edge_mid[e]
                end = (T/2, T/2) if len(roads) != 2 else None
                if len(roads) == 2:
                    segs = [f"M{edge_mid[roads[0]][0]} {edge_mid[roads[0]][1]} L{edge_mid[roads[1]][0]} {edge_mid[roads[1]][1]}"]
                    break
                segs.append(f"M{ex} {ey} L{T/2} {T/2}")
        for d in segs:
            g.append(f'<path d="{d}" fill="none" stroke="#5b4a32" stroke-width="22" stroke-linecap="round"/>')
            g.append(f'<path d="{d}" fill="none" stroke="#e6dcc4" stroke-width="15" stroke-linecap="round"/>')
        if len(roads) in (1, 3):
            g.append(f'<rect x="{T/2-15}" y="{T/2-15}" width="30" height="26" rx="3" fill="#c9b48a" stroke="#5b4a32" stroke-width="3"/>'
                     f'<path d="M{T/2-19} {T/2-13} L{T/2} {T/2-30} L{T/2+19} {T/2-13} Z" fill="#a4543a" stroke="#5b4a32" stroke-width="3"/>')
        if t.get("mon"):
            g.append(f'<rect x="{T/2-26}" y="{T/2-14}" width="52" height="40" rx="3" fill="#e6dcc4" stroke="#5b4a32" stroke-width="3"/>'
                     f'<path d="M{T/2-32} {T/2-12} L{T/2} {T/2-40} L{T/2+32} {T/2-12} Z" fill="#a4543a" stroke="#5b4a32" stroke-width="3"/>'
                     f'<rect x="{T/2-7}" y="{T/2+6}" width="14" height="20" rx="7" fill="#5b4a32"/>'
                     f'<path d="M{T/2} {T/2-58} v18 M{T/2-7} {T/2-50} h14" stroke="#5b4a32" stroke-width="3"/>')
        g.append(f'<rect x="1.5" y="1.5" width="{T-3}" height="{T-3}" rx="5" fill="url(#bevel)"/>')
        g.append(f'<rect x="1.5" y="1.5" width="{T-3}" height="{T-3}" rx="5" fill="none" stroke="#1d232b" stroke-opacity=".55" stroke-width="2"/>')
        if (r, c) in meeples:
            col = meeples[(r, c)]
            mx, my = (T*0.7, T*0.62) if t.get("roads") else (T*0.5, T*0.45)
            g.append(f'<g transform="translate({mx} {my})" filter="url(#tile)">'
                     f'<path d="M0 -24 a9 9 0 1 1 0.1 0 Z M-6 -14 h12 l12 8 l-3 6 l-8 -3 l7 26 h-11 l-3 -12 l-3 12 h-11 l7 -26 l-8 3 l-3 -6 Z" '
                     f'fill="{col}" stroke="#1d232b" stroke-width="2.5" stroke-linejoin="round"/>'
                     f'<path d="M0 -24 a9 9 0 1 1 0.1 0 Z M-6 -14 h12 l12 8 l-3 6 l-8 -3 l7 26 h-11 l-3 -12 l-3 12 h-11 l7 -26 l-8 3 l-3 -6 Z" fill="url(#lacq)"/></g>')
        g.append("</g>")
        b.append(f'<g filter="url(#tile)">{"".join(g)}</g>')
    b.append('<rect width="600" height="800" fill="url(#candle)"/>')
    # title: a vellum charter with a madder and gold border, a gold-leaf initial and a wax seal
    b.append('<g filter="url(#drop)" transform="rotate(-2 300 400)"><rect x="40" y="270" width="520" height="250" rx="4" fill="url(#vel)"/>'
             '<rect x="50" y="280" width="500" height="230" fill="none" stroke="#8a2a20" stroke-width="4"/>'
             '<rect x="56" y="286" width="488" height="218" fill="none" stroke="#b88a26" stroke-width="2"/>'
             '<rect x="118" y="300" width="84" height="96" rx="5" fill="url(#leaf)" stroke="#6b1f17" stroke-width="4"/>'
             '<text x="160" y="380" text-anchor="middle" font-family="Germania One" font-size="96" fill="#fff6d6" stroke="#6b1f17" stroke-width="2" paint-order="stroke">C</text>'
             '<text x="208" y="380" font-family="Germania One" font-size="96" fill="#6b1f17">astle</text>'
             '<text x="300" y="478" text-anchor="middle" font-family="Germania One" font-size="96" fill="#6b1f17">Roads</text>'
             '<circle cx="526" cy="496" r="40" fill="url(#wax)"/><circle cx="526" cy="496" r="30" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="4"/>'
             '<path d="M512 514 h28 v-6 h-4 l2 -16 h4 v-12 h-6 v5 h-5 v-5 h-6 v5 h-5 v-5 h-6 v12 h4 l2 16 h-4 z" fill="#5a120d" fill-opacity=".6"/></g>')
    b.append('<rect x="0" y="748" width="600" height="52" fill="#2a180a" opacity=".9"/>'
             '<text x="300" y="782" text-anchor="middle" font-family="Albert Sans" font-weight="700" font-size="19" fill="#f1e4c3">Tile laying for 2 to 5 players</text>')
    return wrap(defs, "".join(b))


COVERS = {
    "beam-of-ra": beam_of_ra,
    "jeopardy": jeopardy,
    "battle-pets": battle_pets,
    "bee": bee,
    "airtight": airtight,
    "castle-roads": castle_roads,
}
