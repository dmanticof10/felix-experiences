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
SITE_URL = "https://felix-concierge.netlify.app"
OG_IMAGE = SITE_URL + "/og.jpg"
WA = "5491125816767"
WA_DISPLAY = "+54 9 11 2581-6767"
IG = "dannymantic"
SVC_KEYS = ["transfers", "restaurants", "entry", "tables", "nightlife", "flights", "helicopter", "boats", "tours"]
ASSET_VERSION = hashlib.sha1(b"".join(open(os.path.join(HERE, f), "rb").read() for f in ("site.css", "site.js", "concierge.css"))).hexdigest()[:10]
e = html.escape

def wa(text=None):
    return f"https://wa.me/{WA}" + (f"?text={urllib.parse.quote(text)}" if text else "")

def svc_icon(k):
    return f'<svg class="svc-ic" viewBox="0 0 24 24" aria-hidden="true">{SVC_ICONS[k]}</svg>'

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
<section class="lux-hero" id="top"><div class="lux-dust" aria-hidden="true"></div>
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

<section class="lux-sec" id="services"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(q['services_eyebrow'])}</p><h2>{e(q['services_title'])}</h2><p class="lead">{e(q['services_text'])}</p></div>
  <div class="svc-grid">{cards}</div>
  <div class="lux-note reveal"><span class="lux-note-ic">{svc_icon('tables')}</span><div><h3>{e(tn['title'])}</h3><p>{e(tn['text'])}</p></div></div>
</div></section>

<section class="lux-sec lux-how" id="how"><div class="wrap">
  <div class="head reveal"><p class="eyebrow gold">{e(q['how_eyebrow'])}</p><h2>{e(q['how_title'])}</h2></div>
  <ol class="lux-steps">{how}</ol>
</div></section>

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
</div></section>"""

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
    canonical = f"{SITE_URL}/{L}/" + ("" if page_key == "home" else "thanks/")
    alts = ""
    if page_key == "home":
        alts = "".join(f'<link rel="alternate" hreflang="{l["lang"]}" href="{SITE_URL}/{l["lang"]}/">' for l in langs) + f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/en/">'
    switch = '<div class="lang">' + "".join(f'<a href="/{l["lang"]}/" lang="{l["lang"]}"{" aria-current=true" if l["lang"] == L else ""}>{l["lang"].upper()}</a>' for l in langs) + "</div>"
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
<html lang="{L}" dir="{c['dir']}" class="no-js" data-assets="/assets/">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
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
<body class="page-concierge concierge-site">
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
      <p class="fine">Buenos Aires · {e(c['hours'])}</p>
    </div>
  </div>
  <div class="wrap foot-base"><span>{e(c['copyright'])}</span></div>
</footer>
<div class="mbar lux-bar"><span>{e(q['bar_note'])}</span><a class="btn btn-gold btn-sm" href="{home}#request">{e(q['bar_button'])}</a><a class="mbar-wa" href="{wa(q['wa_text'])}" target="_blank" rel="noopener" aria-label="{e(c['wa_label'])}">{WA_ICON}</a></div>
<script src="/assets/site.js{v}" defer></script>
</body>
</html>
"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    open(full, "w", encoding="utf-8").write(doc)

# ---------------- build ----------------
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, "assets"))
for f in ("site.css", "site.js", "concierge.css"):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "assets", f))
for f in ("og.jpg",):
    if os.path.exists(os.path.join(HERE, f)): shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0D0E12"/><text x="32" y="45" font-family="Georgia,serif" font-size="38" text-anchor="middle" fill="#E8CD8E">F</text></svg>')

LANGS = load()
for c in LANGS:
    q = c["concierge"]
    shell(c, LANGS, f"{c['lang']}/index.html", q["title"], q["description"], page(c))
    shell(c, LANGS, f"{c['lang']}/thanks/index.html", q["ok_title"] + " · Felix Concierge", q["ok_plain"], thanks(c), page_key="thanks", noindex=True)
EN = LANGS[0]
shell(EN, LANGS, "404.html", EN["notfound"]["title"] + " · Felix Concierge", EN["notfound"]["text"], notfound(EN), page_key="404", noindex=True)

today = date.today().isoformat()
with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for c in LANGS: fh.write(f"  <url><loc>{SITE_URL}/{c['lang']}/</loc><lastmod>{today}</lastmod></url>\n")
    fh.write("</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /*/thanks/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
open(os.path.join(OUT, "_redirects"), "w").write("/    /en/    301\n")
open(os.path.join(OUT, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n/assets/*\n  Cache-Control: public, max-age=3600\n")
print("built", OUT, "| languages:", ",".join(c["lang"] for c in LANGS))
