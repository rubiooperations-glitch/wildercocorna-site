# Valle hikes + Teta + Valle on horseback: one pick-up point for everything (La Piñuela, 4x4 to La Vega included).
# Prices from Prijsdatabase 2027 (16 Dec 2026): 1 car for 2-4 people (2 x 100,000), 2 cars for 5-8, chiva from 9.
# The Spanish-guide option on the Valle 1-day page now also starts in La Piñuela with the 4x4 included.
# Idempotent. Usage: python3 src/valle_4x4_patch.py site
# NB (19 Dec 2026): start is now Cascadia Cocorná for Valle 1/2/3 + Teta: always run src/start_cascadia_patch.py after this script.
import sys, glob, re
R = sys.argv[1]
P = {
 'valle-de-las-cascadas-1-dia': ({2: 475000, 4: 375000, 8: 305000, 12: 265000, 16: 235000, 20: 215000},
                                 {2: 495000, 4: 310000, 8: 270000, 12: 265000, 16: 235000, 20: 215000}),
 'teta-de-la-vieja': ({2: 475000, 4: 375000, 8: 305000, 12: 265000, 16: 235000, 20: 215000},
                      {2: 495000, 4: 310000, 8: 270000, 12: 265000, 16: 235000, 20: 215000}),
 'valle-de-las-cascadas-2-dias': ({2: 995000, 4: 735000, 8: 595000, 12: 525000, 16: 470000, 20: 430000},
                                  {2: 1015000, 4: 650000, 8: 520000, 12: 515000, 16: 470000, 20: 430000}),
 'valle-de-las-cascadas-3-dias': ({2: 1515000, 4: 1100000, 8: 880000, 12: 805000, 16: 725000, 20: 680000},
                                  {2: 1535000, 4: 1015000, 8: 805000, 12: 790000, 16: 725000, 20: 680000}),
 'valle-de-las-cascadas-a-caballo-1-dia': ({2: 425000, 4: 350000, 8: 310000}, {2: 635000, 4: 440000, 8: 395000}),
 'valle-de-las-cascadas-a-caballo-medio-dia': ({2: 365000, 4: 300000, 8: 270000}, {2: 565000, 4: 385000, 8: 355000}),
}
ES_OPT = {2: 445000, 4: 290000, 8: 260000, 12: 260000, 16: 230000, 20: 210000}
HORSE = ('valle-de-las-cascadas-a-caballo-1-dia', 'valle-de-las-cascadas-a-caballo-2-dias',
         'valle-de-las-cascadas-a-caballo-medio-dia', 'valle-de-las-cascadas-1-dia', 'valle-de-las-cascadas-2-dias',
         'valle-de-las-cascadas-3-dias', 'teta-de-la-vieja')
TXT = [  # (old, new) text replacements on the horseback pages
 ('<li>Transport from La Piñuela (can be added, ask us)</li>', ''),
 ('<li>Transporte desde La Piñuela (se puede agregar, pregúntanos)</li>', ''),
 ('Lunch and transport can be added.', '4x4 from La Piñuela included; lunch can be added.'),
 ('Transport can be added.', '4x4 from La Piñuela included.'),
 ('Almuerzo y transporte opcionales.', '4x4 desde La Piñuela incluido; almuerzo opcional.'),
 ('Transporte opcional.', '4x4 desde La Piñuela incluido.'),
 ('Meet Nestor near La Piñuela and saddle up.', 'Pick-up by 4x4 in La Piñuela and a short ride to La Vega, where Nestor and the horses are waiting.'),
 ('<li>Transport to the starting point (we can quote it)</li>', '<li>Transport from Medellín to La Piñuela (we can quote it)</li>'),
 ('<li>Transporte hasta el punto de partida (lo cotizamos si quieres)</li>', '<li>Transporte desde Medellín hasta La Piñuela (lo cotizamos si quieres)</li>'),
 ('Encuentro con Nestor cerca de La Piñuela y a ensillar.', 'Te recogemos en 4x4 en La Piñuela y vamos a La Vega, donde te esperan Nestor y los caballos.'),
]
INC_EN = '<li>4x4 La Piñuela – La Vega and back</li>'
INC_ES = '<li>4x4 La Piñuela – La Vega, ida y vuelta</li>'

