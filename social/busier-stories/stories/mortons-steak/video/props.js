// Every paper prop of "Steak at arrivals", built once into sprites (local units, centred on 0,0).
// Nothing here prints a fact the narration does not say: fake print is grey bars, labels are narrated words.
import { rng, TAU, clamp, lerp } from './lib.js';
import { C, CELL, piece, sheet, tilePattern, halftone, paintBust, textBars, tornRect, polyPath, fringe, flapBody } from './paper.js';

const fit = (x, text, font, size, maxW) => {
  x.font = font.replace('$', size); const w = x.measureText(text).width;
  return w > maxW ? Math.floor(size * maxW / w) : size;
};
function inkWear(x, bbox, seed, a = 0.2) {
  const r = rng(seed), [x0, y0, x1, y1] = bbox;
  x.save(); x.globalCompositeOperation = 'destination-out'; x.fillStyle = `rgba(0,0,0,${a})`;
  for (let i = 0; i < (x1 - x0) * (y1 - y0) / 110; i++) { x.beginPath(); x.arc(x0 + r() * (x1 - x0), y0 + r() * (y1 - y0), 0.4 + r() * 1.2, 0, TAU); x.fill(); }
  x.restore();
}
function printText(x, text, px, py, font, col, { align = 'center', base = 'alphabetic' } = {}) {
  x.save(); x.font = font; x.textAlign = align; x.textBaseline = base; x.fillStyle = col; x.fillText(text, px, py); x.restore();
}
function barcode(x, x0, y0, w, h, seed) {
  const r = rng(seed); let cx = x0;
  x.fillStyle = C.ink;
  while (cx < x0 + w) { const bw = 1.5 + Math.floor(r() * 3) * 1.6; if (r() > 0.35) x.fillRect(cx, y0, bw, h); cx += bw + 1.6; }
}
// a small plane pictogram (generic, top view), nose to +x
function planeGlyph(x, cx, cy, s, col) {
  x.save(); x.translate(cx, cy); x.scale(s, s); x.fillStyle = col;
  x.beginPath();
  x.moveTo(30, 0); x.quadraticCurveTo(28, -4, 20, -4); x.lineTo(4, -4); x.lineTo(-8, -26); x.lineTo(-15, -26); x.lineTo(-7, -4);
  x.lineTo(-20, -4); x.lineTo(-26, -12); x.lineTo(-31, -12); x.lineTo(-27, 0); x.lineTo(-31, 12); x.lineTo(-26, 12); x.lineTo(-20, 4);
  x.lineTo(-7, 4); x.lineTo(-15, 26); x.lineTo(-8, 26); x.lineTo(4, 4); x.lineTo(20, 4); x.quadraticCurveTo(28, 4, 30, 0); x.closePath(); x.fill();
  x.restore();
}

// ------------------------------------------------------------------ split-flap cells (live, drawn per frame)
const FL = { font: '600 66px KOswald' };
function flapHalf(x, ch, half, sy, shade) {
  // one half of a flap, scaled vertically about the hinge (y 48); sy in 0..1
  if (sy <= 0.01) return;
  x.save();
  x.translate(0, 48); x.scale(1, sy); x.translate(0, -48);
  x.beginPath(); half === 'top' ? x.rect(0, 0, 64, 48) : x.rect(0, 48, 64, 48); x.clip();
  flapBody(x);
  if (ch && ch !== ' ') { x.font = FL.font; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = C.flapInk; x.fillText(ch, 32, 51); }
  if (shade) { x.fillStyle = `rgba(0,0,0,${shade})`; x.fillRect(0, 0, 64, 96); }
  x.restore();
}
function flapCell(x, a, b, u) {
  // a = old char, b = new char, u = flip progress 0..1 (>=1 shows b)
  if (u >= 1 || a === b) { flapHalf(x, b, 'top', 1, 0); flapHalf(x, b, 'bottom', 1, 0); return; }
  if (u <= 0) { flapHalf(x, a, 'top', 1, 0); flapHalf(x, a, 'bottom', 1, 0); return; }
  flapHalf(x, b, 'top', 1, 0.25 * (1 - u));
  flapHalf(x, a, 'bottom', 1, 0.3 * u);
  if (u < 0.5) flapHalf(x, a, 'top', Math.cos(u * Math.PI), 0.45 * u * 2);
  else flapHalf(x, b, 'bottom', -Math.cos(u * Math.PI), 0.45 * (1 - u) * 2);
}
// a row of flaps on the wall grid. seq: [[t, text], ...]; cells flip left to right, each through spare flaps first
export function flapRow(cols, seq, seed = 1, { spares = 2, gap = 0.035, flip = 0.085 } = {}) {
  const pad = (s) => (s + ' '.repeat(cols)).slice(0, cols).toUpperCase();
  const steps = seq.map(([t, s]) => [t, pad(s)]);
  const r = rng(seed); const jit = Array.from({ length: cols }, () => r() * 0.03);
  return (x, t) => {
    let prev = ' '.repeat(cols), cur = prev, t0 = -1e9;
    for (const [ts, s] of steps) { if (t >= ts - 0.001) { prev = cur; cur = s; t0 = ts; } }
    if (t0 < -1e8) return;
    for (let c = 0; c < cols; c++) {
      const a = prev[c], b = cur[c];
      if (a === ' ' && b === ' ') continue;
      x.save(); x.translate(c * CELL.w, 0);
      if (a === b) flapCell(x, a, b, 1);
      else {
        const n = spares + 1, tc = t - t0 - c * gap - jit[c];
        const k = Math.floor(tc / flip), u = tc / flip - k;
        if (tc < 0) flapCell(x, a, a, 1);
        else if (k >= n) flapCell(x, b, b, 1);
        else flapCell(x, k === 0 ? a : ' ', k === n - 1 ? b : ' ', u);
      }
      x.restore();
    }
  };
}

// ------------------------------------------------------------------ paper pieces
export function tape(w = 150, h = 46, seed = 301) {
  return piece({
    w, h, pad: 10, blur: 2, paint: (x) => {
      const r = rng(seed);
      x.beginPath(); x.moveTo(-w / 2, -h / 2); x.lineTo(w / 2, -h / 2);
      for (let k = 0; k <= 8; k++) x.lineTo(w / 2 + (k % 2 ? -5 : 0) + r() * 2, -h / 2 + k * h / 8);
      x.lineTo(-w / 2, h / 2);
      for (let k = 8; k >= 0; k--) x.lineTo(-w / 2 + (k % 2 ? 5 : 0) - r() * 2, -h / 2 + k * h / 8);
      x.closePath();
      x.fillStyle = 'rgba(236,226,196,0.66)'; x.fill();
      x.save(); x.clip();
      x.fillStyle = 'rgba(255,255,255,0.2)'; x.fillRect(-w / 2, -h / 2, w, h * 0.35);
      x.strokeStyle = 'rgba(150,130,90,0.12)'; x.lineWidth = 1;
      for (let k = 0; k < 18; k++) { const yy = -h / 2 + r() * h; x.beginPath(); x.moveTo(-w / 2, yy); x.lineTo(w / 2, yy + (r() - 0.5) * 4); x.stroke(); }
      x.restore();
    },
  });
}

