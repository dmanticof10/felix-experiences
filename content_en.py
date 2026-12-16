# Felix Experiences — all English website text (version 2, shorter)
# A Hebrew file (content_he.py) will follow the same keys.

C = {
  "lang": "en", "dir": "ltr", "locale": "en_US", "lang_name": "English",

  # ---------- shared ----------
  "nav": [("home", "Home"), ("experiences", "Experiences"), ("about", "Our story")],
  "reserve": "Reserve",
  "reserve_long": "Reserve your place",
  "menu": "Menu", "close": "Close",
  "skip": "Skip to content",
  "logo_label": "Felix Experiences, home",
  "per_person": "per person",
  "tap_flip": "See details",
  "flip_back": "Back",
  "bar_note": "From $30 · Free to reserve",
  "wa_label": "Message us on WhatsApp",
  "wa_hello": "Hi Daniel! I have a question about Felix Experiences.",
  "whatsapp": "WhatsApp",
  "your_photo": "Your photo",
  "place_city": "Buenos Aires",
  "place_name": "Caballito<br>Parque Centenario",

  "cta": {
    "eyebrow": "Come over", "title": "There is always one more chair",
    "text": "Tell us which evening you would like and how many of you there are. Daniel replies personally, usually within a few hours.",
    "secondary": "See the experiences",
    "fine": "Free to reserve · Free cancellation up to 24 hours before",
  },

  "footer": {
    "tagline": "Small-group Argentine cultural experiences in Caballito, Buenos Aires. Hosted by a local, named after a grandfather.",
    "where": "Caballito, two blocks from Parque Centenario",
    "faq_title": "Quick answers",
    "contact_title": "Talk to Daniel",
    "contact_text": "No call centre, no booking desk. Messages go straight to your host, in English or Spanish, usually answered within a few hours.",
    "hours": "Sunday to Friday, about 2 to 3 hours",
    "copyright": "© 2026 Felix Experiences. Buenos Aires, Argentina.",
    "dedication": "Named after Felix, who never let anybody feel like a stranger.",
  },

  "faq": [
    ("What language are the evenings in?", "English or Spanish, your choice. Tell us which when you reserve."),
    ("Do I pay when I reserve?", "No. Reserving is free and needs no card. You pay on the evening by card, cash (pesos or dollars), Mercado Pago or PayPal."),
    ("How many people will be there?", "Shared evenings have up to twelve guests, often fewer. Any experience can also be booked privately, from 2 up to 20 guests."),
    ("I'm vegetarian, gluten-free or not drinking.", "No problem. Vegetarian and gluten-free versions are made properly, and there are full alcohol-free pairings. Just tell us when you reserve."),
    ("Where are you, and is it accessible?", "Caballito, two blocks from Parque Centenario, about fifteen minutes from Palermo by taxi. Ground floor, no stairs, wheelchair accessible. The exact address comes by WhatsApp once you're confirmed."),
    ("What if I need to cancel?", "Cancel up to 24 hours before and you owe nothing. Inside 24 hours, please tell us as soon as you can, because the shopping for your group is already done."),
    ("Can I book for tonight?", "Sometimes. WhatsApp is the fastest way to find out."),
  ],

  "pay_methods": ["Visa", "Mastercard", "American Express", "PayPal", "Mercado Pago", "Cash (ARS or USD)"],

  # ---------- experiences (used on cards and on the Experiences page) ----------
  "exp": {
    "empanada": {
      "tag": "Cooking workshop", "title": "Empanada workshop", "price": 40,
      "blurb": "Cook the filling together, learn four ways to fold and seal empanadas, including the famous repulgue, then bake and share them with a glass of Mendoza red.",
      "facts": ["About 2 to 3 hours, Sunday to Friday", "Up to 12 guests, or private from 2"],
      "included": ["All ingredients", "Mendoza wine, or alcohol-free pairings", "A tableful of empanadas as your dinner", "The family recipes to take home"],
      "photo": ("empanadas/filling.jpg", "A tray of empanadas sealed by hand with the braided repulgue, ready for the oven"),
      "intro": "Every Argentine family argues about empanadas. By the end of the evening you will have a side in that argument, and the hands to back it up.",
      "steps": [
        ("A glass first", "Mendoza red or a mocktail, and a chat about what Argentines actually eat."),
        ("The story", "Where empanadas come from, and why every province makes them its own way, from Salta to Tucumán."),
        ("The filling", "We cook it together: classic beef, with vegetarian and gluten-free versions made properly alongside."),
        ("Four folds", "The braided repulgue and three more shapes. Bakeries use different folds to show what is inside, and you will learn four to take home."),
        ("Oven, then table", "Straight from the oven onto the table. We eat everything we made, and the evening turns into dinner."),
      ],
      "scroll_hint": "Scroll to fold one",
      "gallery": [("empanadas/folding.jpg", "Freshly baked empanadas in different folds on a wooden board, with sauces"),
                  ("empanadas/wine.jpg", "A cork stamped Wine of Argentina resting beside a wine glass")],
    },
    "mate": {
      "tag": "Signature ritual", "title": "Mate workshop", "price": 30,
      "blurb": "Paint your own mate cup, learn the ritual and its rules, then share the first round from the cup you made.",
      "facts": ["About 2 to 3 hours, Sunday to Friday", "Up to 12 guests, or private from 2"],
      "included": ["A mate cup you paint and keep", "All paints and materials", "Yerba mate to take home", "Facturas and traditional snacks"],
      "photo": ("media:mate-cup", "A wooden mate cup with a steel bombilla on the workshop table, next to a Felix Experiences card"),
      "intro": "Mate is not a drink, it is a way of including someone. This is the evening I would send my own friends to first.",
      "steps": [
        ("Choose your cup", "A bare cup, brushes and paint. No artistic skill required."),
        ("While the paint dries", "Where mate comes from, and how it travelled from the Guaraní into every Argentine kitchen."),
        ("The rules nobody tells you", "Who pours, which way the circle turns, and what gracias really means."),
        ("The first round", "Brewed properly and shared from the cups you made, with facturas on the table."),
      ],
      "gallery": [("media:mate-table", "The table set for six: wooden mate cups, steel bombillas, paints and brushes"),
                  ("media:mate-paints", "A wooden mate cup and its bombilla beside little pots of paint and a pack of brushes"),
                  ("mate/yerba.jpg", "A leather-bound mate gourd and a thermos, ready for a round in the sun")],
    },
  },

  # ---------- the 3D mate ----------
  "mate3d": {
    "eyebrow": "Signature ritual",
    "title": "Mate is not a drink. It is a way of including someone.",
    "text": "Paint your own cup, learn the rules nobody tells you, and share the first round from the cup you made.",
    "button": "Discover the mate workshop",
    "hint_mouse": "Move your mouse to turn it",
    "hint_touch": "Drag to turn it",
    "label": "A 3D wooden mate cup with a steel bombilla, slowly turning",
  },

  "marquee": ["Empanadas", "Mate", "Mendoza red", "Caballito", "Small groups", "Hosted by a local"],

  # ---------- HOME ----------
  "home": {
    "title": "Felix Experiences | Empanada and mate workshops in Buenos Aires",
    "description": "Small-group workshops in a Buenos Aires home. Fold empanadas with Mendoza wine, or paint your own mate cup and learn the ritual. From $30, free to reserve, pay when you arrive.",
    "eyebrow": "Caballito, Buenos Aires · Small groups",
    "h1": "Experience Argentina like a local",
    "lead": "Not a tour. An evening in a Buenos Aires home where you cook, paint, pour and talk with people who actually live here.",
    "primary": "See the experiences",
    "trust": ["Free to reserve", "Pay when you arrive", "From $30"],
    "hero_video": None,            # e.g. "hero-cooking" once media/hero-cooking.mp4 exists
    "hero_video_poster": "",       # e.g. "hero-cooking-poster.jpg"
    "hero_photo": ("home/hero.jpg", "Daniel cooking with guests in his kitchen in Caballito, Buenos Aires, everyone laughing"),
    "exp_eyebrow": "The experiences", "exp_title": "Two workshops, pick yours",
    "exp_text": "About two to three hours in a small group, everything you eat and drink included.",
    "scroll": "Scroll",
    "story_eyebrow": "Why Felix",
    "story_title": "Named after the man who taught me what a welcome feels like",
    "story_text": "I was born in Argentina and grew up in New Jersey. When I came back, the table always had one more chair. My grandfather Felix was the heart of that welcome. Felix Experiences exists so travellers get the same welcome I did, from someone who lives here.",
    "story_quote": "Feliz means happy in Spanish. My grandfather was named Felix. That is the whole idea.",
    "story_sign": "Daniel, founder and host",
    "story_link": "Read the full story",
    "story_photo": ("home/story.jpg", "Daniel, founder and host of Felix Experiences, in Buenos Aires"),
    "guests_eyebrow": "Guests", "guests_title": "What the evening feels like",
    "quotes": [
      ("We arrived expecting a cooking class and left having made friends. Daniel opened his kitchen like we had known him for years, and my empanadas were genuinely good.", "Sarah Richard", "Empanada workshop"),
      ("Painting my own mate cup while hearing why mate actually matters here was the most Argentine thing we did in three weeks. It is still on my shelf at home.", "Ari Bear", "Mate workshop"),
    ],
    "easy_eyebrow": "Before you ask", "easy_title": "Easy to say yes",
    "easy": [
      ("Free to reserve", "No card, no deposit. Cancel up to 24 hours before."),
      ("Pay on the evening", "Card, cash in pesos or dollars, Mercado Pago or PayPal."),
      ("Everyone at the table", "Vegetarian, gluten-free and alcohol-free, made properly."),
      ("Step-free, all ages", "Ground floor, wheelchair accessible, families welcome."),
    ],
  },

  # ---------- EXPERIENCES ----------
  "experiences": {
    "title": "Empanada and mate workshops · Felix Experiences",
    "description": "Two evenings in a Buenos Aires home: an empanada workshop with Mendoza wine ($40) and a mate workshop where you paint your own cup ($30). Small groups in Caballito.",
    "eyebrow": "Experiences",
    "h1": "Two ways to spend an evening like a porteño",
    "lead": "Both happen in Caballito, two blocks from Parque Centenario. About two to three hours, everything you eat and drink included, hosted by Daniel. Shared evenings of up to 12, or private from 2 to 20.",
    "jump": [("empanada", "Empanadas"), ("mate", "Mate")],
    "how": "How the evening goes",
    "included": "What is included",
    "details": [("Days", "Sunday to Friday"), ("Duration", "About 2 to 3 hours"), ("Hosted in", "English or Spanish")],
    "free": "Free to reserve, no card needed",
  },

  # ---------- ABOUT ----------
  "about": {
    "title": "Our story · Felix Experiences",
    "description": "Felix Experiences is named after a grandfather who greeted everyone with a huge smile. Daniel, born in Argentina and raised in New Jersey, now shares the welcome he received.",
    "eyebrow": "Our story",
    "h1": "A grandfather, a smile, and a country worth being welcomed into",
    "paras": [
      "I was born in Argentina and grew up in New Jersey. A year ago I came back, and my friends and family welcomed me in a way I still struggle to describe: the table always had one more chair, the mate always had one more round.",
      "My grandfather Felix was the centre of that feeling. He greeted everybody with an enormous smile, and people who met him for five minutes talked about him for years.",
      "Felix Experiences is named after him. Travellers should get to feel what I felt, from somebody who actually lives here, not from a coach window. So I cook with you, share mate with you, and set a table for you the way my family sets one for me.",
    ],
    "quote": "There is always one more chair. That was his rule, and it is the only rule this company really has.",
    "sign": "Daniel, founder and host",
    "caption": "Daniel, your host. Every experience happens in his kitchen in Caballito.",
    "values_eyebrow": "How we host", "values_title": "Three things we won't compromise on",
    "values": [
      ("Real, not performed", "The recipes my family actually cooks. Nothing is staged."),
      ("Small enough to talk", "Shared evenings stop at twelve, so it stays a conversation, not a demonstration."),
      ("Everyone at the table", "Vegetarian, gluten-free, alcohol-free, all ages, step-free. Being included is the point."),
    ],
    "hood_eyebrow": "The neighbourhood", "hood_title": "Caballito, where porteños actually live",
    "hood_text": "Two blocks from Parque Centenario, in a residential neighbourhood rather than a tourist one. The walk to the door already feels like the real Buenos Aires. The exact address comes by WhatsApp once you're confirmed.",
  },

  # ---------- BOOK ----------
  "book": {
    "title": "Reserve your place · Felix Experiences",
    "description": "Request your evening in under a minute. No card needed. Daniel confirms personally by WhatsApp and you pay on the day.",
    "eyebrow": "Reserve", "h1": "Request your evening",
    "lead": "Under a minute, nothing to pay, no card details. Daniel confirms personally.",
    "steps": [("You send a request", "Nothing is charged or locked in yet."), ("We confirm by WhatsApp", "Usually within a few hours, with the address."), ("You pay on the evening", "Card, cash, Mercado Pago or PayPal.")],
    "legend1": "The evening", "legend2": "About you",
    "experience": "Experience", "format": "Shared or private",
    "shared": "Shared evening", "shared_sub": "Join a small group",
    "private": "Private evening", "private_sub": "Just your group, 2 to 20",
    "date": "Preferred date", "date_hint": "We host Sunday to Friday.",
    "guests": "Number of guests", "guest_one": "1 guest", "guest": "guest", "guests_word": "guests",
    "guests_hint_shared": "Up to 12 guests on a shared evening.",
    "guests_hint_private": "Private evenings are 2 to 20 guests. We'll send the price with your confirmation.",
    "estimate_label": "Estimated total, paid on the evening",
    "estimate_fmt": "${n} USD",
    "estimate_note": "Nothing is charged now. You pay when you arrive.",
    "estimate_private": "Priced on request",
    "estimate_private_note": "We'll send the price for your private evening with your confirmation.",
    "name": "Your name", "email": "Email", "phone": "WhatsApp number", "optional": "(optional)",
    "phone_placeholder": "+1 555 123 4567",
    "prepare": "Anything we should prepare for?",
    "diet": [("diet_vegetarian", "Vegetarian"), ("diet_gluten_free", "Gluten-free"), ("diet_no_alcohol", "No alcohol"), ("access_step_free", "Step-free access")],
    "message": "Anything else?", "message_placeholder": "Celebrating something? Travelling with kids?",
    "submit": "Send my request", "sending": "Sending…",
    "fine": "Sending a request costs nothing. We confirm by email or WhatsApp, and you can cancel free of charge up to 24 hours before.",
    "err_date": "Please choose a date.", "err_date_past": "Please choose today or a later date.",
    "err_monday": "We don't host on Saturdays. Please choose Sunday to Friday.",
    "err_name": "Please enter your name.", "err_email": "Please enter an email we can reply to.",
    "err_send": "Sending failed, so your request did not reach us.", "err_send_link": "Send it on WhatsApp instead",
    "ok_title": "Request sent",
    "ok_text": "Thank you, {name}. Your request has reached Daniel, who will reply personally by email or WhatsApp, usually within a few hours.",
    "ok_note": "Nothing has been charged. You pay on the evening.",
    "ok_wa": "Want a faster reply? Send it on WhatsApp too",
    "wa_intro": "Hi Daniel! I would like to reserve:", "wa_date": "Date", "wa_guests": "Guests", "wa_name": "Name", "wa_prepare": "Please prepare",
    "pay_title": "How you pay", "pay_text": "On the evening, through our own card terminal or in cash. We never ask for card details online.",
    "cancel_title": "Cancellation", "cancel_text": "Free up to 24 hours before. Inside that window, please tell us as soon as you can.",
    "tonight_title": "Booking for tonight?", "tonight_text": "WhatsApp is much faster than the form.", "tonight_link": "Message Daniel", "tonight_wa": "Hi Daniel! Is there a place for tonight?",
    "thanks_text": "Thank you. Your request has reached Daniel, who will reply personally by email or WhatsApp, usually within a few hours. Nothing has been charged.",
    "thanks_home": "Back to the homepage",
  },

  "notfound": {"eyebrow": "Page not found", "title": "This chair is empty", "text": "The page you were looking for is not here, but the table is.", "home": "Go to the homepage"},
}

