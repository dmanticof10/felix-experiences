# Felix Experiences, site internacional: textos em português do Brasil para as páginas da cidade
# (onde comer, o que abre cada noite, emergência e saúde). Mesmos dados de xp_en.py. Revisado em dezembro de 2026.

from il_guide import ICONS, maps

G = {"copy": "Copiar", "copied": "Copiado", "call": "Ligar", "map": "Mapa", "site": "Site", "wa": "WhatsApp", "email_label": "E-mail"}

HUB = {
  "eyebrow": "Planeje sua estadia",
  "title": "Buenos Aires sem complicação",
  "text": "O que o Daniel sabe da cidade, grátis para todo mundo: onde comer, o que abre cada noite e para quem ligar se algo der errado.",
  "cards": [
    ("moon", "nights", "O que abre hoje à noite", "Baladas, bares, tango e feiras para cada dia da semana, com horários."),
    ("food", "places", "Onde comer", "186 restaurantes, cafés e bares por tipo e por bairro, com rota em um toque."),
    ("siren", "sos", "Emergência e saúde", "Números de emergência, hospitais, uma dentista 24 horas e o telefone do Daniel, também 24 horas."),
  ],
}

PL = {
  "nav": "Onde comer",
  "title": "Onde comer em Buenos Aires: 186 restaurantes, cafés e bares · Felix Experiences",
  "description": "186 restaurantes, cafés, bares e lugares kosher em Buenos Aires, por tipo e por bairro, com rota e reserva em um toque.",
  "eyebrow": "Onde comer",
  "h1": "Onde comer em Buenos Aires",
  "lead": "Todos os lugares num só lugar: parrillas, pizza, sushi, cafés, bares, kosher e comida do Oriente Médio. Escolha um tipo ou um bairro e toque em \u201cComo chegar\u201d.",
  "stats": ["lugares", "kosher", "Oriente Médio", "bairros"],
  "before_title": "Antes de sair para comer",
  "before": [
    ("moon", "Aqui se janta tarde", "O jantar começa por volta das 21h ou 22h. Se às 20h o restaurante está vazio, é porque você chegou cedo, não porque é ruim."),
    ("app", "Reserve uma mesa", "Nos fins de semana e nos lugares conhecidos, vale reservar. Muitos restaurantes aceitam reservas online por sistemas como Meitre, CoverManager ou Woki. Toque em \u201cReservar\u201d no card."),
    ("clock", "Confira o horário", "Os horários mudam, e alguns lugares fecham um dia por semana. Toque em \u201cComo chegar\u201d e confira no Google antes de sair."),
    ("cash", "A gorjeta", "Em restaurante, o normal é deixar uns 10%, de preferência em dinheiro. Muitos lugares dão desconto para pagamento em dinheiro, então vale perguntar."),
    ("candles", "Lugares kosher", "A maioria fecha de sexta à tarde até sábado à noite, e nos feriados judaicos. Planeje com antecedência."),
    ("shield", "Confira o certificado", "Cada lugar kosher mostra quem o certifica e se é chalav Israel. A kashrut muda de vez em quando, então sempre confira o certificado no local."),
  ],
  "all": "Todos",
  "search": "Busque por nome, comida ou bairro",
  "hood_all": "Todos os bairros",
  "count": "{n} lugares",
  "none": "Nenhum lugar corresponde à sua busca. Tente outra, ou pergunte ao Daniel pelo WhatsApp.",
  "nav_btn": "Como chegar", "book_btn": "Reservar", "call": "Ligar", "wa": "WhatsApp", "ig": "Instagram",
  "cert": "Kashrut",
  "kosher_note": "A kashrut muda de vez em quando. Confira o certificado no local antes de pedir.",
  "israeli_note": "Estes lugares servem comida israelense e do Oriente Médio, e não são kosher.",
  "credit": "Baseado nos guias de Rotem Raz Rostovski, do Los Porteños Israel.",
  "credit_url": "https://losportenosisrael.com/",
  "ask": "Dúvida sobre algum lugar? Fale com o Daniel",
  "cats": {"kosher": "Kosher", "israeli": "Israelense e Oriente Médio", "local": "Argentina e parrilla", "italian": "Pizza e italiana", "world": "Cozinhas do mundo",
           "casual": "Hambúrgueres, sanduíches e comida de rua", "cafe": "Cafés, doces e delis", "bars": "Bares e pubs", "far": "Mais longe"},
  "subs": {"meat": "Carne", "dairy": "Laticínios, cafés, pizza e sushi", "bakery": "Padarias", "market": "Supermercados e mercearias"},
  "hoods": {"palermo": "Palermo", "once": "Once, Balvanera e Abasto", "centro": "Centro", "belgrano": "Belgrano e Núñez", "villacrespo": "Villa Crespo",
            "madero": "Puerto Madero", "recoleta": "Recoleta", "retiro": "Retiro", "santelmo": "San Telmo", "flores": "Flores", "chacarita": "Chacarita",
            "laboca": "La Boca", "colegiales": "Colegiales", "sancristobal": "San Cristóbal", "devoto": "Villa Devoto", "caballito": "Caballito", "far": "Mais longe"},
  "tags": {"romantic": "Romântico", "luxury": "Sofisticado", "families": "Bom para famílias", "ayce": "À vontade", "sports": "Jogos na TV", "veg": "Vegetariano",
           "live": "Música ao vivo", "evening": "Só à noite", "market": "Dentro do mercado", "cash": "Só dinheiro", "book": "Reserve antes", "late": "Aberto até tarde",
           "closedmon": "Fecha às segundas", "classic": "Um clássico", "empanadas": "Empanadas", "delivery": "Delivery", "cholov": "Chalav Israel", "glatt": "Glatt",
           "taxi": "30 a 60 min de táxi"},
}

