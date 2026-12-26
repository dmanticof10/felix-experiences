# Israeli site: exchange guide + USD / ILS / ARS converter (/money/ and a pop-up on every page). 26 Dec 2026.
# Places: Central Bank (BCRA) register of authorised exchange operators, read 26 Dec 2026. Never list entries marked (*) (suspended).
# Rates are fetched live in the visitor's browser (assets/money.js): pesos from dolarapi.com, shekels from frankfurter.dev / open.er-api.com.
import urllib.parse
def _m(q): return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)
# (name, address, area key)
PLACES = [
  ("Montevideo Cambio", "Florida 580", "center"), ("Montevideo Cambio", "Florida 23", "center"), ("SBT Cambio", "Paraguay 637", "center"), ("Cambio Rimini", "Paraguay 654", "center"),
  ("Cambio Baires", "Av. Santa Fe 4114", "palermo"), ("Ayacucho Cambio y Turismo", "Av. Las Heras 3722", "palermo"),
  ("Ayacucho Cambio y Turismo", "Av. Santa Fe 1998", "recoleta"), ("Cambio Baires", "Av. Santa Fe 2349", "recoleta"),
  ("Montevideo Cambio", "Defensa 1053", "santelmo"), ("Cambio Baires", "Pierina Dealessi 578", "madero"), ("Cambio Baires", "Av. Cabildo 1789", "belgrano"),
]
def maps(n, a): return _m(f"{n} {a} Buenos Aires")
WU = _m("Western Union Buenos Aires")
BCRA = "https://www.bcra.gob.ar/agencias-de-cambio-dependencias/"
MN = {
"he": {
  "nav": "כסף וממיר מטבע", "fab": "ממיר", "fab_label": "פתיחת ממיר דולר, שקל ופסו", "close": "סגירה",
  "title": "ממיר דולר, שקל ופסו ארגנטינאי, ואיפה מחליפים כסף בבואנוס איירס",
  "description": "ממיר מעודכן מדולר ומשקל לפסו ארגנטינאי, ואיפה מחליפים דולרים בבואנוס איירס: בתי חלפנות מורשים לפי שכונה, Western Union, כרטיס אשראי וטיפים.",
  "eyebrow": "כסף בארגנטינה", "h1": "כמה זה בשקלים, ואיפה מחליפים",
  "lead": "ממיר עם שער מעודכן, ורשימה של מקומות מורשים להחליף בהם דולרים לפסו.",
  "conv": {"title": "ממיר מטבע", "hint": "הקלידו סכום באחת השורות, והשאר יתעדכן לבד.", "usd": "דולר אמריקאי", "ils": "שקל", "ars": "פסו ארגנטינאי",
    "mode": "איך אתם משלמים?", "cash": "מזומן מבית חלפנות", "card": "כרטיס אשראי מחו״ל",
    "one_usd": "דולר אחד", "one_ils": "שקל אחד", "k_ars": "10,000 פסו",
    "loading": "טוענים את השער העדכני…", "updated": "שער מעודכן ל־{t} (שעון ארגנטינה)", "saved": "אין חיבור כרגע. זה השער האחרון שנשמר, מ־{t}.",
    "error": "לא הצלחנו לטעון את השער. בדקו את החיבור לאינטרנט ונסו שוב.", "refresh": "רענון", "nocard": "שער הכרטיס לא זמין כרגע, למשל בחגים, כשהשוק סגור. מוצג השער הרשמי.",
    "note": "ההמרה היא הערכה. השער בפועל תלוי בבית החלפנות, בחברת האשראי ובעמלות.", "full": "איפה מחליפים כסף"},
  "rates_title": "איזה שער זה בכלל?",
  "rates": [("השער הרשמי (Oficial)", "השער שבבנקים ובבתי החלפנות המורשים. ״קנייה״ (Compra) זה מה שתקבלו על הדולר שלכם, ולפיו הממיר מחשב מזומן."),
            ("שער הכרטיס (MEP)", "השער שלפיו מחויבים בדרך כלל כרטיסי Visa ו־Mastercard מחו״ל. הוא קרוב לשער הרשמי, ולפעמים קצת יותר טוב."),
            ("״בלו״ (Blue)", "שער השוק הלא רשמי. תשמעו עליו הרבה, אבל זו החלפה ברחוב, בלי קבלה ועם סיכון לשטרות מזויפים. לא כדאי.")],
  "where_title": "איפה מחליפים דולרים לפסו", "where_text": "כל בתי החלפנות כאן מופיעים ברשימת המורשים של הבנק המרכזי של ארגנטינה (BCRA), שנבדקה ב־26 בדצמבר 2026. ברובם פתוח רק בימי חול ובשעות היום, אז בדקו במפה לפני שיוצאים.",
  "areas": [("center", "מרכז העיר (Microcentro)"), ("palermo", "פלרמו"), ("recoleta", "רקולטה"), ("santelmo", "סן טלמו"), ("madero", "פוארטו מדרו"), ("belgrano", "בלגרנו")],
  "map": "מפה", "register": "לרשימה המלאה של הבנק המרכזי",
  "ways_title": "עוד דרכים להשיג פסו",
  "ways": [("plane", "בשדה התעופה אסייסה", "יש סניף של Banco Nación באולם הנוסעים הנכנסים בטרמינל A. מדווח שהוא פתוח 24 שעות, אבל כדאי לוודא. מספיק להחליף סכום קטן לנסיעה ולהתחלה.", None),
           ("cash", "Western Union", "שולחים כסף לעצמכם באפליקציה ומושכים פסו במזומן בסניף, עם דרכון. השער בדרך כלל טוב, אבל יש עמלה ולפעמים תור.", ("סניפים במפה", WU)),
           ("card", "כרטיס אשראי", "ברוב המקומות הכי פשוט לשלם בכרטיס. אם המסוף שואל, בחרו תמיד לשלם בפסו ולא בשקלים או בדולרים.", None),
           ("money", "כספומט", "רק אם אין ברירה: העמלות גבוהות וסכום המשיכה מוגבל.", None)],
  "tips_title": "לפני שמחליפים",
  "tips": ["הביאו דולרים מהארץ, לא שקלים.", "שטרות של 100 דולר, חדשים ונקיים. שטרות ישנים, קרועים או כתובים עלולים לא להתקבל, או להתקבל בשער נמוך.", "קחו דרכון מקורי, ובקשו קבלה.", "ספרו את הכסף לפני שיוצאים מהמקום.", "החליפו סכומים קטנים בכל פעם, כי השער זז.", "ברחוב פלורידה יציעו לכם ״קמביו, קמביו״. תודה, ממשיכים ללכת."],
  "ask": "לא בטוחים איפה להחליף? כתבו לדניאל", "wa": "היי דניאל! איפה הכי כדאי להחליף כסף? אנחנו ב_.",
},
"en": {
  "nav": "Money & converter", "fab": "Converter", "fab_label": "Open the dollar, shekel and peso converter", "close": "Close",
  "title": "Dollar, shekel and Argentine peso converter, and where to exchange money",
  "description": "A live dollar and shekel to Argentine peso converter, and where to exchange dollars in Buenos Aires: authorised exchange houses by area, Western Union, cards and tips.",
  "eyebrow": "Money in Argentina", "h1": "What it costs, and where to exchange",
  "lead": "A converter with an up-to-date rate, and a list of authorised places to change dollars into pesos.",
  "conv": {"title": "Currency converter", "hint": "Type an amount in any row and the others update.", "usd": "US dollar", "ils": "Israeli shekel", "ars": "Argentine peso",
    "mode": "How are you paying?", "cash": "Cash from an exchange house", "card": "Foreign credit card",
    "one_usd": "1 dollar", "one_ils": "1 shekel", "k_ars": "10,000 pesos",
    "loading": "Loading the latest rate…", "updated": "Rate updated {t} (Argentina time)", "saved": "You’re offline. This is the last saved rate, from {t}.",
    "error": "We couldn’t load the rate. Check your connection and try again.", "refresh": "Refresh", "nocard": "The card rate isn’t available right now, for example on holidays when the market is closed. Showing the official rate.",
    "note": "This is an estimate. The actual rate depends on the exchange house, your card company and any fees.", "full": "Where to exchange money"},
  "rates_title": "Which rate is this?",
  "rates": [("Official rate (Oficial)", "The rate at banks and authorised exchange houses. “Compra” is what you get for your dollars, and it’s what the converter uses for cash."),
            ("Card rate (MEP)", "The rate foreign Visa and Mastercard cards are usually charged. It’s close to the official rate, and sometimes slightly better."),
            ("“Blue” rate", "The informal market rate. You’ll hear about it a lot, but it means changing money on the street, with no receipt and a risk of fake notes. Best avoided.")],
  "where_title": "Where to change dollars into pesos", "where_text": "Every exchange house here is on the Argentine Central Bank’s (BCRA) list of authorised operators, checked on 26 December 2026. Most open only on weekdays during the day, so check the map before you go.",
  "areas": [("center", "City centre (Microcentro)"), ("palermo", "Palermo"), ("recoleta", "Recoleta"), ("santelmo", "San Telmo"), ("madero", "Puerto Madero"), ("belgrano", "Belgrano")],
  "map": "Map", "register": "See the Central Bank’s full list",
  "ways_title": "Other ways to get pesos",
  "ways": [("plane", "At Ezeiza airport", "There’s a Banco Nación branch in the Terminal A arrivals hall. It’s reported to be open 24 hours, but do check. Changing a small amount for the ride and the first day is enough.", None),
           ("cash", "Western Union", "Send money to yourself in the app and collect pesos in cash at a branch, with your passport. The rate is usually good, but there’s a fee and sometimes a queue.", ("Branches on the map", WU)),
           ("card", "Credit card", "In most places paying by card is simplest. If the terminal asks, always choose to pay in pesos, not in shekels or dollars.", None),
           ("money", "ATM", "Only if you have no choice: fees are high and withdrawal limits are low.", None)],
  "tips_title": "Before you exchange",
  "tips": ["Bring dollars from home, not shekels.", "Bring clean, new 100-dollar bills. Old, torn or marked ones may be refused or get a lower rate.", "Take your original passport, and ask for a receipt.", "Count the money before you leave.", "Change small amounts at a time, because the rate moves.", "On Florida Street people will offer “cambio, cambio”. Say no thanks and keep walking."],
  "ask": "Not sure where to go? Write to Daniel", "wa": "Hi Daniel! Where is the best place to change money? I'm in _.",
},
}
