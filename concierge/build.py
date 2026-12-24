#!/usr/bin/env python3
"""Felix Concierge — one-page static site in five languages.

Usage: python3 build.py <output-folder>
Text lives in content/<lang>.json (same keys in every language). Styles and scripts
(site.css, site.js) are shared with the Felix Experiences site.
"""
import hashlib, html, json, os, shutil, sys, urllib.parse
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from icons import ARROW, WA_ICON, SVC_ICONS

OUT = sys.argv[1]
SAMPLE = "--sample-reviews" in sys.argv   # only for a labelled screenshot of the design; never published
SITE_URL = os.environ.get("FELIX_SITE_URL", "https://felixconcierge.com")
OG_IMAGE = SITE_URL + "/og.jpg"
WA = "5491125816767"
WA_DISPLAY = "+54 9 11 2581-6767"
IG = "felixconcierge_"
EMAIL = "info@felixconcierge.com"
SVC_KEYS = ["transfers", "restaurants", "entry", "tables", "nightlife", "flights", "helicopter", "boats", "tours"]
ASSET_VERSION = hashlib.sha1(b"".join(open(os.path.join(HERE, f), "rb").read() for f in ("site.css", "site.js", "concierge.css", "concierge.js"))).hexdigest()[:10]
e = html.escape

def short_title(t):
    """Search results cut titles at about 60 characters: drop the brand suffix when a title is too long."""
    head, sep, brand = t.rpartition(" · ")
    return head if sep and len(t) > 65 and brand.startswith("Felix") else t

def wa(text=None):
    return f"https://wa.me/{WA}" + (f"?text={urllib.parse.quote(text)}" if text else "")

def mail_link(cls=""):
    return f'<a class="mail-link{" " + cls if cls else ""}" href="mailto:{EMAIL}" dir="ltr">{ui_icon("mail")} {EMAIL}</a>'

def svc_icon(k):
    return f'<svg class="svc-ic" viewBox="0 0 24 24" aria-hidden="true">{SVC_ICONS[k]}</svg>'

UI_ICONS = {
  "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="m4 7.5 8 6 8-6"/>',
  "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.3 7.5 9.5 4.3-1.2 7.5-4.9 7.5-9.5V6Z"/><path d="m8.8 12 2.2 2.2 4.2-4.4"/>',
  "card": '<rect x="2.5" y="5.5" width="19" height="13" rx="2.5"/><path d="M2.5 10h19M6.5 15h4"/>',
  "chat": '<path d="M20 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.2A8 8 0 1 1 20 12Z"/><path d="M8.5 11h7M8.5 14h4.5"/>',
  "lock": '<rect x="4.5" y="10.5" width="15" height="10" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3M12 14.5v2.5"/>',
  "check": '<path d="m5 12.5 4.2 4.2L19 7"/>',
  "plans": '<rect x="3.5" y="4.5" width="17" height="16" rx="2.5"/><path d="M3.5 9.5h17M8 2.5v4M16 2.5v4M8 13.5h3M8 16.5h6"/>',
}
STAR = '<svg class="star-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9Z"/></svg>'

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

def ui_icon(k):
    return f'<svg class="svc-ic" viewBox="0 0 24 24" aria-hidden="true">{UI_ICONS[k]}</svg>'

SAMPLE_REVIEWS = [   # design example only (screenshot); clearly badged as "Example"
  (5, "The VIP table and the driver were perfect. Everything was ready before we even asked.", "Name", "City, Country", "VIP tables"),
  (5, "Daniel booked us a dinner we never could have found ourselves, then fast entry at the club.", "Name", "City, Country", "Restaurant bookings"),
  (5, "Helicopter at sunset, then a private boat. One WhatsApp message and it was all arranged.", "Name", "City, Country", "Helicopter rides"),
]

# ---------------- Dining Book, private circle, routes (text in luxe_<lang>.py) ----------------
# The restaurant list is the workshops site's "Where to eat" list without kosher places: the Michelin Guide
# Buenos Aires 2026 selection, Latin America's 50 Best 2026 and the city's most recommended places.
ROOT = os.path.dirname(HERE)
sys.path.insert(1, ROOT)
import importlib
import il_places_data, places_intl, places_i18n, places_more, xp_fr
from il_guide import maps as gmaps
LUXE = {l: importlib.import_module(f"luxe_{l}").T for l in ("en", "es", "fr", "pt", "ru", "zh")}
XPL = {l: importlib.import_module(f"xp_{l}").PL for l in ("en", "es", "fr", "pt", "ru", "zh")}
DN_SHOW = 6   # cards shown per Dining Book group before "Show all"
DN_GROUPS = ["stars", "fifty", "bib", "michelin", "upscale", "more"]
DN_DIST = ["star2", "star1", "fifty", "bib", "michelin"]          # distinctions, shown in gold
DN_EXTRA = ["luxury", "classic", "romantic", "veg", "book", "queue", "late", "taxi"]
ROUTE_KEYS = {"recoleta": ["nightlife", "entry", "tables"], "palermo": ["restaurants", "nightlife", "tables", "transfers"]}

def fr_fix(lang, v):
    """French text gets its non-breaking spaces (before : ; ? ! and inside « »)."""
    return xp_fr._fr(v) if lang == "fr" else v

def _deep(lang, v):
    if isinstance(v, str): return fr_fix(lang, v)
    if isinstance(v, dict): return {k: (x if k == "wa_text" else _deep(lang, x)) for k, x in v.items()}   # messages to Spanish speakers stay as written
    if isinstance(v, (list, tuple)): return type(v)(_deep(lang, x) for x in v)
    return v

LX_CACHE = {}
def lx(c):
    """This language's Dining Book / circle / routes text (French with its non-breaking spaces)."""
    L = c["lang"]
    if L not in LX_CACHE: LX_CACHE[L] = _deep(L, LUXE[L])
    return LX_CACHE[L]

def dn_places():
    """Every non-kosher place, most distinguished first."""
    out = []
    for p in il_places_data.PLACES:
        if set(p["cats"]) & places_intl.REMOVE_CATS or p["name"] in places_intl.REMOVE_NAMES:
            continue
        extra = places_intl.EXTRA_TAGS.get(p["name"])
        out.append(dict(p, tags=p["tags"] + extra) if extra else p)
    out += [dict(p, maps=gmaps(f'{p["name"]} {p["addr"]} Buenos Aires')) for p in places_intl.ADD]
    def rank(p):
        r = [places_intl.RANK.index(k) for k in p["tags"] if k in places_intl.RANK]
        return min(r) if r else len(places_intl.RANK)
    return sorted(out, key=rank)

def dn_group(p):
    t = set(p["tags"])
    if t & {"star1", "star2"}: return "stars"
    if "fifty" in t: return "fifty"
    if "bib" in t: return "bib"
    if "michelin" in t: return "michelin"
    if t & {"luxury", "classic"} or "fine" in p["cats"]: return "upscale"
    return "more"

def dn_desc(lang, p):
    if "desc" in p:
        d = p["desc"][lang]
    elif lang == "en":
        d = places_i18n.EN_OVERRIDE.get(p["name"], p["en"])
    elif lang in ("pt", "zh"):
        d = places_more.T[p["name"]][("pt", "zh").index(lang)]
    else:
        d = places_i18n.T[p["name"]][("es", "fr", "ru").index(lang)]
    return fr_fix(lang, d)

def dn_cat(p):
    return next((k for k in p["cats"] if k not in ("top",)), p["cats"][0])

