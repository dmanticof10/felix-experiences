# Felix Experiences: Israeli site (felixexperiences-il), English version.
# Same structure as il_guide.py (Hebrew). Written as natural English for Israeli visitors, not translated word by word.
# Facts and sources are the same as in il_guide.py (checked December 2026).

from il_guide import ICONS, maps

IL_MARQUEE = ["Empanadas", "Mate", "Asado", "Dulce de leche", "Tango", "Alfajores", "Mendoza wine", "Buenos Aires"]

IL_NAV_LABEL = "Guide for Israelis"

IL_HERO = {
  "eyebrow": "From Tel Aviv to Buenos Aires",
  "h1": "You have a friend in Buenos Aires",
  "lead": "Daniel, an Argentinian who served as a lone soldier in the IDF's Nahal Brigade, hosts Israelis for empanada and mate workshops in his home. And there's a full city guide here for you too: eSIM, money, safety, kosher food and 24/7 emergency numbers.",
  "book": "Reserve your place",
  "guide": "Guide for Israelis",
  "clock_il": "In Israel now",
  "clock_ba": "In Buenos Aires now",
  "diff": "Difference",
  "hours": "hours",
  "stats": [("12246", "km from Ben Gurion", True), ("UTC−3", "all year, no daylight saving", False), ("☀", "December to February is summer here", False)],
  "from": "Tel Aviv", "to": "Buenos Aires",
  "photo_alt": "Daniel cooking with guests in his kitchen in Buenos Aires, everyone laughing",
  "photo_tag": "Empanada night at Daniel's",
}

IL_TEASER = {
  "eyebrow": "Guide for Israelis",
  "title": "Everything an Israeli needs to know about Buenos Aires",
  "text": "We put together the questions friends keep asking Daniel: how to get online the moment you land, how to pay at the best rate, where to eat kosher, and where to go if something happens in the middle of the night.",
  "button": "Read the full guide",
  "sos_title": "Save these in your phone before you land",
}

G = {
  "title": "Buenos Aires guide for Israelis · Felix Experiences",
  "description": "A practical guide for Israelis in Buenos Aires: Claro eSIM, money and the tourist exchange rate, getting around, safety, kosher food and Chabad, 24/7 hospitals and dentists, the Israeli embassy, local Spanish and the barber Daniel recommends.",
  "eyebrow": "Guide for Israelis",
  "h1": "Buenos Aires, the guide for Israelis",
  "lead": "Everything worth knowing before and after you land, from Daniel. Read it once, save the emergency numbers, and start enjoying the city from day one.",
  "checked": "Checked in December 2026. Numbers, prices and rules can change. In a real emergency: 107 for an ambulance, 911 for the police.",
  "jump": "Jump to a chapter",
  "copy": "Copy", "copied": "Copied",
  "call": "Call", "map": "Map", "site": "Website", "wa": "WhatsApp",
  "email_label": "Emergency email",
  "chapters": [],
}

C = G["chapters"]

C.append({
  "id": "landing", "icon": "esim", "nav": "Landing and internet",
  "title": "Landing, internet and time",
  "intro": "The first thing you'll want when the plane lands is internet. Here's how to sort it out, plus a few small things worth knowing in advance.",
  "feature": {
    "badge": "The most useful tip for landing",
    "title": "Claro eSIM",
    "text": "Claro is one of Argentina's biggest mobile networks. Through their link you open a new Argentinian line on an eSIM, without swapping SIM cards, so you get a local number and data.",
    "steps": [
      "Before you fly: check that your phone supports eSIM and isn't locked to one carrier.",
      "Open Claro's link and choose a new line with eSIM.",
      "Scan the QR code you receive and switch the line on in your mobile settings.",
      "Keep your Israeli SIM on for bank text messages, and set the eSIM as your data line.",
    ],
    "note": "Keep your passport handy, as you may be asked to verify your identity. If anything gets stuck, you can also open a line in a Claro store with your passport.",
    "button": "Get a Claro eSIM",
    "url": "https://simple.claro.com.ar/esimple/",
  },
  "cards": [
    {"icon": "car", "title": "From the airport to the city", "text": "At Ezeiza airport (EZE), book an official taxi at the counters inside the terminal, or a ride through an app. Don't go with anyone who walks up to you in the arrivals hall offering a lift."},
    {"icon": "clock", "title": "Time and seasons", "text": "Argentina is on UTC−3 all year, with no daylight saving. That's 5 hours behind Israel in the Israeli winter and 6 hours behind in the Israeli summer. And the seasons are flipped: December to February is summer in Buenos Aires."},
    {"icon": "plug", "title": "Power and adapters", "text": "220 volts, almost the same as at home, so your chargers will work. But the sockets are type I (flat pins in a V shape), sometimes type C. An Israeli three-pin plug won't fit, so bring a universal adapter."},
  ],
})

