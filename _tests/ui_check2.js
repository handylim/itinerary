// phone-size audit of the three pages (WebKit): icon buttons by the names, the copy flow, tap targets, sideways overflow.
// run: node ui_check2.js
const { open, shot, T, HOME } = require('./iphone.js');
const { webkit, devices } = require('playwright');
const r = { audit: {} };

async function openAt(file, width, height, wait, scale) {
  const browser = await webkit.launch();
  const ctx = await browser.newContext({ ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: scale || 1 });
  const page = await ctx.newPage();
  const logs = [];
  page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') logs.push(m.type() + ': ' + m.text().slice(0, 160)); });
  page.on('pageerror', e => logs.push('PAGEERROR: ' + String(e).slice(0, 200)));
  await page.goto('file://' + HOME + file, { waitUntil: 'load' });
  await page.waitForTimeout(wait);
  return { browser, page, logs };
}

// every control that is shown: its size, and whether it sticks out of the screen sideways
const AUDIT = () => {
  const W = innerWidth, small = {}, wide = [];
  const desc = el => (el.id ? '#' + el.id : el.tagName.toLowerCase()) + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '') + ' "' + (el.textContent || '').trim().slice(0, 28) + '"';
  let n = 0;
  for (const el of document.querySelectorAll('a[href],button,[role=button],input,select,summary')) {
    const b = el.getBoundingClientRect();
    if (!b.width && !b.height) continue;
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    n++;
    const inScroller = !!el.closest('.tabs,[class*=scroll],.pics');   /* .pics: since 12 Dec a strip to swipe on phones; its next slides wait beyond the right edge */
    if (!inScroller && (b.right > W + 0.5 || b.left < -0.5) && !el.closest('.lb')) wide.push(desc(el) + ' [' + Math.round(b.left) + ' to ' + Math.round(b.right) + ']');
    if (b.width < 44 || b.height < 44) {
      const inText = el.tagName === 'A' && !!el.closest('.credit,.lead,.dsum,.txt,.tip,.know,.book,.pnote,.howto,li,p:not(.meta)');
      const key = (inText ? 'text link in ' : 'CONTROL ') + (el.id ? '#' + el.id : el.tagName.toLowerCase()) + '.' + String(el.className).trim().split(/\s+/).join('.') + (el.parentElement && el.parentElement.className && typeof el.parentElement.className === 'string' ? ' in .' + el.parentElement.className.trim().split(/\s+/)[0] : '');
      const k = key + ' "' + (el.textContent || '').trim().slice(0, 24) + '"';
      small[k] = small[k] || { w: Math.round(b.width), h: Math.round(b.height), n: 0 };
      small[k].n++;
    }
  }
  return { W, H: innerHeight, docScrollW: document.documentElement.scrollWidth, controls: n, small, wide: wide.slice(0, 8), vv: window.visualViewport ? +window.visualViewport.scale.toFixed(2) : null };
};

const STUBS = () => {           // neither path touches the real clipboard: both are replaced by recorders
  window.__rec = [];
  document.execCommand = function (c) { window.__rec.push({ path: 'selection', cmd: c, value: document.activeElement && document.activeElement.value, fs: document.activeElement ? getComputedStyle(document.activeElement).fontSize : null }); return window.__execOk; };
  if (navigator.clipboard) navigator.clipboard.writeText = function (t) { window.__rec.push({ path: 'clipboard api', value: t }); return window.__execOk ? Promise.resolve() : Promise.resolve(); };
  window.__execOk = true;
};

