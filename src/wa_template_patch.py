# WhatsApp links: add fill-in lines (date, people, how did you hear about us) to the ready-made text.
# Idempotent; run after blog.py / other patches. Usage: python3 src/wa_template_patch.py site
import sys, glob, re, urllib.parse
R = sys.argv[1]
NUM = '573000807727'
ADD = {'en': '\nDate:\nNumber of people:\nHow did you hear about us:',
       'es': '\nFecha:\nNúmero de personas:\nCómo nos conociste:'}
BARE = {'en': "Hi, I'd like to plan a trip with Wilder Cocorná.", 'es': 'Hola, quiero planear un viaje con Wilder Cocorná.'}
n = 0
for f in glob.glob(R + '/**/*.html', recursive=True):
    lang = 'es' if '/es/' in f.replace('\\', '/') else 'en'
    h = o = open(f).read()
    def withtext(m):
        txt = urllib.parse.unquote(m.group(1))
        if 'Date:' in txt or 'Fecha:' in txt: return m.group(0)
        return f'https://wa.me/{NUM}?text=' + urllib.parse.quote(txt + ADD[lang], safe='')
    h = re.sub(r'https://wa\.me/' + NUM + r'\?text=([^"\'\s&]+)(?=["])', withtext, h)
    h = re.sub(r'https://wa\.me/' + NUM + r'(?=")', lambda m: f'https://wa.me/{NUM}?text=' + urllib.parse.quote(BARE[lang] + ADD[lang], safe=''), h)
    # contact form: ask where they know us from
    if f.replace('\\', '/').endswith('/contacto/index.html') and 'name="Source"' not in h and 'name="Como nos conociste"' not in h:
        if lang == 'en':
            h = h.replace('<label>Additional comments<textarea', '<label>How did you hear about us?<input name="Source" placeholder="Google, Instagram, a friend..."></label>\n  <label>Additional comments<textarea', 1)
        else:
            h = h.replace('<label>Comentarios adicionales<textarea', '<label>Cómo nos conociste?<input name="Como nos conociste" placeholder="Google, Instagram, un amigo..."></label>\n  <label>Comentarios adicionales<textarea', 1)
    if h != o: open(f, 'w').write(h); n += 1
print(n, 'files changed')