def dn_card(c, p, compact=False):
    L = c["lang"]; t = lx(c)["dn"]; pl = XPL[L]
    dist = [k for k in DN_DIST if k in p["tags"]]
    other = [k for k in DN_EXTRA if k in p["tags"]][:2]
    tags = "".join(f'<li class="d-gold">{e(pl["tags"][k])}</li>' for k in dist) + ("" if compact else "".join(f"<li>{e(pl['tags'][k])}</li>" for k in other))
    meta = pl["hoods"].get(p["hood"], "") + " · " + pl["cats"][dn_cat(p)]
    ask = dn_cat(p) in ("cafe", "casual") or "queue" in p["tags"]
    msg = (t["ask_msg"] if ask else t["card_msg"]).replace("{name}", p["name"])
    act = f'<a class="dine-book" href="{e(wa(msg))}" target="_blank" rel="noopener">{WA_ICON}<span>{e(t["ask"] if ask else t["book"])}</span></a>'
    if compact:
        return f"""<article class="dine dine-c reveal"><ul class="dine-tags">{tags}</ul><h3>{e(p['name'])}</h3><p class="dine-meta">{e(meta)}</p>{act}</article>"""
    return f"""<article class="dine reveal" data-hood="{e(p['hood'])}">
  <ul class="dine-tags">{tags}</ul><h3>{e(p['name'])}</h3><p class="dine-meta">{e(meta)}</p>
  <p class="dine-desc">{e(dn_desc(L, p))}</p>
  <div class="dine-acts">{act}<a class="dine-map" href="{e(p['maps'])}" target="_blank" rel="noopener">{e(p['addr'])} <span aria-hidden="true">↗</span><span class="sr"> · {e(t['map'])}</span></a></div>
</article>"""

def dn_stats(c, P):
    s = lx(c)["dn"]["stats"]
    n = {"stars": sum(1 for p in P if set(p["tags"]) & {"star1", "star2"}), "fifty": sum(1 for p in P if "fifty" in p["tags"]),
         "bib": sum(1 for p in P if "bib" in p["tags"]), "michelin": sum(1 for p in P if set(p["tags"]) & {"star1", "star2", "bib", "michelin"}), "total": len(P)}
    return '<ul class="dine-stats">' + "".join(f"<li><strong>{n[k]}</strong><span>{e(s[k])}</span></li>" for k in ("stars", "fifty", "bib", "michelin", "total")) + "</ul>"

def dining_page(c):
    L = c["lang"]; t = lx(c)["dn"]; P = dn_places()
    hoods = sorted({p["hood"] for p in P}, key=lambda h: XPL[L]["hoods"].get(h, h))
    opts = f'<option value="">{e(t["hood_all"])}</option>' + "".join(f'<option value="{h}">{e(XPL[L]["hoods"].get(h, h))}</option>' for h in hoods)
    chips = "".join(f'<a href="#g-{g}">{e(t["groups"][g][0])}</a>' for g in DN_GROUPS)
    groups = []
    for g in DN_GROUPS:
        mine = [p for p in P if dn_group(p) == g]
        cards = "".join(dn_card(c, p) for p in mine)
        title, text = t["groups"][g]
        clip = len(mine) > DN_SHOW   # long groups show the first few, with a button for the rest
        more = f'<div class="dine-more-row"><button class="btn btn-glass dine-more" type="button" data-more>{e(t["show_all"].replace("{n}", str(len(mine))))}</button></div>' if clip else ""
        groups.append(f"""<section class="dine-group" id="g-{g}"><div class="wrap">
  <div class="dine-head reveal"><h2>{e(title)}</h2><p>{e(text)}</p></div>
  <div class="dine-grid{' clip' if clip else ''}">{cards}</div>{more}<p class="dine-none" hidden>{e(t['none'])}</p>
</div></section>""")
    return f"""<section class="lux-hero short dine-hero"><div class="lux-dust" aria-hidden="true"></div><div class="wrap">
  <p class="eyebrow gold reveal">{e(t['eyebrow'])}</p><h1 data-words>{e(t['h1'])}</h1><p class="lead reveal">{e(t['lead'])}</p>
  {dn_stats(c, P)}
</div></section>
<div class="dine-bar"><div class="wrap dine-bar-in"><nav class="dine-chips" aria-label="{e(t['jump'])}">{chips}</nav>
  <label class="dine-hood"><span class="sr">{e(t['hood_label'])}</span><select data-hood-filter>{opts}</select></label></div></div>
{"".join(groups)}
<section class="lux-sec dine-end"><div class="wrap narrow center-text"><p class="club-note">{e(t['note'])}</p>
  <div class="btn-row center"><a class="btn btn-gold" href="{wa(c['concierge']['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(c['concierge']['wa'])}</a><a class="btn btn-glass" href="/{L}/">{e(t['back_home'])}</a></div></div></section>"""

def dining_teaser(c):
    L = c["lang"]; t = lx(c)["dn"]; P = dn_places()
    top = [p for p in P if dn_group(p) in ("stars", "fifty")][:6]
    return f"""<section class="lux-sec lux-dine" id="dining"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(t['teaser_eyebrow'])}</p><h2>{e(t['teaser_title'])}</h2><p class="lead">{e(t['teaser_text'])}</p></div>
  {dn_stats(c, P)}
  <div class="dine-grid dine-grid-c">{"".join(dn_card(c, p, compact=True) for p in top)}</div>
  <div class="btn-row center reveal"><a class="btn btn-gold magnetic" href="/{L}/dining/">{e(t['teaser_button'])} {ARROW}</a></div>
</div></section>"""

CIRCLE_ICONS = {
  "barber": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
  "tooth": '<path d="M12 5.5C10 4 7.5 3.6 5.8 5 3.7 6.8 4.3 10 5.2 12.3c.8 2 1 4 1.4 6 .3 1.6 1 2.7 1.9 2.7 1.3 0 1.4-2 1.8-3.6.3-1.2.8-2 1.7-2s1.4.8 1.7 2c.4 1.6.5 3.6 1.8 3.6.9 0 1.6-1.1 1.9-2.7.4-2 .6-4 1.4-6 .9-2.3 1.5-5.5-.6-7.3C16.5 3.6 14 4 12 5.5Z"/>',
  "key": '<circle cx="8" cy="15" r="4"/><path d="m10.8 12.2 8.7-8.7M16 6.5l2.5 2.5M14 8.5l2 2"/>',
  "plane": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
}

def circle_icon(k):
    return f'<svg class="svc-ic" viewBox="0 0 24 24" aria-hidden="true">{CIRCLE_ICONS[k]}</svg>'

import home_text as HT
import people as PEOPLE

def person_text(c, pid):
    return _deep(c["lang"], PEOPLE.TEXT[c["lang"]][pid])

def person_card(c, meta, i):
    t = person_text(c, meta["id"]); acts = []
    if meta.get("wa"):
        acts.append(f'<a class="btn btn-gold btn-sm" href="https://wa.me/{meta["wa"]}?text={urllib.parse.quote(t["wa_text"])}" target="_blank" rel="noopener">{WA_ICON} {e(t["wa_btn"])}</a>')
    if meta.get("intro") and not meta.get("wa"):
        acts.append(f'<a class="btn btn-gold btn-sm" href="{e(wa(t["intro_msg"]))}" target="_blank" rel="noopener">{WA_ICON} {e(t["intro_btn"])}</a>')
    if meta.get("phone"):
        acts.append(f'<a class="circle-link" href="tel:{meta["phone"][1]}" dir="ltr">{e(t["call_btn"])} · {meta["phone"][0]}</a>')
    if meta.get("site"):
        acts.append(f'<a class="circle-link" href="{e(meta["site"])}" target="_blank" rel="noopener">{e(t["site_btn"])} ↗</a>')
    if meta.get("intro") and meta.get("wa"):
        acts.append(f'<a class="circle-link" href="{e(wa(t["intro_msg"]))}" target="_blank" rel="noopener">{e(t["intro_btn"])} →</a>')
    where = (f'<a class="circle-where" href="{e(meta["map"])}" target="_blank" rel="noopener">{e(t["where"])} <span aria-hidden="true">↗</span></a>'
             if meta.get("map") else f'<p class="circle-where">{e(t["where"])}</p>')
    chips = "".join(f"<li>{e(x)}</li>" for x in t.get("services", []))
    chips = f'<ul class="circle-chips">{chips}</ul>' if chips else ""
    if meta.get("featured"):
        photo = meta.get("photo") or ""
        face = (f'<img src="{e(photo if photo.startswith("https://") else "/media/" + photo)}" alt="{e(t["title"])}" loading="lazy" width="320" height="400">' if photo
                else f'<span class="circle-mono" aria-hidden="true">{e(meta.get("monogram", ""))}</span>')
        return f"""<article class="circle-card circle-feat reveal"><div class="circle-face">{face}</div><div class="circle-body">
  <div class="circle-top"><span class="circle-tag">{e(t['tag'])}</span></div><h3>{e(t['title'])}</h3>{where}<p>{e(t['text'])}</p>{chips}
  <div class="circle-acts circle-acts-row">{"".join(acts)}</div></div></article>"""
    return f"""<article class="circle-card reveal" style="--d:{i}"><div class="circle-top"><span class="circle-ic">{circle_icon(meta['icon'])}</span><span class="circle-tag">{e(t['tag'])}</span></div>
  <h3>{e(t['title'])}</h3>{where}<p>{e(t['text'])}</p>{chips}<div class="circle-acts">{"".join(acts)}</div></article>"""

