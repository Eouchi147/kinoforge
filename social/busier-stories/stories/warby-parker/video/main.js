// Warby Parker, "Sold out in three weeks": motion graphics in canvas 2D.
// Visual grammar: everything is seen through a pair of glasses. Each beat opens through a lens-shaped wipe
// (a pair of lenses grows from the centre until it fills the frame), on an optician's field: linen hatch and a
// faint tumbling E chart. Every cue is a word lookup in ../timeline.json, never a typed-in second.
import {
  c, C, setCtx, setSC, clamp, lerp, P, E, spring, dsin, smooth, rng, mix, rgba, rr, shadow, font, txt, tw,
  maskWord, ring, disc, figure, bubblePath, rays, makeBurst, drawBurst, odoDigit,
} from './kit.js';

const q = new URLSearchParams(location.search);
const WIDTH = +(q.get('w') || 1080), HEIGHT = +(q.get('h') || 1920);
const canvas = document.createElement('canvas');
canvas.width = WIDTH; canvas.height = HEIGHT;
document.body.appendChild(canvas);
setCtx(canvas.getContext('2d'));
const S0 = WIDTH / 1080;
let K = null;

// ------------------------------------------------------------------ timeline keys (looked up by word, never by second)
function buildKeys(tl) {
  const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
  const W = (txt0, beat, n = 0) => {
    const m = tl.words.filter((w) => w.beat === beat && norm(w.w) === norm(txt0));
    if (!m[n]) { const msg = `TIMELINE: word not found: "${txt0}" (#${n}) in beat ${beat}`; console.error(msg); throw new Error(msg); }
    return m[n];
  };
  const s = (a, b, n) => W(a, b, n).start;
  const k = { b: tl.beats.map((b) => b.start), dur: tl.duration };
  if (k.b.length !== 8) throw new Error('TIMELINE: expected 8 beats');
  Object.assign(k, {
    glasses0: s('glasses', 0), startup: s('startup', 0), hit: s('hit', 0), first: s('first', 0), year: s('year', 0), sales: s('sales', 0), target: s('target', 0),
    three: s('three', 0), weeks: s('weeks', 0), complaints: s('complaints', 0), started0: s('started', 0),
    warby: s('warby', 1), parker: s('parker', 1), launched: s('launched', 1), online: s('online', 1), february: s('february', 1), y2010: s('2010', 1),
    selling: s('selling', 1), glasses1: s('glasses', 1), far: s('far', 1), less: s('less', 1), usual: s('usual', 1), price: s('price', 1),
    gq: s('gq', 2), vogue: s('vogue', 2), wrote: s('wrote', 2), about2: s('about', 2),
    ran: s('ran', 3), stock: s('stock', 3), waitlist: s('waitlist', 3), reached: s('reached', 3), about3: s('about', 3), n20k: s('20000', 3), people3: s('people', 3),
    people4: s('people', 4), calling: s('calling', 4), complain: s('complain', 4), founders: s('founders', 4), apologized: s('apologized', 4),
    explained: s('explained', 4), company: s('company', 4), just: s('just', 4), started4: s('started', 4),
    some: s('some', 5), customers5: s('customers', 5), came: s('came', 5), apartment: s('apartment', 5), found5: s('found', 5), couch: s('couch', 5),
    taking: s('taking', 5), orders: s('orders', 5), calls: s('calls', 5),
    lesson: s('lesson', 6), getting: s('getting', 6), found6: s('found', 6), half: s('half', 6), job6: s('job', 6), every6: s('every', 6),
    customer6: s('customer', 6), reaches: s('reaches', 6), needs: s('needs', 6), answer6: s('answer', 6),
    demand: s('demand', 7), doubled: s('doubled', 7), tomorrow: s('tomorrow', 7), who: s('who', 7), answer7: s('answer', 7), call: s('call', 7),
    busier: s('busier', 7), one7: s('one', 7), system: s('system', 7), answers: s('answers', 7), all7: s('all', 7),
    ai: s('ai', 7), receptionist: s('receptionist', 7), phone7: s('phone', 7), callers: s('callers', 7), own: s('own', 7), language: s('language', 7),
    chat: s('chat', 7), website: s('website', 7), online7: s('online', 7), booking: s('booking', 7), day7: s('day', 7), night: s('night', 7), url: s('busierca', 7),
  });
  for (const [name, v] of Object.entries(k)) if (typeof v === 'number' && !Number.isFinite(v)) throw new Error(`TIMELINE: bad key ${name}`);
  const b6 = tl.words.filter((w) => w.beat === 6);
  const li = b6.findIndex((w) => norm(w.w) === 'getting');
  if (li < 0 || b6.length - li !== 15) { const msg = 'TIMELINE: lesson words changed'; console.error(msg); throw new Error(msg); }
  k.lessonWords = b6.slice(li);
  // any cue name that was never looked up fails loudly instead of turning into NaN
  return new Proxy(k, { get(o, p) { if (typeof p === 'string' && !(p in o)) { const msg = `TIMELINE: unknown cue K.${p}`; console.error(msg); throw new Error(msg); } return o[p]; } });
}

