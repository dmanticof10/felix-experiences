# Felix Experiences 国际网站：城市页面的简体中文文本
# （去哪吃、每晚哪里开门、紧急情况与医疗）。数据与 xp_en.py 相同，2026 年 12 月核对。

from il_guide import ICONS, maps

G = {"copy": "复制", "copied": "已复制", "call": "拨打", "map": "地图", "site": "网站", "wa": "WhatsApp", "email_label": "电子邮箱"}

HUB = {
  "eyebrow": "规划你的行程",
  "title": "布宜诺斯艾利斯，一站搞定",
  "text": "Daniel 对这座城市的了解，免费分享给所有人：去哪吃饭、每晚哪里开门，以及遇到问题时该打给谁。",
  "cards": [
    ("moon", "nights", "今晚哪里开门", "一周七天的夜店、酒吧、探戈和市集，附营业时间。"),
    ("food", "places", "去哪吃", "186 家餐厅、咖啡馆和酒吧，按类型和街区分类，一键导航。"),
    ("siren", "sos", "紧急情况与医疗", "急救电话、医院、24 小时牙医，以及 Daniel 的 24 小时电话。"),
  ],
}

PL = {
  "nav": "去哪吃",
  "title": "布宜诺斯艾利斯去哪吃：186 家餐厅、咖啡馆和酒吧 · Felix Experiences",
  "description": "布宜诺斯艾利斯 186 家餐厅、咖啡馆、酒吧和犹太洁食餐厅，按类型和街区分类，一键导航和预订。",
  "eyebrow": "去哪吃",
  "h1": "布宜诺斯艾利斯去哪吃",
  "lead": "所有好去处都在这里：烤肉（parrilla）、披萨、寿司、咖啡馆、酒吧、犹太洁食和中东菜。选择类型或街区，点“导航”即可前往。",
  "stats": ["家店", "家洁食店", "家中东餐厅", "个街区"],
  "before_title": "出门吃饭前须知",
  "before": [
    ("moon", "晚餐很晚", "晚餐通常 21 点或 22 点才开始。如果 20 点餐厅还空着，说明你来早了，而不是餐厅不好。"),
    ("app", "提前订位", "周末和热门餐厅最好提前订位。很多餐厅通过 Meitre、CoverManager 或 Woki 等系统在线订位。点卡片上的“预订”即可。"),
    ("clock", "确认营业时间", "营业时间会变，有些店每周休息一天。出门前点“导航”，在 Google 上确认一下。"),
    ("cash", "小费", "在餐厅一般留 10% 左右的小费，最好给现金。很多店现金付款有折扣，值得问一问。"),
    ("candles", "犹太洁食餐厅", "大多数从周五下午到周六晚上以及犹太节日期间不营业。请提前安排。"),
    ("shield", "查看认证", "每家洁食店都会标明认证机构，以及是否为 Chalav Yisrael（乳制品认证）。认证时有变化，请务必在店内查看证书。"),
  ],
  "all": "全部",
  "search": "按店名、菜品或街区搜索",
  "hood_all": "所有街区",
  "count": "共 {n} 家",
  "none": "没有符合搜索条件的店。换个关键词试试，或在 WhatsApp 上问问 Daniel。",
  "nav_btn": "导航", "book_btn": "预订", "call": "拨打", "wa": "WhatsApp", "ig": "Instagram",
  "cert": "洁食认证",
  "kosher_note": "洁食认证时有变化。点餐前请在店内查看证书。",
  "israeli_note": "这些餐厅供应以色列和中东菜，但不是洁食餐厅。",
  "credit": "根据 Los Porteños Israel 的 Rotem Raz Rostovski 整理的指南。",
  "credit_url": "https://losportenosisrael.com/",
  "ask": "对某家店有疑问？问问 Daniel",
  "cats": {"kosher": "犹太洁食", "israeli": "以色列与中东菜", "local": "阿根廷菜与烤肉", "italian": "披萨与意大利菜", "world": "世界美食",
           "casual": "汉堡、三明治与街头小吃", "cafe": "咖啡馆、甜点与熟食", "bars": "酒吧与小酒馆", "far": "市区以外"},
  "subs": {"meat": "肉类", "dairy": "乳制品、咖啡馆、披萨与寿司", "bakery": "面包店", "market": "超市与杂货店"},
  "hoods": {"palermo": "巴勒莫 Palermo", "once": "翁塞、巴尔瓦内拉与阿巴斯托", "centro": "市中心", "belgrano": "贝尔格拉诺与努涅斯", "villacrespo": "比利亚克雷斯波",
            "madero": "马德罗港", "recoleta": "雷科莱塔 Recoleta", "retiro": "雷蒂罗", "santelmo": "圣特尔莫 San Telmo", "flores": "弗洛雷斯", "chacarita": "查卡里塔",
            "laboca": "博卡 La Boca", "colegiales": "科莱希亚莱斯", "sancristobal": "圣克里斯托瓦尔", "devoto": "比利亚德沃托", "caballito": "卡巴利托", "far": "市区以外"},
  "tags": {"romantic": "浪漫", "luxury": "高档", "families": "适合家庭", "ayce": "自助畅吃", "sports": "可看球赛", "veg": "素食",
           "live": "现场音乐", "evening": "仅晚上营业", "market": "市场内", "cash": "仅收现金", "book": "需提前预订", "late": "营业到很晚",
           "closedmon": "周一休息", "classic": "经典老店", "empanadas": "恩潘纳达", "delivery": "可外送", "cholov": "Chalav Yisrael", "glatt": "Glatt",
           "taxi": "打车 30 至 60 分钟"},
}