// luggage tag: clipped left end, eyelet, string loop; text centred (one or two lines)
export function luggageTag(lines, { w = 300, h = 120, tile = 'amber', font = '600 $px KOswald', size = 52, col = C.ink, seed = 601, string = true } = {}) {
  lines = Array.isArray(lines) ? lines : [lines];
  return piece({
    w: w + (string ? 90 : 0), h, pad: 26, blur: 4, paint: (x) => {
      x.save(); x.translate(string ? 45 : 0, 0);
      const c = h * 0.32;
      const p = new Path2D(); p.moveTo(-w / 2 + c, -h / 2); p.lineTo(w / 2, -h / 2); p.lineTo(w / 2, h / 2); p.lineTo(-w / 2 + c, h / 2); p.lineTo(-w / 2, h / 2 - c); p.lineTo(-w / 2, -h / 2 + c); p.closePath();
      x.fillStyle = tilePattern(x, tile, seed); x.fill(p);
      x.save(); x.clip(p);
      x.strokeStyle = 'rgba(30,20,10,0.16)'; x.lineWidth = 2; x.stroke(p);
      x.fillStyle = 'rgba(255,255,255,0.12)'; x.fillRect(-w / 2, -h / 2, w, h * 0.3);
      x.restore();
      // eyelet
      const ex = -w / 2 + 30;
      x.fillStyle = '#c9a25c'; x.beginPath(); x.arc(ex, 0, 15, 0, TAU); x.fill();
      x.fillStyle = '#0b0c0e'; x.beginPath(); x.arc(ex, 0, 7.5, 0, TAU); x.fill();
      x.strokeStyle = 'rgba(80,50,10,0.5)'; x.lineWidth = 1.5; x.beginPath(); x.arc(ex, 0, 15, 0, TAU); x.stroke();
      // text
      const tx = (ex + 22 + w / 2) / 2, maxW = w / 2 - ex - 40;
      const sz = Math.min(...lines.map((l) => fit(x, l, font, lines.length > 1 ? size * 0.82 : size, maxW)));
      const lh = sz * 1.08;
      lines.forEach((l, i) => printText(x, l, tx, (i - (lines.length - 1) / 2) * lh, font.replace('$', sz), col, { base: 'middle' }));
      // string loop through the eyelet, trailing off to the left
      if (string) {
        x.strokeStyle = '#e9dfc8'; x.lineWidth = 3.2; x.lineCap = 'round';
        x.beginPath(); x.moveTo(ex - 6, -6); x.bezierCurveTo(ex - 40, -30, ex - 70, -10, ex - 88, -26); x.stroke();
        x.beginPath(); x.moveTo(ex - 6, 6); x.bezierCurveTo(ex - 40, 20, ex - 66, 6, ex - 90, 18); x.stroke();
        x.strokeStyle = 'rgba(0,0,0,0.25)'; x.lineWidth = 1; x.beginPath(); x.moveTo(ex - 6, 7.5); x.bezierCurveTo(ex - 40, 21.5, ex - 66, 7.5, ex - 90, 19.5); x.stroke();
      }
      x.restore();
    },
  });
}

// boarding pass: name, from, to, date, a plane pictogram, barcode and a perforated stub (no airline, no logo)
export function boardingPass() {
  const w = 640, h = 270;
  return piece({
    w, h, pad: 30, blur: 5, paint: (x) => {
      const p = new Path2D(); p.roundRect(-w / 2, -h / 2, w, h, 14);
      for (const sy of [-h / 2, h / 2]) { p.moveTo(170 + 11, sy); p.arc(170, sy, 11, 0, TAU); }
      x.fillStyle = tilePattern(x, 'card', 611); x.fill(p, 'evenodd');
      x.save(); x.clip(p, 'evenodd');
      x.fillStyle = tilePattern(x, 'tag', 612); x.fillRect(-w / 2, -h / 2, w, 46);
      x.fillStyle = 'rgba(255,255,255,0.12)'; x.fillRect(-w / 2, -h / 2, w, 14);
      planeGlyph(x, -w / 2 + 40, -h / 2 + 23, 0.62, C.white);
      x.fillStyle = 'rgba(255,255,255,0.5)'; x.fillRect(-w / 2 + 70, -h / 2 + 19, 120, 7); x.fillRect(200, -h / 2 + 19, 90, 7);
      // fields (labels are tiny incidental grey bars, values are narrated words)
      x.fillStyle = 'rgba(29,29,33,0.35)';
      x.fillRect(-286, -78, 60, 6); x.fillRect(-286, 4, 44, 6); x.fillRect(-60, 4, 34, 6); x.fillRect(-286, 80, 50, 6);
      printText(x, 'PETER SHANKMAN', -286, -36, '700 40px KInter', C.ink, { align: 'left' });
      printText(x, 'NEWARK', -286, 48, '700 34px KInter', C.ink, { align: 'left' });
      planeGlyph(x, -104, 36, 0.55, C.hot);
      printText(x, 'TAMPA', -60, 48, '700 34px KInter', C.ink, { align: 'left' });
      printText(x, 'AUGUST 2011', -286, 122, '500 28px KInter', C.ink, { align: 'left' });
      // perforation and stub
      x.setLineDash([3, 7]); x.strokeStyle = 'rgba(29,29,33,0.4)'; x.lineWidth = 2.4; x.beginPath(); x.moveTo(170, -h / 2 + 50); x.lineTo(170, h / 2 - 12); x.stroke(); x.setLineDash([]);
      barcode(x, 196, -60, 110, 150, 613);
      x.fillStyle = 'rgba(29,29,33,0.3)'; x.fillRect(196, 104, 80, 6);
      inkWear(x, [-w / 2, -h / 2, w / 2, h / 2], 614, 0.12);
      x.restore();
    },
  });
}
export const PASS = { newark: [-222, 36], tampa: [-6, 36], name: [-150, -48], date: [-200, 112] };

// a printed card with the restaurant's name as plain words in our own type
export function nameCard(text, { w = 520, h = 120, seed = 621, size = 56 } = {}) {
  return sheet({
    w, h, tile: 'white', seed, torn: 'lr', amp: 4, blur: 4, draw: (x) => {
      x.fillStyle = C.hot; x.fillRect(-w / 2, -h / 2, w, 8); x.fillRect(-w / 2, h / 2 - 8, w, 8);
      const s = fit(x, text, 'italic 700 $px KPlay', size, w - 60);
      printText(x, text, 0, 4, `italic 700 ${s}px KPlay`, C.ink, { base: 'middle' });
    },
  });
}

