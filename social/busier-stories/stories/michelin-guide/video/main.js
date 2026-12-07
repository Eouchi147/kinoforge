// "The free red guide" (the Michelin Guide, 1900 to 1926): motion graphics in canvas 2D.
// Visual grammar: one long road map. Every beat is a stop on the same sheet and the camera travels down the road
// from stop to stop (no wipes, no cuts); the last stop is the night sheet of the same map. The wheel is the main
// shape: a tire, a plate, the ring of the Busier mark. Every cue is a word lookup in ../timeline.json.
import {
  c, C, setCtx, setSC, clamp, lerp, P, E, spring, dsin, smooth, rng, rgba, rr, shadow, font, txt, tw,
  maskWord, ring, disc, rays, makeBurst, drawBurst, odoDigit,
} from './kit.js';

const q = new URLSearchParams(location.search);
const WIDTH = +(q.get('w') || 1080), HEIGHT = +(q.get('h') || 1920);
const canvas = document.createElement('canvas');
canvas.width = WIDTH; canvas.height = HEIGHT;
document.body.appendChild(canvas);
setCtx(canvas.getContext('2d'));
const S0 = WIDTH / 1080;
const H = 2300;            // world distance from one stop to the next
const NB = 7 * H - 190;    // where the day sheet ends and the night sheet begins
let K = null, TL = null;

// ------------------------------------------------------------------ timeline keys (looked up by word, never by second)
const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
function buildKeys(tl) {
  const W = (t0, beat, n = 0) => {
    const m = tl.words.filter((w) => w.beat === beat && norm(w.w) === norm(t0));
    if (!m[n]) throw new Error(`TIMELINE: word not found: "${t0}" (#${n}) in beat ${beat}`);
    return m[n];
  };
  const s = (a, b, n) => W(a, b, n).start;
  if (tl.beats.length !== 8) throw new Error('TIMELINE: expected 8 beats');
  const k = { b: tl.beats.map((b) => b.start), dur: tl.duration };
  Object.assign(k, {
    michelin0: s('michelin', 0, 0), stars0: s('stars', 0), restaurants0: s('restaurants', 0), michelin1: s('michelin', 0, 1),
    makes: s('makes', 0), tires0: s('tires', 0), started: s('started', 0), france0: s('france', 0), y1900: s('1900', 0),
    france1: s('france', 1), fewer: s('fewer', 1), n3000: s('3000', 1), cars1: s('cars', 1, 0), few1: s('few', 1, 0),
    few1b: s('few', 1, 1), tires1: s('tires', 1),
    gave2: s('gave', 2), reason: s('reason', 2), drive: s('drive', 2), small: s('small', 2), red2: s('red', 2), guide2: s('guide', 2),
    maps: s('maps', 2), how: s('how', 2), where0: s('where', 2, 0), where1: s('where', 2, 1), sleep: s('sleep', 2),
    printed: s('printed', 3), n35000: s('35000', 3), copies: s('copies', 3), gave3: s('gave', 3), away: s('away', 3),
    twenty: s('twenty', 4), later: s('later', 4), as4: s('as', 4), one4: s('one', 4), found: s('found', 4),
    guides4: s('guides', 4), propping: s('propping', 4), workbench: s('workbench', 4),
    y1920: s('1920', 5), put: s('put', 5), price: s('price', 5), seven: s('7', 5), in5b: s('in', 5, 1), y1926: s('1926', 5),
    guide5: s('guide', 5), restaurants5: s('restaurants', 5), stars5: s('stars', 5),
    lesson: s('lesson', 6), useful: s('useful', 6), first: s('first', 6), sale: s('sale', 6), follows: s('follows', 6),
    for7: s('for', 7), garage: s('garage', 7), busier: s('busier', 7), system: s('system', 7), fast: s('fast', 7),
    your7: s('your', 7, 0), google: s('google', 7), profile: s('profile', 7), completed: s('completed', 7), and7: s('and', 7, 0),
    chat: s('chat', 7), answers: s('answers', 7), day: s('day', 7), night7: s('night', 7), from7: s('from', 7), own: s('own', 7),
    url: s('busierca', 7),
  });
  for (const [name, v] of Object.entries(k)) if (typeof v === 'number' && !Number.isFinite(v)) throw new Error(`TIMELINE: bad key ${name}`);
  // word runs for the type that is set from the narration's own words
  const run = (beat, a, b, na = 0, nb = 0) => { const ws = tl.words.filter((w) => w.beat === beat); const i = ws.indexOf(W(a, beat, na)), j = ws.indexOf(W(b, beat, nb)); if (j < i) throw new Error('TIMELINE: run order'); return ws.slice(i, j + 1); };
  k.R = {
    fewer: run(1, 'fewer', 'than'), reason: run(2, 'a', 'drive'), maps: run(2, 'maps', 'maps'), change: run(2, 'how', 'tire'), eat: run(2, 'where', 'eat', 0), sleep: run(2, 'where', 'sleep', 1),
    tells: run(4, 'as', 'it'), be: run(6, 'be', 'first'), sale: run(6, 'the', 'follows', 1), q1: run(7, 'what', 'people'), q2: run(7, 'before', 'buy'),
    forg: run(7, 'for', 'garage'), sys: run(7, 'busier', 'system'), f1: run(7, 'a', 'website', 1), f2: run(7, 'your', 'profile'), f2b: run(7, 'completed', 'completed'),
    f3: run(7, 'a', 'answers', 2), f3b: run(7, 'day', 'night'), f3c: run(7, 'from', 'information'),
  };
  return k;
}

// ------------------------------------------------------------------ small helpers
const sp = (t, ts, f = 2.6, z = 0.5) => spring(t - ts, f, z);
const pop = (t, ts, d = 0.36, k = 1.6) => E.outBack(P(t, ts, d), k);
function fitPx(s, maxW, px, w = 700, fam = 'Inst') { while (px > 10 && tw(s, px, w, fam) > maxW) px -= 2; return px; }
const clean = (s) => s.replace(/[.,:]+$/, '');
// a line set from narration words; each word rises out of a mask on its own start time
function kline(ws, cx, y, px, t, o = {}) {
  font(o.w || 700, px, o.fam || 'Inst');
  const strs = ws.map((w, i) => { let s = clean(w.w); if (o.cap && i === 0) s = s[0].toUpperCase() + s.slice(1); return s; });
  const gap = px * (o.gap ?? 0.27), wd = strs.map((s) => c.measureText(s).width);
  const total = wd.reduce((a, b) => a + b, 0) + gap * (ws.length - 1);
  let x = o.align === 'left' ? cx : cx - total / 2;
  const a0 = c.globalAlpha; c.globalAlpha = a0 * (o.a ?? 1);
  ws.forEach((w, i) => { maskWord(strs[i], x, y, px, E.outExpo(P(t, w.start - 0.07, 0.4)), { align: 'left', col: o.col || C.ink, w: o.w || 700, fam: o.fam || 'Inst' }); x += wd[i] + gap; });
  c.globalAlpha = a0;
  return total;
}
function klineW(ws, px, o = {}) { font(o.w || 700, px, o.fam || 'Inst'); return ws.reduce((a, w) => a + c.measureText(clean(w.w)).width, 0) + px * 0.27 * (ws.length - 1); }

