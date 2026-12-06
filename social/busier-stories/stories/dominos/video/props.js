// Every paper prop of the collage, built once into sprites (local units, centred on 0,0).
import { rng, TAU, clamp } from './lib.js';
import { C, piece, sheet, tilePattern, halftone, paintBust, bustParts, textBars, tornRect, polyPath, fringe } from './paper.js';

const fit = (x, text, font, size, maxW) => {
  x.font = font.replace('$', size); const w = x.measureText(text).width;
  return w > maxW ? Math.floor(size * maxW / w) : size;
};

// light ink texture over printed type (worn newsprint)
function inkWear(x, bbox, seed, a = 0.22) {
  const r = rng(seed), [x0, y0, x1, y1] = bbox;
  x.save(); x.globalCompositeOperation = 'destination-out'; x.fillStyle = `rgba(0,0,0,${a})`;
  for (let i = 0; i < (x1 - x0) * (y1 - y0) / 90; i++) { x.beginPath(); x.arc(x0 + r() * (x1 - x0), y0 + r() * (y1 - y0), 0.4 + r() * 1.3, 0, TAU); x.fill(); }
  x.restore();
}
// printed type that only erodes itself (draw on a scratch layer then composite)
function printText(x, text, px, py, font, col, { align = 'center', wear = 0.25, seed = 1, base = 'alphabetic' } = {}) {
  x.save(); x.font = font; x.textAlign = align; x.textBaseline = base; x.fillStyle = col;
  x.fillText(text, px, py);
  x.restore();
}

// ------------------------------------------------------------------ hook
export function clippingHook() {
  const meta = {};
  return sheet({
    w: 700, h: 330, tile: 'news', seed: 21, torn: 'trbl', amp: 5, meta, draw: (x) => {
      x.fillStyle = C.ink; x.fillRect(-320, -142, 640, 3); x.fillRect(-320, -135, 640, 1.2);
      textBars(x, -320, -126, 200, 1, { th: 4, seed: 3, col: 'rgba(40,34,28,0.5)' });
      textBars(x, 140, -126, 180, 1, { th: 4, seed: 4, col: 'rgba(40,34,28,0.5)' });
      printText(x, 'its pizza tasted like', 0, -48, `700 50px KPlay`, C.ink);
      const s = fit(x, 'CARDBOARD', '900 $px KPlay', 128, 600);
      x.font = `900 ${s}px KPlay`; const tw = x.measureText('CARDBOARD').width;
      printText(x, 'CARDBOARD', 0, 78, `900 ${s}px KPlay`, C.ink);
      meta.word = { cx: 0, cy: 78 - s * 0.36, w: tw, h: s * 0.74 };
      x.fillStyle = C.ink; x.fillRect(-320, 104, 640, 1.5);
      textBars(x, -320, 118, 195, 2, { seed: 5 }); textBars(x, -100, 118, 195, 2, { seed: 6 }); textBars(x, 120, 118, 200, 2, { seed: 7 });
      inkWear(x, [-330, -150, 330, 150], 22);
    },
  });
}

