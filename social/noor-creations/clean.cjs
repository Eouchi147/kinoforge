// node clean.cjs <film> <second> <out.png> : one picture of a film without its captions, full size, for a cover
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), [film, t, out] = process.argv.slice(2);
(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(__dirname, path.basename(q.url.split('?')[0])); fs.existsSync(f) ? r.end(fs.readFileSync(f)) : (r.statusCode = 404, r.end()) }).listen(0), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(`http://127.0.0.1:${srv.address().port}/${film}.html`); await p.evaluate(() => document.fonts.ready);
  const u = await p.evaluate(t => { try { SAY.length = 0 } catch { } try { cap = () => { } } catch { } frame(t); return C.toDataURL('image/png') }, +t); fs.writeFileSync(out, Buffer.from(u.split(',')[1], 'base64')); await b.close(); srv.close();
})();
