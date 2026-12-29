"""Israeli site only: the drawn Buenos Aires street that sits at the bottom of the page openings (28 Dec 2026).
Day in light mode, night in dark mode. Everything is drawn here from simple shapes; colours and movement live in il-scene.css."""
import random

G = 300                                      # ground line, in a 1600 x 340 drawing
def r(x, y, w, h, c, rx=0): return f'<rect class="{c}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"' + (f' rx="{rx:g}"' if rx else "") + "/>"
def p(d, c): return f'<path class="{c}" d="{d}"/>'
def ci(x, y, q, c): return f'<circle class="{c}" cx="{x:g}" cy="{y:g}" r="{q:g}"/>'

_R = random.Random(11)
def wins(x, y, cols, rows, dx, dy, w=7, h=11, arch=False):
    """a grid of windows; at night some are lit"""
    out = ""
    for j in range(rows):
        for i in range(cols):
            c = "w" + (" on" if _R.random() < .55 else "") + (" tw" if _R.random() < .07 else "")
            X, Y = x + i * dx, y + j * dy
            out += p(f"M{X:g} {Y+h:g}v-{h-w/2:g}a{w/2:g} {w/2:g} 0 0 1 {w:g} 0v{h-w/2:g}z", c) if arch else r(X, Y, w, h, c, 1)
    return out

def tree(x, s=1.0, d=0):
    b = [(-24, -78, 22), (4, -96, 27), (30, -76, 21), (-6, -66, 24), (14, -62, 20)]; hi = [(-12, -100, 13), (16, -106, 12), (-32, -84, 9), (34, -86, 9)]
    return (f'<g transform="translate({x} {G}) scale({s})">' + p("M-4 0q3-30 0-52l-12-16 4-3 11 13 5-19 5 1-2 22 12-12 3 4-14 17q-2 22 3 45z", "trunk")
            + f'<g class="sway" style="animation-delay:-{d}s">' + "".join(ci(a, c, q, "jac") for a, c, q in b) + "".join(ci(a, c, q, "jac2") for a, c, q in hi) + "</g></g>")

def lamp(x): return r(x - 1.2, G - 52, 2.4, 52, "iron") + p(f"M{x} {G-50}q0-10 11-10M{x} {G-50}q0-10-11-10", "ironl")

