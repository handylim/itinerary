// 12 Dec 2026: the number tags of the live map on a phone (iPhone 13). Every tag of every day and plan must stand on its own point,
// at the step's own zoom and at zooms 8 to 17; the chosen day pill sits in the middle of the strip; Bigger map is visible and works.
// run: node marker_check.js
const { open, shot } = require('./iphone.js');
const r = { tags: [], zoomProbe: [], mtoggle: null, bigmap: null, tabs: [], plans: null, bad: [] };
const probe = () => page => page.evaluate(() => {
  const map = __dbg().m, S = __dbg().steps(), c = map.getCanvas(), cr = c.getBoundingClientRect();
  const els = [...document.querySelectorAll('.maplibregl-marker')];
  let worst = 0; const rows = [];
  els.forEach((m, i) => { const s = S[i]; if (!s) return; const p = map.project([s[2], s[1]]), b = m.getBoundingClientRect(); const dx = b.left + b.width / 2 - (cr.left + p.x), dy = b.top + b.height / 2 - (cr.top + p.y); worst = Math.max(worst, Math.abs(dx), Math.abs(dy)); rows.push({ n: i + 1, dx: +dx.toFixed(1), dy: +dy.toFixed(1), vis: m.style.visibility }); });
  return { worst: +worst.toFixed(1), n: els.length, steps: S.length, zoom: +map.getZoom().toFixed(2), canvas: [c.clientWidth, c.clientHeight], containerH: document.querySelector('.maplibregl-canvas-container').clientHeight, cur: rows[rows.length - 1] || null, rows };
});
(async () => {
  const { browser, page, logs } = await open('okinawa-itinerary-live.html', { wait: 11000 });
  const tab = async (d) => { const tabs = await page.$$('#tabs .tab'); for (const tb of tabs) { if ((await tb.textContent()).trim().startsWith('Day ' + d)) { await tb.tap(); break; } } await page.waitForTimeout(3200); };
  for (let d = 1; d <= 6; d++) {
    for (const plan of ['a', 'b']) {
      const hasB = await page.evaluate(d => !!D[d - 1].b, d); if (plan === 'b' && !hasB) continue;
      await tab(d);
      if (plan === 'b') { await page.evaluate(() => document.querySelector('#switch button[data-p="b"]').click()); await page.waitForTimeout(3200); }
      const n = await page.evaluate(() => __dbg().steps().length);
      for (let i = 0; i < n; i++) {
        if (i > 0) { await (await page.$('#mnext')).tap(); }
        await page.waitForTimeout(2100);
        const x = await probe()(page);
        r.tags.push({ d, plan, step: i + 1, worst: x.worst, n: x.n, zoom: x.zoom, canvasH: x.canvas[1], containerH: x.containerH, cur: x.cur });
        if (x.worst > 1.5) r.bad.push({ d, plan, step: i + 1, worst: x.worst, rows: x.rows });
      }
      // the chosen day in the middle of the strip of pills
      r.tabs.push(await page.evaluate(d => { const bar = document.getElementById('tabs'), a = bar.querySelector('.tab[aria-pressed="true"]'), b = a.getBoundingClientRect(), c = bar.getBoundingClientRect(); return { d, off: Math.round(b.left + b.width / 2 - (c.left + c.width / 2)), scrollable: bar.scrollWidth > bar.clientWidth }; }, d));
      if (d === 4) r.plans = await page.evaluate(() => ({ a: __dbg().steps().length, hasPlanB: !!D[3].b, switchShown: !document.getElementById('switch').hidden }));
    }
  }
  // zoomed in and out: the tag of the current step stays on its point
  for (const z of [8, 10, 12, 14, 16, 17]) { await page.evaluate(z => __dbg().m.jumpTo({ center: [__dbg().step()[2], __dbg().step()[1]], zoom: z }), z); await page.waitForTimeout(500); const x = await probe()(page); r.zoomProbe.push({ z, worst: x.worst, zoom: x.zoom }); }
  // Bigger map: visible, and it swaps the room of the map and of the panel
  await tab(3);
  r.mtoggle = await page.evaluate(() => { const b = document.getElementById('mtoggle'), c = getComputedStyle(b), q = b.getBoundingClientRect(); return { label: b.getAttribute('aria-label'), svg: !!b.querySelector('svg'), text: b.textContent, color: c.color, bg: c.backgroundColor, fw: c.fontWeight, opacity: c.opacity, radius: c.borderRadius, rect: [Math.round(q.left), Math.round(q.top), Math.round(q.width), Math.round(q.height)], onMap: q.bottom <= document.getElementById('map').getBoundingClientRect().bottom }; });
  const before = await page.evaluate(() => ({ map: document.getElementById('map').clientHeight, panel: document.querySelector('aside.panel').clientHeight }));
  await (await page.$('#mtoggle')).tap(); await page.waitForTimeout(1500);
  const after = await page.evaluate(() => ({ map: document.getElementById('map').clientHeight, panel: document.querySelector('aside.panel').clientHeight, label: document.getElementById('mtoggle').getAttribute('aria-label'), path: document.querySelector('#mtoggle path').getAttribute('d'), pressed: document.getElementById('mtoggle').getAttribute('aria-pressed'), nextVisible: (() => { const b = document.getElementById('mnext').getBoundingClientRect(); return b.width > 0 && b.top >= 0 && b.bottom <= innerHeight; })() }));
  const x = await probe()(page);
  r.bigmap = { before, after, tagsStillOnPoints: x.worst, canvasH: x.canvas[1] };
  await shot(page, 'x1_bigmap');
  await (await page.$('#mtoggle')).tap(); await page.waitForTimeout(1200);
  r.bigmap.back = await page.evaluate(() => ({ map: document.getElementById('map').clientHeight, panel: document.querySelector('aside.panel').clientHeight, label: document.getElementById('mtoggle').getAttribute('aria-label') }));
  await tab(3); for (let i = 0; i < 6; i++) { await (await page.$('#mnext')).tap(); await page.waitForTimeout(1800); }
  await page.waitForTimeout(1200); await shot(page, 'x2_d3_step7');
  r.logs = logs.filter(l => !/Expected value/.test(l)).slice(0, 6);
  console.log(JSON.stringify(r)); await browser.close();
})().catch(e => { console.error('ERR', e.message); console.log(JSON.stringify(r)); process.exit(1); });
