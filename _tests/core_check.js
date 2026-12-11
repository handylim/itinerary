// 10 Dec 2026: the invariants of four older suites that were lost from the temporary folder (phrases, paying, pages, sticky bar),
// in one compact script. WebKit, iPhone 13.  run: node core_check.js
const { open, shot } = require('./iphone.js');
const r = {};
(async () => {
  // ---------------- picture guide: pay lines, phrasebook, sticky day bar
  {
    const { browser, page, logs } = await open('okinawa-places.html', { wait: 6000 });
    r.gallery = await page.evaluate(() => {
      const rides = [...document.querySelectorAll('.ride')];
      const noPay = rides.filter(x => !/Pay: /.test(x.textContent)).length;
      const noLink = rides.filter(x => !x.querySelector('.rlk .lk')).length;
      const cash = rides.filter(x => /TK02|No cards|Coins as you board/.test(x.textContent) && /Exact cash|Coins/.test(x.textContent)).length;
      const firstDay = document.querySelector('section.day:not([hidden])');
      return { rides: rides.length, withoutPay: noPay, withoutBusTimesLink: noLink, cashRidesWithCashText: cash, cards: document.querySelectorAll('article.place').length,
        days: [...document.querySelectorAll('section.day')].map(s => s.dataset.day + (s.dataset.plan === 'b' ? 'b' : '') + ':' + s.querySelectorAll('article.place').length).join(' ') };
    });
    // the phrasebook of a step: collapsed, opens on tap, a phrase shows full screen, the longest spelling fits
    await page.tap('.tabs button[data-f="4"]'); await page.waitForTimeout(500);
    const ph = (await page.$$('section[data-day="4"][data-plan="a"] details.phr'))[0];
    r.phr = await ph.evaluate(d => ({ openAtLoad: d.open, summary: d.querySelector('summary').textContent, rowsBefore: d.querySelectorAll('.phr-i').length }));
    await (await ph.$('summary')).tap(); await page.waitForTimeout(500);
    r.phrOpen = await ph.evaluate(d => ({ open: d.open, rows: d.querySelectorAll('.phr-i').length, empty: [...d.querySelectorAll('.phr-i')].filter(x => !x.querySelector('.romaji').textContent.trim()).length,
      kanaInSpelling: [...d.querySelectorAll('.romaji')].filter(x => /[\u3040-\u30ff]/.test(x.textContent)).length, first: d.querySelector('.phr-i').textContent.slice(0, 50) }));
    await (await ph.$('.phr-i')).tap(); await page.waitForTimeout(500);
    r.phrShow = await page.evaluate(() => { const o = document.getElementById('phr-ov'), j = o.querySelector('.phr-ja'), b = j.getBoundingClientRect(), v = o.querySelector('.phr-romaji').getBoundingClientRect();
      return { hidden: o.hidden, cls: o.className, ja: j.textContent, jaPx: getComputedStyle(j).fontSize, jaInside: b.left >= -1 && b.right <= innerWidth + 1 && b.top >= -1 && b.bottom <= innerHeight + 1, romajiInside: v.left >= -1 && v.right <= innerWidth + 1 }; });
    await shot(page, 'k1_phrase_portrait');
    // the longest spelling of the book: the taxi address (portrait and landscape)
    const longest = async () => {
      await page.evaluate(() => { PHR.close(); const w = document.querySelector('#phrasebook'); w.open = true; const g = [...w.querySelectorAll('details.phr')].find(x => /taxi/i.test(x.getAttribute('data-k'))); g.open = true; });
      await page.waitForTimeout(400);
      await page.evaluate(() => { const g = [...document.querySelectorAll('#phrasebook details.phr')].find(x => /taxi/i.test(x.getAttribute('data-k'))); g.querySelector('.phr-i').click(); });
      await page.waitForTimeout(500);
      return page.evaluate(() => { const o = document.getElementById('phr-ov'), j = o.querySelector('.phr-ja'), b = j.getBoundingClientRect(), v = o.querySelector('.phr-romaji').getBoundingClientRect();
        return { hidden: o.hidden, cls: o.className, n: j.textContent.length, jaInside: b.left >= -1 && b.right <= innerWidth + 1 && b.top >= -1 && b.bottom <= innerHeight + 1, romajiInside: v.left >= -1 && v.right <= innerWidth + 1 && v.top >= -1 && v.bottom <= innerHeight + 1, w: innerWidth, h: innerHeight }; });
    };
    r.longestPortrait = await longest(); await shot(page, 'k2_longest_portrait');
    await page.setViewportSize({ width: 844, height: 390 }); await page.waitForTimeout(500);
    r.longestLandscape = await page.evaluate(() => { const o = document.getElementById('phr-ov'), j = o.querySelector('.phr-ja'), b = j.getBoundingClientRect(), v = o.querySelector('.phr-romaji').getBoundingClientRect();
      return { hidden: o.hidden, jaInside: b.left >= -1 && b.right <= innerWidth + 1 && b.top >= -1 && b.bottom <= innerHeight + 1, romajiInside: v.left >= -1 && v.right <= innerWidth + 1 && v.top >= -1 && v.bottom <= innerHeight + 1, w: innerWidth, h: innerHeight }; });
    await shot(page, 'k3_longest_landscape');
    await page.setViewportSize({ width: 390, height: 664 }); await page.waitForTimeout(300);
    await page.evaluate(() => { PHR.close(); document.getElementById('phrasebook').open = false; });
    // the sticky day bar stays at the top of the screen while the page scrolls
    r.sticky = await page.evaluate(() => new Promise(res => { const bar = document.querySelector('.sticky'); window.scrollTo(0, 2600); setTimeout(() => { const b = bar.getBoundingClientRect(); res({ scrollY: scrollY, barTop: Math.round(b.top), barH: Math.round(b.height), atTop: b.top >= -1 && b.top <= 2, activeTab: (bar.querySelector('[aria-pressed="true"]') || {}).textContent }); }, 400); }));
    await shot(page, 'k4_sticky');
    r.logsGallery = logs.filter(l => !/Expected value/.test(l)).slice(0, 5);
    await browser.close();
  }
  // ---------------- live map and built-in map page: pay lines on the ride cards, Next keeps a zoom chosen by hand, the phrasebook
  for (const [name, file, wait] of [['live', 'okinawa-itinerary-live.html', 11000], ['raster', 'okinawa-itinerary.html', 8000]]) {
    const { browser, page, logs } = await open(file, { wait });
    const tabs = await page.$$('#tabs .tab, #tabs button'); for (const b of tabs) { if ((await b.textContent()).trim().startsWith('Day 5')) { await b.tap(); break; } }
    await page.waitForTimeout(2200);
    const out = { steps: [], logs: [] };
    for (let i = 0; i < 9; i++) {
      const s = await page.evaluate(() => { const rs = [...document.querySelectorAll('#srides .ride')]; const d = window.__dbg ? window.__dbg() : {}; return { title: (document.querySelector('#stitle a,.t') || {}).textContent, zoom: d.zoom, rides: rs.length, pay: rs.map(x => (/Fare/.test(x.textContent) ? 'fare' : '') + (/·[^·]*(Mastercard|cash|Coins)/.test(x.textContent) ? '+pay' : '')), links: document.querySelectorAll('#srides .rlk .lk, .links a').length, phr: !!document.querySelector('#sphr details, #sphr .phr') }; });
      out.steps.push(s);
      const next = await page.$(name === 'live' ? '#mnext' : '#next'); if (!next) break;
      const dis = await next.evaluate(b => b.disabled); if (dis) break;
      await next.tap(); await page.waitForTimeout(1300);
    }
    r[name] = { titles: out.steps.map(s => (s.title || '').slice(0, 26)), rides: out.steps.map(s => s.rides), pay: out.steps.map(s => s.pay.join(',')), zooms: out.steps.map(s => s.zoom) };
    r['logs' + (name === 'live' ? 'Live' : 'Raster')] = logs.filter(l => !/Expected value/.test(l)).slice(0, 5);
    await browser.close();
  }
  console.log(JSON.stringify(r, null, 1));
})().catch(e => { console.error('ERR', e.message, e.stack.split('\n').slice(0, 3).join(' | ')); console.log(JSON.stringify(r, null, 1)); process.exit(1); });