(async () => {
  // ================= picture guide, iPhone 13 (390 px), 2x pictures
  {
    const { browser, page, logs } = await openAt('okinawa-places.html', 390, 844, 6000, 2);
    await page.tap('.tabs button[data-f="5"]'); await page.waitForTimeout(500);
    r.gallery = await page.evaluate(() => {
      const cs = getComputedStyle(document.querySelector('h3.nm'));
      const cards = [...document.querySelectorAll('section:not([hidden]) article.place')];
      const lines = cards.map(c => { const h = c.querySelector('h3'), a = h.querySelector('a,.t'); return Math.round(a.getBoundingClientRect().height / parseFloat(cs.lineHeight)); });
      const ib = document.querySelector('.cp.ib').getBoundingClientRect(), nav = document.querySelector('.acts .ib:not(.cp)').getBoundingClientRect();
      return { cards: cards.length, copyButtons: document.querySelectorAll('.cp.ib').length, drawn: document.querySelectorAll('.cp.ib svg').length, navButtons: document.querySelectorAll('.acts .ib:not(.cp)').length,
        iconBox: [ib.width, ib.height], navBox: [nav.width, nav.height], gap: Math.round(nav.left - ib.right), radius: getComputedStyle(document.querySelector('.cp.ib')).borderRadius,
        titleLines: lines.reduce((m, x) => (m[x] = (m[x] || 0) + 1, m), {}), nameWidth: Math.round(document.querySelector('h3.nm a,.nm .t').getBoundingClientRect().width),
        legend: [...document.querySelectorAll('.howto i.ic svg')].length, rideLinks: [...document.querySelectorAll('.rlk .lk')].map(a => { const b = a.getBoundingClientRect(); return [a.textContent, Math.round(b.width), Math.round(b.height)]; }).slice(0, 2) };
    });
    await page.evaluate(STUBS);
    const card = (await page.$$('section:not([hidden]) article.place'))[1];
    await card.scrollIntoViewIfNeeded(); await page.waitForTimeout(400);
    const before = await page.evaluate(() => ({ y: scrollY, s: visualViewport.scale, acts: document.querySelectorAll('section:not([hidden]) article.place')[1].querySelector('.acts').getBoundingClientRect().width }));
    const clip0 = await card.boundingBox();
    await page.screenshot({ path: T + 'm1_card_icons.png', clip: { x: 0, y: Math.max(0, clip0.y - 8), width: 390, height: Math.min(560, clip0.height + 16) } });
    const cp = await card.$('.cp.ib');
    await cp.tap(); await page.waitForTimeout(450);
    r.copy1 = await page.evaluate((i) => { const c = document.querySelectorAll('section:not([hidden]) article.place')[i], b = c.querySelector('.cp.ib').getBoundingClientRect(), a = c.querySelector('.acts').getBoundingClientRect(), card = c.getBoundingClientRect(); return { rec: window.__rec, pill: c.querySelector('.cp.ib').textContent, cls: c.querySelector('.cp.ib').className, pillBox: [Math.round(b.width), Math.round(b.height)], actsBox: [Math.round(a.width), Math.round(a.height)], insideCard: b.left >= card.left && b.right <= card.right + 0.5, live: (document.getElementById('uiklive') || {}).textContent, y: scrollY, s: visualViewport.scale }; }, 1);
    r.copy1.moved = r.copy1.y - before.y; r.copy1.zoomed = r.copy1.s !== before.s; r.copy1.actsSame = r.copy1.actsBox[0] === Math.round(before.acts);
    await page.screenshot({ path: T + 'm2_card_copied.png', clip: { x: 0, y: Math.max(0, clip0.y - 8), width: 390, height: Math.min(560, clip0.height + 16) } });
    await page.waitForTimeout(1700);
    r.copy1.after = await page.evaluate(() => { const b = document.querySelectorAll('section:not([hidden]) article.place')[1].querySelector('.cp.ib'); return { cls: b.className, text: b.textContent, w: Math.round(b.getBoundingClientRect().width), svg: !!b.querySelector('svg') }; });
    // the clipboard API path: the selected-field copy is refused
    await page.evaluate(() => { window.__rec = []; window.__execOk = false; window.__apiOk = true; if (navigator.clipboard) navigator.clipboard.writeText = function (t) { window.__rec.push({ path: 'clipboard api', value: t }); return Promise.resolve(); }; });
    await cp.tap(); await page.waitForTimeout(300);
    r.copy2 = await page.evaluate(() => { const b = document.querySelectorAll('section:not([hidden]) article.place')[1].querySelector('.cp.ib'); return { rec: window.__rec, pill: b.textContent, cls: b.className }; });
    await page.waitForTimeout(1700);
    // both refused: the button says so and stays where it is
    await page.evaluate(() => { window.__rec = []; window.__execOk = false; if (navigator.clipboard) navigator.clipboard.writeText = function () { return Promise.reject(new Error('blocked')); }; });
    await cp.tap(); await page.waitForTimeout(300);
    r.copy3 = await page.evaluate(() => { const b = document.querySelectorAll('section:not([hidden]) article.place')[1].querySelector('.cp.ib'); return { rec: window.__rec.length, pill: b.textContent, cls: b.className, live: document.getElementById('uiklive').textContent }; });
    await page.screenshot({ path: T + 'm3_card_failed.png', clip: { x: 0, y: Math.max(0, clip0.y - 8), width: 390, height: Math.min(560, clip0.height + 16) } });
    await page.waitForTimeout(2900);
    // a tap on the name itself is not a copy
    r.nameTap = await page.evaluate(() => { window.__rec = []; window.__execOk = true; const a = document.querySelector('section:not([hidden]) article.place h3.nm a'); const stop = e => e.preventDefault(); a.addEventListener('click', stop); a.click(); return { rec: window.__rec.length, ok: !document.querySelector('.cp.ok') }; });
    // the top of the page: legend with the two icons
    await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(300);
    await page.screenshot({ path: T + 'm4_top.png', clip: { x: 0, y: 0, width: 390, height: 760 } });
    // audit, day by day
    r.audit.gallery390 = [];
    for (const d of [1, 2, 3, 4, 5, 6]) {
      await page.tap('.tabs button[data-f="' + d + '"]'); await page.waitForTimeout(350);
      const a = await page.evaluate(AUDIT); a.day = d; r.audit.gallery390.push(a);
    }
    await page.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await page.waitForTimeout(400);
    r.audit.galleryOpen = await page.evaluate(AUDIT); delete r.audit.galleryOpen.day;
    // the hit area of a one-line title: 9 px below its text the name itself answers, not the paragraph under it
    r.nameHit = await page.evaluate(() => { const out = []; for (const c of document.querySelectorAll('section:not([hidden]) article.place')) { const a = c.querySelector('h3.nm a,.nm .t'), b = a.getBoundingClientRect(); if (b.height < 26) { a.scrollIntoView({ block: 'center' }); const b2 = a.getBoundingClientRect(); const below = document.elementFromPoint(b2.left + b2.width / 2, b2.bottom + 9), above = document.elementFromPoint(b2.left + b2.width / 2, b2.top - 9); out.push({ title: a.textContent.slice(0, 30), textH: Math.round(b2.height), below: below && below.tagName, above: above && above.tagName }); } } return out.slice(0, 3); });
    await page.tap('.tabs button[data-f="1"]'); await page.waitForTimeout(300);
    await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(300);
    await page.tap('section:not([hidden]) article.place .pic'); await page.waitForTimeout(900);
    r.lightbox = await page.evaluate(() => ({ open: !document.getElementById('lb').hidden, caption: document.getElementById('lbcap').textContent.slice(0, 60) }));
    r.audit.lightbox = await page.evaluate(AUDIT); delete r.audit.lightbox.day;
    await shot(page, 'm10_lightbox');
    await page.tap('#lbx'); await page.waitForTimeout(400);
    r.lightboxClosed = await page.evaluate(() => document.getElementById('lb').hidden);
    await page.evaluate(() => document.querySelectorAll('details.phr,details.pbwrap,details:not(.phr):not(.pbwrap)').forEach(d => { d.open = !d.classList.contains('phr') && !d.classList.contains('pbwrap'); }));
    r.logsGallery = logs.filter(l => !/Expected value/.test(l)).slice(0, 6);
    await browser.close();
  }
  // ================= narrower phones: 375 (iPhone SE 2 / 8), 360 (a small Android), 320 (iPhone SE 1)
  r.audit.narrow = {};
  for (const [w, h] of [[375, 667], [360, 640], [320, 568]]) {
    const { browser, page } = await openAt('okinawa-places.html', w, h, 5000, 2);
    const days = [];
    for (const d of [1, 2, 3, 4, 5, 6]) { await page.tap('.tabs button[data-f="' + d + '"]'); await page.waitForTimeout(250); const a = await page.evaluate(AUDIT); a.day = d; delete a.small; days.push(a); }
    await page.tap('.tabs button[data-f="5"]'); await page.waitForTimeout(300);
    const info = await page.evaluate(() => { const cs = getComputedStyle(document.querySelector('h3.nm')); const cards = [...document.querySelectorAll('section:not([hidden]) article.place')];
      let longest = cards[0], lw = 0; cards.forEach(c => { const a = c.querySelector('h3 a,.t'); const n = a.getBoundingClientRect().height / parseFloat(cs.lineHeight); if (n > lw) { lw = n; longest = c; } });
      const ib = document.querySelector('.cp.ib').getBoundingClientRect(), name = longest.querySelector('h3 a,.t').getBoundingClientRect();
      return { nameWidth: Math.round(name.width), icon: [ib.width, ib.height], longestTitleLines: Math.round(lw), longest: longest.querySelector('h3').textContent.slice(0, 60) }; });
    // the card with the longest title, and a ride card
    const idx = await page.evaluate(() => { const cs = [...document.querySelectorAll('section:not([hidden]) article.place')]; let bi = 0, bh = 0; cs.forEach((c, i) => { const h = c.querySelector('h3 a,.t').getBoundingClientRect().height; if (h > bh) { bh = h; bi = i; } }); return bi; });
    const cards = await page.$$('section:not([hidden]) article.place');
    const target = cards[idx];
    await page.waitForTimeout(300);
    await target.screenshot({ path: T + 'm5_w' + w + '.png' });
    const ov = days.map(a => a.docScrollW > a.W ? a.day + ':' + a.docScrollW + '/' + a.W : null).filter(Boolean);
    r.audit.narrow[w] = { overflowDays: ov, wide: days.reduce((m, a) => m + a.wide.length, 0), ...info };
    await browser.close();
  }
  // ================= live map and built-in map page
  {
    const L = await open('okinawa-itinerary-live.html', { wait: 11000 });
    await L.page.tap('#tabs .tab:nth-child(6)'); await L.page.waitForTimeout(2200);
    await L.page.tap('#next'); await L.page.waitForTimeout(1500);
    await L.page.evaluate(STUBS);
    r.live = await L.page.evaluate(() => { const t = document.getElementById('stitle'), ib = t.querySelector('.cp.ib'), nav = t.querySelector('.ib:not(.cp)'); const b = ib.getBoundingClientRect(); return { title: t.querySelector('a,.t').textContent, display: getComputedStyle(t).display, copy: !!ib, drawn: !!ib.querySelector('svg'), iconBox: [b.width, b.height], navHref: nav.href.split('&')[2], noOldChip: !document.querySelector('#smeta .lk'), rideLinks: [...document.querySelectorAll('.rlk .lk')].map(a => { const x = a.getBoundingClientRect(); return [a.textContent, Math.round(x.width), Math.round(x.height)]; }) }; });
    await L.page.tap('#stitle .cp.ib'); await L.page.waitForTimeout(400);
    r.liveCopied = await L.page.evaluate(() => { const b = document.querySelector('#stitle .cp.ib'); const x = b.getBoundingClientRect(), t = document.getElementById('stitle').getBoundingClientRect(); return { rec: window.__rec.map(q => q.path + ':' + (q.value || '')), pill: b.textContent, cls: b.className, pillBox: [Math.round(x.width), Math.round(x.height)], insideTitle: x.left >= t.left && x.right <= t.right + 0.5, s: visualViewport.scale }; });
    await shot(L.page, 'm6_live_copied');
    await L.page.waitForTimeout(1700);
    await shot(L.page, 'm7_live_icons');
    r.markerHit = await L.page.evaluate(() => { const m = document.querySelector('.mk.cur') || document.querySelector('.mk:not(.past)'); if (!m) return null; m.scrollIntoView(); const b = m.getBoundingClientRect(); const circle = m.querySelector('.n').getBoundingClientRect(); const e = document.elementFromPoint(circle.right + 2, circle.top + circle.height / 2), e2 = document.elementFromPoint(circle.left - 2, circle.top + circle.height / 2); return { marker: m.textContent.slice(0, 20), circle: [Math.round(circle.width), Math.round(circle.height)], box: [Math.round(b.width), Math.round(b.height)], hit2pxRight: e ? (e.closest('.mk') ? 'marker' : e.tagName + '.' + String(e.className).slice(0, 30)) : null, hit2pxLeft: e2 ? (e2.closest('.mk') ? 'marker' : e2.tagName) : null }; });
    await L.page.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await L.page.waitForTimeout(400);
    r.audit.liveOpen = await L.page.evaluate(AUDIT); delete r.audit.liveOpen.day;
    await L.page.evaluate(() => document.querySelectorAll('.phr,.pbwrap').forEach(d => { d.open = false; }));
    r.logsLive = L.logs.filter(l => !/Expected value/.test(l)).slice(0, 6);
    await L.browser.close();

    const T2 = await open('okinawa-itinerary.html', { wait: 8000 });
    r.audit.rasterOverview = await T2.page.evaluate(AUDIT); delete r.audit.rasterOverview.day;
    const bs = await T2.page.$$('#tabs button'); for (const b of bs) { if ((await b.textContent()).trim().startsWith('Day 4')) { await b.tap(); break; } }
    await T2.page.waitForTimeout(2000);
    const st = await T2.page.$$('#steps button'); await st[1].tap(); await T2.page.waitForTimeout(1500);
    await T2.page.evaluate(STUBS);
    r.raster = await T2.page.evaluate(() => { const t = document.getElementById('stitle'), ib = t.querySelector('.cp.ib'), nav = t.querySelector('.ib:not(.cp)'); const b = ib ? ib.getBoundingClientRect() : null; return { title: t.querySelector('a,.t').textContent, display: getComputedStyle(t).display, copy: !!ib, drawn: !!(ib && ib.querySelector('svg')), iconBox: b ? [b.width, b.height] : null, navMode: nav ? nav.href.split('travelmode=')[1] : null, noOldChip: !document.querySelector('#smeta .lk') }; });
    await shot(T2.page, 'm8_raster_icons');
    r.audit.raster = await T2.page.evaluate(AUDIT);
    r.logsRaster = T2.logs.filter(l => !/Expected value/.test(l)).slice(0, 6);
    await T2.browser.close();
  }
  // ================= the picture guide inside a frame (the way the chat shows it)
  {
    const fs = require('fs');
    fs.writeFileSync(T + 'wrap_copy.html', '<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0}iframe{display:block;width:390px;height:5600px;border:0}</style></head><body><iframe src="file://' + HOME + 'okinawa-places.html"></iframe></body></html>');
    const b = await (require('playwright').webkit).launch(); const ctx = await b.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 2 }); const p = await ctx.newPage();
    await p.goto('file://' + T + 'wrap_copy.html', { waitUntil: 'load' }); await p.waitForTimeout(5000);
    const f = p.frames()[1];
    r.frame = await f.evaluate(() => ({ secure: window.isSecureContext, clip: !!(navigator.clipboard && navigator.clipboard.writeText), drawn: document.querySelectorAll('.cp.ib svg').length }));
    await f.evaluate(STUBS);
    const cp = await f.$('.cp.ib'); await cp.scrollIntoViewIfNeeded(); await cp.tap(); await p.waitForTimeout(400);
    r.frameCopy = await f.evaluate(() => { const b = document.querySelector('.cp.ib'); return { rec: window.__rec.map(q => q.path + ':' + q.value), pill: b.textContent, cls: b.className, ok: b.classList.contains('ok') }; });
    await p.screenshot({ path: T + 'm9_frame_copied.png', clip: { x: 0, y: 0, width: 390, height: 420 } });
    await b.close();
  }
  // one compact audit table
  const table = {};
  for (const [k, v] of Object.entries(r.audit)) {
    const all = Array.isArray(v) ? v : [v];
    table[k] = all.map(a => Object.assign({}, a, { small: Object.entries(a.small || {}).map(([n, x]) => n + ' ' + x.w + 'x' + x.h + (x.n > 1 ? ' ×' + x.n : '')) }));
  }
  r.audit = table;
  console.log(JSON.stringify(r, null, 1));
})().catch(e => { console.error('ERR', e.message, e.stack.split('\n').slice(0, 3).join(' | ')); console.log(JSON.stringify(r, null, 1)); process.exit(1); });
