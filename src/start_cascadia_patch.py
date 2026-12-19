"""Valle de las Cascadas 1/2/3 days + Teta de la Vieja: start = Cascadia Cocorná,
4x4 from Cascadia to the start of the trail (Teun, 19 Dec 2026). EN + ES. Idempotent."""
import re, glob, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else 'site'
C = 'Cascadia Cocorná'
SLUGS = ['valle-de-las-cascadas-1-dia', 'valle-de-las-cascadas-2-dias', 'valle-de-las-cascadas-3-dias', 'teta-de-la-vieja']
R = [  # EN
 ('8:00 a.m. 4x4 pick-up in La Piñuela and drive to La Vega, the start of the trail.', f'8:00 a.m. 4x4 from {C} to the start of the trail.'),
 ('In the afternoon, hike back and 4x4 to La Piñuela.', f'In the afternoon, hike back and 4x4 to {C}.'),
 ('Same route, with pick-up in La Piñuela and the 4x4 to La Vega.', f'Same route, with the 4x4 from {C} to the start of the trail.'),
 ('4x4 La Piñuela – La Vega, round trip', f'4x4 {C} – start of the trail, round trip'),
 ('4x4 La Piñuela – La Vega and back', f'4x4 {C} – start of the trail and back'),
 ('8:00 a.m. 4x4 pick-up in La Piñuela.', f'8:00 a.m. 4x4 from {C} to the start of the trail.'),
 ('a 4x4 back to La Piñuela.', f'a 4x4 back to {C}.'),
 ('Starts in La Piñuela, ends in La Piñuela', f'Starts and ends at {C}'),
 ('Transport from Medellín to La Piñuela', f'Transport from Medellín to {C}'),
 ('8:00 a.m., La Piñuela', f'8:00 a.m., {C}'),
 ('<span>Start</span>La Piñuela', f'<span>Start</span>{C}'),
 ('<span>Finish</span>La Piñuela', f'<span>Finish</span>{C}'),
 # ES
 ('8:00 a.m. recogida en 4x4 en La Piñuela y viaje a La Vega, inicio del sendero.', f'8:00 a.m. salida en 4x4 desde {C} hasta el inicio del sendero.'),
 ('Por la tarde, caminata de regreso y 4x4 a La Piñuela.', f'Por la tarde, caminata de regreso y 4x4 a {C}.'),
 ('Misma ruta, con recogida en La Piñuela y 4x4 hasta La Vega.', f'Misma ruta, con 4x4 desde {C} hasta el inicio del sendero.'),
 ('4x4 La Piñuela – La Vega, ida y vuelta', f'4x4 {C} – inicio del sendero, ida y vuelta'),
 ('8:00 a.m. recogida en 4x4 en La Piñuela.', f'8:00 a.m. salida en 4x4 desde {C} hasta el inicio del sendero.'),
 ('4x4 de regreso a La Piñuela.', f'4x4 de regreso a {C}.'),
 ('Empieza en La Piñuela, termina en La Piñuela', f'Empieza y termina en {C}'),
 ('Transporte desde Medellín hasta La Piñuela', f'Transporte desde Medellín hasta {C}'),
 ('<span>Salida</span>La Piñuela', f'<span>Salida</span>{C}'),
 ('<span>Llegada</span>La Piñuela', f'<span>Llegada</span>{C}'),
]
files = []
for s in SLUGS:
    files += [f'{ROOT}/expediciones/{s}/index.html', f'{ROOT}/es/expediciones/{s}/index.html']
for f in files:
    h = o = open(f).read()
    for a, b in R: h = h.replace(a, b)
    if h != o: open(f, 'w').write(h); print('page', f)
# tiles (route from/to) of these tours anywhere on the site
tile = re.compile(r'(<a [^>]*href="[^"]*expediciones/(?:' + '|'.join(SLUGS) + r')/"[^>]*>)(.*?)(</a>)', re.S)
for f in glob.glob(f'{ROOT}/**/*.html', recursive=True):
    h = open(f).read()
    n = tile.sub(lambda m: m.group(1) + m.group(2).replace('>La Piñuela<', f'>{C}<') + m.group(3), h)
    if n != h: open(f, 'w').write(n); print('tiles', f)
