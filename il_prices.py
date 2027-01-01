"""Workshop prices on the Israeli site (Daniel, 1 Jan 2027). Set in pesos; the other currencies are worked out here.
Hebrew pages show shekels (pesos beside them), English pages show dollars only. To update: change PESOS, the rates or DATE, and rebuild."""
import html
ARS_PER_USD = 1630      # official wholesale rate, 30 Dec 2026 (dolarapi.com)
ILS_PER_USD = 3.3658    # open.er-api.com, 1 Jan 2027
DATE = {"he": "1 בינואר 2027", "en": "1 January 2027"}
PESOS = {"empanada": [(2, 2, 80000), (3, 5, 60000), (6, None, 40000)], "mate": [(1, None, 70000)]}

usd = lambda p: round(p / ARS_PER_USD)
ils = lambda p: round(p / ARS_PER_USD * ILS_PER_USD)
def amount(L, p): return f"{ils(p)} ₪" if L == "he" else f"${usd(p)}"
def pesos(L, p): return f"{p:,} פסו" if L == "he" else ""
T = {
 "he": {"from": "החל מ־{}", "each": "לאדם", "two": "סדנה פרטית לשניים", "range": "{}–{} משתתפים", "plus": "{} משתתפים ומעלה", "by": "המחיר לאדם, לפי גודל הקבוצה",
        "note": "המחירים בשקלים חושבו לפי שער החליפין ב־{}."},
 "en": {"from": "From {}", "each": "per person", "two": "Private, 2 people", "range": "{} to {} people", "plus": "{} people or more", "by": "Price per person, by group size",
        "note": "Prices in dollars use the exchange rate of {}."}}
e = html.escape
def low(key): return min(p for _, _, p in PESOS[key])
def high(key): return max(p for _, _, p in PESOS[key])
def label(L, a, b): t = T[L]; return t["two"] if a == b == 2 else t["range"].format(a, b) if b else t["plus"].format(a)
def aside(L, p): return f' <small class="ars">({pesos(L, p)})</small>' if pesos(L, p) else ""

def short(L, key):
    """one line: cards and the booking form"""
    t = T[L]; a = amount(L, low(key)); a = t["from"].format(a) if len(PESOS[key]) > 1 else a
    return f'{e(a)} <small>{e(t["each"])}</small>{aside(L, low(key))}'
def choice(L, key):
    t = T[L]; a = amount(L, low(key)); return e((t["from"].format(a) if len(PESOS[key]) > 1 else a) + " " + t["each"])
def full(L, key):
    """the workshop's own section: every group size"""
    t = T[L]; rows = PESOS[key]; note = f'<p class="fine rf-pnote">{e(t["note"].format(DATE[L]))}</p>'
    if len(rows) == 1: return f'<p class="rf-price">{short(L, key)}</p>{note}'
    body = "".join(f'<tr><th scope="row">{e(label(L, a, b))}</th><td><b>{e(amount(L, p))}</b>{aside(L, p)}</td></tr>' for a, b, p in rows)
    return f'<table class="rf-tiers"><caption>{e(t["by"])}</caption><tbody>{body}</tbody></table>{note}'
def js(L):
    f = ils if L == "he" else usd
    return {k: [[a, b or 99, f(p)] for a, b, p in v] for k, v in PESOS.items()}

def apply(c):
    """all the running text that names a price"""
    L = c["lang"]; lo = amount(L, min(low(k) for k in PESOS)); em, mt = amount(L, low("empanada")), amount(L, low("mate")); b = c["book"]
    b["tiers"] = js(L); c["price_range"] = f'{amount(L, min(low(k) for k in PESOS))}–{amount(L, max(high(k) for k in PESOS))}'
    if L == "he":
        c["bar_note"] = f"החל מ־{lo} · קבוצות קטנות"
        c["home"]["description"] = c["home"]["description"].replace("מ־30 דולר", f"מ־{lo}")
        c["home"]["trust"] = [x.replace("מ־30 דולר", f"מ־{lo}") for x in c["home"]["trust"]]
        c["experiences"]["description"] = c["experiences"]["description"].replace("(40 דולר)", f"(החל מ־{em})").replace("(30 דולר)", f"({mt})")
        b.update(estimate_fmt="{n} ₪", sum_range="{a}–{b} ₪", guests_hint_private="ערב פרטי מיועד ל־2 עד 20 משתתפים.",
                 note_shared="המחיר לאדם תלוי במספר המשתתפים בערב. דניאל מאשר את הסכום הסופי לפני התשלום.")
    else:
        c.pop("fx", None)
        c["bar_note"] = f"From {lo} · Small groups"
        c["home"]["description"] = c["home"]["description"].replace("From $30", f"From {lo}")
        c["home"]["trust"] = [x.replace("From $30", f"From {lo}") for x in c["home"]["trust"]]
        c["experiences"]["description"] = c["experiences"]["description"].replace("($40)", f"(from {em})").replace("($30)", f"({mt})")
        b.update(sum_range="${a} to ${b} USD", guests_hint_private="Private evenings are 2 to 20 guests.",
                 note_shared="The price per person depends on how many people join that evening. Daniel confirms the final amount before you pay.")
def hero(L):
    a = amount(L, min(low(k) for k in PESOS)); return f"סדנאות החל מ־{a} לאדם" if L == "he" else f"Workshops from {a} per person"
