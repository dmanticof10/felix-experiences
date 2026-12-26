# Felix Experiences: Israeli site (felixexperiences-il), English version.
# Same structure as il_guide.py (Hebrew). Written as natural English for Israeli visitors, not translated word by word.
# Facts and sources are the same as in il_guide.py (checked December 2026).

from il_guide import ICONS, maps

IL_MARQUEE = ["Empanadas", "Mate", "Asado", "Dulce de leche", "Tango", "Alfajores", "Mendoza wine", "Buenos Aires"]

IL_NAV_LABEL = "Guide for Israelis"

IL_HERO = {
  "eyebrow": "From Tel Aviv to Buenos Aires",
  "h1": "You have a friend in Buenos Aires",
  "lead": "Daniel is an Argentinian who served as a lone soldier in the IDF's Nahal Brigade. He hosts Israelis in his home for empanada and mate workshops, held in Hebrew, and he has put together a full city guide for you too: eSIM, money, safety, kosher food and 24/7 emergency numbers.",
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
  "text": "Here are the answers to the questions friends keep asking Daniel: how to get online the moment you land, how to pay at the best rate, where to eat kosher, and where to go if something happens in the middle of the night.",
  "button": "Read the full guide",
  "sos_title": "Save these in your phone before you land",
}

G = {
  "title": "Buenos Aires guide for Israelis · Felix Experiences",
  "description": "A practical guide for Israelis in Buenos Aires: Claro eSIM, money and the tourist exchange rate, getting around, safety, kosher food and Chabad, local Spanish and the barber Daniel recommends.",
  "eyebrow": "Guide for Israelis",
  "h1": "Buenos Aires: a guide for Israelis",
  "lead": "Everything worth knowing before and after you land, from Daniel. Read it once, save the emergency numbers, and start enjoying the city from day one.",
  "checked": "Information checked in December 2026. Numbers, prices and rules can change. In a real emergency: 107 for an ambulance, 911 for the police.",
  "jump": "Jump to a chapter",
  "copy": "Copy", "copied": "Copied",
  "call": "Call", "map": "Map", "route_map": "The whole route on a map", "site": "Website", "wa": "WhatsApp",
  "email_label": "Emergency email",
  "chapters": [],
}

C = G["chapters"]

C.append({
  "id": "landing", "icon": "esim", "nav": "Arrival and internet",
  "title": "Arrival, internet and time",
  "intro": "The first thing you'll want when you land is internet. Here's how to sort it out, plus a few things worth knowing before you arrive.",
  "feature": {
    "badge": "The most useful tip for your arrival",
    "title": "Claro eSIM",
    "text": "Claro is one of Argentina's biggest mobile networks. On their website you can open a new Argentinian line as an eSIM, with no SIM card to swap, and get a local number and mobile data.",
    "steps": [
      "Before you fly: check that your phone supports eSIM and isn't locked to one carrier.",
      "Open Claro's website and choose a new line with an eSIM.",
      "Scan the QR code you receive and turn the line on in your phone's settings.",
      "Keep your Israeli SIM switched on for text messages from your bank, and set the eSIM as your data line.",
    ],
    "note": "Keep your passport handy, as you may be asked to verify your identity. If anything goes wrong, you can also open a line at a Claro store with your passport.",
    "button": "Get a Claro eSIM",
    "url": "https://simple.claro.com.ar/esimple/",
  },
  "cards": [
    {"icon": "car", "title": "From the airport to the city", "text": "At Ezeiza airport (EZE), book an official taxi at the counters inside the terminal, or a ride through an app. Don't go with anyone who walks up to you in the arrivals hall offering a lift."},
    {"icon": "clock", "title": "Time and seasons", "text": "Argentina is on UTC−3 all year, with no daylight saving. That's 5 hours behind Israel in the Israeli winter and 6 hours behind in the Israeli summer. And the seasons are flipped: December to February is summer in Buenos Aires."},
    {"icon": "plug", "title": "Power and adapters", "text": "The power is 220 volts, almost the same as in Israel, so your chargers will work. But the sockets are type I (flat pins in a V shape), sometimes type C. Israeli three-pin plugs won't fit, so bring a universal adapter."},
  ],
})

