#!/usr/bin/env python3
"""Felix Concierge (felixconcierge.com): static site in six languages.

    python3 build.py site

Text        text/<lang>.py      pages, experiences, plans, forms (en.py is the master; same keys everywhere)
            content/<lang>.json reviews, clubs, tips, questions, privacy   |  luxe_<lang>.py  Dining Book, bar routes
            people.py           Daniel and the contacts                    |  plan_text.py    long planning form
Look        fx.css, fx.js, fonts/ (used by this site only)
To add a language: add text/<lang>.py, content/<lang>.json, luxe_<lang>.py and its texts in people.py and plan_text.py.
Prices: prices.py (approved by Daniel, for two guests). Anything he has not approved says "price on request".
"""
import hashlib, json, os, re, shutil, sys, urllib.parse
from datetime import date
import parts as P, home_text as HT, prices as PR
from parts import e, wa, WA_ICON, PEOPLE, PLAN, LUXE
import help_page as HP
import near as NR

HERE, OUT = os.path.dirname(os.path.abspath(__file__)), sys.argv[1]
BRAND = "Felix Concierge"          # change the name here and it changes on every page
SITE_URL, EMAIL, IG = P.SITE_URL, P.EMAIL, P.IG
LINKEDIN = "https://www.linkedin.com/company/felixconcierge/"
ORDER = ["en", "es", "fr", "pt", "ru", "zh"]
NAMES = {"en": "English", "es": "Español", "fr": "Français", "pt": "Português", "ru": "Русский", "zh": "中文"}
LANGWORD = {"en": "Language", "es": "Idioma", "fr": "Langue", "pt": "Idioma", "ru": "Язык", "zh": "语言"}

# ---------- photographs ----------
IMG = {   # chosen by Daniel, 26 Dec 2026 (all free licence)
       "courtyard": 27396176, "chandelier": 33126369, "marble": 34995912, "palace": 22718715, "tower": 20897606,
       "chef": 24205183, "fire": 16041746, "steak": 31235409, "table": 34434637, "sommelier": 34981128, "bottle": 34592276,
       "castle": 31679152, "salon": 39726829, "carriage": 34144376, "delta": 41001268, "canal": 36699748, "wood": 29859220, "sunset": 29422003,
       "luggage": 36377043, "driver": 36498953, "door": 15774577, "dinner": 6839642, "room": 941861, "dining": 32738699,
       "trio": 36366519, "cocktails": 38935454, "bar": 15879552, "mate": 13011098, "leather": 13246793, "matecup": 25436250}

FOCUS = {"driver": "right", "luggage": "left"}   # wide photos with the person at one side: kept uncropped, class sets the side

def img(key, w, h, sizes, alt="", eager=False, cls=""):
    i = IMG[key]
    if key in FOCUS:
        u = lambda x: f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&amp;cs=tinysrgb&amp;w={x}"
        return f'<img class="at-{FOCUS[key]}" src="{u(1000)}" srcset="{u(1000)} 1000w, {u(1700)} 1700w" sizes="(max-width:800px) 110vw, 760px" width="{w}" height="{h}" alt="{e(alt)}"' + (' fetchpriority="high">' if eager else ' loading="lazy">')
    u = lambda x: f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&amp;cs=tinysrgb&amp;fit=crop&amp;w={x}&amp;h={round(x * h / w)}"
    ws = sorted({round(w / 2), w, min(round(w * 1.6), 2000)})
    return (f'<img{f" class={cls}" if cls else ""} src="{u(w)}" srcset="{", ".join(f"{u(x)} {x}w" for x in ws)}" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"'
            + (' fetchpriority="high">' if eager else ' loading="lazy">'))

# ---------- the experiences ----------
SVC = {   # slug, section, who runs it, main photo, second photo
  "city": ("private-city-tour", "city", "partner", "palace", "courtyard"),
  "asado": ("argentine-asado", "food", "partner", "chef", "fire"),
  "workshop": ("empanadas-and-mate", "food", "us", "mate", "leather"),
  "wine": ("wine-tasting", "food", "partner", "sommelier", "bottle"),
  "delta": ("tigre-delta", "trips", "partner", "delta", "wood"),
  "estancia": ("estancia-day", "trips", "partner", "carriage", "salon"),
  "transfers": ("airport-transfers", "after", "partner", "door", "luggage"),
}
ALSO = {"city": ["asado", "delta", "wine"], "asado": ["wine", "workshop", "estancia"], "workshop": ["asado", "wine", "city"], "wine": ["asado", "workshop", "estancia"],
        "delta": ["estancia", "city", "asado"], "estancia": ["delta", "asado", "city"], "transfers": ["city", "delta", "estancia"]}