def circle(c):
    t = lx(c)["circle"]; mo = t["more"]
    feat = "".join(person_card(c, m, 0) for m in PEOPLE.CONTACTS if m.get("featured"))
    cards = "".join(person_card(c, m, i) for i, m in enumerate(m for m in PEOPLE.CONTACTS if not m.get("featured")))
    return f"""<section class="lux-sec lux-circle" id="circle"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p></div>
  {feat}
  <div class="circle-grid">{cards}
    <article class="circle-card circle-more reveal"><div class="circle-top"><span class="circle-ic">{circle_icon('key')}</span></div>
      <h3>{e(mo['title'])}</h3><p>{e(mo['text'])}</p>
      <div class="circle-acts"><a class="btn btn-glass btn-sm" href="{wa(c['concierge']['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(mo['btn'])}</a></div></article>
  </div>
</div></section>"""

def meet_daniel(c):
    t = _deep(c["lang"], PEOPLE.DANIEL[c["lang"]])
    src = PEOPLE.DANIEL_PHOTO
    srcset = ", ".join(f"{e(src.format(w=w))} {w}w" for w in (640, 1080))
    return f"""<section class="lux-sec lux-daniel" id="daniel"><div class="wrap daniel-grid">
  <figure class="daniel-photo reveal"><img src="{e(src.format(w=640))}" srcset="{srcset}" sizes="(max-width: 820px) 90vw, 420px" alt="{e(t['alt'])}" loading="lazy" width="640" height="960"></figure>
  <div class="daniel-text reveal"><p class="eyebrow gold">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2>
    <p class="lead">{e(t['p1'])}</p><p>{e(t['p2'])}</p>
    <p class="daniel-sign"><span>Daniel Manticof</span>{e(t['role'])}</p>
    <div class="btn-row"><a class="btn btn-gold magnetic" href="{wa(c['concierge']['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(c['concierge']['wa'])}</a></div>
  </div>
</div></section>"""

ROUTE_MAPS = {   # stops with a real address get a map link (the last Palermo stop is wherever the night goes)
  "Oak Bar": "Oak Bar Palacio Duhau Park Hyatt Av. Alvear 1661 Buenos Aires",
  "Alvear Roof Bar": "Alvear Roof Bar Alvear Palace Hotel Av. Alvear 1891 Buenos Aires",
  "Presidente": "Presidente Bar Av. Presidente Manuel Quintana 188 Buenos Aires",
  "Afrika": "Afrika Club Junín 1787 Buenos Aires",
  "Don Julio": "Don Julio Guatemala 4699 Buenos Aires",
  "Tres Monos": "Tres Monos Guatemala 4899 Buenos Aires",
  "Victor Audio Bar": "Victor Audio Bar Soler 5130 Buenos Aires",
}

def route_where(nm, where):
    if nm not in ROUTE_MAPS:
        return f'<p class="route-where">{e(where)}</p>'
    return f'<a class="route-where" href="{e(gmaps(ROUTE_MAPS[nm]))}" target="_blank" rel="noopener">{e(where)} <span aria-hidden="true">↗</span></a>'

def routes(c):
    t = lx(c)["routes"]; cards = []
    for i, r in enumerate(t["items"]):
        stops = "".join(f"""<li><span class="route-n">{j + 1}</span><div><h4>{e(nm)}</h4>{route_where(nm, where)}<p>{e(txt)}</p></div></li>"""
                        for j, (nm, where, txt) in enumerate(r["stops"]))
        prefill = t["prefill"].replace("{title}", r["title"])
        cards.append(f"""<article class="route reveal" style="--d:{i}" id="route-{r['key']}">
  <div class="route-head"><span class="route-num">{str(i + 1).zfill(2)}</span><div><h3>{e(r['title'])}</h3><p class="route-mood">{e(r['mood'])}</p><p class="route-meta">{e(r['meta'])}</p></div></div>
  <ol class="route-stops">{stops}</ol>
  <a class="btn btn-gold wide plan-ask" href="#request" data-services="{' '.join(ROUTE_KEYS[r['key']])}" data-prefill="{e(prefill)}">{e(t['ask'])}</a>
</article>""")
    return f"""<section class="lux-sec lux-routes" id="routes"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p></div>
  <div class="route-grid">{"".join(cards)}</div>
  <p class="club-note reveal">{e(t['note'])}</p>
</div></section>"""

# ---------------- "Plan your experience" questionnaire (/<lang>/plan/) ----------------
import plan_text as PLAN

def pl(c):
    return _deep(c["lang"], PLAN.T[c["lang"]])

def plan_choices(c, key, kind="checkbox"):
    t = pl(c)
    return "".join(f'<label class="svc-check"><input type="{kind}" name="{key}" value="{e(v)}"><span>{e(lab)}</span></label>'
                   for v, lab in zip(PLAN.CHOICES[key], t["labels"][key]))