// ------------------------------------------------------------------ the map sheets (drawn once) and the road
let TILE = null, TILEN = null;
function makeTile(night) {
  const cv = document.createElement('canvas'); cv.width = Math.round(1080 * S0); cv.height = Math.round(H * S0);
  const x = cv.getContext('2d'); x.scale(S0, S0);
  const r = rng(night ? 71 : 37);
  x.fillStyle = night ? C.night : C.paper; x.fillRect(0, 0, 1080, H);
  for (let i = 0; i < 16; i++) {   // soft tone
    const br = 280 + r() * 380, bx = r() * 1080, by = br + r() * (H - 2 * br), g = x.createRadialGradient(bx, by, 10, bx, by, br);
    g.addColorStop(0, night ? rgba(C.night2, 0.75) : rgba(i % 2 ? '#f6ecd6' : '#e2d2a8', 0.5)); g.addColorStop(1, night ? rgba(C.night2, 0) : rgba('#e2d2a8', 0));
    x.fillStyle = g; x.fillRect(bx - br, by - br, br * 2, br * 2);
  }
  const edge = () => (r() < 0.5 ? r() * 150 - 40 : 930 + r() * 190);   // woods and towns keep to the margins and the lower third
  for (let i = 0; i < 9; i++) {   // woods
    const low = i < 4, fx = low ? 80 + r() * 920 : edge(), fy = low ? 1380 + r() * 640 : 240 + r() * 1040;
    x.fillStyle = night ? rgba('#16324a', 0.55) : rgba(C.green, 0.42);
    const pts = [];
    for (let j = 0; j < 6; j++) { const px = fx + (r() - 0.5) * 170, py = fy + (r() - 0.5) * 150, pr = 50 + r() * 70; x.beginPath(); x.arc(px, py, pr, 0, 7); x.fill(); pts.push([px, py, pr]); }
    x.fillStyle = night ? rgba('#22506a', 0.7) : rgba(C.greenD, 0.55);
    for (const [px, py, pr] of pts) for (let j = 0; j < 5; j++) { const a = r() * 7, d = r() * pr * 0.7; x.beginPath(); x.arc(px + Math.cos(a) * d, py + Math.sin(a) * d, 4.5, 0, 7); x.fill(); }
  }
  x.lineWidth = 2.2; x.strokeStyle = night ? rgba(C.nline, 0.55) : rgba(C.contour, 0.75);   // contour lines
  for (let i = 0; i < 9; i++) {
    const hx = r() * 1080, hy = 420 + r() * (H - 840), p1 = r() * 7, p2 = r() * 7, n = 3 + Math.floor(r() * 4);
    for (let j = 1; j <= n; j++) {
      const R = 46 + j * 44; x.beginPath();
      for (let s = 0; s <= 60; s++) { const a = (s / 60) * Math.PI * 2, rad = R * (1 + 0.16 * Math.sin(a * 3 + p1) + 0.09 * Math.sin(a * 5 + p2)); const px = hx + Math.cos(a) * rad * 1.25, py = hy + Math.sin(a) * rad; if (s) x.lineTo(px, py); else x.moveTo(px, py); }
      x.stroke();
    }
  }
  // a river through the lower third
  const riv = () => { x.beginPath(); x.moveTo(-40, 1560); x.bezierCurveTo(240, 1470, 380, 1720, 600, 1650); x.bezierCurveTo(800, 1590, 900, 1800, 1130, 1740); x.stroke(); };
  x.lineCap = 'round'; x.strokeStyle = night ? '#1d3a63' : C.water; x.lineWidth = 26; riv();
  x.strokeStyle = night ? '#274b7c' : '#b9d8e0'; x.lineWidth = 9; riv();
  // towns
  for (let i = 0; i < 11; i++) {
    const low = i < 5, px = low ? 90 + r() * 900 : edge(), py = low ? 1420 + r() * 420 : 120 + r() * 1100;
    if (px < 20 || px > 1060) continue;
    x.beginPath(); x.arc(px, py, 9, 0, 7); x.fillStyle = night ? '#ffd27a' : C.paperL; x.fill();
    x.lineWidth = 4; x.strokeStyle = night ? rgba('#ffd27a', 0.35) : C.ink2; x.stroke();
  }
  // fold creases
  for (const cx of [360, 720]) { x.fillStyle = night ? 'rgba(0,0,0,0.22)' : 'rgba(90,70,30,0.10)'; x.fillRect(cx - 2, 0, 3, H); x.fillStyle = night ? 'rgba(255,255,255,0.05)' : 'rgba(255,255,255,0.4)'; x.fillRect(cx + 1, 0, 2, H); }
  for (let cy = 0; cy < H; cy += 575) { x.fillStyle = night ? 'rgba(0,0,0,0.22)' : 'rgba(90,70,30,0.10)'; x.fillRect(0, cy - 2, 1080, 3); x.fillStyle = night ? 'rgba(255,255,255,0.05)' : 'rgba(255,255,255,0.4)'; x.fillRect(0, cy + 1, 1080, 2); }
  return cv;
}
const SIDE = (k) => (((k % 2) + 2) % 2 === 0 ? 972 : 26);
function roadX(yw) {
  const k = Math.floor((yw - 250) / H), ly = yw - k * H;
  return ly <= 1650 ? SIDE(k) : lerp(SIDE(k), SIDE(k + 1), smooth(1650, H + 250, ly));
}
function roadPath(y0, y1) { c.beginPath(); for (let y = y0; y <= y1 + 12; y += 12) { const x = roadX(y); if (y === y0) c.moveTo(x, y); else c.lineTo(x, y); } }
function drawRoad(camY, t) {
  const y0 = Math.floor((camY - 60) / 12) * 12, y1 = camY + 1980;
  const part = (a, b, night) => {
    if (b <= a) return;
    c.lineCap = 'butt'; c.lineJoin = 'round'; c.setLineDash([]);
    roadPath(a, b); c.strokeStyle = night ? '#070d1a' : rgba(C.tan, 0.9); c.lineWidth = 78; c.stroke();
    roadPath(a, b); c.strokeStyle = night ? C.night3 : C.ink2; c.lineWidth = 64; c.stroke();
    roadPath(a, b); c.strokeStyle = night ? rgba(C.blue2, 0.55) : rgba(C.paperL, 0.9); c.lineWidth = 5; c.setLineDash([30, 30]); c.lineDashOffset = -a; c.stroke(); c.setLineDash([]);
  };
  part(y0, Math.min(y1, NB), false);
  part(Math.max(y0, NB), y1, true);
}
const TWINK = (() => { const r = rng(31); return Array.from({ length: 34 }, (_, i) => ({ x: i % 3 === 0 ? 40 + r() * 80 : i % 3 === 1 ? 880 + r() * 170 : 60 + r() * 960, y: i % 3 === 2 ? 1330 + r() * 560 : 40 + r() * 1250, p: r() * 6, s: 2.5 + r() * 3, f: 0.8 + r() * 1.8 })); })();

// ------------------------------------------------------------------ camera
let TRAV = null;
function camYat(t) { let y = 0; for (let k = 1; k < 8; k++) y += H * E.inOut(P(t, TRAV[k][0], TRAV[k][1])); return y; }
const IMPACTS = [];
function camShake(t) {
  let x = Math.sin(t * 0.29) * 5 + Math.sin(t * 0.77 + 1) * 2, y = Math.cos(t * 0.23) * 5, s = 1 + 0.01 * Math.sin(t * 0.33);
  for (const im of IMPACTS) { const d = t - im.t; if (d > 0 && d < 0.7) { const a = im.amp * Math.exp(-d * 9); x += a * Math.sin(d * 67 + im.t); y += a * Math.cos(d * 53 + im.t * 2); } }
  return [x, y, s];
}
const GRAIN = [];
function makeGrain() {
  for (let g = 0; g < 4; g++) {
    const cv = document.createElement('canvas'); cv.width = cv.height = 256;
    const x = cv.getContext('2d'); const id = x.createImageData(256, 256); const r = rng(91 + g);
    for (let p = 0; p < id.data.length; p += 4) { const v = r() < 0.5 ? 0 : 255; id.data[p] = id.data[p + 1] = id.data[p + 2] = v; id.data[p + 3] = Math.floor(r() * 16); }
    x.putImageData(id, 0, 0); GRAIN.push(cv);
  }
}
function grain(i) {
  const r = rng(2000 + (i >> 1));
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.save(); c.translate(-r() * 256, -r() * 256);
  c.fillStyle = c.createPattern(GRAIN[(i >> 1) % 4], 'repeat'); c.fillRect(0, 0, WIDTH + 256, HEIGHT + 256);
  c.restore();
}

