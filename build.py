#!/usr/bin/env python3
"""Felix Experiences — version 2 static site builder.

Usage: python3 build.py <output-folder> [--preview]
  --preview   links point at .../index.html, photos become labelled placeholders,
              and the booking form pretends to send (no server behind a preview).
Contact email: read from the FELIX_EMAIL environment variable; left off when unset.
Languages: every content_<code>.py next to this file is built under /<code>/.
"""
import html, json, math, os, re, shutil, sys, urllib.parse, importlib.util
from datetime import date

OUT = sys.argv[1]
PREVIEW = "--preview" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- business settings ----------------
SITE_URL = os.environ.get("FELIX_SITE_URL", "https://felix-experiences.netlify.app")   # the Hebrew-only site sets its own address
ONLY_LANGS = [l for l in os.environ.get("FELIX_LANGS", "").split(",") if l]            # e.g. "en,es,fr,ru" or "he"; empty = every content file
HE_SITE = os.environ.get("FELIX_HE_SITE", "")                                          # where /he/ links go when Hebrew lives on its own site
RESIZER = "https://felixexperiences.netlify.app/_next/image"   # photos come from the old site, resized and compressed on the fly
OG_IMAGE = SITE_URL + "/media/og.jpg"   # link preview for WhatsApp, Facebook etc. (made from Daniel's mate cup photo)
EMAIL = os.environ.get("FELIX_EMAIL", "").strip()
WA = "5491125816767"
WA_DISPLAY = "+54 9 11 2581-6767"
IG = "dannymantic"

e = html.escape
import hashlib
ASSET_VERSION = hashlib.sha1(b"".join(open(os.path.join(HERE, f), "rb").read() for f in ("site.css", "site.js", "mate3d.js") + (("il.css", "il.js", "money.js", "il-refine.css", "il-scene.css") if (os.environ.get("FELIX_THEME") == "il" or ONLY_LANGS == ["he"]) else ("il.css", "il.js", "build.py", "xp-refine.css", "xp-dark.css", "xp_dark.py", "xp.js")) if os.path.exists(os.path.join(HERE, f)))).hexdigest()[:10]
PAGE_PATHS = {"home": "", "experiences": "experiences/", "about": "about/", "book": "book/", "review": "review/", "tips": "tips/"}

def load_langs():
    sys.path.insert(0, HERE)          # lets content_xx.py files reuse photos and prices from content_en.py
    langs = []
    for f in sorted(os.listdir(HERE)):
        if f.startswith("content_") and f.endswith(".py"):
            spec = importlib.util.spec_from_file_location(f[:-3], os.path.join(HERE, f))
            m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
            if not ONLY_LANGS or m.C["lang"] in ONLY_LANGS:
                langs.append(m.C)
    langs.sort(key=lambda c: c["lang"] != ("he" if IL else "en"))   # English first (Hebrew first on the Israeli site)
    if IL:
        langs = [il_hebrew_hosting(c) for c in langs]
    return langs

# Israeli site only: Daniel hosts the workshops in Hebrew too (Daniel, 18 Dec 2026).
# The international site keeps "English or Spanish".
IL_HOSTING = {"en": [("English or Spanish", "Hebrew, English or Spanish")],
              "he": [("באנגלית או בספרדית", "בעברית, באנגלית או בספרדית"), ("אנגלית או ספרדית", "עברית, אנגלית או ספרדית")]}
# Israeli site only (23 Dec 2026): careful wording until Daniel confirms gluten-free cooking and food-safe mate paint,
# and Daniel's own mate photo instead of one loaded from the old site.
IL_CAREFUL = {
  "en": [
    ("No problem. Vegetarian and gluten-free versions are made properly, and there are full alcohol-free pairings. Just tell us when you reserve.",
     "Vegetarian and alcohol-free are no problem, just tell us when you reserve. If you eat gluten-free or have an allergy, message Daniel before you book and he will tell you honestly what he can prepare."),
    ("classic beef, with vegetarian and gluten-free versions made properly alongside.", "classic beef, with a vegetarian version alongside."),
    ("Vegetarian, gluten-free and alcohol-free, made properly.", "Vegetarian and alcohol-free options. Gluten-free or an allergy? Ask Daniel before you book."),
    ("Vegetarian, gluten-free, alcohol-free, all ages, step-free.", "Vegetarian, alcohol-free, all ages, step-free."),
    ("share the first round from the cup you made.", "share the first round of mate together."),
    ("Brewed properly and shared from the cups you made, with facturas on the table.", "Brewed properly and passed around the table, with facturas to go with it."),
    ("A leather-bound mate gourd and a thermos, ready for a round in the sun", "A wooden mate cup and its bombilla beside little pots of paint and a pack of brushes"),
    ("mate/yerba.jpg", "media:mate-paints"),
  ],
  "he": [
    ("בהחלט. מכינים גרסה צמחונית וגרסה ללא גלוטן כמו שצריך, ויש גם שתייה ללא אלכוהול שמתאימה לאוכל. פשוט ציינו את זה בהזמנה.",
     "צמחוני או ללא אלכוהול? אין בעיה, רק ציינו את זה בהזמנה. אוכלים ללא גלוטן, או שיש לכם אלרגיה? כתבו לדניאל לפני שאתם מזמינים, והוא יגיד לכם בכנות מה הוא יכול להכין."),
    ("בשר בקר קלאסי, ולצדו גרסה צמחונית וגרסה ללא גלוטן, מוכנות כמו שצריך.", "בשר בקר קלאסי, ולצידו גרסה צמחונית."),
    ("צמחוני, ללא גלוטן וללא אלכוהול, מוכן כמו שצריך.", "יש אפשרות צמחונית ושתייה ללא אלכוהול. אוכלים ללא גלוטן, או שיש אלרגיה? דברו עם דניאל לפני ההזמנה."),
    ("צמחוני, ללא גלוטן, ללא אלכוהול, לכל הגילים ובלי מדרגות. להרגיש חלק מהשולחן, זה כל העניין.", "יש אפשרות צמחונית ושתייה ללא אלכוהול, מתאים לכל הגילים ואין מדרגות. העיקר שכולם ירגישו חלק מהשולחן."),
    ("ושותים את הסבב הראשון מהכוס שעיצבתם.", "ושותים יחד את הסיבוב הראשון."),
    ("מכינים את המאטה כמו שצריך ושותים מהכוסות שעיצבתם, עם פקטורות על השולחן.", "מכינים את המאטה כמו שצריך ומעבירים אותו סביב השולחן, עם פקטורות ליד."),
    ("כוס מאטה בעטיפת עור ותרמוס, מוכנים לסבב בשמש", "כוס מאטה מעץ והבומביז׳ה שלה, ליד קופסאות צבע קטנות וחבילת מכחולים"),
    ("mate/yerba.jpg", "media:mate-paints"),
  ]}
def il_hebrew_hosting(c):
    pairs = IL_HOSTING.get(c["lang"], []) + IL_CAREFUL.get(c["lang"], [])
    def fix(v):
        if isinstance(v, str):
            for a, b in pairs:
                v = v.replace(a, b)
            return v
        if isinstance(v, dict):  return {k: fix(x) for k, x in v.items()}
        if isinstance(v, list):  return [fix(x) for x in v]
        if isinstance(v, tuple): return tuple(fix(x) for x in v)
        return v
    return fix(c)

def HEB_DIR(text, lang):
    """Hebrew pages: a line that opens with a Spanish name but holds Hebrew must still read right to left."""
    return ' dir="rtl"' if lang == "he" and re.search("[א-ת]", text) else ""

def short_title(t):
    """Search results cut titles at about 60 characters: drop the brand suffix when a title is too long."""
    head, sep, brand = t.rpartition(" · ")
    return head if sep and len(t) > 65 and brand.startswith("Felix") else t

def wa(text=None):
    return f"https://wa.me/{WA}" + (f"?text={urllib.parse.quote(text)}" if text else "")

# International site photos. "own-" files are Daniel's own; "ph-" files come from the Pexels library (free licence, no credit needed:
# 13689919, 36905236, 8279640, 8279914, 8279921). Library photos never claim to show his workshops or his guests.
XP_PHOTOS = {"home/hero.jpg": ("own-kitchen-full", 1200, 1503), "home/story.jpg": ("own-daniel", 659, 880),
             "xp:filling": ("own-filling", 603, 525), "xp:paints": ("own-mate-paints", 1100, 1005),
             "xp:four": ("ph-empanadas-four", 1326, 888), "xp:six": ("ph-empanadas-six", 1374, 848), "xp:hands": ("ph-fold-hands", 1160, 870),
             "xp:kettle": ("ph-mate-kettle", 1326, 888), "xp:hold": ("ph-mate-hand", 1122, 1022)}
XP_SHOW = {"empanada": ("xp:four", ("xp:hands", "xp:six", "xp:filling")), "mate": ("xp:kettle", ("xp:paints", "xp:hold", "xp:kettle"))}
IL_SHOW = {**XP_SHOW, "mate": ("xp:kettle", ("xp:paints", "xp:hold", "media:mate-table"))}

class Ctx:
    """Per-page helper: knows the language and how deep the page sits, for relative links."""
    def __init__(self, c, depth):
        self.c, self.depth = c, depth
    def url(self, key_or_path, lang=None):
        lang = lang or self.c["lang"]
        path = PAGE_PATHS.get(key_or_path, key_or_path)
        full = f"{lang}/{path}" if not path.startswith(("assets/", "favicon", "media/")) else path
        if path.startswith("assets/") and path.endswith((".css", ".js")):
            full += "?v=" + ASSET_VERSION      # new version number whenever the file changes, so browsers never show an old look
        if PREVIEW and full.endswith("/") and not path.startswith("assets/"):
            full += "index.html"
        return "../" * self.depth + full
    def img(self, src, alt, eager=False, cls="", sizes="(max-width: 820px) 100vw, 50vw"):
        lazy = ' fetchpriority="high"' if eager else ' loading="lazy"'
        if src in XP_PHOTOS:                  # photos kept on our own sites, never loaded from the old one
            name, w, h = XP_PHOTOS[src]
            tag = f'<img class="{cls}" src="{self.url(f"media/{name}.webp")}" width="{w}" height="{h}" alt="{e(alt)}"{lazy} decoding="async">'
            if src == "home/hero.jpg":
                tag = tag.replace(' width="', f' srcset="{self.url("media/own-kitchen-full-800.webp")} 800w, {self.url("media/own-kitchen-full.webp")} 1200w" sizes="(max-width: 820px) 100vw, 460px" width="', 1)
            return tag
        if src.startswith("media:"):                 # Daniel's own photos, stored in this repository
            name = src[6:]
            srcset = ", ".join(f"{self.url(f'media/{name}-{w}.webp')} {w}w" for w in (640, 1080, 1600))
            return (f'<picture><source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
                    f'<img class="{cls}" src="{self.url(f"media/{name}-1080.jpg")}" alt="{e(alt)}"{lazy} decoding="async"></picture>')
        if PREVIEW:
            return f'<div class="ph {cls}" role="img" aria-label="{e(alt)}"><span>{e(self.c["your_photo"])}: {e(alt)}</span></div>'
        q = urllib.parse.quote("/images/" + src, safe="")
        srcset = ", ".join(f"{RESIZER}?url={q}&amp;w={w}&amp;q=75 {w}w" for w in (640, 1080, 1920))
        return (f'<img class="{cls}" src="{RESIZER}?url={q}&amp;w=1080&amp;q=75" srcset="{srcset}" sizes="{sizes}" '
                f'alt="{e(alt)}"{lazy} decoding="async">')

ARROW = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
FLIP_IC = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3M18 3v4h-4M6 21v-4h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA_ICON = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.7-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3Z"/></svg>'

# ---------------- interactive pieces ----------------
GOURD = "M66 52 C60 86 24 104 24 162 C24 218 60 248 100 248 C140 248 176 218 176 162 C176 104 140 86 134 52 Z"

def mate3d(x, uid):
    m = x.c["mate3d"]
    still = f"""<svg viewBox="0 0 200 262" class="mate-still" aria-hidden="true">
<defs><clipPath id="sg{uid}"><path d="{GOURD}"/></clipPath>
<radialGradient id="ss{uid}" cx="36%" cy="40%" r="72%"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>
<pattern id="sz{uid}" width="24" height="14" patternUnits="userSpaceOnUse"><path d="M0 10 L6 3 L12 10 L18 3 L24 10" fill="none" stroke="#F1E7DA" stroke-width="2.4"/></pattern></defs>
<path d="M112 58 L150 4" stroke="#D9C08A" stroke-width="6" stroke-linecap="round"/>
<g clip-path="url(#sg{uid})"><rect width="200" height="262" fill="#5B3A24"/><rect y="118" width="200" height="56" fill="#A8511F"/><rect y="118" width="200" height="56" fill="url(#sz{uid})"/><rect width="200" height="262" fill="url(#ss{uid})"/></g>
<ellipse cx="100" cy="52" rx="34" ry="8" fill="#6B7B3A"/><ellipse cx="100" cy="52" rx="35" ry="8.5" fill="none" stroke="#CFCFCF" stroke-width="4"/>
</svg>"""
    return f"""<div class="mate3d" data-mate3d role="img" aria-label="{e(m['label'])}">
  <div class="mate3d-glow" aria-hidden="true"></div>
  {still}
  <p class="mate3d-hint" data-mouse="{e(m['hint_mouse'])}" data-touch="{e(m['hint_touch'])}" aria-hidden="true"></p>
</div>"""

def repulgue_path(cx=160, cy=88, r=84, n=22, bump=9):
    pts = []
    for i in range(n + 1):
        a = math.pi - math.pi * i / n          # from left, round the bottom, to right
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a), a))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(1, len(pts)):
        am = (pts[i - 1][2] + pts[i][2]) / 2
        qx, qy = cx + (r + bump) * math.cos(am), cy + (r + bump) * math.sin(am)
        d += f" Q{qx:.1f} {qy:.1f} {pts[i][0]:.1f} {pts[i][1]:.1f}"
    return d

def fold_scene(x):
    ex = x.c["exp"]["empanada"]
    colon = "\u00a0:" if x.c.get("lang") == "fr" else ":"
    steps = "".join(f'<li data-step="{i}"><span class="n">{i + 1}</span><div><h3>{e(t)}</h3><p>{e(p)}</p></div></li>' for i, (t, p) in enumerate(ex["steps"]))
    svg = f"""<svg viewBox="0 0 320 200" class="fold-svg" role="img" aria-label="{e(ex['title'])}{colon} {e(', '.join(t for t, _ in ex['steps']))}">
<defs>
  <radialGradient id="dough" cx="45%" cy="35%" r="75%"><stop offset="0" stop-color="var(--d1)"/><stop offset="1" stop-color="var(--d2)"/></radialGradient>
  <linearGradient id="under" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--d2)"/><stop offset="1" stop-color="var(--d3)"/></linearGradient>
</defs>
<ellipse class="f-shadow" cx="160" cy="186" rx="104" ry="9" fill="#1F1D1B" opacity=".08"/>
<g class="f-glass" transform="translate(268 70)"><path d="M-14 0 H14 C14 22 6 30 0 31 C-6 30 -14 22 -14 0Z" fill="#6E2233" opacity=".85"/><path d="M-16 -18 H16 C16 24 7 33 0 34 C-7 33 -16 24 -16 -18Z" fill="none" stroke="#5C554E" stroke-width="1.6"/><path d="M0 34 V62 M-12 63 H12" stroke="#5C554E" stroke-width="1.6" stroke-linecap="round"/></g>
<g class="f-dough">
  <path class="f-lower" d="M76 88 A84 84 0 0 0 244 88 Z" fill="url(#dough)"/>
  <g class="f-filling"><ellipse cx="160" cy="112" rx="52" ry="17" fill="#8C4118"/><circle cx="140" cy="108" r="4" fill="#4A5D46"/><circle cx="172" cy="116" r="3.5" fill="#F1E7DA"/><circle cx="182" cy="106" r="3" fill="#C4622D"/><circle cx="152" cy="119" r="3" fill="#F1E7DA"/></g>
  <path class="f-upper" d="M76 88 A84 84 0 0 1 244 88 Z" fill="url(#dough)"/>
  <path class="f-braid" d="{repulgue_path()}" pathLength="1" fill="none" stroke="var(--d3)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
</g>
<g class="f-steam" stroke="#8B8178" stroke-width="2" fill="none" stroke-linecap="round"><path d="M136 60 c-6 -10 6 -16 0 -28"/><path d="M160 54 c-6 -10 6 -16 0 -28"/><path d="M184 60 c-6 -10 6 -16 0 -28"/></g>
</svg>"""
    return f"""<div class="fold" data-fold>
  <div class="fold-sticky">
    <div class="fold-art">{svg}<p class="fold-hint">{e(ex['scroll_hint'])} ↓</p></div>
    <ol class="fold-steps">{steps}</ol>
  </div>
</div>"""

# ---------------- blocks ----------------
def money(x, n):
    return x.c.get("price_fmt", "${n}").replace("{n}", str(n))

def flip_card(x, key):
    ex = x.c["exp"][key]
    inc = "".join(f"<li>{e(i)}</li>" for i in ex["included"])
    facts = "".join(f"<li>{e(f)}</li>" for f in ex["facts"])
    return f"""<article class="flip reveal" data-tilt>
<div class="flip-inner">
  <div class="face front">
    <div class="photo zoom">{x.img(*ex['photo'])}</div>
    <div class="face-body"><span class="tag {key}">{e(ex['tag'])}</span><h3>{e(ex['title'])}</h3><p>{e(ex['blurb'])}</p>
    <div class="face-foot"><span class="price">{money(x, ex['price'])} <small>{e(x.c['per_person'])}</small></span>
    <button type="button" class="flip-btn" aria-expanded="false">{FLIP_IC}<span>{e(x.c['tap_flip'])}</span></button></div></div>
  </div>
  <div class="face back" aria-hidden="true">
    <span class="tag {key}">{e(ex['tag'])}</span><h3>{e(ex['title'])}</h3>
    <p class="big-price">{money(x, ex['price'])} <small>{e(x.c['per_person'])}</small></p>
    <ul class="facts">{facts}</ul><ul class="ticks">{inc}</ul>
    <div class="back-foot"><a class="btn btn-primary" href="{x.url('book')}?experience={key}" tabindex="-1">{e(x.c['reserve'])}</a>
    <a class="btn btn-ghost" href="{x.url('experiences')}#{key}" tabindex="-1">{e(x.c['experiences']['how'])}</a></div>
    <button type="button" class="flip-btn back-btn" tabindex="-1">{FLIP_IC}<span>{e(x.c['flip_back'])}</span></button>
  </div>
</div></article>"""

def il_cta(x, kind="ask"):
    t = il_copy.T[x.c["lang"]]
    if kind == "book":
        a, b, btn = t["cta_title"], t["cta_text"], f'<a class="btn btn-primary" href="{x.url("book")}">{e(x.c["reserve_long"])}</a>'
    else:
        a, b, btn = t["ask_title"], t["ask_text"], f'<a class="btn btn-primary" href="{wa(x.c["wa_hello"])}" target="_blank" rel="noopener">{WA_ICON} {e(t["ask_btn"])}</a>'
    return f'<section class="rf-cta"><div class="wrap"><div><h2>{e(a)}</h2><p>{e(b)}</p></div>{btn}</div></section>'

def cta(x):
    if IL: return il_cta(x)
    t = x.c["cta"]
    return f"""<section class="cta"><div class="wrap narrow reveal">
<p class="eyebrow">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p>
<div class="btn-row center"><a class="btn btn-primary" href="{x.url('book')}">{e(x.c['reserve_long'])}</a><a class="btn btn-ghost" href="{x.url('experiences')}">{e(t['secondary'])}</a></div>
<p class="fine">{e(t['fine'])}</p></div></section>"""

def gallery(x, items):
    return '<div class="strip">' + "".join(f'<figure class="photo reveal">{x.img(s, a, sizes="(max-width: 820px) 75vw, 25vw")}</figure>' for s, a in items) + "</div>"

# ---------------- pages ----------------
ICONS = [
  '<svg viewBox="0 0 24 24"><path d="M3 9V6a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v3a3 3 0 0 0 0 6v3a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-3a3 3 0 0 0 0-6Z"/><path d="M14 5v14" stroke-dasharray="2 2"/></svg>',
  '<svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/></svg>',
  '<svg viewBox="0 0 24 24"><path d="M5 19c0-8 5-14 15-15-1 10-7 15-15 15Z"/><path d="M5 19 13 11"/></svg>',
  '<svg viewBox="0 0 24 24"><circle cx="12" cy="4.5" r="1.8"/><path d="M12 7v6h5l2 6M12 10h4M9 11a6 6 0 1 0 7 8"/></svg>',
]

def video(x, name, poster_src, alt):
    """A silent looping clip (media/<name>.mp4). Shows the poster photo until it plays."""
    return (f'<video class="bg-video" autoplay muted loop playsinline preload="metadata" aria-label="{e(alt)}" '
            f'poster="{x.url(f"media/{poster_src}")}"><source src="{x.url(f"media/{name}.mp4")}" type="video/mp4"></video>')

def marquee(x):
    words = "".join(f"<span>{e(w)}</span><i aria-hidden='true'>✦</i>" for w in x.c["marquee"])
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{words}{words}{words}{words}</div></div>'

