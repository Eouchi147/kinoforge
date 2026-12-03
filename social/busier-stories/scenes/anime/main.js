// main.js: boots the page for harness/render.cjs (window.KF contract). ?mode=sheet shows the character sheet.
import { setSize } from './kit.js';
const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1080), H = +(q.get('h') || 1920);
const cv = document.createElement('canvas'); cv.width = W; cv.height = H; document.body.appendChild(cv);
setSize(W, H);
await Promise.all(['400 40px "Bangers"', '400 40px "Bebas Neue"', '700 40px "Oswald"', '400 40px "Cinzel"', '400 40px "Special Elite"'].map((f) => document.fonts.load(f, '2008 NO OBAMA O\'s CAP\'N McCAIN\'S $40 ELECTION')));
const mode = q.get('mode') || 'film';
const mod = await import(mode === 'sheet' ? './sheet.js' : './film.js');
const film = await mod.create(cv, W, H, q);
window.KF = { width: W, height: H, fps: 30, duration: 13.9, canvas: cv, render: (i, t) => film.render(i, t) };
window.KF_READY = true;