// a torn map of the east coast: sea in halftone, land in newsprint, two pins with their names
export const MAP = { w: 700, h: 820, newark: [118, -300], tampa: [-2, 252] };
export function mapSheet() {
  const { w, h } = MAP;
  const coast = [[-360, -430], [176, -430], [150, -360], [128, -312], [150, -260], [178, -190], [204, -120], [236, -66], [196, -22], [150, 26], [100, 78], [62, 130], [44, 178], [62, 236], [94, 300], [128, 356], [148, 420], [96, 420], [70, 372], [40, 322], [14, 276], [-8, 232], [-30, 196], [-70, 168], [-140, 150], [-230, 156], [-360, 150]];
  return sheet({
    w, h, tile: 'sea', seed: 631, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      x.save(); halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px, py) => 0.12 + 0.12 * Math.sin(py * 0.05 + px * 0.01) ** 2, { step: 8, col: C.seaDeep }); x.restore();
      const land = polyPath(coast);
      x.fillStyle = tilePattern(x, 'news', 632); x.fill(land);
      x.save(); x.clip(land);
      halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px, py) => 0.08 + 0.12 * clamp((-px + 100) / 460), { step: 6, col: '#7b6e58' });
      x.strokeStyle = 'rgba(120,100,70,0.35)'; x.lineWidth = 1.6; x.setLineDash([8, 6]);
      for (const [a, b] of [[[-360, -200], [60, -230]], [[-360, -40], [120, -10]], [[-360, 90], [40, 110]], [[-140, -430], [-90, 150]]]) { x.beginPath(); x.moveTo(...a); x.lineTo(...b); x.stroke(); }
      x.setLineDash([]); x.restore();
      x.strokeStyle = 'rgba(40,40,40,0.55)'; x.lineWidth = 2.4; x.stroke(land);
      x.strokeStyle = 'rgba(255,255,255,0.35)'; x.lineWidth = 1.2; x.save(); x.translate(3, 2); x.stroke(land); x.restore();
      // grid ticks at the margin
      x.fillStyle = 'rgba(29,29,33,0.4)';
      for (let k = -4; k <= 4; k++) { x.fillRect(-w / 2 + 8, k * 90, 14, 2); x.fillRect(w / 2 - 22, k * 90, 14, 2); }
    },
  });
}
export function pin(seed = 641) {
  return piece({
    w: 70, h: 100, pad: 16, blur: 3, paint: (x) => {
      const p = new Path2D(); p.moveTo(0, 48); p.bezierCurveTo(-16, 24, -34, 6, -34, -14); p.arc(0, -14, 34, Math.PI, 0); p.bezierCurveTo(34, 6, 16, 24, 0, 48); p.closePath();
      x.fillStyle = tilePattern(x, 'tag', seed); x.fill(p);
      x.save(); x.clip(p); halftone(x, [-36, -50, 36, 50], (px, py) => 0.1 + 0.3 * clamp((px + py) / 80 + 0.5), { step: 4.5, col: C.hotDeep }); x.restore();
      x.fillStyle = tilePattern(x, 'white', seed + 1); x.beginPath(); x.arc(0, -14, 12, 0, TAU); x.fill();
    },
  });
}
export function labelChip(text, { w = 200, h = 64, size = 40, seed = 651, tile = 'white', font = '600 $px KOswald' } = {}) {
  return sheet({
    w, h, tile, seed, torn: '', blur: 3, pad: 20, draw: (x) => {
      const s = fit(x, text, font, size, w - 30);
      printText(x, text, 0, 2, font.replace('$', s), C.ink, { base: 'middle' });
    },
  });
}

// folded paper plane, top view, nose to +x
export function paperPlane(seed = 661) {
  return piece({
    w: 220, h: 150, pad: 22, blur: 4, paint: (x) => {
      const L = new Path2D(); L.moveTo(110, 0); L.lineTo(-100, -70); L.lineTo(-60, -4); L.closePath();
      const Rr = new Path2D(); Rr.moveTo(110, 0); Rr.lineTo(-100, 70); Rr.lineTo(-60, 4); Rr.closePath();
      const keel = new Path2D(); keel.moveTo(110, 0); keel.lineTo(-60, -4); keel.lineTo(-74, 0); keel.lineTo(-60, 4); keel.closePath();
      x.fillStyle = tilePattern(x, 'white', seed); x.fill(L);
      x.fillStyle = tilePattern(x, 'news', seed + 1); x.fill(Rr);
      x.save(); x.clip(Rr); halftone(x, [-100, 0, 110, 70], (px, py) => 0.1 + 0.25 * clamp(py / 70), { step: 4.5 }); x.restore();
      x.fillStyle = '#cfc6b1'; x.fill(keel);
      x.strokeStyle = 'rgba(40,35,30,0.45)'; x.lineWidth = 1.6; x.stroke(L); x.stroke(Rr);
      x.strokeStyle = 'rgba(40,35,30,0.3)'; x.beginPath(); x.moveTo(110, 0); x.lineTo(-90, -46); x.stroke();
    },
  });
}

