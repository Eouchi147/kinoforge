// The words on today's learning boards and on the page of a scholar, set in Amiri from the Uthmani text (assets/rasm/text.json): node lawh.mjs <out folder> writes black words on white
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const { chromium } = createRequire(import.meta.url)('playwright'); const H = path.dirname(fileURLToPath(import.meta.url)), T = JSON.parse(fs.readFileSync(H + '/../assets/rasm/text.json')), out = process.argv[2], font = fs.readFileSync(H + '/../assets/rasm/Amiri.ttf').toString('base64');
const B = { lawh1: ['112', 640, 1300, 96], lawh2: ['94', 690, 1300, 78], lawh3: ['95', 740, 1300, 72], lawh4: ['108', 640, 1300, 100], lawh5: ['103', 640, 1300, 90], lawh6: ['97', 690, 1300, 78], mulk: ['67', 1100, 1500, 74], lawh7: ['word', 640, 1300, 170] }, BS = 'بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ';
const b = await chromium.launch(), p = await b.newPage();
for (const [n, [s, w, h, fs_]] of Object.entries(B)) {
  const one = s === 'word', L = one ? Array(3).fill('ٱلْمَلَٰٓئِكَةُ') : T[s].slice(0, n === 'mulk' ? 5 : 99), top = one ? '' : BS; if (!one) L[0] = L[0].split(' ').slice(4).join(' ');  // lawh7: one long word, written three times by a child that practises
  await p.setViewportSize({ width: w, height: h });
  await p.setContent(`<style>@font-face{font-family:A;src:url(data:font/ttf;base64,${font})}*{margin:0}body{width:${w}px;height:${h}px;background:#fff;color:#000;font:${fs_}px/1.72 A;direction:rtl;overflow:hidden}h1{font:inherit;font-size:.86em;white-space:nowrap;text-align:center;margin-bottom:.1em}p{text-align:center}</style><div id=x><h1>${top}</h1><p>${one ? L.join('<br>') : L.join(' ۝ ') + (n === 'mulk' ? '' : ' ۝')}</p></div>`);
  await p.evaluate(() => document.fonts.ready); let f = fs_; while (await p.evaluate(h => document.getElementById('x').scrollHeight > h, h) && f > 30) { f -= 2; await p.evaluate(f => document.body.style.fontSize = f + 'px', f); }
  await p.screenshot({ path: `${out}/${n}.png` }); console.log(n, f);
}
await b.close();
