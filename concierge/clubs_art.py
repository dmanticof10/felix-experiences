"""Original artwork for the club cards (no photos, no logos): one small animated SVG scene per club.
Each scene is 320x200. Animated parts use the classes .tw (twinkle), .beam, .spin, .shim, .pulse, .lit (see concierge.css)."""
import math, random

W, H = 320, 200

def _svg(body, defs=""):
    return (f'<svg class="club-svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'<defs>{defs}</defs>{body}</svg>')

def _bg(id_, top, bottom):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient>')

def _glow(id_, color, op=0.55):
    return (f'<radialGradient id="{id_}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')

def _stars(n, seed, color="#fff", ymax=90):
    r = random.Random(seed)
    return "".join(f'<circle class="tw" style="--t:{r.uniform(0,3):.2f}s" cx="{r.uniform(4,W-4):.1f}" cy="{r.uniform(4,ymax):.1f}" r="{r.uniform(.5,1.3):.2f}" fill="{color}"/>' for _ in range(n))

def caramelo():
    beams = "".join(f'<polygon class="beam" style="--t:{i*0.35:.2f}s" points="160,18 {60+i*50},200 {100+i*50},200" fill="url(#cbm)"/>' for i in range(5))
    ball = ('<g class="spin-wrap"><circle cx="160" cy="34" r="20" fill="url(#cball)"/>'
            + "".join(f'<line x1="140" y1="{34+k*6}" x2="180" y2="{34+k*6}" stroke="#7A5313" stroke-width=".6" opacity=".7"/>' for k in range(-3, 4))
            + "".join(f'<ellipse cx="160" cy="34" rx="{w}" ry="20" fill="none" stroke="#7A5313" stroke-width=".6" opacity=".7"/>' for w in (6, 12, 18))
            + '<circle class="tw" style="--t:.4s" cx="152" cy="27" r="3" fill="#FFF6DA"/></g>')
    floor = '<ellipse class="pulse" cx="160" cy="196" rx="150" ry="26" fill="url(#cfl)"/>'
    defs = (_bg("cbg", "#1A0F04", "#3B2208") + _glow("cfl", "#F2B544", .7) +
            '<linearGradient id="cbm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD98A" stop-opacity=".55"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></linearGradient>'
            '<radialGradient id="cball" cx=".35" cy=".35"><stop offset="0" stop-color="#FFF1C7"/><stop offset=".6" stop-color="#E2A73E"/><stop offset="1" stop-color="#8A5B14"/></radialGradient>')
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#cbg)"/>{beams}{floor}<line x1="160" y1="0" x2="160" y2="14" stroke="#E2A73E"/>{ball}{_stars(18, 1, "#FFE3A3", 190)}', defs)

def costa():
    lights = "".join(f'<circle class="tw" style="--t:{i*0.18:.2f}s" cx="{12+i*21}" cy="{24+8*math.sin(i/2.2):.1f}" r="2.2" fill="#FFE1A8"/>' for i in range(15))
    wire = "M0 22 " + " ".join(f"L{12+i*21} {24+8*math.sin(i/2.2):.1f}" for i in range(15)) + f" L{W} 22"
    shimmer = "".join(f'<rect class="shim" style="--t:{i*0.3:.1f}s" x="{150-i*6-(i%2)*14}" y="{128+i*9}" width="{20+i*12}" height="2" rx="1" fill="#FFC27A" opacity=".7"/>' for i in range(7))
    defs = _bg("kbg", "#2A1B3D", "#F0875A") + _bg("kriv", "#5B3B5C", "#151826") + _glow("ksun", "#FFB36B", .9)
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#kbg)"/><circle cx="160" cy="120" r="70" fill="url(#ksun)"/>'
                f'<circle cx="160" cy="122" r="26" fill="#FFC98A"/><rect y="122" width="{W}" height="78" fill="url(#kriv)"/>{shimmer}'
                f'<path d="{wire}" fill="none" stroke="#2B1A12" stroke-width="1"/>{lights}', defs)