def mate_feature(x, uid):
    m = x.c["mate3d"]
    return f"""<section class="mate-feature"><div class="wrap mate-feature-grid">
  <div class="mate-feature-text reveal"><p class="eyebrow">{e(m['eyebrow'])}</p><h2>{e(m['title'])}</h2><p class="lead">{e(m['text'])}</p>
  <div class="btn-row"><a class="btn btn-light" href="{x.url('experiences')}#mate">{e(m['button'])} {ARROW}</a></div></div>
  {mate3d(x, uid)}
</div></section>"""

NIGHT_ART = """<svg class="night-svg" viewBox="0 0 400 300" aria-hidden="true" preserveAspectRatio="xMidYMid slice">
  <defs><radialGradient id="ng1" cx="70%" cy="30%" r="60%"><stop offset="0" stop-color="#C2662E" stop-opacity=".55"/><stop offset="1" stop-color="#C2662E" stop-opacity="0"/></radialGradient>
  <radialGradient id="ng2" cx="20%" cy="85%" r="55%"><stop offset="0" stop-color="#6B4BA3" stop-opacity=".45"/><stop offset="1" stop-color="#6B4BA3" stop-opacity="0"/></radialGradient></defs>
  <rect width="400" height="300" fill="#15161C"/><rect width="400" height="300" fill="url(#ng1)"/><rect width="400" height="300" fill="url(#ng2)"/>
  <g fill="#FBF8F3">""" + "".join(f'<circle class="tw" cx="{(i * 97) % 400}" cy="{(i * 53) % 170 + 8}" r="{1 + (i % 3) * .6}" style="animation-delay:{(i % 7) * .45}s"/>' for i in range(1, 34)) + """</g>
  <path d="M0 300V232h22v-30h16v18h14v-44h20v26h12v-12h18v40h10v-58h24v34h14v-20h16v46h12v-28h22v18h16v-52h18v30h14v-16h20v38h12v-24h16v42h18v-34h20v26h14v-14h18v32h10V300Z" fill="#0D0E12"/>
  <g fill="#E9B872" opacity=".85">""" + "".join(f'<rect class="win" x="{x}" y="{y}" width="4" height="5" style="animation-delay:{(x + y) % 9 * .7}s"/>' for x, y in [(28,212),(60,190),(84,214),(118,236),(140,196),(168,214),(196,246),(222,222),(246,198),(272,226),(298,216),(326,240),(350,232),(372,252),(44,252),(150,240),(232,250),(310,262)]) + """</g>
  <g class="kh" transform="translate(200 118)" fill="none" stroke="#FBF8F3" stroke-width="3"><circle r="44" opacity=".25"/><circle r="18"/><path d="M-9 14 -15 52H15L9 14"/></g>
</svg>"""

def night_feature(x):
    n = x.c["night_feature"]; ex = x.c["exp"]["night"]
    return f"""<section class="night-feature"><div class="night-bg">{NIGHT_ART}</div><div class="wrap night-grid">
  <div class="reveal"><p class="eyebrow"><span class="new-badge">{e(n['badge'])}</span>{e(n['eyebrow'])}</p><h2>{e(n['title'])}</h2><p class="lead">{e(n['text'])}</p>
  <ul class="night-points">{''.join(f"<li>{e(p)}</li>" for p in n['points'])}</ul>
  <p class="night-price">{money(x, ex['price'])} <small>{e(x.c['per_person'])}</small></p>
  <div class="btn-row"><a class="btn btn-primary" href="{x.url('book')}?experience=night">{e(x.c['reserve_long'])}</a><a class="btn btn-light" href="{x.url('experiences')}#night">{e(n['button'])} {ARROW}</a></div></div>
</div></section>"""

def xp_card(x, key):
    ex = x.c["exp"][key]
    return f"""<a class="xp-card" href="{x.url('experiences')}#{key}"><span class="xp-card-pic">{x.img(*ex['photo'])}</span>
<span class="xp-card-body"><span class="xp-card-top"><b>{e(ex['title'])}</b><span class="price">{money(x, ex['price'])} <small>{e(x.c['per_person'])}</small></span></span>
<span class="xp-card-text">{e(ex['blurb'])}</span><span class="xp-card-more">{e(x.c['tap_flip'])} {ARROW}</span></span></a>"""

def xp_home(x):
    """International home, refined Dec 2026: the live look, with fewer and tighter sections."""
    h = x.c["home"]
    trust = "".join(f"<li>{e(t)}</li>" for t in h["trust"])
    note = f'<span class="qnote">{e(h["quote_note"])}</span>' if h.get("quote_note") else ""
    quotes = "".join(f'<figure class="quote"><blockquote>{e(q)}</blockquote><figcaption><b dir="auto">{e(n)}</b><span>{e(w)}</span>{note}</figcaption></figure>' for q, n, w in h["quotes"])
    return f"""
<section class="hero-full">
  <div class="hero-bg">{x.img(*h['hero_photo'], eager=True)}</div>
  <div class="wrap hero-content"><h1>{e(h['h1'])}</h1><p class="lead">{e(h['lead'])}</p>
    <div class="btn-row"><a class="btn btn-primary" href="{x.url('book')}">{e(x.c['reserve_long'])}</a><a class="btn btn-glass" href="{x.url('experiences')}">{e(h['primary'])}</a></div>
    <ul class="trust">{trust}</ul></div>
</section>
<section class="sec" id="experiences"><div class="wrap">
  <div class="head"><h2>{e(h['exp_title'])}</h2><p class="lead">{e(h['exp_text'])}</p></div>
  <div class="xp-cards">{xp_card(x, 'empanada')}{xp_card(x, 'mate')}</div>
</div></section>
{mate_feature(x, 'h')}
<section class="sec"><div class="wrap story">
  <div class="photo tall">{x.img(*h['story_photo'])}</div>
  <div><h2>{e(h['story_title'])}</h2><p class="lead">{e(h['story_text'])}</p>
  <blockquote class="pull">{e(h['story_quote'])}<cite>{e(h['story_sign'])}</cite></blockquote>
  <a class="text-link" href="{x.url('about')}">{e(h['story_link'])} {ARROW}</a></div>
</div></section>
<section class="sec tint"><div class="wrap">
  <div class="head"><h2>{e(h['guests_title'])}</h2></div><div class="quotes">{quotes}</div>
  <div class="review-cta"><p>{e(x.c['review']['home_text'])}</p><a class="btn btn-ghost" href="{x.url('review')}">{STAR_IC} {e(x.c['review']['home_button'])}</a></div>
</div></section>
{xp_hub(x)}
{tips_strip(x)}
{cta(x)}"""

def home(x):
    if IL: return il_home(x)
    if XP: return xp_home(x)
    h = x.c["home"]
    trust = "".join(f"<li>{e(t)}</li>" for t in h["trust"])
    note = f'<span class="qnote">{e(h["quote_note"])}</span>' if h.get("quote_note") else ""
    quotes = "".join(f'<figure class="quote reveal"><span class="qmark" aria-hidden="true">“</span><blockquote>{e(q)}</blockquote><figcaption><b dir="auto">{e(n)}</b><span>{e(w)}</span>{note}</figcaption></figure>' for q, n, w in h["quotes"])
    easy = "".join(f'<li class="reveal"><span class="icon" aria-hidden="true">{ICONS[i]}</span><h3>{e(t)}</h3><p>{e(p)}</p></li>' for i, (t, p) in enumerate(h["easy"]))
    return f"""
<section class="hero-full">
  <div class="hero-bg" data-parallax="0.25">{video(x, h['hero_video'], h['hero_video_poster'], h['hero_photo'][1]) if h.get('hero_video') else x.img(*h['hero_photo'], eager=True, sizes="100vw")}</div>
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="wrap hero-content">
    <p class="eyebrow reveal">{e(h['eyebrow'])}</p>
    <h1 data-words>{e(h['h1'])}</h1>
    <p class="lead reveal">{e(h['lead'])}</p>
    <div class="btn-row reveal"><a class="btn btn-primary magnetic" href="{x.url('book')}">{e(x.c['reserve_long'])}</a><a class="btn btn-glass" href="{x.url('experiences')}">{e(h['primary'])}</a></div>
    <ul class="trust reveal">{trust}</ul>
  </div>
  <a class="scroll-cue" href="#experiences" aria-label="{e(h['scroll'])}"><span></span>{e(h['scroll'])}</a>
</section>
{marquee(x)}

<section class="sec" id="experiences"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">{e(h['exp_eyebrow'])}</p><h2>{e(h['exp_title'])}</h2><p class="lead">{e(h['exp_text'])}</p></div>
  <div class="flips">{flip_card(x, 'empanada')}{flip_card(x, 'mate')}</div>
</div></section>

{mate_feature(x, 'h')}
{xp_hub(x)}
{nights_teaser(x)}

<section class="sec"><div class="wrap story">
  <div class="photo tall zoom reveal" data-parallax="-0.08">{x.img(*h['story_photo'])}</div>
  <div class="reveal"><p class="eyebrow">{e(h['story_eyebrow'])}</p><h2>{e(h['story_title'])}</h2><p class="lead">{e(h['story_text'])}</p>
  <blockquote class="pull">{e(h['story_quote'])}<cite>{e(h['story_sign'])}</cite></blockquote>
  <a class="text-link" href="{x.url('about')}">{e(h['story_link'])} {ARROW}</a></div>
</div></section>


<section class="sec tint"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">{e(h['guests_eyebrow'])}</p><h2>{e(h['guests_title'])}</h2></div>
  <div class="quotes">{quotes}</div>
  <div class="review-cta reveal"><p>{e(x.c['review']['home_text'])}</p><a class="btn btn-ghost" href="{x.url('review')}">{STAR_IC} {e(x.c['review']['home_button'])}</a></div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">{e(h['easy_eyebrow'])}</p><h2>{e(h['easy_title'])}</h2></div>
  <ul class="easy">{easy}</ul>
</div></section>
{tips_strip(x)}
{cta(x)}"""

# ---------------- Felix Concierge ----------------
SVC_ICONS = {
  "transfers": '<path d="M3 16.5V13l2-5.2A2 2 0 0 1 6.9 6.5h10.2a2 2 0 0 1 1.9 1.3L21 13v3.5"/><path d="M3 13h18M3 16.5h18v2a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1v-1H7v1a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1Z"/><circle cx="7" cy="15" r=".6"/><circle cx="17" cy="15" r=".6"/>',
  "restaurants": '<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10"/><path d="M17 21V3c-2.2 1.3-3.5 4-3.5 7.5V13H17"/>',
  "entry": '<path d="M3 8.5V6.5A1.5 1.5 0 0 1 4.5 5h15A1.5 1.5 0 0 1 21 6.5v2a2.5 2.5 0 0 0 0 5v2a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 15.5v-2a2.5 2.5 0 0 0 0-5Z"/><path d="m12.6 7.5-2.4 4.2h3.4l-2.4 4.3"/>',
  "tables": '<path d="M8 3h4l-.4 5.2a1.6 1.6 0 0 1-3.2 0Z"/><path d="M10 9.8V17M7.5 17h5"/><path d="M14.5 6.5l3.8 1-1.8 4.8a1.6 1.6 0 0 1-3-.8Z"/><path d="m15 12.3-1.9 6.6M11.4 18.4l3.4 1"/>',
  "nightlife": '<circle cx="12" cy="13" r="6.5"/><path d="M12 3v3.5M5.5 13h13M12 6.5c-2 1.8-2.8 4-2.8 6.5s.8 4.7 2.8 6.5M12 6.5c2 1.8 2.8 4 2.8 6.5s-.8 4.7-2.8 6.5M6.8 9.5h10.4M6.8 16.5h10.4"/>',
  "flights": '<path d="M21 15.5 13.5 11V5.5a1.5 1.5 0 0 0-3 0V11L3 15.5V17l7.5-2.2V19l-2 1.5V21l3.5-1 3.5 1v-.5l-2-1.5v-4.2L21 17Z"/>',
  "helicopter": '<path d="M3 5h14M10 5v3"/><path d="M6 12a4 4 0 0 1 4-4h3.5a4.5 4.5 0 0 1 0 9H10a4 4 0 0 1-4-4Z"/><path d="M18 12.5h3.5M21.5 10.5v4M8 20h9M10 17l-.8 3M15 17l.8 3"/>',
  "boats": '<path d="M3 17.5 5.5 21h13l2.5-3.5Z"/><path d="M12 3v14M12 4l6 10h-6M12 7 7.5 14H12"/>',
  "tours": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2.2 4.8-4.8 2.2 2.2-4.8Z"/>',
}
SVC_KEYS = ["transfers", "restaurants", "entry", "tables", "nightlife", "flights", "helicopter", "boats", "tours"]

def svc_icon(k):
    return f'<svg class="svc-ic" viewBox="0 0 24 24" aria-hidden="true">{SVC_ICONS[k]}</svg>'

def svc_ring(x):
    q = x.c["concierge"]
    names = {k: t for k, t, _ in q["services"]}
    cards = "".join(f'<div class="ring-card" style="--i:{i}">{svc_icon(k)}<span>{e(names[k])}</span></div>' for i, k in enumerate(SVC_KEYS))
    return (f'<div class="ring-stage" data-ring role="img" aria-label="{e(q["ring_label"])}">'
            f'<div class="ring-glow" aria-hidden="true"></div>'
            f'<div class="ring" style="--n:{len(SVC_KEYS)}">{cards}</div>'
            f'<div class="ring-floor" aria-hidden="true"></div>'
            f'<p class="ring-hint" aria-hidden="true">{e(q["hint"])}</p></div>')

def concierge_teaser(x):
    q = x.c["concierge"]; t = q["teaser"]
    chips = "".join(f'<li>{svc_icon(k)}<span>{e(n)}</span></li>' for k, n, _ in q["services"])
    return f"""<section class="lux-teaser"><div class="lux-dust" aria-hidden="true"></div><div class="wrap lux-teaser-grid">
  <div class="reveal"><p class="eyebrow gold">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p>
  <div class="btn-row"><a class="btn btn-gold magnetic" href="{x.url('concierge')}">{e(t['button'])} {ARROW}</a></div></div>
  <ul class="lux-chips reveal">{chips}</ul>
</div></section>"""

def svc_card(x, i, k, t, p):
    q = x.c["concierge"]
    num = str(i + 1).zfill(2)
    return (f'<article class="svc reveal" data-tilt style="--d:{i % 3}" id="svc-{k}">'
            f'<div class="svc-top">{svc_icon(k)}<span class="svc-n">{num}</span></div>'
            f'<h3>{e(t)}</h3><p>{e(p)}</p>'
            f'<a class="svc-ask" href="#request" data-service="{k}">{e(q["ask"])} {ARROW}</a></article>')

def concierge(x):
    q = x.c["concierge"]; b = x.c["book"]
    cards = "".join(svc_card(x, i, k, t, p) for i, (k, t, p) in enumerate(q["services"]))
    how = "".join(f'<li class="reveal"><span class="n">{i + 1}</span><h3>{e(a)}</h3><p>{e(p)}</p></li>' for i, (a, p) in enumerate(q["how"]))
    checks = "".join(f'<label class="svc-check"><input type="checkbox" name="services" value="{e(t)}" data-key="{k}"><span>{svc_icon(k)}{e(t)}</span></label>' for k, t, _ in q["services"])
    people = "".join(f'<option value="{v}"{" selected" if v == "2" else ""}>{v}</option>' for v in [str(i) for i in range(1, 13)] + ["13+"])
    js = {k: q[k] for k in ("err_details", "err_name", "err_contact", "sending", "err_send", "ok_text")}
    return f"""
<section class="lux-hero"><div class="lux-dust" aria-hidden="true"></div>
  <div class="wrap lux-hero-grid">
    <div class="lux-hero-text">
      <p class="eyebrow gold reveal">{e(q['eyebrow'])}</p>
      <h1 data-words>{e(q['h1'])}</h1>
      <p class="lead reveal">{e(q['lead'])}</p>
      <div class="btn-row reveal"><a class="btn btn-gold magnetic" href="#request">{e(q['primary'])}</a><a class="btn btn-glass" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(q['wa'])}</a></div>
    </div>
    {svc_ring(x)}
  </div>
</section>

<section class="lux-sec" id="services"><div class="wrap">
  <div class="svc-head-row"><div class="head reveal"><p class="eyebrow gold">{e(q['services_eyebrow'])}</p><h2>{e(q['services_title'])}</h2><p class="lead">{e(q['services_text'])}</p></div>{night_card(x)}</div>
  <div class="svc-grid">{cards}</div>
  <div class="lux-note reveal"><span class="lux-note-ic">{svc_icon('tables')}</span><div><h3>{e(q['tables_note']['title'])}</h3><p>{e(q['tables_note']['text'])}</p></div></div>
</div></section>

<section class="lux-sec lux-how"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(q['how_eyebrow'])}</p><h2>{e(q['how_title'])}</h2></div>
  <ol class="lux-steps">{how}</ol>
</div></section>

<section class="lux-sec lux-form-sec" id="request"><div class="wrap narrow">
  <div class="head reveal"><p class="eyebrow gold">{e(q['form_eyebrow'])}</p><h2>{e(q['form_title'])}</h2><p class="lead">{e(q['form_text'])}</p></div>
  <div class="form-card lux-card reveal">
  <form id="concierge-form" name="concierge" method="POST" action="{x.url('concierge/thanks/')}" data-netlify="true" netlify-honeypot="company" novalidate>
    <input type="hidden" name="form-name" value="concierge"><input type="hidden" name="language" value="{x.c['lang']}">
    <p class="hp" aria-hidden="true"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
    <script type="application/json" id="concierge-text">{json.dumps(js, ensure_ascii=False)}</script>
    <div class="field"><span class="label">{e(q['f_services'])}</span><div class="svc-checks">{checks}</div></div>
    <div class="two">
      <div class="field"><label for="c-date">{e(q['f_date'])} <span class="opt">{e(b['optional'])}</span></label><input type="date" id="c-date" name="date"></div>
      <div class="field"><label for="c-people">{e(q['f_people'])}</label><select id="c-people" name="people">{people}</select></div>
    </div>
    <div class="field"><label for="c-details">{e(q['f_details'])}</label><textarea id="c-details" name="details" rows="5" placeholder="{e(q['f_details_ph'])}" required></textarea><p class="err">{e(q['err_details'])}</p></div>
    <div class="field"><label for="c-name">{e(b['name'])}</label><input type="text" id="c-name" name="name" autocomplete="name" required><p class="err">{e(q['err_name'])}</p></div>
    <div class="two" id="c-contact">
      <div class="field"><label for="c-email">{e(b['email'])}</label><input type="email" id="c-email" name="email" autocomplete="email" dir="ltr"></div>
      <div class="field"><label for="c-phone">{e(b['phone'])}</label><input type="tel" id="c-phone" name="whatsapp" autocomplete="tel" placeholder="{e(b['phone_placeholder'])}" dir="ltr"></div>
    </div>
    <p class="hint">{e(q['f_contact_hint'])}</p><p class="err" id="c-contact-err">{e(q['err_contact'])}</p>
    <button class="btn btn-gold wide" type="submit">{e(q['submit'])}</button>
    <div class="form-status" id="concierge-status" role="alert"></div>
    <p class="fine">{e(q['fine'])}</p>
  </form>
  <div class="success" id="concierge-success" role="status" aria-live="polite">
    <div class="mark">✓</div><h2>{e(q['ok_title'])}</h2><p class="lead" data-ok></p>
    <div class="btn-row center"><a class="btn btn-ghost" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(q['wa'])}</a></div>
  </div>
  </div>
</div></section>"""

def concierge_thanks(x):
    q = x.c["concierge"]
    return f"""<section class="hero short"><div class="wrap narrow center-text"><div class="mark">✓</div><h1>{e(q['ok_title'])}</h1><p class="lead">{e(q['ok_plain'])}</p>
<div class="btn-row center"><a class="btn btn-primary" href="{x.url('home')}">{e(x.c['book']['thanks_home'])}</a></div></div></section>"""

# ---------------- Buenos Aires tips ----------------
TIP_ICONS = {
  "patience": '<path d="M4 8.5h12v4.5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5Z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16M8 3.5c0 1 1 1.3 1 2.3M12 3.5c0 1 1 1.3 1 2.3M4.5 21h11"/>',
  "tip": '<circle cx="15.5" cy="6.5" r="3.5"/><path d="M15.5 5v3M2.5 14h3l3.5 1.5h4a1.5 1.5 0 0 1 0 3H9.5M5.5 13.5V21M2.5 21h3M13.5 18.5l5-2.3a1.6 1.6 0 0 1 1.5 2.8L14 22H9"/>',
  "dress": '<path d="M8.5 3.5 12 6l3.5-2.5L20 6l1.5 5-3 1v8.5h-13V12l-3-1L4 6Z"/><path d="M12 6v14.5M10.5 9h.01M10.5 12.5h.01M10.5 16h.01"/>',
  "smile": '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5a4.5 4.5 0 0 0 7 0M9 9.5v.5M15 9.5v.5"/>',
  "cash": '<rect x="2.5" y="6.5" width="19" height="11" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 10v4M18 10v4"/>',
  "dinner": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/><path d="M15.5 3.5v3M14 5h3"/>',
  "kiss": '<path d="M12 20s-7.5-4.6-7.5-10A4.2 4.2 0 0 1 12 7.6 4.2 4.2 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10Z"/>',
  "taxi": '<path d="M9 3.5h6l.8 3H8.2Z"/><path d="M3 17V13.5l2-5.5A2 2 0 0 1 6.9 6.5h10.2A2 2 0 0 1 19 8l2 5.5V17"/><path d="M3 13.5h18M3 17h18v2a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1v-2M7 17v2a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-2"/>',
  "phone": '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
}