// a dial clock: the hand is a separate draw so it can sweep
export function clockFace(seed = 671) {
  return piece({
    w: 230, h: 230, pad: 24, blur: 5, paint: (x) => {
      x.fillStyle = tilePattern(x, 'navy', seed); x.beginPath(); x.arc(0, 0, 115, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'white', seed + 1); x.beginPath(); x.arc(0, 0, 100, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.arc(0, 0, 100, 0, TAU); x.clip(); halftone(x, [-100, -100, 100, 100], (px, py) => 0.04 + 0.12 * clamp((px + py) / 200 + 0.5), { step: 5 }); x.restore();
      x.fillStyle = C.ink;
      for (let k = 0; k < 12; k++) { x.save(); x.rotate(k / 12 * TAU); x.fillRect(-2.5, -92, 5, k % 3 ? 12 : 22); x.restore(); }
    },
  });
}

// phone (black) with an optional screen area
export const PHONE = { w: 300, h: 580, sx: -128, sy: -238, sw: 256, sh: 458 };
export function phone(seed = 681) {
  return piece({
    w: PHONE.w, h: PHONE.h, pad: 34, blur: 6, paint: (x) => {
      const body = new Path2D(); body.roundRect(-150, -290, 300, 580, 44);
      x.fillStyle = tilePattern(x, 'black', seed); x.fill(body);
      x.strokeStyle = 'rgba(255,255,255,0.14)'; x.lineWidth = 3; x.save(); x.clip(body); x.stroke(body); x.restore();
      x.fillStyle = '#0d0e10'; x.beginPath(); x.roundRect(PHONE.sx, PHONE.sy, PHONE.sw, PHONE.sh, 20); x.fill();
      x.fillStyle = '#3a3d42'; x.beginPath(); x.arc(0, -264, 5, 0, TAU); x.fill();
      x.beginPath(); x.roundRect(-36, 246, 72, 9, 4); x.fill();
    },
  });
}
export function phoneScreen(seed = 691, tile = 'white') {
  return piece({
    w: PHONE.sw, h: PHONE.sh, pad: 4, blur: 1, paint: (x) => {
      x.fillStyle = tilePattern(x, tile, seed); x.beginPath(); x.roundRect(-PHONE.sw / 2, -PHONE.sh / 2, PHONE.sw, PHONE.sh, 20); x.fill();
      x.fillStyle = 'rgba(29,29,33,0.85)'; x.fillRect(-PHONE.sw / 2, -PHONE.sh / 2 + 14, PHONE.sw, 50);
      x.fillStyle = 'rgba(255,255,255,0.45)'; x.beginPath(); x.arc(-PHONE.sw / 2 + 32, -PHONE.sh / 2 + 39, 13, 0, TAU); x.fill();
      x.fillRect(-PHONE.sw / 2 + 56, -PHONE.sh / 2 + 34, 80, 9);
    },
  });
}
// draws a growing message bubble with keyword chips (narrated words only) and grey bars between them
export function drawMessage(x, u, chips, { w = 210, x0 = -100, y0 = -150 } = {}) {
  // u: 0..1 grow; chips: [{ text, a (0..1 appear) }]
  if (u <= 0) return;
  const rows = 4, lh = 44, hh = 24 + rows * lh * clamp(u * 1.2);
  x.save();
  x.fillStyle = 'rgba(0,0,0,0.12)'; x.beginPath(); x.roundRect(x0 + 3, y0 + 4, w, hh, 18); x.fill();
  x.fillStyle = '#fff8ea'; x.beginPath(); x.roundRect(x0, y0, w, hh, 18); x.fill();
  x.beginPath(); x.moveTo(x0 + w - 30, y0 + hh - 2); x.lineTo(x0 + w - 6, y0 + hh + 16); x.lineTo(x0 + w - 12, y0 + hh - 10); x.fill();
  x.strokeStyle = 'rgba(29,29,33,0.25)'; x.lineWidth = 1.5; x.beginPath(); x.roundRect(x0, y0, w, hh, 18); x.stroke();
  x.beginPath(); x.rect(x0, y0, w, hh); x.clip();
  chips.forEach((c, i) => {
    const yy = y0 + 32 + i * lh;
    x.fillStyle = 'rgba(29,29,33,0.3)';
    if (c.pre) x.fillRect(x0 + 16, yy - 4, c.pre, 8);
    if (c.a > 0) {
      x.font = '700 27px KInter'; x.textAlign = 'left'; x.textBaseline = 'middle';
      const tw = x.measureText(c.text).width, cx0 = x0 + 16 + (c.pre ? c.pre + 8 : 0);
      x.globalAlpha = clamp(c.a * 2); x.fillStyle = C.ink; x.fillText(c.text, cx0, yy + 1); x.globalAlpha = 1;
      if (c.post) { x.fillStyle = 'rgba(29,29,33,0.3)'; x.fillRect(cx0 + tw + 8, yy - 4, Math.min(c.post, w - (cx0 - x0) - tw - 26), 8); }
    }
  });
  x.restore();
}

// kitchen: white subway tile wall sheet
export function tileWall(w = 900, h = 760, seed = 701) {
  return sheet({
    w, h, tile: 'white', seed, torn: 'trbl', amp: 6, blur: 6, draw: (x) => {
      const tw = 90, th = 45, r = rng(seed);
      for (let j = 0; j * th < h + th; j++) for (let i = -1; i * tw < w + tw; i++) {
        const ox = -w / 2 + i * tw + (j % 2) * tw / 2, oy = -h / 2 + j * th;
        x.fillStyle = `rgba(255,255,255,${0.15 + r() * 0.2})`; x.fillRect(ox + 3, oy + 3, tw - 6, 10);
        x.strokeStyle = 'rgba(120,120,110,0.45)'; x.lineWidth = 3; x.strokeRect(ox, oy, tw, th);
      }
      halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px, py) => 0.03 + 0.1 * clamp((px + py) / (w + h) + 0.5), { step: 7, col: '#6a675f' });
    },
  });
}
export function ticketRail(w = 860) {
  return piece({
    w, h: 60, pad: 20, blur: 4, paint: (x) => {
      const g = x.createLinearGradient(0, -24, 0, 24);
      g.addColorStop(0, '#d6dadf'); g.addColorStop(0.35, '#f4f6f8'); g.addColorStop(0.6, '#8d949b'); g.addColorStop(1, '#555b61');
      x.fillStyle = g; x.beginPath(); x.roundRect(-w / 2, -22, w, 44, 8); x.fill();
      x.fillStyle = 'rgba(0,0,0,0.35)'; x.fillRect(-w / 2 + 10, 8, w - 20, 5);
      for (const sx of [-w / 2 + 26, w / 2 - 26]) { x.fillStyle = '#3d4247'; x.beginPath(); x.arc(sx, 0, 9, 0, TAU); x.fill(); x.fillStyle = '#b8bec4'; x.beginPath(); x.arc(sx - 2, -2, 3, 0, TAU); x.fill(); }
    },
  });
}
// kitchen ticket with the same three narrated words the message carried
export function kitchenTicket() {
  return piece({
    w: 300, h: 420, pad: 22, blur: 4, paint: (x) => {
      const p = new Path2D(); p.moveTo(-150, -210); p.lineTo(150, -210); p.lineTo(150, 196);
      for (let k = 0; k < 12; k++) p.lineTo(150 - (k + 0.5) * 25, k % 2 ? 196 : 210);
      p.lineTo(-150, 196); p.closePath();
      x.fillStyle = tilePattern(x, 'white', 711); x.fill(p);
      x.save(); x.clip(p);
      x.fillStyle = C.ink; x.fillRect(-150, -210, 300, 16);
      x.setLineDash([6, 6]); x.strokeStyle = 'rgba(29,29,33,0.45)'; x.lineWidth = 2;
      for (const yy of [-150, 150]) { x.beginPath(); x.moveTo(-126, yy); x.lineTo(126, yy); x.stroke(); }
      x.setLineDash([]);
      textBars(x, -126, -180, 180, 1, { th: 8, seed: 712, col: 'rgba(29,29,33,0.5)', ragged: false });
      const words = ["Morton's", 'Newark', 'porterhouse?'];
      words.forEach((wd, i) => {
        const yy = -96 + i * 82;
        textBars(x, -126, yy - 30, 90 + i * 30, 1, { th: 6, seed: 713 + i, col: 'rgba(29,29,33,0.35)', ragged: false });
        const s = fit(x, wd, '400 $px KType', 46, 252);
        printText(x, wd, -126, yy + 14, `400 ${s}px KType`, C.ink, { align: 'left' });
      });
      textBars(x, -126, 166, 220, 1, { th: 6, seed: 717, col: 'rgba(29,29,33,0.35)', ragged: false });
      inkWear(x, [-150, -210, 150, 210], 718, 0.15);
      x.restore();
    },
  });
}
export const TICKET_ROWS = [-110, -28, 54];
// steel order clip that holds the ticket on the rail
export function railClip() {
  return piece({
    w: 70, h: 54, pad: 12, blur: 2, paint: (x) => {
      const g = x.createLinearGradient(0, -27, 0, 27); g.addColorStop(0, '#e6e9ec'); g.addColorStop(1, '#6d747b');
      x.fillStyle = g; x.beginPath(); x.roundRect(-35, -27, 70, 54, 8); x.fill();
      x.fillStyle = '#2b2f33'; x.beginPath(); x.arc(0, 4, 9, 0, TAU); x.fill();
    },
  });
}

