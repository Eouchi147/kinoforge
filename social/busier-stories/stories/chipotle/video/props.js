// The paper props of "A line out the door", built once into sprites (local units, centred on 0,0).
import { rng, TAU, clamp, lerp } from './lib.js';
import { C, piece, sheet, tilePattern, halftone, paintBust, textBars, tornRect, polyPath, fringe } from './paper.js';

export const fit = (x, text, font, size, maxW) => {
  x.font = font.replace('$', size); const w = x.measureText(text).width;
  return w > maxW ? Math.floor(size * maxW / w) : size;
};
function inkWear(x, bbox, seed, a = 0.22) {
  const r = rng(seed), [x0, y0, x1, y1] = bbox;
  x.save(); x.globalCompositeOperation = 'destination-out'; x.fillStyle = `rgba(0,0,0,${a})`;
  for (let i = 0; i < (x1 - x0) * (y1 - y0) / 90; i++) { x.beginPath(); x.arc(x0 + r() * (x1 - x0), y0 + r() * (y1 - y0), 0.4 + r() * 1.3, 0, TAU); x.fill(); }
  x.restore();
}
function printText(x, text, px, py, font, col, { align = 'center', base = 'alphabetic' } = {}) {
  x.save(); x.font = font; x.textAlign = align; x.textBaseline = base; x.fillStyle = col;
  x.fillText(text, px, py);
  x.restore();
}
// a piece with no baked shadow (ink printed onto paper)
function ink(o) { const p = piece(o); p.noShadow = true; return p; }

// ------------------------------------------------------------------ clippings and labels
export function clip(text, { font = '400 $px KBebas', size = 130, w = 420, h = 150, seed = 61, tile = 'news', col = C.ink, torn = 'trbl', rule = false } = {}) {
  return sheet({
    w, h, tile, seed, torn, amp: 4.5, draw: (x) => {
      const s = fit(x, text, font, size, w - 50);
      printText(x, text, 0, 6, font.replace('$', s), col, { base: 'middle' });
      if (rule) { x.fillStyle = col; x.fillRect(-w / 2 + 22, -h / 2 + 16, w - 44, 3); x.fillRect(-w / 2 + 22, h / 2 - 19, w - 44, 3); }
      inkWear(x, [-w / 2, -h / 2, w / 2, h / 2], seed, 0.2);
    },
  });
}
export function labelStrip(text, { w = 300, h = 74, font = '600 $px KOswald', size = 44, seed = 150, tile = 'white', col = C.ink } = {}) {
  return sheet({
    w, h, tile, seed, torn: 'lr', amp: 3, blur: 3.5, pad: 22, draw: (x) => {
      const s = fit(x, text, font, size, w - 40);
      printText(x, text, 0, 3, font.replace('$', s), col, { base: 'middle' });
    },
  });
}

// ------------------------------------------------------------------ A: the ticket spike
export function orderTicket(seed, w = 300, h = 118) {
  return sheet({
    w, h, tile: 'white', seed, torn: 'tb', amp: 2.4, pad: 18, blur: 2.6, draw: (x) => {
      const r = rng(seed);
      x.fillStyle = 'rgba(40,34,28,0.62)';
      x.fillRect(-w / 2 + 18, -h / 2 + 14, 70 + r() * 50, 9);
      x.fillRect(w / 2 - 70, -h / 2 + 14, 52, 9);
      x.fillStyle = 'rgba(210,60,34,0.75)'; x.fillRect(-w / 2 + 18, -h / 2 + 30, w - 36, 2);
      textBars(x, -w / 2 + 18, -h / 2 + 42, w - 90, 4, { lh: 15, th: 6, seed: seed + 3, col: 'rgba(40,34,28,0.5)' });
      x.fillStyle = 'rgba(40,34,28,0.55)'; for (let k = 0; k < 4; k++) x.fillRect(w / 2 - 58, -h / 2 + 42 + k * 15, 40, 6);
    },
  });
}
export function spikeRod(len = 1560) {
  return piece({
    w: 30, h: len, pad: 16, blur: 3, paint: (x) => {
      const g = x.createLinearGradient(-8, 0, 8, 0);
      g.addColorStop(0, '#5e6266'); g.addColorStop(0.35, '#e9ecee'); g.addColorStop(0.6, '#a7adb2'); g.addColorStop(1, '#4c5054');
      x.fillStyle = g; x.beginPath(); x.moveTo(-7, len / 2); x.lineTo(-7, -len / 2 + 40); x.lineTo(0, -len / 2); x.lineTo(7, -len / 2 + 40); x.lineTo(7, len / 2); x.closePath(); x.fill();
    },
  });
}
export function spikeBase() {
  return piece({
    w: 280, h: 90, pad: 26, blur: 6, paint: (x) => {
      x.fillStyle = tilePattern(x, 'steel', 41); x.beginPath(); x.ellipse(0, 6, 140, 40, 0, 0, TAU); x.fill();
      x.fillStyle = '#6c7378'; x.beginPath(); x.ellipse(0, 14, 140, 36, 0, 0, Math.PI); x.fill();
      x.fillStyle = tilePattern(x, 'steel', 42); x.beginPath(); x.ellipse(0, 0, 136, 34, 0, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.ellipse(0, 0, 136, 34, 0, 0, TAU); x.clip();
      halftone(x, [-140, -36, 140, 36], (px, py) => 0.08 + 0.3 * clamp((px + 140) / 280) ** 2, { step: 5, col: '#3c4246' }); x.restore();
    },
  });
}

// a foil wrapped burrito with its open end showing the filling
export function burrito(seed = 51, w = 420, h = 168) {
  return piece({
    w, h, pad: 30, blur: 5, paint: (x) => {
      const r = rng(seed);
      const body = new Path2D(); body.roundRect(-w / 2, -h / 2, w * 0.86, h, h / 2);
      x.fillStyle = tilePattern(x, 'foil', seed); x.fill(body);
      x.save(); x.clip(body);
      halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px, py) => 0.06 + 0.42 * clamp((py + h / 2) / h) ** 2, { step: 5.2, col: '#4a5056' });
      x.strokeStyle = 'rgba(255,255,255,0.75)'; x.lineWidth = 7; x.lineCap = 'round';
      for (let k = 0; k < 7; k++) { const px = -w / 2 + 40 + k * (w * 0.75 / 7) + r() * 10; x.beginPath(); x.moveTo(px, -h / 2 + 10); x.lineTo(px + 18 + r() * 14, -h / 2 + 44 + r() * 30); x.stroke(); }
      x.strokeStyle = 'rgba(40,46,52,0.35)'; x.lineWidth = 2;
      for (let k = 0; k < 14; k++) { const px = -w / 2 + 20 + r() * w * 0.78, py = -h / 2 + r() * h; x.beginPath(); x.moveTo(px, py); x.lineTo(px + 20 + r() * 30, py + (r() - 0.5) * 30); x.stroke(); }
      x.restore();
      // the peeled foil collar and the open end
      const ex = w / 2 - h * 0.62;
      x.fillStyle = tilePattern(x, 'foil', seed + 1);
      x.beginPath(); x.moveTo(ex - 30, -h / 2 - 8); x.lineTo(ex + 22, -h / 2 + 2); x.lineTo(ex + 18, h / 2 - 2); x.lineTo(ex - 34, h / 2 + 10); x.lineTo(ex - 22, 0); x.closePath(); x.fill();
      x.strokeStyle = 'rgba(40,46,52,0.4)'; x.lineWidth = 2; x.stroke();
      const cx = ex + h * 0.3, rx = h * 0.34, ry = h * 0.46;
      x.fillStyle = tilePattern(x, 'tortilla', seed); x.beginPath(); x.ellipse(cx, 0, rx + 10, ry + 8, 0, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.ellipse(cx, 0, rx, ry, 0, 0, TAU); x.clip();
      x.fillStyle = tilePattern(x, 'rice', seed); x.fillRect(cx - rx, -ry, 2 * rx, 2 * ry);
      const blob = (bx, by, br, key) => { x.fillStyle = tilePattern(x, key, seed + bx); x.beginPath(); for (let i = 0; i <= 14; i++) { const a = i / 14 * TAU, rr = br * (0.8 + 0.3 * r()); i ? x.lineTo(bx + Math.cos(a) * rr, by + Math.sin(a) * rr) : x.moveTo(bx + Math.cos(a) * rr, by + Math.sin(a) * rr); } x.fill(); };
      blob(cx - 14, -30, 26, 'beans'); blob(cx + 18, 20, 24, 'meat'); blob(cx - 10, 34, 18, 'salsa'); blob(cx + 22, -34, 15, 'salsa');
      x.fillStyle = '#5f9a3a'; for (let i = 0; i < 6; i++) { x.beginPath(); x.ellipse(cx - 30 + r() * 60, -50 + r() * 100, 6, 3, r() * 3, 0, TAU); x.fill(); }
      x.restore();
      x.strokeStyle = 'rgba(110,70,20,0.5)'; x.lineWidth = 3; x.beginPath(); x.ellipse(cx, 0, rx, ry, 0, 0, TAU); x.stroke();
    },
  });
}

