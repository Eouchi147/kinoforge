// node words.mjs <plan.json> <out dir> [t t t...] : the words of the cut on nothing, one png a frame (or only the seconds asked for)
import {createRequire} from 'module'; import fs from 'fs'; import path from 'path'; const {chromium} = createRequire(import.meta.url)('playwright')
const [pl, out, ...only] = process.argv.slice(2), P = JSON.parse(fs.readFileSync(pl)); fs.mkdirSync(out, {recursive: true})
const b = await chromium.launch(), p = await b.newPage({viewport: P.D?.tall ? {width: 1080, height: 1920} : {width: 1920, height: 1080}}); p.on('pageerror', e => { console.error(e); process.exit(1) }); await p.goto('file://' + path.resolve(import.meta.dirname, process.env.PAGE || 'words.html')); await p.evaluate(o => window.set(o), P)
await p.evaluate(async () => { document.body.innerHTML = '<div class="s"><div class="e">Aa 0</div><div class="a">ا ٦</div></div><div class="t"><div class="n">M</div></div><div class="p"><div class="n">M</div></div>'; await Promise.all(['500 40px Newsreader', '600 40px Newsreader', '500 40px "Noto Naskh Arabic"', '600 40px "Noto Naskh Arabic"'].map(f => document.fonts.load(f, 'Aa1ا٦'))); await document.fonts.ready })
let last = null, lf = null; const T = only.length ? only.map(x => Math.round(x * 24)) : [...Array(Math.round(P.secs * 24)).keys()]
for (const i of T) { const h = await p.evaluate(t => { draw(t); return document.body.innerHTML }, i / 24), f = `${out}/${String(i).padStart(5, '0')}.png`; if (h === last) fs.copyFileSync(lf, f); else await p.screenshot({path: f, omitBackground: true}); last = h; lf = f }
await b.close()
