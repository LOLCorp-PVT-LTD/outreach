"""Fetch Pixabay photos into previews/<slug>/img/. Usage: python3 tools/pixabay.py <slug> "query:count" ["query:count" ...]
Writes img/pN.jpg (1600px+) and appends credits to img/credits.json. Skips images already in the folder."""
import json, os, sys, urllib.request, urllib.parse
UA = {'User-Agent': 'Mozilla/5.0 (preview-builder)'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
slug = sys.argv[1]; d = f'previews/{slug}/img'; os.makedirs(d, exist_ok=True)
cf = f'{d}/credits.json'; credits = json.load(open(cf)) if os.path.exists(cf) else []
seen = {c['id'] for c in credits}
for spec in sys.argv[2:]:
    q, n = spec.rsplit(':', 1)
    url = 'https://pixabay.com/api/?' + urllib.parse.urlencode({'key': os.environ['PIXABAY_API_KEY'], 'q': q, 'image_type': 'photo', 'safesearch': 'true', 'per_page': 30, 'min_width': 1400, 'order': 'popular'})
    got = 0
    for h in json.loads(get(url))['hits']:
        if got >= int(n): break
        if h['id'] in seen: continue
        i = len(credits); f = f'p{i}.jpg'
        open(f'{d}/{f}', 'wb').write(get(h['largeImageURL']))
        credits.append({'file': f, 'id': h['id'], 'user': h['user'], 'page': h['pageURL'], 'tags': h['tags'], 'query': q, 'w': h['imageWidth'], 'h': h['imageHeight']})
        seen.add(h['id']); got += 1
json.dump(credits, open(cf, 'w'), indent=1)
for c in credits: print(c['file'], c['w'], 'x', c['h'], '|', c['query'], '|', c['tags'][:60])