def tequila():
    tiles = []
    for row in range(5):
        for col in range(10):
            tiles.append(f'<rect class="tw" style="--t:{(row*7+col*3)%13*0.22:.2f}s" x="{col*32+1}" y="{row*24+2}" width="30" height="22" rx="2" fill="#FF5C9A" fill-opacity=".22"/>')
    beams = "".join(f'<polygon class="beam" style="--t:{i*0.5:.1f}s" points="{20+i*90},0 {i*90-20},200 {i*90+30},200" fill="url(#tqb)"/>' for i in range(4))
    defs = _bg("tqbg", "#1E0716", "#3C0A2A") + '<linearGradient id="tqb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF8FBE" stop-opacity=".5"/><stop offset="1" stop-color="#FF8FBE" stop-opacity="0"/></linearGradient>' + _glow("tqf", "#FF5C9A", .6)
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#tqbg)"/>{"".join(tiles)}{beams}<ellipse class="pulse" cx="160" cy="200" rx="170" ry="40" fill="url(#tqf)"/>', defs)

def jet():
    r = random.Random(4)
    towers, wins = [], []
    x = 0
    while x < W:
        w = r.randint(18, 34); h = r.randint(40, 95)
        towers.append(f'<rect x="{x}" y="{120-h}" width="{w}" height="{h}" fill="#0E1A2B"/>')
        for wy in range(120 - h + 6, 116, 9):
            for wx in range(x + 4, x + w - 4, 7):
                if r.random() < .35:
                    wins.append(f'<rect class="tw" style="--t:{r.uniform(0,4):.1f}s" x="{wx}" y="{wy}" width="3" height="4" fill="#9FE3FF"/>')
        x += w + 2
    refl = "".join(f'<rect class="shim" style="--t:{i*0.25:.2f}s" x="{r.randint(0,290)}" y="{128+i*8}" width="{r.randint(14,40)}" height="1.6" fill="#6FD3FF" opacity=".6"/>' for i in range(9))
    defs = _bg("jbg", "#050B16", "#0F2A44") + _bg("jw", "#0A1B2E", "#03070D")
    trail = '<line class="streak" x1="-60" y1="30" x2="40" y2="12" stroke="#E8FAFF" stroke-width="1.6" stroke-linecap="round"/>'
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#jbg)"/>{_stars(22, 7, "#CFF3FF", 60)}{trail}{"".join(towers)}{"".join(wins)}'
                f'<rect y="120" width="{W}" height="80" fill="url(#jw)"/>{refl}', defs)

def bananna():
    leaves = []
    for i, (x, y, a, s) in enumerate([(40, 200, -35, 1.1), (90, 210, -10, .9), (250, 205, 30, 1.15), (290, 215, 8, .85), (170, 220, 0, .7)]):
        leaves.append(f'<g class="sway" style="--t:{i*0.6:.1f}s;transform-origin:{x}px {y}px"><path transform="translate({x} {y}) rotate({a}) scale({s})" '
                      f'd="M0 0 C -30 -60 -10 -120 0 -150 C 10 -120 30 -60 0 0 Z M0 0 L0 -145" fill="none" stroke="#C9F05A" stroke-width="2.2" stroke-linejoin="round"/></g>')
    defs = _bg("bbg", "#0C1A0B", "#1E3A12") + _glow("bsun", "#F5D547", .75)
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#bbg)"/><circle class="pulse" cx="160" cy="80" r="80" fill="url(#bsun)"/>'
                f'<circle cx="160" cy="80" r="22" fill="none" stroke="#F5D547" stroke-width="2.5"/>{"".join(leaves)}', defs)

