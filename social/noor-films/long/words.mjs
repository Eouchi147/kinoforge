// The words of a long film as clear pictures with nothing behind them, one per line, chapter and verse line. words.mjs film-cave out [only,these,numbers]
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const { chromium } = createRequire(import.meta.url)('playwright');
const H = path.dirname(fileURLToPath(import.meta.url)), [film, out, only] = process.argv.slice(2), F = JSON.parse(fs.readFileSync(`${H}/${film}.film.json`)), TALL = !!F.tall, [PW, PH] = TALL ? [1080, 1920] : [1920, 1080], V = JSON.parse(fs.readFileSync(`${H}/verses-long.json`)), T = { 'film-cave': ['The Cave', 'الغار'], 'film-road': ['The Road', 'الطريق'], 'film-badr': ['The Wells of Badr', 'آبار بدر'], 'film-decree': ['The Night of Decree', 'ليلة القدر'], 'film-trailer': ['This Ramadan', 'في رمضان', ['The Cave', 'The Road', 'The Wells of Badr', 'The Night of Decree'].map(x => `<span style="margin:0 30px">${x}</span>`).join('')], 'film-eid': ['The Morning After', 'صباح العيد'] }[film.replace(/-(tall|piece)$/, '')];
if (film.endsWith('-piece')) T[2] = '<span>The whole film:</span><span>Noor Codex on YouTube</span>';
fs.mkdirSync(out, { recursive: true });
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;'), ayahEnd = n => `\u00A0<i>\u06DD${String(n).replace(/\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d])}</i>`;
const SHOW = { "Remember her name.": "Remember her name. Khadijah.",
  "He is a slave, from Africa. Remember this man.": "He is a slave, from Africa. His name is Bilal.",
  "He is the Prophet's cousin. He says:": "He is the Prophet's cousin, Jafar. He says:",
  "Yes, says the young man.": "Yes, says Jafar.",
  "And then his wife.": "And then his wife, Khadijah.",
  "There is a green town, up in the mountains.": "There is a green town, up in the mountains. Ta'if.",
  "The people of the green town had told him: go away.": "The people of Ta'if had told him: go away.",
  "Instead, he asks his young cousin to stay behind,": "Instead, he asks his young cousin, Ali, to stay behind,",
  "His cousin lies down in his bed.": "Ali lies down in his bed.",
  "And one man hears about it.": "And one man, Suraqah, hears about it.",
  "He was free now.": "Bilal was free now.",
  "We will go to the wells. We will eat, and drink, for three days.": "We will go to the wells of Badr. We will eat, and drink, for three days.",
  "It is a place with some wells, and a sandy valley.": "Badr is a place with some wells, and a sandy valley.",
  "There is a man with a few dates in his hand.": "There is a man, Umayr, with a few dates in his hand.",
  "He looks at the dates.": "Umayr looks at the dates.",
  "And before that, the necklace had belonged to her mother.": "And before that, the necklace had belonged to her mother, Khadijah.",
  "He used to write for the Prophet.": "His name is Zayd. He used to write for the Prophet.",
  "And then with a woman. She guarded it at home.": "And then with a woman, Hafsah. She guarded it at home.",
  "He was a scholar in West Africa.": "His name was Omar, and he was a scholar in West Africa." }; // names an English voice should not try to say are only on screen
const soft = 'text-shadow:0 0 3px #000a,0 2px 14px #000c,0 0 44px #0009';
const css = `<style>@font-face{font-family:'Amiri Quran';src:url(../fonts/amiri-quran-arabic-400-normal.woff2)}*{margin:0;box-sizing:border-box}html,body{width:${PW}px;height:${PH}px;overflow:hidden;background:transparent;color:#fff}
.low{position:absolute;left:180px;right:180px;bottom:64px;text-align:center;text-wrap:balance}.mid{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;text-wrap:balance}
.e{font:500 43px/1.22 Newsreader;letter-spacing:-.005em;${soft}}.a{font:500 37px/1.6 'Noto Naskh Arabic';direction:rtl;color:#f4e6c6;margin-top:4px;${soft}}
.mid .e{font-size:76px;max-width:1500px}.mid .a{font-size:52px;margin-top:22px}.ch{font:500 92px/1.05 Newsreader;letter-spacing:-.02em;text-shadow:0 2px 24px #000b,0 0 90px #0009}
.q{font-family:'Amiri Quran';direction:rtl;line-height:2.05;max-width:1560px;text-shadow:0 2px 22px #000b,0 0 80px #000a}.q i{font-style:normal;font-size:.8em;color:#EDAD33}
.t{font:400 40px/1.36 Newsreader;max-width:1440px;margin-top:26px;color:#efe7d6;${soft}}.r{font:500 28px/1 Newsreader;color:#EDAD33;margin-top:34px;text-shadow:0 2px 14px #000c}
.title{font:500 190px/1 Newsreader;letter-spacing:.1em;padding-left:.1em;text-shadow:0 0 90px #0009}
${TALL ? `.low{left:100px;right:100px;bottom:400px}.e{font-size:66px;line-height:1.14}.a{font-size:54px;line-height:1.55;margin-top:10px}.mid .e{font-size:92px;max-width:880px}.mid .a{font-size:70px}.q{max-width:940px;font-size:66px!important;line-height:1.95}.t{max-width:860px;font-size:50px;line-height:1.3}.mid .r{font-size:36px}.top{position:absolute;left:90px;right:90px;top:250px;text-align:center}.top .e{font-size:50px}.mid:has(.q){padding-bottom:640px}.top .a{font-size:44px;margin-top:2px}.mid .r span{display:block;margin:0 0 12px!important;font-size:52px}.title{font-size:${film.endsWith('-piece') ? 134 : 150}px!important;line-height:1.08;letter-spacing:.06em;max-width:960px}` : ''}</style>`;  // tall: the words stand above the buttons and texts that the phone networks lay over a film
const page = `${H}/.w-${film}.html`; fs.writeFileSync(page, `<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="../fonts.css">${css}<div id="o"></div>`);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: PW, height: PH } }), J = []; await p.goto('file://' + page);
const shot = async (n, h) => {
  if (only && !only.split(',').includes(n.split('-')[0])) return;
  const box = await p.evaluate(async h => {
    const o = document.querySelector('#o'); o.innerHTML = h; const E = [...o.querySelectorAll('*')].filter(e => e.textContent);
    await Promise.all(E.map(e => { const s = getComputedStyle(e); return document.fonts.load(`${s.fontWeight} 40px ${s.fontFamily}`, e.textContent.slice(0, 60)) })); await document.fonts.ready;
    return E.map(e => { const r = document.createRange(); r.selectNodeContents(e); const q = r.getBoundingClientRect(); return [q.left, q.top, q.right, q.bottom].map(Math.round) }) }, h);
  if (box.some(q => q[0] < (TALL ? 60 : 90) || q[1] < 40 || q[2] > PW - (TALL ? 60 : 90) || q[3] > PH - 40)) console.log('outside', n, JSON.stringify(box[0]));
  await p.screenshot({ path: `${out}/${n}.png`, omitBackground: true }) };