C.append({
  "id": "money", "icon": "money", "nav": "Money",
  "title": "Money: how to pay at the best rate",
  "intro": "Argentina has several dollar exchange rates, and that confuses even the locals. The good news: for a foreign visitor it's actually simple.",
  "cards": [
    {"icon": "card", "title": "Your Israeli card works great", "text": "Payments with a Visa or Mastercard issued abroad are charged at the “tourist dollar” rate, a preferential rate close to the MEP rate. In other words, paying by card is usually a good deal."},
    {"icon": "cash", "title": "Bring some dollars in cash", "text": "Bring a few clean, undamaged dollar bills. Many restaurants give a 10% to 15% discount for paying in cash, so it's always worth asking."},
    {"icon": "alert", "title": "Don't change money on the street", "text": "Downtown you'll hear people calling “cambio, cambio”. Don't change money on the street: there's a risk of fake bills. Use a proper exchange office or Western Union."},
    {"icon": "hotel", "title": "21% off your hotel", "text": "Foreign tourists don't pay VAT (21%) on accommodation, including breakfast if it's part of the price. The condition: pay with a card issued abroad and show your passport. Ask for it at check-in."},
  ],
})

C.append({
  "id": "moving", "icon": "metro", "nav": "Getting around",
  "title": "Getting around the city",
  "intro": "Buenos Aires is huge, but it's easy to get around. By day you walk and take the subway; at night you book a ride in an app.",
  "cards": [
    {"icon": "metro", "title": "Subway (Subte)", "text": "Pay with a contactless card or your phone, right at the marked gates. No need to buy a SUBE card like the locals."},
    {"icon": "car", "title": "At night: use an app", "text": "At night, book an Uber or Cabify instead of hailing a taxi on the street. You see the price and the driver in advance."},
    {"icon": "walk", "title": "By day: on foot", "text": "Palermo, Recoleta and San Telmo are great for walking. Comfortable shoes, a bottle of water, and the city is yours."},
  ],
})

C.append({
  "id": "safety", "icon": "shield", "nav": "Safety",
  "title": "Safety, without the paranoia",
  "intro": "Buenos Aires is a pleasant and relatively safe city, but like any big city it has pickpockets. A few simple habits save a lot of trouble.",
  "cards": [
    {"icon": "phone", "title": "Keep your phone close", "text": "On the street and at outdoor café tables, keep your phone in your hand or pocket, not on the table. Bags closed and in front of you in crowded places."},
    {"icon": "ring", "title": "Keep it low-key", "text": "Expensive watches and flashy jewellery are best left at the hotel. That way nobody marks you out as a tourist."},
    {"icon": "map", "title": "La Boca by day", "text": "In La Boca, stay around Caminito and go during the day. In the evening, arrive and leave by app, not on foot."},
  ],
  "contacts": [
    ("Tourist police (Comisaría del Turista)", "24/7, also on WhatsApp. They also help if you lose your passport.", "+54 9 11 5050-9260", "+5491150509260", True),
    ("Tourist ombudsman (Defensoría del Turista)", "Complaints and help for tourists, free of charge.", "+54 9 11 5026-1318", "+5491150261318", True),
  ],
})