NI = {
  "title": "布宜诺斯艾利斯每晚哪里开门 · Felix Experiences",
  "description": "布宜诺斯艾利斯夜店、酒吧、探戈舞厅和市集的每周一览表：每天哪里开门，附营业时间、地址和地图。",
  "nav": "夜生活",
  "eyebrow": "布宜诺斯艾利斯的夜晚",
  "h1": "今晚哪里开门？",
  "lead": "一周每天一栏：夜店、酒吧、探戈和活动，附营业时间和地址，让你在旅途的每个晚上都清楚该去哪里。",
  "checked": "营业时间以各场所公布的为准，2026 年 12 月核对。夜店会因季节、节假日和活动调整营业日，出发前请查看场所的 Instagram 或问问 Daniel。",
  "start": "周一",
  "days": {"mon": "周一", "tue": "周二", "wed": "周三", "thu": "周四", "fri": "周五", "sat": "周六", "sun": "周日"},
  "days_long": {"mon": "星期一", "tue": "星期二", "wed": "星期三", "thu": "星期四", "fri": "星期五", "sat": "星期六", "sun": "星期日"},
  "tonight": "今晚",
  "kinds": {"all": "全部", "club": "夜店", "bar": "酒吧", "tango": "探戈", "day": "白天与傍晚"},
  "areas": {"palermo": "巴勒莫", "costanera": "滨河区 Costanera", "abasto": "阿巴斯托", "almagro": "阿尔马格罗", "centro": "市中心",
            "recoleta": "雷科莱塔", "retiro": "雷蒂罗", "santelmo": "圣特尔莫", "villacrespo": "比利亚克雷斯波", "mataderos": "马塔德罗斯"},
  "from": "",
  "from_after": " 起",
  "daytime": "白天",
  "map": "地图",
  "daniel_badge": "可经 Daniel 安排",
  "daniel_legend": "Daniel 合作的夜店：他可以安排卡座、入场和酒水。",
  "count": "共 {n} 处",
  "empty": "这一天没有此类场所。换个筛选条件试试。",
  "prev": "前一天", "next": "后一天",
  "sunday_note": "周日晚上大多数夜店不营业。这是跳探戈、去好酒吧和休息的夜晚。",
  "with_daniel": {
    "eyebrow": "不想自己安排？",
    "title": "让 Daniel 为你安排今晚",
    "text": "告诉 Daniel 你想要什么样的夜晚，他会全部安排好：合适的酒吧、夜店卡座、快速入场和往返接送。",
    "wa": "Daniel 你好！我们想在布宜诺斯艾利斯出去玩。我们一共 _ 人，日期是 _。",
    "ask": "在 WhatsApp 上问 Daniel",
  },
  "tips_title": "这里的夜生活怎么玩",
  "tips": [
    ("clock", "一切都开始得很晚", "晚餐约 22:00，酒吧营业到 01:30，夜店要到 02:00 至 03:00 才热闹，一直开到早上。"),
    ("list", "登记宾客名单", "很多夜店在指定时间前，对宾客名单上的人免费或优惠入场。可以通过场所的 Instagram 或 Daniel 登记。"),
    ("passport", "证件", "夜店门口会查验证件原件。请带护照，并在酒店留一份复印件。"),
    ("money", "带点现金", "有些场所入场费只收比索现金。身上备一些。"),
    ("ring", "着装要求", "高档夜店不允许穿拖鞋、短裤或足球衫入场。深色衬衫、长裤、包头鞋。"),
    ("car", "用打车软件回家", "这个时间地铁已经停运。用 Uber 或 Cabify 等软件叫车，在室内等候。"),
  ],
  "links": [("Daniel 的本地贴士", "tips", "")],
  "teaser": {"eyebrow": "夜生活", "title": "今晚哪里开门？", "text": "根据布宜诺斯艾利斯当天的日期推荐今晚去处。完整一览表中一周每天都有一栏。", "button": "查看一周一览表"},
}