# ---------- old lines that promised entry or a table: the venue decides, so they are reworded ----------
STOPS = {
 "en": ("Finish at a Recoleta club classic. Daniel can ask for a table or a place on the list.", "A club to finish", "End the night at a club that suits the group, with a table if one is available, then home by car."),
 "es": ("Terminá en un boliche clásico de Recoleta. Daniel puede pedir una mesa o un lugar en la lista.", "Un boliche para cerrar", "Cerrá la noche en un boliche que vaya con el grupo, con mesa si hay disponible, y volvé en auto."),
 "fr": ("Finissez dans un club classique de Recoleta. Daniel peut demander une table ou une place sur la liste.", "Un club pour finir", "Terminez la nuit dans un club qui convient au groupe, avec une table s'il en reste, puis retour en voiture."),
 "pt": ("Termine em uma balada clássica da Recoleta. O Daniel pode pedir uma mesa ou um lugar na lista.", "Uma balada para fechar", "Feche a noite em uma balada que combine com o grupo, com mesa se houver disponível, e volte de carro."),
 "ru": ("Финал — в классическом клубе Реколеты. Даниэль может попросить столик или место в списке.", "Клуб напоследок", "Завершите ночь в клубе, который подойдёт вашей компании, со столиком, если он свободен, а домой — на машине."),
 "zh": ("在雷科莱塔的经典夜店收尾。Daniel 可以代为申请卡座或名单。", "以夜店收尾", "在适合你们的夜店结束这一晚，如有空位可安排卡座，然后乘车回家。"),
}
LATE = {
 "en": "Often, yes, though not always. The more notice we have, the more choice you get.",
 "es": "Muchas veces sí, aunque no siempre. Cuanto antes nos avises, más opciones hay.",
 "fr": "Souvent, mais pas toujours. Plus vous nous prévenez tôt, plus vous avez de choix.",
 "pt": "Muitas vezes sim, mas nem sempre. Quanto antes você avisar, mais opções haverá.",
 "ru": "Часто да, но не всегда. Чем раньше вы напишете, тем больше выбор.",
 "zh": "很多时候可以，但并非每次都行。越早告诉我们，选择越多。",
}

def rebrand(v, lang):
    if isinstance(v, str):
        v = v.replace("Felix Concierge", BRAND)
        return re.sub("你(?!们)", "您", v) if lang == "zh" else v
    if isinstance(v, dict): return {k: rebrand(x, lang) for k, x in v.items()}
    if isinstance(v, (list, tuple)): return type(v)(rebrand(x, lang) for x in v)
    return v

def load():
    out = []
    for L in ORDER:
        c = rebrand(json.load(open(os.path.join(HERE, "content", L + ".json"), encoding="utf-8")), L)
        LUXE[L] = json.loads(json.dumps(LUXE[L])); r = LUXE[L]["routes"]["items"]
        r[0]["stops"][3][2], r[1]["stops"][3][0], r[1]["stops"][3][2] = STOPS[L]
        LUXE[L] = rebrand(LUXE[L], L)
        for d in (PEOPLE.TEXT, PEOPLE.DANIEL, PLAN.T): d[L] = rebrand(d[L], L)
        c["faq"]["items"][4][1] = LATE[L]
        g = {}; exec(open(os.path.join(HERE, "text", L + ".py"), encoding="utf-8").read(), g)
        c["x"] = P._deep(L, g["T"]) if L != "fr" else P._deep(L, g["T"])
        c["x"]["nav"].update(dining=c["x"]["pages"]["dining"][0], near=NR.text(c)["nav"], week=HP.week_text(c)["nav"], help=HP.text(c)["nav"])
        d = c["x"]["pages"]["dining"]; d[1] = d[1].replace("{n}", str(len(P.dn_places())))
        out.append(c)
    return out

# ---------- small pieces ----------
def price(c, n): return PR.FROM[c["lang"]].format(PR.money(n, c["lang"])) if n else c["x"]["ui"]["onreq"]
def price_from(c, k):
    v = [n for _, n in PR.PRICES[k] if n]
    return price(c, min(v) if v else None)
def price_box(c, k):
    rows = PR.PRICES[k]
    if not rows: return f'<dd>{e(c["x"]["ui"]["price_v"])}</dd>'
    return "<dd>" + "".join((f'<span class="pl">{e(PR.LABEL[c["lang"]][l])}</span>' if l else "") + f'<strong class="pv">{e(price(c, n))}</strong>' for l, n in rows) + f'<span class="pn">{e(PR.NOTE[c["lang"]])}</span></dd>'

def btn(href, text, cls="btn", ext=False):
    return f'<a class="{cls}" href="{e(href)}"{" target=_blank rel=noopener" if ext else ""}>{text}</a>'

def ask(c, topic=""):
    return f"/{c['lang']}/contact/" + (f"?m={urllib.parse.quote(topic)}" if topic else "")

def head(title, lead="", crumb="", extra=""):
    cr = f'<p class="crumb">{crumb}</p>' if crumb else ""
    return f'<header class="page-head"><div class="wrap">{cr}<h1>{e(title)}</h1>{f"<p>{e(lead)}</p>" if lead else ""}{extra}</div></header>'

CARD_PH = {"asado": "fire"}      # a different photo where the main one does not work in a wide frame

def card(c, k, photo=None):
    """An experience: photo, name, one line, how long it takes and the approved price."""
    x = c["x"]; s = x["svc"][k]; slug, _, _, ph, _ = SVC[k]
    return f"""<a class="card" href="/{c['lang']}/{slug}/"><span class="ph">{img(photo or CARD_PH.get(k, ph), 720, 540, CARD)}</span><strong>{e(s['n'])}</strong><span>{e(s['l'])}</span><span class="fact">{e(s['t'])}</span><span class="fact">{e(price_from(c, k))}</span></a>"""