// ------------------------------------------------------------------ B: the old ice cream shop
export function iceShop(seed = 201) {
  return piece({
    w: 640, h: 600, pad: 36, blur: 6, paint: (x) => {
      const walls = new Path2D(); walls.rect(-300, -230, 600, 500);
      x.fillStyle = tilePattern(x, 'butcher', seed); x.fill(walls);
      x.save(); x.clip(walls);
      halftone(x, [-300, -230, 300, 270], (px, py) => 0.06 + 0.22 * clamp((px + 300) / 600) + 0.05 * Math.sin(py * 0.05), { step: 6.5, col: '#8a5a48' });
      x.restore();
      // cornice and the old sign board (pastel stripes, no words)
      x.fillStyle = tilePattern(x, 'teal', seed + 1); x.fillRect(-318, -262, 636, 34);
      x.fillStyle = '#0d4d47'; x.fillRect(-318, -232, 636, 6);
      x.save(); x.beginPath(); x.rect(-240, -214, 480, 84); x.clip();
      for (let k = -260; k < 260; k += 40) { x.fillStyle = tilePattern(x, (k / 40) % 2 ? 'mint' : 'pink', seed + k); x.fillRect(k, -214, 40, 84); }
      x.restore();
      x.strokeStyle = C.ink; x.lineWidth = 4; x.strokeRect(-240, -214, 480, 84);
      // scalloped awning, pink and white
      for (let k = 0; k < 12; k++) {
        x.fillStyle = k % 2 ? tilePattern(x, 'white', seed + 2) : tilePattern(x, 'pink', seed + 3);
        x.beginPath(); x.moveTo(-288 + k * 48, -112); x.lineTo(-240 + k * 48, -112); x.lineTo(-240 + k * 48, -66); x.arc(-264 + k * 48, -66, 24, 0, Math.PI); x.closePath(); x.fill();
      }
      x.fillStyle = 'rgba(60,20,20,0.22)'; x.fillRect(-288, -112, 576, 7);
      // window with a counter inside, and the door
      const win = new Path2D(); win.rect(-266, -26, 330, 210);
      const door = new Path2D(); door.rect(104, -40, 150, 300);
      x.fillStyle = '#2a2420'; x.fill(win); x.fill(door);
      x.save(); x.clip(win);
      x.fillStyle = 'rgba(255,214,150,0.16)'; x.fillRect(-266, -26, 330, 210);
      x.fillStyle = tilePattern(x, 'steel', seed + 6); x.fillRect(-250, 108, 300, 18);
      x.fillStyle = '#3d3530'; x.fillRect(-250, 126, 300, 60);
      for (let k = 0; k < 5; k++) { x.fillStyle = 'rgba(255,230,190,0.18)'; x.beginPath(); x.arc(-200 + k * 62, 40, 16, 0, TAU); x.fill(); }
      x.fillStyle = 'rgba(255,255,255,0.08)'; x.beginPath(); x.moveTo(-240, 180); x.lineTo(-170, -26); x.lineTo(-136, -26); x.lineTo(-206, 180); x.fill();
      x.restore();
      x.strokeStyle = tilePattern(x, 'teal', seed + 4); x.lineWidth = 12; x.stroke(win); x.stroke(door);
      x.fillStyle = 'rgba(255,255,255,0.07)'; x.beginPath(); x.moveTo(120, 240); x.lineTo(190, -30); x.lineTo(208, -30); x.lineTo(138, 240); x.fill();
      x.fillStyle = '#d9c39a'; x.beginPath(); x.arc(234, 120, 7, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'teal', seed + 5); x.fillRect(-276, 184, 350, 16);
      x.fillStyle = 'rgba(30,20,15,0.35)'; x.fillRect(-300, 262, 600, 8);
    },
  });
}
export function coneSign(seed = 211) {
  return piece({
    w: 230, h: 330, pad: 30, blur: 5, paint: (x) => {
      x.strokeStyle = '#2a2622'; x.lineWidth = 8; x.lineCap = 'round';
      x.beginPath(); x.moveTo(-100, -150); x.lineTo(100, -150); x.moveTo(-60, -150); x.lineTo(-60, -118); x.moveTo(60, -150); x.lineTo(60, -118); x.stroke();
      const board = new Path2D(); board.roundRect(-100, -118, 200, 270, 26);
      x.fillStyle = tilePattern(x, 'teal', seed); x.fill(board);
      x.strokeStyle = tilePattern(x, 'white', seed + 1); x.lineWidth = 8; x.save(); x.clip(board); x.stroke(board); x.restore();
      // waffle cone
      const cone = new Path2D(); cone.moveTo(-50, 0); cone.lineTo(50, 0); cone.lineTo(0, 130); cone.closePath();
      x.fillStyle = tilePattern(x, 'cone', seed + 2); x.fill(cone);
      x.save(); x.clip(cone); x.strokeStyle = 'rgba(110,60,15,0.55)'; x.lineWidth = 3;
      for (let k = -120; k < 120; k += 18) { x.beginPath(); x.moveTo(k, 0); x.lineTo(k + 130, 130); x.stroke(); x.beginPath(); x.moveTo(k, 0); x.lineTo(k - 130, 130); x.stroke(); }
      x.restore();
      // two scoops with drips
      const sc = (cx, cy, rr, key, s) => {
        x.fillStyle = tilePattern(x, key, s); x.beginPath(); x.arc(cx, cy, rr, Math.PI * 0.95, Math.PI * 2.05);
        for (let k = 0; k <= 6; k++) x.lineTo(cx + rr - k * rr / 3, cy + (k % 2 ? 12 : 4));
        x.closePath(); x.fill();
        x.save(); x.clip(); halftone(x, [cx - rr, cy - rr, cx + rr, cy + 14], (px, py) => 0.05 + 0.25 * clamp((px - cx + py - cy) / (2 * rr) + 0.5), { step: 4.6, col: '#5a3a40' }); x.restore();
      };
      sc(0, -4, 56, 'mint', seed + 3); sc(0, -64, 48, 'pink', seed + 4);
      x.fillStyle = C.hot; x.beginPath(); x.arc(8, -116, 11, 0, TAU); x.fill();
    },
  });
}
export function nameSign(text, seed = 221) {
  return sheet({
    w: 470, h: 104, tile: 'news', seed, torn: 'lr', amp: 4, blur: 4, draw: (x) => {
      x.fillStyle = tilePattern(x, 'hot', seed); x.fillRect(-235, -52, 470, 104);
      const s = fit(x, text, '400 $px KBebas', 92, 400);
      printText(x, text, 0, 8, `400 ${s}px KBebas`, C.white, { base: 'middle' });
      inkWear(x, [-235, -52, 235, 52], seed, 0.16);
    },
  });
}
export function postmark(text, seed = 231) {
  return ink({
    w: 230, h: 230, pad: 10, blur: 1, paint: (x) => {
      x.strokeStyle = C.mk; x.fillStyle = C.mk; x.lineWidth = 7;
      x.beginPath(); x.arc(0, 0, 104, 0, TAU); x.stroke();
      x.lineWidth = 3; x.beginPath(); x.arc(0, 0, 88, 0, TAU); x.stroke();
      const s = fit(x, text, '400 $px KBebas', 64, 150);
      printText(x, text, 0, 6, `400 ${s}px KBebas`, C.mk, { base: 'middle' });
      x.fillRect(-70, -36, 140, 3); x.fillRect(-70, 42, 140, 3);
      for (let k = 0; k < 4; k++) { x.beginPath(); x.moveTo(110, -40 + k * 26); for (let i = 0; i < 6; i++) x.lineTo(110 + 20 * i, -40 + k * 26 + (i % 2 ? 8 : -8)); x.lineWidth = 4; x.stroke(); }
      inkWear(x, [-115, -115, 230, 115], seed, 0.45);
    },
  });
}