# ---------- secret night out (added Dec 2026) ----------
C["exp"]["night"] = {
  "tag": "Local nightlife", "title": "Secret night out", "price": 90,
  "intro": "Buenos Aires goes out late, and it goes out properly. This is the night a porteño friend would give you: the bars we actually go to, in the order we actually go, ending somewhere most tourists never find.",
  "how": "How the night goes",
  "steps": [
    ("Meet your host", "We meet in the city, say hello and get the night started together."),
    ("The previa", "Argentines call the pregame la previa. We do it at a couple of bars where locals drink, not the ones in the guidebooks."),
    ("The secret club", "Then on to a club that only locals know. Quick entry, no long queue, and a drink included."),
    ("Your night, your pace", "Stay and dance as long as you like. Before we go, we make sure you know how to get home safely."),
  ],
  "secret": "Where we go stays a secret until the night.",
  "included": ["Daniel as your host for the whole night", "The previa at local bars", "Quick entry to a locals-only club", "A drink included"],
  "details": [("Nights", "Ask which nights are on this week"), ("Starts", "Late, the way Buenos Aires does it"), ("Who", "18+, bring your passport or ID")],
  "fine": "Free to reserve, no card needed",
}
C["night_feature"] = {
  "badge": "New", "eyebrow": "Secret night out",
  "title": "The Buenos Aires night tourists never find",
  "text": "Skip the tourist bars. Start with the previa at real Argentine bars, then head to a club only locals go to, and see the city's nightlife the way porteños live it.",
  "points": ["The previa at a couple of local bars", "A secret club tourists don't know", "Quick entry and a drink included"],
  "button": "See the night",
}
C["book"]["date_hint_night"] = "Secret nights: tell us your date and we'll confirm which nights are on."
C["faq"] = C["faq"] + [("Who can join the secret night out?", "Anyone 18 or over. Bring your passport or ID, because clubs check at the door. The places stay a secret until the night.")]

