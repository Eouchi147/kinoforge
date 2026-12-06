// Every paper prop of the phone book collage, built once into sprites (local units, centred on 0,0).
// Helpers (fit, inkWear, printText, tape, paper clip, word clips, strips, lock card) copied from stories/dominos/video/props.js.
import { rng, TAU, clamp } from './lib.js';
import { C, piece, sheet, tilePattern, halftone, paintBust, textBars, tornRect, polyPath, fringe, getR, mk } from './paper.js';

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
  x.save(); x.font = font; x.textAlign = align; x.textBaseline = base; x.fillStyle = col;
  x.fillText(text, px, py);
  x.restore();
}
// aged paper: darker toward the edges, a few foxing spots
function age(x, w, h, seed, a = 0.22) {
  const g = x.createRadialGradient(0, 0, Math.min(w, h) * 0.3, 0, 0, Math.hypot(w, h) * 0.55);
  g.addColorStop(0, 'rgba(120,80,30,0)'); g.addColorStop(1, `rgba(120,80,30,${a})`);
  x.fillStyle = g; x.fillRect(-w / 2, -h / 2, w, h);
  const r = rng(seed);
  for (let i = 0; i < 9; i++) { x.fillStyle = `rgba(140,90,35,${0.05 + r() * 0.08})`; x.beginPath(); x.arc(-w / 2 + r() * w, -h / 2 + r() * h, 3 + r() * 14, 0, TAU); x.fill(); }
}
// one listing line of greeked print: a bold name bar, a lighter second bar, then dot leaders to the column end
function listingLine(x, x0, y, w, r, { col = 'rgba(29,26,23,0.78)', lead = true, endBar = false, th = 7 } = {}) {
  const a = 60 + r() * 70, b = 22 + r() * 46;
  x.fillStyle = col; x.fillRect(x0, y - th / 2, a, th);
  x.fillStyle = 'rgba(29,26,23,0.5)'; x.fillRect(x0 + a + 7, y - th / 2 + 1, b, th - 2);
  const end = x0 + w - (endBar ? 46 : 0);
  if (lead) { x.fillStyle = 'rgba(29,26,23,0.42)'; for (let d = x0 + a + b + 16; d < end - 6; d += 7) x.fillRect(d, y + th / 2 - 2, 2, 2); }
  if (endBar) { x.fillStyle = col; x.fillRect(end - 2, y - th / 2, 44, th); }
}

