"""Builds the blog (index + posts, ES and EN) into site/ and adds 'Blog' to every page's menu and footer.
Run: python3 src/blog.py site"""
import re, sys, os, json, html, glob
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
from blog_content import POSTS

ROOT = sys.argv[1]
BASE = 'https://wildercocorna.com/'
T = {'es': {'home': 'Inicio', 'blog': 'Blog', 'lead': 'Guías prácticas para planear tu viaje a Cocorná: cómo llegar, cuándo ir, qué llevar y qué hacer.',
            'h1': 'Blog: guías para tu viaje a Cocorná', 'desc': 'Guías para viajar a Cocorná, Antioquia: cómo llegar desde Medellín, mejor época, qué llevar, cascadas, rafting y fincas campesinas.',
            'rel': 'Expediciones para este plan', 'cta_h': 'Planea tu viaje con nosotros', 'cta_p': 'Cuéntanos tus fechas y qué te gustaría hacer. Te respondemos por WhatsApp con una propuesta.',
            'cta_b': 'Escríbenos por WhatsApp', 'wa': 'Hola, leí el blog de Wilder Cocorná y quiero planear mi viaje.', 'more': 'Más guías',
            'read': 'Leer', 'date': '29 nov 2026', 'kicker': 'Guía', 'locale': 'es_CO'},
     'en': {'home': 'Home', 'blog': 'Blog', 'lead': 'Practical guides to plan your trip to Cocorná: how to get there, when to go, what to pack and what to do.',
            'h1': 'Blog: guides for your trip to Cocorná', 'desc': 'Guides for travelling to Cocorná, Antioquia: getting there from Medellín, best time to go, packing, waterfalls, rafting and farm stays.',
            'rel': 'Expeditions for this plan', 'cta_h': 'Plan your trip with us', 'cta_p': 'Tell us your dates and what you would like to do. We reply on WhatsApp with a proposal.',
            'cta_b': 'Message us on WhatsApp', 'wa': 'Hi, I read the Wilder Cocorná blog and would like to plan my trip.', 'more': 'More guides',
            'read': 'Read', 'date': '29 Nov 2026', 'kicker': 'Guide', 'locale': 'en_US'}}

def lp(lang, path=''):  # site-relative path for a language
    return ('es/' if lang == 'es' else '') + path