C.append({
  "id": "money", "icon": "money", "nav": "Money",
  "title": "Money: how to pay at the best rate",
  "intro": "Argentina has several dollar exchange rates, and that confuses even the locals. The good news: for a foreign visitor it's actually simple.",
  "cards": [
    {"icon": "card", "title": "Your Israeli card works well", "text": "Payments with a Visa or Mastercard issued abroad are charged at the “tourist dollar” rate, a preferential rate close to the MEP rate. In other words, paying by card is usually a good deal."},
    {"icon": "cash", "title": "Bring some dollars in cash", "text": "Bring a few clean, undamaged dollar bills. Many restaurants give a 10% to 15% discount for paying in cash, so it's always worth asking."},
    {"icon": "alert", "title": "Don't change money on the street", "text": "Downtown you'll hear people calling “cambio, cambio”. Don't change money with them: you risk getting fake bills. Use an official exchange office or Western Union."},
    {"icon": "hotel", "title": "21% off your hotel", "text": "Foreign tourists don't pay VAT (21%) on accommodation, including breakfast if it's part of the price. To get it, pay with a card issued abroad and show your passport. Ask for it at check-in."},
  ],
})

C.append({
  "id": "moving", "icon": "metro", "nav": "Getting around",
  "title": "Getting around the city",
  "intro": "Buenos Aires is huge, but it's easy to get around. By day you walk and take the subway; at night you book a ride in an app.",
  "cards": [
    {"icon": "metro", "title": "Subway (Subte)", "text": "Tap a contactless card or your phone at the marked gates. You don't need to buy a SUBE card like the locals do."},
    {"icon": "car", "title": "At night: use an app", "text": "At night, book a ride in an app instead of hailing a taxi on the street. You see the price, the driver and the car's plate in advance. All the apps are explained below."},
    {"icon": "walk", "title": "By day: on foot", "text": "Palermo, Recoleta and San Telmo are great for walking. Comfortable shoes, a bottle of water, and the city is yours."},
  ],
  "apps": {
    "title": "The ride apps of Buenos Aires",
    "text": "Five apps work in the city. They all work in much the same way: you enter an address, see a price and a driver, and go. The difference is the price, how you pay and the kind of car.",
    "items": [
      {"name": "Uber", "tag": "Most widely used", "what": "The app most people in the city use. If you already use Uber at home, your account works here as it is.",
       "how": ["Enter where you're going and see the price before you book", "Choose a car type to fit your budget", "Pay with the card saved in the app, or in cash to the driver"]},
      {"name": "DiDi", "tag": "Often the cheapest", "what": "A Chinese app that caught on fast in Argentina thanks to its prices. It runs lots of discounts and promotions.",
       "how": ["Works like Uber: destination, price, driver", "Check the discounts when you open the app", "Pay by card or in cash"]},
      {"name": "inDrive", "tag": "You offer the price", "what": "Here you decide how much to pay. You offer a fare, and nearby drivers accept it or send a counteroffer.",
       "how": ["Enter your destination; the app suggests a starting fare", "Offer your price and get offers from drivers", "Pick a driver by price, rating and car, and pay the driver directly"]},
      {"name": "Cabify", "tag": "Smooth and reliable", "what": "A Spanish app used by many companies and offices in the city. Rides are smooth, usually in a clean, quiet car.",
       "how": ["Sign up and add a card before your flight", "See a fixed price up front", "Pay by card in the app"]},
      {"name": "Taxi Premium", "tag": "Official taxi", "what": "A long-standing Buenos Aires taxi company with its own app, approved by the City of Buenos Aires. Official taxis with licensed drivers, plus executive cars and vans for groups.",
       "how": ["Book a taxi in the app and get a notification when it's at the door", "The fare is whatever the taxi meter shows", "Every trip is monitored, and there's a 24-hour call centre"]},
    ],
    "tips_title": "Before you book",
    "tips": [
      "Download and sign up before your flight. Some apps send a code by SMS, so it's easiest while your phone is still on your home number.",
      "Before you get in, check that the plate and the driver match what the app shows.",
      "At night, wait for the car inside the venue or at the door, not on a dark street corner.",
      "More than four of you? Book two cars, or a large car in the app.",
    ],
  },
})

