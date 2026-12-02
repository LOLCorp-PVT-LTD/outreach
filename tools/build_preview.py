"""Build an animated one-page concept preview from a JSON spec.
Usage: python3 tools/build_preview.py specs/<slug>.json
Spec keys: slug, name, brand[2], source, h1, lede, calls[[label,number]], sections[{h,cards[{title?,tags?|text?}]}],
areas[], contact[[label,value]], colors[2]?, img_query? (Pixabay search, needs PIXABAY_API_KEY).
"""
import json, sys, html, os, re, urllib.request, urllib.parse
UA = {'User-Agent': 'Mozilla/5.0 (preview-builder)'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()

e = html.escape
s = json.load(open(sys.argv[1]))
d = f'previews/{s["slug"]}'
os.makedirs(f'{d}/img', exist_ok=True)
tel = lambda n: 'tel:' + re.sub(r'[^\d+]', '', n)


def pixabay(q, n=3):
    """Download n royalty-free Pixabay photos into the preview folder (cached). Returns [(path, credit)]."""
    meta = f'{d}/img/pixabay.json'
    if os.path.exists(meta):
        return json.load(open(meta))
    key = os.environ.get('PIXABAY_API_KEY')
    if not key or not q:
        return []
    url = 'https://pixabay.com/api/?' + urllib.parse.urlencode(
        {'key': key, 'q': q, 'image_type': 'photo', 'orientation': 'horizontal', 'safesearch': 'true', 'per_page': 20, 'min_width': 1600})
    hits = json.loads(get(url)).get('hits', [])[:n]
    out = []
    for i, h in enumerate(hits):
        p = f'img/{i}.jpg'
        open(f'{d}/{p}', 'wb').write(get(h['largeImageURL']))
        out.append([p, f'Photo: {h["user"]} / Pixabay', h['pageURL']])
    json.dump(out, open(meta, 'w'))
    return out


imgs = pixabay(s.get('img_query'))
img = lambda i: imgs[i % len(imgs)][0] if imgs else None
a1, a2 = s.get('colors', ['#0b5c7a', '#d97a1e'])
calls = s['calls']


def block(b):
    h = f'<h3>{e(b["title"])}</h3>' if b.get('title') else ''
    inner = '<ul class="tags">' + ''.join(f'<li>{e(t)}</li>' for t in b['tags']) + '</ul>' if 'tags' in b else f'<p>{e(b["text"])}</p>'
    return f'<div class="card">{h}{inner}</div>'


sections = ''
for k, sec in enumerate(s['sections']):
    pic = img(k + 1)
    media = f'<figure class="media"><img src="{pic}" alt="" loading="lazy"><figcaption>Stock photo</figcaption></figure>' if pic else ''
    sections += (f'<section><div class="wrap reveal"><p class="kicker">{e(s["brand"][0])}</p><h2>{e(sec["h"])}</h2>'
                 f'<div class="split{" flip" if k % 2 else ""}">{media}<div class="grid">{"".join(block(b) for b in sec["cards"])}</div></div></div></section>')


def cval(k, v):
    if re.fullmatch(r'[\d\s+()]{7,}', v):
        return f'<a href="{tel(v)}">{e(v)}</a>'
    if '@' in v:
        return f'<a href="mailto:{e(v)}">{e(v)}</a>'
    return e(v)


contact = ''.join(f'<dt>{e(k)}</dt><dd>{cval(k, v)}</dd>' for k, v in s['contact'])
ctas = ''.join(f'<a class="btn {"btn-a" if i == 0 else "btn-b"}" href="{tel(n)}">{e(l)} · {e(n)}</a>' for i, (l, n) in enumerate(calls))
sticky = ''.join(f'<a class="btn {"btn-a" if i == 0 else "btn-b"}" href="{tel(n)}">{"Call" if i == 0 else e(l.split()[0])}</a>' for i, (l, n) in enumerate(calls))
areas = ''.join(f'<li>{e(a)}</li>' for a in s['areas'])
alltags = [t for sec in s['sections'] for b in sec['cards'] for t in b.get('tags', [])]
marq = ''.join(f'<span>{e(t)}</span><i>✦</i>' for t in alltags) * 2
words = ''.join(f'<span class="w" style="--i:{i}">{e(w)}</span> ' for i, w in enumerate(s['h1'].split()))
hero_bg = f'<img class="hero-img" src="{img(0)}" alt="">' if imgs else ''
credits = ' · '.join(f'<a href="{e(u)}">{e(c)}</a>' for _, c, u in imgs)

tpl = open(os.path.join(os.path.dirname(__file__), 'template.html')).read()
out = (tpl.replace('{{A1}}', a1).replace('{{A2}}', a2).replace('{{NAME}}', e(s['name']))
       .replace('{{BRAND0}}', e(s['brand'][0])).replace('{{BRAND1}}', e(s['brand'][1]))
       .replace('{{CALL0}}', tel(calls[0][1])).replace('{{EYEBROW}}', e(', '.join(s['areas'][:3])))
       .replace('{{WORDS}}', words).replace('{{LEDE}}', e(s['lede'])).replace('{{CTAS}}', ctas)
       .replace('{{MARQ}}', marq).replace('{{SECTIONS}}', sections).replace('{{AREAS}}', areas)
       .replace('{{CONTACT}}', contact).replace('{{SOURCE}}', e(s['source'])).replace('{{STICKY}}', sticky)
       .replace('{{HERO_BG}}', hero_bg).replace('{{CREDITS}}', credits))
open(f'{d}/index.html', 'w').write(out)
print(d, f'({len(imgs)} images)')
