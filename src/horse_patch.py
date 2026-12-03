# "On horseback" category: 2 new pages (Valle 1d/2d on horseback, EN+ES), menu/chips/footer links,
# horse block on /expediciones/, cabalgata moved there, "also on horseback" note on Valle hike pages, sitemap.
# Idempotent. Usage: python3 src/horse_patch.py site
import re, sys, os, json, urllib.parse, glob
R = sys.argv[1]
SVG = '<svg viewBox="0 0 24 16" aria-hidden="true"><path d="M1 15 L8 4 L11 8 L15 1 L23 15 Z"/></svg>'
WA = 'https://wa.me/573504186252?text='
BASE = 'https://wildercocorna.com/'

def lvl(n, l):
    t = (f'Adventure level {n} of 5', f'Adventure {n}/5') if l == 'en' else (f'Nivel de aventura {n} de 5', f'Aventura {n}/5')
    ii = ''.join(f'<i class="{"on" if k < n else ""}">{SVG}</i>' for k in range(5))
    return f'<span class="lvl light" title="{t[0]}"><span class="lvl-i">{ii}</span><span class="lvl-t">{t[1]}</span></span>'

def tile(l, href, img, alt, w, h, meta, title, n, price, tag='', tl=None):
    tg = f'<span class="tag">{tag}</span>' if tag else ''
    tln = ''
    if tl:
        al = f'Starts in {tl[0]}, ends in {tl[1]}' if l == 'en' else f'Empieza en {tl[0]}, termina en {tl[1]}'
        tln = f'<span class="tline" aria-label="{al}"><span class="tl-s">{tl[0]}</span><span class="tl-d" aria-hidden="true"></span><span class="tl-e">{tl[1]}</span></span>'
    return (f'<a class="tile" href="{href}">{tg}<img decoding="async" src="{img}" alt="{alt}" loading="lazy" width="{w}" height="{h}">\n'
            f'<span class="info"><span class="meta">{meta}</span><h3>{title}</h3>\n{lvl(n,l)}{tln}<span class="price"><span>{price}</span><span>→</span></span></span></a>')

