// Every paper prop of the fashion collage, built once into sprites (local units, centred on 0,0).
// Nothing here carries a brand mark: names are set later as plain words on clippings, figures are generic.
import { rng, TAU, clamp } from './lib.js';
import { C, piece, sheet, tilePattern, halftone, paintFigure, textBars, tornRect, polyPath, fringe } from './paper.js';

const fit = (x, text, font, size, maxW) => {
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
  x.save(); x.font = font; x.textAlign = align; x.textBaseline = base; x.fillStyle = col; x.fillText(text, px, py); x.restore();
}
// glossy print sheen: a soft diagonal light band
function gloss(x, w, h, a = 0.22) {
  const g = x.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2);
  g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.38, `rgba(255,255,255,${a})`); g.addColorStop(0.46, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(-w / 2, -h / 2, w, h);
}

// ------------------------------------------------------------------ pinked fabric swatches (zigzag pinking shear edges)
function pinkedPath(w, h, tooth = 14, depth = 7) {
  const p = new Path2D(); const pts = [];
  const side = (ax, ay, bx, by, nx, ny) => {
    const len = Math.hypot(bx - ax, by - ay), n = Math.max(2, Math.round(len / tooth));
    for (let i = 0; i < n; i++) {
      const u0 = i / n, u1 = (i + 0.5) / n;
      pts.push([ax + (bx - ax) * u0, ay + (by - ay) * u0]);
      pts.push([ax + (bx - ax) * u1 + nx * depth, ay + (by - ay) * u1 + ny * depth]);
    }
  };
  side(-w / 2, -h / 2, w / 2, -h / 2, 0, -1); side(w / 2, -h / 2, w / 2, h / 2, 1, 0);
  side(w / 2, h / 2, -w / 2, h / 2, 0, 1); side(-w / 2, h / 2, -w / 2, -h / 2, -1, 0);
  p.moveTo(pts[0][0], pts[0][1]); for (const q of pts) p.lineTo(q[0], q[1]); p.closePath();
  return p;
}
export function swatch(kind, seed, w = 300, h = 240) {
  return piece({
    w: w + 16, h: h + 16, pad: 30, blur: 5, paint: (x) => {
      const p = pinkedPath(w, h);
      x.save(); x.clip(p);
      const r = rng(seed);
      if (kind === 'polka') {
        x.fillStyle = tilePattern(x, 'hot', seed); x.fillRect(-w, -h, 2 * w, 2 * h);
        x.fillStyle = tilePattern(x, 'white', seed + 1);
        for (let yy = -h / 2 - 20, row = 0; yy < h / 2 + 20; yy += 34, row++) for (let xx = -w / 2 - 20 + (row % 2) * 17; xx < w / 2 + 20; xx += 34) { x.beginPath(); x.arc(xx, yy, 7, 0, TAU); x.fill(); }
      } else if (kind === 'gingham') {
        x.fillStyle = tilePattern(x, 'white', seed); x.fillRect(-w, -h, 2 * w, 2 * h);
        x.fillStyle = 'rgba(214,70,110,0.42)';
        for (let k = -w; k < w; k += 40) { x.fillRect(k, -h, 20, 2 * h); x.fillRect(-w, k, 2 * w, 20); }
      } else if (kind === 'pinstripe') {
        x.fillStyle = tilePattern(x, 'black', seed); x.fillRect(-w, -h, 2 * w, 2 * h);
        x.strokeStyle = 'rgba(230,220,210,0.45)'; x.lineWidth = 1.6;
        for (let k = -w; k < w; k += 18) { x.beginPath(); x.moveTo(k, -h); x.lineTo(k + 4, h); x.stroke(); }
      } else if (kind === 'velvet') {
        x.fillStyle = tilePattern(x, 'blush', seed); x.fillRect(-w, -h, 2 * w, 2 * h);
        const g = x.createLinearGradient(-w / 2, 0, w / 2, 0); g.addColorStop(0, 'rgba(120,20,40,0.35)'); g.addColorStop(0.5, 'rgba(255,230,235,0.25)'); g.addColorStop(1, 'rgba(120,20,40,0.35)');
        x.fillStyle = g; x.fillRect(-w / 2, -h / 2, w, h);
      } else { // gold silk
        x.fillStyle = tilePattern(x, 'gold', seed); x.fillRect(-w, -h, 2 * w, 2 * h);
        for (let k = 0; k < 3; k++) { const g = x.createLinearGradient(-w / 2, -h / 2 + k * 80, w / 2, -h / 2 + k * 80 + 140); g.addColorStop(0, 'rgba(255,245,210,0)'); g.addColorStop(0.5, 'rgba(255,245,210,0.35)'); g.addColorStop(1, 'rgba(255,245,210,0)'); x.fillStyle = g; x.fillRect(-w / 2, -h / 2, w, h); }
      }
      // woven texture
      x.globalAlpha = 0.08; x.fillStyle = '#000';
      for (let k = -h / 2; k < h / 2; k += 3) x.fillRect(-w / 2, k + r() * 0.5, w, 1);
      x.globalAlpha = 1;
      x.restore();
    },
  });
}

// sewing pattern tissue: translucent, dashed cut lines, notches, a grain arrow; no words
export function patternTissue(seed, w = 720, h = 600) {
  return sheet({
    w, h, tile: 'tissue', seed, torn: 'trbl', amp: 6, blur: 7, draw: (x) => {
      const r = rng(seed);
      x.strokeStyle = 'rgba(40,30,25,0.55)'; x.lineWidth = 2.2;
      const p = new Path2D(); p.moveTo(-w * 0.32, -h * 0.4); p.bezierCurveTo(-w * 0.1, -h * 0.46, w * 0.12, -h * 0.3, w * 0.3, -h * 0.36);
      p.lineTo(w * 0.36, h * 0.38); p.bezierCurveTo(w * 0.1, h * 0.3, -w * 0.15, h * 0.44, -w * 0.38, h * 0.36); p.closePath();
      x.stroke(p);
      x.setLineDash([10, 8]); x.lineWidth = 1.6; x.save(); x.translate(r() * 6, 14); x.scale(0.9, 0.9); x.stroke(p); x.restore(); x.setLineDash([]);
      x.fillStyle = 'rgba(40,30,25,0.6)';
      for (let k = 0; k < 4; k++) { const yy = -h * 0.3 + k * h * 0.2; x.beginPath(); x.moveTo(w * 0.34, yy); x.lineTo(w * 0.34 + 16, yy - 10); x.lineTo(w * 0.34 + 16, yy + 10); x.closePath(); x.fill(); }
      x.lineWidth = 2.4; x.strokeStyle = 'rgba(40,30,25,0.6)';
      x.beginPath(); x.moveTo(-w * 0.05, -h * 0.22); x.lineTo(-w * 0.05, h * 0.2); x.stroke();
      for (const s of [-1, 1]) { const yy = s * h * 0.21; x.beginPath(); x.moveTo(-w * 0.05 - 12, yy - s * 18); x.lineTo(-w * 0.05, yy); x.lineTo(-w * 0.05 + 12, yy - s * 18); x.stroke(); }
      for (let k = 0; k < 6; k++) { x.beginPath(); x.arc(-w * 0.2 + r() * w * 0.4, -h * 0.2 + r() * h * 0.4, 4, 0, TAU); x.fill(); }
      x.strokeStyle = 'rgba(160,40,60,0.35)'; x.lineWidth = 1.4; x.beginPath(); x.moveTo(-w * 0.45, h * 0.05); x.lineTo(w * 0.45, h * 0.0); x.stroke();
    },
  });
}

export function measuringTape(seed, w = 900, h = 64) {
  return sheet({
    w, h, tile: 'yellow', seed, torn: '', blur: 4, pad: 22, draw: (x) => {
      x.fillStyle = 'rgba(30,25,20,0.8)';
      for (let k = 0; k * 9 < w; k++) { const xx = -w / 2 + 8 + k * 9, l = k % 10 === 0 ? 30 : k % 5 === 0 ? 20 : 11; x.fillRect(xx, -h / 2, 1.6, l); x.fillRect(xx, h / 2 - l * 0.6, 1.6, l * 0.6); }
      x.fillStyle = 'rgba(180,30,40,0.7)'; for (let k = 0; k * 90 < w; k++) { x.beginPath(); x.arc(-w / 2 + 8 + k * 90, 2, 4, 0, TAU); x.fill(); }
    },
  });
}

export function pin(seed, col = '#d3203f') {
  return piece({
    w: 130, h: 30, pad: 12, blur: 2, paint: (x) => {
      x.lineCap = 'round'; x.strokeStyle = '#8d8a86'; x.lineWidth = 3.2; x.beginPath(); x.moveTo(0, 0); x.lineTo(118, 3); x.stroke();
      x.strokeStyle = '#e8e4dc'; x.lineWidth = 1; x.beginPath(); x.moveTo(4, -1); x.lineTo(114, 2); x.stroke();
      const g = x.createRadialGradient(-4, -4, 1, 0, 0, 12); g.addColorStop(0, '#fff'); g.addColorStop(0.3, col); g.addColorStop(1, 'rgba(40,10,15,1)');
      x.fillStyle = g; x.beginPath(); x.arc(0, 0, 11, 0, TAU); x.fill();
    },
  });
}