SOS = {
  "id": "health", "icon": "health", "nav": "紧急与医疗",
  "page_title": "布宜诺斯艾利斯紧急情况、医疗与 24 小时求助 · Felix Experiences",
  "description": "所有紧急电话一站汇总：救护车、警察、旅游警察、医院、24 小时急诊牙医、药店、你的使馆，以及 Daniel 的 24 小时电话。",
  "eyebrow": "紧急情况、医疗与求助",
  "h1": "遇到意外，这里全都有",
  "intro": "希望你永远用不上。但万一出了什么事，无论白天还是半夜，这里都有。现在就把这些号码存进手机。",
  "save": "现在就把这些号码存进手机",
  "jump": "跳转到",
  "sections": {"call": "紧急电话", "daniel": "Daniel 24 小时", "police": "警察与游客求助", "embassy": "你的使馆", "dental": "牙科", "medical": "医院与保险", "spanish": "急诊常用西语"},
  "sos": [
    ("107", "救护车", "SAME，免费，市内 24 小时", "107"),
    ("911", "警察与紧急求助", "任何电话均可拨打，24 小时", "911"),
    ("100", "消防", "24 小时", "100"),
  ],
  "daniel": {
    "tag": "Daniel，24 小时",
    "title": "遇到危及生命的情况？我在",
    "text": "请先拨打 107（救护车）或 911。紧接着打给我。我的手机铃声永远开着，24 小时，即使是半夜，我都会尽最快速度帮你。我在阿根廷各地都有可靠的人脉和家人。",
    "sign": "Daniel",
    "tile": "Daniel · 危及生命时 24 小时可拨",
    "call": "打给 Daniel",
    "wa": "WhatsApp",
    "number": ("+54 9 11 2581-6767", "+5491125816767"),
  },
  "police_title": "警察与游客求助",
  "police_text": "被偷、护照丢失，或与商家、服务发生纠纷：这座城市设有专门接待游客的警局，以及免费提供帮助的游客权益保护处。",
  "police": [
    ("旅游警察局（Comisaría del Turista）", "24 小时，也可用 WhatsApp 联系。护照丢失时也可以帮忙。", "+54 9 11 5050-9260", "+5491150509260", True),
    ("游客权益保护处（Defensoría del Turista）", "为游客受理投诉并提供帮助，免费。", "+54 9 11 5026-1318", "+5491150261318", True),
  ],
  "embassy": {
    "title": "你在布宜诺斯艾利斯的使馆",
    "text": "护照丢失、被拘留、住院或遇到任何严重问题：你所在国家的大使馆或领事馆会为本国公民提供协助。阿根廷外交部公布了驻阿根廷各国使馆的官方名单，附地址和电话。出发前找到你的使馆，并存好它的紧急电话。中国公民也可拨打外交部全球领事保护与服务应急热线 +86-10-12308。",
    "button": "查找你的使馆",
    "url": "https://www.cancilleria.gob.ar/es/guia_representaciones/embajadas",
  },
  "magaly": {
    "tag": "牙科急诊，24 小时",
    "title": "牙疼？直接联系 Magalí",
    "text": "遇到任何牙齿问题或急诊，请直接联系 Check Up 诊所的 Magalí Strugo 医生。她是 Daniel 的好朋友，负责一切与牙齿有关的问题，24 小时接诊急诊。点下面的按钮会打开一条写好的西班牙语消息，说明你是 Daniel 介绍来的。",
    "name": "Dra. Magalí Strugo · Check Up",
    "addr": ("Av. Corrientes 2783, 12 楼 \"A\"，巴尔瓦内拉 Balvanera", maps("Check-Up Consultorio Av. Corrientes 2783 Buenos Aires")),
    "wa": ("+54 9 11 7236-7366", "+5491172367366"),
    "phone": ("+54 9 11 2009-8655", "+5491120098655"),
    "site": "https://checkup.com.ar/",
    "wa_text": "Hola Magalí, te escribo de parte de Daniel (Felix Experiences). Tengo un problema dental y necesito ayuda.",
    "wa_label": "WhatsApp 联系 Magalí",
    "call_label": "致电诊所",
    "site_label": "Check Up 官网",
  },
  "dental_title": "24 小时急诊牙医",
  "dental_more": "如果还需要公立牙科医院，以下医院 24 小时接诊（外国人可能需要付费）：",
  "dental": [
    ("Hospital de Odontología Dr. José Dueñas", "Muñiz 15, Almagro", "4983-8983", "+541149838983"),
    ("Hospital de Odontología Dr. Ramón Carrillo", "Sánchez de Bustamante 2529, Recoleta", "4805-5521", "+541148055521"),
    ("Hospital Odontológico de la UBA", "布宜诺斯艾利斯大学牙医学院", "", ""),
  ],
  "insurance": {
    "title": "首先：旅行保险",
    "text": "自 2025 年 3 月起，布宜诺斯艾利斯市的公立医院向没有阿根廷身份证（DNI）的外国人收费。急诊 24 小时开放，但如果需要就医，请先拨打你的旅行保险 24 小时热线。他们会安排你去合作网络内的医院或医生，帮你避免高额账单。",
  },
  "hospitals_title": "设有急诊（Guardia）的私立医院",
  "hospitals": [
    ("Hospital Alemán", "德国医院", "Av. Pueyrredón 1640", "+54 11 4827-7000", "+541148277000"),
    ("Hospital Británico", "英国医院", "Perdriel 74", "+54 11 4309-6400", "+541143096400"),
    ("Hospital Italiano", "意大利医院", "Tte. Gral. Juan D. Perón 4190", "+54 11 4959-0200", "+541149590200"),
    ("Sanatorio Otamendi", "Otamendi 医疗中心", "Azcuénaga 870", "", ""),
  ],
  "pharmacy": {"title": "夜间药店", "text": "有些药店 24 小时营业。在地图软件里搜索“farmacia 24 horas”，即可找到最近的一家。"},
  "phrases_title": "急诊常用西语",
  "phrases": [
    ("Necesito un médico", "内塞西托 乌恩 梅迪科", "我需要医生"),
    ("Es una emergencia", "埃斯 乌纳 埃梅尔亨西亚", "这是紧急情况"),
    ("Me duele acá", "梅 杜埃莱 阿卡", "我这里疼"),
    ("Tengo seguro de viaje", "滕戈 塞古罗 德 比亚赫", "我有旅行保险"),
    ("¿Dónde está la guardia?", "冬德 埃斯塔 拉 瓜尔迪亚", "急诊在哪里？"),
  ],
}