C.append({
  "id": "safety", "icon": "shield", "nav": "Safety",
  "title": "Safety, without the paranoia",
  "intro": "Buenos Aires is a pleasant and relatively safe city, but like any big city it has pickpockets. A few simple habits save a lot of trouble.",
  "cards": [
    {"icon": "phone", "title": "Keep your phone close", "text": "On the street and at outdoor café tables, keep your phone in your hand or pocket, not on the table. In crowded places, keep your bag closed and in front of you."},
    {"icon": "ring", "title": "Keep it low-key", "text": "Expensive watches and flashy jewellery are best left at the hotel, so you don't stand out as a tourist."},
    {"icon": "map", "title": "La Boca by day", "text": "In La Boca, stay around Caminito and go during the day. In the evening, get there and back by app, not on foot."},
  ],
  "sos_link": ("Every emergency number: police, embassy, Chabad, hospitals and Daniel 24/7", "On the Emergency & health page"),
})

C.append({
  "id": "food", "icon": "food", "nav": "Food and culture",
  "title": "Food, culture and nightlife",
  "intro": "This city lives late, eats great meat and drinks mate all day long. Here's how to feel like a local from your first evening.",
  "cards": [
    {"icon": "moon", "title": "Dinner at 10 pm", "text": "Locals have dinner around 9 or 10 pm, and the clubs only fill up after 2 am. Have a nap in the afternoon."},
    {"icon": "mate", "title": "Mate: “gracias” means “I'm done”", "text": "When someone passes you mate, you don't say thanks for every round. You only say “gracias” when you don't want any more. You'll learn the whole ritual in the mate workshop."},
    {"icon": "drop", "title": "The tap water is drinkable", "text": "In Buenos Aires you can drink from the tap. It saves money and plastic."},
    {"icon": "kiss", "title": "Hello with a kiss", "text": "Friends greet each other with one kiss on the cheek, men too. Don't be surprised, and feel free to kiss back."},
  ],
  "dress": {
    "id": "dress",
    "title": "Dress code for high-end clubs",
    "text": "At the best clubs in Buenos Aires, the door staff decide who gets in, and the first thing they look at is your shoes.",
    "yes": ["A dark button-up shirt", "Long trousers: dark jeans or chinos", "Clean, dark, closed shoes", "For women: an evening look, a dress or a smart outfit"],
    "no": ["Sandals and flip-flops (yes, that includes your Shoresh sandals)", "White sneakers", "Shorts", "Tank tops and football shirts", "Caps and hats"],
    "note": "Every club has its own rules. Not sure? Ask Daniel before you head out.",
  },
  "link": ("All of Daniel's local rules", "tips"),
})

C.append({
  "id": "kosher", "icon": "candles", "nav": "Kosher and Shabbat",
  "title": "Kosher food, Shabbat and Jewish life",
  "intro": "Buenos Aires is home to one of the largest Jewish communities outside Israel, around 200,000 people, with dozens of kosher restaurants and shops. If you keep kosher or Shabbat, you'll feel at home here.",
  "cards": [
    {"icon": "candles", "title": "Chabad Argentina", "text": "The main Chabad house. They can also help with Shabbat, kosher food and finding a minyan.", "place": ("Agüero 1164", maps("Chabad Lubavitch Argentina Agüero 1164 Buenos Aires")), "phone": ("+54 11 4963-1221", "+541149631221")},
    {"icon": "food", "title": "Shabbat meals at Chabad", "text": "Shabbat meals for guests. Best to book ahead.", "place": ("Moreno 2095", maps("Moreno 2095 Buenos Aires")), "phone": ("+54 9 11 6787-9910", "+5491167879910")},
    {"icon": "bread", "title": "The Once neighbourhood", "text": "The city's historic Jewish heart: bakeries with challah on Fridays, kosher food and a huge textile market."},
    {"icon": "app", "title": "How to tell what's kosher", "text": "Download Nuestra App Kosher by Ajdut Israel. It lists kosher products sold in Argentinian supermarkets."},
  ],
  "memory": {
    "title": "Places that matter",
    "items": [
      ("Israeli Embassy Square", "Arroyo and Suipacha. A memorial where the Israeli embassy stood until it was destroyed in the 1992 bombing.", maps("Plaza Embajada de Israel Arroyo y Suipacha Buenos Aires")),
      ("The AMIA building", "Pasteur 633. The Jewish community centre, destroyed in the 1994 bombing. A memorial to the victims stands at the front.", maps("AMIA Pasteur 633 Buenos Aires")),
    ],
  },
})