// ------------------------------------------------------------------ busts
export function bustPiece(kind, seed) {
  return piece({ w: 390, h: 560, pad: 30, blur: 5, paint: (x) => { x.translate(0, 40); paintBust(x, kind, { seed }); } });
}
export function fatherPiece(seed) { // older figure in a flat cap and cardigan
  return piece({
    w: 390, h: 560, pad: 30, blur: 5, paint: (x) => {
      x.translate(0, 40);
      const parts = paintBust(x, 'plain', { seed });
      x.save(); x.clip(parts.body);
      const v = new Path2D(); v.moveTo(-30, -44); v.lineTo(30, -44); v.lineTo(0, 40); v.closePath();
      x.fillStyle = tilePattern(x, 'white', seed + 3); x.fill(v);
      x.fillStyle = tilePattern(x, 'teal', seed + 4); x.fillRect(-176, -50, 140, 260); x.fillRect(36, -50, 140, 260);
      x.save(); x.beginPath(); x.rect(-176, -50, 352, 260); x.clip(); halftone(x, [-176, -50, 176, 210], (px) => 0.12 + 0.3 * clamp((px + 176) / 352), { step: 5.5, col: C.tealDeep }); x.restore();
      x.fillStyle = C.ink; for (const by of [40, 90, 140]) { x.beginPath(); x.arc(28, by, 5, 0, TAU); x.fill(); }
      x.restore();
      const cap = new Path2D(); cap.ellipse(4, -160, 62, 30, -0.08, Math.PI, 0); cap.lineTo(78, -156); cap.quadraticCurveTo(70, -146, 40, -148); cap.lineTo(-60, -152); cap.closePath();
      x.fillStyle = tilePattern(x, 'kraft', seed + 5); x.fill(cap);
      x.save(); x.clip(cap); halftone(x, [-70, -200, 80, -140], (px, py) => 0.2 + 0.3 * clamp((px + 70) / 150), { step: 4.6, col: '#4a2e14' }); x.restore();
      x.strokeStyle = C.ink; x.lineWidth = 3; x.stroke(cap);
    },
  });
}