def plan_page(c):
    L = c["lang"]; t = pl(c); fm = c["form"]; opt = f' <span class="opt">{e(fm["optional"])}</span>'
    people = "".join(f'<option value="{v}"{" selected" if v == "2" else ""}>{v}</option>' for v in [str(i) for i in range(1, 13)] + ["13+"])
    def group(label, key, kind="checkbox"):
        return f'<fieldset class="field plan-set"><legend class="label">{e(t[label])}{opt}</legend><div class="svc-checks plan-checks">{plan_choices(c, key, kind)}</div></fieldset>'
    return f"""<section class="lux-hero short"><div class="lux-dust" aria-hidden="true"></div><div class="wrap narrow center-text">
  <p class="eyebrow gold reveal">{e(t['eyebrow'])}</p><h1 data-words>{e(t['h1'])}</h1><p class="lead reveal">{e(t['lead'])}</p>
</div></section>
<section class="lux-sec lux-form-sec plan-sec"><div class="wrap narrow"><div class="form-card lux-card">
<form id="plan-form" name="client-profile" method="POST" action="/{L}/plan/thanks/" data-netlify="true" netlify-honeypot="company" novalidate>
  <input type="hidden" name="form-name" value="client-profile"><input type="hidden" name="language" value="{L}">
  <p class="hp" aria-hidden="true"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
  <h2 class="plan-h"><span>01</span>{e(t['s1'])}</h2>
  <div class="field"><label for="p-name">{e(t['name'])}</label><input type="text" id="p-name" name="name" autocomplete="name" required><p class="err">{e(t['err_name'])}</p></div>
  <div class="two" id="p-contact">
    <div class="field"><label for="p-email">{e(t['email'])}</label><input type="email" id="p-email" name="email" autocomplete="email" dir="ltr"></div>
    <div class="field"><label for="p-wa">{e(t['whatsapp'])}</label><input type="tel" id="p-wa" name="whatsapp" autocomplete="tel" placeholder="{e(fm['phone_placeholder'])}" dir="ltr"></div>
  </div>
  <p class="err" id="p-contact-err">{e(t['err_contact'])}</p>
  <div class="field"><label for="p-from">{e(t['from'])}{opt}</label><input type="text" id="p-from" name="from" autocomplete="country-name"></div>

  <h2 class="plan-h"><span>02</span>{e(t['s2'])}</h2>
  <div class="two">
    <div class="field"><label for="p-arrive">{e(t['arrive'])}{opt}</label><input type="date" id="p-arrive" name="arriving"></div>
    <div class="field"><label for="p-depart">{e(t['depart'])}{opt}</label><input type="date" id="p-depart" name="leaving"></div>
  </div>
  <div class="two">
    <div class="field"><label for="p-stay">{e(t['stay'])}{opt}</label><input type="text" id="p-stay" name="staying" placeholder="{e(t['stay_ph'])}"></div>
    <div class="field"><label for="p-people">{e(t['people'])}</label><select id="p-people" name="people">{people}</select></div>
  </div>
  {group('group', 'group', 'radio')}
  {group('occasion', 'occasion')}

  <h2 class="plan-h"><span>03</span>{e(t['s3'])}</h2>
  {group('food', 'food')}
  {group('drinks', 'drinks')}
  {group('nights', 'nights')}
  {group('pace', 'pace', 'radio')}
  {group('budget', 'budget', 'radio')}
  <div class="field"><label for="p-diet">{e(t['diet'])}{opt}</label><input type="text" id="p-diet" name="diet" placeholder="{e(t['diet_ph'])}"></div>

  <h2 class="plan-h"><span>04</span>{e(t['s4'])}</h2>
  {group('touches', 'touches')}
  <div class="field"><label for="p-dream">{e(t['dream'])}{opt}</label><textarea id="p-dream" name="dream" rows="4" placeholder="{e(t['dream_ph'])}"></textarea></div>
  <div class="field"><label for="p-avoid">{e(t['avoid'])}{opt}</label><input type="text" id="p-avoid" name="avoid"></div>

  <button class="btn btn-gold wide" type="submit">{e(t['submit'])}</button>
  <p class="fine">{e(t['privacy'])}</p>
</form>
</div></div></section>"""

def plan_thanks(c):
    t = pl(c); q = c["concierge"]
    return f"""<section class="lux-hero short"><div class="lux-dust" aria-hidden="true"></div><div class="wrap narrow center-text">
<div class="mark gold-mark">✓</div><h1>{e(t['ok_title'])}</h1><p class="lead">{e(t['ok_text'])}</p>
<div class="btn-row center"><a class="btn btn-gold" href="/{c['lang']}/">{e(c['form']['thanks_home'])}</a><a class="btn btn-glass" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(q['wa'])}</a></div></div></section>"""

def plan_band(c):
    t = pl(c)
    return f"""<section class="lux-sec plan-band"><div class="wrap"><div class="plan-band-in reveal">
  <div><h2>{e(t['band_title'])}</h2><p>{e(t['band_text'])}</p></div>
  <a class="btn btn-gold magnetic" href="/{c['lang']}/plan/">{e(t['band_button'])} {ARROW}</a>
</div></div></section>"""

def load():
    langs = []
    for f in sorted(os.listdir(os.path.join(HERE, "content"))):
        if f.endswith(".json"):
            langs.append(json.load(open(os.path.join(HERE, "content", f), encoding="utf-8")))
    langs.sort(key=lambda c: c["lang"] != "en")
    only = os.environ.get("CONCIERGE_LANGS")   # e.g. "en" for a quick local preview; the real build uses every language
    return [c for c in langs if c["lang"] in only.split(",")] if only else langs

def plans(c):
    p = c["plans"]
    cards = []
    for i, (title, mood, steps, keys) in enumerate(p["items"] + lx(c)["plans_extra"]):
        icons = "".join(svc_icon(k) for k in keys[:3])
        st = "".join(f"<li>{e(x)}</li>" for x in steps)
        prefill = p["prefill"].replace("{title}", title)
        cards.append(f"""<article class="plan reveal" style="--d:{i}" tabindex="0" aria-label="{e(title)}">
  <div class="plan-inner">
    <div class="plan-face plan-front"><div class="plan-glow" aria-hidden="true"></div><span class="plan-n">{str(i + 1).zfill(2)}</span>
      <div class="plan-icons">{icons}</div><div class="plan-art" aria-hidden="true">{svc_icon(["tables", "helicopter", "transfers", "nightlife", "tables", "restaurants"][i % 6])}</div><h3>{e(title)}</h3><p>{e(mood)}</p><span class="plan-hint">{e(p['hint'])} ↻</span></div>
    <div class="plan-face plan-back"><h3>{e(title)}</h3><ol>{st}</ol>
      <a class="btn btn-gold wide plan-ask" href="#request" data-services="{' '.join(keys)}" data-prefill="{e(prefill)}">{e(p['back'])}</a></div>
  </div>
</article>""")
    return f"""<section class="lux-sec lux-plans" id="plans"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(p['eyebrow'])}</p><h2>{e(p['title'])}</h2><p class="lead">{e(p['text'])}</p></div>
  <div class="plan-grid">{"".join(cards)}</div>
</div></section>"""

def stars(n):
    return '<span class="stars-show" aria-label="' + f"{n}/5" + '">' + STAR * n + "</span>"

