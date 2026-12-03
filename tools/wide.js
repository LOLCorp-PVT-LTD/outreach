// List elements wider than the viewport at a phone width. Usage: node tools/wide.js <slug> [width]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const w = +(process.argv[3] || 390);
const p = await b.newPage({ viewport: { width: w, height: 800 } });
await p.goto('file://' + path.resolve(__dirname, '..', 'previews', process.argv[2], 'index.html')); await p.waitForTimeout(4500);
console.log(await p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.right > innerWidth + 1 && !e.closest('[data-marquee],.m-float'); }).slice(0, 8).map(e => e.tagName + '.' + e.className + ' ' + Math.round(e.getBoundingClientRect().right))));
await b.close(); })();
