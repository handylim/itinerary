// 11 Dec 2026: the guide's notes inside the panel of the live map (phone layout): is the whole block reachable, nothing cut off?
const { open, shot, state } = require('./iphone.js');
(async () => {
  const { browser, page, logs } = await open('okinawa-itinerary-live.html', { wait: 11000 });
  const r = {};
  const tabs = await page.$$('#tabs .tab, #tabs button'); for (const tb of tabs) { if ((await tb.textContent()).trim().startsWith('Day 5')) { await tb.tap(); break; } } await page.waitForTimeout(2200);
  for (let i = 0; i < 2; i++) { await (await page.$('#mnext')).tap(); await page.waitForTimeout(1300); }      // step 3: Okinawa World
  r.st = await state(page);
  r.panel = await page.evaluate(() => { const p = document.querySelector('aside.panel') || document.querySelector('.panel'), d = document.querySelector('.detail'), g = document.getElementById('stg'), n = document.querySelector('.nav');
    return { panelClass: p ? p.className : null, panelOverflowY: p ? getComputedStyle(p).overflowY : null, panelH: p ? Math.round(p.clientHeight) : null, panelScrollH: p ? p.scrollHeight : null,
      detailScroll: d ? getComputedStyle(d).overflowY : null, detailH: d ? Math.round(d.scrollHeight) : null, detailClientH: d ? d.clientHeight : null,
      tgTop: Math.round(g.getBoundingClientRect().top), tgBottom: Math.round(g.getBoundingClientRect().bottom), navTop: n ? Math.round(n.getBoundingClientRect().top) : null, vv: innerHeight }; });
  // bring the notes into view the way a finger would: scroll the element that scrolls
  r.scrolled = await page.evaluate(() => { const g = document.getElementById('stg'); let e = g.parentElement, out = []; while (e) { const cs = getComputedStyle(e); if (/(auto|scroll)/.test(cs.overflowY) && e.scrollHeight > e.clientHeight) { e.scrollTop += g.getBoundingClientRect().top - e.getBoundingClientRect().top - 70; out.push(e.className || e.id); } e = e.parentElement; } return out; });
  await page.waitForTimeout(500);
  r.after = await page.evaluate(() => { const g = document.getElementById('stg'), n = document.querySelector('.nav'); return { tgTop: Math.round(g.getBoundingClientRect().top), tgBottom: Math.round(g.getBoundingClientRect().bottom), navTop: n ? Math.round(n.getBoundingClientRect().top) : null }; });
  await shot(page, 'g5_live_notes_inview');
  // the desktop layout too
  await page.setViewportSize({ width: 1100, height: 800 }); await page.waitForTimeout(1500);
  r.desk = await page.evaluate(() => { const g = document.getElementById('stg'); return { tgH: Math.round(g.getBoundingClientRect().height), w: innerWidth, docW: document.documentElement.scrollWidth }; });
  await page.evaluate(() => { const g = document.getElementById('stg'); g.scrollIntoView({ block: 'center' }); }); await page.waitForTimeout(400);
  await shot(page, 'g6_live_notes_desktop');
  r.logs = logs.filter(l => !/Expected value/.test(l)).slice(0, 5);
  console.log(JSON.stringify(r)); await browser.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