# ---------- reviews ----------
C["review"] = {
  "title": "Leave a review · Felix Experiences",
  "description": "Been to a Felix Experiences evening? Tell us how it was. Every review is read by Daniel.",
  "eyebrow": "Reviews", "h1": "How was your evening?",
  "lead": "A few honest lines help other travellers decide, and help us make the next evening even better. Daniel reads every one.",
  "which": "Which experience did you join?",
  "rating": "Your rating",
  "text": "Your review", "text_placeholder": "What did you enjoy? Anything we could do better?",
  "name": "Your first name", "from": "Where are you from?", "from_placeholder": "e.g. London, UK",
  "email": "Email", "email_hint": "Only so Daniel can thank you. Never shown on the site.",
  "consent": "Felix Experiences may show my review on the website, with my first name and where I'm from.",
  "submit": "Send my review", "sending": "Sending…",
  "fine": "Reviews are read before they appear on the site. We never change what you wrote.",
  "err_rating": "Please choose a rating.", "err_text": "Please write a few words.", "err_name": "Please enter your first name.",
  "err_send": "Sending failed. Please try again, or send your review to Daniel on WhatsApp.",
  "ok_title": "Thank you!",
  "ok_text": "Thank you, {name}. Your review has reached Daniel. It means a lot to a small business like ours.",
  "ok_plain": "Your review has reached Daniel. It means a lot to a small business like ours.",
  "home_text": "Been to an evening with us? We'd love to hear how it was.",
  "home_button": "Leave a review",
  "footer_link": "Leave a review",
}

