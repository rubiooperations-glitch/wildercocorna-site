# Countryside ride (cabalgata) is about 4 hours (Teun, 3 dec 2026): no more 1/2/3 days, no farm nights, no lunch.
# Idempotent. Usage: python3 src/cabalgata4h_patch.py site
import sys, glob
R = sys.argv[1]
EN = [
 ('Countryside horseback riding · 1, 2 or 3 days · Wilder Cocorná', 'Countryside horseback riding · about 4 hours · Wilder Cocorná'),
 ('"name": "Horseback riding, 1, 2 or 3 days"', '"name": "Countryside horseback riding, about 4 hours"'),
 ('<h1>Countryside horseback riding, 1, 2 or 3 days</h1>', '<h1>Countryside horseback riding, about 4 hours</h1>'),
 ('with guides who know the history of the area. Choose 1 day, or 2 or 3 days with nights at a family farm.', 'with a local guide who knows the history of the area. About four hours in the saddle, at an easy pace.'),
 ('<b>1, 2 or 3 days</b>', '<b>About 4 hours</b>'),
 ('<span>1, 2 or 3 days</span>', '<span>About 4 hours</span>'),
 ('<span class="fk">Nights</span><b>Family farm</b>', '<span class="fk">Meals</span><b>Not included</b>'),
 ('<li>Lunch every day; on 2- and 3-day rides also dinner and breakfast at the farm</li>', ''),
 ('<span class="meta">1, 2 or 3 days</span>', '<span class="meta">About 4 hours</span>'),
 ('<option>Horseback riding, 1, 2 or 3 days</option>', '<option>Countryside horseback riding, about 4 hours</option>'),
]
ES = [
 ('Cabalgata por el campo · 1, 2 o 3 días · Wilder Cocorná', 'Cabalgata por el campo · unas 4 horas · Wilder Cocorná'),
 ('"name": "Cabalgata de 1, 2 o 3 días"', '"name": "Cabalgata por el campo, unas 4 horas"'),
 ('<h1>Cabalgata por el campo, 1, 2 o 3 días</h1>', '<h1>Cabalgata por el campo, unas 4 horas</h1>'),
 ('con guías que conocen la historia de la zona. Elige 1 día, o 2 y 3 días con noches en finca campesina.', 'con un guía local que conoce la historia de la zona. Unas cuatro horas a caballo, a paso tranquilo.'),
 ('<b>1, 2 o 3 días</b>', '<b>Unas 4 horas</b>'),
 ('<span>1, 2 o 3 días</span>', '<span>Unas 4 horas</span>'),
 ('<span class="fk">Noches</span><b>Finca campesina</b>', '<span class="fk">Comidas</span><b>No incluidas</b>'),
 ('<li>Almuerzo cada día; en 2 y 3 días también cena y desayuno en la finca</li>', ''),
 ('<span class="meta">1, 2 o 3 días</span>', '<span class="meta">Unas 4 horas</span>'),
 ('<option>Cabalgata de 1, 2 o 3 días</option>', '<option>Cabalgata por el campo, unas 4 horas</option>'),
]
n = 0
for f in glob.glob(R + '/**/*.html', recursive=True):
    h = open(f).read(); o = h
    for a, b in (ES if '/es/' in f else EN) + (EN if '/es/' in f else ES):
        h = h.replace(a, b)
    if f.endswith('/expediciones/cabalgata/index.html'):
        old, new = (('<h2 class="as-h3">No incluye</h2><ul class="arrows"><li>Transporte', '<h2 class="as-h3">No incluye</h2><ul class="arrows"><li>Almuerzo (se puede agregar)</li><li>Transporte')
                    if '/es/' in f else
                    ('<h2 class="as-h3">Not included</h2><ul class="arrows"><li>Transport', '<h2 class="as-h3">Not included</h2><ul class="arrows"><li>Lunch (can be added)</li><li>Transport'))
        h = h.replace(old, new)
    if h != o: open(f, 'w').write(h); n += 1
print(n, 'files changed')
