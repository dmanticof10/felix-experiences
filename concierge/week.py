"""What's open each day of the week: outings, restaurants, bars, clubs and tango.
Regular opening hours, checked 26 Dec 2026 (nightlife rows marked K come from ../il_nights_data.py, checked 17 Dec 2026).
"Friday" means Friday night, even when it runs past midnight. Afrika and Tequila: nights confirmed by Daniel on 26 Dec 2026 (Wednesday to Saturday)."""
import il_nights_data, nights_i18n, nights_more
DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
LANGS = ("en", "es", "fr", "pt", "ru", "zh")
def _d(spec):
    """'mon-fri 19:00–00:00; sat,sun 13:00–16:00' -> {day: hours}"""
    out = {}
    for part in spec.split(";"):
        ds, _, h = part.strip().partition(" ")
        for x in ds.split(","):
            a, _, b = x.partition("-")
            i, j = DAYS.index(a), DAYS.index(b or a)
            for k in DAYS[i:j + 1]: out[k] = h
    return out
GUIDED = ("Guided visits", "Visitas guiadas", "Visites guidées", "Visitas guiadas", "Экскурсии", "导览参观")
OUT = [  # name, area, kind in six languages, days
 ("Recoleta Cemetery", "recoleta", ("Historic site, ticket needed", "Sitio histórico, con entrada", "Site historique, billet nécessaire", "Lugar histórico, com ingresso", "Историческое место, нужен билет", "历史景点，需购票"), "mon-sun 09:00–17:00"),
 ("MALBA", "palermo", ("Latin American art", "Arte latinoamericano", "Art latino-américain", "Arte latino-americana", "Искусство Латинской Америки", "拉丁美洲艺术"), "mon,thu-sun 12:00–20:00; wed 11:00–20:00"),
 ("Museo Nacional de Bellas Artes", "recoleta", ("Fine arts museum", "Museo de bellas artes", "Musée des beaux-arts", "Museu de belas-artes", "Музей изящных искусств", "国家美术馆"), "tue-fri 11:00–19:30; sat,sun 10:00–19:30"),
 ("Palacio Barolo", "centro", GUIDED, "mon 10:00–21:00; wed-fri 10:00–20:00; sat 09:00–20:00; sun 14:00–20:00"),
 ("Mercado de San Telmo", "santelmo", ("Food and antiques market", "Mercado de comida y antigüedades", "Marché gourmand et antiquités", "Mercado de comida e antiguidades", "Рынок еды и антиквариата", "美食与古董市场"), "mon-sun 09:00–20:00"),
]
FOOD = [  # name as in the restaurant guide, days
 ("Don Julio", "mon-sun 11:30–16:00, 19:00–01:00"), ("Aramburu", "tue-sat 17:00–23:00"), ("Trescha", "wed-sat 18:30–00:00"), ("Crizia", "mon-sat 19:00–23:00"),
 ("Niño Gordo", "mon-fri 19:00–00:00; sat,sun 13:00–16:00, 19:00–00:00"), ("El Preferido de Palermo", "mon-sun 11:30–16:00, 19:00–01:00"), ("Gran Dabbang", "mon-sat 19:30–00:00"), ("Julia", "mon-sun 19:00–23:00"),
 ("Elena", "mon-sun 12:30–15:30, 19:00–00:00"), ("Garabato Bistro", "tue-fri 20:00–23:30; sat 12:30–15:30, 20:00–23:30; sun 12:30–15:30"), ("Madre Rojas", "mon-thu 19:00–00:00; fri 19:00–00:30; sat,sun 12:00–16:00, 19:00–00:30"),
 ("Happening Costanera", "mon-fri 12:00–01:30; sat,sun 12:00–02:00"), ("Mansión Mihura", "mon-wed,sun 12:00–23:30; thu-sat 12:00–02:00"), ("Asadero", "tue-fri 19:30–23:30; sat 12:00–15:30, 19:30–23:30; sun 12:00–15:30"),
 ("CruzGodoy", "tue-sat 19:30–00:00"), ("La Carnicería", "mon-fri 19:00–00:00; sat,sun 13:00–16:00, 19:00–00:00"), ("La Brigada", "tue-sun 12:00–15:00, 20:00–00:00"), ("Café San Juan", "tue-sun 12:00–16:00, 19:30–00:00"),
 ("Casa Cavia", "mon,sun 10:00–19:00; tue-sat 10:00–00:00"), ("Las Violetas", "mon-sun 06:00–01:00"),
 ("La Mar", "mon-thu 19:00–00:00; fri 19:00–00:30; sat 12:30–00:30; sun 12:30–00:00"), ("Chuchú", "mon-thu,sun 12:00–15:30, 19:00–23:00; fri,sat 12:00–15:30, 19:00–23:30"), ("Bis Bistró", "tue-sat 12:00–15:00, 19:00–23:00; sun 12:00–15:00"),
 ("Siamo nel Forno", "tue-sun 19:00–00:00"), ("Oporto Almacén", "mon-sat 12:00–16:00, 20:00–00:00; sun 12:00–16:00"),
]
MORE = [  # opening hours used by the day planner only (public listings, 26 Dec 2026)
 ("Asian Cantina", "mon-sat 19:00–23:30"), ("Una Canción Coreana", "tue-sun 12:00–23:00"), ("Orno", "mon-thu 19:00–00:00; fri-sun 12:00–16:00, 19:00–00:00"), ("Tandoor", "mon-sun 12:00–15:00, 20:00–22:30"),
 ("Ninina", "mon-fri 08:00–21:00; sat,sun 09:00–21:00"), ("La Biela", "mon-sun 08:00–00:00"), ("Spiagge di Napoli", "mon-sat 12:00–16:00, 20:00–00:00; sun 12:00–16:00"), ("Albamonte", "mon-fri 20:00–00:00; sat,sun 12:00–15:00, 20:00–23:30"),
 ("Las Cuartetas", "mon-fri 11:30–00:00; sat 12:00–02:00; sun 19:00–00:00"), ("Bar Británico", "mon-sun 07:00–03:00"), ("Café Margot", "mon-sun 08:00–02:00"), ("El Imperio de la Pizza", "mon-sun 06:00–00:00"),
 ("Barra Chalaca San Telmo", "mon-fri 19:00–00:00; sat,sun 12:30–00:00"), ("Gordo Vegano", "mon,wed-sun 10:00–23:30"), ("Cang Tin", "mon-sun 12:00–23:30"), ("Güerrín", "mon-sun 11:00–01:00"), ("Café Tortoni", "mon-sun 08:00–21:00"),
 ("Cabaña Las Lilas", "mon-sun 12:00–00:00"), ("El Cuartito", "tue-sun 12:30–00:00"), ("Narda Comedor", "mon-sat 08:30–23:00; sun 08:30–19:00"), ("Corte Comedor", "mon-sun 12:00–16:00, 19:00–23:00"), ("Fervor", "mon-sun 12:00–16:00, 19:30–00:00"),
 ("Cuervo Café", "tue-sun 08:00–20:00"), ("El Federal", "mon-sun 08:00–02:00"), ("Confitería La Ideal", "mon-sun 07:00–00:00"), ("Croque Madame", "mon-sun 10:00–00:00"), ("Grasa", "mon-thu 19:30–00:00; fri-sun 12:00–16:00, 19:30–00:00"),
 ("La Alacena Trattoria", "mon-wed 12:00–16:00, 19:30–23:30; sat,sun 12:00–16:30"), ("El Pobre Luis", "mon-sat 12:00–15:30, 19:30–00:00; sun 12:00–16:00"), ("Reliquia", "tue-sat 20:00–23:30"), ("A Fuego Fuerte", "thu-sat 19:00–00:00"),
]
BARS = [
 ("Tres Monos", "palermo", "mon-wed 18:00–02:00; thu 18:00–03:00; fri,sat 16:00–03:00; sun 16:00–02:00"), ("Victor Audio Bar", "palermo", "mon-thu,sun 20:00–02:00; fri,sat 20:00–03:00"),
 ("CoChinChina", "palermo", "mon-thu 19:00–02:00; fri,sat 19:00–03:00"), ("Florería Atlántico", "retiro", "mon-fri 11:00–02:00; sat,sun 16:00–02:00"),
 ("Presidente", "recoleta", "tue,sun 20:00–02:00; wed 20:00–02:30; thu 20:00–03:00; fri,sat 20:00–03:30"), ("Los Galgos", "centro", "mon-thu 08:30–00:00; fri 08:30–01:00; sat 10:00–01:00; sun 17:00–00:00"),
]
KEEP_OUT = ("santelmo", "recoleta", "bomba", "costalunch")                    # outings from the shared nightlife list
KEEP_BARS = ("victoria", "reydecopas")
KEEP_NIGHT = ("afrika", "tequila", "catedral", "viruta", "severino", "jet", "costa", "caramelo", "cruza", "niceto", "crobar", "bnn", "moscu", "moby", "kika", "bahrein", "amerika")
FIX = {"recoleta": {"sat": "10:00–20:00", "sun": "10:00–20:00"}, "afrika": {d: "00:00" for d in ("wed", "thu", "fri", "sat")}, "tequila": {d: "00:30" for d in ("wed", "thu", "fri", "sat")}, "niceto": {"sat": "00:00"}, "moby": {k: v for k, v in _d("wed,thu 12:00–03:00; fri,sat 12:00–05:00").items()}}  # Club 69 is a Saturday party (Niceto's own agenda)
_V = {v["key"]: v for v in il_nights_data.V}
def _kind(k, i):
    return _V[k]["en"][0] if i == 0 else {**nights_i18n.T.get(k, {}), **nights_more.T.get(k, {})}[LANGS[i]][0]