CARD = "(max-width:700px) 100vw, 360px"

def page_card(c, page, href, ph):
    t, lead, _ = c["x"]["pages"][page]; zh = c["lang"] == "zh"
    return f'<a class="card" href="/{c["lang"]}/{href}/"><span class="ph">{img(ph, 720, 540, CARD)}</span><strong>{e(t)}</strong><span>{e(lead.split(". ")[0].split("。")[0].rstrip("."))}{"。" if zh else "."}</span></a>'



def steps(c):
    h = c["x"]["how"]
    return f'<section class="sec"><div class="wrap split"><h2>{e(h["h"])}</h2><ol class="steps">' + "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in h["s"]) + "</ol></div></section>"

def end(c, topic=""):
    """The closing invitation. It opens the footer, so every page ends in one dark block instead of two."""
    h = c["x"]["home"]; u = c["x"]["ui"]; f = c["x"]["form"]
    return f"""<section class="end"><div class="wrap"><div><h2>{e(h['end_h'])}</h2><p>{e(h['end_p'])}</p></div>
  <p class="acts">{btn(ask(c, topic), e(u['cta']), "btn light")}{btn(wa(f['wa']), "WhatsApp", "btn ghost", True)}</p></div></section>"""

def qa(items):
    return '<div class="qa">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items) + "</div>"

def daniel_photo(c, sizes): return P.daniel_img(c, "", sizes).replace("<img ", '<img loading="lazy" ')

def to_contact(c, h):
    """Buttons that used to jump to a form on the same page now open the contact page with the request written in."""
    def f(m):
        t = re.search(r'data-prefill="([^"]*)"', m.group(0))
        import html as H
        return re.sub(r' data-(services|prefill)="[^"]*"', "", m.group(0)).replace('href="#request"', f'href="{e(ask(c, H.unescape(t.group(1)) if t else ""))}"')
    return re.sub(r'<a [^>]*href="#request"[^>]*>', f, h)

# ---------- pages ----------
QUOTE = {   # home page: whole sentences from the reviews on the About page, word for word
  "Marco": "Daniel answered me very quickly and was able to organize an itinerary customized to what I like.",
  "Susan": "He makes friends quickly and really understands this city that never sleeps. I really recommend him!",
  "Michael": "Very easy going, very organized and always on time. He worries about everyone in the group and makes sure that everyone is taken care of."}

def quotes(c):
    out = ""
    for r in c["reviews"]["list"]:
        q = QUOTE[r["name"]]; assert q in r["text"], r["name"]
        out += f'<figure><blockquote lang="en">{e(q)}</blockquote><figcaption>{e(r["name"])}{P.SEP(c["lang"])}{e(r["from"])}</figcaption></figure>'
    return out

def home(c):
    x = c["x"]; h = x["home"]; u = x["ui"]; L = c["lang"]; pg = x["pages"]; nt = NR.text(c); ht = HP.text(c); pr = HT.PROMO[L]
    conc = "".join(f"<li><strong>{e(t)}</strong><span>{e(P.SEP(L).join([v[0]] + [low(L, i) for i in v[1:2]]))}</span></li>" for t, v in x["conc"])
    why = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in h["why"][1:])
    stay = "".join(f'<li><a href="/{L}/{p}/"><strong>{e(a)}</strong><span>{e(b)}</span></a></li>' for p, a, b in (("near-you", nt["h1"], nt["band_p"]), ("dining", pg["dining"][0], first(L, pg["dining"][1])), ("emergency", ht["nav"], ht["strip_p"])))
    tips = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for k in ("dinner", "taxi", "cash") for i, a, b, _ in c["tips"]["items"] if i == k)   # three of the nine on the city guide
    return f"""<section class="film"><picture><source media="(max-width:700px)" srcset="/media/puerto-madero-phone.webp"><img src="/media/puerto-madero-1920.webp" srcset="/media/puerto-madero-1280.webp 1280w, /media/puerto-madero-1920.webp 1920w, /media/puerto-madero-2560.webp 2560w" sizes="100vw" width="1920" height="1080" alt="" fetchpriority="high"></picture>
  <video muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" data-wide="/media/puerto-madero-hd.mp4" data-phone="/media/puerto-madero-phone-hd.mp4"></video>
  <div class="wrap film-t"><h1>{e(h['h1'])}</h1><p>{e(h['sub'])}</p><p class="acts">{btn(ask(c), e(h['b1']), "btn clear")}{btn(f"/{L}/experiences/", e(h['b2']), "link")}</p></div></section>
<section class="sec"><div class="wrap intro"><div><h2>{e(h['intro_h'])}</h2><p class="lead">{e(h['intro_p'])}</p>{btn(f"/{L}/about/", e(pg['about'][0]), "link")}<div class="why">{why}</div></div>
  <figure class="me"><span class="ph">{daniel_photo(c, "(max-width:800px) 90vw, 400px")}</span><figcaption>Daniel Manticof<span>{e(x['about']['role'])}</span></figcaption></figure></div></section>
<section class="sec"><div class="wrap"><div class="bar"><h2>{e(pg['experiences'][0])}</h2>{btn(f"/{L}/experiences/", e(u['all']), "link")}</div>
  <div class="cards">{card(c, "city")}{card(c, "asado")}{card(c, "estancia")}</div><p class="note">{e(u['two'])}</p></div></section>
<section class="sec"><div class="wrap intro"><div><h2>{e(pr[0])}</h2><p class="lead">{e(pr[1])}</p>{btn(ask(c), e(u['cta']), "btn")}</div>
  <video class="promo" controls playsinline preload="none" poster="/media/one-message.webp" width="720" height="1280" aria-label="{e(pr[2])}"><source src="/media/one-message.mp4" type="video/mp4"></video></div></section>
<section class="sec"><div class="wrap conc-h"><span class="ph">{img("courtyard", 760, 900, "(max-width:800px) 100vw, 420px")}</span><div><h2>{e(pg['concierge'][0])}</h2><p class="lead">{e(pg['concierge'][1])}</p><ul class="index">{conc}</ul>{btn(f"/{L}/concierge-services/", e(u['more']), "link")}</div></div></section>
<section class="sec wash"><div class="wrap"><div class="bar"><h2>{e(h['rev_h'])}</h2>{btn(f"/{L}/about/#reviews", e(h['rev_full']), "link")}</div><div class="revs">{quotes(c)}</div></div></section>
<section class="sec"><div class="wrap stay"><div><h2>{e(h['guide_h'])}</h2><ul class="stay-l">{stay}</ul></div>{HP.today_home(c)}</div></section>
<section class="sec"><div class="wrap"><div class="bar"><h2>{e(c['tips']['title'])}</h2>{btn(f"/{L}/city-guide/#tips", e(h['tips_all']), "link")}</div><div class="tips">{tips}</div></div></section>
{end(c)}"""

