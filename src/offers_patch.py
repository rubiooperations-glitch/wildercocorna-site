"""Add schema.org offers (from-price, as shown on the page) to TouristTrip
JSON-LD of tour pages that show a 'from' price but have no offers yet. Idempotent."""
import re, json, glob, sys, os
ROOT = sys.argv[1] if len(sys.argv) > 1 else 'site'
for f in sorted(glob.glob(f'{ROOT}/expediciones/*/index.html') + glob.glob(f'{ROOT}/es/expediciones/*/index.html')):
    h = open(f).read()
    pb = re.search(r'price-big">(?:from|desde) ([\d.,]+) COP', h)
    if not pb: continue
    price = re.sub(r'[.,]', '', pb.group(1))
    def fix(m):
        d = json.loads(m.group(1))
        if d.get('@type') != 'TouristTrip' or 'offers' in d: return m.group(0)
        d['offers'] = {"@type": "Offer", "price": price, "priceCurrency": "COP",
                       "availability": "https://schema.org/InStock", "url": d['url']}
        print('offers', price, os.path.relpath(f, ROOT))
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
    n = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "TouristTrip".*?)</script>', fix, h, flags=re.S)
    if n != h: open(f, 'w').write(n)