def city():
    body, lit = [], []
    B, W = body.append, lit.append
    # --- the footbridge in Puerto Madero
    B(r(0, 278, 236, 22, "water")); B(p("M0 270h236v7H0z", "white")); B(p("M96 272L36 128l8-2 70 146z", "white"))
    B("".join(p(f"M{40+i*7.2:.1f} {136+i*17:.1f}L{116+i*13:.0f} 271", "cable") for i in range(8)))
    B(r(92, 272, 26, 28, "stone2"))
    # --- painted houses of La Boca
    for x, y, w, c, cr in ((244, 214, 44, "h1", "h4"), (288, 196, 40, "h2", "h1"), (328, 222, 46, "h3", "h2"), (374, 204, 40, "h4", "h3")):
        B(r(x, y, w, G - y, c)); B(r(x - 1, y - 5, w + 2, 6, cr)); B("".join(p(f"M{x+k} {y+3}v{G-y-3}", "corr") for k in range(5, w, 5)))
        B(r(x + 5, G - 27, 11, 27, cr)); B(r(x + w - 19, y + 34, 16, 3, cr)); W(wins(x + 7, y + 13, 2, 1, w - 22, 20, 9, 13)); W(wins(x + w - 16, G - 30, 1, 1, 1, 1, 10, 13))
    n0, m0 = len(body), len(lit)
    # --- Palacio Barolo, with the lighthouse on its roof
    B(r(432, 150, 118, 150, "cream")); B(r(428, 146, 126, 6, "cream2")); B(r(432, 252, 118, 5, "cream2"))
    for x in (438, 528): B(p(f"M{x} 148v-12a8 10 0 0 1 16 0v12z", "cream2"))
    B(r(466, 92, 50, 58, "cream")); B(r(462, 90, 58, 5, "cream2")); B(p("M470 90q21-44 42 0z", "cream2")); B(r(484, 48, 14, 18, "cream")); B(p("M482 48q9-14 18 0z", "copper")); B(r(490, 26, 2, 12, "iron"))
    for x in (438, 530): B(p(f"M{x} 170h12v5h-12zM{x} 196h12v5h-12zM{x} 222h12v5h-12z", "cream2"))
    W(wins(441, 160, 6, 3, 18, 27, 8, 14, True)); W(wins(474, 104, 3, 2, 14, 22, 7, 13, True)); W(wins(441, 264, 6, 1, 18, 20, 9, 22, True)); W(r(487, 52, 8, 10, "w on"))
    T = f'<g transform="translate(491 {G}) scale(.8) translate(-491 -{G})">'
    body[n0:] = [T + "".join(body[n0:]) + "</g>"]; lit[m0:] = [T + "".join(lit[m0:]) + "</g>"]
    # --- corner building with an awning
    B(r(568, 186, 104, 114, "stone")); B(p("M566 186h108l-7-24H573z", "slate")); B(r(566, 183, 108, 4, "stone2")); B(r(568, 246, 104, 4, "stone2"))
    B(p("M576 258h88l5 14h-98z", "awn")); B("".join(p(f"M{576+k*14.67:.1f} 258h14.6l{(k+1-3)*.83*2:.1f} 14h-16.3z", "awn2") for k in (0, 2, 4)))
    W(wins(578, 196, 5, 2, 19, 25, 9, 15)); W(r(578, 275, 26, 20, "w on")); W(r(612, 275, 14, 25, "w on")); W(r(634, 275, 26, 20, "w on"))
    # --- the Obelisco
    B(p("M784 300l5-206 11-28 11 28 5 206z", "white")); B(p("M800 66l11 28 5 206h-16z", "white2")); B(r(774, 294, 52, 6, "stone2")); W(r(797.6, 101, 4.8, 8, "w on"))
    # --- the Congress and its green dome
    B(r(888, 216, 188, 84, "cream")); B(r(884, 212, 196, 6, "cream2")); B(p("M944 212h76v-10l-38-20-38 20z", "cream2")); B(r(952, 150, 60, 36, "cream"))
    B(r(948, 147, 68, 5, "cream2")); B(p("M954 147q0-56 28-62q28 6 28 62z", "copper")); B(p("M982 85q-9 26-9 62h18q0-36-9-62z", "copper2")); B(r(977, 68, 10, 18, "cream")); B(p("M975 68q7-12 14 0z", "copper")); B(r(981.3, 50, 1.6, 12, "iron"))
    B("".join(r(948 + k * 11.6, 218, 5, 62, "cream2") for k in range(6))); B(r(940, 280, 84, 20, "stone2"))
    for x in (892, 1036): B(p(f"M{x} 212v-8q18-14 36 0v8z", "copper"))
    W(wins(896, 228, 3, 3, 15, 24, 7, 13)); W(wins(1032, 228, 3, 3, 15, 24, 7, 13)); W(wins(958, 158, 5, 1, 11, 20, 5, 18, True))
    # --- old apartment houses with balconies
    B(r(1128, 178, 74, 122, "rose")); B(p("M1126 178h78l-8-26h-62z", "slate")); B(r(1206, 206, 58, 94, "stone")); B(r(1204, 202, 62, 5, "stone2"))
    for y in (212, 240, 268): B(r(1126, y, 78, 2.4, "iron"))
    W(wins(1136, 188, 4, 4, 17, 28, 9, 17, True)); W(wins(1214, 214, 3, 3, 16, 27, 9, 14))
    # --- the steel flower: open by day, closed at night
    B(p("M1290 300q88-22 176 0z", "grass"))
    pet = "".join(f'<g class="petal" style="--a:{a}deg">' + p("M0 0C-22-22-20-62 0-82C20-62 22-22 0 0z", "steel" if k % 2 else "steel2") + p("M0-4V-66", "vein") + "</g>" for k, a in enumerate((-78, 78, -47, 47, -16, 16)))
    B(f'<g transform="translate(1378 288)">{r(-2.5, -14, 5, 16, "steel2")}<g transform="translate(0 -12)">{pet}</g></g>')
    # --- towers by the river
    for x, y, w, c in ((1486, 150, 42, "glass"), (1532, 186, 34, "glass2"), (1570, 168, 40, "glass")):
        B(r(x, y, w, G - y, c)); W(wins(x + 6, y + 10, (w - 6) // 11, (G - y - 20) // 17, 11, 17, 6, 9))
    lamps = (420, 740, 860, 1180, 1470)
    bulbs = "".join(ci(x + k, G - 57, 4, "bulb") for x in lamps for k in (-12, 12))
    front = tree(700, 1.0, 0) + tree(1100, .92, 2) + tree(1258, .8, 1) + tree(248, .62, 3) + tree(560, .72, 1.6) + "".join(lamp(x) for x in lamps)
    far = "".join(r(x, y, w, G - y, "far") for x, y, w in ((150, 232, 60), (208, 214, 44), (400, 200, 50), (548, 214, 40), (660, 196, 52), (708, 222, 60), (764, 208, 26), (826, 226, 40), (862, 198, 44), (1066, 190, 40), (1100, 214, 46), (1258, 188, 36), (1290, 216, 60), (1346, 200, 40), (1440, 210, 60)))
    return (f'<svg class="bz-city" viewBox="0 0 1600 340" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false"><defs><linearGradient id="bzb"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".75"/><stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/></linearGradient><filter id="bzn" x="0" y="0" width="100%" height="100%" filterUnits="objectBoundingBox" color-interpolation-filters="sRGB"><feColorMatrix values=".34 .06 0 0 0 .02 .42 .02 0 .01 0 .08 .60 0 .05 0 0 0 1 0"/></filter></defs><style>html[data-theme=dark] .bz-city .dim{{filter:url(#bzn)}}</style>'
            f'<g class="dim">{far}</g><g class="beam"><path d="M491 105.6L911 58V153z" fill="url(#bzb)"/></g><g class="dim">{"".join(body)}</g><g class="wins">{"".join(lit)}</g><g class="dim">{front}</g>{bulbs}'
            f'{r(-2000, G, 6000, 40, "road")}{r(-2000, G, 6000, 3, "kerb")}<path class="dash" d="M-1200 321H2800"/></svg>')

BUS = ('<svg viewBox="0 0 150 62" aria-hidden="true"><path fill="#C5342B" d="M4 12Q4 4 12 4H134Q143 4 145 14L148 34V50H4z"/><path fill="#fff" d="M4 31H147.6L148 38H4z"/><path fill="#1D4E89" d="M4 38H148V50H4z"/>'
       '<g class="bz-glass"><rect x="10" y="10" width="19" height="17" rx="2"/><rect x="33" y="10" width="19" height="17" rx="2"/><rect x="56" y="10" width="19" height="17" rx="2"/><rect x="79" y="10" width="19" height="17" rx="2"/><path d="M121 10H134Q138 10 139 15L141.6 28H121z"/></g>'
       '<rect x="102" y="9" width="15" height="39" rx="1.5" fill="#F3D27A"/><path stroke="#8A6A1E" d="M109.5 9V48"/><circle class="bz-lampf" cx="145" cy="43" r="2.6"/>'
       + "".join(f'<g><circle cx="{x}" cy="50" r="9" fill="#1B1F26"/><g class="wheel" style="transform-origin:{x}px 50px"><circle cx="{x}" cy="50" r="4.6" fill="#C9D2DC"/><path stroke="#5C6773" stroke-width="1.4" d="M{x-4.6} 50h9.2M{x} 45.4v9.2"/></g></g>' for x in (32, 122)) + "</svg>")
TAXI = ('<svg viewBox="0 0 88 36" aria-hidden="true"><path fill="#F5C518" d="M22 16L31 4Q32 2 35 2H57Q60 2 62 4L72 16z"/><path fill="#15181D" d="M4 28V21Q4 16 10 15.6L80 15Q86 16 86 22V28z"/><g class="bz-glass"><path d="M27 15L34 6H44V15zM47 6H57L65 15H47z"/></g><rect x="40" y="-1" width="11" height="4" rx="1" fill="#fff"/><circle class="bz-lampf" cx="5.5" cy="21" r="2"/>'
        + "".join(f'<circle cx="{x}" cy="28" r="6.4" fill="#0B0D10"/><circle cx="{x}" cy="28" r="2.8" fill="#C9D2DC"/>' for x in (21, 69)) + "</svg>")
PLANE = '<svg viewBox="0 0 120 40" aria-hidden="true"><path fill="#fff" d="M10 20Q12 15 22 15H92Q110 15 114 21Q110 26 92 26H26Q14 26 10 20z"/><path fill="#5BA8DC" d="M10 19L4 2H14L28 15z"/><path fill="#CFE0EE" d="M58 23L40 39H50L78 23zM62 15L52 5H59L78 15z"/><path stroke="#5BA8DC" stroke-width="2" stroke-dasharray="2.6 4" d="M34 19.5H98"/><circle class="bz-blink" cx="6" cy="3" r="2.4" fill="#FF5A4F"/></svg>'
CLOUD = '<svg viewBox="0 0 160 60" aria-hidden="true"><path d="M26 56A20 20 0 0 1 28 17A28 28 0 0 1 80 12A24 24 0 0 1 122 24A17 17 0 0 1 134 56z"/></svg>'

def scene(small=False):
    stars = "".join(f'<i style="left:{x}%;top:{y}%;animation-delay:-{d}s"></i>' for x, y, d in ((6, 14, 0), (14, 38, 1.2), (23, 9, 2.4), (33, 27, .6), (46, 12, 3), (55, 33, 1.8), (64, 8, .3), (72, 24, 2.1), (83, 13, 1.1), (92, 31, 2.8), (39, 45, 3.4), (88, 50, .9)))
    clouds = "".join(f'<span class="bz-cloud c{i}">{CLOUD}</span>' for i in ((1, 2) if small else (1, 2, 3)))
    petals = "" if small else "".join(f'<b class="bz-petal" style="left:{x}%;animation-delay:-{d}s;animation-duration:{t}s"></b>' for x, d, t in ((42, 0, 9), (43.6, 4, 11), (45, 7, 10), (67.6, 2, 10), (69.2, 6, 12)))
    return (f'<div class="bz{" sm" if small else ""}" aria-hidden="true" dir="ltr"><div class="bz-stars">{stars}</div><span class="bz-orb"></span>{clouds}'
            + ("" if small else f'<span class="bz-plane">{PLANE}</span>') + city() + petals + f'<span class="bz-taxi">{TAXI}</span><span class="bz-bus">{BUS}</span></div>')

STEAM = '<g class="steam"><path d="M46 26q-6-7 0-13t0-13"/><path d="M60 24q-6-7 0-13t0-13"/><path d="M74 26q-6-7 0-13t0-13"/></g>'
def sticker(key):
    import math
    if key == "empanada":
        cx, cy, R = 60, 84, 42
        dots = "".join(ci(cx + (R - 1) * math.cos(math.pi * (1 + i / 13)), cy + (R - 1) * math.sin(math.pi * (1 + i / 13)), 5.4, "e1") for i in range(14))
        cuts = "".join(f'<path class="e3" d="M{cx+(R+4)*math.cos(a):.1f} {cy+(R+4)*math.sin(a):.1f}L{cx+(R-8)*math.cos(a-.13):.1f} {cy+(R-8)*math.sin(a-.13):.1f}"/>' for a in (math.pi * (1 + (i + .5) / 13) for i in range(13)))
        art = dots + p(f"M{cx-R} {cy}a{R} {R} 0 0 1 {2*R} 0q0 6-6 6H{cx-R+6}q-6 0-6-6z", "e1") + cuts + ci(48, 68, 3.4, "e2") + ci(66, 62, 4.4, "e2") + ci(76, 76, 3, "e2") + ci(57, 78, 2.6, "e2")
    else:
        art = ('<path class="m3" d="M78 22L62 58"/><path class="m4" d="M80 17l-5 11"/>' + p("M34 50Q24 84 44 98Q60 106 76 98Q96 84 86 50z", "m1") + p("M44 58Q36 82 50 94Q42 92 37 84Q31 72 37 56z", "m5")
               + '<ellipse class="m2" cx="60" cy="50" rx="27" ry="8.4"/><ellipse class="m6" cx="60" cy="50" rx="21.5" ry="5.8"/><path class="m3" d="M69 42L63 51"/>')
    return f'<span class="bz-stick s-{key}" aria-hidden="true"><svg viewBox="0 0 120 112">{STEAM}{art}</svg></span>'

def say(h1):
    """the headline in Daniel's speech bubble, on two lines"""
    import html
    a, b = next(((h1[:i], h1[i + 1:]) for i in range(len(h1) // 3, len(h1)) if h1[i] == " " and (h1[i + 1] == "ב" or h1[i + 1:].startswith("in "))), (h1, ""))
    return f'<div class="bz-say"><h1><span>{html.escape(a)}</span> <span>{html.escape(b)}</span></h1></div>'

def lights():
    n, w = 9, 1200; s = w / n; d = "M0 6" + "".join(f"q{s/2:.1f} 40 {s:.1f} 0" for _ in range(n)); b = ""
    cols = ("#FFD66B", "#FF8F6B", "#8FD0FF", "#FFD66B", "#B9A2F0")
    for i in range(n):
        for k, t in enumerate((.2, .5, .8)):
            X = i * s + t * s; Y = 6 + 2 * t * (1 - t) * 40; j = i * 3 + k
            b += f'<path class="cord" d="M{X:.1f} {Y:.1f}v6"/><circle cx="{X:.1f}" cy="{Y+11:.1f}" r="5.4" fill="{cols[j%5]}" style="animation-delay:-{(j*7)%10*.4:.1f}s"/>'
    return f'<div class="bz-lights" aria-hidden="true"><svg viewBox="0 0 1200 46" preserveAspectRatio="xMidYMin slice"><path class="cord" d="{d}"/>{b}</svg></div>'
