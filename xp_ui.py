"""International site: words and small pictures for the language menu, the dark mode switch and the workshop photos."""
NAMES = {"en": "English", "es": "Español", "fr": "Français", "pt": "Português", "ru": "Русский", "zh": "中文"}
T = {
  "en": {"lang": "Language", "dark": "Dark mode", "photos": "Some photos are illustrative."},
  "es": {"lang": "Idioma", "dark": "Modo oscuro", "photos": "Algunas fotos son ilustrativas."},
  "fr": {"lang": "Langue", "dark": "Mode sombre", "photos": "Certaines photos sont des illustrations."},
  "pt": {"lang": "Idioma", "dark": "Modo escuro", "photos": "Algumas fotos são ilustrativas."},
  "ru": {"lang": "Язык", "dark": "Тёмная тема", "photos": "Некоторые фотографии приведены для иллюстрации."},
  "zh": {"lang": "语言", "dark": "深色模式", "photos": "部分照片仅供参考。"},
}
ALT = {
  "en": {"xp:four": "Four baked empanadas, each closed with a different fold, on a wooden board with chimichurri",
         "xp:six": "Six baked empanadas with different folds in a row on a wooden board",
         "xp:hands": "Hands closing an empanada, folding the edge into a repulgue",
         "xp:filling": "Daniel stirring the empanada filling in a wide pan on the stove",
         "xp:kettle": "Wooden and gourd mates with their bombillas, loose yerba and a kettle on a striped woven cloth",
         "xp:hold": "A hand holding a wooden mate filled with yerba",
         "xp:paints": "A wooden mate cup with its bombilla, little pots of paint and brushes on the workshop table"},
  "es": {"xp:four": "Cuatro empanadas al horno, cada una con un repulgue distinto, sobre una tabla de madera con chimichurri",
         "xp:six": "Seis empanadas al horno con distintos repulgues, en fila sobre una tabla de madera",
         "xp:hands": "Manos cerrando una empanada y haciendo el repulgue",
         "xp:filling": "Daniel revolviendo el relleno de las empanadas en una sartén grande",
         "xp:kettle": "Mates de madera y de calabaza con sus bombillas, yerba suelta y una pava sobre un aguayo a rayas",
         "xp:hold": "Una mano sostiene un mate de madera lleno de yerba",
         "xp:paints": "Un mate de madera con su bombilla, potecitos de pintura y pinceles sobre la mesa del taller"},
  "fr": {"xp:four": "Quatre empanadas dorées au four, chacune fermée par un pliage différent, sur une planche en bois avec du chimichurri",
         "xp:six": "Six empanadas dorées aux pliages variés, alignées sur une planche en bois",
         "xp:hands": "Des mains ferment une empanada en plissant le bord en repulgue",
         "xp:filling": "Daniel remue la farce des empanadas dans une grande poêle",
         "xp:kettle": "Des matés en bois et en calebasse avec leurs bombillas, de la yerba et une bouilloire sur un tissu rayé",
         "xp:hold": "Une main tient un maté en bois rempli de yerba",
         "xp:paints": "Une calebasse en bois avec sa bombilla, des petits pots de peinture et des pinceaux sur la table de l'atelier"},
  "pt": {"xp:four": "Quatro empanadas assadas, cada uma fechada com uma dobra diferente, em uma tábua de madeira com chimichurri",
         "xp:six": "Seis empanadas assadas com dobras diferentes, em fila sobre uma tábua de madeira",
         "xp:hands": "Mãos fechando uma empanada e fazendo o repulgue na borda",
         "xp:filling": "Daniel mexendo o recheio das empanadas em uma panela larga",
         "xp:kettle": "Cuias de madeira e de porongo com suas bombas, erva solta e uma chaleira sobre um tecido listrado",
         "xp:hold": "Uma mão segura uma cuia de madeira cheia de erva-mate",
         "xp:paints": "Uma cuia de madeira com a bomba, potinhos de tinta e pincéis na mesa da oficina"},
  "ru": {"xp:four": "Четыре печёные эмпанадас с разными защипами на деревянной доске, рядом соус чимичурри",
         "xp:six": "Шесть печёных эмпанадас с разными защипами в ряд на деревянной доске",
         "xp:hands": "Руки защипывают край эмпанады, делая репульге",
         "xp:filling": "Даниэль помешивает начинку для эмпанадас в широкой сковороде",
         "xp:kettle": "Калебасы из дерева и тыквы с бомбильями, рассыпанная йерба и чайник на полосатой ткани",
         "xp:hold": "Рука держит деревянную калебасу с йербой",
         "xp:paints": "Деревянная калебаса с бомбильей, баночки с краской и кисти на столе мастер-класса"},
  "zh": {"xp:four": "木板上四个烤好的恩潘纳达，每个都用不同的花边封口，旁边是奇米丘里酱",
         "xp:six": "木板上一排六个烤好的恩潘纳达，花边各不相同",
         "xp:hands": "双手正在给恩潘纳达捏出花边",
         "xp:filling": "Daniel 在炉灶上翻炒恩潘纳达的馅料",
         "xp:kettle": "条纹织布上的木制和葫芦马黛杯、吸管、散开的马黛茶叶和一把水壶",
         "xp:hold": "一只手握着装满马黛茶叶的木杯",
         "xp:paints": "工作坊桌上的木制马黛杯和吸管，旁边是小罐颜料和画笔"},
}
_S = 'viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
GLOBE = f'<svg class="xl-globe" {_S}><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c5 5.2 5 11.8 0 17-5-5.2-5-11.8 0-17Z"/></svg>'
CHEV = f'<svg class="xl-chev" {_S}><path d="m7 10 5 5 5-5"/></svg>'
MOON = f'<svg class="moon" {_S}><path d="M20 14.2A8.2 8.2 0 0 1 9.8 4a8.2 8.2 0 1 0 10.2 10.2Z"/></svg>'
SUN = f'<svg class="sun" {_S}><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/></svg>'
# runs before the page is drawn, so a visitor who chose dark never sees a white flash
HEAD = """<script>try{if(localStorage.getItem('theme')==='dark'){document.documentElement.dataset.theme='dark';document.querySelector('[name=theme-color]').content='#1A1410'}}catch(e){}</script>"""
