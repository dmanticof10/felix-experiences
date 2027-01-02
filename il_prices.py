"""Workshop prices and food on the Israeli site (Daniel, 1 Jan 2027; empanada lowered 2 Jan). Set in pesos; SHOW holds the round amounts he wants shown.
Hebrew pages show shekels (pesos beside them), English pages show dollars only.
At 1,630 pesos and 3.37 shekels to the dollar (1 Jan 2027) 50,000 pesos is $30.7 or 103 shekels, 40,000 is $24.5 or 83 shekels, and 30,000 is $18.4 or 62 shekels."""
import html
PESOS = {"empanada": [(2, 4, 40000), (5, None, 30000)], "mate": [(1, None, 50000)]}

SHOW = {50000: (30, 100), 40000: (25, 80), 30000: (20, 60)}      # pesos: (dollars, shekels)
usd = lambda p: SHOW[p][0]
ils = lambda p: SHOW[p][1]
def amount(L, p): return f"{ils(p)} ₪" if L == "he" else f"${usd(p)}"
def pesos(L, p): return f"{p:,} פסו" if L == "he" else ""
T = {
 "he": {"from": "החל מ־{}", "each": "לאדם", "range": "קבוצה פרטית, {}–{} משתתפים", "plus": "{} משתתפים ומעלה", "by": "המחיר לאדם, לפי גודל הקבוצה"},
 "en": {"from": "From {}", "each": "per person", "range": "Private group, {} to {} people", "plus": "{} people or more", "by": "Price per person, by group size"}}
e = html.escape
def low(key): return min(p for _, _, p in PESOS[key])
def high(key): return max(p for _, _, p in PESOS[key])
def label(L, a, b): t = T[L]; return t["range"].format(a, b) if b else t["plus"].format(a)
def aside(L, p): return f' <small class="ars">({pesos(L, p)})</small>' if pesos(L, p) else ""

def short(L, key):
    """one line: cards and the booking form"""
    t = T[L]; a = amount(L, low(key)); a = t["from"].format(a) if len(PESOS[key]) > 1 else a
    return f'{e(a)} <small>{e(t["each"])}</small>{aside(L, low(key))}'
def choice(L, key):
    t = T[L]; a = amount(L, low(key)); return e((t["from"].format(a) if len(PESOS[key]) > 1 else a) + " " + t["each"])
def full(L, key):
    """the workshop's own section: every group size"""
    t = T[L]; rows = PESOS[key]
    if len(rows) == 1: return f'<p class="rf-price">{short(L, key)}</p>'
    body = "".join(f'<tr><th scope="row">{e(label(L, a, b))}</th><td><b>{e(amount(L, p))}</b>{aside(L, p)}</td></tr>' for a, b, p in rows)
    return f'<table class="rf-tiers"><caption>{e(t["by"])}</caption><tbody>{body}</tbody></table>'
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
        for k, f, a, n in (("home", "description", "in a Buenos Aires home. Fold empanadas", "in Buenos Aires. Cook empanadas"), ("experiences", "description", "Two evenings in a Buenos Aires home:", "Two evenings in Buenos Aires:"),
                           ("experiences", "lead", "in his Buenos Aires home", "in Buenos Aires")):
            assert a in c[k][f], a; c[k][f] = c[k][f].replace(a, n)
        c["bar_note"] = f"From {lo} · Small groups"
        c["home"]["description"] = c["home"]["description"].replace("From $30", f"From {lo}")
        c["home"]["trust"] = [x.replace("From $30", f"From {lo}") for x in c["home"]["trust"]]
        c["experiences"]["description"] = c["experiences"]["description"].replace("($40)", f"(from {em})").replace("($30)", f"({mt})")
        b.update(sum_range="${a} to ${b} USD", guests_hint_private="Private evenings are 2 to 20 guests.",
                 note_shared="The price per person depends on how many people join that evening. Daniel confirms the final amount before you pay.")
def hero(L):
    a = amount(L, min(low(k) for k in PESOS)); return f"סדנאות החל מ־{a} לאדם" if L == "he" else f"Workshops from {a} per person"