def reviews(c):
    r = c["reviews"]; fm = c["form"]
    lst = [(x.get("rating"), x["text"], x["name"], x.get("from", ""), x.get("service", ""), x.get("date", "")) for x in r["list"]]
    sample = SAMPLE and not lst
    if sample: lst = [x + ("",) for x in SAMPLE_REVIEWS]
    if lst:
        cards = "".join(f"""<figure class="rev reveal" style="--d:{i % 3}">{'<span class="rev-example">' + e(r['example']) + '</span>' if sample else ''}{stars(n) if n else '<span class="rev-q" aria-hidden="true">“</span>'}
  <blockquote lang="en">{("“" + e(t) + "”") if n else e(t)}</blockquote><figcaption><strong>{e(nm)}</strong><span>{e(fr)}</span>{('<time class="rev-date">' + e(dt) + '</time>') if dt else ''}{('<em>' + e(sv) + '</em>') if sv else ''}</figcaption></figure>""" for i, (n, t, nm, fr, sv, dt) in enumerate(lst))
        rated = [x[0] for x in lst if x[0]]
        avg = sum(rated) / len(rated) if rated else 0
        top = "" if sample or not rated else f'<p class="rev-avg">{stars(round(avg))} <span>{avg:.1f}/5 · {len(rated)}</span></p>'
        body = f'{top}<div class="rev-grid">{cards}</div>'
    else:
        body = f"""<div class="rev-empty reveal"><span class="rev-empty-stars">{STAR * 5}</span><h3>{e(r['empty_title'])}</h3><p>{e(r['empty_text'])}</p></div>"""
    opts = "".join(f'<option value="{e(t)}">{e(t)}</option>' for _, t, _ in c["concierge"]["services"]) + f'<option value="{e(r["other"])}">{e(r["other"])}</option>'
    starin = "".join(f'<input type="radio" id="rstar{i}" name="rating" value="{i}"><label for="rstar{i}" title="{i}/5">{STAR}<span class="sr">{i}/5</span></label>' for i in range(5, 0, -1))
    js = {k: r[k] for k in ("err_rating", "err_text", "err_name", "sending", "err_send", "ok_text")}
    return f"""<section class="lux-sec lux-reviews" id="reviews"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(r['eyebrow'])}</p><h2>{e(r['title'])}</h2><p class="lead">{e(r['text'])}</p></div>
  {body}
  <div class="rev-cta reveal"><button class="btn btn-gold magnetic" type="button" data-open-review aria-expanded="false" aria-controls="review-box">{STAR} {e(r['button'])}</button></div>
  <div class="form-card lux-card rev-box" id="review-box" hidden>
  <form id="creview-form" name="concierge-review" method="POST" action="/{c['lang']}/review-thanks/" data-netlify="true" netlify-honeypot="company" novalidate>
    <input type="hidden" name="form-name" value="concierge-review"><input type="hidden" name="language" value="{c['lang']}">
    <p class="hp" aria-hidden="true"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
    <script type="application/json" id="creview-text">{json.dumps(js, ensure_ascii=False)}</script>
    <h3 class="rev-form-title">{e(r['form_title'])}</h3>
    <div class="field"><label for="r-service">{e(r['which'])}</label><select id="r-service" name="service">{opts}</select></div>
    <div class="field" id="rrating-field"><span class="label">{e(r['rating'])}</span><div class="stars" role="radiogroup" aria-label="{e(r['rating'])}">{starin}</div><p class="err">{e(r['err_rating'])}</p></div>
    <div class="field"><label for="r-text">{e(r['text_label'])}</label><textarea id="r-text" name="review" rows="5" placeholder="{e(r['text_ph'])}"></textarea><p class="err">{e(r['err_text'])}</p></div>
    <div class="two">
      <div class="field"><label for="r-name">{e(r['name'])}</label><input type="text" id="r-name" name="name" autocomplete="given-name"><p class="err">{e(r['err_name'])}</p></div>
      <div class="field"><label for="r-from">{e(r['from'])} <span class="opt">{e(fm['optional'])}</span></label><input type="text" id="r-from" name="from" placeholder="{e(r['from_ph'])}"></div>
    </div>
    <div class="field"><label for="r-email">{e(r['email'])} <span class="opt">{e(fm['optional'])}</span></label><input type="email" id="r-email" name="email" autocomplete="email" dir="ltr"><p class="hint">{e(r['email_hint'])}</p></div>
    <div class="field"><label class="consent"><input type="checkbox" name="may_publish" value="yes" checked> {e(r['consent'])}</label></div>
    <button class="btn btn-gold wide" type="submit">{e(r['submit'])}</button>
    <div class="form-status" id="creview-status" role="alert"></div>
    <p class="fine">{e(r['fine'])}</p>
  </form>
  <div class="success" id="creview-success" role="status" aria-live="polite"><div class="mark">✓</div><h2>{e(r['ok_title'])}</h2><p class="lead" data-ok></p></div>
  </div>
</div></section>"""

CLUB_COLORS = {"caramelo": "#8A5A1C", "costa7070": "#8C4A3A", "tequila": "#7A2348", "jet": "#1F4E6B", "bananna": "#5E5E1E",
               "afrika": "#7A4A2A", "moscu": "#3D3A7A", "cruza": "#1F5A3D", "mobydick": "#24525C"}

def clubs(c):
    k = c["clubs"]; tiers = []
    for t in k["tiers"]:
        cards = []
        for cl in t["clubs"]:
            prefill = k["prefill"].replace("{club}", cl["name"])
            area = f'<span class="club-area">{e(cl["area"])}</span>' if cl["area"] else ""
            cards.append(f"""<article class="club reveal">
  <span class="club-tile" style="--c:{CLUB_COLORS[cl['id']]}" aria-hidden="true">{e(cl['name'][0])}</span>
  <div class="club-text">
    <div class="club-top"><h4>{e(cl['name'])}</h4><span class="club-price">{t['price']}</span></div>
    {area}<p>{e(cl['line'])}</p>
    <a class="club-ask plan-ask" href="#request" data-services="tables" data-prefill="{e(prefill)}">{e(k['button'])} <span aria-hidden="true">→</span></a>
  </div>
</article>""")
        tiers.append(f"""<div class="club-tier tier-{t['key']}">
  <div class="club-tier-head reveal"><span class="club-tier-price">{t['price']}</span><h3>{e(t['label'])}</h3><span class="club-tier-line" aria-hidden="true"></span></div>
  <div class="club-row">{"".join(cards)}</div>
</div>""")
    return f"""<section class="lux-sec lux-clubs" id="clubs"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(k['eyebrow'])}</p><h2>{e(k['title'])}</h2><p class="lead">{e(k['text'])}</p></div>
  {"".join(tiers)}
  <p class="club-note reveal">{e(k['note'])}</p>
</div></section>"""

def city_tips(c):
    t = c["tips"]
    cards = "".join(f"""<li class="ctip reveal" style="--d:{i % 3}"><span class="ctip-ic">{tip_icon(k)}</span><div><h3>{e(title)}{(' <span class="ctip-tag">' + e(t['night']) + '</span>') if night else ''}</h3><p>{e(text)}</p></div></li>""" for i, (k, title, text, night) in enumerate(t["items"]))
    return f"""<section class="lux-sec lux-tips" id="tips"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p></div>
  <ul class="ctips">{cards}</ul>
</div></section>"""

def faq(c):
    f = c["faq"]
    items = "".join(f'<details class="reveal"><summary>{e(q)}<span aria-hidden="true">+</span></summary><p>{e(a)}</p></details>' for q, a in f["items"])
    return f"""<section class="lux-sec lux-faq" id="faq"><div class="wrap faq2">
  <div class="head reveal"><p class="eyebrow gold">{e(f['eyebrow'])}</p><h2>{e(f['title'])}</h2></div>
  <div class="faq-list">{items}</div>
</div></section>"""

def daniel_img(c, cls, sizes, w=640):
    """Daniel's portrait (the same photo as the workshop sites)."""
    t = PEOPLE.DANIEL[c["lang"]]; src = PEOPLE.DANIEL_PHOTO
    srcset = ", ".join(f"{e(src.format(w=x))} {x}w" for x in (256, 640, 1080))
    return f'<img class="{cls}" src="{e(src.format(w=w))}" srcset="{srcset}" sizes="{sizes}" alt="{e(t["alt"])}" width="640" height="960">'

def head(eyebrow, title, text="", cls=""):
    eb = f'<p class="eyebrow gold">{e(eyebrow)}</p>' if eyebrow else ""
    tx = f'<p class="lead">{e(text)}</p>' if text else ""
    return f'<div class="head reveal {cls}">{eb}<h2>{e(title)}</h2>{tx}</div>'

def hero(c):
    q = c["concierge"]
    trust = "".join(f'<li>{ui_icon(k)}<span>{e(t)}</span></li>' for k, t in c["strip"])
    return f"""<section class="lux-hero hero2" id="top"><div class="lux-dust" aria-hidden="true"></div>
  <div class="wrap hero2-grid">
    <div class="hero2-text">
      <p class="hero2-by">{daniel_img(c, "hero2-avatar", "56px", 256)}<span><strong>Daniel Manticof</strong>{e(q['by_role'])}</span></p>
      <p class="eyebrow gold">{e(q['eyebrow'])}</p>
      <h1>{e(q['h1'])}</h1>
      <p class="lead">{e(q['lead'])}</p>
      <div class="btn-row"><a class="btn btn-gold" href="#request">{e(q['primary'])}</a><a class="btn btn-glass" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(q['wa'])}</a></div>
      <ul class="hero-trust">{trust}</ul>
    </div>
    <figure class="hero2-photo">{daniel_img(c, "", "(max-width: 1100px) 38vw, 420px")}
      <figcaption><strong>Daniel Manticof</strong><span>{e(q['by_role'])}</span></figcaption></figure>
  </div>
</section>"""

