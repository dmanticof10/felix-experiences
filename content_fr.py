# Felix Experiences — tout le texte du site en français
# Same keys as content_en.py. Natural French, written for French-speaking travellers (vouvoiement).
# Typography: non-breaking space before ? ! : ; and inside « », prices written "40 $".

from content_en import C as EN

NB = " "   # non-breaking space (French punctuation)
NN = " "   # narrow non-breaking space

C = {
  "lang": "fr", "dir": "ltr", "locale": "fr_FR", "lang_name": "Français",
  "price_fmt": "{n}" + NB + "$",
  "fx": {"to": "EUR", "fallback": 0.92, "fmt": "(≈" + NB + "{n}" + NB + "€)", "locale": "fr-FR"},

  # ---------- commun ----------
  "nav": [("home", "Accueil"), ("experiences", "Les ateliers"), ("about", "Notre histoire")],
  "reserve": "Réserver",
  "reserve_long": "Réserver ma place",
  "menu": "Menu", "close": "Fermer",
  "skip": "Aller au contenu",
  "logo_label": "Felix Experiences, accueil",
  "per_person": "par personne",
  "tap_flip": "Voir le détail",
  "flip_back": "Retour",
  "bar_note": "Dès 30" + NB + "$ · Réservation gratuite",
  "wa_label": "Nous écrire sur WhatsApp",
  "wa_hello": "Bonjour Daniel" + NN + "! J'ai une question sur Felix Experiences.",
  "whatsapp": "WhatsApp",
  "your_photo": "Votre photo",
  "place_city": "Buenos Aires",
  "place_name": "Caballito<br>Parque Centenario",

  "cta": {
    "eyebrow": "Venez nous voir", "title": "Il y a toujours une chaise de plus",
    "text": "Dites-nous quelle soirée vous tente et combien vous serez. Daniel vous répond lui-même, en général en quelques heures.",
    "secondary": "Voir les ateliers",
    "fine": "Réservation gratuite · Annulation sans frais jusqu'à 24" + NB + "h avant",
  },

  "footer": {
    "tagline": "Des expériences culturelles argentines en petit groupe, à Caballito, Buenos Aires. Un hôte du quartier, et un nom hérité d'un grand-père.",
    "where": "Caballito, à deux rues du Parque Centenario",
    "faq_title": "Questions fréquentes",
    "contact_title": "Écrivez directement à Daniel",
    "contact_text": "Pas de centre d'appels, pas de service de réservation. Vos messages arrivent directement chez votre hôte, qui répond en anglais ou en espagnol, en général en quelques heures.",
    "hours": "Du dimanche au vendredi, environ 2 à 3" + NB + "heures",
    "copyright": "© 2026 Felix Experiences. Buenos Aires, Argentine.",
    "dedication": "En hommage à Felix, qui n'a jamais laissé personne se sentir étranger.",
  },

  "faq": [
    ("Dans quelle langue se déroule la soirée" + NB + "?", "En anglais ou en espagnol, au choix. Indiquez-le simplement lors de la réservation. Daniel parle aussi un peu français."),
    ("Faut-il payer à la réservation" + NB + "?", "Non. La réservation est gratuite et ne demande aucune carte bancaire. Vous réglez sur place le soir même, par carte, en espèces (pesos ou dollars), avec Mercado Pago ou PayPal."),
    ("Combien de participants y aura-t-il" + NB + "?", "Les soirées partagées accueillent jusqu'à douze personnes, souvent moins. Chaque atelier peut aussi se réserver en privé, de 2 à 20 personnes."),
    ("Des options végétariennes, sans gluten ou sans alcool" + NB + "?", "Bien sûr. Les versions végétarienne et sans gluten sont préparées avec le même soin, et il y a de vrais accords sans alcool. Précisez-le simplement lors de la réservation."),
    ("Où êtes-vous, et le lieu est-il accessible" + NB + "?", "À Caballito, à deux rues du Parque Centenario, à environ quinze minutes de Palermo en taxi. Tout se passe au rez-de-chaussée, sans marches, accessible en fauteuil roulant. L'adresse exacte vous est envoyée par WhatsApp une fois la réservation confirmée."),
    ("Et si je dois annuler" + NB + "?", "L'annulation est gratuite jusqu'à 24" + NB + "heures avant. Au-delà, prévenez-nous dès que possible, car les courses pour votre groupe sont déjà faites."),
    ("Peut-on réserver pour ce soir" + NB + "?", "Parfois. Le plus rapide est de nous écrire sur WhatsApp."),
  ],

  "pay_methods": ["Visa", "Mastercard", "American Express", "PayPal", "Mercado Pago", "Espèces (pesos ou dollars)"],

  # ---------- les ateliers ----------
  "exp": {
    "empanada": {
      "tag": "Atelier cuisine", "title": "Atelier empanadas", "price": 40,
      "blurb": "On cuisine la farce ensemble, puis vous apprenez quatre façons de plier et de fermer les empanadas, dont le fameux repulgue, avant de les cuire et de les partager, un verre de rouge de Mendoza à la main.",
      "facts": ["Environ 2 à 3" + NB + "heures, du dimanche au vendredi", "Jusqu'à 12 personnes, ou en privé dès 2"],
      "included": ["Tous les ingrédients", "Vin de Mendoza, ou accords sans alcool", "Une table pleine d'empanadas pour le dîner", "Les recettes de famille, à emporter"],
      "photo": (EN["exp"]["empanada"]["photo"][0], "Une plaque d'empanadas fermées à la main avec le repulgue tressé, prêtes pour le four"),
      "intro": "En Argentine, chaque famille a son avis sur les empanadas. À la fin de la soirée, vous aurez le vôtre, et les mains pour le défendre.",
      "steps": [
        ("D'abord, un verre", "Un rouge de Mendoza ou un cocktail sans alcool, et une discussion sur ce que les Argentins mangent vraiment."),
        ("L'histoire", "D'où viennent les empanadas, et pourquoi chaque province les prépare à sa façon, de Salta à Tucumán."),
        ("La farce", "On la cuisine ensemble" + NB + ": le grand classique au bœuf, et à côté des versions végétarienne et sans gluten préparées avec soin."),
        ("Quatre pliages", "Le repulgue tressé et trois autres formes. En boulangerie, chaque pliage indique la garniture" + NB + "; vous en apprendrez quatre, à refaire chez vous."),
        ("Au four, puis à table", "Directement du four à la table. On mange tout ce qu'on a préparé, et la soirée devient un dîner."),
      ],
      "scroll_hint": "Faites défiler pour fermer une empanada",
      "gallery": [(EN["exp"]["empanada"]["gallery"][0][0], "Des empanadas tout juste sorties du four, aux pliages variés, sur une planche en bois avec des sauces"),
                  (EN["exp"]["empanada"]["gallery"][1][0], "Un bouchon marqué Wine of Argentina à côté d'un verre de vin")],
    },
    "mate": {
      "tag": "Le rituel du maté", "title": "Atelier maté", "price": 30,
      "blurb": "Vous peignez votre propre tasse à maté, vous apprenez le rituel et ses règles, puis vous partagez la première tournée dans la tasse que vous avez décorée.",
      "facts": ["Environ 2 à 3" + NB + "heures, du dimanche au vendredi", "Jusqu'à 12 personnes, ou en privé dès 2"],
      "included": ["Une tasse à maté que vous peignez et emportez", "Toute la peinture et le matériel", "De la yerba maté à emporter", "Des facturas (viennoiseries argentines) et des en-cas traditionnels"],
      "photo": (EN["exp"]["mate"]["photo"][0], "Une tasse à maté en bois avec sa bombilla en acier sur la table de l'atelier, à côté d'une carte Felix Experiences"),
      "intro": "Le maté n'est pas une simple boisson, c'est une façon d'inviter quelqu'un dans le cercle. C'est l'atelier où j'enverrais mes propres amis en premier.",
      "steps": [
        ("Choisir sa tasse", "Une tasse en bois brut, des pinceaux et de la peinture. Aucun talent artistique nécessaire."),
        ("Pendant que la peinture sèche", "D'où vient le maté, et comment il est passé des Guaranis, le peuple autochtone de la région, à toutes les cuisines d'Argentine."),
        ("Les règles que personne n'explique", "Qui prépare et sert, dans quel sens tourne le maté, et ce que signifie vraiment «" + NB + "gracias" + NB + "»."),
        ("La première tournée", "Un maté préparé dans les règles et partagé dans les tasses que vous avez peintes, avec des facturas sur la table."),
      ],
      "gallery": [(EN["exp"]["mate"]["gallery"][0][0], "La table dressée pour six : tasses à maté en bois, bombillas en acier, peinture et pinceaux"),
                  (EN["exp"]["mate"]["gallery"][1][0], "Une tasse à maté en bois et sa bombilla, à côté de petits pots de peinture et d'un paquet de pinceaux"),
                  (EN["exp"]["mate"]["gallery"][2][0], "Une calebasse gainée de cuir et un thermos, prêts pour une tournée au soleil")],
    },
  },

  # ---------- le maté en 3D ----------
  "mate3d": {
    "eyebrow": "Le rituel du maté",
    "title": "Le maté n'est pas une boisson. C'est une façon d'accueillir quelqu'un.",
    "text": "Peignez votre propre tasse, apprenez les règles que personne n'explique, et partagez la première tournée dans la tasse que vous avez décorée.",
    "button": "Découvrir l'atelier maté",
    "hint_mouse": "Bougez la souris pour la faire tourner",
    "hint_touch": "Faites-la tourner du doigt",
    "label": "Une tasse à maté en bois en 3D, avec sa bombilla en acier, qui tourne lentement",
  },

  "marquee": ["Empanadas", "Maté", "Rouge de Mendoza", "Caballito", "Petits groupes", "Chez un habitant"],

  # ---------- ACCUEIL ----------
  "home": {
    "title": "Felix Experiences | Ateliers empanadas et maté à Buenos Aires",
    "description": "Des ateliers en petit groupe dans une maison de Buenos Aires : préparez des empanadas avec un vin de Mendoza, ou peignez votre tasse à maté et découvrez le rituel. Dès 30 $, réservation gratuite, paiement sur place.",
    "eyebrow": "Caballito, Buenos Aires · Petits groupes",
    "h1": "Vivez l'Argentine comme un habitant",
    "lead": "Pas une visite guidée. Une soirée dans une maison de Buenos Aires, où l'on cuisine, peint, trinque et discute avec des gens qui vivent vraiment ici.",
    "primary": "Voir les ateliers",
    "trust": ["Réservation gratuite", "Paiement sur place", "Dès 30" + NB + "$"],
    "hero_video": EN["home"]["hero_video"],
    "hero_video_poster": EN["home"]["hero_video_poster"],
    "hero_photo": (EN["home"]["hero_photo"][0], "Daniel aux fourneaux avec des invités, chez lui à Caballito, Buenos Aires, tout le monde rit"),
    "exp_eyebrow": "Les ateliers", "exp_title": "Deux ateliers, à vous de choisir",
    "exp_text": "Environ deux à trois heures en petit groupe, tout ce que vous mangez et buvez est compris.",
    "scroll": "Défiler",
    "story_eyebrow": "Pourquoi Felix",
    "story_title": "Le nom de l'homme qui m'a appris ce qu'accueillir veut dire",
    "story_text": "Je suis né en Argentine et j'ai grandi dans le New Jersey. Quand je suis revenu, il y avait toujours une chaise de plus à table. Mon grand-père Felix était le cœur de cet accueil. Felix Experiences existe pour que les voyageurs reçoivent le même accueil que moi, de la part de quelqu'un qui vit ici.",
    "story_quote": "En espagnol, «" + NB + "feliz" + NB + "» veut dire heureux. Mon grand-père s'appelait Felix. Toute l'idée est là.",
    "story_sign": "Daniel, fondateur et hôte",
    "story_link": "Lire toute l'histoire",
    "story_photo": (EN["home"]["story_photo"][0], "Daniel, fondateur et hôte de Felix Experiences, à Buenos Aires"),
    "guests_eyebrow": "Ils sont venus", "guests_title": "Ce qu'en disent nos invités",
    "quote_note": "Traduit de l'anglais",
    "quotes": [
      ("Nous pensions venir à un cours de cuisine, nous sommes repartis avec des amis. Daniel nous a ouvert sa cuisine comme si on se connaissait depuis des années, et mes empanadas étaient vraiment bonnes.", "Sarah Richard", "Atelier empanadas"),
      ("Peindre ma propre tasse à maté en écoutant pourquoi le maté compte autant ici, c'est la chose la plus argentine que nous ayons faite en trois semaines. Elle est toujours sur mon étagère.", "Ari Bear", "Atelier maté"),
    ],
    "easy_eyebrow": "Bon à savoir", "easy_title": "Facile de dire oui",
    "easy": [
      ("Réservation gratuite", "Ni carte bancaire, ni acompte. Annulation sans frais jusqu'à 24" + NB + "h avant."),
      ("Paiement sur place", "Par carte, en espèces (pesos ou dollars), avec Mercado Pago ou PayPal."),
      ("Une place pour chacun", "Végétarien, sans gluten et sans alcool, préparés avec soin."),
      ("Accessible, à tout âge", "Rez-de-chaussée, accessible en fauteuil roulant, familles bienvenues."),
    ],
  },

  # ---------- LES ATELIERS ----------
  "experiences": {
    "title": "Ateliers empanadas et maté · Felix Experiences",
    "description": "Deux soirées dans une maison de Buenos Aires : un atelier empanadas avec du vin de Mendoza (40 $) et un atelier maté où vous peignez votre propre tasse (30 $). Petits groupes à Caballito.",
    "eyebrow": "Les ateliers",
    "h1": "Deux façons de passer la soirée comme un Porteño",
    "lead": "Les deux ont lieu à Caballito, à deux rues du Parque Centenario. Environ deux à trois heures, tout ce que vous mangez et buvez est compris, et c'est Daniel qui vous reçoit. Soirées partagées jusqu'à 12 personnes, ou en privé de 2 à 20.",
    "jump": [("empanada", "Empanadas"), ("mate", "Maté")],
    "how": "Le déroulé de la soirée",
    "included": "Ce qui est compris",
    "details": [("Jours", "Du dimanche au vendredi"), ("Durée", "Environ 2 à 3" + NB + "heures"), ("Langue", "Anglais ou espagnol")],
    "free": "Réservation gratuite, sans carte bancaire. Le montant en euros est indicatif, au taux du jour ; le paiement se fait en dollars ou en pesos.",
  },

  # ---------- NOTRE HISTOIRE ----------
  "about": {
    "title": "Notre histoire · Felix Experiences",
    "description": "Felix Experiences porte le nom d'un grand-père qui accueillait chacun avec un immense sourire. Né en Argentine et élevé dans le New Jersey, Daniel partage aujourd'hui l'accueil qu'il a reçu.",
    "eyebrow": "Notre histoire",
    "h1": "Un grand-père, un sourire, et un pays qui sait recevoir",
    "paras": [
      "Je suis né en Argentine et j'ai grandi dans le New Jersey. Il y a un an, je suis revenu, et mes amis et ma famille m'ont accueilli d'une façon que j'ai encore du mal à décrire : il y avait toujours une chaise de plus à table, toujours une tournée de maté de plus.",
      "Mon grand-père Felix était au centre de tout cela. Il accueillait chacun avec un immense sourire, et ceux qui l'avaient croisé cinq minutes en parlaient encore des années après.",
      "Felix Experiences porte son nom. Les voyageurs méritent de ressentir ce que j'ai ressenti, auprès de quelqu'un qui vit vraiment ici, et pas derrière la vitre d'un car de touristes. Alors je cuisine avec vous, je partage le maté avec vous, et je dresse la table pour vous comme ma famille la dresse pour moi.",
    ],
    "quote": "Il y a toujours une chaise de plus. C'était sa règle, et c'est la seule vraie règle de la maison.",
    "sign": "Daniel, fondateur et hôte",
    "caption": "Daniel, votre hôte. Chaque atelier a lieu dans sa cuisine, à Caballito.",
    "values_eyebrow": "Notre façon de recevoir", "values_title": "Trois choses sur lesquelles on ne transige pas",
    "values": [
      ("Vrai, pas mis en scène", "Les recettes que ma famille cuisine vraiment. Rien n'est joué."),
      ("Assez petit pour se parler", "Les soirées partagées s'arrêtent à douze, pour rester une conversation et pas une démonstration."),
      ("Une place pour chacun", "Végétarien, sans gluten, sans alcool, à tout âge et sans marches. Être inclus, c'est tout le principe."),
    ],
    "hood_eyebrow": "Le quartier", "hood_title": "Caballito, là où vivent les Porteños",
    "hood_text": "À deux rues du Parque Centenario, dans un quartier résidentiel plutôt que touristique. Le simple trajet jusqu'à la porte ressemble déjà au vrai Buenos Aires. L'adresse exacte vous est envoyée par WhatsApp une fois la réservation confirmée.",
  },

  # ---------- RÉSERVER ----------
  "book": {
    "title": "Réserver votre place · Felix Experiences",
    "description": "Envoyez votre demande en moins d'une minute, sans carte bancaire. Daniel confirme lui-même par WhatsApp, et vous payez sur place.",
    "eyebrow": "Réservation", "h1": "Demandez votre soirée",
    "lead": "Moins d'une minute, rien à payer, aucune carte bancaire. Daniel confirme lui-même.",
    "steps": [("Vous envoyez une demande", "Rien n'est débité, rien n'est encore engagé."), ("Nous confirmons par WhatsApp", "En général en quelques heures, avec l'adresse."), ("Vous payez sur place", "Par carte, en espèces, avec Mercado Pago ou PayPal.")],
    "legend1": "La soirée", "legend2": "Vos coordonnées",
    "experience": "Atelier", "format": "Soirée partagée ou privée",
    "shared": "Soirée partagée", "shared_sub": "Rejoignez un petit groupe",
    "private": "Soirée privée", "private_sub": "Rien que votre groupe, de 2 à 20",
    "date": "Date souhaitée", "date_hint": "Nous recevons du dimanche au vendredi.",
    "guests": "Nombre de participants", "guest_one": "1 personne", "guest": "personne", "guests_word": "personnes",
    "guests_hint_shared": "Jusqu'à 12 personnes pour une soirée partagée.",
    "guests_hint_private": "Les soirées privées vont de 2 à 20 personnes. Nous vous enverrons le prix avec la confirmation.",
    "estimate_label": "Total estimé, à régler sur place",
    "estimate_fmt": "{n}" + NB + "$",
    "estimate_note": "Rien n'est débité maintenant. Vous payez à votre arrivée, en dollars ou en pesos. Le montant en euros est indicatif, au taux du jour.",
    "estimate_private": "Prix sur demande",
    "estimate_private_note": "Nous vous enverrons le prix de votre soirée privée avec la confirmation.",
    "name": "Votre nom", "email": "E-mail", "phone": "Numéro WhatsApp", "optional": "(facultatif)",
    "phone_placeholder": "+33 6 12 34 56 78",
    "prepare": "Quelque chose à prévoir pour vous" + NB + "?",
    "diet": [("diet_vegetarian", "Végétarien"), ("diet_gluten_free", "Sans gluten"), ("diet_no_alcohol", "Sans alcool"), ("access_step_free", "Accès sans marches")],
    "message": "Autre chose" + NB + "?", "message_placeholder": "Un anniversaire à fêter" + NB + "? Des enfants avec vous" + NB + "?",
    "submit": "Envoyer ma demande", "sending": "Envoi en cours…",
    "fine": "Envoyer une demande ne coûte rien. Nous confirmons par e-mail ou WhatsApp, et l'annulation est gratuite jusqu'à 24" + NB + "heures avant.",
    "err_date": "Veuillez choisir une date.", "err_date_past": "Veuillez choisir aujourd'hui ou une date ultérieure.",
    "err_monday": "Nous ne recevons pas le samedi. Veuillez choisir un jour du dimanche au vendredi.",
    "err_name": "Veuillez indiquer votre nom.", "err_email": "Veuillez indiquer une adresse e-mail à laquelle vous répondre.",
    "err_send": "L'envoi a échoué : votre demande ne nous est pas parvenue.", "err_send_link": "Envoyez-la plutôt sur WhatsApp",
    "ok_title": "Demande envoyée",
    "ok_text": "Merci, {name}" + NN + "! Votre demande est bien arrivée chez Daniel, qui vous répondra lui-même par e-mail ou WhatsApp, en général en quelques heures.",
    "ok_note": "Rien n'a été débité. Vous payez le soir même.",
    "ok_wa": "Envie d'une réponse plus rapide" + NB + "? Envoyez-la aussi sur WhatsApp",
    "wa_intro": "Bonjour Daniel" + NN + "! Je voudrais réserver :", "wa_date": "Date", "wa_guests": "Participants", "wa_name": "Nom", "wa_prepare": "À prévoir",
    "pay_title": "Comment payer", "pay_text": "Le soir même, sur notre propre terminal de paiement ou en espèces. Nous ne demandons jamais vos coordonnées bancaires en ligne.",
    "cancel_title": "Annulation", "cancel_text": "Gratuite jusqu'à 24" + NB + "heures avant. Au-delà, prévenez-nous dès que possible.",
    "tonight_title": "Pour ce soir" + NB + "?", "tonight_text": "WhatsApp est bien plus rapide que le formulaire.", "tonight_link": "Écrire à Daniel", "tonight_wa": "Bonjour Daniel" + NN + "! Reste-t-il de la place pour ce soir" + NB + "?",
    "thanks_text": "Merci" + NN + "! Votre demande est bien arrivée chez Daniel, qui vous répondra lui-même par e-mail ou WhatsApp, en général en quelques heures. Rien n'a été débité.",
    "thanks_home": "Retour à l'accueil",
  },

  "notfound": {"eyebrow": "Page introuvable", "title": "Cette chaise est vide", "text": "La page que vous cherchez n'est pas ici, mais la table, si.", "home": "Retour à l'accueil"},
}