def rows(lang, day, places):
    """[(group, [(name, area key, kind, hours)])] for one day. `places`: restaurant name -> area key."""
    i = LANGS.index(lang)
    shared = lambda keys: [(_V[k]["name"], _V[k]["area"], _kind(k, i), FIX.get(k, _V[k]["days"])[day]) for k in keys if day in FIX.get(k, _V[k]["days"])]
    out = shared(KEEP_OUT) + [(n, a, kind[i], _d(d)[day]) for n, a, kind, d in OUT if day in _d(d)]
    food = [(n, places[n], "", _d(d)[day]) for n, d in FOOD if day in _d(d)]
    turn = DAYS.index(day) * 3 % max(len(food), 1); food = food[turn:] + food[:turn]          # a different first few each day
    bars = [(n, a, "", _d(d)[day]) for n, a, d in BARS if day in _d(d)] + shared(KEEP_BARS)
    return [("out", out), ("food", food), ("bars", bars), ("night", shared(KEEP_NIGHT))]

CEMETERY = ("Recoleta Cemetery", "Cementerio de la Recoleta", "Cimetière de Recoleta", "Cemitério da Recoleta", "Кладбище Реколета", "雷科莱塔公墓")   # shown in the visitor's language, searched on the map by its English name

T = {
"en": {"nav": "Open today", "title": "What’s open today in Buenos Aires, day by day", "h1": "What’s open today", "lead": "Outings, restaurants, bars and nights out for every day of the week. The page opens on today, by the clock in Buenos Aires.",
 "home_h": "Open today in Buenos Aires", "all": "See the whole week", "today": "Today", "from": "from {h}", "groups": {"out": "Things to do", "food": "Restaurants", "bars": "Bars", "night": "Clubs and tango"},
 "days": ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"), "short": ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"),
 "note": "Regular opening hours, checked on 26 December 2026. They can change without notice, so check before you go or ask us. After midnight still counts as the night before. Clubs decide at the door who comes in.",
 "hol": "Today is a holiday or the day before one. Many places close early or don’t open at all. Message us and we’ll find out what’s open.", "own": "Our own tours, asados and workshops run on the dates you choose.", "own_b": "See our experiences", "ask": "Ask us about tonight", "msg": "Hi Daniel! What do you suggest for today in Buenos Aires?", "none": "Nothing listed for this day."},