def services(c):
    q = c["concierge"]
    cards = "".join(
        f'<a class="svc2 reveal" style="--d:{i % 3}" href="#request" data-service="{k}" id="svc-{k}"><span class="svc2-ic">{svc_icon(k)}</span>'
        f'<span class="svc2-tx"><strong>{e(t)}</strong><small>{e(p)}</small></span><span class="svc2-go" aria-hidden="true">{ARROW}</span></a>'
        for i, (k, t, p) in enumerate(q["services"]))
    return f"""<section class="lux-sec" id="services"><div class="wrap">
  {head(q['services_eyebrow'], q['services_title'], q['services_text'])}
  <div class="svc2-grid">{cards}</div>
</div></section>"""

def privacy_card(c, full=False):
    t = c["privacy"]
    pts = "".join(f'<li>{ui_icon("check")}<span>{e(x)}</span></li>' for x in t["points"])
    info = f'<div class="priv-info"><h4>{e(t["info_title"])}</h4><p>{e(t["info_text"])}</p></div>' if full else ""
    return f"""<div class="priv-card reveal" id="privacy"><span class="priv-ic">{ui_icon('lock')}</span>
  <h3>{e(t['title'])}</h3><p>{e(t['text'])}</p><ul class="priv-list">{pts}</ul>{info}</div>"""

def personal(c):
    t = c["pp"]; L = c["lang"]
    return f"""<section class="lux-sec pp-sec" id="about"><div class="wrap pp-grid">
  <div class="pp-text reveal"><p class="eyebrow gold">{e(t['eyebrow'])}</p><h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p>
    <a class="link-go" href="/{L}/about/">{e(t['more'])} {ARROW}</a></div>
  {privacy_card(c)}
</div></section>"""

def how(c):
    q = c["concierge"]
    steps = "".join(f'<li class="reveal" style="--d:{i}"><span class="n">{i + 1}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for i, (a, b) in enumerate(q["how"]))
    return f"""<section class="lux-sec lux-how" id="how"><div class="wrap">
  {head(q['how_eyebrow'], q['how_title'])}
  <ol class="how2">{steps}</ol>
</div></section>"""

EXPLORE = [("dining", "dining/", lambda: svc_icon("restaurants")), ("nights", "nights/", lambda: svc_icon("nightlife")),
           ("plans", "plans/", lambda: ui_icon("plans")), ("about", "about/", lambda: ui_icon("shield"))]

def explore(c):
    t = c["explore"]; L = c["lang"]
    cards = "".join(f"""<a class="ex-card reveal" style="--d:{i}" href="/{L}/{href}"><span class="ex-ic">{ic()}</span>
  <h3>{e(t['items'][k][0])}</h3><p>{e(t['items'][k][1])}</p><span class="ex-go">{e(t['open'])} {ARROW}</span></a>""" for i, (k, href, ic) in enumerate(EXPLORE))
    return f"""<section class="lux-sec" id="explore"><div class="wrap">
  {head(t['eyebrow'], t['title'])}
  <div class="ex-grid">{cards}</div>
</div></section>"""

def request_form(c):
    q = c["concierge"]; fm = c["form"]; L = c["lang"]
    checks = "".join(f'<label class="svc-check"><input type="checkbox" name="services" value="{e(t)}" data-key="{k}"><span>{svc_icon(k)}{e(t)}</span></label>' for k, t, _ in q["services"])
    people = "".join(f'<option value="{v}"{" selected" if v == "2" else ""}>{v}</option>' for v in [str(i) for i in range(1, 13)] + ["13+"])
    js = {k: q[k] for k in ("err_details", "err_name", "err_contact", "sending", "err_send", "ok_text")}
    return f"""<section class="lux-sec lux-form-sec" id="request"><div class="wrap req-grid">
  <div class="req-side reveal">
    <p class="eyebrow gold">{e(q['form_eyebrow'])}</p><h2>{e(q['form_title'])}</h2><p class="lead">{e(q['form_text'])}</p>
    <div class="req-alt req-talk"><h3>{e(q['form_alt_title'])}</h3><p>{e(q['form_alt_text'])}</p>
      <a class="btn btn-glass btn-sm" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(q['wa'])}</a>
      {mail_link()}</div>
    <div class="req-alt req-plan"><a class="link-go" href="/{L}/plan/">{e(pl(c)['form_link'])} {ARROW}</a></div>
  </div>
  <div class="form-card lux-card">
  <form id="concierge-form" name="concierge" method="POST" action="/{L}/thanks/" data-netlify="true" netlify-honeypot="company" novalidate>
    <input type="hidden" name="form-name" value="concierge"><input type="hidden" name="language" value="{L}">
    <p class="hp" aria-hidden="true"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
    <script type="application/json" id="concierge-text">{json.dumps(js, ensure_ascii=False)}</script>
    <div class="field"><span class="label">{e(q['f_services'])}</span><div class="svc-checks">{checks}</div></div>
    <div class="two">
      <div class="field"><label for="c-date">{e(q['f_date'])} <span class="opt">{e(fm['optional'])}</span></label><input type="date" id="c-date" name="date"></div>
      <div class="field"><label for="c-people">{e(q['f_people'])}</label><select id="c-people" name="people">{people}</select></div>
    </div>
    <div class="field"><label for="c-details">{e(q['f_details'])}</label><textarea id="c-details" name="details" rows="5" placeholder="{e(q['f_details_ph'])}" required></textarea><p class="err">{e(q['err_details'])}</p></div>
    <div class="field"><label for="c-name">{e(fm['name'])}</label><input type="text" id="c-name" name="name" autocomplete="name" required><p class="err">{e(q['err_name'])}</p></div>
    <div class="two" id="c-contact">
      <div class="field"><label for="c-email">{e(fm['email'])}</label><input type="email" id="c-email" name="email" autocomplete="email" dir="ltr"></div>
      <div class="field"><label for="c-phone">{e(fm['phone'])}</label><input type="tel" id="c-phone" name="whatsapp" autocomplete="tel" placeholder="{e(fm['phone_placeholder'])}" dir="ltr"></div>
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

# ---------- home: film opening, few words, plenty of space ----------
def ht(c): return _deep(c["lang"], HT.HOME[c["lang"]])

def pic(url, cls, sizes, alt="", lazy=True):
    ss = ", ".join(f"{e(url.format(w=w))} {w}w" for w in (800, 1280, 1920))
    return f'<img class="{cls}" src="{e(url.format(w=1280))}" srcset="{ss}" sizes="{sizes}" alt="{e(alt)}"{" loading=lazy" if lazy else " fetchpriority=high"}>'

def film_hero(c):
    t = ht(c); q = c["concierge"]
    return f"""<section class="lux-hero film" id="top">
  <div class="film-bg" aria-hidden="true">{pic(HT.FILM['poster'], "film-poster", "(max-width: 800px) 180vw, 100vw", lazy=False)}<video class="film-video" muted loop playsinline preload="none" data-src="{HT.FILM['video']}"></video></div>
  <div class="film-text"><h1>{e(t['h1'])}</h1><p>{e(t['sub'])}</p>
    <a class="film-btn" href="#about">{e(t['meet'])}</a></div>
  <button class="film-pause" type="button" hidden data-pause="{e(t['pause'])}" data-play="{e(t['play'])}" aria-label="{e(t['pause'])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M8 5v14M16 5v14"/><path class="i-play" d="M8 5l11 7-11 7Z"/></svg></button>
</section>"""

def founder(c):
    t = c["pp"]; L = c["lang"]; q = c["concierge"]
    return f"""<section class="calm" id="about"><div class="wrap founder">
  <figure class="reveal">{daniel_img(c, "", "(max-width: 800px) 80vw, 400px")}</figure>
  <div class="reveal"><h2>{e(t['title'])}</h2><p class="calm-lead">{e(t['text'])}</p>
    <p class="calm-links"><a class="line-link" href="/{L}/about/">{e(t['more'])}</a><a class="line-link" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{e(q['wa'])}</a></p></div>
</div></section>"""

def service_list(c):
    q = c["concierge"]
    rows = "".join(f'<li class="reveal"><a href="#request" data-service="{k}" id="svc-{k}"><strong>{e(t)}</strong><span>{e(p)}</span></a></li>' for k, t, p in q["services"])
    return f"""<section class="calm" id="services"><div class="wrap">
  <h2 class="calm-h reveal">{e(q['services_title'])}</h2><ul class="svc-lines">{rows}</ul></div></section>"""

def promise(c):
    return f"""<section class="dusk">{pic(HT.FILM['dusk'], "dusk-img", "100vw")}<p class="reveal">{e(c['concierge']['how'][1][1])}</p></section>"""

def story(c):
    t = ht(c)
    beats = "".join(f'<li class="reveal" style="--d:{i}"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(t["story"]))
    return f"""<section class="calm client-story" id="story"><div class="wrap">
  <h2 class="calm-h reveal">{e(t['story_title'])}</h2><ol class="beats">{beats}</ol>
  <p class="calm-links reveal"><a class="line-link" href="#reviews">{e(t['story_more'])}</a></p></div></section>"""

def discreet(c):
    t = c["privacy"]; L = c["lang"]; x = c["explore"]["items"]
    links = "".join(f'<li><a href="/{L}/{h}">{e(x[k][0])}</a></li>' for k, h, _ in EXPLORE[:3])
    return f"""<section class="calm discreet" id="privacy"><div class="wrap reveal"><h2>{e(t['title'])}</h2><p class="calm-lead">{e(t['text'])}</p></div>
  <nav class="wrap big-links reveal" aria-label="{e(c['explore']['eyebrow'])}"><ul>{links}</ul></nav></section>"""

def page(c):
    return f"""
{film_hero(c)}
{founder(c)}
{service_list(c)}
{promise(c)}
{story(c)}
{reviews(c)}
{discreet(c)}
{request_form(c)}"""

def sub_hero(c, key):
    t = c["pages"][key]
    return f"""<section class="lux-hero short sub-hero"><div class="lux-dust" aria-hidden="true"></div><div class="wrap">
  <p class="eyebrow gold">{e(t['eyebrow'])}</p><h1>{e(t['h1'])}</h1><p class="lead">{e(t['lead'])}</p>
</div></section>"""

def tables_note(c):
    tn = c["concierge"]["tables_note"]
    return f'<div class="lux-note reveal"><span class="lux-note-ic">{svc_icon("tables")}</span><div><h3>{e(tn["title"])}</h3><p>{e(tn["text"])}</p></div></div>'

def nights_page(c):
    return f"""{sub_hero(c, 'nights')}
{clubs(c).replace(f'<p class="lead">{e(c["clubs"]["text"])}</p>', '', 1).replace('<p class="club-note', tables_note(c) + '<p class="club-note', 1)}
{routes(c)}
{request_form(c)}"""

def plans_page(c):
    return f"""{sub_hero(c, 'plans')}
{plans(c)}
{plan_band(c)}
{city_tips(c)}
{request_form(c)}"""

def about_page(c):
    t = c["privacy"]
    return f"""{sub_hero(c, 'about')}
{meet_daniel(c)}
<section class="lux-sec priv-sec"><div class="wrap narrow">{privacy_card(c, full=True)}</div></section>
{circle(c)}
{how(c)}
{faq(c)}
{request_form(c)}"""

def review_thanks(c):
    r = c["reviews"]
    return f"""<section class="lux-hero short"><div class="lux-dust" aria-hidden="true"></div><div class="wrap narrow center-text">
<div class="mark gold-mark">✓</div><h1>{e(r['ok_title'])}</h1><p class="lead">{e(r['ok_plain'])}</p>
<div class="btn-row center"><a class="btn btn-gold" href="/{c['lang']}/">{e(c['form']['thanks_home'])}</a></div></div></section>"""

def thanks(c):
    q = c["concierge"]
    return f"""<section class="lux-hero short"><div class="lux-dust" aria-hidden="true"></div><div class="wrap narrow center-text">
<div class="mark gold-mark">✓</div><h1>{e(q['ok_title'])}</h1><p class="lead">{e(q['ok_plain'])}</p>
<div class="btn-row center"><a class="btn btn-gold" href="/{c['lang']}/">{e(c['form']['thanks_home'])}</a><a class="btn btn-glass" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(q['wa'])}</a></div></div></section>"""

def notfound(c):
    n = c["notfound"]
    return f"""<section class="lux-hero short"><div class="lux-dust" aria-hidden="true"></div><div class="wrap narrow center-text">
