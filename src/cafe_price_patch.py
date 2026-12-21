"""Coffee tour (La Ventana del Café, short 3 h): public price 155,000 pp for 2-12 people,
Prijsdatabase 2027 Product cards (X-KOFFIE-SHORT, 21 Dec 2026). EN + ES: aside, mobile bar, tiles. Idempotent."""
import re, glob, sys
R = sys.argv[1] if len(sys.argv) > 1 else 'site'
SLUG = 'tour-de-cafe'
for f in glob.glob(R + '/**/*.html', recursive=True):
    ff = f.replace('\\', '/'); es = '/es/' in ff
    ask = 'Consulta el precio' if es else 'Ask for the price'
    price = 'desde 155.000 COP' if es else 'from 155,000 COP'
    h = o = open(f).read()
    h = re.sub(r'<a [^>]*href="[^"]*' + SLUG + r'/"[^>]*>.*?</a>',
               lambda m: m.group(0).replace(f'>{ask}<', f'>{price} pp<'), h, flags=re.S)
    if ff.endswith(f'/expediciones/{SLUG}/index.html'):
        old_sub = 'tour privado · escríbenos por WhatsApp' if es else 'private tour · message us on WhatsApp'
        new_sub = 'por persona · mismo precio de 2 a 12 personas' if es else 'per person · same price for 2 to 12 people'
        h = h.replace(f'<p class="price-big">{ask}</p><p class="small muted">{old_sub}', f'<p class="price-big">{price}</p><p class="small muted">{new_sub}')
        h = h.replace(f'class="mbar"><div><b>{ask}</b>', f'class="mbar"><div><b>{price}</b>')
        h = h.replace('Precio y disponibilidad según fecha y tamaño del grupo: te cotizamos por WhatsApp.', 'Disponibilidad según la fecha: escríbenos por WhatsApp.')
        h = h.replace('Price and availability depend on the date and group size: we\'ll quote you on WhatsApp.', 'Availability depends on the date: message us on WhatsApp.')
    if h != o: open(f, 'w').write(h); print(f)
