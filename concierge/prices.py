# Prices shown on the site, in US dollars, for two guests. Approved by Daniel on 26 Dec 2026.
# Selling prices only. This repository is public: never write supplier costs or margins here.
# None = "price on request". Change a number here, run build.py, and all six languages follow.
PRICES = {
  "city": [("walk", 160), ("car", 365)],
  "asado": [(None, 235)],
  "workshop": [],
  "wine": [("intown", 145), ("mendoza", None)],
  "delta": [("shared", 520), ("privboat", None)],
  "estancia": [("group", 445), ("private", None)],
  "transfers": [("airport", 95), ("driver", 120)],
}
PLANS = [365, 860, 1370]
NB = "\u00a0"
def money(n, L):
    s = f"{n:,}"
    return {"en": "US$" + s, "es": "US$" + NB + s.replace(",", "."), "pt": "US$" + NB + s.replace(",", "."), "fr": s.replace(",", "\u202f") + NB + "$" + NB + "US", "ru": "$" + s.replace(",", NB), "zh": s + " 美元"}[L]
FROM = {"en": "From {} for two people", "es": "Desde {} para dos personas", "fr": "À partir de {} pour deux personnes", "pt": "A partir de {} para duas pessoas", "ru": "От {} за двоих", "zh": "两人共 {} 起"}
LABEL = {
 "en": {"walk": "On foot", "car": "With car and driver", "intown": "In the city", "mendoza": "Mendoza trip", "shared": "With a shared boat", "privboat": "With a private boat", "group": "With a group", "private": "Just your party", "airport": "Ezeiza airport, one way", "driver": "Driver for 3 hours"},
 "es": {"walk": "A pie", "car": "Con auto y chofer", "intown": "En la ciudad", "mendoza": "Viaje a Mendoza", "shared": "Con lancha compartida", "privboat": "Con lancha privada", "group": "En grupo", "private": "Solo ustedes", "airport": "Aeropuerto de Ezeiza, un tramo", "driver": "Chofer por 3 horas"},
 "fr": {"walk": "À pied", "car": "Avec voiture et chauffeur", "intown": "En ville", "mendoza": "Séjour à Mendoza", "shared": "En bateau partagé", "privboat": "En bateau privé", "group": "En groupe", "private": "Rien que vous", "airport": "Aéroport d’Ezeiza, aller simple", "driver": "Chauffeur pendant 3 heures"},
 "pt": {"walk": "A pé", "car": "Com carro e motorista", "intown": "Na cidade", "mendoza": "Viagem a Mendoza", "shared": "Com barco compartilhado", "privboat": "Com barco privativo", "group": "Em grupo", "private": "Só vocês", "airport": "Aeroporto de Ezeiza, um trecho", "driver": "Motorista por 3 horas"},
 "ru": {"walk": "Пешком", "car": "С машиной и водителем", "intown": "В городе", "mendoza": "Поездка в Мендосу", "shared": "На общей лодке", "privboat": "На частной лодке", "group": "В группе", "private": "Только ваша компания", "airport": "Аэропорт Эсейса, в одну сторону", "driver": "Водитель на 3 часа"},
 "zh": {"walk": "步行", "car": "含车和司机", "intown": "市内品鉴", "mendoza": "门多萨行程", "shared": "拼船", "privboat": "包船", "group": "拼团", "private": "仅您一行人", "airport": "埃塞萨机场单程", "driver": "司机3小时"},
}
NOTE = {
 "en": "Prices are in US dollars and include our planning fee. Travelling alone or in a bigger group? Tell us and we’ll send your price. You approve the final price before you pay.",
 "es": "Los precios están en dólares e incluyen nuestros honorarios. ¿Viajás solo o en un grupo más grande? Contanos y te pasamos tu precio. Aprobás el precio final antes de pagar.",
 "fr": "Les prix sont en dollars américains et comprennent nos honoraires. Vous voyagez seul ou en plus grand groupe" + NB + "? Dites-le-nous et nous vous enverrons votre prix. Vous validez le prix final avant de payer.",
 "pt": "Os preços estão em dólares e incluem nossos honorários. Viaja sozinho ou em um grupo maior? Conte para nós e enviamos o seu preço. Você aprova o preço final antes de pagar.",
 "ru": "Цены указаны в долларах США и включают нашу оплату. Едете один или большой компанией? Напишите нам, и мы пришлём вашу цену. Вы утверждаете окончательную цену до оплаты.",
 "zh": "价格以美元计，已含我们的服务费。独自出行或人数更多？请告诉我们，我们会发给您相应的报价。付款前由您确认最终价格。",
}