// side view car, black paper with halftone shading, cream windows (generic, no badge)
export function car(seed = 721) {
  return piece({
    w: 440, h: 170, pad: 24, blur: 5, paint: (x) => {
      const body = new Path2D();
      body.moveTo(-210, 40); body.lineTo(-212, 0); body.quadraticCurveTo(-208, -20, -170, -26); body.lineTo(-100, -34);
      body.quadraticCurveTo(-60, -84, 10, -86); body.lineTo(70, -84); body.quadraticCurveTo(110, -80, 150, -36);
      body.lineTo(196, -28); body.quadraticCurveTo(216, -20, 214, 6); body.lineTo(212, 40); body.closePath();
      x.fillStyle = tilePattern(x, 'black', seed); x.fill(body);
      x.save(); x.clip(body); halftone(x, [-220, -90, 220, 44], (px, py) => 0.04 + 0.2 * clamp((py + 90) / 130), { step: 5, col: '#000' }); x.restore();
      const win = new Path2D(); win.moveTo(-86, -36); win.quadraticCurveTo(-52, -74, 4, -76); win.lineTo(20, -76); win.lineTo(20, -36); win.closePath();
      win.moveTo(32, -36); win.lineTo(32, -76); win.lineTo(66, -76); win.quadraticCurveTo(100, -72, 132, -36); win.closePath();
      x.fillStyle = tilePattern(x, 'news', seed + 1); x.fill(win);
      x.save(); x.clip(win); halftone(x, [-90, -80, 140, -30], (px) => 0.1 + 0.25 * clamp((px + 90) / 230), { step: 4.5 }); x.restore();
      x.strokeStyle = 'rgba(255,255,255,0.18)'; x.lineWidth = 2; x.beginPath(); x.moveTo(-200, -6); x.lineTo(200, -10); x.stroke();
      x.fillStyle = '#f6dc9a'; x.beginPath(); x.ellipse(204, -12, 8, 6, 0, 0, TAU); x.fill();
      x.fillStyle = '#c8302e'; x.fillRect(-212, -14, 7, 12);
      for (const wx of [-130, 130]) {
        x.fillStyle = '#0b0c0e'; x.beginPath(); x.arc(wx, 40, 40, 0, TAU); x.fill();
        x.fillStyle = tilePattern(x, 'steel', seed + 2); x.beginPath(); x.arc(wx, 40, 20, 0, TAU); x.fill();
      }
    },
  });
}
export function wheelSpin(x, t, wx) { // spokes on the hubs (drawn live while driving)
  x.strokeStyle = 'rgba(30,30,30,0.7)'; x.lineWidth = 3;
  for (let k = 0; k < 3; k++) { const a = t * 14 + k * TAU / 3; x.beginPath(); x.moveTo(wx, 40); x.lineTo(wx + Math.cos(a) * 18, 40 + Math.sin(a) * 18); x.stroke(); }
}
export function road(w = 1100, h = 120, seed = 731) {
  return sheet({
    w, h, tile: 'navy', seed, torn: 'tb', amp: 5, blur: 5, draw: (x) => {
      halftone(x, [-w / 2, -h / 2, w / 2, h / 2], () => 0.12, { step: 5, col: '#11151b' });
      x.fillStyle = 'rgba(246,220,154,0.85)'; for (let k = -w / 2; k < w / 2; k += 90) x.fillRect(k, -4, 50, 8);
      x.fillStyle = 'rgba(240,235,220,0.5)'; x.fillRect(-w / 2, -h / 2 + 8, w, 3); x.fillRect(-w / 2, h / 2 - 11, w, 3);
    },
  });
}

