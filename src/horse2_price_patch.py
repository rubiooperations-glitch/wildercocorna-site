"""Valle de las Cascadas on horseback, 2 days: public prices from Prijsdatabase 2027
(Price list, 19 Dec 2026): 2 pax 1,265,000 · 4 pax 945,000 · 8 pax 835,000. EN + ES, page + tiles. Idempotent."""
import re, glob, sys
R = sys.argv[1] if len(sys.argv) > 1 else 'site'
SLUG = 'valle-de-las-cascadas-a-caballo-2-dias'
PR = {2: 1265000, 4: 945000, 8: 835000}
def fmt(n, es): s = f'{n:,}'; return s.replace(',', '.') if es else s
for f in glob.glob(R + '/**/*.html', recursive=True):
    es = '/es/' in f.replace('\\', '/')
    ask = 'Consulta el precio' if es else 'Ask for the price'
    frm = 'desde' if es else 'from'
    h = o = open(f).read()
    h = re.sub(r'<a [^>]*href="[^"]*' + SLUG + r'/"[^>]*>.*?</a>',
               lambda m: m.group(0).replace(f'>{ask}<', f'>{frm} {fmt(PR[8], es)} COP pp<'), h, flags=re.S)
    if f.replace('\\', '/').endswith(f'/expediciones/{SLUG}/index.html'):
        sub = ('tour privado · máx. 8 jinetes · escríbenos por WhatsApp' if es else 'private tour · max. 8 riders · message us on WhatsApp')
        if es:
            new = (f'<p class="price-big">desde {fmt(PR[8], True)} COP</p><p class="small muted">por persona · grupo de 8 (máx. 8) · precio por tamaño de grupo abajo</p>'
                   '<p class="fk" style="margin-top:1rem">Precio por persona según el grupo</p>')
            unit = 'personas'
        else:
            new = (f'<p class="price-big">from {fmt(PR[8], False)} COP</p><p class="small muted">per person · group of 8 (max. 8) · prices by group size below</p>'
                   '<p class="fk" style="margin-top:1rem">Price per person by group size</p>')
            unit = 'people'
        new += ''.join(f'<div class="aside-row" style="padding:.3rem 0"><span class="fk">{g} {unit}</span><b>{fmt(v, es)} COP</b></div>' for g, v in PR.items())
        h = h.replace(f'class="mbar"><div><b>{ask}</b>', f'class="mbar"><div><b>{frm} {fmt(PR[8], es)} COP</b>')
        h = h.replace(f'<p class="price-big">{ask}</p><p class="small muted">{sub}</p>', new)
    if h != o: open(f, 'w').write(h); print(f)