// ------------------------------------------------------------------ the cast: star, tire, book, milestone, pictograms
function star5(x, y, R, o = {}) {
  if (R <= 0.5) return;
  c.save(); c.globalAlpha *= o.a ?? 1; c.translate(x, y); c.rotate(o.rot || 0);
  c.beginPath();
  for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + (k * Math.PI) / 5, r = k % 2 ? R * 0.5 : R; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); }
  c.closePath(); c.lineJoin = 'round';
  if (o.shadow) shadow(true, o.shadow, 'rgba(70,45,0,0.32)');
  c.fillStyle = o.col || C.gold; c.fill(); shadow(false);
  c.lineWidth = Math.max(1.5, R * 0.09); c.strokeStyle = o.edge || C.goldD; c.stroke();
  c.restore();
}
function tire(x, y, R, rot, o = {}) {
  c.save(); c.translate(x, y); c.scale(o.sx || 1, o.sy || 1);
  if (o.shadow !== false) { c.save(); shadow(true, 0.5, 'rgba(40,30,10,0.35)'); disc(0, 0, R, C.ink); c.restore(); }
  c.rotate(rot);
  c.fillStyle = C.ink;
  for (let k = 0; k < 36; k++) { c.save(); c.rotate((k / 36) * Math.PI * 2); rr(-R * 0.055, -R * 1.04, R * 0.11, R * 0.1, R * 0.02); c.fill(); c.restore(); }
  disc(0, 0, R, C.ink);
  ring(0, 0, R * 0.87, '#3d4857', R * 0.022); ring(0, 0, R * 0.75, '#3d4857', R * 0.016);
  disc(0, 0, R * 0.62, o.rim || '#c9bfa6'); disc(0, 0, R * 0.56, o.hub || C.paperL);
  if (o.spokes !== false) {
    c.strokeStyle = '#8b7a55'; c.lineWidth = R * 0.04; c.lineCap = 'round';
    for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; c.beginPath(); c.moveTo(Math.cos(a) * R * 0.1, Math.sin(a) * R * 0.1); c.lineTo(Math.cos(a) * R * 0.56, Math.sin(a) * R * 0.56); c.stroke(); }
    disc(0, 0, R * 0.13, '#8b7a55'); disc(0, 0, R * 0.055, C.ink);
  }
  c.restore();
}
function tireFlat(x, y, rx, a = 1) {   // a tire lying on its side
  const ry = rx * 0.27, hh = rx * 0.36;
  c.save(); c.globalAlpha *= a; c.fillStyle = C.ink;
  c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); c.fill(); c.fillRect(x - rx, y - hh, rx * 2, hh);
  c.beginPath(); c.ellipse(x, y - hh, rx, ry, 0, 0, Math.PI * 2); c.fillStyle = '#313b48'; c.fill();
  c.beginPath(); c.ellipse(x, y - hh, rx * 0.52, ry * 0.52, 0, 0, Math.PI * 2); c.fillStyle = '#12171e'; c.fill();
  c.strokeStyle = rgba('#5b6878', 0.8); c.lineWidth = 2; for (let k = -3; k <= 3; k++) { c.beginPath(); c.moveTo(x + k * rx * 0.27, y - hh + ry * Math.sqrt(1 - (k * 0.27) ** 2)); c.lineTo(x + k * rx * 0.27, y + ry * Math.sqrt(1 - (k * 0.27) ** 2)); c.stroke(); }
  c.restore();
}
function coverFace(w, h, title = true) {   // the red cover, drawn from (0, -h/2) to (w, h/2)
  rr(0, -h / 2, w, h, [4, 12, 12, 4]); c.fillStyle = C.red; c.fill();
  rr(0, -h / 2, w * 0.12, h, [4, 0, 0, 4]); c.fillStyle = C.redD; c.fill();
  c.fillStyle = rgba('#ffffff', 0.1); c.fillRect(w * 0.12, -h / 2, 3, h);
  c.strokeStyle = rgba(C.goldL, 0.85); c.lineWidth = Math.max(1.5, w * 0.012); rr(w * 0.2, -h * 0.43, w * 0.72, h * 0.86, 6); c.stroke();
  if (title && w > 60) {
    txt('Guide', w * 0.56, -h * 0.1, w * 0.215, { fam: 'Play', w: 600, col: '#fbefd2' });
    c.fillStyle = rgba(C.goldL, 0.85); c.fillRect(w * 0.38, -h * 0.03, w * 0.36, Math.max(1.5, w * 0.01));
    ring(w * 0.56, h * 0.17, w * 0.085, rgba(C.goldL, 0.85), Math.max(1.5, w * 0.022));
  }
}
function ruled(x0, w, h, n = 8, seed = 3) {   // quiet ruled lines on a page
  const r = rng(seed); c.fillStyle = rgba(C.ink, 0.16);
  for (let i = 0; i < n; i++) c.fillRect(x0 + w * 0.14, -h * 0.36 + i * (h * 0.72 / (n - 1)), w * (0.5 + r() * 0.22), Math.max(2, h * 0.012));
}
// a book whose spine is at x: p 0 closed (cover over the right page), p 1 open (cover flat on the left)
function openBook(x, y, pw, h, p, o = {}) {
  c.save(); c.translate(x, y); c.rotate(o.rot || 0); const s = o.s ?? 1; c.scale(s, s); c.globalAlpha *= o.a ?? 1;
  c.save(); shadow(true, o.depth ?? 0.5, 'rgba(50,30,10,0.36)'); rr(-pw * p - 2, -h / 2, pw * (1 + p) + 10, h + 8, 12); c.fillStyle = C.redD; c.fill(); c.restore();
  rr(0, -h / 2 + 5, pw + 4, h - 4, [2, 8, 8, 2]); c.fillStyle = '#e4d8bb'; c.fill();        // the block of pages
  rr(0, -h / 2 + 4, pw - 3, h - 12, [2, 6, 6, 2]); c.fillStyle = C.paperL; c.fill();          // right page
  if (o.right && p > 0.5) { c.save(); c.translate(pw * 0.5, 0); o.right(); c.restore(); }
  const g = c.createLinearGradient(0, 0, 46, 0); g.addColorStop(0, 'rgba(60,40,10,0.22)'); g.addColorStop(1, 'rgba(60,40,10,0)'); c.fillStyle = g; c.fillRect(0, -h / 2 + 4, 46, h - 12);
  if (o.flip) o.flip();
  const k = Math.cos(p * Math.PI);
  if (k > 0.001) { c.save(); c.scale(k, 1); coverFace(pw + 6, h + 8); c.fillStyle = `rgba(0,0,0,${0.3 * (1 - k)})`; rr(0, -h / 2 - 4, pw + 6, h + 8, 8); c.fill(); c.restore(); }
  else if (k < -0.001) {
    c.save(); c.scale(k, 1); rr(0, -h / 2 - 4, pw + 6, h + 8, [4, 12, 12, 4]); c.fillStyle = C.red; c.fill();
    rr(0, -h / 2 + 4, pw - 3, h - 12, [2, 6, 6, 2]); c.fillStyle = '#f4ecd6'; c.fill(); ruled(0, pw, h, 8, 5);
    c.fillStyle = `rgba(0,0,0,${0.2 * (1 + k)})`; c.fillRect(0, -h / 2 - 4, pw + 6, h + 8); c.restore();
    const g2 = c.createLinearGradient(0, 0, -46, 0); g2.addColorStop(0, 'rgba(60,40,10,0.2)'); g2.addColorStop(1, 'rgba(60,40,10,0)'); c.fillStyle = g2; c.fillRect(-46 * -k, -h / 2 + 4, 46 * -k, h - 12);
  }
  c.restore();
}
// a page turning from right to left over the spine: front carries the old picture, the back is ruled
function flipPage(pw, h, p, front) {
  if (p <= 0 || p >= 1) return;
  const k = Math.cos(p * Math.PI);
  c.save(); c.scale(k, 1);
  rr(0, -h / 2 + 4, pw - 3, h - 12, [2, 6, 6, 2]); c.fillStyle = k > 0 ? C.paperL : '#f4ecd6'; c.fill();
  if (k > 0) { c.save(); c.translate(pw * 0.5, 0); front(); c.restore(); } else ruled(0, pw, h, 8, 9);
  c.fillStyle = `rgba(40,25,5,${0.28 * (1 - Math.abs(k))})`; c.fillRect(0, -h / 2 + 4, pw - 3, h - 12);
  c.restore();
}
function smallBook(x, y, w, rot = 0, a = 1) { c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha *= a; shadow(true, 0.18, 'rgba(50,30,10,0.4)'); rr(-w / 2, -w * 0.68, w, w * 1.36, 4); c.fillStyle = C.red; c.fill(); shadow(false); c.fillStyle = C.redD; c.fillRect(-w / 2, -w * 0.68, w * 0.16, w * 1.36); c.strokeStyle = rgba(C.goldL, 0.8); c.lineWidth = 1.5; c.strokeRect(-w * 0.24, -w * 0.5, w * 0.6, w); c.restore(); }
function milestone(x, y, s, o = {}) {   // a roadside stone with a red cap; base centre at (x, y)
  c.save(); c.translate(x, y); c.scale(s * (o.sx ?? 1), s * (o.sy ?? 1));
  c.fillStyle = 'rgba(40,30,10,0.2)'; c.beginPath(); c.ellipse(0, 2, 80, 13, 0, 0, 7); c.fill();
  const body = () => { c.beginPath(); c.moveTo(-60, 0); c.lineTo(-60, -110); c.arc(0, -110, 60, Math.PI, 0); c.lineTo(60, 0); c.closePath(); };
  body(); c.fillStyle = '#fbf6e8'; c.fill();
  c.save(); body(); c.clip(); c.fillStyle = C.red; c.fillRect(-62, -172, 124, 66); c.fillStyle = 'rgba(60,40,10,0.08)'; c.fillRect(22, -172, 40, 172); c.restore();
  body(); c.strokeStyle = C.ink; c.lineWidth = 5; c.lineJoin = 'round'; c.stroke();
  const px = 46, dw = 25, v = o.year;   // the year, last two digits can roll
  const tens = o.tens ?? Math.floor((v % 100) / 10), ones = o.ones ?? v % 10;
  txt('19', -dw, -40, px, { fam: 'Osw', w: 700, col: C.ink });
  odoDigit(dw * 0.5, -40, tens, px, C.ink, { fam: 'Osw', weight: 700, w: dw });
  odoDigit(dw * 1.5, -40, ones, px, C.ink, { fam: 'Osw', weight: 700, w: dw });
  c.restore();
}
function fork(x, y, L, col) {
  c.save(); c.translate(x, y); c.fillStyle = col;
  rr(-L * 0.035, -L * 0.1, L * 0.07, L * 0.6, L * 0.035); c.fill();
  rr(-L * 0.11, -L * 0.24, L * 0.22, L * 0.17, [0, 0, L * 0.09, L * 0.09]); c.fill();
  for (const dx of [-0.085, 0, 0.085]) { rr(L * dx - L * 0.02, -L * 0.5, L * 0.04, L * 0.3, L * 0.02); c.fill(); }
  c.restore();
}
function knife(x, y, L, col) {
  c.save(); c.translate(x, y); c.fillStyle = col;
  rr(-L * 0.04, L * 0.02, L * 0.08, L * 0.48, L * 0.04); c.fill();
  c.beginPath(); c.moveTo(-L * 0.04, L * 0.04); c.lineTo(-L * 0.04, -L * 0.42); c.quadraticCurveTo(-L * 0.02, -L * 0.5, L * 0.03, -L * 0.5); c.quadraticCurveTo(L * 0.11, -L * 0.2, L * 0.06, L * 0.04); c.closePath(); c.fill();
  c.restore();
}
function plate(x, y, R) { c.save(); shadow(true, 0.2, 'rgba(50,30,10,0.3)'); disc(x, y, R, '#ffffff'); c.restore(); ring(x, y, R, C.ink, R * 0.05); ring(x, y, R * 0.66, '#d8ccb0', R * 0.04); }
const PICS = [
  () => {   // a folded map with a route and a pin
    const cols = ['#dfe3c0', '#cdd6a9', '#dfe3c0'];
    for (let i = 0; i < 3; i++) { const x0 = -96 + i * 64, sk = i % 2 ? -16 : 16; c.beginPath(); c.moveTo(x0, -78 + sk); c.lineTo(x0 + 64, -78 - sk); c.lineTo(x0 + 64, 78 - sk); c.lineTo(x0, 78 + sk); c.closePath(); c.fillStyle = cols[i]; c.fill(); c.strokeStyle = C.ink; c.lineWidth = 5; c.lineJoin = 'round'; c.stroke(); }
    c.strokeStyle = C.red; c.lineWidth = 6; c.setLineDash([12, 9]); c.lineCap = 'round'; c.beginPath(); c.moveTo(-70, 44); c.bezierCurveTo(-30, -10, 10, 50, 52, -14); c.stroke(); c.setLineDash([]);
    c.fillStyle = C.red; c.beginPath(); c.arc(54, -44, 19, Math.PI * 0.85, Math.PI * 0.15); c.lineTo(54, -10); c.closePath(); c.fill(); disc(54, -44, 7, C.paperL);
  },
  () => {   // a tire and a wrench
    tire(-14, 8, 74, 0.3, { shadow: false });
    c.save(); c.translate(52, -30); c.rotate(0.62); c.fillStyle = C.steel; c.strokeStyle = C.ink; c.lineWidth = 5; c.lineJoin = 'round';
    c.beginPath(); c.moveTo(-11, -60); c.lineTo(-11, 96); c.arc(0, 96, 11, Math.PI, 0, true); c.lineTo(11, -60); c.lineTo(26, -74); c.lineTo(26, -104); c.lineTo(10, -90); c.lineTo(-10, -90); c.lineTo(-26, -104); c.lineTo(-26, -74); c.closePath(); c.fill(); c.stroke(); c.restore();
  },
  () => { plate(0, 0, 66); fork(-102, 6, 150, C.ink); knife(102, 6, 150, C.ink); },   // where to eat
  () => {   // where to sleep: a bed and a moon
    c.fillStyle = C.ink; rr(-104, -52, 20, 128, 6); c.fill(); rr(88, 0, 16, 76, 5); c.fill(); rr(-96, 36, 196, 18, 5); c.fill();
    rr(-84, -2, 180, 40, 8); c.fillStyle = '#ffffff'; c.fill(); c.strokeStyle = C.ink; c.lineWidth = 5; c.stroke();
    rr(-78, -26, 62, 30, 12); c.fillStyle = '#ffffff'; c.fill(); c.stroke();
    rr(-10, -8, 106, 46, [10, 8, 8, 4]); c.fillStyle = C.red; c.fill(); c.stroke();
    c.save(); c.beginPath(); c.arc(62, -84, 30, 0, 7); c.clip(); c.fillStyle = C.gold; c.fillRect(20, -120, 90, 80); c.restore();
    disc(76, -92, 26, C.paperL);
  },
];
function pic(i, x, y, s, a = 1) { if (s <= 0.01) return; c.save(); c.translate(x, y); c.scale(s, s); c.globalAlpha *= a; PICS[i](); c.restore(); }
function oldCar(x, y, s, wrot, ang = 0) {   // an early motor car, side view; (x, y) is the ground under its middle
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  c.fillStyle = 'rgba(40,30,10,0.18)'; c.beginPath(); c.ellipse(0, 2, 122, 10, 0, 0, 7); c.fill();
  c.strokeStyle = C.ink; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(46, -98); c.lineTo(20, -134); c.stroke(); ring(15, -138, 13, C.ink, 5);
  c.fillStyle = '#51657a'; rr(-46, -152, 42, 54, [14, 14, 4, 4]); c.fill(); disc(-24, -168, 17, '#e7c8a2'); c.fillStyle = C.ink; rr(-44, -190, 40, 13, 6); c.fill(); rr(-12, -182, 16, 6, 3); c.fill();
  c.strokeStyle = '#51657a'; c.lineWidth = 11; c.beginPath(); c.moveTo(-14, -138); c.lineTo(8, -133); c.stroke();
  c.fillStyle = C.red; rr(-74, -116, 100, 44, [16, 6, 0, 0]); c.fill();
  c.fillStyle = C.ink2; rr(-98, -80, 196, 36, 9); c.fill(); rr(40, -108, 15, 32, 4); c.fill();
  disc(100, -70, 10, C.goldL); ring(100, -70, 10, C.ink, 3);
  tire(-62, -34, 34, wrot, { shadow: false }); tire(64, -34, 34, wrot, { shadow: false });
  c.restore();
}