// the paper bag; named shows the restaurant name as plain words. open = top folded back (separate flap drawn live)
export const BAG = { w: 320, h: 380 };
export function bag(named, seed = 741, open = false) {
  const { w, h } = BAG;
  return piece({
    w: w + 40, h: h + 60, pad: 30, blur: 6, paint: (x) => {
      const body = new Path2D(); body.moveTo(-w / 2, -h / 2 + 30); body.lineTo(w / 2, -h / 2 + 30); body.lineTo(w / 2 + 8, h / 2); body.lineTo(-w / 2 - 8, h / 2); body.closePath();
      x.fillStyle = tilePattern(x, 'kraft', seed); x.fill(body);
      x.save(); x.clip(body);
      halftone(x, [-w / 2 - 8, -h / 2, w / 2 + 8, h / 2], (px, py) => 0.06 + 0.22 * clamp((px + w / 2) / w) ** 1.5, { step: 6, col: '#5b3d1e' });
      x.strokeStyle = 'rgba(90,60,30,0.35)'; x.lineWidth = 2;
      x.beginPath(); x.moveTo(-w / 2 + 40, -h / 2 + 30); x.lineTo(-w / 2 + 32, h / 2); x.moveTo(w / 2 - 40, -h / 2 + 30); x.lineTo(w / 2 - 32, h / 2); x.stroke();
      x.fillStyle = 'rgba(255,240,210,0.12)'; x.fillRect(-w / 2, -h / 2 + 30, w, 26);
      if (named) {
        x.fillStyle = C.ink; x.fillRect(-w / 2 + 34, 4, w - 68, 3); x.fillRect(-w / 2 + 34, 96, w - 68, 3);
        const s = fit(x, "Morton's", 'italic 700 $px KPlay', 70, w - 90);
        printText(x, "Morton's", 0, 72, `italic 700 ${s}px KPlay`, C.ink);
        inkWear(x, [-w / 2, 0, w / 2, 100], seed + 3, 0.18);
      }
      x.restore();
      if (open) { // the mouth: back wall and a dark inside above the front edge
        x.fillStyle = tilePattern(x, 'kraft', seed + 2);
        x.beginPath(); x.moveTo(-w / 2 + 10, -h / 2 + 34); x.lineTo(-w / 2 + 26, -h / 2 - 4); x.lineTo(w / 2 - 26, -h / 2 - 4); x.lineTo(w / 2 - 10, -h / 2 + 34); x.closePath(); x.fill();
        x.fillStyle = 'rgba(40,24,10,0.55)'; x.fill();
        const g = x.createLinearGradient(0, -h / 2, 0, -h / 2 + 40); g.addColorStop(0, 'rgba(20,12,5,0.95)'); g.addColorStop(1, 'rgba(20,12,5,0.6)');
        x.fillStyle = g; x.beginPath(); x.ellipse(0, -h / 2 + 30, w / 2 - 22, 22, 0, Math.PI, TAU); x.lineTo(w / 2 - 22, -h / 2 + 34); x.lineTo(-w / 2 + 22, -h / 2 + 34); x.closePath(); x.fill();
      }
      // the folded top edge (zig cut) and rope handles
      x.fillStyle = tilePattern(x, 'kraft', seed + 1);
      x.beginPath(); x.moveTo(-w / 2, -h / 2 + 30); for (let k = 0; k <= 16; k++) x.lineTo(-w / 2 + k * w / 16, -h / 2 + 30 + (k % 2 ? -7 : 0)); x.lineTo(w / 2, -h / 2 + 46); x.lineTo(-w / 2, -h / 2 + 46); x.closePath(); x.fill();
      x.strokeStyle = '#2b1d10'; x.lineWidth = 7; x.lineCap = 'round';
      for (const sg of [-1, 1]) { x.beginPath(); x.moveTo(sg * 70 - 34, -h / 2 + 46); x.bezierCurveTo(sg * 70 - 40, -h / 2 - 50, sg * 70 + 40, -h / 2 - 50, sg * 70 + 34, -h / 2 + 46); x.stroke(); }
    },
  });
}
// hands in white cuffs and black sleeves gripping the bag handles (sits over the bag)
export function hands(seed = 751) {
  return piece({
    w: 420, h: 200, pad: 20, blur: 4, paint: (x) => {
      for (const sg of [-1, 1]) {
        x.save(); x.scale(sg, 1);
        const sl = new Path2D(); sl.moveTo(210, 20); sl.lineTo(130, -30); sl.lineTo(96, 10); sl.lineTo(180, 80); sl.closePath();
        x.fillStyle = tilePattern(x, 'black', seed); x.fill(sl);
        x.fillStyle = tilePattern(x, 'white', seed + 1); x.beginPath(); x.moveTo(130, -30); x.lineTo(110, -46); x.lineTo(78, -4); x.lineTo(96, 10); x.closePath(); x.fill();
        const hand = new Path2D(); hand.ellipse(84, -40, 34, 26, -0.6, 0, TAU);
        x.fillStyle = tilePattern(x, 'news', seed + 2); x.fill(hand);
        x.save(); x.clip(hand); halftone(x, [40, -80, 130, 0], (px, py) => 0.3 + 0.35 * clamp((px - 50) / 80), { step: 5 }); x.restore();
        x.strokeStyle = C.ink; x.lineWidth = 3; x.stroke(hand);
        x.restore();
      }
    },
  });
}

// ------------------------------------------------------------------ the dinner, item by item
export function steak(seed = 761) {
  return piece({
    w: 420, h: 330, pad: 30, blur: 6, paint: (x) => {
      const meat = new Path2D();
      meat.moveTo(-190, -40); meat.bezierCurveTo(-200, -130, -80, -160, 10, -140); meat.bezierCurveTo(120, -150, 210, -110, 200, -10);
      meat.bezierCurveTo(196, 80, 140, 150, 40, 150); meat.bezierCurveTo(-60, 156, -110, 120, -150, 80); meat.bezierCurveTo(-190, 40, -186, 10, -190, -40); meat.closePath();
      x.fillStyle = tilePattern(x, 'fat', seed); x.fill(meat);
      x.save(); x.translate(4, 4); x.scale(0.88, 0.86);
      x.fillStyle = tilePattern(x, 'meat', seed + 1); x.fill(meat);
      x.save(); x.clip(meat);
      halftone(x, [-210, -170, 210, 170], (px, py) => 0.1 + 0.3 * clamp((px + py) / 300 + 0.5), { step: 6, col: '#3e120b' });
      // grill marks
      x.strokeStyle = 'rgba(30,10,6,0.75)'; x.lineWidth = 11; x.lineCap = 'round';
      for (let k = -4; k <= 4; k++) { x.beginPath(); x.moveTo(-220 + k * 60, -170); x.lineTo(-40 + k * 60, 170); x.stroke(); }
      x.restore(); x.restore();
      // the T bone
      x.fillStyle = tilePattern(x, 'white', seed + 2);
      x.beginPath(); x.moveTo(-14, -140); x.lineTo(14, -140); x.lineTo(12, 30); x.quadraticCurveTo(70, 40, 110, 26); x.lineTo(112, 52); x.quadraticCurveTo(40, 66, 0, 60); x.quadraticCurveTo(-40, 66, -112, 52); x.lineTo(-110, 26); x.quadraticCurveTo(-70, 40, -12, 30); x.closePath(); x.fill();
      x.strokeStyle = 'rgba(100,80,60,0.6)'; x.lineWidth = 2; x.stroke();
    },
  });
}
export function shrimp(seed = 771) {
  return piece({
    w: 300, h: 230, pad: 26, blur: 5, paint: (x) => {
      const one = (cx, cy, s, rot) => {
        x.save(); x.translate(cx, cy); x.rotate(rot); x.scale(s, s);
        const p = new Path2D(); p.arc(0, 0, 62, -0.2, Math.PI * 1.35); p.arc(-10, 4, 26, Math.PI * 1.35, -0.2, true); p.closePath();
        x.fillStyle = tilePattern(x, 'shrimp', seed); x.fill(p);
        x.save(); x.clip(p); halftone(x, [-70, -70, 70, 70], (px, py) => 0.06 + 0.25 * clamp((py + 60) / 120), { step: 4.5, col: '#a8401f' });
        x.strokeStyle = 'rgba(255,240,220,0.75)'; x.lineWidth = 3;
        for (let k = 0; k < 6; k++) { const a = -0.1 + k * 0.42; x.beginPath(); x.moveTo(Math.cos(a) * 30, Math.sin(a) * 30); x.lineTo(Math.cos(a) * 62, Math.sin(a) * 62); x.stroke(); }
        x.restore();
        x.fillStyle = '#c94a26'; x.beginPath(); x.moveTo(60, -14); x.lineTo(86, -34); x.lineTo(80, 4); x.closePath(); x.fill();
        x.restore();
      };
      one(-60, 10, 1, 0.2); one(56, -10, 0.92, -0.5); one(10, 50, 0.85, 1.4);
    },
  });
}
export function potatoes(seed = 781) {
  return piece({
    w: 300, h: 220, pad: 26, blur: 5, paint: (x) => {
      const r = rng(seed);
      for (const [cx, cy, rx, ry, a] of [[-70, 20, 74, 54, 0.3], [62, 30, 70, 52, -0.4], [0, -40, 66, 50, 0.1]]) {
        const p = new Path2D(); p.ellipse(cx, cy, rx, ry, a, 0, TAU);
        x.fillStyle = tilePattern(x, 'potato', seed + cx); x.fill(p);
        x.save(); x.clip(p); halftone(x, [cx - rx, cy - ry, cx + rx, cy + ry], (px, py) => 0.08 + 0.3 * clamp((px - cx + py - cy) / (rx + ry) + 0.5), { step: 4.5, col: '#7a4d12' });
        x.fillStyle = 'rgba(255,245,200,0.35)'; x.beginPath(); x.ellipse(cx - rx * 0.3, cy - ry * 0.35, rx * 0.35, ry * 0.2, a, 0, TAU); x.fill();
        x.fillStyle = 'rgba(90,50,10,0.5)'; for (let k = 0; k < 5; k++) { x.beginPath(); x.arc(cx + (r() - 0.5) * rx, cy + (r() - 0.5) * ry, 2 + r() * 2, 0, TAU); x.fill(); }
        x.restore();
      }
      x.fillStyle = '#4e7d32'; for (let k = 0; k < 9; k++) { x.save(); x.translate(-60 + r() * 130, -50 + r() * 100); x.rotate(r() * 3); x.fillRect(-5, -2, 10, 4); x.restore(); }
    },
  });
}
export function bread(seed = 791) {
  return piece({
    w: 300, h: 190, pad: 26, blur: 5, paint: (x) => {
      const p = new Path2D(); p.ellipse(0, 0, 140, 78, 0, 0, TAU);
      x.fillStyle = tilePattern(x, 'bread', seed); x.fill(p);
      x.save(); x.clip(p);
      halftone(x, [-140, -80, 140, 80], (px, py) => 0.06 + 0.32 * clamp((px + py) / 220 + 0.5), { step: 5, col: '#5a2f0e' });
      for (let k = -2; k <= 2; k++) {
        x.fillStyle = 'rgba(250,225,170,0.85)'; x.beginPath(); x.ellipse(k * 50, -4, 12, 46, 0.5, 0, TAU); x.fill();
        x.strokeStyle = 'rgba(90,45,10,0.6)'; x.lineWidth = 2; x.beginPath(); x.ellipse(k * 50, -4, 12, 46, 0.5, 0, TAU); x.stroke();
      }
      x.restore();
    },
  });
}

