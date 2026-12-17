# Felix Experiences, sitio internacional: textos en español rioplatense para las páginas de la ciudad
# (dónde comer, qué abre cada noche, emergencias y salud). Mismos datos que xp_en.py. Revisado en diciembre de 2026.

from il_guide import ICONS, maps

G = {"copy": "Copiar", "copied": "Copiado", "call": "Llamar", "map": "Mapa", "site": "Sitio web", "wa": "WhatsApp", "email_label": "Email"}

HUB = {
  "eyebrow": "Armá tu estadía",
  "title": "Buenos Aires, resuelta",
  "text": "Lo que Daniel sabe de la ciudad, gratis para todos: dónde comer, qué abre cada noche y a quién llamar si algo sale mal.",
  "cards": [
    ("moon", "nights", "Qué abre esta noche", "Boliches, bares, tango y ferias para cada día de la semana, con horarios."),
    ("food", "places", "Dónde comer", "186 restaurantes, cafés y bares por tipo y por barrio, con indicaciones para llegar."),
    ("siren", "sos", "Emergencias y salud", "Números de emergencia, hospitales, una dentista 24/7 y la línea de Daniel, también 24/7."),
  ],
}

PL = {
  "nav": "Dónde comer",
  "title": "Dónde comer en Buenos Aires: 186 restaurantes, cafés y bares · Felix Experiences",
  "description": "186 restaurantes, cafés, bares y lugares kosher en Buenos Aires, por tipo y por barrio, con indicaciones para llegar y reservas a un toque.",
  "eyebrow": "Dónde comer",
  "h1": "Dónde comer en Buenos Aires",
  "lead": "Todos los lugares en un solo sitio: parrillas, pizza, sushi, cafés, bares, kosher y comida de Medio Oriente. Elegí un tipo o un barrio y tocá \u201cCómo llegar\u201d.",
  "stats": ["lugares", "kosher", "Medio Oriente", "barrios"],
  "before_title": "Antes de salir a comer",
  "before": [
    ("moon", "Se cena tarde", "La cena arranca a eso de las 21 o 22 h. Si a las 20 h el restaurante está vacío, es que llegaste temprano, no que sea malo."),
    ("app", "Reservá mesa", "Los fines de semana y en los lugares conocidos, conviene reservar. Muchos restaurantes toman reservas online con sistemas como Meitre, CoverManager o Woki. Tocá \u201cReservar\u201d en la tarjeta."),
    ("clock", "Fijate el horario", "Los horarios cambian y algunos lugares cierran un día por semana. Tocá \u201cCómo llegar\u201d y revisá Google antes de salir."),
    ("cash", "La propina", "Lo habitual en un restaurante es dejar alrededor del 10%, mejor en efectivo. Muchos lugares hacen descuento por pagar en efectivo, así que vale la pena preguntar."),
    ("candles", "Lugares kosher", "La mayoría cierra desde el viernes a la tarde hasta el sábado a la noche, y en las fiestas judías. Planificá con tiempo."),
    ("shield", "Mirá el certificado", "Cada lugar kosher indica quién lo certifica y si es jalav Israel. La kashrut cambia cada tanto, así que revisá siempre el certificado en el local."),
  ],
  "all": "Todos",
  "search": "Buscá por nombre, comida o barrio",
  "hood_all": "Todos los barrios",
  "count": "{n} lugares",
  "none": "No hay lugares que coincidan con tu búsqueda. Probá con otra o preguntale a Daniel por WhatsApp.",
  "nav_btn": "Cómo llegar", "book_btn": "Reservar", "call": "Llamar", "wa": "WhatsApp", "ig": "Instagram",
  "cert": "Kashrut",
  "kosher_note": "La kashrut cambia cada tanto. Revisá el certificado en el local antes de pedir.",
  "israeli_note": "Estos lugares sirven comida israelí y de Medio Oriente, y no son kosher.",
  "credit": "Basado en las guías de Rotem Raz Rostovski, de Los Porteños Israel.",
  "credit_url": "https://losportenosisrael.com/",
  "ask": "¿Una duda sobre algún lugar? Escribile a Daniel",
  "cats": {"kosher": "Kosher", "israeli": "Israelí y Medio Oriente", "local": "Argentina y parrilla", "italian": "Pizza e italiana", "world": "Cocinas del mundo",
           "casual": "Hamburguesas, sándwiches y comida al paso", "cafe": "Cafés, dulces y rotiserías", "bars": "Bares y pubs", "far": "Más lejos"},
  "subs": {"meat": "Carne", "dairy": "Lácteos, cafés, pizza y sushi", "bakery": "Panaderías", "market": "Supermercados y almacenes"},
  "hoods": {"palermo": "Palermo", "once": "Once, Balvanera y Abasto", "centro": "Centro", "belgrano": "Belgrano y Núñez", "villacrespo": "Villa Crespo",
            "madero": "Puerto Madero", "recoleta": "Recoleta", "retiro": "Retiro", "santelmo": "San Telmo", "flores": "Flores", "chacarita": "Chacarita",
            "laboca": "La Boca", "colegiales": "Colegiales", "sancristobal": "San Cristóbal", "devoto": "Villa Devoto", "caballito": "Caballito", "far": "Más lejos"},
  "tags": {"romantic": "Romántico", "luxury": "De categoría", "families": "Ideal para familias", "ayce": "Tenedor libre", "sports": "Partidos en la tele", "veg": "Vegetariano",
           "live": "Música en vivo", "evening": "Solo de noche", "market": "Dentro del mercado", "cash": "Solo efectivo", "book": "Reservá antes", "late": "Abre hasta tarde",
           "closedmon": "Cierra los lunes", "classic": "Un clásico", "empanadas": "Empanadas", "delivery": "Delivery", "cholov": "Jalav Israel", "glatt": "Glatt",
           "taxi": "30 a 60 min en taxi"},
}

