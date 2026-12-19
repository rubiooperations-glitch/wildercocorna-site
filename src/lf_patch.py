# Powered by Lustrumfiesta: footer (all pages), trust block on home, agencies page, FAQ (+ FAQPage schema).
# Idempotent: removes earlier injected blocks first. Usage: python3 src/lf_patch.py site
import re, sys, json, glob, os
ROOT = sys.argv[1]
LF = 'https://lustrumfiesta.nl'
T = {
 'en': dict(
  pb='Powered by', fl='Dutch travel organiser · 11 years · 15,000 travellers to Latin America',
  k='Powered by Lustrumfiesta', h='Small and local on the trail. Big and experienced behind it.',
  p='Wilder Cocorná is powered by Lustrumfiesta, a Dutch travel organiser that has been taking groups to Latin America for 11 years. On the trail you hike with local guides and farming families. Behind the scenes you have the experience of a team that runs 300 group trips a year.',
  st=[('11','years of experience'),('15,000','travellers brought to Latin America'),('5,000','travellers a year'),('300','group trips a year')],
  vis='Visit lustrumfiesta.nl',
  ah='Backed by Lustrumfiesta',
  ap='Wilder Cocorná is powered by Lustrumfiesta, a Dutch travel organiser with 11 years of experience in Latin America. For your agency that means a local operator in Cocorná with the reliability of a large organisation behind it, and our own registration as a tour operator (RNT 309650, Rubio Operations S.A.S.).',
  fq='Who is behind Wilder Cocorná?',
  fa='Wilder Cocorná is operated by Rubio Operations S.A.S. (NIT 901.210.081-6), a registered tour operator (agencia de viajes operadora) with RNT 309650, and is powered by Lustrumfiesta, a Dutch travel organiser with 11 years of experience in Latin America. Lustrumfiesta takes 5,000 travellers on 300 group trips a year and has brought 15,000 travellers to Latin America so far. Our guides and hosts are local people from Cocorná.'),
 'es': dict(
  pb='Con el respaldo de', fl='Organizador de viajes holandés · 11 años · 15.000 viajeros a Latinoamérica',
  k='Con el respaldo de Lustrumfiesta', h='Pequeños y locales en el camino. Grandes y con experiencia detrás.',
  p='Wilder Cocorná cuenta con el respaldo de Lustrumfiesta, un organizador de viajes holandés que lleva 11 años llevando grupos a Latinoamérica. En el camino caminas con guías locales y familias campesinas. Detrás tienes la experiencia de un equipo que organiza 300 viajes en grupo al año.',
  st=[('11','años de experiencia'),('15.000','viajeros llevados a Latinoamérica'),('5.000','viajeros al año'),('300','viajes en grupo al año')],
  vis='Visita lustrumfiesta.nl',
  ah='Con el respaldo de Lustrumfiesta',
  ap='Wilder Cocorná cuenta con el respaldo de Lustrumfiesta, un organizador de viajes holandés con 11 años de experiencia en Latinoamérica. Para tu agencia significa un operador local en Cocorná con la confiabilidad de una gran organización detrás, y con nuestro propio registro como agencia de viajes operadora (RNT 309650, Rubio Operations S.A.S.).',
  fq='¿Quién está detrás de Wilder Cocorná?',
  fa='Wilder Cocorná es operado por Rubio Operations S.A.S. (NIT 901.210.081-6), agencia de viajes operadora registrada con RNT 309650, y cuenta con el respaldo de Lustrumfiesta, un organizador de viajes holandés con 11 años de experiencia en Latinoamérica. Lustrumfiesta lleva 5.000 viajeros al año en 300 viajes en grupo y ya ha llevado 15.000 viajeros a Latinoamérica. Nuestros guías y anfitriones son gente local de Cocorná.'),
}

def logo(pre, w=176):
    return f'<img class="lf-logo" src="{pre}img/lustrumfiesta-logo.png" alt="Lustrumfiesta" width="{w}" height="{round(w*55/353)}" loading="lazy" decoding="async">'

def stats(t):
    return '<ul class="lf-stats">' + ''.join(f'<li><b>{n}</b><span>{s}</span></li>' for n, s in t['st']) + '</ul>'

def card(t, pre, head, body, tag='h2'):
    return (f'<div class="lf-card"><div class="lf-top"><a class="lf-brand" href="{LF}" target="_blank" rel="noopener">'
            f'<span class="lf-pb">{t["pb"]}</span>{logo(pre)}</a></div>'
            f'<{tag}>{head}</{tag}><p>{body}</p>{stats(t)}'
            f'<a class="lf-link" href="{LF}" target="_blank" rel="noopener">{t["vis"]} <span class="ar">→</span></a></div>')

def strip(h):
    h = re.sub(r'<a class="lf-foot".*?</a>', '', h, flags=re.S)
    h = re.sub(r'\n<div class="lf-wrap">.*?<!--/lf-->', '', h, flags=re.S)
    h = re.sub(r'<details class="lf-q">.*?</details>', '', h, flags=re.S)
    return h