def tip_icon(k):
    return f'<svg class="svc-ic" viewBox="0 0 24 24" aria-hidden="true">{TIP_ICONS[k]}</svg>'

def tips_strip(x):
    t = x.c["tips"]
    return f"""<section class="tips-strip"><div class="wrap"><a class="tips-strip-in reveal" href="{x.url('tips')}">
  <span class="tips-strip-ic">{tip_icon('smile')}</span><span class="tips-strip-text">{e(t['strip'])}</span><span class="tips-strip-link">{e(t['strip_link'])} {ARROW}</span>
</a></div></section>"""

def tips(x):
    t = x.c["tips"]
    first, rest = t["items"][0], t["items"][1:]
    def card(i, item, big=False):
        k, title, text = item[0], item[1], item[2]
        nofx = ' data-nofx' if k == "tip" else ''
        return (f'<article class="tip{" tip-big" if big else ""} reveal" style="--d:{i % 2}">'
                f'<div class="tip-top"><span class="tip-ic">{tip_icon(k)}</span><span class="tip-n">{str(i + 1).zfill(2)}</span></div>'
                f'<h2>{e(title)}</h2><p{nofx}>{e(text)}</p></article>')
    cards = "".join(card(i + 1, it) for i, it in enumerate(rest))
    return f"""
<section class="hero short"><div class="wrap"><p class="eyebrow reveal">{e(t['eyebrow'])}</p><h1 data-words>{e(t['h1'])}</h1><p class="lead reveal">{e(t['lead'])}</p></div></section>
<section class="sec pt0"><div class="wrap">
  {card(0, first, big=True)}
  <div class="tips-grid">{cards}</div>
  <p class="tips-note reveal">{e(t['note'])} <a href="{wa(x.c['wa_hello'])}" target="_blank" rel="noopener">{WA_ICON} {e(x.c['whatsapp'])}</a></p>
</div></section>
{cta(x)}"""

def night_card(x):
    n = x.c["night_feature"]; ex = x.c["exp"]["night"]
    pts = "".join(f"<li>{e(p)}</li>" for p in n["points"])
    who = ex["details"][-1][1]
    return f"""<aside class="night-card reveal" id="night">
  <div class="night-card-art">{NIGHT_ART}</div>
  <div class="night-card-body">
    <p class="eyebrow gold"><span class="new-badge">{e(n['badge'])}</span> {e(ex['title'])}</p>
    <h3>{e(n['title'])}</h3>
    <ul class="night-points">{pts}</ul>
    <p class="night-price">{money(x, ex['price'])} <small>{e(x.c['per_person'])}</small></p>
    <p class="night-who">{e(who)}</p>
    <a class="btn btn-gold wide" href="{x.url('book')}?experience=night">{e(x.c['reserve_long'])}</a>
  </div>
</aside>"""

def exp_section(x, key, visual):
    c = x.c; ex = c["exp"][key]; t = c["experiences"]
    inc = "".join(f"<li>{e(i)}</li>" for i in ex["included"])
    det = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in ex.get("details", t["details"]))
    return f"""<section class="sec exp" id="{key}"><div class="wrap">
  <div class="head reveal"><span class="tag {key}">{e(ex['tag'])}</span><h2>{e(ex['title'])}</h2><p class="lead">{e(ex['intro'])}</p></div>
  {visual}
  <div class="exp-info">
    <div class="reveal"><h3>{e(t['included'])}</h3><ul class="ticks">{inc}</ul></div>
    <div class="price-box reveal"><p class="big-price">{money(x, ex['price'])} <small>{e(c['per_person'])}</small></p><dl>{det}</dl>
      <a class="btn btn-primary wide" href="{x.url('book')}?experience={key}">{e(c['reserve_long'])}</a><p class="fine">{e(ex.get('fine', t['free']))}</p></div>
  </div>
  {gallery(x, ex['gallery']) if ex.get('gallery') else ''}{f'<p class="fine">{e(xp_ui.T[c["lang"]]["photos"])}</p>' if XP else ''}
</div></section>"""

IL_MODE_JS = """
<script>(function(){var t=null;try{t=localStorage.getItem('felix-theme')}catch(e){}
if(t!=='dark'&&t!=='light')t=window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.setAttribute('data-theme',t)})()</script>"""

def il_mode_btn(k):
    return f'<button type="button" class="rf-mode" data-mode-switch data-dark="{e(k["to_dark"])}" data-light="{e(k["to_light"])}" aria-label="{e(k["to_dark"])}"><svg class="m-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/></svg><svg class="m-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/></svg></button>'

def il_ticks(items): return '<ul class="rf-list">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def il_faq(x):
    t = il_copy.T[x.c["lang"]]
    return f'<h2>{e(t["faq_title"])}</h2><div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in x.c["faq"]) + "</div>"

def il_steps(rows): return '<ol class="rf-steps">' + "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in rows) + "</ol>"

def il_experiences(x):
    t = x.c["experiences"]; k = il_copy.T[x.c["lang"]]
    def block(key):
        ex = x.c["exp"][key]
        rows = list(ex.get("details", t["details"])); rows.insert(1, (k["group"], k["group_v"]))
        det = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in rows)
        shots = "".join(f'<figure>{x.img(s, a, sizes="(max-width: 820px) 46vw, 30vw")}</figure>' for s, a in ex["gallery"])
        return f"""<section class="sec rf-ws" id="{key}"><div class="wrap">
  <div class="rf-split"><div class="bz-pic"><div class="rf-photo">{x.img(*ex['photo'], eager=key == 'empanada')}</div>{il_scene.sticker(key)}</div>
  <div><h2>{e(ex['title'])}</h2><p class="lead">{e(ex['intro'])}</p>
    {il_prices.full(x.c['lang'], key)}<dl class="rf-facts">{det}</dl>
    <a class="btn btn-primary" href="{x.url('book')}?experience={key}">{e(x.c['reserve_long'])}</a><p class="fine">{e(x.c['cta']['fine'])}</p></div></div>
  {il_prices.menus(x.c['lang']) if key == 'empanada' else ''}
  <div class="rf-cols"><div><h3>{e(t['how'])}</h3>{il_steps(ex['steps'])}</div><div><h3>{e(t['included'])}</h3>{il_ticks(ex['included'])}</div></div>
  <div class="rf-shots n{len(ex['gallery'])}">{shots}</div>
  <p class="fine">{e(il_copy.PHOTO_ALT[x.c['lang']]['note'])}</p>
</div></section>"""
    return f"""
<section class="hero short"><div class="wrap"><h1>{e(k['exp_h1'])}</h1><p class="lead">{e(t['lead'])}</p></div></section>
{block('empanada')}
{block('mate')}
<section class="sec tint" id="questions"><div class="wrap rf-faq">{il_faq(x)}</div></section>
{il_cta(x, "book")}"""

