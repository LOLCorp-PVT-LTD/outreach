"""Build a one-page concept preview from a JSON spec: python3 tools/build_preview.py specs/<slug>.json"""
import json, sys, html, os, re
e = html.escape
s = json.load(open(sys.argv[1]))
tel = lambda n: 'tel:' + re.sub(r'\D', '', n)
calls = s['calls']
def block(b):
    body = ''.join(f'<li>{e(t)}</li>' for t in b['tags']) if 'tags' in b else ''
    inner = f'<ul class="tags">{body}</ul>' if body else f'<p style="margin:0">{e(b["text"])}</p>'
    h = f'<h3>{e(b["title"])}</h3>' if b.get('title') else ''
    return f'<div class="card">{h}{inner}</div>'
sections = ''.join(f'<section><div class="wrap"><h2>{e(sec["h"])}</h2><div class="grid">{"".join(block(b) for b in sec["cards"])}</div></div></section>' for sec in s['sections'])
contact = ''.join(f'<dt>{e(k)}</dt><dd>' + (f'<a href="{tel(v)}">{e(v)}</a>' if k.lower().startswith(('phone','mobile','office','call','tel')) else f'<a href="mailto:{e(v)}">{e(v)}</a>' if '@' in v else e(v)) + '</dd>' for k, v in s['contact'])
ctas = ''.join(f'<a class="btn {"btn-primary" if i==0 else "btn-warm"}" href="{tel(n)}">{e(l)} · {e(n)}</a>' for i,(l,n) in enumerate(calls))
sticky = ''.join(f'<a class="btn {"btn-primary" if i==0 else "btn-warm"}" href="{tel(n)}">{e(l.split(" ")[0] if i else "Call")}</a>' for i,(l,n) in enumerate(calls))
areas = ''.join(f'<li>{e(a)}</li>' for a in s['areas'])
a1, a2 = s.get('colors', ['#0b5c7a', '#d97a1e'])
out = f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>{e(s["name"])} | Concept preview</title>
<style>
:root{{--ink:#14202b;--muted:#5a6773;--bg:#f6f7f5;--card:#fff;--line:#e2e5e1;--accent:{a1};--warm:{a2}}}
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}}
.banner{{background:#222;color:#fff;font-size:13px;text-align:center;padding:8px 16px}}.banner a{{color:#fff}}
.wrap{{max-width:960px;margin:0 auto;padding:0 16px}}header{{background:var(--card);border-bottom:1px solid var(--line)}}
header .wrap{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:14px;padding-bottom:14px}}
.brand{{font-weight:700;font-size:18px;line-height:1.2}}.brand small{{display:block;font-weight:500;color:var(--muted);font-size:13px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 20px;border-radius:10px;font-weight:600;text-decoration:none;text-align:center}}
.btn-primary{{background:var(--accent);color:#fff}}.btn-warm{{background:var(--warm);color:#fff}}header .btn{{min-height:40px;padding:0 14px;font-size:15px}}
.hero{{padding:40px 0 32px}}.hero h1{{font-size:clamp(28px,6vw,44px);line-height:1.15;margin:0 0 12px}}.hero p{{color:var(--muted);font-size:18px;margin:0 0 24px;max-width:620px}}
.ctas{{display:flex;flex-wrap:wrap;gap:12px}}.ph{{margin-top:28px;aspect-ratio:16/7;border-radius:14px;background:repeating-linear-gradient(45deg,#dde3e6 0 14px,#e7ecee 14px 28px);display:grid;place-items:center;color:#7a8790;font-size:14px}}
section{{padding:32px 0;border-top:1px solid var(--line)}}h2{{font-size:24px;margin:0 0 16px}}
.grid{{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}}.card{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}}.card h3{{margin:0 0 10px;font-size:18px}}
.tags{{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}}.tags li{{background:color-mix(in srgb,var(--accent) 10%,#fff);color:var(--accent);border-radius:999px;padding:4px 12px;font-size:14px}}
.areas{{columns:2;padding-left:18px;margin:0}}dl{{margin:0;display:grid;grid-template-columns:auto 1fr;gap:8px 16px}}dt{{color:var(--muted)}}dd{{margin:0;font-weight:600;overflow-wrap:anywhere}}dd a{{color:var(--accent)}}
.sticky{{position:sticky;bottom:0;background:var(--card);border-top:1px solid var(--line);padding:10px 16px;display:flex;gap:10px}}.sticky .btn{{flex:1}}
footer{{padding:24px 0 32px;color:var(--muted);font-size:14px}}@media(min-width:720px){{.sticky{{display:none}}}}
</style></head><body>
<div class="banner">Concept preview made by <a href="https://lolcorp.co.uk/">LOLCorp PVT LTD</a>. Not the official website of {e(s["name"])}.</div>
<header><div class="wrap"><div class="brand">{e(s["brand"][0])}<small>{e(s["brand"][1])}</small></div><a class="btn btn-primary" href="{tel(calls[0][1])}">Call</a></div></header>
<main><div class="wrap hero"><h1>{e(s["h1"])}</h1><p>{e(s["lede"])}</p><div class="ctas">{ctas}</div><div class="ph" role="img" aria-label="Placeholder image">Placeholder image</div></div>
{sections}
<section><div class="wrap"><h2>Areas covered</h2><div class="card"><ul class="areas">{areas}</ul></div></div></section>
<section id="contact"><div class="wrap"><h2>Get in touch</h2><div class="card"><dl>{contact}</dl></div></div></section></main>
<footer><div class="wrap">{e(s["name"])} · Concept preview only. Details taken from {e(s["source"])}.</div></footer>
<div class="sticky">{sticky}</div></body></html>'''
d = f'previews/{s["slug"]}'; os.makedirs(d, exist_ok=True); open(f'{d}/index.html', 'w').write(out); print(d)