NI = {
  "title": "Qué abre cada noche en Buenos Aires · Felix Experiences",
  "description": "Un tablero semanal de boliches, bares, milongas y ferias de Buenos Aires: qué abre cada día, con horarios, direcciones y mapas.",
  "nav": "Vida nocturna",
  "eyebrow": "La noche porteña",
  "h1": "¿Qué abre esta noche?",
  "lead": "Una columna para cada día de la semana: boliches, bares, tango y actividades, con horarios y direcciones, para que sepas exactamente adónde ir cada noche de tu viaje.",
  "checked": "Horarios publicados por cada lugar, revisados en diciembre de 2026. Los boliches cambian sus noches según la temporada, los feriados y los eventos, así que mirá el Instagram del lugar o preguntale a Daniel antes de ir.",
  "start": "Lunes",
  "days": {"mon": "Lun", "tue": "Mar", "wed": "Mié", "thu": "Jue", "fri": "Vie", "sat": "Sáb", "sun": "Dom"},
  "days_long": {"mon": "Lunes", "tue": "Martes", "wed": "Miércoles", "thu": "Jueves", "fri": "Viernes", "sat": "Sábado", "sun": "Domingo"},
  "tonight": "Esta noche",
  "kinds": {"all": "Todo", "club": "Boliches", "bar": "Bares", "tango": "Tango", "day": "Día y tarde"},
  "areas": {"palermo": "Palermo", "costanera": "Costanera", "abasto": "Abasto", "almagro": "Almagro", "centro": "Centro",
            "recoleta": "Recoleta", "retiro": "Retiro", "santelmo": "San Telmo", "villacrespo": "Villa Crespo", "mataderos": "Mataderos"},
  "from": "desde ",
  "daytime": "Durante el día",
  "map": "Mapa",
  "daniel_badge": "Con Daniel",
  "daniel_legend": "Boliches con los que trabaja Daniel: te consigue mesa, entrada y botellas.",
  "count": "{n} lugares",
  "empty": "No hay nada de este tipo este día. Probá con otro filtro.",
  "prev": "Día anterior", "next": "Día siguiente",
  "sunday_note": "El domingo a la noche casi todos los boliches cierran. Es noche de tango, de un buen bar y de descansar.",
  "with_daniel": {
    "eyebrow": "¿No querés organizar nada?",
    "title": "Daniel te arma la noche",
    "text": "Contale a Daniel qué tipo de noche querés y él se encarga: los bares indicados, una mesa en un boliche, entrada rápida y el traslado de ida y vuelta.",
    "wa": "¡Hola Daniel! Queremos salir en Buenos Aires. Somos _ personas, el _.",
    "ask": "Preguntale a Daniel por WhatsApp",
  },
  "tips_title": "Cómo funciona la noche acá",
  "tips": [
    ("clock", "Todo empieza tarde", "Se cena a eso de las 22 h, los bares van hasta la 1:30 y los boliches recién se llenan entre las 2 y las 3, y cierran de día."),
    ("list", "Anotate en lista", "Muchos boliches dan entrada gratis o más barata a los que están en lista hasta cierta hora. Anotate por el Instagram del lugar o a través de Daniel."),
    ("passport", "Documento", "En la puerta piden documento original. Llevá el pasaporte y dejá una copia en el hotel."),
    ("money", "Algo de efectivo", "En algunos lugares la entrada se paga solo en pesos y en efectivo. Tené un poco encima."),
    ("ring", "Código de vestimenta", "En los boliches top no entrás con ojotas, bermudas ni camisetas de fútbol. Camisa oscura, pantalón largo y zapatos cerrados."),
    ("car", "Volvé en app", "A esa hora no hay subte. Pedí un auto por app, como Uber o Cabify, y esperalo adentro."),
  ],
  "links": [("Los consejos de Daniel", "tips", "")],
  "teaser": {"eyebrow": "La noche", "title": "¿Qué abre esta noche?", "text": "Lo mejor de hoy, según el día en Buenos Aires. El tablero completo tiene una columna para cada día de la semana.", "button": "Ver el tablero de la semana"},
}