C.append({
  "id": "food", "icon": "food", "nav": "Food and culture",
  "title": "Food, culture and nightlife",
  "intro": "This city lives late, eats great meat and drinks mate all day long. Here's how to feel like a local from your first evening.",
  "cards": [
    {"icon": "moon", "title": "Dinner at 10 pm", "text": "Locals have dinner around 9 or 10 pm, and the clubs only fill up after 2 am. Take a rest in the afternoon."},
    {"icon": "mate", "title": "Mate: “gracias” means “I'm done”", "text": "When someone passes you mate, you don't say thanks for every round. You only say “gracias” when you don't want any more. You learn the whole ritual in the mate workshop."},
    {"icon": "drop", "title": "The tap water is drinkable", "text": "In Buenos Aires you can drink from the tap. Save money and plastic."},
    {"icon": "kiss", "title": "Hello with a kiss", "text": "Friends greet each other with one kiss on the cheek, men too. Don't be surprised, and feel free to kiss back."},
  ],
  "dress": {
    "id": "dress",
    "title": "Dress code for high-end clubs",
    "text": "At the best clubs in Buenos Aires, whoever is at the door decides who gets in, and the first thing they look at is your shoes.",
    "yes": ["A dark button-up shirt", "Long trousers: dark jeans or chinos", "Clean, dark, closed shoes", "For women: an evening look, a dress or a smart outfit"],
    "no": ["Sandals and flip-flops, never (yes, that includes your Shoresh sandals)", "White sneakers", "Shorts", "Tank tops and football shirts", "Caps and hats"],
    "note": "Every club has its own rules. Not sure? Ask Daniel before you head out.",
  },
  "link": ("All of Daniel's local rules", "tips"),
})

C.append({
  "id": "kosher", "icon": "candles", "nav": "Kosher and Shabbat",
  "title": "Kosher food, Shabbat and Jewish life",
  "intro": "Buenos Aires is home to one of the largest Jewish communities outside Israel, around 200,000 people, with dozens of kosher restaurants and shops. If you keep kosher or Shabbat, you'll feel at home here.",
  "cards": [
    {"icon": "candles", "title": "Chabad Argentina", "text": "The main Chabad house, which can also help with Shabbat, kosher food and a minyan.", "place": ("Agüero 1164", maps("Chabad Lubavitch Argentina Agüero 1164 Buenos Aires")), "phone": ("+54 11 4963-1221", "+541149631221")},
    {"icon": "food", "title": "Shabbat meals at Chabad", "text": "Shabbat meals for guests. Best to book ahead.", "place": ("Moreno 2095", maps("Moreno 2095 Buenos Aires")), "phone": ("+54 9 11 6787-9910", "+5491167879910")},
    {"icon": "bread", "title": "The Once neighbourhood", "text": "The city's historic Jewish heart: bakeries with challah on Fridays, kosher food and a huge textile market."},
    {"icon": "app", "title": "How to tell what's kosher", "text": "Download Nuestra App Kosher by Ajdut Israel. It lists kosher products sold in Argentinian supermarkets."},
  ],
  "memory": {
    "title": "Places that matter",
    "items": [
      ("Israeli Embassy Square", "Arroyo and Suipacha. A memorial where the Israeli embassy stood until it was destroyed in the 1992 bombing.", maps("Plaza Embajada de Israel Arroyo y Suipacha Buenos Aires")),
      ("The AMIA building", "Pasteur 633. The Jewish community centre, hit by the 1994 bombing. A memorial to the victims stands at the front.", maps("AMIA Pasteur 633 Buenos Aires")),
    ],
  },
})