# ---------- Felix Concierge (added Dec 2026) ----------
C["nav"] = C["nav"] + [("concierge", "Concierge")]
C["concierge"] = {
  "title": "Felix Concierge · Private transfers, tables, flights and more in Buenos Aires",
  "description": "Private transfers, restaurant bookings, fast entry, VIP tables, nightlife, private flights, helicopter rides, boat rentals and private tours in Buenos Aires. Tell Daniel what you need and he arranges it.",
  "eyebrow": "Felix Concierge · Buenos Aires",
  "h1": "Your Buenos Aires, perfectly arranged",
  "lead": "Private transfers, the right table, fast entry, the sky and the river. Tell us what you have in mind, and we take care of everything else.",
  "primary": "Tell us what you need",
  "wa": "Ask on WhatsApp", "wa_text": "Hi Daniel! I'd like help with Felix Concierge.",
  "ring_label": "The concierge services, turning in 3D: private transfers, restaurant bookings, fast entry, VIP tables, nightlife, private flights, helicopter rides, boat rentals and private tours.",
  "hint": "Drag to spin",
  "services_eyebrow": "What we arrange",
  "services_title": "One message. Everything handled.",
  "services_text": "From the moment you land to the last song of the night. Every request is personal, and every price is confirmed with you first.",
  "services": [
    ("transfers", "Private transfers", "Airport pickups and a private driver for the day or the night, door to door."),
    ("restaurants", "Restaurant bookings", "The parrilla everyone talks about, the hard-to-get table, the quiet place locals love."),
    ("entry", "Fast entry", "Skip the queue at the city's clubs and venues, and walk straight in."),
    ("tables", "VIP tables", "A reserved table at the club, with bottle service and a view of the dance floor."),
    ("nightlife", "Nightlife", "Bars, clubs and parties planned around you, or join our secret night out."),
    ("flights", "Private flights", "Private planes to Iguazú, Patagonia, Mendoza or Uruguay, on your schedule."),
    ("helicopter", "Helicopter rides", "Buenos Aires and the river from above, for a sunset flight or a special moment."),
    ("boats", "Boat rentals", "A private boat or yacht on the Río de la Plata or through the Tigre delta."),
    ("tours", "Private tours", "The city, an estancia, a wine day or a football match, with a private guide."),
  ],
  "ask": "Ask about this",
  "how_eyebrow": "How it works",
  "how_title": "Simple, personal and discreet",
  "how": [
    ("Tell us what you need", "A WhatsApp message or the form below: the plan, the date and how many of you."),
    ("We send you options", "With prices, before anything is booked. Nothing is confirmed without your yes."),
    ("You enjoy it", "We stay one message away for your whole stay in Buenos Aires."),
  ],
  "form_eyebrow": "Your request",
  "form_title": "What can we arrange for you?",
  "form_text": "Choose one or more services and tell us a little about your plans. Daniel replies personally, usually within a few hours.",
  "f_services": "What are you interested in?",
  "f_date": "Date", "f_people": "How many people?",
  "f_details": "Tell us more",
  "f_details_ph": "e.g. Airport pickup on the 20th for four of us, then dinner somewhere special and a table at a club.",
  "f_contact_hint": "Leave an email or a WhatsApp number, whichever you prefer.",
  "submit": "Send my request", "sending": "Sending…",
  "fine": "A request is free and commits you to nothing. Every price is confirmed with you before anything is booked. Flights, helicopter rides and boats depend on availability and weather.",
  "err_details": "Please tell us a little about what you need.",
  "err_name": "Please enter your name.",
  "err_contact": "Please leave an email or a WhatsApp number so we can reply.",
  "err_send": "Sending failed. Please try again, or message Daniel on WhatsApp.",
  "ok_title": "Request received",
  "ok_text": "Thank you, {name}. Daniel will reply personally with options and prices, usually within a few hours.",
  "ok_plain": "Daniel will reply personally with options and prices, usually within a few hours.",
  "bar_note": "Felix Concierge · Free to ask",
  "bar_button": "Request",
  "footer_link": "Felix Concierge",
  "teaser": {
    "eyebrow": "Felix Concierge",
    "title": "Beyond the workshops: anything you need in Buenos Aires",
    "text": "Private transfers, restaurant bookings, fast entry, VIP tables, private flights, helicopter rides, boats and private tours. One message to Daniel, and it's arranged.",
    "button": "Discover Felix Concierge",
  },
}

