"""Dark mode for the international site. Reads the finished light styles and writes the same rules with night colours,
so every page follows and a change to the light colours carries over by itself. The hand-made touches are in EXTRA."""
import colorsys, re

SKIP = re.compile(r"lux|concierge|\.svc|\.btn-light|\.btn-glass|\.btn-gold|\.btn-primary|:lang|:root|::selection|\.night-svg|\.il-taxi|\.pl-t-star")
PROP = re.compile(r"^(?:color|fill|stroke|background(?:-[a-z]+)?|border(?!-radius|-collapse|-spacing|.*radius)[a-z-]*|outline(?:-color)?|box-shadow|text-decoration-color|caret-color|accent-color|--(?:d1|d2|d3))$")
COL = re.compile(r"#[0-9A-Fa-f]{8}\b|#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b|rgba?\([\d.,\s%]+\)|(?<![\w-])(?:white|black)(?![\w-])")

def parse(v):
    if v in ("white", "black"): v = {"white": "#fff", "black": "#000"}[v]
    if v[0] == "#":
        h = v[1:]
        if len(h) == 3: h = "".join(c * 2 for c in h)
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1
        return int(h[:2], 16), int(h[2:4], 16), int(h[4:6], 16), a
    n = [float(t.strip("%")) for t in v[v.index("(") + 1:-1].split(",")]
    return n[0], n[1], n[2], (n[3] if len(n) > 3 else 1)

def lum(r, g, b):
    f = lambda c: c / 255 / 12.92 if c <= 10 else ((c / 255 + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)

def out(r, g, b, a):
    r, g, b = (round(max(0, min(255, c))) for c in (r, g, b))
    return "#%02X%02X%02X" % (r, g, b) if a >= 1 else f"rgba({r},{g},{b},{a:g})"

def mix(h, l, s, a):
    return out(*(c * 255 for c in colorsys.hls_to_rgb(h, l, s)), a)

def surface(v):
    r, g, b, a = parse(v)
    if lum(r, g, b) < .42 or (min(r, g, b) > 250 and a < .25): return v          # already dark or strong, or a glassy highlight
    if min(r, g, b) >= 252: return out(39, 30, 24, a)                             # white cards sit a little above the page
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if s > .55 and l < .8: return v                                              # strong colours stay
    if .04 < h < .2: h = .067                                                     # creams become warm brown, never olive
    if l > .955: return out(26, 20, 16, a) if l > .97 else out(32, 25, 20, a)
    return mix(h, min(.27, .12 + (.955 - l) * .8), min(s, .3), a)

def text(v):
    r, g, b, a = parse(v)
    if lum(r, g, b) > .26: return v
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if s > .24 and l > .12: return mix(h, .7, min(s, .62), a)
    return mix(.083, max(.7, .96 - .66 * l), .3, a)

def line(v):
    r, g, b, a = parse(v)
    if min(r, g, b) > 250: return v
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if lum(r, g, b) > .42: return mix(h, .27, min(s, .25), a)
    return mix(h, .62, min(s, .55), a) if l < .5 else v

def blocks(css):
    """[(selector, body)] with nested bodies left as text."""
    i, n = 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0: return
        semi = css.find(";", i, j)
        if css[i:j].lstrip().startswith("@") and semi >= 0:                       # @import, @property x;
            i = semi + 1; continue
        d, k = 1, j + 1
        while d and k < n:
            d += {"{": 1, "}": -1}.get(css[k], 0); k += 1
        yield css[i:j].strip(), css[j + 1:k - 1]
        i = k

def split_top(s, ch):
    parts, d, cur = [], 0, ""
    for c in s:
        d += {"(": 1, "[": 1, ")": -1, "]": -1}.get(c, 0)
        if c == ch and d == 0: parts.append(cur); cur = ""
        else: cur += c
    return parts + [cur]

def variables(css):
    got = {}
    for sel, body in blocks(css):
        if sel in (":root", ".theme-xp"):
            for d in split_top(body, ";"):
                k, _, v = d.partition(":")
                if k.strip().startswith("--") and COL.fullmatch(v.strip()): got[k.strip()] = v.strip()
    return got

def rule(body, V):
    decl = [tuple(t.strip() for t in d.split(":", 1)) for d in split_top(body, ";") if ":" in d]
    decl = [(k, re.sub(r"var\((--[\w-]+)(?:,[^)]*)?\)", lambda m: V.get(m.group(1), m.group(0)), v)) for k, v in decl if PROP.match(k)]
    if not any(COL.search(v) for _, v in decl): return ""
    res, kept_bg = [], False
    for k, v in decl:
        if k.startswith("background") and "url(" not in v:
            cols = COL.findall(v)
            kept_bg = bool(cols) and any(parse(c)[3] > .6 and surface(c) == c and lum(*parse(c)[:3]) > .3 for c in cols)
    for k, v in decl:
        if "url(" in v: res.append((k, v)); continue
        if k == "box-shadow": f = lambda c: c if lum(*parse(c)[:3]) < .42 else line(c)
        elif k.startswith(("border", "outline")): f = line
        elif k.startswith("background") or k.startswith("--d"): f = surface if k.startswith("background") else (lambda c: c)
        else: f = (lambda c: c) if kept_bg else text
        res.append((k, COL.sub(lambda m: f(m.group(0)), v)))
    return ";".join(f"{k}:{v}" for k, v in res)

def prefix(sel):
    s = []
    for p in split_top(sel, ","):
        p = p.strip()
        if not p or SKIP.search(p): continue
        root = re.match(r"(html|\.js|\.intro-on|\.intro-skipped|\.no-js|\[dir=rtl\])(?=[\s.:\[]|$)", p)
        if p.startswith("[dir=rtl]"): continue
        s.append(("html[data-theme=dark]" + (p[4:] if p.startswith("html") else p)) if root else "[data-theme=dark] " + p)
    return ",".join(s)

def convert(css, V):
    o = []
    for sel, body in blocks(css):
        if sel.startswith("@media"):
            if "print" in sel: continue
            inner = convert(body, V)
            if inner: o.append(sel + "{" + inner + "}")
        elif sel.startswith("@"): continue
        else:
            s, b = prefix(sel), rule(body, V)
            if s and b: o.append(s + "{" + b + "}")
    return "\n".join(o)

def dark_css(css, extra):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return "/* Generated by xp_dark.py from the light styles: do not edit by hand. */\n[data-theme=dark]{color-scheme:dark}\n" + convert(css, variables(css)) + "\n" + extra