SOS = {
  "id": "health", "icon": "health", "nav": "Emergencias y salud",
  "page_title": "Emergencias, salud y ayuda 24/7 en Buenos Aires · Felix Experiences",
  "description": "Todos los números de emergencia en un lugar: ambulancia, policía, policía turística, hospitales, una dentista de guardia 24/7, farmacias, tu embajada y Daniel 24/7.",
  "eyebrow": "Emergencias, salud y ayuda",
  "h1": "Si pasa algo, está todo acá",
  "intro": "Ojalá nunca lo necesites. Pero si pasa algo, a la mañana o en plena madrugada, está todo acá. Guardá los números en el celular ahora.",
  "save": "Guardá estos números en el celular ahora",
  "jump": "Ir a",
  "sections": {"call": "Números de emergencia", "daniel": "Daniel 24/7", "police": "Policía y ayuda al turista", "embassy": "Tu embajada", "dental": "Dentista", "medical": "Hospitales y seguro"},
  "sos": [
    ("107", "Ambulancia", "SAME, gratis, las 24 horas en la Ciudad", "107"),
    ("911", "Policía y emergencias", "Desde cualquier teléfono, las 24 horas", "911"),
    ("100", "Bomberos", "Las 24 horas", "100"),
  ],
  "daniel": {
    "tag": "Daniel, 24/7",
    "title": "¿Una situación de vida o muerte? Estoy para vos",
    "text": "Primero llamá al 107 (ambulancia) o al 911. Enseguida después, llamame a mí. Tengo el celular siempre con sonido, 24/7, incluso en plena madrugada, y te voy a ayudar con mucho gusto lo más rápido posible. Tengo contactos fuertes y familia en toda la Argentina.",
    "sign": "Daniel",
    "tile": "Daniel · 24/7 para emergencias graves",
    "call": "Llamar a Daniel",
    "wa": "WhatsApp",
    "number": ("+54 9 11 2581-6767", "+5491125816767"),
  },
  "police_title": "Policía y ayuda al turista",
  "police_text": "Un robo, un pasaporte perdido o un problema con un comercio o un servicio: la Ciudad tiene una comisaría solo para turistas y una defensoría que ayuda gratis.",
  "police": [
    ("Comisaría del Turista", "24/7, también por WhatsApp. También te ayudan si perdés el pasaporte.", "+54 9 11 5050-9260", "+5491150509260", True),
    ("Defensoría del Turista", "Reclamos y ayuda para turistas, sin costo.", "+54 9 11 5026-1318", "+5491150261318", True),
  ],
  "embassy": {
    "title": "Tu embajada en Buenos Aires",
    "text": "Pasaporte perdido, una detención, una internación o cualquier problema serio: la embajada o el consulado de tu país está para ayudar a sus ciudadanos. La Cancillería argentina tiene la lista oficial de todas las embajadas en el país, con direcciones y teléfonos. Buscá la tuya antes de viajar y guardá su número de emergencias.",
    "button": "Buscá tu embajada",
    "url": "https://www.cancilleria.gob.ar/es/guia_representaciones/embajadas",
  },
  "magaly": {
    "tag": "Urgencia dental, 24/7",
    "title": "¿Dolor de muelas? Escribile directo a Magalí",
    "text": "Para cualquier problema o urgencia dental, hablá directamente con la Dra. Magalí Strugo, de la clínica Check Up. Es muy amiga de Daniel, se ocupa de todo lo que tenga que ver con dientes y atiende urgencias 24/7. El botón abre un mensaje listo para mandarle, diciendo que vas de parte de Daniel.",
    "name": "Dra. Magalí Strugo · Check Up",
    "addr": ("Av. Corrientes 2783, piso 12 \"A\", Balvanera", maps("Check-Up Consultorio Av. Corrientes 2783 Buenos Aires")),
    "wa": ("+54 9 11 7236-7366", "+5491172367366"),
    "phone": ("+54 9 11 2009-8655", "+5491120098655"),
    "site": "https://checkup.com.ar/",
    "wa_text": "Hola Magalí, te escribo de parte de Daniel (Felix Experiences). Tengo un problema dental y necesito ayuda.",
    "wa_label": "WhatsApp a Magalí",
    "call_label": "Llamar a la clínica",
    "site_label": "Sitio de Check Up",
  },
  "dental_title": "Dentista de guardia, las 24 horas",
  "dental_more": "Si además necesitás un hospital odontológico público, estos atienden las 24 horas (a los extranjeros les pueden cobrar):",
  "dental": [
    ("Hospital de Odontología Dr. José Dueñas", "Muñiz 15, Almagro", "4983-8983", "+541149838983"),
    ("Hospital de Odontología Dr. Ramón Carrillo", "Sánchez de Bustamante 2529, Recoleta", "4805-5521", "+541148055521"),
    ("Hospital Odontológico de la UBA", "La Facultad de Odontología de la Universidad de Buenos Aires", "", ""),
  ],
  "insurance": {
    "title": "Antes que nada: el seguro de viaje",
    "text": "Desde marzo de 2025, los hospitales públicos de la Ciudad les cobran la atención a los extranjeros que no tienen DNI argentino. Las guardias atienden las 24 horas, pero si necesitás un médico, llamá primero a la línea 24/7 de tu seguro de viaje: te mandan a un hospital o a un médico de su red y te ahorrás una cuenta enorme.",
  },
  "hospitals_title": "Hospitales privados con guardia",
  "hospitals": [
    ("Hospital Alemán", "Hospital privado", "Av. Pueyrredón 1640", "+54 11 4827-7000", "+541148277000"),
    ("Hospital Británico", "Hospital privado", "Perdriel 74", "+54 11 4309-6400", "+541143096400"),
    ("Hospital Italiano", "Hospital privado", "Tte. Gral. Juan D. Perón 4190", "+54 11 4959-0200", "+541149590200"),
    ("Sanatorio Otamendi", "Sanatorio privado", "Azcuénaga 870", "", ""),
  ],
  "pharmacy": {"title": "Una farmacia de noche", "text": "Hay farmacias abiertas las 24 horas. Buscá \u201cfarmacia 24 horas\u201d en tu app de mapas para encontrar la más cercana."},
  "phrases": [],   # Spanish speakers don't need the phrase list
}