// ------------------------------------------------------------------ figures
export function bustPiece(kind, seed) {
  return piece({ w: 390, h: 540, pad: 30, blur: 5, paint: (x) => { x.translate(0, 30); paintBust(x, kind, { seed, tile: 'news' }); } });
}

// ------------------------------------------------------------------ lesson and Busier beat
export function textStrip(text, w, seed, subs = [], { size = 48, h = 92, tile = 'white' } = {}) {
  const meta = { ranges: {} };
  return sheet({
    w, h, tile, seed, torn: 'lr', amp: 3, blur: 4, meta, draw: (x) => {
      const s = fit(x, text, '400 $px KType', size, w - 44);
      x.font = `400 ${s}px KType`;
      const tw = x.measureText(text).width, x0 = -tw / 2;
      for (const sub of subs) { const i = text.indexOf(sub); const a = x0 + x.measureText(text.slice(0, i)).width; meta.ranges[sub] = [a, a + x.measureText(sub).width]; }
      printText(x, text, 0, 4, `400 ${s}px KType`, C.ink, { base: 'middle' });
    },
  });
}
// a wordless paper message bubble
export function bubble(seed, w = 220, h = 96, tile = 'white', tailLeft = true) {
  return piece({
    w: w + 20, h: h + 30, pad: 18, blur: 3.5, paint: (x) => {
      const p = new Path2D(); p.roundRect(-w / 2, -h / 2, w, h, 22);
      const tx = tailLeft ? -w / 2 + 30 : w / 2 - 30;
      p.moveTo(tx - 12, h / 2 - 4); p.lineTo(tx + (tailLeft ? -18 : 18), h / 2 + 22); p.lineTo(tx + 14, h / 2 - 4);
      x.fillStyle = tilePattern(x, tile, seed); x.fill(p);
      x.strokeStyle = 'rgba(29,29,33,0.3)'; x.lineWidth = 1.6; x.stroke(p);
      textBars(x, -w / 2 + 22, -h / 2 + 24, w - 44, Math.max(1, Math.floor((h - 40) / 22)), { lh: 22, th: 9, seed: seed + 1, col: 'rgba(29,29,33,0.45)' });
    },
  });
}
// clean sheet that the features are pasted on
export function systemSheet() {
  return sheet({ w: 820, h: 880, tile: 'card', seed: 801, torn: 'trbl', amp: 6, blur: 7, draw: (x) => {
    x.strokeStyle = 'rgba(29,29,33,0.08)'; x.lineWidth = 1.5;
    for (let g = -440; g < 460; g += 40) { x.beginPath(); x.moveTo(-410, g); x.lineTo(410, g); x.stroke(); x.beginPath(); x.moveTo(g, -440); x.lineTo(g, 440); x.stroke(); }
  } });
}
// a website page with a chat panel opening on it (the panel is a separate prop)
export function siteCard() {
  return sheet({ w: 420, h: 320, tile: 'white', seed: 811, torn: '', blur: 5, draw: (x) => {
    x.fillStyle = '#24272c'; x.fillRect(-210, -160, 420, 30);
    x.fillStyle = C.white; for (let k = 0; k < 3; k++) { x.beginPath(); x.arc(-188 + k * 19, -145, 5, 0, TAU); x.fill(); }
    x.fillStyle = 'rgba(255,255,255,0.2)'; x.beginPath(); x.roundRect(-120, -152, 230, 15, 7); x.fill();
    x.save(); x.beginPath(); x.rect(-190, -116, 380, 110); x.clip();
    x.fillStyle = tilePattern(x, 'news', 812); x.fillRect(-190, -116, 380, 110);
    halftone(x, [-190, -116, 190, -6], (px, py) => 0.08 + 0.3 * clamp((py + 116) / 110), { step: 5 });
    x.restore();
    textBars(x, -190, 10, 220, 4, { lh: 18, th: 8, seed: 813, col: 'rgba(29,29,33,0.5)', ragged: false });
    x.fillStyle = tilePattern(x, 'tag', 814); x.fillRect(-190, 96, 130, 36);
  } });
}
export function chatPanel() {
  return piece({ w: 190, h: 220, pad: 18, blur: 4, paint: (x) => {
    x.fillStyle = tilePattern(x, 'card', 821); x.beginPath(); x.roundRect(-95, -110, 190, 220, 16); x.fill();
    x.strokeStyle = 'rgba(29,29,33,0.35)'; x.lineWidth = 2; x.stroke();
    x.fillStyle = '#24272c'; x.beginPath(); x.roundRect(-95, -110, 190, 34, [16, 16, 0, 0]); x.fill();
    x.fillStyle = C.amber; x.beginPath(); x.arc(-72, -93, 8, 0, TAU); x.fill();
    x.fillStyle = 'rgba(255,255,255,0.45)'; x.fillRect(-56, -97, 70, 8);
    x.fillStyle = 'rgba(29,29,33,0.6)'; x.beginPath(); x.roundRect(-80, 80, 160, 18, 9); x.stroke();
  } });
}
// conversation card for the owner's inbox (icon + wordless rows)
export function convoCard(seed, kind) {
  return piece({ w: 330, h: 74, pad: 16, blur: 3, paint: (x) => {
    x.fillStyle = tilePattern(x, 'white', seed); x.beginPath(); x.roundRect(-165, -37, 330, 74, 12); x.fill();
    x.strokeStyle = 'rgba(29,29,33,0.25)'; x.lineWidth = 1.5; x.stroke();
    x.fillStyle = kind === 'call' ? C.ink : C.amber; x.beginPath(); x.arc(-128, 0, 22, 0, TAU); x.fill();
    x.strokeStyle = kind === 'call' ? C.white : C.ink; x.fillStyle = x.strokeStyle; x.lineWidth = 3.4; x.lineCap = 'round';
    if (kind === 'call') { x.beginPath(); x.arc(-128, 0, 11, 2.4, 5.4); x.stroke(); x.beginPath(); x.arc(-136, 8, 3.2, 0, TAU); x.arc(-120, -8, 3.2, 0, TAU); x.fill(); }
    else { x.beginPath(); x.roundRect(-140, -9, 24, 16, 5); x.stroke(); x.beginPath(); x.moveTo(-134, 7); x.lineTo(-138, 14); x.stroke(); }
    textBars(x, -94, -16, 200, 1, { th: 9, seed: seed + 1, col: 'rgba(29,29,33,0.7)', ragged: false });
    textBars(x, -94, 6, 230, 1, { th: 6, seed: seed + 2, col: 'rgba(29,29,33,0.35)', ragged: false });
  } });
}
export function inboxTray() {
  return piece({ w: 400, h: 300, pad: 26, blur: 6, paint: (x) => {
    const p = new Path2D(); p.moveTo(-200, -150); p.lineTo(200, -150); p.lineTo(200, 150); p.lineTo(-200, 150); p.closePath();
    x.fillStyle = tilePattern(x, 'navy', 831); x.fill(p);
    x.fillStyle = 'rgba(255,255,255,0.08)'; x.fillRect(-200, -150, 400, 10);
    x.fillStyle = tilePattern(x, 'black', 832); x.fillRect(-200, 104, 400, 46);
    x.fillStyle = 'rgba(255,255,255,0.12)'; x.fillRect(-200, 104, 400, 3);
  } });
}
// the lockup card: shaped like a boarding pass with a stub, white and crisp
export function lockCard() {
  const w = 700, h = 440;
  return piece({ w, h, pad: 40, blur: 8, paint: (x) => {
    const p = new Path2D(); p.roundRect(-w / 2, -h / 2, w, h, 22);
    for (const sy of [-h / 2, h / 2]) { p.moveTo(300 + 14, sy); p.arc(300, sy, 14, 0, TAU); }
    x.fillStyle = tilePattern(x, 'white', 841); x.fill(p, 'evenodd');
    x.save(); x.clip(p, 'evenodd');
    x.fillStyle = 'rgba(255,255,255,0.45)'; x.fillRect(-w / 2, -h / 2, w, h);
    x.setLineDash([3, 8]); x.strokeStyle = 'rgba(29,29,33,0.25)'; x.lineWidth = 2.4; x.beginPath(); x.moveTo(300, -h / 2 + 20); x.lineTo(300, h / 2 - 20); x.stroke(); x.setLineDash([]);
    x.restore();
  } });
}

