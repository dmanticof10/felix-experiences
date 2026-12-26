"""The emergency page and the "open today" pages."""
import re, urllib.parse
import help_en_es, help_fr_pt, help_ru_zh, week as W
import parts as P
from parts import e, wa, WA_ICON
H = {**help_en_es.T, **help_fr_pt.T, **help_ru_zh.T}
EMBASSIES = "https://www.cancilleria.gob.ar/en/guia_representaciones/embajadas"
MAG = "https://wa.me/5491172367366?text=" + urllib.parse.quote("Hola Magalí, te escribo de parte de Daniel (Felix Concierge). Tengo un problema dental y necesito ayuda.")
NUM = {**{n: ("tel:" + n, n) for n in ("911", "107", "100", "103", "135", "144")},
       "POL": ("tel:+5491150509260", "+54 9 11 5050-9260"), "OMB": ("tel:+541143027816", "+54 11 4302-7816"), "OMBW": ("https://wa.me/5491150261318", "+54 9 11 5026-1318"),
       "POI": ("tel:08003330160", "0800-333-0160"), "FIS": ("tel:080033347225", "0800-33-347225"), "FISW": ("https://denuncias.fiscalias.gob.ar/", "denuncias.fiscalias.gob.ar"), "MAG": (MAG, "WhatsApp +54 9 11 7236-7366")}
HOSPITALS = [("Hospital Alemán", "Beruti 2557, Recoleta", "+54 11 4827-7000"), ("Sanatorio Otamendi", "Azcuénaga 870, Balvanera", "+54 11 4963-8888"),
             ("Hospital Italiano", "Tte. Gral. Juan D. Perón 4190, Almagro", "+54 11 4959-0200"), ("Hospital Británico", "Perdriel 74, Parque Patricios", "+54 11 4309-6400")]
gmap = lambda q: "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote_plus(q + " Buenos Aires")

def fill(t, text):
    def one(m):
        k = m[1]
        href, label = (EMBASSIES, t["emb_b"]) if k == "EMB" else NUM[k]
        return f'<a class="num" href="{e(href)}"{" target=_blank rel=noopener" if href.startswith("http") else ""}>{e(label)}</a>'
    return re.sub(r"\{(\w+)\}", one, e(text))

def text(c): return P._deep(c["lang"], H[c["lang"]])

def help_page(c):
    t = text(c)
    tiles = "".join(f'<a class="sos-n" href="tel:{n}"><strong>{n}</strong><span>{e(a)}</span><small>{e(b)}</small></a>' for n, a, b in t["tiles"])
    jump = "".join(f'<a href="#{k}">{e(n)}</a>' for k, n, _ in t["groups"])
    groups = "".join(f'<section id="{k}" class="sos-g"><h2>{e(n)}</h2><div class="qa">' + "".join(
        f'<details><summary>{e(q)}</summary><ol class="todo">{"".join(f"<li>{fill(t, s)}</li>" for s in steps)}</ol></details>' for q, steps in items) + "</div></section>" for k, n, items in t["groups"])
    hos = "".join(f'<li><strong>{e(n)}</strong><a class="num" href="tel:{re.sub(r"[^+0-9]", "", tel)}">{tel}</a><a class="where" href="{e(gmap(n + " " + a))}" target="_blank" rel="noopener">{e(a)}</a></li>' for n, a, tel in HOSPITALS)
    phr = f'<section class="sec"><div class="wrap split"><h2>{e(t["phr_h"])}</h2><dl class="phr">{"".join(f"<div><dt lang=es>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in t["phr"])}</dl></div></section>' if t["phr"] else ""
    return f"""<header class="page-head"><div class="wrap"><h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p><div class="sos-ns">{tiles}</div></div></header>
<section class="sec"><div class="wrap sos"><div><p class="sos-j"><span>{e(t['jump'])}</span>{jump}</p>{groups}</div>
 <aside class="facts"><h2>{e(t['dan_h'])}</h2><p>{e(t['dan_p'])}</p><p><a class="btn wide" href="{e(wa(t['dan_m']))}" target="_blank" rel="noopener">{WA_ICON} {e(t['dan_b'])}</a></p><h2 class="sos-e">{e(t['emb_h'])}</h2><p>{e(t['emb_p'])}</p><p><a class="btn line wide" href="{EMBASSIES}" target="_blank" rel="noopener">{e(t['emb_b'])}</a></p></aside></div></section>
<section class="sec wash"><div class="wrap split"><div><h2>{e(t['hos_h'])}</h2><p>{e(t['hos_p'])}</p></div><ul class="hos">{hos}</ul></div></section>
{phr}<section class="sec {'wash' if phr else ''}"><div class="wrap split"><h2>{e(t['pre_h'])}</h2><div><ul class="yes">{"".join(f"<li>{e(p)}</li>" for p in t['pre'])}</ul><p class="note">{e(t['note'])}</p></div></div></section>"""