# ---------- content ----------
P = {'en': {'cat': 'On horseback', 'catdesc': 'Ride instead of hike: the Valle de las Cascadas on horseback with Nestor, from a half day to two days, or a quiet ride through the countryside.', 'hike1': 'Valle de las Cascadas, 1 day (hike)', 'cab': 'Countryside horseback riding', 'also': 'Rather ride than hike? This trip is also possible on horseback.', 'alsolink': 'See the horseback version', 'pages': {'valle-de-las-cascadas-a-caballo-medio-dia': {'title': 'Valle de las Cascadas on horseback · half day', 'h1': 'Valle de las Cascadas on horseback, half day', 'short': 'Valle de las Cascadas on horseback · half day', 'desc': 'About four hours on horseback to the waterfalls of the Valle de las Cascadas with Nestor, a local guide from the valley. Lunch and transport can be added.', 'hero': ('valle-a-caballo-ladera.webp', 'Rider on a white horse on a green hillside in the Valle de las Cascadas', 960, 720), 'lvl': 2, 'lead': 'About four hours on horseback through the Santo Domingo river valley to the waterfalls, with Nestor, a local guide who knows every trail. The easiest way to see the Valle de las Cascadas when you are short on time.', 'facts': [('Duration', 'About 4 hours'), ('Group', 'Max. 8 riders'), ('Guide', 'Nestor (in Spanish)'), ('Meals', 'Not included')], 'note': 'Book at least 2 days ahead: Nestor needs time to prepare the horses and mules. Some riding experience helps; if in doubt, message us.', 'inc': ['Horse or mule with saddle', 'Local guide (Nestor, in Spanish)', 'Entrance fee Valle de las Cascadas'], 'exc': ['Lunch (can be added)', 'Transport from La Piñuela (can be added, ask us)', 'Transport from Medellín (we can quote it)'], 'itin': [('About 4 hours', 'Meet Nestor near La Piñuela and saddle up. Ride into the Valle de las Cascadas, past the waterfalls and pools of the Santo Domingo river, with a stop to swim. Then ride back.')], 'gal': [('valle-a-caballo-sendero.webp', 'Rider on horseback on a sunny trail in the Valle de las Cascadas', 615, 820), ('valle-a-caballo-cielo.webp', 'Rider on a brown horse under a big sky in the Valle de las Cascadas', 615, 820), ('valle-cascada.webp', 'Tall waterfall in the Valle de las Cascadas', 548, 820)], 'before': ['Max. 8 riders per group. The price per person depends on the group size.', 'In bad weather we reschedule or offer you an alternative.', 'Want lunch in the valley? See the <a href="../valle-de-las-cascadas-a-caballo-1-dia/">full day on horseback</a>.'], 'price': 260000, 'rows': [(2, 355000), (4, 290000), (8, 260000)], 'dur': 'About 4 hours', 'from_': 'from 260,000 COP', 'sub': 'per person · group of 8 (max. 8) · prices by group size below', 'wa': "Hi, I'd like to book the half-day Valle de las Cascadas on horseback.", 'form': 'Valle de las Cascadas on horseback, half day', 'tilemeta': 'About 4 hours · max. 8 riders', 'tileprice': 'from 260,000 COP pp', 'tag': 'Half day'}, 'valle-de-las-cascadas-a-caballo-1-dia': {'title': 'Valle de las Cascadas on horseback · full day', 'h1': 'Valle de las Cascadas on horseback, full day', 'short': 'Valle de las Cascadas on horseback · full day', 'desc': 'A full day on horseback to the waterfalls of the Valle de las Cascadas with Nestor, a local guide, with lunch in the valley. Transport can be added.', 'hero': ('valle-a-caballo-selva.webp', 'Rider on a white horse on a forest trail in Cocorná', 820, 615), 'lvl': 2, 'lead': 'A full day on horseback through the Santo Domingo river valley to the waterfalls, with Nestor, a local guide who knows every trail. Lunch in the valley is included.', 'facts': [('Duration', 'Full day'), ('Group', 'Max. 8 riders'), ('Guide', 'Nestor (in Spanish)'), ('Meals', 'Lunch')], 'note': 'Book at least 2 days ahead: Nestor needs time to prepare the horses and mules. Some riding experience helps; if in doubt, message us.', 'inc': ['Horse or mule with saddle', 'Local guide (Nestor, in Spanish)', 'Lunch in the valley', 'Entrance fee Valle de las Cascadas'], 'exc': ['Transport from La Piñuela (can be added, ask us)', 'Transport from Medellín (we can quote it)', 'Drinks and personal expenses'], 'itin': [('Full day', 'Meet Nestor near La Piñuela and saddle up. Ride into the Valle de las Cascadas, past the waterfalls and pools of the Santo Domingo river, with time to swim. Lunch in the valley, then ride back in the afternoon.')], 'gal': [('valle-a-caballo-sendero.webp', 'Rider on horseback on a sunny trail in the Valle de las Cascadas', 615, 820), ('valle-a-caballo-cielo.webp', 'Rider on a brown horse under a big sky in the Valle de las Cascadas', 615, 820), ('valle-cascada.webp', 'Tall waterfall in the Valle de las Cascadas', 548, 820)], 'before': ['Max. 8 riders per group. The price per person depends on the group size.', 'In bad weather we reschedule or offer you an alternative.', 'Prefer to walk? <a href="../valle-de-las-cascadas-1-dia/">See the 1-day hike</a>.'], 'price': 300000, 'rows': [(2, 415000), (4, 340000), (8, 300000)], 'dur': 'Full day', 'from_': 'from 300,000 COP', 'sub': 'per person · group of 8 (max. 8) · prices by group size below', 'wa': "Hi, I'd like to book the full-day Valle de las Cascadas on horseback.", 'form': 'Valle de las Cascadas on horseback, full day', 'tilemeta': 'Full day · lunch included', 'tileprice': 'from 300,000 COP pp', 'tag': 'Full day'}, 'valle-de-las-cascadas-a-caballo-2-dias': {'title': 'Valle de las Cascadas on horseback · 2 days', 'h1': 'Valle de las Cascadas on horseback, 2 days', 'short': 'Valle de las Cascadas on horseback · 2 days', 'desc': 'Two days on horseback in the Valle de las Cascadas with Nestor: waterfalls, river pools and a night at a family farm in the valley. Meals included.', 'hero': ('valle-a-caballo-guia.webp', 'Local guide on horseback on a jungle trail in the Valle de las Cascadas', 960, 720), 'lvl': 2, 'lead': 'Two days on horseback in the Valle de las Cascadas. You ride with Nestor to the waterfalls of the Santo Domingo river, sleep at a family farm in the valley and ride back the next day, without rushing.', 'facts': [('Duration', '2 days / 1 night'), ('Group', 'Max. 8 riders'), ('Guide', 'Nestor (in Spanish)'), ('Night', 'Family farm')], 'note': 'Book at least 2 days ahead: Nestor needs time to prepare the horses and mules. Some riding experience helps; if in doubt, message us.', 'inc': ['Horse or mule with saddle, both days', 'Local guide (Nestor, in Spanish)', 'Night at a family farm in the valley', 'Lunch, dinner, breakfast and lunch', 'Entrance fee Valle de las Cascadas'], 'exc': ['Transport from La Piñuela (can be added, ask us)', 'Transport from Medellín (we can quote it)', 'Drinks and personal expenses'], 'itin': [('Day 1', 'Meet Nestor near La Piñuela and saddle up. Ride into the Valle de las Cascadas, with stops at waterfalls and pools to swim. Lunch in the valley, then on to the family farm where you sleep. Dinner at the farm.'), ('Day 2', 'Breakfast at the farm and a quiet morning in the valley. After lunch, ride back.')], 'gal': [('valle-a-caballo-sendero.webp', 'Rider on horseback on a sunny trail in the Valle de las Cascadas', 615, 820), ('valle-a-caballo-cielo.webp', 'Rider on a brown horse under a big sky in the Valle de las Cascadas', 615, 820), ('rio-montanas.webp', 'River between green mountains in Cocorná', 820, 548)], 'before': ['Max. 8 riders per group. The price per person depends on the group size.', 'In bad weather we reschedule or offer you an alternative.', 'Prefer to walk? <a href="../valle-de-las-cascadas-2-dias/">See the 2-day hike</a>.'], 'price': 720000, 'rows': [(2, 1045000), (4, 825000), (8, 720000)], 'dur': '2 days / 1 night', 'from_': 'from 720,000 COP', 'sub': 'per person · group of 8 (max. 8) · prices by group size below', 'wa': "Hi, I'd like to book the 2-day Valle de las Cascadas on horseback.", 'form': 'Valle de las Cascadas on horseback, 2 days', 'tilemeta': '2 days / 1 night · max. 8 riders', 'tileprice': 'from 720,000 COP pp', 'tag': '2 days'}}}, 'es': {'cat': 'A caballo', 'catdesc': 'Cabalga en vez de caminar: el Valle de las Cascadas a caballo con Nestor, de medio día a dos días, o una cabalgata tranquila por el campo.', 'hike1': 'Valle de las Cascadas, 1 día (caminata)', 'cab': 'Cabalgata por el campo', 'also': '¿Prefieres cabalgar en vez de caminar? Este plan también se puede hacer a caballo.', 'alsolink': 'Ver la versión a caballo', 'pages': {'valle-de-las-cascadas-a-caballo-medio-dia': {'title': 'Valle de las Cascadas a caballo · medio día', 'h1': 'Valle de las Cascadas a caballo, medio día', 'short': 'Valle de las Cascadas a caballo · medio día', 'desc': 'Unas cuatro horas a caballo hasta las cascadas del Valle de las Cascadas con Nestor, guía local del valle. Almuerzo y transporte opcionales.', 'hero': ('valle-a-caballo-ladera.webp', 'Jinete en un caballo blanco en una ladera verde del Valle de las Cascadas', 960, 720), 'lvl': 2, 'lead': 'Unas cuatro horas a caballo por el cañón del río Santo Domingo hasta las cascadas, con Nestor, un guía local que conoce cada sendero. La forma más fácil de conocer el Valle de las Cascadas si tienes poco tiempo.', 'facts': [('Duración', 'Unas 4 horas'), ('Grupo', 'Máx. 8 jinetes'), ('Guía', 'Nestor (en español)'), ('Comidas', 'No incluidas')], 'note': 'Reserva con al menos 2 días de anticipación: Nestor necesita tiempo para preparar los caballos y las mulas. Ayuda tener algo de experiencia montando; ante la duda, escríbenos.', 'inc': ['Caballo o mula con montura', 'Guía local (Nestor, en español)', 'Entrada al Valle de las Cascadas'], 'exc': ['Almuerzo (se puede agregar)', 'Transporte desde La Piñuela (se puede agregar, pregúntanos)', 'Transporte desde Medellín (lo cotizamos si quieres)'], 'itin': [('Unas 4 horas', 'Encuentro con Nestor cerca de La Piñuela y a ensillar. Cabalgata hacia el Valle de las Cascadas, entre las cascadas y pozas del río Santo Domingo, con una parada para nadar. Luego regreso a caballo.')], 'gal': [('valle-a-caballo-sendero.webp', 'Jinete a caballo en un sendero soleado del Valle de las Cascadas', 615, 820), ('valle-a-caballo-cielo.webp', 'Jinete en un caballo café bajo un gran cielo en el Valle de las Cascadas', 615, 820), ('valle-cascada.webp', 'Cascada alta en el Valle de las Cascadas', 548, 820)], 'before': ['Máximo 8 jinetes por grupo. El precio por persona depende del tamaño del grupo.', 'Con mal tiempo reprogramamos o te ofrecemos una alternativa.', '¿Quieres almorzar en el valle? Mira el <a href="../valle-de-las-cascadas-a-caballo-1-dia/">día completo a caballo</a>.'], 'price': 260000, 'rows': [(2, 355000), (4, 290000), (8, 260000)], 'dur': 'Unas 4 horas', 'from_': 'desde 260.000 COP', 'sub': 'por persona · grupo de 8 (máx. 8) · precio por tamaño de grupo abajo', 'wa': 'Hola, quiero reservar el Valle de las Cascadas a caballo de medio día.', 'form': 'Valle de las Cascadas a caballo, medio día', 'tilemeta': 'Unas 4 horas · máx. 8 jinetes', 'tileprice': 'desde 260.000 COP pp', 'tag': 'Medio día'}, 'valle-de-las-cascadas-a-caballo-1-dia': {'title': 'Valle de las Cascadas a caballo · día completo', 'h1': 'Valle de las Cascadas a caballo, día completo', 'short': 'Valle de las Cascadas a caballo · día completo', 'desc': 'Un día completo a caballo hasta las cascadas del Valle de las Cascadas con Nestor, guía local, con almuerzo en el valle. Transporte opcional.', 'hero': ('valle-a-caballo-selva.webp', 'Jinete en un caballo blanco en un sendero de bosque en Cocorná', 820, 615), 'lvl': 2, 'lead': 'Un día completo a caballo por el cañón del río Santo Domingo hasta las cascadas, con Nestor, un guía local que conoce cada sendero. Incluye almuerzo en el valle.', 'facts': [('Duración', 'Día completo'), ('Grupo', 'Máx. 8 jinetes'), ('Guía', 'Nestor (en español)'), ('Comidas', 'Almuerzo')], 'note': 'Reserva con al menos 2 días de anticipación: Nestor necesita tiempo para preparar los caballos y las mulas. Ayuda tener algo de experiencia montando; ante la duda, escríbenos.', 'inc': ['Caballo o mula con montura', 'Guía local (Nestor, en español)', 'Almuerzo en el valle', 'Entrada al Valle de las Cascadas'], 'exc': ['Transporte desde La Piñuela (se puede agregar, pregúntanos)', 'Transporte desde Medellín (lo cotizamos si quieres)', 'Bebidas y gastos personales'], 'itin': [('Día completo', 'Encuentro con Nestor cerca de La Piñuela y a ensillar. Cabalgata hacia el Valle de las Cascadas, entre las cascadas y pozas del río Santo Domingo, con tiempo para nadar. Almuerzo en el valle y regreso a caballo por la tarde.')], 'gal': [('valle-a-caballo-sendero.webp', 'Jinete a caballo en un sendero soleado del Valle de las Cascadas', 615, 820), ('valle-a-caballo-cielo.webp', 'Jinete en un caballo café bajo un gran cielo en el Valle de las Cascadas', 615, 820), ('valle-cascada.webp', 'Cascada alta en el Valle de las Cascadas', 548, 820)], 'before': ['Máximo 8 jinetes por grupo. El precio por persona depende del tamaño del grupo.', 'Con mal tiempo reprogramamos o te ofrecemos una alternativa.', '¿Prefieres caminar? <a href="../valle-de-las-cascadas-1-dia/">Mira la caminata de 1 día</a>.'], 'price': 300000, 'rows': [(2, 415000), (4, 340000), (8, 300000)], 'dur': 'Día completo', 'from_': 'desde 300.000 COP', 'sub': 'por persona · grupo de 8 (máx. 8) · precio por tamaño de grupo abajo', 'wa': 'Hola, quiero reservar el Valle de las Cascadas a caballo de día completo.', 'form': 'Valle de las Cascadas a caballo, día completo', 'tilemeta': 'Día completo · almuerzo incluido', 'tileprice': 'desde 300.000 COP pp', 'tag': 'Día completo'}, 'valle-de-las-cascadas-a-caballo-2-dias': {'title': 'Valle de las Cascadas a caballo · 2 días', 'h1': 'Valle de las Cascadas a caballo, 2 días', 'short': 'Valle de las Cascadas a caballo · 2 días', 'desc': 'Dos días a caballo en el Valle de las Cascadas con Nestor: cascadas, pozas del río y una noche en una finca campesina del valle. Comidas incluidas.', 'hero': ('valle-a-caballo-guia.webp', 'Guía local a caballo en un sendero de selva del Valle de las Cascadas', 960, 720), 'lvl': 2, 'lead': 'Dos días a caballo en el Valle de las Cascadas. Cabalgas con Nestor hasta las cascadas del río Santo Domingo, duermes en una finca campesina del valle y regresas al día siguiente, sin afán.', 'facts': [('Duración', '2 días / 1 noche'), ('Grupo', 'Máx. 8 jinetes'), ('Guía', 'Nestor (en español)'), ('Noche', 'Finca campesina')], 'note': 'Reserva con al menos 2 días de anticipación: Nestor necesita tiempo para preparar los caballos y las mulas. Ayuda tener algo de experiencia montando; ante la duda, escríbenos.', 'inc': ['Caballo o mula con montura, los dos días', 'Guía local (Nestor, en español)', 'Noche en una finca campesina del valle', 'Almuerzo, cena, desayuno y almuerzo', 'Entrada al Valle de las Cascadas'], 'exc': ['Transporte desde La Piñuela (se puede agregar, pregúntanos)', 'Transporte desde Medellín (lo cotizamos si quieres)', 'Bebidas y gastos personales'], 'itin': [('Día 1', 'Encuentro con Nestor cerca de La Piñuela y a ensillar. Cabalgata hacia el Valle de las Cascadas, con paradas en cascadas y pozas para nadar. Almuerzo en el valle y luego a la finca campesina donde duermes. Cena en la finca.'), ('Día 2', 'Desayuno en la finca y una mañana tranquila en el valle. Después del almuerzo, regreso a caballo.')], 'gal': [('valle-a-caballo-sendero.webp', 'Jinete a caballo en un sendero soleado del Valle de las Cascadas', 615, 820), ('valle-a-caballo-cielo.webp', 'Jinete en un caballo café bajo un gran cielo en el Valle de las Cascadas', 615, 820), ('rio-montanas.webp', 'Río entre montañas verdes en Cocorná', 820, 548)], 'before': ['Máximo 8 jinetes por grupo. El precio por persona depende del tamaño del grupo.', 'Con mal tiempo reprogramamos o te ofrecemos una alternativa.', '¿Prefieres caminar? <a href="../valle-de-las-cascadas-2-dias/">Mira la caminata de 2 días</a>.'], 'price': 720000, 'rows': [(2, 1045000), (4, 825000), (8, 720000)], 'dur': '2 días / 1 noche', 'from_': 'desde 720.000 COP', 'sub': 'por persona · grupo de 8 (máx. 8) · precio por tamaño de grupo abajo', 'wa': 'Hola, quiero reservar el Valle de las Cascadas a caballo de 2 días.', 'form': 'Valle de las Cascadas a caballo, 2 días', 'tilemeta': '2 días / 1 noche · máx. 8 jinetes', 'tileprice': 'desde 720.000 COP pp', 'tag': '2 días'}}}}
L = {'en': dict(home='Home', exp='Expeditions', inc="What's included", exc='Not included', it='Itinerary', start='Start', fin='Finish', bb='Before you book',
                price='Price', bygroup='Price per person by group size', ppl='people', tax='Prices for international travellers. Colombian residents: +19% IVA. Private transfer from Medellín: +850,000 COP per vehicle, each way.',
                host='Your guide', st='Start time', stv='arranged depending on the date', du='Duration', book='Book on WhatsApp', bform='Booking form',
                dep='50% deposit to confirm. Free cancellation up to 3 days before.', ask='Ask for the price', asksub='private tour · max. 8 riders · message us on WhatsApp',
                other='Other experiences', all='See all', mbook='Book'),
     'es': dict(home='Inicio', exp='Expediciones', inc='Qué incluye', exc='No incluye', it='Itinerario', start='Salida', fin='Llegada', bb='Antes de reservar',
                price='Precio', bygroup='Precio por persona según el grupo', ppl='personas', tax='Precios para viajeros internacionales. Residentes en Colombia: +19% IVA. Traslado privado desde Medellín: +850.000 COP por vehículo, por trayecto.',
                host='Tu guía', st='Hora de inicio', stv='a coordinar según la fecha', du='Duración', book='Reservar por WhatsApp', bform='Formulario de reserva',
                dep='Depósito del 50% para confirmar. Cancelación gratis hasta 3 días antes.', ask='Consulta el precio', asksub='tour privado · máx. 8 jinetes · escríbenos por WhatsApp',
                other='Otras experiencias', all='Ver todas', mbook='Reservar')}

