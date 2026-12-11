// 12 Dec 2026: does the whole site work from where it is served? Every page is opened in WebKit with an iPhone 13 profile:
// status, script errors, failed or missing files, broken images (also the lazy ones), and for the live map whether the map is drawn.
//   local copy:   node site_check.js                 (the session folder over file://)
//   the website:  node site_check.js https://handylim.github.io/itinerary/
const { webkit, devices } = require('playwright');
const HOME = '/Users/handy/.config/openchamber/chats/2026-11-28/session-38f6e8b3-406e-491d-9fcc-f03a9e0d353a/';
const base = (process.argv[2] || 'file://' + HOME).replace(/\/?$/, '/');
const PAGES = ['index.html', 'okinawa-trip/okinawa-places.html', 'okinawa-trip/okinawa-itinerary.html', 'okinawa-trip/okinawa-itinerary-live.html',
               'okinawa-trip/THINGS-TO-REMEMBER.html', 'okinawa-trip/okinawa-itinerary-text.html', 'okinawa-trip/README.html', 'okinawa-trip/VERIFICATION.html',
               'okinawa/okinawa-city-center.html', 'okinawa/naha-city-center-map.html', 'okinawa/README.html'];
const r = { base, pages: {} };

(async () => {
  const browser = await webkit.launch();
  const ctx = await browser.newContext({ ...devices['iPhone 13'] });
  for (const f of PAGES) {
    const page = await ctx.newPage();
    const logs = [], bad = [];
    page.on('console', m => { if (m.type() === 'error') logs.push(m.text().slice(0, 150)); });
    page.on('pageerror', e => logs.push('PAGEERROR ' + String(e).slice(0, 180)));
    page.on('requestfailed', q => bad.push('FAILED ' + q.url().slice(0, 110)));
    page.on('response', s => { if (s.status() >= 400) bad.push(s.status() + ' ' + s.url().slice(0, 110)); });
    let status;
    try {
      const resp = await page.goto(base + f, { waitUntil: 'load', timeout: 60000 });
      status = resp ? resp.status() : 'file';
    } catch (e) { r.pages[f] = { error: String(e).slice(0, 180) }; await page.close(); continue; }
    const live = f.indexOf('-live.') > 0;
    await page.waitForTimeout(live ? 9000 : 2500);
    // every lazy image is asked for now, so that a missing one shows in this run
    await page.evaluate(() => { document.querySelectorAll('img[loading="lazy"]').forEach(i => { i.loading = 'eager'; }); });
    let map = null;
    if (live) {
      try { await page.waitForFunction(() => window.__dbg && window.__dbg().m && window.__dbg().m.loaded(), { timeout: 40000 }); map = 'loaded'; }
      catch (e) { map = 'not confirmed loaded within 40 s'; }
    }
    await page.waitForTimeout(live ? 1500 : 7000);
    const info = await page.evaluate(() => {
      const im = [...document.images], src = i => i.getAttribute('src') || '', same = u => !/^(https?:)?\/\//.test(u) || u.indexOf(location.host) > 0;
      return { title: document.title.slice(0, 70), imgs: im.length, loaded: im.filter(i => src(i) && i.complete && i.naturalWidth > 0).length,
        broken: im.filter(i => src(i) && i.complete && i.naturalWidth === 0).map(i => src(i).slice(0, 100)).slice(0, 8),
        pending: im.filter(i => src(i) && !i.complete).map(i => src(i).slice(0, 100)).slice(0, 5), pendingN: im.filter(i => src(i) && !i.complete).length,
        sameSite: im.filter(i => src(i) && same(src(i))).map(i => src(i).replace(/^\.\//, '') + ' ' + i.naturalWidth + 'x' + i.naturalHeight),
        links: document.querySelectorAll('a[href]').length, maplibre: !!window.maplibregl, canvas: document.querySelectorAll('canvas').length,
        overflowX: document.documentElement.scrollWidth > innerWidth + 1, w: innerWidth, text: document.body.innerText.replace(/\s+/g, ' ').slice(0, 110) };
    });
    r.pages[f] = { status, ...info, map, errors: logs.slice(0, 5), bad: bad.slice(0, 8) };
    await page.close();
  }
  await browser.close();
  console.log(JSON.stringify(r));
})();
