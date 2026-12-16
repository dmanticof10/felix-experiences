# Felix Experiences — todo el texto del sitio en español
# Same keys as content_en.py. Written in Rioplatense Spanish (voseo: "reservá", "contanos"),
# the natural voice of a Buenos Aires business.
# Prices are written "US$ 40": in Argentina a plain "$" means pesos.

from content_en import C as EN   # photos and prices stay identical to English

NB = " "   # non-breaking space

C = {
  "lang": "es", "dir": "ltr", "locale": "es_AR", "lang_name": "Español",
  "price_fmt": "US$" + NB + "{n}",

  # ---------- compartido ----------
  "nav": [("home", "Inicio"), ("experiences", "Experiencias"), ("about", "Nuestra historia"), ("concierge", "Concierge")],
  "reserve": "Reservar",
  "reserve_long": "Reservá tu lugar",
  "menu": "Menú", "close": "Cerrar",
  "skip": "Ir al contenido",
  "logo_label": "Felix Experiences, inicio",
  "per_person": "por persona",
  "tap_flip": "Ver detalles",
  "flip_back": "Volver",
  "bar_note": "Desde US$" + NB + "30 · Reservar es gratis",
  "wa_label": "Escribinos por WhatsApp",
  "wa_hello": "¡Hola Daniel! Tengo una pregunta sobre Felix Experiences.",
  "whatsapp": "WhatsApp",
  "your_photo": "Tu foto",
  "place_city": "Buenos Aires",
  "place_name": "Caballito<br>Parque Centenario",

  "cta": {
    "eyebrow": "Vení", "title": "Siempre hay una silla más",
    "text": "Contanos qué experiencia te gustaría y cuántos van a ser. Daniel responde personalmente, en general en pocas horas.",
    "secondary": "Ver las experiencias",
    "fine": "Reservar es gratis · Cancelación sin cargo hasta 24 horas antes",
  },

  "footer": {
    "tagline": "Experiencias culturales argentinas en grupos chicos, en Caballito, Buenos Aires. Con un anfitrión local y el nombre de un abuelo.",
    "where": "Caballito, a dos cuadras del Parque Centenario",
    "faq_title": "Respuestas rápidas",
    "contact_title": "Hablá con Daniel",
    "contact_text": "Sin call center ni mostrador de reservas. Los mensajes le llegan directo a tu anfitrión, en español o en inglés, y en general responde en pocas horas.",
    "hours": "Domingo a viernes, unas 2 a 3 horas",
    "copyright": "© 2026 Felix Experiences. Buenos Aires, Argentina.",
    "dedication": "En honor a Felix, que nunca dejó que nadie se sintiera un extraño.",
  },

  "faq": [
    ("¿En qué idioma son las experiencias?", "En español o en inglés, como prefieras. Decinos cuál cuando reserves."),
    ("¿Tengo que pagar al reservar?", "No. Reservar es gratis y no hace falta tarjeta. Pagás el mismo día con tarjeta, efectivo (pesos o dólares), Mercado Pago o PayPal."),
    ("¿Cuántas personas va a haber?", "Las experiencias compartidas son de hasta doce personas, muchas veces menos. Cualquier experiencia también se puede reservar en privado, de 2 a 20 personas."),
    ("Soy vegetariano, celíaco o no tomo alcohol.", "No hay problema. Las versiones vegetarianas y sin TACC se hacen como corresponde, y hay opciones completas sin alcohol. Solo avisanos al reservar."),
    ("¿Dónde queda y es accesible?", "En Caballito, a dos cuadras del Parque Centenario, a unos quince minutos de Palermo en taxi. Planta baja, sin escalones, accesible en silla de ruedas. La dirección exacta te llega por WhatsApp cuando confirmamos."),
    ("¿Y si tengo que cancelar?", "Si cancelás hasta 24 horas antes, no pagás nada. Con menos de 24 horas, avisanos lo antes posible, porque las compras para tu grupo ya están hechas."),
    ("¿Puedo reservar para hoy?", "A veces sí. WhatsApp es la forma más rápida de saberlo."),
    ("¿Quién puede ir a la noche secreta?", "Cualquier persona mayor de 18 años. Traé tu pasaporte o DNI, porque en los boliches lo piden en la puerta. Los lugares son secretos hasta esa misma noche."),
  ],

  "pay_methods": ["Visa", "Mastercard", "American Express", "PayPal", "Mercado Pago", "Efectivo (ARS o USD)"],

  # ---------- experiencias ----------
  "exp": {
    "empanada": {
      "tag": "Taller de cocina", "title": "Taller de empanadas", "price": EN["exp"]["empanada"]["price"],
      "blurb": "Cocinamos el relleno juntos, aprendés cuatro formas de cerrar empanadas, incluido el famoso repulgue, y después las horneamos y las compartimos con un tinto de Mendoza.",
      "facts": ["Unas 2 a 3 horas, de domingo a viernes", "Hasta 12 personas, o en privado desde 2"],
      "included": ["Todos los ingredientes", "Vino de Mendoza, u opciones sin alcohol", "Una mesa llena de empanadas como cena", "Las recetas de la familia para llevarte"],
      "photo": (EN["exp"]["empanada"]["photo"][0], "Una bandeja de empanadas cerradas a mano con repulgue trenzado, listas para el horno"),
      "intro": "En toda familia argentina se discute sobre empanadas. Al final de la noche vas a tener tu propia postura en esa discusión, y las manos para defenderla.",
      "steps": [
        ("Primero, una copa", "Un tinto de Mendoza o un trago sin alcohol, y una charla sobre lo que de verdad comemos los argentinos."),
        ("La historia", "De dónde vienen las empanadas y por qué cada provincia las hace a su manera, de Salta a Tucumán."),
        ("El relleno", "Lo cocinamos juntos: el clásico de carne, con versiones vegetarianas y sin TACC hechas como corresponde."),
        ("Cuatro repulgues", "El repulgue trenzado y tres formas más. Las panaderías usan distintos cierres para mostrar qué hay adentro, y vos te llevás cuatro."),
        ("Al horno, y a la mesa", "Del horno directo a la mesa. Comemos todo lo que hicimos, y la noche se convierte en una cena."),
      ],
      "scroll_hint": "Bajá para cerrar una",
      "gallery": [(EN["exp"]["empanada"]["gallery"][0][0], "Empanadas recién horneadas con distintos repulgues sobre una tabla de madera, con salsas"),
                  (EN["exp"]["empanada"]["gallery"][1][0], "Un corcho con la inscripción Wine of Argentina junto a una copa de vino")],
    },
    "mate": {
      "tag": "Ritual de la casa", "title": "Taller de mate", "price": EN["exp"]["mate"]["price"],
      "blurb": "Pintás tu propio mate, aprendés el ritual y sus códigos, y compartimos la primera ronda en el mate que hiciste.",
      "facts": ["Unas 2 a 3 horas, de domingo a viernes", "Hasta 12 personas, o en privado desde 2"],
      "included": ["Un mate que pintás y te llevás", "Todas las pinturas y materiales", "Yerba para llevarte", "Facturas y algo rico para acompañar"],
      "photo": (EN["exp"]["mate"]["photo"][0], "Un mate de madera con bombilla de acero sobre la mesa del taller, junto a una tarjeta de Felix Experiences"),
      "intro": "El mate no es una bebida, es una forma de incluir a alguien. Es la experiencia a la que mandaría primero a mis propios amigos.",
      "steps": [
        ("Elegí tu mate", "Un mate sin pintar, pinceles y pintura. No hace falta ser artista."),
        ("Mientras se seca la pintura", "De dónde viene el mate y cómo llegó de los guaraníes a todas las cocinas argentinas."),
        ("Los códigos que nadie te cuenta", "Quién ceba, hacia qué lado gira la ronda y qué significa de verdad decir gracias."),
        ("La primera ronda", "Bien cebado y compartido en los mates que pintaste, con facturas en la mesa."),
      ],
      "gallery": [(EN["exp"]["mate"]["gallery"][0][0], "La mesa puesta para seis: mates de madera, bombillas de acero, pinturas y pinceles"),
                  (EN["exp"]["mate"]["gallery"][1][0], "Un mate de madera con su bombilla, junto a potecitos de pintura y un paquete de pinceles"),
                  (EN["exp"]["mate"]["gallery"][2][0], "Un mate forrado en cuero y un termo, listos para una ronda al sol")],
    },
    "night": {
      "tag": "Noche porteña", "title": "Noche secreta", "price": EN["exp"]["night"]["price"],
      "intro": "En Buenos Aires se sale tarde, y se sale en serio. Esta es la noche que te armaría un amigo porteño: los bares a los que vamos de verdad, en el orden en que vamos, y al final un lugar que la mayoría de los turistas nunca encuentra.",
      "how": "Cómo es la noche",
      "steps": [
        ("Nos encontramos", "Nos encontramos en la ciudad, nos conocemos y arrancamos la noche juntos."),
        ("La previa", "La hacemos en un par de bares donde toman los porteños, no en los de las guías."),
        ("El boliche secreto", "Después, a un boliche que solo conocen los locales. Entrada rápida, sin hacer fila, y un trago incluido."),
        ("Tu noche, a tu ritmo", "Quedate a bailar todo lo que quieras. Antes de despedirnos, nos aseguramos de que sepas cómo volver seguro."),
      ],
      "secret": "Adónde vamos es un secreto hasta esa misma noche.",
      "included": ["Daniel como anfitrión toda la noche", "La previa en bares de barrio", "Entrada rápida a un boliche solo para locales", "Un trago incluido"],
      "details": [("Noches", "Preguntanos qué noches hay esta semana"), ("Arranca", "Tarde, como se sale en Buenos Aires"), ("Quiénes", "Mayores de 18, con pasaporte o DNI")],
      "fine": "Reservar es gratis, sin tarjeta",
    },
  },

  # ---------- el mate en 3D ----------
  "mate3d": {
    "eyebrow": "Ritual de la casa",
    "title": "El mate no es una bebida. Es una forma de incluir a alguien.",
    "text": "Pintás tu propio mate, aprendés los códigos que nadie te cuenta y compartís la primera ronda en el mate que hiciste.",
    "button": "Conocé el taller de mate",
    "hint_mouse": "Mové el mouse para girarlo",
    "hint_touch": "Deslizá para girarlo",
    "label": "Un mate de madera en 3D con bombilla de acero, girando despacio",
  },

  "marquee": ["Empanadas", "Mate", "Tinto de Mendoza", "Caballito", "Grupos chicos", "Con un anfitrión local"],

  # ---------- INICIO ----------
  "home": {
    "title": "Felix Experiences | Talleres de empanadas y mate en Buenos Aires",
    "description": "Talleres en grupos chicos en una casa de Buenos Aires. Hacé empanadas con vino de Mendoza, o pintá tu propio mate y aprendé el ritual. Desde US$" + NB + "30, reservar es gratis y pagás al llegar.",
    "eyebrow": "Caballito, Buenos Aires · Grupos chicos",
    "h1": "Viví la Argentina como un local",
    "lead": "No es un tour. Es una noche en una casa porteña donde cocinás, pintás, servís y charlás con gente que vive acá de verdad.",
    "primary": "Ver las experiencias",
    "trust": ["Reservar es gratis", "Pagás al llegar", "Desde US$" + NB + "30"],
    "hero_video": EN["home"]["hero_video"],
    "hero_video_poster": EN["home"]["hero_video_poster"],
    "hero_photo": (EN["home"]["hero_photo"][0], "Daniel cocinando con invitados en su cocina de Caballito, Buenos Aires, todos riéndose"),
    "exp_eyebrow": "Los talleres", "exp_title": "Dos talleres, elegí el tuyo",
    "exp_text": "Unas dos a tres horas en grupo chico, con todo lo que comés y tomás incluido.",
    "scroll": "Bajá",
    "story_eyebrow": "Por qué Felix",
    "story_title": "Lleva el nombre del hombre que me enseñó lo que es recibir a alguien",
    "story_text": "Nací en Argentina y crecí en New Jersey. Cuando volví, en la mesa siempre había una silla más. Mi abuelo Felix era el corazón de esa bienvenida. Felix Experiences existe para que los viajeros reciban la misma bienvenida que recibí yo, de alguien que vive acá.",
    "story_quote": "Felix suena a feliz. Así se llamaba mi abuelo. Esa es toda la idea.",
    "story_sign": "Daniel, fundador y anfitrión",
    "story_link": "Leé la historia completa",
    "story_photo": (EN["home"]["story_photo"][0], "Daniel, fundador y anfitrión de Felix Experiences, en Buenos Aires"),
    "guests_eyebrow": "Invitados", "guests_title": "Cómo se vive la experiencia",
    "quote_note": "Traducido del inglés",
    "quotes": [
      ("Llegamos esperando una clase de cocina y nos fuimos con amigos nuevos. Daniel nos abrió su cocina como si nos conociera de hace años, y mis empanadas salieron realmente buenas.", EN["home"]["quotes"][0][1], "Taller de empanadas"),
      ("Pintar mi propio mate mientras escuchaba por qué el mate importa tanto acá fue lo más argentino que hicimos en tres semanas. Todavía lo tengo en un estante en casa.", EN["home"]["quotes"][1][1], "Taller de mate"),
    ],
    "easy_eyebrow": "Antes de que preguntes", "easy_title": "Fácil decir que sí",
    "easy": [
      ("Reservar es gratis", "Sin tarjeta ni seña. Cancelás sin cargo hasta 24 horas antes."),
      ("Pagás el mismo día", "Tarjeta, efectivo en pesos o dólares, Mercado Pago o PayPal."),
      ("Todos a la mesa", "Vegetariano, sin TACC y sin alcohol, hecho como corresponde."),
      ("Sin escalones, todas las edades", "Planta baja, accesible en silla de ruedas, las familias son bienvenidas."),
    ],
  },

  # ---------- EXPERIENCIAS ----------
  "experiences": {
    "title": "Talleres de empanadas y mate · Felix Experiences",
    "description": "Un taller de empanadas con vino de Mendoza (US$" + NB + "40) y un taller de mate donde pintás tu propio mate (US$" + NB + "30). Grupos chicos en una casa de Caballito, Buenos Aires.",
    "eyebrow": "Experiencias",
    "h1": "Dos formas de vivir una noche como un porteño",
    "lead": "Los dos son en casa, en Caballito, a dos cuadras del Parque Centenario. Grupos chicos, con Daniel como anfitrión.",
    "jump": [("empanada", "Empanadas"), ("mate", "Mate")],
    "how": "Cómo es la experiencia",
    "included": "Qué incluye",
    "details": [("Días", "De domingo a viernes"), ("Duración", "Unas 2 a 3 horas"), ("Idioma", "Español o inglés")],
    "free": "Reservar es gratis, sin tarjeta",
  },

  # ---------- NUESTRA HISTORIA ----------
  "about": {
    "title": "Nuestra historia · Felix Experiences",
    "description": "Felix Experiences lleva el nombre de un abuelo que recibía a todos con una sonrisa enorme. Daniel, nacido en Argentina y criado en New Jersey, hoy comparte la bienvenida que recibió.",
    "eyebrow": "Nuestra historia",
    "h1": "Un abuelo, una sonrisa y un país que sabe recibir",
    "paras": [
      "Nací en Argentina y crecí en New Jersey. Hace un año volví, y mis amigos y mi familia me recibieron de una forma que todavía me cuesta describir: en la mesa siempre había una silla más, y el mate siempre tenía una ronda más.",
      "Mi abuelo Felix era el centro de ese sentimiento. Recibía a todo el mundo con una sonrisa enorme, y la gente que lo conocía cinco minutos hablaba de él durante años.",
      "Felix Experiences lleva su nombre. Los viajeros merecen sentir lo que sentí yo, de la mano de alguien que vive acá, y no desde la ventanilla de un micro. Por eso cocino con vos, comparto el mate con vos y te pongo la mesa como mi familia me la pone a mí.",
    ],
    "quote": "Siempre hay una silla más. Esa era su regla, y es la única regla que de verdad tiene esta empresa.",
    "sign": "Daniel, fundador y anfitrión",
    "caption": "Daniel, tu anfitrión. Los talleres se hacen en su cocina de Caballito.",
    "values_eyebrow": "Cómo recibimos", "values_title": "Tres cosas que no negociamos",
    "values": [
      ("Real, no actuado", "Las recetas que de verdad cocina mi familia. Nada está armado para la foto."),
      ("Chico para poder charlar", "Las experiencias compartidas llegan hasta doce personas, para que sea una charla y no una demostración."),
      ("Todos a la mesa", "Vegetariano, sin TACC, sin alcohol, todas las edades, sin escalones. Sentirse incluido es la idea."),
    ],
    "hood_eyebrow": "El barrio", "hood_title": "Caballito, donde viven los porteños",
    "hood_text": "A dos cuadras del Parque Centenario, en un barrio residencial y no turístico. Caminar hasta la puerta ya se siente como la verdadera Buenos Aires. La dirección exacta te llega por WhatsApp cuando confirmamos.",
  },

  # ---------- RESERVAR ----------
  "book": {
    "title": "Reservá tu lugar · Felix Experiences",
    "description": "Pedí tu experiencia en menos de un minuto. Sin tarjeta. Daniel confirma personalmente por WhatsApp y pagás el mismo día.",
    "eyebrow": "Reservar", "h1": "Pedí tu experiencia",
    "lead": "Menos de un minuto, nada que pagar, sin datos de tarjeta. Daniel confirma personalmente.",
    "steps": [("Mandás tu pedido", "Todavía no se cobra ni se compromete nada."), ("Confirmamos por WhatsApp", "En general en pocas horas, con la dirección."), ("Pagás el mismo día", "Tarjeta, efectivo, Mercado Pago o PayPal.")],
    "legend1": "La experiencia", "legend2": "Tus datos",
    "experience": "Experiencia", "format": "Compartida o privada",
    "shared": "Compartida", "shared_sub": "Sumate a un grupo chico",
    "private": "Privada", "private_sub": "Solo tu grupo, de 2 a 20",
    "date": "Fecha que preferís", "date_hint": "Los talleres son de domingo a viernes.",
    "date_hint_night": "Noche secreta: decinos tu fecha y te confirmamos qué noches hay.",
    "guests": "Cantidad de personas", "guest_one": "1 persona", "guest": "persona", "guests_word": "personas",
    "guests_hint_shared": "Hasta 12 personas en una experiencia compartida.",
    "guests_hint_private": "Las experiencias privadas son de 2 a 20 personas. Te mandamos el precio con la confirmación.",
    "estimate_label": "Total estimado, se paga el mismo día",
    "estimate_fmt": "US$" + NB + "{n}",
    "estimate_note": "No se cobra nada ahora. Pagás cuando llegás.",
    "estimate_private": "Precio a consultar",
    "estimate_private_note": "Te mandamos el precio de tu experiencia privada con la confirmación.",
    "name": "Tu nombre", "email": "Email", "phone": "Número de WhatsApp", "optional": "(opcional)",
    "phone_placeholder": "+54 9 11 1234 5678",
    "prepare": "¿Hay algo que tengamos que preparar?",
    "diet": [("diet_vegetarian", "Vegetariano"), ("diet_gluten_free", "Sin TACC"), ("diet_no_alcohol", "Sin alcohol"), ("access_step_free", "Acceso sin escalones")],
    "message": "¿Algo más?", "message_placeholder": "¿Festejan algo? ¿Vienen con chicos?",
    "submit": "Enviar mi pedido", "sending": "Enviando…",
    "fine": "Mandar un pedido no cuesta nada. Confirmamos por email o WhatsApp, y podés cancelar sin cargo hasta 24 horas antes.",
    "err_date": "Elegí una fecha.", "err_date_past": "Elegí hoy o una fecha posterior.",
    "err_monday": "Los sábados no hay talleres. Elegí un día de domingo a viernes.",
    "err_name": "Escribí tu nombre.", "err_email": "Escribí un email al que podamos responderte.",
    "err_send": "No se pudo enviar, así que tu pedido no nos llegó.", "err_send_link": "Mandalo por WhatsApp",
    "ok_title": "Pedido enviado",
    "ok_text": "Gracias, {name}. Tu pedido le llegó a Daniel, que te va a responder personalmente por email o WhatsApp, en general en pocas horas.",
    "ok_note": "No se cobró nada. Pagás el mismo día.",
    "ok_wa": "¿Querés una respuesta más rápida? Mandalo también por WhatsApp",
    "wa_intro": "¡Hola Daniel! Me gustaría reservar:", "wa_date": "Fecha", "wa_guests": "Personas", "wa_name": "Nombre", "wa_prepare": "Por favor preparar",
    "pay_title": "Cómo se paga", "pay_text": "El mismo día, con nuestra propia terminal de tarjetas o en efectivo. Nunca te pedimos datos de tarjeta por internet.",
    "cancel_title": "Cancelación", "cancel_text": "Sin cargo hasta 24 horas antes. Después de ese plazo, avisanos lo antes posible.",
    "tonight_title": "¿Querés reservar para hoy?", "tonight_text": "Por WhatsApp es mucho más rápido que con el formulario.", "tonight_link": "Escribile a Daniel", "tonight_wa": "¡Hola Daniel! ¿Hay lugar para hoy?",
    "thanks_text": "Gracias. Tu pedido le llegó a Daniel, que te va a responder personalmente por email o WhatsApp, en general en pocas horas. No se cobró nada.",
    "thanks_home": "Volver al inicio",
  },

  "notfound": {"eyebrow": "Página no encontrada", "title": "Esta silla está vacía", "text": "La página que buscabas no está, pero la mesa sí.", "home": "Ir al inicio"},

  # ---------- la noche secreta en la página de inicio ----------
  "night_feature": {
    "badge": "Nuevo", "eyebrow": "Noche secreta",
    "title": "La noche porteña que los turistas nunca encuentran",
    "text": "Olvidate de los bares para turistas. Arrancamos con la previa en bares argentinos de verdad, seguimos en un boliche al que solo van los locales, y vivís la noche de la ciudad como la viven los porteños.",
    "points": ["La previa en un par de bares de barrio", "Un boliche secreto que los turistas no conocen", "Entrada rápida y un trago incluido"],
    "button": "Conocé la noche",
  },

  # ---------- reseñas ----------
  "review": {
    "title": "Dejá tu reseña · Felix Experiences",
    "description": "¿Viviste una experiencia de Felix Experiences? Contanos cómo te fue. Daniel lee cada reseña.",
    "eyebrow": "Reseñas", "h1": "¿Cómo la pasaste?",
    "lead": "Unas líneas sinceras ayudan a otros viajeros a decidirse, y nos ayudan a que la próxima sea todavía mejor. Daniel lee todas.",
    "which": "¿En qué experiencia estuviste?",
    "rating": "Tu puntuación",
    "text": "Tu reseña", "text_placeholder": "¿Qué fue lo que más te gustó? ¿Hay algo que podríamos mejorar?",
    "name": "Tu nombre", "from": "¿De dónde sos?", "from_placeholder": "Por ejemplo: Córdoba, Argentina",
    "email": "Email", "email_hint": "Solo para que Daniel pueda agradecerte. Nunca se muestra en el sitio.",
    "consent": "Felix Experiences puede mostrar mi reseña en el sitio, con mi nombre y de dónde soy.",
    "submit": "Enviar mi reseña", "sending": "Enviando…",
    "fine": "Leemos cada reseña antes de que aparezca en el sitio. Nunca cambiamos lo que escribiste.",
    "err_rating": "Elegí una puntuación.", "err_text": "Escribí algunas palabras.", "err_name": "Escribí tu nombre.",
    "err_send": "No se pudo enviar. Probá de nuevo, o mandale tu reseña a Daniel por WhatsApp.",
    "ok_title": "¡Gracias!",
    "ok_text": "Gracias, {name}. Tu reseña le llegó a Daniel. Para un emprendimiento chico como el nuestro, significa muchísimo.",
    "ok_plain": "Tu reseña le llegó a Daniel. Para un emprendimiento chico como el nuestro, significa muchísimo.",
    "home_text": "¿Ya viviste una experiencia con nosotros? Nos encantaría saber cómo te fue.",
    "home_button": "Dejá tu reseña",
    "footer_link": "Dejá tu reseña",
  },

  # ---------- Felix Concierge ----------
  "concierge": {
    "title": "Felix Concierge · Traslados privados, mesas, vuelos y más en Buenos Aires",
    "description": "Traslados privados, reservas en restaurantes, entrada rápida, mesas VIP, noche, vuelos privados, paseos en helicóptero, alquiler de barcos y tours privados en Buenos Aires. Contale a Daniel qué necesitás y él lo organiza.",
    "eyebrow": "Felix Concierge · Buenos Aires",
    "h1": "Tu Buenos Aires, resuelto a la perfección",
    "lead": "Traslados privados, la mesa indicada, entrar sin hacer fila, el cielo y el río. Contanos qué tenés en mente y nosotros nos ocupamos de todo lo demás.",
    "primary": "Contanos qué necesitás",
    "wa": "Consultá por WhatsApp", "wa_text": "¡Hola Daniel! Quisiera ayuda con Felix Concierge.",
    "ring_label": "Los servicios de concierge girando en 3D: traslados privados, reservas en restaurantes, entrada rápida, mesas VIP, noche, vuelos privados, paseos en helicóptero, alquiler de barcos y tours privados.",
    "hint": "Arrastrá para girar",
    "services_eyebrow": "Qué organizamos",
    "services_title": "Un mensaje. Todo resuelto.",
    "services_text": "Desde que aterrizás hasta la última canción de la noche. Cada pedido es personal, y cada precio lo confirmamos con vos antes.",
    "services": [
      ("transfers", "Traslados privados", "Te buscamos en el aeropuerto y tenés chofer privado para el día o la noche, puerta a puerta."),
      ("restaurants", "Reservas en restaurantes", "La parrilla de la que todos hablan, la mesa difícil de conseguir, el lugar tranquilo que aman los porteños."),
      ("entry", "Entrada rápida", "Sin hacer fila en los boliches y lugares de la ciudad: entrás directo."),
      ("tables", "Mesas VIP", "Una mesa reservada en el boliche, con servicio de botellas y vista a la pista."),
      ("nightlife", "Noche", "Bares, boliches y fiestas pensados para vos, o sumate a nuestra noche secreta."),
      ("flights", "Vuelos privados", "Aviones privados a Iguazú, la Patagonia, Mendoza o Uruguay, en tus horarios."),
      ("helicopter", "Paseos en helicóptero", "Buenos Aires y el río desde arriba, en un vuelo al atardecer o para un momento especial."),
      ("boats", "Alquiler de barcos", "Un barco o un yate privado en el Río de la Plata o por el delta del Tigre."),
      ("tours", "Tours privados", "La ciudad, una estancia, un día de vinos o un partido de fútbol, con guía privado."),
    ],
    "ask": "Consultar",
    "how_eyebrow": "Cómo funciona",
    "how_title": "Simple, personal y discreto",
    "how": [
      ("Contanos qué necesitás", "Un mensaje por WhatsApp o el formulario de abajo: el plan, la fecha y cuántos son."),
      ("Te mandamos opciones", "Con precios, antes de reservar nada. No se confirma nada sin tu sí."),
      ("Lo disfrutás", "Estamos a un mensaje de distancia durante toda tu estadía en Buenos Aires."),
    ],
    "form_eyebrow": "Tu pedido",
    "form_title": "¿Qué te organizamos?",
    "form_text": "Elegí uno o más servicios y contanos un poco de tus planes. Daniel responde personalmente, en general en pocas horas.",
    "f_services": "¿Qué te interesa?",
    "f_date": "Fecha", "f_people": "¿Cuántas personas?",
    "f_details": "Contanos más",
    "f_details_ph": "Por ejemplo: que nos busquen en el aeropuerto el 20, somos cuatro, después una cena en un lugar especial y una mesa en un boliche.",
    "f_contact_hint": "Dejá un email o un número de WhatsApp, lo que te quede más cómodo.",
    "submit": "Enviar mi pedido", "sending": "Enviando…",
    "fine": "El pedido es gratis y no te compromete a nada. Cada precio lo confirmamos con vos antes de reservar. Los vuelos, los paseos en helicóptero y los barcos dependen de la disponibilidad y del clima.",
    "err_details": "Contanos en pocas palabras qué necesitás.",
    "err_name": "Escribí tu nombre.",
    "err_contact": "Dejá un email o un número de WhatsApp para que podamos responderte.",
    "err_send": "No se pudo enviar. Probá de nuevo, o escribile a Daniel por WhatsApp.",
    "ok_title": "Pedido recibido",
    "ok_text": "Gracias, {name}. Daniel te va a responder personalmente con opciones y precios, en general en pocas horas.",
    "ok_plain": "Daniel te va a responder personalmente con opciones y precios, en general en pocas horas.",
    "bar_note": "Felix Concierge · Consultar es gratis",
    "bar_button": "Consultar",
    "footer_link": "Felix Concierge",
    "teaser": {
      "eyebrow": "Felix Concierge",
      "title": "Más allá de los talleres: todo lo que necesites en Buenos Aires",
      "text": "Traslados privados, reservas en restaurantes, entrada rápida, mesas VIP, vuelos privados, paseos en helicóptero, barcos y tours privados. Un mensaje a Daniel, y está resuelto.",
      "button": "Conocé Felix Concierge",
    },
  },
}

