# Felix Experiences, international site (felix-experiences.netlify.app): English text for the city pages
# (where to eat, what's open each night, emergency & health). Same facts as the Israeli site (il_guide*.py),
# rewritten for travellers from anywhere. Checked December 2026.

from il_guide import ICONS, maps

G = {"copy": "Copy", "copied": "Copied", "call": "Call", "map": "Map", "site": "Website", "wa": "WhatsApp", "email_label": "Email"}

HUB = {
  "eyebrow": "Plan your stay",
  "title": "Buenos Aires, sorted",
  "text": "Daniel's local know-how, free for everyone: where to eat, what's open each night, and who to call if something goes wrong.",
  "cards": [
    ("moon", "nights", "What's open tonight", "Clubs, bars, tango and markets for every day of the week, with opening hours."),
    ("food", "places", "Where to eat", "186 restaurants, cafés and bars by type and neighbourhood, with one-tap directions."),
    ("siren", "sos", "Emergency & health", "Emergency numbers, hospitals, a 24/7 dentist and Daniel's own 24/7 line."),
  ],
}

PL = {
  "nav": "Where to eat",
  "title": "Where to eat in Buenos Aires: 186 restaurants, cafés and bars · Felix Experiences",
  "description": "186 restaurants, cafés, bars and kosher places in Buenos Aires, by type and neighbourhood, with one-tap directions and booking.",
  "eyebrow": "Where to eat",
  "h1": "Where to eat in Buenos Aires",
  "lead": "Every place in one spot: parrillas, pizza, sushi, cafés, bars, kosher places and Middle Eastern food. Pick a type or a neighbourhood, and tap \u201cDirections\u201d to get there.",
  "stats": ["places", "kosher", "Middle Eastern", "neighbourhoods"],
  "before_title": "Before you go out to eat",
  "before": [
    ("moon", "People eat late", "Dinner starts around 9 or 10 pm. An empty restaurant at 8 pm means you're early, not that it's bad."),
    ("app", "Book a table", "At weekends and at popular places, book ahead. Many restaurants take online bookings through systems like Meitre, CoverManager and Woki. Tap \u201cBook\u201d on the card."),
    ("clock", "Check the hours", "Opening hours change, and some places close one day a week. Tap \u201cDirections\u201d and check Google before you head out."),
    ("cash", "Tipping", "The usual tip in a restaurant is about 10%, preferably in cash. Many places also give a discount for paying in cash, so it's worth asking."),
    ("candles", "Kosher places", "Most kosher places close from Friday afternoon until Saturday night, and on Jewish holidays. Plan ahead."),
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
  "israeli_note": "These places serve Israeli and Middle Eastern food, and they are not kosher.",
  "credit": "Based on the guides by Rotem Raz Rostovski of Los Porteños Israel.",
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
}

NI = {
  "title": "What's open every night in Buenos Aires · Felix Experiences",
  "description": "A weekly board of clubs, bars, tango halls and markets in Buenos Aires: what's open each day, with opening hours, addresses and maps.",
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
  "sunday_note": "Most clubs are closed on Sunday night. It's the night for tango, a good bar and some rest.",
  "with_daniel": {
    "eyebrow": "Don't want to plan?",
    "title": "Daniel sorts out your night",
    "text": "Tell Daniel what kind of night you want, and he arranges it: the right bars, a table at a club, fast entry and a ride there and back.",
    "wa": "Hi Daniel! We'd like to go out in Buenos Aires. We're _ people, on _.",
    "ask": "Ask Daniel on WhatsApp",
  },
  "tips_title": "How the night works here",
  "tips": [
    ("clock", "Everything starts late", "Dinner is around 22:00, bars until 01:30, and clubs only fill up between 02:00 and 03:00 and close in the morning."),
    ("list", "Get on the list", "Many clubs give free or cheaper entry to people on the guest list until a set time. Sign up through the venue's Instagram, or through Daniel."),
    ("passport", "ID", "Clubs ask for original ID at the door. Bring your passport and leave a copy at the hotel."),
    ("money", "Some cash", "Some places only take the cover charge in pesos, in cash. Keep a little on you."),
    ("ring", "Dress code", "Upscale clubs won't let you in with sandals, shorts or football shirts. Dark shirt, long trousers, closed shoes."),
    ("car", "Ride home in an app", "The subway isn't running at those hours. Book a ride in an app such as Uber or Cabify and wait inside."),
  ],
  "links": [("Daniel's local rules", "tips", "")],
  "teaser": {"eyebrow": "Nightlife", "title": "What's open tonight?", "text": "Tonight's picks, based on the day in Buenos Aires. The full board has a column for every day of the week.", "button": "See the full weekly board"},
}

SOS = {
  "id": "health", "icon": "health", "nav": "Emergency & health",
  "page_title": "Emergency, health and 24/7 help in Buenos Aires · Felix Experiences",
  "description": "Every emergency number in one place: ambulance, police, tourist police, hospitals, a 24/7 emergency dentist, pharmacies, your embassy, and Daniel 24/7.",
  "eyebrow": "Emergency, health and help",
  "h1": "If something happens, it's all here",
  "intro": "We hope you never need this. But if something happens, in the middle of the day or the middle of the night, it's all here. Save the numbers in your phone now.",
  "save": "Save these numbers in your phone now",
  "jump": "Jump to",
  "sections": {"call": "Emergency numbers", "daniel": "Daniel 24/7", "police": "Police & tourist help", "embassy": "Your embassy", "dental": "Dental", "medical": "Hospitals & insurance", "spanish": "Spanish for the ER"},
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
  "police_title": "Police and help for tourists",
  "police_text": "Theft, a lost passport or any problem with a business or service: the city has a police station just for tourists, and an ombudsman who helps for free.",
  "police": [
    ("Tourist police (Comisaría del Turista)", "24/7, also on WhatsApp. They also help if you lose your passport.", "+54 9 11 5050-9260", "+5491150509260", True),
    ("Tourist ombudsman (Defensoría del Turista)", "Complaints and help for tourists, free of charge.", "+54 9 11 5026-1318", "+5491150261318", True),
  ],
  "embassy": {
    "title": "Your embassy in Buenos Aires",
    "text": "Lost passport, arrest, hospital stay or any serious trouble: your country's embassy or consulate is there to help its citizens. Argentina's Foreign Ministry keeps the official list of every embassy in the country, with addresses and phone numbers. Find yours before you travel and save its emergency number.",
    "button": "Find your embassy",
    "url": "https://www.cancilleria.gob.ar/en/guia_representaciones/embajadas",
  },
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
  "dental_title": "Emergency dentist, 24 hours",
  "dental_more": "If you also need a public dental hospital, these are open 24 hours (as a foreigner you may be charged):",
  "dental": [
    ("Hospital de Odontología Dr. José Dueñas", "Muñiz 15, Almagro", "4983-8983", "+541149838983"),
    ("Hospital de Odontología Dr. Ramón Carrillo", "Sánchez de Bustamante 2529, Recoleta", "4805-5521", "+541148055521"),
    ("Hospital Odontológico de la UBA", "The University of Buenos Aires dental school", "", ""),
  ],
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
  "pharmacy": {"title": "A pharmacy at night", "text": "Some pharmacies are open 24 hours. Search your maps app for \u201cfarmacia 24 horas\u201d to find the nearest one."},
  "phrases_title": "Spanish for the emergency room",
  "phrases": [
    ("Necesito un médico", "neh-seh-SEE-toh oon MEH-dee-koh", "I need a doctor"),
    ("Es una emergencia", "ess OO-nah eh-mehr-HEN-syah", "It's an emergency"),
    ("Me duele acá", "meh DWEH-leh ah-KAH", "It hurts here"),
    ("Tengo seguro de viaje", "TEN-goh seh-GOO-roh deh BYAH-heh", "I have travel insurance"),
    ("¿Dónde está la guardia?", "DOHN-deh ess-TAH lah GWAR-dyah", "Where is the emergency room?"),
  ],
}


# ---- 17 Dec 2026: Where to eat is for everyone on this site: no kosher places, the most recommended restaurants first
PL["title"] = 'Where to eat in Buenos Aires: 174 recommended restaurants, cafés and bars · Felix Experiences'
PL["description"] = '174 restaurants, cafés and bars in Buenos Aires, from Michelin-starred tables to classic parrillas, pizza and street food, by type and neighbourhood, with one-tap directions.'
PL["lead"] = "From the city's Michelin-starred tables to its classic parrillas, pizzerias, cafés and bars, across every style and culture. Start with the most recommended, pick a type or a neighbourhood, and tap “Directions” to get there."
PL["stats"] = ['places', 'most recommended', 'Michelin-starred', 'neighbourhoods']
PL["before"] = [b for b in PL["before"] if b[0] not in ("candles", "shield")] + [('crown', 'Book the top tables early', 'The most recommended places, especially the Michelin-starred ones, fill up weeks ahead. Book as soon as your dates are set.'), ('list', 'What the labels mean', '“Michelin” and “Bib Gourmand” come from the Michelin Guide Buenos Aires 2026; “50 Best” is The 50 Best Restaurants Latin America 2026. Bib Gourmand means great food at a fair price.')]
PL["cats"].update({'top': 'Most recommended', 'fine': 'Modern & tasting menus', 'israeli': 'Middle Eastern & Jewish'})
PL["tags"].update({'star2': '2 Michelin stars', 'star1': '1 Michelin star', 'fifty': '50 Best Latin America 2026', 'bib': 'Michelin Bib Gourmand', 'michelin': 'Michelin Guide 2026', 'queue': 'No bookings: arrive early'})
PL["top_note"] = 'Michelin Guide Buenos Aires 2026 and The 50 Best Restaurants Latin America 2026: stars first, then the 50 Best, Bib Gourmand and the rest of the Michelin selection.'
PL["credit"] = 'Sources: the Michelin Guide Buenos Aires 2026, The 50 Best Restaurants Latin America 2026 and the guides by Rotem Raz Rostovski (Los Porteños Israel).'
PL["credit_links"] = [('Michelin Guide', 'https://guide.michelin.com/ar/es/ciudad-autonoma-de-buenos-aires/restaurantes'), ('The 50 Best Latin America', 'https://www.the50.com/latinamerica/en/list'), ('losportenosisrael.com', 'https://losportenosisrael.com/')]
HUB["cards"][1] = (HUB["cards"][1][0], HUB["cards"][1][1], HUB["cards"][1][2], '174 restaurants, cafés and bars, from Michelin stars to classic parrillas, with one-tap directions.')

# Book through Daniel (17 Dec 2026): hero box on Where to eat, and a button on high-end cards
PL.update({
  'dn_title': 'Need a table fast, or help booking?',
  'dn_text': "Message Daniel on WhatsApp and he'll book it for you. For high-end restaurants, like Don Julio, always contact Daniel first.",
  'dn_btn': 'Message Daniel',
  'dn_msg': 'Hi Daniel! Can you help me book a restaurant?',
  'dn_card': 'Book through Daniel',
  'dn_card_msg': 'Hi Daniel! Can you help me book a table at {name}?',
})