NI = {
  "title": "O que abre cada noite em Buenos Aires · Felix Experiences",
  "description": "Um quadro semanal de baladas, bares, milongas e feiras de Buenos Aires: o que abre cada dia, com horários, endereços e mapas.",
  "nav": "Vida noturna",
  "eyebrow": "A noite de Buenos Aires",
  "h1": "O que abre hoje à noite?",
  "lead": "Uma coluna para cada dia da semana: baladas, bares, tango e programas, com horários e endereços, para você saber exatamente aonde ir em cada noite da viagem.",
  "checked": "Horários divulgados por cada lugar, conferidos em dezembro de 2026. As baladas mudam as noites conforme a temporada, os feriados e os eventos, então confira o Instagram do lugar ou pergunte ao Daniel antes de ir.",
  "start": "Segunda",
  "days": {"mon": "Seg", "tue": "Ter", "wed": "Qua", "thu": "Qui", "fri": "Sex", "sat": "Sáb", "sun": "Dom"},
  "days_long": {"mon": "Segunda", "tue": "Terça", "wed": "Quarta", "thu": "Quinta", "fri": "Sexta", "sat": "Sábado", "sun": "Domingo"},
  "tonight": "Hoje à noite",
  "kinds": {"all": "Tudo", "club": "Baladas", "bar": "Bares", "tango": "Tango", "day": "Dia e fim de tarde"},
  "areas": {"palermo": "Palermo", "costanera": "Costanera", "abasto": "Abasto", "almagro": "Almagro", "centro": "Centro",
            "recoleta": "Recoleta", "retiro": "Retiro", "santelmo": "San Telmo", "villacrespo": "Villa Crespo", "mataderos": "Mataderos"},
  "from": "a partir das ",
  "daytime": "Durante o dia",
  "map": "Mapa",
  "daniel_badge": "Com o Daniel",
  "daniel_legend": "Baladas com que o Daniel trabalha: ele consegue mesa, entrada e garrafas.",
  "count": "{n} lugares",
  "empty": "Nada desse tipo neste dia. Tente outro filtro.",
  "prev": "Dia anterior", "next": "Próximo dia",
  "sunday_note": "No domingo à noite, a maioria das baladas fecha. É noite de tango, de um bom bar e de descanso.",
  "with_daniel": {
    "eyebrow": "Não quer planejar nada?",
    "title": "O Daniel organiza a sua noite",
    "text": "Conte ao Daniel que tipo de noite você quer, e ele cuida de tudo: os bares certos, uma mesa na balada, entrada rápida e o transporte de ida e volta.",
    "wa": "Oi, Daniel! Queremos sair em Buenos Aires. Somos _ pessoas, no dia _.",
    "ask": "Pergunte ao Daniel no WhatsApp",
  },
  "tips_title": "Como funciona a noite aqui",
  "tips": [
    ("clock", "Tudo começa tarde", "O jantar é por volta das 22h, os bares vão até 1h30, e as baladas só enchem entre 2h e 3h e fecham de manhã."),
    ("list", "Entre na lista", "Muitas baladas dão entrada grátis ou mais barata para quem está na lista até certo horário. Coloque seu nome pelo Instagram do lugar ou pelo Daniel."),
    ("passport", "Documento", "Na porta pedem documento original. Leve o passaporte e deixe uma cópia no hotel."),
    ("money", "Um pouco de dinheiro", "Em alguns lugares a entrada só é paga em pesos e em dinheiro. Tenha um pouco com você."),
    ("ring", "Dress code", "Nas baladas mais sofisticadas, não entra quem estiver de chinelo, bermuda ou camisa de time. Camisa escura, calça comprida e sapato fechado."),
    ("car", "Volte de aplicativo", "O metrô não funciona nesse horário. Peça um carro por aplicativo, como Uber ou Cabify, e espere do lado de dentro."),
  ],
  "links": [("As dicas do Daniel", "tips", "")],
  "teaser": {"eyebrow": "Vida noturna", "title": "O que abre hoje à noite?", "text": "Os destaques de hoje, conforme o dia em Buenos Aires. O quadro completo tem uma coluna para cada dia da semana.", "button": "Ver o quadro da semana"},
}