# ---------- consejos para Buenos Aires (agregado en diciembre 2026) ----------
C["nav"] = C["nav"] + [("tips", "Consejos")]
C["tips"] = {
  "title": "Consejos para Buenos Aires · Felix Experiences",
  "description": "Cinco reglas locales para Buenos Aires, de parte de Daniel: paciencia, propina para que te atiendan rápido, vestirse bien de noche, sonreír y siempre tener algo de efectivo.",
  "eyebrow": "Consejos para Buenos Aires",
  "h1": "Cinco reglas locales para Buenos Aires",
  "lead": "Cosas chiquitas que los porteños sabemos, de parte de Daniel. Leelas una vez y la ciudad se te va a hacer más fácil desde el primer día.",
  "items": [
    ("patience", "Regla número uno: paciencia", "La ciudad nunca duerme y parece que todos están apurados, pero cuando pedís un café en un bar, puede tardar hasta diez minutos en llegar. Relajate y disfrutalo: ese es el ritmo de acá."),
    ("tip", "Una propina cambia todo", "Si querés que te atiendan rápido y bien, dejá propina desde el principio: entre US$" + NB + "2 y US$" + NB + "10. Vas a ver qué rápido y qué bien cambia la atención."),
    ("dress", "Vestite bien para salir", "Andá elegante: camisa oscura abotonada y zapatos oscuros. En los boliches top de Buenos Aires no les gustan los zapatos blancos, así que dejá las zapatillas blancas para el día."),
    ("smile", "Sonreí y saludá", "Argentina es un país alegre y la gente tiene curiosidad por saber quién sos y de dónde venís. Sonreí, charlá y tratá a todos como te gusta que te traten."),
    ("cash", "Siempre con algo de efectivo", "Se puede pagar con tarjeta casi en todos lados, pero llevá siempre algo de efectivo para emergencias, por si pasa algo."),
  ],
  "note": "¿Tenés más preguntas sobre la ciudad? Preguntale a Daniel, te ayuda con gusto:",
  "strip": "¿Primera vez en Buenos Aires? Cinco reglas locales que conviene conocer.",
  "strip_link": "Ver los consejos",
  "footer_link": "Consejos para Buenos Aires",
}