def experiences(x):
    if IL: return il_experiences(x)
    t = x.c["experiences"]; m = x.c["exp"]["mate"]
    jump = "".join(f'<a class="chip" href="#{k}">{e(l)}</a>' for k, l in t["jump"])
    mate_steps = "".join(f'<li><span class="n">{i + 1}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for i, (a, b) in enumerate(m["steps"]))
    mate_visual = f"""<div class="mate-split"><div class="mate-dark reveal">{mate3d(x, 'e')}</div>
<div class="reveal"><h3 class="small-head">{e(t['how'])}</h3><ol class="steps">{mate_steps}</ol></div></div>"""
    fold_visual = f'<h3 class="small-head reveal">{e(t["how"])}</h3>{fold_scene(x)}'
    nx = x.c["exp"]["night"]
    night_steps = "".join(f'<li><span class="n">{i + 1}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for i, (a, b) in enumerate(nx["steps"]))
    night_visual = f"""<div class="mate-split"><div class="night-panel reveal">{NIGHT_ART}<p class="night-secret">{e(nx['secret'])}</p></div>
<div class="reveal"><h3 class="small-head">{e(nx['how'])}</h3><ol class="steps">{night_steps}</ol></div></div>"""
    return f"""
<section class="hero short"><div class="wrap narrow">
  <p class="eyebrow reveal">{e(t['eyebrow'])}</p><h1 data-words>{e(t['h1'])}</h1><p class="lead reveal">{e(t['lead'])}</p>
  <nav class="jump reveal">{jump}</nav>
</div></section>
{exp_section(x, 'empanada', fold_visual)}
<div class="divider"></div>
{exp_section(x, 'mate', mate_visual)}{(chr(10) + il_extras(x)) if IL else ""}
{cta(x)}"""

def about(x):
    a = x.c["about"]
    vals = "".join(f'<li class="reveal"><h3>{e(t)}</h3><p>{e(p)}</p></li>' for t, p in a["values"])
    return f"""
<section class="hero short"><div class="wrap narrow"><p class="eyebrow reveal">{e(a['eyebrow'])}</p><h1 data-words>{e(a['h1'])}</h1></div></section>
<section class="sec pt0"><div class="wrap story top">
  <figure class="reveal"><div class="photo zoom" data-tilt>{x.img(*x.c['home']['story_photo'], eager=True)}</div><figcaption class="fine">{e(a['caption'])}</figcaption></figure>
  <div class="prose reveal">{''.join(f'<p>{e(p)}</p>' for p in a['paras'])}
  <blockquote class="pull">{e(a['quote'])}<cite>{e(a['sign'])}</cite></blockquote></div>
</div></section>
<section class="sec tint"><div class="wrap"><div class="head reveal"><p class="eyebrow">{e(a['values_eyebrow'])}</p><h2>{e(a['values_title'])}</h2></div><ul class="easy three">{vals}</ul></div></section>
{il_cta(x, "book") if IL else cta(x)}"""

def book(x):
    b = x.c["book"]; ex = x.c["exp"]
    steps = "".join(f'<li><span class="n">{i + 1}</span><div><b>{e(t)}</b><span>{e(p)}</span></div></li>' for i, (t, p) in enumerate(b["steps"]))
    diet = "".join(f'<label><input type="checkbox" name="{n}" value="{e(l)}"> {e(l)}</label>' for n, l in b["diet"])
    pills = "".join(f"<li>{e(p)}</li>" for p in x.c["pay_methods"])
    guest_opts = "".join(f'<option value="{i}"{" selected" if i == 2 else ""}>{i}</option>' for i in range(1, 13))
    js = {k: b.get(k) for k in ["guest_forms", "guest_one", "guest", "guests_word", "estimate_fmt", "guests_hint_shared", "guests_hint_private", "estimate_label", "estimate_note", "estimate_private",
                            "estimate_private_note", "err_date", "err_date_past", "date_hint", "date_hint_night", "err_send", "err_send_link", "sending", "ok_text",
                            "wa_intro", "wa_date", "wa_guests", "wa_name", "wa_prepare"]}
    js["lang"] = x.c["lang"]
    if IL: js.update({k: b[k] for k in ("tiers", "sum_range", "note_shared")})
    return f"""
<section class="hero short"><div class="wrap narrow"><p class="eyebrow reveal">{e(b['eyebrow'])}</p><h1 data-words>{e(il_copy.T[x.c['lang']]['book_h1'] if IL else b['h1'])}</h1><p class="lead reveal">{e(b['lead'])}</p>
<ol class="mini-steps reveal">{steps}</ol></div></section>
<section class="sec pt0"><div class="wrap book-grid">
<div class="form-card reveal">
<form id="booking-form" name="booking" method="POST" action="{x.url('book/thanks/')}" data-netlify="true" netlify-honeypot="company" data-whatsapp="{WA}" novalidate>
  <input type="hidden" name="form-name" value="booking"><input type="hidden" name="language" value="{x.c['lang']}">
  <p class="hp" aria-hidden="true"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
  <script type="application/json" id="form-text">{json.dumps(js, ensure_ascii=False)}</script>
  <fieldset><legend>{e(b['legend1'])}</legend>
    <div class="field"><span class="label">{e(b['experience'])}</span><div class="choices">
      <label class="choice"><input type="radio" name="experience" id="exp-empanada" value="{e(ex['empanada']['title'])}" data-price="{ex['empanada']['price']}" checked><span>{e(ex['empanada']['title'])}<small>{il_prices.choice(x.c['lang'], 'empanada') if IL else money(x, ex['empanada']['price']) + ' ' + e(x.c['per_person'])}</small></span></label>
      <label class="choice"><input type="radio" name="experience" id="exp-mate" value="{e(ex['mate']['title'])}" data-price="{ex['mate']['price']}"><span>{e(ex['mate']['title'])}<small>{il_prices.choice(x.c['lang'], 'mate') if IL else money(x, ex['mate']['price']) + ' ' + e(x.c['per_person'])}</small></span></label>
    </div></div>
{il_prices.menu_field(x.c['lang']) if IL else ''}    <div class="field"><span class="label">{e(b['format'])}</span><div class="choices">
      <label class="choice"><input type="radio" name="format" id="fmt-shared" value="shared" checked><span>{e(b['shared'])}<small>{e(b['shared_sub'])}</small></span></label>
      <label class="choice"><input type="radio" name="format" id="fmt-private" value="private"><span>{e(b['private'])}<small>{e(b['private_sub'])}</small></span></label>
    </div></div>
    <div class="two">
      <div class="field"><label for="date">{e(b['date'])}</label><input type="date" id="date" name="date" required><p class="hint" id="date-hint">{e(b['date_hint'])}</p><p class="err">{e(b['err_date'])}</p></div>
      <div class="field"><label for="guests">{e(b['guests'])}</label><select id="guests" name="guests">{guest_opts}</select><p class="hint" id="guests-hint">{e(b['guests_hint_shared'])}</p></div>
    </div>
    <div class="estimate" id="estimate" aria-live="polite"><span class="label">{e(b['estimate_label'])}</span><strong>{e(b['sum_range'].replace('{a}', str(b['tiers']['empanada'][-1][2] * 2)).replace('{b}', str(b['tiers']['empanada'][0][2] * 2)) if IL else b.get('estimate_fmt', '${n} USD').replace('{n}', str(ex['empanada']['price'] * 2)))}</strong><p>{e(b['note_shared'] if IL else b['estimate_note'])}</p></div>
  </fieldset>
  <fieldset><legend>{e(b['legend2'])}</legend>
    <div class="two">
      <div class="field"><label for="name">{e(b['name'])}</label><input type="text" id="name" name="name" autocomplete="name" required><p class="err">{e(b['err_name'])}</p></div>
      <div class="field"><label for="email">{e(b['email'])}</label><input type="email" id="email" name="email" autocomplete="email" required><p class="err">{e(b['err_email'])}</p></div>
    </div>
    <div class="field"><label for="phone">{e(b['phone'])} <span class="opt">{e(b['optional'])}</span></label><input type="tel" id="phone" name="whatsapp" autocomplete="tel" placeholder="{e(b['phone_placeholder'])}" dir="ltr"></div>
    <div class="field"><span class="label">{e(b['prepare'])}</span><div class="checks">{diet}</div></div>
    <div class="field"><label for="message">{e(b['message'])} <span class="opt">{e(b['optional'])}</span></label><textarea id="message" name="message" placeholder="{e(b['message_placeholder'])}"></textarea></div>
  </fieldset>
  <button class="btn btn-primary wide" type="submit">{e(b['submit'])}</button>
  <div class="form-status" id="form-status" role="alert"></div>
  <p class="fine">{e(b['fine'])}</p>
</form>
<div class="success" id="form-success" role="status" aria-live="polite">
  <div class="mark">✓</div><h2>{e(b['ok_title'])}</h2><p class="lead" data-ok></p><p class="muted" data-summary></p><p class="fine">{e(b['ok_note'])}</p>
  <div class="btn-row center"><a class="btn btn-ghost" data-wa target="_blank" rel="noopener" href="{wa()}">{WA_ICON} {e(b['ok_wa'])}</a></div>
</div>
</div>
<aside class="side">
  <div class="side-box reveal"><h3>{e(b['pay_title'])}</h3><ul class="pills">{pills}</ul><p>{e(b['pay_text'])}</p></div>
  <div class="side-box reveal"><h3>{e(b['cancel_title'])}</h3><p>{e(b['cancel_text'])}</p></div>
  <div class="side-box reveal"><h3>{e(b['tonight_title'])}</h3><p>{e(b['tonight_text'])} <a class="text-link" href="{wa(b['tonight_wa'])}" target="_blank" rel="noopener">{e(b['tonight_link'])}</a></p></div>
</aside>
</div></section>"""

STAR_IC = '<svg class="star-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9Z"/></svg>'

def review(x):
    r = x.c["review"]; ex = x.c["exp"]
    opts = "".join(f'<label class="choice"><input type="radio" name="experience" value="{e(ex[k]["title"])}"{" checked" if k == "empanada" else ""}><span>{e(ex[k]["title"])}</span></label>' for k in ("empanada", "mate"))
    if IL:      # the Israeli site also offers nights out and the Shabbat dinner (24 Dec 2026)
        more = {"he": ("בר קראול", "לילה במועדון", "ארוחת שבת"), "en": ("Bar crawl", "Club night", "Shabbat dinner")}[x.c["lang"]]
        opts += "".join(f'<label class="choice"><input type="radio" name="experience" value="{e(m)}"><span>{e(m)}</span></label>' for m in more)
    stars = "".join(f'<input type="radio" id="star{i}" name="rating" value="{i}"{" required" if i == 5 else ""}><label for="star{i}" title="{i}/5">{STAR_IC}<span class="sr">{i}/5</span></label>' for i in range(5, 0, -1))
    js = {k: r[k] for k in ("err_rating", "err_text", "err_name", "sending", "err_send", "ok_text")}
    return f"""
<section class="hero short"><div class="wrap narrow"><p class="eyebrow reveal">{e(r['eyebrow'])}</p><h1 data-words>{e(r['h1'])}</h1><p class="lead reveal">{e(r['lead'])}</p></div></section>
<section class="sec pt0"><div class="wrap narrow">
<div class="form-card reveal">
<form id="review-form" name="review" method="POST" action="{x.url('review/thanks/')}" data-netlify="true" netlify-honeypot="company" novalidate>
  <input type="hidden" name="form-name" value="review"><input type="hidden" name="language" value="{x.c['lang']}">
  <p class="hp" aria-hidden="true"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
  <script type="application/json" id="review-text">{json.dumps(js, ensure_ascii=False)}</script>
  <div class="field"><span class="label">{e(r['which'])}</span><div class="choices">{opts}</div></div>
  <div class="field" id="rating-field"><span class="label">{e(r['rating'])}</span><div class="stars" role="radiogroup" aria-label="{e(r['rating'])}">{stars}</div><p class="err">{e(r['err_rating'])}</p></div>
  <div class="field"><label for="review-text-in">{e(r['text'])}</label><textarea id="review-text-in" name="review" rows="6" placeholder="{e(r['text_placeholder'])}" required></textarea><p class="err">{e(r['err_text'])}</p></div>
  <div class="two">
    <div class="field"><label for="r-name">{e(r['name'])}</label><input type="text" id="r-name" name="name" autocomplete="given-name" required><p class="err">{e(r['err_name'])}</p></div>
    <div class="field"><label for="r-from">{e(r['from'])} <span class="opt">{e(x.c['book']['optional'])}</span></label><input type="text" id="r-from" name="from" autocomplete="country-name" placeholder="{e(r['from_placeholder'])}"></div>
  </div>
  <div class="field"><label for="r-email">{e(r['email'])} <span class="opt">{e(x.c['book']['optional'])}</span></label><input type="email" id="r-email" name="email" autocomplete="email" dir="ltr"><p class="hint">{e(r['email_hint'])}</p></div>
  <div class="field"><label class="consent"><input type="checkbox" name="may_publish" value="yes" checked> {e(r['consent'])}</label></div>
  <button class="btn btn-primary wide" type="submit">{e(r['submit'])}</button>
  <div class="form-status" id="review-status" role="alert"></div>
  <p class="fine">{e(r['fine'])}</p>
</form>
<div class="success" id="review-success" role="status" aria-live="polite">
  <div class="mark">✓</div><h2>{e(r['ok_title'])}</h2><p class="lead" data-ok></p>
  <div class="btn-row center"><a class="btn btn-ghost" href="{x.url('home')}">{e(x.c['book']['thanks_home'])}</a></div>
</div>
</div></div></section>"""

def review_thanks(x):
    r = x.c["review"]
    return f"""<section class="hero short"><div class="wrap narrow center-text"><div class="mark">✓</div><h1>{e(r['ok_title'])}</h1><p class="lead">{e(r['ok_plain'])}</p>
<div class="btn-row center"><a class="btn btn-primary" href="{x.url('home')}">{e(x.c['book']['thanks_home'])}</a></div></div></section>"""

def thanks(x):
    b = x.c["book"]
    return f"""<section class="hero short"><div class="wrap narrow center-text"><div class="mark">✓</div><h1>{e(b['ok_title'])}</h1><p class="lead">{e(b['thanks_text'])}</p>
<div class="btn-row center"><a class="btn btn-primary" href="{x.url('home')}">{e(b['thanks_home'])}</a><a class="btn btn-ghost" href="{wa()}" target="_blank" rel="noopener">{WA_ICON} {e(x.c.get("whatsapp", "WhatsApp"))}</a></div></div></section>"""

def notfound(x):
    n = x.c["notfound"]
    return f"""<section class="hero short"><div class="wrap narrow center-text"><p class="eyebrow">{e(n['eyebrow'])}</p><h1>{e(n['title'])}</h1><p class="lead">{e(n['text'])}</p>
<div class="btn-row center"><a class="btn btn-primary" href="/{x.c['lang']}/">{e(n['home'])}</a></div></div></section>"""

# ---------------- Israeli site (felixexperiences-il): own look, guide, nights out, Shabbat ----------------
IL = os.environ.get("FELIX_THEME") == "il" or ONLY_LANGS == ["he"]
if IL:
    import il_guide as ILG_HE, il_guide_en as ILG_EN
    IL_MODS = {"he": ILG_HE, "en": ILG_EN}   # Hebrew is the main language of the Israeli site; English is the second
    ILG = ILG_HE
    PAGE_PATHS["services"] = "services/"
    from il_services import SV
    import il_money
    import il_copy, il_scene, il_prices
    PAGE_PATHS["money"] = "money/"
    PAGE_PATHS["guide"] = "guide/"
    PAGE_PATHS["nights"] = "nights/"
    PAGE_PATHS["sos"] = "sos/"
    import il_nights_data
    # Club 69 is a Saturday party now (nicetoclub.com agenda, checked 23 Dec 2026). Israeli site only for now;
    # the workshops site reads the same list and still shows Thursday too.
    for _v in il_nights_data.V:
        if _v["key"] == "niceto":
            _v["days"] = {"sat": "00:00"}

# ---------------- international site (felix-experiences): the same city pages, in the site's own warm colours ----------------
XP = not IL
if XP:
    import xp_en, xp_es, xp_fr, xp_ru, xp_pt, xp_zh, places_i18n, nights_i18n, places_more, nights_more, il_nights_data
    import xp_ui, xp_dark
    XP_MODS = {"en": xp_en, "es": xp_es, "fr": xp_fr, "ru": xp_ru, "pt": xp_pt, "zh": xp_zh}
    for _k, _v in nights_more.T.items():
        nights_i18n.T[_k].update(_v)
    ILG = xp_en
    PAGE_PATHS["nights"] = "nights/"
    PAGE_PATHS["places"] = "places/"
    PAGE_PATHS["sos"] = "sos/"

def xp_text(lang, txt):
    """French texts get their non-breaking spaces (before ? ! : ; and inside « »)."""
    return xp_fr._fr(txt) if lang == "fr" else txt

def xp_css():
    """The workshops site borrows the Israeli site's styles for the city pages, recoloured from blue to warm terracotta and espresso."""
    import colorsys, re
    src = open(os.path.join(HERE, "il.css"), encoding="utf-8").read()
    src = re.sub(r"^/\*.*?\*/\s*", "", src, flags=re.S)   # the Israeli file's own header comment
    src = re.sub(r"\.theme-il\{[^}]*\}", ".theme-xp{--navy:#2A1A10;--navy2:#3D2617;--sky:#E9B27F;--sky-l:#F6DEC6}", src, count=1)
    # drop the Israeli-only touches on shared parts (buttons, marquee, header, logo intro); keep the longer-menu rules
    keep = []
    for line in src.split("\n"):
        if line.startswith(".theme-il") and ".nav" not in line and ".mnav" not in line:
            continue
        keep.append(line)
    src = "\n".join(keep).replace(".theme-il", ".theme-xp")
    def warm(r, g, b):
        h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        if sat < 0.08:
            return None
        if 245 / 360 <= h <= 285 / 360:   # the nightlife purples become malbec, the site's wine colour
            h = (345 + (h * 360 - 265) * 0.3) / 360
            return tuple(round(v * 255) for v in colorsys.hls_to_rgb(h, l, min(sat, 0.62)))
        if not (190 / 360 <= h <= 235 / 360):
            return None
        h = (22 + (h * 360 - 212) * 0.3) / 360
        return tuple(round(v * 255) for v in colorsys.hls_to_rgb(h, l, min(sat, 0.62)))
    def hexrep(m):
        v = m.group(0)[1:]
        if len(v) == 3:
            v = "".join(ch * 2 for ch in v)
        w = warm(int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16))
        return m.group(0) if w is None else "#%02X%02X%02X" % w
    def rgbrep(m):
        w = warm(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        return m.group(0) if w is None else "rgba(%d,%d,%d" % w
    src = re.sub(r"#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b", hexrep, src)
    src = re.sub(r"rgba\((\d+),\s*(\d+),\s*(\d+)", rgbrep, src)
    src += "\n/* international site only */\n.theme-xp .pl-addr{text-align:start}\n"
    src += ".theme-xp .pl-c-top{background:#FBEFD5;color:#7A5A16}.theme-xp .pl-c-fine{background:#F3E4E8;color:#6E2233}\n"
    src += ".theme-xp .pl-tags li.pl-t-star{background:#6E2233;color:#fff;border-color:#6E2233}.theme-xp .pl-tags li.pl-t-fifty{background:#2A1A10;color:#F6DEC6;border-color:#2A1A10}.theme-xp .pl-tags li.pl-t-bib{background:#FBEFD5;color:#7A5A16;border-color:#E9C98A}.theme-xp .pl-tags li.pl-t-michelin{background:#F3E4E8;color:#6E2233;border-color:#E2C3CC}\n"
    src += ".theme-xp .pl-btn.pl-daniel{background:#6E2233;border-color:#6E2233}.theme-xp .pl-btn.pl-daniel:hover{background:#561a28;border-color:#561a28}\n"
    src += ".theme-xp .lang a{white-space:nowrap}\n@media (max-width:420px){.theme-xp .lang a{padding:5px 5px;font-size:.72rem}}\n"
    src += (":lang(zh){--serif:\"Fraunces\",Georgia,\"Noto Serif SC\",\"Songti SC\",\"STSong\",\"SimSun\",serif;--sans:\"Inter\",system-ui,-apple-system,\"PingFang SC\",\"Hiragino Sans GB\",\"Microsoft YaHei\",\"Noto Sans SC\",sans-serif}\n"
            ":lang(zh) body{line-height:1.8}:lang(zh) h1,:lang(zh) h2,:lang(zh) h3{letter-spacing:0;line-height:1.3}:lang(zh) *{font-style:normal}\n")
    return "/* Generated by build.py from il.css for the international site: do not edit by hand. */\n" + src

def xp_hub(x):
    t = ILG.HUB
    cards = "".join(f'<a class="il-pillar reveal" style="--d:{i}" href="{x.url(k)}" data-spot><span class="il-chip-ic">{ilic(ic)}</span><b>{e(a)}</b><span>{e(b)}</span></a>' for i, (ic, k, a, b) in enumerate(t["cards"]))
    return f"""<section class="sec il-welcome xp-hub"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p></div>
  <div class="il-pillars">{cards}</div>
</div></section>"""

def ilic(k, cls="il-ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ILG.ICONS[k]}</svg>'

def tel(display, number, cls="gd-tel"):
    return f'<a class="{cls}" href="tel:{number}" dir="ltr">{ilic("call", "il-ic sm")}<span>{e(display)}</span></a>'

def copybtn(value):
    g = ILG.G
    return f'<button class="gd-copy" type="button" data-copy="{e(value)}" data-done="{e(g["copied"])}" aria-label="{e(g["copy"])} {e(value)}">{ilic("copy", "il-ic sm")}<span>{e(g["copy"])}</span></button>'

def il_flight():
    if IL: return ""      # refinement pass: calm heroes, no animated sky
    import random
    rnd = random.Random(7)
    stars = "".join(f'<circle class="tw" cx="{rnd.randint(0, 1000)}" cy="{rnd.randint(0, 600)}" r="{rnd.choice((0.8, 1.1, 1.5, 2))}" style="animation-delay:{rnd.random() * 4:.2f}s"/>' for _ in range(90))
    grid = "".join(f'<path d="M-50 {y} Q500 {y - 90} 1050 {y}"/>' for y in range(120, 620, 80)) + "".join(f'<path d="M{x} -40 Q{x + (x - 500) * .35:.0f} 300 {x} 640"/>' for x in range(100, 1000, 160))
    if XP:
        return f"""<svg class="il-flight" viewBox="0 0 1000 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs><radialGradient id="ilg1" cx="80%" cy="15%" r="60%"><stop offset="0" stop-color="#C4622D" stop-opacity=".45"/><stop offset="1" stop-color="#C4622D" stop-opacity="0"/></radialGradient>
  <radialGradient id="ilg2" cx="10%" cy="95%" r="55%"><stop offset="0" stop-color="#E9B27F" stop-opacity=".22"/><stop offset="1" stop-color="#E9B27F" stop-opacity="0"/></radialGradient></defs>
  <rect width="1000" height="600" fill="url(#ilg1)"/><rect width="1000" height="600" fill="url(#ilg2)"/>
  <g class="il-grid" fill="none">{grid}</g>
  <g class="il-stars" fill="#fff">{stars}</g>
</svg>"""
    h = ILG.IL_HERO
    return f"""<svg class="il-flight" viewBox="0 0 1000 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs><radialGradient id="ilg1" cx="80%" cy="15%" r="60%"><stop offset="0" stop-color="#3B7FCC" stop-opacity=".45"/><stop offset="1" stop-color="#3B7FCC" stop-opacity="0"/></radialGradient>
  <radialGradient id="ilg2" cx="10%" cy="95%" r="55%"><stop offset="0" stop-color="#8DBDEB" stop-opacity=".22"/><stop offset="1" stop-color="#8DBDEB" stop-opacity="0"/></radialGradient>
  <linearGradient id="ilroute" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#8DBDEB"/></linearGradient></defs>
  <rect width="1000" height="600" fill="url(#ilg1)"/><rect width="1000" height="600" fill="url(#ilg2)"/>
  <g class="il-grid" fill="none">{grid}</g>
  <g class="il-stars" fill="#fff">{stars}</g>
  <path id="ilpath" d="M935 62 C 700 -70, 150 20, 75 545" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>
  <path class="il-route" d="M935 62 C 700 -70, 150 20, 75 545" pathLength="1" fill="none" stroke="url(#ilroute)" stroke-width="2.5" stroke-linecap="round"/>
  <g class="il-pin" transform="translate(935 62)"><circle class="il-pulse" r="10"/><circle r="5.5" fill="#fff"/></g>
  <g class="il-pin" transform="translate(75 545)"><circle class="il-pulse" r="10" style="animation-delay:1.2s"/><circle r="5.5" fill="#8DBDEB"/></g>
  <text x="935" y="100" class="il-city" text-anchor="middle">{e(h['from'])}</text>
  <text x="120" y="585" class="il-city" text-anchor="middle">{e(h['to'])}</text>
  <g class="il-plane"><g transform="rotate(90) translate(-12 -12)"><path d="{ILG.ICONS['plane'].split('d="')[1].split('"')[0]}" fill="#fff"/></g>
    <animateMotion dur="11s" repeatCount="indefinite" rotate="auto" keyPoints="0;1;1" keyTimes="0;.82;1" calcMode="spline" keySplines=".45 0 .4 1;0 0 1 1"><mpath href="#ilpath"/></animateMotion></g>
</svg>"""

def il_hero(x):
    h = ILG.IL_HERO; hp = x.c["home"]["hero_photo"]
    stats = "".join(f'<li><b{" data-count=" + chr(39) + v + chr(39) if count else ""} dir="ltr">{e(f"{int(v):,}" if count else v)}</b><span>{e(l)}</span></li>' for v, l, count in h["stats"])
    return f"""<section class="il-hero">
  <div class="il-hero-bg" data-parallax="0.15">{il_flight()}</div>
  <div class="wrap il-hero-grid">
    <div class="il-hero-text">
      <p class="eyebrow reveal">{ilic('plane', 'il-ic sm')} {e(h['eyebrow'])}</p>
      <h1 data-words>{e(h['h1'])}</h1>
      <p class="lead reveal">{e(h['lead'])}</p>
      <div class="btn-row reveal"><a class="btn btn-primary magnetic" href="{x.url('book')}">{e(h['book'])}</a><a class="btn btn-glass" href="{x.url('guide')}">{e(h['guide'])} {ARROW}</a></div>
      <ul class="il-stats reveal">{stats}</ul>
    </div>
    <div class="il-hero-media reveal">
      <div class="il-polaroid" data-tilt>{x.img(hp[0], h['photo_alt'], eager=True, sizes="(max-width: 820px) 86vw, 38vw")}<span class="il-polaroid-tag">{e(h['photo_tag'])}</span></div>
      <div class="il-clocks" data-clocks>
        <div><span>{e(h['clock_il'])}</span><b data-tz="Asia/Jerusalem" dir="ltr">--:--</b></div>
        <div><span>{e(h['clock_ba'])}</span><b data-tz="America/Argentina/Buenos_Aires" dir="ltr">--:--</b></div>
        <div class="il-diff"><span>{e(h['diff'])}</span><b><i data-tzdiff>5</i> {e(h['hours'])}</b></div>
      </div>
    </div>
  </div>
</section>"""

def il_route(x):
    r = ILG.IL_EXTRAS["route"]
    stops = []
    for i, st in enumerate(r["stops"]):
        walk = f'<p class="cr-walk">{ilic("walk", "il-ic sm")}<span>{st["walk"]} {e(r["walk"])}</span></p>' if st.get("walk") else ""
        stops.append(f"""<li class="cr-stop reveal">{walk}<div class="cr-card" data-spot>
  <span class="cr-num" dir="ltr">{i + 1}</span>
  <div class="cr-body"><p class="cr-style">{e(st['style'])}</p><h3 dir="ltr">{e(st['name'])}</h3><p>{e(st['text'])}</p>
  <a class="cr-addr" href="{ILG.maps(st['name'] + ' ' + st['addr'] + ' Buenos Aires')}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span dir="ltr">{e(st['addr'])}</span></a></div></div>
</li>""")
    import urllib.parse as up
    pts = [st["name"] + " " + st["addr"] + " Buenos Aires" for st in r["stops"]]
    full = "https://www.google.com/maps/dir/?api=1&travelmode=walking&origin=" + up.quote(pts[0]) + "&destination=" + up.quote(pts[-1]) + "&waypoints=" + up.quote("|".join(pts[1:-1]))
    crawl_wa = next(n for n in ILG.IL_EXTRAS["nights"] if n["key"] == "crawl")["wa"]
    fin = r["finale"]
    return f"""<div class="cr" id="crawl-route">
  <div class="head reveal"><p class="eyebrow">{e(r['eyebrow'])}</p><h2>{e(r['title'])}</h2><p class="lead">{e(r['text'])}</p></div>
  <ol class="cr-list">{''.join(stops)}
  <li class="cr-stop cr-final reveal"><p class="cr-walk cr-walk-end" aria-hidden="true"></p><div class="cr-card" data-spot><span class="cr-num">{ilic("moon", "il-ic")}</span><div class="cr-body"><h3>{e(fin['title'])}</h3><p>{e(fin['text'])}</p></div></div></li></ol>
  <p class="il-fine reveal">{e(r['note'])}</p>
  <div class="btn-row center reveal"><a class="btn btn-primary" href="{wa(crawl_wa)}" target="_blank" rel="noopener">{WA_ICON} {e(r['button'])}</a><a class="btn btn-glass" href="{e(full)}" target="_blank" rel="noopener">{ilic("map", "il-ic sm")} {e(ILG.G["route_map"])}</a></div>
</div>"""

def il_extras(x, route=True):
    t = ILG.IL_EXTRAS
    def card(n, cls):
        pts = "".join(f"<li>{e(p)}</li>" for p in n["points"])
        dress = f'<a class="text-link il-dress-link" href="{x.url("guide")}#dress">{e(n["dress"])} {ARROW}</a>' if n.get("dress") else ""
        if n.get("route"):
            dress = f'<a class="text-link il-dress-link" href="{"" if route else x.url("experiences")}#crawl-route">{e(n["route"])} {ARROW}</a>'

        return f"""<article class="il-night {cls} reveal" data-spot>
  <div class="il-night-art" aria-hidden="true"><span></span><span></span><span></span></div>
  <p class="il-tag">{e(n['tag'])}</p><h3>{e(n['title'])}</h3><p>{e(n['text'])}</p><ul class="il-points">{pts}</ul>{dress}
  <a class="btn btn-light" href="{wa(n['wa'])}" target="_blank" rel="noopener">{WA_ICON} {e(t['ask'])}</a>
</article>"""
    nights = "".join(card(n, "il-" + n["key"]) for n in t["nights"])
    s = t["shabbat"]
    spts = "".join(f"<li>{e(p)}</li>" for p in s["points"])
    return f"""<section class="il-nights" id="nights"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p></div>
  <div class="il-night-grid">{nights}</div>
  <p class="il-fine reveal">{e(t['note'])} · {e(t['age'])}</p>
  {il_route(x) if route else ""}
</div></section>
<section class="sec il-shabbat-sec" id="shabbat"><div class="wrap">
  <article class="il-shabbat reveal" data-spot>
    <div class="il-candles" aria-hidden="true"><span class="flame"></span><span class="flame"></span></div>
    <div><p class="eyebrow">{e(s['tag'])}</p><h2>{e(s['title'])}</h2><p class="lead">{e(s['text'])}</p><ul class="il-points">{spts}</ul>
    <div class="btn-row"><a class="btn btn-primary" href="{wa(s['wa'])}" target="_blank" rel="noopener">{WA_ICON} {e(t['ask'])}</a></div></div>
  </article>
</div></section>"""

def il_teaser(x):
    t = ILG.IL_TEASER
    cards = "".join(f'<a class="il-chip-card reveal" style="--d:{i % 4}" href="{x.url("guide")}#{ch["id"]}" data-spot><span class="il-chip-ic">{ilic(ch["icon"])}</span><b>{e(ch["nav"])}</b><span class="il-chip-arrow">{ARROW}</span></a>' for i, ch in enumerate(ILG.C))
    hl = ILG.SOS
    sos = "".join(f'<a class="il-sos-tile" href="tel:{n}"><b dir="ltr">{e(num)}</b><span>{e(lbl)}</span></a>' for num, lbl, _, n in hl["sos"])
    emb = hl["embassy"]["lines"][0]
    sos += f'<a class="il-sos-tile wide" href="tel:{emb[2]}"><b dir="ltr">{e(emb[1])}</b><span>{e(emb[0])}</span></a>'
    dn = hl["daniel"]
    sos += f'<a class="il-sos-tile wide dan" href="tel:{dn["number"][1]}"><b dir="ltr">{e(dn["number"][0])}</b><span>{e(dn["tile"])}</span></a>'
    f = next(c for c in ILG.C if c["id"] == "landing")["feature"]
    return f"""<section class="sec il-teaser"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p></div>
  <div class="il-teaser-grid">
    <a class="il-esim-card reveal" href="{x.url('guide')}#landing" data-spot><span class="il-badge">{e(f['badge'])}</span>{ilic('esim', 'il-ic xl')}<h3>{e(f['title'])}</h3><p>{e(f['text'])}</p><span class="text-link">{e(t['button'])} {ARROW}</span></a>
    <div class="il-chips">{cards}</div>
  </div>
  <div class="il-sos reveal"><p class="il-sos-title">{ilic('health', 'il-ic sm')} <span>{e(t['sos_title'])}</span><a class="il-sos-more" href="{x.url('sos')}">{e(hl['nav'])} {ARROW}</a></p><div class="il-sos-row">{sos}</div></div>
  <div class="btn-row center reveal"><a class="btn btn-primary" href="{x.url('guide')}">{e(t['button'])} {ARROW}</a></div>
</div></section>"""

def il_offer(x, n):
    """One evening out or the Shabbat dinner: plain text, no card art."""
    t = ILG.IL_EXTRAS
    return n["tag"], n["title"], n["text"], n["points"], n["wa"]

def il_shabbat(x):
    t = ILG.IL_EXTRAS; s = t["shabbat"]
    return f"""<section class="sec" id="shabbat"><div class="wrap rf-aside"><div><h2>{e(s['title'])}</h2></div>
  <div><p>{e(s['text'])}</p><p class="rf-meta">{e(t['note'])}</p><a class="text-link" href="{wa(s['wa'])}" target="_blank" rel="noopener">{e(t['ask'])}</a></div></div></section>"""

def services(x):
    t = SV[x.c["lang"]]; k = il_copy.T[x.c["lang"]]
    def row(i):
        meta = "".join(f'<div><dt>{e(t[a])}</dt><dd>{e(i[v])}</dd></div>' for a, v in (("time", "time"), ("group", "for")) if i.get(v))
        if i.get("inc"): meta += f'<div><dt>{e(t["included"])}</dt><dd>{il_ticks(i["inc"])}</dd></div>'
        out = f'<p class="rf-meta">{e(i["out"])}</p>' if i.get("out") else ""
        more = f'<a class="text-link" href="{x.url(i["url"])}">{e(i["url_label"])}</a>' if i.get("url") else ""
        return f"""<article class="rf-row{'' if meta else ' plain'}" id="{i['id']}"><div><h3>{e(i['name'])}</h3><p>{e(i['text'])}</p>{out}<p class="rf-links"><a class="text-link" href="{wa(i['wa'])}" target="_blank" rel="noopener">{e(t['ask'])}</a>{more}</p></div>{f'<dl class="rf-facts">{meta}</dl>' if meta else ''}</article>"""
    blocks = "".join(f'<section class="sec{" tint" if n % 2 else ""}"><div class="wrap"><h2>{e(l)}</h2><div class="rf-rows">{"".join(row(i) for i in t["items"] if i["group"] == g)}</div></div></section>' for n, (g, l) in enumerate(t["groups"]))
    return f"""
<section class="hero short"><div class="wrap"><h1>{e(k['sv_h1'])}</h1><p class="lead">{e(t["lead"])}</p><p class="rf-meta">{e(t["note"])}</p></div></section>
<section class="sec rf-how"><div class="wrap"><h2>{e(t["how_title"])}</h2>{il_steps(t["how"])}</div></section>
{blocks}
{il_shabbat(x)}
{cta(x)}"""

def converter(t, full=""):
    cur = "".join(f'<label class="cv-row"><span class="cv-name"><b>{sym}</b>{e(t[k])}</span><input data-cur="{k}" type="text" inputmode="decimal" autocomplete="off" dir="ltr" aria-label="{e(t[k])}"></label>' for k, sym in (("usd", "$"), ("ils", "₪"), ("ars", "ARS")))
    return f"""<div class="cv" data-conv data-nofx><p class="cv-hint">{e(t['hint'])}</p>{cur}
  <p class="cv-mode-t">{e(t['mode'])}</p><div class="cv-modes"><button type="button" data-mode="cash" aria-pressed="true">{e(t['cash'])}</button><button type="button" data-mode="card" aria-pressed="false">{e(t['card'])}</button></div>
  <p class="cv-warn" data-nocard hidden>{e(t['nocard'])}</p>
  <dl class="cv-quick" data-quick hidden><div><dt>{e(t['one_usd'])}</dt><dd data-q="usd" dir="ltr"></dd></div><div><dt>{e(t['one_ils'])}</dt><dd data-q="ils" dir="ltr"></dd></div><div><dt>{e(t['k_ars'])}</dt><dd data-q="ars" dir="ltr"></dd></div></dl>
  <div class="cv-foot"><span class="cv-status loading" data-status aria-live="polite">{e(t['loading'])}</span><button type="button" class="cv-refresh" data-refresh>{e(t['refresh'])}</button></div>
  <p class="cv-note">{e(t['note'])}</p>{full}</div>"""

def conv_popup(x):
    """Converter that opens from the header, the menu and the phone bar of the Israeli site."""
    m = il_money.MN[x.c["lang"]]; t = m["conv"]
    txt = json.dumps({k: t[k] for k in ("loading", "updated", "saved", "error")}, ensure_ascii=False)
    link = f'<a class="text-link" href="{x.url("money")}">{e(t["full"])}</a>'
    return f"""
<dialog class="cv-dialog" id="conv-dialog" aria-label="{e(t['title'])}"><div class="cv-dialog-in"><div class="cv-head"><h2>{e(t['title'])}</h2><button type="button" class="cv-x" data-conv-close aria-label="{e(m['close'])}">×</button></div>{converter(t, link)}</div></dialog>
<script type="application/json" id="conv-text">{txt}</script><script src="{x.url('assets/money.js')}" defer></script>"""

def money_page(x):
    m = il_money.MN[x.c["lang"]]; t = m["conv"]
    rates = "".join(f'<div class="cv-rate reveal"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in m["rates"])
    areas = "".join(f'<h3 class="gd-sub">{e(l)}</h3>' + "".join(f'<div class="gd-place-row reveal"><div><h4 dir="ltr">{e(n)}</h4><p dir="ltr">{e(a)}</p></div><div class="gd-actions"><a class="gd-map" href="{e(il_money.maps(n, a))}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(m["map"])}</span></a></div></div>' for n, a, k2 in il_money.PLACES if k2 == k) for k, l in m["areas"])
    def way(i, w):
        link = f'<a class="text-link" href="{e(w[3][1])}" target="_blank" rel="noopener">{e(w[3][0])} {ilic("ext", "il-ic sm")}</a>' if w[3] else ""
        return f'<article class="gd-card reveal" style="--d:{i % 3}"><span class="gd-card-ic">{ilic(w[0])}</span><h3>{e(w[1])}</h3><p>{e(w[2])}</p>{link}</article>'
    ways = "".join(way(i, w) for i, w in enumerate(m["ways"]))
    tips = "".join(f"<li>{e(p)}</li>" for p in m["tips"])
    return f"""
<section class="il-hero il-hero-short"><div class="il-hero-bg">{il_flight()}</div><div class="wrap narrow">
  <p class="il-kicker">{ilic("money", "il-ic sm")} <span>{e(m["eyebrow"])}</span></p><h1>{e(m["h1"])}</h1><p class="lead">{e(m["lead"])}</p>
</div></section>
<section class="sec" data-nofx><div class="wrap mn-top"><div class="mn-conv" data-conv-auto><h2>{e(t["title"])}</h2>{converter(t)}</div>
  <div><h2>{e(m["rates_title"])}</h2>{rates}</div></div></section>
<section class="sec tint" id="where" data-nofx><div class="wrap"><div class="head reveal"><h2>{e(m["where_title"])}</h2><p class="lead">{e(m["where_text"])}</p></div>
  <div class="mn-places">{areas}</div><p><a class="text-link" href="{il_money.BCRA}" target="_blank" rel="noopener">{e(m["register"])} {ilic("ext", "il-ic sm")}</a></p></div></section>
<section class="sec" data-nofx><div class="wrap"><div class="head reveal"><h2>{e(m["ways_title"])}</h2></div><div class="mn-ways">{ways}</div></div></section>
<section class="sec tint" data-nofx><div class="wrap"><div class="head reveal"><h2>{e(m["tips_title"])}</h2></div><ul class="il-points mn-tips">{tips}</ul>
  <div class="btn-row"><a class="btn btn-primary" href="{wa(m["wa"])}" target="_blank" rel="noopener">{WA_ICON} {e(m["ask"])}</a></div></div></section>"""

def il_home(x):
    h = x.c["home"]; k = il_copy.T[x.c["lang"]]; H = ILG.IL_HERO; ext = ILG.IL_EXTRAS; sv = SV[x.c["lang"]]
    facts = "".join(f"<li>{e(f)}</li>" for f in k["hero_facts"])
    def ws(key):
        ex = x.c["exp"][key]; f = "".join(f"<li>{e(i)}</li>" for i in ex["facts"])
        return f"""<article class="rf-card"><div class="bz-pic"><a class="rf-photo" href="{x.url('experiences')}#{key}" tabindex="-1" aria-hidden="true">{x.img(*ex['photo'])}</a>{il_scene.sticker(key)}</div>
  <h3>{e(ex['title'])}</h3><p>{e(ex['blurb'])}</p><p class="rf-price">{il_prices.short(x.c['lang'], key)}</p><ul class="rf-inline">{f}</ul>
  <p class="rf-links"><a class="btn btn-primary" href="{x.url('book')}?experience={key}">{e(x.c['reserve_long'])}</a><a class="text-link" href="{x.url('experiences')}#{key}">{e(k['ws_more'])}</a></p></article>"""
    tours = "".join(f'<li><a href="{x.url("services")}#{i["id"]}"><b>{e(i["name"])}</b><span>{e(i.get("time") or "")}</span></a></li>' for i in sv["items"] if i["id"] in ("city", "asado", "wine", "tigre", "estancia", "transfers", "plan"))
    def night(n, link):
        return f"""<article><h3>{e(n['title'])}</h3><p>{e(n['text'])}</p><p class="rf-links"><a class="text-link" href="{wa(n['wa'])}" target="_blank" rel="noopener">{e(k['nt_ask'])}</a>{link}</p></article>"""
    crawl, club = ext["nights"]
    nights_ = night(crawl, f'<a class="text-link" href="{x.url("nights")}#crawl-route">{e(crawl["route"])}</a>') + night(club, "") + f'<div id="shabbat">{night(ext["shabbat"], "")}</div>'
    guide_ = "".join(f'<li><a href="{x.url(u)}"><b>{e(a)}</b><span>{e(b)}</span></a></li>' for u, a, b in k["gd_items"])
    note = f'<span>{e(h["quote_note"])}</span>' if h.get("quote_note") else ""
    quotes = "".join(f'<figure><blockquote>{e(q)}</blockquote><figcaption><b dir="auto">{e(n)}</b><span>{e(w)}</span>{note}</figcaption></figure>' for q, n, w in h["quotes"])
    return f"""
<section class="rf-hero bz-on">{il_scene.scene()}<div class="wrap">
  <div>{il_scene.say(H['h1'])}<p class="lead">{e(k['hero_lead'])}</p>
  <div class="btn-row"><a class="btn btn-primary" href="{x.url('book')}">{e(x.c['reserve_long'])}</a><a class="btn btn-ghost" href="{x.url('services')}">{e(k['hero_2'])}</a></div>
  <ul class="rf-inline">{facts}</ul></div>
  <figure>{x.img(h['hero_photo'][0], H['photo_alt'], eager=True, sizes="(max-width: 820px) 100vw, 46vw")}<figcaption>{e(H['photo_tag'])}</figcaption></figure>
</div></section>
<section class="sec" id="experiences"><div class="wrap">
  <div class="head"><h2>{e(k['ws_title'])}</h2><p class="lead">{e(k['ws_text'])}</p></div>
  <div class="rf-two">{ws('empanada')}{ws('mate')}</div>
</div></section>
<section class="sec tint"><div class="wrap rf-aside"><div><h2>{e(k['sv_title'])}</h2><p>{e(k['sv_text'])}</p><a class="text-link" href="{x.url('services')}">{e(sv['home']['button'])}</a></div>
  <ul class="rf-links-list">{tours}</ul></div></section>
<section class="sec bz-night" id="nights">{il_scene.lights()}<div class="wrap"><h2>{e(k['nt_title'])}</h2><div class="rf-three">{nights_}</div><p class="rf-meta">{e(ext['note'])} {e(ext['age'])}.</p></div></section>
<section class="sec rf-line"><div class="wrap rf-split"><div class="rf-photo tall">{x.img(*h['story_photo'])}</div>
  <div><h2>{e(h['story_title'])}</h2><p class="lead">{e(h['story_text'])}</p><p class="rf-sign">{e(h['story_sign'].lstrip('— '))}</p><a class="text-link" href="{x.url('about')}">{e(h['story_link'])}</a></div></div></section>
<section class="sec tint"><div class="wrap"><h2>{e(h['guests_title'])}</h2><div class="rf-quotes">{quotes}</div>
  <p class="rf-meta">{e(x.c['review']['home_text'])} <a class="text-link" href="{x.url('review')}">{e(x.c['review']['home_button'])}</a></p></div></section>
<section class="sec"><div class="wrap rf-aside"><div><h2>{e(k['gd_title'])}</h2><p>{e(k['gd_text'])}</p></div><ul class="rf-links-list">{guide_}</ul></div></section>
<section class="sec tint" id="questions"><div class="wrap rf-cols even"><div><h2>{e(k['bk_title'])}</h2>{il_steps(x.c['book']['steps'])}<a class="btn btn-primary" href="{x.url('book')}">{e(x.c['reserve_long'])}</a></div><div class="rf-faq">{il_faq(x)}</div></div></section>
{il_cta(x)}"""

def gd_cards(x, cards):
    out = []
    for i, c in enumerate(cards):
        extra = ""
        if c.get("place"):
            extra += f'<a class="gd-place" href="{c["place"][1]}" target="_blank" rel="noopener" dir="ltr">{ilic("pin", "il-ic sm")}<span>{e(c["place"][0])}</span></a>'
        if c.get("phone"):
            extra += tel(*c["phone"])
        out.append(f'<article class="gd-card reveal" style="--d:{i % 3}" data-spot><span class="gd-card-ic">{ilic(c["icon"])}</span><h3>{e(c["title"])}</h3><p>{e(c["text"])}</p>{"<div class=gd-links>" + extra + "</div>" if extra else ""}</article>')
    return f'<div class="gd-cards">{"".join(out)}</div>'

def gd_phrases(rows):
    return '<div class="gd-phrases">' + "".join(f'<div class="gd-phrase reveal" style="--d:{i % 3}"><b lang="es" dir="ltr">{e(es)}</b><span class="gd-say">{e(say)}</span><span class="gd-mean">{e(mean)}</span></div>' for i, (es, say, mean) in enumerate(rows)) + '</div>'

def gd_chapter(x, i, ch):
    g = ILG.G
    body = []
    if ch.get("feature"):
        f = ch["feature"]
        steps = "".join(f"<li>{e(s)}</li>" for s in f["steps"])
        body.append(f"""<div class="gd-feature reveal"><div class="gd-feature-in">
  <div><span class="il-badge">{e(f['badge'])}</span><h3>{e(f['title'])}</h3><p class="lead">{e(f['text'])}</p>
  <a class="btn btn-primary" href="{f['url']}" target="_blank" rel="noopener">{e(f['button'])} {ilic('ext', 'il-ic sm')}</a></div>
  <div><ol class="gd-steps">{steps}</ol><p class="gd-note">{e(f['note'])}</p></div>
</div></div>""")
    if ch.get("sos"):
        tiles = "".join(f'<a class="gd-sos reveal" style="--d:{k}" href="tel:{n}"><b dir="ltr">{e(num)}</b><span>{e(lbl)}</span><small>{e(sub)}</small></a>' for k, (num, lbl, sub, n) in enumerate(ch["sos"]))
        body.append(f'<div class="gd-sos-row">{tiles}</div>')
        ins = ch["insurance"]
        body.append(f'<div class="gd-callout reveal">{ilic("shield", "il-ic lg")}<div><h3>{e(ins["title"])}</h3><p>{e(ins["text"])}</p></div></div>')
    if ch.get("daniel"):
        d = ch["daniel"]
        body.append(f"""<div class="gd-daniel reveal" data-spot><span class="gd-daniel-ring" aria-hidden="true">{ilic("call", "il-ic lg")}</span>
  <div><p class="il-tag">{e(d['tag'])}</p><h3>{e(d['title'])}</h3><p>{e(d['text'])}</p><p class="gd-daniel-sign">{e(d['sign'])}</p>
  <a class="gd-daniel-num" href="tel:{d['number'][1]}" dir="ltr">{e(d['number'][0])}</a>
  <div class="btn-row"><a class="btn btn-primary" href="tel:{d['number'][1]}">{ilic("call", "il-ic sm")} {e(d['call'])}</a>
  <a class="btn btn-ghost" href="{wa_link(d['number'][1])}" target="_blank" rel="noopener">{WA_ICON} {e(d['wa'])}</a></div></div></div>""")
    if ch.get("cards"):
        body.append(gd_cards(x, ch["cards"]))
    if ch["id"] == "money" and IL:
        _m = il_money.MN[x.c["lang"]]
        body.append(f'<a class="gd-places-link reveal" href="{x.url("money")}">{ilic("money")}<span><b>{e(_m["nav"])}</b><small>{e(_m["h1"])}</small></span>{ARROW}</a>')
    if ch.get("apps"):
        a = ch["apps"]
        items = "".join(f"""<article class="gd-app reveal" style="--d:{k % 3}" data-spot><div class="gd-app-head"><span class="gd-app-logo" dir="ltr">{e(it['name'][0])}</span><div><h4 dir="ltr">{e(it['name'])}</h4><span class="gd-app-tag">{e(it['tag'])}</span></div></div>
  <p>{e(it['what'])}</p><ol class="gd-app-how">{''.join(f"<li>{e(h)}</li>" for h in it['how'])}</ol></article>""" for k, it in enumerate(a["items"]))
        tips = "".join(f"<li>{e(tp)}</li>" for tp in a["tips"])
        body.append(f"""<div class="gd-block"><h3 class="gd-sub">{e(a['title'])}</h3><p class="gd-sub-text">{e(a['text'])}</p><div class="gd-apps">{items}</div>
  <div class="gd-mini gd-app-tips reveal">{ilic("shield", "il-ic")}<div><h4>{e(a['tips_title'])}</h4><ul>{tips}</ul></div></div></div>""")
    if ch.get("contacts"):
        rows = "".join(f'<div class="gd-contact reveal"><div><h3>{e(n)}</h3><p>{e(d)}</p></div><div class="gd-actions">{tel(disp, num)}{f"<a class=gd-wa href={wa_link(num)} target=_blank rel=noopener>{WA_ICON}<span>{e(g[chr(119)+chr(97)])}</span></a>" if is_wa else ""}{copybtn(disp)}</div></div>' for n, d, disp, num, is_wa in ch["contacts"])
        body.append(f'<div class="gd-contact-list">{rows}</div>')
    if ch.get("dress"):
        d = ch["dress"]
        yes = "".join(f"<li>{e(v)}</li>" for v in d["yes"]); no = "".join(f"<li>{e(v)}</li>" for v in d["no"])
        body.append(f"""<div class="gd-dress reveal" id="{d['id']}"><div class="gd-dress-head">{ilic('moon', 'il-ic lg')}<div><h3>{e(d['title'])}</h3><p>{e(d['text'])}</p></div></div>
  <div class="gd-dress-cols"><ul class="gd-yes">{yes}</ul><ul class="gd-no">{no}</ul></div><p class="gd-note">{e(d['note'])}</p></div>""")
    if ch.get("hospitals"):
        hs = "".join(f'<div class="gd-place-row reveal"><div><h4 dir="ltr">{e(n)}</h4><p>{e(he)} · <span dir="ltr">{e(addr)}</span></p></div><div class="gd-actions"><a class="gd-map" href="{ILG.maps(n + " " + addr + " Buenos Aires")}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(g["map"])}</span></a>{tel(disp, num) if num else ""}</div></div>' for n, he, addr, disp, num in ch["hospitals"])
        body.append(f'<div class="gd-block"><h3 class="gd-sub">{e(ch["hospitals_title"])}</h3>{hs}</div>')
        ds = "".join(f'<div class="gd-place-row reveal"><div><h4 dir="ltr">{e(n)}</h4><p dir="auto">{e(addr)}</p></div><div class="gd-actions"><a class="gd-map" href="{ILG.maps(n + " Buenos Aires")}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(g["map"])}</span></a>{tel(disp, num) if num else ""}</div></div>' for n, addr, disp, num in ch["dental"])
        ph = ch["pharmacy"]
        body.append(f'<div class="gd-block"><h3 class="gd-sub">{e(ch["dental_title"])}</h3><p class="gd-sub-text">{e(ch["dental_text"])}</p>{ds}</div>')
        body.append(f'<div class="gd-mini reveal">{ilic("health", "il-ic")}<div><h4>{e(ph["title"])}</h4><p>{e(ph["text"])}</p></div></div>')
        em = ch["embassy"]
        lines = "".join(f'<div class="gd-emb-line"><span>{e(l)}</span><div class="gd-actions">{tel(disp, num)}{copybtn(disp)}</div></div>' for l, disp, num in em["lines"])
        body.append(f"""<div class="gd-embassy reveal"><div class="gd-emb-head">{ilic('pin', 'il-ic lg')}<div><h3>{e(em['title'])}</h3><a class="gd-place" href="{em['address'][1]}" target="_blank" rel="noopener">{e(em['address'][0])}</a></div></div>
  {lines}<div class="gd-emb-line"><span>{e(g["email_label"])}</span><div class="gd-actions"><a class="gd-tel" href="mailto:{em['email']}" dir="ltr">{e(em['email'])}</a>{copybtn(em['email'])}</div></div><p class="gd-note">{e(em['note'])}</p></div>""")
        if ch.get("chabad"):
            cb = ch["chabad"]
            body.append(f"""<div class="gd-chabad reveal">{ilic("candles", "il-ic lg")}<div><h3>{e(cb['title'])}</h3><p>{e(cb['text'])}</p>
  <div class="gd-actions"><span class="gd-chabad-main" dir="auto">{e(cb['main'][0])}</span>{tel(cb['main'][1], cb['main'][2])}<a class="gd-map" href="{cb['find'][1]}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(cb['find'][0])}</span></a></div></div></div>""")
        body.append(f'<div class="gd-block"><h3 class="gd-sub">{e(ch["phrases_title"])}</h3>{gd_phrases(ch["phrases"])}</div>')
    if ch.get("memory"):
        m = ch["memory"]
        items = "".join(f'<a class="gd-memory-item reveal" href="{u}" target="_blank" rel="noopener"><span class="gd-flame" aria-hidden="true"></span><div><h4>{e(t)}</h4><p{HEB_DIR(d, x.c["lang"]) or " dir=\"auto\""}>{e(d)}</p></div></a>' for t, d, u in m["items"])
        body.append(f'<div class="gd-block"><h3 class="gd-sub">{e(m["title"])}</h3><div class="gd-memory">{items}</div></div>')
    if ch.get("barber"):
        b = ch["barber"]
        chips = "".join(f"<li>{e(s)}</li>" for s in b["services"])
        body.append(f"""<div class="gd-barber reveal" data-spot><div class="gd-pole" aria-hidden="true"><span></span></div>
  <div><p class="il-tag">{e(b['where'])}</p><h3 dir="ltr">{e(b['name'])}</h3><p>{e(b['text'])}</p><ul class="gd-chips">{chips}</ul>
  <div class="btn-row"><a class="btn btn-primary" href="{b['site']}" target="_blank" rel="noopener">{e(g['site'])} {ilic('ext', 'il-ic sm')}</a>
  <a class="btn btn-ghost" href="https://wa.me/{b['wa'][1]}" target="_blank" rel="noopener">{WA_ICON} <span dir="ltr">{e(b['wa'][0])}</span></a>
  <a class="btn btn-ghost" href="https://instagram.com/{b['ig']}" target="_blank" rel="noopener">{ilic('ig', 'il-ic sm')} <span dir="ltr">@{e(b['ig'])}</span></a>
  <a class="btn btn-ghost" href="{b['map']}" target="_blank" rel="noopener">{ilic('pin', 'il-ic sm')} {e(g['map'])}</a></div></div></div>""")
    if ch.get("rules"):
        rs = "".join(f'<div class="gd-rule reveal"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in ch["rules"])
        body.append(f'<div class="gd-rules">{rs}</div>')
        body.append(gd_phrases(ch["phrases"]))
    if ch.get("sos_link"):
        a, b = ch["sos_link"]
        body.append(f'<a class="gd-places-link gd-sos-link reveal" href="{x.url("sos")}">{ilic("siren")}<span><b>{e(a)}</b><small>{e(b)}</small></span>{ARROW}</a>')
    if ch.get("link"):
        body.append(f'<p class="reveal"><a class="text-link" href="{x.url(ch["link"][1])}">{e(ch["link"][0])} {ARROW}</a></p>')
    if ch["id"] in ("food", "kosher"):
        t = ILG.PL; key = "kosher" if ch["id"] == "kosher" else ""
        label = f'{t["teaser"]["button"]}: {t["cats"]["kosher"]}' if key else t["teaser"]["button"]
        body.append(f'<a class="gd-places-link reveal" href="{x.url("places")}{"#" + key if key else ""}">{ilic("pin")}<span><b>{e(t["nav"])}</b><small>{e(label)}</small></span>{ARROW}</a>')
        if ch["id"] == "food":
            n = ILG.NI
            body.append(f'<a class="gd-places-link reveal" href="{x.url("nights")}">{ilic("moon")}<span><b>{e(n["nav"])}</b><small>{e(n["h1"])}</small></span>{ARROW}</a>')
    return f"""<section class="gd-ch" id="{ch['id']}"><div class="wrap">
  <header class="gd-head reveal"><span class="gd-num">{i + 1:02d}</span><span class="gd-head-ic">{ilic(ch['icon'])}</span><div><h2>{e(ch['title'])}</h2><p class="lead">{e(ch['intro'])}</p></div></header>
  {''.join(body)}
</div></section>"""

def wa_link(number):
    return "https://wa.me/" + number.lstrip("+")

def guide(x):
    g = ILG.G
    chips = "".join(f'<a class="gd-chip" href="#{ch["id"]}" data-target="{ch["id"]}">{ilic(ch["icon"], "il-ic sm")}<span>{e(ch["nav"])}</span></a>' for ch in ILG.C)
    chapters = "".join(gd_chapter(x, i, ch) for i, ch in enumerate(ILG.C))
    return f"""
<section class="il-hero il-hero-short"><div class="il-hero-bg">{il_flight()}</div><div class="wrap narrow">
  <p class="eyebrow reveal">{e(g['eyebrow'])}</p><h1 data-words>{e(g['h1'])}</h1><p class="lead reveal">{e(g['lead'])}</p><p class="gd-checked reveal">{e(g['checked'])}</p>
</div></section>
<nav class="gd-nav" aria-label="{e(g['jump'])}"><div class="wrap gd-nav-in">{chips}</div></nav>
{chapters}
{cta(x)}"""

# ---------------- Israeli site: where to eat, welcome block ----------------
if IL or XP:
    import il_places_data
    PAGE_PATHS["places"] = "places/"
PL_CAT_ICON = {"kosher": "candles", "israeli": "bread", "local": "food", "italian": "food", "world": "map", "casual": "food", "cafe": "mate", "bars": "moon", "far": "car",
               "top": "crown", "fine": "glass"}
PL_CAT_ORDER = ["kosher", "israeli", "local", "italian", "world", "casual", "cafe", "bars", "far"]
if XP:   # international site: no kosher places; the most recommended restaurants (Michelin, 50 Best) first
    import places_intl
    PL_CAT_ORDER = ["top", "fine", "local", "italian", "world", "israeli", "casual", "cafe", "bars", "far"]

def pl_list():
    """The places shown on this site's Where to eat page."""
    if not XP:
        return il_places_data.PLACES
    P = []
    for p in il_places_data.PLACES:
        if set(p["cats"]) & places_intl.REMOVE_CATS or p["name"] in places_intl.REMOVE_NAMES:
            continue
        extra = places_intl.EXTRA_TAGS.get(p["name"])
        if extra:
            p = dict(p, tags=p["tags"] + extra, cats=p["cats"] + ["top"])
        P.append(p)
    P += [dict(p, maps=ILG.maps(f'{p["name"]} {p["addr"]} Buenos Aires')) for p in places_intl.ADD]
    def rank(p):
        r = [places_intl.RANK.index(k) for k in p["tags"] if k in places_intl.RANK]
        return min(r) if r else len(places_intl.RANK)
    return sorted(P, key=rank)   # stable: within a rank, the original order stays

PL_HIGH_TAGS = {"star1", "star2", "fifty", "michelin", "luxury"}
def pl_high(p):
    """A high-end restaurant: Michelin stars or selection, 50 Best, upscale, or a tasting-menu place."""
    return bool(PL_HIGH_TAGS & set(p["tags"])) or "fine" in p["cats"]

def pl_card(x, p):
    t = ILG.PL
    lang = x.c["lang"]
    cat = p["cats"][0]
    catlabel = t["cats"][cat] + (f' · {t["subs"][p["sub"]]}' if p.get("sub") else "")
    if XP and "desc" in p:
        desc = xp_text(lang, p["desc"][lang])
    elif XP:
        if lang == "en":
            desc = places_i18n.EN_OVERRIDE.get(p["name"], p["en"])
        elif lang in ("pt", "zh"):
            desc = places_more.T[p["name"]][("pt", "zh").index(lang)]
        else:
            desc = xp_text(lang, places_i18n.T[p["name"]][("es", "fr", "ru").index(lang)])
    else:
        desc = p["en"] if lang == "en" else p["he"]
    tcls = {"star1": "pl-t-star", "star2": "pl-t-star", "fifty": "pl-t-fifty", "bib": "pl-t-bib", "michelin": "pl-t-michelin"}
    tags = "".join(f'<li class="{tcls[k]}">{e(t["tags"][k])}</li>' if k in tcls else f"<li>{e(t['tags'][k])}</li>" for k in p["tags"])
    acts = f'<a class="pl-btn pl-go" href="{e(p["maps"])}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(t["nav_btn"])}</span></a>'
    if pl_high(p):   # high-end tables: guests book them through Daniel
        acts = (f'<a class="pl-btn pl-daniel" href="{e(wa(t["dn_card_msg"].replace("{name}", p["name"])))}" target="_blank" rel="noopener">'
                f'{WA_ICON}<span>{e(t["dn_card"])}</span></a>') + acts
    if p.get("book"):
        kind, u = p["book"]
        label = {"wa": t["wa"], "ig": t["ig"]}.get(kind, t["book_btn"])
        icon = WA_ICON if kind == "wa" else ilic("ig" if kind == "ig" else "ext", "il-ic sm")
        acts += f'<a class="pl-btn" href="{e(u)}" target="_blank" rel="noopener">{icon}<span>{e(label)}</span></a>'
    if p.get("phone"):
        num = "+" + "".join(ch for ch in p["phone"] if ch.isdigit())
        acts += f'<a class="pl-btn" href="tel:{num}">{ilic("call", "il-ic sm")}<span dir="ltr">{e(p["phone"])}</span></a>'
        if num.startswith("+549"):
            acts += f'<a class="pl-btn pl-wa" href="https://wa.me/{num[1:]}" target="_blank" rel="noopener" aria-label="{e(t["wa"])} {e(p["name"])}">{WA_ICON}</a>'
    cert = f'<p class="pl-cert">{ilic("shield", "il-ic sm")}<span>{e(t["cert"])}: <bdi{HEB_DIR(p["cert"], lang)}>{e(p["cert"])}</bdi></span></p>' if p.get("cert") else ""
    hood = t["hoods"][p["hood"]]
    q = " ".join([p["name"], p["addr"], desc, hood, catlabel] + ([p["desc"]["en"] if "desc" in p else p["en"]] if XP and lang != "en" else []) + [t["tags"][k] for k in p["tags"]] + ([p["cert"]] if p.get("cert") else []))
    return (f'<article class="pl-card" data-cats="{" ".join(p["cats"])}" data-sub="{p.get("sub") or ""}" data-hood="{p["hood"]}" data-q="{e(q.lower())}">'
            f'<div class="pl-top"><span class="pl-cat pl-c-{cat}">{e(catlabel)}</span><span class="pl-where">{ilic("pin", "il-ic sm")}{e(hood)}</span></div>'
            f'<h3 dir="ltr">{e(p["name"])}</h3><p class="pl-desc">{e(desc)}</p>{"<ul class=pl-tags>" + tags + "</ul>" if tags else ""}{cert}'
            f'<p class="pl-addr" dir="ltr">{e(p["addr"])}</p><div class="pl-actions">{acts}</div></article>')

def places(x):
    t = ILG.PL
    P = pl_list()
    counts = {c: sum(1 for p in P if c in p["cats"]) for c in PL_CAT_ORDER}
    hoods = sorted({p["hood"] for p in P}, key=lambda h: list(t["hoods"]).index(h))
    if XP:
        nums = [len(P), counts["top"], sum(1 for p in P if {"star1", "star2"} & set(p["tags"])), len([h for h in hoods if h != "far"])]
    else:
        nums = [len(P), counts["kosher"], counts["israeli"], len([h for h in hoods if h != "far"])]
    stats = "".join(f'<li><b data-count="{n}" dir="ltr">{n}</b><span>{e(l)}</span></li>' for n, l in zip(nums, t["stats"]))
    before = "".join(f'<div class="pl-tip reveal" style="--d:{i % 3}"><span class="gd-card-ic">{ilic(ic)}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></div>' for i, (ic, a, b) in enumerate(t["before"]))
    chips = f'<button class="pl-chip on" type="button" data-cat="all">{e(t["all"])} <i>{len(P)}</i></button>' + "".join(
        f'<button class="pl-chip" type="button" data-cat="{c}">{ilic(PL_CAT_ICON[c], "il-ic sm")}{e(t["cats"][c])} <i>{counts[c]}</i></button>' for c in PL_CAT_ORDER)
    subs = f'<button class="pl-sub on" type="button" data-sub="all">{e(t["all"])}</button>' + "".join(
        f'<button class="pl-sub" type="button" data-sub="{s}">{e(l)} <i>{sum(1 for p in P if p.get("sub") == s)}</i></button>' for s, l in t["subs"].items())
    hood_opts = f'<option value="all">{e(t["hood_all"])}</option>' + "".join(f'<option value="{h}">{e(t["hoods"][h])}</option>' for h in hoods)
    cards = "".join(pl_card(x, p) for p in P)
    more = f'<p class="pl-more-row"><button type="button" class="btn btn-ghost pl-more" data-step="24">{e(il_copy.T[x.c["lang"]]["more_places"])}</button></p>' if IL else ""
    if IL:
        top = f"""
<section class="hero short"><div class="wrap"><h1>{e(t['h1'])}</h1><p class="lead">{e(t['lead'])}</p>
  <details class="rf-details"><summary>{e(t['before_title'])}</summary><div class="pl-tips">{before}</div></details></div></section>"""
    else:
        top = f"""
<section class="il-hero il-hero-short"><div class="il-hero-bg">{il_flight()}</div><div class="wrap">
  <p class="eyebrow reveal">{ilic('food', 'il-ic sm')} {e(t['eyebrow'])}</p><h1 data-words>{e(t['h1'])}</h1><p class="lead reveal">{e(t['lead'])}</p>
  <ul class="il-stats reveal">{stats}</ul>
  <div class="pl-dn-box reveal"><div><h2>{e(t['dn_title'])}</h2><p>{e(t['dn_text'])}</p></div>
    <a class="btn btn-primary" href="{wa(t['dn_msg'])}" target="_blank" rel="noopener">{WA_ICON} {e(t['dn_btn'])}</a></div>
</div></section>
<section class="sec pl-before"><div class="wrap">
  <h2 class="gd-sub reveal">{e(t['before_title'])}</h2>
  <div class="pl-tips">{before}</div>
</div></section>"""
    return f"""{top}
<section class="pl-section" id="list">
  <div class="pl-bar"><div class="wrap">
    <div class="pl-chips" role="group">{chips}</div>
    <div class="pl-subs" role="group" hidden>{subs}</div>
    <div class="pl-row">
      <label class="pl-search">{ilic('map', 'il-ic sm')}<input type="search" placeholder="{e(t['search'])}" aria-label="{e(t['search'])}"></label>
      <select class="pl-hood" aria-label="{e(t['hood_all'])}">{hood_opts}</select>
      <span class="pl-count" aria-live="polite" data-fmt="{e(t['count'])}">{e(t['count'].replace('{n}', str(len(P))))}</span>
    </div>
  </div></div>
  <div class="wrap">
    {"" if XP else f'<p class="pl-note" data-for="kosher" hidden>{ilic("shield", "il-ic sm")} {e(t["kosher_note"])}</p>'}
    {f'<p class="pl-note" data-for="top" hidden>{ilic("crown", "il-ic sm")} {e(t["top_note"])}</p>' if XP else f'<p class="pl-note" data-for="israeli" hidden>{ilic("alert", "il-ic sm")} {e(t["israeli_note"])}</p>'}
    <div class="pl-grid">{cards}</div>{more}
    <p class="pl-none" hidden>{e(t['none'])}</p>
    <div class="pl-foot">
      <a class="btn btn-ghost" href="{wa(t['ask'])}" target="_blank" rel="noopener">{WA_ICON} {e(t['ask'])}</a>
      <p class="pl-credit">{e(t['credit'])} {" · ".join(f'<a href="{u}" target="_blank" rel="noopener" dir="ltr">{e(l)}</a>' for l, u in t["credit_links"]) if "credit_links" in t else f'<a href="{t["credit_url"]}" target="_blank" rel="noopener" dir="ltr">losportenosisrael.com</a>'}</p>
    </div>
  </div>
</section>
{cta(x)}"""

def il_places_teaser(x):
    t = ILG.PL; tt = t["teaser"]
    P = il_places_data.PLACES
    tiles = "".join(f'<a class="pl-tile reveal" style="--d:{i % 4}" href="{x.url("places")}#{c}" data-spot><span class="il-chip-ic">{ilic(PL_CAT_ICON[c])}</span><b>{e(t["cats"][c])}</b><i dir="ltr">{sum(1 for p in P if c in p["cats"])}</i></a>' for i, c in enumerate(PL_CAT_ORDER[:8]))
    return f"""<section class="sec pl-teaser"><div class="wrap pl-teaser-grid">
  <div class="reveal"><p class="eyebrow">{e(tt['eyebrow'])}</p><h2>{e(tt['title'])}</h2><p class="lead">{e(tt['text'])}</p>
  <div class="btn-row"><a class="btn btn-primary" href="{x.url('places')}">{e(tt['button'])} {ARROW}</a></div></div>
  <div class="pl-tiles">{tiles}</div>
</div></section>"""

def il_welcome(x):
    w = ILG.IL_WELCOME
    pills = "".join(f'<a class="il-pillar reveal" style="--d:{i}" href="{x.url(k)}{h}" data-spot><span class="il-chip-ic">{ilic(ic)}</span><b>{e(a)}</b><span>{e(b)}</span></a>' for i, (ic, a, b, k, h) in enumerate(w["pillars"]))
    return f"""<section class="sec il-welcome"><div class="wrap">
  <div class="il-welcome-card reveal">
    <div class="il-welcome-mark" aria-hidden="true">“</div>
    <div><p class="eyebrow">{e(w['eyebrow'])}</p><h2>{e(w['title'])}</h2><p class="lead">{e(w['text'])}</p>
    <p class="il-sign"><b>{e(w['sign'])}</b><span>{e(w['role'])}</span></p></div>
  </div>
  <div class="il-pillars">{pills}</div>
</div></section>"""


# ---------------- Israeli site: what's open every night (/nights/) ----------------
NI_KIND_ORDER = ["day", "club", "bar", "tango"]
NI_KIND_ICON = {"club": "music", "bar": "glass", "tango": "music", "day": "sun"}

def ni_week(t):
    return ["sun", "mon", "tue", "wed", "thu", "fri", "sat"] if t["start"] == "ראשון" else il_nights_data.DAYS

def ni_hours(t, h):
    if not h:
        return t["daytime"]
    return h if "–" in h else t["from"] + h + t.get("from_after", "")

def ni_hours_html(t, h):
    """Hours as HTML: the time stays left-to-right, a 'from' word stays in the page's own direction."""
    if not h:
        return e(t["daytime"])
    if "–" in h:
        return f'<span dir="ltr">{e(h)}</span>'
    return f'{e(t["from"])}<span dir="ltr">{e(h)}</span>{e(t.get("from_after", ""))}'

def ni_card(x, t, v, day, lang):
    kind_label, desc = (xp_text(lang, nights_i18n.T[v["key"]][lang]) if XP and lang != "en" else v[lang])
    badge = f'<span class="ni-dan" title="{e(t["daniel_legend"])}">{ilic("crown", "il-ic sm")}{e(t["daniel_badge"])}</span>' if v.get("daniel") else ""
    return (f'<article class="ni-card ni-k-{v["kind"]}" data-kind="{v["kind"]}">'
            f'<div class="ni-top"><span class="ni-kind">{ilic(NI_KIND_ICON[v["kind"]], "il-ic sm")}{e(kind_label)}</span>{badge}</div>'
            f'<h3 dir="ltr">{e(v["name"])}</h3>'
            f'<p class="ni-hours">{ilic("clock", "il-ic sm")}<span>{ni_hours_html(t, v["days"][day])}</span></p>'
            f'<p class="ni-desc">{e(desc)}</p>'
            f'<div class="ni-foot"><span class="ni-area">{ilic("pin", "il-ic sm")}<span>{e(t["areas"][v["area"]])} · <bdi>{e(v["addr"])}</bdi></span></span>'
            f'<a class="ni-map" href="{ILG.maps(v["q"])}" target="_blank" rel="noopener">{e(t["map"])} {ilic("ext", "il-ic sm")}</a></div></article>')

def ni_day_venues(day):
    vs = [v for v in il_nights_data.V if day in v["days"]]
    return sorted(vs, key=lambda v: (NI_KIND_ORDER.index(v["kind"]), not v.get("daniel"), v["name"]))

def ni_daniel_block(x, w):
    return f"""<section class="sec ni-daniel-sec"><div class="wrap">
  <div class="ni-daniel reveal" data-spot>
    <div><p class="eyebrow">{e(w['eyebrow'])}</p><h2>{e(w['title'])}</h2><p class="lead">{e(w['text'])}</p></div>
    <div class="btn-row"><a class="btn btn-primary" href="{wa(w['wa'])}" target="_blank" rel="noopener">{WA_ICON} {e(w['ask'])}</a>
    {"" if "crawl" not in w else f'<a class="btn btn-glass" href="{x.url("experiences")}#crawl-route">{ilic("walk", "il-ic sm")} {e(w["crawl"])}</a>'}
    {"" if "club" not in w else f'<a class="btn btn-glass" href="{x.url("home")}#nights">{ilic("moon", "il-ic sm")} {e(w["club"])}</a>'}</div>
  </div>
</div></section>"""

def il_nights_offer(x):
    t = ILG.IL_EXTRAS; r = t["route"]; k = il_copy.T[x.c["lang"]]; crawl, club = t["nights"]
    import urllib.parse as up
    pts = [st["name"] + " " + st["addr"] + " Buenos Aires" for st in r["stops"]]
    full = "https://www.google.com/maps/dir/?api=1&travelmode=walking&origin=" + up.quote(pts[0]) + "&destination=" + up.quote(pts[-1]) + "&waypoints=" + up.quote("|".join(pts[1:-1]))
    def off(n, extra=""):
        return f'<article><h3>{e(n["title"])}</h3><p>{e(n["text"])}</p>{il_ticks(n["points"])}<p class="rf-links"><a class="text-link" href="{wa(n["wa"])}" target="_blank" rel="noopener">{e(t["ask"])}</a>{extra}</p></article>'
    stops = "".join(f'<li><b dir="ltr">{e(st["name"])}</b><span>{e(st["style"])}. {e(st["text"])}</span><a class="rf-addr" href="{ILG.maps(st["name"] + " " + st["addr"] + " Buenos Aires")}" target="_blank" rel="noopener" dir="ltr">{e(st["addr"])}</a></li>' for st in r["stops"])
    dress = f'<a class="text-link" href="{x.url("guide")}#dress">{e(club["dress"])}</a>'
    return f"""<section class="sec tint" id="with-daniel"><div class="wrap"><h2>{e(k['ni_offer'])}</h2><div class="rf-two text">{off(crawl)}{off(club, dress)}</div><p class="rf-meta">{e(t['note'])} {e(t['age'])}.</p></div></section>
<section class="sec" id="crawl-route"><div class="wrap rf-aside"><div><h2>{e(r['title'])}</h2><p>{e(r['text'])}</p><p class="rf-meta">{e(r['note'])}</p><a class="text-link" href="{e(full)}" target="_blank" rel="noopener">{e(ILG.G["route_map"])}</a></div><ol class="rf-steps long">{stops}<li><b>{e(r['finale']['title'])}</b><span>{e(r['finale']['text'])}</span></li></ol></div></section>"""

def nights(x):
    t = ILG.NI; lang = x.c["lang"]; w = t["with_daniel"]
    ni_more = f'<button type="button" class="btn btn-ghost ni-more" hidden>{e(il_copy.T[lang]["more_places"])}</button>' if IL else ""
    cols = []
    for d in ni_week(t):
        vs = ni_day_venues(d)
        extra = ""
        if d == "fri" and "shabbat" in t:
            sh = t["shabbat"]
            extra = (f'<a class="ni-card ni-shabbat" data-kind="day" href="{x.url("home")}#shabbat"><div class="ni-top"><span class="ni-kind">{ilic("candles", "il-ic sm")}{e(sh["title"])}</span></div>'
                     f'<p class="ni-desc">{e(sh["text"])}</p><span class="text-link">{e(sh["link"])} {ARROW}</span></a>')
        note = ""
        if d == "sat" and "motzash" in t:
            note = f'<p class="ni-note">{ilic("candles", "il-ic sm")}<span>{e(t["motzash"])}</span></p>'
        if d == "sun":
            note = f'<p class="ni-note">{ilic("moon", "il-ic sm")}<span>{e(t["sunday_note"])}</span></p>'
        cards = "".join(ni_card(x, t, v, d, lang) for v in vs)
        cols.append(f'<section class="ni-col" data-day="{d}" aria-label="{e(t["days_long"][d])}">'
                    f'<header class="ni-col-head"><h2>{e(t["days_long"][d])}</h2><span class="ni-tonight" hidden>{e(t["tonight"])}</span><span class="ni-n" dir="ltr">{len(vs)}</span></header>'
                    f'{note}{extra}{cards}{ni_more}<p class="ni-empty" hidden>{e(t["empty"])}</p></section>')
    tabs = "".join(f'<button class="ni-tab" type="button" data-day="{d}"><b>{e(t["days"][d])}</b><i>{e(t["tonight"])}</i></button>' for d in ni_week(t))
    kinds = "".join(f'<button class="pl-chip{" on" if k == "all" else ""}" type="button" data-kind="{k}">{"" if k == "all" else ilic(NI_KIND_ICON[k], "il-ic sm")}{e(l)}</button>' for k, l in t["kinds"].items())
    tips = "".join(f'<div class="pl-tip reveal" style="--d:{i % 3}"><span class="gd-card-ic">{ilic(ic)}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></div>' for i, (ic, a, b) in enumerate(t["tips"]))
    return f"""
<section class="il-hero il-hero-short"><div class="il-hero-bg">{il_flight()}</div><div class="wrap narrow">
  <p class="eyebrow reveal">{ilic('moon', 'il-ic sm')} {e(t['eyebrow'])}</p><h1 data-words>{e(t['h1'])}</h1><p class="lead reveal">{e(t['lead'])}</p>
  <p class="gd-checked reveal">{e(t['checked'])}</p>
</div></section>
<section class="ni-section" id="week">
  <div class="ni-bar"><div class="wrap">
    <div class="ni-tabs" role="group" aria-label="{e(t['eyebrow'])}">{tabs}</div>
    <div class="ni-filters"><div class="pl-chips" role="group">{kinds}</div>
    <p class="ni-legend"><span class="ni-dan">{ilic("crown", "il-ic sm")}{e(t["daniel_badge"])}</span><span>{e(t["daniel_legend"])}</span></p></div>
  </div></div>
  <div class="ni-board-wrap">
    <button class="ni-arrow ni-prev" type="button" aria-label="{e(t['prev'])}">{ARROW}</button>
    <div class="ni-board" tabindex="0">{''.join(cols)}</div>
    <button class="ni-arrow ni-next" type="button" aria-label="{e(t['next'])}">{ARROW}</button>
  </div>
</section>
{il_nights_offer(x) if IL else ni_daniel_block(x, w)}
<section class="sec pl-before"><div class="wrap">
  <h2 class="gd-sub reveal">{e(t['tips_title'])}</h2>
  <div class="pl-tips">{tips}</div>
  <p class="reveal ni-links">{"".join(f'<a class="text-link" href="{x.url(k)}{h}">{e(l)} {ARROW}</a>' for l, k, h in t["links"]) if "links" in t else f'<a class="text-link" href="{x.url("guide")}#dress">{e(t["dress_link"])} {ARROW}</a><a class="text-link" href="{x.url("guide")}#moving">{e(t["apps_link"])} {ARROW}</a>'}</p>
</div></section>
{cta(x)}"""

def nights_teaser(x):
    t = ILG.NI; tt = t["teaser"]
    groups = []
    for d in ni_week(t):
        vs = ni_day_venues(d)
        picks = [v for v in vs if v["kind"] == "club"][:3] + [v for v in vs if v["kind"] != "club"][:2]
        items = "".join(f'<li><span class="ni-kind">{ilic(NI_KIND_ICON[v["kind"]], "il-ic sm")}</span><b dir="ltr">{e(v["name"])}</b><span class="ni-h">{ni_hours_html(t, v["days"][d])}</span>{("<i class=ni-dan>" + ilic("crown", "il-ic sm") + "</i>") if v.get("daniel") else ""}</li>' for v in picks)
        groups.append(f'<div class="ni-tease-day" data-day="{d}" hidden><p class="ni-tease-name">{e(t["days_long"][d])}</p><ul>{items}</ul></div>')
    return f"""<section class="sec ni-teaser"><div class="wrap ni-teaser-grid">
  <div class="reveal"><p class="eyebrow">{e(tt['eyebrow'])}</p><h2>{e(tt['title'])}</h2><p class="lead">{e(tt['text'])}</p>
  <div class="btn-row"><a class="btn btn-primary" href="{x.url('nights')}">{e(tt['button'])} {ARROW}</a></div></div>
  <a class="ni-tease reveal" href="{x.url('nights')}" data-spot><span class="ni-tease-badge">{ilic('moon', 'il-ic sm')}<span>{e(t['tonight'])}</span></span>{''.join(groups)}</a>
</div></section>"""

# ---------------- Israeli site: emergency, health and help (/sos/) ----------------
def sos_page(x):
    s = ILG.SOS; g = ILG.G; sec = s["sections"]
    chips = "".join(f'<a class="gd-chip" href="#{k}" data-target="{k}"><span>{e(l)}</span></a>' for k, l in sec.items())
    tiles = "".join(f'<a class="gd-sos reveal" style="--d:{k}" href="tel:{n}"><b dir="ltr">{e(num)}</b><span>{e(lbl)}</span><small>{e(sub)}</small></a>' for k, (num, lbl, sub, n) in enumerate(s["sos"]))
    dn = s["daniel"]
    if "lines" in s["embassy"]:
        emb0 = s["embassy"]["lines"][0]
        tiles += f'<a class="gd-sos gd-sos-emb reveal" style="--d:3" href="tel:{emb0[2]}"><b dir="ltr">{e(emb0[1])}</b><span>{e(emb0[0])}</span></a>'
    else:
        tp = s["police"][0]
        tiles += f'<a class="gd-sos gd-sos-emb reveal" style="--d:3" href="tel:{tp[3]}"><b dir="ltr">{e(tp[2])}</b><span>{e(tp[0])}</span></a>'
    tiles += f'<a class="gd-sos gd-sos-dan reveal" style="--d:4" href="tel:{dn["number"][1]}"><b dir="ltr">{e(dn["number"][0])}</b><span>{e(dn["tile"])}</span></a>'
    if "hatzalah" in s:
        hzt = s["hatzalah"]["tile"]
        tiles += f'<a class="gd-sos gd-sos-emb gd-sos-hz reveal" style="--d:5" href="#hatzalah"><b>{e(hzt[0])}</b><span>{e(hzt[1])}</span></a>'
    daniel = f"""<div class="gd-daniel reveal" data-spot><span class="gd-daniel-ring" aria-hidden="true">{ilic("call", "il-ic lg")}</span>
  <div><p class="il-tag">{e(dn['tag'])}</p><h3>{e(dn['title'])}</h3><p>{e(dn['text'])}</p><p class="gd-daniel-sign">{e(dn['sign'])}</p>
  <a class="gd-daniel-num" href="tel:{dn['number'][1]}" dir="ltr">{e(dn['number'][0])}</a>
  <div class="btn-row"><a class="btn btn-primary" href="tel:{dn['number'][1]}">{ilic("call", "il-ic sm")} {e(dn['call'])}</a>
  <a class="btn btn-ghost" href="{wa_link(dn['number'][1])}" target="_blank" rel="noopener">{WA_ICON} {e(dn['wa'])}</a></div></div></div>"""
    wa_word = g["wa"]
    police = "".join(f'<div class="gd-contact reveal"><div><h3>{e(n)}</h3><p>{e(d)}</p></div><div class="gd-actions">{tel(disp, num)}'
                     + (f'<a class="gd-wa" href="{wa_link(num)}" target="_blank" rel="noopener">{WA_ICON}<span>{e(wa_word)}</span></a>' if is_wa else "")
                     + f'{copybtn(disp)}</div></div>' for n, d, disp, num, is_wa in s["police"])
    em = s["embassy"]
    if "lines" in em:
        lines = "".join(f'<div class="gd-emb-line"><span>{e(l)}</span><div class="gd-actions">{tel(disp, num)}{copybtn(disp)}</div></div>' for l, disp, num in em["lines"])
        embassy = f"""<div class="gd-embassy reveal"><div class="gd-emb-head">{ilic('pin', 'il-ic lg')}<div><h3>{e(em['title'])}</h3><a class="gd-place" href="{em['address'][1]}" target="_blank" rel="noopener">{e(em['address'][0])}</a></div></div>
  {lines}<div class="gd-emb-line"><span>{e(g["email_label"])}</span><div class="gd-actions"><a class="gd-tel" href="mailto:{em['email']}" dir="ltr">{e(em['email'])}</a>{copybtn(em['email'])}</div></div><p class="gd-note">{e(em['note'])}</p></div>"""
        cb = s["chabad"]
        chabad = f"""<div class="gd-chabad reveal">{ilic("candles", "il-ic lg")}<div><h3>{e(cb['title'])}</h3><p>{e(cb['text'])}</p>
  <div class="gd-actions"><span class="gd-chabad-main" dir="auto">{e(cb['main'][0])}</span>{tel(cb['main'][1], cb['main'][2])}<a class="gd-map" href="{cb['find'][1]}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(cb['find'][0])}</span></a></div></div></div>"""
    else:   # international site: link to the official list of embassies; no Chabad block
        embassy = f"""<div class="gd-embassy reveal"><div class="gd-emb-head">{ilic('pin', 'il-ic lg')}<div><h3>{e(em['title'])}</h3></div></div>
  <p class="gd-note">{e(em['text'])}</p>
  <div class="btn-row"><a class="btn btn-primary" href="{em['url']}" target="_blank" rel="noopener">{e(em['button'])} {ilic("ext", "il-ic sm")}</a></div></div>"""
        chabad = ""
    hatz = ""
    if "hatzalah" in s:      # Israeli site only
        hz = s["hatzalah"]
        hz_call = f'<a class="btn btn-primary" href="tel:{hz["phone"][1]}">{ilic("call", "il-ic sm")} {e(hz["call"])} <bdi dir="ltr">{e(hz["phone"][0])}</bdi></a>' if hz["phone"][1] else ""
        hz_bases = "".join(f'<div class="gd-place-row"><div><h4>{e(n)}</h4><p dir="ltr">{e(a)}</p></div><div class="gd-actions"><a class="gd-map" href="{u}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(g["map"])}</span></a></div></div>' for n, a, u in hz["bases"])
        hatz = f"""<div class="gd-chabad hz reveal"><div><p class="il-tag">{e(hz['tag'])}</p><p>{e(hz['text'])}</p><p class="hz-first"><b>{e(hz['first'])}</b></p>
  <p>{e(hz['app_text'])}</p><div class="btn-row">{"".join(f'<a class="btn btn-primary" href="{u}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in hz["apps"])}</div>
  <h4>{e(hz['when_title'])}</h4><ul class="hz-when">{"".join(f"<li>{e(w)}</li>" for w in hz["when"])}</ul>
  <h4>{e(hz['facts_title'])}</h4><ul class="hz-when">{"".join(f"<li>{e(w)}</li>" for w in hz["facts"])}</ul>
  <p style="margin:18px 0 0;font-size:1.35rem;font-weight:600"><bdi dir="ltr" style="white-space:nowrap">{e(hz['wa_show'])}</bdi></p>
  <div class="btn-row">{hz_call}<a class="btn btn-ghost" href="{wa_link(hz['wa'])}" target="_blank" rel="noopener">{WA_ICON} {e(hz['wa_label'])}</a>
  <a class="btn btn-ghost" href="{hz['site']}" target="_blank" rel="noopener">{e(hz['site_label'])} {ilic("ext", "il-ic sm")}</a></div>
  <p class="hz-note">{e(hz['wa_note'])}</p>
  <p class="hz-links"><a href="{hz['ig']}" target="_blank" rel="noopener">Instagram</a> · <a href="mailto:{hz['email']}" dir="ltr">{e(hz['email'])}</a></p></div></div>
  <div class="gd-block">{hz_bases}</div>"""
    m = s["magaly"]
    import urllib.parse as up
    mwa = f'https://wa.me/{m["wa"][1].lstrip("+")}?text={up.quote(m["wa_text"])}'
    magaly = f"""<div class="sos-magaly reveal" data-spot><span class="sos-tooth" aria-hidden="true">{ilic("tooth", "il-ic xl")}</span>
  <div><p class="il-tag">{e(m['tag'])}</p><h3>{e(m['title'])}</h3><p>{e(m['text'])}</p>
  <p class="sos-magaly-name" dir="ltr">{e(m['name'])}</p>
  <a class="gd-place" href="{m['addr'][1]}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")} {e(m['addr'][0])}</a>
  <div class="btn-row"><a class="btn btn-primary" href="{e(mwa)}" target="_blank" rel="noopener">{WA_ICON} {e(m['wa_label'])}</a>
  <a class="btn btn-ghost" href="tel:{m['phone'][1]}">{ilic("call", "il-ic sm")} {e(m['call_label'])}</a>
  <a class="btn btn-ghost" href="{m['site']}" target="_blank" rel="noopener">{e(m['site_label'])} {ilic("ext", "il-ic sm")}</a></div>
  <p class="sos-magaly-nums"><a href="https://wa.me/{m['wa'][1].lstrip('+')}" target="_blank" rel="noopener" dir="ltr">{WA_ICON} {e(m['wa'][0])}</a><a href="tel:{m['phone'][1]}" dir="ltr">{ilic("call", "il-ic sm")} {e(m['phone'][0])}</a></p></div></div>"""
    ds = "".join(f'<div class="gd-place-row reveal"><div><h4 dir="ltr">{e(n)}</h4><p dir="auto">{e(addr)}</p></div><div class="gd-actions"><a class="gd-map" href="{ILG.maps(n + " Buenos Aires")}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(g["map"])}</span></a>{tel(disp, num) if num else ""}</div></div>' for n, addr, disp, num in s["dental"])
    hs = "".join(f'<div class="gd-place-row reveal"><div><h4 dir="ltr">{e(n)}</h4><p>{e(he)} · <span dir="ltr">{e(addr)}</span></p></div><div class="gd-actions"><a class="gd-map" href="{ILG.maps(n + " " + addr + " Buenos Aires")}" target="_blank" rel="noopener">{ilic("pin", "il-ic sm")}<span>{e(g["map"])}</span></a>{tel(disp, num) if num else ""}</div></div>' for n, he, addr, disp, num in s["hospitals"])
    ins = s["insurance"]; ph = s["pharmacy"]
    def block(k, icon, title, inner, intro=""):
        lead = f'<p class="lead">{e(intro)}</p>' if intro else ""
        return (f'<section class="gd-ch sos-sec" id="{k}"><div class="wrap">'
                f'<header class="gd-head reveal"><span class="gd-head-ic">{ilic(icon)}</span><div><h2>{e(title)}</h2>{lead}</div></header>{inner}</div></section>')
    medical = (f'<div class="gd-callout reveal">{ilic("shield", "il-ic lg")}<div><h3>{e(ins["title"])}</h3><p>{e(ins["text"])}</p></div></div>'
               f'<div class="gd-block"><h3 class="gd-sub">{e(s["hospitals_title"])}</h3>{hs}</div>'
               f'<div class="gd-mini reveal">{ilic("health", "il-ic")}<div><h4>{e(ph["title"])}</h4><p>{e(ph["text"])}</p></div></div>')
    dental = magaly + f'<div class="gd-block"><p class="gd-sub-text">{e(s["dental_more"])}</p>{ds}</div>'
    return f"""
<section class="il-hero il-hero-short sos-hero"><div class="il-hero-bg">{il_flight()}</div><div class="wrap narrow">
  <p class="eyebrow reveal">{ilic('siren', 'il-ic sm')} {e(s['eyebrow'])}</p><h1 data-words>{e(il_copy.T[x.c['lang']]['sos_h1'] if IL else s['h1'])}</h1><p class="lead reveal">{e(s['intro'])}</p>
</div></section>
<nav class="gd-nav" aria-label="{e(s['jump'])}"><div class="wrap gd-nav-in">{chips}</div></nav>
{block("call", "siren", sec["call"], '<div class="gd-sos-row sos-row">' + tiles + '</div>', s["save"])}
{block("daniel", "call", sec["daniel"], daniel)}{chr(10) + block("hatzalah", "siren", s["hatzalah"]["title"], hatz) if hatz else ""}
{block("police", "shield", s["police_title"], '<div class="gd-contact-list">' + police + '</div>', s["police_text"])}
{block("embassy", "pin", sec["embassy"], embassy + chabad)}
{block("dental", "tooth", s["dental_title"], dental)}
{block("medical", "health", sec["medical"], medical)}
{block("spanish", "chat", s["phrases_title"], gd_phrases(s["phrases"])) if s["phrases"] else ""}"""

# ---------------- logo intro (home page only, once per visit, skipped with reduced motion) ----------------
def intro_bits(key):
    if key != "home" or IL:
        return "", ""
    head = ("\n<script>try{var q=/[?&]intro\\b/.test(location.search);if(q||(!sessionStorage.getItem('felix-intro')&&!matchMedia('(prefers-reduced-motion: reduce)').matches))"
            "{document.documentElement.classList.add('intro-on');sessionStorage.setItem('felix-intro','1')}}catch(e){}</script>")
    letters = "".join(f'<span style="--i:{i}">{ch}</span>' for i, ch in enumerate("Felix"))
    lead = ('<svg class="intro-plane" viewBox="0 0 24 24"><path d="M21 15.5 13.5 11V5.5a1.5 1.5 0 0 0-3 0V11L3 15.5V17l7.5-2.2V19l-2 1.5V21l3.5-1 3.5 1v-.5l-2-1.5v-4.2L21 17Z"/></svg>'
            if IL else '<span class="intro-spark"></span>')
    html_ = f"""
<div class="intro" aria-hidden="true"><div class="intro-in">
  <svg class="intro-ring" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" pathLength="1"/></svg>
  <div class="intro-orbit">{lead}</div>
  <div class="intro-logo" dir="ltr"><span class="intro-l1">{letters}</span><span class="intro-rule"></span><span class="intro-l2">Experiences</span></div>
</div></div>"""
    return head, html_

# ---------------- page shell ----------------
def shell(c, langs, key, path, title, desc, body_fn, extra_head="", noindex=False):
    global ILG
    if IL: ILG = IL_MODS.get(c["lang"], ILG_HE)
    elif XP: ILG = XP_MODS.get(c["lang"], xp_en)
    depth = path.count("/")
    x = Ctx(c, depth)
    fx_attr = f" data-fx='{json.dumps(c['fx'], ensure_ascii=False)}'" if c.get("fx") else ""
    f = c["footer"]
    canonical = SITE_URL + "/" + path.replace("index.html", "")
    navlist = c["nav"]
    if IL:
        navlist = [n for n in navlist if n[0] in ("home", "experiences")] + [("services", SV[c["lang"]]["nav"]), ("nights", ILG.NI["nav"]), ("places", ILG.PL["nav"]), ("guide", ILG.IL_NAV_LABEL)] + [n for n in navlist if n[0] not in ("home", "experiences", "tips")]
        navlist = [(k0, "Workshops" if k0 == "experiences" and c["lang"] == "en" else l0) for k0, l0 in navlist if k0 != "home"]
    elif XP:
        navlist = [n for n in navlist if n[0] in ("home", "experiences")] + [("nights", ILG.NI["nav"]), ("places", ILG.PL["nav"]), ("sos", ILG.SOS["nav"])] + [n for n in navlist if n[0] not in ("home", "experiences")]
    nav = "".join(f'<a href="{x.url(k)}"{" aria-current=page" if k == key else ""}>{e(l)}</a>' for k, l in navlist)
    il_css = f'<link rel="stylesheet" href="{x.url("assets/il.css")}">' if IL else f'<link rel="stylesheet" href="{x.url("assets/xp.css")}"><link rel="stylesheet" href="{x.url("assets/xp-dark.css")}">'
    il_js = f'<script src="{x.url("assets/il.js")}" defer></script>'
    if XP: il_js += f'<script src="{x.url("assets/xp.js")}" defer></script>'
    mnav = nav; il_tools = ""
    if IL:
        k = il_copy.T[c["lang"]]
        conv = f'<button type="button" class="rf-tool" data-conv-open>{e(k["conv_short"])}</button>' if key != "money" else ""
        il_tools = f'<a class="rf-tool" href="{x.url("sos")}"{" aria-current=page" if key == "sos" else ""}>{e(k["sos_short"])}</a>{conv}'
        mnav = nav + f'<a href="{x.url("sos")}">{e(ILG.SOS["nav"])}</a><a href="{x.url("money")}">{e(il_money.MN[c["lang"]]["nav"])}</a>'
    il_body = " theme-il" if IL else " theme-xp"
    intro_head, intro_html = intro_bits(key)
    il_foot = "".join(f'<li><a href="{x.url(k)}">{e(l)}</a></li>' for k, l in (("services", SV[c["lang"]]["nav"]), ("nights", ILG.NI["nav"]), ("places", ILG.PL["nav"]), ("guide", ILG.IL_NAV_LABEL), ("money", il_money.MN[c["lang"]]["nav"]), ("sos", ILG.SOS["nav"]))) if IL else "".join(f'<li><a href="{x.url(k)}">{e(l)}</a></li>' for k, l in (("nights", ILG.NI["nav"]), ("places", ILG.PL["nav"]), ("sos", ILG.SOS["nav"])))
    alts = "".join(f'<link rel="alternate" hreflang="{l.get("html_lang", l["lang"])}" href="{SITE_URL}/{l["lang"]}/{PAGE_PATHS.get(key, "")}">' for l in langs) if key in PAGE_PATHS else ""
    if alts:
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/{langs[0]['lang']}/{PAGE_PATHS.get(key, "")}">'
    switch = ""
    if len(langs) > 1 and key in PAGE_PATHS:
        switch = '<div class="lang">' + "".join(
            f'<a href="{x.url(key, l["lang"])}" lang="{l.get("html_lang", l["lang"])}"{" aria-current=true" if l["lang"] == c["lang"] else ""}>{l.get("lang_label", l["lang"].upper())}</a>' for l in langs) + "</div>"
    if XP:
        u = xp_ui.T[c["lang"]]
        if switch:
            here = c.get("lang_label", c["lang"].upper())
            switch = (f'<details class="xl"><summary aria-label="{e(u["lang"])}: {e(xp_ui.NAMES[c["lang"]])}">{xp_ui.GLOBE}<span>{e(here)}</span>{xp_ui.CHEV}</summary><div class="xl-list">' + "".join(
                f'<a href="{x.url(key, l["lang"])}" lang="{l.get("html_lang", l["lang"])}" hreflang="{l.get("html_lang", l["lang"])}"{" aria-current=true" if l["lang"] == c["lang"] else ""}>{e(xp_ui.NAMES[l["lang"]])}</a>' for l in langs) + "</div></details>")
        switch += f'<button class="xmode" type="button" role="switch" aria-checked="false" aria-label="{e(u["dark"])}" title="{e(u["dark"])}">{xp_ui.MOON}{xp_ui.SUN}</button>'
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in c["faq"])
    email = f'<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>' if EMAIL else ""
    robots = '<meta name="robots" content="noindex">\n' if (noindex or PREVIEW) else ""
    if key == "concierge":
        bar_left = f"""<div class="mbar lux-bar"><span>{e(c['concierge']['bar_note'])}</span><a class="btn btn-gold btn-sm" href="#request">{e(c['concierge']['bar_button'])}</a>"""
    else:
        bar_left = f"""<div class="mbar"><span>{e(c['bar_note'])}</span><a class="btn btn-primary btn-sm" href="{x.url('book')}">{e(c['reserve'])}</a>"""
    bar = "" if key == "book" else bar_left + f"""<a class="mbar-wa" href="{wa(c['wa_hello'])}" target="_blank" rel="noopener" aria-label="{e(c['wa_label'])}">{WA_ICON}</a></div>"""
    if IL and key != "book":
        k = il_copy.T[c["lang"]]
        conv = f'<button type="button" class="rf-tool" data-conv-open>{e(k["conv_short"])}</button>' if key != "money" else ""
        main_btn = f'<a class="btn btn-primary btn-sm" href="tel:107">{e(k["amb"])}</a>' if key == "sos" else f'<a class="btn btn-primary btn-sm" href="{x.url("book")}">{e(c["reserve_long"])}</a>'
        bar = f'<div class="mbar">{conv}{main_btn}<a class="mbar-wa" href="{wa(c["wa_hello"])}" target="_blank" rel="noopener" aria-label="{e(c["wa_label"])}">{WA_ICON}</a></div>'
    footer = f"""<footer class="site-footer">
  <div class="wrap foot-grid">
    <div class="foot-faq" id="questions"><h2>{e(f['faq_title'])}</h2><div class="faq">{faq}</div></div>
    <div class="foot-contact" id="contact">
      <a class="logo" href="{x.url('home')}"><span class="l1">Felix</span><span class="l2">Experiences</span></a>
      <h2>{e(f['contact_title'])}</h2><p>{e(f['contact_text'])}</p>
      <ul class="contact-list"><li><a href="{wa(c['wa_hello'])}" target="_blank" rel="noopener" dir="ltr">{WA_ICON} {WA_DISPLAY}</a></li>{email}<li><a href="https://instagram.com/{IG}" target="_blank" rel="noopener" dir="ltr">@{IG}</a></li><li><a href="{x.url('review')}">{STAR_IC} {e(c['review']['footer_link'])}</a></li><li><a href="{x.url('tips')}">{e(c['tips']['footer_link'])}</a></li>{il_foot}</ul>
      <p class="fine">{e(f['where'])}<br>{e(f['hours'])}</p>
    </div>
  </div>
  <div class="wrap foot-base"><span>{e(f['copyright'])}</span><em>{e(f['dedication'])}</em></div>
</footer>"""
    if IL:
        k = il_copy.T[c["lang"]]
        def fl(rows): return "<ul>" + "".join(f'<li><a href="{x.url(u)}">{e(l)}</a></li>' for u, l in rows) + "</ul>"
        nm = dict(c["nav"])
        if c["lang"] == "en": nm["experiences"] = "Workshops"
        footer = f"""<footer class="site-footer"><div class="wrap rf-foot">
  <div><a class="logo" href="{x.url('home')}"><span class="l1">Felix</span><span class="l2">Experiences</span></a><p>{e(f['dedication'])}</p><p>{e(f['where'])}</p></div>
  <div><h2>{e(k['f_do'])}</h2>{fl([("experiences", nm["experiences"]), ("services", SV[c["lang"]]["nav"]), ("nights", ILG.NI["nav"]), ("about", nm["about"]), ("book", c["reserve_long"])])}</div>
  <div><h2>{e(k['f_info'])}</h2>{fl([("guide", ILG.IL_NAV_LABEL), ("places", ILG.PL["nav"]), ("money", il_money.MN[c["lang"]]["nav"]), ("sos", ILG.SOS["nav"]), ("tips", c["tips"]["footer_link"])])}</div>
  <div id="contact"><h2>{e(k['f_contact'])}</h2><ul><li><a href="{wa(c['wa_hello'])}" target="_blank" rel="noopener"><bdi dir="ltr">{WA_DISPLAY}</bdi> (WhatsApp)</a></li>{email}<li><a href="https://instagram.com/{IG}" target="_blank" rel="noopener"><bdi dir="ltr">@{IG}</bdi> (Instagram)</a></li><li><a href="{x.url('review')}">{e(c['review']['footer_link'])}</a></li></ul></div>
</div><div class="wrap foot-base"><span>{e(f['copyright'])}</span></div></footer>"""
    flag = "<script>window.FELIX_PREVIEW=true</script>\n" if PREVIEW else ""
    fonts = ("https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..400"
             "&family=Inter:wght@400;500;600" + ("&family=Rubik:wght@300..700&family=Heebo:wght@300..700" if c["dir"] == "rtl" else "") + ("&family=Karantina:wght@700" if IL else "") + "&display=swap")
    doc = f"""<!DOCTYPE html>
<html lang="{c.get('html_lang', c['lang'])}" dir="{c['dir']}" class="no-js" data-assets="{x.url('assets/')}"{fx_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">{IL_MODE_JS if IL else ""}
<title>{e(short_title(title))}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
{alts}
{robots}<meta property="og:type" content="website"><meta property="og:site_name" content="Felix Experiences">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{c['locale']}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#FBF8F3">
<link rel="icon" href="{x.url('favicon.svg')}" type="image/svg+xml">
{"" if IL else '<link rel="preconnect" href="https://felixexperiences.netlify.app">'}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<link rel="stylesheet" href="{x.url('assets/site.css')}">{il_css}
<script>document.documentElement.classList.replace('no-js','js')</script>{xp_ui.HEAD if XP else ""}{intro_head}
{extra_head}{flag}</head>
<body class="page-{key}{il_body}">{intro_html}
<div class="progress" aria-hidden="true"></div>
<a class="skip" href="#main">{e(c['skip'])}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="{x.url('home')}" aria-label="{e(c['logo_label'])}"><span class="l1">Felix</span><span class="l2">Experiences</span></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <div class="header-actions">{il_tools}{il_mode_btn(il_copy.T[c["lang"]]) if IL else ""}{switch}<a class="btn btn-primary btn-sm hide-m" href="{x.url('book')}">{e(c['reserve'])}</a>
      <button class="menu-btn" aria-expanded="false" aria-controls="mnav" data-open="{e(c['menu'])}" data-close="{e(c['close'])}"><span class="burger" aria-hidden="true"></span><span class="sr">{e(c['menu'])}</span></button></div>
  </div>
  <nav class="mnav" id="mnav" aria-label="Mobile">{mnav}<a class="btn btn-primary wide" href="{x.url('book')}">{e(c['reserve_long'])}</a></nav>
</header>
<main id="main">
{body_fn(x)}
</main>
{footer}
{bar}{conv_popup(x) if IL else ""}
<script src="{x.url('assets/site.js')}" defer></script>{il_js}
</body>
</html>
"""
    if XP:      # refinement pass: no labels above headings, no tilt/parallax/word effects
        doc = re.sub(r'\s*<p class="(?:eyebrow|il-kicker)[^"]*">.*?</p>', "", doc, flags=re.S)
        doc = re.sub(r'<div class="progress" aria-hidden="true"></div>\n?', "", doc)
        doc = re.sub(r' data-(?:tilt|spot|words|parallax)(?:="[^"]*")?(?=[ >])', "", doc)
        doc = doc.replace('<link rel="preconnect" href="https://felixexperiences.netlify.app">', "")
    if IL:      # refinement pass: no section labels above headings, no tilt/parallax/spotlight effects
        if key in ("experiences", "services", "nights", "places", "guide", "about", "tips"):   # the small street scene; busy or urgent pages stay plain
            doc, _n = re.subn(r'<section class="(hero short|il-hero il-hero-short)"([^>]*)>', lambda m: f'<section class="{m[1]} bz-on"{m[2]}>' + il_scene.scene(True), doc, count=1)
            assert _n == 1, key
        doc = re.sub(r'\s*<p class="(?:eyebrow|il-kicker)[^"]*">.*?</p>', "", doc, flags=re.S)
        doc = re.sub(r'<div class="il-hero-bg"[^>]*></div>|<div class="progress" aria-hidden="true"></div>\n?', "", doc)
        doc = re.sub(r' data-(?:tilt|spot|words|parallax)(?:="[^"]*")?(?=[ >])', "", doc)
        doc = doc.replace('content="#FBF8F3"', 'content="#FFFFFF"')
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(doc)

def business_ld(c):
    d = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Felix Experiences",
         "description": c["home"]["description"], "url": f"{SITE_URL}/{c['lang']}/", "image": OG_IMAGE,
         "telephone": "+5491125816767", "priceRange": c.get("price_range", "$30–$40"),
         "address": {"@type": "PostalAddress", "addressLocality": "Buenos Aires", "addressCountry": "AR"},
         
         "sameAs": [f"https://instagram.com/{IG}"]}
    if EMAIL: d["email"] = EMAIL
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}
    return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>\n<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script>\n'

# ---------------- build ----------------
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, "assets"))
if os.path.isdir(os.path.join(HERE, "media")):
    shutil.copytree(os.path.join(HERE, "media"), os.path.join(OUT, "media"))