n = 0
for f in glob.glob(f'{ROOT}/**/*.html', recursive=True):
    h = open(f).read(); o = h
    h = strip(h)
    rel = os.path.relpath(f, ROOT)
    l = 'es' if rel.startswith('es/') else 'en'
    t = T[l]
    m = re.search(r'<footer class="site-footer">.*?class="lockup" href="([^"]*)"', h, flags=re.S)
    if m:
        home = m.group(1)                       # './' , '../' , '../../' ...
        pre = '' if home == './' else home       # prefix to site root for EN
        if l == 'es':                            # ES home is es/, so assets are one level up
            pre = os.path.relpath(ROOT, os.path.dirname(f)).replace(os.sep, '/') + '/'
            if pre == './': pre = ''
        else:
            pre = os.path.relpath(ROOT, os.path.dirname(f)).replace(os.sep, '/') + '/'
            if pre == './': pre = ''
        if rel == '404.html': pre = '/'          # 404 is served on any URL depth: absolute path
        foot = (f'<a class="lf-foot" href="{LF}" target="_blank" rel="noopener">'
                f'<span class="lf-pb">{t["pb"]}</span>{logo(pre,150)}<span class="lf-fl">{t["fl"]}</span></a>')
        # after the brand description paragraph in the first footer column
        h = re.sub(r'(<footer class="site-footer">.*?<p class="muted small">.*?</p>)', lambda x: x.group(1) + foot, h, count=1, flags=re.S)
        # home: trust card after the reviews note
        if rel in ('index.html', 'es/index.html'):
            note = 'Excerpts from the original reviews.' if l == 'en' else 'Fragmentos traducidos del original.'
            blk = f'<div class="lf-wrap">{card(t, pre, t["h"], t["p"])}</div><!--/lf-->'
            h = h.replace(f'<p class="small muted">{note}</p>', f'<p class="small muted">{note}</p>\n{blk}', 1)
        # agencies page: section before </main>
        if rel in ('agencias/index.html', 'es/agencias/index.html'):
            blk = f'<div class="lf-wrap"><section class="wrap section">{card(t, pre, t["ah"], t["ap"])}</section></div><!--/lf-->'
            h = h.replace('</main>', '\n' + blk + '</main>', 1)
        # FAQ page: extra question + schema
        if rel in ('preguntas-frecuentes/index.html', 'es/preguntas-frecuentes/index.html'):
            q = f'<details class="lf-q"><summary>{t["fq"]}</summary><p>{t["fa"]}</p></details>'
            i = h.find('<section class="wrap section narrow"><div>')
            j = h.find('</div>', i)
            h = h[:j] + q + h[j:]
            def fix(mm):
                d = json.loads(mm.group(1))
                d['mainEntity'] = [e for e in d['mainEntity'] if e['name'] != t['fq']]
                d['mainEntity'].append({'@type': 'Question', 'name': t['fq'], 'acceptedAnswer': {'@type': 'Answer', 'text': t['fa']}})
                return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
            h = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?\})</script>', fix, h, count=1, flags=re.S)
            h = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?\})</script>', fix, h, count=1, flags=re.S)
    if h != o:
        open(f, 'w').write(h); n += 1

CSS = '''
/* lf: powered by Lustrumfiesta */
.lf-foot{display:flex!important;flex-direction:column;align-items:flex-start;gap:6px;margin-top:22px;padding:14px 0 0!important;border-top:1px solid #2c2c2a;text-decoration:none!important}
.lf-foot .lf-pb{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#A5A5A0}
.lf-foot .lf-logo{width:150px;height:auto;display:block}
.lf-foot .lf-fl{font-size:13px;color:#A5A5A0;line-height:1.4}
.lf-foot:hover .lf-fl{color:#fff}
.lf-card{margin-top:36px;background:var(--green);color:#F3EDE4;border-radius:18px;padding:clamp(24px,4vw,44px);display:flex;flex-direction:column;gap:14px}
.lf-card h2,.lf-card h3{color:#fff;margin:0;max-width:22ch}
.lf-card>p{margin:0;max-width:62ch;color:#E4DED3}
.lf-top{display:flex}.lf-brand{display:inline-flex;align-items:center;gap:12px;text-decoration:none}
.lf-brand .lf-pb{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#C9C2B5}
.lf-brand .lf-logo{width:176px;height:auto;display:block}
.lf-stats{list-style:none;margin:10px 0 4px;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.lf-stats li{display:flex;flex-direction:column;gap:4px;border-top:1px solid rgba(255,255,255,.18);padding-top:12px}
.lf-stats b{font-size:clamp(28px,3.4vw,40px);line-height:1;color:var(--gold);font-weight:700}
.lf-stats span{font-size:14px;color:#D8D2C6;line-height:1.35}
.lf-link{color:#fff;font-weight:600;text-decoration:none;align-self:flex-start}.lf-link:hover{text-decoration:underline}
@media (max-width:760px){.lf-stats{grid-template-columns:1fr 1fr}.lf-brand{flex-wrap:wrap;gap:8px}}
'''
css = open(f'{ROOT}/style.css').read()
css = re.sub(r'\n/\* lf: powered by Lustrumfiesta \*/.*?@media \(max-width:760px\)\{\.lf-stats[^\n]*\n', '\n', css, flags=re.S)
open(f'{ROOT}/style.css', 'w').write(css.rstrip('\n') + '\n' + CSS)
print('pages changed:', n)