def low(L, s):
    """Second item of a comma list: small first letter, unless the word is a name."""
    return s if L == "zh" or s.split(",")[0].split()[0] in ("Mendoza", "Мендоса") else s[0].lower() + s[1:]

def first(L, s): return s.split("。")[0] + "。" if L == "zh" else s.split(". ")[0].rstrip(".") + "."

def experiences(c):
    x = c["x"]; t = x["pages"]["experiences"]; pk = x["pages"]["packages"]; L = c["lang"]
    plans = "".join(f'<li><a href="/{L}/packages/"><strong>{e(p[0])}</strong><span>{e(p[1])}</span><span>{e(p[2])}</span><span>{e(price(c, PR.PLANS[i]))}</span></a></li>' for i, p in enumerate(x["pk"]["items"]))
    return (head(t[0], t[1]) + '<section class="sec first"><div class="wrap"><div class="cards">' + "".join(card(c, k) for k in ("city", "delta", "estancia", "asado", "wine", "workshop")) + f'</div><p class="note">{e(x["ui"]["two"])}</p></div></section>'
            + f'<section class="sec"><div class="wrap split"><div><h2>{e(pk[0])}</h2><p>{e(pk[1])}</p></div><ul class="plans">{plans}</ul></div></section>' + end(c))

def guide(c):
    x = c["x"]; t = x["pages"]["guide"]; L = c["lang"]; nt = NR.text(c); ht = HP.text(c); tp = c["tips"]
    near = f'<a class="card" href="/{L}/near-you/"><span class="ph">{img("palace", 720, 540, CARD)}</span><strong>{e(nt["h1"])}</strong><span>{e(nt["band_p"])}</span></a>'
    tips = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for _, a, b, _ in tp["items"])
    return f"""{head(t[0], t[1])}<section class="sec first"><div class="wrap"><div class="cards">{page_card(c, "dining", "dining", "room")}{page_card(c, "nights", "nights", "cocktails")}{near}</div></div></section>
<section class="sec"><div class="wrap stay"><div><h2>{e(ht['h1'])}</h2><p>{e(ht['strip_p'])}</p>{btn(f"/{L}/emergency/", e(ht['strip_b']), "link")}</div>{HP.today_home(c)}</div></section>
<section class="sec wash" id="tips"><div class="wrap"><h2>{e(tp['title'])}</h2><div class="tips">{tips}</div></div></section>{end(c)}"""

