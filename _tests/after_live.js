// the live map after the 9 Dec changes: Monday has one plan of seven steps, Tuesday's Plan B has five, the breakfast steps have their
// phrases, the icons in the step panel work (WebKit, iPhone 13).  run: node after_live.js
const { open, shot, state, T } = require('./iphone.js');
const r = {};
(async () => {
  const { browser, page, logs } = await open('okinawa-itinerary-live.html', { wait: 11000 });
  const tabs = await page.$$('#tabs .tab');
  r.tabs = [];
  for (const t of tabs) r.tabs.push((await t.textContent()).replace(/\s+/g, ' ').trim());
  await page.tap('#tabs .tab:nth-child(4)'); await page.waitForTimeout(2500);          // Day 3
  r.day3 = [];
  for (let i = 0; i < 12; i++) {
    const s = await page.evaluate(() => { const S = window.__dbg ? window.__dbg() : {}; const st = document.querySelector('#stitle'), det = document.querySelector('.detail');
      return { step: S.s, n: S.s === undefined ? null : null, title: st ? st.querySelector('a,.t').textContent : '', how: [].map.call(document.querySelectorAll('#smeta span'), x => x.textContent).join(' · '), rides: document.querySelectorAll('#srides .ride').length, busLinks: document.querySelectorAll('#srides .rlk .lk').length, icons: document.querySelectorAll('#stitle .ib').length, photo: !document.getElementById('sphoto').hidden, phr: (document.querySelector('#sphr summary') || {}).textContent || '', has: !!det && getComputedStyle(det).display !== 'none' }; });
    if (!s.has) break;
    r.day3.push(s);
    const next = await page.$('#mnext'); if (!next) break;
    const dis = await next.evaluate(b => b.disabled); if (dis) break;
    await next.tap(); await page.waitForTimeout(1300);
  }
  r.state3 = await state(page);
  await shot(page, 'a1_live_day3_bus');
  // the phrasebook of a breakfast step and the copy icon in the panel
  await page.tap('#tabs .tab:nth-child(5)'); await page.waitForTimeout(2200);          // Day 4, step 1 = breakfast
  await page.evaluate(() => { const d = document.querySelector('#sphr'); if (d) d.open = true; }); await page.waitForTimeout(500);
  r.breakfastPhr = await page.evaluate(() => { const rows = document.querySelectorAll('#sphr .phr-i'); return { label: (document.querySelector('#sphr summary') || {}).textContent, rows: rows.length, first: rows[0] ? rows[0].textContent.slice(0, 60) : '', noKana: ![...document.querySelectorAll('#sphr .romaji')].some(x => /[\u3040-\u30ff]/.test(x.textContent)) }; });
  r.breakfastTitle = await page.evaluate(() => document.querySelector('#stitle a,.t').textContent);
  await page.evaluate(() => { window.__rec = []; document.execCommand = function (c) { window.__rec.push('selection:' + c); return true; }; if (navigator.clipboard) navigator.clipboard.writeText = function (t) { window.__rec.push('api:' + t); return Promise.resolve(); }; });
  await page.tap('#stitle .cp.ib'); await page.waitForTimeout(350);
  r.panelCopy = await page.evaluate(() => { const b = document.querySelector('#stitle .cp.ib'); return { rec: window.__rec, pill: b.textContent, cls: b.className }; });
  await page.waitForTimeout(1700);
  await shot(page, 'a2_live_breakfast');
  // Wednesday evening (since 12 Dec 2026): the monorail to Akamine, the taxi up to Umikaji Terrace, the TK02 and the monorail home
  { const tabs = await page.$$('#tabs .tab'); for (const tb of tabs) { if ((await tb.textContent()).trim().startsWith('Day 5')) { await tb.tap(); break; } } await page.waitForTimeout(2600);
    r.switch = await page.evaluate(() => ({ planBswitchShown: !document.getElementById('switch').hidden, day4hasPlanB: !!D[3].b, day5steps: __dbg().steps().length }));
    r.day5evening = [];
    for (let i = 0; i < 9; i++) {
      const st = await page.evaluate(() => { const s = __dbg().step(); return { n: [].findIndex.call(document.querySelectorAll('#steps button'), b => b.getAttribute('aria-current') === 'step') + 1, title: (document.querySelector('#stitle a,.t') || {}).textContent, how: [].map.call(document.querySelectorAll('#smeta span'), x => x.textContent).join(' · '), mode: s[5], leg: s[6], rides: document.querySelectorAll('#srides .ride').length, says: [].map.call(document.querySelectorAll('#srides .say'), x => x.textContent), fare: (document.querySelector('#srides .rp') || {}).textContent, via: (document.querySelector('#srides .rdest > i:not(.say)') || {}).textContent, photo: !document.getElementById('sphoto').hidden, notes: !!document.querySelector('#stg .tg-s') }; });
      r.day5evening.push(st);
      if (st.n >= 9) break;
      const next = await page.$('#mnext'); if (!next || await next.evaluate(x => x.disabled)) break; await next.tap(); await page.waitForTimeout(1900);
    }
    await shot(page, 'a3_live_umikaji');
    // the ride cards of the whole plan on the live map: every Japanese name is followed by Latin letters
    r.rideCards = await page.evaluate(() => {
      const out = { rides: 0, problems: [] }; const JP = /[\u3040-\u30ff\u4e00-\u9fff]+/g;
      const check = (S) => S.forEach((s) => (s[12] || []).forEach((x) => {
        out.rides++;
        if (!x.say) out.problems.push('no spelling for the destination ' + x.dest);
        const via = x.via || '';
        for (const m of via.matchAll(JP)) { if (!/^\s*\([^)]*[A-Za-z][^)]*\)/.test(via.slice(m.index + m[0].length))) out.problems.push('via ' + m[0]); }
      }));
      D.forEach((day) => { check(day.s); if (day.b) check(day.b.s); });
      return out;
    });
  }
  r.overflow = await page.evaluate(() => ({ docW: document.documentElement.scrollWidth, W: innerWidth, small: [].map.call(document.querySelectorAll('#srides .lk, #stitle .ib, .links a, .mnav button, .tab'), x => { const b = x.getBoundingClientRect(); return [x.textContent.trim().slice(0, 18), Math.round(b.width), Math.round(b.height)]; }).filter(x => x[2] < 44 || (x[1] < 44 && !/tab|lk/.test(x[0]))) }));
  r.logs = logs.filter(l => !/Expected value/.test(l)).slice(0, 8);
  await browser.close();
  console.log(JSON.stringify(r, null, 1));
})().catch(e => { console.error('ERR', e.message, e.stack.split('\n').slice(0, 3).join(' | ')); console.log(JSON.stringify(r, null, 1)); process.exit(1); });
