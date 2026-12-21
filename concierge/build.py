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
SITE_URL = "https://felix-concierge.netlify.app"
OG_IMAGE = SITE_URL + "/og.jpg"
WA = "5491125816767"
WA_DISPLAY = "+54 9 11 2581-6767"
IG = "dannymantic"
SVC_KEYS = ["transfers", "restaurants", "entry", "tables", "nightlife", "flights", "helicopter", "boats", "tours"]
ASSET_VERSION = hashlib.sha1(b"".join(open(os.path.join(HERE, f), "rb").read() for f in ("site.css", "site.js", "concierge.css", "concierge.js"))).hexdigest()[:10]
e = html.escape

def short_title(t):
    """Search results cut titles at about 60 characters: drop the brand suffix when a title is too long."""
    head, sep, brand = t.rpartition(" · ")
    return head if sep and len(t) > 65 and brand.startswith("Felix") else t

def wa(text=None):
    return f"https://wa.me/{WA}" + (f"?text={urllib.parse.quote(text)}" if text else "")

def svc_icon(k):
    return f'<svg class="svc-ic" viewBox="0 0 24 24" aria-hidden="true">{SVC_ICONS[k]}</svg>'

UI_ICONS = {
  "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.3 7.5 9.5 4.3-1.2 7.5-4.9 7.5-9.5V6Z"/><path d="m8.8 12 2.2 2.2 4.2-4.4"/>',
  "card": '<rect x="2.5" y="5.5" width="19" height="13" rx="2.5"/><path d="M2.5 10h19M6.5 15h4"/>',
  "chat": '<path d="M20 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.2A8 8 0 1 1 20 12Z"/><path d="M8.5 11h7M8.5 14h4.5"/>',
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

def load():
    langs = []
    for f in sorted(os.listdir(os.path.join(HERE, "content"))):
        if f.endswith(".json"):
            langs.append(json.load(open(os.path.join(HERE, "content", f), encoding="utf-8")))
    langs.sort(key=lambda c: c["lang"] != "en")
    return langs

def ring(q):
    names = {k: t for k, t, _ in q["services"]}
    cards = "".join(f'<div class="ring-card" style="--i:{i}">{svc_icon(k)}<span>{e(names[k])}</span></div>' for i, k in enumerate(SVC_KEYS))
    return (f'<div class="ring-stage" data-ring role="img" aria-label="{e(q["ring_label"])}"><div class="ring-glow" aria-hidden="true"></div>'
            f'<div class="ring" style="--n:{len(SVC_KEYS)}">{cards}</div><div class="ring-floor" aria-hidden="true"></div>'
            f'<p class="ring-hint" aria-hidden="true">{e(q["hint"])}</p></div>')

def strip(c):
    items = "".join(f'<li>{ui_icon(k)}<span>{e(t)}</span></li>' for k, t in c["strip"])
    return f'<div class="lux-strip"><div class="wrap"><ul class="reveal">{items}</ul></div></div>'

def ribbon(c):
    names = [t for _, t, _ in c["concierge"]["services"]]
    row = "".join(f'<span>{e(n)}</span><i aria-hidden="true">✦</i>' for n in names)
    return f'<div class="lux-ribbon" aria-hidden="true"><div class="lux-ribbon-track">{row}{row}</div></div>'

def plans(c):
    p = c["plans"]
    cards = []
    for i, (title, mood, steps, keys) in enumerate(p["items"]):
        icons = "".join(svc_icon(k) for k in keys[:3])
        st = "".join(f"<li>{e(x)}</li>" for x in steps)
        prefill = p["prefill"].replace("{title}", title)
        cards.append(f"""<article class="plan reveal" style="--d:{i}" tabindex="0" aria-label="{e(title)}">
  <div class="plan-inner">
    <div class="plan-face plan-front"><div class="plan-glow" aria-hidden="true"></div><span class="plan-n">{str(i + 1).zfill(2)}</span>
      <div class="plan-icons">{icons}</div><div class="plan-art" aria-hidden="true">{svc_icon(["tables", "helicopter", "transfers"][i % 3])}</div><h3>{e(title)}</h3><p>{e(mood)}</p><span class="plan-hint">{e(p['hint'])} ↻</span></div>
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
    return f"""<section class="lux-sec lux-faq" id="faq"><div class="wrap narrow">
  <div class="head reveal"><p class="eyebrow gold">{e(f['eyebrow'])}</p><h2>{e(f['title'])}</h2></div>
  <div class="faq-list">{items}</div>
</div></section>"""

def final_cta(c):
    t = c["cta"]; q = c["concierge"]
    return f"""<section class="lux-final"><div class="lux-dust" aria-hidden="true"></div><div class="wrap narrow center-text reveal">
  <h2>{e(t['title'])}</h2><p class="lead">{e(t['text'])}</p>
  <div class="btn-row center"><a class="btn btn-gold magnetic" href="#request">{e(t['primary'])}</a><a class="btn btn-glass" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(q['wa'])}</a></div>
</div></section>"""

def page(c):
    q = c["concierge"]; fm = c["form"]
    cards = "".join(
        f'<article class="svc reveal" data-tilt style="--d:{i % 3}" id="svc-{k}"><div class="svc-top">{svc_icon(k)}<span class="svc-n">{str(i + 1).zfill(2)}</span></div>'
        f'<h3>{e(t)}</h3><p>{e(p)}</p><a class="svc-ask" href="#request" data-service="{k}">{e(q["ask"])} {ARROW}</a></article>'
        for i, (k, t, p) in enumerate(q["services"]))
    how = "".join(f'<li class="reveal"><span class="n">{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(q["how"]))
    checks = "".join(f'<label class="svc-check"><input type="checkbox" name="services" value="{e(t)}" data-key="{k}"><span>{svc_icon(k)}{e(t)}</span></label>' for k, t, _ in q["services"])
    people = "".join(f'<option value="{v}"{" selected" if v == "2" else ""}>{v}</option>' for v in [str(i) for i in range(1, 13)] + ["13+"])
    js = {k: q[k] for k in ("err_details", "err_name", "err_contact", "sending", "err_send", "ok_text")}
    tn = q["tables_note"]
    return f"""
<section class="lux-hero" id="top"><div class="lux-dust" aria-hidden="true"></div><div class="lux-spot" aria-hidden="true"></div>
  <div class="wrap lux-hero-grid">
    <div class="lux-hero-text">
      <p class="eyebrow gold reveal">{e(q['eyebrow'])}</p>
      <h1 data-words>{e(q['h1'])}</h1>
      <p class="lead reveal">{e(q['lead'])}</p>
      <div class="btn-row reveal"><a class="btn btn-gold magnetic" href="#request">{e(q['primary'])}</a><a class="btn btn-glass" href="{wa(q['wa_text'])}" target="_blank" rel="noopener">{WA_ICON} {e(q['wa'])}</a></div>
    </div>
    {ring(q)}
  </div>
</section>
{strip(c)}
{ribbon(c)}

<section class="lux-sec" id="services"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(q['services_eyebrow'])}</p><h2>{e(q['services_title'])}</h2><p class="lead">{e(q['services_text'])}</p></div>
  <div class="svc-grid">{cards}</div>
  <div class="lux-note reveal"><span class="lux-note-ic">{svc_icon('tables')}</span><div><h3>{e(tn['title'])}</h3><p>{e(tn['text'])}</p></div></div>