SOS = {
  "id": "health", "icon": "health", "nav": "Emergency & health",
  "page_title": "Emergency, health and 24/7 help for Israelis in Buenos Aires · Felix Experiences",
  "description": "Every emergency number in one place: ambulance, police, tourist police, the Israeli Embassy 24/7, Hatzalah, Chabad houses, hospitals, an emergency dentist, pharmacies, and Daniel 24/7.",
  "eyebrow": "Emergency, health and help",
  "h1": "If something happens, it's all here",
  "title": "Health and emergencies, 24/7",
  "save": "Save these numbers in your phone now",
  "jump": "Jump to",
  "sections": {"call": "Emergency numbers", "daniel": "Daniel 24/7", "hatzalah": "Hatzalah", "police": "Police & tourist help", "embassy": "Embassy & Chabad", "dental": "Dental", "medical": "Hospitals & insurance", "spanish": "Spanish for the ER"},
  "police_title": "Police and help for tourists",
  "police_text": "Theft, a lost passport or any problem with a business or service: the city has a police station just for tourists, and an ombudsman who helps for free.",
  "police": [
    ("Tourist police (Comisaría del Turista)", "24/7, also on WhatsApp. They also help if you lose your passport.", "+54 9 11 5050-9260", "+5491150509260", True),
    ("Tourist ombudsman (Defensoría del Turista)", "Complaints and help for tourists, free of charge.", "+54 9 11 5026-1318", "+5491150261318", True),
  ],
  "magaly": {
    "tag": "Dental emergency, 24/7",
    "title": "Toothache? Go straight to Magaly",
    "text": "For any dental problem or emergency, talk directly to Dr. Magalí Strugo at the Check Up clinic. She's a good friend of Daniel's, takes care of everything to do with teeth and is available 24/7 for emergencies. The button opens a ready-made message to her in Spanish saying Daniel sent you.",
    "name": "Dra. Magalí Strugo · Check Up",
    "addr": ("Av. Corrientes 2783, 12th floor \"A\", Balvanera", maps("Check-Up Consultorio Av. Corrientes 2783 Buenos Aires")),
    "wa": ("+54 9 11 7236-7366", "+5491172367366"),
    "phone": ("+54 9 11 2009-8655", "+5491120098655"),
    "site": "https://checkup.com.ar/",
    "wa_text": "Hola Magalí, te escribo de parte de Daniel (Felix Experiences). Tengo un problema dental y necesito ayuda.",
    "wa_label": "WhatsApp Magaly",
    "call_label": "Call the clinic",
    "site_label": "Check Up's website",
  },
  "dental_more": "If you also need a public dental hospital, these are open 24 hours:",
  "intro": "We hope you never need this. But if something happens, in the middle of the day or the middle of the night, it's all here. Save the numbers in your phone now.",
  "sos": [
    ("107", "Ambulance", "SAME, free, 24 hours in the city", "107"),
    ("911", "Police and emergencies", "From any phone, 24 hours", "911"),
    ("100", "Fire brigade", "24 hours", "100"),
  ],
  "daniel": {
    "tag": "Daniel, 24/7",
    "title": "In a life-threatening situation? I'm here for you",
    "text": "First call 107 (ambulance) or 911. Straight after that, call me. My ringer is always on, 24/7, even in the middle of the night, and I'll be more than happy to help as fast as I can. I have strong contacts and family all around Argentina.",
    "sign": "Daniel",
    "tile": "Daniel · 24/7 for life-threatening emergencies",
    "call": "Call Daniel",
    "wa": "WhatsApp",
    "number": ("+54 9 11 2581-6767", "+5491125816767"),
  },
  "insurance": {
    "title": "First of all: travel insurance",
    "text": "Since March 2025, the city's public hospitals charge foreigners who don't have an Argentinian ID. Emergency rooms are open 24 hours, but if you need medical help, call your travel insurance's 24/7 line first. They'll send you to a hospital or doctor in their network and save you from big bills.",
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
      ("Embassy emergency line", "+54 9 11 3950-1427", "+5491139501427"),
      ("Foreign Ministry situation room in Jerusalem, 24/7", "+972-2-530-3155", "+97225303155"),
      ("Embassy (office hours)", "+54 11 3724-4500", "+541137244500"),
      ("Consulate (office hours)", "+54 11 3724-4515", "+541137244515"),
    ],
    "email": "911@mfa.gov.il",
    "note": "Lost passport, arrest, hospital stay or any other trouble: the embassy and the situation room in Jerusalem are there for you. Outside office hours, call the emergency line or the situation room.",
  },
  "chabad": {
    "title": "Any Chabad house in Argentina will help you",
    "text": "Argentina has dozens of Chabad houses, in Buenos Aires and in the places travellers visit, such as Bariloche. With any problem, big or small, you can knock on the door: they'll help you, point you in the right direction and speak Hebrew with you.",
    "main": ("Chabad Argentina, Agüero 1164", "+54 11 4963-1221", "+541149631221"),
    "find": ("Find the nearest Chabad house", maps("Beit Jabad Chabad")),
  },
  "hatzalah": {
    "tag": "Hatzalah, 24/7 including Shabbat and holidays",
    "title": "Hatzalah Argentina: the Jewish community's ambulance",
    "tile": ("Hatzalah Argentina", "The Jewish community's ambulance"),
    "text": "Hatzalah Argentina (Jevra Hatzalah) is the Jewish community's volunteer emergency service, free of charge. They're trained emergency medical technicians based at two stations in the city, in Once and Flores, and they're on duty 24 hours a day, Shabbat and holidays included.",
    "first": "In any life-threatening situation, call 107 (ambulance) first.",
    "phone": ("", ""), "call": "Call Hatzalah",
    "app_text": "Hatzalah doesn't publish an emergency number on its website. Message them on WhatsApp before you fly, ask for the current emergency number and save it in your phone. They also have an app with their numbers, but it hasn't been updated for a long time, so check with them that the number is right:",
    "apps": [("App Store", "https://apps.apple.com/us/app/jevra-hatzalah-argentina/id1476198777"), ("Google Play", "https://play.google.com/store/apps/details?id=org.jevrahatzalah.jevrahatzalah")],
    "when_title": "What they help with",
    "when": ["Trouble breathing, choking or a severe asthma attack", "Sudden chest pain, a suspected heart attack or cardiac arrest", "A suspected stroke, fainting or loss of consciousness", "Allergic reactions, poisoning, bleeding or a sudden birth", "Broken bones, deep wounds, burns or a head injury"],
    "bases": [("Once station", "Boulogne Sur Mer 647", maps("Boulogne Sur Mer 647 Balvanera Buenos Aires")), ("Flores station", "Gral. José G. Artigas 626", maps("General José Gervasio Artigas 626 Flores Buenos Aires"))],
    "wa_label": "Hatzalah on WhatsApp", "wa": "+5491152364373", "wa_show": "+54 9 11 5236-4373", "wa_note": "This is the general number from their website. It isn't marked as an emergency line, so in an emergency call 107.",
    "facts_title": "More about Hatzalah Argentina",
    "facts": ["Active for about ten years, with more than 100 volunteers and over 8,000 emergencies attended.", "An operator is always available to take calls and send out volunteers and equipment.", "It runs on donations alone, and volunteers don't accept donations while treating someone.", "The Hatzalah Salud programme gives free medical consultations to people without health cover."],
    "site_label": "Hatzalah's website", "site": "https://jevrahatzalah.org/", "ig": "https://www.instagram.com/jevra_hatzalah_argentina/", "email": "contacto@jevrahatzalah.org",
  },
  "phrases_title": "Spanish for the emergency room",
  "phrases": [
    ("Necesito un médico", "neh-seh-SEE-toh oon MEH-dee-koh", "I need a doctor"),
    ("Es una emergencia", "ess OO-nah eh-mehr-HEN-syah", "It's an emergency"),
    ("Me duele acá", "meh DWEH-leh ah-KAH", "It hurts here"),
    ("Tengo seguro de viaje", "TEN-goh seh-GOO-roh deh BYAH-heh", "I have travel insurance"),
    ("¿Dónde está la guardia?", "DOHN-deh ess-TAH lah GWAR-dyah", "Where is the emergency room?"),
  ],
}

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
  "intro": "Even if you've learned some Spanish, it sounds different here. Here are two things that will make it click, plus words you'll hear every day.",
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
  "text": "Buenos Aires goes out late, and it goes out properly. Choose the kind of night you want, and Daniel takes care of the rest.",
  "nights": [
    {
      "key": "crawl", "tag": "Bar crawl", "title": "A tour of bars, each with its own style",
      "text": "Five great bars in Palermo Soho, all a short walk from each other. Daniel leads the way, you just enjoy, and at the end of the night you carry on to a club with free entry.",
      "points": ["Five bars in different styles, all on foot", "Daniel with you all night", "At the end: free entry to a club"],
      "route": "See the full bar route",
      "wa": "Hi Daniel! We'd like to do a bar crawl. We're _ people, on _.",
    },
    {
      "key": "club", "tag": "Full club night", "title": "Table, drinks and transport",
      "text": "The big night: a reserved table at a club, bottles and drinks on the table, entry without the queue, and transport there and back so you don't have to think about a thing. Start with a pre-game and keep going until morning.",
      "points": ["A reserved club table", "Bottles and drinks", "Transport there and back", "Fast entry, no queue"],
      "dress": "Before you go: the club dress code",
      "wa": "Hi Daniel! We'd like a full club night with a table, drinks and transport. We're _ people, on _.",
    },
  ],
  "shabbat": {
    "tag": "Friday night", "title": "Shabbat dinner with your whole group",
    "text": "Far from home on a Friday? Sit down together for a real Shabbat dinner: kiddush, challah, good food and one long table for your whole group. Perfect for army friends, families and groups of travellers.",
    "points": ["Your whole group together", "Kiddush, challah and good food", "In Buenos Aires, with Daniel"],
    "wa": "Hi Daniel! We'd like a Shabbat dinner for our group. We're _ people, on Friday _.",
  },
  "route": {
    "eyebrow": "The bar crawl route",
    "title": "Five bars, all on foot, then a club",
    "text": "Every bar on the route is in Palermo Soho, the liveliest neighbourhood in the city at night. Between bars you walk a few minutes, and every stop feels like a different world.",
    "walk": "min walk",
    "stops": [
      {"name": "CoChinChina", "style": "Asian-inspired cocktails", "text": "A cocktail bar inspired by Vietnam and old France that has already made the World's 50 Best Bars list. We start in style.", "addr": "Armenia 1540"},
      {"name": "Rey de Copas", "style": "Old mansion with a rooftop", "text": "A bar inside an old mansion, with rooms on several floors, art on the walls and a roof terrace. Great for groups.", "addr": "Gorriti 5176", "walk": 8},
      {"name": "Victoria Brown", "style": "Hidden speakeasy", "text": "From outside it looks like an ordinary café. Behind a heavy iron door is a Victorian-style bar full of gears and machinery.", "addr": "Costa Rica 4827", "walk": 7},
      {"name": "Tres Monos", "style": "One of the world's best", "text": "A small, no-fuss corner bar with a pink neon sign. In 2026 it made the World's 50 Best Bars list again.", "addr": "Guatemala 4899", "walk": 6},
      {"name": "Victor Audio Bar", "style": "Vinyl listening bar", "text": "The city's first listening bar: vinyl records, a superb sound system and cocktails. It's also on the 2026 World's 50 Best Bars list.", "addr": "Soler 5130", "walk": 5},
    ],
    "finale": {"title": "And from there: a club, with free entry", "text": "We end the bar crawl in style. From the last bar we carry on together to a club, and entry is free. Daniel picks the club that suits that night best."},
    "note": "The route can change depending on the night, the size of your group and space at the bars. Daniel confirms the route with you before you go out.",
    "button": "Want a bar crawl? Message Daniel",
  },
  "ask": "Details and price on WhatsApp",
  "note": "The price depends on the size of your group and the plan, and we confirm it with you in advance. You pay ahead, so everything is ready when you arrive.",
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
    ("moon", "Nightlife", "What's open each night, and a bar crawl with Daniel", "nights", ""),
    ("candles", "Shabbat dinner", "One table for your whole group", "home", "#shabbat"),
    ("pin", "Where to eat", "186 places, kosher and Israeli too", "places", ""),
    ("shield", "Guide for Israelis", "eSIM, money, transport, kosher", "guide", ""),
    ("siren", "Emergency & health", "Embassy, Chabad, doctors and Daniel 24/7", "sos", ""),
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
    ("shield", "Check the certificate", "Each kosher place shows who certifies it, and whether it's chalav Yisrael. Kashrut changes from time to time, so always check the certificate on site."),
  ],
  "all": "All",
  "search": "Search by name, food or neighbourhood",
  "hood_all": "All neighbourhoods",
  "count": "{n} places",
  "none": "No places match your search. Try another one, or ask Daniel on WhatsApp.",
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