# menu order: the story goes last
C["nav"] = [n for n in C["nav"] if n[0] != "about"] + [n for n in C["nav"] if n[0] == "about"]

# ---------- 13 dic. 2026: pago por adelantado, sin días, sin barrio, concierge 24/7 ----------
C["bar_note"] = "Desde US$" + NB + "30 · Grupos chicos"
C["place_name"] = "Argentina"
C["cta"]["fine"] = "Se paga por adelantado para confirmar tu lugar · Cancelación sin cargo hasta 24 horas antes"
C["footer"]["tagline"] = "Experiencias culturales argentinas en grupos chicos, en Buenos Aires. Con un anfitrión local y el nombre de un abuelo."
C["footer"]["where"] = "Buenos Aires, Argentina"
C["footer"]["hours"] = "Abierto 24/7 · Talleres de unas 2 a 3 horas"
C["faq"][1] = ("¿Se paga por adelantado?", "Sí. Todo se paga por adelantado, así los ingredientes, los materiales y las salidas están listos para vos. Daniel te manda un link de pago que acepta cualquier medio de pago, y también se puede coordinar el pago en efectivo antes.")
C["faq"][4] = ("¿Dónde es y es accesible?", "En Buenos Aires. La dirección exacta te llega por WhatsApp cuando se confirma tu lugar. Planta baja, sin escalones, accesible en silla de ruedas.")
C["faq"][5] = ("¿Y si tengo que cancelar?", "Si cancelás hasta 24 horas antes, te devolvemos todo. Con menos tiempo, las compras para tu grupo ya están hechas, así que avisanos lo antes posible.")
C["pay_methods"] = ["Link de pago", "Visa", "Mastercard", "American Express", "PayPal", "Mercado Pago", "Efectivo, coordinado antes"]
for _k in ("empanada", "mate"):
    C["exp"][_k]["facts"] = ["Unas 2 a 3 horas", "Hasta 12 personas, o en privado desde 2"]