# ---------- soirée secrète (ajoutée en décembre 2026) ----------
C["exp"]["night"] = {
  "tag": "Vie nocturne locale", "title": "Soirée secrète", "price": 90,
  "intro": "À Buenos Aires, on sort tard, et on sort pour de bon. Voici la nuit qu'un ami porteño vous offrirait" + NB + ": les bars où nous allons vraiment, dans l'ordre où nous y allons, pour finir dans un endroit que la plupart des touristes ne trouvent jamais.",
  "how": "Le déroulé de la nuit",
  "steps": [
    ("Rendez-vous", "On se retrouve en ville, on fait connaissance et la nuit commence ensemble."),
    ("La previa", "C'est ainsi que les Argentins appellent l'apéro d'avant-soirée. On la fait dans quelques bars où boivent les gens du quartier, pas ceux des guides."),
    ("Le club secret", "Puis direction un club que seuls les locaux connaissent. Entrée rapide, sans longue file d'attente, et une boisson incluse."),
    ("Votre nuit, votre rythme", "Restez danser aussi longtemps que vous voulez. Avant de nous quitter, on s'assure que vous savez comment rentrer en toute sécurité."),
  ],
  "secret": "Les adresses restent secrètes jusqu'au soir même.",
  "included": ["Daniel à vos côtés toute la nuit", "La previa dans des bars de quartier", "Entrée rapide dans un club réservé aux locaux", "Une boisson incluse"],
  "details": [("Soirs", "Demandez-nous les soirs prévus cette semaine"), ("Début", "Tard, comme on le fait à Buenos Aires"), ("Pour qui", "18" + NB + "ans et plus, avec passeport ou pièce d'identité")],
  "fine": "Réservation gratuite, sans carte bancaire",
}
C["night_feature"] = {
  "badge": "Nouveau", "eyebrow": "Soirée secrète",
  "title": "La nuit de Buenos Aires que les touristes ne trouvent jamais",
  "text": "Oubliez les bars à touristes. On commence par la previa dans de vrais bars argentins, puis on file dans un club où ne vont que les locaux, pour vivre la nuit porteña de l'intérieur.",
  "points": ["La previa dans quelques bars de quartier", "Un club secret que les touristes ne connaissent pas", "Entrée rapide et une boisson incluse"],
  "button": "Découvrir la soirée",
}
C["book"]["date_hint_night"] = "Soirée secrète" + NB + ": indiquez votre date, nous vous confirmerons les soirs prévus."
C["faq"] = C["faq"] + [("Qui peut participer à la soirée secrète" + NB + "?", "Toute personne de 18" + NB + "ans ou plus. Apportez votre passeport ou une pièce d'identité, car les clubs contrôlent à l'entrée. Les adresses restent secrètes jusqu'au soir même.")]