# ---------- the food: a kosher kitchen and one of two menus per workshop (Daniel, 1 Jan 2027) ----------
FOOD = {
 "he": {
  "title": "בוחרים תפריט: בשרי או חלבי", "text": "המטבח כשר והבשר כשר. בכל סדנה מכינים תפריט אחד.",
  "menus": [("meat", "תפריט בשרי", ["אמפנדס בקר", "אמפנדס עוף"]), ("dairy", "תפריט חלבי", ["גבינה ובצל, האמפנדס המפורסמות", "חומיטה, אמפנדס במילוי תירס", "תרד וגבינה, גם הן טעימות מאוד"])],
  "blurb": "מבשלים ביחד אמפנדס בשריות או חלביות, במטבח כשר. אמפנדס בשפע, ויין מסורתי ממנדוסה.",
  "included": ["אמפנדס בשפע. נשארו? לוקחים הביתה", "יין מסורתי ממנדוסה: מלבק, קברנה, שרדונה ולבן מתוק", "כל המצרכים, במטבח כשר", "המתכונים של המשפחה, כתובים, לקחת הביתה"],
  "steps": {0: ("קודם כול, כוס יין", "פותחים בכוס יין ממנדוסה ומדברים על מה שהארגנטינאים באמת אוכלים."),
            2: ("המילוי", "מבשלים אותו יחד, לפי התפריט שבחרתם: בקר ועוף, או גבינה ובצל, חומיטה (תירס), ותרד וגבינה."),
            4: ("לתנור, ואז לשולחן", "האמפנדס יוצאות מהתנור, ואנחנו מתיישבים לאכול יחד. מה שנשאר, אתם לוקחים הביתה.")},
  "faq_kosher": ("האם הסדנה כשרה?", "המטבח, הבשר והבצק כשרים. בכל סדנה מכינים תפריט אחד בלבד: בשרי או חלבי. לא כל היינות כשרים. רוצים יין כשר? סמנו את זה בהזמנה, ודניאל יכין לכם. יש לכם שאלה על הכשרות? כתבו לדניאל לפני שאתם מזמינים."),
  "faq_diet": "צמחונים? בחרו בתפריט החלבי. היין מוגש מגיל 18. לא שותים אלכוהול? יש קולה, ספרייט ומים. אוכלים ללא גלוטן, או שיש לכם אלרגיה? כתבו לדניאל לפני שאתם מזמינים, והוא יגיד לכם בכנות מה הוא יכול להכין.",
  "desc": ("בעברית ובקבוצות קטנות.", "בעברית ובמטבח כשר."), "field": "תפריט", "wine": "יין כשר", "hint": "תפריט אחד לכל הסדנה."},
 "en": {
  "title": "Choose your menu: meat or dairy", "text": "The kitchen is kosher and so is the meat. Each workshop makes one menu.",
  "menus": [("meat", "Meat menu", ["Beef empanadas", "Chicken empanadas"]), ("dairy", "Dairy menu", ["Cheese and onion, the famous ones", "Humita, filled with corn", "Spinach and cheese, also very good"])],
  "blurb": "We cook meat or dairy empanadas together in a kosher kitchen. Plenty of empanadas, with traditional wine from Mendoza.",
  "included": ["Plenty of empanadas, and you take home any extras", "Traditional wine from Mendoza: Malbec, Cabernet, Chardonnay and sweet white", "All ingredients, in a kosher kitchen", "The family recipes to take home"],
  "steps": {0: ("A glass first", "A glass of Mendoza wine and a chat about what Argentines actually eat."),
            2: ("The filling", "We cook it together, from the menu you chose: beef and chicken, or cheese and onion, humita (corn), and spinach and cheese."),
            4: ("Oven, then table", "Straight from the oven onto the table, and we sit down to eat together. You take home whatever is left.")},
  "faq_kosher": ("Is the workshop kosher?", "The kitchen, the meat and the dough are kosher. Each workshop makes one menu only: meat or dairy. Not every wine is kosher. Would you like kosher wine? Tick it when you reserve and Daniel will have it ready. If you have a question about kashrut, message Daniel before you book."),
  "faq_diet": "Vegetarian? Choose the dairy menu. Wine is for guests 18 and over. Not drinking alcohol? There is Coke, Sprite and water. If you eat gluten-free or have an allergy, message Daniel before you book and he will tell you honestly what he can prepare.",
  "desc": ("Small groups.", "In a kosher kitchen, in small groups."), "field": "Menu", "wine": "Kosher wine", "hint": "One menu for the whole workshop."}}

def food(c):
    f = FOOD[c["lang"]]; x = c["exp"]["empanada"]
    x["blurb"], x["included"] = f["blurb"], f["included"]
    x["steps"] = [f["steps"].get(i, st) for i, st in enumerate(x["steps"])]; assert len(x["steps"]) == 5
    k = next(i for i, (q, _) in enumerate(c["faq"]) if "צמחונ" in q or "vegetarian" in q)
    c["faq"][k] = (c["faq"][k][0], f["faq_diet"]); c["faq"].insert(k, f["faq_kosher"])
    c["book"]["diet"] = [("wine_kosher", f["wine"])] + list(c["book"]["diet"])
    d = c["experiences"]["description"]; assert f["desc"][0] in d; c["experiences"]["description"] = d.replace(*f["desc"])

def menus(L):
    f = FOOD[L]
    cards = "".join(f'<article class="rf-menu m-{k}"><h4>{e(n)}</h4><ul>' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul></article>" for k, n, items in f["menus"])
    return f'<div class="rf-menus" id="menus"><h3>{e(f["title"])}</h3><p>{e(f["text"])}</p><div>{cards}</div></div>'
def menu_field(L):
    f = FOOD[L]
    opts = "".join(f'<label class="choice"><input type="radio" name="menu" id="menu-{k}" value="{e(n)}"{" checked" if k == "meat" else ""}><span>{e(n)}<small>{e(", ".join(SHORT[L][k]))}</small></span></label>' for k, n, _ in f["menus"])
    return f'<div class="field" id="menu-field"><span class="label">{e(f["field"])}</span><div class="choices">{opts}</div><p class="hint">{e(f["hint"])}</p></div>'
SHORT = {"he": {"meat": ["בקר", "עוף"], "dairy": ["גבינה ובצל", "חומיטה (תירס)", "תרד וגבינה"]}, "en": {"meat": ["beef", "chicken"], "dairy": ["cheese and onion", "humita (corn)", "spinach and cheese"]}}