"es": {"nav": "Abierto hoy", "title": "Qué está abierto hoy en Buenos Aires, día por día", "h1": "Qué está abierto hoy", "lead": "Paseos, restaurantes, bares y salidas para cada día de la semana. La página se abre en el día de hoy, con la hora de Buenos Aires.",
 "home_h": "Abierto hoy en Buenos Aires", "all": "Ver toda la semana", "today": "Hoy", "from": "desde las {h}", "groups": {"out": "Para hacer", "food": "Restaurantes", "bars": "Bares", "night": "Boliches y tango"},
 "days": ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"), "short": ("Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"),
 "note": "Horarios habituales, revisados el 26 de diciembre de 2026. Pueden cambiar sin aviso, así que confirmá antes de ir o preguntanos. Después de medianoche sigue contando como la noche anterior. En los boliches, la puerta decide quién entra.",
 "hol": "Hoy es feriado o víspera de feriado. Muchos lugares cierran temprano o directamente no abren. Escribinos y averiguamos qué está abierto.", "own": "Nuestros tours, asados y talleres se hacen en las fechas que elijas.", "own_b": "Ver nuestras experiencias", "ask": "Preguntanos por esta noche", "msg": "¡Hola Daniel! ¿Qué me recomendás para hoy en Buenos Aires?", "none": "No hay nada cargado para este día."},
