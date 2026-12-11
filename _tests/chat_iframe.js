// the chat variant of the picture guide, shown inside a frame the way the chat shows it
// run: node chat_iframe.js /path/to/okinawa-places.chat.html   (without the path the frame is empty and the script waits for ever)
const { open, shot } = require('./iphone.js');
const fs = require('fs');
const HOME = '/Users/handy/.config/openchamber/chats/2026-11-28/session-38f6e8b3-406e-491d-9fcc-f03a9e0d353a/okinawa-trip/';
(async () => {
  const chatFile = process.argv[2];
  if (!chatFile || !fs.existsSync(chatFile)) { console.error('usage: node chat_iframe.js <chat html file>'); process.exit(2); }
  fs.writeFileSync('/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/pw/wrap.html', '<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;background:#eef1f5}iframe{display:block;width:390px;height:5200px;border:0}</style></head><body><iframe src="file://' + chatFile + '"></iframe></body></html>');
  const b = await (require('playwright').webkit).launch(); const ctx = await b.newContext({ ...require('playwright').devices['iPhone 13'], deviceScaleFactor: 1 }); const p = await ctx.newPage(); const L = [];
  p.on('pageerror', e => L.push('PAGEERROR ' + String(e).slice(0, 160)));
  try {
    await p.goto('file:///private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/pw/wrap.html', { waitUntil: 'load' }); await p.waitForTimeout(8000);
    const f = p.frames()[1];
    if (!f) throw new Error('the frame did not load');
    const r = {};
    r.vars = await f.evaluate(() => ({ card: getComputedStyle(document.documentElement).getPropertyValue('--card').trim(), cls: document.documentElement.className }));
    r.tabs = await f.evaluate(() => [].map.call(document.querySelectorAll('.tabs button'), b => b.textContent.replace(/\s+/g, ' ').trim()));
    r.days = await f.evaluate(() => [].map.call(document.querySelectorAll('.dhead'), b => b.textContent.replace(/\s+/g, ' ').trim().slice(0, 70)));
    r.imgs = await f.evaluate(() => { const im = [].slice.call(document.querySelectorAll('img')); return { n: im.length, broken: im.filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).length, local: im.filter(i => (i.getAttribute('src') || '').indexOf('/photos/') >= 0).length, first: (im[0] && im[0].getAttribute('src') || '').slice(-50) }; });
    r.cards = await f.evaluate(() => [].map.call(document.querySelectorAll('.place h3'), h => h.textContent.replace(/\s+/g, ' ').trim()).slice(0, 60));
    r.rideCards = await f.evaluate(() => [].slice.call(document.querySelectorAll('.ride')).filter(e => /ゆいレール/.test(e.textContent)).map(e => e.textContent.replace(/\s+/g, ' ').trim()).slice(0, 3));
    r.buttons = await f.evaluate(() => ({ copy: document.querySelectorAll('.cp.ib').length, drawn: document.querySelectorAll('.cp.ib svg').length, nav: document.querySelectorAll('.acts .ib:not(.cp)').length, busLinks: document.querySelectorAll('.rlk .lk').length }));
    await p.screenshot({ path: '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/pw/c1_chat_top.png' });
    const pic = await f.$('.pic'); await pic.scrollIntoViewIfNeeded(); await p.waitForTimeout(400); await pic.tap(); await p.waitForTimeout(1200);
    r.lb = await f.evaluate(() => ({ hidden: document.getElementById('lb').hidden, cls: document.getElementById('lb').className, lock: document.documentElement.classList.contains('lock'), cap: document.getElementById('lbcap').textContent.slice(0, 90), title: getComputedStyle(document.querySelector('#lbcap b')).color }));
    await p.screenshot({ path: '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/pw/c2_chat_lightbox.png' });
    await (await f.$('#lbx')).tap(); await p.waitForTimeout(500);
    r.lbShut = await f.evaluate(() => ({ hidden: document.getElementById('lb').hidden, lock: document.documentElement.classList.contains('lock') }));
    // Monday in the chat copy: the order of the afternoon that was changed on 10 Dec
    await f.evaluate(() => { const t = document.querySelector('.tabs button[data-f="3"]'); t.click(); }); await p.waitForTimeout(500);
    r.day3 = await f.evaluate(() => [...document.querySelectorAll('section[data-day="3"] article.place')].map(c => c.querySelector('.tm').textContent + ' ' + c.querySelector('h3 a').textContent.slice(0, 44) + (c.querySelector('.pic img') ? ' [photo]' : ' [no photo]')));
    r.errors = L;
    console.log(JSON.stringify(r));
  } finally { await b.close(); }
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