for f in ("site.css", "site.js", "mate3d.js"):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "assets", f))
if IL:
    for f in ("il.css", "il.js", "money.js"):
        shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "assets", f))
    with open(os.path.join(OUT, "assets", "il.css"), "a", encoding="utf-8") as fh:   # Israeli site only: the refinement layer
        fh.write("\n" + open(os.path.join(HERE, "il-refine.css"), encoding="utf-8").read() + open(os.path.join(HERE, "il-scene.css"), encoding="utf-8").read())
    for _n in [v[0] for v in XP_PHOTOS.values()] + ["own-kitchen-full-800"]:
        shutil.copy(os.path.join(HERE, "xp-media", _n + ".webp"), os.path.join(OUT, "media", _n + ".webp"))
else:
    shutil.copy(os.path.join(HERE, "il.js"), os.path.join(OUT, "assets", "il.js"))
    _light = xp_css() + open(os.path.join(HERE, "xp-refine.css"), encoding="utf-8").read()
    with open(os.path.join(OUT, "assets", "xp.css"), "w", encoding="utf-8") as fh:
        fh.write(_light)
    with open(os.path.join(OUT, "assets", "xp-dark.css"), "w", encoding="utf-8") as fh:
        fh.write(xp_dark.dark_css(open(os.path.join(HERE, "site.css"), encoding="utf-8").read() + _light, open(os.path.join(HERE, "xp-dark.css"), encoding="utf-8").read()))
    shutil.copy(os.path.join(HERE, "xp.js"), os.path.join(OUT, "assets", "xp.js"))
    for f in os.listdir(os.path.join(HERE, "xp-media")):
        shutil.copy(os.path.join(HERE, "xp-media", f), os.path.join(OUT, "media", f))