export function washi(w = 160, h = 44, seed = 301, col = 'rgba(240,170,185,0.66)', dots = true) {
  return piece({
    w, h, pad: 10, blur: 2, paint: (x) => {
      const r = rng(seed);
      x.beginPath(); x.moveTo(-w / 2, -h / 2); x.lineTo(w / 2, -h / 2);
      for (let k = 0; k <= 8; k++) x.lineTo(w / 2 + (k % 2 ? -5 : 0) + r() * 2, -h / 2 + k * h / 8);
      x.lineTo(-w / 2, h / 2);
      for (let k = 8; k >= 0; k--) x.lineTo(-w / 2 + (k % 2 ? 5 : 0) - r() * 2, -h / 2 + k * h / 8);
      x.closePath(); x.fillStyle = col; x.fill();
      x.save(); x.clip();
      x.fillStyle = 'rgba(255,255,255,0.2)'; x.fillRect(-w / 2, -h / 2, w, h * 0.35);
      if (dots) { x.fillStyle = 'rgba(255,255,255,0.45)'; for (let yy = -h / 2 + 8; yy < h / 2; yy += 14) for (let xx = -w / 2 + 6 + ((yy / 14) % 2) * 7; xx < w / 2; xx += 14) { x.beginPath(); x.arc(xx, yy, 2.4, 0, TAU); x.fill(); } }
      x.restore();
    },
  });
}

// a glossy magazine page: duotone halftone photo, rules, columns of grey bars (no letters)
export function magPage(seed, w = 640, h = 860, duo = C.hot) {
  return sheet({
    w, h, tile: 'white', seed, torn: seed % 3 ? 'trbl' : 'rb', amp: 6, blur: 6, draw: (x) => {
      const r = rng(seed);
      const ph = h * (0.42 + r() * 0.15), top = -h / 2 + 30;
      x.save(); x.beginPath(); x.rect(-w / 2 + 30, top, w - 60, ph); x.clip();
      x.fillStyle = tilePattern(x, r() < 0.5 ? 'rose' : 'blush', seed); x.fillRect(-w / 2, top, w, ph);
      const fx = (r() - 0.5) * w * 0.3;
      const dress = (px, py) => { // a fashion plate silhouette: head and a flared dress
        const v = (py - top) / ph; if (Math.hypot(px - fx, py - top - ph * 0.17) < ph * 0.075) return 0.85;
        if (v < 0.26 || v > 0.97) return 0; const hw = w * (0.03 + 0.12 * ((v - 0.26) / 0.71) ** 1.4); return Math.abs(px - fx) < hw ? 0.8 : 0; };
      halftone(x, [-w / 2 + 30, top, w / 2 - 30, top + ph], (px, py) => 0.1 + 0.08 * Math.sin(px * 0.01 + seed) + dress(px, py) * (0.45 + 0.25 * clamp((px - fx) / (w * 0.2))), { step: 7, col: duo });
      x.restore();
      let y = top + ph + 26;
      x.fillStyle = C.ink; x.fillRect(-w / 2 + 30, y, (w - 60) * 0.6, 16); y += 34;
      const cw = (w - 60 - 30) / 3;
      for (let c = 0; c < 3; c++) textBars(x, -w / 2 + 30 + c * (cw + 15), y, cw, Math.max(1, Math.floor((h / 2 - 30 - y) / 12)), { seed: seed + c });
      gloss(x, w, h, 0.18);
    },
  });
}
export function stripePaper(seed, w = 700, h = 520) {
  return sheet({
    w, h, tile: 'white', seed, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      for (let k = -w; k < w; k += 56) { x.fillStyle = 'rgba(226,120,140,0.26)'; x.fillRect(k, -h, 24, 2 * h); x.fillStyle = 'rgba(226,120,140,0.14)'; x.fillRect(k + 30, -h, 4, 2 * h); }
    },
  });
}
export function blackScrap(seed, w = 520, h = 380) { return sheet({ w, h, tile: 'black', seed, torn: 'trbl', amp: 7, blur: 5 }); }

// ------------------------------------------------------------------ hook
export function clippingHook() {
  const meta = {};
  return sheet({
    w: 740, h: 350, tile: 'white', seed: 21, torn: 'trbl', amp: 5, meta, draw: (x) => {
      x.fillStyle = C.hot; x.fillRect(-330, -140, 660, 5);
      const l1 = 'her biggest sale happened in a';
      const s1 = fit(x, l1, 'italic 600 $px KCorm', 58, 640);
      x.font = `italic 600 ${s1}px KCorm`;
      const w1 = x.measureText(l1).width, a = -w1 / 2 + x.measureText('her ').width, b = a + x.measureText('biggest sale').width;
      printText(x, l1, 0, -62, `italic 600 ${s1}px KCorm`, C.ink);
      meta.sale = [a, b, -62 - s1 * 0.3];
      const s = fit(x, 'BATHROOM', '900 $px KPlay', 150, 650);
      x.font = `900 ${s}px KPlay`; const tw = x.measureText('BATHROOM').width;
      printText(x, 'BATHROOM', 0, 92, `900 ${s}px KPlay`, C.ink);
      meta.word = { cx: 0, cy: 92 - s * 0.36, w: tw, h: s * 0.74 };
      x.fillStyle = C.ink; x.fillRect(-330, 120, 660, 1.5);
      textBars(x, -330, 134, 200, 1, { seed: 5 }); textBars(x, 120, 134, 210, 1, { seed: 7 });
      gloss(x, 740, 350, 0.2);
      inkWear(x, [-340, -150, 340, 150], 22, 0.12);
    },
  });
}

// a restroom door: panelled, a round sign plate with a generic dress pictogram, brass knob and kick plate
export const DOOR = { w: 330, h: 600, sign: [0, -170, 52], knob: [118, 34] };
export function restroomDoor(seed = 31) {
  return piece({
    w: DOOR.w + 40, h: DOOR.h + 30, pad: 36, blur: 7, paint: (x) => {
      const fw = DOOR.w + 40, fh = DOOR.h + 30;
      x.fillStyle = tilePattern(x, 'card', seed); x.fillRect(-fw / 2, -fh / 2, fw, fh); // frame
      x.fillStyle = 'rgba(80,50,40,0.25)'; x.fillRect(-DOOR.w / 2 - 4, -DOOR.h / 2 + 11, DOOR.w + 8, DOOR.h + 8);
      const d = new Path2D(); d.rect(-DOOR.w / 2, -DOOR.h / 2 + 15, DOOR.w, DOOR.h);
      x.fillStyle = tilePattern(x, 'rose', seed + 1); x.fill(d);
      x.save(); x.clip(d);
      halftone(x, [-DOOR.w / 2, -DOOR.h / 2, DOOR.w / 2, DOOR.h / 2 + 20], (px) => 0.06 + 0.22 * clamp((px + DOOR.w / 2) / DOOR.w) ** 1.6, { step: 6, col: '#9e4a58' });
      for (const [py, ph] of [[-DOOR.h / 2 + 50, 230], [-DOOR.h / 2 + 310, 250]]) {
        x.strokeStyle = 'rgba(255,240,240,0.65)'; x.lineWidth = 5; x.strokeRect(-DOOR.w / 2 + 40, py + 2, DOOR.w - 80, ph);
        x.strokeStyle = 'rgba(110,40,50,0.35)'; x.lineWidth = 4; x.strokeRect(-DOOR.w / 2 + 44, py + 6, DOOR.w - 88, ph - 8);
      }
      x.restore();
      // kick plate
      x.fillStyle = tilePattern(x, 'gold', seed + 2); x.fillRect(-DOOR.w / 2 + 10, DOOR.h / 2 - 50, DOOR.w - 20, 44);
      x.fillStyle = 'rgba(255,250,220,0.35)'; x.fillRect(-DOOR.w / 2 + 10, DOOR.h / 2 - 50, DOOR.w - 20, 6);
      // knob
      const [kx, ky] = DOOR.knob;
      x.fillStyle = tilePattern(x, 'gold', seed + 3); x.beginPath(); x.arc(kx, ky, 26, 0, TAU); x.fill();
      x.fillStyle = 'rgba(70,45,10,0.5)'; x.beginPath(); x.arc(kx + 5, ky + 6, 16, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'gold', seed + 4); x.beginPath(); x.arc(kx - 2, ky - 2, 16, 0, TAU); x.fill();
      x.fillStyle = 'rgba(255,250,225,0.7)'; x.beginPath(); x.arc(kx - 8, ky - 8, 5, 0, TAU); x.fill();
      // sign plate: a dress pictogram
      const [sx, sy, sr] = DOOR.sign;
      x.fillStyle = 'rgba(60,20,30,0.3)'; x.beginPath(); x.arc(sx + 3, sy + 5, sr, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'gold', seed + 5); x.beginPath(); x.arc(sx, sy, sr, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'white', seed + 6); x.beginPath(); x.arc(sx, sy, sr - 6, 0, TAU); x.fill();
      x.fillStyle = C.ink;
      x.beginPath(); x.arc(sx, sy - 25, 8, 0, TAU); x.fill();
      x.beginPath(); x.moveTo(sx - 8, sy - 14); x.lineTo(sx + 8, sy - 14); x.lineTo(sx + 21, sy + 16); x.lineTo(sx - 21, sy + 16); x.closePath(); x.fill();
      x.fillRect(sx - 8, sy + 16, 5, 16); x.fillRect(sx + 3, sy + 16, 5, 16);
      x.lineWidth = 4.5; x.strokeStyle = C.ink; x.lineCap = 'round';
      x.beginPath(); x.moveTo(sx - 9, sy - 11); x.lineTo(sx - 18, sy + 4); x.moveTo(sx + 9, sy - 11); x.lineTo(sx + 18, sy + 4); x.stroke();
      // a small coat hook near the top
      x.strokeStyle = tilePattern(x, 'gold', seed + 7); x.lineWidth = 7; x.beginPath(); x.moveTo(0, -DOOR.h / 2 + 34); x.lineTo(0, -DOOR.h / 2 + 50); x.quadraticCurveTo(0, -DOOR.h / 2 + 64, 12, -DOOR.h / 2 + 58); x.stroke();
    },
  });
}

