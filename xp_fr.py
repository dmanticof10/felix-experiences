# Felix Experiences, site international : textes en français pour les pages sur la ville
# (où manger, ce qui est ouvert chaque soir, urgences et santé). Mêmes informations que xp_en.py. Vérifié en décembre 2026.
# La typographie française (espace insécable avant ? ! : ; et à l'intérieur des « ») est appliquée automatiquement en bas du fichier.

import re
from il_guide import ICONS, maps

G = {"copy": "Copier", "copied": "Copié", "call": "Appeler", "map": "Plan", "site": "Site web", "wa": "WhatsApp", "email_label": "E-mail"}

HUB = {
  "eyebrow": "Préparez votre séjour",
  "title": "Buenos Aires, mode d'emploi",
  "text": "Les bonnes adresses de Daniel, offertes à tous : où manger, ce qui est ouvert chaque soir, et qui appeler en cas de problème.",
  "cards": [
    ("moon", "nights", "Ce qui est ouvert ce soir", "Boîtes, bars, tango et marchés pour chaque jour de la semaine, avec les horaires."),
    ("food", "places", "Où manger", "186 restaurants, cafés et bars par type et par quartier, avec l'itinéraire en un geste."),
    ("siren", "sos", "Urgences et santé", "Numéros d'urgence, hôpitaux, une dentiste 24 h/24 et la ligne de Daniel, joignable 24 h/24."),
  ],
}

PL = {
  "nav": "Où manger",
  "title": "Où manger à Buenos Aires : 186 restaurants, cafés et bars · Felix Experiences",
  "description": "186 restaurants, cafés, bars et adresses casher à Buenos Aires, par type et par quartier, avec itinéraire et réservation en un geste.",
  "eyebrow": "Où manger",
  "h1": "Où manger à Buenos Aires",
  "lead": "Toutes les adresses au même endroit : parrillas, pizzas, sushis, cafés, bars, casher et cuisine du Moyen-Orient. Choisissez un type ou un quartier, puis touchez « Itinéraire » pour y aller.",
  "stats": ["adresses", "casher", "Moyen-Orient", "quartiers"],
  "before_title": "Avant d'aller au restaurant",
  "before": [
    ("moon", "On dîne tard", "Le dîner commence vers 21 h ou 22 h. Un restaurant vide à 20 h ne veut pas dire qu'il est mauvais : vous êtes simplement en avance."),
    ("app", "Réservez une table", "Le week-end et dans les adresses connues, mieux vaut réserver. Beaucoup de restaurants prennent les réservations en ligne via Meitre, CoverManager ou Woki. Touchez « Réserver » sur la fiche."),
    ("clock", "Vérifiez les horaires", "Les horaires changent, et certains établissements ferment un jour par semaine. Touchez « Itinéraire » et vérifiez sur Google avant de partir."),
    ("cash", "Le pourboire", "Au restaurant, on laisse en général environ 10 %, de préférence en espèces. Beaucoup d'établissements font aussi une remise pour un paiement en espèces : ça vaut la peine de demander."),
    ("candles", "Adresses casher", "La plupart ferment du vendredi après-midi au samedi soir, ainsi que pendant les fêtes juives. Prévoyez à l'avance."),
    ("shield", "Vérifiez le certificat", "Chaque adresse casher indique qui la certifie et si elle est chalav Israël. La cacheroute change de temps en temps : vérifiez toujours le certificat sur place."),
  ],
  "all": "Tout",
  "search": "Cherchez un nom, un plat ou un quartier",
  "hood_all": "Tous les quartiers",
  "count": "{n} adresses",
  "none": "Aucune adresse ne correspond à votre recherche. Essayez autre chose, ou demandez à Daniel sur WhatsApp.",
  "nav_btn": "Itinéraire", "book_btn": "Réserver", "call": "Appeler", "wa": "WhatsApp", "ig": "Instagram",
  "cert": "Cacheroute",
  "kosher_note": "La cacheroute change de temps en temps. Vérifiez le certificat sur place avant de commander.",
  "israeli_note": "Ces adresses servent une cuisine israélienne et du Moyen-Orient, et ne sont pas casher.",
  "credit": "D'après les guides de Rotem Raz Rostovski, de Los Porteños Israel.",
  "credit_url": "https://losportenosisrael.com/",
  "ask": "Une question sur une adresse ? Écrivez à Daniel",
  "cats": {"kosher": "Casher", "israeli": "Israélien et Moyen-Orient", "local": "Argentin et grillades", "italian": "Pizza et italien", "world": "Cuisines du monde",
           "casual": "Burgers, sandwichs et street food", "cafe": "Cafés, douceurs et traiteurs", "bars": "Bars et pubs", "far": "Plus loin"},
  "subs": {"meat": "Viande", "dairy": "Lait, cafés, pizza et sushis", "bakery": "Boulangeries", "market": "Supermarchés et épiceries"},
  "hoods": {"palermo": "Palermo", "once": "Once, Balvanera et Abasto", "centro": "Centre-ville", "belgrano": "Belgrano et Núñez", "villacrespo": "Villa Crespo",
            "madero": "Puerto Madero", "recoleta": "Recoleta", "retiro": "Retiro", "santelmo": "San Telmo", "flores": "Flores", "chacarita": "Chacarita",
            "laboca": "La Boca", "colegiales": "Colegiales", "sancristobal": "San Cristóbal", "devoto": "Villa Devoto", "caballito": "Caballito", "far": "Plus loin"},
  "tags": {"romantic": "Romantique", "luxury": "Haut de gamme", "families": "Idéal en famille", "ayce": "À volonté", "sports": "Matchs à la télé", "veg": "Végétarien",
           "live": "Musique live", "evening": "Le soir seulement", "market": "Dans le marché", "cash": "Espèces uniquement", "book": "Réservez", "late": "Ouvert tard",
           "closedmon": "Fermé le lundi", "classic": "Un classique", "empanadas": "Empanadas", "delivery": "Livraison", "cholov": "Chalav Israël", "glatt": "Glatt",
           "taxi": "30 à 60 min en taxi"},
}