// ------------------------------------------------------------------ C: the father, the money, day one
export function bills(seed = 241) {
  const one = (x, s) => {
    x.fillStyle = tilePattern(x, 'bill', s); x.fillRect(-130, -58, 260, 116);
    x.strokeStyle = 'rgba(40,70,45,0.7)'; x.lineWidth = 3; x.strokeRect(-120, -48, 240, 96);
    x.lineWidth = 1.2; x.strokeRect(-112, -40, 224, 80);
    x.save(); x.beginPath(); x.ellipse(0, 0, 34, 34, 0, 0, TAU); x.clip();
    for (let k = 0; k < 9; k++) { x.beginPath(); x.arc(0, 0, 4 + k * 3.6, 0, TAU); x.stroke(); }
    x.restore();
    x.fillStyle = 'rgba(40,70,45,0.5)'; for (const [cx, cy] of [[-92, -22], [92, -22], [-92, 22], [92, 22]]) { x.beginPath(); x.arc(cx, cy, 11, 0, TAU); x.fill(); }
    x.strokeStyle = 'rgba(40,70,45,0.35)'; for (let k = -100; k < 100; k += 6) { x.beginPath(); x.moveTo(k, -40); x.lineTo(k + 10, 40); x.stroke(); }
  };
  return piece({
    w: 330, h: 230, pad: 24, blur: 4, paint: (x) => {
      [[-24, 30, -0.16], [10, 6, -0.04], [26, -22, 0.1]].forEach(([dx, dy, a], k) => { x.save(); x.translate(dx, dy); x.rotate(a); x.fillStyle = 'rgba(30,40,20,0.18)'; x.fillRect(-127, -53, 260, 116); one(x, seed + k); x.restore(); });
    },
  });
}
export function register(seed = 251) {
  return piece({
    w: 380, h: 330, pad: 34, blur: 6, paint: (x) => {
      const body = new Path2D(); body.moveTo(-180, 150); body.lineTo(-150, -60); body.lineTo(150, -60); body.lineTo(180, 150); body.closePath();
      x.fillStyle = tilePattern(x, 'hot', seed); x.fill(body);
      x.save(); x.clip(body); halftone(x, [-180, -60, 180, 150], (px, py) => 0.1 + 0.32 * clamp((px + 180) / 360) ** 1.4, { step: 6, col: C.hotDeep }); x.restore();
      // keys
      for (let rr = 0; rr < 3; rr++) for (let c = 0; c < 6; c++) {
        const kx = -118 + c * 46 + rr * 4, ky = -30 + rr * 42;
        x.fillStyle = 'rgba(40,10,5,0.35)'; x.beginPath(); x.arc(kx + 2, ky + 4, 15, 0, TAU); x.fill();
        x.fillStyle = tilePattern(x, 'white', seed + rr * 6 + c); x.beginPath(); x.arc(kx, ky, 15, 0, TAU); x.fill();
      }
      // display tab and drawer
      x.fillStyle = tilePattern(x, 'news', seed + 30); x.fillRect(-90, -150, 180, 80);
      x.strokeStyle = C.ink; x.lineWidth = 4; x.strokeRect(-90, -150, 180, 80);
      x.fillStyle = '#2a2622'; x.fillRect(-70, -132, 140, 44);
      x.fillStyle = tilePattern(x, 'kraft', seed + 31); x.fillRect(-196, 150, 392, 28);
      x.fillStyle = '#2a2622'; x.fillRect(-196, 150, 392, 5); x.fillRect(-40, 160, 80, 8);
      // the paper slot for the tape
      x.fillStyle = '#161210'; x.fillRect(80, 112, 80, 8);
    },
  });
}
export const TAPE = { w: 92, len: 430, x: 120, y: 120 };
export function receiptTape(seed = 261) {
  const { w, len } = TAPE;
  return sheet({
    w, h: len, tile: 'white', seed, torn: 'b', amp: 3, pad: 18, blur: 3, draw: (x) => {
      const r = rng(seed);
      x.fillStyle = 'rgba(40,34,28,0.5)';
      for (let y = -len / 2 + 20; y < len / 2 - 20; y += 18) { const ww = 20 + r() * 34; x.fillRect(-w / 2 + 10, y, ww, 6); x.fillRect(w / 2 - 34, y, 24, 6); }
    },
  });
}
export function tearPage(text, seed = 271) {
  return sheet({
    w: 360, h: 300, tile: 'white', seed, torn: 't', amp: 3, blur: 4, draw: (x) => {
      x.fillStyle = tilePattern(x, 'hot', seed); x.fillRect(-180, -150, 360, 50);
      x.fillStyle = '#d9cfbb'; for (let k = -140; k <= 140; k += 40) { x.beginPath(); x.arc(k, -125, 6, 0, TAU); x.fill(); }
      if (!text) return;
      x.save(); x.rotate(-0.06); x.font = '62px KMarker'; x.fillStyle = C.ink; x.textAlign = 'center'; x.textBaseline = 'middle';
      const s = fit(x, text, '$px KMarker', 62, 230); x.font = `${s}px KMarker`; x.fillText(text, 0, 30); x.restore();
    },
  });
}

