// 12 Dec 2026 round: why do the number tags of the live map not stand on their points on a phone?  run: node marker_debug.js
const { open, shot } = require('./iphone.js');
(async () => {
  const { browser, page } = await open('okinawa-itinerary-live.html', { wait: 11000 });
  const tabs = await page.$$('#tabs .tab'); for (const tb of tabs) { if ((await tb.textContent()).trim().startsWith('Day 3')) { await tb.tap(); break; } } await page.waitForTimeout(3200);
  for (let i = 0; i < 6; i++) { await (await page.$('#mnext')).tap(); await page.waitForTimeout(1500); }
  await page.waitForTimeout(3000);
  const a = await page.evaluate(() => { const map = __dbg().m, R = e => { const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height)]; };
    return { center: map.getCenter().toArray().map(x => +x.toFixed(5)), zoom: map.getZoom(), pitch: map.getPitch(), bearing: map.getBearing(), padding: map.getPadding(),
      container: R(map.getContainer()), canvasContainer: R(map.getCanvasContainer()), canvas: R(map.getCanvas()), canvasStyle: map.getCanvasContainer().style.cssText.slice(0, 200), canvasCss: map.getCanvas().style.cssText.slice(0, 200),
      markers: [...document.querySelectorAll('.maplibregl-marker')].map(m => { const b = m.getBoundingClientRect(); return { t: (m.querySelector('.n') || m).textContent, cls: m.className, style: m.style.cssText.slice(0, 140), rect: [Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height)], parent: m.parentElement.className || m.parentElement.id, anim: getComputedStyle(m).animationName + '|' + getComputedStyle(m).transitionProperty }; }) }; });
  void function unusedDebug(map) { return [...document.querySelectorAll('.maplibregl-marker')].map(m => { const b = m.getBoundingClientRect(); return { t: (m.querySelector('.n') || m).textContent, cls: m.className, style: m.style.cssText.slice(0, 140), rect: [Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height)], parent: m.parentElement.className || m.parentElement.id, anim: getComputedStyle(m).animationName + '|' + getComputedStyle(m).transitionProperty }; }); }
  await page.waitForTimeout(2500);
  const b = await page.evaluate(() => { const map = __dbg().m; return { moving: map.isMoving(), center: map.getCenter().toArray().map(x => +x.toFixed(5)), zoom: map.getZoom(), tags: [...document.querySelectorAll('.maplibregl-marker')].map(m => { const q = m.getBoundingClientRect(); return (m.querySelector('.n') || m).textContent + ':' + Math.round(q.left + q.width / 2) + ',' + Math.round(q.top + q.height / 2) + '/' + m.style.visibility; }).join(' ') }; });
  await shot(page, 'w1_d3_step7');
  console.log(JSON.stringify({ a, b })); await browser.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