# ---------- open today ----------
_name = lambda c, n: W.CEMETERY[W.LANGS.index(c["lang"])] if n == W.CEMETERY[0] else n
def _hours(t, h): return h.replace("–", "\u2060–\u2060") if "–" in h else t["from"].replace("{h}", h)   # the joiner keeps 19:00–00:00 on one line
def _places(): return {p["name"]: p["hood"] for p in P.dn_places()}
def _col(c, t, g, items, link=True):
    hoods = P.XPL[c["lang"]]["hoods"]; href = {"food": "dining", "night": "nights"}.get(g)
    head = f'<a href="/{c["lang"]}/{href}/">{e(t["groups"][g])}</a>' if href and link else e(t["groups"][g])
    li = lambda rows: "".join(f'<li><a href="{e(gmap(n))}" target="_blank" rel="noopener">{e(_name(c, n))}</a><span>{e(P.SEP(c["lang"]).join(x for x in (k, hoods[a]) if x))}</span><time>{e(_hours(t, h))}</time></li>' for n, a, k, h in rows)
    import near
    rest = f'<details class="wk-more"><summary class="link">{e(near.text(c)["more"])}</summary><ul>{li(items[10:])}</ul></details>' if len(items) > 12 else ""
    items = items if rest == "" else items[:10]
    return f'<div class="wk-c"><h3>{head}</h3><ul>{li(items)}</ul>{rest}</div>'

def week_text(c): return P._deep(c["lang"], W.T[c["lang"]])

def week_page(c, head, end):
    t = week_text(c); pl = _places(); L = c["lang"]
    tabs = "".join(f'<button type="button" data-day="{d}"><b>{e(t["days"][i])}</b><i>{e(t["short"][i])}</i><em>{e(t["today"])}</em></button>' for i, d in enumerate(W.DAYS))
    days = "".join(f'<section class="wk-d" data-day="{d}" id="{d}"><h2>{e(t["days"][i])}</h2><div class="wk-g">{"".join(_col(c, t, g, it) for g, it in W.rows(L, d, pl) if it)}</div></section>' for i, d in enumerate(W.DAYS))
    return f"""{head(t['h1'], t['lead'])}<div class="wk" data-week><p class="wk-hol wrap" hidden>{e(t['hol'])}</p><div class="wk-tabs"><div class="wrap">{tabs}</div></div><div class="wrap">{days}<p class="note">{e(t['note'])}</p></div></div>
<section class="sec"><div class="wrap"><p class="wk-own"><span>{e(t['own'])}</span> <a class="link" href="/{L}/experiences/">{e(t['own_b'])}</a></p><p class="acts"><a class="btn" href="{e(wa(t['msg']))}" target="_blank" rel="noopener">{WA_ICON} {e(t['ask'])}</a></p></div></section>{end}"""

def _pick(c, t, n, a, k, h):
    hoods = P.XPL[c["lang"]]["hoods"]
    return f'<li><a href="{e(gmap(n))}" target="_blank" rel="noopener">{e(_name(c, n))}</a><span>{e(P.SEP(c["lang"]).join(x for x in (k, hoods[a]) if x))}</span><time>{e(_hours(t, h))}</time></li>'

def today_home(c):
    """Home and city guide: five picks for today. One list per day; the script shows the right one. Without the script only the link shows."""
    t = week_text(c); pl = _places(); L = c["lang"]; days = ""; kind = {p["name"]: P.dn_kind(L, p) for p in P.dn_places()}; food = c["x"]["pages"]["dining"][0]
    for i, d in enumerate(W.DAYS):
        r = dict(W.rows(L, d, pl)); bars = t["groups"]["bars"]
        items = r["out"][:2] + [(n, a, k or kind.get(n, food), h) for n, a, k, h in r["food"][:2]] + [(n, a, k or kind.get(n, bars), h) for n, a, k, h in r["bars"][:1]]
        days += f'<ul class="picks" data-day="{d}" data-name="{e(t["days"][i])}" hidden>{"".join(_pick(c, t, *it) for it in items)}</ul>'
    return f"""<div data-today><div class="bar"><h3>{e(t['home_h'])}<span class="wk-now"></span></h3><a class="link" href="/{L}/open-today/">{e(t['all'])}</a></div><p class="wk-hol" hidden>{e(t['hol'])}</p>{days}</div>"""