# ---------- avis ----------
C["review"] = {
  "title": "Laisser un avis · Felix Experiences",
  "description": "Vous avez participé à une soirée Felix Experiences" + NB + "? Racontez-nous comment c'était. Daniel lit chaque avis.",
  "eyebrow": "Avis", "h1": "Comment s'est passée votre soirée" + NB + "?",
  "lead": "Quelques lignes sincères aident d'autres voyageurs à se décider, et nous aident à rendre la prochaine soirée encore meilleure. Daniel les lit toutes.",
  "which": "À quelle expérience avez-vous participé" + NB + "?",
  "rating": "Votre note",
  "text": "Votre avis", "text_placeholder": "Qu'avez-vous aimé" + NB + "? Que pourrions-nous améliorer" + NB + "?",
  "name": "Votre prénom", "from": "D'où venez-vous" + NB + "?", "from_placeholder": "ex. Lyon, France",
  "email": "E-mail", "email_hint": "Seulement pour que Daniel puisse vous remercier. Jamais affiché sur le site.",
  "consent": "Felix Experiences peut publier mon avis sur le site, avec mon prénom et ma ville ou mon pays.",
  "submit": "Envoyer mon avis", "sending": "Envoi…",
  "fine": "Nous lisons chaque avis avant sa publication, et nous ne changeons jamais ce que vous avez écrit.",
  "err_rating": "Veuillez choisir une note.", "err_text": "Veuillez écrire quelques mots.", "err_name": "Veuillez indiquer votre prénom.",
  "err_send": "L'envoi a échoué. Réessayez, ou envoyez votre avis à Daniel sur WhatsApp.",
  "ok_title": "Merci" + NB + "!",
  "ok_text": "Merci, {name}. Votre avis est bien arrivé chez Daniel. Pour une petite entreprise comme la nôtre, cela compte énormément.",
  "ok_plain": "Votre avis est bien arrivé chez Daniel. Pour une petite entreprise comme la nôtre, cela compte énormément.",
  "home_text": "Vous avez passé une soirée avec nous" + NB + "? Nous aimerions savoir comment c'était.",
  "home_button": "Laisser un avis",
  "footer_link": "Laisser un avis",
}