const black = t => F.shots.filter(s => s.at <= t + .02).pop().set === 'black';
for (const [i, w0] of F.words.entries()) {
  const nx = F.words[i + 1], pv = F.words[i - 1], tiny = (a, b) => a && b && a.kind === 'line' && b.kind === 'line' && a.secs < 1.1 && a.text.length > 6 && b.at - a.at < 1.5 && a.text.length + b.text.length < 72;  // two words said quickly stay with the line that follows
  if (tiny(pv, w0) && !tiny(F.words[i - 2], pv)) continue;
  const w = tiny(w0, nx) ? { ...w0, text: `${w0.text} ${nx.text}`, sub: `${w0.sub} ${nx.sub}`, secs: nx.at + nx.secs - w0.at } : w0;
  const n = String(i).padStart(4, '0');
  if (w.kind === 'chapter') { await shot(n, `<div class="mid"><div class="ch">${esc(w.text)}</div></div>`); J.push({ ...w, png: [n] }) }
  else if (w.kind === 'label') { await shot(n, `<div class="top"><div class="e">${esc(w.text)}</div><div class="a">${esc(w.sub)}</div></div>`); J.push({ ...w, png: [n] }) }
  else if (w.kind === 'line') { await shot(n, `<div class="${black(w.at) ? 'mid' : 'low'}"><div class="e">${esc(SHOW[w.text] ?? w.text)}</div><div class="a">${esc(w.sub)}</div></div>`); J.push({ ...w, png: [n] }) }
  else { // each line of a verse comes in on its own, the ones before stay
    const v = V[w.sub]; if (!v) { console.log('no verse', w.sub); continue }
    const s0 = +w.sub.split(':')[1].split('-')[0], part = v.ref.startsWith('From'), size = v.ayahs.map(a => a[0]).join(' ').length > 150 ? 60 : 72, on = (j, k) => `<span style="opacity:${j === k ? 1 : 0}">`;
    for (let k = 0; k < v.ayahs.length; k++) await shot(`${n}-${k}`, `<div class="mid"><div class="q" style="font-size:${size}px">${v.ayahs.map((a, j) => on(j, k) + a[0] + (part ? '' : ayahEnd(s0 + j)) + ' </span>').join('')}</div><div class="t">${v.ayahs.map((a, j) => on(j, k) + esc(a[1]) + ' </span>').join(v.ayahs.length > 1 && !part ? '<br>' : '')}</div><div class="r" style="opacity:${k ? 0 : 1}">${v.ref}</div></div>`);
    J.push({ ...w, png: v.ayahs.map((_, k) => `${n}-${k}`) }) } }
await shot('title', `<div class="mid"${T[2] ? ` style="padding-bottom:${TALL ? (film.endsWith('-piece') ? 860 : 720) : 290}px"` : ''}><div class="title"${T[0].length > 11 ? ` style="font-size:${T[0].length > 14 ? 118 : 150}px"` : ''}>${T[0].toUpperCase()}</div><div class="a" style="font-size:78px;margin-top:26px">${T[1]}</div>${T[2] ? `<div class="r" style="font-size:40px;margin-top:64px">${T[2]}</div>` : ''}<div class="r" style="font-size:40px;margin-top:${T[2] ? 26 : 64}px${TALL ? ';font-size:56px;color:#fff' : ''}">noorcodex.com</div></div>`);
fs.writeFileSync(`${out}/words.json`, JSON.stringify(J)); fs.unlinkSync(page); await b.close(); console.log(J.length, 'words');