// ------------------------------------------------------------------ stop 0: the hook
const T0 = { x: 480, y: 800, R: 262 };
let BURST5 = null;
function scene0(t) {
  const out = E.inOut(P(t, K.started - 0.1, 0.5));    // cutlery and small stars leave for France and 1900
  const kick = 1 + 0.07 * dsin(t - K.michelin0, 16, 5) + 0.07 * dsin(t - K.michelin1, 16, 5);
  c.save(); c.translate(480, 420); c.scale(kick, kick);
  c.letterSpacing = '8px'; txt('MICHELIN', 4, 0, 172, { fam: 'Bebas', w: 400, col: C.ink }); c.letterSpacing = '0px';
  c.fillStyle = C.ink; c.fillRect(-282, 28, 564, 5); c.fillRect(-282, 40, 564, 2);
  c.restore();
  const spin = E.inOut(P(t, K.makes - 0.05, 1.05)) * Math.PI * 2 + t * 0.06, sq = dsin(t - K.tires0, 14, 5) * 0.05;
  const ty = T0.y - out * 96, R = T0.R * (1 - 0.2 * out);     // the wheel makes room for France and the year
  tire(T0.x, ty, R, spin, { spokes: false, sx: 1 + sq, sy: 1 - sq });
  disc(T0.x, ty, R * 0.56, '#ffffff'); ring(T0.x, ty, R * 0.56, '#d8ccb0', 5); ring(T0.x, ty, R * 0.38, '#e2d8c0', 4);
  const sk = 1 + 0.3 * dsin(t - K.stars0 + 0.05, 13, 4.5);
  rays(T0.x, ty, 12, R * 0.36, R * (0.36 + 0.14 * E.out(P(t, K.stars0, 0.4))), 6, C.gold, clamp((t - K.stars0) * 8) * (1 - P(t, K.stars0 + 0.25, 0.5)), 0.26);
  star5(T0.x, ty + 5, R * 0.27 * sk, { rot: 0.2 * dsin(t - K.stars0, 9, 4), shadow: 0.2 });
  for (const sgn of [-1, 1]) {
    const p = pop(t, K.stars0 + 0.05 + (sgn > 0 ? 0.09 : 0), 0.4) * (1 - out);
    star5(T0.x + sgn * 232, T0.y - 252, 40 * p, { rot: sgn * 0.25 + 0.1 * Math.sin(t * 1.3 + sgn) });
  }
  const fk = E.outBack(P(t, K.restaurants0 - 0.06, 0.45), 1.2) * (1 - out);
  if (fk > 0.01) { c.save(); c.globalAlpha *= clamp(fk * 1.5); fork(T0.x - 330 - (1 - fk) * 160, T0.y, 350, C.ink); knife(T0.x + 330 + (1 - fk) * 160, T0.y, 350, C.ink); c.restore(); }
  // France, 1900
  const fp = E.outExpo(P(t, K.france0 - 0.08, 0.5));
  if (fp > 0) { c.letterSpacing = '6px'; maskWord('France', 322, 1176, 112, fp, { fam: 'Play', w: 600, col: C.ink }); c.letterSpacing = '0px'; }
  const mp = pop(t, K.y1900 - 0.08, 0.42);
  if (mp > 0) milestone(706, 1232, 1.18 * mp, { year: 1900 });
}

// ------------------------------------------------------------------ stop 1: fewer than 3,000 cars
const FR = [[0.52, 0.02], [0.66, 0.08], [0.8, 0.14], [0.93, 0.19], [0.9, 0.36], [0.8, 0.44], [0.86, 0.52], [0.84, 0.66], [0.93, 0.76], [0.8, 0.84], [0.66, 0.8], [0.56, 0.84], [0.54, 0.94], [0.4, 0.93], [0.2, 0.87], [0.24, 0.7], [0.26, 0.58], [0.2, 0.5], [0.16, 0.42], [0.03, 0.34], [0.02, 0.27], [0.16, 0.25], [0.24, 0.27], [0.22, 0.16], [0.28, 0.17], [0.31, 0.23], [0.4, 0.17], [0.46, 0.08]];
const FB = { x: 180, y: 316, w: 600, h: 590 };
const FP = FR.map(([u, v]) => [FB.x + u * FB.w, FB.y + v * FB.h]);
function francePath() { c.beginPath(); const n = FP.length; for (let i = 0; i <= n; i++) { const a = FP[i % n], b = FP[(i + 1) % n], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2; if (!i) c.moveTo(mx, my); else c.quadraticCurveTo(a[0], a[1], mx, my); } c.closePath(); }
let CARS = [], NUM1 = 0;
function makeCars() {   // a few cars in a big country: scattered, never a count
  const inside = (x, y) => { let inn = false; for (let i = 0, j = FP.length - 1; i < FP.length; j = i++) { const [xi, yi] = FP[i], [xj, yj] = FP[j]; if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) inn = !inn; } return inn; };
  const r = rng(1900), px = FB.x + 0.5 * FB.w, py = FB.y + 0.22 * FB.h;
  let guard = 0;
  while (CARS.length < 22 && guard++ < 6000) {
    const x = FB.x + 30 + r() * (FB.w - 60), y = FB.y + 30 + r() * (FB.h - 60);
    if (![[0, 0], [-34, 0], [34, 0], [0, -26], [0, 22]].every(([dx, dy]) => inside(x + dx, y + dy))) continue;
    if (CARS.some((q) => Math.hypot(q.x - x, q.y - y) < 92)) continue;
    CARS.push({ x, y, d: Math.hypot(x - px, y - py) / 560, f: r() < 0.5 ? -1 : 1, p: r() * 6 });
  }
  CARS.sort((a, b) => a.d - b.d);
}
function miniCar(x, y, s, f) {
  c.save(); c.translate(x, y); c.scale(s * f, s);
  c.fillStyle = C.ink; rr(-22, -12, 44, 14, 4); c.fill(); rr(-16, -24, 20, 14, [5, 5, 0, 0]); c.fill();
  c.fillStyle = C.red; rr(-13, -21, 14, 9, 3); c.fill();
  disc(-12, 4, 8, C.ink); disc(13, 4, 8, C.ink); disc(-12, 4, 3.2, '#c9bfa6'); disc(13, 4, 3.2, '#c9bfa6');
  c.restore();
}
function scene1(t) {
  const tA = K.b[1] + 0.22, span = Math.max(0.6, K.n3000 + 0.1 - tA);
  const few = dsin(t - K.few1, 12, 4.5) * 0.02;
  c.save(); c.translate(480, 610); c.scale(1 + few, 1 + few); c.translate(-480, -610);
  c.save(); shadow(true, 0.35, 'rgba(50,35,10,0.28)'); francePath(); c.fillStyle = '#e4e6c4'; c.fill(); c.restore();
  francePath(); c.strokeStyle = C.ink; c.lineWidth = 5; c.lineJoin = 'round'; c.stroke();
  CARS.forEach((q, i) => { const tt = t - (tA + (i / CARS.length) * span), p = E.outBack(clamp(tt / 0.3), 2); if (p > 0) miniCar(q.x + Math.sin(t * 0.7 + q.p) * 4 * q.f, q.y, 1.5 * p, q.f); });
  c.restore();
  kline(K.R.fewer, 480, 1000, 50, t, { w: 600, col: C.ink2 });
  const np = pop(t, K.n3000 - 0.07, 0.4);
  if (np > 0) {
    c.save(); c.translate(150 + NUM1 / 2, 1130); c.scale(np, np); txt('3,000', 0, 56, 172, { fam: 'Bebas', w: 400, col: C.ink }); c.restore();
    const cp = E.outExpo(P(t, K.cars1 - 0.07, 0.4)); maskWord('cars', 150 + NUM1 + 22, 1186, 74, cp, { align: 'left', col: C.ink });
    const ul = E.inOut(P(t, K.few1 - 0.05, 0.4)); if (ul > 0) { c.fillStyle = C.red; rr(150, 1208, (NUM1 + 22 + tw('cars', 74)) * ul, 9, 4); c.fill(); }
  }
  for (let j = 0; j < 3; j++) {   // few tires
    const tt = t - (K.few1b + j * 0.14), p = clamp(tt / 0.26);
    if (p <= 0) continue;
    const y = 1222 - j * 44 - (1 - p) * (1 - p) * 420 - Math.abs(dsin(tt - 0.26, 16, 7)) * 14;
    tireFlat(756, y, 80, clamp(p * 3));
  }
}