// ------------------------------------------------------------------ station A: the 1878 page
export const OLD = { w: 760, h: 1080, cols: [-342, 22], top: -318, lh: 33.6, n: 25, slot: 290 };
export function oldPage() {
  const meta = { lines: [] };
  return sheet({
    w: OLD.w, h: OLD.h, tile: 'cream', seed: 11, torn: 'b', amp: 4, blur: 7, meta, draw: (x) => {
      age(x, OLD.w, OLD.h, 12, 0.28);
      const r = rng(13);
      // masthead: rules and a greeked heading (the clipping covers the middle of it)
      x.fillStyle = C.ink; x.fillRect(-350, -500, 700, 4); x.fillRect(-350, -492, 700, 1.5);
      textBars(x, -350, -472, 700, 3, { lh: 14, th: 5, seed: 14, col: 'rgba(29,26,23,0.45)' });
      x.fillRect(-350, -360, 700, 1.5); x.fillRect(-350, -354, 700, 4);
      x.fillStyle = 'rgba(29,26,23,0.5)'; x.fillRect(-1, -340, 2, OLD.n * OLD.lh + 10);
      for (let c = 0; c < 2; c++) {
        for (let i = 0; i < OLD.n; i++) {
          const x0 = OLD.cols[c], y = OLD.top + i * OLD.lh;
          listingLine(x, x0 + 30, y, OLD.slot - 30, r, { col: 'rgba(32,26,20,0.8)' });
          meta.lines.push([x0, y]);
        }
      }
      x.fillStyle = C.ink; x.fillRect(-350, 512 - 40, 700, 1.5);
      textBars(x, -350, 486, 700, 1, { lh: 12, th: 4, seed: 15, col: 'rgba(29,26,23,0.4)' });
      inkWear(x, [-380, -540, 380, 540], 16, 0.2);
    },
  });
}
export function wordClip(text, { font = '400 $px KFell', size = 120, w = 360, h = 150, seed = 61, tile = 'news', col = C.ink, torn = 'trbl', aged = 0 } = {}) {
  return sheet({
    w, h, tile, seed, torn, amp: 4.5, draw: (x) => {
      if (aged) age(x, w, h, seed, aged);
      const s = fit(x, text, font, size, w - 50);
      printText(x, text, 0, 0, font.replace('$', s), col, { base: 'middle' });
      inkWear(x, [-w / 2, -h / 2, w / 2, h / 2], seed, 0.18);
    },
  });
}
// a printed strip of words; meta.ranges gives the x span of chosen sub-phrases (for highlight and underline)
export function strip(text, w, seed, subs = [], { font = '400 $px KFell', size = 50, h = 96, tile = 'white', col = C.ink, torn = 'lr' } = {}) {
  const meta = { ranges: {} };
  return sheet({
    w, h, tile, seed, torn, amp: 3, blur: 4, meta, draw: (x) => {
      const s = fit(x, text, font, size, w - 44);
      x.font = font.replace('$', s);
      const tw = x.measureText(text).width, x0 = -tw / 2;
      for (const sub of subs) {
        const i = text.indexOf(sub);
        const a = x0 + x.measureText(text.slice(0, i)).width, b = a + x.measureText(sub).width;
        meta.ranges[sub] = [a, b];
      }
      meta.size = s;
      printText(x, text, 0, 4, font.replace('$', s), col, { base: 'middle' });
    },
  });
}
export function headToken(seed) { // a tiny oval cameo of a generic subscriber
  return piece({
    w: 26, h: 30, pad: 6, blur: 1.4, paint: (x) => {
      x.fillStyle = tilePattern(x, 'white', seed); x.beginPath(); x.ellipse(0, 0, 13, 15, 0, 0, TAU); x.fill();
      x.strokeStyle = C.ink; x.lineWidth = 1.4; x.stroke();
      x.save(); x.beginPath(); x.ellipse(0, 0, 12, 14, 0, 0, TAU); x.clip();
      x.fillStyle = C.inkSoft; x.beginPath(); x.ellipse(0, -3, 4.6, 5.4, 0, 0, TAU); x.fill();
      x.beginPath(); x.ellipse(0, 12, 10, 8, 0, Math.PI, TAU); x.fill();
      x.restore();
    },
  });
}
// a box telephone of the period: wooden case, two bells, crank, mouthpiece, receiver on a cord (generic, no marks)
export function wallPhone(seed = 41) {
  return piece({
    w: 300, h: 470, pad: 40, blur: 6, paint: (x) => {
      const box = new Path2D(); box.roundRect(-110, -150, 220, 300, 14);
      x.fillStyle = tilePattern(x, 'wood', seed); x.fill(box);
      x.save(); x.clip(box);
      x.strokeStyle = 'rgba(40,20,8,0.35)'; x.lineWidth = 2; for (let k = -150; k < 150; k += 9) { x.beginPath(); x.moveTo(-110, k + Math.sin(k) * 2); x.bezierCurveTo(-40, k + 6, 40, k - 6, 110, k + 2); x.stroke(); }
      halftone(x, [-110, -150, 110, 150], (px, py) => 0.1 + 0.4 * clamp((px + 110) / 220) ** 2, { step: 6, col: '#2b160a' });
      x.restore();
      x.strokeStyle = '#3b2412'; x.lineWidth = 5; x.strokeRect(-92, -132, 184, 264);
      // bells
      for (const bx of [-48, 48]) {
        x.fillStyle = '#c9a24a'; x.beginPath(); x.arc(bx, -192, 38, Math.PI, TAU); x.lineTo(bx + 38, -186); x.lineTo(bx - 38, -186); x.closePath(); x.fill();
        x.save(); x.beginPath(); x.arc(bx, -192, 38, Math.PI, TAU); x.clip(); halftone(x, [bx - 40, -232, bx + 40, -186], (px) => 0.1 + 0.5 * clamp((px - bx + 30) / 70), { step: 5, col: '#6b4a10' }); x.restore();
        x.fillStyle = 'rgba(255,240,190,0.55)'; x.beginPath(); x.ellipse(bx - 14, -210, 9, 5, -0.5, 0, TAU); x.fill();
      }
      x.fillStyle = '#3b2412'; x.fillRect(-90, -190, 180, 10);
      // mouthpiece on an arm
      x.fillStyle = '#1d1a17'; x.fillRect(-12, -40, 24, 60);
      x.beginPath(); x.moveTo(-34, 20); x.lineTo(34, 20); x.lineTo(20, 70); x.lineTo(-20, 70); x.closePath(); x.fill();
      x.fillStyle = '#4a443c'; x.beginPath(); x.ellipse(0, 72, 26, 9, 0, 0, TAU); x.fill();
      // crank
      x.strokeStyle = '#1d1a17'; x.lineWidth = 10; x.lineCap = 'round';
      x.beginPath(); x.moveTo(110, -20); x.lineTo(138, -20); x.lineTo(138, 34); x.stroke();
      x.fillStyle = '#3b2412'; x.beginPath(); x.roundRect(128, 30, 22, 40, 8); x.fill();
      // receiver and cord
      x.strokeStyle = '#1d1a17'; x.lineWidth = 4; x.beginPath(); x.moveTo(-104, 60); x.bezierCurveTo(-150, 120, -120, 190, -140, 230); x.stroke();
      x.fillStyle = '#1d1a17'; x.beginPath(); x.roundRect(-160, -90, 30, 150, 10); x.fill();
      x.beginPath(); x.ellipse(-145, -96, 24, 14, 0, 0, TAU); x.fill();
      x.fillStyle = '#c9a24a'; x.fillRect(-114, -40, 8, 26);
    },
  });
}
export function brayer(seed = 51) { // an ink roller: black rubber roller in a steel frame, wooden handle (points down)
  return piece({
    w: 520, h: 300, pad: 30, blur: 6, paint: (x) => {
      const roll = new Path2D(); roll.roundRect(-240, -60, 480, 92, 46);
      x.fillStyle = tilePattern(x, 'black', seed); x.fill(roll);
      x.save(); x.clip(roll);
      const g = x.createLinearGradient(0, -60, 0, 32); g.addColorStop(0, 'rgba(255,255,255,0.05)'); g.addColorStop(0.3, 'rgba(255,255,255,0.32)'); g.addColorStop(0.45, 'rgba(255,255,255,0.05)'); g.addColorStop(1, 'rgba(0,0,0,0.3)');
      x.fillStyle = g; x.fillRect(-240, -60, 480, 92); x.restore();
      x.strokeStyle = '#8d8a84'; x.lineWidth = 9; x.lineJoin = 'round';
      x.beginPath(); x.moveTo(-250, -14); x.lineTo(-262, -14); x.lineTo(-262, 70); x.lineTo(0, 110); x.lineTo(262, 70); x.lineTo(262, -14); x.lineTo(250, -14); x.stroke();
      x.strokeStyle = '#d9d6cf'; x.lineWidth = 2.5; x.beginPath(); x.moveTo(-262, 66); x.lineTo(0, 106); x.lineTo(262, 66); x.stroke();
      const h = new Path2D(); h.roundRect(-30, 104, 60, 150, 26);
      x.fillStyle = tilePattern(x, 'wood', seed + 1); x.fill(h);
      x.save(); x.clip(h); halftone(x, [-30, 104, 30, 254], (px) => 0.1 + 0.5 * clamp((px + 30) / 60), { step: 5, col: '#2b160a' }); x.restore();
    },
  });
}