def fmt(n, es): s = f'{n:,}'; return s.replace(',', '.') if es else s

def opt_block(es):
    rows = ''.join(
        f'<div class="aside-row" style="padding:.3rem 0"><span class="fk">{g} {"personas" if es else "people"}</span><b>{fmt(v, es)} COP</b></div>'
        for g, v in ES_OPT.items())
    if es:
        head = 'Opción con guía en español'
        txt = 'Guía local que solo habla español. Misma ruta, con recogida en La Piñuela y 4x4 hasta La Vega. Incluye guía, 4x4, entrada, seguro y almuerzo. Precio por persona:'
    else:
        head = 'Option with a Spanish-speaking guide'
        txt = 'Local guide who speaks Spanish only. Same route, with pick-up in La Piñuela and the 4x4 to La Vega. Includes guide, 4x4, entrance, insurance and lunch. Price per person:'
    return (f'<div class="es-opt" data-v="2" style="margin-top:1.2rem;padding-top:1rem;border-top:1px solid rgba(0,0,0,.12)">'
            f'<p class="fk">{head}</p><p class="small muted">{txt}</p>{rows}</div>')

n_files = 0
for f in glob.glob(R + '/**/*.html', recursive=True):
    ff = f.replace('\\', '/')
    es = '/es/' in ff
    h = o = open(f).read()
    is_valle1 = ff.endswith('/expediciones/valle-de-las-cascadas-1-dia/index.html')
    if is_valle1 and 'data-v="2"' not in h:
        h = re.sub(r'<div class="es-opt".*?</div></div>', '', h, count=1, flags=re.S)  # old block (rows end with </div></div>)
        h = re.sub(r'<div class="es-opt".*?(?=<div class="aside-row"><span class="fk">)', '', h, count=1, flags=re.S)
    for slug, (old, new) in P.items():
        lo, ln = old[8], new[8]
        def tile(m):
            return m.group(0).replace(f'{fmt(lo, es)} COP', f'{fmt(ln, es)} COP')
        h = re.sub(r'<a [^>]*href="[^"]*' + slug + r'/"[^>]*>.*?</a>', tile, h, flags=re.S)
        if ff.endswith(f'/expediciones/{slug}/index.html'):
            for g in old:
                h = re.sub(r'(\b' + str(g) + r' (?:people|personas)</span><b>)' + re.escape(fmt(old[g], es)) + ' COP',
                           r'\g<1>' + fmt(new[g], es) + ' COP', h, count=1)
            h = h.replace(f'"price": "{lo}"', f'"price": "{ln}"')
            for w in ('from ', 'desde ', 'From ', 'Desde '):
                h = h.replace(f'<p class="price-big">{w}{fmt(lo, es)} COP', f'<p class="price-big">{w}{fmt(ln, es)} COP')
                h = h.replace(f'<b>{w}{fmt(lo, es)} COP</b>', f'<b>{w}{fmt(ln, es)} COP</b>')
    if is_valle1 and 'data-v="2"' not in h:
        anchor = ('Precios para viajeros internacionales.' if es else 'Prices for international travellers.')
        i = h.find(anchor)
        if i < 0: sys.exit('anchor not found in ' + f)
        j = h.find('</p>', i) + 4
        h = h[:j] + opt_block(es) + h[j:]
    if any(ff.endswith(f'/expediciones/{s}/index.html') for s in HORSE):
        for a, b in TXT:
            h = h.replace(a, b)
        inc = INC_ES if es else INC_EN
        if inc not in h:
            h = re.sub(r'(<ul class="ticks">.*?)(</ul>)', lambda m: m.group(1) + inc + m.group(2), h, count=1, flags=re.S)
    if h != o: open(f, 'w').write(h); n_files += 1
print(n_files, 'files changed')