// ------------------------------------------------------------------ stop 2: the small red guide
const RD = { p0: [150, 610], p1: [470, 668], p2: [748, 424] };
const rdAt = (u) => [(1 - u) ** 2 * RD.p0[0] + 2 * u * (1 - u) * RD.p1[0] + u * u * RD.p2[0], (1 - u) ** 2 * RD.p0[1] + 2 * u * (1 - u) * RD.p1[1] + u * u * RD.p2[1]];
const ITEMS = () => [K.maps, K.how, K.where0, K.where1];
const LABELS = () => [K.R.maps, K.R.change, K.R.eat, K.R.sleep];
function scene2(t) {
  const it = ITEMS(), open = E.inOut(P(t, K.maps - 0.34, 0.5));
  // the driver, the road and somewhere to go
  const away = E.inOut(P(t, K.maps - 0.42, 0.4));
  if (away < 1) {
    const g = lerp(1.3, 0.8, E.inOut(P(t, K.small - 0.3, 0.55)));
    c.save(); c.globalAlpha *= 1 - away; c.translate(450, lerp(760, 470, E.inOut(P(t, K.small - 0.3, 0.55))) - away * 60); c.scale(g, g); c.translate(-450, -520);
    const dp = E.inOut(P(t, K.reason - 0.1, 0.75)), a0 = E.out(P(t, K.b[2] - 0.1, 0.4));
    c.lineCap = 'round'; c.beginPath(); c.moveTo(...rdAt(0)); for (let u = 0.02; u <= 0.3 + 0.7 * dp + 0.001; u += 0.02) c.lineTo(...rdAt(u));
    c.globalAlpha *= a0; c.strokeStyle = C.tan; c.lineWidth = 30; c.stroke(); c.strokeStyle = '#f7efd9'; c.lineWidth = 20; c.stroke();
    c.strokeStyle = rgba(C.ink2, 0.5); c.lineWidth = 3; c.setLineDash([14, 14]); c.stroke(); c.setLineDash([]);
    const pp = pop(t, K.drive - 0.06, 0.4);
    if (pp > 0) { const [px, py] = rdAt(1); c.save(); c.translate(px, py - 14 - (1 - pp) * 80); c.scale(pp, pp); c.fillStyle = C.red; c.beginPath(); c.arc(0, -46, 30, Math.PI * 0.85, Math.PI * 0.15); c.lineTo(0, 6); c.closePath(); c.fill(); disc(0, -46, 11, C.paperL); c.restore(); }
    const u = 0.16 + 0.42 * E.inOut(P(t, K.drive, 1.25)), [cx, cy] = rdAt(u), [ax, ay] = rdAt(u + 0.01);
    const cp = pop(t, K.gave2 - 0.3, 0.45, 1.2);
    if (cp > 0) oldCar(cx, cy - 4, 0.92 * cp, (u - 0.16) * 760 / 34 + dsin(t - K.b[2], 9, 3) * 0.2, Math.atan2(ay - cy, ax - cx));
    c.restore();
  }
  kline(K.R.reason, 480, 1120, 62, t, { a: 1 - E.inOut(P(t, K.small - 0.3, 0.3)), cap: true });
  // the book: drops on "red", then rises and opens on "Maps"
  const dropT = K.red2 - 0.42, DROP = 0.44, dp = clamp((t - dropT) / DROP);   // it lands on "red"
  if (dp <= 0) return;
  const yDrop = lerp(-1250, 0, E.inQuad(dp)), land = t - (dropT + DROP);
  const sq = land > 0 ? dsin(land, 15, 6) * 0.06 : 0;
  const bx = lerp(315, 480, open), by = lerp(900, 722, open) + yDrop, rot = (1 - open) * -0.07;
  let idx = -1; for (let i = 0; i < 4; i++) if (t >= it[i] - 0.14) idx = i;
  const flipP = idx > 0 ? P(t, it[idx] - 0.14, 0.34) : 1;
  const right = () => { if (idx < 0) return; const p = idx === 0 ? pop(t, it[0] - 0.02, 0.4) : pop(t, it[idx] + 0.06, 0.38); pic(idx, 0, -8, 1.1 * p); };
  if (land > 0 && land < 0.5 && open < 0.05) { c.save(); c.globalAlpha = 0.5 * (1 - land / 0.5); ring(480, 900 + 160, 160 + land * 260, C.tan, 6); c.restore(); }
  c.save(); c.translate(bx, by); c.scale(1 + sq, 1 - sq); c.translate(-bx, -by);
  openBook(bx, by, 330, 450, open, { rot, right, flip: () => { if (idx > 0 && flipP < 1) flipPage(330, 450, E.inOut(flipP), () => pic(idx - 1, 0, -8, 1.1)); } });
  c.restore();
  // the words for each page, and the four things the guide holds
  for (let i = 0; i < 4; i++) {
    const end = i < 3 ? it[i + 1] - 0.14 : 1e9; if (t < it[i] - 0.1 || t > end + 0.14) continue;
    const a = 1 - P(t, end, 0.14), ws = LABELS()[i];
    kline(ws, 480, 1062, fitPx(ws.map((w) => clean(w.w)).join(' '), 660, 64), t, { a, cap: true });
  }
  for (let i = 0; i < 4; i++) {
    const x = 300 + i * 120, y = 1178, on = pop(t, it[i] + 0.34, 0.4), a0 = E.out(P(t, K.maps - 0.2, 0.4));
    c.save(); c.globalAlpha *= a0; c.setLineDash([7, 8]); ring(x, y, 46, rgba(C.ink2, 0.45), 3); c.setLineDash([]); c.restore();
    if (on > 0) { c.save(); shadow(true, 0.18, 'rgba(50,30,10,0.35)'); disc(x, y, 46 * on, C.paperL); c.restore(); ring(x, y, 46 * on, C.ink, 4); pic(i, x, y + 2, 0.3 * on); }
  }
}

// ------------------------------------------------------------------ stop 3: 35,000 copies, given away
const TW3 = { x: 290, w: 220, base: 1232, n: 75, bh: 12.3 };
const TOWNS = [[566, 790], [706, 742], [806, 826], [604, 934], [742, 960], [540, 1040], [672, 846], [820, 1004]];
function scene3(t) {
  const tA = K.printed - 0.12, a0 = E.out(P(t, K.b[3] - 0.15, 0.4));
  c.save(); c.globalAlpha *= a0;
  c.fillStyle = rgba(C.ink, 0.5); c.fillRect(120, TW3.base + 2, 720, 4);
  // the cars, on the same scale
  const ch = TW3.bh * TW3.n * (3000 / 35000);
  c.fillStyle = C.ink; for (let i = 0; i < 12; i++) for (let j = 0; j < 6; j++) c.fillRect(612 + i * 13, TW3.base - 4 - (j + 1) * (ch / 6) + 3, 8, ch / 6 - 4);
  txt('3,000 cars', 690, TW3.base - ch - 26, 40, { w: 600, col: C.ink2 });
  // towns that will get a copy
  for (const [x, y] of TOWNS) { disc(x, y, 10, C.paperL); ring(x, y, 10, C.ink2, 4); }
  c.restore();
  const r = rng(35);
  for (let i = 0; i < TW3.n; i++) {
    const jx = (r() - 0.5) * 14, col = [C.red, '#b83228', C.redD][Math.floor(r() * 3)];
    const p = clamp((t - (tA + (i / TW3.n) * 1.12)) / 0.16); if (p <= 0) continue;
    const gi = i - (TW3.n - TOWNS.length);
    if (gi >= 0 && t > K.gave3 - 0.05 + (TOWNS.length - 1 - gi) * 0.07) continue;   // this copy has left
    const y = TW3.base - (i + 1) * TW3.bh - (1 - E.out(p)) * 70;
    c.globalAlpha = clamp(p * 2); rr(TW3.x - TW3.w / 2 + jx, y, TW3.w, TW3.bh - 1.6, 3); c.fillStyle = col; c.fill();
    c.fillStyle = '#efe4c6'; c.fillRect(TW3.x + TW3.w / 2 + jx - 9, y + 2, 6, TW3.bh - 5.6); c.globalAlpha = 1;
  }
  const np = pop(t, K.n35000 - 0.07, 0.42);
  if (np > 0) { c.save(); c.translate(640, 520); c.scale(np, np); txt('35,000', 0, 56, 176, { fam: 'Bebas', w: 400, col: C.red }); c.restore(); }
  maskWord('copies', 640, 656, 70, E.outExpo(P(t, K.copies - 0.07, 0.4)), { col: C.ink });
  for (let g = 0; g < TOWNS.length; g++) {   // gave them away
    const t0 = K.gave3 - 0.05 + g * 0.07, u = clamp((t - t0) / 0.55); if (u <= 0) continue;
    const i = TW3.n - 1 - g, x0 = TW3.x, y0 = TW3.base - (i + 1) * TW3.bh, [x1, y1] = [TOWNS[g][0] + 4, TOWNS[g][1] - 34], e = E.inOut(u);
    const x = lerp(x0, x1, e), y = lerp(y0, y1, e) - Math.sin(e * Math.PI) * 190;
    smallBook(x, y, lerp(60, 34, e), lerp(Math.PI / 2, (g % 2 ? 0.14 : -0.12), e) + dsin(t - t0 - 0.55, 14, 6) * 0.2);
  }
}