def money(v, l):
    s = f'{v:,}'
    return (s if l == 'en' else s.replace(',', '.')) + ' COP'

def horse_tiles(l, href_pre, img_pre, skip=None):
    c = P[l]; out = []
    for slug, d in c['pages'].items():
        if slug == skip: continue
        out.append(tile(l, f'{href_pre}expediciones/{slug}/', img_pre + d['hero'][0], d['hero'][1], d['hero'][2], d['hero'][3], d['tilemeta'], d['short'], d['lvl'], d['tileprice'], d['tag'], ('La Piñuela', 'La Piñuela')))
    cabmeta = '1, 2 or 3 days' if l == 'en' else '1, 2 o 3 días'
    cabprice = 'from 470,000 COP pp' if l == 'en' else 'desde 470.000 COP pp'
    calt = 'Smiling rider on a white horse on a country trail in Cocorná' if l == 'en' else 'Jinete sonriente en un caballo blanco en un camino rural de Cocorná'
    if skip != 'cabalgata':
        out.append(tile(l, f'{href_pre}expediciones/cabalgata/', img_pre + 'cabalgata-sendero.webp', calt, 615, 820, cabmeta, c['cab'], 2, cabprice))
    return out

def build_page(l, slug, d):
    t = L[l]; c = P[l]
    src = f'{R}/expediciones/valle-de-las-cascadas-1-dia/index.html' if l == 'en' else f'{R}/es/expediciones/valle-de-las-cascadas-1-dia/index.html'
    h = open(src).read()
    img = '../../img/' if l == 'en' else '../../../img/'
    url = BASE + ('' if l == 'en' else 'es/') + f'expediciones/{slug}/'
    h = h.replace('valle-de-las-cascadas-1-dia/', f'{slug}/')   # canonical, hreflang, og:url, lang switches
    ttl = d['title'] + ' · Wilder Cocorná'
    h = re.sub(r'<title>.*?</title>', f'<title>{ttl}</title>', h, count=1)
    esc = d['desc'].replace("'", '&#x27;')
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc}">', h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{ttl}">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc}">', h, count=1)
    trip = {"@context": "https://schema.org", "@type": "TouristTrip", "name": d['h1'], "description": d['desc'], "url": url,
            "image": BASE + 'img/' + d['hero'][0], "touristType": c['cat'], "provider": {"@id": "https://wildercocorna.com/#org"}}
    if d['price']:
        trip['offers'] = {"@type": "Offer", "price": str(d['price']), "priceCurrency": "COP", "availability": "https://schema.org/InStock", "url": url}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t['home'], "item": BASE + ('' if l == 'en' else 'es/')},
        {"@type": "ListItem", "position": 2, "name": t['exp'], "item": BASE + ('' if l == 'en' else 'es/') + 'expediciones/'},
        {"@type": "ListItem", "position": 3, "name": d['h1']}]}
    h = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "TouristTrip".*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(trip, ensure_ascii=False) + '</script>', h, count=1, flags=re.S)
    h = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "BreadcrumbList".*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(bc, ensure_ascii=False) + '</script>', h, count=1, flags=re.S)
    facts = ''.join(f'<div><span class="fk">{k}</span><b>{v}</b></div>' for k, v in d['facts'])
    itin = ''.join(f'<li><span class="tl-k">{k}</span><p>{v}</p></li>' for k, v in d['itin'])
    gal = ''.join(f'<img decoding="async" src="{img}{f}" alt="{a}" loading="lazy" width="{w}" height="{hh}">' for f, a, w, hh in d['gal'])
    wa = WA + urllib.parse.quote(d['wa'])
    if d['price']:
        rows = ''.join(f'<div class="aside-row" style="padding:.3rem 0"><span class="fk">{n} {t["ppl"]}</span><b>{money(v, l)}</b></div>' for n, v in d['rows'])
        pr = f'<p class="fk">{t["price"]}</p><p class="price-big">{d["from_"]}</p><p class="small muted">{d["sub"]}</p><p class="fk" style="margin-top:1rem">{t["bygroup"]}</p>{rows}<p class="small muted">{t["tax"]}</p>'
        mb = d['from_']
    else:
        pr = f'<p class="fk">{t["price"]}</p><p class="price-big">{t["ask"]}</p><p class="small muted">{t["asksub"]}</p><p class="small muted">{t["tax"]}</p>'
        mb = t['ask']
    others = horse_tiles(l, '../../', img, skip=slug)
    hike = 'valle-de-las-cascadas-1-dia' if '1-dia' in slug else 'valle-de-las-cascadas-2-dias'
    main = f'''<main id="main">

<section class="trip-hero"><img decoding="async" src="{img}{d['hero'][0]}" alt="{d['hero'][1]}" fetchpriority="high" width="{d['hero'][2]}" height="{d['hero'][3]}">
 <div class="th-in wrap"><p class="crumbs light"><a href="../../">{t['home']}</a> / <a href="../../expediciones/">{t['exp']}</a> / <a href="../../expediciones/#caballo">{c['cat']}</a></p>
 <h1>{d['h1']}</h1>{lvl(d['lvl'], l)}</div></section>
<section class="wrap tpage">
 <div class="trip-grid">
  <div class="tmain">
   <p class="lead">{d['lead']}</p>
   <div class="facts">{facts}</div>
   <p class="note">{d['note']}</p>
   <section class="tsec two-cards"><div class="icard"><h2 class="as-h3">{t['inc']}</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in d['inc'])}</ul></div>
   <div class="icard muted-card"><h2 class="as-h3">{t['exc']}</h2><ul class="arrows">{''.join(f'<li>{x}</li>' for x in d['exc'])}</ul></div></section>
   <section class="tsec"><h2>{t['it']}</h2><p class="tl-from"><span>{t['start']}</span>La Piñuela</p><ol class="timeline trail">{itin}</ol><p class="tl-to"><span>{t['fin']}</span>La Piñuela</p></section>
   <section class="tsec"><div class="gallery">{gal}</div></section>
   <section class="tsec"><h2>{t['bb']}</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in d['before'])}</ul></section>
  </div>
  <aside class="aside" id="reservar">
   {pr}<div class="aside-row"><span class="fk">{t['host']}</span><b>Nestor ({'in Spanish' if l == 'en' else 'en español'})</b></div>
   <div class="aside-row"><span class="fk">{t['st']}</span><b>{t['stv']}</b></div>
   <div class="aside-row"><span class="fk">{t['du']}</span><b>{d['dur']}</b></div>
   <a class="btn wa big full" href="{wa}" target="_blank" rel="noopener">{t['book']}</a>
   <a class="btn ghost full" href="../../contacto/?tour={urllib.parse.quote(d['form'])}">{t['bform']}</a>
   <p class="small muted">{t['dep']}</p>
  </aside>
 </div>
</section>
<section class="band"><div class="wrap section"><div class="between"><h2>{t['other']}</h2><a class="link" href="../../expediciones/#caballo">{t['all']} <span class="ar">→</span></a></div>
<div class="tiles">{''.join(others)}</div></div></section>
<div class="mbar"><div><b>{mb}</b><span>{d['dur']}</span></div><a class="btn wa" href="{wa}" target="_blank" rel="noopener">{t['mbook']}</a></div>
</main>'''
    h = h[:h.find('<main id="main">')] + main + h[h.find('</main>') + 7:]
    out = f'{R}/{"" if l == "en" else "es/"}expediciones/{slug}/index.html'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(h)