# ---------- Felix Concierge (ajouté en décembre 2026) ----------
C["nav"] = C["nav"] + [("concierge", "Conciergerie")]
C["concierge"] = {
  "title": "Felix Concierge · Transferts privés, tables, vols et plus à Buenos Aires",
  "description": "Transferts privés, réservations de restaurants, entrée rapide, tables VIP, vie nocturne, vols privés, survols en hélicoptère, location de bateaux et visites privées à Buenos Aires. Dites à Daniel ce dont vous avez besoin, il s'occupe de tout.",
  "eyebrow": "Felix Concierge · Buenos Aires",
  "h1": "Votre Buenos Aires, parfaitement organisé",
  "lead": "Transferts privés, la bonne table, l'entrée sans attente, le ciel et le fleuve. Dites-nous ce que vous avez en tête, nous nous occupons de tout le reste.",
  "primary": "Dites-nous ce qu'il vous faut",
  "wa": "Écrire sur WhatsApp", "wa_text": "Bonjour Daniel" + NB + "! J'aimerais de l'aide avec Felix Concierge.",
  "ring_label": "Les services de conciergerie qui tournent en 3D" + NB + ": transferts privés, réservations de restaurants, entrée rapide, tables VIP, vie nocturne, vols privés, survols en hélicoptère, location de bateaux et visites privées.",
  "hint": "Faites glisser pour tourner",
  "services_eyebrow": "Ce que nous organisons",
  "services_title": "Un message. On s'occupe de tout.",
  "services_text": "De votre atterrissage jusqu'à la dernière chanson de la nuit. Chaque demande est traitée personnellement, et chaque prix vous est confirmé à l'avance.",
  "services": [
    ("transfers", "Transferts privés", "Accueil à l'aéroport et chauffeur privé pour la journée ou la soirée, de porte à porte."),
    ("restaurants", "Réservations de restaurants", "La parrilla dont tout le monde parle, la table introuvable, l'adresse discrète que les locaux adorent."),
    ("entry", "Entrée rapide", "Pas de file d'attente dans les clubs et lieux de la ville" + NB + ": vous entrez directement."),
    ("tables", "Tables VIP", "Une table réservée au club, avec service bouteille et vue sur la piste."),
    ("nightlife", "Vie nocturne", "Bars, clubs et soirées organisés pour vous, ou rejoignez notre soirée secrète."),
    ("flights", "Vols privés", "Des avions privés vers Iguazú, la Patagonie, Mendoza ou l'Uruguay, selon votre agenda."),
    ("helicopter", "Survols en hélicoptère", "Buenos Aires et le fleuve vus du ciel, pour un vol au coucher du soleil ou un moment spécial."),
    ("boats", "Location de bateaux", "Un bateau ou un yacht privé sur le Río de la Plata ou dans le delta du Tigre."),
    ("tours", "Visites privées", "La ville, une estancia, une journée vin ou un match de football, avec un guide privé."),
  ],
  "ask": "En savoir plus",
  "how_eyebrow": "Comment ça marche",
  "how_title": "Simple, personnel et discret",
  "how": [
    ("Dites-nous ce qu'il vous faut", "Un message WhatsApp ou le formulaire ci-dessous" + NB + ": le projet, la date et combien vous êtes."),
    ("Nous vous proposons des options", "Avec les prix, avant toute réservation. Rien n'est confirmé sans votre accord."),
    ("Vous en profitez", "Nous restons à un message de vous pendant tout votre séjour à Buenos Aires."),
  ],
  "form_eyebrow": "Votre demande",
  "form_title": "Que pouvons-nous organiser pour vous" + NB + "?",
  "form_text": "Choisissez un ou plusieurs services et parlez-nous un peu de vos projets. Daniel répond personnellement, en général en quelques heures.",
  "f_services": "Qu'est-ce qui vous intéresse" + NB + "?",
  "f_date": "Date", "f_people": "Combien de personnes" + NB + "?",
  "f_details": "Dites-nous-en plus",
  "f_details_ph": "ex. Accueil à l'aéroport le 20 pour quatre personnes, puis un dîner dans un lieu spécial et une table dans un club.",
  "f_contact_hint": "Laissez un e-mail ou un numéro WhatsApp, comme vous préférez.",
  "submit": "Envoyer ma demande", "sending": "Envoi…",
  "fine": "Une demande est gratuite et ne vous engage à rien. Chaque prix vous est confirmé avant toute réservation. Les vols, survols en hélicoptère et bateaux dépendent des disponibilités et de la météo.",
  "err_details": "Dites-nous en quelques mots ce dont vous avez besoin.",
  "err_name": "Veuillez indiquer votre nom.",
  "err_contact": "Laissez un e-mail ou un numéro WhatsApp pour que nous puissions vous répondre.",
  "err_send": "L'envoi a échoué. Réessayez, ou écrivez à Daniel sur WhatsApp.",
  "ok_title": "Demande reçue",
  "ok_text": "Merci, {name}. Daniel vous répondra personnellement avec des options et des prix, en général en quelques heures.",
  "ok_plain": "Daniel vous répondra personnellement avec des options et des prix, en général en quelques heures.",
  "bar_note": "Felix Concierge · Demande gratuite",
  "bar_button": "Demander",
  "footer_link": "Felix Concierge",
  "teaser": {
    "eyebrow": "Felix Concierge",
    "title": "Au-delà des ateliers" + NB + ": tout ce qu'il vous faut à Buenos Aires",
    "text": "Transferts privés, réservations de restaurants, entrée rapide, tables VIP, vols privés, survols en hélicoptère, bateaux et visites privées. Un message à Daniel, et tout est organisé.",
    "button": "Découvrir Felix Concierge",
  },
}