SOS = {
  "id": "health", "icon": "health", "nav": "Emergência e saúde",
  "page_title": "Emergência, saúde e ajuda 24 horas em Buenos Aires · Felix Experiences",
  "description": "Todos os números de emergência num só lugar: ambulância, polícia, polícia turística, hospitais, uma dentista de plantão 24 horas, farmácias, sua embaixada e o Daniel 24 horas.",
  "eyebrow": "Emergência, saúde e ajuda",
  "h1": "Se algo acontecer, está tudo aqui",
  "intro": "Tomara que você nunca precise. Mas se algo acontecer, de dia ou no meio da madrugada, está tudo aqui. Salve os números no celular agora.",
  "save": "Salve estes números no celular agora",
  "jump": "Ir para",
  "sections": {"call": "Números de emergência", "daniel": "Daniel 24 horas", "police": "Polícia e ajuda ao turista", "embassy": "Sua embaixada", "dental": "Dentista", "medical": "Hospitais e seguro", "spanish": "Espanhol no pronto-socorro"},
  "sos": [
    ("107", "Ambulância", "SAME, grátis, 24 horas na cidade", "107"),
    ("911", "Polícia e emergências", "De qualquer telefone, 24 horas", "911"),
    ("100", "Bombeiros", "24 horas", "100"),
  ],
  "daniel": {
    "tag": "Daniel, 24 horas",
    "title": "Uma situação de risco de vida? Estou aqui por você",
    "text": "Primeiro ligue para o 107 (ambulância) ou para o 911. Logo depois, ligue para mim. Meu celular fica sempre com som, 24 horas por dia, até no meio da madrugada, e vou ajudar com o maior prazer o mais rápido possível. Tenho contatos fortes e família em toda a Argentina.",
    "sign": "Daniel",
    "tile": "Daniel · 24 horas para emergências graves",
    "call": "Ligar para o Daniel",
    "wa": "WhatsApp",
    "number": ("+54 9 11 2581-6767", "+5491125816767"),
  },
  "police_title": "Polícia e ajuda ao turista",
  "police_text": "Um furto, um passaporte perdido ou um problema com uma loja ou serviço: a cidade tem uma delegacia só para turistas e uma defensoria que ajuda de graça.",
  "police": [
    ("Delegacia do Turista (Comisaría del Turista)", "24 horas, também pelo WhatsApp. Também ajudam se você perder o passaporte.", "+54 9 11 5050-9260", "+5491150509260", True),
    ("Defensoria do Turista (Defensoría del Turista)", "Reclamações e ajuda para turistas, sem custo.", "+54 9 11 5026-1318", "+5491150261318", True),
  ],
  "embassy": {
    "title": "Sua embaixada em Buenos Aires",
    "text": "Passaporte perdido, uma detenção, uma internação ou qualquer problema sério: a embaixada ou o consulado do seu país existe para ajudar os seus cidadãos. O Ministério das Relações Exteriores da Argentina mantém a lista oficial de todas as embaixadas no país, com endereços e telefones. Encontre a sua antes de viajar e salve o número de emergência.",
    "button": "Encontre sua embaixada",
    "url": "https://www.cancilleria.gob.ar/es/guia_representaciones/embajadas",
  },
  "magaly": {
    "tag": "Emergência dentária, 24 horas",
    "title": "Dor de dente? Fale direto com a Magalí",
    "text": "Para qualquer problema ou emergência dentária, fale diretamente com a Dra. Magalí Strugo, da clínica Check Up. Ela é muito amiga do Daniel, cuida de tudo o que envolve dentes e atende emergências 24 horas. O botão abre uma mensagem pronta para ela, em espanhol, dizendo que você vai da parte do Daniel.",
    "name": "Dra. Magalí Strugo · Check Up",
    "addr": ("Av. Corrientes 2783, 12º andar \"A\", Balvanera", maps("Check-Up Consultorio Av. Corrientes 2783 Buenos Aires")),
    "wa": ("+54 9 11 7236-7366", "+5491172367366"),
    "phone": ("+54 9 11 2009-8655", "+5491120098655"),
    "site": "https://checkup.com.ar/",
    "wa_text": "Hola Magalí, te escribo de parte de Daniel (Felix Experiences). Tengo un problema dental y necesito ayuda.",
    "wa_label": "WhatsApp da Magalí",
    "call_label": "Ligar para a clínica",
    "site_label": "Site da Check Up",
  },
  "dental_title": "Dentista de plantão, 24 horas",
  "dental_more": "Se você também precisar de um hospital odontológico público, estes atendem 24 horas (estrangeiros podem ter que pagar):",
  "dental": [
    ("Hospital de Odontología Dr. José Dueñas", "Muñiz 15, Almagro", "4983-8983", "+541149838983"),
    ("Hospital de Odontología Dr. Ramón Carrillo", "Sánchez de Bustamante 2529, Recoleta", "4805-5521", "+541148055521"),
    ("Hospital Odontológico de la UBA", "A faculdade de odontologia da Universidade de Buenos Aires", "", ""),
  ],
  "insurance": {
    "title": "Antes de tudo: o seguro-viagem",
    "text": "Desde março de 2025, os hospitais públicos da cidade cobram o atendimento de estrangeiros que não têm documento argentino (DNI). Os prontos-socorros atendem 24 horas, mas se você precisar de um médico, ligue primeiro para a central 24 horas do seu seguro-viagem: eles indicam um hospital ou médico da rede deles e você evita uma conta enorme.",
  },
  "hospitals_title": "Hospitais particulares com pronto-socorro (Guardia)",
  "hospitals": [
    ("Hospital Alemán", "O hospital alemão", "Av. Pueyrredón 1640", "+54 11 4827-7000", "+541148277000"),
    ("Hospital Británico", "O hospital britânico", "Perdriel 74", "+54 11 4309-6400", "+541143096400"),
    ("Hospital Italiano", "O hospital italiano", "Tte. Gral. Juan D. Perón 4190", "+54 11 4959-0200", "+541149590200"),
    ("Sanatorio Otamendi", "Clínica Otamendi", "Azcuénaga 870", "", ""),
  ],
  "pharmacy": {"title": "Uma farmácia à noite", "text": "Algumas farmácias abrem 24 horas. Busque \u201cfarmacia 24 horas\u201d no seu aplicativo de mapas para achar a mais próxima."},
  "phrases_title": "Espanhol no pronto-socorro",
  "phrases": [
    ("Necesito un médico", "ne-sse-SSI-to un MÉ-di-ko", "Preciso de um médico"),
    ("Es una emergencia", "és U-na e-mer-RRÊN-sia", "É uma emergência"),
    ("Me duele acá", "me DUE-le a-KÁ", "Dói aqui"),
    ("Tengo seguro de viaje", "TÊN-go se-GU-ro de BIA-rre", "Tenho seguro-viagem"),
    ("¿Dónde está la guardia?", "DÔN-de es-TÁ la GUAR-dia", "Onde fica o pronto-socorro?"),
  ],
}