// pizza slice, optionally bitten with corrugated cardboard showing in the bite
export function slice(bitten, seed = 31) {
  const S = new Path2D();
  S.moveTo(-225, -222); S.quadraticCurveTo(0, -322, 225, -222); S.quadraticCurveTo(130, 60, 8, 330);
  S.quadraticCurveTo(0, 340, -8, 330); S.quadraticCurveTo(-130, 60, -225, -222); S.closePath();
  // one bite out of the long edge: tooth scallops cut through, the top layer torn back to show corrugated cardboard
  const BX = 196, BY = 4, R0 = 80, cut = 15, band = 66;
  const rh = (a) => R0 + 9 * Math.abs(Math.sin(a * 4.5 + 0.6));
  const ph1 = seed * 0.37, ph2 = seed * 0.71;
  const re = (a) => rh(a) + cut + band + 7 * Math.sin(a * 7 + ph1) + 4 * Math.sin(a * 17 + ph2);
  const polar = (fn, n = 360) => { const p = new Path2D(); for (let i = 0; i <= n; i++) { const a = i / n * TAU, r = fn(a); i ? p.lineTo(BX + Math.cos(a) * r, BY + Math.sin(a) * r) : p.moveTo(BX + Math.cos(a) * r, BY + Math.sin(a) * r); } p.closePath(); return p; };
  const hole = polar(rh), edge = polar(re), sect = polar((a) => rh(a) + cut);
  const notIn = (inner) => { const p = new Path2D(); p.rect(-500, -500, 1000, 1000); p.addPath(inner); return p; };
  return piece({
    w: 470, h: 690, pad: 40, blur: 6, meta: { bite: [BX, BY, R0] }, paint: (x) => {
      const r = rng(seed);
      if (bitten) {
        x.save(); x.clip(S); x.clip(notIn(hole), 'evenodd');
        x.fillStyle = tilePattern(x, 'kraft', seed); x.fillRect(-300, -360, 600, 760);
        x.save(); x.rotate(-0.35);
        for (let k = -600; k < 600; k += 17) {
          const g = x.createLinearGradient(k, 0, k + 17, 0);
          g.addColorStop(0, 'rgba(70,42,16,0.5)'); g.addColorStop(0.45, 'rgba(255,226,178,0.32)'); g.addColorStop(0.6, 'rgba(255,226,178,0.2)'); g.addColorStop(1, 'rgba(70,42,16,0.5)');
          x.fillStyle = g; x.fillRect(k, -700, 17, 1400);
        }
        x.restore();
        // cut edge cross-section: liner, wave, liner
        x.save(); x.clip(sect);
        x.fillStyle = '#d4a86e'; x.fillRect(-300, -360, 600, 760);
        x.strokeStyle = '#5e3c1e'; x.lineWidth = 2.4;
        const ring = (off) => { x.beginPath(); for (let i = 0; i <= 720; i++) { const a = i / 720 * TAU, rr = rh(a) + off; i ? x.lineTo(BX + Math.cos(a) * rr, BY + Math.sin(a) * rr) : x.moveTo(BX + Math.cos(a) * rr, BY + Math.sin(a) * rr); } x.stroke(); };
        ring(2.2); ring(cut - 2.2);
        x.beginPath();
        let arcLen = 0, pa = 0;
        for (let i = 0; i <= 2400; i++) {
          const a = i / 2400 * TAU, rb = rh(a) + cut / 2;
          if (i) arcLen += rb * (a - pa); pa = a;
          const rr = rb + Math.sin(arcLen / 11 * Math.PI) * (cut / 2 - 3.2);
          i ? x.lineTo(BX + Math.cos(a) * rr, BY + Math.sin(a) * rr) : x.moveTo(BX + Math.cos(a) * rr, BY + Math.sin(a) * rr);
        }
        x.stroke();
        x.restore();
        x.restore();
      }
      // pizza top layer
      x.save(); x.clip(S); if (bitten) x.clip(notIn(edge), 'evenodd');
      x.fillStyle = tilePattern(x, 'cheese', seed); x.fillRect(-300, -360, 600, 760);
      halftone(x, [-240, -300, 240, 340], (px, py) => 0.08 + 0.32 * clamp((Math.abs(px) / (248 - (py + 230) * 0.38)) ** 3) + 0.06 * Math.sin(px * 0.05 + py * 0.04), { step: 7, col: '#d8761e', k: 0.7 });
      x.fillStyle = 'rgba(255,236,160,0.55)';
      for (let i = 0; i < 10; i++) { x.beginPath(); x.ellipse(-130 + r() * 260, -150 + r() * 360, 16 + r() * 22, 10 + r() * 12, r() * 3, 0, TAU); x.fill(); }
      const arc = new Path2D(); arc.moveTo(-262, -210); arc.quadraticCurveTo(0, -326, 262, -210);
      x.lineCap = 'round';
      x.strokeStyle = C.hot; x.lineWidth = 124; x.stroke(arc);
      x.strokeStyle = tilePattern(x, 'kraft', seed + 1); x.lineWidth = 106; x.stroke(arc);
      x.save();
      const crustClip = new Path2D(); crustClip.moveTo(-280, -420); crustClip.lineTo(280, -420); crustClip.lineTo(280, -200); crustClip.quadraticCurveTo(0, -305, -280, -200); crustClip.closePath();
      x.clip(crustClip);
      halftone(x, [-240, -340, 240, -170], (px, py) => 0.18 + 0.4 * clamp((py + 300) / 110) + 0.2 * Math.sin(px * 0.06), { step: 6.5, col: '#6d3f16' });
      x.restore();
      const pep = bitten ? [[-110, -110, 46], [40, -130, 42], [-40, 20, 42], [-40, 160, 34], [40, 240, 26]] : [[-100, -120, 46], [84, -112, 42], [-20, 4, 42], [-70, 120, 34], [60, 92, 30]];
      for (const [px, py, pr] of pep) {
        x.fillStyle = 'rgba(60,20,5,0.28)'; x.beginPath(); x.ellipse(px + 4, py + 6, pr + 2, pr + 1, 0, 0, TAU); x.fill();
        x.save(); x.beginPath(); x.arc(px, py, pr, 0, TAU); x.clip();
        x.fillStyle = tilePattern(x, 'hot', seed + px); x.fillRect(px - pr, py - pr, pr * 2, pr * 2);
        halftone(x, [px - pr, py - pr, px + pr, py + pr], (qx, qy) => 0.12 + 0.35 * clamp(((qx - px) + (qy - py)) / (pr * 2) + 0.5), { step: 5, col: '#8f2410' });
        x.fillStyle = 'rgba(255,220,190,0.6)';
        for (let i = 0; i < 4; i++) { x.beginPath(); x.arc(px - pr * 0.4 + r() * pr * 0.9, py - pr * 0.4 + r() * pr * 0.9, 2 + r() * 2.5, 0, TAU); x.fill(); }
        x.restore();
      }
      x.restore();
      if (bitten) { // torn top layer: shadow on the cardboard, then the white paper core
        x.save(); x.clip(S); x.clip(notIn(hole), 'evenodd');
        x.lineJoin = 'round';
        x.save(); x.clip(edge); x.strokeStyle = 'rgba(50,28,10,0.38)'; x.lineWidth = 16; x.stroke(edge); x.restore();
        const rr = rng(seed + 7);
        x.strokeStyle = C.fringe; x.lineCap = 'round';
        for (let i = 0; i < 520; i++) {
          const a = i / 520 * TAU, r0 = re(a) - 1 + (rr() - 0.5) * 2.5;
          x.lineWidth = 2.5 + rr() * 5.5;
          const a2 = a + TAU / 520 * 1.2, r1 = re(a2) - 1;
          x.beginPath(); x.moveTo(BX + Math.cos(a) * r0, BY + Math.sin(a) * r0); x.lineTo(BX + Math.cos(a2) * r1, BY + Math.sin(a2) * r1); x.stroke();
          if (rr() < 0.25) { x.lineWidth = 0.8; const l = 4 + rr() * 7; x.beginPath(); x.moveTo(BX + Math.cos(a) * r0, BY + Math.sin(a) * r0); x.lineTo(BX + Math.cos(a + (rr() - 0.5) * 0.08) * (r0 - l), BY + Math.sin(a + (rr() - 0.5) * 0.08) * (r0 - l)); x.stroke(); }
        }
        x.restore();
      }
      x.save(); x.clip(S); if (bitten) x.clip(notIn(hole), 'evenodd'); x.strokeStyle = 'rgba(70,40,15,0.35)'; x.lineWidth = 3; x.stroke(S); if (bitten) { x.strokeStyle = 'rgba(70,40,15,0.45)'; x.stroke(hole); } x.restore();
    },
  });
}