// ------------------------------------------------------------------ D: the newspaper grade
export const NEWS = { w: 680, h: 880, grade: [-150, 170] };
export function newspaper(name, seed = 281) {
  const { w, h } = NEWS;
  return sheet({
    w, h, tile: 'news', seed, torn: 'r', amp: 5, blur: 7, draw: (x) => {
      const x0 = -w / 2 + 34;
      x.fillStyle = C.ink;
      x.fillRect(x0, -h / 2 + 30, w - 68, 2);
      const s = fit(x, name, '400 $px KFell', 84, w - 80);
      printText(x, name, 0, -h / 2 + 110, `400 ${s}px KFell`, C.ink);
      x.fillRect(x0, -h / 2 + 132, w - 68, 4); x.fillRect(x0, -h / 2 + 140, w - 68, 1.5);
      textBars(x, x0, -h / 2 + 150, 180, 1, { th: 5, seed: seed + 1 }); textBars(x, w / 2 - 214, -h / 2 + 150, 180, 1, { th: 5, seed: seed + 2 });
      x.fillRect(x0, -h / 2 + 166, w - 68, 1.5);
      // headline bars (no words)
      const r = rng(seed + 3); let cx = x0; while (cx < w / 2 - 80) { const ww = 50 + r() * 90; x.beginPath(); x.roundRect(cx, -h / 2 + 190, Math.min(ww, w / 2 - 34 - cx), 34, 6); x.fill(); cx += ww + 16; }
      // the photo: a burrito in halftone
      const px0 = 10, py0 = -h / 2 + 250, pw = w / 2 - 44, ph = 300;
      x.save(); x.beginPath(); x.rect(px0, py0, pw, ph); x.clip();
      x.fillStyle = '#d8ccb0'; x.fillRect(px0, py0, pw, ph);
      halftone(x, [px0, py0, px0 + pw, py0 + ph], (qx, qy) => {
        const u = (qx - px0) / pw, v = (qy - py0) / ph;
        const inB = Math.abs((v - 0.55) / 0.2) ** 2 + Math.abs((u - 0.48) / 0.4) ** 6 < 1;
        return inB ? 0.25 + 0.5 * clamp(v - 0.4) * 2 : 0.1 + 0.2 * v;
      }, { step: 6 });
      x.restore();
      x.strokeStyle = C.ink; x.lineWidth = 2; x.strokeRect(px0, py0, pw, ph);
      textBars(x, px0, py0 + ph + 14, pw, 2, { th: 4, lh: 11, seed: seed + 4, col: 'rgba(40,34,28,0.45)' });
      // columns
      const cw = (w / 2 - 44 - 20) / 2;
      textBars(x, x0, -h / 2 + 250, w / 2 - 44, 6, { seed: seed + 5 });
      textBars(x, x0, -h / 2 + 470, cw, 26, { seed: seed + 6 }); textBars(x, x0 + cw + 20, -h / 2 + 470, cw, 26, { seed: seed + 7 });
      textBars(x, px0, py0 + ph + 50, cw, 22, { seed: seed + 8 }); textBars(x, px0 + cw + 20, py0 + ph + 50, cw, 22, { seed: seed + 9 });
      // the space the grade is stamped into
      x.fillStyle = tilePattern(x, 'news', seed + 10); x.fillRect(NEWS.grade[0] - 130, NEWS.grade[1] - 120, 260, 240);
      x.strokeStyle = C.ink; x.lineWidth = 2; x.strokeRect(NEWS.grade[0] - 130, NEWS.grade[1] - 120, 260, 240);
      inkWear(x, [-w / 2, -h / 2, w / 2, h / 2], seed + 11, 0.14);
    },
  });
}
export function rubberStamp(seed = 291) {
  return piece({
    w: 240, h: 330, pad: 30, blur: 6, paint: (x) => {
      x.fillStyle = tilePattern(x, 'kraft', seed); x.beginPath(); x.ellipse(0, -120, 54, 46, 0, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.ellipse(0, -120, 54, 46, 0, 0, TAU); x.clip(); halftone(x, [-54, -166, 54, -74], (px, py) => 0.12 + 0.35 * clamp((px + py + 120) / 108 + 0.5), { step: 5, col: '#5a3818' }); x.restore();
      x.fillStyle = tilePattern(x, 'kraft', seed + 1); x.beginPath(); x.moveTo(-22, -80); x.lineTo(22, -80); x.lineTo(30, 60); x.lineTo(-30, 60); x.closePath(); x.fill();
      x.fillStyle = 'rgba(80,50,20,0.35)'; x.fillRect(4, -80, 22, 140);
      x.fillStyle = tilePattern(x, 'kraft', seed + 2); x.fillRect(-116, 60, 232, 64);
      x.save(); x.beginPath(); x.rect(-116, 60, 232, 64); x.clip(); halftone(x, [-116, 60, 116, 124], (px) => 0.1 + 0.3 * clamp((px + 116) / 232), { step: 5.5, col: '#5a3818' }); x.restore();
      x.fillStyle = '#8f2a17'; x.fillRect(-108, 124, 216, 22);
    },
  });
}
export function gradeInk(letter, seed = 301) {
  return ink({
    w: 250, h: 250, pad: 10, blur: 1, paint: (x) => {
      x.strokeStyle = C.hot; x.fillStyle = C.hot; x.lineWidth = 14;
      x.beginPath(); x.arc(0, 0, 108, 0, TAU); x.stroke();
      x.font = '400 220px KBebas'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(letter, 0, 14);
      inkWear(x, [-125, -125, 125, 125], seed, 0.5);
      const r = rng(seed); x.globalCompositeOperation = 'destination-out';
      for (let i = 0; i < 9; i++) { x.beginPath(); x.ellipse(-120 + r() * 240, -120 + r() * 240, 6 + r() * 18, 2 + r() * 4, r() * 3, 0, TAU); x.fill(); }
    },
  });
}

// ------------------------------------------------------------------ E: the line down the block
const COATS = ['hot', 'teal', 'kraft', 'black', 'news', 'mint', 'pink', 'bill', 'navy'];
export function figure(seed) {
  const r = rng(seed);
  const coat = COATS[Math.floor(r() * COATS.length)], hat = r() < 0.3, bag = r() < 0.3, tall = 0.9 + r() * 0.2, wide = 0.9 + r() * 0.25;
  return piece({
    w: 130, h: 320, pad: 20, blur: 3.5, meta: { coat }, paint: (x) => {
      x.save(); x.scale(wide, tall);
      const head = new Path2D(); head.ellipse(0, -118, 24, 28, 0, 0, TAU);
      const body = new Path2D(); body.moveTo(-14, -88); body.bezierCurveTo(-48, -84, -54, -60, -54, -30); body.lineTo(-50, 50); body.lineTo(50, 50); body.lineTo(54, -30); body.bezierCurveTo(54, -60, 48, -84, 14, -88); body.closePath();
      const legs = new Path2D(); legs.rect(-34, 48, 26, 104); legs.rect(8, 48, 26, 104);
      x.fillStyle = tilePattern(x, 'news', seed); x.strokeStyle = x.fillStyle; x.lineWidth = 12; x.lineJoin = 'round';
      [head, body, legs].forEach((p) => { x.fill(p); x.stroke(p); });
      x.fillStyle = '#2a2622'; x.fill(legs);
      x.fillStyle = tilePattern(x, coat, seed + 1); x.fill(body);
      x.save(); x.clip(body); halftone(x, [-56, -90, 56, 52], (px, py) => 0.1 + 0.34 * clamp((px + 56) / 112) ** 1.3, { step: 5, col: coat === 'black' || coat === 'navy' ? '#000' : C.ink }); x.restore();
      x.fillStyle = tilePattern(x, 'news', seed + 2); x.fill(head);
      x.save(); x.clip(head); halftone(x, [-26, -148, 26, -90], (px, py) => 0.3 + 0.45 * clamp((px + 26) / 52), { step: 4.4 }); x.restore();
      if (hat) { x.fillStyle = '#2a2622'; x.beginPath(); x.ellipse(0, -140, 30, 7, 0, 0, TAU); x.fill(); x.fillRect(-18, -164, 36, 24); }
      if (bag) { x.fillStyle = tilePattern(x, 'kraft', seed + 3); x.fillRect(40, -10, 34, 44); x.strokeStyle = '#2a2622'; x.lineWidth = 3; x.beginPath(); x.moveTo(44, -10); x.quadraticCurveTo(57, -40, 70, -10); x.stroke(); }
      x.restore();
    },
  });
}
export function facade(seed, w = 380, h = 520, tile = 'kraft') {
  return sheet({
    w, h, tile, seed, torn: '', blur: 6, draw: (x) => {
      const r = rng(seed);
      if (tile === 'kraft' || tile === 'hot') {
        x.strokeStyle = 'rgba(70,30,15,0.28)'; x.lineWidth = 2;
        for (let y = -h / 2; y < h / 2; y += 22) { x.beginPath(); x.moveTo(-w / 2, y); x.lineTo(w / 2, y); x.stroke(); for (let k = -w / 2 + ((y / 22) % 2 ? 26 : 0); k < w / 2; k += 52) { x.beginPath(); x.moveTo(k, y); x.lineTo(k, y + 22); x.stroke(); } }
      }
      halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px) => 0.08 + 0.25 * clamp((px + w / 2) / w), { step: 7, col: C.ink });
      x.fillStyle = '#2a2622'; x.fillRect(-w / 2, -h / 2, w, 24);
      const cols = Math.max(2, Math.floor(w / 110));
      for (let rr = 0; rr < Math.floor((h - 60) / 130); rr++) for (let c = 0; c < cols; c++) {
        const wx = -w / 2 + (w / cols) * (c + 0.5) - 32, wy = -h / 2 + 50 + rr * 130;
        x.fillStyle = r() < 0.3 ? 'rgba(255,214,150,0.85)' : '#2a2420'; x.fillRect(wx, wy, 64, 86);
        x.strokeStyle = tilePattern(x, 'white', seed + c); x.lineWidth = 6; x.strokeRect(wx, wy, 64, 86);
      }
    },
  });
}
export function sidewalk(path, seed = 311, width = 170) {
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (const [px, py] of path) { x0 = Math.min(x0, px); y0 = Math.min(y0, py); x1 = Math.max(x1, px); y1 = Math.max(y1, py); }
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  const S = piece({
    w: x1 - x0 + width, h: y1 - y0 + width, pad: 30, blur: 6, paint: (x) => {
      const p = new Path2D(); path.forEach(([px, py], i) => (i ? p.lineTo(px - cx, py - cy) : p.moveTo(px - cx, py - cy)));
      x.lineJoin = 'round'; x.lineCap = 'butt';
      x.strokeStyle = '#7d8286'; x.lineWidth = width + 14; x.stroke(p);
      x.strokeStyle = tilePattern(x, 'steel', seed); x.lineWidth = width; x.stroke(p);
      x.save(); x.setLineDash([3, 64]); x.strokeStyle = 'rgba(40,46,52,0.45)'; x.lineWidth = width; x.stroke(p); x.restore();
    },
  });
  S.center = [cx, cy];
  return S;
}