// a price tag with a punched hole and a string loop running up from the hole (string end at local [sx, sy])
export function priceTag(text, { w = 200, h = 108, tile = 'hot', ink = C.white, font = '400 $px KBebas', size = 74, seed = 41, str = [-170, -90], vert = false } = {}) {
  const meta = { str };
  const hole = vert ? [0, -h / 2 + 26] : [-w / 2 + 26, 0];
  return piece({
    w: w + Math.abs(str[0]) * 2, h: h + Math.abs(str[1]) * 2, pad: 30, blur: 4, meta, paint: (x) => {
      const p = new Path2D();
      if (vert) { p.moveTo(-w / 2, -h / 2 + 36); p.lineTo(0, -h / 2); p.lineTo(w / 2, -h / 2 + 36); p.lineTo(w / 2, h / 2); p.lineTo(-w / 2, h / 2); p.closePath(); }
      else { p.moveTo(-w / 2 + 36, -h / 2); p.lineTo(w / 2, -h / 2); p.lineTo(w / 2, h / 2); p.lineTo(-w / 2 + 36, h / 2); p.lineTo(-w / 2, 0); p.closePath(); }
      p.moveTo(hole[0] + 9, hole[1]); p.arc(hole[0], hole[1], 9, 0, TAU);
      x.fillStyle = tilePattern(x, tile, seed); x.fill(p, 'evenodd');
      x.save(); x.clip(p, 'evenodd');
      halftone(x, [-w / 2, -h / 2, w / 2, h / 2], (px, py) => 0.04 + 0.16 * clamp((px + py) / (w + h) + 0.5), { step: 5, col: 'rgba(0,0,0,0.6)' });
      x.restore();
      x.strokeStyle = ink === C.white ? 'rgba(255,255,255,0.45)' : 'rgba(40,30,30,0.3)'; x.lineWidth = 2; x.setLineDash([4, 5]);
      if (vert) x.strokeRect(-w / 2 + 10, -h / 2 + 50, w - 20, h - 60); else x.strokeRect(-w / 2 + 44, -h / 2 + 10, w - 54, h - 20);
      x.setLineDash([]);
      const s = fit(x, text, font, size, vert ? w - 34 : w - 70);
      printText(x, text, vert ? 0 : 18, vert ? 22 : 4, font.replace('$', s), ink, { base: 'middle' });
      // string
      x.strokeStyle = '#efe6d6'; x.lineWidth = 3; x.lineCap = 'round';
      x.beginPath(); x.moveTo(hole[0], hole[1] - 2); x.bezierCurveTo(hole[0] - 16, hole[1] - 30, str[0] + 30, str[1] + 40, str[0], str[1]); x.stroke();
      x.strokeStyle = 'rgba(120,100,80,0.5)'; x.lineWidth = 1; x.stroke();
    },
  });
}

// ------------------------------------------------------------------ the fax years
export const FAX = { slot: [-30, -150] };
export function faxMachine(seed = 61) {
  return piece({
    w: 540, h: 360, pad: 36, blur: 7, paint: (x) => {
      const body = new Path2D(); body.moveTo(-250, -60); body.lineTo(-210, -140); body.lineTo(220, -140); body.lineTo(260, -40); body.lineTo(260, 150); body.lineTo(-250, 150); body.closePath();
      x.fillStyle = tilePattern(x, 'card', seed); x.fill(body);
      x.save(); x.clip(body);
      halftone(x, [-260, -150, 270, 160], (px, py) => 0.08 + 0.3 * clamp((py + 140) / 300) + 0.12 * clamp((px + 250) / 520), { step: 6, col: '#7a6a5c' });
      x.fillStyle = 'rgba(60,45,35,0.18)'; x.fillRect(-260, 110, 530, 40);
      x.restore();
      // paper slot and tray
      x.fillStyle = '#2a2324'; x.fillRect(-180, -146, 300, 12);
      x.fillStyle = tilePattern(x, 'news', seed + 1); x.fillRect(-170, 150, 280, 14);
      // handset in its cradle
      const hs = new Path2D(); hs.moveTo(-235, -40); hs.bezierCurveTo(-250, -100, -200, -112, -190, -80); hs.lineTo(-170, 60); hs.bezierCurveTo(-160, 100, -215, 110, -224, 70); hs.closePath();
      x.fillStyle = 'rgba(30,20,20,0.3)'; x.save(); x.translate(6, 8); x.fill(hs); x.restore();
      x.fillStyle = tilePattern(x, 'black', seed + 2); x.fill(hs);
      x.save(); x.clip(hs); halftone(x, [-260, -120, -150, 120], (px) => 0.2 * clamp((px + 250) / 90), { step: 5, col: '#706060' }); x.restore();
      // coiled cord
      x.strokeStyle = '#2a2324'; x.lineWidth = 4;
      x.beginPath(); for (let i = 0; i <= 60; i++) { const u = i / 60, cx = -220 + u * 30 + Math.cos(u * 40) * 9, cy = 80 + u * 70 + Math.sin(u * 40) * 9; i ? x.lineTo(cx, cy) : x.moveTo(cx, cy); } x.stroke();
      // display window and keypad (no digits)
      x.fillStyle = '#4c5a44'; x.fillRect(60, -100, 160, 46);
      x.fillStyle = 'rgba(200,230,180,0.18)'; x.fillRect(64, -96, 152, 14);
      for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) {
        x.fillStyle = 'rgba(40,30,25,0.35)'; x.beginPath(); x.roundRect(72 + c * 50 + 2, -30 + r * 40 + 3, 38, 28, 6); x.fill();
        x.fillStyle = tilePattern(x, 'white', seed + 3 + r * 3 + c); x.beginPath(); x.roundRect(72 + c * 50, -30 + r * 40, 38, 28, 6); x.fill();
      }
      x.fillStyle = tilePattern(x, 'hot', seed + 9); x.beginPath(); x.roundRect(-110, 40, 110, 40, 8); x.fill();
      x.fillStyle = '#2a2324'; for (let k = 0; k < 6; k++) x.fillRect(-120 + k * 30, -40, 18, 8);
    },
  });
}
export function faxSheet(seed = 71) {
  return sheet({
    w: 280, h: 360, tile: 'white', seed, torn: 'b', amp: 3, blur: 4, pad: 24, draw: (x) => {
      x.fillStyle = 'rgba(40,34,30,0.6)'; x.fillRect(-120, -160, 150, 10);
      textBars(x, -120, -130, 240, 8, { lh: 13, th: 4.5, seed: seed + 1, col: 'rgba(40,34,28,0.45)' });
      textBars(x, -120, 10, 240, 8, { lh: 13, th: 4.5, seed: seed + 2, col: 'rgba(40,34,28,0.45)' });
      x.strokeStyle = 'rgba(40,34,30,0.08)'; for (let y = -180; y < 180; y += 3) { x.beginPath(); x.moveTo(-140, y); x.lineTo(140, y); x.stroke(); }
    },
  });
}
export const DOORS = { xs: [-190, 0, 190], y: 10 };
export function doorsStrip(seed = 81) {
  return sheet({
    w: 640, h: 230, tile: 'board', seed, torn: 'lr', amp: 6, blur: 5, draw: (x) => {
      const cols = ['navy', 'hot', 'gold'];
      DOORS.xs.forEach((cx, k) => {
        x.fillStyle = tilePattern(x, k === 1 ? 'white' : 'card', seed + k); x.fillRect(cx - 78, -96, 156, 196);
        x.fillStyle = 'rgba(40,25,20,0.5)'; x.beginPath(); x.moveTo(cx - 90, -92); x.lineTo(cx, -128); x.lineTo(cx + 90, -92); x.closePath(); x.fill();
        x.fillStyle = tilePattern(x, cols[k], seed + 5 + k); x.fillRect(cx - 32, -40, 64, 140);
        x.strokeStyle = 'rgba(255,255,255,0.35)'; x.lineWidth = 2; x.strokeRect(cx - 24, -32, 48, 56); x.strokeRect(cx - 24, 32, 48, 56);
        x.fillStyle = tilePattern(x, 'gold', seed + 9); x.beginPath(); x.arc(cx + 20, 34, 5, 0, TAU); x.fill();
        x.fillStyle = 'rgba(30,20,15,0.55)'; x.fillRect(cx - 56, -30, 18, 30); x.fillRect(cx + 38, -30, 18, 30);
        x.fillStyle = tilePattern(x, 'news', seed + 12 + k); x.fillRect(cx - 44, 100, 88, 10);
      });
    },
  });
}
export function figurePiece(kind, seed) {
  return piece({ w: 340, h: 520, pad: 30, blur: 5, paint: (x) => { x.translate(0, 34); paintFigure(x, kind, { seed }); } });
}

