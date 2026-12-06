// Mailchimp, "Two new customers": premium motion graphics in canvas 2D.
// One continuous chain of transformations keyed to timeline.json words:
// envelope -> dot -> 2001 timeline -> agency browser -> email tool -> plate -> day card -> badge "2" -> shield
// -> 2021 timeline -> deal cards and $12 billion counter -> lesson -> "can I book?" bubble -> phone -> Busier node.
import {
  c, C, setCtx, setSC, clamp, lerp, P, E, spring, dsin, smooth, rng, mix, rgba, rr, shadow, font, txt, tw,
  charRun, maskWord, ring, disc, figure, envelope, bubblePath, rays, makeBurst, drawBurst, odoDigit, mblur,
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
  const W = (txt, beat, n = 0) => {
    const m = tl.words.filter((w) => w.beat === beat && norm(w.w) === norm(txt));
    if (!m[n]) throw new Error(`word not found: ${txt} in beat ${beat}`);
    return m[n];
  };
  const s = (a, b, n) => W(a, b, n).start;
  const k = { b: tl.beats.map((b) => b.start), dur: tl.duration };
  Object.assign(k, {
    few: s('few', 0), sold: s('sold', 0), twelve0: s('twelve', 0), billion0: s('billion', 0), dollars0: s('dollars', 0),
    y2001: s('2001', 1), ben: s('ben', 1), dan: s('dan', 1), ran: s('ran', 1), web: s('web', 1), design: s('design', 1), agency: s('agency', 1),
    clients: s('clients', 2), kept: s('kept', 2), email: s('email', 2), built: s('built', 2), tool: s('tool', 2), them: s('them', 2), more: s('more', 2), accident: s('accident', 2),
    early: s('early', 3), bens: s('bens', 3), goal: s('goal', 3), simple: s('simple', 3), cover: s('cover', 3), lunch: s('lunch', 3), every: s('every', 3), day3: s('day', 3, 0),
    when: s('when', 3), two: s('two', 3, 0), customers3: s('customers', 3), signed: s('signed', 3), one3: s('one', 3), celebrated: s('celebrated', 3), Two: s('two', 3, 1),
    they: s('they', 4), never: s('never', 4), took: s('took', 4), outside: s('outside', 4), investment: s('investment', 4),
    in5: s('in', 5), y2021: s('2021', 5), intuit: s('intuit', 5), agreed: s('agreed', 5), buy: s('buy', 5), mailchimp: s('mailchimp', 5), twelve5: s('twelve', 5), billion5: s('billion', 5), dollars5: s('dollars', 5),
    the6: s('the', 6), lesson: s('lesson', 6), customers6: s('customers', 6), keep: s('keep', 6),
    often: s('often', 7), simplest: s('simplest', 7), can: s('can', 7), I7: s('i', 7), book: s('book', 7),
    for7: s('for', 7), salon: s('salon', 7), barber: s('barber', 7), shop7: s('shop', 7), busier: s('busier', 7), one7: s('one', 7, 1), system: s('system', 7),
    online: s('online', 7), booking1: s('booking', 7, 0), real: s('real', 7), open: s('open', 7), times: s('times', 7),
    chat: s('chat', 7), answers: s('answers', 7), day7: s('day', 7), night: s('night', 7),
    every7: s('every', 7), booking2: s('booking', 7, 1), sent: s('sent', 7), straight: s('straight', 7), to7: s('to', 7), phone7: s('phone', 7),
    url: s('busierca', 7),
  });
  for (const [name, v] of Object.entries(k)) if (typeof v === 'number' && !Number.isFinite(v)) throw new Error(`bad key ${name}`);
  const b6 = tl.words.filter((w) => w.beat === 6);
  const li = b6.findIndex((w) => norm(w.w) === 'listen');
  if (li < 0 || b6.length - li !== 8) throw new Error('lesson words changed');
  k.lessonWords = b6.slice(li);
  return k;
}