// ------------------------------------------------------------------ F: the steam table running out
export const PANS = { n: 4, w: 150, h: 190, gap: 14, y: 30, keys: ['rice', 'beans', 'meat', 'salsa'] };
export function counterBody(seed = 321) {
  return piece({
    w: 720, h: 380, pad: 34, blur: 7, paint: (x) => {
      x.fillStyle = tilePattern(x, 'steel', seed); x.fillRect(-360, -110, 720, 280);
      x.save(); x.beginPath(); x.rect(-360, -110, 720, 280); x.clip();
      halftone(x, [-360, -110, 360, 170], (px, py) => 0.06 + 0.2 * clamp((py + 110) / 280), { step: 6, col: '#3c4246' });
      x.restore();
      x.fillStyle = '#5c6266'; x.fillRect(-360, 160, 720, 30);
      x.fillStyle = tilePattern(x, 'teal', seed + 1); x.fillRect(-360, 190, 720, 0);
      // pan wells
      const { n, w, h, gap, y } = PANS, x0 = -(n * w + (n - 1) * gap) / 2;
      for (let k = 0; k < n; k++) { x.fillStyle = '#3a3f43'; x.fillRect(x0 + k * (w + gap) - 6, y - h / 2 - 6, w + 12, h + 12); }
      // sneeze guard: glass with a steel rail
      x.fillStyle = 'rgba(220,240,240,0.16)'; x.beginPath(); x.moveTo(-350, -110); x.lineTo(350, -110); x.lineTo(330, -170); x.lineTo(-330, -170); x.closePath(); x.fill();
      x.fillStyle = '#d7dcdf'; x.fillRect(-340, -176, 680, 9);
      x.fillStyle = 'rgba(255,255,255,0.4)'; x.fillRect(-300, -160, 140, 4); x.fillRect(60, -150, 90, 3);
    },
  });
}
export function panSprites(k, seed = 331) {
  const { w, h } = PANS, key = PANS.keys[k];
  const empty = piece({
    w, h, pad: 6, blur: 1, paint: (x) => {
      x.fillStyle = tilePattern(x, 'steel', seed + k); x.fillRect(-w / 2, -h / 2, w, h);
      const g = x.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, 'rgba(255,255,255,0.35)'); g.addColorStop(0.5, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(0,0,0,0.2)');
      x.fillStyle = g; x.fillRect(-w / 2, -h / 2, w, h);
      x.strokeStyle = '#5c6266'; x.lineWidth = 6; x.strokeRect(-w / 2 + 3, -h / 2 + 3, w - 6, h - 6);
      const r = rng(seed + 9 + k); x.fillStyle = tilePattern(x, key, seed + k); x.globalAlpha = 0.5;
      for (let i = 0; i < 5; i++) { x.beginPath(); x.ellipse(-w / 2 + 14 + r() * 30, -h / 2 + 20 + r() * (h - 40), 3 + r() * 6, 2 + r() * 4, 0, 0, TAU); x.fill(); }
      x.globalAlpha = 1;
    },
  });
  const full = piece({
    w, h, pad: 6, blur: 1, paint: (x) => {
      x.fillStyle = tilePattern(x, key, seed + k + 20); x.fillRect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12);
      halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px, py) => 0.05 + 0.25 * (0.5 + 0.5 * Math.sin(px * 0.11 + py * 0.07 + k)), { step: 5, col: key === 'rice' ? '#b8ad90' : 'rgba(20,10,5,0.9)', k: 0.6 });
      const r = rng(seed + 30 + k);
      if (key === 'rice') { x.fillStyle = '#5f9a3a'; for (let i = 0; i < 26; i++) { x.beginPath(); x.ellipse(-w / 2 + 10 + r() * (w - 20), -h / 2 + 10 + r() * (h - 20), 4, 2, r() * 3, 0, TAU); x.fill(); } }
      if (key === 'salsa') { x.fillStyle = '#f2d47a'; for (let i = 0; i < 30; i++) { x.fillRect(-w / 2 + 10 + r() * (w - 26), -h / 2 + 10 + r() * (h - 26), 6, 6); } }
      if (key === 'meat') { x.fillStyle = 'rgba(40,15,5,0.5)'; for (let i = 0; i < 24; i++) { x.fillRect(-w / 2 + 10 + r() * (w - 30), -h / 2 + 10 + r() * (h - 30), 12, 9); } }
    },
  });
  return { empty, full };
}
export function ladle(seed = 341) {
  return piece({
    w: 120, h: 320, pad: 20, blur: 4, paint: (x) => {
      x.fillStyle = '#c7cdd1'; x.beginPath(); x.moveTo(-8, -150); x.lineTo(8, -150); x.lineTo(6, 90); x.lineTo(-6, 90); x.closePath(); x.fill();
      x.fillStyle = tilePattern(x, 'steel', seed); x.beginPath(); x.ellipse(0, 112, 50, 44, 0, 0, TAU); x.fill();
      x.fillStyle = 'rgba(60,66,70,0.6)'; x.beginPath(); x.ellipse(4, 116, 38, 32, 0, 0, TAU); x.fill();
      x.fillStyle = 'rgba(255,255,255,0.5)'; x.fillRect(-4, -146, 3, 230);
    },
  });
}