// ------------------------------------------------------------------ 1998: an idea and the savings
export function bulb(seed = 91) {
  return piece({
    w: 200, h: 300, pad: 30, blur: 5, paint: (x) => {
      const g = new Path2D(); g.moveTo(-36, 50); g.bezierCurveTo(-40, 10, -92, -10, -92, -64); g.arc(0, -64, 92, Math.PI, 0); g.bezierCurveTo(92, -10, 40, 10, 36, 50); g.closePath();
      x.fillStyle = tilePattern(x, 'white', seed); x.fill(g);
      x.save(); x.clip(g);
      halftone(x, [-100, -160, 100, 60], (px, py) => 0.04 + 0.22 * clamp((px + py + 100) / 260) ** 2, { step: 5.5, col: '#8a7a6c' });
      x.fillStyle = 'rgba(255,255,255,0.7)'; x.beginPath(); x.ellipse(-40, -96, 14, 34, 0.5, 0, TAU); x.fill();
      x.restore();
      x.strokeStyle = 'rgba(60,40,30,0.55)'; x.lineWidth = 3; x.stroke(g);
      x.strokeStyle = 'rgba(80,60,40,0.7)'; x.lineWidth = 3; x.beginPath(); x.moveTo(-14, 48); x.lineTo(-18, -40); x.lineTo(-6, -60); x.lineTo(6, -40); x.lineTo(18, -60); x.lineTo(14, 48); x.stroke();
      for (let k = 0; k < 4; k++) { x.fillStyle = tilePattern(x, 'gold', seed + k); x.beginPath(); x.roundRect(-40 + k * 2, 52 + k * 20, 80 - k * 4, 18, 8); x.fill(); x.fillStyle = 'rgba(60,40,10,0.35)'; x.fillRect(-38 + k * 2, 64 + k * 20, 76 - k * 4, 4); }
      x.fillStyle = '#2a2324'; x.beginPath(); x.arc(0, 136, 14, 0, Math.PI); x.fill();
    },
  });
}
export function envelope(seed = 101) {
  return piece({
    w: 460, h: 330, pad: 36, blur: 6, paint: (x) => {
      // banknotes peeking out (generic, no faces, no digits, no words)
      for (let k = 0; k < 3; k++) {
        x.save(); x.translate(-60 + k * 50, -90 - k * 14); x.rotate(-0.12 + k * 0.1);
        x.fillStyle = 'rgba(30,25,20,0.25)'; x.fillRect(-150 + 4, -70 + 5, 300, 140);
        x.fillStyle = k % 2 ? '#a9bba0' : '#9db095'; x.fillRect(-150, -70, 300, 140);
        x.strokeStyle = 'rgba(40,60,40,0.6)'; x.lineWidth = 3; x.strokeRect(-138, -58, 276, 116);
        x.lineWidth = 1.2; x.strokeRect(-130, -50, 260, 100);
        x.save(); x.beginPath(); x.ellipse(40, 0, 44, 40, 0, 0, TAU); x.clip(); halftone(x, [-10, -45, 90, 45], (px, py) => 0.12 + 0.2 * Math.sin(Math.hypot(px - 40, py) * 0.35) ** 2, { step: 3.6, col: '#2f4a33' }); x.restore();
        x.save(); x.beginPath(); x.rect(-120, -40, 80, 80); x.clip(); halftone(x, [-120, -40, -40, 40], (px, py) => 0.1 + 0.2 * Math.sin((px + py) * 0.2) ** 2, { step: 4, col: '#2f4a33' }); x.restore();
        x.restore();
      }
      const e = new Path2D(); e.rect(-220, -60, 440, 220);
      x.fillStyle = tilePattern(x, 'kraft', seed); x.fill(e);
      x.save(); x.clip(e);
      halftone(x, [-220, -60, 220, 160], (px, py) => 0.06 + 0.2 * clamp((px + 220) / 440), { step: 6, col: '#5a3a1c' });
      x.strokeStyle = 'rgba(70,45,20,0.4)'; x.lineWidth = 3; x.beginPath(); x.moveTo(-220, 160); x.lineTo(0, 40); x.lineTo(220, 160); x.stroke();
      x.restore();
      x.fillStyle = 'rgba(60,35,15,0.3)'; x.fillRect(-220, -60, 440, 8);
    },
  });
}
// glow behind the bulb (drawn live, screen blended)
export function drawGlow(x, a) {
  if (a <= 0) return;
  const g = x.createRadialGradient(0, -60, 10, 0, -60, 300);
  g.addColorStop(0, `rgba(255,236,150,${0.85 * a})`); g.addColorStop(0.35, `rgba(255,214,120,${0.35 * a})`); g.addColorStop(1, 'rgba(255,200,120,0)');
  x.save(); x.globalCompositeOperation = 'screen'; x.fillStyle = g; x.fillRect(-320, -380, 640, 640); x.restore();
}

// ------------------------------------------------------------------ the prototype: pantyhose laid flat, scissors
export const HOSE = { cut: 300, w: 380, h: 900 };
function hoseLeg(s) { // s = -1 left, 1 right; leg plus foot, local units
  const p = new Path2D(), f = (xx) => xx * s;
  p.moveTo(f(4), -150); p.bezierCurveTo(f(60), -150, f(140), -170, f(152), -230);
  p.bezierCurveTo(f(158), -80, f(120), 120, f(98), HOSE.cut);
  p.bezierCurveTo(f(108), 350, f(140), 380, f(160), 404); p.bezierCurveTo(f(176), 428, f(150), 446, f(116), 438);
  p.bezierCurveTo(f(80), 430, f(56), 400, f(44), HOSE.cut);
  p.bezierCurveTo(f(36), 160, f(22), -40, f(4), -110); p.closePath();
  return p;
}
function paintHose(x, region) {
  const top = new Path2D(); top.moveTo(-150, -420); top.lineTo(150, -420); top.bezierCurveTo(156, -340, 150, -260, 152, -200); top.lineTo(150, -150); top.lineTo(-150, -150); top.lineTo(-152, -200); top.bezierCurveTo(-150, -260, -156, -340, -150, -420); top.closePath();
  const all = new Path2D(); all.addPath(top); all.addPath(hoseLeg(-1)); all.addPath(hoseLeg(1));
  x.save();
  if (region === 'upper') { const c = new Path2D(); c.rect(-300, -500, 600, 500 + HOSE.cut); x.clip(c); }
  if (region === 'footL') { const c = new Path2D(); c.rect(-300, HOSE.cut, 300, 300); x.clip(c); }
  if (region === 'footR') { const c = new Path2D(); c.rect(0, HOSE.cut, 300, 300); x.clip(c); }
  x.clip(all, 'nonzero');
  x.globalAlpha = 0.9; x.fillStyle = tilePattern(x, 'sheer', 211); x.fillRect(-300, -500, 600, 1000); x.globalAlpha = 1;
  // tubular shading along each leg, denser control top panel
  halftone(x, [-180, -440, 180, 460], (px, py) => {
    const legC = py > -170 ? Math.sign(px || 1) * (70 - 30 * clamp((py + 170) / 470)) : 0;
    const hw = py > -170 ? 80 - 34 * clamp((py + 170) / 470) : 150;
    const d = clamp(Math.abs(px - legC) / hw);
    return 0.1 + 0.42 * d ** 2.2;
  }, { step: 5, col: C.sheerDeep });
  x.fillStyle = 'rgba(120,60,45,0.30)'; x.fillRect(-160, -420, 320, 225);
  halftone(x, [-160, -420, 160, -200], (px) => 0.18 + 0.2 * clamp(Math.abs(px) / 150), { step: 4.2, col: '#7a3e2c' });
  x.fillStyle = 'rgba(90,40,30,0.55)'; x.fillRect(-160, -420, 320, 28);
  x.strokeStyle = 'rgba(255,230,210,0.35)'; x.lineWidth = 1.4; for (let k = -414; k < -394; k += 5) { x.beginPath(); x.moveTo(-150, k); x.lineTo(150, k); x.stroke(); }
  // knit sheen
  x.strokeStyle = 'rgba(255,235,220,0.22)'; x.lineWidth = 6;
  for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 50, -140); x.bezierCurveTo(s * 64, 0, s * 66, 160, s * 72, 290); x.stroke(); }
  // toes reinforced
  x.fillStyle = 'rgba(110,55,40,0.3)'; for (const s of [-1, 1]) { x.beginPath(); x.ellipse(s * 140, 418, 34, 26, s * 0.6, 0, TAU); x.fill(); }
  x.restore();
  x.save(); x.strokeStyle = 'rgba(90,45,30,0.4)'; x.lineWidth = 2;
  if (region === 'upper') { const c = new Path2D(); c.rect(-300, -500, 600, 500 + HOSE.cut); x.clip(c); }
  else { const c = new Path2D(); c.rect(region === 'footL' ? -300 : 0, HOSE.cut, 300, 300); x.clip(c); }
  x.stroke(top); x.stroke(hoseLeg(-1)); x.stroke(hoseLeg(1)); x.restore();
}
export function hosePiece(region) {
  return piece({ w: HOSE.w, h: HOSE.h, pad: 40, blur: 5, paint: (x) => paintHose(x, region) });
}
// one scissor blade with its handle loop, pivot at 0,0, blade along +x; mirror flips it for the other half
export function blade(mirror) {
  return piece({
    w: 720, h: 200, pad: 30, blur: 4, paint: (x) => {
      if (mirror) x.scale(1, -1);
      const b = new Path2D(); b.moveTo(-10, -12); b.bezierCurveTo(120, -22, 260, -12, 330, 0); b.bezierCurveTo(250, 6, 120, 10, -10, 12); b.closePath();
      const g = x.createLinearGradient(0, -20, 0, 14); g.addColorStop(0, '#f4f2ee'); g.addColorStop(0.45, '#a9a6a2'); g.addColorStop(0.55, '#d8d5d0'); g.addColorStop(1, '#6e6a66');
      x.fillStyle = g; x.fill(b); x.strokeStyle = 'rgba(40,36,34,0.6)'; x.lineWidth = 1.6; x.stroke(b);
      const h = new Path2D(); h.moveTo(-10, -10); h.bezierCurveTo(-60, -6, -80, 6, -100, 20); h.ellipse(-150, 40, 62, 44, 0.25, -0.6, TAU - 0.6); h.closePath();
      h.moveTo(-112, 40); h.ellipse(-150, 40, 40, 26, 0.25, 0, TAU);
      x.fillStyle = tilePattern(x, 'gold', mirror ? 233 : 231); x.fill(h, 'evenodd');
      x.save(); x.clip(h, 'evenodd'); halftone(x, [-220, -20, 0, 100], (px, py) => 0.08 + 0.3 * clamp((py + 10) / 100), { step: 4.5, col: '#6a4a10' }); x.restore();
      x.strokeStyle = 'rgba(70,45,10,0.6)'; x.lineWidth = 2; x.stroke(h);
      x.fillStyle = '#5a5654'; x.beginPath(); x.arc(0, 0, 10, 0, TAU); x.fill(); x.fillStyle = '#dcd8d2'; x.beginPath(); x.arc(-2, -2, 4, 0, TAU); x.fill();
    },
  });
}
export function hangTag(text, seed = 241) {
  return priceTag(text, { w: 300, h: 104, tile: 'white', ink: C.ink, font: '400 $px KType', size: 50, seed, str: [-200, -70] });
}