// ------------------------------------------------------------------ station B: the book grows
export const DIR = { w: 820, h: 1140 };
export function dirSheet(seed) { // a plain directory page: three dense columns of greeked listings
  return sheet({
    w: DIR.w, h: DIR.h, tile: 'dir', seed, torn: '', blur: 5, draw: (x) => {
      const r = rng(seed);
      x.fillStyle = C.ink; x.fillRect(-380, -530, 760, 5);
      for (let c = 0; c < 3; c++) for (let i = 0; i < 46; i++) listingLine(x, -380 + c * 258, -500 + i * 22, 240, r, { th: 5, endBar: true, col: 'rgba(29,26,23,0.7)' });
      age(x, DIR.w, DIR.h, seed, 0.12);
    },
  });
}
// the first Yellow Pages page: trade headings, listings, empty slots where the ads land
export const LIST = { heads: [['Baker', -190, -400], ['Plumber', -190, 110], ['Tailor', 190, -400], ['Grocer', 190, 110]], ads: [[-190, -150], [-190, 360], [190, -150]] };
export function listingPage() {
  const meta = { heads: {} };
  return sheet({
    w: DIR.w, h: DIR.h, tile: 'dir', seed: 71, torn: '', blur: 6, meta, draw: (x) => {
      const r = rng(72);
      x.fillStyle = C.ink; x.fillRect(-400, -570, 800, 74);
      textBars(x, -370, -548, 300, 2, { lh: 16, th: 7, seed: 73, col: 'rgba(244,207,60,0.55)' });
      x.fillStyle = 'rgba(29,26,23,0.45)'; x.fillRect(-1, -470, 2, 1000);
      for (const [name, cx, cy] of LIST.heads) {
        const x0 = cx - 165;
        x.font = '700 50px KOswald'; x.textAlign = 'left'; x.textBaseline = 'alphabetic'; x.fillStyle = C.ink;
        x.fillText(name, x0, cy);
        const tw = x.measureText(name).width;
        meta.heads[name] = [x0, x0 + tw, cy - 18];
        x.fillRect(x0, cy + 12, 330, 4);
        for (let i = 0; i < 5; i++) listingLine(x, x0, cy + 40 + i * 25, 330, r, { th: 6, endBar: true });
      }
      // column ends: more listings under the ad slots
      for (const [cx, cy] of [[190, 0], [190, 400]]) for (let i = 0; i < 4; i++) listingLine(x, cx - 165, cy + i * 25, 330, r, { th: 6, endBar: true });
      age(x, DIR.w, DIR.h, 74, 0.1);
    },
  });
}
function icon(x, kind, cx, cy, s, seed) {
  x.save(); x.translate(cx, cy); x.scale(s, s);
  x.fillStyle = C.ink; x.strokeStyle = C.ink; x.lineCap = 'round'; x.lineJoin = 'round';
  if (kind === 'loaf') {
    x.beginPath(); x.moveTo(-42, 18); x.bezierCurveTo(-48, -24, -20, -34, 0, -32); x.bezierCurveTo(24, -34, 50, -24, 42, 18); x.closePath(); x.fill();
    x.strokeStyle = C.yellow; x.lineWidth = 4; for (const k of [-18, 0, 18]) { x.beginPath(); x.moveTo(k - 8, -12); x.lineTo(k + 6, -24); x.stroke(); }
  } else if (kind === 'wrench') {
    x.lineWidth = 13; x.beginPath(); x.moveTo(-30, 30); x.lineTo(16, -16); x.stroke();
    x.beginPath(); x.arc(24, -24, 20, 0, TAU); x.fill();
    x.fillStyle = C.white; x.beginPath(); x.moveTo(24, -24); x.lineTo(50, -40); x.lineTo(40, -52); x.closePath(); x.fill();
    x.fillStyle = C.ink; x.beginPath(); x.arc(-30, 30, 8, 0, TAU); x.fill();
  } else if (kind === 'scissors') {
    x.lineWidth = 7; x.beginPath(); x.arc(-26, 20, 13, 0, TAU); x.stroke(); x.beginPath(); x.arc(26, 20, 13, 0, TAU); x.stroke();
    x.lineWidth = 8; x.beginPath(); x.moveTo(-16, 10); x.lineTo(22, -40); x.moveTo(16, 10); x.lineTo(-22, -40); x.stroke();
  } else if (kind === 'apple') {
    x.beginPath(); x.moveTo(0, -18); x.bezierCurveTo(-46, -40, -50, 30, -10, 34); x.lineTo(10, 34); x.bezierCurveTo(50, 30, 46, -40, 0, -18); x.fill();
    x.lineWidth = 5; x.beginPath(); x.moveTo(0, -18); x.lineTo(4, -36); x.stroke();
    x.beginPath(); x.ellipse(16, -34, 12, 6, -0.4, 0, TAU); x.fill();
  }
  x.restore();
}
export function adBox(kind, seed) { // a display ad: thick rule box, icon, a bold greeked name and lines (no numbers)
  return sheet({
    w: 332, h: 176, tile: kind === 'scissors' ? 'white' : 'dir', seed, torn: '', blur: 3.5, pad: 22, draw: (x) => {
      x.strokeStyle = C.ink; x.lineWidth = 7; x.strokeRect(-160, -82, 320, 164);
      x.lineWidth = 2; x.strokeRect(-150, -72, 300, 144);
      x.save(); x.beginPath(); x.rect(-140, -62, 104, 124); x.clip();
      x.fillStyle = kind === 'scissors' ? tilePattern(x, 'dir', seed) : tilePattern(x, 'white', seed); x.fillRect(-140, -62, 104, 124);
      halftone(x, [-140, -62, -36, 62], (px, py) => 0.05 + 0.18 * clamp((py + 62) / 124), { step: 5 });
      x.restore();
      icon(x, kind, -88, 2, 1.0, seed);
      x.fillStyle = C.ink; x.fillRect(-26, -50, 130 + (seed % 3) * 14, 18);
      textBars(x, -26, -16, 156, 3, { lh: 16, th: 6, seed: seed + 3, col: 'rgba(29,26,23,0.6)', ragged: false });
      x.fillStyle = C.ink; x.fillRect(-26, 40, 90, 12);
    },
  });
}
export function stackSide(w, maxT, seed) { // the visible side of the growing book (page edges), drawn up to a thickness
  const c = mk(w * getR(), maxT * getR()), x = c.getContext('2d');
  x.scale(getR(), getR());
  x.fillStyle = tilePattern(x, 'dirDeep', seed); x.fillRect(0, 0, w, maxT);
  const r = rng(seed);
  for (let y = 0; y < maxT; y += 2.2 + r() * 1.4) { x.fillStyle = `rgba(110,75,10,${0.18 + r() * 0.25})`; x.fillRect(0, y, w, 0.9); }
  return c;
}
export function gentBust(seed = 81) {
  return piece({ w: 390, h: 540, pad: 30, blur: 5, paint: (x) => { x.translate(0, 30); paintBust(x, 'gent', { seed, tile: 'cream' }); } });
}
export function plainBust(seed = 82) {
  return piece({ w: 390, h: 540, pad: 30, blur: 5, paint: (x) => { x.translate(0, 30); paintBust(x, 'plain', { seed, tile: 'white', ink: '#20304f' }); } });
}

