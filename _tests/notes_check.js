// 11–12 Dec 2026: the guide's notes (.tg) on the three pages, the phrase shells of the chat page, and (12 Dec) the photo strip to
// swipe on a phone (scroll snapping, the dots, the last photo flush with the left edge), one plan for Tuesday, the spellings of the ride cards,
// and Wednesday evening at Umikaji Terrace. WebKit, iPhone 13.  run: node notes_check.js
const { open, shot, HOME } = require('./iphone.js');
const fs = require('fs');
const W = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/pw/';
const CHAT = W + '../chat/okinawa-places.chat.html';
const r = {};
const audit = () => { const L = [...document.querySelectorAll('.tg')]; return { blocks: L.length, cards: document.querySelectorAll('article.place').length,
  li: L.reduce((a, x) => a + x.querySelectorAll('li').length, 0), boldLeads: L.reduce((a, x) => a + x.querySelectorAll('li b').length, 0),
  withHook: L.filter(x => x.querySelector('.tg-s') && x.querySelector('.tg-s').textContent.length > 20).length,
  label: L.length ? getComputedStyle(L[0].querySelector('ul'), '::before').content : '', font: L.length ? getComputedStyle(L[0]).fontSize : '',
  hookWeight: L.length ? getComputedStyle(L[0].querySelector('.tg-s')).fontWeight : '', overflowing: L.filter(x => x.scrollWidth > x.clientWidth + 1).length,
  hidden: L.filter(x => x.getBoundingClientRect().height === 0).length, docW: document.documentElement.scrollWidth, w: innerWidth,
  afterTxt: L.filter(x => x.previousElementSibling && x.previousElementSibling.classList.contains('txt')).length,
  contrast: (() => { const lum = c => { const m = (c.match(/[\d.]+/g) || [0, 0, 0]).map(Number), f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(m[0]) + 0.7152 * f(m[1]) + 0.0722 * f(m[2]); };
    const bgOf = e => { while (e) { const m = (getComputedStyle(e).backgroundColor.match(/[\d.]+/g) || []).map(Number); if (m.length >= 3 && (m.length < 4 || m[3] > 0.2)) return getComputedStyle(e).backgroundColor; e = e.parentElement; } return 'rgb(255,255,255)'; };
    const V = L.filter(x => x.getBoundingClientRect().height > 0); if (!V.length) return null; let out = 99; V.forEach(x => { const bg = lum(bgOf(x)); [x.querySelector('.tg-s'), x.querySelector('li'), x.querySelector('li b')].forEach(e => { if (!e) return; const a = lum(getComputedStyle(e).color), c = (Math.max(a, bg) + 0.05) / (Math.min(a, bg) + 0.05); if (c < out) out = c; }); }); return Math.round(out * 10) / 10; })(),
  boxBg: L.length ? getComputedStyle(L[0]).backgroundColor : '', fontSize: L.length ? getComputedStyle(L[0].querySelector('li')).fontSize : '', liColor: L.length ? getComputedStyle(L[0].querySelector('li')).color : '', leadColor: L.length ? getComputedStyle(L[0].querySelector('li b')).color : '',
  say: document.querySelectorAll('.rdest .say').length, rides: document.querySelectorAll('.ride').length, badgesWithSpelling: document.querySelectorAll('.rno small').length,
  stopSay: document.querySelectorAll('.rl .say').length }; };
const strips = () => { const S = [...document.querySelectorAll('.pics')].filter(p => p.querySelectorAll('.pic').length > 1);
  const rows = S.map(p => { const f = p.querySelector('.pic'), gap = parseFloat(getComputedStyle(p).columnGap), n = p.querySelectorAll('.pic').length, keep = p.scrollLeft; p.scrollLeft = 1e6; const end = p.scrollLeft, last = (n - 1) * (f.offsetWidth + gap); p.scrollLeft = keep;
    return { n, gap, flush: Math.abs(end - last) <= 1, short: +(last - end).toFixed(1), peek: Math.round(p.clientWidth - (f.offsetWidth + gap)) }; });
  return { strips: S.length, wrapped: S.filter(p => p.parentNode.classList.contains('ph')).length,
  dotsOk: S.filter(p => p.parentNode.querySelectorAll('.dots i').length === p.querySelectorAll('.pic').length).length,
  flex: S.filter(p => getComputedStyle(p).display === 'flex').length, firstOn: S.filter(p => p.parentNode.querySelector('.dots i.on') === p.parentNode.querySelectorAll('.dots i')[0]).length,
  photos: document.querySelectorAll('.pic').length, three: document.querySelectorAll('.pics.three').length, overflowX: S.filter(p => getComputedStyle(p).overflowX === 'auto').length,
  gap6: rows.filter(x => x.gap === 6).length, flush: rows.filter(x => x.flush).length, shortBy: Math.max(...rows.map(x => x.short)), peeks: [...new Set(rows.map(x => x.peek))] }; };