// ------------------------------------------------------------------ the meeting: department store, datebook
export function storeFacade(seed = 251) {
  const meta = { sign: [0, -150] };
  return piece({
    w: 660, h: 470, pad: 36, blur: 7, meta, paint: (x) => {
      const W = 640, H = 450;
      x.fillStyle = tilePattern(x, 'card', seed); x.fillRect(-W / 2, -H / 2 + 20, W, H - 20);
      x.save(); x.beginPath(); x.rect(-W / 2, -H / 2 + 20, W, H - 20); x.clip();
      x.strokeStyle = 'rgba(120,100,80,0.25)'; x.lineWidth = 1.5; for (let y = -H / 2 + 60; y < H / 2; y += 30) { x.beginPath(); x.moveTo(-W / 2, y); x.lineTo(W / 2, y); x.stroke(); }
      halftone(x, [-W / 2, -H / 2, W / 2, H / 2], (px) => 0.05 + 0.2 * clamp((px + W / 2) / W) ** 2, { step: 6.5, col: '#8a7462' });
      x.restore();
      x.fillStyle = C.ink; x.fillRect(-W / 2 - 14, -H / 2, W + 28, 26); x.fillRect(-W / 2 - 8, -H / 2 + 26, W + 16, 8);
      // sign band, left blank for the name clipping
      x.fillStyle = tilePattern(x, 'black', seed + 1); x.fillRect(-250, -184, 500, 70);
      x.strokeStyle = tilePattern(x, 'gold', seed + 2); x.lineWidth = 4; x.strokeRect(-244, -178, 488, 58);
      // arched windows with dresses on stands, warm light
      const xs = [-200, 0, 200];
      xs.forEach((cx, k) => {
        const win = new Path2D(); win.moveTo(cx - 70, 200); win.lineTo(cx - 70, -20); win.arc(cx, -20, 70, Math.PI, 0); win.lineTo(cx + 70, 200); win.closePath();
        x.fillStyle = tilePattern(x, 'gold', seed + 3 + k); x.fill(win);
        x.save(); x.clip(win);
        const g = x.createRadialGradient(cx, 40, 10, cx, 40, 160); g.addColorStop(0, 'rgba(255,240,200,0.6)'); g.addColorStop(1, 'rgba(90,50,20,0.5)'); x.fillStyle = g; x.fillRect(cx - 80, -100, 160, 310);
        const dress = new Path2D(); dress.moveTo(cx - 16, -24); dress.lineTo(cx + 16, -24); dress.lineTo(cx + 22, 30); dress.lineTo(cx + 50, 150); dress.lineTo(cx - 50, 150); dress.lineTo(cx - 22, 30); dress.closePath();
        x.fillStyle = tilePattern(x, ['hot', 'black', 'blush'][k], seed + 8 + k); x.fill(dress);
        x.fillStyle = '#2a2324'; x.fillRect(cx - 3, 150, 6, 40); x.fillRect(cx - 24, 186, 48, 6); x.beginPath(); x.arc(cx, -36, 10, 0, TAU); x.fill();
        x.restore();
        x.strokeStyle = C.ink; x.lineWidth = 6; x.stroke(win);
        // striped awning over each window
        for (let s = 0; s < 6; s++) { x.fillStyle = s % 2 ? tilePattern(x, 'white', seed + 20) : tilePattern(x, 'black', seed + 21); x.beginPath(); x.moveTo(cx - 84 + s * 28, -96); x.lineTo(cx - 56 + s * 28, -96); x.lineTo(cx - 54 + s * 28, -70); x.arc(cx - 69 + s * 28, -70, 15, 0, Math.PI); x.closePath(); x.fill(); }
      });
      // columns
      for (const cx of [-300, -100, 100, 300]) { x.fillStyle = tilePattern(x, 'white', seed + 30 + cx); x.fillRect(cx - 14, -100, 28, 310); x.fillStyle = 'rgba(80,60,40,0.25)'; x.fillRect(cx + 6, -100, 8, 310); x.fillStyle = C.ink; x.fillRect(cx - 18, -104, 36, 8); }
      x.fillStyle = tilePattern(x, 'black', seed + 40); x.fillRect(-W / 2 - 10, 206, W + 20, 20);
    },
  });
}
export function datebook(seed = 261) {
  return sheet({
    w: 300, h: 260, tile: 'white', seed, torn: 'l', amp: 3, blur: 4, pad: 24, draw: (x) => {
      x.fillStyle = tilePattern(x, 'hot', seed); x.fillRect(-150, -130, 300, 34);
      x.strokeStyle = 'rgba(70,90,130,0.35)'; x.lineWidth = 1.5;
      for (let y = -70; y < 130; y += 30) { x.beginPath(); x.moveTo(-150, y); x.lineTo(150, y); x.stroke(); }
      x.strokeStyle = 'rgba(200,40,60,0.4)'; x.beginPath(); x.moveTo(-96, -96); x.lineTo(-96, 130); x.stroke();
      x.fillStyle = 'rgba(40,34,30,0.5)'; for (let k = 0; k < 6; k++) x.fillRect(-136, -82 + k * 30, 28, 6);
      x.fillStyle = 'rgba(255,255,255,0.8)'; for (let k = 0; k < 5; k++) { x.beginPath(); x.arc(-120 + k * 60, -113, 6, 0, TAU); x.fill(); }
    },
  });
}