C.append({
  "id": "health", "icon": "health", "nav": "Health and 24/7 emergencies",
  "title": "Health and emergencies, 24/7",
  "intro": "We hope you never need this. But if something happens, in the middle of the day or the middle of the night, it's all here. Save the numbers in your phone now.",
  "sos": [
    ("107", "Ambulance", "SAME, free, 24 hours in the city", "107"),
    ("911", "Police and emergencies", "From any phone, 24 hours", "911"),
    ("100", "Fire brigade", "24 hours", "100"),
  ],
  "insurance": {
    "title": "First of all: travel insurance",
    "text": "Since March 2025, the city's public hospitals charge foreigners who don't have an Argentinian ID. Emergency rooms are open 24 hours, but if you need medical help, call your travel insurance's 24/7 line first. They'll send you to a hospital or doctor in their network and save you big bills.",
  },
  "hospitals_title": "Private hospitals with an emergency room (Guardia)",
  "hospitals": [
    ("Hospital Alemán", "The German Hospital", "Av. Pueyrredón 1640", "+54 11 4827-7000", "+541148277000"),
    ("Hospital Británico", "The British Hospital", "Perdriel 74", "+54 11 4309-6400", "+541143096400"),
    ("Hospital Italiano", "The Italian Hospital", "Tte. Gral. Juan D. Perón 4190", "+54 11 4959-0200", "+541149590200"),
    ("Sanatorio Otamendi", "Otamendi Clinic", "Azcuénaga 870", "", ""),
  ],
  "dental_title": "Emergency dentist, 24 hours",
  "dental_text": "The city has dental hospitals with an emergency service open 24 hours a day, 365 days a year, no appointment needed. Here too, as a foreigner you may be charged.",
  "dental": [
    ("Hospital de Odontología Dr. José Dueñas", "Muñiz 15, Almagro", "4983-8983", "+541149838983"),
    ("Hospital de Odontología Dr. Ramón Carrillo", "Sánchez de Bustamante 2529, Recoleta", "4805-5521", "+541148055521"),
    ("Hospital Odontológico de la UBA", "The University of Buenos Aires dental school", "", ""),
  ],
  "pharmacy": {"title": "A pharmacy at night", "text": "Some pharmacies are open 24 hours. Search your maps app for “farmacia 24 horas” to find the nearest one."},
  "embassy": {
    "title": "Israeli Embassy in Buenos Aires",
    "address": ("Av. de Mayo 701, 10th floor", maps("Embajada de Israel Av. de Mayo 701 Buenos Aires")),
    "lines": [
      ("Embassy", "+54 11 3724-4500", "+541137244500"),
      ("Consulate", "+54 11 3724-4515", "+541137244515"),
      ("Foreign Ministry situation room, 24/7", "+972-2-530-3155", "+97225303155"),
    ],
    "email": "911@mfa.gov.il",
    "note": "Lost passport, arrest, hospital stay or any other trouble: the embassy and the situation room in Jerusalem are there for you.",
  },
  "phrases_title": "Spanish for the emergency room",
  "phrases": [
    ("Necesito un médico", "neh-seh-SEE-toh oon MEH-dee-koh", "I need a doctor"),
    ("Es una emergencia", "ess OO-nah eh-mehr-HEN-syah", "It's an emergency"),
    ("Me duele acá", "meh DWEH-leh ah-KAH", "It hurts here"),
    ("Tengo seguro de viaje", "TEN-goh seh-GOO-roh deh BYAH-heh", "I have travel insurance"),
    ("¿Dónde está la guardia?", "DOHN-deh ess-TAH lah GWAR-dyah", "Where is the emergency room?"),
  ],
})

C.append({
  "id": "barber", "icon": "scissors", "nav": "Barber",
  "title": "Daniel's pick: a barber",
  "intro": "Before a big night out, or just because you deserve it. This is the place Daniel recommends.",
  "barber": {
    "name": "Magnum Barber's House",
    "where": "Las Cañitas · Jorge Newbery 1852",
    "text": "A barbershop with a team of barbers and stylists: haircuts, beards, a full haircut-beard-and-grooming package, and even colour. Book on their website or on WhatsApp.",
    "services": ["Haircut", "Beard", "Full package", "Colour"],
    "site": "https://magnumbarbershouse.com/",
    "wa": ("+54 9 11 2255-2037", "5491122552037"),
    "ig": "magnumbarbershouse",
    "map": maps("Magnum Barber's House Jorge Newbery 1852 Buenos Aires"),
  },
})