// ------------------------------------------------------------------ background, camera, grain
const SCH = {
  navy: { bg: C.navy, ink: C.cream, light: 'rgba(80,120,255,0.17)', gridA: 0.055, vig: 0.45, acc: C.mint },
  mint: { bg: C.mint, ink: C.navy, light: 'rgba(255,255,255,0.38)', gridA: 0.09, vig: 0.2, acc: C.navy },
  cream: { bg: C.cream, ink: C.navy, light: 'rgba(255,255,255,0.75)', gridA: 0.07, vig: 0.14, acc: C.coral },
};
function nightScheme(t) {
  const n = smooth(K.day7 - 0.05, K.night + 0.4, t);
  if (n <= 0) return SCH.cream;
  return {
    bg: n < 0.5 ? mix(C.cream, '#e08a72', n * 2) : mix('#e08a72', C.navy, (n - 0.5) * 2), ink: mix(C.navy, C.cream, n),
    light: `rgba(${Math.round(lerp(255, 70, n))},${Math.round(lerp(255, 120, n))},255,${lerp(0.75, 0.2, n)})`,
    gridA: lerp(0.07, 0.055, n), vig: lerp(0.14, 0.45, n), acc: n > 0.5 ? C.blue : C.coral,
  };
}
const DOTS = (() => { const r = rng(11); return Array.from({ length: 26 }, () => ({ x: r() * 1080, y: 110 + r() * 300, p: r() * 6, s: 1.5 + r() * 2.5 })); })();
function background(sch, t) {
  c.fillStyle = sch.bg; c.fillRect(0, 0, 1080, 1920);
  let g = c.createRadialGradient(300, 380, 0, 300, 380, 1250);
  g.addColorStop(0, sch.light); g.addColorStop(1, 'rgba(0,0,0,0)');
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  c.save();
  c.strokeStyle = sch.ink; c.fillStyle = sch.ink;
  const ox = (t * 5) % 90, oy = (t * 8) % 90;
  c.globalAlpha = sch.gridA; c.lineWidth = 1.5; c.beginPath();
  for (let x = ox - 60; x < 1100; x += 90) { c.moveTo(x, 0); c.lineTo(x, 1920); }
  for (let y = oy - 60; y < 1940; y += 90) { c.moveTo(0, y); c.lineTo(1080, y); }
  c.stroke();
  c.globalAlpha = sch.gridA * 2.6; c.lineWidth = 2.5; c.beginPath();
  for (let x = ox - 150; x < 1100; x += 180) for (let y = oy - 150; y < 1940; y += 180) { c.moveTo(x - 8, y); c.lineTo(x + 8, y); c.moveTo(x, y - 8); c.lineTo(x, y + 8); }
  c.stroke();
  // big slow arcs in the lower field (depth under the caption band), dashed and rotating
  c.globalAlpha = sch.gridA * 2.2; c.lineWidth = 3;
  for (let k = 0; k < 4; k++) {
    c.setLineDash([26 + k * 8, 18 + k * 6]); c.lineDashOffset = -t * (14 + k * 6) * (k % 2 ? -1 : 1);
    c.beginPath(); c.arc(940, 1720, 230 + k * 120, 0, Math.PI * 2); c.stroke();
  }
  c.setLineDash([]);
  // accent ring with an orbiting satellite, lower left
  c.globalAlpha = 0.55; c.strokeStyle = sch.acc; c.lineWidth = 9;
  c.beginPath(); c.arc(150, 1650, 64, 0, Math.PI * 2); c.stroke();
  c.fillStyle = sch.acc; const oa = t * 0.9;
  c.beginPath(); c.arc(150 + Math.cos(oa) * 104, 1650 + Math.sin(oa) * 104, 10, 0, Math.PI * 2); c.fill();
  // dot matrix, top left, drifting
  c.globalAlpha = sch.gridA * 4; c.fillStyle = sch.ink;
  for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) { c.beginPath(); c.arc(70 + i * 28 + Math.sin(t * 0.6) * 6, 120 + j * 28, 3.2, 0, Math.PI * 2); c.fill(); }
  c.restore();
  g = c.createRadialGradient(520, 860, 480, 520, 860, 1350);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(2,4,16,${sch.vig})`);
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
}
const IMPACTS = [];
function applyCam(t) {
  let x = Math.sin(t * 0.31) * 5 + Math.sin(t * 0.83 + 1) * 2, y = Math.cos(t * 0.27) * 6, s = 1 + 0.01 * Math.sin(t * 0.37);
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
    for (let p = 0; p < id.data.length; p += 4) { const v = r() < 0.5 ? 0 : 255; id.data[p] = id.data[p + 1] = id.data[p + 2] = v; id.data[p + 3] = Math.floor(r() * 17); }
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

// ------------------------------------------------------------------ shared helpers
const quad = (a, b, cc, t) => (1 - t) * (1 - t) * a + 2 * (1 - t) * t * b + t * t * cc;
function avatar(x, y, r, ringCol, o = {}) {
  if (r <= 0.5) return;
  c.save();
  shadow(true, 0.45); disc(x, y, r, o.fill || C.navy2); shadow(false);
  c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.save(); c.clip();
  disc(x, y - r * 0.2, r * 0.3, o.col || C.cream);
  c.beginPath(); c.ellipse(x, y + r * 0.64, r * 0.56, r * 0.5, 0, 0, Math.PI * 2); c.fillStyle = o.col || C.cream; c.fill();
  c.restore();
  ring(x, y, r - 2.5, ringCol, 5, 1);
  c.restore();
}

// ================================================================== BEAT 0: hook
const ENV = { x: 480, y: 520, w: 400, h: 280 };
const AV0 = [[195, 360], [765, 360], [195, 665]];
function sceneHook(t) {
  const t1 = K.b[1], outS = t1 - 0.3;
  if (t > t1 + 0.01) return;
  const u = E.inOut(P(t, outS, 0.3));
  for (let k = 0; k < 3; k++) {
    const ph = ((t + k * 0.6 + 0.5) % 1.8) / 1.8;
    ring(ENV.x, ENV.y, 240 + ph * 330, C.mint, 3, 0.28 * Math.pow(1 - ph, 1.6) * (1 - u));
  }
  // a few clients, wired to the envelope
  AV0.forEach(([x, y], i) => {
    const tp = K.few - 0.08 + i * 0.1;
    const s = spring(t - tp, 2.6, 0.45) * (1 - E.inBack(P(t, outS - 0.1 + i * 0.03, 0.22)));
    if (s <= 0.002) return;
    const dx = x - ENV.x, dy = y - ENV.y, L = Math.hypot(dx, dy);
    const kk = Math.min((ENV.w / 2 + 16) / Math.abs(dx), (ENV.h / 2 + 16) / Math.abs(dy));
    const ex = ENV.x + dx * kk, ey = ENV.y + dy * kk, sx = x - (dx / L) * 58, sy = y - (dy / L) * 58;
    const dl = E.out(P(t, tp + 0.1, 0.3)) * (1 - u);
    if (dl > 0) {
      c.save(); c.strokeStyle = rgba(C.cream, 0.4); c.lineWidth = 3; c.setLineDash([10, 11]); c.lineDashOffset = -t * 40;
      c.beginPath(); c.moveTo(sx, sy); c.lineTo(lerp(sx, ex, dl), lerp(sy, ey, dl)); c.stroke(); c.restore();
      if (dl >= 1) { const ph = ((t - tp) * 1.1 + i * 0.3) % 1; disc(lerp(sx, ex, E.inOut(ph)), lerp(sy, ey, E.inOut(ph)), 7, C.mint, Math.sin(ph * Math.PI)); }
    }
    avatar(x, y, 46 * s, [C.mint, C.coral, C.cream][i]);
  });
  // the envelope (morphs to a dot at the end of the beat)
  const pre = 1 + 0.06 * Math.sin(Math.PI * P(t, outS - 0.14, 0.14));
  const bob = Math.sin(t * 1.7) * 9 * (1 - u), rot = Math.sin(t * 1.1 + 0.4) * 0.025 * (1 - u);
  const w = lerp(ENV.w, 30, u) * pre, h = lerp(ENV.h, 30, u) * pre, r = lerp(28, 15, u);
  c.save(); c.translate(ENV.x, ENV.y + bob); c.rotate(rot);
  shadow(true, 1 - u * 0.8); rr(-w / 2, -h / 2, w, h, r); c.fillStyle = mix(C.cream, C.mint, u); c.fill(); shadow(false);
  envelope(0, 0, w, h, { col: mix(C.cream, C.mint, u), r, detail: 1 - u * 1.8 });
  disc(0, h * 0.06, 24 * (1 - u * 1.6), C.mint);
  // a price tag swings off the corner on "sold"
  const ts = K.sold - 0.06, tg = spring(t - ts, 2.8, 0.5) * (1 - u);
  if (tg > 0.002) {
    c.save(); c.translate(w / 2 - 10, -h / 2 + 34); c.rotate(-0.55 + 0.55 * dsin(t - ts, 9, 2.6) + Math.sin(t * 2) * 0.03); c.scale(tg, tg);
    c.strokeStyle = C.cream; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 34); c.stroke();
    c.beginPath(); c.moveTo(0, 30); c.lineTo(30, 52); c.lineTo(30, 120); c.arcTo(30, 130, 20, 130, 10); c.lineTo(-20, 130); c.arcTo(-30, 130, -30, 120, 10); c.lineTo(-30, 52); c.closePath();
    shadow(true, 0.5); c.fillStyle = C.coral; c.fill(); shadow(false);
    disc(0, 50, 7, C.navy);
    c.restore();
  }
  c.restore();
  // "$12 billion", set from frame 0, punches on the words
  const ex = (i) => P(t, outS - 0.05 + i * 0.03, 0.26);
  const p12 = 1 + 0.09 * dsin(t - K.twelve0 + 0.06, 20, 7);
  c.save(); c.translate(480, 900); c.scale(p12, p12); c.translate(-480, -900);
  charRun([{ s: '$', col: C.mint }, { s: '12', col: C.cream }], 480, 1010, 330, 700, (i) => { const e = ex(i); return { dy: E.inBack(e) * 170, a: 1 - E.in(e), rot: E.in(e) * 0.25 }; });
  c.restore();
  const pb = 1 + 0.12 * dsin(t - K.billion0 + 0.05, 20, 7);
  c.save(); c.translate(480, 1110); c.scale(pb, pb); c.translate(-480, -1110);
  charRun([{ s: 'billion', col: C.cream }], 480, 1178, 140, 600, (i) => { const e = ex(i + 3); return { dy: E.inBack(e) * 140, a: 1 - E.in(e) }; });
  c.restore();
  const ul = E.outExpo(P(t, K.dollars0 - 0.04, 0.4)), bw = tw('billion', 140, 600);
  if (ul > 0) { const o = E.in(P(t, outS, 0.2)); rr(480 - bw / 2 + o * bw, 1208, bw * ul * (1 - o), 14, 7); c.fillStyle = C.coral; c.fill(); }
}

// ================================================================== BEATS 1 and 2: timeline, agency, email tool
const LY = 1000, LX0 = 150, LX1 = 810;
const WIN = { x: 150, y: 330, w: 660, h: 670 };
const BEN1 = 365, DAN1 = 600;
const PIV = { x: 480, y: 720 }, GS = 0.62;
const PLATE = { x: 580, y: 690, r: 160 };
const BENL = { x: 250, foot: 1060 };
const gScale = (t) => lerp(1, GS, E.inOut(P(t, K.clients - 0.22, 0.6)));
const toS = (x, y, g) => [PIV.x + (x - PIV.x) * g, PIV.y + (y - PIV.y) * g];
const BLK = [
  { a: [195, 425, 300, 34], ac: C.cream, aa: 1, t: [190, 420, 170, 44], tc: C.cream, ta: 0.22 },
  { a: [195, 477, 220, 22], ac: C.cream, aa: 0.45, t: [190, 478, 170, 44], tc: C.cream, ta: 0.22 },
  { a: [195, 525, 140, 48], ac: C.mint, aa: 1, t: [500, 650, 160, 50], tc: C.mint, ta: 1 },
  { a: [530, 420, 240, 170], ac: C.coral, aa: 1, t: [390, 420, 380, 300], tc: C.navy3, ta: 1 },
  { a: [195, 615, 175, 120], ac: C.cream, aa: 0.1, t: [190, 536, 170, 44], tc: C.cream, ta: 0.22 },
  { a: [390, 615, 175, 120], ac: C.cream, aa: 0.1, t: [190, 594, 170, 44], tc: C.cream, ta: 0.22 },
  { a: [585, 615, 175, 120], ac: C.cream, aa: 0.1, t: [190, 652, 170, 44], tc: C.cream, ta: 0.22 },
];
const ORDER = [3, 0, 1, 4, 5, 6, 2];
const TOOLENV = { x: 580, y: 548 };
function studioMorph(t) { return E.inOut(P(t, K.early - 0.3, 0.52)); }

function dotPath(tt) {
  const tl0 = K.y2001 - 0.05, p = E.inOut(P(tt, K.b[1], tl0 - K.b[1]));
  return [lerp(ENV.x, LX0, p), lerp(ENV.y, LY, p) - Math.sin(p * Math.PI) * 110];
}
function sceneStudio(t) {
  const tM1 = K.early + 0.22;
  if (t < K.b[1] - 0.005 || t > tM1) return;
  const m = studioMorph(t), g = gScale(t), tl0 = K.y2001 - 0.05;
  const wob = 0.045 * dsin(t - K.more + 0.04, 8.5, 3.2) + 0.025 * dsin(t - K.accident, 14, 6);
  if (t < tl0) {
    for (const [lag, rad, a] of [[0.13, 5, 0.3], [0.07, 8, 0.55]]) { const [x, y] = dotPath(t - lag); disc(x, y, rad, C.mint, a); }
    mblur(t, 6, 0.045, (tt) => { const [x, y] = dotPath(tt); disc(x, y, 15, C.mint); });
  }
  const toolP = E.inOut(P(t, K.built - 0.05, 0.5));
  // window body in screen space while it morphs into the plate
  if (m > 0) {
    const [x0, y0] = toS(WIN.x, WIN.y, g), [x1, y1] = toS(WIN.x + WIN.w, WIN.y + WIN.h, g);
    const R = { x: lerp(x0, PLATE.x - PLATE.r, m), y: lerp(y0, PLATE.y - PLATE.r, m), w: lerp(x1 - x0, PLATE.r * 2, m), h: lerp(y1 - y0, PLATE.r * 2, m) };
    shadow(true); rr(R.x, R.y, R.w, R.h, lerp(24 * g, PLATE.r, m)); c.fillStyle = mix(C.navy2, C.cream, m); c.fill(); shadow(false);
    rr(R.x, R.y, R.w, R.h, lerp(24 * g, PLATE.r, m)); c.strokeStyle = rgba(C.mint, 0.8 * (1 - m)); c.lineWidth = 5 * g; c.stroke();
  }
  c.save();
  c.translate(PIV.x, PIV.y); c.rotate(wob); c.scale(g, g); c.translate(-PIV.x, -PIV.y);
  const ca = 1 - clamp(m * 3);
  // the browser window of a web design agency
  const wo = E.inOut(P(t, K.web - 0.06, 0.45));
  if (wo > 0 && ca > 0) {
    c.save(); c.globalAlpha *= ca;
    const fa = E.out(P(t, K.web + 0.12, 0.3));
    if (m === 0 && fa > 0) {
      c.save(); c.globalAlpha *= fa; shadow(true, 1.2); rr(WIN.x, WIN.y, WIN.w, WIN.h, 24); c.fillStyle = C.navy2; c.fill(); shadow(false); c.restore();
    }
    const bb = E.out(P(t, K.design - 0.05, 0.35));
    if (bb > 0) {
      c.save(); rr(WIN.x, WIN.y, WIN.w, WIN.h, 24); c.clip();
      c.fillStyle = C.navy3; c.fillRect(WIN.x, WIN.y, WIN.w * bb, 66); c.restore();
      [C.coral, C.mint, C.cream].forEach((col, k) => disc(WIN.x + 40 + k * 34, WIN.y + 33, 10 * spring(t - K.design - k * 0.06, 3, 0.45), col));
    }
    for (const i of ORDER) {
      const B = BLK[i], ap = spring(t - (K.agency - 0.05 + i * 0.06), 2.6, 0.55);
      if (ap <= 0.002) continue;
      const bp = E.inOut(P(t, K.built - 0.05 + i * 0.045, 0.45));
      const x = lerp(B.a[0], B.t[0], bp), y = lerp(B.a[1], B.t[1], bp), w = lerp(B.a[2], B.t[2], bp) * ap, h = lerp(B.a[3], B.t[3], bp);
      c.save(); c.globalAlpha *= lerp(B.aa, B.ta, bp) * clamp(ap * 2);
      rr(x, y, w, h, Math.min(h / 2, i === 3 ? 20 : 16)); c.fillStyle = mix(B.ac, B.tc, bp); c.fill(); c.restore();
      if (i === 3 && bp < 1) { // generic image glyph on the coral block
        c.save(); c.globalAlpha *= (1 - bp) * clamp(ap); c.fillStyle = rgba(C.cream, 0.55);
        disc(x + w * 0.72, y + h * 0.3, 18 * ap, rgba(C.cream, 0.6));
        c.beginPath(); c.moveTo(x + w * 0.12, y + h * 0.86); c.lineTo(x + w * 0.42, y + h * 0.42); c.lineTo(x + w * 0.66, y + h * 0.86); c.fill(); c.restore();
      }
      if (i === 2 && bp > 0.5) { // send glyph on the pill
        c.save(); c.globalAlpha *= (bp - 0.5) * 2; c.fillStyle = C.navy; c.translate(x + w / 2, y + h / 2);
        c.beginPath(); c.moveTo(-16, -14); c.lineTo(20, 0); c.lineTo(-16, 14); c.lineTo(-9, 0); c.closePath(); c.fill(); c.restore();
      }
      if ([0, 1, 4, 5, 6].includes(i) && bp > 0.6) disc(x + 22, y + h / 2, 7 * (bp - 0.6) / 0.4, C.mint);
    }
    if (toolP > 0) {
      const sp = spring(t - (K.tool - 0.05), 2.4, 0.45);
      envelope(TOOLENV.x, TOOLENV.y, 230 * sp, 150 * sp, { open: E.inOut(P(t, K.tool + 0.15, 0.4)), letter: E.out(P(t, K.tool + 0.35, 0.4)), flapBack: '#d9d0bd' });
    }
    // outline drawn on
    const per = 2 * (WIN.w + WIN.h);
    c.save(); rr(WIN.x, WIN.y, WIN.w, WIN.h, 24); c.setLineDash([per * wo, per]);
    c.strokeStyle = mix(C.cream, C.mint, toolP); c.lineWidth = 5; c.stroke(); c.restore();
    c.restore();
  }
  // the timeline: a line from 2001
  const lineA = (1 - P(t, K.clients - 0.3, 0.3));
  if (t >= tl0 && lineA > 0) {
    const xe = lerp(LX0, LX1, E.outExpo(P(t, tl0, 0.5)));
    c.save(); c.globalAlpha *= lineA;
    c.strokeStyle = C.cream; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(LX0, LY); c.lineTo(xe, LY); c.stroke();
    for (let k = 1; k <= 10; k++) {
      const x = LX0 + k * 66; if (x > xe) break;
      const s = spring(t - (tl0 + 0.04 + k * 0.025), 3, 0.5);
      c.fillStyle = rgba(C.cream, 0.7); rr(x - 2.5, LY - 16 * s, 5, 16 * s, 2.5); c.fill();
    }
    disc(LX0, LY, 15, C.mint);
    c.restore();
  }
  // year headline that becomes the timeline label
  const yr0 = K.y2001 - 0.1, ym = E.inOut(P(t, K.ran - 0.15, 0.45));
  if (t >= yr0 && lineA > 0) {
    const px = lerp(230, 36, ym), x = lerp(480, LX0 + 40, ym), y = lerp(560, LY + 54, ym);
    c.save(); c.globalAlpha *= lineA;
    charRun([{ s: '2001', col: C.cream }], x, y, px, 700, (i) => { const p = spring(t - yr0 - i * 0.05, 2.6, 0.5); return { dy: (1 - p) * 90 * (1 - ym), a: clamp(p * 1.6) }; });
    c.restore();
  }
  // the two founders
  if (m === 0) {
    for (const [kind, x, tw0, lbl] of [['ben', BEN1, K.ben, 'Ben Chestnut'], ['dan', DAN1, K.dan, 'Dan Kurzius']]) {
      const p = spring(t - tw0 + 0.1, 2.2, 0.5);
      if (p <= 0) continue;
      c.save(); c.beginPath(); c.rect(0, 0, 1080, LY + 6); c.clip();
      figure(x, LY + (1 - p) * 250, 1, kind, { sq: 1 + 0.018 * Math.sin(t * 2.3 + x), look: kind === 'ben' ? 0.6 : -0.6 });
      c.restore();
      c.save(); c.globalAlpha *= lineA; maskWord(lbl, x, LY + 54, 34, E.out(P(t, tw0 + 0.05, 0.35)), { w: 600, col: rgba(C.cream, 0.88) }); c.restore();
    }
  }
  c.restore();
  // a spark on "by accident"
  const sa = P(t, K.accident - 0.03, 0.4);
  if (sa > 0 && sa < 1) {
    const [sx, sy] = toS(WIN.x + WIN.w, WIN.y, g);
    rays(sx, sy, 9, lerp(18, 60, E.out(sa)), lerp(30, 100, E.out(sa)), 7, C.coral, 1 - sa, 0.2);
  }
  // founders leave the window during the morph: Ben carries on into beat 3, Dan steps out
  if (m > 0) {
    const [bx, by] = toS(BEN1, LY, g), [dx, dy] = toS(DAN1, LY, g);
    figure(lerp(bx, BENL.x, m), lerp(by, BENL.foot, m), lerp(g, 1, m), 'ben', { lift: Math.sin(m * Math.PI) * 60, look: 1 });
    const ds = g * (1 - E.inBack(P(t, K.early - 0.3, 0.28)));
    if (ds > 0.01) figure(dx + m * 90, dy, ds, 'dan', {});
  }
}

// ------------------------------------------------------------------ beat 2: clients ask, bubbles become envelopes
const CL = [[165, 410], [795, 410], [165, 720], [795, 720], [205, 1035], [755, 1035]];
const CLR = [C.mint, C.coral, C.cream, C.coral, C.mint, C.cream];
let BUB = [];
function buildBubbles() {
  const r = rng(5); BUB = [];
  for (let i = 0; i < 6; i++) for (let k = 0; ; k++) {
    const e = K.kept - 0.12 + i * 0.1 + k * 0.6 + (r() - 0.5) * 0.08;
    if (e > K.built - 0.3) break;
    const [ax, ay] = CL[i], tx = 480 + (r() - 0.5) * 80, ty = 700 + (r() - 0.5) * 50;
    const dx = tx - ax, dy = ty - ay, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L, bend = (r() < 0.5 ? -1 : 1) * (40 + r() * 50);
    const sx = ax + (dx / L) * 60, sy = ay + (dy / L) * 60 - 12;
    BUB.push({ i, e, d: 0.72, x0: sx, y0: sy, x1: tx, y1: ty, qx: (sx + tx) / 2 + nx * bend, qy: (sy + ty) / 2 + ny * bend - 40, mt: Math.max(e + 0.2, K.email - 0.06), jx: (r() - 0.5) * 22, jr: (r() - 0.5) * 0.24 });
  }
  BUB.sort((a, b) => a.e + a.d - (b.e + b.d));
  BUB.forEach((b) => { b.env = b.mt + 0.18 <= b.e + b.d; });
}
const bpos = (b, tt) => { const p = E.inOut(P(tt, b.e, b.d)); return [quad(b.x0, b.qx, b.x1, p), quad(b.y0, b.qy, b.y1, p)]; };
function drawFlyer(b, tt) {
  if (tt < b.e || tt > b.e + b.d) return;
  const [x, y] = bpos(b, tt), sc = spring(tt - b.e, 3.2, 0.5), mm = E.inOut(P(tt, b.mt, 0.18)), sq = Math.sin(mm * Math.PI);
  const w = 88 * sc, h = 60 * sc;
  c.save(); c.translate(x, y); c.scale(1 + 0.2 * sq, 1 - 0.16 * sq);
  if (mm < 1) { c.save(); c.globalAlpha *= 1 - mm; c.fillStyle = C.cream; bubblePath(0, 0, w, h, h * 0.42, 1 - mm, b.x0 < 480 ? -1 : 1); c.fill(); txt('?', 0, h * 0.24, 40 * sc, { col: C.navy }); c.restore(); }
  if (mm > 0) { c.save(); c.globalAlpha *= mm; envelope(0, 0, w, h, { r: 8 * sc }); c.restore(); }
  c.restore();
}
function sceneClients(t) {
  if (t < K.clients - 0.2 || t > K.early + 0.1) return;
  // avatars
  CL.forEach(([x, y], i) => {
    const s = spring(t - (K.clients - 0.1 + i * 0.06), 2.6, 0.5) * (1 - E.inBack(P(t, K.early - 0.4 + i * 0.04, 0.25)));
    let k = 1;
    for (const b of BUB) if (b.i === i) k += 0.1 * dsin(t - b.e + 0.04, 18, 9);
    const back = K.them - 0.1 + i * 0.05 + 0.45;
    k += 0.14 * dsin(t - back, 16, 7);
    if (t > back && t < back + 0.6) ring(x, y, 46 + (t - back) * 120, C.mint, 4, 1 - (t - back) / 0.6);
    avatar(x, y, 44 * s * k, CLR[i]);
  });
  // requests in flight (motion blurred) with trailing dots
  for (const b of BUB) {
    if (t < b.e || t > b.e + b.d + 0.35) continue;
    if (t <= b.e + b.d) {
      for (const [lag, rad, a] of [[0.12, 4, 0.3], [0.06, 6, 0.5]]) { if (t - lag > b.e) { const [x, y] = bpos(b, t - lag); disc(x, y, rad, C.cream, a); } }
      mblur(t, 4, 0.035, (tt) => drawFlyer(b, tt));
    } else if (!b.env) { const a = (t - b.e - b.d) / 0.35; ring(b.x1, b.y1, 20 + a * 60, C.cream, 4, 1 - a); }
  }
  // the pile of email requests in the inbox, condensed into the tool on "tool"
  const arrived = BUB.filter((b) => b.env && t >= b.e + b.d);
  const g = gScale(t), [tx, ty] = toS(TOOLENV.x, TOOLENV.y, g);
  arrived.slice(-8).forEach((b, j, arr) => {
    const lt = t - (b.e + b.d), cp = E.inBack(P(t, K.tool - 0.25 + (arr.length - j) * 0.025, 0.3));
    if (cp >= 1) return;
    const px = 480 + b.jx, py = 735 - j * 13 - 26 * (1 - spring(lt, 3, 0.4));
    const x = lerp(px, tx, cp), y = lerp(py, ty, cp), s = 1 - cp * 0.6;
    c.save(); c.translate(x, y); c.rotate(b.jr * (1 - cp)); c.globalAlpha *= 1 - cp * 0.5;
    shadow(true, 0.3); rr(-44 * s, -30 * s, 88 * s, 60 * s, 8 * s); c.fillStyle = C.cream; c.fill(); shadow(false);
    envelope(0, 0, 88 * s, 60 * s, { r: 8 * s }); c.restore();
  });
  // "for them": the tool sends mail back to every client
  CL.forEach(([x, y], i) => {
    const t0 = K.them - 0.1 + i * 0.05, d = 0.45;
    if (t < t0 || t > t0 + d) return;
    mblur(t, 4, 0.04, (tt) => {
      const p = E.inOut(P(tt, t0, d)); if (p <= 0) return;
      const ex = quad(tx, (tx + x) / 2, x, p), ey = quad(ty, Math.min(ty, y) - 120, y, p);
      envelope(ex, ey, 64, 44, { col: C.mint, fold: C.navy, flapCol: C.mintD, r: 7 });
    });
  });
}

// ================================================================== BEAT 3: cover lunch, two customers, "Two!"
const CARD = { x: 590, y: 700, w: 340, h: 400 };
const BADGE = { x: 760, y: 500, r: 54 };
let BURST_BEN, BURST_TWO, BURST_DUST;
function badgeState(t) {
  const tf0 = K.Two - 0.16, tf1 = K.Two - 0.03;
  const wind = 1 - 0.15 * Math.sin(Math.PI * 0.5 * P(t, K.Two - 0.32, 0.16)) * (1 - P(t, tf0, 0.05));
  const p = E.inOut(P(t, tf0, tf1 - tf0));
  return { x: lerp(BADGE.x, 480, p), y: lerp(BADGE.y, 740, p), r: lerp(BADGE.r * wind, 300, p), p };
}
function sceneLunch(t) {
  const t0 = K.early + 0.22;
  if (t < t0 || t > K.Two + 0.22) return;
  const blow = E.inBack(P(t, K.Two - 0.05, 0.16));
  const cardM = E.inOut(P(t, K.when - 0.12, 0.42));
  const ps = 1 + 0.035 * dsin(t - K.one3 + 0.04, 14, 6);
  // Ben
  const cs = K.celebrated;
  let lift = 0, sq = 1 + 0.02 * Math.sin(t * 2.4), arms = 0;
  if (t > cs - 0.14) {
    const j1 = P(t, cs, 0.48), j2 = P(t, cs + 0.62, 0.26);
    lift = Math.sin(j1 * Math.PI) * 140 * (j1 < 1 ? 1 : 0) + Math.sin(j2 * Math.PI) * 50 * (j2 > 0 && j2 < 1 ? 1 : 0);
    sq -= 0.16 * Math.sin(Math.PI * P(t, cs - 0.14, 0.14)) + 0.18 * dsin(t - cs - 0.48, 20, 8) + 0.1 * dsin(t - cs - 0.88, 20, 9);
    arms = spring(t - cs, 2.4, 0.5);
  }
  const bLook = t < K.when ? 1 : 0.6;
  const bs = 1 - blow;
  if (bs > 0.01) figure(BENL.x - blow * 120, BENL.foot, bs, 'ben', { lift, sq, arms, look: bLook });
  drawBurst(BURST_BEN, BENL.x, BENL.foot - 240 - lift * 0.5, t - cs - 0.1, 1.1, 800);
  // spotlight under Ben on "Ben's"
  const sp = spring(t - K.bens + 0.05, 2, 0.6) * (1 - P(t, K.when, 0.3));
  if (sp > 0.01) { c.save(); c.globalAlpha *= 0.35 * sp; c.fillStyle = C.mint; c.beginPath(); c.ellipse(BENL.x, BENL.foot + 4, 95 * sp, 16 * sp, 0, 0, Math.PI * 2); c.fill(); c.restore(); }
  // plate, which becomes the day card
  const cx = lerp(PLATE.x, CARD.x, cardM), cy = lerp(PLATE.y, CARD.y, cardM);
  const w = lerp(PLATE.r * 2, CARD.w, cardM) * ps, h = lerp(PLATE.r * 2, CARD.h, cardM) * ps, rad = lerp(PLATE.r, 28, cardM);
  const ks = 1 - blow;
  if (ks > 0.01) {
    c.save(); c.translate(cx + blow * 140, cy); c.scale(ks, ks);
    shadow(true); rr(-w / 2, -h / 2, w, h, rad); c.fillStyle = C.cream; c.fill(); shadow(false);
    // card header and binder rings
    const hp = E.out(P(t, K.when + 0.1, 0.3));
    if (hp > 0) {
      c.save(); rr(-w / 2, -h / 2, w, h, rad); c.clip(); c.fillStyle = C.coral; c.fillRect(-w / 2, -h / 2, w, 78 * hp); c.restore();
      for (const sx of [-80, 80]) { rr(sx - 9, -h / 2 - 22 * hp, 18, 44 * hp, 9); c.fillStyle = C.navy3; c.fill(); }
    }
    c.restore();
  }
  // plate details: target rings on "goal", settling into a rim, food on "lunch"
  const pa = 1 - E.inBack(P(t, K.when - 0.12, 0.25));
  if (pa > 0.01 && ks > 0.01) {
    c.save(); c.translate(PLATE.x, PLATE.y); c.scale(pa, pa);
    const settle = E.inOut(P(t, K.simple, 0.45));
    [[126, C.coral, 20], [86, C.navy2, 20], [44, C.coral, 0]].forEach(([r, col, lw], k) => {
      const s = spring(t - (K.goal - 0.06 + k * 0.07), 3, 0.45);
      if (s <= 0) return;
      const rr0 = r * s * (1 - settle * (k === 0 ? 0 : 0.3));
      const a = k === 0 ? 1 : 1 - settle;
      if (k === 0) ring(0, 0, rr0, mix(C.coral, C.cream2, settle), lerp(lw, 6, settle), a);
      else if (lw) ring(0, 0, rr0, col, lw, a); else disc(0, 0, rr0, col, a);
    });
    const FOOD = [
      (s) => { rr(-96 * s, 22, 192 * s, 40, [6, 6, 20, 20]); c.fillStyle = C.coral; c.fill(); },
      (s) => { rr(-104 * s, -10, 208 * s, 36, 18); c.fillStyle = C.navy2; c.fill(); },
      (s) => { c.beginPath(); c.moveTo(-108 * s, -22); for (let k = 0; k <= 12; k++) c.lineTo((-108 + k * 18) * s, -22 + (k % 2 ? 12 : -2)); c.strokeStyle = C.mint; c.lineWidth = 16; c.lineJoin = 'round'; c.stroke(); },
      (s) => { c.beginPath(); c.moveTo(-98 * s, -28); c.arc(0, -28, 98 * s, Math.PI, Math.PI * 2); c.closePath(); c.fillStyle = C.coral; c.fill(); [[-40, -70], [8, -88], [44, -58], [-6, -52]].forEach(([x, y]) => { c.save(); c.translate(x * s, y); c.rotate(0.5); c.fillStyle = C.cream; c.beginPath(); c.ellipse(0, 0, 7 * s, 4 * s, 0, 0, Math.PI * 2); c.fill(); c.restore(); }); },
    ];
    FOOD.forEach((f, k) => {
      const tl = K.lunch - 0.04 + k * 0.09, lt = t - tl;
      if (lt < -0.28) return;
      const y = lt < 0 ? -340 * Math.pow(-lt / 0.28, 2) : 0, sq2 = 1 - 0.2 * dsin(lt, 22, 9);
      c.save(); c.translate(0, 20 + y); c.scale(1 / sq2, sq2); c.globalAlpha *= clamp((lt + 0.28) * 8); f(1); c.restore();
    });
    c.restore();
    // cutlery
    const cu = E.outBack(P(t, K.cover - 0.06, 0.4)) * pa;
    if (cu > 0) {
      c.save(); c.globalAlpha *= clamp(cu * 2);
      c.save(); c.translate(355, PLATE.y + (1 - cu) * 140);
      c.fillStyle = C.cream; rr(-9, -10, 18, 130, 9); c.fill();
      for (let k = 0; k < 4; k++) { rr(-22 + k * 12.5, -118, 7, 70, 3.5); c.fill(); }
      rr(-22, -62, 44, 30, [4, 4, 14, 14]); c.fill(); c.restore();
      c.save(); c.translate(805, PLATE.y + (1 - cu) * 140);
      c.fillStyle = C.cream; rr(-14, -120, 28, 128, [14, 14, 4, 4]); c.fill(); rr(-10, 4, 20, 110, 10); c.fill(); c.restore();
      c.restore();
    }
    // progress ring that fills over "cover lunch every day"
    const pr = E.inOut(P(t, K.lunch, K.day3 + 0.3 - K.lunch));
    const ta = clamp(cu) * pa;
    if (ta > 0) {
      ring(PLATE.x, PLATE.y, 192, C.cream, 12, 0.12 * ta);
      if (pr > 0) {
        const a1 = -Math.PI / 2 + pr * Math.PI * 2;
        c.save(); c.globalAlpha *= pa; c.strokeStyle = C.mint; c.lineWidth = 12; c.lineCap = 'round';
        c.beginPath(); c.arc(PLATE.x, PLATE.y, 192, -Math.PI / 2, a1); c.stroke(); c.restore();
        disc(PLATE.x + Math.cos(a1) * 192, PLATE.y + Math.sin(a1) * 192, 14, C.mint, pa);
        disc(PLATE.x + Math.cos(a1) * 192, PLATE.y + Math.sin(a1) * 192, 26, C.mint, 0.25 * pa);
      }
    }
    // every day: a row of days fills one by one
    for (let k = 0; k < 7; k++) {
      const x = 350 + k * 62, y = 960, ap = spring(t - (K.cover + k * 0.03), 3, 0.5);
      const out = E.inBack(P(t, K.when - 0.15 + k * 0.025, 0.22));
      const s = ap * (1 - out);
      if (s <= 0.01) continue;
      ring(x, y, 18 * s, C.cream, 4, 0.45);
      disc(x, y, 18 * s * spring(t - (K.every - 0.05 + k * 0.075), 3.2, 0.45), C.mint);
    }
  }
  // the day card: two customers drop in, the badge counts them
  if (cardM > 0.5 && ks > 0.01) {
    const l1 = K.customers3 + 0.05, l2 = K.signed + 0.05;
    [[520, l1], [660, l2]].forEach(([x, tl]) => {
      const lt = t - tl;
      if (lt < -0.26) return;
      const y = lt < 0 ? -380 * Math.pow(-lt / 0.26, 2) : 0;
      figure(x + blow * 150, 872 + y, 0.6 * ks, 'cust', { col: C.navy2, sq: 1 - 0.22 * dsin(lt, 16, 7), groundCol: C.navy, ground: lt > -0.05 });
      if (lt > 0 && lt < 0.5) ring(x, 872, 30 + lt * 160, C.mint, 5, 1 - lt / 0.5);
    });
    if (t > K.one3 - 0.05 && t < K.one3 + 0.6) {
      const a = (t - K.one3 + 0.05) / 0.65;
      c.save(); c.globalAlpha *= 1 - a; c.strokeStyle = C.mint; c.lineWidth = 6;
      const gx = CARD.w / 2 + 14 + a * 60, gy = CARD.h / 2 + 14 + a * 60;
      rr(CARD.x - gx, CARD.y - gy, gx * 2, gy * 2, 34 + a * 30); c.stroke(); c.restore();
    }
    const bp = spring(t - (K.two - 0.06), 3, 0.42);
    if (bp > 0.01 && t < K.Two - 0.03) {
      const B = badgeState(t);
      const v = 2 * 0 + E.outBack(P(t, l1 - 0.02, 0.18)) + E.outBack(P(t, l2 - 0.02, 0.18));
      const pk = 1 + 0.16 * dsin(t - l1, 18, 8) + 0.16 * dsin(t - l2, 18, 8);
      const r = B.r * (B.p > 0 ? 1 : bp * pk);
      mblur(t, B.p > 0 && B.p < 1 ? 5 : 1, 0.04, (tt) => {
        const S = badgeState(tt); const rr2 = S.p > 0 ? S.r : r;
        shadow(true, 0.6); disc(S.x, S.y, rr2, C.mint); shadow(false);
        odoDigit(S.x, S.y + rr2 * 0.42, v, rr2 * 1.25, C.navy, { w: rr2 * 0.8 });
      });
    }
  }
}

// ------------------------------------------------------------------ the "Two!" payoff on a mint field
function sceneTwo(t) {
  const t0 = K.Two - 0.03;
  if (t < t0 || t > K.they + 0.25) return;
  const tt = t - t0;
  const rp = E.out(P(tt, 0, 0.5));
  rays(480, 740, 18, lerp(330, 520, rp), lerp(360, 700, rp), 14, C.navy, 1 - P(tt, 0.25, 0.3), 0.08);
  rays(480, 740, 18, lerp(320, 470, rp), lerp(340, 560, rp), 10, C.coral, 1 - P(tt, 0.2, 0.3), 0.25);
  const sr = P(tt, 0, 0.7);
  ring(480, 740, 300 + E.out(sr) * 650, C.cream, 12 * (1 - sr), 1 - sr);
  drawBurst(BURST_TWO, 480, 740, tt, 1.4, 900);
  const pl = spring(tt - 0.04, 2.6, 0.55);
  if (pl > 0.01) { c.save(); c.globalAlpha *= 0.9; rr(540 - 230 * pl, 1410 - 62, 460 * pl, 124, 62); c.fillStyle = C.navy; c.fill(); c.restore(); }
  const r = 300 * (1 + 0.1 * dsin(tt, 15, 6.5) + 0.012 * Math.sin(t * 3));
  shadow(true, 1.3); disc(480, 740, r, C.navy); shadow(false);
  for (let k = 0; k < 3; k++) { const a = t * 1.4 + k * 2.1; disc(480 + Math.cos(a) * (r + 46), 740 + Math.sin(a) * (r + 46), 9, [C.coral, C.navy, C.cream][k]); }
  const s2 = 1 + 0.2 * dsin(tt, 17, 7);
  c.save(); c.translate(480, 740); c.scale(s2, s2);
  txt('2', 0, 0.36 * 470, 470, { col: C.cream });
  c.restore();
}
function sceneTwoOut(t) {
  const t0 = K.they - 0.08;
  if (t < t0 || t > t0 + 0.3) return;
  const p = E.out(P(t, t0, 0.18));
  c.save(); c.translate(480, 740); c.scale(1 + p * 0.5, 1 + p * 0.7); c.globalAlpha *= 1 - p;
  txt('2', 0, 0.36 * 470, 470, { col: C.cream }); c.restore();
}

// ================================================================== BEAT 4: never took outside investment
const SH = { x: 480, y: 760, R: 262 };
let ARROWS = [];
function sceneShield(t) {
  const tS = K.they - 0.06;
  if (t < tS || t > K.in5 + 0.3) return;
  const col = E.inBack(P(t, K.in5 - 0.1, 0.3));
  const R = lerp(SH.R, 14, col), drawP = E.inOut(P(t, tS + 0.04, 0.32));
  disc(SH.x, SH.y, Math.max(0, R - 8), C.navy2, 0.8 * drawP);
  // founders inside
  c.save(); c.beginPath(); c.arc(SH.x, SH.y, Math.max(0, R - 8), 0, Math.PI * 2); c.clip();
  [['ben', 405, 0], ['dan', 558, 1]].forEach(([kind, x, j]) => {
    const p = spring(t - (K.they + 0.06 + j * 0.08), 2.4, 0.5);
    let fl = 0; for (const a of ARROWS) fl += dsin(t - a.hit, 20, 9);
    figure(x, 905 + (1 - p) * 260, 0.92 * (1 - col), kind, { sq: 1 - 0.03 * fl + 0.015 * Math.sin(t * 2.6 + j), look: j ? -0.6 : 0.6, groundCol: '#02040f' });
  });
  c.restore();
  // the ring, dented where arrows strike
  if (drawP > 0) {
    const N = 180, pts = [];
    for (let k = 0; k <= N * drawP; k++) {
      const th = -Math.PI / 2 + (k / N) * Math.PI * 2;
      let d = 0;
      for (const a of ARROWS) { let da = th - a.ang; da = Math.atan2(Math.sin(da), Math.cos(da)); d += 26 * Math.exp(-(da * da) / 0.05) * dsin(t - a.hit, 24, 8); }
      pts.push([SH.x + Math.cos(th) * (R - d * (1 - col)), SH.y + Math.sin(th) * (R - d * (1 - col))]);
    }
    c.save(); c.shadowColor = rgba(C.mint, 0.9); c.shadowBlur = 34 * (1 - col) * (window.__SC || 1);
    c.strokeStyle = C.cream; c.lineWidth = lerp(16, 26, col); c.lineCap = 'round'; c.lineJoin = 'round';
    c.beginPath(); pts.forEach(([x, y], k) => (k ? c.lineTo(x, y) : c.moveTo(x, y))); if (drawP >= 1) c.closePath(); c.stroke(); c.restore();
    if (col > 0.6) disc(SH.x, SH.y, R + 6, C.cream);
  }
  // arrows: incoming money that bounces off
  for (const a of ARROWS) {
    const ta = a.hit - 0.32;
    if (t < ta || t > a.hit + 0.75) continue;
    const ix = SH.x + Math.cos(a.ang) * (SH.R + 14), iy = SH.y + Math.sin(a.ang) * (SH.R + 14);
    mblur(t, 4, 0.04, (tt) => {
      let x, y, rot, al = 1;
      if (tt < a.hit) { const p = E.inQuad(P(tt, ta, 0.32)); const r = lerp(SH.R + 820, SH.R + 14, p); x = SH.x + Math.cos(a.ang) * r; y = SH.y + Math.sin(a.ang) * r; rot = a.ang + Math.PI; }
      else { const p = E.out(P(tt, a.hit, 0.7)); const dir = a.ang + a.dev; x = ix + Math.cos(dir) * 420 * p; y = iy + Math.sin(dir) * 420 * p + 160 * p * p; rot = a.ang + Math.PI + a.dev * 5 * p; al = 1 - P(tt, a.hit + 0.25, 0.45); }
      c.save(); c.globalAlpha *= al; c.translate(x, y); c.rotate(rot);
      c.strokeStyle = C.coral; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.moveTo(-122, 0); c.lineTo(-30, 0); c.stroke();
      c.fillStyle = C.coral; c.beginPath(); c.moveTo(0, 0); c.lineTo(-40, -24); c.lineTo(-40, 24); c.closePath(); c.fill();
      disc(-152, 0, 31, C.cream); ring(-152, 0, 31, C.coral, 5);
      c.save(); c.translate(-152, 0); c.rotate(-rot); txt('$', 0, 13, 38, { col: C.coralD }); c.restore();
      c.restore();
    });
    if (t > a.hit && t < a.hit + 0.45) {
      const p = (t - a.hit) / 0.45;
      ring(ix, iy, 14 + p * 90, C.mint, 6 * (1 - p), 1 - p);
      disc(ix, iy, 26 * (1 - p), C.cream, 1 - p);
    }
  }
}

// ================================================================== BEAT 5: 2021, the deal, $12 billion
const CARDY = 600, CARDH = 170;
function sceneDeal(t) {
  const tS = K.in5 + 0.16;
  if (t < tS || t > K.the6 + 0.35) return;
  const TY = 760, tl0 = K.in5 + 0.2, tEnd = K.y2021 - 0.02;
  const tlA = 1 - P(t, K.intuit - 0.35, 0.3);
  // dot slides to the start, then the line races to 2021
  if (tlA > 0) {
    c.save(); c.globalAlpha *= tlA;
    const dp = E.inOut(P(t, tS, tl0 - tS + 0.02));
    const lp = E.inOut(P(t, tl0, tEnd - tl0));
    const xe = lerp(LX0, LX1, lp);
    if (lp > 0) {
      c.strokeStyle = C.cream; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(LX0, TY); c.lineTo(xe, TY); c.stroke();
      for (let k = 1; k <= 20; k++) {
        const x = LX0 + k * 33; if (x > xe) break;
        const pass = t - (tl0 + (tEnd - tl0) * (k / 20));
        const hgt = (k % 5 === 0 ? 22 : 12) + 16 * dsin(pass, 18, 9);
        c.fillStyle = rgba(C.cream, 0.7); rr(x - 2.5, TY - hgt, 5, hgt, 2.5); c.fill();
      }
      disc(LX0, TY, 13, C.cream);
      txt('2001', LX0, TY + 56, 34, { w: 600, col: rgba(C.cream, 0.8), align: 'left' });
      const lb = E.out(P(t, tEnd, 0.3));
      if (lb > 0) { c.save(); c.globalAlpha *= lb; txt('2021', LX1, TY + 56 + (1 - lb) * 20, 34, { w: 700, col: C.mint, align: 'right' }); c.restore(); }
    }
    mblur(t, lp > 0 && lp < 1 ? 6 : 1, 0.05, (tt) => {
      const d2 = E.inOut(P(tt, tS, tl0 - tS + 0.02)), l2 = E.inOut(P(tt, tl0, tEnd - tl0));
      const x = l2 > 0 ? lerp(LX0, LX1, l2) : lerp(SH.x, LX0, d2);
      disc(x, TY, 16, C.mint);
    });
    if (lp >= 1) disc(LX1, TY, 30 * (1 - P(t, tEnd, 0.4)) + 16, C.mint, 0.3 * (1 - P(t, tEnd, 0.4)));
    c.restore();
  }
  // year headline: 2001 rolls to 2021
  const ya = E.out(P(t, K.in5 + 0.08, 0.25));
  if (ya > 0) {
    const sm = E.inOut(P(t, K.intuit - 0.3, 0.45));
    const px = lerp(230, 96, sm), cy = lerp(560, 372, sm);
    const x0 = 480 - tw('2021', px) / 2, cx = (pre, ch) => x0 + tw(pre, px) + tw(ch, px) / 2;
    const a0 = K.y2021 - 0.2, vt = 2 * E.outBack(P(t, a0, 0.22));
    const vel = Math.abs(2 * E.outBack(P(t + 1 / 60, a0, 0.22)) - vt) * 60;
    c.save(); c.globalAlpha *= ya; c.translate(0, (1 - ya) * 40);
    txt('2', cx('', '2'), cy, px, { col: C.cream }); txt('0', cx('2', '0'), cy, px, { col: C.cream });
    odoDigit(cx('20', '2'), cy, vt, px, C.cream, { w: tw('0', px), blur: vel / 14 });
    txt('1', cx('202', '1'), cy, px, { col: C.cream });
    c.restore();
  }
  // deal cards: Intuit, then Mailchimp snaps into place
  const ip = spring(t - (K.intuit - 0.12), 2.2, 0.62);
  if (ip > 0.001) {
    c.save(); c.translate((1 - ip) * -520, 0);
    shadow(true); rr(125, CARDY - CARDH / 2, 320, CARDH, 26); c.fillStyle = C.navy2; c.fill(); shadow(false);
    rr(125, CARDY - CARDH / 2, 12, CARDH, [26, 0, 0, 26]); c.fillStyle = C.coral; c.fill();
    txt('Intuit', 291, CARDY + 26, 74, { col: C.cream });
    c.restore();
  }
  const ag = E.inOut(P(t, K.agreed - 0.08, 0.4));
  if (ag > 0) {
    const per = 2 * (320 + CARDH);
    c.save(); rr(505, CARDY - CARDH / 2, 320, CARDH, 26); c.setLineDash([16, 12]); c.lineDashOffset = -t * 30;
    c.globalAlpha *= 0.55 * (1 - P(t, K.mailchimp, 0.2)); c.strokeStyle = C.cream; c.lineWidth = 4;
    c.save(); c.clip(); c.restore(); c.stroke(); c.restore();
    void per;
    const cp = spring(t - (K.agreed - 0.04), 3, 0.45), pk = 1 + 0.25 * dsin(t - K.buy + 0.03, 18, 7);
    c.save(); c.translate(475, CARDY); c.scale(cp * pk, cp * pk); c.rotate((1 - cp) * -2);
    shadow(true, 0.4); disc(0, 0, 28, C.mint); shadow(false);
    c.strokeStyle = C.navy; c.lineWidth = 6; c.lineCap = 'round'; c.lineJoin = 'round';
    c.beginPath(); c.moveTo(-6, -11); c.lineTo(6, 0); c.lineTo(-6, 11); c.stroke(); c.restore();
  }
  const mp = spring(t - (K.mailchimp - 0.12), 2.4, 0.55);
  if (mp > 0.001) {
    c.save(); c.translate((1 - mp) * 560, 0);
    shadow(true); rr(505, CARDY - CARDH / 2, 320, CARDH, 26); c.fillStyle = C.navy2; c.fill(); shadow(false);
    envelope(665, CARDY - 30, 74, 50, { r: 8 });
    let fp = 46; while (tw('Mailchimp', fp) > 280) fp -= 2;
    txt('Mailchimp', 665, CARDY + 56, fp, { col: C.cream });
    c.restore();
    const lt = t - (K.mailchimp - 0.12 + 0.2);
    if (lt > 0 && lt < 0.5) ring(505, CARDY, 20 + lt * 160, C.mint, 5, 1 - lt / 0.5);
  }
  // the counter: $0 to $12 with weight, landing on "twelve"; "billion" slams in on its word
  const cs = K.mailchimp + 0.08, L = K.twelve5 - 0.03;
  const ca = E.out(P(t, K.mailchimp - 0.02, 0.2));
  if (ca > 0) {
    const vAt = (tt) => (tt < L ? 12 * E.out(P(tt, cs, L - cs)) : 12 + 0.32 * dsin(tt - L, 15, 7));
    const v = vAt(t), vel = Math.abs(vAt(t + 1 / 60) - v) * 60;
    const px = 330, adv = tw('0', px), dw = tw('$', px), x0 = 480 - tw('$12', px) / 2;
    const c1 = x0 + dw + tw('1', px) / 2, c2 = x0 + tw('$1', px) + tw('2', px) / 2;
    const land = 1 + 0.05 * dsin(t - L, 22, 9);
    c.save(); c.globalAlpha *= ca; c.translate(480, 900); c.scale(land, 2 - land); c.translate(-480, -900);
    txt('$', x0 + dw / 2, 1010, px, { col: C.mint });
    const tens = clamp(v - 9) + clamp(v - 19);
    odoDigit(c1, 1010, tens, px, C.cream, { w: adv, blank0: true, blur: vel / 60 });
    odoDigit(c2, 1010, v, px, C.cream, { w: adv, blur: vel / 30 });
    c.restore();
    drawBurst(BURST_DUST, 480, 1030, t - L, 0.7, 300);
  }
  const tb = K.billion5 - 0.04, bp = E.outBack(P(t, tb, 0.22));
  if (bp > 0) {
    const s = lerp(1.8, 1, bp);
    c.save(); c.globalAlpha *= clamp(P(t, tb, 0.08)); c.translate(480, 1138); c.scale(s, s); c.translate(-480, -1138);
    txt('billion', 480, 1178, 140, { w: 600, col: C.cream }); c.restore();
    drawBurst(BURST_DUST, 480, 1190, t - tb - 0.2, 0.6, 300);
  }
  const ul = E.outExpo(P(t, K.dollars5 - 0.04, 0.4)), bw = tw('billion', 140, 600);
  if (ul > 0) { rr(480 - bw / 2, 1208, bw * ul, 14, 7); c.fillStyle = C.coral; c.fill(); }
  if (t > K.dollars5 && t < K.dollars5 + 0.7) { const p = (t - K.dollars5) / 0.7; ring(480, 900, 260 + p * 420, C.mint, 8 * (1 - p), 1 - p); }
}

// ================================================================== BEAT 6: the lesson
const LFIG = [205, 342, 480, 618, 755];
function sceneLesson(t) {
  const tS = K.the6 - 0.16;
  if (t < tS || t > K.often + 0.8) return;
  // the line holds until the turn: it leaves as "Often" is spoken, and the questions merge into the next beat's bubble
  const tO = K.often - 0.06;
  const lp = E.out(P(t, K.the6 - 0.04, 0.4)), lo = E.in(P(t, tO, 0.25));
  if (lp > 0) {
    c.save(); c.globalAlpha *= 1 - lo; c.translate(0, lo * 60);
    const lw = tw('The lesson', 54, 600);
    rr(480 - lw / 2 - 44, 380 - 16, 24 * lp, 24, 12); c.fillStyle = C.coral; c.fill();
    maskWord('The lesson', 480 + 18, 400, 54, lp, { w: 600, col: C.navy });
    c.restore();
  }
  const LINES = [['Listen', 'to', 'what'], ['your', 'customers'], ['keep', 'asking', 'for.']];
  let px = 96;
  const widest = () => Math.max(...LINES.map((l) => tw(l.join(' '), px)));
  while (widest() > 680) px -= 2;
  let wi = 0;
  LINES.forEach((line, li) => {
    const full = tw(line.join(' '), px), sp = tw(' ', px);
    let x = 480 - full / 2;
    const y = 600 + li * px * 1.16;
    line.forEach((word) => {
      const w = K.lessonWords[wi] || K.lessonWords[K.lessonWords.length - 1];
      const p = E.outBack(P(t, w.start - 0.07, 0.38));
      const o = E.in(P(t, tO + wi * 0.015, 0.22));
      c.save(); c.globalAlpha *= 1 - o; c.translate(0, o * 120);
      maskWord(word, x, y, px, p, { align: 'left', col: li === 2 ? C.coral : C.navy });
      c.restore();
      x += tw(word, px) + sp; wi++;
    });
  });
  // customers who keep asking
  LFIG.forEach((x, j) => {
    const p = spring(t - (K.customers6 - 0.05 + j * 0.06), 2.4, 0.5), o = E.inBack(P(t, tO + j * 0.03, 0.26));
    if (p <= 0.01 || o >= 1) return;
    figure(x, 1215 + (1 - p) * 150, 0.5 * (1 - o), 'cust', { col: C.navy2, groundCol: C.navy, sq: 1 + 0.02 * Math.sin(t * 3 + j), a: clamp(p * 2) });
    for (let n = 0; n < 8; n++) {
      const e = K.keep - 0.06 + j * 0.07 + n * 0.42;
      if (e > tO) break;
      const lt = t - e; if (lt < 0 || lt > 0.7) continue;
      const s = spring(lt, 3.2, 0.5), a = (1 - P(lt, 0.4, 0.3)) * (1 - P(t, tO, 0.1));
      c.save(); c.globalAlpha *= a; c.fillStyle = C.coral; bubblePath(x, 1048 - lt * 70, 70 * s, 48 * s, 20 * s, 1, j < 2 ? -1 : 1); c.fill();
      txt('?', x, 1048 - lt * 70 + 12 * s, 32 * s, { col: C.cream }); c.restore();
    }
  });
  // every question merges into one
  LFIG.forEach((x, j) => {
    const t0 = tO + j * 0.03, p = P(t, t0, 0.36);
    if (p <= 0 || p >= 1) return;
    mblur(t, 4, 0.04, (tt) => {
      const pp = E.inOut(P(tt, t0, 0.36)); if (pp <= 0) return;
      const bx = lerp(x, 480, pp), by = quad(1040, 1000, 720, pp), s = 1 - pp * 0.5;
      c.fillStyle = mix(C.coral, C.navy, pp); bubblePath(bx, by, 70 * s, 48 * s, 20 * s, 1, -1); c.fill();
    });
  });
}

// ================================================================== BEAT 7: can I book? Busier
const PH = { x: 650, y: 755, w: 320, h: 640, r: 50 };
let LK = null;
function layoutLockup() {
  const D = 210, st = D * 0.18, Rc = (D - st) / 2;
  let wp = 150; let ww = tw('Busier', wp, 600);
  while (D + 34 + ww > 670) { wp -= 2; ww = tw('Busier', wp, 600); }
  const total = D + 34 + ww, left = 480 - total / 2;
  LK = { D, st, Rc, wp, ww, mx: left + D / 2, my: 720, wx: left + D + 34 };
  LK.nx = LK.mx + Rc * Math.cos(-Math.PI / 4); LK.ny = LK.my + Rc * Math.sin(-Math.PI / 4); LK.nr = st * 0.62;
}
const STARS = (() => { const r = rng(21); return Array.from({ length: 34 }, () => ({ x: 60 + r() * 960, y: 90 + r() * 420 + (r() < 0.3 ? 900 : 0), p: r() * 6, s: 1.6 + r() * 2.6 })); })();
function pin(x, y, s, col = C.coral) { // map pin, tip at (x, y)
  c.save(); c.translate(x, y); c.scale(s, s);
  c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-18, -34, -44, -56, -44, -86); c.arc(0, -86, 44, Math.PI, 0); c.bezierCurveTo(44, -56, 18, -34, 0, 0); c.closePath();
  c.fillStyle = col; c.fill(); disc(0, -86, 17, C.paper); c.restore();
}
function unitFrame(t, gone) { // "one system": shop, phone and bookings lock into one unit
  const dp = E.inOut(P(t, K.system - 0.06, 0.42));
  if (dp <= 0 || gone >= 1) return;
  const x = 104, y = 396, w = 728, h = 724, per = 2 * (w + h);
  c.save(); c.translate(0, gone * 700); c.globalAlpha *= Math.pow(1 - gone, 2) * lerp(1, 0.55, P(t, K.system + 0.5, 0.5));
  rr(x, y, w, h, 46); c.setLineDash([per * dp, per]); c.strokeStyle = C.blue; c.lineWidth = 6; c.stroke(); c.setLineDash([]);
  for (const [cx, cy] of [[x, y + 120], [x + w, y + 120], [x, y + h - 120], [x + w, y + h - 120]]) disc(cx, cy, 9 * dp, C.blue);
  c.restore();
  const cp = spring(t - (K.system + 0.06), 3, 0.45);
  if (cp > 0.01) {
    c.save(); c.globalAlpha *= Math.pow(1 - gone, 2); c.translate(468, 880 + gone * 700); c.scale(cp, cp);
    rr(-34, -15, 68, 30, 15); c.fillStyle = C.blue; c.fill(); disc(-14, 0, 6, C.paper); disc(14, 0, 6, C.paper); c.restore();
    const lt = t - (K.system + 0.06);
    if (lt > 0 && lt < 0.5) ring(468, 880, 20 + lt * 140, C.blue, 5 * (1 - lt / 0.5), 1 - lt / 0.5);
  }
}
function scissors(x, y, s, col) { // the salon's sign: a pair of scissors, drawn
  c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = col; c.fillStyle = col; c.lineWidth = 5; c.lineCap = 'round';
  for (const d of [-1, 1]) {
    c.save(); c.rotate(d * 0.32);
    c.beginPath(); c.moveTo(0, 0); c.lineTo(42, 0); c.stroke();
    c.beginPath(); c.arc(-14, 0, 9, 0, Math.PI * 2); c.stroke(); c.restore();
  }
  disc(4, 0, 4, col); c.restore();
}
function barberPole(x, base, s, t) { // the barber shop: a turning pole by the door
  c.save(); c.translate(x, base); c.scale(s, s);
  rr(-15, -150, 30, 132, 6); c.fillStyle = C.paper; c.fill();
  c.save(); rr(-15, -150, 30, 132, 6); c.clip();
  const off = (t * 40) % 36;
  c.fillStyle = C.coral;
  for (let k = -2; k < 7; k++) { const y = -150 + k * 36 + off; c.beginPath(); c.moveTo(-15, y); c.lineTo(15, y - 22); c.lineTo(15, y - 10); c.lineTo(-15, y + 12); c.fill(); }
  c.fillStyle = C.blue;
  for (let k = -2; k < 7; k++) { const y = -132 + k * 36 + off; c.beginPath(); c.moveTo(-15, y); c.lineTo(15, y - 22); c.lineTo(15, y - 16); c.lineTo(-15, y + 6); c.fill(); }
  c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(-9, -150, 5, 132);
  c.restore();
  rr(-20, -166, 40, 18, 9); c.fillStyle = C.navy; c.fill(); disc(0, -170, 9, C.navy);
  rr(-20, -22, 40, 22, 8); c.fillStyle = C.navy; c.fill();
  c.restore();
}
function shop(t, night, gone) {
  const g0 = K.salon - 0.12;
  const fp = E.outBack(P(t, g0, 0.4)), ap = E.outBack(P(t, g0 + 0.16, 0.36));
  if (t < g0 || fp <= 0) return;
  const X = 135, Wd = 310, base = 1080, Hf = 330;
  c.save(); c.translate(-46 * (1 - spring(t - (K.system - 0.04), 2.6, 0.5)), gone * 700); c.globalAlpha *= 1 - gone;
  c.save(); c.translate(X + Wd / 2, base); c.scale(1, fp); c.translate(-(X + Wd / 2), -base);
  shadow(true, 1, rgba(C.navy, 0.28)); rr(X, base - Hf, Wd, Hf, [16, 16, 6, 6]); c.fillStyle = C.navy3; c.fill(); shadow(false);
  rr(X + 40, base - Hf - 46, Wd - 80, 60, 12); c.fillStyle = C.navy; c.fill();
  // "salon": scissors open and close on the sign
  const sc = spring(t - (K.salon + 0.04), 2.8, 0.45);
  if (sc > 0.01) {
    c.save(); c.translate(X + Wd / 2 - 8, base - Hf - 16); c.rotate(0.12 * Math.sin(t * 5) * Math.exp(-Math.max(0, t - K.salon - 0.6))); scissors(0, 0, 0.95 * sc, C.mint); c.restore();
  }
  // window and door, lit at night
  const glow = mix(C.paper, '#ffcf7a', night);
  c.save(); if (night > 0.05) { c.shadowColor = rgba('#ffb84d', 0.8 * night); c.shadowBlur = 40 * night * (window.__SC || 1); }
  rr(X + 26, base - 180, 150, 150, 10); c.fillStyle = glow; c.fill();
  rr(X + 200, base - 196, 84, 196, [10, 10, 0, 0]); c.fillStyle = mix(C.coral, '#ffb067', night * 0.6); c.fill();
  c.restore();
  // a salon chair and mirror seen through the window
  c.save(); rr(X + 26, base - 180, 150, 150, 10); c.clip();
  c.globalAlpha *= 0.85; rr(X + 52, base - 168, 52, 66, 26); c.strokeStyle = rgba(C.navy, 0.45); c.lineWidth = 5; c.stroke();
  rr(X + 104, base - 96, 46, 36, 10); c.fillStyle = C.navy; c.fill(); rr(X + 112, base - 128, 30, 40, 8); c.fill();
  c.fillRect(X + 124, base - 60, 6, 26); c.restore();
  c.fillStyle = rgba(C.navy, 0.6); c.fillRect(X + 26, base - 107, 30, 4);
  c.save(); c.globalAlpha *= 0.3 * (1 - night); c.fillStyle = C.paper; c.beginPath(); c.moveTo(X + 40, base - 40); c.lineTo(X + 100, base - 170); c.lineTo(X + 118, base - 170); c.lineTo(X + 58, base - 40); c.fill(); c.restore();
  disc(X + 268, base - 96, 6, C.cream);
  c.restore();
  if (ap > 0) {
    const ay = base - Hf + 38, ah = 74;
    c.save(); c.translate(0, ay); c.scale(1, ap); c.translate(0, -ay);
    c.save(); c.beginPath(); c.rect(X - 14, ay, Wd + 28, ah); c.clip();
    for (let k = 0; k < 8; k++) { c.fillStyle = k % 2 ? C.cream : C.coral; c.fillRect(X - 14 + k * ((Wd + 28) / 8), ay, (Wd + 28) / 8 + 1, ah); }
    c.restore();
    for (let k = 0; k < 8; k++) { c.beginPath(); c.arc(X - 14 + (k + 0.5) * ((Wd + 28) / 8), ay + ah, (Wd + 28) / 16, 0, Math.PI); c.fillStyle = k % 2 ? C.cream : C.coral; c.fill(); }
    c.restore();
  }
  // "barber shop": the pole springs up by the door and turns
  const pl = spring(t - (K.barber - 0.06), 2.6, 0.5);
  if (pl > 0.01) barberPole(X + Wd + 22, base, pl, t);
  c.restore();
}
// the owner's phone ("your phone"): bookings land on it
const OP = { x: 290, y: 548, w: 156, h: 250 };
const SLOT = (k) => ({ x: PH.x - PH.w / 2 + 16 + 14 + (k % 3) * 88, y: PH.y - PH.h / 2 + 16 + 152 + Math.floor(k / 3) * 64 });
const FLIGHTS = () => [
  { slot: 2, t0: K.sent - 0.06, t1: K.straight + 0.02 },
  { slot: 5, t0: K.straight - 0.04, t1: K.phone7 - 0.04 },
];
function bookedChip(cx, cy, w, h, px, s, tick) {
  c.save(); c.translate(cx, cy); c.scale(s, s);
  rr(-w / 2, -h / 2, w, h, 12); c.fillStyle = C.blue; c.fill();
  txt('Booked', tick ? -8 : 0, px * 0.36, px, { col: C.paper });
  if (tick) {
    disc(w / 2 - 20, 0, 13, C.blue2);
    c.strokeStyle = C.navy; c.lineWidth = 3.5; c.lineCap = 'round'; c.lineJoin = 'round';
    c.beginPath(); c.moveTo(w / 2 - 25, 0); c.lineTo(w / 2 - 21, 4); c.lineTo(w / 2 - 14, -4); c.stroke();
  }
  c.restore();
}
function ownerPhone(t, night, gone) {
  const up = spring(t - (K.every7 - 0.12), 2.4, 0.5);
  if (up <= 0.01 || gone >= 1) return;
  const buzz = dsin(t - (K.phone7 - 0.03), 60, 7) * 7;
  const { x, w, h } = OP, y = OP.y + (1 - up) * 260 + gone * 700;
  c.save(); c.globalAlpha *= clamp(up * 2) * Math.pow(1 - gone, 2);
  c.translate(x + buzz, y); c.rotate(-0.05 + buzz * 0.004);
  shadow(true, 1, rgba(C.navy, 0.35 + night * 0.3)); rr(-w / 2, -h / 2, w, h, 30); c.fillStyle = C.navy; c.fill(); shadow(false);
  c.save(); if (night > 0) { c.shadowColor = rgba(C.blue, 0.5 * night); c.shadowBlur = 40 * night * (window.__SC || 1); }
  rr(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 22); c.fillStyle = C.paper; c.fill(); c.restore();
  rr(-26, -h / 2 + 18, 52, 12, 6); c.fillStyle = C.navy; c.fill();
  // an empty day on the owner's lock screen: a clock bar and two quiet lines
  rr(-46, -h / 2 + 48, 92, 14, 7); c.fillStyle = rgba(C.navy, 0.5); c.fill();
  rr(-30, -h / 2 + 70, 60, 8, 4); c.fillStyle = rgba(C.navy, 0.2); c.fill();
  FLIGHTS().forEach((f, k) => {
    if (t < f.t1) return;
    const s = spring(t - f.t1, 3, 0.45);
    bookedChip(0, -h / 2 + 118 + k * 62, w - 28, 52, 20, 0.9 + 0.1 * s, t > f.t1 + 0.12);
  });
  c.restore();
  // the buzz on "phone"
  const lt = t - (K.phone7 - 0.03);
  if (lt > 0 && lt < 0.8) {
    const p = lt / 0.8;
    c.save(); c.globalAlpha *= (1 - p) * (1 - gone); c.strokeStyle = C.blue; c.lineWidth = 5 * (1 - p);
    rr(x - w / 2 - p * 50, y - h / 2 - p * 50, w + p * 100, h + p * 100, 30 + p * 50); c.stroke(); c.restore();
  }
}
function flights(t, gone) { // each booking flies from the booking page to the owner's phone
  if (gone > 0) return;
  FLIGHTS().forEach((f, k) => {
    if (t < f.t0 || t > f.t1 + 0.02) return;
    const sl = SLOT(f.slot), x0 = sl.x + 40, y0 = sl.y + 27, x1 = OP.x, y1 = OP.y - OP.h / 2 + 118 + k * 62;
    mblur(t, 5, 0.05, (tt) => {
      const p = E.inOut(P(tt, f.t0, f.t1 - f.t0)); if (p <= 0) return;
      const bx = lerp(x0, x1, p), by = quad(y0, Math.min(y0, y1) - 170, y1, p);
      shadow(true, 0.6, rgba(C.navy, 0.3)); bookedChip(bx, by, lerp(80, OP.w - 28, p), lerp(54, 52, p), lerp(18, 20, p), 1 + 0.15 * Math.sin(p * Math.PI), false); shadow(false);
    });
  });
}
// the feature named on screen in the narration's own words
function featureLabel(t, night, gone) {
  const L = [['online booking', K.online - 0.06, K.chat - 0.2], ['a chat that answers', K.chat - 0.06, K.every7 - 0.2], ['straight to your phone', K.every7 - 0.08, K.url - 0.4]];
  for (const [s, a, b] of L) {
    const i = E.outBack(P(t, a, 0.34)), o = E.in(P(t, b, 0.14));
    if (i <= 0 || o >= 1) continue;
    let px = 46; while (tw(s, px, 600) > 600) px -= 2;
    const w = tw(s, px, 600), y = 330;
    c.save(); c.globalAlpha *= (1 - o) * (1 - gone); c.translate(0, -o * 40);
    rr(480 - w / 2 - 54, y - px * 0.95, (w + 84) * E.out(P(t, a, 0.3)), px * 1.5, px * 0.75); c.fillStyle = C.navy; c.fill(); c.strokeStyle = rgba(C.blue, 0.7); c.lineWidth = 2.5; c.stroke(); c.clip(); // the words never leave the growing pill
    disc(480 - w / 2 - 26, y - px * 0.22, 10 * i, C.blue2);
    maskWord(s, 480 - w / 2 + 2, y + px * 0.12, px, i, { align: 'left', w: 600, col: C.cream });
    c.restore();
  }
}
function phoneScreen(t, sx, sy, night, a) {
  c.save(); c.globalAlpha *= a;
  const pop = (t0) => spring(t - t0, 2.8, 0.5);
  rr(sx + 104, sy + 14, 80, 18, 9); c.fillStyle = C.navy; c.fill();
  // "online booking": the booking page builds
  const hb = pop(K.online - 0.06);
  if (hb > 0.01) {
    c.save(); c.globalAlpha *= clamp(hb * 2);
    rr(sx + 14, sy + 44, 260 * hb, 44, 14); c.fillStyle = C.navy; c.fill();
    disc(sx + 36, sy + 66, 7, C.blue2);
    txt('online booking', sx + 52, sy + 73, 19, { fam: 'Mono', w: 600, col: C.cream, align: 'left', a: clamp((hb - 0.4) * 3) });
    c.restore();
  }
  // days, and the day picked
  for (let k = 0; k < 6; k++) {
    const p = pop(K.booking1 - 0.02 + k * 0.035); if (p <= 0.01) continue;
    const x = sx + 38 + k * 42.5, y = sy + 120, pick = k === 2 ? E.out(P(t, K.real - 0.04, 0.25)) : 0;
    disc(x, y, 15 * p, mix(mix(C.paper, C.navy, 0.1), C.blue, pick));
    disc(x, y + 1, 4 * p, pick > 0.5 ? C.paper : mix(C.paper, C.navy, 0.4));
  }
  // time slots: on "real" the taken ones grey out, on "open" the open ones light up
  for (let k = 0; k < 6; k++) {
    const p = pop(K.booking1 + 0.1 + k * 0.04); if (p <= 0.01) continue;
    const { x, y } = SLOT(k), taken = k === 0 || k === 4;
    const gr = taken ? E.out(P(t, K.real, 0.3)) : 0, op = taken ? 0 : E.outBack(P(t, K.open - 0.04 + (k % 3) * 0.05, 0.3));
    c.save(); c.translate(x + 40, y + 27); c.scale(p, p);
    rr(-40, -27, 80, 54, 12); c.fillStyle = taken ? mix(C.paper, C.navy, lerp(0.08, 0.15, gr)) : mix(mix(C.paper, C.navy, 0.08), '#dbe8fd', op); c.fill();
    if (op > 0) { c.lineWidth = 3.5 * op; c.strokeStyle = C.blue; c.stroke(); }
    rr(-22, -4, 44, 8, 4); c.fillStyle = taken ? rgba(C.navy, lerp(0.25, 0.12, gr)) : rgba(C.navy, lerp(0.25, 0.55, op)); c.fill();
    if (gr > 0) { c.strokeStyle = rgba(C.navy, 0.3 * gr); c.lineWidth = 3; c.beginPath(); c.moveTo(-26, 14); c.lineTo(-26 + 52 * gr, -14); c.stroke(); }
    c.restore();
    // "times": a soft pulse runs over the open slots
    if (!taken) { const lt = t - (K.times + (k % 3) * 0.06); if (lt > 0 && lt < 0.5) { c.save(); c.globalAlpha *= 1 - lt / 0.5; rr(x - lt * 16, y - lt * 16, 80 + lt * 32, 54 + lt * 32, 12 + lt * 16); c.strokeStyle = C.blue2; c.lineWidth = 3; c.stroke(); c.restore(); } }
    // bookings fill their slots
    const bt = k === 2 ? K.answers + 0.32 : k === 5 ? K.night + 0.34 : null;
    if (bt !== null) { const f = spring(t - bt, 2.8, 0.5); if (f > 0.01) bookedChip(x + 40, y + 27, 80, 54, 18, f, false); }
  }
  // the chat: the question waits, a reply arrives on "answers"
  c.fillStyle = C.cream2; bubblePath(sx + 112, sy + 312, 196, 52, 22, 1, -1); c.fill();
  const dots = clamp((t - (K.chat - 0.04)) * 6) * (1 - clamp((t - (K.answers - 0.08)) * 8));
  if (dots > 0.01) {
    c.save(); c.globalAlpha *= dots; c.fillStyle = C.blue; bubblePath(sx + 226, sy + 380, 84, 44, 20, 1, 1); c.fill();
    for (let k = 0; k < 3; k++) disc(sx + 206 + k * 20, sy + 380 + Math.sin(t * 14 - k) * 3, 5, C.paper);
    c.restore();
  }
  const rp = pop(K.answers - 0.06);
  if (rp > 0.01) {
    c.save(); c.translate((1 - rp) * 80, 0); c.globalAlpha *= clamp(rp * 2);
    c.fillStyle = C.blue; bubblePath(sx + 180, sy + 382, 184, 56, 22, 1, 1); c.fill();
    rr(sx + 104, sy + 368, 120, 9, 4.5); c.fillStyle = rgba(C.paper, 0.9); c.fill();
    rr(sx + 104, sy + 384, 40, 12, 6); c.strokeStyle = C.paper; c.lineWidth = 2.5; c.stroke();
    rr(sx + 150, sy + 384, 40, 12, 6); c.stroke();
    c.restore();
  }
  // at night the chat still answers
  const nq = pop(K.night - 0.1), nr = pop(K.night + 0.12);
  if (nq > 0.01) {
    c.save(); c.globalAlpha *= clamp(nq * 2); c.translate((1 - nq) * -60, 0);
    c.fillStyle = C.cream2; bubblePath(sx + 80, sy + 456, 132, 46, 20, 1, -1); c.fill();
    rr(sx + 34, sy + 451, 90, 9, 4.5); c.fillStyle = rgba(C.navy, 0.3); c.fill();
    c.restore();
  }
  if (nr > 0.01) {
    c.save(); c.globalAlpha *= clamp(nr * 2); c.translate((1 - nr) * 60, 0);
    c.fillStyle = C.blue; bubblePath(sx + 196, sy + 520, 152, 46, 20, 1, 1); c.fill();
    rr(sx + 140, sy + 509, 100, 9, 4.5); c.fillStyle = rgba(C.paper, 0.9); c.fill();
    // a small moon in the reply: the answer came at night
    c.save(); c.beginPath(); c.arc(sx + 254, sy + 520, 9, 0, Math.PI * 2); c.clip();
    c.beginPath(); c.rect(sx + 240, sy + 506, 28, 28); c.arc(sx + 259, sy + 516, 8, 0, Math.PI * 2, true); c.fillStyle = C.paper; c.fill('evenodd'); c.restore();
    c.restore();
  }
  void night;
  c.restore();
}
function sceneBusier(t) {
  const tS = K.often + 0.26;
  if (t < tS) return;
  const night = smooth(K.day7 - 0.05, K.night + 0.4, t);
  const toPh = E.inOut(P(t, K.busier - 0.12, 0.5));
  const fin = E.inOut(P(t, K.url - 0.34, 0.5));
  const gone = E.inBack(P(t, K.url - 0.36, 0.34));
  // stars and the day to night sky
  if (night > 0) for (const s of STARS) disc(s.x, s.y, s.s, C.cream, night * (0.45 + 0.4 * Math.sin(t * 2.6 + s.p)));
  const sunP = spring(t - (K.chat - 0.12), 2.2, 0.55), sunSet = E.inOut(P(t, K.night - 0.2, 0.5));
  if (sunP > 0.01 && sunSet < 1) {
    const sx = 175, sy = 210 + sunSet * 120;
    c.save(); c.globalAlpha *= 1 - sunSet;
    rays(sx, sy, 12, 62 * sunP, 84 * sunP, 8, C.coral, 0.8, t * 0.8);
    disc(sx, sy, 46 * sunP, C.coral); c.restore();
  }
  const moon = spring(t - (K.night - 0.08), 2.2, 0.55);
  if (moon > 0.01 && fin < 1) {
    const mx = 830, my = 226 + (1 - moon) * 120;
    c.save(); c.globalAlpha *= clamp(moon * 2) * (1 - fin);
    c.beginPath(); c.arc(mx, my, 40, 0, Math.PI * 2); c.clip();
    c.beginPath(); c.rect(mx - 60, my - 60, 120, 120); c.arc(mx + 20, my - 12, 34, 0, Math.PI * 2, true);
    c.fillStyle = C.cream; c.fill('evenodd'); c.restore();
  }
  unitFrame(t, gone);
  shop(t, night, gone);
  ownerPhone(t, night, gone);
  featureLabel(t, night, gone);
  // the question bubble
  const qS = E.outBack(P(t, K.can - 0.12, 0.3));
  const textPx = 92, tW = tw('can I book?', textPx);
  const bS = spring(t - tS, 2.4, 0.5);
  const bw = lerp(440, tW + 130, qS) * bS, bh = 250 * bS;
  const bx = 480, by = 720 - 180 * E.inOut(P(t, K.for7 - 0.1, 0.45));
  // shape: bubble -> phone -> node of the Busier mark
  let X = lerp(bx, PH.x, toPh), Y = lerp(by, PH.y, toPh), Wd = lerp(bw, PH.w, toPh), Hd = lerp(bh, PH.h, toPh), Rd = lerp(bh * 0.42, PH.r, toPh);
  if (fin > 0) { X = lerp(X, LK.nx, fin); Y = lerp(Y, LK.ny, fin); Wd = lerp(Wd, LK.nr * 2, fin); Hd = lerp(Hd, LK.nr * 2, fin); Rd = lerp(Rd, LK.nr, fin); }
  const nodeTake = t >= K.url + 0.16;
  if (!nodeTake && bS > 0.01) {
    const col = fin > 0 ? mix(C.navy, C.blue2, fin) : C.navy;
    mblur(t, fin > 0.1 && fin < 0.95 ? 5 : 1, 0.05, (tt, ghost) => {
      let x = X, y = Y;
      if (ghost) { const f2 = E.inOut(P(tt, K.url - 0.34, 0.5)); x = lerp(PH.x, LK.nx, f2); y = lerp(PH.y, LK.ny, f2); }
      if (!ghost) shadow(true, 1 - fin, rgba(C.navy, 0.35 + night * 0.3));
      c.fillStyle = col; bubblePath(x, y, Wd, Hd, Rd, (1 - clamp(toPh * 2.5)) * bS, -1); c.fill(); shadow(false);
    });
    // phone screen
    const scA = clamp((toPh - 0.55) / 0.45) * (1 - clamp(fin * 3));
    if (scA > 0) {
      const sx = X - Wd / 2 + 16, sy = Y - Hd / 2 + 16;
      c.save(); if (night > 0) { c.shadowColor = rgba(C.blue, 0.6 * night); c.shadowBlur = 50 * night * (window.__SC || 1); }
      rr(sx, sy, Wd - 32, Hd - 32, Math.max(4, Rd - 12)); c.fillStyle = C.paper; c.globalAlpha *= scA; c.fill(); c.restore();
      if (toPh > 0.95) {
        phoneScreen(t, PH.x - PH.w / 2 + 16, PH.y - PH.h / 2 + 16, night, scA);
      }
      // the phone ripples as it answers, on "answers" and again at "night"
      for (const tr of [K.answers - 0.04, K.night + 0.08]) {
        const p = P(t, tr, 0.7);
        if (p > 0 && p < 1) { c.save(); c.globalAlpha *= (1 - p) * 0.8 * (1 - fin); c.strokeStyle = C.blue; c.lineWidth = 5; rr(X - Wd / 2 - p * 70, Y - Hd / 2 - p * 70, Wd + p * 140, Hd + p * 140, Rd + p * 70); c.stroke(); c.restore(); }
      }
    }
    // "?" then "can I book?", which travels into the phone's chat
    const qa = (1 - qS) * bS * (1 - toPh);
    if (qa > 0.01) txt('?', bx, by + 60 + Math.sin(t * 3) * 6, 170, { col: C.mint, a: qa });
    if (qS > 0 && fin < 0.3) {
      const words = [['can', K.can], ['I', K.I7], ['book?', K.book]];
      const px = lerp(textPx, 30, toPh), cx = lerp(bx, PH.x - PH.w / 2 + 16 + 112, toPh), cy = lerp(by + 32, PH.y - PH.h / 2 + 16 + 322, toPh);
      const full = tw('can I book?', px), sp = tw(' ', px);
      let x = cx - full / 2;
      for (const [wd, ws] of words) {
        const p = E.outBack(P(t, ws - 0.07, 0.34));
        maskWord(wd, x, cy, px, p, { align: 'left', col: mix(wd === 'book?' ? C.mint : C.cream, C.navy, toPh) });
        x += tw(wd, px) + sp;
      }
    }
  }
  flights(t, gone);
  // the Busier lockup builds from geometry on "busier.ca"
  const rp =E.inOut(P(t, K.url - 0.2, 0.42));
  if (rp > 0) {
    const fl = Math.sin(t * 1.3) * 3;
    const my = LK.my + fl;
    const glow = c.createRadialGradient(LK.mx, my, 10, LK.mx, my, 330);
    glow.addColorStop(0, rgba(C.blue, (0.3 + 0.06 * Math.sin(t * 2)) * rp)); glow.addColorStop(1, rgba(C.blue, 0));
    c.fillStyle = glow; c.fillRect(LK.mx - 340, my - 340, 680, 680);
    const wp = E.outExpo(P(t, K.url + 0.2, 0.62));
    if (wp > 0) {
      c.save(); c.beginPath(); c.rect(LK.mx + LK.D / 2 - 6, 0, 1080, 1920); c.clip();
      txt('Busier', lerp(LK.mx - LK.ww * 0.5, LK.wx, wp), my + LK.wp * 0.35, LK.wp, { w: 600, col: C.cream, align: 'left' });
      c.restore();
    }
    c.save(); c.strokeStyle = C.blue; c.lineWidth = LK.st; c.lineCap = rp < 1 ? 'round' : 'butt';
    c.beginPath(); if (rp >= 0.999) c.arc(LK.mx, my, LK.Rc, 0, Math.PI * 2); else c.arc(LK.mx, my, LK.Rc, -Math.PI / 4, -Math.PI / 4 + Math.PI * 2 * rp); c.stroke(); c.restore();
    // a slow highlight travelling round the ring
    if (rp >= 1) {
      const ha = t * 1.1;
      c.save(); c.strokeStyle = rgba(C.blue2, 0.35); c.lineWidth = LK.st * 0.34; c.lineCap = 'round';
      c.beginPath(); c.arc(LK.mx, my, LK.Rc, ha, ha + 0.6); c.stroke(); c.restore();
    }
    if (nodeTake) {
      const ns = 1 + 0.5 * dsin(t - K.url - 0.16, 16, 6);
      const nx = LK.nx, ny = LK.ny + fl;
      for (let k = 0; k < 3; k++) {
        const tp = K.url + 0.8 + k * 1.6, p = P(t, tp, 1.1);
        if (p > 0 && p < 1) ring(nx, ny, LK.nr + p * 60, C.blue2, 4 * (1 - p), 1 - p);
      }
      disc(nx, ny, LK.nr * ns, C.blue2);
    }
    const ta = E.out(P(t, K.url + 0.45, 0.5)), ua = E.out(P(t, K.url + 0.62, 0.5));
    if (ta > 0) txt('More booked customers.', 480, my + 190 + (1 - ta) * 30, 50, { w: 500, col: C.cream, a: ta * 0.92 });
    if (ua > 0) txt('busier.ca', 480, my + 262 + (1 - ua) * 30, 48, { w: 600, col: C.blue2, a: ua });
  }
}

// ------------------------------------------------------------------ segments and wipes
let SEGS, WIPES;
function drawSeg(k, t) {
  c.setTransform(S0, 0, 0, S0, 0, 0); setSC(S0); window.__SC = S0;
  background(k === 3 ? nightScheme(t) : [SCH.navy, SCH.mint, SCH.navy][k], t);
  applyCam(t);
  for (const f of SEGS[k]) { c.save(); f(t); c.restore(); }
}
function render(i, t) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; shadow(false);
  let k = 0, active = null;
  for (let j = 0; j < WIPES.length; j++) { const w = WIPES[j]; if (t >= w.t0 + w.d) k = j + 1; else if (t >= w.t0) { active = w; k = j; break; } else break; }
  drawSeg(k, t);
  if (active) {
    const p = active.ease(P(t, active.t0, active.d)), r = lerp(active.r0, 1450, p);
    c.save(); c.setTransform(S0, 0, 0, S0, 0, 0);
    c.beginPath(); c.arc(active.x, active.y, r, 0, Math.PI * 2); c.clip();
    drawSeg(k + 1, t);
    c.restore();
    c.setTransform(S0, 0, 0, S0, 0, 0);
    ring(active.x, active.y, r, active.edge, 10, 0.7 * (1 - p));
  }
  grain(i);
}

async function init() {
  const fonts = [
    new FontFace('Inst', 'url(/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2)', { weight: '400 700' }),
    new FontFace('Mono', 'url(/social/busier-stories/fonts/jetbrains-mono-latin-wght-normal.woff2)', { weight: '100 800' }),
  ];
  for (const f of fonts) { await f.load(); document.fonts.add(f); }
  await document.fonts.ready;
  const tl = await (await fetch('../timeline.json')).json();
  K = buildKeys(tl);
  makeGrain(); buildBubbles(); layoutLockup();
  BURST_BEN = makeBurst(3, 16, { a0: -Math.PI * 0.85, spread: Math.PI * 0.7, v0: 300, dv: 380, cols: [C.mint, C.cream, C.coral], s0: 12, ds: 12 });
  BURST_TWO = makeBurst(9, 56, { v0: 700, dv: 900, cols: [C.navy, C.coral, C.cream, C.navy3], s0: 16, ds: 22 });
  BURST_DUST = makeBurst(17, 22, { a0: -Math.PI, spread: Math.PI, v0: 200, dv: 400, cols: [rgba(C.cream, 0.7), rgba(C.mint, 0.8)], s0: 6, ds: 8 });
  ARROWS = [
    { ang: (200 * Math.PI) / 180, hit: K.never + 0.08, dev: 0.5 },
    { ang: (-28 * Math.PI) / 180, hit: K.took + 0.06, dev: -0.45 },
    { ang: (148 * Math.PI) / 180, hit: K.outside + 0.04, dev: 0.4 },
    { ang: (24 * Math.PI) / 180, hit: K.outside + 0.28, dev: -0.5 },
    { ang: (-120 * Math.PI) / 180, hit: K.investment + 0.04, dev: 0.45 },
    { ang: (-62 * Math.PI) / 180, hit: K.investment + 0.34, dev: -0.4 },
    { ang: (232 * Math.PI) / 180, hit: K.investment + 0.6, dev: 0.5 },
  ];
  IMPACTS.push({ t: K.Two - 0.02, amp: 16 }, { t: K.twelve5 - 0.03, amp: 9 }, { t: K.billion5 + 0.12, amp: 12 });
  for (const a of ARROWS) IMPACTS.push({ t: a.hit, amp: 4 });
  SEGS = [[sceneHook, sceneStudio, sceneClients, sceneLunch], [sceneTwo], [sceneTwoOut, sceneShield, sceneDeal], [sceneLesson, sceneBusier]];
  WIPES = [
    { t0: K.Two - 0.03, d: 0.2, x: 480, y: 740, r0: 300, ease: E.out, edge: C.cream },
    { t0: K.they - 0.08, d: 0.3, x: 480, y: 740, r0: 300, ease: E.in, edge: C.mint },
    { t0: K.the6 - 0.14, d: 0.42, x: 480, y: 900, r0: 0, ease: E.inOut, edge: C.coral },
  ];
  window.KF = { width: WIDTH, height: HEIGHT, fps: 30, duration: tl.duration, canvas, render: (i, t) => render(i, t) };
  render(0, 0);
  window.KF_READY = true;
}
init().catch((e) => { console.error('init failed', e && e.stack ? e.stack : e); });