def detail(c, k):
    x = c["x"]; u = x["ui"]; s = x["svc"][k]; slug, sec, by, ph, ph2 = SVC[k]; L = c["lang"]
    li = lambda v: "".join(f"<li>{e(i)}</li>" for i in v)
    parent = "concierge" if sec == "after" else "experiences"
    crumb = f'<a href="/{L}/{PAGE_HREF[parent]}/">{e(x["nav"][parent])}</a>'
    faq = s["q"] + [c["faq"]["items"][2], c["faq"]["items"][5]]     # how to pay and what happens if plans change: on every service, where people decide
    return f"""<section class="det-top"><div class="wrap"><div><p class="crumb">{crumb}</p><h1>{e(s['n'])}</h1><p class="lead">{e(s['l'])}</p></div>
  <div class="det-ph"><span class="ph">{img(ph, 760, 860, "(max-width:800px) 100vw, 420px", eager=True)}</span><span class="ph">{img(ph2, 560, 860, "(max-width:800px) 40vw, 300px", eager=True)}</span></div></div></section>
<section class="sec first"><div class="wrap det"><div class="prose">{"".join(f"<p>{e(p)}</p>" for p in s["d"])}
  <div class="two"><div><h2>{e(u['inc'])}</h2><ul class="yes">{li(s['i'])}</ul></div><div><h2>{e(u['exc'])}</h2><ul class="no">{li(s['x'])}</ul></div></div>
  <h2>{e(u['faq'])}</h2>{qa(faq)}</div>
  <aside class="facts"><dl><dt>{e(u['price'])}</dt>{price_box(c, k)}<dt>{e(u['duration'])}</dt><dd>{e(s['t'])}</dd><dt>{e(u['group'])}</dt><dd>{e(s['g'])}</dd><dt>{e(u['by'])}</dt><dd>{e(u[by])}</dd></dl>
  {btn(ask(c, s['n']), e(u['ask']), "btn wide")}{btn(wa(s['n'] + ". " + x['form']['wa']), "WhatsApp", "btn line wide", True)}</aside></div></section>
<section class="sec"><div class="wrap"><h2>{e(u['also'])}</h2><div class="cards">{"".join(card(c, a) for a in ALSO[k])}</div></div></section>
{end(c, s['n'])}"""

def concierge(c):
    x = c["x"]; t = x["pages"]["concierge"]
    g = "".join(f'<div><h2>{e(a)}</h2><ul>{"".join(f"<li>{e(i)}</li>" for i in v)}</ul></div>' for a, v in x["conc"])
    return f"""{head(t[0], t[1])}<section class="sec first"><div class="wrap"><div class="conc">{g}</div><p class="note">{e(x['conc_note'])}</p></div></section>
<section class="sec"><div class="wrap"><div class="cards">{card(c, "transfers", photo="luggage")}{page_card(c, "dining", "dining", "dinner")}{page_card(c, "nights", "nights", "cocktails")}</div></div></section>
{steps(c)}{end(c)}"""

def packages(c):
    x = c["x"]; t = x["pages"]["packages"]; u = x["ui"]
    phs = ["tower", "chef", "chandelier"]
    items = "".join(f"""<article class="pack"><span class="ph">{img(phs[i], 720, 480, "(max-width:800px) 100vw, 370px")}</span><h2>{e(n)}</h2><p>{e(l)}</p>
  <dl><dt>{e(u['duration'])}</dt><dd>{e(d)}</dd><dt>{e(u['suits'])}</dt><dd>{e(w)}</dd><dt>{e(u['price'])}</dt><dd><strong class="pv">{e(price(c, PR.PLANS[i]))}</strong></dd></dl><h3>{e(u['inc'])}</h3><ul class="yes">{"".join(f"<li>{e(z)}</li>" for z in inc)}</ul>{btn(ask(c, n), e(u['ask']), "btn line")}</article>""" for i, (n, l, d, w, inc) in enumerate(x["pk"]["items"]))
    return f"""{head(t[0], t[1])}<section class="sec first"><div class="wrap"><div class="packs">{items}</div><p class="note">{e(PR.NOTE[c['lang']])}</p></div></section>{end(c)}"""

def about(c):
    x = c["x"]; t = x["pages"]["about"]; a = x["about"]; pv = c["privacy"]; ci = P.lx(c)["circle"]
    people = "".join(P.person_card(c, m, i) for i, m in enumerate(PEOPLE.CONTACTS)).replace("circle-feat", "").replace("btn btn-gold btn-sm", "link").replace(" · ", P.SEP(c["lang"]))
    return f"""<section class="sec about"><div class="wrap intro"><div><h1>{e(t[0])}</h1><div class="prose">{"".join(f"<p class=lead>{e(p)}</p>" for p in a["p"])}</div></div>
  <figure class="me"><span class="ph">{daniel_photo(c, "(max-width:800px) 90vw, 400px")}</span><figcaption>{e(a['h'])}<span>{e(a['role'])}</span></figcaption></figure></div></section>
<section class="sec" id="circle"><div class="wrap"><h2>{e(ci['title'])}</h2><p class="lead">{e(ci['text'])}</p><div class="people">{people}</div></div></section>
{P.reviews(c)}
<section class="sec"><div class="wrap split"><h2>{e(c['faq']['title'])}</h2>{qa(c['faq']['items'])}</div></section>
<section class="sec" id="privacy"><div class="wrap split"><h2>{e(pv['title'])}</h2><div class="prose"><p>{e(pv['text'])}</p><ul class="yes">{"".join(f"<li>{e(i)}</li>" for i in pv["points"])}</ul><h3>{e(pv['info_title'])}</h3><p>{e(pv['info_text'])}</p>
  <h3>{e(x['ui']['photos'])}</h3><p>{e(x['ui']['photos_t'])}</p></div></div></section>{end(c)}"""

