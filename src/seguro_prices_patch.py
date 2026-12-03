# Valle hikes + Teta: public prices up after seguro 6.000 p.p. (Prijsdatabase 2027, besluit Teun 3 dec 2026).
# Idempotent. Usage: python3 src/seguro_prices_patch.py site
import sys, glob, re
R = sys.argv[1]
OLD1 = {2: 490000, 4: 380000, 8: 300000, 12: 260000, 16: 230000, 20: 210000}
NEW1 = {2: 500000, 4: 390000, 8: 310000, 12: 270000, 16: 240000, 20: 220000}
P = {
 'valle-de-las-cascadas-1-dia': (OLD1, NEW1),
 'teta-de-la-vieja': (OLD1, NEW1),
 'valle-de-las-cascadas-2-dias': ({2: 1010000, 4: 735000, 8: 590000, 12: 520000, 16: 460000, 20: 425000},
                                  {2: 1020000, 4: 750000, 8: 605000, 12: 535000, 16: 475000, 20: 435000}),
 'valle-de-las-cascadas-3-dias': ({2: 1525000, 4: 1100000, 8: 875000, 12: 800000, 16: 720000, 20: 675000},
                                  {2: 1540000, 4: 1110000, 8: 890000, 12: 810000, 16: 730000, 20: 685000}),
}
def fmt(n, es): s = f'{n:,}'; return s.replace(',', '.') if es else s
n_files = 0
for f in glob.glob(R + '/**/*.html', recursive=True):
    es = '/es/' in f.replace('\\', '/')
    h = o = open(f).read()
    for slug, (old, new) in P.items():
        lo, ln = old[8], new[8]
        # tiles linking to this product: price inside the same <a ...>...</a>
        def tile(m):
            return m.group(0).replace(f'{fmt(lo, es)} COP', f'{fmt(ln, es)} COP')
        h = re.sub(r'<a [^>]*href="[^"]*' + slug + r'/"[^>]*>.*?</a>', tile, h, flags=re.S)
        # the product page itself
        if f.replace('\\', '/').endswith(f'/expediciones/{slug}/index.html'):
            for g in old:
                h = re.sub(r'(\b' + str(g) + r' (?:people|personas)</span><b>)' + re.escape(fmt(old[g], es)) + ' COP',
                           r'\g<1>' + fmt(new[g], es) + ' COP', h)
            h = h.replace(f'"price": "{lo}"', f'"price": "{ln}"')
            for w in ('from ', 'desde ', 'From ', 'Desde '):
                h = h.replace(f'<p class="price-big">{w}{fmt(lo, es)} COP', f'<p class="price-big">{w}{fmt(ln, es)} COP')
                h = h.replace(f'<b>{w}{fmt(lo, es)} COP</b>', f'<b>{w}{fmt(ln, es)} COP</b>')
    if h != o: open(f, 'w').write(h); n_files += 1
print(n_files, 'files changed')