// ------------------------------------------------------------------ stop 4: the workbench
const WB = { fl: 1180, top: 830, lx: 203, rx: 723, short: 70 };
function scene4(t) {
  const roll = E.inOut(P(t, K.twenty, Math.max(0.5, K.later + 0.3 - K.twenty)));
  milestone(480, 508, 1.15 * pop(t, K.b[4] - 0.05, 0.4), { year: 1900, tens: roll * 2, ones: 0 });
  kline(K.R.tells, 480, 596, 46, t, { fam: 'Play', w: 600, col: C.ink2 });
  const ip = pop(t, K.b[4] - 0.3, 0.5, 1.1); if (ip <= 0) return;
  c.save(); c.translate(480, 945); c.scale(0.9 + 0.1 * ip, 0.9 + 0.1 * ip); c.translate(-480, -945); c.globalAlpha *= clamp(ip * 1.4);
  c.save(); shadow(true, 0.4, 'rgba(50,30,10,0.3)'); rr(120, 640, 720, 610, 18); c.fillStyle = C.paperL; c.fill(); c.restore();
  c.save(); rr(120, 640, 720, 610, 18); c.clip();
  c.fillStyle = '#eadcb9'; c.fillRect(120, WB.fl, 720, 80); c.fillStyle = rgba(C.ink, 0.55); c.fillRect(120, WB.fl - 2, 720, 4);
  c.fillStyle = rgba(C.tan, 0.35); for (let i = 0; i < 5; i++) c.fillRect(150 + i * 150, 668, 96, 8);     // a shelf line of light on the wall
  // the guides under the short leg
  const sx = -200 * (E.inOut(P(t, K.propping, 0.3)) - E.inOut(P(t, K.workbench + 0.03, 0.26)));
  const th = Math.max(0, Math.atan(WB.short / (WB.rx - WB.lx)) * (sp(t, K.propping + 0.16, 3, 0.45) - sp(t, K.workbench - 0.1, 3.4, 0.5)));
  const pulse = 1 + 0.1 * dsin(t - K.guides4, 13, 5);
  // the bench
  c.save(); c.translate(WB.lx, WB.fl); c.rotate(th); c.translate(-WB.lx, -WB.fl);
  c.fillStyle = C.woodD; rr(WB.lx - 17, WB.top + 40, 34, WB.fl - WB.top - 40, 3); c.fill(); rr(WB.rx - 17, WB.top + 40, 34, WB.fl - WB.top - 40 - WB.short, 3); c.fill();
  c.fillStyle = '#7a5630'; rr(WB.lx + 17, WB.top + 150, WB.rx - WB.lx - 34, 18, 3); c.fill();
  c.fillStyle = C.woodD; rr(176, WB.top + 40, 574, 26, 4); c.fill();
  c.fillStyle = C.wood; rr(156, WB.top, 614, 44, 6); c.fill(); c.fillStyle = C.woodL; c.fillRect(160, WB.top + 3, 606, 6);
  // on the bench: a vise, a hammer, a tire
  c.fillStyle = C.ink; rr(226, WB.top - 64, 26, 64, 4); c.fill(); rr(270, WB.top - 64, 26, 64, 4); c.fill(); rr(214, WB.top - 22, 96, 22, 4); c.fill(); c.fillStyle = C.steel; rr(196, WB.top - 50, 122, 9, 4); c.fill();
  c.save(); c.translate(430, WB.top - 8); c.rotate(-0.06); c.fillStyle = C.woodL; rr(-70, -7, 130, 14, 6); c.fill(); c.fillStyle = C.ink2; rr(48, -24, 34, 46, 5); c.fill(); c.restore();
  tire(640, WB.top - 94, 92, 0.4 + th * 2, { shadow: false });
  c.restore();
  for (let j = 0; j < 4; j++) {
    const y = WB.fl - (j + 1) * (WB.short / 4);
    c.save(); c.translate(WB.rx + sx, y + WB.short / 8); c.scale(pulse, pulse);
    rr(-75, -WB.short / 8, 150, WB.short / 4 - 1.5, 3); c.fillStyle = j % 2 ? '#b83228' : C.red; c.fill(); c.fillStyle = C.redD; c.fillRect(-75, -WB.short / 8, 18, WB.short / 4 - 1.5);
    c.fillStyle = '#efe4c6'; c.fillRect(66, -WB.short / 8 + 3, 7, WB.short / 4 - 7.5); c.restore();
  }
  const fp = E.inOut(P(t, K.found - 0.05, 0.4)) * (1 - E.out(P(t, K.propping - 0.1, 0.2)));
  if (fp > 0.01) { c.save(); c.strokeStyle = C.red; c.lineWidth = 6; c.lineCap = 'round'; c.setLineDash([16, 12]); c.beginPath(); c.ellipse(WB.rx, WB.fl - WB.short / 2, 112, 62, 0, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * fp); c.stroke(); c.restore(); }
  c.restore();
  rr(120, 640, 720, 610, 18); c.strokeStyle = C.ink; c.lineWidth = 5; c.stroke();
  c.restore();
}

// ------------------------------------------------------------------ stop 5: seven francs, then stars
function scene5(t) {
  const roll = E.inOut(P(t, K.y1926 - 0.1, 0.55));
  const mp = pop(t, K.y1920 - 0.08, 0.42);
  if (mp > 0) milestone(232, 520, 1.05 * mp, { year: 1920, tens: 2, ones: roll * 6, sy: 1 + 0.06 * dsin(t - K.y1926, 14, 5) });
  const open = E.inOut(P(t, K.guide5 - 0.12, 0.55));
  const bx = lerp(315, 480, open), by = 842, bump = 1 + 0.04 * dsin(t - K.price, 14, 5);
  const right = () => { const p = pop(t, K.restaurants5 - 0.06, 0.4); if (p > 0) pic(2, 0, 30, 0.9 * p); };
  c.save(); c.translate(480, by); c.scale(bump, bump); c.translate(-480, -by);
  openBook(bx, by, 330, 450, open, { right, a: E.out(P(t, K.b[5] - 0.3, 0.4)) });
  c.restore();
  // the price tag
  const tp = pop(t, K.price - 0.1, 0.4), gone = E.in(P(t, K.guide5 - 0.45, 0.35));
  if (tp > 0 && gone < 1) {
    const tau = Math.max(0, t - K.price + 0.1), th = 0.16 + 0.85 * Math.exp(-3 * tau) * Math.cos(8.5 * tau) + gone * 1.2;
    c.save(); c.translate(612, by - 225 + 36 + gone * 520); c.globalAlpha *= 1 - gone;
    c.strokeStyle = C.ink2; c.lineWidth = 4; c.beginPath(); c.moveTo(-14, -8); c.lineTo(0, 0); c.stroke();
    c.rotate(th); c.scale(tp, tp);
    c.save(); shadow(true, 0.3, 'rgba(50,30,10,0.4)'); c.beginPath(); c.moveTo(0, 28); c.lineTo(38, -34); c.lineTo(222, -34); c.lineTo(222, 90); c.lineTo(38, 90); c.closePath(); c.fillStyle = '#fff8e6'; c.fill(); c.restore();
    c.strokeStyle = C.ink; c.lineWidth = 5; c.lineJoin = 'round'; c.stroke(); disc(34, 28, 10, C.paper); ring(34, 28, 10, C.ink, 4);
    const sp7 = pop(t, K.seven - 0.06, 0.36); if (sp7 > 0) { c.save(); c.translate(131, 28); c.scale(sp7, sp7); txt('7 francs', 0, 19, 50, { fam: 'Osw', w: 700, col: C.ink }); c.restore(); }
    c.restore();
  }
  // the star
  const st = t - (K.stars5 - 0.1);
  if (st > 0) {
    const u = E.out(clamp(st / 0.5)), x = lerp(645, 600, u), y = lerp(by + 20, 440, u) - Math.sin(u * Math.PI) * 40, R = lerp(26, 112, u) * (1 + 0.16 * dsin(st - 0.5, 12, 5));
    rays(600, 440, 16, 140, 140 + 70 * E.out(P(st, 0.42, 0.5)), 7, C.gold, clamp((st - 0.42) * 6) * (1 - P(st, 0.7, 0.6)), st * 0.5);
    drawBurst(BURST5, 600, 440, st - 0.46, 1.2, 620);
    star5(x, y, R, { rot: (1 - u) * -1.2, shadow: 0.35 });
  }
}

// ------------------------------------------------------------------ stop 6: the lesson
let LPX = 96;
function scene6(t) {
  const lp = E.out(P(t, K.lesson - 0.12, 0.4));
  if (lp > 0) { c.letterSpacing = '9px'; txt('THE LESSON', 484, 452 + (1 - lp) * 16, 46, { fam: 'Osw', w: 600, col: C.red, a: lp }); c.letterSpacing = '0px'; c.fillStyle = rgba(C.red, lp); c.fillRect(480 - 60 * lp, 476, 120 * lp, 5); }
  kline(K.R.be, 480, 650, LPX, t, { cap: true });
  kline(K.R.sale, 480, 650 + LPX * 1.28, LPX, t, { cap: true, col: C.red });
  // a side road on the map: the guide goes first, the tire follows
  const gy = 1128, a0 = E.out(P(t, K.b[6] - 0.1, 0.4));
  c.save(); c.globalAlpha *= a0;
  c.fillStyle = rgba(C.tan, 0.9); c.fillRect(-40, gy - 39, 990, 78); c.fillStyle = C.ink2; c.fillRect(-40, gy - 32, 1000, 64);
  c.fillStyle = rgba(C.paperL, 0.9); const off = (t * 26) % 60; for (let x = 880 - off; x > -100; x -= 60) c.fillRect(x, gy - 2.5, 30, 5);
  c.restore();
  const drift = Math.max(0, t - K.first) * 12;
  const bx = lerp(-140, 600, E.out(P(t, K.useful - 0.08, 0.85))) + drift;
  const tx = lerp(-150, 318, E.out(P(t, K.sale - 0.05, 1.0))) + drift;
  if (t > K.sale - 0.05) tire(tx, gy - 34, 74, tx / 74, {});
  if (t > K.useful - 0.08) { const bob = Math.abs(Math.sin(t * 7)) * 5 * (1 - P(t, K.first + 0.2, 0.5)); c.save(); c.translate(bx, gy - 44 - bob); c.rotate(0.05); c.translate(-68, 0); c.save(); shadow(true, 0.25, 'rgba(50,30,10,0.4)'); coverFace(136, 188); c.restore(); c.restore(); }
}