C["marquee"] = ["Buenos Aires" if m == "Caballito" else m for m in C["marquee"]]
C["home"]["description"] = "Talleres en grupos chicos en una casa de Buenos Aires. Hacé empanadas con vino de Mendoza, o pintá tu propio mate y aprendé el ritual. Desde US$" + NB + "30."
C["home"]["eyebrow"] = "Buenos Aires · Grupos chicos"
C["home"]["trust"] = ["Grupos chicos", "Con un anfitrión local", "Desde US$" + NB + "30"]
C["home"]["hero_photo"] = (C["home"]["hero_photo"][0], "Daniel cocinando con invitados en su cocina de Buenos Aires, todos riéndose")
C["home"]["easy"][0] = ("Fácil de reservar", "Mandás un pedido. Daniel confirma por WhatsApp y te manda un link de pago.")
C["home"]["easy"][1] = ("Pago por adelantado", "Con cualquier medio de pago por link, o en efectivo coordinado antes. Cancelación sin cargo hasta 24 horas antes.")
C["experiences"]["description"] = "Dos noches en una casa de Buenos Aires: un taller de empanadas con vino de Mendoza (US$" + NB + "40) y un taller de mate donde pintás tu propio mate (US$" + NB + "30). Grupos chicos."
C["experiences"]["lead"] = "Unas dos a tres horas, con todo lo que comés y tomás incluido, con Daniel en su casa de Buenos Aires. Experiencias compartidas de hasta 12 personas, o privadas de 2 a 20."
C["experiences"]["details"] = [("Duración", "Unas 2 a 3 horas"), ("Idioma", "Español o inglés")]
C["experiences"]["free"] = "Se paga por adelantado para confirmar tu lugar"
C["about"]["caption"] = "Daniel, tu anfitrión. Los talleres se hacen en su cocina de Buenos Aires."
C["book"]["description"] = "Pedí tu experiencia en menos de un minuto. Daniel confirma personalmente por WhatsApp y te manda un link de pago."
C["book"]["lead"] = "Menos de un minuto, y sin datos de tarjeta en esta página. Daniel confirma personalmente y te manda un link de pago."
C["book"]["steps"] = [("Mandás tu pedido", "Todavía no se cobra nada."), ("Confirmamos por WhatsApp", "Con un link de pago, en general en pocas horas."), ("Pagás por adelantado", "Con cualquier medio de pago por link, o en efectivo coordinado antes. Y tu lugar queda confirmado.")]
C["book"]["date_hint"] = "Elegí cualquier día. Te confirmamos por WhatsApp."
C["book"]["date_hint_night"] = "Elegí cualquier noche. Te confirmamos por WhatsApp."
C["book"]["estimate_label"] = "Total estimado, se paga por adelantado"
C["book"]["estimate_note"] = "No se cobra nada ahora. Daniel te manda un link de pago con la confirmación."
C["book"]["ok_note"] = "Todavía no se cobró nada. Daniel te va a mandar un link de pago para confirmar tu lugar."
C["book"]["fine"] = "Mandar un pedido no cuesta nada. Confirmamos por email o WhatsApp con un link de pago, y podés cancelar con reintegro total hasta 24 horas antes."
C["book"]["pay_title"] = "Cómo se paga"
C["book"]["pay_text"] = "Por adelantado, así todo está listo para vos: los ingredientes, los materiales y las salidas. Daniel te manda un link de pago seguro que acepta cualquier medio de pago, o se puede coordinar el efectivo antes. Nunca te pedimos datos de tarjeta en este sitio."
C["book"]["cancel_text"] = "Reintegro total hasta 24 horas antes. Con menos tiempo, avisanos lo antes posible."
C["book"]["thanks_text"] = "Gracias. Tu pedido le llegó a Daniel, que te va a responder personalmente por email o WhatsApp con un link de pago, en general en pocas horas."
C["exp"]["night"]["details"] = [("Noches", "Cualquier noche, consultanos"), ("Arranca", "Tarde, como se sale en Buenos Aires"), ("Quiénes", "Mayores de 18, con pasaporte o DNI")]
C["exp"]["night"]["fine"] = "Se paga por adelantado para confirmar tu lugar"
q = C["concierge"]
q["eyebrow"] = "Felix Concierge · Buenos Aires · 24/7"
q["how"][1] = ("Te mandamos opciones", "Con precios, antes de reservar nada. Cuando decís que sí y pagás, queda confirmado.")
q["how"][2] = ("Lo disfrutás", "Estamos a un mensaje de distancia, 24/7, durante toda tu estadía en Buenos Aires.")
q["fine"] = "El pedido es gratis y no te compromete a nada. Cada precio lo confirmamos primero con vos y se paga por adelantado, antes de reservar. Los vuelos, los paseos en helicóptero y los barcos dependen de la disponibilidad y del clima."
q["bar_note"] = "Felix Concierge · 24/7"
q["tables_note"] = {"title": "Mesas en boliches: reservá con tiempo", "text": "Siempre podemos conseguirte una mesa a último momento, pero si reservás con tiempo te conseguimos las mejores ubicaciones, las mejores promos y el mejor servicio en los boliches top de la ciudad."}
_t = {k: (k, a, b) for k, a, b in C["tips"]["items"]}
_t.update({
  "dinner": ("dinner", "Se cena tarde", "Los porteños cenan a eso de las 21 o 22, y los boliches se llenan recién después de la 1 o las 2 de la mañana. Guardá energía para una noche larga."),
  "kiss": ("kiss", "El saludo es con beso", "Entre amigos se saluda con un beso en la mejilla, también entre hombres. No te sorprendas y sumate."),
  "taxi": ("taxi", "Taxis de noche", "De noche, pedí un viaje por app, como Uber o Cabify, en vez de parar un taxi en la calle."),
  "phone": ("phone", "El celular, siempre cerca", "En la calle y en las mesas de afuera de los bares, tené el celular en la mano o en el bolsillo, no arriba de la mesa."),
})
C["tips"]["items"] = [_t[k] for k in ("patience", "tip", "dress", "dinner", "kiss", "smile", "taxi", "phone", "cash")]
C["tips"]["h1"] = "Reglas locales para Buenos Aires"
C["tips"]["description"] = "Las reglas locales de Daniel para Buenos Aires: paciencia, propina para que te atiendan rápido, vestirse bien de noche, cenar tarde, saludar con beso, sonreír, taxis por app de noche, el celular cerca y siempre algo de efectivo."
C["tips"]["strip"] = "¿Primera vez en Buenos Aires? Algunas reglas locales que conviene conocer."