def contact(c):
    x = c["x"]; f = x["form"]; t = x["pages"]["contact"]; fm = c["form"]; q = c["concierge"]; L = c["lang"]; o = f' <span class="opt">{e(fm["optional"])}</span>'
    # the value stays in English so every request reads the same in Daniel's inbox
    en = ENX["svc"]; pg = ENX["pages"]
    opts = [(en[k]["n"], x["svc"][k]["n"]) for k in SVC] + [(pg["dining"][0], x["pages"]["dining"][0]), (pg["nights"][0], x["pages"]["nights"][0]), ("Several days or a whole trip", x["pages"]["packages"][0]), ("Something else", f["other"])]
    checks = "".join(f'<label class="tick"><input type="checkbox" name="services" value="{e(v)}" data-n="{e(n)}"><span>{e(n)}</span></label>' for v, n in opts)
    ppl = "".join(f'<option{" selected" if v == "2" else ""}>{v}</option>' for v in [str(i) for i in range(1, 13)] + ["13+"])
    bud = "".join(f'<option value="{e(v)}">{e(n)}</option>' for v, n in zip(ENX["form"]["bud"], f["bud"]))
    js = {"sending": q["sending"], "err": f["err"], "err_send": q["err_send"], "ok": q["ok_text"]}
    return f"""{head(t[0], t[1])}<section class="sec first" id="request"><div class="wrap det">
 <div><form id="ask" class="form" name="concierge" method="POST" action="/{L}/thanks/" data-netlify="true" netlify-honeypot="company">
  <input type="hidden" name="form-name" value="concierge"><input type="hidden" name="language" value="{L}"><p class="hp" aria-hidden="true"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
  <script type="application/json" id="ask-text">{json.dumps(js, ensure_ascii=False)}</script>
  <div class="two"><label>{e(fm['name'])}<input name="name" autocomplete="name" required></label><label>{e(f['country'])}{o}<input name="country" autocomplete="country-name"></label></div>
  <div class="two"><label>{e(fm['email'])}<input type="email" name="email" autocomplete="email"></label><label>{e(fm['phone'])}<input type="tel" name="whatsapp" autocomplete="tel" placeholder="{e(fm['phone_placeholder'])}"></label></div>
  <p class="hint">{e(q['f_contact_hint'])}</p>
  <div class="three"><label>{e(f['arr'])}{o}<input type="date" name="arrival"></label><label>{e(f['dep'])}{o}<input type="date" name="departure"></label><label>{e(f['ppl'])}<select name="people">{ppl}</select></label></div>
  <fieldset><legend>{e(f['what'])}</legend><div class="ticks">{checks}</div></fieldset>
  <label>{e(f['budget'])}<select name="budget">{bud}</select></label>
  <label>{e(f['notes'])}{o}<textarea name="details" rows="5" placeholder="{e(f['notes_ph'])}"></textarea></label>
  <p class="err" id="ask-err" role="alert" hidden></p><button class="btn" type="submit">{e(f['send'])}</button><p class="hint">{e(c['privacy']['info_text'])}</p></form>
  <div id="ask-ok" class="ok" role="status" hidden tabindex="-1"><h2>{e(q['ok_title'])}</h2><p></p></div></div>
 <aside class="facts"><h2>{e(f['alt_h'])}</h2><p>{e(f['alt_p'])}</p>{btn(wa(f['wa']), P.WA_DISPLAY, "btn line wide", True)}<p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>{btn(f"/{L}/plan/", e(f['plan']), "link")}</p></aside></div></section>{steps(c)}"""

def dining(c):
    t = c["x"]["pages"]["dining"]; d = P.lx(c)["dn"]
    body = P.dining_page(c); body = body[body.index("</section>") + 10:]; body = body[:body.index('<section class="lux-sec dine-end">')]
    body = body.replace("btn btn-glass dine-more", "btn line dine-more")
    return head(t[0], t[1]) + f'<div class="wrap"><span class="ph wide">{img("dining", 1400, 520, "(max-width:1200px) 100vw, 1160px", eager=True)}</span></div>' + body + f'<section class="sec"><div class="wrap"><p class="note">{e(d["note"])}</p></div></section>' + end(c, t[0])

def nights(c):
    t = c["x"]["pages"]["nights"]
    body = to_contact(c, (P.clubs(c) + P.routes(c)).replace(" · ", P.SEP(c["lang"]))).replace("btn btn-gold wide plan-ask", "btn line").replace(f'<p class="lead">{e(c["clubs"]["text"])}</p>', "", 1)
    return head(t[0], t[1]) + f'<div class="wrap"><span class="ph wide">{img("bar", 1400, 520, "(max-width:1200px) 100vw, 1160px", eager=True)}</span></div>' + body + end(c, t[0])

def plan(c):
    t = P.pl(c); b = P.plan_page(c); b = b[b.index("</section>") + 10:]
    return head(t["h1"], t["lead"]) + b.replace("btn btn-gold wide", "btn")

def thanks(c, title, text):
    return head(title, text, extra=f'<p class="acts">{btn("/" + c["lang"] + "/", e(c["form"]["thanks_home"]))}</p>')

PAGE_HREF = {"experiences": "experiences", "concierge": "concierge-services", "dining": "dining", "guide": "city-guide", "about": "about"}      # the main menu
MORE_HREF = {"packages": "packages", "nights": "nights", "week": "open-today", "near": "near-you", "help": "emergency", "contact": "contact"}  # reached from those pages and the footer
UNDER = {"packages": "experiences", "nights": "guide", "week": "guide", "near": "guide", "help": "guide"}                                       # which menu item stays marked

