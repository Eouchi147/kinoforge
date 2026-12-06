// main.js: boots the page for harness/render.cjs (window.KF contract). Loads timeline.json and the fonts first, then
// builds the film. ?raw=1 skips the film pass.
import { makeTL } from './tl.js';
const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1080), H = +(q.get('h') || 1920);
const cv = document.createElement('canvas'); cv.width = W; cv.height = H; document.body.appendChild(cv);
const FS = '/harness/node_modules/@fontsource/';
const FONTS = [
  ['Playfair Display', FS + 'playfair-display/files/playfair-display-latin-900-normal.woff2', { weight: '900' }],
  ['Playfair Display', FS + 'playfair-display/files/playfair-display-latin-900-italic.woff2', { weight: '900', style: 'italic' }],
  ['Playfair Display', FS + 'playfair-display/files/playfair-display-latin-700-italic.woff2', { weight: '700', style: 'italic' }],
  ['IM Fell English', FS + 'im-fell-english/files/im-fell-english-latin-400-normal.woff2', { weight: '400' }],
  ['IM Fell English', FS + 'im-fell-english/files/im-fell-english-latin-400-italic.woff2', { weight: '400', style: 'italic' }],
  ['Instrument Sans', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', { weight: '400 700' }],
];
await Promise.all(FONTS.map(async ([fam, url, d]) => { const f = new FontFace(fam, `url(${url})`, d); await f.load(); document.fonts.add(f); }));
await document.fonts.ready;
const T = await (await fetch(q.get('tl') || '../timeline.json')).json(); // ?tl= loads another timeline (tests only)
const tl = makeTL(T);
const mod = await import('./scene.js');
const film = await mod.create(cv, W, H, q, tl);
if (tl.missing.length) console.error('TIMELINE: ' + tl.missing.length + ' words not found: ' + tl.missing.join(', '));
window.KF = { width: W, height: H, fps: 30, duration: T.duration, canvas: cv, render: (i, t) => film.render(i, t) };
window.KF_READY = true;
