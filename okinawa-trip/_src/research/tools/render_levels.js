// Render one base-map level image for the built-in map page. usage: node render_levels.js <out.png> <b0,b1,b2,b3> <r> <light|dark>
const { spawn } = require('child_process'); const fs = require('fs'); const path = require('path');
const [out, bs, r, theme] = process.argv.slice(2);
const b = bs.split(',').map(Number), KX = Math.cos(26.42 * Math.PI / 180);
const W = Math.round((b[2] - b[0]) * KX * +r), H = Math.round((b[3] - b[1]) * +r);
const sleep = ms => new Promise(res => setTimeout(res, ms));
(async () => {
  const prof = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/chrome-prof-lv-' + process.pid;
  const BIN = process.env.BROWSER || '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser';
  const ch = spawn(BIN, ['--headless=new', '--remote-debugging-port=0', '--user-data-dir=' + prof, '--no-first-run', '--hide-scrollbars', '--window-size=' + W + ',' + H, '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', 'about:blank'], { stderr: 'pipe' });
  let wsUrl = await new Promise(res => { let buf = ''; ch.stderr.on('data', d => { buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/); if (m) res(m[1]); }); });
  const ws = new WebSocket(wsUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const pending = {};
  ws.onmessage = e => { const x = JSON.parse(e.data); if (x.id && pending[x.id]) { pending[x.id](x); delete pending[x.id]; } };
  const send = (method, params, sessionId) => new Promise(res => { const i = ++id; pending[i] = res; ws.send(JSON.stringify(Object.assign({ id: i, method, params: params || {} }, sessionId ? { sessionId } : {}))); });
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId: S } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Page.enable', {}, S); await send('Runtime.enable', {}, S);
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }, S);
  if (theme === 'dark') await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: 'dark' }] }, S);
  await send('Page.navigate', { url: 'file://' + path.resolve(__dirname, 'render_level.html') + '?b=' + bs + '&r=' + r + '&theme=' + theme }, S);
  let title = '';
  for (let i = 0; i < 80 && !/^DONE/.test(title); i++) { await sleep(1000); const r = await send('Runtime.evaluate', { expression: 'document.title', returnByValue: true }, S); title = r.result && r.result.result ? r.result.result.value : ''; }
  await sleep(2500);
  const shot = await send('Page.captureScreenshot', { format: 'png' }, S);
  fs.writeFileSync(out, Buffer.from(shot.result.data, 'base64'));
  console.log(out, W + 'x' + H, title);
  ws.close(); ch.kill();
  try { fs.rmSync(prof, { recursive: true, force: true }); } catch (e) {}
  process.exit(0);
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