# ---------- frame ----------
DARK = {"en": "Dark mode", "es": "Modo oscuro", "fr": "Mode sombre", "pt": "Modo escuro", "ru": "Тёмная тема", "zh": "深色模式"}

def shell(c, langs, path, title, desc, body, key="", noindex=False, sub=None):
    x = c["x"]; L = c["lang"]; u = x["ui"]; hl = lambda l: l.get("html_lang", l["lang"])
    canonical = f"{SITE_URL}/" + (path[:-10] if path.endswith("index.html") else f"{L}/")
    alts = "" if sub is None else "".join(f'<link rel="alternate" hreflang="{hl(l)}" href="{SITE_URL}/{l["lang"]}/{sub}">' for l in langs) + f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/en/{sub}">'
    ls = sub or ""
    items = "".join(f'<li><a href="/{l["lang"]}/{ls}" lang="{hl(l)}" hreflang="{hl(l)}"{" aria-current=true" if l is c else ""}>{NAMES[l["lang"]]}</a></li>' for l in langs)
    lang = f'<details class="lang"><summary aria-label="{LANGWORD[L]}: {NAMES[L]}"><span class="ln">{NAMES[L]}</span><span class="lc">{"中文" if L == "zh" else L.upper()}</span><svg viewBox="0 0 12 8" aria-hidden="true"><path d="m1 1.5 5 5 5-5"/></svg></summary><ul>{items}</ul></details>'
    here = UNDER.get(key, key)
    nav = "".join(f'<a href="/{L}/{h}/"{" aria-current=" + ("page" if key == k else "true") if here == k else ""}>{e(x["nav"][k])}</a>' for k, h in PAGE_HREF.items())
    sw = f'<button class="mode" type="button" role="switch" aria-checked="false" aria-label="{DARK[L]}"><i aria-hidden="true"><svg class="sun" viewBox="0 0 16 16"><circle cx="8" cy="8" r="2.8"/><path d="M8 1v1.6M8 13.4V15M1 8h1.6M13.4 8H15M3 3l1.2 1.2M11.8 11.8 13 13M13 3l-1.2 1.2M4.2 11.8 3 13"/></svg><svg class="moon" viewBox="0 0 16 16"><path d="M13.5 9.6A6 6 0 0 1 6.4 2.5a6 6 0 1 0 7.1 7.1Z"/></svg></i></button>'
    logo = f'<a class="logo" href="/{L}/">{BRAND}</a>'
    ld = {"@context": "https://schema.org", "@type": "TravelAgency", "name": BRAND, "description": x["home"]["desc"], "url": f"{SITE_URL}/{L}/", "image": SITE_URL + "/og.jpg", "telephone": "+" + P.WA, "email": EMAIL,
          "address": {"@type": "PostalAddress", "addressLocality": "Buenos Aires", "addressCountry": "AR"}, "sameAs": [f"https://instagram.com/{IG}", LINKEDIN]}
    if key == "home": ld_tag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    else: ld_tag = ""
    fl = lambda *ks: "<ul>" + "".join(f'<li><a href="/{L}/{({**PAGE_HREF, **MORE_HREF})[k]}/">{e(x["nav"].get(k) or x["pages"][k][0])}</a></li>' for k in ks)
    if BRAND not in title: title = f"{title} · {BRAND}"
    doc = f"""<!DOCTYPE html>
<html lang="{hl(c)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canonical}">{alts}
{'<meta name="robots" content="noindex">' if noindex else ''}<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE_URL}/og.jpg"><meta property="og:locale" content="{c['locale']}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preconnect" href="https://images.pexels.com">{'' if L in ("ru", "zh") else '<link rel="preload" href="/assets/spectral-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>'}
<meta name="theme-color" content="#ffffff"><script>(function(h){{h.classList.add("js");try{{if(localStorage.getItem("theme")=="dark"){{h.dataset.theme="dark";document.querySelector("[name=theme-color]").content="#101714"}}}}catch(e){{}}}})(document.documentElement)</script><link rel="stylesheet" href="/assets/fx.css?v={VER}"><noscript><style>.over .top{{position:static;background:#16261f}}</style></noscript>{ld_tag}</head>
<body{' class="over"' if key == "home" else ""}><a class="skip" href="#main">{e(c['skip'])}</a>
<header class="top"><div class="wrap">{logo}<nav class="nav" aria-label="{e(c['menu'])}">{nav}</nav><div class="tools">{sw}{lang}{btn(ask(c), e(u['cta']), "btn small")}
<details class="burger"><summary aria-label="{e(c['menu'])}"><i></i><i></i></summary><nav>{nav}{btn(ask(c), e(u['cta']))}</nav></details></div></div></header>
<main id="main">{body}</main>
<footer class="foot"><div class="wrap">{logo}{fl("experiences", "packages", "concierge", "about")}</ul>{fl("guide", "dining", "nights", "week", "near", "help")}</ul>
<ul><li><a href="{e(wa(x['form']['wa']))}" target="_blank" rel="noopener">WhatsApp {P.WA_DISPLAY}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="https://instagram.com/{IG}" target="_blank" rel="noopener">Instagram</a></li><li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li></ul>
<p class="copy">© {date.today().year} {BRAND}. Buenos Aires, Argentina. <a href="/{L}/about/#privacy">{e(c['privacy']['title'])}</a></p></div></footer>
<script src="/assets/fx.js?v={VER}" defer></script></body></html>"""
    dest = os.path.join(OUT, path); os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    open(dest, "w", encoding="utf-8").write(doc)