</div></section>

<section class="lux-sec lux-how" id="how"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(q['how_eyebrow'])}</p><h2>{e(q['how_title'])}</h2></div>
  <ol class="lux-steps">{how}</ol>
</div></section>
{clubs(c)}
{plans(c)}

<section class="lux-sec lux-form-sec" id="request"><div class="wrap narrow">
  <div class="head reveal"><p class="eyebrow gold">{e(q['form_eyebrow'])}</p><h2>{e(q['form_title'])}</h2><p class="lead">{e(q['form_text'])}</p></div>
  <div class="form-card lux-card reveal">
  <form id="concierge-form" name="concierge" method="POST" action="/{c['lang']}/thanks/" data-netlify="true" netlify-honeypot="company" novalidate>
    <input type="hidden" name="form-name" value="concierge"><input type="hidden" name="language" value="{c['lang']}">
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
</div></section>
{reviews(c)}
{city_tips(c)}
{faq(c)}
{final_cta(c)}"""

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

def shell(c, langs, path, title, desc, body, page_key="home", noindex=False):
    q = c["concierge"]; L = c["lang"]
    canonical = f"{SITE_URL}/" + (path[:-len("index.html")] if path.endswith("index.html") else f"{L}/")   # each page points to itself
    alts = ""
    if page_key == "home":
        alts = "".join(f'<link rel="alternate" hreflang="{l.get("html_lang", l["lang"])}" href="{SITE_URL}/{l["lang"]}/">' for l in langs) + f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/en/">'
    switch = '<div class="lang">' + "".join(f'<a href="/{l["lang"]}/" lang="{l.get("html_lang", l["lang"])}"{" aria-current=true" if l["lang"] == L else ""}>{l.get("lang_label", l["lang"].upper())}</a>' for l in langs) + "</div>"
    home = f"/{L}/"
    nav = "".join(f'<a href="{home}#{k}">{e(t)}</a>' for k, t in c["nav"])
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    fonts = ("https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..400&family=Inter:wght@400;500;600"
             + ("&family=Frank+Ruhl+Libre:wght@400;500&family=Assistant:wght@400;500;600" if c["dir"] == "rtl" else "") + "&display=swap")
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Felix Concierge", "description": q["description"],
          "url": f"{SITE_URL}/{L}/", "image": OG_IMAGE, "telephone": "+" + WA,
          "address": {"@type": "PostalAddress", "addressLocality": "Buenos Aires", "addressCountry": "AR"},
          "openingHours": "Mo-Su 00:00-23:59", "sameAs": [f"https://instagram.com/{IG}"]}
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
<script>document.documentElement.classList.replace('no-js','js');try{{if(sessionStorage.getItem('fc-intro'))document.documentElement.classList.add('seen');else sessionStorage.setItem('fc-intro','1')}}catch(e){{}}</script>
{ld_tag}</head>
<body class="page-concierge concierge-site">
<div class="lux-intro" aria-hidden="true"><span class="lux-intro-mark">F</span><span class="lux-intro-line"></span></div>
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
    <div>
      <h2>{e(c['contact_title'])}</h2><p>{e(c['contact_text'])}</p>
      <ul class="contact-list"><li><a href="{wa(q['wa_text'])}" target="_blank" rel="noopener" dir="ltr">{WA_ICON} {WA_DISPLAY}</a></li><li><a href="https://instagram.com/{IG}" target="_blank" rel="noopener" dir="ltr">@{IG}</a></li></ul>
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
os.makedirs(os.path.join(OUT, "assets"))
for f in ("site.css", "site.js", "concierge.css", "concierge.js"):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "assets", f))
for f in ("og.jpg",):
    if os.path.exists(os.path.join(HERE, f)): shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0D0E12"/><text x="32" y="45" font-family="Georgia,serif" font-size="38" text-anchor="middle" fill="#E8CD8E">F</text></svg>')

LANGS = load()
for c in LANGS:
    q = c["concierge"]
    shell(c, LANGS, f"{c['lang']}/index.html", q["title"], q["description"], page(c))
    shell(c, LANGS, f"{c['lang']}/thanks/index.html", q["ok_title"] + " · Felix Concierge", q["ok_plain"], thanks(c), page_key="thanks", noindex=True)
    shell(c, LANGS, f"{c['lang']}/review-thanks/index.html", c["reviews"]["ok_title"] + " · Felix Concierge", c["reviews"]["ok_plain"], review_thanks(c), page_key="thanks", noindex=True)
EN = LANGS[0]
shell(EN, LANGS, "404.html", EN["notfound"]["title"] + " · Felix Concierge", EN["notfound"]["text"], notfound(EN), page_key="404", noindex=True)

today = date.today().isoformat()
with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for c in LANGS: fh.write(f"  <url><loc>{SITE_URL}/{c['lang']}/</loc><lastmod>{today}</lastmod></url>\n")
    fh.write("</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /*/thanks/\nDisallow: /*/review-thanks/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
open(os.path.join(OUT, "_redirects"), "w").write("/    /en/    301\n/he    /en/    301\n/he/*    /en/    301\n")
open(os.path.join(OUT, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()\n/assets/*\n  Cache-Control: public, max-age=604800\n/media/*\n  Cache-Control: public, max-age=604800\n")
print("built", OUT, "| languages:", ",".join(c["lang"] for c in LANGS))