# mate photo (13 Dec 2026): photo B as the main picture, photo C in the gallery
C["exp"]["mate"]["photo"] = ("media:mate-b", 'Un mate de madera con su bombilla, potecitos de pintura y pinceles sobre la mesa del taller')
C["exp"]["mate"]["gallery"][1] = ("media:mate-c", 'Un mate de madera sobre la mesa del taller, con las pinturas desenfocadas atrás')

# 14 Dec 2026: workshops only (the concierge is its own website; no night out)
C["nav"] = [n for n in C["nav"] if n[0] != "concierge"]
C["faq"] = [qa for qa in C["faq"] if qa is not C["faq"][-1]] if len(C["faq"]) == 8 else C["faq"]
C["faq"][1] = (C["faq"][1][0], 'Sí. Todo se paga por adelantado, así los ingredientes y los materiales están listos para vos. Daniel te manda un link de pago que acepta cualquier medio de pago, y también se puede coordinar el pago en efectivo antes.')
C["book"]["pay_text"] = 'Por adelantado, así todo está listo para vos: los ingredientes y los materiales. Daniel te manda un link de pago seguro que acepta cualquier medio de pago, o se puede coordinar el efectivo antes. Nunca te pedimos datos de tarjeta en este sitio.'

# 16 Dec 2026 review: los mensajes le llegan directo a Daniel
C["cta"]["text"] = "Contanos qué experiencia te gustaría y cuántos van a ser. Tu mensaje le llega directo a Daniel, y te responde lo más rápido posible."
C["footer"]["contact_text"] = "Tus mensajes le llegan directo a Daniel, y te responde lo más rápido posible."
C["book"]["steps"][1] = ("Confirmamos por WhatsApp", "Con un link de pago, lo más rápido posible.")
C["book"]["ok_text"] = "Gracias, {name}. Tu pedido le llegó a Daniel, que te va a responder personalmente por email o WhatsApp lo más rápido posible."
C["book"]["thanks_text"] = "Gracias. Tu pedido le llegó a Daniel, que te va a responder personalmente por email o WhatsApp con un link de pago, lo más rápido posible."