def shell(tpl_file, old, new, lang, title, desc, main, ld, img=None):
    s = open(tpl_file).read()
    s = s.replace(old, new)
    s = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)} · Wilder Cocorná</title>', s, 1)
    for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        s = re.sub(rf'(<meta {k} content=")[^"]*"', lambda m: m.group(1) + html.escape(desc, quote=True) + '"', s)
    for k in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(rf'(<meta {k} content=")[^"]*"', lambda m: m.group(1) + html.escape(title, quote=True) + ' · Wilder Cocorná"', s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
    s = s.replace('</head>', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>', 1)
    s = s.replace(' class=on>', '>')
    s = re.sub(r'<main id="main">.*?</main>', '<main id="main">\n' + main + '\n</main>', s, 1, flags=re.S)
    return s

def alt_img(lang, sl, avoid):
    # another photo from the expedition page itself, so a post never shows the same photo twice
    pg = open(f'{ROOT}/{lp(lang)}expediciones/{sl}/index.html').read()
    for m in re.finditer(r'<img[^>]*src="[^"]*img/([^"/]+\.webp)"[^>]*alt="([^"]*)"', pg):
        f = m.group(1)
        if f not in avoid and not re.search(r'-(800|700)\.webp$', f) and f != 'lustrumfiesta-logo.png':
            return f, m.group(2)
    return None

def tiles(lang, slugs, avoid=()):
    lst = open(f'{ROOT}/{lp(lang)}expediciones/index.html').read()
    out = []; used = set(avoid)
    for sl in slugs:
        m = re.search(r'<a class="tile[^"]*" href="[^"]*expediciones/' + sl + r'/">.*?</a>', lst, re.S) or \
            re.search(r'<a class="tile[^"]*" href="' + sl + r'/">.*?</a>', lst, re.S)
        if not m: continue
        t = m.group(0)
        t = re.sub(r'href="[^"]*"', f'href="../../expediciones/{sl}/"', t, 1)
        t = re.sub(r'src="(\.\./)+img/', lambda x: 'src="' + ('../../../' if lang == 'es' else '../../') + 'img/', t)
        t = re.sub(r'(src="|, |srcset=")(\.\./)+img/', lambda x: x.group(1) + ('../../../' if lang == 'es' else '../../') + 'img/', t)
        t = t.replace(' fetchpriority="high"', '').replace('loading="eager"', 'loading="lazy"')
        im = re.search(r'<img[^>]*src="[^"]*img/([^"]+)"[^>]*>', t)
        if im and im.group(1) in used:
            a = alt_img(lang, sl, used)
            if a:
                w, h = Image.open(f'{ROOT}/img/{a[0]}').size
                t = t.replace(im.group(0), f'<img decoding="async" src="{"../../../" if lang == "es" else "../../"}img/{a[0]}" alt="{a[1]}" loading="lazy" width="{w}" height="{h}">')
                im = re.search(r'<img[^>]*src="[^"]*img/([^"]+)"[^>]*>', t)
        if im: used.add(im.group(1))
        out.append(t)
    return '<div class="grid-acts">' + ''.join(out) + '</div>'

def img_tag(src_rel, file, alt, eager=False):
    w, h = Image.open(f'{ROOT}/img/{file}').size
    return f'<img decoding="async" src="{src_rel}img/{file}" alt="{html.escape(alt, quote=True)}" width="{w}" height="{h}" loading="{"eager" if eager else "lazy"}"' + (' fetchpriority="high"' if eager else '') + '>'

def wa(lang):
    import urllib.parse
    return 'https://wa.me/573000807727?text=' + urllib.parse.quote(T[lang]['wa'])

for lang in ('es', 'en'):
    t = T[lang]
    up_post = '../../../' if lang == 'es' else '../../'
    up_idx = '../../' if lang == 'es' else '../'
    # ---- posts
    for i, p in enumerate(POSTS):
        c = p[lang]; slug = p['slug']
        others = [q for q in POSTS if q['slug'] != slug][:3]
        more = ''.join(f'<li><a class="link" href="../{q["slug"]}/">{html.escape(q[lang]["title"])} <span class="ar">→</span></a></li>' for q in others)
        main = (f'<section class="page-head post-head"><div class="wrap narrow"><p class="crumbs"><a href="../../">{t["home"]}</a> / <a href="../">Blog</a> / {html.escape(c["short"])}</p>'
                f'<p class="kicker">{t["kicker"]} · {t["date"]}</p><h1>{html.escape(c["title"])}</h1><p class="lead">{html.escape(c["intro"])}</p></div></section>\n'
                f'<section class="wrap section narrow post"><figure class="post-hero">{img_tag(up_post, p["img"], c["title"], True)}</figure>\n<div class="post-body">{c["body"]}</div>\n'
                f'<div class="post-cta box"><p class="kicker">Wilder Cocorná</p><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p><a class="btn wa" href="{wa(lang)}" target="_blank" rel="noopener">{t["cta_b"]}</a></div>\n'
                f'<div class="post-more"><p class="kicker">{t["more"]}</p><ul class="arrows">{more}</ul></div></section>\n'
                f'<section class="band"><div class="wrap section"><h2>{t["rel"]}</h2>{tiles(lang, p["related"], {p["img"]} | set(re.findall(r"img/([^\"]+)", c["body"])))}</div></section>')
        url = BASE + lp(lang, f'blog/{slug}/')
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": c['title'], "description": c['desc'],
              "image": BASE + 'img/' + p['img'], "datePublished": p['date'], "dateModified": p['date'], "inLanguage": lang,
              "mainEntityOfPage": url, "author": {"@type": "Organization", "name": "Wilder Cocorná"},
              "publisher": {"@type": "Organization", "name": "Wilder Cocorná", "url": BASE}}
        tpl = f'{ROOT}/{lp(lang)}expediciones/rafting-calderas/index.html'
        s = shell(tpl, 'expediciones/rafting-calderas/', f'blog/{slug}/', lang, c['title'], c['desc'], main, ld)
        s = s.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
        os.makedirs(f'{ROOT}/{lp(lang)}blog/{slug}', exist_ok=True)
        open(f'{ROOT}/{lp(lang)}blog/{slug}/index.html', 'w').write(s)
    # ---- index
    cards = ''.join(f'<a class="tile" href="{p["slug"]}/">{img_tag(up_idx, p["img"], p[lang]["title"], k < 3)}<span class="info"><span class="meta">{t["kicker"]}</span><h2 class="as-h3">{html.escape(p[lang]["title"])}</h2>'
                    f'<span class="meta bmeta">{html.escape(p[lang]["desc"])}</span><span class="price"><span>{t["read"]}</span><span>→</span></span></span></a>' for k, p in enumerate(POSTS))
    main = (f'<section class="page-head"><div class="wrap"><p class="crumbs"><a href="../">{t["home"]}</a> / Blog</p><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p></div></section>\n'
            f'<section class="wrap section"><div class="grid-acts blog-grid">{cards}</div></section>')
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Wilder Cocorná Blog", "url": BASE + lp(lang, 'blog/'), "inLanguage": lang,
          "blogPost": [{"@type": "BlogPosting", "headline": p[lang]['title'], "url": BASE + lp(lang, f'blog/{p["slug"]}/')} for p in POSTS]}
    tpl = f'{ROOT}/{lp(lang)}preguntas-frecuentes/index.html'
    s = shell(tpl, 'preguntas-frecuentes/', 'blog/', lang, t['h1'], t['desc'], main, ld)
    os.makedirs(f'{ROOT}/{lp(lang)}blog', exist_ok=True)
    open(f'{ROOT}/{lp(lang)}blog/index.html', 'w').write(s)