with open(os.path.join(OUT, "favicon.svg"), "w") as fh:
    fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#A8511F"/><text x="32" y="45" font-family="Georgia,serif" font-size="38" text-anchor="middle" fill="#FBF8F3">F</text></svg>')

LANGS = load_langs()
if XP:
    for _c in LANGS:      # better photos for the two workshops (Dec 2026)
        for _k, (_p, _g) in XP_SHOW.items():
            _c["exp"][_k]["photo"] = (_p, xp_ui.ALT[_c["lang"]][_p]); _c["exp"][_k]["gallery"] = [(_i, xp_ui.ALT[_c["lang"]][_i]) for _i in _g]
if IL:
    for _c in LANGS:
        for _k, (_p, _g) in IL_SHOW.items():      # the same workshop photos as the international site (Daniel, 28 Dec 2026)
            _alt = il_copy.PHOTO_ALT[_c["lang"]]; _own = dict(_c["exp"][_k]["gallery"])
            _c["exp"][_k]["photo"] = (_p, _alt[_p]); _c["exp"][_k]["gallery"] = [(_i, _alt.get(_i) or _own[_i]) for _i in _g]
        _c["marquee"] = IL_MODS.get(_c["lang"], ILG_HE).IL_MARQUEE
        il_prices.apply(_c); il_prices.food(_c); il_copy.T[_c["lang"]]["hero_facts"][0] = il_prices.hero(_c["lang"])   # prices: Daniel, 1 Jan 2027
        if _c["lang"] == "en": _c["review"]["from_placeholder"] = "e.g. Tel Aviv, Israel"
