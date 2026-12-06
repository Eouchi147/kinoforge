// Pieces copied from the dominos film (Busier beat props, tape, newsprint scraps), unchanged except the palette they read.
import { rng, TAU, clamp } from './lib.js';
import { C, piece, sheet, tilePattern, halftone, textBars } from './paper.js';

function printText(x, text, px, py, font, col, { align = 'center', base = 'alphabetic' } = {}) {
  x.save(); x.font = font; x.textAlign = align; x.textBaseline = base; x.fillStyle = col;
  x.fillText(text, px, py);
  x.restore();
}
export function miniShop(x, cx, cy, sc, seed, night = false) {
  x.save(); x.translate(cx, cy); x.scale(sc, sc);
  const wall = new Path2D(); wall.rect(-60, -70, 120, 120);
  x.fillStyle = tilePattern(x, 'news', seed); x.fill(wall);
  x.save(); x.clip(wall); halftone(x, [-60, -70, 60, 50], (px, py) => 0.2 + 0.2 * clamp((px + 60) / 120), { step: 5 }); x.restore();
  x.fillStyle = night ? '#1d1a17' : '#3c3630'; x.fillRect(-46, -20, 54, 46); x.fillRect(18, -20, 28, 70);
  for (let k = 0; k < 6; k++) { x.fillStyle = k % 2 ? C.white : C.hot; x.fillRect(-66 + k * 22, -62, 22, 26); }
  x.fillStyle = C.white; for (let k = 0; k < 6; k++) { x.beginPath(); x.arc(-55 + k * 22, -36, 11, 0, Math.PI); x.fillStyle = k % 2 ? C.white : C.hot; x.fill(); }
  x.restore();
}
export function moon() {
  return piece({
    w: 160, h: 160, pad: 20, blur: 4, paint: (x) => {
      x.fillStyle = tilePattern(x, 'news', 181); x.beginPath(); x.arc(0, 0, 74, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.arc(0, 0, 74, 0, TAU); x.clip();
      halftone(x, [-80, -80, 80, 80], (px, py) => 0.05 + 0.32 * clamp((px + py) / 160 + 0.4) ** 2, { step: 5.5 });
      x.fillStyle = 'rgba(29,26,23,0.18)';
      for (const [cx, cy, cr] of [[-20, -18, 14], [22, 12, 10], [-6, 30, 8], [30, -30, 7]]) { x.beginPath(); x.arc(cx, cy, cr, 0, TAU); x.fill(); }
      x.restore();
    },
  });
}
export function star(seed) {
  return piece({
    w: 40, h: 40, pad: 10, blur: 2, paint: (x) => {
      x.fillStyle = tilePattern(x, 'news', seed);
      x.beginPath(); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU - Math.PI / 2, rr = k % 2 ? 6 : 19; k ? x.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : x.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); } x.closePath(); x.fill();
    },
  });
}
export function sun() {
  return piece({
    w: 200, h: 200, pad: 20, blur: 4, paint: (x) => {
      x.fillStyle = tilePattern(x, 'yellow', 191);
      x.beginPath(); for (let k = 0; k < 24; k++) { const a = k / 24 * TAU, rr = k % 2 ? 70 : 98; k ? x.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : x.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); } x.closePath(); x.fill();
      x.fillStyle = tilePattern(x, 'hot', 192); x.beginPath(); x.arc(0, 0, 60, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.arc(0, 0, 60, 0, TAU); x.clip(); halftone(x, [-60, -60, 60, 60], (px, py) => 0.08 + 0.3 * clamp((px + py) / 120 + 0.5), { step: 5, col: '#8f2410' }); x.restore();
    },
  });
}
export const PHONE = { w: 250, h: 470, sx: -103, sy: -190, sw: 206, sh: 362 };
export function phone() {
  return piece({
    w: PHONE.w, h: PHONE.h, pad: 34, blur: 6, paint: (x) => {
      const body = new Path2D(); body.roundRect(-125, -235, 250, 470, 36);
      x.fillStyle = tilePattern(x, 'black', 221); x.fill(body);
      x.strokeStyle = 'rgba(255,255,255,0.12)'; x.lineWidth = 3; x.save(); x.clip(body); x.stroke(body); x.restore();
      x.fillStyle = '#0f0d0c'; x.beginPath(); x.roundRect(PHONE.sx, PHONE.sy, PHONE.sw, PHONE.sh, 16); x.fill();
      x.fillStyle = '#3a3530'; x.beginPath(); x.arc(0, -214, 5, 0, TAU); x.fill();
      x.fillStyle = '#3a3530'; x.beginPath(); x.roundRect(-30, 198, 60, 8, 4); x.fill();
    },
  });
}
export function phoneScreen() { // the lit screen, laid over the dark one when the front desk answers
  return piece({
    w: PHONE.sw, h: PHONE.sh, pad: 4, blur: 1, paint: (x) => {
      x.fillStyle = tilePattern(x, 'news', 231); x.beginPath(); x.roundRect(-PHONE.sw / 2, -PHONE.sh / 2, PHONE.sw, PHONE.sh, 16); x.fill();
      x.save(); x.clip(); halftone(x, [-110, -190, 110, 190], (px, py) => 0.06 + 0.12 * clamp((py + 180) / 360), { step: 6 }); x.restore();
    },
  });
}
export function ticket() {
  return piece({
    w: 214, h: 96, pad: 18, blur: 3, paint: (x) => {
      const p = new Path2D(); p.rect(-107, -48, 214, 96);
      for (let k = -36; k <= 36; k += 18) { p.moveTo(-107 + 7, k); p.arc(-107, k, 7, 0, TAU); }
      x.fillStyle = tilePattern(x, 'yellow', 241); x.fill(p, 'evenodd');
      x.setLineDash([5, 5]); x.strokeStyle = 'rgba(29,26,23,0.45)'; x.lineWidth = 2; x.beginPath(); x.moveTo(-76, -44); x.lineTo(-76, 44); x.stroke(); x.setLineDash([]);
      printText(x, 'Booked', 18, 4, '600 50px KOswald', C.ink, { base: 'middle' });
    },
  });
}
export function lockCard() {
  return sheet({ w: 620, h: 400, tile: 'white', seed: 251, torn: '', blur: 7, draw: (x) => { x.fillStyle = 'rgba(255,255,255,0.35)'; x.fillRect(-310, -200, 620, 400); } });
}
export function tape(w = 150, h = 46, seed = 301) {
  return piece({
    w, h, pad: 10, blur: 2, paint: (x) => {
      const r = rng(seed);
      x.beginPath(); x.moveTo(-w / 2, -h / 2);
      x.lineTo(w / 2, -h / 2);
      for (let k = 0; k <= 8; k++) x.lineTo(w / 2 + (k % 2 ? -5 : 0) + r() * 2, -h / 2 + k * h / 8);
      x.lineTo(-w / 2, h / 2);
      for (let k = 8; k >= 0; k--) x.lineTo(-w / 2 + (k % 2 ? 5 : 0) - r() * 2, -h / 2 + k * h / 8);
      x.closePath();
      x.fillStyle = 'rgba(236,224,190,0.62)'; x.fill();
      x.save(); x.clip();
      x.fillStyle = 'rgba(255,255,255,0.18)'; x.fillRect(-w / 2, -h / 2, w, h * 0.35);
      x.strokeStyle = 'rgba(150,130,90,0.12)'; x.lineWidth = 1;
      for (let k = 0; k < 18; k++) { const yy = -h / 2 + r() * h; x.beginPath(); x.moveTo(-w / 2, yy); x.lineTo(w / 2, yy + (r() - 0.5) * 4); x.stroke(); }
      x.restore();
    },
  });
}
export function newsSheet(seed, w = 760, h = 980) {
  return sheet({
    w, h, tile: 'news', seed, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      const r = rng(seed);
      const x0 = -w / 2 + 34, cw = (w - 68 - 40) / 3;
      x.fillStyle = 'rgba(29,26,23,0.5)';
      let y = -h / 2 + 40;
      for (let k = 0; k < 2; k++) { let cx = x0; const end = w / 2 - 40 - r() * 200; while (cx < end) { const ww = 24 + r() * 70; x.beginPath(); x.roundRect(cx, y, Math.min(ww, end - cx), 20, 5); x.fill(); cx += ww + 12; } y += 32; }
      x.fillRect(x0, y, w - 68, 2.5); y += 18;
      const photoCol = Math.floor(r() * 3);
      for (let c = 0; c < 3; c++) {
        const cx = x0 + c * (cw + 20);
        let cy = y;
        if (c === photoCol) {
          const ph = 240 + r() * 120;
          x.save(); x.beginPath(); x.rect(cx, cy, cw * (c < 2 ? 2 : 1) + (c < 2 ? 20 : 0), ph); x.clip();
          const pw = cw * (c < 2 ? 2 : 1) + (c < 2 ? 20 : 0);
          halftone(x, [cx, cy, cx + pw, cy + ph], (px, py) => 0.1 + 0.32 * clamp((py - cy) / ph) * (0.6 + 0.4 * Math.sin(px * 0.02 + seed)) + 0.18 * Math.exp(-(((px - cx - pw * 0.5) / (pw * 0.2)) ** 2) - (((py - cy - ph * 0.55) / (ph * 0.3)) ** 2)), { step: 6.5 });
          x.restore();
          if (c < 2) { textBars(x, cx + 2 * cw + 40, cy, cw, Math.floor((h / 2 - 40 - cy) / 12), { seed: seed + c }); c++; }
          cy += ph + 16;
        }
        textBars(x, cx, cy, cw, Math.floor((h / 2 - 40 - cy) / 12), { seed: seed + c + 9 });
      }
    },
  });
}
// a search card: a blank search bar and result rows (the rows are separate props so the shop can rise to the top)
export function searchCard() {
  return sheet({
    w: 430, h: 340, tile: 'white', seed: 471, torn: '', blur: 5, draw: (x) => {
      x.fillStyle = '#24211e'; x.fillRect(-215, -170, 430, 26);
      x.fillStyle = C.white; for (let k = 0; k < 3; k++) { x.beginPath(); x.arc(-194 + k * 18, -157, 5, 0, TAU); x.fill(); }
      x.strokeStyle = C.ink; x.lineWidth = 3; x.beginPath(); x.roundRect(-190, -132, 380, 44, 22); x.stroke();
      x.lineWidth = 4; x.beginPath(); x.arc(-162, -112, 10, 0, TAU); x.stroke();
      x.beginPath(); x.moveTo(-155, -105); x.lineTo(-146, -96); x.stroke();
      x.fillStyle = 'rgba(40,34,28,0.35)'; x.fillRect(-132, -114, 120, 6);
    },
  });
}
export function resultRow(seed, ours = false) {
  return sheet({
    w: 394, h: 74, tile: ours ? 'card' : 'news', seed, torn: '', blur: 3, pad: 20, draw: (x) => {
      x.save(); x.beginPath(); x.rect(-188, -30, 92, 60); x.clip();
      x.fillStyle = tilePattern(x, 'news', seed + 1); x.fillRect(-188, -30, 92, 60);
      halftone(x, [-188, -30, -96, 30], (px, py) => 0.12 + 0.3 * clamp((py + 30) / 60), { step: 4.5 });
      if (ours) miniShop(x, -142, 8, 0.55, seed + 2); else { x.fillStyle = 'rgba(40,34,28,0.45)'; x.fillRect(-170, -6, 56, 30); }
      x.restore();
      textBars(x, -82, -20, ours ? 220 : 190, 1, { th: 9, lh: 16, seed: seed + 3, col: ours ? 'rgba(29,26,23,0.8)' : 'rgba(40,34,28,0.45)', ragged: false });
      textBars(x, -82, 2, 250, 2, { th: 5, lh: 12, seed: seed + 4, col: 'rgba(40,34,28,0.4)' });
    },
  });
}
export function mapPin(seed = 481) {
  return piece({
    w: 90, h: 130, pad: 18, blur: 3.5, paint: (x) => {
      const p = new Path2D(); p.moveTo(0, 62); p.bezierCurveTo(-20, 30, -44, 6, -44, -18); p.arc(0, -18, 44, Math.PI, 0); p.bezierCurveTo(44, 6, 20, 30, 0, 62); p.closePath();
      x.fillStyle = tilePattern(x, 'hot', seed); x.fill(p);
      x.save(); x.clip(p); halftone(x, [-46, -64, 46, 64], (px, py) => 0.1 + 0.32 * clamp((px + py) / 100 + 0.5), { step: 5, col: C.hotDeep }); x.restore();
      x.fillStyle = tilePattern(x, 'white', seed + 1); x.beginPath(); x.arc(0, -18, 16, 0, TAU); x.fill();
    },
  });
}