// ------------------------------------------------------------------ before and after: one dress on a hanger
export function dressHanger(smooth, seed = 271) {
  return piece({
    w: 300, h: 520, pad: 36, blur: 6, paint: (x) => {
      // hanger: wire hook and a wooden bar
      x.strokeStyle = '#8d8a86'; x.lineWidth = 5; x.lineCap = 'round';
      x.beginPath(); x.moveTo(0, -200); x.lineTo(0, -228); x.arc(-14, -228, 14, 0, -Math.PI * 1.15, true); x.stroke();
      const bar = new Path2D(); bar.moveTo(-130, -150); bar.quadraticCurveTo(0, -214, 130, -150); bar.lineTo(126, -138); bar.quadraticCurveTo(0, -196, -126, -138); bar.closePath();
      x.fillStyle = tilePattern(x, 'kraft', seed); x.fill(bar);
      x.strokeStyle = 'rgba(70,40,20,0.5)'; x.lineWidth = 1.5; x.stroke(bar);
      // the dress: a sheath with straps
      const d = new Path2D();
      d.moveTo(-58, -170); d.lineTo(-40, -170); d.quadraticCurveTo(0, -128, 40, -170); d.lineTo(58, -170);
      d.bezierCurveTo(78, -120, 70, -80, 66, -44);
      if (smooth) { d.bezierCurveTo(96, 20, 100, 120, 92, 240); }
      else { d.bezierCurveTo(88, -20, 104, 0, 96, 30); d.bezierCurveTo(110, 60, 92, 80, 104, 110); d.bezierCurveTo(108, 160, 92, 200, 98, 240); }
      d.lineTo(-98, 240);
      if (smooth) { d.bezierCurveTo(-100, 120, -96, 20, -66, -44); }
      else { d.bezierCurveTo(-92, 200, -108, 160, -104, 110); d.bezierCurveTo(-92, 80, -110, 60, -96, 30); d.bezierCurveTo(-104, 0, -88, -20, -66, -44); }
      d.bezierCurveTo(-70, -80, -78, -120, -58, -170); d.closePath();
      x.fillStyle = tilePattern(x, 'black', seed + 1); x.fill(d);
      x.save(); x.clip(d);
      halftone(x, [-110, -180, 110, 250], (px, py) => 0.1 + 0.3 * clamp((-px + 60) / 160) ** 1.5, { step: 5.5, col: '#5a4a50' });
      if (smooth) {
        const g = x.createLinearGradient(-60, 0, 20, 0); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, 'rgba(255,230,240,0.28)'); g.addColorStop(1, 'rgba(255,255,255,0)');
        x.fillStyle = g; x.fillRect(-110, -180, 220, 430);
      } else { // lines showing through the fabric
        x.strokeStyle = 'rgba(200,170,175,0.5)'; x.lineWidth = 3;
        for (const yy of [16, 60, 104]) { x.beginPath(); x.moveTo(-100, yy + 10); x.bezierCurveTo(-40, yy - 14, 40, yy + 24, 100, yy); x.stroke(); }
      }
      x.restore();
      x.strokeStyle = 'rgba(255,255,255,0.18)'; x.lineWidth = 2; x.stroke(d);
      x.fillStyle = tilePattern(x, 'hot', seed + 2); x.fillRect(-66, -48, 132, 12); // a thin red belt
    },
  });
}

// ------------------------------------------------------------------ the store and the magazine
export const SHELF = { gap: [140, 120] };
export function shelfUnit(seed = 281) {
  return piece({
    w: 680, h: 540, pad: 36, blur: 7, paint: (x) => {
      x.fillStyle = tilePattern(x, 'board', seed); x.fillRect(-340, -270, 680, 540);
      x.fillStyle = 'rgba(30,15,5,0.35)'; x.fillRect(-310, -240, 620, 480);
      x.fillStyle = tilePattern(x, 'blush', seed + 1); x.fillRect(-300, -232, 600, 464);
      x.save(); x.beginPath(); x.rect(-300, -232, 600, 464); x.clip(); halftone(x, [-300, -232, 300, 232], (px, py) => 0.08 + 0.3 * clamp((py + 232) / 464) ** 2, { step: 6, col: '#8e4052' }); x.restore();
      const r = rng(seed);
      const shelves = [-20, 220];
      for (const sy of shelves) {
        let cx = -290;
        while (cx < 280) {
          if (sy === 220 && cx > 30 && cx < 290) { cx = 300; continue; }
          const bw = 70 + r() * 60, bh = 120 + r() * 70;
          if (cx + bw > 290) break;
          x.fillStyle = 'rgba(40,20,20,0.3)'; x.fillRect(cx + 5, sy - bh + 4, bw, bh);
          x.fillStyle = tilePattern(x, ['news', 'card', 'tissue', 'white'][Math.floor(r() * 4)], seed + cx); x.fillRect(cx, sy - bh, bw, bh);
          x.fillStyle = 'rgba(60,50,45,0.35)'; x.fillRect(cx + 10, sy - bh + 20, bw - 20, 8); x.fillRect(cx + 10, sy - bh + 34, (bw - 20) * 0.6, 5);
          halftone(x, [cx, sy - bh, cx + bw, sy], (px) => 0.05 + 0.18 * clamp((px - cx) / bw), { step: 5, col: '#6a5a50' });
          cx += bw + 8;
        }
        x.fillStyle = tilePattern(x, 'card', seed + sy); x.fillRect(-310, sy, 620, 18);
        x.fillStyle = 'rgba(30,15,5,0.4)'; x.fillRect(-310, sy + 18, 620, 6);
        for (let k = 0; k < 5; k++) { x.fillStyle = tilePattern(x, 'white', seed + k + sy); x.fillRect(-280 + k * 120, sy + 3, 40, 12); }
      }
    },
  });
}
export function productBox(seed = 291) {
  return piece({
    w: 110, h: 160, pad: 20, blur: 3.5, paint: (x) => {
      x.fillStyle = tilePattern(x, 'hot', seed); x.fillRect(-55, -80, 110, 160);
      x.fillStyle = 'rgba(255,255,255,0.15)'; x.fillRect(-55, -80, 14, 160);
      x.fillStyle = 'rgba(80,0,10,0.3)'; x.fillRect(41, -80, 14, 160);
      x.save(); x.beginPath(); x.ellipse(0, 4, 36, 44, 0, 0, TAU); x.clip();
      x.fillStyle = tilePattern(x, 'sheer', seed + 1); x.fillRect(-40, -44, 80, 96);
      x.strokeStyle = 'rgba(120,60,45,0.5)'; x.lineWidth = 3; for (let k = -40; k < 60; k += 12) { x.beginPath(); x.moveTo(-40, k); x.quadraticCurveTo(0, k + 8, 40, k); x.stroke(); }
      x.restore();
      x.strokeStyle = tilePattern(x, 'white', seed + 2); x.lineWidth = 4; x.beginPath(); x.ellipse(0, 4, 36, 44, 0, 0, TAU); x.stroke();
      x.fillStyle = tilePattern(x, 'white', seed + 3); x.fillRect(-38, -70, 76, 14); x.fillRect(-30, 58, 60, 8);
    },
  });
}
export function magCover(seed = 301) {
  return sheet({
    w: 470, h: 620, tile: 'rose', seed, torn: '', blur: 8, draw: (x) => {
      const g = x.createLinearGradient(0, -310, 0, 310); g.addColorStop(0, 'rgba(255,255,255,0.25)'); g.addColorStop(1, 'rgba(160,40,70,0.35)'); x.fillStyle = g; x.fillRect(-235, -310, 470, 620);
      halftone(x, [-235, -310, 235, 310], (px, py) => 0.05 + 0.18 * clamp((py + 100) / 400), { step: 7, col: '#b0405e' });
      // masthead band, left wordless (thick bars read as a title from afar)
      x.fillStyle = C.ink; x.fillRect(-205, -290, 410, 92);
      x.fillStyle = 'rgba(248,243,234,0.85)'; [[-185, 70], [-100, 60], [-25, 90], [80, 50], [145, 40]].forEach(([bx, bw]) => x.fillRect(bx, -272, bw, 56));
      // cover star: a generic woman in a black blazer
      x.save(); x.translate(40, 140); x.scale(0.95, 0.95); paintFigure(x, 'cover', { seed: seed + 5 }); x.restore();
      textBars(x, -205, -160, 150, 3, { lh: 22, th: 10, seed: seed + 6, col: 'rgba(28,23,24,0.75)', ragged: false });
      textBars(x, -205, -60, 120, 4, { lh: 16, th: 7, seed: seed + 7, col: 'rgba(255,255,255,0.8)' });
      x.fillStyle = C.hot; x.fillRect(-205, 200, 150, 40);
      gloss(x, 470, 620, 0.3);
    },
  });
}
export function wordClip(text, { font = '900 $px KPlay', size = 120, w = 360, h = 150, seed = 61, tile = 'white', col = C.ink, torn = 'trbl' } = {}) {
  return sheet({
    w, h, tile, seed, torn, amp: 4.5, draw: (x) => {
      const s = fit(x, text, font, size, w - 50);
      printText(x, text, 0, 0, font.replace('$', s), col, { base: 'middle' });
      inkWear(x, [-w / 2, -h / 2, w / 2, h / 2], seed, 0.12);
    },
  });
}
// a printed strip with one or two lines; meta.ranges[sub] = [x0, x1, y] for annotations
export function textStrip(lines, w, seed, { font = '400 $px KType', size = 50, lh = 62, tile = 'white', subs = [], h } = {}) {
  const meta = { ranges: {} };
  const H = h || (lines.length * lh + 36);
  return sheet({
    w, h: H, tile, seed, torn: 'lr', amp: 3, blur: 4, meta, draw: (x) => {
      let s = size;
      for (const l of lines) s = Math.min(s, fit(x, l, font, size, w - 50));
      x.font = font.replace('$', s);
      lines.forEach((l, i) => {
        const y = (i - (lines.length - 1) / 2) * lh + 4;
        const tw = x.measureText(l).width, x0 = -tw / 2;
        for (const sub of subs) { const k = l.indexOf(sub); if (k >= 0 && !meta.ranges[sub]) { const a = x0 + x.measureText(l.slice(0, k)).width; meta.ranges[sub] = [a, a + x.measureText(sub).width, y]; } }
        printText(x, l, 0, y, font.replace('$', s), C.ink, { base: 'middle' });
      });
      meta.size = s;
    },
  });
}