for c in LANGS:
    L = c["lang"]
    shell(c, LANGS, "home", f"{L}/index.html", c["home"]["title"], c["home"]["description"], home, business_ld(c))
    shell(c, LANGS, "experiences", f"{L}/experiences/index.html", c["experiences"]["title"], c["experiences"]["description"], experiences)
    shell(c, LANGS, "about", f"{L}/about/index.html", c["about"]["title"], c["about"]["description"], about)
    shell(c, LANGS, "book", f"{L}/book/index.html", c["book"]["title"], c["book"]["description"], book)
    shell(c, LANGS, "thanks", f"{L}/book/thanks/index.html", c["book"]["ok_title"] + " · Felix Experiences", c["book"]["ok_note"], thanks, noindex=True)
    shell(c, LANGS, "review", f"{L}/review/index.html", c["review"]["title"], c["review"]["description"], review)
    shell(c, LANGS, "tips", f"{L}/tips/index.html", c["tips"]["title"], c["tips"]["description"], tips)
    if IL:
        shell(c, LANGS, "services", f"{L}/services/index.html", SV[L]["title"], SV[L]["description"], services)
        shell(c, LANGS, "money", f"{L}/money/index.html", il_money.MN[L]["title"], il_money.MN[L]["description"], money_page)
        shell(c, LANGS, "guide", f"{L}/guide/index.html", ILG.G["title"], ILG.G["description"], guide)
        _m = IL_MODS.get(L, ILG_HE)
        shell(c, LANGS, "places", f"{L}/places/index.html", _m.PL["title"], _m.PL["description"], places)
        shell(c, LANGS, "nights", f"{L}/nights/index.html", _m.NI["title"], _m.NI["description"], nights)
        shell(c, LANGS, "sos", f"{L}/sos/index.html", _m.SOS["page_title"], _m.SOS["description"], sos_page)
    elif XP:
        _m = XP_MODS.get(L, xp_en)
        shell(c, LANGS, "nights", f"{L}/nights/index.html", _m.NI["title"], _m.NI["description"], nights)
        shell(c, LANGS, "places", f"{L}/places/index.html", _m.PL["title"], _m.PL["description"], places)
        shell(c, LANGS, "sos", f"{L}/sos/index.html", _m.SOS["page_title"], _m.SOS["description"], sos_page)
    shell(c, LANGS, "review_thanks", f"{L}/review/thanks/index.html", c["review"]["ok_title"] + " · Felix Experiences", c["review"]["ok_plain"], review_thanks, noindex=True)