// a printed still of a TV set showing a scene
export function tvStill(kind, seed = 41) {
  return sheet({
    w: 370, h: 300, tile: 'white', seed, torn: '', blur: 4, draw: (x) => {
      // TV cabinet
      const cab = new Path2D(); cab.roundRect(-170, -134, 340, 250, 22);
      x.fillStyle = '#2a2622'; x.fill(cab);
      halftone(x, [-170, -134, 170, 116], (px, py) => 0.25 * clamp((px + py + 200) / 400), { step: 4, col: '#4a443c' });
      const scr = new Path2D(); scr.roundRect(-150, -118, 250, 200, 26);
      x.save(); x.clip(scr);
      x.fillStyle = tilePattern(x, 'news', seed); x.fillRect(-160, -130, 280, 230);
      halftone(x, [-160, -130, 110, 90], (px, py) => 0.18 + 0.25 * clamp((py + 100) / 200) + 0.15 * clamp(-(px) / 150), { step: 5, col: C.inkSoft });
      x.save(); x.translate(-25, -10);
      if (kind === 'chef' || kind === 'boss' || kind === 'complaint') {
        x.save(); x.translate(0, 26); x.scale(0.42, 0.42);
        paintBust(x, kind === 'complaint' ? 'plain' : kind, { margin: 0, seed, step: 13, tile: 'news' });
        if (kind !== 'chef') { // holding a slip of paper
          x.fillStyle = tilePattern(x, 'white', seed + 3); x.save(); x.rotate(-0.06);
          x.fillRect(-100, 20, 200, 120); x.strokeStyle = 'rgba(60,80,110,0.5)'; x.lineWidth = 4;
          for (let l = 0; l < 3; l++) { x.beginPath(); x.moveTo(-84, 56 + l * 30); x.lineTo(84, 56 + l * 30); x.stroke(); }
          x.strokeStyle = C.ink; x.lineWidth = 8; x.lineCap = 'round';
          x.beginPath(); x.moveTo(-76, 48); x.bezierCurveTo(-40, 30, -10, 64, 20, 44); x.bezierCurveTo(40, 34, 60, 50, 74, 42); x.stroke();
          x.restore();
        }
        x.restore();
      }
      if (kind === 'staff') {
        for (const [sx, sc] of [[-80, 0.3], [80, 0.3], [0, 0.34]]) { x.save(); x.translate(sx, 40); x.scale(sc, sc); paintBust(x, 'chef', { margin: 0, seed: seed + sx, step: 18 }); x.restore(); }
      }
      x.restore();
      // glass: scanlines and a soft highlight
      x.fillStyle = 'rgba(0,0,0,0.06)'; for (let y = -118; y < 82; y += 4) x.fillRect(-150, y, 250, 1.4);
      const g = x.createLinearGradient(-150, -118, 0, 30); g.addColorStop(0, 'rgba(255,255,255,0.28)'); g.addColorStop(1, 'rgba(255,255,255,0)');
      x.fillStyle = g; x.fillRect(-150, -118, 250, 200);
      x.restore();
      x.strokeStyle = '#111'; x.lineWidth = 5; x.stroke(scr);
      // dials
      for (const dy of [-70, -10]) { x.fillStyle = '#5a5248'; x.beginPath(); x.arc(135, dy, 15, 0, TAU); x.fill(); x.fillStyle = '#9a8f7e'; x.beginPath(); x.arc(131, dy - 4, 5, 0, TAU); x.fill(); }
      x.fillStyle = '#5a5248'; for (let k = 0; k < 4; k++) x.fillRect(122, 30 + k * 10, 28, 4);
    },
  });
}

// ------------------------------------------------------------------ the brand study
export const STUDY = { cols: [-232, 0, 232], slots: [-128, -44, 40, 124, 208], token: 27 };
function greyToken(x, cx, cy, seed) {
  const r = STUDY.token;
  x.fillStyle = 'rgba(40,25,10,0.22)'; x.beginPath(); x.arc(cx + 3, cy + 4, r + 1, 0, TAU); x.fill();
  x.save(); x.beginPath(); x.arc(cx, cy, r, 0, TAU); x.clip();
  x.fillStyle = tilePattern(x, 'news', seed); x.fillRect(cx - r, cy - r, 2 * r, 2 * r);
  halftone(x, [cx - r, cy - r, cx + r, cy + r], (px, py) => 0.1 + 0.26 * clamp(((px - cx) + (py - cy)) / (2 * r) + 0.5), { step: 4.6 });
  x.restore(); x.save(); x.strokeStyle = 'rgba(29,26,23,0.45)'; x.lineWidth = 1.6; x.beginPath(); x.arc(cx, cy, r - 0.8, 0, TAU); x.stroke();
  x.restore();
}
export function studyDoc() {
  return sheet({
    w: 730, h: 820, tile: 'white', seed: 51, torn: '', blur: 6, draw: (x) => {
      x.fillStyle = C.ink;
      printText(x, 'brand study', -322, -318, '400 52px KType', C.ink, { align: 'left' });
      x.fillRect(-322, -296, 644, 2.5);
      textBars(x, -322, -282, 420, 2, { lh: 13, th: 4.5, seed: 52, col: 'rgba(40,34,28,0.4)' });
      const labels = ['PRICE', 'CONVENIENCE', 'TASTE'];
      STUDY.cols.forEach((cx, i) => {
        const s = fit(x, labels[i], '600 $px KOswald', 36, 206);
        printText(x, labels[i], cx, -196, `600 ${s}px KOswald`, C.ink);
        x.strokeStyle = 'rgba(40,34,28,0.25)'; x.setLineDash([3, 6]); x.lineWidth = 1.5;
        x.beginPath(); x.moveTo(cx, -170); x.lineTo(cx, 250); x.stroke(); x.setLineDash([]);
      });
      x.strokeStyle = 'rgba(40,34,28,0.16)'; x.lineWidth = 1.2;
      for (const sy of STUDY.slots) { x.beginPath(); x.moveTo(-330, sy); x.lineTo(330, sy); x.stroke(); }
      x.fillStyle = C.ink; x.fillRect(-322, -176, 644, 2);
      // other brands, blank grey tokens
      let k = 0;
      for (let ci = 0; ci < 2; ci++) for (let si = 1; si < 5; si++) greyToken(x, STUDY.cols[ci], STUDY.slots[si], 60 + k++);
      for (let si = 0; si < 3; si++) greyToken(x, STUDY.cols[2], STUDY.slots[si], 60 + k++);
      greyToken(x, STUDY.cols[2] - 34, STUDY.slots[3], 60 + k++);
      x.fillStyle = C.ink; x.fillRect(-322, 262, 644, 2);
      textBars(x, -322, 286, 300, 7, { lh: 13, th: 4.5, seed: 53, col: 'rgba(40,34,28,0.4)' });
      textBars(x, 22, 286, 300, 7, { lh: 13, th: 4.5, seed: 54, col: 'rgba(40,34,28,0.4)' });
      inkWear(x, [-330, -340, 330, 260], 55, 0.15);
    },
  });
}
export function pizzaToken(seed = 70) {
  const r = STUDY.token + 2;
  return piece({
    w: r * 2, h: r * 2, pad: 14, blur: 3, paint: (x) => {
      x.fillStyle = tilePattern(x, 'kraft', seed); x.beginPath(); x.arc(0, 0, r, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'cheese', seed); x.beginPath(); x.arc(0, 0, r - 7, 0, TAU); x.fill();
      x.fillStyle = C.hot;
      for (const [px, py, pr] of [[-8, -8, 7], [9, -3, 6], [-2, 10, 6.5]]) { x.beginPath(); x.arc(px, py, pr, 0, TAU); x.fill(); }
      x.strokeStyle = 'rgba(70,40,15,0.5)'; x.lineWidth = 1.5; x.beginPath(); x.arc(0, 0, r - 0.8, 0, TAU); x.stroke();
    },
  });
}
export function wordClip(text, { font = '900 $px KPlay', size = 120, w = 360, h = 150, seed = 61, tile = 'news', col = C.ink, torn = 'trbl' } = {}) {
  return sheet({
    w, h, tile, seed, torn, amp: 4.5, draw: (x) => {
      const s = fit(x, text, font, size, w - 50);
      printText(x, text, 0, 0, font.replace('$', s), col, { base: 'middle' });
      inkWear(x, [-w / 2, -h / 2, w / 2, h / 2], seed, 0.18);
    },
  });
}