// ------------------------------------------------------------------ pages of the book (full frame backgrounds, no shadow)
export function bookPage(seed, { w = 1200, h = 2600, faint = 0.16, night = false } = {}) {
  const R = getR();
  const c = mk(w * R, h * R), x = c.getContext('2d');
  x.setTransform(R, 0, 0, R, c.width / 2, c.height / 2);
  x.fillStyle = tilePattern(x, night ? 'night' : 'dir', seed); x.fillRect(-w / 2, -h / 2, w, h);
  const r = rng(seed);
  x.globalAlpha = faint;
  for (let c2 = 0; c2 < Math.floor((w - 150) / 262); c2++) for (let i = 0; i < 104; i++) listingLine(x, -w / 2 + 110 + c2 * 262, -h / 2 + 40 + i * 24.5, 236, r, { th: 5, endBar: true });
  x.globalAlpha = 1;
  // the gutter: the page curves into the binding on the left
  const g = x.createLinearGradient(-w / 2, 0, -w / 2 + 150, 0);
  g.addColorStop(0, 'rgba(60,35,0,0.55)'); g.addColorStop(0.35, 'rgba(90,60,5,0.18)'); g.addColorStop(0.7, 'rgba(255,240,190,0.10)'); g.addColorStop(1, 'rgba(255,240,190,0)');
  x.fillStyle = g; x.fillRect(-w / 2, -h / 2, 150, h);
  age(x, w, h, seed, 0.14);
  return { img: c, w, h };
}

// ------------------------------------------------------------------ station C: a century on every doorstep
export const ROW = { w: 820, h: 440, doors: [-300, -100, 100, 300], step: 168 };
export function rowHouses(seed = 91) {
  return sheet({
    w: ROW.w, h: ROW.h, tile: 'sky', seed, torn: 't', amp: 6, blur: 6, draw: (x) => {
      const tiles = ['brick', 'sage', 'cream', 'brick'];
      ROW.doors.forEach((dx, k) => {
        const hw = 196, top = -150 + (k % 2) * 30;
        const body = new Path2D(); body.rect(dx - hw / 2, top, hw, 220 - top);
        x.fillStyle = tilePattern(x, tiles[k], seed + k); x.fill(body);
        x.save(); x.clip(body); halftone(x, [dx - hw / 2, top, dx + hw / 2, 220], (px) => 0.08 + 0.3 * clamp((px - dx + hw / 2) / hw) ** 2, { step: 6, col: '#2a1a12' }); x.restore();
        // roof
        x.fillStyle = '#2b2622';
        if (k % 2 === 0) { x.beginPath(); x.moveTo(dx - hw / 2 - 8, top); x.lineTo(dx, top - 70); x.lineTo(dx + hw / 2 + 8, top); x.closePath(); x.fill(); }
        else { x.fillRect(dx - hw / 2 - 6, top - 22, hw + 12, 22); }
        // windows
        for (const [wx, wy] of [[-52, top + 50], [52, top + 50]]) {
          x.fillStyle = '#3a4a5c'; x.fillRect(dx + wx - 26, wy, 52, 64);
          x.strokeStyle = C.white; x.lineWidth = 5; x.strokeRect(dx + wx - 26, wy, 52, 64);
          x.beginPath(); x.moveTo(dx + wx, wy); x.lineTo(dx + wx, wy + 64); x.moveTo(dx + wx - 26, wy + 32); x.lineTo(dx + wx + 26, wy + 32); x.stroke();
        }
        // door and step
        x.fillStyle = ['#2f4a3a', '#6a2a22', '#22344f', '#3b3026'][k]; x.fillRect(dx - 30, 60, 60, 108);
        x.strokeStyle = 'rgba(255,255,255,0.18)'; x.lineWidth = 2; x.strokeRect(dx - 22, 70, 44, 40); x.strokeRect(dx - 22, 118, 44, 40);
        x.fillStyle = '#c9a24a'; x.beginPath(); x.arc(dx + 20, 118, 4, 0, TAU); x.fill();
        x.fillStyle = tilePattern(x, 'news', seed + 9); x.fillRect(dx - 52, ROW.step, 104, 18); x.fillRect(dx - 64, ROW.step + 18, 128, 18);
        x.fillStyle = 'rgba(30,20,10,0.25)'; x.fillRect(dx - 52, ROW.step + 15, 104, 3);
      });
      x.fillStyle = tilePattern(x, 'news', seed + 11); x.fillRect(-410, ROW.step + 36, 820, 40);
      x.fillStyle = 'rgba(30,20,10,0.2)'; x.fillRect(-410, ROW.step + 36, 820, 4);
    },
  });
}
export function smallBook(seed = 95) { // a thick closed directory seen from the front, lying flat
  return piece({
    w: 96, h: 34, pad: 10, blur: 2.5, paint: (x) => {
      x.fillStyle = tilePattern(x, 'dirDeep', seed); x.fillRect(-48, -17, 96, 34);
      x.fillStyle = 'rgba(110,75,10,0.45)'; for (let y = -10; y < 15; y += 2.5) x.fillRect(-46, y, 92, 0.8);
      x.fillStyle = tilePattern(x, 'dir', seed + 1); x.fillRect(-48, -17, 96, 7);
      x.fillStyle = C.ink; x.fillRect(-48, -17, 10, 34);
    },
  });
}
export const SHOPS = { w: 760, h: 300, xs: [-250, 0, 250] };
export function shopRow(lit, seed = 101) {
  return piece({
    w: SHOPS.w, h: SHOPS.h, pad: 30, blur: 5, paint: (x) => {
      const kinds = ['loaf', 'wrench', 'scissors'], tiles = ['cream', 'brick', 'sage'];
      SHOPS.xs.forEach((cx, k) => {
        if (!lit) {
          const body = new Path2D(); body.rect(cx - 116, -120, 232, 260);
          x.fillStyle = tilePattern(x, tiles[k], seed + k); x.fill(body);
          x.save(); x.clip(body); halftone(x, [cx - 116, -120, cx + 116, 140], (px) => 0.08 + 0.28 * clamp((px - cx + 116) / 232), { step: 6, col: '#2a1a12' }); x.restore();
          x.fillStyle = '#2b2622'; x.fillRect(cx - 124, -140, 248, 24);
          // sign board with the trade icon
          x.fillStyle = tilePattern(x, 'dir', seed + 5 + k); x.fillRect(-70 + cx, -108, 140, 54);
          x.strokeStyle = C.ink; x.lineWidth = 3; x.strokeRect(-66 + cx, -104, 132, 46);
          icon(x, kinds[k], cx, -81, 0.5, seed);
          // awning
          for (let s = 0; s < 6; s++) { x.fillStyle = s % 2 ? tilePattern(x, 'white', seed + 7) : tilePattern(x, k === 1 ? 'sage' : 'hot', seed + 8); x.beginPath(); x.moveTo(cx - 110 + s * 37, -44); x.lineTo(cx - 73 + s * 37, -44); x.lineTo(cx - 73 + s * 37, -12); x.arc(cx - 91.5 + s * 37, -12, 18.5, 0, Math.PI); x.closePath(); x.fill(); }
        }
        // window and door: dark, or lit warm
        const win = [cx - 100, 8, 120, 110], door = [cx + 34, 0, 58, 140];
        if (lit) {
          for (const [a, b, c, d] of [win, door]) {
            const g = x.createRadialGradient(a + c / 2, b + d / 2, 4, a + c / 2, b + d / 2, Math.max(c, d));
            g.addColorStop(0, '#fff2b8'); g.addColorStop(1, '#f0b23a'); x.fillStyle = g; x.fillRect(a, b, c, d);
          }
          x.fillStyle = 'rgba(29,26,23,0.55)'; x.beginPath(); x.ellipse(cx - 40, 76, 16, 19, 0, 0, TAU); x.fill(); x.beginPath(); x.ellipse(cx - 40, 118, 28, 26, 0, Math.PI, TAU); x.fill();
        } else {
          x.fillStyle = '#26221e'; x.fillRect(...win); x.fillRect(...door);
        }
        x.strokeStyle = tilePattern(x, 'news', seed + 9 + k); x.lineWidth = 7; x.strokeRect(...win); x.strokeRect(...door);
      });
      if (!lit) { x.fillStyle = tilePattern(x, 'news', seed + 20); x.fillRect(-380, 140, 760, 26); }
    },
  });
}

