# Valle hikes: new photo (couple at the waterfall, Teun 9 dec 2026) first in the gallery; the last of the 3 drops out. Idempotent.
import sys, re
R = sys.argv[1]
ALT = {'en': 'Two hikers at the foot of a tall waterfall in Valle de las Cascadas, Cocorná',
       'es': 'Dos caminantes al pie de una cascada alta en el Valle de las Cascadas, Cocorná'}
for slug in ('valle-de-las-cascadas-1-dia', 'valle-de-las-cascadas-2-dias', 'valle-de-las-cascadas-3-dias'):
    for lang, pre in (('en', ''), ('es', 'es/')):
        f = f'{R}/{pre}expediciones/{slug}/index.html'
        h = open(f).read()
        if 'valle-pareja-cascada.webp' in h: continue
        m = re.search(r'<div class="gallery">(.*?)</div>', h, re.S)
        imgs = re.findall(r'<img[^>]*>', m.group(1))
        new = f'<img decoding="async" src="../../{"../" if lang=="es" else ""}img/valle-pareja-cascada.webp" alt="{ALT[lang]}" loading="lazy" width="720" height="540">'
        h = h[:m.start(1)] + new + ''.join(imgs[:2]) + h[m.end(1):]
        open(f, 'w').write(h); print('updated', f)