# ---- menu + footer link on every page, mark Blog active on blog pages
n = 0
for f in glob.glob(ROOT + '/**/*.html', recursive=True):
    s = open(f).read(); o = s
    s = re.sub(r'<a href="([^"]*)blog/"(?: class=on)?>Blog</a>', '', s)
    s = re.sub(r'<li><a href="[^"]*blog/">Blog</a></li>', '', s)
    s = re.sub(r'(<a href="([^"]*)inspiracion/"(?: class=on)?>(?:Inspiración|Inspiration)</a>)', lambda m: m.group(1) + f'<a href="{m.group(2)}blog/">Blog</a>', s, 1)
    s = re.sub(r'(<li><a href="([^"]*)inspiracion/">[^<]*</a></li>)', lambda m: m.group(1) + f'<li><a href="{m.group(2)}blog/">Blog</a></li>', s, 1)
    if '/blog/' in f.replace(ROOT, ''):
        s = re.sub(r'(<nav>.*?<a href="[^"]*blog/")>Blog</a>', r'\1 class=on>Blog</a>', s, 1, flags=re.S)
    if s != o: open(f, 'w').write(s); n += 1
# ---- sitemap
sm = f'{ROOT}/sitemap.xml'
if os.path.exists(sm):
    x = open(sm).read()
    x = re.sub(r'<url><loc>https://wildercocorna.com/(?:es/)?blog/[^<]*</loc>.*?</url>\s*', '', x, flags=re.S)
    urls = [BASE + lp(l, 'blog/') for l in ('en', 'es')] + [BASE + lp(l, f'blog/{p["slug"]}/') for p in POSTS for l in ('en', 'es')]
    x = x.replace('</urlset>', ''.join(f'<url><loc>{u}</loc><lastmod>2026-11-29</lastmod></url>\n' for u in urls) + '</urlset>')
    open(sm, 'w').write(x)
print('pages touched', n)