# ---------- Buenos Aires tips (added Dec 2026) ----------
C["nav"] = C["nav"] + [("tips", "Tips")]
C["tips"] = {
  "title": "Buenos Aires tips · Felix Experiences",
  "description": "Five local rules for Buenos Aires from Daniel: be patient, tip for fast service, dress up at night, smile, and always carry some cash.",
  "eyebrow": "Buenos Aires tips",
  "h1": "Five local rules for Buenos Aires",
  "lead": "Little things locals know, from Daniel. Read them once and the city will feel easier from your first day.",
  "items": [
    ("patience", "Rule number one: be patient", "The city never sleeps and everyone seems to be in a rush, but when you order a coffee at a café, it can take up to ten minutes to arrive. Relax and enjoy it: that's the rhythm here."),
    ("tip", "A tip gets you attention", "If you want fast, attentive service, tip early: anywhere from US$2 to US$10. You'll see how quickly and how well the service changes."),
    ("dress", "Dress up when you go out", "Go elegant: a dark button-down shirt and dark shoes. High-end clubs in Buenos Aires don't like white shoes, so save the white sneakers for the daytime."),
    ("smile", "Smile and say hello", "Argentina is a happy country, and people are curious about who you are and where you're from. Smile, chat, and treat everyone the way you'd like to be treated."),
    ("cash", "Always carry some cash", "Paying by card is fine almost everywhere, but always keep some emergency cash with you, in case anything happens."),
  ],
  "note": "Any other questions about the city? Ask Daniel, he's happy to help:",
  "strip": "First time in Buenos Aires? Five local rules worth knowing.",
  "strip_link": "Read the tips",
  "footer_link": "Buenos Aires tips",
}