for l in ('en', 'es'):
    for slug, d in P[l]['pages'].items():
        build_page(l, slug, d)

# ---------- site-wide edits ----------
CAB_T = {'en': ('cabalgata-sendero.webp', 'Smiling rider on a white horse on a country trail in Cocorná', 615, 820), 'es': ('cabalgata-sendero.webp', 'Jinete sonriente en un caballo blanco en un camino rural de Cocorná', 615, 820)}
CAB_H = {'en': ('cabalgata-sendero-hero.webp', 'Rider on a white horse on a country trail in Cocorná', 960, 720), 'es': ('cabalgata-sendero-hero.webp', 'Jinete en un caballo blanco en un camino rural de Cocorná', 960, 720)}
for f in glob.glob(f'{R}/**/*.html', recursive=True):
    h = open(f).read(); o = h
    l = 'es' if os.path.relpath(f, R).startswith('es/') else 'en'
    c = P[l]
    hk = 'Hikes' if l == 'en' else 'Caminatas'
    # menu dropdown: add after Hikes
    h = re.sub(r'<li><a href="[^"]*expediciones/#caballo">[^<]*</a></li>', '', h)
    h = re.sub(r'(expediciones/#caminatas">[^<]*</a>)<a href="[^"]*expediciones/#caballo">[^<]*</a>', r'\1', h)
    h = re.sub(rf'(<a href="([^"]*)expediciones/#caminatas">{hk}</a>)', lambda m: m.group(1) + f'<a href="{m.group(2)}expediciones/#caballo">{c["cat"]}</a>', h)
    # footer expeditions list
    h = re.sub(r'(<li><a href="([^"]*)expediciones/#basecamp">[^<]*</a></li>)', lambda m: m.group(1) + f'<li><a href="{m.group(2)}expediciones/#caballo">{c["cat"]}</a></li>', h, count=1)
    # cabalgata tiles everywhere: new photo
    f_, a_, w_, h_ = CAB_T[l]
    h = re.sub(r'(<a class="tile" href="[^"]*expediciones/cabalgata/">(?:<span class="tag">[^<]*</span>)?<img decoding="async" src="[^"]*img/)[^"]+(" alt=")[^"]*(" loading="lazy" width=")\d+(" height=")\d+',
               lambda m: f'{m.group(1)}{f_}{m.group(2)}{a_}{m.group(3)}{w_}{m.group(4)}{h_}', h)
    # chips on the expeditions page
    h = re.sub(r'<a href="#caballo">[^<]*</a>', '', h)
    h = h.replace(f'<a href="#caminatas">{hk}</a>', f'<a href="#caminatas">{hk}</a><a href="#caballo">{c["cat"]}</a>')
    if h != o: open(f, 'w').write(h)

