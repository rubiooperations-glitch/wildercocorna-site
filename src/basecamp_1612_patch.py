# Basecamp prices after the Valle 4x4 update (Prijsdatabase 16 Dec 2026). Idempotent. Usage: python3 src/basecamp_1612_patch.py site
import sys, glob, re
R = sys.argv[1]
P = {'basecamp-aventura': {2: (2625000, 2675000), 4: (2095000, 2110000)},
     'basecamp-naturaleza': {2: (3330000, 3380000)}}
fmt = lambda n, es: (f'{n:,}'.replace(',', '.') if es else f'{n:,}')
n = 0
for f in glob.glob(R + '/**/*.html', recursive=True):
    ff = f.replace('\\', '/'); es = '/es/' in ff
    h = o = open(f).read()
    for slug, ch in P.items():
        if 4 in ch:
            lo, ln = ch[4]
            h = re.sub(r'<a [^>]*href="[^"]*' + slug + r'/"[^>]*>.*?</a>', lambda m: m.group(0).replace(f'{fmt(lo, es)} COP', f'{fmt(ln, es)} COP'), h, flags=re.S)
        if ff.endswith(f'/expediciones/{slug}/index.html'):
            for g, (a, b) in ch.items():
                h = re.sub(r'(\b' + str(g) + r' (?:people|personas)</span><b>)' + re.escape(fmt(a, es)) + ' COP', r'\g<1>' + fmt(b, es) + ' COP', h, count=1)
            if 4 in ch:
                a, b = ch[4]
                h = h.replace(f'"price": "{a}"', f'"price": "{b}"')
                for w in ('from ', 'desde '):
                    h = h.replace(f'<p class="price-big">{w}{fmt(a, es)} COP', f'<p class="price-big">{w}{fmt(b, es)} COP').replace(f'<b>{w}{fmt(a, es)} COP</b>', f'<b>{w}{fmt(b, es)} COP</b>')
    if h != o: open(f, 'w').write(h); n += 1
print(n, 'files changed')