def afrika():
    rings = "".join(f'<circle cx="160" cy="118" r="{r}" fill="none" stroke="#E7B56A" stroke-width="1" opacity="{1 - r/150:.2f}"/>' for r in range(30, 150, 14))
    band = "".join(f'<polygon points="{x},200 {x+10},182 {x+20},200" fill="{"#D9774B" if (x//20)%2 else "#E7B56A"}"/>' for x in range(0, W, 20))
    band2 = "".join(f'<rect x="{x}" y="176" width="10" height="3" fill="#E7B56A"/>' for x in range(5, W, 20))
    defs = _bg("abg", "#1C0E08", "#4A2312") + _glow("asun", "#F2A35E", .9)
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#abg)"/><circle class="pulse" cx="160" cy="118" r="90" fill="url(#asun)"/>'
                f'<circle cx="160" cy="118" r="28" fill="#F0B070"/>{rings}{band2}{band}', defs)

def moscu():
    lasers = "".join(f'<line class="laser" style="--t:{i*0.12:.2f}s" x1="160" y1="210" x2="{160+260*math.sin(math.radians(a)):.1f}" y2="{210-260*math.cos(math.radians(a)):.1f}" stroke="{c}" stroke-width="1.2" opacity=".75"/>'
                     for i, (a, c) in enumerate(zip(range(-70, 75, 10), ["#8FB6FF", "#B49CFF"] * 8)))
    defs = _bg("mbg", "#07081A", "#1A1545") + _glow("mgl", "#8C7CF0", .7)
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#mbg)"/>{_stars(26, 9, "#DCE6FF", 120)}<g class="fan" style="transform-origin:160px 210px">{lasers}</g>'
                f'<ellipse class="pulse" cx="160" cy="205" rx="120" ry="34" fill="url(#mgl)"/>', defs)

def cruza():
    field = "".join(f'<line x1="{160 - (k*90)}" y1="200" x2="{160 - k*18}" y2="110" stroke="#8BD6A6" stroke-width=".8" opacity=".5"/>' for k in range(-3, 4))
    mallet = lambda ang: (f'<g transform="rotate({ang} 160 120)"><line x1="160" y1="40" x2="160" y2="150" stroke="#F3E6C8" stroke-width="3" stroke-linecap="round"/>'
                          f'<rect x="146" y="148" width="28" height="9" rx="4" fill="#E7B56A"/></g>')
    defs = _bg("pbg", "#06140D", "#0E3A22") + _bg("pfl", "#14532F", "#0A2416") + _glow("pmoon", "#FFF3D1", .6)
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#pbg)"/>{_stars(16, 11, "#E9FFE9", 80)}<circle cx="262" cy="40" r="26" fill="url(#pmoon)"/><circle cx="262" cy="40" r="11" fill="#FFF3D1"/>'
                f'<rect y="110" width="{W}" height="90" fill="url(#pfl)"/>{field}<g class="sway" style="--t:0s;transform-origin:160px 120px">{mallet(-28)}{mallet(28)}</g>'
                f'<circle class="pulse" cx="160" cy="168" r="7" fill="#FFFFFF"/>', defs)

def hundred():
    dots = []
    for i in range(100):
        a = math.radians(i * 3.6 - 90)
        dots.append(f'<circle class="lit" style="--t:{i*0.06:.2f}s" cx="{160+78*math.cos(a):.1f}" cy="{100+78*math.sin(a):.1f}" r="2.1" fill="#F4F1EA"/>')
    defs = _bg("hbg", "#0B0B0D", "#22232A") + _glow("hgl", "#C9C3B6", .35)
    return _svg(f'<rect width="{W}" height="{H}" fill="url(#hbg)"/><circle cx="160" cy="100" r="95" fill="url(#hgl)"/>{"".join(dots)}'
                f'<text x="160" y="116" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="46" font-weight="300" fill="#F4F1EA" letter-spacing="2">100</text>', defs)

ART = {"caramelo": (caramelo, "#E8A33D"), "costa7070": (costa, "#F08A5D"), "tequila": (tequila, "#FF5C9A"),
       "jet": (jet, "#4FC3F7"), "bananna": (bananna, "#D7E85A"), "afrika": (afrika, "#E59B5B"),
       "moscu": (moscu, "#9C8CFF"), "cruza": (cruza, "#5CC98A"), "hundred": (hundred, "#E6E1D6")}