// ------------------------------------------------------------------ the Busier beat
export function nightSheet() {
  return sheet({
    w: 960, h: 640, tile: 'navy', seed: 171, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      const r = rng(172); x.fillStyle = 'rgba(240,230,215,0.12)';
      for (let i = 0; i < 260; i++) { x.beginPath(); x.arc(-480 + r() * 960, -320 + r() * 640, 0.8 + r() * 1.6, 0, TAU); x.fill(); }
    },
  });
}
export function moon() {
  return piece({
    w: 160, h: 160, pad: 20, blur: 4, paint: (x) => {
      x.fillStyle = tilePattern(x, 'news', 181); x.beginPath(); x.arc(0, 0, 74, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.arc(0, 0, 74, 0, TAU); x.clip();
      halftone(x, [-80, -80, 80, 80], (px, py) => 0.05 + 0.32 * clamp((px + py) / 160 + 0.4) ** 2, { step: 5.5 });
      x.restore();
    },
  });
}
export function star(seed) {
  return piece({
    w: 40, h: 40, pad: 10, blur: 2, paint: (x) => {
      x.fillStyle = tilePattern(x, 'gold', seed);
      x.beginPath(); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU - Math.PI / 2, rr = k % 2 ? 6 : 19; k ? x.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : x.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); } x.closePath(); x.fill();
    },
  });
}
export function sun() {
  return piece({
    w: 200, h: 200, pad: 20, blur: 4, paint: (x) => {
      x.fillStyle = tilePattern(x, 'gold', 191);
      x.beginPath(); for (let k = 0; k < 24; k++) { const a = k / 24 * TAU, rr = k % 2 ? 70 : 98; k ? x.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : x.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); } x.closePath(); x.fill();
      x.fillStyle = tilePattern(x, 'yellow', 192); x.beginPath(); x.arc(0, 0, 60, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.arc(0, 0, 60, 0, TAU); x.clip(); halftone(x, [-60, -60, 60, 60], (px, py) => 0.08 + 0.3 * clamp((px + py) / 120 + 0.5), { step: 5, col: '#b8781a' }); x.restore();
    },
  });
}
export function miniShop(x, cx, cy, sc, seed) {
  x.save(); x.translate(cx, cy); x.scale(sc, sc);
  const wall = new Path2D(); wall.rect(-60, -70, 120, 120);
  x.fillStyle = tilePattern(x, 'rose', seed); x.fill(wall);
  x.fillStyle = tilePattern(x, 'gold', seed + 1); x.fillRect(-46, -20, 54, 46); x.fillStyle = '#2a2324'; x.fillRect(18, -20, 28, 70);
  for (let k = 0; k < 6; k++) { x.beginPath(); x.moveTo(-66 + k * 22, -62); x.lineTo(-44 + k * 22, -62); x.lineTo(-44 + k * 22, -36); x.arc(-55 + k * 22, -36, 11, 0, Math.PI); x.closePath(); x.fillStyle = k % 2 ? C.white : C.hot; x.fill(); }
  x.restore();
}
// a small boutique: rose walls, striped awning, lit window with a dress, a door
export function shopFront(seed = 201) {
  return piece({
    w: 560, h: 520, pad: 36, blur: 6, paint: (x) => {
      const walls = new Path2D(); walls.rect(-260, -200, 520, 440);
      x.fillStyle = tilePattern(x, 'rose', seed); x.fill(walls);
      x.save(); x.clip(walls);
      x.strokeStyle = 'rgba(140,60,70,0.22)'; x.lineWidth = 2;
      for (let k = -260; k < 260; k += 26) { x.beginPath(); x.moveTo(k, -200); x.lineTo(k, 240); x.stroke(); }
      halftone(x, [-260, -200, 260, 240], (px) => 0.1 + 0.26 * clamp((px + 260) / 520), { step: 7, col: '#a04a5a' });
      x.restore();
      x.fillStyle = C.ink; x.fillRect(-276, -226, 552, 30);
      x.fillStyle = tilePattern(x, 'black', seed + 1); x.fillRect(-220, -186, 440, 64);
      x.strokeStyle = tilePattern(x, 'gold', seed + 2); x.lineWidth = 3; x.strokeRect(-210, -178, 420, 48);
      for (let k = 0; k < 10; k++) {
        x.fillStyle = k % 2 ? tilePattern(x, 'white', seed + 2) : tilePattern(x, 'hot', seed + 3);
        x.beginPath(); x.moveTo(-250 + k * 50, -112); x.lineTo(-200 + k * 50, -112); x.lineTo(-196 + k * 50, -58); x.arc(-221 + k * 50, -58, 25, 0, Math.PI); x.closePath(); x.fill();
      }
      x.fillStyle = 'rgba(30,15,5,0.25)'; x.fillRect(-250, -112, 500, 6);
      const win = new Path2D(); win.rect(-226, -20, 250, 190);
      const door = new Path2D(); door.rect(64, -30, 140, 270);
      x.fillStyle = tilePattern(x, 'gold', seed + 4); x.fill(win);
      x.save(); x.clip(win);
      const g = x.createRadialGradient(-100, 70, 10, -100, 70, 170); g.addColorStop(0, 'rgba(255,245,215,0.55)'); g.addColorStop(1, 'rgba(110,60,25,0.45)'); x.fillStyle = g; x.fillRect(-226, -20, 250, 190);
      const dr = new Path2D(); dr.moveTo(-116, 10); dr.lineTo(-84, 10); dr.lineTo(-78, 60); dr.lineTo(-50, 160); dr.lineTo(-150, 160); dr.lineTo(-122, 60); dr.closePath();
      x.fillStyle = tilePattern(x, 'hot', seed + 6); x.fill(dr); x.fillStyle = '#2a2324'; x.beginPath(); x.arc(-100, -2, 11, 0, TAU); x.fill();
      x.restore();
      x.fillStyle = '#2a2324'; x.fill(door);
      x.strokeStyle = tilePattern(x, 'white', seed + 5); x.lineWidth = 10; x.stroke(win); x.stroke(door);
      x.fillStyle = 'rgba(255,255,255,0.08)'; x.beginPath(); x.moveTo(80, 220); x.lineTo(150, -20); x.lineTo(166, -20); x.lineTo(96, 220); x.fill();
      x.fillStyle = tilePattern(x, 'gold', seed + 7); x.beginPath(); x.arc(184, 110, 8, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'white', seed + 8); x.fillRect(-236, 170, 270, 16);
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
export function phoneScreen() {
  return piece({
    w: PHONE.sw, h: PHONE.sh, pad: 4, blur: 1, paint: (x) => {
      x.fillStyle = tilePattern(x, 'rose', 231); x.beginPath(); x.roundRect(-PHONE.sw / 2, -PHONE.sh / 2, PHONE.sw, PHONE.sh, 16); x.fill();
      x.save(); x.clip(); halftone(x, [-110, -190, 110, 190], (px, py) => 0.06 + 0.12 * clamp((py + 180) / 360), { step: 6, col: '#a04a5a' }); x.restore();
    },
  });
}
export function ticket() {
  return piece({
    w: 214, h: 96, pad: 18, blur: 3, paint: (x) => {
      const p = new Path2D(); p.rect(-107, -48, 214, 96);
      for (let k = -36; k <= 36; k += 18) { p.moveTo(-107 + 7, k); p.arc(-107, k, 7, 0, TAU); }
      x.fillStyle = tilePattern(x, 'white', 241); x.fill(p, 'evenodd');
      x.fillStyle = tilePattern(x, 'hot', 242); x.fillRect(-100, -48, 18, 96);
      x.setLineDash([5, 5]); x.strokeStyle = 'rgba(29,26,23,0.45)'; x.lineWidth = 2; x.beginPath(); x.moveTo(-76, -44); x.lineTo(-76, 44); x.stroke(); x.setLineDash([]);
      printText(x, 'Booked', 18, 4, '600 50px KOswald', C.ink, { base: 'middle' });
    },
  });
}
export function lockCard() {
  return sheet({ w: 620, h: 400, tile: 'white', seed: 251, torn: '', blur: 7, draw: (x) => { x.fillStyle = 'rgba(255,255,255,0.35)'; x.fillRect(-310, -200, 620, 400); } });
}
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
    w: 394, h: 74, tile: ours ? 'rose' : 'news', seed, torn: '', blur: 3, pad: 20, draw: (x) => {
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

// ------------------------------------------------------------------ Busier features (invented, wordless UI apart from the narrated labels)
function miniDress(x, cx, cy, sc, tile, seed) {
  x.save(); x.translate(cx, cy); x.scale(sc, sc);
  const d = new Path2D(); d.moveTo(-16, -40); d.lineTo(16, -40); d.lineTo(20, 0); d.lineTo(44, 70); d.lineTo(-44, 70); d.lineTo(-20, 0); d.closePath();
  x.fillStyle = tilePattern(x, tile, seed); x.fill(d);
  x.strokeStyle = '#8d8a86'; x.lineWidth = 3; x.beginPath(); x.moveTo(-30, -44); x.quadraticCurveTo(0, -62, 30, -44); x.moveTo(0, -54); x.lineTo(0, -66); x.stroke();
  x.restore();
}
export const WEB = { w: 640, h: 440, tiles: [[-205, -40], [0, -40], [205, -40]], rows: [70, 112, 154] };
export function webCard() { // browser frame with two section labels; photos and service rows are separate props
  return sheet({
    w: WEB.w, h: WEB.h, tile: 'white', seed: 611, torn: '', blur: 7, draw: (x) => {
      x.fillStyle = '#24211e'; x.fillRect(-320, -220, 640, 34);
      x.fillStyle = C.white; for (let k = 0; k < 3; k++) { x.beginPath(); x.arc(-296 + k * 22, -203, 6, 0, TAU); x.fill(); }
      x.fillStyle = 'rgba(255,255,255,0.18)'; x.beginPath(); x.roundRect(-200, -213, 300, 20, 10); x.fill();
      x.fillStyle = tilePattern(x, 'rose', 612); x.fillRect(-320, -186, 640, 50);
      miniShop(x, -270, -160, 0.32, 613);
      x.fillStyle = 'rgba(28,23,24,0.75)'; x.fillRect(-230, -168, 150, 12); x.fillRect(150, -166, 50, 8); x.fillRect(214, -166, 50, 8);
      printText(x, 'photos', -300, -112, '600 30px KOswald', C.ink, { align: 'left' });
      for (const [tx, ty] of WEB.tiles) { x.strokeStyle = 'rgba(40,34,28,0.25)'; x.setLineDash([6, 6]); x.lineWidth = 2; x.strokeRect(tx - 92, ty - 58, 184, 116); x.setLineDash([]); }
      printText(x, 'services', -300, 44, '600 30px KOswald', C.ink, { align: 'left' });
      x.fillStyle = 'rgba(40,34,28,0.12)'; for (const ry of WEB.rows) x.fillRect(-300, ry - 16, 600, 32);
    },
  });
}
export function photoTile(k, seed) {
  return piece({
    w: 184, h: 116, pad: 14, blur: 3, paint: (x) => {
      x.save(); x.beginPath(); x.rect(-92, -58, 184, 116); x.clip();
      x.fillStyle = tilePattern(x, ['gold', 'rose', 'blush'][k], seed); x.fillRect(-92, -58, 184, 116);
      halftone(x, [-92, -58, 92, 58], (px, py) => 0.08 + 0.28 * clamp((py + 58) / 116), { step: 5, col: '#7a3a44' });
      miniDress(x, -6, 0, 0.9, ['hot', 'black', 'white'][k], seed + 1);
      if (k === 1) miniDress(x, 56, 6, 0.7, 'hot', seed + 2);
      x.restore();
      x.strokeStyle = C.white; x.lineWidth = 6; x.strokeRect(-92, -58, 184, 116);
    },
  });
}
export function serviceRow(seed) {
  return piece({
    w: 600, h: 32, pad: 10, blur: 2, paint: (x) => {
      x.fillStyle = tilePattern(x, 'card', seed); x.fillRect(-300, -16, 600, 32);
      x.fillStyle = tilePattern(x, 'hot', seed + 1); x.beginPath(); x.moveTo(-290, 0); x.lineTo(-278, -10); x.lineTo(-254, -10); x.lineTo(-254, 10); x.lineTo(-278, 10); x.closePath(); x.fill();
      textBars(x, -238, -5, 260 + rng(seed)() * 80, 1, { th: 9, lh: 12, seed, col: 'rgba(28,23,24,0.7)', ragged: false });
      x.fillStyle = 'rgba(28,23,24,0.35)'; x.fillRect(200, -4, 80, 8);
    },
  });
}
export const PROF = { w: 600, h: 360, bar: [-130, 136, 380] };
export function profileCard() {
  return sheet({
    w: PROF.w, h: PROF.h, tile: 'white', seed: 621, torn: '', blur: 7, draw: (x) => {
      printText(x, 'Google profile', -270, -134, '600 40px KOswald', C.ink, { align: 'left' });
      x.fillStyle = C.ink; x.fillRect(-270, -116, 540, 2.5);
      x.save(); x.beginPath(); x.rect(-270, -98, 200, 150); x.clip();
      x.fillStyle = tilePattern(x, 'news', 622); x.fillRect(-270, -98, 200, 150);
      halftone(x, [-270, -98, -70, 52], (px, py) => 0.08 + 0.25 * clamp((py + 98) / 150), { step: 5 });
      miniShop(x, -170, -14, 0.95, 623);
      x.restore();
      // map tile with a pin
      x.save(); x.beginPath(); x.rect(-50, -98, 320, 70); x.clip();
      x.fillStyle = tilePattern(x, 'tissue', 624); x.fillRect(-50, -98, 320, 70);
      x.strokeStyle = 'rgba(255,255,255,0.9)'; x.lineWidth = 8; x.beginPath(); x.moveTo(-50, -40); x.lineTo(270, -80); x.moveTo(90, -98); x.lineTo(120, -28); x.stroke();
      x.restore();
      x.fillStyle = C.hot; x.beginPath(); x.arc(110, -70, 12, Math.PI, 0); x.lineTo(110, -50); x.closePath(); x.fill();
      textBars(x, -50, -12, 300, 4, { lh: 18, th: 8, seed: 625, col: 'rgba(28,23,24,0.5)', ragged: false });
      x.fillStyle = 'rgba(40,34,28,0.12)'; x.beginPath(); x.roundRect(-270, 120, 380, 32, 16); x.fill();
    },
  });
}
export function reviewScreen() {
  return piece({
    w: PHONE.sw, h: PHONE.sh, pad: 4, blur: 1, paint: (x) => {
      x.fillStyle = tilePattern(x, 'rose', 631); x.beginPath(); x.roundRect(-PHONE.sw / 2, -PHONE.sh / 2, PHONE.sw, PHONE.sh, 16); x.fill();
      printText(x, 'review requests', 0, -138, '600 26px KOswald', C.ink);
      for (let k = 0; k < 3; k++) {
        const y = -96 + k * 92;
        x.fillStyle = tilePattern(x, 'white', 632 + k); x.beginPath(); x.roundRect(-88, y, 176, 76, 12); x.fill();
        heart(x, -60, y + 38, 13);
        textBars(x, -36, y + 22, 110, 2, { lh: 16, th: 7, seed: 640 + k, col: 'rgba(28,23,24,0.5)', ragged: false });
      }
      x.fillStyle = tilePattern(x, 'hot', 650); x.beginPath(); x.roundRect(-70, 150, 140, 22, 11); x.fill();
    },
  });
}
export function heart(x, cx, cy, r, col = C.hot) {
  x.fillStyle = col; x.beginPath();
  x.moveTo(cx, cy + r); x.bezierCurveTo(cx - r * 1.6, cy - r * 0.2, cx - r * 0.7, cy - r * 1.3, cx, cy - r * 0.45);
  x.bezierCurveTo(cx + r * 0.7, cy - r * 1.3, cx + r * 1.6, cy - r * 0.2, cx, cy + r); x.fill();
}
export function requestCard(seed) { // a little review request flying to a customer: an envelope with a heart
  return piece({
    w: 130, h: 90, pad: 14, blur: 3, paint: (x) => {
      x.fillStyle = tilePattern(x, 'white', seed); x.fillRect(-65, -45, 130, 90);
      x.strokeStyle = 'rgba(40,30,30,0.35)'; x.lineWidth = 2.5; x.beginPath(); x.moveTo(-65, -45); x.lineTo(0, 8); x.lineTo(65, -45); x.stroke();
      heart(x, 0, 18, 15);
    },
  });
}
export function bubble(seed) { // a speech bubble with a heart and wordless lines
  return piece({
    w: 240, h: 150, pad: 20, blur: 4, paint: (x) => {
      const b = new Path2D(); b.roundRect(-120, -75, 240, 120, 30); b.moveTo(-40, 44); b.lineTo(-64, 80); b.lineTo(-6, 44);
      x.fillStyle = tilePattern(x, 'white', seed); x.fill(b);
      x.strokeStyle = 'rgba(40,30,30,0.3)'; x.lineWidth = 2; x.stroke(b);
      heart(x, -74, -16, 22);
      textBars(x, -38, -38, 130, 3, { lh: 20, th: 9, seed: seed + 1, col: 'rgba(28,23,24,0.55)', ragged: false });
    },
  });
}
