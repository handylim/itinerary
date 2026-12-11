// Chrome DevTools Protocol driver: runs a JSON script of steps against one page.
// usage: node cdp2.js <url> <script.json> [width] [height]
//   script: array of steps, each one of:
//     {"wait": ms} | {"shot": "file.png"} | {"eval": "js expression"} | {"act": {"type":"drag"|"wheel"|"click"|"pinch", ...}}
//   "click" takes x,y or a css "sel" (resolved in the page); "key" sends a key ("ArrowRight").
// Env: BROWSER=/path/to/chrome ( Brave etc.) else the headless shell. SIZE=1280x800, SCALE=2, DARK=1, MOBILE=1.
const { spawn } = require('child_process');
const fs = require('fs');
const CHROME = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/chrome/chrome-headless-shell/mac_arm-158.0.8127.88/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const [url, scriptPath] = process.argv.slice(2);
const script = JSON.parse(fs.readFileSync(scriptPath, 'utf8'));
const m = (process.env.SIZE || '1280x800').split('x');
const W = +m[0], H = +m[1];
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const prof = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/chrome-prof-cdp2-' + process.pid;
  const BIN = process.env.BROWSER || CHROME, HM = process.env.BROWSER ? '--headless=new' : '--headless';
  const ch = spawn(BIN, [HM, '--remote-debugging-port=0', '--user-data-dir=' + prof, '--no-first-run', '--hide-scrollbars', '--window-size=' + W + ',' + H,
    ...(process.env.MOBILE ? ['--enable-touch-drag-drop'] : []), 'about:blank'], { stderr: 'pipe' });
  let wsUrl = await new Promise(res => { let buf = ''; ch.stderr.on('data', d => { buf += d; const x = buf.match(/DevTools listening on (ws:\/\/\S+)/); if (x) res(x[1]); }); });
  const ws = new WebSocket(wsUrl);
  await new Promise(r => ws.onopen = r);
  let id = 0; const pending = {}; const events = [];
  ws.onmessage = e => { const x = JSON.parse(e.data); if (x.id && pending[x.id]) { pending[x.id](x); delete pending[x.id]; } else if (x.method) events.push(x); };
  const send = (method, params, sessionId) => new Promise(res => { const i = ++id; pending[i] = res; ws.send(JSON.stringify(Object.assign({ id: i, method, params: params || {} }, sessionId ? { sessionId } : {}))); });
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId: S } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Page.enable', {}, S); await send('Runtime.enable', {}, S);
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: +(process.env.SCALE || 2), mobile: !!process.env.MOBILE }, S);
  if (process.env.DARK || process.env.LIGHT) await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: process.env.DARK ? 'dark' : 'light' }] }, S);
  if (process.env.MOBILE) await send('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 5 }, S);
  await send('Page.navigate', { url }, S);
  const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }, S); console.log('EVAL', JSON.stringify(r.result && r.result.result ? (r.result.result.value !== undefined ? r.result.result.value : r.result.result.description) : r.result)); };
  const center = async sel => { const r = await send('Runtime.evaluate', { expression: '(function(){var e=document.querySelector(' + JSON.stringify(sel) + ');if(!e)return null;var b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2];})()', returnByValue: true }, S); return r.result.result.value; };
  for (const step of script) {
    if (step.nav) {
      await send('Page.navigate', { url: step.nav }, S); await sleep(step.after || 9000);
      if (step.eval) {
        const run = async () => { const r = await send('Runtime.evaluate', { expression: step.eval, returnByValue: true, awaitPromise: true }, S); return r.result && r.result.result ? (r.result.result.value !== undefined ? r.result.result.value : (r.result.exceptionDetails ? 'EXC ' + JSON.stringify(r.result.exceptionDetails).slice(0, 200) : r.result.result.description)) : JSON.stringify(r.result).slice(0, 300); };
        let v = await run();
        try { const d = JSON.parse(v); if (d && d.first) { await send('Page.navigate', { url: d.first }, S); await sleep(6500); v = await run(); } } catch (e) {}
        console.log('NAVEVAL ' + (step.tag || '') + ' ' + v);
      }
    }
    else if (step.wait) await sleep(step.wait);
    else if (step.eval) await ev(step.eval);
    else if (step.shot) { const shot = await send('Page.captureScreenshot', { format: 'png' }, S); fs.writeFileSync(step.shot, Buffer.from(shot.result.data, 'base64')); console.log('SHOT', step.shot); }
    else if (step.key) { for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: step.key, code: step.key, windowsVirtualKeyCode: step.key === 'ArrowRight' ? 39 : step.key === 'ArrowLeft' ? 37 : step.key === 'Escape' ? 27 : 0 }, S); await sleep(step.after || 300); }
    else if (step.act) {
      const a = step.act;
      if (a.type === 'click') {
        const c = a.sel ? await center(a.sel) : [a.x, a.y];
        await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: c[0], y: c[1], button: 'left', buttons: 1, clickCount: 1 }, S);
        await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: c[0], y: c[1], button: 'left', buttons: 0, clickCount: 1 }, S);
      } else if (a.type === 'drag') {
        await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: a.x1, y: a.y1, button: 'left', buttons: 1, clickCount: 1 }, S);
        for (let i = 1; i <= 10; i++) { await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: a.x1 + (a.x2 - a.x1) * i / 10, y: a.y1 + (a.y2 - a.y1) * i / 10, button: 'left', buttons: 1 }, S); await sleep(16); }
        await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: a.x2, y: a.y2, button: 'left', buttons: 0, clickCount: 1 }, S);
      } else if (a.type === 'wheel') await send('Input.dispatchMouseEvent', { type: 'mouseWheel', x: a.x, y: a.y, deltaX: 0, deltaY: a.dy }, S);
      else if (a.type === 'pinch') {
        const pt = (x, y, i) => ({ x, y, id: i, radiusX: 2, radiusY: 2, force: 1 });
        await send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [pt(a.cx - 60, a.cy, 1), pt(a.cx + 60, a.cy, 2)] }, S);
        for (let i = 1; i <= 8; i++) { await send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [pt(a.cx - 60 - i * a.spread / 8, a.cy, 1), pt(a.cx + 60 + i * a.spread / 8, a.cy, 2)] }, S); await sleep(16); }
        await send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }, S);
      }
      await sleep(a.after || step.after || 400);
    }
  }
  const logs = events.filter(e => e.method === 'Runtime.consoleAPICalled' || e.method === 'Runtime.exceptionThrown' || e.method === 'Log.entryAdded')
    .map(e => e.method === 'Runtime.exceptionThrown' ? 'EXC ' + (e.params.exceptionDetails.exception ? e.params.exceptionDetails.exception.description : e.params.exceptionDetails.text)
      : e.method === 'Log.entryAdded' ? 'LOG ' + e.params.entry.level + ' ' + e.params.entry.text + (e.params.entry.url ? ' ' + e.params.entry.url.slice(0, 80) : '')
      : 'CON ' + e.params.type + ' ' + e.params.args.map(a => a.value !== undefined ? a.value : a.description).join(' '));
  if (logs.length) console.log(logs.slice(0, 25).join('\n'));
  ws.close(); ch.kill();
  try { fs.rmSync(prof, { recursive: true, force: true }); } catch (e) {}
  process.exit(0);
})().catch(e => { console.error('CDP ERROR', e.message); process.exit(1); });
