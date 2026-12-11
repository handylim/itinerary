const { open } = require('./iphone.js');
(async () => {
  const { browser, page } = await open('okinawa-itinerary-live.html', { wait: 11000 });
  const tabs = await page.$$('#tabs .tab, #tabs button'); for (const tb of tabs) { if ((await tb.textContent()).trim().startsWith('Day 5')) { await tb.tap(); break; } } await page.waitForTimeout(2200);
  for (let i = 0; i < 2; i++) { await (await page.$('#mnext')).tap(); await page.waitForTimeout(1300); }
  const r = await page.evaluate(() => { const q = s => document.querySelector(s); const cs = e => { const c = getComputedStyle(e); return { color: c.color, bg: c.backgroundColor, fs: c.fontSize, op: c.opacity, vis: c.visibility, disp: c.display }; };
    const rules = []; for (const sh of document.styleSheets) { try { for (const rl of sh.cssRules) { if (rl.selectorText && /(^|[ ,])(li|ul|b)([ ,:.{]|$)/.test(rl.selectorText) && !/\.tg/.test(rl.selectorText)) rules.push(rl.selectorText.slice(0, 90) + ' {' + rl.style.cssText.slice(0, 110) + '}'); } } catch (e) {} }
    return { root: ['--foreground', '--muted-foreground', '--muted', '--border', '--chart-4', '--muted-foreground'].map(v => v + '=' + getComputedStyle(document.documentElement).getPropertyValue(v).trim()), htmlClass: document.documentElement.className,
      tg: cs(q('#stg')), s: cs(q('#stg .tg-s')), ul: cs(q('#stg ul')), li: cs(q('#stg li')), b: cs(q('#stg li b')), txt: cs(q('#stext')), tip: cs(q('#stip')), rides: q('#srides .ride') ? cs(q('#srides .ride')) : null,
      rules: rules.slice(0, 40) }; });
  console.log(JSON.stringify(r, null, 1)); await browser.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