# ---------------- what's open every night (page /nights/) ----------------
NI = {
  "title": "What's open every night in Buenos Aires · Felix Experiences",
  "description": "A weekly board for Israeli travellers: which clubs, bars, tango halls and activities are open each day in Buenos Aires, with hours, addresses and maps.",
  "nav": "Nightlife",
  "eyebrow": "Buenos Aires nightlife",
  "h1": "What's open tonight?",
  "lead": "A column for every day of the week: clubs, bars, tango and activities, with opening hours and addresses, so you know exactly where to go every night of your trip.",
  "checked": "Opening hours as published by each venue, checked in December 2026. Clubs change their nights with the season, holidays and events, so check the venue's Instagram or ask Daniel before you go.",
  "start": "Monday",
  "days": {"mon": "Mon", "tue": "Tue", "wed": "Wed", "thu": "Thu", "fri": "Fri", "sat": "Sat", "sun": "Sun"},
  "days_long": {"mon": "Monday", "tue": "Tuesday", "wed": "Wednesday", "thu": "Thursday", "fri": "Friday", "sat": "Saturday", "sun": "Sunday"},
  "tonight": "Tonight",
  "kinds": {"all": "All", "club": "Clubs", "bar": "Bars", "tango": "Tango", "day": "Day & evening"},
  "areas": {"palermo": "Palermo", "costanera": "Costanera", "abasto": "Abasto", "almagro": "Almagro", "centro": "Downtown",
            "recoleta": "Recoleta", "retiro": "Retiro", "santelmo": "San Telmo", "villacrespo": "Villa Crespo", "mataderos": "Mataderos"},
  "from": "from ",
  "daytime": "During the day",
  "map": "Map",
  "daniel_badge": "Via Daniel",
  "daniel_legend": "Clubs Daniel works with: he can arrange tables, entry and bottles.",
  "count": "{n} places",
  "empty": "Nothing of this type on this day. Try another filter.",
  "prev": "Previous day", "next": "Next day",
  "shabbat": {"title": "Shabbat dinner with the group", "text": "Kiddush, challah and good food, together. After dinner the night is just starting: clubs open after midnight.", "link": "About the Shabbat dinner"},
  "motzash": "Keeping Shabbat? Saturday night is perfect: clubs only open after midnight, so you don't miss a thing.",
  "sunday_note": "Most clubs are closed on Sunday night. It's the night for tango, a good bar and some rest.",
  "with_daniel": {
    "eyebrow": "Don't want to plan?",
    "title": "Daniel sorts out your night",
    "text": "A bar crawl on foot through five bars with free club entry at the end, or a full night with a table, bottles, transport and fast entry. You just pick the night.",
    "crawl": "Bar crawl", "club": "Club night",
    "wa": "Hi Daniel! We want to go out in Buenos Aires. We're _ people, on _.",
    "ask": "Ask Daniel on WhatsApp",
  },
  "tips_title": "How the night works here",
  "tips": [
    ("clock", "Everything starts late", "Dinner is around 22:00, bars until 01:30, and clubs only fill up between 02:00 and 03:00 and close in the morning."),
    ("list", "Get on the list", "Many clubs give free or cheaper entry to people on the guest list until a set time. Sign up through the venue's Instagram, or through Daniel."),
    ("passport", "ID", "Clubs ask for original ID at the door. Bring your passport and leave a copy at the hotel."),
    ("money", "Some cash", "Some places only take the cover charge in pesos, in cash. Keep a little on you."),
    ("ring", "Dress code", "Upscale clubs won't let you in with sandals, shorts or football shirts."),
    ("car", "Ride home in an app", "The subway isn't running at those hours. Book a ride in an app and wait inside."),
  ],
  "dress_link": "The full dress code",
  "apps_link": "The ride apps",
  "teaser": {"eyebrow": "Nightlife", "title": "What's open tonight?", "text": "Tonight's picks, based on the day in Buenos Aires. The full board has a column for every day of the week.", "button": "See the full weekly board"},
}

# Book through Daniel (17 Dec 2026): hero box on Where to eat, and a button on high-end cards
PL.update({
  'dn_title': 'Need a table fast, or help booking?',
  'dn_text': "Message Daniel on WhatsApp and he'll book it for you. For upscale restaurants, always contact Daniel first.",
  'dn_btn': 'Message Daniel',
  'dn_msg': 'Hi Daniel! Can you help me book a restaurant?',
  'dn_card': 'Book through Daniel',
  'dn_card_msg': 'Hi Daniel! Can you help me book a table at {name}?',
})