# menu order: the story goes last
C["nav"] = [n for n in C["nav"] if n[0] != "about"] + [n for n in C["nav"] if n[0] == "about"]

# ---------- 13 Dec 2026: pay in advance, no days, no neighbourhood, concierge 24/7 ----------
C["bar_note"] = "From $30 · Small groups"
C["place_name"] = "Argentina"
C["cta"]["fine"] = "Paid in advance to confirm your place · Free cancellation up to 24 hours before"
C["footer"]["tagline"] = "Small-group Argentine cultural experiences in Buenos Aires. Hosted by a local, named after a grandfather."
C["footer"]["where"] = "Buenos Aires, Argentina"
C["footer"]["hours"] = "Open 24/7 · Workshops about 2 to 3 hours"
C["faq"][1] = ("Do I pay in advance?", "Yes. Everything is paid in advance, so the ingredients, materials and nights out are ready for you. Daniel sends a payment link that accepts any payment method, or cash can be arranged beforehand.")
C["faq"][4] = ("Where is it, and is it accessible?", "In Buenos Aires. The exact address comes by WhatsApp once your place is confirmed. Ground floor, no stairs, wheelchair accessible.")
C["faq"][5] = ("What if I need to cancel?", "Cancel up to 24 hours before and you get a full refund. With less notice, the shopping for your group is already done, so please tell us as soon as you can.")
C["pay_methods"] = ["Payment link", "Visa", "Mastercard", "American Express", "PayPal", "Mercado Pago", "Cash, arranged in advance"]
for _k in ("empanada", "mate"):
    C["exp"][_k]["facts"] = ["About 2 to 3 hours", "Up to 12 guests, or private from 2"]