// ------------------------------------------------------------------ wall decor (wordless)
export function stub(seed) {
  return piece({ w: 240, h: 110, pad: 20, blur: 4, paint: (x) => {
    const p = new Path2D(); p.roundRect(-120, -55, 240, 110, 8);
    x.fillStyle = tilePattern(x, seed % 2 ? 'card' : 'white', seed); x.fill(p);
    x.save(); x.clip(p);
    x.fillStyle = tilePattern(x, seed % 3 ? 'tag' : 'navy', seed + 1); x.fillRect(-120, -55, 240, 22);
    barcode(x, -100, -20, 90, 60, seed + 2);
    textBars(x, 10, -18, 90, 4, { lh: 15, th: 6, seed: seed + 3, col: 'rgba(29,29,33,0.4)' });
    x.restore();
  } });
}
export function sticker(seed) {
  const r = rng(seed), cols = [[C.amber, C.ink], [C.white, C.hot], [C.tag, C.white], [C.sea, C.white]][Math.floor(r() * 4)];
  return piece({ w: 130, h: 130, pad: 14, blur: 3, paint: (x) => {
    x.fillStyle = cols[0]; x.beginPath(); x.arc(0, 0, 62, 0, TAU); x.fill();
    x.strokeStyle = cols[1]; x.lineWidth = 6; x.beginPath(); x.arc(0, 0, 48, 0, TAU); x.stroke();
    planeGlyph(x, 0, 0, 0.9, cols[1]);
    x.save(); x.beginPath(); x.arc(0, 0, 62, 0, TAU); x.clip(); halftone(x, [-62, -62, 62, 62], (px, py) => 0.04 + 0.12 * clamp((px + py) / 124 + 0.5), { step: 4.5, col: '#000' }); x.restore();
  } });
}
export function blankTag(seed) {
  const r = rng(seed);
  return luggageTag([''], { w: 200 + r() * 60, h: 90, tile: ['amber', 'card', 'tag'][Math.floor(r() * 3)], seed });
}
export function mapScrap(seed, w = 420, h = 360) {
  return sheet({ w, h, tile: 'sea', seed, torn: 'trbl', amp: 7, blur: 5, draw: (x) => {
    halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px, py) => 0.1 + 0.1 * Math.sin(py * 0.05) ** 2, { step: 8, col: C.seaDeep });
    const r = rng(seed); const pts = [];
    for (let k = 0; k <= 10; k++) pts.push([-w / 2 + k * w / 10, -h / 2 + 60 + r() * 120]);
    pts.push([w / 2, h / 2], [-w / 2, h / 2]);
    x.fillStyle = tilePattern(x, 'news', seed + 1); x.fill(polyPath(pts));
    x.strokeStyle = 'rgba(40,40,40,0.5)'; x.lineWidth = 2; x.stroke(polyPath(pts));
  } });
}
