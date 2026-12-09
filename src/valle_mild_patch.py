# Valle hikes + Teta: milder public prices (Prijsdatabase 2027, lunch 22.000 and no guide lunch, besluit Teun 9 dec 2026)
# plus the Spanish-guide option (start La Vega, own transport) on the Valle 1-day page.
# Idempotent. Usage: python3 src/valle_mild_patch.py site
import sys, glob, re
R = sys.argv[1]
OLD1 = {2: 500000, 4: 390000, 8: 310000, 12: 270000, 16: 240000, 20: 220000}
NEW1 = {2: 475000, 4: 375000, 8: 305000, 12: 265000, 16: 235000, 20: 215000}
P = {
 'valle-de-las-cascadas-1-dia': (OLD1, NEW1),
 'teta-de-la-vieja': (OLD1, NEW1),
 'valle-de-las-cascadas-2-dias': ({2: 1020000, 4: 750000, 8: 605000, 12: 535000, 16: 475000, 20: 435000},
                                  {2: 995000, 4: 735000, 8: 595000, 12: 525000, 16: 470000, 20: 430000}),
 'valle-de-las-cascadas-3-dias': ({2: 1540000, 4: 1110000, 8: 890000, 12: 810000, 16: 730000, 20: 685000},
                                  {2: 1515000, 4: 1100000, 8: 880000, 12: 805000, 16: 725000, 20: 680000}),
}
ES_OPT = {2: 300000, 4: 250000, 8: 220000, 12: 200000, 16: 190000, 20: 180000}

def fmt(n, es): s = f'{n:,}'; return s.replace(',', '.') if es else s

def opt_block(es):
    rows = ''.join(
        f'<div class="aside-row" style="padding:.3rem 0"><span class="fk">{g} {"personas" if es else "people"}</span><b>{fmt(v, es)} COP</b></div>'
        for g, v in ES_OPT.items())
    if es:
        head = 'Opción con guía en español'
        txt = 'Guía local que solo habla español. Empiezas en La Vega y llegas por tu cuenta (sin 4x4 desde La Piñuela). Incluye guía, entrada, seguro y almuerzo. Precio por persona:'
    else:
        head = 'Option with a Spanish-speaking guide'
        txt = 'Local guide who speaks Spanish only. You start in La Vega and get there on your own (no 4x4 from La Piñuela). Includes guide, entrance, insurance and lunch. Price per person:'
    return (f'<div class="es-opt" style="margin-top:1.2rem;padding-top:1rem;border-top:1px solid rgba(0,0,0,.12)">'
            f'<p class="fk">{head}</p><p class="small muted">{txt}</p>{rows}</div>')

n_files = 0
for f in glob.glob(R + '/**/*.html', recursive=True):
    ff = f.replace('\\', '/')
    es = '/es/' in ff
    h = o = open(f).read()
    for slug, (old, new) in P.items():
        lo, ln = old[8], new[8]
        def tile(m):
            return m.group(0).replace(f'{fmt(lo, es)} COP', f'{fmt(ln, es)} COP')
        h = re.sub(r'<a [^>]*href="[^"]*' + slug + r'/"[^>]*>.*?</a>', tile, h, flags=re.S)
        if ff.endswith(f'/expediciones/{slug}/index.html'):
            for g in old:
                h = re.sub(r'(\b' + str(g) + r' (?:people|personas)</span><b>)' + re.escape(fmt(old[g], es)) + ' COP',
                           r'\g<1>' + fmt(new[g], es) + ' COP', h)
            h = h.replace(f'"price": "{lo}"', f'"price": "{ln}"')
            for w in ('from ', 'desde ', 'From ', 'Desde '):
                h = h.replace(f'<p class="price-big">{w}{fmt(lo, es)} COP', f'<p class="price-big">{w}{fmt(ln, es)} COP')
                h = h.replace(f'<b>{w}{fmt(lo, es)} COP</b>', f'<b>{w}{fmt(ln, es)} COP</b>')
    if ff.endswith('/expediciones/valle-de-las-cascadas-1-dia/index.html') and 'class="es-opt"' not in h:
        anchor = ('Precios para viajeros internacionales.' if es else 'Prices for international travellers.')
        i = h.find(anchor)
        if i < 0: sys.exit('anchor not found in ' + f)
        j = h.find('</p>', i) + 4
        h = h[:j] + opt_block(es) + h[j:]
    if h != o: open(f, 'w').write(h); n_files += 1
print(n_files, 'files changed')
