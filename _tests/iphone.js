// iPhone emulation (WebKit) helper for Playwright. usage: const {open, shot, state} = require('./iphone.js');
const { webkit, devices } = require('playwright');
const T = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/pw/';
const HOME = '/Users/handy/.config/openchamber/chats/2026-11-28/session-38f6e8b3-406e-491d-9fcc-f03a9e0d353a/okinawa-trip/';
async function open(file, opts = {}) {
  const browser = await webkit.launch();
  const ctx = await browser.newContext({ ...devices['iPhone 13'], deviceScaleFactor: opts.scale || 1 });
  const page = await ctx.newPage();
  const logs = [];
  page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') logs.push(m.type() + ': ' + m.text().slice(0, 160)); });
  page.on('pageerror', e => logs.push('PAGEERROR: ' + String(e).slice(0, 200)));
  await page.goto('file://' + HOME + file, { waitUntil: 'load' });
  await page.waitForTimeout(opts.wait || 9000);
  return { browser, page, logs };
}
async function shot(page, name) { await page.screenshot({ path: T + name + '.png' }); }
// what the camera and the panel look like right now
async function state(page) {
  return page.evaluate(() => {
    const panel = document.querySelector('aside.panel'), det = document.querySelector('.detail'), nav = document.querySelector('.nav');
    const d = window.__dbg ? window.__dbg() : {};
    const pr = panel.getBoundingClientRect(), dr = det.getBoundingClientRect(), nr = nav.getBoundingClientRect();
    return { d: d.d, s: d.s, zoom: d.zoom, center: d.center, panelScroll: Math.round(panel.scrollTop), panelH: Math.round(panel.clientHeight),
      detailTopInPanel: Math.round(dr.top - pr.top), detailH: Math.round(dr.height), navTopInPanel: Math.round(nr.top - pr.top), panelScrollH: panel.scrollHeight,
      vv: window.visualViewport ? [Math.round(window.visualViewport.width), Math.round(window.visualViewport.height), window.visualViewport.scale] : null, inner: [innerWidth, innerHeight] };
  });
}
module.exports = { open, shot, state, T, HOME };