// ------------------------------------------------------------------ G: the lesson on the ticket rail
export function rail(w = 780) {
  return piece({
    w, h: 60, pad: 20, blur: 4, paint: (x) => {
      const g = x.createLinearGradient(0, -22, 0, 22); g.addColorStop(0, '#eef1f2'); g.addColorStop(0.45, '#a9b0b4'); g.addColorStop(1, '#565c60');
      x.fillStyle = g; x.beginPath(); x.roundRect(-w / 2, -22, w, 44, 8); x.fill();
      x.fillStyle = '#3c4246'; x.fillRect(-w / 2 + 10, 14, w - 20, 4);
      for (let k = -w / 2 + 40; k < w / 2; k += 34) { x.fillStyle = 'rgba(40,46,52,0.35)'; x.beginPath(); x.arc(k, 6, 6, 0, TAU); x.fill(); }
    },
  });
}
export function lessonTicket(lines, { w = 640, size = 48, seed = 351, font = '400 $px KType', subs = [] } = {}) {
  const lh = size * 1.25, h = 90 + lines.length * lh;
  const meta = { ranges: {}, lh, top: -h / 2 + 70 };
  return sheet({
    w, h, tile: 'white', seed, torn: 'b', amp: 3, blur: 4.5, meta, draw: (x) => {
      x.fillStyle = 'rgba(40,34,28,0.55)'; x.fillRect(-w / 2 + 24, -h / 2 + 22, 120, 9); x.fillRect(w / 2 - 110, -h / 2 + 22, 86, 9);
      x.fillStyle = 'rgba(210,60,34,0.8)'; x.fillRect(-w / 2 + 24, -h / 2 + 40, w - 48, 2.5);
      const s = Math.min(...lines.map((l) => fit(x, l, font, size, w - 56)));
      x.font = font.replace('$', s); meta.size = s;
      lines.forEach((l, i) => {
        const y = meta.top + i * lh + lh / 2, tw = x.measureText(l).width, x0 = -tw / 2;
        for (const sub of subs) { const j = l.indexOf(sub); if (j >= 0) { const a = x0 + x.measureText(l.slice(0, j)).width; meta.ranges[sub] = [a, a + x.measureText(sub).width, y]; } }
        printText(x, l, 0, y, font.replace('$', s), C.ink, { base: 'middle' });
      });
    },
  });
}
export function bulldog(seed = 361) { // the clip that holds a ticket on the rail
  return piece({
    w: 70, h: 80, pad: 12, blur: 2.5, paint: (x) => {
      x.fillStyle = '#2a2622'; x.beginPath(); x.moveTo(-30, -6); x.lineTo(30, -6); x.lineTo(24, 30); x.lineTo(-24, 30); x.closePath(); x.fill();
      x.strokeStyle = '#c7cdd1'; x.lineWidth = 5; x.beginPath(); x.moveTo(-18, -6); x.lineTo(-22, -34); x.lineTo(22, -34); x.lineTo(18, -6); x.stroke();
    },
  });
}

// ------------------------------------------------------------------ H: the Busier beat
export function cafe(seed = 371) {
  return piece({
    w: 560, h: 520, pad: 36, blur: 6, paint: (x) => {
      const walls = new Path2D(); walls.rect(-260, -200, 520, 440);
      x.fillStyle = tilePattern(x, 'teal', seed); x.fill(walls);
      x.save(); x.clip(walls); halftone(x, [-260, -200, 260, 240], (px) => 0.1 + 0.3 * clamp((px + 260) / 520), { step: 7, col: C.tealDeep }); x.restore();
      x.fillStyle = '#1e2a29'; x.fillRect(-276, -226, 552, 30);
      x.fillStyle = tilePattern(x, 'news', seed + 1); x.fillRect(-200, -186, 400, 62); x.strokeStyle = C.ink; x.lineWidth = 3; x.strokeRect(-190, -178, 380, 46);
      for (let k = 0; k < 10; k++) {
        x.fillStyle = k % 2 ? tilePattern(x, 'white', seed + 2) : tilePattern(x, 'kraft', seed + 3);
        x.beginPath(); x.moveTo(-250 + k * 50, -112); x.lineTo(-200 + k * 50, -112); x.lineTo(-200 + k * 50, -64); x.lineTo(-225 + k * 50, -50); x.lineTo(-250 + k * 50, -64); x.closePath(); x.fill();
      }
      const win = new Path2D(); win.rect(-226, -20, 250, 190);
      const door = new Path2D(); door.rect(64, -30, 140, 270);
      x.fillStyle = '#3a2a1c'; x.fill(win); x.fill(door);
      x.save(); x.clip(win);
      const g = x.createRadialGradient(-100, 60, 10, -100, 60, 220); g.addColorStop(0, 'rgba(255,205,120,0.85)'); g.addColorStop(1, 'rgba(255,170,80,0.25)');
      x.fillStyle = g; x.fillRect(-226, -20, 250, 190);
      x.fillStyle = '#3a2a1c'; x.fillRect(-226, 120, 250, 50);
      for (let k = 0; k < 3; k++) { x.beginPath(); x.moveTo(-190 + k * 80, -20); x.lineTo(-190 + k * 80, 20); x.strokeStyle = '#3a2a1c'; x.lineWidth = 2; x.stroke(); x.fillStyle = 'rgba(255,240,200,0.9)'; x.beginPath(); x.arc(-190 + k * 80, 28, 10, 0, TAU); x.fill(); }
      x.restore();
      x.strokeStyle = tilePattern(x, 'white', seed + 4); x.lineWidth = 10; x.stroke(win); x.stroke(door);
      x.fillStyle = '#d9c39a'; x.beginPath(); x.arc(184, 110, 7, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'white', seed + 5); x.fillRect(-236, 170, 270, 14);
    },
  });
}
export function skySheet(seed = 381) {
  return sheet({
    w: 1000, h: 760, tile: 'sky', seed, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      halftone(x, [-500, -380, 500, 380], (px, py) => 0.04 + 0.4 * clamp((380 - py) / 760) ** 1.6, { step: 9, col: '#c4553a', k: 0.7 });
      x.fillStyle = tilePattern(x, 'teal', seed + 1);
      const r = rng(seed); let cx = -500; x.beginPath(); x.moveTo(-500, 380);
      while (cx < 500) { const w = 60 + r() * 110, h = 140 + r() * 240; x.lineTo(cx, 380 - h); x.lineTo(cx + w, 380 - h); cx += w; }
      x.lineTo(500, 380); x.closePath(); x.globalAlpha = 0.55; x.fill(); x.globalAlpha = 1;
    },
  });
}
export function nightSheet(seed = 391) {
  return sheet({
    w: 1000, h: 760, tile: 'navy', seed, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      const r = rng(seed); x.fillStyle = 'rgba(240,230,205,0.14)';
      for (let i = 0; i < 260; i++) { x.beginPath(); x.arc(-500 + r() * 1000, -380 + r() * 760, 0.8 + r() * 1.6, 0, TAU); x.fill(); }
    },
  });
}