# ---------- conseils pour Buenos Aires (ajouté en décembre 2026) ----------
C["nav"] = C["nav"] + [("tips", "Conseils")]
C["tips"] = {
  "title": "Conseils pour Buenos Aires · Felix Experiences",
  "description": "Cinq règles locales pour Buenos Aires, par Daniel" + NB + ": la patience, le pourboire pour un service rapide, une tenue élégante le soir, le sourire et toujours un peu d'espèces.",
  "eyebrow": "Conseils pour Buenos Aires",
  "h1": "Cinq règles locales pour Buenos Aires",
  "lead": "Des petites choses que savent les locaux, de la part de Daniel. Lisez-les une fois, et la ville vous paraîtra plus simple dès le premier jour.",
  "items": [
    ("patience", "Règle numéro un" + NB + ": la patience", "La ville ne dort jamais et tout le monde semble pressé, mais quand vous commandez un café en terrasse, il peut mettre jusqu'à dix minutes à arriver. Détendez-vous et profitez" + NB + ": c'est le rythme d'ici."),
    ("tip", "Un pourboire change tout", "Pour un service rapide et attentionné, laissez un pourboire dès le début, entre 2 et 10" + NB + "$ (environ 2 à 9" + NB + "€). Vous verrez à quel point le service devient rapide et efficace."),
    ("dress", "Habillez-vous pour sortir", "Misez sur l'élégance" + NB + ": une chemise foncée et des chaussures foncées. Les clubs haut de gamme de Buenos Aires n'aiment pas les chaussures blanches, alors gardez vos baskets blanches pour la journée."),
    ("smile", "Souriez et dites bonjour", "L'Argentine est un pays joyeux, et les gens sont curieux de savoir qui vous êtes et d'où vous venez. Souriez, discutez, et traitez chacun comme vous aimeriez être traité."),
    ("cash", "Ayez toujours un peu d'espèces", "On peut payer par carte presque partout, mais gardez toujours un peu d'argent liquide sur vous pour les urgences, au cas où."),
  ],
  "note": "D'autres questions sur la ville" + NB + "? Demandez à Daniel, il se fera un plaisir de vous aider" + NB + ":",
  "strip": "Première fois à Buenos Aires" + NB + "? Cinq règles locales à connaître.",
  "strip_link": "Lire les conseils",
  "footer_link": "Conseils pour Buenos Aires",
}