// ------------------------------------------------------------------ recipe
export function recipeCard() {
  return sheet({
    w: 660, h: 430, tile: 'card', seed: 81, torn: '', blur: 5, draw: (x) => {
      x.strokeStyle = 'rgba(70,95,120,0.28)'; x.lineWidth = 1.6;
      for (let y = -88; y < 200; y += 40) { x.beginPath(); x.moveTo(-330, y); x.lineTo(330, y); x.stroke(); }
      x.strokeStyle = C.hot; x.lineWidth = 3; x.beginPath(); x.moveTo(-330, -128); x.lineTo(330, -128); x.stroke();
      printText(x, 'recipe', -292, -146, '400 62px KType', C.ink, { align: 'left' });
      const r = rng(82);
      for (let l = 0; l < 6; l++) {
        let cx = -292; const end = -292 + 300 + r() * 100;
        while (cx < end) { const ww = 18 + r() * 46; x.fillStyle = `rgba(35,30,26,${0.55 + r() * 0.2})`; x.fillRect(cx, -103 + l * 40, Math.min(ww, end - cx), 10); cx += ww + 9; }
      }
      inkWear(x, [-330, -215, 330, 215], 83, 0.18);
    },
  });
}
export function ingredient(kind, fresh, seed = 90) {
  const sz = 120;
  return piece({
    w: sz, h: sz, pad: 18, blur: 3.5, paint: (x) => {
      if (kind === 'tomato') {
        x.fillStyle = fresh ? tilePattern(x, 'hot', seed) : tilePattern(x, 'news', seed); x.beginPath(); x.arc(0, 0, 50, 0, TAU); x.fill();
        x.fillStyle = fresh ? '#ff9a6a' : '#cfc6b4';
        for (let i = 0; i < 5; i++) { const a = i / 5 * TAU + 0.3; x.beginPath(); x.ellipse(Math.cos(a) * 26, Math.sin(a) * 26, 13, 8, a, 0, TAU); x.fill(); }
        x.fillStyle = fresh ? '#ffe2b0' : '#e6dfd0';
        for (let i = 0; i < 5; i++) { const a = i / 5 * TAU + 0.3; x.beginPath(); x.arc(Math.cos(a) * 28, Math.sin(a) * 28, 3, 0, TAU); x.fill(); }
        halftone(x, [-50, -50, 50, 50], (px, py) => (Math.hypot(px, py) < 49 ? 0.12 + 0.3 * clamp((px + py) / 100 + 0.5) : 0), { step: 4.5, col: fresh ? '#8f2410' : '#55504a' });
      }
      if (kind === 'cheese') {
        const p = new Path2D(); p.moveTo(-54, 34); p.lineTo(52, 34); p.lineTo(52, -6); p.lineTo(-54, 20); p.closePath();
        const top = new Path2D(); top.moveTo(-54, 20); top.lineTo(52, -6); top.lineTo(30, -40); top.closePath();
        x.fillStyle = fresh ? tilePattern(x, 'cheese', seed) : tilePattern(x, 'news', seed); x.fill(p);
        x.fillStyle = fresh ? '#ffe17a' : '#e9e2d2'; x.fill(top);
        x.fillStyle = fresh ? '#c98a1c' : '#9a9286';
        for (const [hx, hy, hr] of [[-20, 24, 6], [18, 18, 8], [38, 26, 4]]) { x.beginPath(); x.arc(hx, hy, hr, 0, TAU); x.fill(); }
        x.save(); x.clip(p); halftone(x, [-56, -10, 54, 36], (px) => 0.1 + 0.3 * clamp((px + 54) / 108), { step: 4.5, col: fresh ? '#b06a10' : '#555' }); x.restore();
      }
      if (kind === 'dough') {
        x.fillStyle = fresh ? tilePattern(x, 'white', seed) : tilePattern(x, 'news', seed + 4);
        x.beginPath(); x.ellipse(0, 4, 54, 42, 0, 0, TAU); x.fill();
        halftone(x, [-56, -40, 56, 48], (px, py) => (((px / 54) ** 2 + ((py - 4) / 42) ** 2) < 0.95 ? 0.08 + 0.38 * clamp((px + py) / 120 + 0.4) : 0), { step: 5, col: fresh ? '#a07040' : '#5d5850' });
      }
    },
  });
}
export function calendarBack() {
  return sheet({
    w: 270, h: 330, tile: 'board', seed: 101, torn: '', blur: 5, draw: (x) => {
      x.fillStyle = '#2a2622'; x.fillRect(-135, -165, 270, 34);
      x.fillStyle = '#d9cfbb'; for (let k = -100; k <= 100; k += 40) { x.beginPath(); x.arc(k, -148, 6, 0, TAU); x.fill(); }
    },
  });
}
export function calendarPage(seed = 110) {
  return sheet({
    w: 250, h: 270, tile: 'white', seed, torn: 't', amp: 3, pad: 24, blur: 3, draw: (x) => {
      x.fillStyle = tilePattern(x, 'hot', seed); x.fillRect(-125, -135, 250, 50);
      x.strokeStyle = 'rgba(30,26,22,0.55)'; x.lineWidth = 1.4;
      for (let c = 0; c <= 7; c++) { x.beginPath(); x.moveTo(-110 + c * 31.4, -70); x.lineTo(-110 + c * 31.4, 118); x.stroke(); }
      for (let rr = 0; rr <= 6; rr++) { x.beginPath(); x.moveTo(-110, -70 + rr * 31.3); x.lineTo(110, -70 + rr * 31.3); x.stroke(); }
      x.fillStyle = 'rgba(30,26,22,0.6)';
      for (let rr = 0; rr < 6; rr++) for (let c = 0; c < 7; c++) x.fillRect(-106 + c * 31.4, -66 + rr * 31.3, 7, 4);
    },
  });
}