<p class="eyebrow gold">{e(n['eyebrow'])}</p><h1>{e(n['title'])}</h1>
<div class="btn-row center"><a class="btn btn-gold" href="/{c['lang']}/">{e(n['home'])}</a></div></div></section>"""

def shell(c, langs, path, title, desc, body, page_key="home", noindex=False, sub=""):
    q = c["concierge"]; L = c["lang"]
    canonical = f"{SITE_URL}/" + (path[:-len("index.html")] if path.endswith("index.html") else f"{L}/")   # each page points to itself
    alts = ""
    if page_key in ("home", "dining", "plan", "nights", "plans", "about"):
        alts = "".join(f'<link rel="alternate" hreflang="{l.get("html_lang", l["lang"])}" href="{SITE_URL}/{l["lang"]}/{sub}">' for l in langs) + f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/en/{sub}">'
    names = {"en": "English", "es": "Español", "fr": "Français", "pt": "Português", "ru": "Русский", "zh": "中文"}
    word = {"en": "Language", "es": "Idioma", "fr": "Langue", "pt": "Idioma", "ru": "Язык", "zh": "语言"}[L]
    items = "".join(f'<li><a href="/{l["lang"]}/{sub}" lang="{l.get("html_lang", l["lang"])}" hreflang="{l.get("html_lang", l["lang"])}"{" aria-current=true" if l["lang"] == L else ""}>{names[l["lang"]]}</a></li>' for l in langs)
    switch = f'''<details class="lang-menu"><summary aria-label="{word}: {names[L]}"><svg class="lm-globe" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.9 5.6 3.9 9s-1.3 6.4-3.9 9c-2.6-2.6-3.9-5.6-3.9-9S9.400 5.600 12 3Z"/></svg><span class="lm-name">{names[L]}</span><span class="lm-code" aria-hidden="true">{c.get("lang_label", L.upper())}</span><svg class="lm-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><ul>{items}</ul></details>'''
    home = f"/{L}/"
    n = c["nav2"]
    links = [("services", f"{home}#services"), ("dining", f"{home}dining/"), ("nights", f"{home}nights/"), ("plans", f"{home}plans/"), ("about", f"{home}about/")]
    nav = "".join(f'<a href="{h}"{" aria-current=page" if page_key == k else ""}>{e(n[k])}</a>' for k, h in links)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    fonts = ("https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..400&family=Inter:wght@400;500;600"
             + ("&family=Rubik:wght@300..700&family=Heebo:wght@300..700" if c["dir"] == "rtl" else "") + "&display=swap")
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Felix Concierge", "description": q["description"],
          "url": f"{SITE_URL}/{L}/", "image": OG_IMAGE, "telephone": "+" + WA, "email": EMAIL,
          "address": {"@type": "PostalAddress", "addressLocality": "Buenos Aires", "addressCountry": "AR"},
          "openingHours": "Mo-Su 00:00-23:59", "sameAs": [f"https://instagram.com/{IG}", "https://www.linkedin.com/company/felixconcierge/"]}
    ld_tag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' if page_key == "home" else ""
    v = "?v=" + ASSET_VERSION
    doc = f"""<!DOCTYPE html>