# menu order: the story goes last
C["nav"] = [n for n in C["nav"] if n[0] != "about"] + [n for n in C["nav"] if n[0] == "about"]

# ---------- 13 déc. 2026 : paiement à l'avance, sans jours, sans quartier, conciergerie 24/7 ----------
C["bar_note"] = "Dès 30" + NB + "$ · Petits groupes"
C["place_name"] = "Argentine"
C["cta"]["fine"] = "Paiement à l'avance pour confirmer votre place · Annulation gratuite jusqu'à 24" + NB + "heures avant"
C["footer"]["tagline"] = "Des expériences culturelles argentines en petit groupe à Buenos Aires. Avec un hôte local, et le prénom d'un grand-père."
C["footer"]["where"] = "Buenos Aires, Argentine"
C["footer"]["hours"] = "Ouvert 24/7 · Ateliers d'environ 2 à 3" + NB + "heures"
C["faq"][1] = ("Faut-il payer à l'avance" + NB + "?", "Oui. Tout se paie à l'avance, pour que les ingrédients, le matériel et les sorties soient prêts pour vous. Daniel vous envoie un lien de paiement qui accepte tous les moyens de paiement, et un paiement en espèces peut aussi être organisé à l'avance.")
C["faq"][4] = ("Où est-ce, et le lieu est-il accessible" + NB + "?", "À Buenos Aires. L'adresse exacte vous est envoyée sur WhatsApp une fois votre place confirmée. Rez-de-chaussée, sans marches, accessible en fauteuil roulant.")
C["faq"][5] = ("Et si je dois annuler" + NB + "?", "Annulez jusqu'à 24" + NB + "heures avant et vous êtes remboursé intégralement. Plus tard, les courses pour votre groupe sont déjà faites, alors prévenez-nous dès que possible.")
C["pay_methods"] = ["Lien de paiement", "Visa", "Mastercard", "American Express", "PayPal", "Mercado Pago", "Espèces, à organiser à l'avance"]
for _k in ("empanada", "mate"):
    C["exp"][_k]["facts"] = ["Environ 2 à 3" + NB + "heures", "Jusqu'à 12" + NB + "personnes, ou en privé dès 2"]