NI = {
  "title": "Ce qui est ouvert chaque soir à Buenos Aires · Felix Experiences",
  "description": "Un tableau de la semaine des boîtes, bars, milongas et marchés de Buenos Aires : ce qui est ouvert chaque jour, avec horaires, adresses et plans.",
  "nav": "Vie nocturne",
  "eyebrow": "Les nuits de Buenos Aires",
  "h1": "Qu'est-ce qui est ouvert ce soir ?",
  "lead": "Une colonne pour chaque jour de la semaine : boîtes, bars, tango et sorties, avec horaires et adresses, pour savoir exactement où aller chaque soir de votre voyage.",
  "checked": "Horaires publiés par chaque établissement, vérifiés en décembre 2026. Les boîtes changent leurs soirées selon la saison, les jours fériés et les événements : consultez leur Instagram ou demandez à Daniel avant d'y aller.",
  "start": "Lundi",
  "days": {"mon": "Lun", "tue": "Mar", "wed": "Mer", "thu": "Jeu", "fri": "Ven", "sat": "Sam", "sun": "Dim"},
  "days_long": {"mon": "Lundi", "tue": "Mardi", "wed": "Mercredi", "thu": "Jeudi", "fri": "Vendredi", "sat": "Samedi", "sun": "Dimanche"},
  "tonight": "Ce soir",
  "kinds": {"all": "Tout", "club": "Boîtes", "bar": "Bars", "tango": "Tango", "day": "Jour et soirée"},
  "areas": {"palermo": "Palermo", "costanera": "Costanera", "abasto": "Abasto", "almagro": "Almagro", "centro": "Centre-ville",
            "recoleta": "Recoleta", "retiro": "Retiro", "santelmo": "San Telmo", "villacrespo": "Villa Crespo", "mataderos": "Mataderos"},
  "from": "dès ",
  "daytime": "En journée",
  "map": "Plan",
  "daniel_badge": "Avec Daniel",
  "daniel_legend": "Les boîtes avec lesquelles Daniel travaille : il peut s'occuper des tables, de l'entrée et des bouteilles.",
  "count": "{n} adresses",
  "empty": "Rien de ce type ce jour-là. Essayez un autre filtre.",
  "prev": "Jour précédent", "next": "Jour suivant",
  "sunday_note": "Le dimanche soir, la plupart des boîtes sont fermées. C'est le soir du tango, d'un bon bar et du repos.",
  "with_daniel": {
    "eyebrow": "Pas envie de tout organiser ?",
    "title": "Daniel organise votre soirée",
    "text": "Dites à Daniel quel genre de soirée vous voulez, et il s'occupe du reste : les bons bars, une table en boîte, une entrée rapide et le trajet aller-retour.",
    "wa": "Bonjour Daniel ! Nous aimerions sortir à Buenos Aires. Nous sommes _ personnes, le _.",
    "ask": "Demander à Daniel sur WhatsApp",
  },
  "tips_title": "Comment se passe la nuit ici",
  "tips": [
    ("clock", "Tout commence tard", "On dîne vers 22 h, les bars tournent jusqu'à 1 h 30, et les boîtes ne se remplissent qu'entre 2 h et 3 h, pour fermer au petit matin."),
    ("list", "Inscrivez-vous sur la liste", "Beaucoup de boîtes offrent l'entrée gratuite ou moins chère aux personnes inscrites sur la liste, jusqu'à une certaine heure. Inscrivez-vous via leur Instagram ou par Daniel."),
    ("passport", "Pièce d'identité", "À l'entrée, on demande une pièce d'identité originale. Prenez votre passeport et laissez une copie à l'hôtel."),
    ("money", "Un peu d'espèces", "Certains établissements n'acceptent l'entrée qu'en pesos et en espèces. Gardez-en un peu sur vous."),
    ("ring", "Tenue correcte", "Dans les boîtes chics, on ne rentre pas en sandales, en short ou en maillot de foot. Chemise sombre, pantalon long, chaussures fermées."),
    ("car", "Rentrez en VTC", "Le métro ne circule pas à ces heures-là. Commandez une voiture avec une appli comme Uber ou Cabify, et attendez à l'intérieur."),
  ],
  "links": [("Les conseils de Daniel", "tips", "")],
  "teaser": {"eyebrow": "Vie nocturne", "title": "Qu'est-ce qui est ouvert ce soir ?", "text": "La sélection du jour, selon le jour qu'il est à Buenos Aires. Le tableau complet a une colonne pour chaque jour de la semaine.", "button": "Voir le tableau de la semaine"},
}