// one plan for Tuesday; Wednesday ends at the terrace; the ride cards carry a spelling for everything Japanese
const planAudit = () => { const d4 = document.querySelector('section[data-day="4"][data-plan="a"]'), d5 = document.querySelector('section[data-day="5"]');
  const JP = /[\u3040-\u30ff\u4e00-\u9fff]+/g, cards = [...document.querySelectorAll('.ride')], prob = [];
  cards.forEach(c => { const badge = (c.querySelector('.rno') || {}).textContent || ''; if (/[\u3040-\u30ff\u4e00-\u9fff]/.test(badge) && !/[a-z]/.test(badge)) prob.push('badge ' + badge);
    const d = c.querySelector('.rdest'); if (!d.querySelector('.say')) prob.push('dest without say: ' + d.textContent.slice(0, 20)); [...(d ? d.querySelectorAll(':scope > i:not(.say)') : [])].forEach(i => { for (const m of (i.textContent || '').matchAll(JP)) if (!/^\s*\([^)]*[A-Za-z][^)]*\)/.test(i.textContent.slice(m.index + m[0].length))) prob.push('via ' + m[0]); });
    const rl = c.querySelector('.rl'); if (rl) [...rl.querySelectorAll('b')].forEach(b => { if (!/[A-Za-z]/.test((b.nextSibling || {}).nodeValue || '') && !/[A-Za-z]/.test(((b.nextElementSibling || {}).textContent || ''))) prob.push('stop ' + b.textContent); }); });
  return { bar: !!document.querySelector('.pbar'), planEm: !!d4.querySelector('.dhead em'), planBSection: !!document.querySelector('section[data-plan="b"]'), cards4: d4.querySelectorAll('article.place').length, cards5: d5.querySelectorAll('article.place').length,
    d5heads: [...d5.querySelectorAll('h3 a, h3 .t')].map(x => x.textContent.slice(0, 34)), umikajiNote: !!(d5.querySelector('.tg') && [...d5.querySelectorAll('.tg-s')].some(x => /Senaga/.test(x.textContent))),
    rideCards: cards.length, withDestSay: cards.filter(c => c.querySelector('.rdest .say')).length, problems: prob, cards4text: [...d4.querySelectorAll('.ride')].map(c => c.textContent.replace(/\s+/g, ' ').slice(0, 210)) }; };