# ---------- build ----------
VER = hashlib.sha1(b"".join(open(os.path.join(HERE, f), "rb").read() for f in ("fx.css", "fx.js", "near.js", "near.py", "food.py", "coords.py", "week.py", "places_extra.py"))).hexdigest()[:10]
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, "assets"))
for f in ("fx.css", "fx.js", "near.js"): shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "assets", f))
for f in os.listdir(os.path.join(HERE, "fonts")): shutil.copy(os.path.join(HERE, "fonts", f), os.path.join(OUT, "assets", f))
os.makedirs(os.path.join(OUT, "media"))
for f in ("one-message.mp4", "one-message.webp", "puerto-madero-hd.mp4", "puerto-madero-phone-hd.mp4", "puerto-madero-2560.webp", "puerto-madero-phone.webp", "puerto-madero-1280.webp", "puerto-madero-1920.webp"): shutil.copy(os.path.join(HERE, "media", f), os.path.join(OUT, "media", f))
shutil.copy(os.path.join(HERE, "og.jpg"), os.path.join(OUT, "og.jpg"))
open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#1f3a30"/><text x="32" y="46" font-family="Georgia,serif" font-size="40" text-anchor="middle" fill="#fff">F</text></svg>')

LANGS = load(); ENX = LANGS[0]["x"]; URLS = []
for c in LANGS:
    x = c["x"]; L = c["lang"]; pg = x["pages"]
    def put(sub, title, desc, body, key=""):
        shell(c, LANGS, f"{L}/{sub}index.html", title, desc, body, key, sub=sub); URLS.append(f"{L}/{sub}")
    put("", x["home"]["title"], x["home"]["desc"], home(c), "home")
    put("experiences/", pg["experiences"][2], pg["experiences"][1], experiences(c), "experiences")
    put("city-guide/", pg["guide"][2], pg["guide"][1], guide(c), "guide")
    for k in SVC:
        put(SVC[k][0] + "/", x["svc"][k]["n"] + " · Buenos Aires", x["svc"][k]["l"] + " " + x["svc"][k]["t"] + ". " + x["svc"][k]["g"], detail(c, k), "concierge" if SVC[k][1] == "after" else "experiences")
    for key, href, fn in (("concierge", "concierge-services/", concierge), ("packages", "packages/", packages), ("about", "about/", about), ("contact", "contact/", contact), ("dining", "dining/", dining), ("nights", "nights/", nights)):
        put(href, pg[key][2], pg[key][1], fn(c), key)
    wt = HP.week_text(c); ht = HP.text(c)
    put("open-today/", wt["title"], wt["lead"], HP.week_page(c, head, end(c, wt["h1"])), "week")
    nt = NR.text(c); put("near-you/", nt["title"], nt["lead"], NR.page(c, head, end(c, nt["h1"]), VER), "near")
    open(os.path.join(OUT, "assets", f"near-{L}.json"), "w", encoding="utf-8").write(NR.data(c))
    put("emergency/", ht["title"], ht["strip_p"], HP.help_page(c), "help")
    pt = P.pl(c); q = c["concierge"]
    put("plan/", pt["title"], pt["description"], plan(c))
    for path, a, b in ((f"{L}/plan/thanks/index.html", pt["ok_title"], pt["ok_text"]), (f"{L}/thanks/index.html", q["ok_title"], q["ok_plain"]), (f"{L}/review-thanks/index.html", c["reviews"]["ok_title"], c["reviews"]["ok_plain"])):
        shell(c, LANGS, path, a, b, thanks(c, a, b), noindex=True)
EN = LANGS[0]
shell(EN, LANGS, "404.html", "Page not found", "That page has moved or never existed.", thanks(EN, "Page not found", "That page has moved or never existed. The homepage is a good place to start again."), noindex=True)
today = date.today().isoformat()
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE_URL}/{u}</loc><lastmod>{today}</lastmod></url>\n" for u in URLS) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /*/thanks/\nDisallow: /*/review-thanks/\nDisallow: /*/plan/thanks/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
open(os.path.join(OUT, "_redirects"), "w").write("https://felix-concierge.netlify.app/*    https://felixconcierge.com/:splat    301!\nhttp://felix-concierge.netlify.app/*    https://felixconcierge.com/:splat    301!\n/    /en/    301\n/he    /en/    302\n/he/*    /en/    302\n/:lang/plans/*    /:lang/packages/    301\n/:lang/private-tours/*    /:lang/experiences/    301\n/:lang/day-trips/*    /:lang/experiences/    301\n")
open(os.path.join(OUT, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=(self), payment=(), usb=()\n/assets/*\n  Cache-Control: public, max-age=604800\n/media/*\n  Cache-Control: public, max-age=604800\n")
print("built", OUT, len(URLS), "pages")