C["marquee"] = ["Buenos Aires" if m == "Caballito" else m for m in C["marquee"]]
C["home"]["description"] = "Des ateliers en petit groupe dans une maison de Buenos Aires. Pliez des empanadas avec du vin de Mendoza, ou peignez votre propre calebasse et apprenez le rituel du maté. Dès 30" + NB + "$."
C["home"]["eyebrow"] = "Buenos Aires · Petits groupes"
C["home"]["trust"] = ["Petits groupes", "Avec un hôte local", "Dès 30" + NB + "$"]
C["home"]["hero_photo"] = (C["home"]["hero_photo"][0], "Daniel cuisine avec ses invités dans sa cuisine à Buenos Aires, tout le monde rit")
C["home"]["easy"][0] = ("Réservation facile", "Envoyez une demande. Daniel confirme sur WhatsApp et vous envoie un lien de paiement.")
C["home"]["easy"][1] = ("Paiement à l'avance", "Tous les moyens de paiement par lien, ou en espèces, à convenir à l'avance. Annulation gratuite jusqu'à 24" + NB + "heures avant.")
C["experiences"]["description"] = "Deux soirées dans une maison de Buenos Aires" + NB + ": un atelier empanadas avec du vin de Mendoza (40" + NB + "$) et un atelier maté où vous peignez votre calebasse (30" + NB + "$). En petits groupes."
C["experiences"]["lead"] = "Environ deux à trois heures, tout ce que vous mangez et buvez est compris, avec Daniel chez lui à Buenos Aires. Soirées partagées jusqu'à 12" + NB + "personnes, ou en privé de 2 à 20."
C["experiences"]["details"] = [("Durée", "Environ 2 à 3" + NB + "heures"), ("Langue", "Anglais ou espagnol")]
C["experiences"]["free"] = "Paiement à l'avance pour confirmer votre place"
C["about"]["caption"] = "Daniel, votre hôte. Les ateliers ont lieu dans sa cuisine à Buenos Aires."
C["book"]["description"] = "Demandez votre soirée en moins d'une minute. Daniel confirme personnellement sur WhatsApp et vous envoie un lien de paiement."
C["book"]["lead"] = "Moins d'une minute, et aucune donnée bancaire sur cette page. Daniel confirme personnellement et vous envoie un lien de paiement."
C["book"]["steps"] = [("Vous envoyez une demande", "Rien n'est encore débité."), ("Nous confirmons sur WhatsApp", "Avec un lien de paiement, en général en quelques heures."), ("Vous payez à l'avance", "Tous les moyens de paiement par lien, ou en espèces, à convenir à l'avance. Votre place est alors confirmée.")]
C["book"]["date_hint"] = "Choisissez n'importe quel jour. Nous confirmons sur WhatsApp."
C["book"]["date_hint_night"] = "Choisissez n'importe quel soir. Nous confirmons sur WhatsApp."
C["book"]["estimate_label"] = "Total estimé, payé à l'avance"
C["book"]["estimate_note"] = "Rien n'est débité maintenant. Daniel vous envoie un lien de paiement avec la confirmation."
C["book"]["ok_note"] = "Rien n'a encore été débité. Daniel vous enverra un lien de paiement pour confirmer votre place."
C["book"]["fine"] = "Envoyer une demande ne coûte rien. Nous confirmons par e-mail ou WhatsApp avec un lien de paiement, et vous pouvez annuler avec remboursement intégral jusqu'à 24" + NB + "heures avant."
C["book"]["pay_title"] = "Comment payer"
C["book"]["pay_text"] = "À l'avance, pour que tout soit prêt pour vous" + NB + ": les ingrédients, le matériel et les sorties. Daniel vous envoie un lien de paiement sécurisé qui accepte tous les moyens de paiement, ou un paiement en espèces peut être organisé à l'avance. Nous ne demandons jamais vos données bancaires sur ce site."
C["book"]["cancel_text"] = "Remboursement intégral jusqu'à 24" + NB + "heures avant. Plus tard, prévenez-nous dès que possible."
C["book"]["thanks_text"] = "Merci. Votre demande est bien arrivée chez Daniel, qui vous répondra personnellement par e-mail ou WhatsApp avec un lien de paiement, en général en quelques heures."
C["exp"]["night"]["details"] = [("Soirs", "N'importe quel soir, il suffit de demander"), ("Début", "Tard, comme on le fait à Buenos Aires"), ("Pour qui", "18" + NB + "ans et plus, avec passeport ou pièce d'identité")]
C["exp"]["night"]["fine"] = "Paiement à l'avance pour confirmer votre place"
q = C["concierge"]
q["eyebrow"] = "Felix Concierge · Buenos Aires · 24/7"
q["how"][1] = ("Nous vous proposons des options", "Avec les prix, avant toute réservation. Dès que vous dites oui et que vous payez, c'est confirmé.")
q["how"][2] = ("Vous en profitez", "Nous restons à un message de vous, 24/7, pendant tout votre séjour à Buenos Aires.")
q["fine"] = "Une demande est gratuite et ne vous engage à rien. Chaque prix vous est d'abord confirmé, puis payé à l'avance, avant toute réservation. Les vols, survols en hélicoptère et bateaux dépendent des disponibilités et de la météo."
q["bar_note"] = "Felix Concierge · 24/7"
q["tables_note"] = {"title": "Tables en club" + NB + ": réservez à l'avance", "text": "Nous pouvons toujours vous trouver une table à la dernière minute, mais en réservant à l'avance, nous vous obtenons les meilleurs emplacements, les meilleures offres et le meilleur service dans les clubs haut de gamme de la ville."}
_t = {k: (k, a, b) for k, a, b in C["tips"]["items"]}
_t.update({
  "dinner": ("dinner", "On dîne tard", "Les locaux dînent vers 21" + NB + "h ou 22" + NB + "h, et les clubs ne se remplissent qu'après 1" + NB + "h ou 2" + NB + "h du matin. Gardez de l'énergie pour une longue nuit."),
  "kiss": ("kiss", "Une bise pour dire bonjour", "Entre amis, on se salue avec une seule bise sur la joue, hommes compris. Ne soyez pas surpris, et faites comme eux."),
  "taxi": ("taxi", "Le taxi la nuit", "La nuit, commandez une course par application, comme Uber ou Cabify, plutôt que d'arrêter un taxi dans la rue."),
  "phone": ("phone", "Gardez votre téléphone sur vous", "Dans la rue et en terrasse, gardez votre téléphone à la main ou dans la poche, pas posé sur la table."),
})
C["tips"]["items"] = [_t[k] for k in ("patience", "tip", "dress", "dinner", "kiss", "smile", "taxi", "phone", "cash")]
C["tips"]["h1"] = "Les règles locales de Buenos Aires"
C["tips"]["description"] = "Les règles locales de Daniel pour Buenos Aires" + NB + ": la patience, le pourboire pour un service rapide, une tenue élégante le soir, dîner tard, la bise, le sourire, le taxi par application la nuit, le téléphone bien gardé et toujours un peu d'espèces."
C["tips"]["strip"] = "Première fois à Buenos Aires" + NB + "? Quelques règles locales à connaître."