# ---- 17 Dec 2026: Where to eat is for everyone on this site: no kosher places, the most recommended restaurants first
PL["title"] = 'Dónde comer en Buenos Aires: 174 restaurantes, cafés y bares recomendados · Felix Experiences'
PL["description"] = '174 restaurantes, cafés y bares de Buenos Aires, desde mesas con estrella Michelin hasta parrillas clásicas, pizza y comida al paso, por tipo y por barrio, con indicaciones a un toque.'
PL["lead"] = 'De las mesas con estrella Michelin a las parrillas, pizzerías, cafés y bares de siempre, de todos los estilos y culturas. Empezá por los más recomendados, elegí un tipo o un barrio y tocá “Cómo llegar”.'
PL["stats"] = ['lugares', 'más recomendados', 'con estrella Michelin', 'barrios']
PL["before"] = [b for b in PL["before"] if b[0] not in ("candles", "shield")] + [('crown', 'Reservá temprano las mejores mesas', 'Los lugares más recomendados, sobre todo los que tienen estrella Michelin, se llenan con semanas de anticipación. Reservá apenas tengas las fechas.'), ('list', 'Qué significan las etiquetas', '“Michelin” y “Bib Gourmand” vienen de la Guía Michelin Buenos Aires 2026; “50 Best” es The 50 Best Restaurants Latin America 2026. Bib Gourmand quiere decir muy buena comida a buen precio.')]
PL["cats"].update({'top': 'Los más recomendados', 'fine': 'Cocina de autor y menús de pasos', 'israeli': 'Medio Oriente y cocina judía'})
PL["tags"].update({'star2': '2 estrellas Michelin', 'star1': '1 estrella Michelin', 'fifty': '50 Best Latinoamérica 2026', 'bib': 'Bib Gourmand Michelin', 'michelin': 'Guía Michelin 2026', 'queue': 'Sin reservas: llegá temprano'})
PL["top_note"] = 'Guía Michelin Buenos Aires 2026 y The 50 Best Restaurants Latin America 2026: primero las estrellas, después los 50 Best, los Bib Gourmand y el resto de la selección Michelin.'
PL["credit"] = 'Fuentes: la Guía Michelin Buenos Aires 2026, The 50 Best Restaurants Latin America 2026 y las guías de Rotem Raz Rostovski (Los Porteños Israel).'
PL["credit_links"] = [('Michelin Guide', 'https://guide.michelin.com/ar/es/ciudad-autonoma-de-buenos-aires/restaurantes'), ('The 50 Best Latin America', 'https://www.the50.com/latinamerica/en/list'), ('losportenosisrael.com', 'https://losportenosisrael.com/')]
HUB["cards"][1] = (HUB["cards"][1][0], HUB["cards"][1][1], HUB["cards"][1][2], '174 restaurantes, cafés y bares, de las estrellas Michelin a las parrillas de siempre, con indicaciones para llegar.')

# Book through Daniel (17 Dec 2026): hero box on Where to eat, and a button on high-end cards
PL.update({
  'dn_title': '¿Necesitás una mesa ya o ayuda para reservar?',
  'dn_text': 'Escribile a Daniel por WhatsApp y él se encarga de la reserva. Para los restaurantes de alta gama, como Don Julio, consultá siempre primero con Daniel.',
  'dn_btn': 'Escribirle a Daniel',
  'dn_msg': '¡Hola Daniel! ¿Me ayudás a reservar un restaurante?',
  'dn_card': 'Reservar con Daniel',
  'dn_card_msg': '¡Hola Daniel! ¿Me ayudás a reservar una mesa en {name}?',
})