SOS = {
  "id": "health", "icon": "health", "nav": "Urgences et santé",
  "page_title": "Urgences, santé et aide 24 h/24 à Buenos Aires · Felix Experiences",
  "description": "Tous les numéros d'urgence au même endroit : ambulance, police, police touristique, hôpitaux, une dentiste d'urgence 24 h/24, pharmacies, votre ambassade et Daniel 24 h/24.",
  "eyebrow": "Urgences, santé et aide",
  "h1": "En cas de problème, tout est ici",
  "intro": "Nous espérons que vous n'en aurez jamais besoin. Mais s'il arrive quelque chose, en pleine journée ou au milieu de la nuit, tout est ici. Enregistrez ces numéros dans votre téléphone dès maintenant.",
  "save": "Enregistrez ces numéros dans votre téléphone dès maintenant",
  "jump": "Aller à",
  "sections": {"call": "Numéros d'urgence", "daniel": "Daniel 24 h/24", "police": "Police et aide aux touristes", "embassy": "Votre ambassade", "dental": "Dentiste", "medical": "Hôpitaux et assurance", "spanish": "L'espagnol aux urgences"},
  "sos": [
    ("107", "Ambulance", "SAME, gratuit, 24 h/24 en ville", "107"),
    ("911", "Police et urgences", "Depuis n'importe quel téléphone, 24 h/24", "911"),
    ("100", "Pompiers", "24 h/24", "100"),
  ],
  "daniel": {
    "tag": "Daniel, 24 h/24",
    "title": "Votre vie est en danger ? Je suis là pour vous",
    "text": "Appelez d'abord le 107 (ambulance) ou le 911. Tout de suite après, appelez-moi. Ma sonnerie est toujours activée, 24 h/24, même au milieu de la nuit, et je ferai tout pour vous aider au plus vite. J'ai de solides contacts et de la famille partout en Argentine.",
    "sign": "Daniel",
    "tile": "Daniel · 24 h/24 pour les urgences vitales",
    "call": "Appeler Daniel",
    "wa": "WhatsApp",
    "number": ("+54 9 11 2581-6767", "+5491125816767"),
  },
  "police_title": "Police et aide aux touristes",
  "police_text": "Un vol, un passeport perdu ou un problème avec un commerce ou un service : la ville a un commissariat réservé aux touristes, et un médiateur qui aide gratuitement.",
  "police": [
    ("Commissariat des touristes (Comisaría del Turista)", "24 h/24, aussi sur WhatsApp. Ils vous aident aussi en cas de passeport perdu.", "+54 9 11 5050-9260", "+5491150509260", True),
    ("Médiateur des touristes (Defensoría del Turista)", "Réclamations et aide aux touristes, gratuitement.", "+54 9 11 5026-1318", "+5491150261318", True),
  ],
  "embassy": {
    "title": "Votre ambassade à Buenos Aires",
    "text": "Passeport perdu, arrestation, hospitalisation ou tout problème grave : l'ambassade ou le consulat de votre pays est là pour aider ses ressortissants. Le ministère argentin des Affaires étrangères publie la liste officielle de toutes les ambassades du pays, avec adresses et numéros de téléphone. Trouvez la vôtre avant de partir et enregistrez son numéro d'urgence.",
    "button": "Trouver votre ambassade",
    "url": "https://www.cancilleria.gob.ar/en/guia_representaciones/embajadas",
  },
  "magaly": {
    "tag": "Urgence dentaire, 24 h/24",
    "title": "Mal de dents ? Contactez directement Magalí",
    "text": "Pour tout problème ou urgence dentaire, adressez-vous directement à la Dre Magalí Strugo, de la clinique Check Up. C'est une grande amie de Daniel : elle s'occupe de tout ce qui touche aux dents et reçoit les urgences 24 h/24. Le bouton ouvre un message tout prêt en espagnol, qui précise que vous venez de la part de Daniel.",
    "name": "Dra. Magalí Strugo · Check Up",
    "addr": ("Av. Corrientes 2783, 12e étage \"A\", Balvanera", maps("Check-Up Consultorio Av. Corrientes 2783 Buenos Aires")),
    "wa": ("+54 9 11 7236-7366", "+5491172367366"),
    "phone": ("+54 9 11 2009-8655", "+5491120098655"),
    "site": "https://checkup.com.ar/",
    "wa_text": "Hola Magalí, te escribo de parte de Daniel (Felix Experiences). Tengo un problema dental y necesito ayuda.",
    "wa_label": "WhatsApp à Magalí",
    "call_label": "Appeler la clinique",
    "site_label": "Site de Check Up",
  },
  "dental_title": "Dentiste d'urgence, 24 h/24",
  "dental_more": "Si vous avez aussi besoin d'un hôpital dentaire public, ceux-ci sont ouverts 24 h/24 (les étrangers peuvent devoir payer) :",
  "dental": [
    ("Hospital de Odontología Dr. José Dueñas", "Muñiz 15, Almagro", "4983-8983", "+541149838983"),
    ("Hospital de Odontología Dr. Ramón Carrillo", "Sánchez de Bustamante 2529, Recoleta", "4805-5521", "+541148055521"),
    ("Hospital Odontológico de la UBA", "La faculté dentaire de l'Université de Buenos Aires", "", ""),
  ],
  "insurance": {
    "title": "Avant tout : l'assurance voyage",
    "text": "Depuis mars 2025, les hôpitaux publics de la ville font payer les étrangers qui n'ont pas de carte d'identité argentine. Les urgences sont ouvertes 24 h/24, mais si vous avez besoin d'un médecin, appelez d'abord la ligne 24 h/24 de votre assurance voyage. Elle vous orientera vers un hôpital ou un médecin de son réseau et vous évitera une grosse facture.",
  },
  "hospitals_title": "Hôpitaux privés avec service d'urgences (Guardia)",
  "hospitals": [
    ("Hospital Alemán", "L'hôpital allemand", "Av. Pueyrredón 1640", "+54 11 4827-7000", "+541148277000"),
    ("Hospital Británico", "L'hôpital britannique", "Perdriel 74", "+54 11 4309-6400", "+541143096400"),
    ("Hospital Italiano", "L'hôpital italien", "Tte. Gral. Juan D. Perón 4190", "+54 11 4959-0200", "+541149590200"),
    ("Sanatorio Otamendi", "Clinique Otamendi", "Azcuénaga 870", "", ""),
  ],
  "pharmacy": {"title": "Une pharmacie la nuit", "text": "Certaines pharmacies sont ouvertes 24 h/24. Cherchez « farmacia 24 horas » dans votre appli de cartes pour trouver la plus proche."},
  "phrases_title": "L'espagnol aux urgences",
  "phrases": [
    ("Necesito un médico", "né-cé-SI-to oun MÉ-di-co", "J'ai besoin d'un médecin"),
    ("Es una emergencia", "èss OU-na é-mèr-REN-sia", "C'est une urgence"),
    ("Me duele acá", "mé DOUÉ-lé a-KA", "J'ai mal ici"),
    ("Tengo seguro de viaje", "TÈN-go sé-GOU-ro dé BIA-ré", "J'ai une assurance voyage"),
    ("¿Dónde está la guardia?", "DONN-dé èss-TA la GOUAR-dia", "Où sont les urgences ?"),
  ],
}