C.append({
  "id": "spanish", "icon": "chat", "nav": "Local Spanish",
  "title": "Buenos Aires Spanish",
  "intro": "Even if you've learned some Spanish, it sounds different here. Two things that will make it click, and words you'll hear every day.",
  "rules": [
    ("LL and Y sound like “sh”", "pollo (chicken) sounds like “PO-sho”, and calle (street) sounds like “KA-sheh”."),
    ("Vos instead of tú", "This is how people say “you” to one person: “vos sos”, not “tú eres”."),
  ],
  "phrases": [
    ("Hola, ¿cómo andás?", "OH-lah, KOH-moh ahn-DAHS", "Hi, how's it going?"),
    ("¿Cuánto sale?", "KWAHN-toh SAH-leh", "How much is it?"),
    ("¿Aceptan tarjeta?", "ah-SEP-tahn tar-HEH-tah", "Do you take cards?"),
    ("La cuenta, por favor", "lah KWEN-tah, por fah-VOR", "The bill, please"),
    ("Dale", "DAH-leh", "OK, let's go (like “yalla”)"),
    ("Che", "cheh", "Hey, buddy"),
    ("Una birra", "OO-nah BEE-rrah", "One beer"),
  ],
})

IL_EXTRAS = {
  "eyebrow": "Nights in Buenos Aires",
  "title": "Two nights, two styles",
  "text": "Buenos Aires goes out late and goes out properly. Choose what your night looks like, and Daniel takes care of the rest.",
  "nights": [
    {
      "key": "crawl", "tag": "Bar crawl", "title": "A tour of bars in every style",
      "text": "A night of several bars, each with its own style: an Argentinian wine or vermouth bar, a hidden cocktail bar, local craft beer and a bar where locals actually go. Daniel leads the way, you just enjoy.",
      "points": ["Several bars in different styles", "Daniel with you all night", "Places locals go, not tourist spots"],
      "wa": "Hi Daniel! We'd like to do a bar crawl. We're ___ people, on ___.",
    },
    {
      "key": "club", "tag": "Full club night", "title": "Table, drinks and transport",
      "text": "The big night: a reserved table at a club, bottles and drinks on the table, entry without the queue, and transport there and back so you don't have to think about a thing. Start with a pre-game and keep going until morning.",
      "points": ["A reserved club table", "Bottles and drinks", "Transport there and back", "Fast entry, no queue"],
      "dress": "Before you go: the club dress code",
      "wa": "Hi Daniel! We'd like a full club night with a table, drinks and transport. We're ___ people, on ___.",
    },
  ],
  "shabbat": {
    "tag": "Friday night", "title": "Shabbat dinner with your whole group",
    "text": "Far from home on a Friday? Sit down together for a real Shabbat dinner: kiddush, challah, good food and one long table for your whole group. Perfect for army friends, families and groups of travellers.",
    "points": ["Your whole group together", "Kiddush, challah and good food", "In Buenos Aires, with Daniel"],
    "wa": "Hi Daniel! We'd like a Shabbat dinner for our group. We're ___ people, on Friday ___.",
  },
  "ask": "Details and price on WhatsApp",
  "note": "The price depends on your group size and plan, and is confirmed with you in advance. You pay ahead so everything is ready.",
  "age": "18+, bring a passport or ID",
}

IL_WELCOME = {
  "eyebrow": "Welcome",
  "title": "Welcome to Buenos Aires",
  "text": "When I came back to Buenos Aires, people opened their homes and their tables to me. Now I want to do the same for you: cook with you, take you out in the city, and make sure you feel at home from your very first day.",
  "sign": "Daniel",
  "role": "Your host in Buenos Aires",
  "pillars": [
    ("food", "Workshops", "Empanadas and mate in Daniel's home", "experiences", ""),
    ("moon", "Nights out", "A bar crawl or a full club night", "home", "#nights"),
    ("candles", "Shabbat dinner", "One table for your whole group", "home", "#shabbat"),
    ("pin", "Where to eat", "186 places, kosher and Israeli too", "places", ""),
    ("shield", "Guide for Israelis", "eSIM, money, safety, 24/7 help", "guide", ""),
  ],
}

