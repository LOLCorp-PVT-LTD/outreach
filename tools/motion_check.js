// Render a preview with motion on: console errors, fold after intro, frames down the page. Usage: node tools/motion_check.js <slug> [outdir]
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const slug = process.argv[2], out = process.argv[3] || '/tmp';
const root = path.resolve(__dirname, '..');
const srv = http.createServer((q, r) => { let p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (p.endsWith('/')) p += 'index.html';
  fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.jpg': 'image/jpeg' }[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
(async () => {
  const port = srv.address().port, b = await chromium.launch(), errs = [];
  for (const [w, h, tag] of [[1440, 900, 'd'], [390, 844, 'm']]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    p.on('console', m => m.type() === 'error' && errs.push(tag + ': ' + m.text())); p.on('pageerror', e => errs.push(tag + ' pageerror: ' + e.message));
    await p.goto(`http://localhost:${port}/previews/${slug}/`, { waitUntil: 'networkidle' });
    await p.waitForTimeout(300); await p.screenshot({ path: `${out}/${slug}-${tag}-intro.jpg`, quality: 60 });
    await p.waitForTimeout(3600); await p.screenshot({ path: `${out}/${slug}-${tag}-0.jpg`, quality: 60 });
    const H = await p.evaluate(() => document.documentElement.scrollHeight);
    const state = await p.evaluate(() => [...document.documentElement.classList].join(' '));
    let i = 1;
    for (let y = h; y < H; y += h * 1.0) { await p.mouse.wheel(0, h); await p.waitForTimeout(1300); if (i <= 9) await p.screenshot({ path: `${out}/${slug}-${tag}-${i}.jpg`, quality: 55 }); i++; }
    const ov = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    console.log(tag, 'classes:', state, 'height', H, 'overflow', ov, 'frames', i - 1);
    await p.close();
  }
  console.log('errors:', errs.length ? errs.join('\n') : 'none');
  await b.close(); srv.close();
})();