<html lang="{c.get('html_lang', L)}" dir="{c['dir']}" class="no-js" data-assets="/assets/">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(short_title(title))}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
{alts}
{robots}<meta property="og:type" content="website"><meta property="og:site_name" content="Felix Concierge">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{c['locale']}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0D0E12">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css{v}"><link rel="stylesheet" href="/assets/concierge.css{v}">
<script>document.documentElement.classList.replace('no-js','js')</script>
{ld_tag}</head>
<body class="page-concierge concierge-site{" film-home" if page_key == "home" else ""}">
<div class="progress" aria-hidden="true"></div>
<a class="skip" href="#main">{e(c['skip'])}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="{home}" aria-label="{e(c['logo_label'])}"><span class="l1">Felix</span><span class="l2">Concierge</span></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <div class="header-actions">{switch}<a class="btn btn-gold btn-sm hide-m" href="{home}#request">{e(q['bar_button'])}</a>
      <button class="menu-btn" aria-expanded="false" aria-controls="mnav" data-open="{e(c['menu'])}" data-close="{e(c['close'])}"><span class="burger" aria-hidden="true"></span><span class="sr">{e(c['menu'])}</span></button></div>
  </div>
  <nav class="mnav" id="mnav" aria-label="Mobile">{nav}<a class="btn btn-gold wide" href="{home}#request">{e(q['primary'])}</a></nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer lux-footer">
  <div class="wrap lux-foot-grid">
    <div>
      <a class="logo" href="{home}"><span class="l1">Felix</span><span class="l2">Concierge</span></a>
      <p class="lux-foot-tag">{e(c['tagline'])}</p>
    </div>
    <nav class="foot-links" aria-label="{e(c['explore']['eyebrow'])}">
      <h2>{e(c['explore']['eyebrow'])}</h2>
      <a href="{home}#services">{e(c['nav2']['services'])}</a><a href="{home}dining/">{e(c['nav2']['dining'])}</a><a href="{home}nights/">{e(c['nav2']['nights'])}</a>
      <a href="{home}plans/">{e(c['nav2']['plans'])}</a><a href="{home}about/">{e(c['nav2']['about'])}</a><a href="{home}about/#privacy">{e(c['privacy']['eyebrow'])}</a>
    </nav>
    <div>
      <h2>{e(c['contact_title'])}</h2><p>{e(c['contact_text'])}</p>
      <ul class="contact-list"><li><a href="{wa(q['wa_text'])}" target="_blank" rel="noopener" dir="ltr">{WA_ICON} {WA_DISPLAY}</a></li><li>{mail_link()}</li><li><a href="https://instagram.com/{IG}" target="_blank" rel="noopener" dir="ltr">@{IG}</a></li><li><a href="https://www.linkedin.com/company/felixconcierge/" target="_blank" rel="noopener" aria-label="Felix Concierge, LinkedIn">LinkedIn</a></li></ul>
      <p class="fine">{e(c.get('city', 'Buenos Aires'))} · {e(c['hours'])}</p>
    </div>
  </div>
  <div class="wrap foot-base"><span>{e(c['copyright'])}</span></div>
</footer>
<div class="mbar lux-bar"><span>{e(q['bar_note'])}</span><a class="btn btn-gold btn-sm" href="{home}#request">{e(q['bar_button'])}</a><a class="mbar-wa" href="{wa(q['wa_text'])}" target="_blank" rel="noopener" aria-label="{e(c['wa_label'])}">{WA_ICON}</a></div>
<a class="wa-float" href="{wa(q['wa_text'])}" target="_blank" rel="noopener" aria-label="{e(c['wa_label'])}">{WA_ICON}</a>
<script src="/assets/site.js{v}" defer></script>
<script src="/assets/concierge.js{v}" defer></script>
</body>
</html>
"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    open(full, "w", encoding="utf-8").write(doc)

# ---------------- build ----------------
if os.path.exists(OUT): shutil.rmtree(OUT)
if os.path.isdir(os.path.join(HERE, "media")): shutil.copytree(os.path.join(HERE, "media"), os.path.join(OUT, "media"))
os.makedirs(os.path.join(OUT, "assets"))
for f in ("site.css", "site.js", "concierge.css", "concierge.js"):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "assets", f))
# Forms must be sent to a real page: "/" only forwards to /en/, and Netlify loses a form that is sent to a forwarded address.
# site.js is shared with the other sites, so only the concierge copy is changed here.
_js = open(os.path.join(HERE, "site.js"), encoding="utf-8").read()
for _form, _var in (("cf", "new URLSearchParams(new FormData(cf))"), ("rf", "new URLSearchParams(new FormData(rf))")):
    _i = _js.index("fetch('/', {", _js.index(_var))
    _js = _js[:_i] + f"fetch({_form}.getAttribute('action'), {{" + _js[_i + len("fetch('/', {"):]
open(os.path.join(OUT, "assets", "site.js"), "w", encoding="utf-8").write(_js)
for f in ("og.jpg",):
    if os.path.exists(os.path.join(HERE, f)): shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0D0E12"/><text x="32" y="45" font-family="Georgia,serif" font-size="38" text-anchor="middle" fill="#E8CD8E">F</text></svg>')

LANGS = load()
for c in LANGS:
    q = c["concierge"]
    shell(c, LANGS, f"{c['lang']}/index.html", q["title"], q["description"], page(c))
    d = lx(c)["dn"]
    shell(c, LANGS, f"{c['lang']}/dining/index.html", d["title"], d["description"], dining_page(c), page_key="dining", sub="dining/")
    for key, fn in (("nights", nights_page), ("plans", plans_page), ("about", about_page)):
        pg = c["pages"][key]
        shell(c, LANGS, f"{c['lang']}/{key}/index.html", pg["title"], pg["description"], fn(c), page_key=key, sub=f"{key}/")
    pt_ = pl(c)
    shell(c, LANGS, f"{c['lang']}/plan/index.html", pt_["title"], pt_["description"], plan_page(c), page_key="plan", sub="plan/")
    shell(c, LANGS, f"{c['lang']}/plan/thanks/index.html", pt_["ok_title"] + " · Felix Concierge", pt_["ok_text"], plan_thanks(c), page_key="thanks", noindex=True)
    shell(c, LANGS, f"{c['lang']}/thanks/index.html", q["ok_title"] + " · Felix Concierge", q["ok_plain"], thanks(c), page_key="thanks", noindex=True)
    shell(c, LANGS, f"{c['lang']}/review-thanks/index.html", c["reviews"]["ok_title"] + " · Felix Concierge", c["reviews"]["ok_plain"], review_thanks(c), page_key="thanks", noindex=True)
EN = LANGS[0]
shell(EN, LANGS, "404.html", EN["notfound"]["title"] + " · Felix Concierge", EN["notfound"]["text"], notfound(EN), page_key="404", noindex=True)

today = date.today().isoformat()
with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for c in LANGS: fh.write(f"  <url><loc>{SITE_URL}/{c['lang']}/</loc><lastmod>{today}</lastmod></url>\n")
    for c in LANGS: fh.write(f"  <url><loc>{SITE_URL}/{c['lang']}/dining/</loc><lastmod>{today}</lastmod></url>\n")
    for sub in ("nights/", "plans/", "about/", "plan/"):
        for c in LANGS: fh.write(f"  <url><loc>{SITE_URL}/{c['lang']}/{sub}</loc><lastmod>{today}</lastmod></url>\n")
    fh.write("</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /*/thanks/\nDisallow: /*/review-thanks/\nDisallow: /*/plan/thanks/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
open(os.path.join(OUT, "_redirects"), "w").write("https://felix-concierge.netlify.app/*    https://felixconcierge.com/:splat    301!\nhttp://felix-concierge.netlify.app/*    https://felixconcierge.com/:splat    301!\n/    /en/    301\n/he    /en/    301\n/he/*    /en/    301\n")
open(os.path.join(OUT, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()\n/assets/*\n  Cache-Control: public, max-age=604800\n/media/*\n  Cache-Control: public, max-age=604800\n")
print("built", OUT, "| languages:", ",".join(c["lang"] for c in LANGS))