// ------------------------------------------------------------------ fields: linen hatch, tumbling E chart, light
const SCH = {
  green: { bg: C.green, ink: C.cream, light: 'rgba(235,162,60,0.16)', a: 0.05, vig: 0.5 },
  cream: { bg: C.cream, ink: C.green, light: 'rgba(255,255,255,0.7)', a: 0.055, vig: 0.16 },
  ox: { bg: C.ox, ink: C.cream, light: 'rgba(229,71,58,0.22)', a: 0.05, vig: 0.58 },
  dark: { bg: '#0b221d', ink: C.cream, light: 'rgba(235,162,60,0.1)', a: 0.045, vig: 0.55 },
};
function busierScheme(t) {
  const n = smooth(K.day7 - 0.1, K.night + 0.45, t);
  if (n <= 0) return SCH.cream;
  return {
    bg: n < 0.5 ? mix(C.cream, '#d98d5f', n * 2) : mix('#d98d5f', '#0a1d19', (n - 0.5) * 2), ink: mix(C.green, C.cream, n),
    light: `rgba(${Math.round(lerp(255, 47, n))},${Math.round(lerp(255, 125, n))},${Math.round(lerp(255, 246, n))},${lerp(0.7, 0.16, n)})`,
    a: lerp(0.055, 0.045, n), vig: lerp(0.16, 0.5, n),
  };
}
// tumbling E chart rows (shapes, not letters): size shrinks row by row, orientation seeded
const ECHART = (() => {
  const r = rng(5), rows = [];
  let y = 1300;
  for (const [sz, n] of [[110, 3], [84, 4], [64, 5], [50, 7], [38, 9], [30, 11], [24, 14]]) {
    const gap = sz * 0.9, wdt = n * sz + (n - 1) * gap;
    rows.push(Array.from({ length: n }, (_, i) => ({ x: 480 - wdt / 2 + i * (sz + gap), y, s: sz, rot: Math.floor(r() * 4) })));
    y += sz * 1.7;
  }
  return rows.flat();
})();
function tumblingE(x, y, s, rot) {
  c.save(); c.translate(x + s / 2, y + s / 2); c.rotate(rot * Math.PI / 2); c.translate(-s / 2, -s / 2);
  const b = s * 0.2; c.fillRect(0, 0, b, s); c.fillRect(0, 0, s, b); c.fillRect(0, s * 0.4, s, b); c.fillRect(0, s - b, s, b);
  c.restore();
}
function background(sch, t) {
  c.fillStyle = sch.bg; c.fillRect(0, 0, 1080, 1920);
  let g = c.createRadialGradient(330, 420, 0, 330, 420, 1300);
  g.addColorStop(0, sch.light); g.addColorStop(1, 'rgba(0,0,0,0)');
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  c.save(); c.strokeStyle = sch.ink; c.fillStyle = sch.ink;
  // linen: fine diagonal hatch drifting slowly
  c.globalAlpha = sch.a * 0.55; c.lineWidth = 1.4; c.beginPath();
  const off = (t * 6) % 16;
  for (let x = -1920 + off; x < 1080; x += 16) { c.moveTo(x, 0); c.lineTo(x + 1920, 1920); }
  c.stroke();
  // the chart, low in the frame under the caption band, breathing
  c.globalAlpha = sch.a * 1.15;
  const dy = Math.sin(t * 0.35) * 10;
  for (const e of ECHART) tumblingE(e.x + Math.sin(t * 0.5 + e.y * 0.01) * 4, e.y + dy, e.s, e.rot);
  // an optometer dial top right: ticks rotating slowly
  c.globalAlpha = sch.a * 2.4; c.lineWidth = 3;
  c.save(); c.translate(905, 180); c.rotate(t * 0.12);
  for (let k = 0; k < 48; k++) { const a = (k / 48) * Math.PI * 2, r0 = k % 4 ? 92 : 80; c.beginPath(); c.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); c.lineTo(Math.cos(a) * 104, Math.sin(a) * 104); c.stroke(); }
  c.restore();
  c.beginPath(); c.arc(905, 180, 56, 0, Math.PI * 2); c.stroke();
  // focus crosshair top left
  c.globalAlpha = sch.a * 2.2; c.lineWidth = 2.5;
  for (let k = 0; k < 3; k++) { c.beginPath(); c.arc(110, 170, 18 + k * 20 + Math.sin(t * 1.2 + k) * 2, 0, Math.PI * 2); c.stroke(); }
  c.restore();
  g = c.createRadialGradient(500, 820, 460, 500, 820, 1350);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(3,10,8,${sch.vig})`);
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
}
const IMPACTS = [];
function applyCam(t) {
  let x = Math.sin(t * 0.29) * 5 + Math.sin(t * 0.77 + 1) * 2, y = Math.cos(t * 0.25) * 6, s = 1 + 0.012 * Math.sin(t * 0.33);
  for (const im of IMPACTS) {
    const d = t - im.t;
    if (d > 0 && d < 0.7) { const a = im.amp * Math.exp(-d * 9); x += a * Math.sin(d * 71 + im.t); y += a * Math.cos(d * 59 + im.t * 2); }
  }
  const px = 480, py = 760;
  c.setTransform(S0 * s, 0, 0, S0 * s, S0 * (px * (1 - s) + x), S0 * (py * (1 - s) + y));
  setSC(S0 * s);
}
const GRAIN = [];
function makeGrain() {
  for (let g = 0; g < 4; g++) {
    const cv = document.createElement('canvas'); cv.width = cv.height = 256;
    const x = cv.getContext('2d'); const id = x.createImageData(256, 256); const r = rng(77 + g);
    for (let p = 0; p < id.data.length; p += 4) { const v = r() < 0.5 ? 0 : 255; id.data[p] = id.data[p + 1] = id.data[p + 2] = v; id.data[p + 3] = Math.floor(r() * 18); }
    x.putImageData(id, 0, 0); GRAIN.push(cv);
  }
}
function grain(i) {
  const r = rng(1000 + (i >> 1));
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.save(); c.translate(-r() * 256, -r() * 256);
  c.fillStyle = c.createPattern(GRAIN[(i >> 1) % 4], 'repeat'); c.fillRect(0, 0, WIDTH + 256, HEIGHT + 256);
  c.restore();
}

// ------------------------------------------------------------------ the glasses (the film's one recurring object)
// a wayfarer lens: wide flat top, narrower rounded bottom; m morphs it into a circle (used by the Busier ring)
function lensSub(cx, cy, w, h, m = 0) {
  const tW = w / 2, bW = lerp(w * 0.41, w / 2, m), rT = lerp(h * 0.16, h / 2, m), rB = lerp(h * 0.45, h / 2, m);
  c.moveTo(cx, cy - h / 2);
  c.arcTo(cx + tW, cy - h / 2, cx + bW, cy + h / 2, rT);
  c.arcTo(cx + bW, cy + h / 2, cx - bW, cy + h / 2, rB);
  c.arcTo(cx - bW, cy + h / 2, cx - tW, cy - h / 2, rB);
  c.arcTo(cx - tW, cy - h / 2, cx, cy - h / 2, rT);
  c.closePath();
}
const SPOTS = (() => { const r = rng(31); return Array.from({ length: 70 }, () => ({ x: r() * 2 - 1, y: r() * 2 - 1, r: 0.02 + r() * 0.05, d: r() < 0.6 })); })();
const CRACK = (() => { const r = rng(44), segs = []; for (let k = 0; k < 6; k++) { let x = 0, y = 0, a = (k / 6) * Math.PI * 2 + r() * 0.6; const pts = [[0, 0]]; for (let j = 0; j < 4; j++) { const L = 0.09 + r() * 0.12; a += (r() - 0.5) * 0.9; x += Math.cos(a) * L; y += Math.sin(a) * L; pts.push([x, y]); } segs.push(pts); } return segs; })();
const GW = 280, GH = 230, GDX = 175;
function glasses(cx, cy, s, o = {}) {
  const w = GW * s, h = GH * s, dx = GDX * s, fw = (o.fw ?? 24) * s;
  const frame = o.frame || C.amber, frameD = o.frameD || C.tort;
  c.save(); c.translate(cx, cy); if (o.tilt) c.rotate(o.tilt); c.globalAlpha *= o.a ?? 1;
  // temples: short arms going back from the hinges
  c.strokeStyle = frameD; c.lineWidth = fw * 0.6; c.lineCap = 'round';
  for (const sd of [-1, 1]) { c.beginPath(); c.moveTo(sd * (dx + w / 2 + fw * 0.6), -h * 0.36); c.lineTo(sd * (dx + w / 2 + fw * 0.6 + 34 * s), -h * 0.26); c.stroke(); }
  // lens interiors
  for (let k = 0; k < 2; k++) {
    const lx = k ? dx : -dx;
    c.save(); c.beginPath(); lensSub(lx, 0, w, h); c.clip();
    if (o.inside) o.inside(k, lx, 0, w, h);
    else {
      const g = c.createLinearGradient(lx, -h / 2, lx, h / 2);
      g.addColorStop(0, rgba(C.lens, o.lensA ?? 0.3)); g.addColorStop(1, rgba(C.lens, (o.lensA ?? 0.3) * 0.35));
      c.fillStyle = g; c.fillRect(lx - w, -h, w * 2, h * 2);
    }
    // glint: a slanted band of light that can sweep across
    const gp = o.glint ?? 0.25;
    c.globalAlpha *= 0.28; c.fillStyle = C.paper;
    c.beginPath(); const gx = lx - w * 0.9 + gp * w * 1.8;
    c.moveTo(gx, -h); c.lineTo(gx + w * 0.16, -h); c.lineTo(gx - w * 0.24, h); c.lineTo(gx - w * 0.4, h); c.closePath(); c.fill();
    c.restore();
    if (k === 1 && o.crack > 0) {
      c.save(); c.strokeStyle = rgba(C.paper, 0.9); c.lineWidth = 3 * s; c.lineJoin = 'round';
      const ox = lx + w * 0.16, oy = -h * 0.12;
      for (const pts of CRACK) {
        const n = (pts.length - 1) * o.crack;
        c.beginPath(); c.moveTo(ox + pts[0][0] * w, oy + pts[0][1] * w);
        for (let j = 1; j <= Math.ceil(n); j++) { const f = Math.min(1, n - (j - 1)); const [x0, y0] = pts[j - 1], [x1, y1] = pts[j]; c.lineTo(ox + lerp(x0, x1, f) * w, oy + lerp(y0, y1, f) * w); }
        c.stroke();
      }
      disc(ox, oy, 5 * s * o.crack, C.paper, 0.9);
      c.restore();
    }
  }
  // bridge
  c.strokeStyle = frame; c.lineWidth = fw * 0.85; c.lineCap = 'butt';
  c.beginPath(); c.moveTo(-dx + w / 2, -h * 0.2); c.quadraticCurveTo(0, -h * 0.5, dx - w / 2, -h * 0.2); c.stroke();
  // the frame: a ring between the lens and a slightly larger lens, with tortoise spots
  c.beginPath();
  for (const lx of [-dx, dx]) { lensSub(lx, 0, w + fw * 2, h + fw * 2); lensSub(lx, 0, w, h); }
  if (o.shadow !== false) shadow(true, 0.5 * s, 'rgba(3,10,8,0.45)');
  c.fillStyle = frame; c.fill('evenodd'); shadow(false);
  if (o.spots !== false) {
    c.save(); c.clip('evenodd');
    for (const p of SPOTS) { c.fillStyle = p.d ? rgba(frameD, 0.6) : rgba(C.paper, 0.18); c.beginPath(); c.ellipse(p.x * (dx + w * 0.6), p.y * h * 0.62, p.r * 300 * s, p.r * 150 * s, 0.4, 0, Math.PI * 2); c.fill(); }
    c.restore();
  }
  // a thin top highlight on the frame
  c.save(); c.strokeStyle = rgba(C.paper, 0.22); c.lineWidth = 2 * s;
  for (const lx of [-dx, dx]) { c.beginPath(); c.moveTo(lx - w * 0.36, -h / 2 - fw * 0.6); c.lineTo(lx + w * 0.36, -h / 2 - fw * 0.6); c.stroke(); }
  c.restore();
  c.restore();
}

// ------------------------------------------------------------------ small props
function handset(x, y, s, col, rot = 0) { // classic phone receiver
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  c.strokeStyle = col; c.fillStyle = col; c.lineWidth = 15; c.lineCap = 'round';
  c.beginPath(); c.arc(0, 26, 38, Math.PI * 1.2, Math.PI * 1.8); c.stroke();
  for (const sd of [-1, 1]) { c.save(); c.translate(sd * 31, 6); c.rotate(-sd * 0.55); rr(-13, -6, 26, 28, 8); c.fill(); c.restore(); }
  c.restore();
}
function ringLines(x, y, s, col, a) { // the "ringing" arcs either side of a phone
  if (a <= 0.01) return;
  c.save(); c.globalAlpha *= a; c.strokeStyle = col; c.lineWidth = 6 * s; c.lineCap = 'round';
  for (const sd of [-1, 1]) for (let k = 0; k < 2; k++) { c.beginPath(); c.arc(x, y, (52 + k * 20) * s, sd < 0 ? Math.PI * 0.8 : -Math.PI * 0.2, sd < 0 ? Math.PI * 1.2 : Math.PI * 0.2); c.stroke(); }
  c.restore();
}
const ringing = (t, t0, seed = 0) => { if (t < t0) return 0; const ph = ((t - t0 + seed * 0.13) % 0.7) / 0.7; return ph < 0.45 ? Math.sin(ph / 0.45 * Math.PI * 6) * Math.sin(ph / 0.45 * Math.PI) : 0; };
function alertBubble(x, y, r, p, col = C.red) { // red call bubble with a receiver and a "!" badge
  if (p <= 0.01) return;
  c.save(); c.translate(x, y); c.scale(p, p);
  shadow(true, 0.5, 'rgba(20,4,4,0.45)'); c.fillStyle = col; bubblePath(0, 0, r * 2, r * 1.7, r * 0.8, 1, -1); c.fill(); shadow(false);
  handset(0, -r * 0.05, r / 70, C.paper);
  disc(r * 0.82, -r * 0.7, r * 0.36, C.paper);
  font(800, r * 0.5); c.fillStyle = col; c.textAlign = 'center'; c.fillText('!', r * 0.82, -r * 0.52);
  c.restore();
}
function person(x, y, s, col) { // waitlist token: head and shoulders
  disc(x, y - 16 * s, 9 * s, col);
  c.beginPath(); c.ellipse(x, y + 8 * s, 15 * s, 12 * s, 0, Math.PI, 0); c.fillStyle = col; c.fill();
}
function headset(x, foot, s, kind) {
  const bh = 140 * s, hr = (kind === 'ben' ? 38 : 32) * s, hy = foot - bh - 12 * s - (kind === 'dan' ? 37 * s : hr);
  c.save(); c.strokeStyle = C.ink; c.lineWidth = 7 * s; c.lineCap = 'round';
  c.beginPath(); c.arc(x, hy, hr + 8 * s, Math.PI * 1.08, Math.PI * 1.92); c.stroke();
  c.beginPath(); c.moveTo(x + hr + 4 * s, hy + 4 * s); c.quadraticCurveTo(x + hr + 6 * s, hy + hr, x + hr * 0.3, hy + hr * 0.9); c.stroke();
  disc(x + hr + 5 * s, hy + 2 * s, 9 * s, C.ink);
  c.restore();
}
function sprout(x, y, s, g, leaf) {
  c.save(); c.translate(x, y); c.scale(s, s);
  rr(-26, -40, 52, 40, [4, 4, 14, 14]); c.fillStyle = C.amberD; c.fill();
  rr(-30, -46, 60, 12, 4); c.fillStyle = C.amber; c.fill();
  if (g > 0.01) {
    c.strokeStyle = '#6fbf73'; c.lineWidth = 6; c.lineCap = 'round';
    c.beginPath(); c.moveTo(0, -46); c.quadraticCurveTo(-6, -46 - 30 * g, 0, -46 - 60 * g); c.stroke();
    for (const sd of [-1, 1]) {
      const l = clamp(leaf * 1.3 - (sd > 0 ? 0.3 : 0));
      if (l <= 0) continue;
      c.save(); c.translate(0, -46 - 52 * g); c.rotate(sd * (0.9 - 0.2 * l)); c.scale(l, l);
      c.beginPath(); c.ellipse(sd * 18, 0, 20, 9, 0, 0, Math.PI * 2); c.fillStyle = '#7fd083'; c.fill(); c.restore();
    }
  }
  c.restore();
}
function cursor(x, y, s, press) {
  c.save(); c.translate(x, y); c.scale(s * (1 - press * 0.15), s * (1 - press * 0.15));
  shadow(true, 0.3, 'rgba(10,20,16,0.35)');
  c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 48); c.lineTo(12, 37); c.lineTo(21, 57); c.lineTo(29, 53); c.lineTo(20, 34); c.lineTo(36, 34); c.closePath();
  c.fillStyle = C.green; c.fill(); shadow(false); c.strokeStyle = C.paper; c.lineWidth = 3; c.stroke();
  c.restore();
}
const pop = (t, t0, f = 2.6, z = 0.48) => spring(t - t0, f, z);

// ================================================================== BEAT 0: hook (frame 0 is the finished image)
const TRK = { x0: 150, x1: 770, y: 880 }, TGT = { x: 805, y: 880 };
let BURST_HIT, BURST_SOLD;
function sceneHook(t) {
  const tick = (k) => lerp(TRK.x0, TRK.x1, k / 51);
  const red = smooth(K.complaints - 0.1, K.started0 + 0.4, t);
  // glasses: they bounce on "glasses", tilt and crack when the complaints start
  const gb = dsin(t - K.glasses0 + 0.05, 13, 5);
  const tilt = -0.07 * E.outBack(P(t, K.started0 - 0.06, 0.4)) + dsin(t - K.started0, 22, 7) * 0.05;
  const crack = E.outExpo(P(t, K.started0 - 0.03, 0.35));
  glasses(480, 560 - gb * 26, 1 + gb * 0.04, {
    tilt, crack, glint: 0.2 + 0.7 * E.inOut(P(t, K.hit - 0.1, 0.8)),
    inside: (k, lx, ly, w, h) => {
      const g = c.createLinearGradient(lx, -h / 2, lx, h / 2);
      g.addColorStop(0, mix('#5aa595', '#a8473b', red)); g.addColorStop(1, mix('#1b4a40', '#4a1b1a', red));
      c.fillStyle = g; c.fillRect(lx - w, -h, w * 2, h * 2);
      // a tiny target reflected in each lens: what the glasses are looking at
      c.globalAlpha *= 0.35;
      ring(lx + w * 0.12, h * 0.12, 30, C.paper, 6); ring(lx + w * 0.12, h * 0.12, 14, C.paper, 6);
    },
  });
  // the year track: 52 weeks, the fill already at the target
  c.save();
  rr(TRK.x0 - 14, TRK.y - 15, TRK.x1 - TRK.x0 + 28, 30, 15); c.fillStyle = rgba(C.ink, 0.5); c.fill();
  const hk = dsin(t - K.hit + 0.04, 26, 7);
  rr(TRK.x0 - 14, TRK.y - 15, TRK.x1 - TRK.x0 + 28 + hk * 16, 30, 15);
  const g = c.createLinearGradient(TRK.x0, 0, TRK.x1, 0); g.addColorStop(0, C.amberD); g.addColorStop(1, mix(C.amber, C.red, red * 0.8));
  c.fillStyle = g; c.fill();
  // a light runs along the fill
  const lp = ((t * 0.45) % 1); c.save(); rr(TRK.x0 - 14, TRK.y - 15, TRK.x1 - TRK.x0 + 28, 30, 15); c.clip();
  const lx = lerp(TRK.x0 - 100, TRK.x1 + 100, lp); const lg = c.createLinearGradient(lx - 80, 0, lx + 80, 0);
  lg.addColorStop(0, 'rgba(255,250,240,0)'); lg.addColorStop(0.5, 'rgba(255,250,240,0.45)'); lg.addColorStop(1, 'rgba(255,250,240,0)');
  c.fillStyle = lg; c.fillRect(lx - 80, TRK.y - 15, 160, 30); c.restore();
  // weeks: ticks, a sweep across the year on "first year", the first three stand tall in amber
  const sw = lerp(-0.1, 1.15, E.inOut(P(t, K.first - 0.05, Math.max(0.5, K.sales - K.first + 0.2))));
  for (let k = 0; k < 52; k++) {
    const x = tick(k), lit = Math.exp(-Math.pow((k / 51 - sw) * 9, 2));
    const isW = k < 3, wp = 1 + 0.35 * dsin(t - K.three - k * 0.04, 16, 6);
    const hgt = isW ? 34 * wp : 14 + lit * 16;
    c.fillStyle = isW ? C.amber : rgba(C.cream, 0.32 + lit * 0.6);
    rr(x - (isW ? 3.5 : 2), TRK.y + 26, isW ? 7 : 4, hgt, 2); c.fill();
  }
  // target at the end of the year: a bullseye that takes the hit
  const tp = 1 + 0.18 * dsin(t - K.hit, 20, 6) + 0.1 * dsin(t - K.target, 18, 6);
  c.save(); c.translate(TGT.x, TRK.y); c.scale(tp, tp);
  shadow(true, 0.5, 'rgba(3,10,8,0.5)'); disc(0, 0, 52, C.cream); shadow(false);
  disc(0, 0, 38, C.red); disc(0, 0, 24, C.cream); disc(0, 0, 11, C.red);
  c.restore();
  for (const tr of [K.hit, K.target]) { const p = P(t, tr, 0.6); if (p > 0 && p < 1) ring(TGT.x, TRK.y, 52 + p * 90, C.amber, 6 * (1 - p), 1 - p); }
  drawBurst(BURST_HIT, TGT.x, TRK.y, t - K.hit, 1.1, 500);
  // bracket over the first three weeks, a leader line down to the headline
  const bx0 = tick(0) - 8, bx1 = tick(2) + 8, by = TRK.y + 72;
  c.strokeStyle = C.amber; c.lineWidth = 4; c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(bx0, by - 8); c.lineTo(bx0, by); c.lineTo(bx1, by); c.lineTo(bx1, by - 8); c.stroke();
  c.restore();
  // headline: "three weeks", each word punches on its word
  const k3 = 1 + 0.12 * dsin(t - K.three + 0.03, 14, 6), kw = 1 + 0.12 * dsin(t - K.weeks + 0.03, 14, 6);
  const px = 138, wA = tw('three ', px), wB = tw('weeks', px), x0 = 480 - (wA + wB) / 2, yH = 1128;
  c.save(); c.translate(x0 + wA / 2, yH - px * 0.35); c.scale(k3, k3); txt('three', 0, px * 0.35, px, { col: C.amber, align: 'center' }); c.restore();
  c.save(); c.translate(x0 + wA + wB / 2, yH - px * 0.35); c.scale(kw, kw); txt('weeks', 0, px * 0.35, px, { col: C.cream, align: 'center' }); c.restore();
  // the complaints arrive: red call bubbles burst out around the glasses
  const SP = [[205, 360, 0], [760, 345, 0.1], [140, 700, 0.2], [820, 690, 0.08], [480, 330, 0.16]];
  SP.forEach(([x, y, d], j) => {
    const p = pop(t, K.complaints - 0.04 + d, 2.8, 0.45);
    if (p <= 0.01) return;
    const sh = ringing(t, K.complaints + d + 0.2, j) * 0.12;
    c.save(); c.translate(x, y); c.rotate(sh); alertBubble(0, 0, j === 4 ? 46 : 54, p); c.restore();
  });
  // a red alarm edge pulse
  if (red > 0) {
    const pul = 0.5 + 0.5 * Math.sin((t - K.complaints) * 9);
    const vg = c.createRadialGradient(480, 760, 500, 480, 760, 1250);
    vg.addColorStop(0, 'rgba(229,71,58,0)'); vg.addColorStop(1, `rgba(229,71,58,${0.35 * red * (0.6 + 0.4 * pul)})`);
    c.fillStyle = vg; c.fillRect(-60, -60, 1200, 2040);
  }
}

// ================================================================== BEAT 1: launched online, February 2010, far less than the usual price
const WIN = { x: 150, y: 380, w: 660, h: 460 };
const CARDS = [0, 1, 2].map((k) => ({ x: 176 + k * 208, y: 548, w: 192, h: 240 }));
const FRAMES = [[C.amber, C.tort], [C.green3, C.ink], [C.red, C.redD]];
function sceneShop(t) {
  const t0 = K.b[1] - 0.15;
  const wp = pop(t, t0, 2.2, 0.55);
  if (wp <= 0.01) return;
  // the browser window
  c.save(); c.translate(480, WIN.y + WIN.h / 2); c.scale(lerp(0.85, 1, wp), lerp(0.85, 1, wp)); c.globalAlpha *= clamp(wp * 2); c.translate(-480, -(WIN.y + WIN.h / 2));
  shadow(true, 1, 'rgba(15,44,38,0.28)'); rr(WIN.x, WIN.y, WIN.w, WIN.h, 26); c.fillStyle = C.paper; c.fill(); shadow(false);
  c.save(); rr(WIN.x, WIN.y, WIN.w, WIN.h, 26); c.clip(); c.fillStyle = C.green; c.fillRect(WIN.x, WIN.y, WIN.w, 58); c.restore();
  [C.red, C.amber, '#6fbf73'].forEach((col, k) => disc(WIN.x + 34 + k * 26, WIN.y + 29, 8, col));
  rr(WIN.x + 130, WIN.y + 16, 380, 26, 13); c.fillStyle = rgba(C.cream, 0.14); c.fill();
  // "online": a live pulse in the address bar
  const lv = pop(t, K.online - 0.05);
  if (lv > 0.01) { disc(WIN.x + 150, WIN.y + 29, 7 * lv, '#6fbf73'); const p = ((t - K.online) % 1.2) / 1.2; ring(WIN.x + 150, WIN.y + 29, 7 + p * 16, '#6fbf73', 3 * (1 - p), 1 - p); }
  rr(WIN.x + 172, WIN.y + 26, 160 * E.out(P(t, K.online, 0.5)), 8, 4); c.fillStyle = rgba(C.cream, 0.5); c.fill();
  // the name, as plain words in our type
  maskWord('Warby', WIN.x + 30, WIN.y + 128, 58, E.outBack(P(t, K.warby - 0.08, 0.4)), { align: 'left', col: C.green, w: 700 });
  const wW = tw('Warby ', 58);
  maskWord('Parker', WIN.x + 30 + wW, WIN.y + 128, 58, E.outBack(P(t, K.parker - 0.08, 0.4)), { align: 'left', col: C.green, w: 700 });
  c.fillStyle = rgba(C.green, 0.15); c.fillRect(WIN.x + 30, WIN.y + 150, (WIN.w - 60) * E.inOut(P(t, K.parker, 0.5)), 3);
  // products cascade in on "launched online"
  const press = Math.exp(-Math.pow((t - K.selling - 0.12) * 9, 2));
  CARDS.forEach((cd, k) => {
    const p = pop(t, (k === 0 ? K.launched : K.online) - 0.06 + (k === 2 ? 0.14 : 0), 2.6, 0.5);
    if (p <= 0.01) return;
    const sel = k === 1 ? 1 + 0.06 * dsin(t - K.selling - 0.14, 18, 6) - press * 0.04 : 1;
    c.save(); c.translate(cd.x + cd.w / 2, cd.y + cd.h / 2 + (1 - p) * 60); c.scale(sel, sel); c.globalAlpha *= clamp(p * 2);
    rr(-cd.w / 2, -cd.h / 2, cd.w, cd.h, 18); c.fillStyle = C.cream; c.fill();
    const wig = k === 1 ? dsin(t - K.glasses1, 14, 5) * 0.12 : 0;
    glasses(0, -cd.h * 0.16, 0.26, { frame: FRAMES[k][0], frameD: FRAMES[k][1], tilt: wig, shadow: false, glint: 0.3 + 0.5 * Math.sin(t * 0.8 + k) });
    rr(-cd.w * 0.36, cd.h * 0.14, cd.w * 0.72, 12, 6); c.fillStyle = rgba(C.green, 0.25); c.fill();
    rr(-cd.w * 0.36, cd.h * 0.27, cd.w * 0.4, 12, 6); c.fillStyle = rgba(C.green, 0.14); c.fill();
    const tk = pop(t, K.selling + 0.16, 3, 0.45);
    if (k === 1 && tk > 0.01) { c.save(); c.translate(cd.w * 0.36, -cd.h * 0.4); c.scale(tk, tk); disc(0, 0, 20, C.amber); c.strokeStyle = C.paper; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(-8, 0); c.lineTo(-2, 6); c.lineTo(9, -6); c.stroke(); c.restore(); }
    c.restore();
  });
  c.restore();
  // the cursor arrives and clicks on "selling"
  const ca = E.inOut(P(t, K.selling - 0.5, 0.45));
  if (ca > 0 && t < K.far + 0.4) {
    const cx = lerp(900, CARDS[1].x + 120, ca), cy = lerp(980, CARDS[1].y + 150, ca);
    c.save(); c.globalAlpha *= 1 - P(t, K.far, 0.3); cursor(cx, cy, 1, press); c.restore();
    const p = P(t, K.selling + 0.08, 0.4); if (p > 0 && p < 1) ring(cx, cy, 10 + p * 40, C.amber, 4 * (1 - p), 1 - p);
  }
  // a tear-off calendar pinned on the window: February, then 2010
  const cp = pop(t, K.february - 0.08, 2.4, 0.42);
  if (cp > 0.01) {
    const sw2 = dsin(t - K.february, 9, 3) * 0.08;
    c.save(); c.translate(712, 318); c.rotate(0.07 + sw2); c.scale(cp, cp);
    shadow(true, 0.6, 'rgba(15,44,38,0.3)'); rr(-108, 0, 216, 226, 16); c.fillStyle = C.paper; c.fill(); shadow(false);
    c.save(); rr(-108, 0, 216, 226, 16); c.clip(); c.fillStyle = C.red; c.fillRect(-108, 0, 216, 66); c.restore();
    for (const sx of [-60, 60]) { disc(sx, 0, 9, C.ink); }
    txt('February', 0, 46, 36, { col: C.paper, w: 700 });
    const yp = E.outBack(P(t, K.y2010 - 0.08, 0.4));
    maskWord('2010', 0, 186, 96, yp, { col: C.green, w: 700 });
    c.restore();
  }
  // far less than the usual price: two bars; the amber one drops
  const bp = E.outBack(P(t, K.selling - 0.1, 0.5));
  if (bp > 0.01) {
    const base = 1190, H = 230, bw = 150;
    const drop = E.outBack(P(t, K.far - 0.06, 0.5), 1.2);
    const hU = H * bp, hL = H * bp * lerp(1, 0.36, drop);
    const xu = 260, xl = 560;
    c.fillStyle = rgba(C.green, 0.18); c.fillRect(150, base, 660, 4);
    // usual price bar, hatched
    rr(xu, base - hU, bw, hU, [14, 14, 0, 0]); c.fillStyle = C.green3; c.fill();
    c.save(); rr(xu, base - hU, bw, hU, [14, 14, 0, 0]); c.clip(); c.strokeStyle = rgba(C.cream, 0.18); c.lineWidth = 6;
    for (let x = xu - 260; x < xu + bw; x += 22) { c.beginPath(); c.moveTo(x, base); c.lineTo(x + 260, base - 260); c.stroke(); } c.restore();
    shadow(true, 0.5, 'rgba(15,44,38,0.25)'); rr(xl, base - hL, bw, hL, [14, 14, 0, 0]); c.fillStyle = C.amber; c.fill(); shadow(false);
    glasses(xl + bw / 2, base - hL - 40, 0.18, { shadow: false, glint: 0.5 });
    // the drop: a ghost of the old height and an arrow
    if (drop > 0.01) {
      c.save(); c.globalAlpha *= clamp(drop * 2) * 0.6; c.setLineDash([12, 10]); c.strokeStyle = C.amberD; c.lineWidth = 4;
      c.beginPath(); c.moveTo(xl - 10, base - H); c.lineTo(xl + bw + 10, base - H); c.stroke(); c.setLineDash([]); c.restore();
      const ay = lerp(base - H + 20, base - hL - 100, E.out(P(t, K.far, 0.5)));
      c.save(); c.globalAlpha *= clamp(drop * 2); c.strokeStyle = C.red; c.fillStyle = C.red; c.lineWidth = 8; c.lineCap = 'round';
      c.beginPath(); c.moveTo(xl + bw + 44, base - H + 10); c.lineTo(xl + bw + 44, ay); c.stroke();
      c.beginPath(); c.moveTo(xl + bw + 26, ay - 6); c.lineTo(xl + bw + 44, ay + 18); c.lineTo(xl + bw + 62, ay - 6); c.closePath(); c.fill(); c.restore();
    }
    maskWord('far less', xl + bw / 2, base + 46, 38, E.outBack(P(t, K.less - 0.1, 0.4)), { col: C.amberD, w: 700 });
    const ua = E.outBack(P(t, K.usual - 0.08, 0.4)), pa = E.outBack(P(t, K.price - 0.08, 0.4));
    const uw = tw('usual ', 38, 700), pw = tw('price', 38, 700), ux = xu + bw / 2 - (uw + pw) / 2;
    maskWord('usual', ux, base + 46, 38, ua, { align: 'left', col: C.green, w: 700 });
    maskWord('price', ux + uw, base + 46, 38, pa, { align: 'left', col: C.green, w: 700 });
  }
}

// ================================================================== BEAT 2: GQ and Vogue wrote about it
let BURST_FLASH;
function cover(x, y, rot, p, o, t) {
  if (p <= 0.01) return;
  const w = 330, h = 440;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(lerp(1.25, 1, p), lerp(1.25, 1, p));
  c.globalAlpha *= clamp(p * 3);
  shadow(true, 1.1, 'rgba(2,8,6,0.55)'); rr(-w / 2, -h / 2, w, h, 10); c.fillStyle = o.paper; c.fill(); shadow(false);
  c.save(); rr(-w / 2, -h / 2, w, h, 10); c.clip();
  // cover art: a generic head wearing glasses
  disc(0, 40, 150, o.art);
  c.beginPath(); c.ellipse(0, 20, 78, 96, 0, 0, Math.PI * 2); c.fillStyle = o.face; c.fill();
  c.beginPath(); c.ellipse(0, 200, 140, 90, 0, Math.PI, 0); c.fillStyle = o.face; c.fill();
  glasses(0, 6, 0.26, { frame: o.frame, frameD: C.tortD, shadow: false, glint: o.glint, fw: 30 });
  // headline lines write themselves on "wrote"
  const lp = E.out(P(t, K.wrote - 0.05 + o.d, 0.5));
  c.fillStyle = o.ink;
  for (let k = 0; k < 3; k++) { const L = [180, 130, 150][k] * clamp(lp * 3 - k); if (L > 1) { rr(-w / 2 + 24, h / 2 - 100 + k * 26, L, 12, 6); c.fill(); } }
  c.restore();
  // the title as a plain word in our type
  txt(o.title, 0, -h / 2 + 96, o.px, { col: o.ink, fam: 'Play', w: 800 });
  c.restore();
}
function scenePress(t) {
  // a spotlight cone from above, slowly swinging
  const sa = Math.sin(t * 0.7) * 0.06;
  c.save(); c.translate(480, -100); c.rotate(sa);
  const g = c.createLinearGradient(0, 0, 0, 1400); g.addColorStop(0, 'rgba(255,240,210,0.22)'); g.addColorStop(1, 'rgba(255,240,210,0)');
  c.beginPath(); c.moveTo(-120, 0); c.lineTo(120, 0); c.lineTo(520, 1400); c.lineTo(-520, 1400); c.closePath(); c.fillStyle = g; c.fill(); c.restore();
  const p1 = pop(t, K.gq - 0.12, 2.2, 0.55), p2 = pop(t, K.vogue - 0.12, 2.2, 0.55);
  const gl = E.inOut(P(t, K.about2 - 0.1, 0.6));
  cover(lerp(-200, 335, E.outQuart(P(t, K.gq - 0.16, 0.36))), 720, -0.07 + dsin(t - K.gq, 10, 5) * 0.05, p1,
    { paper: C.cream, art: C.amber, face: C.green3, frame: C.tort, ink: C.green, title: 'GQ', px: 120, d: 0, glint: gl }, t);
  cover(lerp(1260, 630, E.outQuart(P(t, K.vogue - 0.16, 0.36))), 790, 0.06 + dsin(t - K.vogue, 10, 5) * 0.05, p2,
    { paper: C.amber, art: C.green, face: C.cream2, frame: C.ink, ink: C.ink, title: 'Vogue', px: 92, d: 0.12, glint: gl }, t);
  // a camera flash on each title
  for (const ft of [K.gq, K.vogue]) {
    const p = P(t, ft - 0.02, 0.32);
    if (p > 0 && p < 1) { c.save(); c.globalAlpha = 0.5 * Math.pow(1 - p, 2); c.fillStyle = C.paper; c.fillRect(-60, -60, 1200, 2040); c.restore(); }
  }
  drawBurst(BURST_FLASH, 480, 640, t - K.about2, 1.0, 120);
}

// ================================================================== BEAT 3: out of stock, 20,000 on the waitlist
const SHELF = { x: 170, y: 330, w: 620, h: 420, cols: 4, rows: 3 };
const ORDER = (() => { const r = rng(8), a = Array.from({ length: 12 }, (_, i) => i); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; })();
const TOK = (() => { const out = []; for (let r = 0; r < 8; r++) for (let k = 0; k < 15; k++) out.push({ x: 158 + k * 46 + (r % 2) * 12, y: 870 + r * 46 }); return out; })();
function sceneStock(t) {
  const t0 = K.b[3] - 0.15;
  const sp = pop(t, t0, 2.2, 0.55);
  const up = E.inOut(P(t, K.waitlist - 0.2, 0.5));
  // the shelf, full, then emptied in a rush; it rises and shrinks for the waitlist
  c.save(); c.translate(480, SHELF.y); c.scale(lerp(1, 0.62, up), lerp(1, 0.62, up)); c.translate(-480, -SHELF.y + up * -30);
  c.globalAlpha *= clamp(sp * 2);
  shadow(true, 0.8, 'rgba(15,44,38,0.25)'); rr(SHELF.x - 16, SHELF.y - 16, SHELF.w + 32, SHELF.h + 32, 22); c.fillStyle = C.tort; c.fill(); shadow(false);
  const cw = SHELF.w / SHELF.cols, ch = SHELF.h / SHELF.rows;
  const span = Math.max(0.6, K.stock - K.ran + 0.3);
  for (let i = 0; i < 12; i++) {
    const cx = SHELF.x + (i % 4) * cw, cy = SHELF.y + Math.floor(i / 4) * ch;
    rr(cx + 6, cy + 6, cw - 12, ch - 12, 12); c.fillStyle = mix(C.cream, C.cream2, 0.5); c.fill();
    const o = ORDER.indexOf(i), tg = K.ran - 0.05 + (o / 11) * span;
    const g = E.inBack(P(t, tg, 0.28));
    // the empty slot outline
    if (g > 0.3) { c.save(); c.globalAlpha *= clamp((g - 0.3) * 2); c.setLineDash([10, 8]); c.strokeStyle = rgba(C.red, 0.6); c.lineWidth = 3; rr(cx + 22, cy + 30, cw - 44, ch - 60, 10); c.stroke(); c.restore(); }
    if (g < 1) {
      c.save(); c.globalAlpha *= 1 - g; c.translate(cx + cw / 2 + g * 120, cy + ch / 2 + 4 - g * 260); c.rotate(g * 0.6);
      glasses(0, 0, 0.42 * (1 - g * 0.4), { frame: FRAMES[i % 3][0], frameD: FRAMES[i % 3][1], shadow: false, glint: 0.3 + 0.4 * Math.sin(t + i) });
      c.restore();
    }
  }
  // a stamp across the empty shelf: a red bar sweeping, no words
  const st = E.outExpo(P(t, K.stock + 0.15, 0.35));
  if (st > 0) { c.save(); c.translate(480, SHELF.y + SHELF.h / 2); c.rotate(-0.12); rr(-330 * st, -14, 660 * st, 28, 14); c.fillStyle = rgba(C.red, 0.85); c.fill(); c.restore(); }
  c.restore();
  // the waitlist: people join, faster and faster
  if (t > K.waitlist - 0.2) {
    const span2 = Math.max(0.8, K.n20k - K.waitlist);
    const fill = Math.pow(clamp((t - K.waitlist + 0.1) / span2), 1.6) * TOK.length;
    TOK.forEach((p, j) => {
      const a = clamp(fill - j); if (a <= 0) return;
      const s = E.outBack(a) * (1 + 0.04 * Math.sin(t * 3 + j));
      person(p.x, p.y + (1 - a) * 20, s * 1.25, j % 7 === 3 ? C.amber : mix(C.green3, C.green, (j % 3) * 0.3));
    });
  }
  // the counter plate: about 20,000 people
  const cp = pop(t, K.reached - 0.1, 2.4, 0.5);
  if (cp > 0.01) {
    const cy = 1010;
    c.save(); c.translate(480, cy); c.scale(cp, cp);
    shadow(true, 0.9, 'rgba(15,44,38,0.3)'); rr(-300, -150, 600, 300, 34); c.fillStyle = C.paper; c.fill(); shadow(false);
    rr(-300, -150, 600, 300, 34); c.strokeStyle = C.amber; c.lineWidth = 5; c.stroke();
    maskWord('about', 0, -76, 40, E.outBack(P(t, K.about3 - 0.08, 0.35)), { col: C.green, w: 600 });
    const v = 20000 * E.outQuart(P(t, K.reached, Math.max(0.3, K.n20k - K.reached)));
    const landed = t >= K.n20k;
    const kk = 1 + 0.1 * dsin(t - K.n20k, 16, 6);
    c.save(); c.translate(0, 34); c.scale(kk, kk);
    const px = 136, dw = px * 0.6, cwid = px * 0.28, total = dw * 5 + cwid, x0 = -total / 2;
    const digits = [4, 3, -1, 2, 1, 0];
    let x = x0;
    for (const p of digits) {
      if (p < 0) { txt(',', x + cwid / 2, 30, px, { col: C.amberD, w: 700 }); x += cwid; continue; }
      const val = landed ? Math.floor(20000 / 10 ** p) % 10 : v / 10 ** p;
      odoDigit(x + dw / 2, 48, val, px, C.amberD, { blur: landed ? 0 : clamp(4 - p) * 0.5, w: dw });
      x += dw;
    }
    c.restore();
    maskWord('people', 0, 128, 44, E.outBack(P(t, K.people3 - 0.08, 0.35)), { col: C.green, w: 600 });
    c.restore();
    const p = P(t, K.n20k, 0.6); if (p > 0 && p < 1) { c.save(); c.globalAlpha *= 1 - p; c.strokeStyle = C.amber; c.lineWidth = 6 * (1 - p); rr(180 - p * 60, cy - 150 - p * 60, 600 + p * 120, 300 + p * 120, 34 + p * 40); c.stroke(); c.restore(); }
  }
}

// ================================================================== BEAT 4: the phones ring, the founders apologise
const CALLS = (() => { const out = []; for (let r = 0; r < 3; r++) for (let k = 0; k < 3; k++) out.push({ x: 170 + k * 220, y: 330 + r * 150, w: 200, h: 130 }); return out; })();
const FX = [235, 375, 515, 655], FK = ['ben', 'dan', 'ben', 'dan'], FC = [C.amber, C.cream, '#8fd0c0', '#f2a07a'];
function sceneCalls(t) {
  const span = Math.max(0.8, K.calling - K.people4 + 0.3);
  const hush = E.inOut(P(t, K.founders - 0.2, 0.5));
  CALLS.forEach((cd, j) => {
    const tj = K.people4 - 0.15 + (j / 8) * span;
    const p = pop(t, tj, 2.6, 0.45);
    if (p <= 0.01) return;
    const rg = ringing(t, tj + 0.2, j);
    c.save(); c.translate(cd.x + cd.w / 2, cd.y + cd.h / 2 - hush * 20); c.scale(p * lerp(1, 0.9, hush), p * lerp(1, 0.9, hush)); c.rotate(rg * 0.05);
    shadow(true, 0.6, 'rgba(10,2,2,0.5)'); rr(-cd.w / 2, -cd.h / 2, cd.w, cd.h, 20); c.fillStyle = C.ox2; c.fill(); shadow(false);
    const pul = ((t - tj) % 0.7) / 0.7;
    c.save(); rr(-cd.w / 2, -cd.h / 2, cd.w, cd.h, 20); c.clip();
    disc(-50, 0, 34 + pul * 50, C.red, 0.35 * (1 - pul)); c.restore();
    disc(-50, 0, 34, C.red);
    handset(-50, 0, 0.5, C.paper, rg * 0.4);
    rr(0, -22, 70, 12, 6); c.fillStyle = rgba(C.cream, 0.45); c.fill();
    rr(0, 4, 46, 12, 6); c.fillStyle = rgba(C.cream, 0.25); c.fill();
    c.restore();
    ringLines(cd.x + cd.w / 2 - 50, cd.y + cd.h / 2 - hush * 20, 0.6, C.red, Math.abs(rg) * p);
  });
  // "complain": red bubbles pop over the cards
  [[0, -0.02], [4, 0.1], [2, 0.18], [6, 0.26], [8, 0.34]].forEach(([j, d]) => {
    const cd = CALLS[j], p = pop(t, K.complain + d, 2.8, 0.45);
    alertBubble(cd.x + cd.w - 20, cd.y + 6 - hush * 20, 34, p * (1 - 0.3 * hush));
  });
  // the founders rise behind a desk, with headsets
  const desk = 1150;
  const fr = E.outBack(P(t, K.founders - 0.12, 0.5));
  if (fr > 0.01) {
    c.save(); c.beginPath(); c.rect(0, 0, 1080, desk); c.clip();
    FX.forEach((x, j) => {
      const lift = (1 - E.outBack(P(t, K.founders - 0.12 + j * 0.06, 0.5))) * 220;
      const bow = j < 4 ? E.inOut(P(t, K.apologized - 0.05 + j * 0.1, 0.25)) - E.inOut(P(t, K.apologized + 0.35 + j * 0.1, 0.3)) : 0;
      c.save(); c.translate(x, desk + 30 + lift); c.rotate(bow * 0.28); c.translate(-x, -(desk + 30));
      figure(x, desk + 30, 0.64, FK[j], { col: FC[j], ground: false, look: Math.sin(t * 1.4 + j) * 0.6 });
      headset(x, desk + 30, 0.64, FK[j]);
      c.restore();
      // apologies and explanations: speech bubbles with wavy lines (no words)
      const bp = pop(t, K.apologized + j * 0.1, 2.6, 0.5) * (1 - P(t, K.company + 0.3, 0.4) * 0.0);
      if (bp > 0.01) {
        const by = desk - 210 - (j % 2) * 26;
        c.save(); c.translate(x + 30, by); c.scale(bp, bp);
        c.fillStyle = C.cream; bubblePath(0, 0, 112, 62, 24, 1, -1); c.fill();
        const ex = E.out(P(t, K.explained + j * 0.08, 0.5));
        c.strokeStyle = rgba(C.ox, 0.7); c.lineWidth = 5; c.lineCap = 'round';
        for (let k = 0; k < 2; k++) {
          const L = (k ? 52 : 74) * (0.35 + 0.65 * ex);
          c.beginPath(); for (let u = 0; u <= L; u += 4) { const xx = -40 + u, yy = -9 + k * 18 + Math.sin(u * 0.3 + t * 6) * 3; if (u === 0) c.moveTo(xx, yy); else c.lineTo(xx, yy); } c.stroke();
        }
        c.restore();
      }
    });
    c.restore();
    // the desk
    c.save(); c.globalAlpha *= clamp(fr * 2);
    shadow(true, 0.8, 'rgba(10,2,2,0.5)'); rr(130, desk - 10, 700, 26, 10); c.fillStyle = C.cream2; c.fill(); shadow(false);
    rr(160, desk + 16, 640, 80, [0, 0, 14, 14]); c.fillStyle = C.ox2; c.fill();
    c.restore();
    // the company had just started: a sprout on the desk
    const sp = pop(t, K.company - 0.1, 2.4, 0.5);
    if (sp > 0.01) sprout(782, desk - 10, 0.9 * sp, E.outBack(P(t, K.just - 0.05, 0.5)), E.outBack(P(t, K.started4 - 0.05, 0.5)));
  }
}

// ================================================================== BEAT 5: customers at the apartment, the couch
const BLD = { x: 250, y: 380, w: 460, h: 790 };
const WIN5 = { x: 0, y: 0, w: 96, h: 120 };
const STARS = (() => { const r = rng(21); return Array.from({ length: 40 }, () => ({ x: 40 + r() * 1000, y: 60 + r() * 520, p: r() * 6, s: 1.4 + r() * 2.4 })); })();
const LITW = [0, 2, 4, 5, 7, 9, 10, 11, 13];
function winRect(i) { const col = i % 3, row = Math.floor(i / 3); return { x: BLD.x + 50 + col * 136, y: BLD.y + 70 + row * 150, w: WIN5.w, h: WIN5.h }; }
function sceneApartment(t) {
  const t0 = K.b[5] - 0.15;
  const target = winRect(4);
  const zoom = E.inOut(P(t, K.found5 - 0.5, 0.55));
  if (zoom < 1) {
    for (const s of STARS) disc(s.x, s.y, s.s, C.cream, 0.4 + 0.35 * Math.sin(t * 2.4 + s.p));
    const bp = pop(t, t0, 2, 0.6);
    c.save(); c.translate(480, BLD.y + BLD.h); c.scale(1, bp); c.translate(-480, -(BLD.y + BLD.h));
    shadow(true, 1, 'rgba(2,8,6,0.5)'); rr(BLD.x, BLD.y, BLD.w, BLD.h, [14, 14, 0, 0]); c.fillStyle = C.green3; c.fill(); shadow(false);
    rr(BLD.x - 16, BLD.y - 24, BLD.w + 32, 30, 8); c.fillStyle = C.tort; c.fill();
    // brick courses
    c.save(); rr(BLD.x, BLD.y, BLD.w, BLD.h, [14, 14, 0, 0]); c.clip(); c.fillStyle = rgba(C.ink, 0.12);
    for (let y = BLD.y + 10; y < BLD.y + BLD.h; y += 26) c.fillRect(BLD.x, y, BLD.w, 3); c.restore();
    for (let i = 0; i < 15; i++) {
      const r = winRect(i), lit = LITW.includes(i);
      const hero = i === 4 ? E.out(P(t, K.apartment - 0.1, 0.4)) : 0;
      const fl = lit ? 0.85 + 0.15 * Math.sin(t * 2 + i) : 0;
      c.save(); if (hero > 0) { c.shadowColor = rgba(C.amber, 0.9 * hero); c.shadowBlur = 60 * hero * (window.__SC || 1); }
      rr(r.x, r.y, r.w, r.h, 8); c.fillStyle = hero > 0 ? mix(mix(C.ink, '#ffcf7a', fl), '#ffe2a0', hero) : (lit ? mix(C.ink, '#ffcf7a', fl) : C.ink); c.fill(); c.restore();
      c.fillStyle = rgba(C.green3, 0.9); c.fillRect(r.x + r.w / 2 - 2, r.y, 4, r.h); c.fillRect(r.x, r.y + r.h * 0.45, r.w, 4);
    }
    // door
    rr(430, BLD.y + BLD.h - 150, 100, 150, [50, 50, 0, 0]); c.fillStyle = C.amber; c.fill();
    disc(512, BLD.y + BLD.h - 70, 6, C.tortD);
    c.restore();
    // the street
    c.fillStyle = rgba(C.ink, 0.5); c.fillRect(0, BLD.y + BLD.h, 1080, 8);
    // customers walk in from the left to the door
    for (let j = 0; j < 4; j++) {
      const st = K.customers5 - 0.3 + j * 0.16;
      const wk = E.inOut(P(t, st, Math.max(0.9, K.apartment - st)));
      if (t < st) continue;
      const x = lerp(-60 - j * 60, 330 - j * 58, wk), bob = Math.abs(Math.sin((t - st) * 9)) * 8 * (1 - wk * 0.9);
      figure(x, BLD.y + BLD.h + 4, 0.42, j % 2 ? 'dan' : 'ben', { col: [C.cream, C.amber, '#8fd0c0', C.cream2][j], lift: bob, look: 1 });
    }
    // a door knock: rings on the door on "came"
    for (const d of [0, 0.18]) { const p = P(t, K.came + d, 0.45); if (p > 0 && p < 1) ring(480, BLD.y + BLD.h - 80, 30 + p * 70, C.amber, 5 * (1 - p), 1 - p); }
  }
  // push in through the lit window to the inside
  if (zoom > 0) {
    const x = lerp(target.x, -40, zoom), y = lerp(target.y, -40, zoom), w = lerp(target.w, 1160, zoom), h = lerp(target.h, 2000, zoom);
    c.save(); rr(x, y, w, h, lerp(8, 0, zoom)); c.clip();
    c.translate(480, 760); const zs = lerp(0.3, 1, E.out(zoom)); c.scale(zs, zs); c.translate(-480, -760);
    interior(t);
    c.restore();
    if (zoom < 1) { c.save(); c.strokeStyle = C.green3; c.lineWidth = lerp(6, 40, zoom); rr(x, y, w, h, lerp(8, 0, zoom)); c.stroke(); c.restore(); }
  }
}
function interior(t) {
  // the room: warm wall with stripes, a floor, a lamp
  c.fillStyle = '#3a5a4c'; c.fillRect(-200, -200, 1480, 2400);
  c.fillStyle = rgba(C.ink, 0.12); for (let x = -200; x < 1280; x += 60) c.fillRect(x, -200, 22, 1400);
  const lg = c.createRadialGradient(780, 380, 10, 780, 380, 700); lg.addColorStop(0, 'rgba(255,207,122,0.45)'); lg.addColorStop(1, 'rgba(255,207,122,0)');
  c.fillStyle = lg; c.fillRect(-200, -200, 1480, 1600);
  c.fillStyle = C.tortD; c.fillRect(-200, 1110, 1480, 1200);
  c.fillStyle = rgba(C.amber, 0.12); for (let x = -200; x < 1280; x += 120) c.fillRect(x, 1110, 4, 1200);
  // lamp
  c.strokeStyle = C.ink; c.lineWidth = 8; c.beginPath(); c.moveTo(800, 1100); c.lineTo(800, 460); c.stroke();
  c.beginPath(); c.moveTo(740, 450); c.lineTo(860, 450); c.lineTo(830, 360); c.lineTo(770, 360); c.closePath(); c.fillStyle = '#ffcf7a'; c.fill();
  // the order ticket rail: slips pinned on "orders"
  c.strokeStyle = rgba(C.cream, 0.6); c.lineWidth = 3; c.beginPath(); c.moveTo(150, 360); c.quadraticCurveTo(480, 400, 810, 360); c.stroke();
  for (let k = 0; k < 6; k++) {
    const p = pop(t, K.orders - 0.12 + k * 0.09, 2.6, 0.42);
    if (p <= 0.01) continue;
    const x = 200 + k * 112, y = 360 + Math.sin((k + 0.5) / 6 * Math.PI) * 26;
    c.save(); c.translate(x, y); c.rotate(dsin(t - K.orders - k * 0.09, 10, 3) * 0.3 + Math.sin(t * 1.5 + k) * 0.03); c.scale(p, p);
    shadow(true, 0.4, 'rgba(2,8,6,0.4)'); rr(-38, 0, 76, 104, 6); c.fillStyle = C.paper; c.fill(); shadow(false);
    c.fillStyle = rgba(C.green, 0.35); for (let j = 0; j < 4; j++) { rr(-26, 18 + j * 20, j === 3 ? 30 : 52, 7, 3.5); c.fill(); }
    disc(0, 0, 6, C.red);
    c.restore();
  }
  // the couch with the founders
  const cp = pop(t, K.couch - 0.15, 2.4, 0.5);
  if (cp > 0.01) {
    c.save(); c.translate(480, 1100); c.scale(lerp(0.9, 1, cp), cp); c.translate(-480, -1100);
    shadow(true, 1, 'rgba(2,8,6,0.5)'); rr(150, 780, 660, 220, 40); c.fillStyle = C.amberD; c.fill(); shadow(false);
    FX.forEach((x, j) => {
      const sit = 1000;
      figure(x, sit, 0.6, FK[j], { col: FC[j], ground: false, look: Math.sin(t * 1.3 + j) * 0.8, arms: j === 0 || j === 3 ? 0.55 + 0.05 * Math.sin(t * 3 + j) : 0 });
    });
    rr(150, 960, 660, 100, 26); c.fillStyle = C.amber; c.fill();
    for (const x of [150, 760]) { rr(x, 900, 50, 170, 24); c.fillStyle = C.amberD; c.fill(); }
    c.fillStyle = C.tortD; for (const x of [190, 750]) c.fillRect(x, 1060, 22, 34);
    // a laptop on a lap, its screen glowing
    rr(334, 932, 84, 54, 6); c.fillStyle = C.ink; c.fill(); rr(340, 938, 72, 42, 4); c.fillStyle = mix('#8fd0c0', C.paper, 0.4 + 0.2 * Math.sin(t * 4)); c.fill();
    rr(474, 940, 84, 46, 6); c.fillStyle = C.ink; c.fill(); rr(480, 946, 72, 34, 4); c.fillStyle = mix('#8fd0c0', C.paper, 0.3 + 0.2 * Math.sin(t * 5 + 1)); c.fill();
    c.restore();
  }
  // calls: phones ring above the two founders on the ends
  [[FX[0], 0], [FX[3], 0.14]].forEach(([x, d], j) => {
    const p = pop(t, K.calls - 0.1 + d, 2.8, 0.45);
    if (p <= 0.01) return;
    const rg = ringing(t, K.calls + d, j);
    c.save(); c.translate(x + (j ? 40 : -40), 680); c.scale(p, p); c.rotate(rg * 0.12);
    disc(0, 0, 46, C.cream); handset(0, 0, 0.62, C.ox);
    c.restore();
    ringLines(x + (j ? 40 : -40), 680, 0.85, C.cream, Math.abs(rg) * p);
  });
  // the customers at the door, on "found"
  const dp = E.out(P(t, K.found5 - 0.05, 0.5));
  if (dp > 0) {
    c.save(); c.globalAlpha *= dp;
    rr(-10, 560, 150, 540, [0, 70, 0, 0]); c.fillStyle = rgba(C.ink, 0.6); c.fill();
    figure(70 + (1 - dp) * -80, 1100, 0.5, 'ben', { col: C.cream2, ground: false, look: 1 });
    figure(130 + (1 - dp) * -80, 1100, 0.46, 'dan', { col: '#8fd0c0', ground: false, look: 1, a: 0.9 });
    c.restore();
  }
}

// ================================================================== BEAT 6: the lesson
let LES = null;
function layoutLesson() {
  const words = K.lessonWords.map((w) => ({ s: w.w, t: w.start }));
  const split = 7; // "getting found is only half the job." then "Every customer who reaches you needs an answer."
  const lines = [];
  const lay = (ws, px, maxW, y0, lh) => {
    let line = [], wsum = 0, y = y0;
    const sp = tw(' ', px);
    const flush = () => { const total = wsum - sp; let x = 480 - total / 2; for (const it of line) { it.x = x; it.y = y; it.px = px; x += it.w + sp; } lines.push(...line); line = []; wsum = 0; y += lh; };
    for (const w of ws) { const wd = tw(w.s, px); if (wsum + wd > maxW && line.length) flush(); line.push({ ...w, w: wd }); wsum += wd + sp; }
    if (line.length) flush();
    return y;
  };
  lay(words.slice(0, split), 72, 700, 790, 82);
  lay(words.slice(split), 46, 724, 975, 58);
  LES = lines;
}
function sceneLesson(t) {
  const t0 = K.b[6] - 0.15;
  maskWord('The lesson', 480, 340, 44, E.outBack(P(t, K.lesson - 0.12, 0.4)), { col: C.amberD, w: 600 });
  // glasses: the left lens fills when the business is found; the right lens stays empty until every customer is answered
  const gp = pop(t, t0, 2.2, 0.55);
  const fillL = E.inOut(P(t, K.found6 - 0.05, 0.4)), fillR = E.inOut(P(t, K.answer6 - 0.05, 0.45));
  const halfP = dsin(t - K.half, 14, 5);
  if (gp > 0.01) {
    c.save(); c.translate(480, 540); c.scale(gp * 0.86, gp * 0.86);
    glasses(0, 0, 1, {
      frame: C.tort, frameD: C.tortD,
      inside: (k, lx, ly, w, h) => {
        c.fillStyle = rgba(C.green, 0.06); c.fillRect(lx - w, -h, w * 2, h * 2);
        const f = k ? fillR : fillL;
        if (f > 0) { c.fillStyle = k ? C.green3 : C.amber; c.fillRect(lx - w, h / 2 - h * f * 1.05, w * 2, h * 2); }
        if (k === 0) { // a pin drops into the found lens
          const pp = pop(t, K.found6 - 0.05, 3, 0.45);
          if (pp > 0.01) { c.save(); c.translate(lx, 40 - (1 - pp) * 60); c.scale(pp * 0.9, pp * 0.9); pinShape(0, 0, C.paper, C.amberD); c.restore(); }
        } else if (f > 0.1) { // a tick when every customer is answered
          const tk = pop(t, K.answer6 + 0.1, 3, 0.45);
          c.save(); c.translate(lx, 0); c.scale(tk, tk); c.strokeStyle = C.paper; c.lineWidth = 22; c.lineCap = 'round'; c.lineJoin = 'round';
          c.beginPath(); c.moveTo(-46, 0); c.lineTo(-12, 34); c.lineTo(52, -34); c.stroke(); c.restore();
        } else if (t > K.half - 0.1) { // the empty half pulses
          c.save(); c.globalAlpha *= 0.6 + 0.4 * Math.sin((t - K.half) * 8); c.setLineDash([16, 12]); c.strokeStyle = C.red; c.lineWidth = 6;
          c.beginPath(); lensSub(lx, 0, w - 40, h - 40); c.stroke(); c.restore();
        }
      },
    });
    c.restore();
    if (halfP !== 0) { const p = P(t, K.half, 0.6); if (p > 0 && p < 1) ring(480 - 150, 540, 120 + p * 80, C.amber, 6 * (1 - p), 1 - p); }
  }
  // the words, each on its spoken word
  for (const it of LES) {
    const p = E.outBack(P(t, it.t - 0.08, 0.36));
    const em = /half|job|answer/i.test(it.s);
    maskWord(it.s, it.x, it.y, it.px, p, { align: 'left', col: em ? (/answer/i.test(it.s) ? C.green3 : C.red) : C.green, w: 700 });
  }
  // every customer who reaches you: small figures send bubbles into the empty lens
  for (let j = 0; j < 5; j++) {
    const x = 220 + j * 130, foot = 1240;
    const p = pop(t, K.every6 - 0.1 + j * 0.06, 2.6, 0.5);
    if (p <= 0.01) continue;
    const ans = pop(t, K.answer6 + 0.15 + j * 0.06, 3, 0.45);
    figure(x, foot, 0.4 * p, j % 2 ? 'dan' : 'ben', { col: [C.amber, C.green3, '#8fd0c0', C.amberD, C.green][j], lift: Math.max(0, ans > 0.01 ? dsin(t - K.answer6 - 0.15 - j * 0.06, 9, 4) * 30 : 0), groundCol: C.green });
    // the reach: a bubble leaves each figure toward the right lens
    const rp = E.inOut(P(t, K.reaches - 0.1 + j * 0.08, 0.7));
    if (rp > 0 && rp < 1) {
      const bx = lerp(x, 630, rp), by = lerp(foot - 110, 560, rp) - Math.sin(rp * Math.PI) * 80;
      c.save(); c.globalAlpha *= 1 - smooth(0.75, 1, rp); c.fillStyle = C.green; bubblePath(bx, by, 54, 38, 16, 1, -1); c.fill();
      disc(bx - 12, by, 4, C.paper); disc(bx, by, 4, C.paper); disc(bx + 12, by, 4, C.paper); c.restore();
    }
    if (ans > 0.01) { c.save(); c.translate(x + 30, foot - 118); c.scale(ans, ans); disc(0, 0, 18, C.green3); c.strokeStyle = C.paper; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(-7, 0); c.lineTo(-2, 5); c.lineTo(8, -6); c.stroke(); c.restore(); }
  }
}
function pinShape(x, y, col, dot) {
  c.save(); c.translate(x, y);
  c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-18, -34, -44, -56, -44, -86); c.arc(0, -86, 44, Math.PI, 0); c.bezierCurveTo(44, -56, 18, -34, 0, 0); c.closePath();
  c.fillStyle = col; c.fill(); disc(0, -86, 17, dot); c.restore();
}

// ================================================================== BEAT 7: demand doubles; Busier answers them all, through the lenses; the lockup
const BG = { x: 480, y: 660, w: 300, h: 270, dx: 178, fw: 22 };
let LK = null;
function layoutLockup() {
  const D = 210, st = D * 0.18, Rc = (D - st) / 2;
  let wp = 150; let ww = tw('Busier', wp, 600);
  while (D + 34 + ww > 670) { wp -= 2; ww = tw('Busier', wp, 600); }
  const total = D + 34 + ww, left = 480 - total / 2;
  LK = { D, st, Rc, wp, ww, mx: left + D / 2, my: 720, wx: left + D + 34 };
  LK.nx = LK.mx + Rc * Math.cos(-Math.PI / 4); LK.ny = LK.my + Rc * Math.sin(-Math.PI / 4); LK.nr = st * 0.62;
}
const PHONES7 = [[230, 560], [730, 560], [230, 800], [730, 800], [230, 1040], [730, 1040]];
// where each phone is: its place around the demand bar, then a row on top when Busier arrives, then into a lens on "answers"
function phoneState(t, j) {
  const [x0, y0] = PHONES7[j];
  const up = E.inOut(P(t, K.busier - 0.2 + j * 0.03, 0.5));
  const xr = 205 + j * 110, yr = 330;
  const tin = K.answers - 0.05 + j * Math.max(0.06, (K.all7 - K.answers + 0.15) / 6);
  const raw = P(t, tin, 0.36), dive = E.inBack(raw);
  const lx = j % 2 === 0 ? BG.x - BG.dx : BG.x + BG.dx;
  return { x: lerp(lerp(x0, xr, up), lx, dive), y: lerp(lerp(y0, yr, up), BG.y, dive), s: lerp(lerp(1, 0.62, up), 0.15, dive), dive, raw, tin };
}
function sceneDemand(t) {
  const out = E.inBack(P(t, K.busier - 0.3, 0.35));
  const base = 1130, h1 = 250;
  if (out < 1) {
    c.save(); c.translate(0, out * 260); c.globalAlpha *= 1 - out;
    const g1 = E.outBack(P(t, K.demand - 0.1, 0.45)), g2 = E.outBack(P(t, K.doubled - 0.06, 0.5), 2.2);
    const h = h1 * g1 + h1 * g2;
    c.fillStyle = rgba(C.green, 0.2); c.fillRect(330, base, 300, 4);
    shadow(true, 0.7, 'rgba(15,44,38,0.28)'); rr(405, base - h, 150, h, [16, 16, 0, 0]); c.fillStyle = C.amber; c.fill(); shadow(false);
    if (g2 > 0.01) {
      c.save(); c.setLineDash([12, 10]); c.strokeStyle = C.green; c.globalAlpha *= 0.5 * clamp(g2 * 2); c.lineWidth = 4;
      c.beginPath(); c.moveTo(380, base - h1); c.lineTo(580, base - h1); c.stroke(); c.restore();
      c.save(); rr(405, base - h, 150, h, [16, 16, 0, 0]); c.clip(); c.fillStyle = rgba(C.paper, 0.18); c.fillRect(405, base - h, 150, h - h1); c.restore();
    }
    // tomorrow: a light sweep runs up the bar
    const sw = P(t, K.tomorrow - 0.05, 0.5);
    if (sw > 0 && sw < 1) { c.save(); rr(405, base - h, 150, h, [16, 16, 0, 0]); c.clip(); const y = lerp(base, base - h - 60, sw); const g = c.createLinearGradient(0, y - 50, 0, y + 50); g.addColorStop(0, 'rgba(255,250,240,0)'); g.addColorStop(0.5, 'rgba(255,250,240,0.6)'); g.addColorStop(1, 'rgba(255,250,240,0)'); c.fillStyle = g; c.fillRect(405, y - 50, 150, 100); c.restore(); }
    const qp = pop(t, K.who - 0.08, 2.8, 0.45);
    if (qp > 0.01) { c.save(); c.translate(480, base - h - 110 + Math.sin(t * 3) * 6); c.scale(qp, qp); txt('?', 0, 50, 170, { col: C.red, w: 700 }); c.restore(); }
    c.restore();
  }
  // the phones: three on "demand", doubled to six on "doubled"; they ring on "who would answer every call",
  // then line up when Busier arrives and dive into the lenses, answered, on "answers them all"
  const alarm = smooth(K.who - 0.1, K.call, t);
  PHONES7.forEach((_, j) => {
    const p = pop(t, (j % 2 === 0 ? K.demand + (j / 2) * 0.08 : K.doubled + ((j - 1) / 2) * 0.08) - 0.05, 2.6, 0.45);
    if (p <= 0.01) return;
    const st = phoneState(t, j);
    if (st.raw >= 1) return;
    const rg = ringing(t, K.who - 0.05, j) * alarm;
    c.save(); c.globalAlpha *= 1 - smooth(0.75, 1, st.raw); c.translate(st.x, st.y); c.scale(p * st.s, p * st.s); c.rotate(rg * 0.1 * (1 - st.dive));
    shadow(true, 0.5, 'rgba(15,44,38,0.25)'); disc(0, 0, 62, mix(mix(C.green, C.red, alarm), C.blue, st.dive)); shadow(false);
    handset(0, 0, 0.8, C.paper, rg * 0.3);
    c.restore();
    ringLines(st.x, st.y, 1.05 * st.s, C.red, Math.abs(rg) * p * (1 - st.dive));
  });
}
function shopBelow(t, night, gone) {
  // a small optician's shop under the glasses: it is the business all of this works for
  const sp = pop(t, K.one7 - 0.1, 2.4, 0.5);
  if (sp <= 0.01 || gone >= 1) return;
  const X = 300, Wd = 360, base = 1235, Hf = 190;
  c.save(); c.translate(0, gone * 500); c.globalAlpha *= 1 - gone;
  c.translate(480, base); c.scale(1, sp); c.translate(-480, -base);
  shadow(true, 0.8, 'rgba(15,44,38,0.3)'); rr(X, base - Hf, Wd, Hf, [12, 12, 4, 4]); c.fillStyle = C.green3; c.fill(); shadow(false);
  const n = 8, sw = (Wd + 24) / n, ay = base - Hf + 10;
  for (let k = 0; k < n; k++) { c.fillStyle = k % 2 ? C.cream : C.amber; c.fillRect(X - 12 + k * sw, ay, sw + 1, 40); }
  for (let k = 0; k < n; k++) { c.beginPath(); c.arc(X - 12 + (k + 0.5) * sw, ay + 40, sw / 2, 0, Math.PI); c.fillStyle = k % 2 ? C.cream : C.amber; c.fill(); }
  const glow = mix(C.paper, '#ffcf7a', night);
  c.save(); if (night > 0.05) { c.shadowColor = rgba('#ffb84d', 0.8 * night); c.shadowBlur = 40 * night * (window.__SC || 1); }
  rr(X + 22, base - 110, 200, 96, 8); c.fillStyle = glow; c.fill();
  rr(X + 250, base - 124, 82, 124, [8, 8, 0, 0]); c.fillStyle = mix(C.amberD, '#ffb067', night * 0.6); c.fill(); c.restore();
  glasses(X + 122, base - 62, 0.2, { shadow: false, frame: C.tort, frameD: C.tortD, glint: 0.4 + 0.3 * Math.sin(t) });
  disc(X + 316, base - 60, 5, C.cream);
  c.restore();
}
function lensCall(t, night, x, y, w, h) {
  // the left lens: a call comes in, the AI receptionist answers it, in the caller's own language
  const g = c.createLinearGradient(0, y - h / 2, 0, y + h / 2); g.addColorStop(0, mix('#d6ece6', '#16304a', night)); g.addColorStop(1, mix('#eef6f2', '#0f2138', night));
  c.fillStyle = g; c.fillRect(x - w, y - h, w * 2, h * 2);
  const inc = pop(t, K.ai - 0.25, 2.6, 0.5);
  if (inc <= 0.01) return;
  const ans = E.inOut(P(t, K.receptionist - 0.08, 0.35));
  const rg = ringing(t, K.ai - 0.2, 3) * (1 - ans);
  const cy = y - 34;
  c.save(); c.translate(x, cy); c.scale(inc, inc);
  const pul = ((t - K.ai) % 0.8) / 0.8;
  if (ans < 1) disc(0, 0, 54 + pul * 40, C.red, 0.3 * (1 - pul) * (1 - ans));
  disc(0, 0, 54, mix(C.red, C.blue, ans));
  handset(0, 0, 0.7, C.paper, rg * 0.4 - ans * 0.5);
  c.restore();
  if (ans > 0.01) { // a headset badge: the receptionist on the line
    const bp = pop(t, K.receptionist, 3, 0.45);
    c.save(); c.translate(x + 50, cy - 46); c.scale(bp, bp); disc(0, 0, 22, C.blue2);
    c.strokeStyle = C.ink; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.arc(0, 2, 11, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
    disc(-11, 3, 4, C.ink); disc(11, 3, 4, C.ink); c.restore();
    // the voice: a live waveform under the handset, louder on "phone"
    const amp = 0.5 + 0.5 * Math.exp(-Math.pow((t - K.phone7 - 0.1) * 4, 2));
    for (let k = 0; k < 11; k++) {
      const hh = (8 + 26 * Math.abs(Math.sin(t * 7 + k * 1.3)) * amp) * ans;
      rr(x - 75 + k * 14, y + 50 - hh / 2, 8, hh, 4); c.fillStyle = mix(C.blue, C.blue2, k / 10); c.fill();
    }
  }
  // in the caller's own language: a globe turns and the voice bubbles alternate in new colours
  const lp = pop(t, K.own - 0.15, 2.8, 0.5);
  if (lp > 0.01) {
    const gx = x - 82, gy = y - 86;
    c.save(); c.translate(gx, gy); c.scale(lp, lp);
    disc(0, 0, 26, C.paper); ring(0, 0, 26, C.blue, 4);
    c.save(); c.beginPath(); c.arc(0, 0, 24, 0, Math.PI * 2); c.clip(); c.strokeStyle = C.blue; c.lineWidth = 3;
    for (let k = 0; k < 3; k++) { const ph = ((t * 0.6 + k / 3) % 1) * 2 - 1; c.beginPath(); c.ellipse(ph * 24, 0, Math.abs(Math.cos(ph * Math.PI / 2)) * 10 + 2, 24, 0, 0, Math.PI * 2); c.stroke(); }
    c.beginPath(); c.moveTo(-26, 0); c.lineTo(26, 0); c.moveTo(-22, -12); c.lineTo(22, -12); c.moveTo(-22, 12); c.lineTo(22, 12); c.stroke(); c.restore();
    c.restore();
    const cols = [C.amber, '#8fd0c0', C.blue2];
    const ci = Math.floor(clamp((t - K.own) / Math.max(0.25, (K.language - K.own + 0.3) / 2), 0, 2.99));
    const bp = pop(t, K.callers - 0.1, 2.8, 0.5);
    if (bp > 0.01) { c.save(); c.translate(x + 74, y - 92); c.scale(bp, bp); c.fillStyle = cols[ci]; bubblePath(0, 0, 70, 38, 16, 1, 1); c.fill();
      for (let k = 0; k < 4; k++) { const hh = 6 + 12 * Math.abs(Math.sin(t * 8 + k)); rr(-20 + k * 12, -hh / 2, 6, hh, 3); c.fillStyle = C.ink; c.fill(); } c.restore(); }
  }
}
function lensWeb(t, night, x, y, w, h) {
  // the right lens: the shop's website; the chat opens, then online booking with a time picked and Booked
  c.fillStyle = mix(C.paper, '#d9e3f0', night * 0.4); c.fillRect(x - w, y - h, w * 2, h * 2);
  c.fillStyle = mix(C.green, '#13263f', night); c.fillRect(x - w, y - h / 2, w * 2, 44);
  glasses(x - 96, y - h / 2 + 24, 0.08, { shadow: false, frame: C.amber, spots: false, fw: 40 });
  rr(x - 50, y - h / 2 + 18, 110, 10, 5); c.fillStyle = rgba(C.cream, 0.5); c.fill();
  const hl = Math.exp(-Math.pow((t - K.website - 0.1) * 4, 2));
  if (hl > 0.02) { c.save(); c.globalAlpha *= hl; c.strokeStyle = C.blue; c.lineWidth = 8; c.beginPath(); lensSub(x, y, w - 10, h - 10); c.stroke(); c.restore(); }
  // page body
  const bk = E.inOut(P(t, K.online7 - 0.1, 0.4));
  c.save(); c.globalAlpha *= 1 - bk;
  rr(x - 110, y - 50, 150, 14, 7); c.fillStyle = rgba(C.green, 0.4); c.fill();
  rr(x - 110, y - 26, 200, 10, 5); c.fillStyle = rgba(C.green, 0.18); c.fill();
  rr(x - 110, y - 8, 170, 10, 5); c.fill();
  rr(x - 110, y + 16, 110, 64, 10); c.fillStyle = mix(C.cream2, C.cream, 0.4); c.fill();
  glasses(x - 55, y + 48, 0.14, { shadow: false, frame: C.tort, frameD: C.tortD, glint: 0.5 });
  c.restore();
  // the chat: a widget pops, opens, a question and a blue reply
  const cw = pop(t, K.chat - 0.12, 2.8, 0.45);
  if (cw > 0.01) {
    const op = E.inOut(P(t, K.chat + 0.12, 0.35)) * (1 - bk);
    const wx = x + 92, wy = y + 70;
    if (op > 0.01) {
      c.save(); c.globalAlpha *= op; c.translate(wx - 70, wy - 40); c.scale(op, op);
      shadow(true, 0.4, 'rgba(2,8,6,0.3)'); rr(-70, -110, 120, 120, 14); c.fillStyle = C.paper; c.fill(); shadow(false);
      rr(-70, -110, 120, 24, [14, 14, 0, 0]); c.fillStyle = C.blue; c.fill();
      const q1 = pop(t, K.chat + 0.25, 3, 0.5), r1 = pop(t, K.website - 0.05, 3, 0.5);
      if (q1 > 0.01) { c.save(); c.globalAlpha *= clamp(q1 * 2); c.fillStyle = C.cream2; bubblePath(-36, -62, 54, 22, 10, 1, -1); c.fill(); c.restore(); }
      if (r1 > 0.01) { c.save(); c.globalAlpha *= clamp(r1 * 2); c.fillStyle = C.blue; bubblePath(14, -28, 60, 22, 10, 1, 1); c.fill(); c.restore(); }
      c.restore();
    }
    c.save(); c.translate(wx, wy); c.scale(cw * (1 - bk * 0.4), cw * (1 - bk * 0.4)); disc(0, 0, 24, C.blue); c.fillStyle = C.paper; bubblePath(0, -2, 26, 18, 8, 1, -1); c.fill(); c.restore();
  }
  // online booking: a picker of times, one picked on "booking", Booked; a second booking lands on "night"
  if (bk > 0.01) {
    c.save(); c.globalAlpha *= bk; c.translate(0, (1 - bk) * 30);
    const pick = pop(t, K.booking - 0.04, 3, 0.45);
    for (let r = 0; r < 2; r++) for (let k = 0; k < 3; k++) {
      const sx = x - 105 + k * 72, sy = y - 54 + r * 46;
      const isP = r === 0 && k === 1, isN = r === 1 && k === 2;
      const np = isN ? pop(t, K.night - 0.04, 3, 0.45) : 0;
      rr(sx, sy, 62, 36, 9); c.fillStyle = rgba(C.green, 0.08); c.fill();
      if ((isP && pick > 0.01) || np > 0.01) { const f = isP ? pick : np; c.save(); c.translate(sx + 31, sy + 18); c.scale(f, f); rr(-31, -18, 62, 36, 9); c.fillStyle = C.blue; c.fill(); c.restore(); }
      rr(sx + 14, sy + 14, 34, 8, 4); c.fillStyle = (isP && pick > 0.5) || np > 0.5 ? rgba(C.paper, 0.9) : rgba(C.green, 0.3); c.fill();
    }
    const bb = pop(t, K.booking + 0.3, 2.6, 0.5);
    if (bb > 0.01) { c.save(); c.translate(x - 3, y + 72); c.scale(bb, bb); rr(-100, -24, 200, 48, 14); c.fillStyle = C.blue; c.fill(); txt('Booked', -10, 10, 28, { col: C.paper, w: 700 });
      disc(70, 0, 13, C.blue2); c.strokeStyle = C.ink; c.lineWidth = 3.5; c.lineCap = 'round'; c.beginPath(); c.moveTo(64, 0); c.lineTo(68, 4); c.lineTo(76, -5); c.stroke(); c.restore(); }
    c.restore();
  }
}
function featureLabels(t, gone, night) {
  // each feature named under its lens as it is spoken
  const L = BG.x - BG.dx, R = BG.x + BG.dx, y1 = 905, y2 = 958;
  c.save(); c.globalAlpha *= 1 - gone; c.translate(0, gone * 200);
  const NG = mix(C.green, C.cream, night), NG3 = mix(C.green3, C.cream2, night), NB = mix(C.blue, C.blue2, night);
  const lab = (s, x, y, t0, px, col) => maskWord(s, x, y, px, E.outBack(P(t, t0 - 0.08, 0.36)), { col, w: 700 });
  const aw = tw('AI ', 40), rw = tw('receptionist', 40), x0 = L - (aw + rw) / 2;
  maskWord('AI', x0, y1, 40, E.outBack(P(t, K.ai - 0.08, 0.36)), { align: 'left', col: NB, w: 700 });
  maskWord('receptionist', x0 + aw, y1, 40, E.outBack(P(t, K.receptionist - 0.08, 0.36)), { align: 'left', col: NG, w: 700 });
  const ow = tw('own ', 34, 600), lw = tw('language', 34, 600), x1 = L - (ow + lw) / 2;
  maskWord('own', x1, y2, 34, E.outBack(P(t, K.own - 0.08, 0.36)), { align: 'left', col: NG3, w: 600 });
  maskWord('language', x1 + ow, y2, 34, E.outBack(P(t, K.language - 0.08, 0.36)), { align: 'left', col: NG3, w: 600 });
  lab('chat', R, y1, K.chat, 40, NB);
  const nw = tw('online ', 34, 600), bw = tw('booking', 34, 600), x2 = R - (nw + bw) / 2;
  maskWord('online', x2, y2, 34, E.outBack(P(t, K.online7 - 0.08, 0.36)), { align: 'left', col: NG3, w: 600 });
  maskWord('booking', x2 + nw, y2, 34, E.outBack(P(t, K.booking - 0.08, 0.36)), { align: 'left', col: NG3, w: 600 });
  c.restore();
}
function sceneBusier(t) {
  if (t < K.busier - 0.25) return;
  const night = smooth(K.day7 - 0.1, K.night + 0.45, t);
  const inP = pop(t, K.busier - 0.15, 2.2, 0.55);
  const m = E.inOut(P(t, K.url - 0.3, 0.6)); // glasses -> Busier mark
  const gone = E.inBack(P(t, K.url - 0.35, 0.4));
  const blue = E.inOut(P(t, K.system - 0.1, 0.45));
  const fl = Math.sin(t * 1.3) * 3;
  if (night > 0) for (const s of STARS) disc(s.x, s.y + (s.y > 560 ? 900 : 0), s.s, C.cream, night * (0.35 + 0.35 * Math.sin(t * 2.6 + s.p)));
  const moon = pop(t, K.night - 0.08, 2.2, 0.55);
  if (moon > 0.01 && m < 1) {
    const mx = 840, my = 300 + (1 - moon) * 100;
    c.save(); c.globalAlpha *= clamp(moon * 2) * (1 - m);
    c.beginPath(); c.arc(mx, my, 36, 0, Math.PI * 2); c.clip();
    c.beginPath(); c.rect(mx - 60, my - 60, 120, 120); c.arc(mx + 18, my - 12, 30, 0, Math.PI * 2, true); c.fillStyle = C.cream; c.fill('evenodd'); c.restore();
  }
  shopBelow(t, night, gone);
  featureLabels(t, gone, night);
  // glasses geometry, morphing into the lockup
  const sc = lerp(0.6, 1, inP);
  const Lx = lerp(BG.x - BG.dx, LK.mx, m), Ly = lerp(BG.y, LK.my + fl, m), Rx = lerp(BG.x + BG.dx, LK.nx, m), Ry = lerp(BG.y, LK.ny + fl, m);
  const Lw = lerp(BG.w, 2 * LK.Rc, m), Lh = lerp(BG.h, 2 * LK.Rc, m), Rw = lerp(BG.w, 2 * LK.nr, m), Rh = lerp(BG.h, 2 * LK.nr, m);
  const fw = lerp(BG.fw, LK.st, m);
  const frame = mix(C.amber, C.blue, blue), frameR = mix(frame, C.blue2, m);
  const nodeTake = t >= K.url + 0.3;
  c.save(); c.translate(480, BG.y); c.scale(sc, sc); c.translate(-480, -BG.y); c.globalAlpha *= clamp(inP * 2);
  const ca = 1 - clamp(m * 2.5);
  if (ca > 0) {
    c.save(); c.globalAlpha *= ca; c.beginPath(); lensSub(Lx, Ly, Lw, Lh, m); c.clip(); lensCall(t, night, Lx, Ly, Lw, Lh); c.restore();
    c.save(); c.globalAlpha *= ca; c.beginPath(); lensSub(Rx, Ry, Rw, Rh, m); c.clip(); lensWeb(t, night, Rx, Ry, Rw, Rh); c.restore();
  }
  // "answers them all": each phone that dives in lands with a blue flash and a tick on the lens
  for (let j = 0; j < 6; j++) {
    const st = phoneState(t, j), lt = t - (st.tin + 0.36), lx = j % 2 === 0 ? Lx : Rx;
    if (lt > 0 && lt < 0.5) ring(lx, Ly, 40 + lt * 260, C.blue, 8 * (1 - lt / 0.5), (1 - lt / 0.5) * ca);
  }
  const ba = 1 - clamp(m * 2);
  if (ba > 0) {
    c.save(); c.globalAlpha *= ba; c.strokeStyle = frame; c.lineWidth = fw * 0.9;
    c.beginPath(); c.moveTo(Lx + Lw / 2, Ly - Lh * 0.2); c.quadraticCurveTo((Lx + Rx) / 2, Ly - Lh * 0.5, Rx - Rw / 2, Ry - Rh * 0.2); c.stroke();
    const cp = pop(t, K.system + 0.05, 3, 0.45);
    if (cp > 0.01) { c.save(); c.translate((Lx + Rx) / 2, Ly - Lh * 0.36); c.scale(cp, cp); disc(0, 0, 18, C.blue2); disc(0, 0, 7, C.paper); c.restore(); }
    const lt = t - K.system - 0.05; if (lt > 0 && lt < 0.6) ring((Lx + Rx) / 2, Ly - Lh * 0.36, 20 + lt * 160, C.blue, 5 * (1 - lt / 0.6), 1 - lt / 0.6);
    c.lineWidth = fw * 0.6; c.lineCap = 'round';
    c.beginPath(); c.moveTo(Lx - Lw / 2 - fw * 0.6, Ly - Lh * 0.36); c.lineTo(Lx - Lw / 2 - fw * 0.6 - 30, Ly - Lh * 0.26); c.stroke();
    c.beginPath(); c.moveTo(Rx + Rw / 2 + fw * 0.6, Ry - Rh * 0.36); c.lineTo(Rx + Rw / 2 + fw * 0.6 + 30, Ry - Rh * 0.26); c.stroke();
    c.restore();
  }
  if (m > 0) {
    const gl = c.createRadialGradient(LK.mx, LK.my + fl, 10, LK.mx, LK.my + fl, 340);
    gl.addColorStop(0, rgba(C.blue, (0.3 + 0.07 * Math.sin(t * 2)) * m)); gl.addColorStop(1, rgba(C.blue, 0));
    c.fillStyle = gl; c.fillRect(LK.mx - 350, LK.my - 350, 700, 700);
  }
  // left lens frame -> the ring
  if (m >= 0.999) {
    c.save(); c.strokeStyle = C.blue; c.lineWidth = LK.st; c.beginPath(); c.arc(LK.mx, LK.my + fl, LK.Rc, 0, Math.PI * 2); c.stroke(); c.restore();
    const ha = t * 1.1; c.save(); c.strokeStyle = rgba(C.blue2, 0.35); c.lineWidth = LK.st * 0.34; c.lineCap = 'round';
    c.beginPath(); c.arc(LK.mx, LK.my + fl, LK.Rc, ha, ha + 0.6); c.stroke(); c.restore();
  } else {
    c.save(); c.beginPath(); lensSub(Lx, Ly, Lw + fw, Lh + fw, m); lensSub(Lx, Ly, Lw - fw * m, Lh - fw * m, m);
    if (m < 0.5) shadow(true, 0.5, 'rgba(3,10,8,0.35)'); c.fillStyle = frame; c.fill('evenodd'); shadow(false); c.restore();
  }
  // right lens -> the node
  if (!nodeTake) {
    c.save(); c.beginPath(); lensSub(Rx, Ry, Rw + fw * (1 - m), Rh + fw * (1 - m), m);
    if (m < 0.95) lensSub(Rx, Ry, Rw * (1 - m), Rh * (1 - m), m);
    c.fillStyle = frameR; c.fill('evenodd'); c.restore();
  } else {
    const ns = 1 + 0.5 * dsin(t - K.url - 0.3, 16, 6);
    for (let k = 0; k < 3; k++) { const p = P(t, K.url + 0.9 + k * 1.6, 1.1); if (p > 0 && p < 1) ring(LK.nx, LK.ny + fl, LK.nr + p * 60, C.blue2, 4 * (1 - p), 1 - p); }
    disc(LK.nx, LK.ny + fl, LK.nr * ns, C.blue2);
  }
  c.restore();
  const wp = E.outExpo(P(t, K.url + 0.25, 0.62));
  if (wp > 0) {
    c.save(); c.beginPath(); c.rect(LK.mx + LK.D / 2 - 6, 0, 1080, 1920); c.clip();
    txt('Busier', lerp(LK.mx - LK.ww * 0.5, LK.wx, wp), LK.my + fl + LK.wp * 0.35, LK.wp, { w: 600, col: C.cream, align: 'left' });
    c.restore();
  }
  const ta = E.out(P(t, K.url + 0.5, 0.5)), ua = E.out(P(t, K.url + 0.68, 0.5));
  if (ta > 0) txt('More booked customers.', 480, LK.my + fl + 190 + (1 - ta) * 30, 50, { w: 500, col: C.cream, a: ta * 0.92 });
  if (ua > 0) txt('busier.ca', 480, LK.my + fl + 262 + (1 - ua) * 30, 48, { w: 600, col: C.blue2, a: ua });
}

// ------------------------------------------------------------------ segments and lens wipes
let SEGS;
const FIELDS = ['green', 'cream', 'green', 'cream', 'ox', 'dark', 'cream', 'busier'];
function drawSeg(k, t) {
  c.setTransform(S0, 0, 0, S0, 0, 0); setSC(S0); window.__SC = S0;
  background(FIELDS[k] === 'busier' ? busierScheme(t) : SCH[FIELDS[k]], t);
  applyCam(t);
  for (const f of SEGS[k]) { c.save(); f(t); c.restore(); }
}
const WIPE_LEAD = 0.2, WIPE_D = 0.46;
function render(i, t) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; shadow(false);
  let k = 0;
  for (let j = 1; j < 8; j++) if (t >= K.b[j] - WIPE_LEAD) k = j;
  const w0 = K.b[k] - WIPE_LEAD, p = k > 0 ? P(t, w0, WIPE_D) : 1;
  if (p >= 1) { drawSeg(k, t); grain(i); return; }
  drawSeg(k - 1, t);
  // the next beat opens through a pair of lenses growing from the centre
  const e = E.inOut(p), sc = lerp(0.05, 11, e * e), cx = 480, cy = 820;
  const w = GW * sc, h = GH * sc, dx = GDX * Math.min(sc, 1.6);
  c.save(); c.setTransform(S0, 0, 0, S0, 0, 0);
  c.beginPath(); lensSub(cx - dx, cy, w, h); lensSub(cx + dx, cy, w, h); c.clip('nonzero');
  drawSeg(k, t);
  c.restore();
  c.setTransform(S0, 0, 0, S0, 0, 0);
  const fw = 24 * Math.sqrt(sc);
  c.save(); c.globalAlpha = 0.9 * (1 - smooth(0.6, 1, p)); c.beginPath();
  for (const lx of [cx - dx, cx + dx]) { lensSub(lx, cy, w + fw * 2, h + fw * 2); lensSub(lx, cy, w, h); }
  c.fillStyle = C.amber; c.fill('evenodd');
  c.strokeStyle = C.amber; c.lineWidth = fw * 0.8; c.beginPath(); c.moveTo(cx - dx + w / 2, cy - h * 0.2); c.quadraticCurveTo(cx, cy - h * 0.5, cx + dx - w / 2, cy - h * 0.2); c.stroke();
  c.restore();
  grain(i);
}

async function init() {
  const fonts = [
    new FontFace('Inst', 'url(/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2)', { weight: '400 700' }),
    new FontFace('Play', 'url(/harness/node_modules/@fontsource/playfair-display/files/playfair-display-latin-800-normal.woff2)', { weight: '800' }),
  ];
  for (const f of fonts) { await f.load(); document.fonts.add(f); }
  await document.fonts.ready;
  const tl = await (await fetch(q.get('tl') || '../timeline.json')).json(); // ?tl= only for local drafts
  K = buildKeys(tl);
  makeGrain(); layoutLockup(); layoutLesson();
  BURST_HIT = makeBurst(3, 26, { a0: Math.PI * 0.6, spread: Math.PI * 1.1, v0: 300, dv: 500, cols: [C.amber, C.cream, C.red], s0: 10, ds: 12 });
  BURST_FLASH = makeBurst(12, 18, { v0: 200, dv: 400, cols: [C.cream, C.amber], s0: 8, ds: 10 });
  IMPACTS.push({ t: K.hit, amp: 10 }, { t: K.started0, amp: 12 }, { t: K.gq, amp: 8 }, { t: K.vogue, amp: 8 }, { t: K.n20k, amp: 8 }, { t: K.complain, amp: 6 }, { t: K.doubled, amp: 9 });
  SEGS = [[sceneHook], [sceneShop], [scenePress], [sceneStock], [sceneCalls], [sceneApartment], [sceneLesson], [sceneDemand, sceneBusier]];
  window.KF = { width: WIDTH, height: HEIGHT, fps: 30, duration: tl.duration, canvas, render: (i, t) => render(i, t) };
  render(0, 0);
  window.KF_READY = true;
}
init().catch((e) => { console.error('init failed', e && e.stack ? e.stack : e); });