# ---- 17 Dec 2026: Where to eat is for everyone on this site: no kosher places, the most recommended restaurants first
PL["title"] = '布宜诺斯艾利斯去哪吃：174 家推荐餐厅、咖啡馆和酒吧 · Felix Experiences'
PL["description"] = '布宜诺斯艾利斯 174 家餐厅、咖啡馆和酒吧，从米其林星级餐厅到经典烤肉馆、披萨和街头小吃，按类型和街区分类，一键导航。'
PL["lead"] = '从米其林星级餐厅，到经典的烤肉馆（parrilla）、披萨店、咖啡馆和酒吧，涵盖各种风格和文化。先看最受推荐的，再选类型或街区，点“导航”即可前往。'
PL["stats"] = ['家店', '家最受推荐', '家米其林星级', '个街区']
PL["before"] = [b for b in PL["before"] if b[0] not in ("candles", "shield")] + [('crown', '热门餐厅请尽早预订', '最受推荐的餐厅，尤其是米其林星级餐厅，往往提前几周就订满了。行程一确定就去预订。'), ('list', '标签是什么意思', '“米其林”和“必比登”来自《米其林指南 布宜诺斯艾利斯 2026》；“50 Best”指 2026 年拉丁美洲 50 佳餐厅榜单。必比登推介代表价格公道的美味。')]
PL["cats"].update({'top': '最受推荐', 'fine': '创意料理与品鉴菜单', 'israeli': '中东与犹太菜'})
PL["tags"].update({'star2': '米其林二星', 'star1': '米其林一星', 'fifty': '2026 拉丁美洲 50 佳', 'bib': '米其林必比登', 'michelin': '米其林指南 2026', 'queue': '不接受预订：请早到'})
PL["top_note"] = '依据《米其林指南 布宜诺斯艾利斯 2026》和 2026 年拉丁美洲 50 佳餐厅榜单：先列星级餐厅，再列 50 佳、必比登和其他米其林入选餐厅。'
PL["credit"] = '资料来源：《米其林指南 布宜诺斯艾利斯 2026》、2026 年拉丁美洲 50 佳餐厅榜单，以及 Rotem Raz Rostovski（Los Porteños Israel）整理的指南。'
PL["credit_links"] = [('Michelin Guide', 'https://guide.michelin.com/ar/es/ciudad-autonoma-de-buenos-aires/restaurantes'), ('The 50 Best Latin America', 'https://www.the50.com/latinamerica/en/list'), ('losportenosisrael.com', 'https://losportenosisrael.com/')]
HUB["cards"][1] = (HUB["cards"][1][0], HUB["cards"][1][1], HUB["cards"][1][2], '174 家餐厅、咖啡馆和酒吧，从米其林星级到经典烤肉馆，一键导航。')

# Book through Daniel (17 Dec 2026): hero box on Where to eat, and a button on high-end cards
PL.update({
  'dn_title': '急需订位，或需要帮忙预订？',
  'dn_text': '在 WhatsApp 上联系 Daniel，他会帮你订好。像 Don Julio 这样的高端餐厅，请务必先联系 Daniel。',
  'dn_btn': '联系 Daniel',
  'dn_msg': 'Daniel 你好！能帮我订一家餐厅吗？',
  'dn_card': '通过 Daniel 预订',
  'dn_card_msg': 'Daniel 你好！能帮我在 {name} 订个位吗？',
})