// ------------------------------------------------------------------ the ads
export function complaintSlip(seed, word) {
  return sheet({
    w: 330, h: 210, tile: 'white', seed, torn: seed % 2 ? 'b' : 't', amp: 3, blur: 4, draw: (x) => {
      x.strokeStyle = 'rgba(70,95,130,0.35)'; x.lineWidth = 1.5;
      for (let y = -60; y < 110; y += 30) { x.beginPath(); x.moveTo(-165, y); x.lineTo(165, y); x.stroke(); }
      x.strokeStyle = 'rgba(242,71,29,0.45)'; x.beginPath(); x.moveTo(-128, -105); x.lineTo(-128, 105); x.stroke();
      if (word) { x.save(); x.rotate(-0.05); x.font = '58px KMarker'; x.fillStyle = C.ink; x.textAlign = 'center'; x.textBaseline = 'alphabetic'; x.fillText(word, 14, 18); x.restore(); }
      else { x.strokeStyle = 'rgba(29,26,23,0.7)'; x.lineWidth = 5; x.lineCap = 'round'; const r = rng(seed); for (let l = 0; l < 3; l++) { x.beginPath(); x.moveTo(-110, -38 + l * 30); for (let k = 0; k < 8; k++) x.lineTo(-110 + k * 30, -40 + l * 30 + (r() - 0.5) * 8); x.stroke(); } }
    },
  });
}
export function paperClip() {
  return piece({
    w: 46, h: 130, pad: 12, blur: 2, paint: (x) => {
      const p = new Path2D();
      p.moveTo(8, 40); p.lineTo(8, -40); p.arc(0, -40, 8, 0, Math.PI, true); p.lineTo(-8, 52); p.arc(4, 52, 12, Math.PI, 0, true); p.lineTo(16, -50); p.arc(0, -50, 16, 0, Math.PI, true); p.lineTo(-16, 30);
      x.lineCap = 'round'; x.strokeStyle = '#6d6a66'; x.lineWidth = 5; x.stroke(p);
      x.strokeStyle = '#d8d4cc'; x.lineWidth = 1.6; x.save(); x.translate(-0.8, -0.8); x.stroke(p); x.restore();
    },
  });
}
export function filmCamera(seed = 120) {
  const parts = () => {
    const a = [];
    const body = new Path2D(); body.roundRect(-120, -40, 190, 116, 10); a.push(body);
    const lens = new Path2D(); lens.moveTo(70, -14); lens.lineTo(150, -36); lens.lineTo(150, 54); lens.lineTo(70, 40); lens.closePath(); a.push(lens);
    const r1 = new Path2D(); r1.arc(-68, -92, 50, 0, TAU); a.push(r1);
    const r2 = new Path2D(); r2.arc(34, -92, 50, 0, TAU); a.push(r2);
    const legs = new Path2D(); legs.moveTo(-36, 76); legs.lineTo(-96, 200); legs.lineTo(-80, 204); legs.lineTo(-22, 82); legs.moveTo(-6, 76); legs.lineTo(-6, 206); legs.lineTo(8, 206); legs.lineTo(8, 76); legs.moveTo(20, 76); legs.lineTo(80, 200); legs.lineTo(96, 196); legs.lineTo(36, 74); a.push(legs);
    return a;
  };
  return piece({
    w: 320, h: 340, pad: 36, blur: 5, paint: (x) => {
      const ps = parts();
      x.fillStyle = tilePattern(x, 'news', seed); x.strokeStyle = x.fillStyle; x.lineWidth = 22; x.lineJoin = 'round';
      for (const p of ps) { x.fill(p); x.stroke(p); }
      x.save(); const cl = new Path2D(); ps.forEach((p) => cl.addPath(p)); x.clip(cl);
      halftone(x, [-130, -150, 160, 210], (px, py) => 0.6 + 0.4 * clamp((px + py) / 300 + 0.3), { step: 6 });
      x.restore();
      x.fillStyle = tilePattern(x, 'news', seed + 1);
      for (const [cx, cy] of [[-68, -92], [34, -92]]) { x.beginPath(); x.arc(cx, cy, 13, 0, TAU); x.fill(); for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; x.beginPath(); x.arc(cx + Math.cos(a) * 30, cy + Math.sin(a) * 30, 8, 0, TAU); x.fill(); } }
    },
  });
}