// ------------------------------------------------------------------ stop 7: Busier, on the night sheet
const NODES = [690, 914, 1138];
let LK = null, QPX = 64;
function layoutLockup() {
  const D = 200, st = D * 0.18, Rc = (D - st) / 2;
  let wp = 146, ww = tw('Busier', wp, 600);
  while (D + 34 + ww > 660) { wp -= 2; ww = tw('Busier', wp, 600); }
  const total = D + 34 + ww, left = 480 - total / 2;
  LK = { D, st, Rc, wp, ww, mx: left + D / 2, my: 720, wx: left + D + 34 };
  LK.nx = LK.mx + Rc * Math.cos(-Math.PI / 4); LK.ny = LK.my + Rc * Math.sin(-Math.PI / 4); LK.nr = st * 0.62;
}
function garage(x, y, s, t) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const g = c.createRadialGradient(0, 70, 10, 0, 70, 260); g.addColorStop(0, rgba('#ffd27a', 0.28 + 0.04 * Math.sin(t * 2.2))); g.addColorStop(1, rgba('#ffd27a', 0)); c.fillStyle = g; c.fillRect(-270, -190, 540, 520);
  rr(-170, -70, 340, 170, 8); c.fillStyle = '#2b3f68'; c.fill(); c.strokeStyle = '#4a639a'; c.lineWidth = 4; c.stroke();
  c.fillStyle = '#3a5288'; rr(-186, -92, 372, 30, 8); c.fill();
  rr(-112, -34, 150, 134, [6, 6, 0, 0]); c.fillStyle = '#ffdf9c'; c.fill();                 // the open bay, lit
  c.fillStyle = '#1c2a48'; for (let i = 0; i < 3; i++) c.fillRect(-112, -34 + i * 15, 150, 11);  // the door rolled up
  tire(-37, 62, 34, t * 0.4, { shadow: false, rim: '#8d99a6', hub: '#c9d3e0' });
  rr(66, -24, 76, 62, 5); c.fillStyle = '#ffdf9c'; c.fill(); c.fillStyle = '#2b3f68'; c.fillRect(102, -24, 4, 62); c.fillRect(66, 5, 76, 4);
  ring(0, -128, 26, '#cfd9ea', 9); disc(0, -128, 7, '#cfd9ea'); c.fillStyle = '#4a639a'; c.fillRect(-3, -102, 6, 12);
  c.restore();
}
// a card of the system; its content is drawn in the card's own coordinates (centre 0,0; 576 by 200)
function card(y, p) { c.save(); c.translate(550, y); c.scale(0.94 + 0.06 * p, 0.94 + 0.06 * p); c.globalAlpha *= clamp(p * 1.5); shadow(true, 0.3, 'rgba(0,0,0,0.5)'); rr(-288, -100, 576, 200, 24); c.fillStyle = C.night2; c.fill(); shadow(false); c.strokeStyle = '#33487a'; c.lineWidth = 2.5; c.stroke(); }
function node(y, p) { if (p <= 0) return; disc(205, y, 24 * p, C.night); ring(205, y, 22 * p, C.blue, 8); disc(205, y, 8 * p, C.blue2); c.strokeStyle = C.blue; c.lineWidth = 6; c.beginPath(); c.moveTo(229, y); c.lineTo(229 + 33 * p, y); c.stroke(); }
function check(x, y, r, p) { if (p <= 0) return; disc(x, y, r * p, C.blue); c.strokeStyle = '#ffffff'; c.lineWidth = r * 0.24; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(x - r * 0.42 * p, y + r * 0.02); c.lineTo(x - r * 0.1 * p, y + r * 0.32 * p); c.lineTo(x + r * 0.44 * p, y - r * 0.3 * p); c.stroke(); }
const MX = 124, MY = -6, MW = 146, MH = 92;   // the small picture at the lower right of each card
function scene7(t) {
  for (const m of TWINK) { const a = 0.35 + 0.65 * Math.sin(t * m.f + m.p) ** 2; disc(m.x, m.y, m.s, '#ffd27a', a * 0.8); }
  const out = E.inOut(P(t, K.url - 0.34, 0.34));
  if (out < 1) {
    c.save(); c.globalAlpha *= 1 - out; c.translate(0, -out * 50);
    // the question, under the little red guide
    const qa = 1 - E.inOut(P(t, K.for7 - 0.16, 0.26));
    if (qa > 0) {
      const ba = qa * E.out(P(t, K.b[7] - 0.1, 0.4)), by = 520 + Math.sin(t * 1.6) * 8;
      const g = c.createRadialGradient(480, by, 10, 480, by, 260); g.addColorStop(0, rgba('#ffd27a', 0.26 * ba)); g.addColorStop(1, rgba('#ffd27a', 0)); c.fillStyle = g; c.fillRect(200, by - 280, 560, 560);
      c.save(); c.globalAlpha *= ba; c.translate(480, by); c.rotate(-0.06 + Math.sin(t * 1.1) * 0.02); c.translate(-80, 0); coverFace(160, 220); c.restore();
      kline(K.R.q1, 480, 800, QPX, t, { col: C.cream, a: qa, cap: true }); kline(K.R.q2, 480, 800 + QPX * 1.3, QPX, t, { col: C.goldL, a: qa });
    }
    // for a garage, Busier is one system
    const ta = 1 - E.inOut(P(t, K.busier - 0.14, 0.2));
    if (ta > 0) kline(K.R.forg, 480, 346, 50, t, { col: C.cream, a: ta * 0.9, w: 600, cap: true });
    kline(K.R.sys, 480, 346, 54, t, { col: C.cream });
    const gp = pop(t, K.garage - 0.1, 0.45, 1.3);
    if (gp > 0) garage(480, 470, 0.64 * gp, t);
    // the route from the garage to each part of the system
    const seg = [E.inOut(P(t, K.system - 0.1, Math.max(0.3, K.fast - K.system))), E.inOut(P(t, K.your7 - 0.26, 0.3)), E.inOut(P(t, K.and7 - 0.12, 0.3))];
    c.strokeStyle = C.blue; c.lineWidth = 8; c.lineCap = 'round'; c.lineJoin = 'round';
    const Y0 = 536, Y1 = 560;
    if (seg[0] > 0) { const d = seg[0] * (24 + 247 + (NODES[0] - 22 - (Y1 + 28)) + 44); c.beginPath(); c.moveTo(480, Y0); c.lineTo(480, Y0 + Math.min(d, 24)); if (d > 24) c.lineTo(480 - Math.min(d - 24, 247), Y1); if (d > 271) { c.arcTo(205, Y1, 205, Y1 + 28, 28); c.lineTo(205, Math.min(NODES[0] - 22, Y1 + 28 + Math.max(0, d - 315))); } c.stroke(); }
    for (let i = 1; i < 3; i++) if (seg[i] > 0) { c.beginPath(); c.moveTo(205, NODES[i - 1] + 22); c.lineTo(205, lerp(NODES[i - 1] + 22, NODES[i] - 22, seg[i])); c.stroke(); }
    const cp = [pop(t, K.fast - 0.14, 0.4, 1.2), pop(t, K.your7 - 0.04, 0.4, 1.2), pop(t, K.chat - 0.14, 0.4, 1.2)];
    cp.forEach((p, i) => node(NODES[i], p));
    const mini = () => { rr(MX, MY, MW, MH, 10); c.fillStyle = '#f4f7fc'; c.fill(); };
    // 1: a fast website
    if (cp[0] > 0) {
      card(NODES[0], cp[0]);
      kline(K.R.f1, -256, -30, 54, t, { align: 'left', col: C.cream, cap: true });
      const lp = E.outExpo(P(t, K.fast - 0.02, 0.32)); rr(-256, 22, 320, 14, 7); c.fillStyle = '#22335a'; c.fill(); rr(-256, 22, 320 * lp, 14, 7); c.fillStyle = C.blue; c.fill();
      for (let j = 0; j < 3; j++) { const sa = clamp(1 - Math.abs((t - K.fast - 0.05 - j * 0.05) / 0.25 - 0.5) * 2); if (sa > 0) { c.fillStyle = rgba(C.blue2, 0.7 * sa); c.fillRect(-256 + 320 * lp - 90 - j * 30, 50 + j * 10, 70, 3); } }
      mini(); c.fillStyle = '#d6deec'; rr(MX, MY, MW, 20, [10, 10, 0, 0]); c.fill(); for (let j = 0; j < 3; j++) disc(MX + 13 + j * 13, MY + 10, 3.5, '#9fb0cc');
      const bl = [[MX + 10, MY + 28, MW - 20, 26, C.blue2], [MX + 10, MY + 60, 60, 10, '#c3cfe2'], [MX + 10, MY + 74, 60, 10, '#c3cfe2'], [MX + 80, MY + 60, MW - 90, 24, '#ffd27a']];
      bl.forEach(([x, y, w, h, col], j) => { const bp = E.outExpo(P(t, K.fast + 0.02 + j * 0.03, 0.18)); if (bp > 0) { c.save(); c.globalAlpha *= bp; rr(x, y + (1 - bp) * 8, w, h, 4); c.fillStyle = col; c.fill(); c.restore(); } });
      c.restore();
    }
    // 2: your Google profile completed
    if (cp[1] > 0) {
      card(NODES[1], cp[1]);
      kline(K.R.f2, -256, -30, 54, t, { align: 'left', col: C.cream, cap: true });
      check(-236, 40, 20, pop(t, K.completed - 0.06, 0.36));
      kline(K.R.f2b, -204, 54, 42, t, { align: 'left', col: C.blue2, w: 600 });
      mini(); disc(MX + 22, MY + 20, 12, C.blue2); c.fillStyle = '#c3cfe2'; rr(MX + 42, MY + 12, 88, 8, 4); c.fill(); rr(MX + 42, MY + 25, 58, 6, 3); c.fill();
      [K.google, K.profile, K.completed].forEach((tt, j) => { const y = MY + 42 + j * 16; c.fillStyle = '#dde4f0'; rr(MX + 30, y, 106, 8, 4); c.fill(); const rp = E.out(P(t, tt, 0.25)); c.fillStyle = '#9fb0cc'; rr(MX + 30, y, 106 * rp, 8, 4); c.fill(); check(MX + 16, y + 4, 6.5, pop(t, tt + 0.18, 0.3)); });
      c.restore();
    }
    // 3: a chat that answers day and night from your own information
    if (cp[2] > 0) {
      card(NODES[2], cp[2]);
      kline(K.R.f3, -256, -30, 54, t, { align: 'left', col: C.cream, cap: true });
      kline(K.R.f3b, -256, 24, 42, t, { align: 'left', col: C.goldL, w: 600 });
      kline(K.R.f3c, -256, 70, 30, t, { align: 'left', col: C.blue2, w: 600, gap: 0.24 });
      const b1 = pop(t, K.chat - 0.02, 0.34), b2 = pop(t, K.answers - 0.04, 0.34);
      if (b1 > 0) { c.save(); c.translate(MX + 34, MY + 14); c.scale(b1, b1); rr(-30, -17, 84, 34, 14); c.fillStyle = '#3a4f80'; c.fill(); for (let j = 0; j < 3; j++) disc(-8 + j * 20, 0, 4, '#cfd9ea'); c.restore(); }
      if (b2 > 0) { c.save(); c.translate(MX + 104, MY + 62); c.scale(b2, b2); rr(-58, -19, 100, 38, 15); c.fillStyle = C.blue; c.fill(); c.fillStyle = '#ffffff'; rr(-44, -8, 68, 6, 3); c.fill(); rr(-44, 4, 44, 6, 3); c.fill(); c.restore(); }
      const dn = E.inOut(P(t, K.night7 - 0.1, 0.3)), dp = pop(t, K.day - 0.06, 0.34);
      if (dp > 0) {
        c.save(); c.translate(MX + 122, MY + 12); c.scale(dp, dp);
        if (dn < 1) { c.save(); c.globalAlpha *= 1 - dn; disc(0, 0, 11, C.goldL); rays(0, 0, 8, 15, 21, 3.5, C.goldL, 1, t * 0.6); c.restore(); }
        if (dn > 0) { c.save(); c.globalAlpha *= dn; c.beginPath(); c.arc(0, 0, 14, 0, 7); c.clip(); c.fillStyle = '#e8eefc'; c.fillRect(-16, -16, 32, 32); disc(7, -5, 12, C.night2); c.restore(); }
        c.restore();
      }
      const ip = pop(t, K.own - 0.06, 0.36);
      if (ip > 0) { c.save(); c.translate(MX + 22, MY + 64); c.scale(ip, ip); rr(-15, -19, 30, 38, 4); c.fillStyle = '#f4f7fc'; c.fill(); c.fillStyle = '#9fb0cc'; for (let j = 0; j < 4; j++) c.fillRect(-9, -11 + j * 7.5, j === 3 ? 11 : 18, 3); c.restore(); }
      c.restore();
    }
    c.restore();
  }
  lockup(t);
}
function lockup(t) {
  const rp = E.inOut(P(t, K.url - 0.2, 0.42));
  if (rp <= 0) return;
  const fl = Math.sin(t * 1.3) * 3, my = LK.my + fl;
  const glow = c.createRadialGradient(LK.mx, my, 10, LK.mx, my, 340);
  glow.addColorStop(0, rgba(C.blue, (0.3 + 0.06 * Math.sin(t * 2)) * rp)); glow.addColorStop(1, rgba(C.blue, 0));
  c.fillStyle = glow; c.fillRect(LK.mx - 350, my - 350, 700, 700);
  const wp = E.outExpo(P(t, K.url + 0.18, 0.62));
  if (wp > 0) { c.save(); c.beginPath(); c.rect(LK.mx + LK.D / 2 - 6, 0, 1080, 1920); c.clip(); txt('Busier', lerp(LK.mx - LK.ww * 0.5, LK.wx, wp), my + LK.wp * 0.35, LK.wp, { w: 600, col: C.cream, align: 'left' }); c.restore(); }
  c.save(); c.strokeStyle = C.blue; c.lineWidth = LK.st; c.lineCap = rp < 1 ? 'round' : 'butt';
  c.beginPath(); if (rp >= 0.999) c.arc(LK.mx, my, LK.Rc, 0, Math.PI * 2); else c.arc(LK.mx, my, LK.Rc, -Math.PI / 4, -Math.PI / 4 + Math.PI * 2 * rp); c.stroke(); c.restore();
  if (rp >= 1) { const ha = t * 1.1; c.save(); c.strokeStyle = rgba(C.blue2, 0.35); c.lineWidth = LK.st * 0.34; c.lineCap = 'round'; c.beginPath(); c.arc(LK.mx, my, LK.Rc, ha, ha + 0.6); c.stroke(); c.restore(); }
  const nt = E.outBack(P(t, K.url + 0.1, 0.35));
  if (nt > 0) {
    const nx = LK.nx, ny = LK.ny + fl;
    for (let k = 0; k < 3; k++) { const tp = K.url + 0.8 + k * 1.5, p = P(t, tp, 1.1); if (p > 0 && p < 1) ring(nx, ny, LK.nr + p * 60, C.blue2, 4 * (1 - p), 1 - p); }
    disc(nx, ny, LK.nr * nt, C.blue2);
  }
  const ta = E.out(P(t, K.url + 0.45, 0.5)), ua = E.out(P(t, K.url + 0.62, 0.5));
  if (ta > 0) txt('More booked customers.', 480, my + 190 + (1 - ta) * 30, 50, { w: 500, col: C.cream, a: ta * 0.94 });
  if (ua > 0) txt('busier.ca', 480, my + 262 + (1 - ua) * 30, 50, { w: 600, col: C.blue2, a: ua });
}