// ------------------------------------------------------------------ station D: the doorstep, the book left in its bag
export function porch(seed = 111) {
  const R = getR(), w = 2000, h = 3300;
  const c = mk(w * R, h * R), x = c.getContext('2d');
  x.setTransform(R, 0, 0, R, c.width / 2, c.height / 2);
  // clapboard wall
  x.fillStyle = tilePattern(x, 'sky', seed); x.fillRect(-w / 2, -h / 2, w, h);
  for (let y = -h / 2; y < 260; y += 46) { x.fillStyle = 'rgba(30,45,60,0.22)'; x.fillRect(-w / 2, y + 40, w, 6); x.fillStyle = 'rgba(255,255,255,0.18)'; x.fillRect(-w / 2, y + 46, w, 3); }
  halftone(x, [-w / 2, -h / 2, w / 2, 260], (px, py) => 0.04 + 0.16 * clamp((px + w / 2) / w) ** 2, { step: 8, col: '#24384d' });
  // door
  const door = new Path2D(); door.rect(-250, -760, 500, 1020);
  x.fillStyle = tilePattern(x, 'sage', seed + 1); x.fill(door);
  x.save(); x.clip(door);
  x.fillStyle = 'rgba(30,60,40,0.55)'; x.fillRect(-250, -760, 500, 1020);
  for (const [px, py, pw, ph] of [[-200, -700, 180, 380], [20, -700, 180, 380], [-200, -260, 180, 460], [20, -260, 180, 460]]) {
    x.strokeStyle = 'rgba(10,25,15,0.5)'; x.lineWidth = 10; x.strokeRect(px, py, pw, ph);
    x.strokeStyle = 'rgba(200,230,200,0.16)'; x.lineWidth = 3; x.strokeRect(px + 6, py + 6, pw - 12, ph - 12);
  }
  halftone(x, [-250, -760, 250, 260], (px) => 0.1 + 0.35 * clamp((px + 250) / 500) ** 1.6, { step: 7, col: '#0e1f14' });
  x.restore();
  x.fillStyle = '#2b2622'; x.fillRect(-286, -800, 572, 44); x.fillRect(-286, -760, 36, 1020); x.fillRect(250, -760, 36, 1020);
  // brass knob and mail slot
  x.fillStyle = '#c9a24a'; x.beginPath(); x.arc(176, -140, 24, 0, TAU); x.fill();
  x.fillStyle = 'rgba(255,240,190,0.7)'; x.beginPath(); x.arc(168, -148, 8, 0, TAU); x.fill();
  x.fillStyle = '#b08d3a'; x.fillRect(-90, -380, 180, 34); x.fillStyle = '#2b2622'; x.fillRect(-76, -370, 152, 12);
  // porch boards
  x.fillStyle = tilePattern(x, 'wood', seed + 2); x.fillRect(-w / 2, 260, w, h / 2 - 260);
  for (let y = 260; y < h / 2; y += 70) { x.fillStyle = 'rgba(40,20,8,0.45)'; x.fillRect(-w / 2, y, w, 4); x.fillStyle = 'rgba(255,220,170,0.12)'; x.fillRect(-w / 2, y + 4, w, 3); }
  x.fillStyle = 'rgba(40,20,8,0.35)'; x.fillRect(-w / 2, 254, w, 10);
  // coir doormat
  const mat = new Path2D(); mat.roundRect(-330, 300, 660, 420, 14);
  x.fillStyle = '#9b7442'; x.fill(mat);
  x.save(); x.clip(mat); const r = rng(seed + 3);
  for (let i = 0; i < 5200; i++) { x.strokeStyle = r() < 0.5 ? 'rgba(60,35,12,0.45)' : 'rgba(230,190,130,0.35)'; x.lineWidth = 1.4; const px = -330 + r() * 660, py = 300 + r() * 420; x.beginPath(); x.moveTo(px, py); x.lineTo(px + (r() - 0.5) * 7, py + (r() - 0.5) * 7); x.stroke(); }
  x.restore();
  x.strokeStyle = '#4a3014'; x.lineWidth = 14; x.stroke(mat);
  return { img: c, w, h };
}
export function bigBook(seed = 121, bag = true) { // the thick directory, closed, top down with its page edges, in a plastic bag
  return piece({
    w: 560, h: 420, pad: 40, blur: 8, paint: (x) => {
      // side (page edges) below the cover for thickness
      const side = new Path2D(); side.moveTo(-250, 150); side.lineTo(250, 150); side.lineTo(262, 196); side.lineTo(-238, 196); side.closePath();
      x.fillStyle = tilePattern(x, 'dirDeep', seed); x.fill(side);
      x.save(); x.clip(side); for (let y = 150; y < 196; y += 3) { x.fillStyle = 'rgba(110,75,10,0.35)'; x.fillRect(-260, y, 540, 1); } x.restore();
      const rs = new Path2D(); rs.moveTo(250, -170); rs.lineTo(262, -124); rs.lineTo(262, 196); rs.lineTo(250, 150); rs.closePath();
      x.fillStyle = tilePattern(x, 'dirDeep', seed + 1); x.fill(rs);
      // cover: plain yellow with abstract black bands, no words, no marks
      const cov = new Path2D(); cov.rect(-250, -170, 500, 320);
      x.fillStyle = tilePattern(x, 'dir', seed + 2); x.fill(cov);
      x.save(); x.clip(cov);
      x.fillStyle = C.ink; x.fillRect(-250, -170, 500, 54); x.fillRect(-250, 112, 500, 16);
      textBars(x, -210, -60, 300, 3, { lh: 22, th: 12, seed: seed + 3, col: 'rgba(29,26,23,0.75)', ragged: false });
      x.fillStyle = 'rgba(29,26,23,0.22)'; x.fillRect(80, -70, 130, 150);
      halftone(x, [80, -70, 210, 80], (px, py) => 0.15 + 0.35 * clamp((py + 70) / 150), { step: 5 });
      halftone(x, [-250, -170, 250, 150], (px, py) => 0.03 + 0.1 * clamp((px + py) / 600 + 0.4), { step: 7, col: '#7a5a08' });
      x.restore();
      if (bag) { // plastic delivery bag: sheen, creases and a twisted knot at the right
        const b = new Path2D(); b.moveTo(-272, -192); b.lineTo(262, -196); b.quadraticCurveTo(300, 0, 284, 214); b.lineTo(-262, 218); b.quadraticCurveTo(-290, 0, -272, -192); b.closePath();
        x.fillStyle = 'rgba(235,242,248,0.22)'; x.fill(b);
        x.save(); x.clip(b);
        const r = rng(seed + 9);
        for (let i = 0; i < 9; i++) { x.strokeStyle = `rgba(255,255,255,${0.25 + r() * 0.3})`; x.lineWidth = 3 + r() * 9; x.beginPath(); const sx = -260 + r() * 500, sy = -190 + r() * 380; x.moveTo(sx, sy); x.quadraticCurveTo(sx + 40 + r() * 80, sy + (r() - 0.5) * 60, sx + 90 + r() * 120, sy + (r() - 0.5) * 120); x.stroke(); }
        x.restore();
        x.strokeStyle = 'rgba(255,255,255,0.55)'; x.lineWidth = 3; x.stroke(b);
        x.fillStyle = 'rgba(235,242,248,0.6)'; x.beginPath(); x.moveTo(280, -10); x.lineTo(330, -40); x.lineTo(336, 30); x.closePath(); x.fill();
        x.strokeStyle = 'rgba(255,255,255,0.7)'; x.stroke();
      }
    },
  });
}
export function leaf(seed, col = '#c4572a') {
  return piece({
    w: 90, h: 60, pad: 10, blur: 2, paint: (x) => {
      const p = new Path2D(); p.moveTo(-42, 0); p.bezierCurveTo(-20, -30, 20, -30, 42, 0); p.bezierCurveTo(20, 30, -20, 30, -42, 0); p.closePath();
      x.fillStyle = col; x.fill(p);
      x.save(); x.clip(p); halftone(x, [-44, -30, 44, 30], (px, py) => 0.1 + 0.3 * clamp((px + py) / 80 + 0.5), { step: 4.5, col: '#5a200c' }); x.restore();
      x.strokeStyle = 'rgba(60,20,5,0.6)'; x.lineWidth = 2.5; x.beginPath(); x.moveTo(-46, 0); x.lineTo(40, 0); x.stroke();
    },
  });
}
// a generic hand cut-out (wrist at the bottom), open and reaching, or holding a phone
function handPaths() {
  const palm = new Path2D(); palm.roundRect(-48, -40, 96, 104, 34);
  const fingers = new Path2D();
  [[-36, 64], [-12, 78], [12, 74], [36, 60]].forEach(([fx, L]) => fingers.roundRect(fx - 11, -40 - L, 22, L + 20, 11));
  const thumb = new Path2D(); thumb.ellipse(-62, -2, 16, 40, -0.7, 0, TAU);
  return { palm, fingers, thumb };
}
export function hand(kind, seed = 131) {
  return piece({
    w: 300, h: 560, pad: 30, blur: 5, paint: (x) => {
      x.save(); x.translate(0, 60);
      const sleeve = new Path2D(); sleeve.moveTo(-70, 60); sleeve.lineTo(70, 60); sleeve.lineTo(84, 260); sleeve.lineTo(-84, 260); sleeve.closePath();
      x.fillStyle = tilePattern(x, kind === 'phone' ? 'brick' : 'night', seed); x.fill(sleeve);
      x.save(); x.clip(sleeve); halftone(x, [-90, 60, 90, 260], (px) => 0.15 + 0.4 * clamp((px + 84) / 168), { step: 6, col: '#120c08' }); x.restore();
      x.fillStyle = tilePattern(x, 'white', seed + 1); x.fillRect(-72, 52, 144, 22);
      const { palm, fingers, thumb } = handPaths();
      const skin = '#d9a77c';
      if (kind === 'phone') {
        x.fillStyle = skin; x.fill(palm); x.fill(thumb);
        x.save(); const cl = new Path2D(); cl.addPath(palm); cl.addPath(thumb); x.clip(cl); halftone(x, [-90, -60, 60, 70], (px, py) => 0.1 + 0.4 * clamp((px + py) / 200 + 0.5), { step: 5, col: '#6b3a1c' }); x.restore();
        // the phone held upright
        x.fillStyle = '#17151a'; x.beginPath(); x.roundRect(-62, -230, 124, 236, 18); x.fill();
        x.fillStyle = '#0b0a0d'; x.beginPath(); x.roundRect(-52, -218, 104, 206, 10); x.fill();
        // fingers wrapped round the right edge, thumb over the left
        x.fillStyle = skin; for (let k = 0; k < 4; k++) { x.beginPath(); x.roundRect(48, -150 + k * 34, 30, 28, 13); x.fill(); }
        x.beginPath(); x.ellipse(-60, -60, 14, 34, 0.5, 0, TAU); x.fill();
      } else {
        x.fillStyle = skin; x.fill(palm); x.fill(fingers); x.fill(thumb);
        x.save(); const cl = new Path2D(); cl.addPath(palm); cl.addPath(fingers); cl.addPath(thumb); x.clip(cl);
        halftone(x, [-90, -130, 60, 70], (px, py) => 0.08 + 0.38 * clamp((px + py) / 200 + 0.5), { step: 5, col: '#6b3a1c' }); x.restore();
        x.strokeStyle = 'rgba(107,58,28,0.6)'; x.lineWidth = 2; for (const fx of [-24, 0, 24]) { x.beginPath(); x.moveTo(fx, -40); x.lineTo(fx, -10); x.stroke(); }
      }
      x.restore();
    },
  });
}
export function phoneGlow() { // the lit screen of the phone in the hand (laid over it with alpha)
  return piece({
    w: 104, h: 206, pad: 60, blur: 1, paint: (x) => {
      const g = x.createRadialGradient(0, 0, 10, 0, 0, 170); g.addColorStop(0, 'rgba(190,220,255,0.55)'); g.addColorStop(1, 'rgba(190,220,255,0)');
      x.fillStyle = g; x.fillRect(-112, -163, 224, 326);
      x.fillStyle = '#dfeaf7'; x.beginPath(); x.roundRect(-52, -103, 104, 206, 10); x.fill();
      x.fillStyle = 'rgba(40,60,100,0.35)'; for (let k = 0; k < 6; k++) { x.beginPath(); x.roundRect(-40, -84 + k * 30, 80 - (k % 3) * 14, 16, 5); x.fill(); }
    },
  });
}