# ---- 17 Dec 2026: Where to eat is for everyone on this site: no kosher places, the most recommended restaurants first
PL["title"] = 'Onde comer em Buenos Aires: 174 restaurantes, cafés e bares recomendados · Felix Experiences'
PL["description"] = '174 restaurantes, cafés e bares em Buenos Aires, de mesas com estrela Michelin a parrillas clássicas, pizza e comida de rua, por tipo e por bairro, com rota em um toque.'
PL["lead"] = 'Das mesas com estrela Michelin às parrillas, pizzarias, cafés e bares tradicionais, de todos os estilos e culturas. Comece pelos mais recomendados, escolha um tipo ou um bairro e toque em “Como chegar”.'
PL["stats"] = ['lugares', 'mais recomendados', 'com estrela Michelin', 'bairros']
PL["before"] = [b for b in PL["before"] if b[0] not in ("candles", "shield")] + [('crown', 'Reserve cedo as melhores mesas', 'Os lugares mais recomendados, principalmente os com estrela Michelin, lotam com semanas de antecedência. Reserve assim que tiver as datas.'), ('list', 'O que significam as etiquetas', '“Michelin” e “Bib Gourmand” vêm do Guia Michelin Buenos Aires 2026; “50 Best” é o The 50 Best Restaurants Latin America 2026. Bib Gourmand quer dizer comida muito boa a preço justo.')]
PL["cats"].update({'top': 'Os mais recomendados', 'fine': 'Cozinha autoral e menus-degustação', 'israeli': 'Oriente Médio e cozinha judaica'})
PL["tags"].update({'star2': '2 estrelas Michelin', 'star1': '1 estrela Michelin', 'fifty': '50 Best América Latina 2026', 'bib': 'Bib Gourmand Michelin', 'michelin': 'Guia Michelin 2026', 'queue': 'Sem reservas: chegue cedo'})
PL["top_note"] = 'Guia Michelin Buenos Aires 2026 e The 50 Best Restaurants Latin America 2026: primeiro as estrelas, depois os 50 Best, os Bib Gourmand e o resto da seleção Michelin.'
PL["credit"] = 'Fontes: o Guia Michelin Buenos Aires 2026, o The 50 Best Restaurants Latin America 2026 e os guias de Rotem Raz Rostovski (Los Porteños Israel).'
PL["credit_links"] = [('Michelin Guide', 'https://guide.michelin.com/ar/es/ciudad-autonoma-de-buenos-aires/restaurantes'), ('The 50 Best Latin America', 'https://www.the50.com/latinamerica/en/list'), ('losportenosisrael.com', 'https://losportenosisrael.com/')]
HUB["cards"][1] = (HUB["cards"][1][0], HUB["cards"][1][1], HUB["cards"][1][2], '174 restaurantes, cafés e bares, das estrelas Michelin às parrillas clássicas, com rota em um toque.')

# Book through Daniel (17 Dec 2026): hero box on Where to eat, and a button on high-end cards
PL.update({
  'dn_title': 'Precisa de uma mesa rápido ou de ajuda para reservar?',
  'dn_text': 'Fale com o Daniel no WhatsApp e ele cuida da reserva para você. Nos restaurantes mais sofisticados, como o Don Julio, fale sempre primeiro com o Daniel.',
  'dn_btn': 'Falar com o Daniel',
  'dn_msg': 'Oi, Daniel! Pode me ajudar a reservar um restaurante?',
  'dn_card': 'Reservar com o Daniel',
  'dn_card_msg': 'Oi, Daniel! Pode me ajudar a reservar uma mesa no {name}?',
})