PL = {
  "nav": "Where to eat",
  "title": "Where to eat in Buenos Aires: restaurants, kosher and Israeli · Felix Experiences",
  "description": "186 restaurants, cafés, kosher places and Israeli restaurants in Buenos Aires, by type and neighbourhood, with one-tap directions and booking.",
  "eyebrow": "Where to eat",
  "h1": "Where to eat in Buenos Aires",
  "lead": "Every place in one spot: parrillas, pizza, sushi, cafés, bars, 65 kosher places, and Israeli restaurants for when you miss hummus. Pick a type or a neighbourhood, and tap \u201cDirections\u201d to get there.",
  "stats": ["places", "kosher", "Israeli & Middle Eastern", "neighbourhoods"],
  "before_title": "Before you go out to eat",
  "before": [
    ("moon", "People eat late", "Dinner starts around 9 or 10 pm. An empty restaurant at 8 pm means you're early, not that it's bad."),
    ("app", "Book a table", "At weekends and at popular places, book ahead. Many restaurants take online bookings through systems like Meitre, CoverManager and Woki. Tap \u201cBook\u201d on the card."),
    ("clock", "Check the hours", "Opening hours change, and some places close one day a week. Tap \u201cDirections\u201d and check Google before you head out."),
    ("cash", "Tipping", "The usual tip in a restaurant is about 10%, preferably in cash. Many places also give a discount for paying in cash, so it's worth asking."),
    ("candles", "Kosher: Shabbat and holidays", "Most kosher places close from Friday afternoon until Saturday night, and on Jewish holidays. Plan ahead."),
    ("shield", "Check the certificate", "Each kosher place lists who certifies it, and when it's chalav Yisrael. Kashrut changes from time to time, so always check the certificate on site."),
  ],
  "all": "All",
  "search": "Search by name, food or neighbourhood",
  "hood_all": "All neighbourhoods",
  "count": "{n} places",
  "none": "No place matches that. Try another search, or ask Daniel on WhatsApp.",
  "nav_btn": "Directions", "book_btn": "Book", "call": "Call", "wa": "WhatsApp", "ig": "Instagram",
  "cert": "Kashrut",
  "kosher_note": "Kashrut changes from time to time. Check the certificate on site before you order.",
  "israeli_note": "These places are not kosher. They're for anyone who misses the taste of home and doesn't keep kosher.",
  "credit": "Based on the guides by Rotem Raz Rostovski of Los Porteños Israel, written with love for travellers from Israel.",
  "credit_url": "https://losportenosisrael.com/",
  "ask": "Question about a place? Message Daniel",
  "cats": {"kosher": "Kosher", "israeli": "Israeli & Middle Eastern", "local": "Argentinian & grill", "italian": "Pizza & Italian", "world": "World food",
           "casual": "Burgers, sandwiches & street food", "cafe": "Cafés, sweets & delis", "bars": "Bars & pubs", "far": "Further out"},
  "subs": {"meat": "Meat", "dairy": "Dairy, cafés, pizza & sushi", "bakery": "Bakeries", "market": "Supermarkets & grocers"},
  "hoods": {"palermo": "Palermo", "once": "Once, Balvanera & Abasto", "centro": "Downtown", "belgrano": "Belgrano & Núñez", "villacrespo": "Villa Crespo",
            "madero": "Puerto Madero", "recoleta": "Recoleta", "retiro": "Retiro", "santelmo": "San Telmo", "flores": "Flores", "chacarita": "Chacarita",
            "laboca": "La Boca", "colegiales": "Colegiales", "sancristobal": "San Cristóbal", "devoto": "Villa Devoto", "caballito": "Caballito", "far": "Further out"},
  "tags": {"romantic": "Romantic", "luxury": "Upscale", "families": "Good for families", "ayce": "All you can eat", "sports": "Sports on TV", "veg": "Vegetarian",
           "live": "Live music", "evening": "Evenings only", "market": "Inside the market", "cash": "Cash only", "book": "Book ahead", "late": "Open late",
           "closedmon": "Closed Mondays", "classic": "A classic", "empanadas": "Empanadas", "delivery": "Delivery", "cholov": "Chalav Yisrael", "glatt": "Glatt",
           "taxi": "30 to 60 min by taxi"},
  "teaser": {
    "eyebrow": "Where to eat",
    "title": "Restaurants, kosher and Israeli, all in one place",
    "text": "186 places by type and neighbourhood: the best parrillas, a pizzeria run by an older couple just like Giuseppe's in Tel Aviv, all-you-can-eat sushi, 65 kosher places, and Israeli restaurants for when you miss hummus. Every card has one-tap directions and booking.",
    "button": "See all the places",
  },
}