// ------------------------------------------------------------------ station F: today's phone book
export const BP = { w: 470, h: 880, sw: 420, sh: 760, sy: -392 };
export function bigPhone(seed = 141) {
  return piece({
    w: BP.w, h: BP.h, pad: 40, blur: 9, paint: (x) => {
      const body = new Path2D(); body.roundRect(-BP.w / 2, -BP.h / 2, BP.w, BP.h, 60);
      x.fillStyle = tilePattern(x, 'black', seed); x.fill(body);
      x.strokeStyle = 'rgba(255,255,255,0.14)'; x.lineWidth = 4; x.save(); x.clip(body); x.stroke(body); x.restore();
      x.fillStyle = tilePattern(x, 'white', seed + 1); x.beginPath(); x.roundRect(-BP.sw / 2, BP.sy, BP.sw, BP.sh, 30); x.fill();
      x.fillStyle = '#0d0c0f'; x.beginPath(); x.roundRect(-46, -BP.h / 2 + 16, 92, 20, 10); x.fill();
    },
  });
}
export function searchBar(seed = 151) {
  return piece({
    w: 380, h: 70, pad: 14, blur: 2.5, paint: (x) => {
      x.fillStyle = tilePattern(x, 'white', seed); x.beginPath(); x.roundRect(-190, -35, 380, 70, 35); x.fill();
      x.strokeStyle = C.ink; x.lineWidth = 4; x.stroke();
      x.lineWidth = 5; x.beginPath(); x.arc(-150, -4, 14, 0, TAU); x.stroke(); x.beginPath(); x.moveTo(-140, 6); x.lineTo(-128, 18); x.stroke();
    },
  });
}
export function resultRow(seed) {
  return sheet({
    w: 380, h: 96, tile: 'news', seed, torn: '', blur: 3, pad: 18, draw: (x) => {
      x.save(); x.beginPath(); x.rect(-176, -36, 80, 72); x.clip();
      x.fillStyle = 'rgba(40,34,28,0.25)'; x.fillRect(-176, -36, 80, 72);
      halftone(x, [-176, -36, -96, 36], (px, py) => 0.12 + 0.3 * clamp((py + 36) / 72), { step: 4.5 });
      x.restore();
      textBars(x, -80, -22, 200, 1, { th: 10, lh: 16, seed: seed + 3, col: 'rgba(40,34,28,0.5)', ragged: false });
      textBars(x, -80, 2, 240, 2, { th: 6, lh: 13, seed: seed + 4, col: 'rgba(40,34,28,0.38)' });
    },
  });
}
// a feature card for the phone screen: icon at the left, the narration's words at the right
export function featureCard(kind, label, seed, { tile = 'white', label2 = null } = {}) {
  return sheet({
    w: 390, h: 140, tile, seed, torn: '', blur: 3.5, pad: 22, draw: (x) => {
      x.strokeStyle = C.ink; x.lineWidth = 5; x.strokeRect(-191, -66, 382, 132);
      const ix = -126;
      x.save(); x.translate(ix, 0);
      x.lineCap = 'round'; x.lineJoin = 'round';
      if (kind === 'web') { // a browser window with speed lines
        x.fillStyle = C.ink; x.fillRect(-48, -40, 96, 18); x.strokeStyle = C.ink; x.lineWidth = 4; x.strokeRect(-48, -40, 96, 80);
        x.fillStyle = tilePattern(x, 'dir', seed); x.fillRect(-40, -14, 80, 26); x.fillStyle = 'rgba(29,26,23,0.55)'; x.fillRect(-40, 18, 52, 6); x.fillRect(-40, 28, 36, 5);
        x.strokeStyle = C.hot; x.lineWidth = 5; for (const [y, L] of [[-24, 26], [0, 38], [24, 22]]) { x.beginPath(); x.moveTo(-58, y); x.lineTo(-58 - L, y); x.stroke(); }
      } else if (kind === 'profile') { // a profile card: pin, shop photo, lines
        x.fillStyle = 'rgba(29,26,23,0.18)'; x.fillRect(-50, -44, 100, 56);
        halftone(x, [-50, -44, 50, 12], (px, py) => 0.1 + 0.4 * clamp((py + 44) / 56), { step: 4.5 });
        x.fillStyle = C.ink; x.fillRect(-50, 20, 70, 8); x.fillStyle = 'rgba(29,26,23,0.5)'; x.fillRect(-50, 34, 92, 5);
        const p = new Path2D(); p.moveTo(30, 14); p.bezierCurveTo(16, -4, 6, -14, 6, -28); p.arc(30, -28, 24, Math.PI, 0); p.bezierCurveTo(54, -14, 44, -4, 30, 14); p.closePath();
        x.fillStyle = C.hot; x.fill(p); x.fillStyle = C.white; x.beginPath(); x.arc(30, -28, 9, 0, TAU); x.fill();
      } else if (kind === 'review') { // a message bubble with empty stars, sent
        const b = new Path2D(); b.roundRect(-52, -40, 104, 64, 16); b.moveTo(-30, 22); b.lineTo(-40, 44); b.lineTo(-10, 22);
        x.fillStyle = tilePattern(x, 'dir', seed); x.fill(b); x.strokeStyle = C.ink; x.lineWidth = 4; x.stroke(b);
        x.lineWidth = 2.6;
        for (let k = 0; k < 5; k++) { const cx = -36 + k * 18, cy = -8; x.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? 3.2 : 7.5; i ? x.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr) : x.moveTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); } x.closePath(); x.stroke(); }
      } else if (kind === 'answer') { // a handset with sound arcs
        x.fillStyle = C.ink; x.save(); x.rotate(-0.6); x.beginPath(); x.roundRect(-14, -46, 28, 92, 12); x.fill(); x.beginPath(); x.ellipse(0, -44, 22, 13, 0, 0, TAU); x.fill(); x.beginPath(); x.ellipse(0, 44, 22, 13, 0, 0, TAU); x.fill(); x.restore();
        x.strokeStyle = C.ink; x.lineWidth = 4; for (const rr of [20, 34]) { x.beginPath(); x.arc(16, -20, rr, -1.2, 0.1); x.stroke(); }
      }
      x.restore();
      x.fillStyle = C.ink; x.textAlign = 'left'; x.textBaseline = 'middle';
      const s = fit(x, label, '600 $px KOswald', 40, 236);
      x.font = `600 ${s}px KOswald`;
      x.fillText(label, -60, label2 ? -18 : (kind === 'profile' ? -16 : 0));
      if (label2) { const s2 = fit(x, label2, '600 $px KOswald', 40, 236); x.font = `600 ${Math.min(s, s2)}px KOswald`; x.fillText(label2, -60, 26); }
    },
  });
}
export function ticket() {
  return piece({
    w: 214, h: 96, pad: 18, blur: 3, paint: (x) => {
      const p = new Path2D(); p.rect(-107, -48, 214, 96);
      for (let k = -36; k <= 36; k += 18) { p.moveTo(-107 + 7, k); p.arc(-107, k, 7, 0, TAU); }
      x.fillStyle = tilePattern(x, 'dir', 241); x.fill(p, 'evenodd');
      x.strokeStyle = C.ink; x.lineWidth = 3; x.strokeRect(-100, -42, 200, 84);
      x.setLineDash([5, 5]); x.strokeStyle = 'rgba(29,26,23,0.45)'; x.lineWidth = 2; x.beginPath(); x.moveTo(-76, -40); x.lineTo(-76, 40); x.stroke(); x.setLineDash([]);
      printText(x, 'Booked', 18, 4, '700 50px KOswald', C.ink, { base: 'middle' });
    },
  });
}
export function nightSheet() {
  return sheet({
    w: 980, h: 640, tile: 'night', seed: 171, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      const r = rng(172);
      x.fillStyle = 'rgba(240,235,215,0.22)';
      for (let i = 0; i < 160; i++) { x.beginPath(); x.arc(-490 + r() * 980, -320 + r() * 640, 0.8 + r() * 1.8, 0, TAU); x.fill(); }
    },
  });
}
export function moon() {
  return piece({
    w: 160, h: 160, pad: 20, blur: 4, paint: (x) => {
      x.fillStyle = tilePattern(x, 'cream', 181); x.beginPath(); x.arc(0, 0, 74, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.arc(0, 0, 74, 0, TAU); x.clip();
      halftone(x, [-80, -80, 80, 80], (px, py) => 0.05 + 0.32 * clamp((px + py) / 160 + 0.4) ** 2, { step: 5.5 });
      x.fillStyle = 'rgba(29,26,23,0.16)';
      for (const [cx, cy, cr] of [[-20, -18, 14], [22, 12, 10], [-6, 30, 8], [30, -30, 7]]) { x.beginPath(); x.arc(cx, cy, cr, 0, TAU); x.fill(); }
      x.restore();
    },
  });
}
export function sun() {
  return piece({
    w: 200, h: 200, pad: 20, blur: 4, paint: (x) => {
      x.fillStyle = tilePattern(x, 'dirDeep', 191);
      x.beginPath(); for (let k = 0; k < 24; k++) { const a = k / 24 * TAU, rr = k % 2 ? 70 : 98; k ? x.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : x.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); } x.closePath(); x.fill();
      x.fillStyle = tilePattern(x, 'hot', 192); x.beginPath(); x.arc(0, 0, 60, 0, TAU); x.fill();
      x.save(); x.beginPath(); x.arc(0, 0, 60, 0, TAU); x.clip(); halftone(x, [-60, -60, 60, 60], (px, py) => 0.08 + 0.3 * clamp((px + py) / 120 + 0.5), { step: 5, col: '#8f2410' }); x.restore();
    },
  });
}
export function lockCard() {
  return sheet({ w: 640, h: 410, tile: 'white', seed: 251, torn: '', blur: 8, draw: (x) => { x.fillStyle = 'rgba(255,255,255,0.4)'; x.fillRect(-320, -205, 640, 410); } });
}

