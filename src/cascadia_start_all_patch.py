"""Horse rides, FAQ, blogs, inspiration, 4x4 page: start = Cascadia Cocorná (Teun, 21 Dec 2026).
Bus fact from cascadiacocorna.com FAQ: Flota Granada towards San Francisco, stop 'La Tanga' at Cascadia's gate.
Run after start_cascadia_patch.py. EN + ES. Idempotent."""
import glob, sys
R = sys.argv[1] if len(sys.argv) > 1 else 'site'
C = 'Cascadia Cocorná'
REP = [
 # horse pages
 ('4x4 La Piñuela – La Vega and back', f'4x4 {C} – start of the trail and back'),
 ('4x4 La Piñuela – La Vega, ida y vuelta', f'4x4 {C} – inicio del sendero, ida y vuelta'),
 ('Pick-up by 4x4 in La Piñuela and a short ride to La Vega, where Nestor and the horses are waiting.',
  f'4x4 from {C} to the start of the trail, where Nestor and the horses are waiting.'),
 ('Te recogemos en 4x4 en La Piñuela y vamos a La Vega, donde te esperan Nestor y los caballos.',
  f'Salida en 4x4 desde {C} hasta el inicio del sendero, donde te esperan Nestor y los caballos.'),
 ('A full day on horseback to the waterfalls of the Valle de las Cascadas with Nestor, a local guide, with lunch in the valley. 4x4 from La Piñuela included.',
  f'A full day on horseback to the waterfalls of the Valle de las Cascadas with Nestor, with lunch in the valley. 4x4 from {C} included.'),
 ('Four hours on horseback to the waterfalls of the Valle de las Cascadas with Nestor, a local guide. 4x4 from La Piñuela included; lunch optional.',
  f'Four hours on horseback to the waterfalls of the Valle de las Cascadas with Nestor, a local guide. 4x4 from {C} included; lunch optional.'),
 ('Un día completo a caballo hasta las cascadas del Valle de las Cascadas con Nestor, guía local, con almuerzo en el valle. 4x4 desde La Piñuela incluido.',
  f'Un día completo a caballo hasta las cascadas del Valle de las Cascadas con Nestor, con almuerzo en el valle. 4x4 desde {C} incluido.'),
 ('Unas cuatro horas a caballo hasta las cascadas del Valle de las Cascadas con Nestor, guía local del valle. 4x4 desde La Piñuela incluido; almuerzo opcional.',
  f'Unas cuatro horas a caballo hasta las cascadas del Valle de las Cascadas con Nestor, guía local. 4x4 desde {C} incluido; almuerzo opcional.'),
 ('4x4 from La Piñuela included', f'4x4 from {C} included'),
 ('4x4 desde La Piñuela incluido', f'4x4 desde {C} incluido'),
 # 4x4 transport page
 ('such as La Piñuela – La Vega.', f'such as {C} – Valle de las Cascadas.'),
 ('como La Piñuela – La Vega.', f'como {C} – Valle de las Cascadas.'),
 # FAQ
 ("It depends on the activity. We often start from La Piñuela, which the Granada bus line (Medellín–San Francisco) reaches from Medellín's Terminal del Norte.",
  f"It depends on the activity. Many expeditions start at {C}. Take the Flota Granada bus from Medellín's Terminal del Norte towards San Francisco and ask the driver to drop you at La Tanga: the bus stops right at Cascadia's gate."),
 ('Depende de la actividad. Con frecuencia salimos desde La Piñuela, adonde llega la flota Granada (línea Medellín–San Francisco) desde el Terminal del Norte de Medellín.',
  f'Depende de la actividad. Muchas expediciones salen desde {C}. Toma el bus de Flota Granada en la Terminal del Norte de Medellín hacia San Francisco y pídele al conductor que te deje en La Tanga: el bus para justo en la portada de Cascadia.'),
 # blogs
 ('Start at 8:00 a.m. sharp in La Piñuela, hike down into the valley,', f'Start at 8:00 a.m. sharp at {C}, 4x4 to the trail, hike down into the valley,'),
 ('Salida a las 8:00 a.m. en punto desde La Piñuela, bajada al valle,', f'Salida a las 8:00 a.m. en punto desde {C}, 4x4 hasta el sendero, bajada al valle,'),
 ('For many of our hikes the meeting point is La Piñuela: the Flota Granada bus on the Medellín-San Francisco line stops there. Ask the driver to drop you in La Piñuela.',
  f'For many of our hikes the meeting point is {C}: the Flota Granada bus on the Medellín-San Francisco line stops right at its gate. Ask the driver to drop you at La Tanga.'),
 ('Para muchas de nuestras caminatas el punto de encuentro es La Piñuela: ahí llega la flota Granada, en la línea Medellín-San Francisco. Dile al conductor que te deje en La Piñuela.',
  f'Para muchas de nuestras caminatas el punto de encuentro es {C}: la flota Granada, en la línea Medellín-San Francisco, para justo en su portada. Dile al conductor que te deje en La Tanga.'),
 ('You start in La Piñuela and walk down country trails', f'You start at {C}, take the 4x4 to the trail and walk down country trails'),
 ('Sales de La Piñuela y bajas por caminos campesinos', f'Sales de {C} en 4x4 hasta el sendero y bajas por caminos campesinos'),
 # inspiration table + all remaining route labels (tiles, start/finish)
 ('La Piñuela or Cascadia', C), ('La Piñuela o Cascadia', C),
 ('>La Piñuela<', f'>{C}<'),
 ('Starts in La Piñuela, ends in La Piñuela', f'Starts and ends at {C}'),
 ('Empieza en La Piñuela, termina en La Piñuela', f'Empieza y termina en {C}'),
]
for f in glob.glob(R + '/**/*.html', recursive=True):
    h = o = open(f).read()
    for a, b in REP: h = h.replace(a, b)
    if h != o: open(f, 'w').write(h); print(f)