C["marquee"] = ["Empanadas", "Mate", "Mendoza red", "Buenos Aires", "Small groups", "Hosted by a local"]
C["home"]["description"] = "Small-group workshops in a Buenos Aires home. Fold empanadas with Mendoza wine, or paint your own mate cup and learn the ritual. From $30."
C["home"]["eyebrow"] = "Buenos Aires · Small groups"
C["home"]["trust"] = ["Small groups", "Hosted by a local", "From $30"]
C["home"]["hero_photo"] = (C["home"]["hero_photo"][0], "Daniel cooking with guests in his kitchen in Buenos Aires, everyone laughing")
C["home"]["easy"][0] = ("Easy to book", "Send a request. Daniel confirms by WhatsApp and sends you a payment link.")
C["home"]["easy"][1] = ("Paid in advance", "Any payment method by link, or cash arranged beforehand. Free cancellation up to 24 hours before.")
C["experiences"]["description"] = "Two evenings in a Buenos Aires home: an empanada workshop with Mendoza wine ($40) and a mate workshop where you paint your own cup ($30). Small groups."
C["experiences"]["lead"] = "About two to three hours, everything you eat and drink included, hosted by Daniel in his Buenos Aires home. Shared evenings of up to 12, or private from 2 to 20."
C["experiences"]["details"] = [("Duration", "About 2 to 3 hours"), ("Hosted in", "English or Spanish")]
C["experiences"]["free"] = "Paid in advance to confirm your place"
C["about"]["caption"] = "Daniel, your host. The workshops happen in his kitchen in Buenos Aires."
C["book"]["description"] = "Request your evening in under a minute. Daniel confirms personally by WhatsApp and sends you a payment link."
C["book"]["lead"] = "Under a minute, and no card details on this page. Daniel confirms personally and sends you a payment link."
C["book"]["steps"] = [("You send a request", "Nothing is charged yet."), ("We confirm by WhatsApp", "With a payment link, usually within a few hours."), ("You pay in advance", "Any payment method by link, or cash arranged beforehand. Then your place is confirmed.")]
C["book"]["date_hint"] = "Choose any day. We confirm by WhatsApp."
C["book"]["date_hint_night"] = "Choose any night. We confirm by WhatsApp."
C["book"]["estimate_label"] = "Estimated total, paid in advance"
C["book"]["estimate_note"] = "Nothing is charged now. Daniel sends a payment link with your confirmation."
C["book"]["ok_note"] = "Nothing has been charged yet. Daniel will send you a payment link to confirm your place."
C["book"]["fine"] = "Sending a request costs nothing. We confirm by email or WhatsApp with a payment link, and you can cancel for a full refund up to 24 hours before."
C["book"]["pay_title"] = "How you pay"
C["book"]["pay_text"] = "In advance, so everything is ready for you: the ingredients, the materials and the nights out. Daniel sends a secure payment link that accepts any payment method, or cash can be arranged beforehand. We never ask for card details on this site."
C["book"]["cancel_text"] = "Full refund up to 24 hours before. With less notice, please tell us as soon as you can."
C["book"]["thanks_text"] = "Thank you. Your request has reached Daniel, who will reply personally by email or WhatsApp with a payment link, usually within a few hours."
C["exp"]["night"]["details"] = [("Nights", "Any night, just ask"), ("Starts", "Late, the way Buenos Aires does it"), ("Who", "18+, bring your passport or ID")]
C["exp"]["night"]["fine"] = "Paid in advance to confirm your place"
q = C["concierge"]
q["eyebrow"] = "Felix Concierge · Buenos Aires · 24/7"
q["how"][1] = ("We send you options", "With prices, before anything is booked. Once you say yes and pay, it's confirmed.")
q["how"][2] = ("You enjoy it", "We're one message away, 24/7, for your whole stay in Buenos Aires.")
q["fine"] = "A request is free and commits you to nothing. Every price is confirmed with you first and paid in advance, before anything is booked. Flights, helicopter rides and boats depend on availability and weather."
q["bar_note"] = "Felix Concierge · 24/7"
q["tables_note"] = {"title": "Club tables: book in advance", "text": "We can always find you a table at the last minute, but when you book in advance we can get you the best spots, the best offers and the best service in the city's high-end clubs."}
_t = {k: (k, a, b) for k, a, b in C["tips"]["items"]}
_t.update({
  "dinner": ("dinner", "Dinner is late", "Locals have dinner around 21:00 or 22:00, and clubs only fill up after 1 or 2 in the morning. Save your energy for a long night."),
  "kiss": ("kiss", "Hello with a kiss", "Friends greet each other with one kiss on the cheek, men included. Don't be surprised, and feel free to join in."),
  "taxi": ("taxi", "Taxis at night", "At night, order a ride through an app like Uber or Cabify instead of hailing a taxi on the street."),
  "phone": ("phone", "Keep your phone close", "On the street and at outdoor café tables, keep your phone in your hand or pocket, not on the table."),
})
C["tips"]["items"] = [_t[k] for k in ("patience", "tip", "dress", "dinner", "kiss", "smile", "taxi", "phone", "cash")]
C["tips"]["h1"] = "Local rules for Buenos Aires"
C["tips"]["description"] = "Daniel's local rules for Buenos Aires: be patient, tip for fast service, dress up at night, eat late, greet with a kiss, smile, take app taxis at night, keep your phone close and carry some cash."
C["tips"]["strip"] = "First time in Buenos Aires? A few local rules worth knowing."