# mate photo (13 Dec 2026): photo B as the main picture, photo C in the gallery
C["exp"]["mate"]["photo"] = ("media:mate-b", "Une calebasse en bois avec sa bombilla, des petits pots de peinture et des pinceaux sur la table de l'atelier")
C["exp"]["mate"]["gallery"][1] = ("media:mate-c", "Une calebasse en bois sur la table de l'atelier, avec les peintures floues en arrière-plan")

# 14 Dec 2026: workshops only (the concierge is its own website; no night out)
C["nav"] = [n for n in C["nav"] if n[0] != "concierge"]
C["faq"] = [qa for qa in C["faq"] if qa is not C["faq"][-1]] if len(C["faq"]) == 8 else C["faq"]
C["faq"][1] = (C["faq"][1][0], "Oui. Tout se paie à l'avance, pour que les ingrédients et le matériel soient prêts pour vous. Daniel vous envoie un lien de paiement qui accepte tous les moyens de paiement, et un paiement en espèces peut aussi être organisé à l'avance.")
C["book"]["pay_text"] = "À l'avance, pour que tout soit prêt pour vous\xa0: les ingrédients et le matériel. Daniel vous envoie un lien de paiement sécurisé qui accepte tous les moyens de paiement, ou un paiement en espèces peut être organisé à l'avance. Nous ne demandons jamais vos données bancaires sur ce site."

# 16 Dec 2026 review : les messages arrivent directement à Daniel
C["cta"]["text"] = "Dites-nous quelle soirée vous tente et combien vous serez. Votre message arrive directement à Daniel, qui vous répond le plus vite possible."
C["footer"]["contact_text"] = "Vos messages arrivent directement à Daniel, qui vous répond le plus vite possible."
C["book"]["steps"][1] = ("Nous confirmons sur WhatsApp", "Avec un lien de paiement, le plus vite possible.")
C["book"]["ok_text"] = "Merci, {name}\u00a0! Votre demande est bien arrivée chez Daniel, qui vous répondra lui-même par e-mail ou WhatsApp, le plus vite possible."
C["book"]["thanks_text"] = "Merci. Votre demande est bien arrivée chez Daniel, qui vous répondra personnellement par e-mail ou WhatsApp avec un lien de paiement, le plus vite possible."
