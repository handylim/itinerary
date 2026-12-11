// Minimal Chrome DevTools Protocol driver for testing pages that need real network time.
// usage: node cdp.js <url> <waitMs> <outPng> [width] [height] [evalExpression] [actionsJson]
//   actionsJson: [{"type":"drag","x1":..,"y1":..,"x2":..,"y2":..}, {"type":"wheel","x":..,"y":..,"dy":..}, {"type":"click","x":..,"y":..}, {"type":"wait","ms":..}]
const { spawn } = require('child_process');
const fs = require('fs');
const CHROME = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/chrome/chrome-headless-shell/mac_arm-158.0.8127.88/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const [url, waitMs, out, W, H, expr, actionsJson] = process.argv.slice(2);
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const prof = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/chrome-prof-cdp-' + process.pid;
  const BIN = process.env.BROWSER || CHROME, HM = process.env.BROWSER ? '--headless=new' : '--headless';
  const ch = spawn(BIN, [HM, '--remote-debugging-port=0', '--use-angle=swiftshader', '--use-gl=angle', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl', '--user-data-dir=' + prof, '--no-first-run', '--hide-scrollbars', '--window-size=' + (W || 900) + ',' + (H || 700), 'about:blank'], { stderr: 'pipe' });
  let wsUrl = await new Promise(res => { let buf = ''; ch.stderr.on('data', d => { buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/); if (m) res(m[1]); }); });
  const ws = new WebSocket(wsUrl);
  await new Promise(r => ws.onopen = r);
  let id = 0; const pending = {}; const events = [];
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pending[m.id]) { pending[m.id](m); delete pending[m.id]; } else if (m.method) events.push(m); };
  const send = (method, params, sessionId) => new Promise(res => { const i = ++id; pending[i] = res; ws.send(JSON.stringify(Object.assign({ id: i, method, params: params || {} }, sessionId ? { sessionId } : {}))); });
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  const S = sessionId;
  await send('Page.enable', {}, S); await send('Runtime.enable', {}, S);
  await send('Emulation.setDeviceMetricsOverride', { width: +(W || 900), height: +(H || 700), deviceScaleFactor: 2, mobile: false }, S);
  await send('Page.navigate', { url }, S);
  await sleep(+waitMs || 8000);
  const acts = actionsJson ? JSON.parse(actionsJson) : [];
  for (const a of acts) {
    if (a.type === 'drag') {
      await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: a.x1, y: a.y1, button: 'left', buttons: 1, clickCount: 1 }, S);
      for (let i = 1; i <= 8; i++) await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: a.x1 + (a.x2 - a.x1) * i / 8, y: a.y1 + (a.y2 - a.y1) * i / 8, button: 'left', buttons: 1 }, S);
      await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: a.x2, y: a.y2, button: 'left', buttons: 0, clickCount: 1 }, S);
    } else if (a.type === 'wheel') {
      await send('Input.dispatchMouseEvent', { type: 'mouseWheel', x: a.x, y: a.y, deltaX: 0, deltaY: a.dy }, S);
    } else if (a.type === 'click') {
      await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: a.x, y: a.y, button: 'left', buttons: 1, clickCount: 1 }, S);
      await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: a.x, y: a.y, button: 'left', buttons: 0, clickCount: 1 }, S);
    } else if (a.type === 'pinch') {
      // two touch points moving apart
      const pt = (x, y, id) => ({ x, y, id, radiusX: 2, radiusY: 2, force: 1 });
      await send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [pt(a.cx - 40, a.cy, 1), pt(a.cx + 40, a.cy, 2)] }, S);
      for (let i = 1; i <= 6; i++) await send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [pt(a.cx - 40 - i * a.spread / 6, a.cy, 1), pt(a.cx + 40 + i * a.spread / 6, a.cy, 2)] }, S);
      await send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }, S);
    }
    if (a.type !== 'wait') await sleep(a.after || 300); else await sleep(a.ms);
  }
  if (expr) { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }, S); console.log('EVAL', JSON.stringify(r.result && (r.result.result ? r.result.result.value : r.result))); }
  const logs = events.filter(e => e.method === 'Runtime.consoleAPICalled' || e.method === 'Runtime.exceptionThrown').map(e => e.method === 'Runtime.exceptionThrown' ? 'EXC ' + (e.params.exceptionDetails.exception ? e.params.exceptionDetails.exception.description : e.params.exceptionDetails.text) : 'LOG ' + e.params.args.map(a => a.value !== undefined ? a.value : a.description).join(' '));
  if (logs.length) console.log(logs.slice(0, 12).join('\n'));
  if (out && out !== '-') { const shot = await send('Page.captureScreenshot', { format: 'png' }, S); fs.writeFileSync(out, Buffer.from(shot.result.data, 'base64')); }
  ws.close(); ch.kill();
  try { fs.rmSync(prof, { recursive: true, force: true }); } catch (e) {}
  process.exit(0);
})().catch(e => { console.error('CDP ERROR', e.message); process.exit(1); });