EN = LANGS[0]
shell(EN, LANGS, "404", "404.html", EN["notfound"]["title"] + " · Felix Experiences", EN["notfound"]["text"], notfound, noindex=True)

if PREVIEW:
    shell(EN, LANGS, "home", "index.html", EN["home"]["title"], EN["home"]["description"], home)
else:
    today = date.today().isoformat()
    with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for c in LANGS:
            for k, p in PAGE_PATHS.items():
                fh.write(f"  <url><loc>{SITE_URL}/{c['lang']}/{p}</loc><lastmod>{today}</lastmod></url>\n")
        fh.write("</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as fh:
        fh.write(f"User-agent: *\nAllow: /\nDisallow: /*/book/thanks/\nDisallow: /*/review/thanks/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    built = {c["lang"] for c in LANGS}
    with open(os.path.join(OUT, "_redirects"), "w") as fh:
        fh.write(f"/                                      /{LANGS[0]['lang']}/                      301\n")
        for c in LANGS:
            L = c["lang"]
            for old_path, new_path in ((f"experiences/empanada-workshop", "experiences/#empanada"), ("experiences/mate-workshop", "experiences/#mate"),
                                       ("faq", "#questions"), ("contact", "#contact")):
                fh.write(f"/{L}/{old_path}    /{L}/{new_path}    301\n/{L}/{old_path}/*    /{L}/{new_path}    301\n")
            fh.write(f"/{L}/concierge    /{L}/    301\n/{L}/concierge/*    /{L}/    301\n")
        if HE_SITE and "he" not in built:      # Hebrew moved to its own site: keep old links (flyers, WhatsApp posts) working
            fh.write(f"/he    {HE_SITE}/he/    301\n/he/*    {HE_SITE}/he/:splat    301\n")
        if "en" in built:
            for L in ("es", "fr", "he", "ru"):
                if L not in built and not (L == "he" and HE_SITE):
                    fh.write(f"/{L}/*                                 /en/:splat                302\n")
    with open(os.path.join(OUT, "_headers"), "w") as fh:
        fh.write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()\n/assets/*\n  Cache-Control: public, max-age=604800\n/media/*\n  Cache-Control: public, max-age=604800\n")

print("built", OUT, "| languages:", ",".join(c["lang"] for c in LANGS), "| preview" if PREVIEW else "", "| email shown:", bool(EMAIL))