// ------------------------------------------------------------------ the frame
const SCENES = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7];
function render(i, t) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; shadow(false); c.letterSpacing = '0px';
  const camY = camYat(t), [dx, dy, s] = camShake(t);
  c.setTransform(S0 * s, 0, 0, S0 * s, S0 * (480 * (1 - s) + dx), S0 * (780 * (1 - s) + dy - camY * s)); setSC(S0 * s);
  // the sheets
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = camY > NB - 960 ? C.night : C.paper; c.fillRect(0, 0, WIDTH, HEIGHT); c.restore();
  for (let k = -1; k < 7; k++) { const y = k * H; if (y > camY + 2000 || y + H < camY - 80) continue; c.save(); if (k & 1) { c.translate(1080, 0); c.scale(-1, 1); } c.drawImage(TILE, -30, y, 1140, H + 1); c.restore(); }
  if (NB < camY + 2000) {
    c.drawImage(TILEN, -30, NB, 1140, H + 400);
    const g = c.createLinearGradient(0, NB - 46, 0, NB); g.addColorStop(0, 'rgba(40,25,5,0)'); g.addColorStop(1, 'rgba(40,25,5,0.32)'); c.fillStyle = g; c.fillRect(-30, NB - 46, 1140, 46);
    c.fillStyle = 'rgba(255,255,255,0.14)'; c.fillRect(-30, NB, 1140, 3);
  }
  drawRoad(camY, t);
  for (let k = 0; k < 8; k++) { const y = k * H; if (y > camY + 1960 || y + 1960 < camY) continue; c.save(); c.translate(0, y); SCENES[k](t); c.restore(); }
  // a soft warm vignette, then grain
  c.setTransform(S0, 0, 0, S0, 0, 0);
  const v = c.createRadialGradient(540, 860, 520, 540, 860, 1250); v.addColorStop(0, 'rgba(30,18,0,0)'); v.addColorStop(1, 'rgba(30,18,0,0.2)'); c.fillStyle = v; c.fillRect(0, 0, 1080, 1920);
  grain(i);
}

async function init() {
  const fonts = [
    new FontFace('Inst', 'url(/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2)', { weight: '400 700' }),
    new FontFace('Osw', 'url(/harness/node_modules/@fontsource/oswald/files/oswald-latin-600-normal.woff2)', { weight: '600' }),
    new FontFace('Osw', 'url(/harness/node_modules/@fontsource/oswald/files/oswald-latin-700-normal.woff2)', { weight: '700' }),
    new FontFace('Bebas', 'url(/harness/node_modules/@fontsource/bebas-neue/files/bebas-neue-latin-400-normal.woff2)', { weight: '400' }),
    new FontFace('Play', 'url(/harness/node_modules/@fontsource/playfair-display/files/playfair-display-latin-600-italic.woff2)', { weight: '600' }),
  ];
  for (const f of fonts) { await f.load(); document.fonts.add(f); }
  await document.fonts.ready;
  TL = await (await fetch('../timeline.json')).json();
  K = buildKeys(TL);
  TRAV = [null]; for (let k = 1; k < 8; k++) TRAV.push(k === 6 ? [K.b[k] - 0.12, 0.6] : [K.b[k] - 0.45, 0.65]);
  makeGrain(); TILE = makeTile(false); TILEN = makeTile(true); makeCars(); layoutLockup();
  NUM1 = tw('3,000', 172, 400, 'Bebas');
  QPX = Math.min(fitPx(K.R.q1.map((w) => clean(w.w)).join(' '), 690, 76), fitPx(K.R.q2.map((w) => clean(w.w)).join(' '), 690, 76));
  LPX = Math.min(fitPx(K.R.be.map((w) => clean(w.w)).join(' '), 690, 110), fitPx(K.R.sale.map((w) => clean(w.w)).join(' '), 690, 110));
  BURST5 = makeBurst(19, 26, { v0: 320, dv: 460, cols: [C.gold, C.goldL, C.goldD, C.red], s0: 10, ds: 12 });
  IMPACTS.push({ t: K.red2 + 0.02, amp: 10 }, { t: K.stars5 + 0.36, amp: 9 }, { t: K.stars0, amp: 5 }, { t: K.propping + 0.36, amp: 7 }, { t: K.few1b + 0.26, amp: 4 });
  window.KF = { width: WIDTH, height: HEIGHT, fps: 30, duration: TL.duration, canvas, marks: TL.beats.map((b, i) => ({ name: 'b' + i, t: b.start + 0.5 })), render: (i, t) => render(i, t) };
  render(0, 0);
  window.KF_READY = true;
}
init().catch((e) => { console.error('init failed', e && e.stack ? e.stack : e); document.body.setAttribute('data-error', String(e && e.message ? e.message : e)); });