"fr": {"nav": "Aujourd’hui", "title": "Ce qui est ouvert aujourd’hui à Buenos Aires, jour par jour", "h1": "Ouvert aujourd’hui", "lead": "Sorties, restaurants, bars et soirées pour chaque jour de la semaine. La page s’ouvre sur aujourd’hui, à l’heure de Buenos Aires.",
 "home_h": "Ouvert aujourd’hui à Buenos Aires", "all": "Voir toute la semaine", "today": "Aujourd’hui", "from": "dès {h}", "groups": {"out": "À faire", "food": "Restaurants", "bars": "Bars", "night": "Clubs et tango"},
 "days": ("Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"), "short": ("Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"),
 "note": "Horaires habituels, vérifiés le 26 décembre 2026. Ils peuvent changer sans préavis : vérifiez avant de partir ou demandez-nous. Après minuit, on compte encore la soirée de la veille. Dans les clubs, c’est l’entrée qui décide.",
 "hol": "Aujourd’hui est un jour férié ou une veille de fête. Beaucoup d’adresses ferment plus tôt ou n’ouvrent pas. Écrivez-nous et nous vérifierons ce qui est ouvert.", "own": "Nos visites, asados et ateliers ont lieu aux dates de votre choix.", "own_b": "Voir nos expériences", "ask": "Demandez-nous pour ce soir", "msg": "Bonjour Daniel ! Que conseillez-vous aujourd’hui à Buenos Aires ?", "none": "Rien d’indiqué pour ce jour."},
"pt": {"nav": "Aberto hoje", "title": "O que está aberto hoje em Buenos Aires, dia a dia", "h1": "O que está aberto hoje", "lead": "Passeios, restaurantes, bares e noites para cada dia da semana. A página abre no dia de hoje, no horário de Buenos Aires.",
 "home_h": "Aberto hoje em Buenos Aires", "all": "Ver a semana inteira", "today": "Hoje", "from": "a partir das {h}", "groups": {"out": "O que fazer", "food": "Restaurantes", "bars": "Bares", "night": "Baladas e tango"},
 "days": ("Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"), "short": ("Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"),
 "note": "Horários habituais, verificados em 26 de dezembro de 2026. Podem mudar sem aviso, então confira antes de ir ou pergunte para nós. Depois da meia-noite ainda conta como a noite anterior. Nas baladas, a entrada é decidida na porta.",
 "hol": "Hoje é feriado ou véspera de feriado. Muitos lugares fecham mais cedo ou nem abrem. Escreva para nós e descobrimos o que está aberto.", "own": "Nossos tours, asados e oficinas acontecem nas datas que você escolher.", "own_b": "Ver nossas experiências", "ask": "Pergunte sobre esta noite", "msg": "Oi, Daniel! O que você sugere para hoje em Buenos Aires?", "none": "Nada listado para este dia."},
"ru": {"nav": "Сегодня", "title": "Что открыто сегодня в Буэнос-Айресе, по дням недели", "h1": "Что открыто сегодня", "lead": "Прогулки, рестораны, бары и вечера на каждый день недели. Страница открывается на сегодняшнем дне по времени Буэнос-Айреса.",
 "home_h": "Сегодня открыто в Буэнос-Айресе", "all": "Вся неделя", "today": "Сегодня", "from": "с {h}", "groups": {"out": "Чем заняться", "food": "Рестораны", "bars": "Бары", "night": "Клубы и танго"},
 "days": ("Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"), "short": ("Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"),
 "note": "Обычные часы работы, проверены 26 декабря 2026 года. Они могут измениться без предупреждения: уточните перед выходом или спросите нас. Время после полуночи относится к предыдущему вечеру. В клубах решение о входе принимают на месте.",
 "hol": "Сегодня праздник или канун праздника. Многие места закрываются раньше или не открываются совсем. Напишите нам, и мы узнаем, что работает.", "own": "Наши туры, асадо и мастер-классы проходят в удобные вам даты.", "own_b": "Наши программы", "ask": "Спросить про сегодняшний вечер", "msg": "Здравствуйте, Даниэль! Что вы посоветуете сегодня в Буэнос-Айресе?", "none": "На этот день ничего не указано."},
"zh": {"nav": "今日营业", "title": "布宜诺斯艾利斯今天哪里营业：一周逐日指南", "h1": "今天哪里营业", "lead": "一周七天的游玩、餐厅、酒吧和夜生活。页面按布宜诺斯艾利斯时间自动显示今天。",
 "home_h": "布宜诺斯艾利斯今日营业", "all": "查看整周", "today": "今天", "from": "{h} 起", "groups": {"out": "游玩", "food": "餐厅", "bars": "酒吧", "night": "夜店与探戈"},
 "days": ("星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"), "short": ("周一", "周二", "周三", "周四", "周五", "周六", "周日"),
 "note": "以上为常规营业时间，核对于 2026 年 12 月 26 日，可能临时变动，出发前请确认或向我们咨询。午夜之后仍算前一晚。夜店能否入场由门口决定。",
 "hol": "今天是节日或节日前一天，许多地方会提早关门或不营业。请联系我们，我们帮您确认哪里开门。", "own": "我们的导览、烤肉和工作坊按您选择的日期安排。", "own_b": "查看我们的体验", "ask": "咨询今晚去哪里", "msg": "Daniel，您好！今天在布宜诺斯艾利斯您有什么推荐？", "none": "这一天暂无内容。"},
}
