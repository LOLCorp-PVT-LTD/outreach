// Audit small-business sites at phone width. Usage: node tools/audit.js domain1 domain2 ...
// Prints one JSON line per site with facts only.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1';
const status = u => { try { return execFileSync('curl', ['-s', '-o', '/dev/null', '-w', '%{http_code}', '-L', '-A', 'Mozilla/5.0', '--max-time', '15', u]).toString(); } catch { return 'ERR'; } };
const SOL = /.{0,60}(solicit|no sales calls|cold call|no marketing|agencies need not).{0,60}/i;
(async () => {
  const b = await chromium.launch();
  for (const s of process.argv.slice(2)) {
    const r = { site: s };
    const ctx = await b.newContext({ viewport: { width: 375, height: 800 }, userAgent: UA });
    const p = await ctx.newPage();
    try { const resp = await p.goto('https://' + s, { timeout: 30000 }); r.https = 'ok'; r.status = resp && resp.status(); }
    catch (e) { r.https = 'FAIL ' + e.message.split('\n')[0].slice(0, 80); try { const resp = await p.goto('http://' + s, { timeout: 30000 }); r.status = resp.status(); } catch (e2) { r.err = e2.message.split('\n')[0]; console.log(JSON.stringify(r)); await ctx.close(); continue; } }
    r.finalUrl = p.url();
    await p.waitForTimeout(2500);
    Object.assign(r, await p.evaluate(SOLsrc => {
      const SOL = new RegExp(SOLsrc, 'i');
      const t = document.body.innerText.replace(/\s+/g, ' ');
      const links = [...document.querySelectorAll('a[href]')].map(a => a.href);
      return {
        title: document.title, viewportMeta: !!document.querySelector('meta[name=viewport]'),
        overflowPx: document.documentElement.scrollWidth - innerWidth,
        copyright: (t.match(/.{0,25}(©|copyright).{0,45}/gi) || []).slice(0, 2),
        pdfs: [...new Set(links.filter(h => /\.pdf/i.test(h)))].slice(0, 4),
        brokenImgs: [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.src && !i.src.startsWith('data:')).map(i => i.src).slice(0, 4),
        tel: [...new Set(links.filter(h => h.startsWith('tel:')))].slice(0, 2), mailto: [...new Set(links.filter(h => h.startsWith('mailto:')))].slice(0, 2),
        forms: [...document.forms].filter(f => f.querySelector('textarea,input[type=email]')).length,
        solicit: (t.match(SOL) || [null])[0],
        placeholderText: (t.match(/.{0,40}(lorem ipsum|coming soon|your content goes here|sample page|under construction).{0,40}/i) || [null])[0],
        shop: /add to (basket|cart)|checkout/i.test(t),
        contactLinks: [...new Set(links.filter(h => /contact/i.test(h) && h.startsWith(location.origin)))].slice(0, 2),
        internal: [...new Set(links.filter(h => h.startsWith(location.origin) && !h.includes('#') && !/\.(jpg|png|pdf)$/i.test(h)))].slice(0, 15),
      };
    }, SOL.source));
    r.brokenLinks = r.internal.map(u => [u, status(u)]).filter(([, c]) => !/^2|^3/.test(c)).map(x => x.join(' '));
    r.internalChecked = r.internal.length; delete r.internal;
    if (r.contactLinks[0]) {
      try {
        await p.goto(r.contactLinks[0], { timeout: 30000 }); await p.waitForTimeout(1500);
        r.contactPage = await p.evaluate(SOLsrc => ({ url: location.href, forms: [...document.forms].filter(f => f.querySelector('textarea,input[type=email]')).length, captcha: /recaptcha|hcaptcha|turnstile|cf-chl|captcha/i.test(document.documentElement.innerHTML), solicit: (document.body.innerText.match(new RegExp(SOLsrc, 'i')) || [null])[0] }), SOL.source);
      } catch { r.contactPage = 'ERR'; }
    }
    console.log(JSON.stringify(r));
    await ctx.close();
  }
  await b.close();
})();
