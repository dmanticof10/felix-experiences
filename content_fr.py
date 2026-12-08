# Felix Experiences — tout le texte du site en français
# Same keys as content_en.py. Natural French, written for French-speaking travellers (vouvoiement).
# Typography: non-breaking space before ? ! : ; and inside « », prices written "40 $".

from content_en import C as EN

NB = " "   # non-breaking space (French punctuation)
NN = " "   # narrow non-breaking space

C = {
  "lang": "fr", "dir": "ltr", "locale": "fr_FR", "lang_name": "Français",
  "price_fmt": "{n}" + NB + "$",
  "fx": {"to": "EUR", "fallback": 0.86, "fmt": "(≈" + NB + "{n}" + NB + "€)", "locale": "fr-FR"},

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
    "hours": "Du mardi au dimanche, à partir de 18" + NB + "h",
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
      "blurb": "La pâte, la farce et le fameux repulgue, ce bord tressé qui ferme l'empanada, le tout à la main, un verre de rouge de Mendoza à côté.",
      "facts": ["3 à 4" + NB + "heures, à partir de 18" + NB + "h", "Jusqu'à 12 personnes, ou en privé dès 2"],
      "included": ["Tous les ingrédients et un tablier", "Vin de Mendoza, ou accords sans alcool", "Une table pleine d'empanadas pour le dîner", "Les recettes de famille, à emporter"],
      "photo": (EN["exp"]["empanada"]["photo"][0], "Empanadas farcies et fermées à la main, prêtes pour le four"),
      "intro": "En Argentine, chaque famille a son avis sur les empanadas. À la fin de la soirée, vous aurez le vôtre, et les mains pour le défendre.",
      "steps": [
        ("D'abord, un verre", "Un rouge de Mendoza ou un cocktail sans alcool, et une discussion sur ce que les Argentins mangent vraiment."),
        ("La pâte", "Pétrie à la main, puis laissée au repos, pour comprendre ce qu'est une bonne pâte au toucher."),
        ("La farce", "Le grand classique au bœuf, et à côté des versions végétarienne et sans gluten préparées avec soin."),
        ("Le repulgue", "Le bord tressé qui révèle qui a fait l'empanada. C'est le geste que vous répéterez chez vous."),
        ("La table", "Directement du four à la table. On mange tout ce qu'on a préparé, et la soirée devient un dîner."),
      ],
      "scroll_hint": "Faites défiler pour fermer une empanada",
      "gallery": [(EN["exp"]["empanada"]["gallery"][0][0], "Des invités pétrissent ensemble la pâte à empanadas sur le plan de travail"),
                  (EN["exp"]["empanada"]["gallery"][1][0], "Empanadas farcies et fermées à la main, prêtes pour le four"),
                  (EN["exp"]["empanada"]["gallery"][2][0], "Des doigts tressent le bord d'une empanada"),
                  (EN["exp"]["empanada"]["gallery"][3][0], "Un bouchon marqué Wine of Argentina à côté d'un verre de vin")],
    },
    "mate": {
      "tag": "Le rituel du maté", "title": "Atelier maté", "price": 30,
      "blurb": "Vous peignez votre propre tasse à maté, vous apprenez le rituel et ses règles, puis vous partagez la première tournée dans la tasse que vous avez décorée.",
      "facts": ["3 à 4" + NB + "heures, à partir de 18" + NB + "h", "Jusqu'à 12 personnes, ou en privé dès 2"],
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
                  (EN["exp"]["mate"]["gallery"][2][0], "Des mains peignent un motif sur une tasse avec un pinceau fin"),
                  (EN["exp"]["mate"]["gallery"][3][0], "Une calebasse gainée de cuir et un thermos, prêts pour une tournée au soleil")],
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
    "exp_eyebrow": "Les ateliers", "exp_title": "Deux soirées, un même accueil",
    "exp_text": "Trois à quatre heures en petit groupe, tout ce que vous mangez et buvez est compris.",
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
    "lead": "Les deux ont lieu à Caballito, à deux rues du Parque Centenario. Trois à quatre heures, tout ce que vous mangez et buvez est compris, et c'est Daniel qui vous reçoit. Soirées partagées jusqu'à 12 personnes, ou en privé de 2 à 20.",
    "jump": [("empanada", "Empanadas"), ("mate", "Maté")],
    "how": "Le déroulé de la soirée",
    "included": "Ce qui est compris",
    "details": [("Soirées", "Du mardi au dimanche, dès 18" + NB + "h"), ("Durée", "3 à 4" + NB + "heures"), ("Langue", "Anglais ou espagnol")],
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
    "date": "Date souhaitée", "date_hint": "Nous recevons du mardi au dimanche, à partir de 18" + NB + "h.",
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
    "err_monday": "Nous ne recevons pas le lundi. Veuillez choisir un jour du mardi au dimanche.",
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