// a real scroll of the strip through the mouse wheel (the scrolling machinery of the browser, with its snapping), then the dots.
// Desktop WebKit 390 px wide: the mobile emulation of WebKit does not take a wheel; the strip is laid out by the width of the page.
async function wheel(page, tag, screenshot) {
  await page.evaluate(() => { document.querySelector('.tabs button[data-f="all"]').click(); }); await page.waitForTimeout(500);
  const pos = await page.evaluate(() => { const p = [...document.querySelectorAll('section[data-day="4"] .pics')].find(x => x.querySelectorAll('.pic').length > 1); p.scrollIntoView({ block: 'center' }); const b = p.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 }; });
  await page.mouse.move(pos.x, pos.y); await page.waitForTimeout(250);
  const before = await page.evaluate(() => { const p = [...document.querySelectorAll('section[data-day="4"] .pics')].find(x => x.querySelectorAll('.pic').length > 1); return p.scrollLeft; });
  await page.mouse.wheel(260, 0); await page.waitForTimeout(1800);
  const out = await page.evaluate(() => { const p = [...document.querySelectorAll('section[data-day="4"] .pics')].find(x => x.querySelectorAll('.pic').length > 1); const f = p.querySelector('.pic'), gap = parseFloat(getComputedStyle(p).columnGap); return { scrollLeft: p.scrollLeft, slide: f.offsetWidth + gap, on: [...p.parentNode.querySelectorAll('.dots i')].findIndex(x => x.className === 'on'), lbOpen: !document.getElementById('lb').hidden, docScrollX: scrollX }; });
  await page.mouse.wheel(260, 0); await page.waitForTimeout(1800);
  const second = await page.evaluate(() => { const p = [...document.querySelectorAll('section[data-day="4"] .pics')].find(x => x.querySelectorAll('.pic').length > 1); const f = p.querySelector('.pic'), gap = parseFloat(getComputedStyle(p).columnGap), n = p.querySelectorAll('.pic').length; return { scrollLeft: p.scrollLeft, last: (n - 1) * (f.offsetWidth + gap), on: [...p.parentNode.querySelectorAll('.dots i')].findIndex(x => x.className === 'on'), lbOpen: !document.getElementById('lb').hidden }; });
  if (screenshot) await screenshot(tag + '_after_wheel');
  return { before, ...out, snapped: Math.abs(out.scrollLeft - out.slide) <= 1.5, second, snappedLast: Math.abs(second.scrollLeft - second.last) <= 1.5 };
}
async function extras(ctx, tag, screenshot) {
  await ctx.evaluate(() => { document.querySelector('.tabs button[data-f="all"]').click(); }); await ctx.waitForTimeout(700);      // every day shown, so that every strip has its width
  const out = { stripsAtLoad: await ctx.evaluate(strips), plan: await ctx.evaluate(planAudit) };
  await ctx.evaluate(() => { document.querySelector('.tabs button[data-f="4"]').click(); }); await ctx.waitForTimeout(500);
  if (screenshot) await screenshot(tag + '_strip');
  return out;
}
(async () => {
  { // the saved guide
    const { browser, page, logs } = await open('okinawa-places.html', { wait: 6000 });
    r.saved = await page.evaluate(audit);
    r.savedX = await extras(page, 's1', (n) => shot(page, n));
    r.logsSaved = logs.slice(0, 5); await browser.close(); }
  { // the chat copy, inside a frame the way the chat shows it
    fs.writeFileSync(W + 'wrap.html', '<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;background:#eef1f5}iframe{display:block;width:390px;height:9000px;border:0}</style></head><body><iframe src="file://' + CHAT + '"></iframe></body></html>');
    const b = await (require('playwright').webkit).launch(); const ctx = await b.newContext({ ...require('playwright').devices['iPhone 13'], deviceScaleFactor: 1 }); const p = await ctx.newPage(); const L = [];
    p.on('pageerror', e => L.push('PAGEERROR ' + String(e).slice(0, 160)));
    await p.goto('file://' + W + 'wrap.html', { waitUntil: 'load' }); await p.waitForTimeout(8000);
    const f = p.frames()[1];
    r.chat = await f.evaluate(audit);
    r.chat.shells = await f.evaluate(() => { const Q = [...document.querySelectorAll('details.phr')]; return { n: Q.length, bare: Q.filter(d => !d.querySelector('summary')).length, noBody: Q.filter(d => !d.querySelector('.phr-l')).length, counts: Q.slice(0, 5).map(d => d.querySelector('summary').textContent) }; });
    r.chat.labels = await f.evaluate(() => { const B = [...document.querySelectorAll('.ib')]; return { n: B.length, named: B.filter(x => x.getAttribute('aria-label')).length, copy: B.filter(x => x.classList.contains('cp') && x.getAttribute('aria-label') === 'Copy the name').length }; });
    r.chatX = await extras(f, 'c1', async (n) => { await f.evaluate(() => { const p = [...document.querySelectorAll('section[data-day="4"] .pics')].find(x => x.querySelectorAll('.pic').length > 1); p.scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(400); await p.screenshot({ path: W + 'c1_chat_strip.png' }); });
    await f.evaluate(() => { document.querySelector('.tabs button[data-f="2"]').click(); }); await p.waitForTimeout(400);
    const ph = (await f.$$('section[data-day="2"] details.phr'))[1]; await (await ph.$('summary')).tap(); await p.waitForTimeout(600);
    r.chat.phr = await ph.evaluate(d => ({ open: d.open, rows: d.querySelectorAll('.phr-i').length, first: d.querySelector('.phr-i').textContent.slice(0, 30), summaryH: Math.round(d.querySelector('summary').getBoundingClientRect().height) }));
    await ph.evaluate(d => { d.open = false; });
    // a real tap on a photo of a strip opens that photo, numbered as it comes in the page
    await f.evaluate(() => { document.querySelector('.tabs button[data-f="4"]').click(); }); await p.waitForTimeout(400);
    const first = (await f.$$('section[data-day="4"][data-plan="a"] .pics.two .pic'))[0]; await first.scrollIntoViewIfNeeded(); await p.waitForTimeout(300); await first.tap(); await p.waitForTimeout(700);
    r.chat.tap = await f.evaluate(() => ({ open: !document.getElementById('lb').hidden, cnt: document.getElementById('lbcnt').textContent, cap: document.getElementById('lbcap').textContent.slice(0, 40) }));
    await f.evaluate(() => document.getElementById('lbx').click());
    // Wednesday evening in the chat copy: the three last cards
    await f.evaluate(() => { document.querySelector('.tabs button[data-f="5"]').click(); }); await p.waitForTimeout(400);
    r.chat.wed = await f.evaluate(() => [...document.querySelectorAll('section[data-day="5"] article.place')].slice(-3).map(c => c.querySelector('.tm').textContent + ' | ' + c.querySelector('h3 a, h3 .t').textContent + ' | ' + c.querySelector('.how').textContent + ' | rides ' + c.querySelectorAll('.ride').length + ' | note ' + !!c.querySelector('.tg')));
    await f.evaluate(() => { const c = [...document.querySelectorAll('section[data-day="5"] article.place')].slice(-2)[0]; c.scrollIntoView({ block: 'start' }); }); await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(400);
    await p.screenshot({ path: W + 'c2_chat_umikaji.png' });
    r.chat.errors = L; await b.close(); }
  { // the real scroll, on the saved guide and on the chat copy opened as a page of its own
    const bw = await (require('playwright').webkit).launch();
    for (const [name, file] of [['saved', HOME + 'okinawa-places.html'], ['chat', CHAT]]) {
      const c = await bw.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const pg = await c.newPage();
      await pg.goto('file://' + file, { waitUntil: 'load' }); await pg.waitForTimeout(5000);
      r.wheel = r.wheel || {}; r.wheel[name] = await wheel(pg, name, async (n) => { await pg.screenshot({ path: W + 'w1_' + name + '_after_wheel.png' }); });
      await c.close();
    }
    await bw.close(); }
  { // the live map
    const { browser, page, logs } = await open('okinawa-itinerary-live.html', { wait: 11000 });
    const tabs = await page.$$('#tabs .tab, #tabs button'); for (const tb of tabs) { if ((await tb.textContent()).trim().startsWith('Day 5')) { await tb.tap(); break; } } await page.waitForTimeout(2200);
    const out = [];
    for (let i = 0; i < 9; i++) { out.push(await page.evaluate(() => { const g = document.getElementById('stg'); return { n: [].findIndex.call(document.querySelectorAll('#steps button'), b => b.getAttribute('aria-current') === 'step') + 1, title: ((document.querySelector('#stitle a') || document.querySelector('#stitle .t') || {}).textContent || '').slice(0, 34), hidden: g.hidden, li: g.querySelectorAll('li').length, hook: ((g.querySelector('.tg-s') || {}).textContent || '').slice(0, 34), how: [].map.call(document.querySelectorAll('#smeta span'), x => x.textContent).join(' · ').slice(0, 40), rides: document.querySelectorAll('#srides .ride').length, say: document.querySelectorAll('#srides .say').length, overflow: document.documentElement.scrollWidth > innerWidth + 1 }; }));
      const nx = await page.$('#mnext'); if (!nx || await nx.evaluate(x => x.disabled)) break; await nx.tap(); await page.waitForTimeout(2200); }
    r.live = out; r.liveSay = await page.evaluate(() => ({ say: document.querySelectorAll('.rdest .say').length, stopSay: document.querySelectorAll('.rl .say').length, badges: document.querySelectorAll('.rno small').length, planB: D.some(d => d.b) })); r.logsLive = logs.filter(l => !/Image \"/.test(l) && !/Expected value/.test(l)).slice(0, 5);
    await browser.close(); }
  console.log(JSON.stringify(r));
})().catch(e => { console.error('ERR', e.message, e.stack.split('\n').slice(0, 3).join(' | ')); console.log(JSON.stringify(r)); process.exit(1); });