// ------------------------------------------------------------------ the chart
export const CHART = { base: 300, barX: 40, barW: 190, barH: 540 };
export function graphSheet() {
  return sheet({
    w: 680, h: 860, tile: 'white', seed: 131, torn: '', blur: 6, draw: (x) => {
      x.strokeStyle = 'rgba(242,71,29,0.26)'; x.lineWidth = 1;
      for (let g = -340; g <= 340; g += 20) { x.beginPath(); x.moveTo(g, -430); x.lineTo(g, 430); x.stroke(); x.beginPath(); x.moveTo(-340, g * 1.27); x.lineTo(340, g * 1.27); x.stroke(); }
      x.strokeStyle = 'rgba(242,71,29,0.42)'; x.lineWidth = 1.8;
      for (let g = -300; g <= 340; g += 100) { x.beginPath(); x.moveTo(g, -430); x.lineTo(g, 430); x.stroke(); }
      x.strokeStyle = C.ink; x.lineWidth = 4; x.lineCap = 'round';
      x.beginPath(); x.moveTo(-250, -320); x.lineTo(-250, CHART.base); x.lineTo(290, CHART.base); x.stroke();
      // the slot the bar rises through
      x.fillStyle = '#1a1612'; x.fillRect(CHART.barX - CHART.barW / 2 - 8, CHART.base - 3, CHART.barW + 16, 6);
      x.setLineDash([8, 8]); x.strokeStyle = 'rgba(29,26,23,0.35)'; x.lineWidth = 2;
      x.beginPath(); x.moveTo(-250, CHART.base - 200); x.lineTo(290, CHART.base - 200); x.stroke(); x.beginPath(); x.moveTo(-250, CHART.base - 400); x.lineTo(290, CHART.base - 400); x.stroke();
      x.setLineDash([]);
    },
  });
}
export function chartBar() {
  return piece({
    w: CHART.barW, h: CHART.barH, pad: 24, blur: 4, paint: (x) => {
      const p = new Path2D(); p.rect(-CHART.barW / 2, -CHART.barH / 2, CHART.barW, CHART.barH);
      x.fillStyle = tilePattern(x, 'kraft', 140); x.fill(p);
      x.save(); x.clip(p);
      halftone(x, [-CHART.barW / 2, -CHART.barH / 2, CHART.barW / 2, CHART.barH / 2], (px, py) => 0.12 + 0.45 * clamp((px + CHART.barW / 2) / CHART.barW) ** 1.5, { step: 6, col: '#3b2612' });
      x.fillStyle = 'rgba(255,240,210,0.35)'; x.fillRect(-CHART.barW / 2, -CHART.barH / 2, 10, CHART.barH);
      x.restore();
      x.fillStyle = C.ink; x.fillRect(-CHART.barW / 2, -CHART.barH / 2, CHART.barW, 5);
    },
  });
}
export function labelStrip(text, { w = 230, h = 74, font = '600 $px KOswald', size = 46, seed = 150, tile = 'white' } = {}) {
  return sheet({
    w, h, tile, seed, torn: '', blur: 3.5, pad: 22, draw: (x) => {
      const s = fit(x, text, font, size, w - 36);
      printText(x, text, 0, 2, font.replace('$', s), C.ink, { base: 'middle' });
    },
  });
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
export function storesStrip() {
  return sheet({
    w: 560, h: 170, tile: 'board', seed: 161, torn: 'lr', amp: 5, blur: 5, draw: (x) => {
      miniShop(x, -206, 20, 0.92, 162); miniShop(x, -86, 26, 0.82, 163); miniShop(x, 30, 18, 0.95, 164);
      x.save(); x.translate(186, 4); x.rotate(-0.06);
      x.fillStyle = 'rgba(30,18,8,0.25)'; x.fillRect(-76, -26, 156, 60);
      x.fillStyle = tilePattern(x, 'white', 165); x.fillRect(-80, -30, 156, 60);
      printText(x, 'US stores', -2, 2, '400 32px KType', C.ink, { base: 'middle' });
      x.restore();
    },
  });
}

// ------------------------------------------------------------------ the Busier beat
export function nightSheet() {
  return sheet({
    w: 960, h: 680, tile: 'black', seed: 171, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      const r = rng(172);
      x.fillStyle = 'rgba(240,230,205,0.10)';
      for (let i = 0; i < 260; i++) { x.beginPath(); x.arc(-480 + r() * 960, -340 + r() * 680, 0.8 + r() * 1.6, 0, TAU); x.fill(); }
    },
  });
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
export function shopFront(seed = 201) {
  return piece({
    w: 560, h: 520, pad: 36, blur: 6, paint: (x) => {
      const walls = new Path2D(); walls.rect(-260, -200, 520, 440);
      x.fillStyle = tilePattern(x, 'kraft', seed); x.fill(walls);
      x.save(); x.clip(walls);
      // brick courses printed in halftone
      x.strokeStyle = 'rgba(80,50,25,0.3)'; x.lineWidth = 2;
      for (let y = -200; y < 240; y += 24) { x.beginPath(); x.moveTo(-260, y); x.lineTo(260, y); x.stroke(); for (let k = -260 + ((y / 24) % 2) * 30; k < 260; k += 60) { x.beginPath(); x.moveTo(k, y); x.lineTo(k, y + 24); x.stroke(); } }
      halftone(x, [-260, -200, 260, 240], (px, py) => 0.15 + 0.3 * clamp((px + 260) / 520), { step: 7, col: '#4a2e14' });
      x.restore();
      // cornice and sign board (blank)
      x.fillStyle = '#2a2622'; x.fillRect(-276, -226, 552, 30);
      x.fillStyle = tilePattern(x, 'news', seed + 1); x.fillRect(-220, -186, 440, 64);
      x.strokeStyle = C.ink; x.lineWidth = 3; x.strokeRect(-210, -178, 420, 48);
      // striped scalloped awning
      for (let k = 0; k < 10; k++) {
        x.fillStyle = k % 2 ? tilePattern(x, 'white', seed + 2) : tilePattern(x, 'hot', seed + 3);
        x.beginPath(); x.moveTo(-250 + k * 50, -112); x.lineTo(-200 + k * 50, -112); x.lineTo(-196 + k * 50, -58); x.arc(-221 + k * 50, -58, 25, 0, Math.PI); x.closePath(); x.fill();
      }
      x.fillStyle = 'rgba(30,15,5,0.25)'; x.fillRect(-250, -112, 500, 6);
      // dark windows and door: closed for the night
      const win = new Path2D(); win.rect(-226, -20, 250, 190);
      const door = new Path2D(); door.rect(64, -30, 140, 270);
      x.fillStyle = '#1b1815'; x.fill(win); x.fill(door);
      x.strokeStyle = tilePattern(x, 'news', seed + 4); x.lineWidth = 10; x.stroke(win); x.stroke(door);
      x.fillStyle = 'rgba(255,255,255,0.07)';
      x.beginPath(); x.moveTo(-210, 160); x.lineTo(-140, -10); x.lineTo(-110, -10); x.lineTo(-180, 160); x.fill();
      x.beginPath(); x.moveTo(80, 220); x.lineTo(150, -20); x.lineTo(166, -20); x.lineTo(96, 220); x.fill();
      x.fillStyle = '#c9b48c'; x.beginPath(); x.arc(184, 110, 7, 0, TAU); x.fill();
      x.fillStyle = tilePattern(x, 'news', seed + 5); x.fillRect(-236, 170, 270, 16);
    },
  });
}
export function websiteCard() {
  return sheet({
    w: 430, h: 330, tile: 'white', seed: 211, torn: '', blur: 5, draw: (x) => {
      x.fillStyle = '#24211e'; x.fillRect(-215, -165, 430, 30);
      x.fillStyle = C.white; for (let k = 0; k < 3; k++) { x.beginPath(); x.arc(-192 + k * 20, -150, 5.5, 0, TAU); x.fill(); }
      x.fillStyle = 'rgba(255,255,255,0.18)'; x.fillRect(-120, -158, 220, 15);
      // hero picture: a shop front in halftone
      x.save(); x.beginPath(); x.rect(-195, -120, 390, 140); x.clip();
      x.fillStyle = tilePattern(x, 'news', 212); x.fillRect(-195, -120, 390, 140);
      halftone(x, [-195, -120, 195, 20], (px, py) => 0.1 + 0.3 * clamp((py + 120) / 140), { step: 5 });
      miniShop(x, 60, -30, 1.0, 213, false);
      x.restore();
      textBars(x, -195, 38, 250, 3, { lh: 15, th: 7, seed: 214, col: 'rgba(40,34,28,0.55)', ragged: false });
      x.fillStyle = tilePattern(x, 'hot', 215); x.fillRect(-195, 100, 150, 40);
      x.fillStyle = 'rgba(40,34,28,0.18)'; x.fillRect(80, 40, 115, 100);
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

// ------------------------------------------------------------------ lesson
export function lessonStrip(text, w, seed, subs = []) {
  const meta = { ranges: {} };
  return sheet({
    w, h: 96, tile: 'white', seed, torn: 'lr', amp: 3, blur: 4, meta, draw: (x) => {
      const s = fit(x, text, '400 $px KType', 50, w - 44);
      x.font = `400 ${s}px KType`;
      const tw = x.measureText(text).width, x0 = -tw / 2;
      for (const sub of subs) {
        const i = text.indexOf(sub);
        const a = x0 + x.measureText(text.slice(0, i)).width, b = a + x.measureText(sub).width;
        meta.ranges[sub] = [a, b];
      }
      meta.size = s;
      printText(x, text, 0, 4, `400 ${s}px KType`, C.ink, { base: 'middle' });
    },
  });
}

// ------------------------------------------------------------------ decor and background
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
export function graphScrap(seed, w = 520, h = 440) {
  return sheet({
    w, h, tile: 'white', seed, torn: 'trbl', amp: 6, blur: 5, draw: (x) => {
      for (let g = -w; g <= w; g += 20) {
        x.strokeStyle = (Math.round(g / 20) % 5 === 0) ? 'rgba(242,71,29,0.42)' : 'rgba(242,71,29,0.24)'; x.lineWidth = (Math.round(g / 20) % 5 === 0) ? 1.6 : 1;
        x.beginPath(); x.moveTo(g, -h); x.lineTo(g, h); x.stroke(); x.beginPath(); x.moveTo(-w, g); x.lineTo(w, g); x.stroke();
      }
      const r = rng(seed); x.strokeStyle = 'rgba(60,60,70,0.35)'; x.lineWidth = 2; x.lineCap = 'round';
      for (let k = 0; k < 3; k++) { const y0 = -h / 2 + 60 + r() * (h - 120); x.beginPath(); x.moveTo(-w / 2 + 40, y0); for (let i = 1; i < 8; i++) x.lineTo(-w / 2 + 40 + i * (w - 80) / 7, y0 + (r() - 0.5) * 40); x.stroke(); }
    },
  });
}
export function kraftStrip(seed, w = 980, h = 170) { return sheet({ w, h, tile: 'board', seed, torn: 'tb', amp: 7, blur: 6 }); }
export function corrugated(seed, w = 460, h = 320) {
  return sheet({
    w, h, tile: 'kraft', seed, torn: 'trbl', amp: 6, blur: 5, draw: (x) => {
      for (let k = -w; k < w; k += 14) { const g = x.createLinearGradient(k, 0, k + 14, 0); g.addColorStop(0, 'rgba(70,45,20,0.28)'); g.addColorStop(0.5, 'rgba(255,230,190,0.16)'); g.addColorStop(1, 'rgba(70,45,20,0.28)'); x.fillStyle = g; x.fillRect(k, -h, 14, 2 * h); }
      // a liner layer still stuck on part of it
      const { pts, runs } = tornRect(w * 0.7, h * 0.6, seed + 1, 'rb', 8);
      x.save(); x.translate(-w * 0.15, -h * 0.2); const p = polyPath(pts); x.fillStyle = tilePattern(x, 'kraft', seed + 2); x.fill(p); fringe(x, runs, seed, '#d9bf98'); x.restore();
    },
  });
}
export function blackScrap(seed, w = 520, h = 380) { return sheet({ w, h, tile: 'black', seed, torn: 'trbl', amp: 7, blur: 5 }); }

export function bustPiece(kind, seed) {
  return piece({ w: 390, h: 540, pad: 30, blur: 5, paint: (x) => { x.translate(0, 30); paintBust(x, kind, { seed }); } });
}

export function filmStrip(seed = 461, w = 940, h = 150) {
  return sheet({
    w, h, tile: 'black', seed, torn: 'lr', amp: 6, blur: 5, draw: (x) => {
      x.fillStyle = tilePattern(x, 'news', seed + 1);
      for (let k = -w / 2 + 14; k < w / 2; k += 34) { x.beginPath(); x.roundRect(k, -h / 2 + 10, 18, 14, 3); x.fill(); x.beginPath(); x.roundRect(k, h / 2 - 24, 18, 14, 3); x.fill(); }
      const fw = 160;
      for (let i = 0; i < 6; i++) {
        const fx = -w / 2 + 30 + i * (fw + 14);
        x.save(); x.beginPath(); x.rect(fx, -h / 2 + 32, fw, h - 64); x.clip();
        x.fillStyle = '#6d655b'; x.fillRect(fx, -h / 2 + 32, fw, h - 64);
        halftone(x, [fx, -h / 2 + 32, fx + fw, h / 2 - 32], (px, py) => 0.15 + 0.25 * clamp((py + 40) / 80) + (Math.hypot(px - fx - fw * 0.5, py + 2) < 26 ? 0.5 : 0), { step: 4.5, col: '#1d1a17' });
        x.restore();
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

// ------------------------------------------------------------------ the Busier system (restaurant): menu page, pickup order
export function systemSheet() { // the clean sheet the three features are pasted on
  return sheet({ w: 800, h: 1000, tile: 'white', seed: 521, torn: 'trbl', amp: 6, blur: 7, draw: (x) => {
    x.strokeStyle = 'rgba(70,110,170,0.16)'; x.lineWidth = 1.5;
    for (let y = -440; y < 500; y += 36) { x.beginPath(); x.moveTo(-400, y); x.lineTo(400, y); x.stroke(); }
    x.strokeStyle = 'rgba(242,71,29,0.28)'; x.beginPath(); x.moveTo(-330, -500); x.lineTo(-330, 500); x.stroke();
  } });
}
function miniPizza(x, cx, cy, r, seed) {
  x.fillStyle = tilePattern(x, 'kraft', seed); x.beginPath(); x.arc(cx, cy, r, 0, TAU); x.fill();
  x.fillStyle = tilePattern(x, 'cheese', seed + 1); x.beginPath(); x.arc(cx, cy, r * 0.8, 0, TAU); x.fill();
  x.fillStyle = tilePattern(x, 'hot', seed + 2);
  for (let k = 0; k < 5; k++) { const a = k / 5 * TAU + seed; x.beginPath(); x.arc(cx + Math.cos(a) * r * 0.45, cy + Math.sin(a) * r * 0.45, r * 0.16, 0, TAU); x.fill(); }
}
// a web page with the restaurant's menu: browser bar, the word "menu", dish rows as grey print (no prices, no names)
export function menuCard() {
  return sheet({ w: 430, h: 340, tile: 'white', seed: 531, torn: '', blur: 5, draw: (x) => {
    x.fillStyle = '#24211e'; x.fillRect(-215, -170, 430, 30);
    x.fillStyle = C.white; for (let k = 0; k < 3; k++) { x.beginPath(); x.arc(-192 + k * 20, -155, 5.5, 0, TAU); x.fill(); }
    x.fillStyle = 'rgba(255,255,255,0.2)'; x.beginPath(); x.roundRect(-120, -162, 230, 16, 8); x.fill();
    printText(x, 'menu', -190, -88, 'italic 900 58px KPlay', C.ink, { align: 'left' });
    x.fillStyle = C.hot; x.fillRect(-190, -76, 120, 5);
    for (let k = 0; k < 4; k++) {
      const y = -40 + k * 52;
      miniPizza(x, -168, y + 4, 19, 535 + k * 3);
      textBars(x, -136, y - 6, 170 + (k % 2) * 40, 1, { th: 9, lh: 14, seed: 540 + k, col: 'rgba(29,26,23,0.75)', ragged: false });
      textBars(x, -136, y + 10, 210, 1, { th: 5, lh: 10, seed: 550 + k, col: 'rgba(40,34,28,0.38)', ragged: false });
      x.strokeStyle = 'rgba(29,26,23,0.5)'; x.lineWidth = 2.5; x.beginPath(); x.arc(178, y + 4, 13, 0, TAU); x.stroke();
      x.beginPath(); x.moveTo(171, y + 4); x.lineTo(185, y + 4); x.moveTo(178, y - 3); x.lineTo(178, y + 11); x.stroke();
    }
  } });
}
// a pickup order ticket: "pickup" header, a small clock (ahead), item lines as grey print, zigzag tear at the bottom
export function orderSlip() {
  return piece({ w: 230, h: 300, pad: 22, blur: 4, paint: (x) => {
    const p = new Path2D(); p.moveTo(-115, -150); p.lineTo(115, -150); p.lineTo(115, 136);
    for (let k = 0; k < 10; k++) p.lineTo(115 - (k + 0.5) * 23, k % 2 ? 136 : 150);
    p.lineTo(-115, 136); p.closePath();
    x.fillStyle = tilePattern(x, 'white', 561); x.fill(p);
    x.fillStyle = C.ink; x.fillRect(-115, -150, 230, 64);
    printText(x, 'pickup', -14, -112, '600 44px KOswald', C.white, { base: 'middle' });
    x.strokeStyle = C.white; x.lineWidth = 4; x.beginPath(); x.arc(76, -118, 17, 0, TAU); x.stroke();
    x.beginPath(); x.moveTo(76, -118); x.lineTo(76, -129); x.moveTo(76, -118); x.lineTo(85, -113); x.stroke();
    for (let k = 0; k < 3; k++) {
      const y = -56 + k * 44;
      x.strokeStyle = 'rgba(29,26,23,0.6)'; x.lineWidth = 2.5; x.strokeRect(-92, y - 12, 22, 22);
      textBars(x, -56, y - 8, 120 + (k % 2) * 26, 1, { th: 8, lh: 12, seed: 570 + k, col: 'rgba(29,26,23,0.7)', ragged: false });
    }
    x.setLineDash([6, 6]); x.strokeStyle = 'rgba(29,26,23,0.45)'; x.lineWidth = 2; x.beginPath(); x.moveTo(-96, 80); x.lineTo(96, 80); x.stroke(); x.setLineDash([]);
    miniPizza(x, 0, 112, 16, 581);
  } });
}
