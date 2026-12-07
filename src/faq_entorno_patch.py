# FAQ: new texts for "environment" and "who do I contact" (Teun, 7 dec 2026). Idempotent.
import sys
R = sys.argv[1]
ES = [
 ("Es húmedo, con lluvias frecuentes en la noche y sol fuerte durante el día. Verás fauna: monos, perezosos y aves, y también insectos, arañas y serpientes.",
  "Estás en un entorno de montaña húmedo: de día hay sol fuerte y por la noche suelen caer lluvias. Te recomendamos llevar ropa cómoda y de secado rápido, protector solar e impermeable. En la zona puedes llegar a ver fauna como monos, perezosos y aves. También hay insectos, arañas y serpientes, así que usa calzado cerrado y mira dónde pisas. El avistamiento de fauna es una probabilidad, no un hecho. Son animales silvestres y su presencia depende de la época, el clima y la suerte del momento, por lo que no podemos garantizar que los verás."),
 ("Nuestro equipo te acompaña por WhatsApp (+57 300 080 7727).",
  "Nuestro equipo te acompaña durante el recorrido o por WhatsApp, de acuerdo con las condiciones de tu reserva. Si tienes cualquier duda o imprevisto, escríbenos al +57 300 080 7727 y te orientamos."),
]
EN = [
 ("It's humid, with frequent rain at night and strong sun during the day. You'll see wildlife such as monkeys, sloths and birds, and also insects, spiders and snakes.",
  "You're in a humid mountain environment: strong sun during the day and rain is common at night. Bring comfortable, quick-dry clothes, sunscreen and a rain jacket. In the area you may see wildlife such as monkeys, sloths and birds. There are also insects, spiders and snakes, so wear closed shoes and watch where you step. Seeing wildlife is a chance, not a promise. These are wild animals and whether they show up depends on the season, the weather and a bit of luck, so we can't guarantee you'll see them."),
 ("Our team is with you on WhatsApp (+57 300 080 7727).",
  "Our team is with you during the tour or on WhatsApp, depending on the conditions of your booking. If you have any question or something unexpected comes up, message us at +57 300 080 7727 and we'll help you out."),
]
for f, pairs in ((R + '/es/preguntas-frecuentes/index.html', ES), (R + '/preguntas-frecuentes/index.html', EN)):
    h = open(f).read(); o = h
    for a, b in pairs: h = h.replace(a, b)
    if h != o: open(f, 'w').write(h); print('changed', f)
# visible answer split in two paragraphs (schema keeps one string)
for f, a in ((R + '/es/preguntas-frecuentes/index.html', 'protector solar e impermeable. En la zona'), (R + '/preguntas-frecuentes/index.html', 'sunscreen and a rain jacket. In the area')):
    t = open(f).read(); i = t.find('<details'); x, y = a.split('. ', 1)
    nb = t[i:].replace(a, x + '.</p><p>' + y, 1)
    if nb != t[i:]: open(f, 'w').write(t[:i] + nb)