// ------------------------------------------------------------------ table scraps
export function gingham(seed, w = 520, h = 420) {
  return sheet({
    w, h, tile: 'white', seed, torn: 'trbl', amp: 6, blur: 5, draw: (x) => {
      const s = 34; x.fillStyle = 'rgba(210,60,34,0.45)';
      for (let k = -w; k < w; k += s * 2) { x.fillRect(k, -h, s, 2 * h); }
      for (let k = -h; k < h; k += s * 2) { x.fillRect(-w, k, 2 * w, s); }
    },
  });
}
export function butcherSheet(seed, w = 760, h = 980) { return sheet({ w, h, tile: 'butcher', seed, torn: 'trbl', amp: 8, blur: 6 }); }
export function foilScrap(seed, w = 420, h = 300) {
  return sheet({ w, h, tile: 'foil', seed, torn: 'trbl', amp: 9, blur: 5, fringeCol: '#dfe3e6', draw: (x) => { halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px, py) => 0.05 + 0.25 * (0.5 + 0.5 * Math.sin(px * 0.03 + py * 0.05)), { step: 6, col: '#4a5056' }); } });
}
export function tealStrip(seed, w = 980, h = 160) { return sheet({ w, h, tile: 'teal', seed, torn: 'tb', amp: 7, blur: 6 }); }

// ------------------------------------------------------------------ H: Busier features, drawn as simple paper interfaces
export const SITE = { w: 440, h: 360, btn: [86, 120] };
export function orderSite(seed = 401) {
  const { w, h } = SITE;
  return sheet({
    w, h, tile: 'white', seed, torn: '', blur: 5, draw: (x) => {
      x.fillStyle = '#24211e'; x.fillRect(-w / 2, -h / 2, w, 30);
      x.fillStyle = C.white; for (let k = 0; k < 3; k++) { x.beginPath(); x.arc(-w / 2 + 22 + k * 20, -h / 2 + 15, 5.5, 0, TAU); x.fill(); }
      x.fillStyle = 'rgba(255,255,255,0.18)'; x.fillRect(-110, -h / 2 + 8, 220, 14);
      // the menu picture: a foil burrito in halftone on a chile plate
      x.save(); x.beginPath(); x.rect(-w / 2 + 20, -h / 2 + 48, 190, 150); x.clip();
      x.fillStyle = tilePattern(x, 'hot', seed); x.fillRect(-w / 2 + 20, -h / 2 + 48, 190, 150);
      x.translate(-w / 2 + 115, -h / 2 + 124); x.rotate(-0.25);
      const b = new Path2D(); b.roundRect(-78, -30, 156, 60, 30);
      x.fillStyle = tilePattern(x, 'foil', seed + 1); x.fill(b);
      x.save(); x.clip(b); halftone(x, [-80, -32, 80, 32], (px, py) => 0.05 + 0.4 * clamp((py + 30) / 60) ** 2, { step: 4.5, col: '#4a5056' }); x.restore();
      x.fillStyle = tilePattern(x, 'tortilla', seed); x.beginPath(); x.ellipse(70, 0, 16, 28, 0, 0, TAU); x.fill();
      x.restore();
      textBars(x, 10, -h / 2 + 56, 190, 2, { th: 10, lh: 20, seed: seed + 2, col: 'rgba(29,26,23,0.75)', ragged: false });
      textBars(x, 10, -h / 2 + 106, 190, 5, { th: 5, lh: 13, seed: seed + 3, col: 'rgba(40,34,28,0.4)' });
      textBars(x, -w / 2 + 20, 40, 160, 4, { th: 5, lh: 13, seed: seed + 4, col: 'rgba(40,34,28,0.4)' });
      // the button
      const [bx, by] = SITE.btn;
      x.fillStyle = tilePattern(x, 'teal', seed + 5); x.beginPath(); x.roundRect(bx - 100, by - 30, 200, 60, 30); x.fill();
      const s = fit(x, 'order ahead', '600 $px KOswald', 34, 170);
      printText(x, 'order ahead', bx, by + 2, `600 ${s}px KOswald`, C.white, { base: 'middle' });
    },
  });
}
export function cursorHand(seed = 411) { // a paper pointing hand that taps the button
  return piece({
    w: 110, h: 150, pad: 18, blur: 3, paint: (x) => {
      const p = new Path2D();
      p.moveTo(-10, -66); p.quadraticCurveTo(0, -78, 10, -66); p.lineTo(10, -10); p.lineTo(40, -6); p.quadraticCurveTo(52, 0, 50, 20);
      p.lineTo(44, 60); p.quadraticCurveTo(30, 76, 0, 74); p.lineTo(-24, 70); p.quadraticCurveTo(-40, 50, -44, 20); p.lineTo(-30, -2); p.lineTo(-10, 0); p.closePath();
      x.fillStyle = tilePattern(x, 'white', seed); x.fill(p);
      x.save(); x.clip(p); halftone(x, [-50, -80, 55, 80], (px, py) => 0.05 + 0.3 * clamp((px + 50) / 105), { step: 4.6 }); x.restore();
      x.strokeStyle = C.ink; x.lineWidth = 4; x.lineJoin = 'round'; x.stroke(p);
    },
  });
}
export function orderSlip(seed = 901) {
  return sheet({
    w: 180, h: 84, tile: 'white', seed, torn: 'tb', amp: 2.4, pad: 16, blur: 2.6, draw: (x) => {
      x.fillStyle = 'rgba(210,60,34,0.85)'; x.fillRect(-90, -42, 10, 84);
      printText(x, 'order', -66, -10, '600 34px KOswald', C.ink, { align: 'left', base: 'middle' });
      textBars(x, -66, 12, 130, 2, { th: 5, lh: 12, seed: seed + 1, col: 'rgba(40,34,28,0.5)' });
    },
  });
}