# ---- French typography: non-breaking space before ? ! : ; and inside « » (URLs and times like 01:00 have no space, so they are untouched)
NB = "\u00a0"
def _fr(v):
    if isinstance(v, str):
        if v.startswith("http"):
            return v
        v = re.sub(r" ([?!:;»])", NB + r"\1", v)
        v = re.sub(r"(\d) (h\b|%|min\b|e étage)", lambda m: m.group(1) + NB + m.group(2), v)
        return v.replace("« ", "«" + NB)
    if isinstance(v, dict):
        return {k: _fr(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_fr(x) for x in v]
    if isinstance(v, tuple):
        return tuple(_fr(x) for x in v)
    return v
G, HUB, PL, NI, SOS = _fr(G), _fr(HUB), _fr(PL), _fr(NI), _fr(SOS)


# ---- 17 Dec 2026: Where to eat is for everyone on this site: no kosher places, the most recommended restaurants first
PL["title"] = 'Où manger à Buenos Aires : 174 restaurants, cafés et bars recommandés · Felix Experiences'
PL["description"] = "174 restaurants, cafés et bars à Buenos Aires, des tables étoilées au Michelin aux parrillas classiques, pizzas et street food, par type et par quartier, avec l'itinéraire en un geste."
PL["lead"] = 'Des tables étoilées au Michelin aux parrillas, pizzerias, cafés et bars de toujours, dans tous les styles et toutes les cultures. Commencez par les plus recommandés, choisissez un type ou un quartier, puis touchez « Itinéraire ».'
PL["stats"] = ['adresses', 'les plus recommandées', 'étoilés Michelin', 'quartiers']
PL["before"] = [b for b in PL["before"] if b[0] not in ("candles", "shield")] + [('crown', 'Réservez tôt les grandes tables', "Les adresses les plus recommandées, surtout les étoilées, sont complètes des semaines à l'avance. Réservez dès que vos dates sont fixées."), ('list', 'Que veulent dire les étiquettes ?', '« Michelin » et « Bib Gourmand » viennent du Guide Michelin Buenos Aires 2026 ; « 50 Best » désigne The 50 Best Restaurants Latin America 2026. Bib Gourmand signifie une très bonne cuisine à prix doux.')]
PL["cats"].update({'top': 'Les plus recommandés', 'fine': "Cuisine d'auteur et menus dégustation", 'israeli': 'Moyen-Orient et cuisine juive'})
PL["tags"].update({'star2': '2 étoiles Michelin', 'star1': '1 étoile Michelin', 'fifty': '50 Best Amérique latine 2026', 'bib': 'Bib Gourmand Michelin', 'michelin': 'Guide Michelin 2026', 'queue': 'Sans réservation : venez tôt'})
PL["top_note"] = "Guide Michelin Buenos Aires 2026 et The 50 Best Restaurants Latin America 2026 : d'abord les étoilés, puis les 50 Best, les Bib Gourmand et le reste de la sélection Michelin."
PL["credit"] = 'Sources : le Guide Michelin Buenos Aires 2026, The 50 Best Restaurants Latin America 2026 et les guides de Rotem Raz Rostovski (Los Porteños Israel).'
PL["credit_links"] = [('Michelin Guide', 'https://guide.michelin.com/ar/es/ciudad-autonoma-de-buenos-aires/restaurantes'), ('The 50 Best Latin America', 'https://www.the50.com/latinamerica/en/list'), ('losportenosisrael.com', 'https://losportenosisrael.com/')]
HUB["cards"][1] = (HUB["cards"][1][0], HUB["cards"][1][1], HUB["cards"][1][2], "174 restaurants, cafés et bars, des étoilés Michelin aux parrillas classiques, avec l'itinéraire en un geste.")
PL, HUB = _fr(PL), _fr(HUB)

# Book through Daniel (17 Dec 2026): hero box on Where to eat, and a button on high-end cards
PL.update(_fr({
  'dn_title': "Besoin d'une table rapidement, ou d'aide pour réserver ?",
  'dn_text': "Écrivez à Daniel sur WhatsApp : il s'occupe de la réservation. Pour les grandes tables, comme Don Julio, adressez-vous toujours d'abord à Daniel.",
  'dn_btn': 'Écrire à Daniel',
  'dn_msg': "Bonjour Daniel ! Pouvez-vous m'aider à réserver un restaurant ?",
  'dn_card': 'Réserver via Daniel',
  'dn_card_msg': "Bonjour Daniel ! Pouvez-vous m'aider à réserver une table chez {name} ?",
}))
