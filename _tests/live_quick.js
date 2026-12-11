const { open, shot } = require('./iphone.js');
(async () => {
  const { browser, page } = await open('okinawa-itinerary-live.html', { wait: 11000 });
  const r = { tabs: [] };
  const tab = async (d) => { const tabs = await page.$$('#tabs .tab'); for (const tb of tabs) { if ((await tb.textContent()).trim().startsWith(d === 0 ? 'Overview' : 'Day ' + d)) { await tb.tap(); break; } } await page.waitForTimeout(3000); };
  for (const d of [0, 1, 6, 3]) { await tab(d); r.tabs.push(await page.evaluate(d => { const bar = document.getElementById('tabs'), a = bar.querySelector('.tab[aria-pressed="true"]'), b = a.getBoundingClientRect(), c = bar.getBoundingClientRect(); return { d, off: Math.round(b.left + b.width / 2 - (c.left + c.width / 2)), scrollLeft: Math.round(bar.scrollLeft), barW: bar.clientWidth, barLeft: Math.round(c.left) }; }, d)); }
  for (let i = 0; i < 6; i++) { await (await page.$('#mnext')).tap(); await page.waitForTimeout(2000); }
  await page.waitForTimeout(1500); await shot(page, 'x2_d3_step7');
  r.cur = await page.evaluate(() => { const map = __dbg().m, s = __dbg().step(), p = map.project([s[2], s[1]]), c = map.getCanvas(), cr = c.getBoundingClientRect(); return { pointScreen: [Math.round(cr.left + p.x), Math.round(cr.top + p.y)], canvas: [c.clientWidth, c.clientHeight], zoom: +map.getZoom().toFixed(2), btn: (() => { const b = document.getElementById('mnext').getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; })() }; });
  console.log(JSON.stringify(r)); await browser.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
