// crop a region of an image with WebKit's canvas: node crop.js <image> <sx> <sy> <sw> <sh> <scale> <out.png>
const { webkit } = require('/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/pw/node_modules/playwright');
const fs = require('fs');
const [img, sx, sy, sw, sh, sc, out] = process.argv.slice(2);
(async () => {
  const b = await webkit.launch(); const p = await b.newPage();
  await p.goto('file://' + process.cwd() + '/blank.html');
  const data = await p.evaluate(async ([src, sx, sy, sw, sh, sc]) => {
    const im = new Image(); im.src = src; await im.decode();
    const c = document.createElement('canvas'); c.width = Math.round(sw * sc); c.height = Math.round(sh * sc);
    c.getContext('2d').drawImage(im, sx, sy, sw, sh, 0, 0, c.width, c.height); return c.toDataURL('image/png');
  }, [img.startsWith('/') ? 'file://' + img : 'file://' + process.cwd() + '/' + img, +sx, +sy, +sw, +sh, +sc]);
  fs.writeFileSync(out, Buffer.from(data.split(',')[1], 'base64')); await b.close();
})();