for l in ('en', 'es'):
    c = P[l]
    # expeditions overview: horse block at the end of the hikes section; cabalgata out of "campo"
    f = f'{R}/{"" if l == "en" else "es/"}expediciones/index.html'
    h = open(f).read()
    h = re.sub(r'<div class="hz-blk".*?<!--/hz-->', '', h, flags=re.S)
    img = '../img/' if l == 'en' else '../../img/'
    blk = (f'<div class="hz-blk" id="caballo"><div class="stack" style="gap:8px"><h2>{c["cat"]}</h2><p class="muted" style="max-width:640px">{c["catdesc"]}</p></div>'
           f'<div class="grid-acts">{"".join(horse_tiles(l, "../", img))}</div></div><!--/hz-->')
    i = h.find('<section id="agua"'); j = h.rfind('</div></section>', 0, i)
    h = h[:j] + blk + h[j:]
    # remove cabalgata tile from campo (only the one inside #campo)
    ci = h.find('<section id="campo"'); ce = h.find('</section>', ci)
    seg = h[ci:ce]
    seg = re.sub(r'<a class="tile" href="\.\./expediciones/cabalgata/">.*?</a>', '', seg, flags=re.S)
    seg = seg.replace('panela, coffee, cacao and horses', 'panela, coffee and cacao').replace('panela, café, cacao y caballos', 'panela, café y cacao')
    h = h[:ci] + seg + h[ce:]
    open(f, 'w').write(h)

    # cabalgata page: new category crumb, new name, drop the old "New: Valle" note, link to the Valle rides
    f = f'{R}/{"" if l == "en" else "es/"}expediciones/cabalgata/index.html'
    h = open(f).read()
    h = re.sub(r'<a href="\.\./\.\./expediciones/#(campo|caballo)">[^<]*</a></p>\n <h1>', f'<a href="../../expediciones/#caballo">{c["cat"]}</a></p>\n <h1>', h)
    h = re.sub(r'<p class="small muted">(New: a full day on horseback|Nuevo: un día completo a caballo)[^<]*</p>', '', h)
    if l == 'en':
        h = h.replace('<h1>Horseback riding, 1, 2 or 3 days</h1>', '<h1>Countryside horseback riding, 1, 2 or 3 days</h1>')
        h = h.replace('<title>Horseback riding · 1, 2 or 3 days · Wilder Cocorná</title>', '<title>Countryside horseback riding · 1, 2 or 3 days · Wilder Cocorná</title>')
        h = h.replace('content="Horseback riding · 1, 2 or 3 days · Wilder Cocorná"', 'content="Countryside horseback riding · 1, 2 or 3 days · Wilder Cocorná"')
        tip = 'Looking for the waterfalls? <a href="../valle-de-las-cascadas-a-caballo-medio-dia/">Ride to the Valle de las Cascadas</a>, from a half day to 2 days.'
    else:
        h = h.replace('<h1>Cabalgata de 1, 2 o 3 días</h1>', '<h1>Cabalgata por el campo, 1, 2 o 3 días</h1>')
        h = h.replace('<title>Cabalgata · 1, 2 o 3 días · Wilder Cocorná</title>', '<title>Cabalgata por el campo · 1, 2 o 3 días · Wilder Cocorná</title>')
        h = h.replace('content="Cabalgata · 1, 2 o 3 días · Wilder Cocorná"', 'content="Cabalgata por el campo · 1, 2 o 3 días · Wilder Cocorná"')
        tip = '¿Buscas las cascadas? <a href="../valle-de-las-cascadas-a-caballo-medio-dia/">Cabalga al Valle de las Cascadas</a>, de medio día a 2 días.'
    h = re.sub(r'<li class="hz-tip">.*?</li>', '', h)
    i = h.find('<h2>Before you book</h2>' if l == 'en' else '<h2>Antes de reservar</h2>')
    f_, a_, w_, h_ = CAB_H[l]
    h = h.replace('"image": "https://wildercocorna.com/img/mulas.webp"', f'"image": "https://wildercocorna.com/img/{f_}"')
    h = re.sub(r'(<section class="trip-hero"><img decoding="async" src="[^"]*img/)[^"]+(" alt=")[^"]*(" fetchpriority="high" width=")\d+(" height=")\d+',
               lambda m: f'{m.group(1)}{f_}{m.group(2)}{a_}{m.group(3)}{w_}{m.group(4)}{h_}', h, count=1)
    if i > 0:
        k = h.find('<ul class="ticks">', i) + len('<ul class="ticks">')
        h = h[:k] + f'<li class="hz-tip">{tip}</li>' + h[k:]
    open(f, 'w').write(h)

    # Valle hike pages: "also on horseback" note
    for hike, horse in (('valle-de-las-cascadas-1-dia', 'valle-de-las-cascadas-a-caballo-medio-dia'), ('valle-de-las-cascadas-2-dias', 'valle-de-las-cascadas-a-caballo-2-dias')):
        f = f'{R}/{"" if l == "en" else "es/"}expediciones/{hike}/index.html'
        h = open(f).read()
        h = re.sub(r'\n   <p class="note hz-note">.*?</p>', '', h)
        note = f'<p class="note hz-note">{c["also"]} <a href="../{horse}/">{c["alsolink"]} →</a></p>'
        i = h.find('<div class="facts">'); k = h.find('</div></div>', i) + len('</div></div>')
        h = h[:k] + '\n   ' + note + h[k:]
        open(f, 'w').write(h)

# sitemap
f = f'{R}/sitemap.xml'; h = open(f).read()
for slug in P['en']['pages']:
    for pre in ('', 'es/'):
        u = f'{BASE}{pre}expediciones/{slug}/'
        if u not in h:
            h = h.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>2026-12-03</lastmod></url>\n</urlset>')
open(f, 'w').write(h)

css = open(f'{R}/style.css').read()
if '.hz-blk' not in css:
    css = css.rstrip('\n') + '\n/* hz: on horseback */\n.hz-blk{margin-top:64px;display:flex;flex-direction:column;gap:24px}\n.hz-note a{font-weight:600}\n'
    open(f'{R}/style.css', 'w').write(css)
print('ok')
