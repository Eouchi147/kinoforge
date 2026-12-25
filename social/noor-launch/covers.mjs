// node covers.mjs <folder with the pictures named below> <out folder> [one film] : covers of the films whose opening picture is not a cover already
// Words stay inside the middle 3:4 of the picture (y 240 to 1680), the part a profile page shows.
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path';
const { chromium } = createRequire(import.meta.url)('playwright'), [src, out] = process.argv.slice(2), S = path.resolve(import.meta.dirname, '..');
const C = {
  'culture-wedding': ['ring.png', `.e{top:1165px;font:600 128px/.96 Newsreader;letter-spacing:-.035em;color:#2c2a1c}.a{top:1572px;font:600 56px/1.4 Alexandria;color:#6b5a34}`, 'Does a wedding<br>have to cost<br>a fortune?', 'هل يجب أن يكلّف الزواج ثروة؟'],
  'story-elephant': ['el.png', `.e{top:262px;font:400 182px/1 Fell;letter-spacing:-.02em;color:#1f1b14}.a{top:640px;font:700 84px/1.4 AmiriB;color:#7a3b22}`, 'The elephant<br>that refused', 'الفيل الذي أبى'],
  'made-astrolabe': ['astrolabe.png', `.e{top:1330px;font:600 112px/1 Newsreader;letter-spacing:-.03em;color:#fbf3dc;text-shadow:0 6px 30px #03150f}.a{top:1575px;font:600 54px/1.4 Alexandria;color:#f0c872}`, 'The phone of<br>1,000 years ago', 'هاتف من قبل ألف عام'],
  'creations-camel': ['camel.png', `.e{top:1225px;font:800 158px/.94 Baloo;letter-spacing:-.02em;color:#fff8e4;text-shadow:0 6px 0 #7a3f1c,0 14px 40px #5a2c1299}.a{top:1540px;font:700 78px/1.4 Bhai;color:#ffe08a;text-shadow:0 4px 0 #7a3f1c}`, 'A whole bath<br>in ten minutes', 'حوض كامل في عشر دقائق'],
  'lantern-ant': ['ant.png', `.e{top:262px;font:600 132px/.98 Newsreader;letter-spacing:-.03em;color:#2c2a1c}.a{top:545px;font:600 58px/1.4 Alexandria;color:#6b5a34}`, 'The ant who<br>saw them first', 'النملة التي رأتهم أولًا'],
  'lantern-bird': ['bird.png', `.e{top:1235px;font:600 158px/.96 Newsreader;letter-spacing:-.03em;color:#fffaf0;text-shadow:0 4px 34px #1f2a0ccc}.a{top:1552px;font:600 62px/1.4 Alexandria;color:#ffe9b0;text-shadow:0 2px 20px #1f2a0ccc}`, 'Give her<br>babies back', 'رُدّوا إليها فرخيها'],
  'creations-bee': ['bee.jpg', `.e{top:1140px;font:800 174px/.92 Baloo;letter-spacing:-.02em;color:#fff8e4;text-shadow:0 6px 0 #1d5a38,0 14px 40px #0d3a2499}.a{top:1480px;font:700 84px/1.4 Bhai;color:#ffd368;text-shadow:0 4px 0 #1d5a38}`, 'Who taught<br>the bee?', 'من علّم النحلة؟'],
  // the round, bold words of the drawn world: b(where the words stand, size, colour of their edge, colour of the Arabic)
  ...Object.fromEntries(Object.entries({
    'creations-jinn': ['jinn.png', 1215, 176, '#123c5a', '#ffd368', 'Who else<br>lives here?', 'من يعيش هنا غيرنا؟'],
    'creations-mountain': ['mountain.png', 1300, 150, '#5b2430', '#ffd368', 'The mountain<br>that loves you', 'جبل يحبّك'],
    'creations-rain': ['rain.png', 1290, 150, '#2a2f38', '#ffd98a', 'He ran out<br>into the rain', 'خرج إلى المطر'],
    'creations-you': ['you.png', 1270, 138, '#3f1f12', '#ffd368', 'The most<br>honoured mud', 'أكرم طين'],
    'names-hafiz': ['hafiz.png', 1392, 128, '#2a120c', '#ffd368', 'Lock it once.<br>Then sleep.', 'الحفيظ'],
    'names-latif': ['latif.png', 1120, 146, '#1d2823', '#ffe08a', 'What if your<br>worst year<br>was a door?', 'اللطيف'],
    'names-razzaq': ['razzaq.png', 1130, 150, '#33501f', '#fff2b0', 'No savings.<br>No plan B.<br>And it sings.', 'الرزّاق'],
    'names-sami': ['sami.png', 1330, 148, '#4a1a35', '#ffd9b0', 'You said it<br>so quietly', 'السميع'],
    'names-wadud': ['wadud.png', 1340, 128, '#101c2c', '#ffc78a', 'Alone in a room<br>full of people', 'الودود'],
    'names-nur': ['nur.png', 1360, 132, '#2c1206', '#ffd368', 'When you can\'t<br>see the way', 'النور'],
    'say-salam': ['salam.png', 1345, 144, '#4e3a1c', '#fff2c4', 'How do you<br>say it right?', 'السلام عليكم'],
  }).map(([i, [pic, y, z, edge, ar, en, a]]) => [i, [pic, `.e{top:${y}px;font:800 ${z}px/.94 Baloo;letter-spacing:-.02em;color:#fff8e4;text-shadow:0 6px 0 ${edge},0 14px 40px ${edge}cc}.a{top:${y + Math.round(z * .94 * en.split('<br>').length) + 14}px;font:700 80px/1.4 Bhai;color:${ar};text-shadow:0 4px 0 ${edge}}`, en, a]])),
  'story-basket': ['basket.png', `.e{top:318px;font:400 134px/.98 Fell;letter-spacing:-.02em;color:#fbf4e2;text-shadow:0 4px 30px #14100a,0 2px 8px #14100a}.a{top:575px;font:700 64px/1.4 AmiriB;color:#ffd9a0;text-shadow:0 2px 20px #14100a}`, 'The basket<br>on the river', 'السلّة على النهر'],
  'story-sleepers': ['sleepers.png', `.e{top:1290px;font:400 142px/.98 Fell;letter-spacing:-.02em;color:#1f1b14}.a{top:1590px;font:700 78px/1.4 AmiriB;color:#7a3b22}`, 'They slept for<br>300 years', 'ناموا ثلاثمئة عام'],
  'line-key': ['key.png', `.e{top:1330px;font:600 114px/1 Newsreader;letter-spacing:-.03em;color:#fff3dc;text-shadow:0 6px 30px #000}.a{top:1595px;font:600 54px/1.4 Alexandria;color:#f0c872}`, 'Three things<br>that stay after you', 'ثلاثة تبقى بعدك'],
  'world-baghdad': ['baghdad.png', `.e{top:290px;font:600 142px/.98 Newsreader;letter-spacing:-.03em;color:#fff3dc;text-shadow:0 6px 30px #000}.a{top:1420px;font:600 64px/1.4 Alexandria;color:#ff9a4a}`, 'The city drawn<br>with fire', 'مدينة رُسمت بالنار'],
  // one word in gold ink on the paper, and what it asks
  ...Object.fromEntries(Object.entries({
    'kalima': ['الصمد', 'You say it every day.<br>What does it mean?', 330], 'kalima-baraka': ['البركة', 'A small salary that<br>is always enough', 330], 'kalima-rahma': ['الرحمن الرحيم', 'Two names.<br>Why two?', 205],
    'kalima-salam': ['السلام عليكم', 'It does not<br>mean hello', 215], 'kalima-subhan': ['سبحان الله', 'Why does this word<br>mean to swim?', 255], 'kalima-taqwa': ['التقوى', 'A path full<br>of thorns', 330], 'kalima-tawba': ['التوبة', 'The gentlest<br>word we have', 330],
  }).map(([i, [w, en, z]]) => [i, ['paper.png', `.a{top:${720 - z}px;font:700 ${z}px/1.7 Aref;background:linear-gradient(100deg,#8a5a12,#d9a23a 30%,#f3cf78 48%,#b57a1d 70%,#8a5a12);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 3px 2px #5b3a0a55)}.e{top:1010px;font:700 96px/1.08 Bric;letter-spacing:-.02em;color:#3a3216}`, en, w]])),
};
const srv = http.createServer((q, r) => { const u = decodeURI(q.url), f = u.startsWith('/src/') ? path.join(src, u.slice(5)) : path.join(S, u); fs.existsSync(f) ? r.end(fs.readFileSync(f)) : (r.statusCode = 404, r.end()) }).listen(0);
const o = `http://127.0.0.1:${srv.address().port}`, b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
for (const [id, [pic, css, en, ar]] of Object.entries(C).filter(([i]) => !process.argv[4] || i == process.argv[4])) {
  await p.goto(o + '/x'); await p.setContent(`<!doctype html><meta charset=utf-8><base href="${o}/"><link rel=stylesheet href="/noor-films/fonts.css"><style>@font-face{font-family:Fell;src:url(/noor-story/IMFeENrm28P.ttf)}@font-face{font-family:AmiriB;src:url(/noor-story/Amiri-Bold.ttf)}@font-face{font-family:Aref;src:url(/noor-kalima/ArefRuqaa-Bold.ttf);font-weight:700}@font-face{font-family:Bric;src:url(/noor-kalima/Bricolage.ttf);font-weight:400 800}@font-face{font-family:Baloo;src:url(/noor-creations/Baloo2.ttf);font-weight:400 800}@font-face{font-family:Bhai;src:url(/noor-creations/Bhaijaan2.ttf);font-weight:400 800}
*{margin:0}body{width:1080px;height:1920px;overflow:hidden;background:url(/src/${pic}) 0 0/1080px 1920px}.e,.a{position:absolute;left:60px;right:60px;text-align:center;white-space:nowrap}.a{direction:rtl}${css}</style><div class=e>${en}</div><div class=a>${ar}</div>`);
  await p.evaluate(async () => { await document.fonts.ready; await new Promise(r => setTimeout(r, 300)) });
  console.log(id, await p.evaluate(() => [...document.querySelectorAll('.e,.a')].map(e => { const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(Math.round).join(' ') })), await p.evaluate(() => [...document.fonts].filter(f => f.status == 'loaded').map(f => f.family).join()));
  await p.screenshot({ path: `${out}/${id}.jpg`, type: 'jpeg', quality: 93 });
}
await b.close(); srv.close();