# mate photo (13 Dec 2026): photo B as the main picture, photo C in the gallery
C["exp"]["mate"]["photo"] = ("media:mate-b", 'A wooden mate cup with its bombilla, little pots of paint and brushes on the workshop table')
C["exp"]["mate"]["gallery"][1] = ("media:mate-c", 'A wooden mate cup on the workshop table, with the paints blurred behind it')

# 14 Dec 2026: workshops only (the concierge is its own website; no night out)
C["nav"] = [n for n in C["nav"] if n[0] != "concierge"]
C["faq"] = [qa for qa in C["faq"] if qa is not C["faq"][-1]] if len(C["faq"]) == 8 else C["faq"]
C["faq"][1] = (C["faq"][1][0], 'Yes. Everything is paid in advance, so the ingredients and materials are ready for you. Daniel sends a payment link that accepts any payment method, or cash can be arranged beforehand.')
C["book"]["pay_text"] = 'In advance, so everything is ready for you: the ingredients and the materials. Daniel sends a secure payment link that accepts any payment method, or cash can be arranged beforehand. We never ask for card details on this site.'

# 16 Dec 2026 review: messages go straight to Daniel, he replies as quickly as possible
C["cta"]["text"] = "Tell us which evening you would like and how many of you there are. Your message comes straight to Daniel, and he replies as quickly as possible."
C["footer"]["contact_text"] = "Your messages come straight to Daniel, and he replies as quickly as possible."
C["book"]["steps"][1] = ("We confirm by WhatsApp", "With a payment link, as quickly as possible.")
C["book"]["ok_text"] = "Thank you, {name}. Your request has reached Daniel, who will reply personally by email or WhatsApp as quickly as possible."
C["book"]["thanks_text"] = "Thank you. Your request has reached Daniel, who will reply personally by email or WhatsApp with a payment link, as quickly as possible."