// ------------------------------------------------------------------ decor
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
export function oldScrap(seed, w = 620, h = 760) { // loose period paper on the blotter
  return sheet({
    w, h, tile: 'cream', seed, torn: 'trbl', amp: 7, blur: 6, draw: (x) => {
      age(x, w, h, seed, 0.3);
      const r = rng(seed);
      for (let i = 0; i < Math.floor((h - 80) / 30); i++) listingLine(x, -w / 2 + 40, -h / 2 + 50 + i * 30, w - 80, r, { col: 'rgba(32,26,20,0.55)' });
    },
  });
}
export function pen(seed = 311) { // a fountain pen lying on the blotter
  return piece({
    w: 560, h: 60, pad: 20, blur: 4, paint: (x) => {
      x.fillStyle = '#141216'; x.beginPath(); x.roundRect(-240, -20, 360, 40, 20); x.fill();
      x.fillStyle = '#c9a24a'; x.fillRect(60, -20, 14, 40); x.fillRect(-200, -22, 120, 6);
      x.fillStyle = '#2a2730'; x.beginPath(); x.moveTo(120, -16); x.lineTo(230, 0); x.lineTo(120, 16); x.closePath(); x.fill();
      x.fillStyle = '#c9a24a'; x.beginPath(); x.moveTo(200, -6); x.lineTo(262, 0); x.lineTo(200, 6); x.closePath(); x.fill();
      x.fillStyle = 'rgba(255,255,255,0.22)'; x.fillRect(-230, -12, 330, 5);
    },
  });
}
